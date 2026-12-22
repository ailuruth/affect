# FM3: a blend recognised as a whole

Designer FM3, round FM, 2026-12-22. New field: smell. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The idea.** The present operation asks of each part: *does it turn over now?* This one asks of the whole: *which arrangement comes next?* All arrangements compete, and staying is one of the competitors. Every arrangement has one learned vector, its *character*. The character says how it looks, what it is drawn to, and how strongly it draws.

**What comes out**
1. If every character is the plain sum of its parts, nothing held can change *what a look does*. **A condition is exactly a departure from the sum** (§3.1). One symbol then does the work of n, m, μ, ℓ and L.
2. The price is a law nobody asked for: *q changes how p answers a look by exactly as much as p changes how q answers it* (§3.2). This is the main doubt.
3. Graded strength and few qualities can live in one table. "A different one" is a matter of how far ahead one looks (§3.3, §3.4).
4. **The disappearing background adds nothing here.** Competition alone does not remove a constant. Face, day, mood and wandering keep their four homes (§3.6).

So this is a rival to line (1) and to a_s. It is not an answer to the weak place named in Report 163.

## 1. The operation

∘ is she, • is he, r is either, r̄ the one opposite. s says of nine unnamed parts which are on.

$$
\textbf{(1)}\quad T^r[s,\cdot\,]=\sum_{\bar s}c^{\bar r}(\bar s)\;\mathrm{softmax}_{s'}\Big(k_{s'}\cdot\big(f+Hk_s+u^r\,g^r\odot(Q^{\top}\xi^{\bar r}+O\,k_{\bar s})\big)\Big),\qquad k_s=\sum_{p\,\text{on}}k^p+\sum_{p<q\,\text{on}}k^{pq}
$$

$$
\textbf{(2)}\quad c^r\leftarrow\frac1{p^r}\;c^r\,(T^r)^{\sigma}\odot D^r(y^r\,|\,y^r_-)^{\,a^r},\qquad z^\bullet\leftarrow z^\bullet+\frac1{h^\bullet}\odot\nabla_{z^\bullet}\ln p^\bullet
$$

$$
\textbf{(3)}\quad s^\circ\sim (T^\circ)^{\sigma}[s^\circ,\cdot\,],\qquad y^\circ\sim D^\circ_{s^\circ}
$$

**Line (1) in words.** What is held now, and what the other shows and is taken to hold, together make a *call*. Every arrangement answers by how well its character fits the call. One of them comes next, and mostly it is the same one again. *Everything off* has the character zero, so its answer is always zero: it is what remains when nothing else fits.

**This line is the competition at a receptor.** If substances i with amounts x_i compete for one site, the chance that i sits there is (x_i/K_i)/(1 + Σ_j x_j/K_j). With scores ln(x_i/K_i) this is a softmax with one option of score zero, the empty site. ∎ The field gives no more than this for the line itself. The rest follows from asking what the character of a mixture is.

**Lines (2) and (3)** are the present ones, with T^r in place of e^{Δt σΛ}. p^r, the forecast, makes the shares sum to one and is all that training scores. D is as now, but its centre is C_s = b + P(l ⊙ k_s), and a_s disappears. Since k is zero when all is off, *off shows nothing* holds without a rule.

**Count.** Three equations, **six assignments while living** (T, c, p, z^•, her place, her look), one more between meetings (his file). Recordings use the first four. k_s is a fixed table after training. It takes the place of a_s, which was not counted either.

**Marks.** *Heard:* a = 1, u = 1, σ = 1. *Lost while together:* a = 0 and ξ = 0, so the look moves nobody and his numbers wait. *Absent:* the same. Also u = 0 for his row, so nothing of hers reaches her table of him. σ, now the *number of steps*, is untrained (`own.time`).

**A share means how sure she is.** Where she is, is a place. How strongly something is held is also a place (§3.3). No share stands in an exponent, and the average over the other person is taken last.

## 2. What is learned

Inputs: both people's newest look (30 numbers) and ξ (32 numbers, the last 0.8 s from the face he came in with). Output: the chance of the next look. State: 512 shares per person, her nine places, and 55 numbers about him with their evidence.

| Example size: characters of 12 numbers | Here | Present |
|---|---|---|
| Single characters k^p | 108 | |
| Own characters of pairs k^{pq} | 432 | |
| H and O; f | 288; 12 | |
| **in place of ℓ, L, n, ν, μ, m** | **840** | **648** |
| Q; P | 384; 360 | 256; 240 |
| D without P (its kinds read 12 numbers and not 8) | 1,346 | 1,314 |
| Starting shares; starts of z and of its evidence; day spreads | 9; 85; 4 | 9; 83; 4 |
| **All** | **about 3,030** | **about 2,550** |

It has more numbers and fewer kinds of them: six kinds of thing become one kind of vector and three maps.

**Dropped, and a loss:** the person's *pace*. g no longer touches what happens unprompted.

**At birth:** characters unequal, H near a multiple of one, f negative along the characters, O small, pairs small and unequal. Staying is then spread, because of this identity. Let q_on and q_off be the odds per window, against staying, of a part coming on and going off, with nothing else held or shown. Then

> **k^p·H k^p = −ln q_on − ln q_off.** ∎

*(Coming on has the log odds k^p·f. Going off has −k^p·(f + Hk^p). Add them.)* *Example:* a part that comes about every five minutes and stays one minute needs 8.0 + 6.4 = 14.4. A character's length along H is its firmness.

## 3. What can be shown by hand

### 3.1 A condition is a departure from the sum

Take one arrangement s̄ of the other at a time; T is the average over these cases. Let v = g ⊙ Qᵀξ be what a look adds to the call. Against staying at s, the look changes the log odds of going to s′ by

> (k_{s′} − k_s)·v. (∗)

**Claim 1.** *If all pair characters are zero, then (a) given s, every part turns independently of the others, and (b) what a look does to the odds of a part turning does not depend on anything else that is held.*

*Proof.* (a) With k_{s′} = Σ_p on k^p, the exponential of the score is a product over the parts, and so is the sum over all 512 arrangements. The softmax is then a product of nine small ones. (b) In k_{p̂s} − k_s everything but ±k^p cancels. ∎

What is held still changes *how readily* p turns, through H. Such a part can be locked, but **in a law of plain sums, deaf and firm are the same thing.** One cannot say "she comes and goes as before, but his look does nothing now".

**Claim 2.** *With pair characters, the pull of a look on part p, given the others, is*

> ±(k^p + Σ_{q on, q≠p} k^{pq})·v. ∎

- *Deaf:* k^{pq}·v = −k^p·v. The ordinary turning of p can be kept, since H and f act along other directions.
- *Turned round by a trace:* *example* k^p·v = 1.2 and k^{pq}·v = −2.4. With q off the look makes p 3.3 times likelier to come, with q on 3.3 times rarer. One more thing held, and the same look does the opposite.
- *A look of its own:* the face of the two together differs from the sum of the two faces by P(l ⊙ k^{pq}). A mixture has a character that neither part has, in what it shows and in what moves it, **by the same vector**.
- *Together at once:* with a call e, both come in one window more often than two independent parts would, by the factor e^{k^{pq}·e} in the odds. The present form sets joint turns to zero and needs two turns close together.

This holds while he simply sits there, since it is a statement about T, whatever share flows.

**Can the present operation do it?** *In principle mostly yes.* n gives deafness on one channel. A reversal takes two channels that hear the same look with opposite signs, one of them closed by q. Its limit is **room**: every separate question costs one of fourteen channels. Here each of the 36 pairs has its own answer, within twelve directions. It can also show what FL6's Claim 3 lost (two things above rest, both together below it). CCFL3's lost case (pairs add, three do not) stays lost here too, because no triple has a character of its own.

### 3.2 The price: conditions are mutual

**Claim 3.** *What q does to the pull of a look on p equals what p does to the pull of the same look on q.*
*Proof.* Both are (k_{pq} − k_p − k_q + k_0)·v, where k_{pq} is the full character of the two together. ∎

This holds for **any** characters, not only for the pair form. It comes from (∗), that is, from letting staying compete with going. *What no training result could ever show* is a thing that closes another's ear while its own ear is untouched. The present n says that freely.

*How bad is it?* Less where the condition is firm. Let q leave with odds 1/3,000 per window, and let the mutual effect make that 3.3 times as likely while the look lasts, eight windows. The added chance of losing q is about 8·2.3/3,000 = 0.6 % per look. p may turn hundreds of times more readily and feel the same factor plainly. So a slow thing can govern quick ones almost for free. **Between two things of like speed the law bites.**
*Repair, if it proves false of people:* give the call one factor per arrangement, g ⊙ n_s ⊙ Qᵀξ. This brings n back with 108 numbers, and the design loses its point.

What the *other* is taken to hold does not change what his look does, only what comes beside it: Qᵀξ and Ok_s̄ add. ν could change it. Here such a condition must pass through her: taking him for something first moves *her*, and then his look falls on someone else. This is form too.

### 3.3 Graded strength is a place

A strength α can be a row of arrangements with characters (α, α²) in two directions, the second of them silent. Choose H and f so that the score of going from α to α′ is 2βαα′ − βα′². This equals −β(α − α′)² plus something that does not depend on α′. Neighbours follow each other, and leaps are rare. ∎ Two parts with their pair character can stand at any three such points beside rest, and three parts give more.

**Claim 4.** *Let a quality have strengths 1 to n. It moves up or down by one with chance q each per window, and it is left only below strength 1. From strength i it lasts on average i(2n + 1 − i)/(2q) windows.*
*Proof.* The expression is zero at i = 0, takes equal values at n and n + 1 (nothing above n), and its second difference is −1/q, as q(E_{i+1} − 2E_i + E_{i−1}) = −1 demands. ∎

With n = 4 this gives 4/q for something that has just begun and 10/q for something deep. **So how long it still lasts depends on how strongly it is held, and a small push ends it at the edge and not in the depth.** A single part has one ordinary speed at any age. The present operation can build the same row from two parts and a quiet channel, so this is no new power. Here it costs no channel.

**How many strengths pay?** CCFL2's table applies unchanged: a third cut of one direction earns 36 nat before its turns are paid and 6 to 15 after five to eight turns. *Expect three or four strengths, not a scale.* Strength is graded only as far as it can be told and is worth telling.

### 3.4 When is it a different one?

Let d_n(s, t) be half the summed difference between the shares foretold n windows ahead from s and from t, under the same looks and the same guess about the other.

**Claim 5.** *d_n never grows with n, and it falls by at least a fixed share in every window.*
*Proof.* One step of any law of chances does not widen the distance between two lists of shares. All scores are bounded, so every entry of T is positive. Any two rows then have at least a common part ε > 0, and only the remaining 1 − ε can still differ. ∎

So two arrangements that are different for the next second may be the same for the next minute, and never the reverse. **Few qualities, many arrangements:** the qualities are the groups that are still apart when one looks far ahead. Nobody sets their number, and nobody names them. "A different one" has begun when the way back is slow. It is also a state and not a law in the sense of CCFJ1, though ε may be extremely small.

This is a way to *read* a trained table. The present operation allows the same reading.

### 3.5 Recognition must not feed on itself

The usual model of smell memory is an attractor: the *average* character is put into the score, and the network settles on the nearest stored blend. For a guess about someone this is wrong, and the difference is one bracket.

*By hand:* two wholes with characters +1 and −1, H = η, nothing seen. Let x be the difference of the shares.
- **Average inside:** x ← tanh(ηx). For η > 1 a faint leaning grows by itself. At η = 3, 0.100 becomes 0.291 and then 0.70. She becomes sure of something nobody showed her.
- **Average outside, line (1):** x ← tanh(η)·x, or 0.100, then 0.0995. The leaning fades slowly. ∎

It is the same softmax with the same weights. Only the second is an honest doubt, and it loses no firmness: her own place, which is no guess, stays for about (e^{2η} + 1) windows. *Settling belongs to who one is, and averaging to what one knows of another.*

### 3.6 The background does not disappear by itself

Let a constant w stand in every call, such as a resting face or a camera.

**Claim 6.** *Competition neither removes w nor is dulled by it.* The effect of w on the log odds, (k_{s′} − k_s)·w, stays for ever. The effect of a further look v is (k_{s′} − k_s)·v, the same with or without w. ∎

In smell, too, the background is removed by a separate slow process, adaptation in the piriform cortex (Kadohisa and Wilson). That is a slow number of its own, and we have it already: ξ counts from the face he came in with. A second one would claim the same thing twice. **On the question of this round, smell teaches nothing new.**

### 3.7 The three questions

| | Present | Here |
|---|---|---|
| **What lasts, and why?** | a part turns at its ordinary speed, bent by channels | a whole stays because it answers its own call better than any other does; the deeper, the longer |
| **What is in doubt?** | 512 shares, average last | the same |
| **How does he reach her?** | fourteen channels, let through by n and ν | one call; what it does depends on what the whole draws. Mutual, and never through ν |
| Face, day, mood, wandering | four homes | **the same four homes** |

**Which pieces become unnecessary?** ℓ, L, n, ν, μ, m, a_s, the fourteen channels, and the rule that only one part turns at a time.

## 4. Training data and objective

**Data:** Seamless Interaction recordings in windows of 100 ms, both people always in view, seats and session numbers as in the brief. Leans for played scenes are given in training only and act on f.

**Objective,** CCFB2's equation in CCFD2's chained form, with nothing rewarded:

$$
\mathcal L=\mathbb E\Big[-\sum_j\log p\big(y^r_j\,\big|\,y^r_{<j},\ \Phi(c,z)^r,\ \eta_E\big)\Big]
$$

η_E is what a prompt or role does to people in general.

**What pays, in which order**
1. **D and the single characters,** from the first window, by how the parts look.
2. **H and f.** The slope for H is the average product of two things: what this look says about the character now, and what the last guess said about it. It is not zero as soon as anything outlasts a window beyond the last look.
3. **The pair characters, first through the face.** Whenever two things held together do not look like their sum, k^{pq} is paid at once. *The condition then comes along with the look, before anything has paid for it.* This is the best argument for one vector doing both. It is also a danger: a condition may be false because it was bought as a look. Directions that P leaves silent are the way out, and training must find them.
4. **Q,** from single looks that turn plain parts.
5. **Pair characters in silent directions, and O,** last. As everywhere, a condition is paid only where the same look is seen to do different things within one recording.

**Beyond a portrait and a slow graded state** it pays for Claim 2 alone. In a slow graded state with fixed weights, a look adds the same amount whatever is held.

**What would training rather do?** Two things.
- *Spend the parts on speaking, gaze and tilted heads,* as now.
- *Cut slow wandering into rows of strengths.* §3.3 makes such rows cheap, so wandering bids at least as well here as in the present form (62 nat per recording and direction at a carry-over of 0.9, by CCFL2 and CCFL3). ρ\* stays our choice.

**Does what is held pay for its turns?** As now. A joint turn is cheaper: two parts that always come together pay for one surprise and not two.

**A real absence, in one sentence:** his numbers wait, her place and her guess about him go on by T for a number of steps that nothing here has trained.

**Removal (Principle 5).** *Set all k^{pq} to zero:* she still holds single things and still answers his looks, but the same look now has the same pull whatever she holds. *Set k to zero in D only:* she is moved as before and shows nothing of it.

## 5. What could no training result show, because this forbids it?

| Forbidden | Kind |
|---|---|
| that q changes p's ear and p does not change q's | **law, from competition;** the main doubt |
| that what the other is taken to hold changes, in the same window, what his look does | **law** |
| that three things together have a character their pairs do not have | size |
| that some people are quicker in everything | size; one number per person would mend it |
| that looks and conditions need more than twelve directions | size |
| turns within less than a window; a meaning of "half a step" | **form:** T is one step of 100 ms |
| that rest has a pull of its own | naming, since only differences count |
| two men taken for the same, with the same looks, move her differently; both turn for one unseen reason | law, as before |

## 6. How it differs

- **Attention.** Line (1) *is* one attention step in shape: the call is the query, the characters are the keys. But the keys are ways to be and not past moments. The answer is not an average of values: one of them is *entered*, and for him the shares are carried on (§3.5).
- **State-space models** hold amounts that fade. With fixed weights, a look adds the same whatever is held (Claim 1b). A gated one can learn a condition, but it has no honest doubt over wholes.
- **Memory networks and modern Hopfield networks** settle on the nearest stored pattern with the average inside. For a guess this makes sureness out of nothing (§3.5).
- **Hidden Markov models.** *In its kind, T is not new.* Transitions by softmax and input are the input-output HMM (Bengio and Frasconi). Transition tables made from learned vectors for each state are in Chiu and Rush. Two chains that hear each other are coupled HMMs. A search did not find all three together for two people, but I would call the join obvious.
- **Configural learning** in animals (Pearce; from memory, not looked up) also gives a compound a unit of its own.
- **Nearest earlier designs.** FA2 let kinds compete for a share, with the shares inside the score, so its guess can feed on itself. FA5 used an energy, which made influence between the people equally strong both ways. Here H and O are free, and only the answer to a *look* is mutual. FG3 took the average of the product, and that is kept. FL4 counted what channels can ask; here that count falls away.

**Possibly new, and small:** that in a softmax over arrangements a condition *is* the departure from the sum (Claims 1 and 2), and that it must then be mutual (Claim 3). Both are simple enough to be known in the study of log-linear models, where such a term is called an interaction.

## 7. Verdict

**A rival to line (1), in as many lines and with fewer ideas.** In place of parts with speeds, ears, gates, looks and veils there are characters that compete. It gives up one freedom, one-sided conditions, and gains room for conditions, faces of pairs, and joint turns. It does **not** touch the weak place this round is about.

**What I would keep if the rest falls:** the test in Claim 1. *Whatever form is chosen, ask whether deaf and firm can be told apart in it. In any law of plain sums they cannot.*

**Main doubt.** Whether conditions between people's states are mutual (Claim 3). The second doubt is that one vector for look and condition buys false conditions through the face.

**Open**
1. Whether training finds silent directions for conditions that do not show.
2. How the pull of his g, which now scales only what comes from outside, is told from the lengths of the characters early in training.
3. Whether twelve directions are enough. All conditions share them, and 36 pairs cannot be independent in twelve.
4. Whether the starting firmness survives the first phase, in which D alone is paid.

## Sources and what was read

**In full:** the common instructions, problem-core-operation.md, the FM brief, Report 163, FL6, CCFB2 §1.3, CCFD2 §2.0, section 6 of the critiques of round FL. **In part:** brief.md (Goal, Principles, the start of the foundations section), section 4 of the three critiques of round FL (CCFL3's not to its end), FL4 to §3.3, FA2 to §3.3 and its critiques, the openings of FA5, FD6 and FG3, FI1 §3.1, CCFJ1 on FJ2, CCFL2 §2.0, research/seamless-interaction.md (first part). **Not read:** the other files of this round, FL1, FL2, FL3 and FL5, and all else. A word search of the op-round folders for the words of smell gave some fifty files. I did not open them for it, and rely on CCFL2 and CCFL3, who found the field unused.

**On the web, search extracts only; no paper was opened:** [competitive binding and antagonism, Reddy and others 2018](https://elifesciences.org/articles/34958); [competitive binding model, Singh and others](https://arxiv.org/pdf/1805.00563); [abrupt transitions in the olfactory bulb, Niessing and Friedrich 2010](https://www.nature.com/articles/nature08961); [adaptation to a background, Kadohisa and Wilson](https://pmc.ncbi.nlm.nih.gov/articles/PMC2292127); [input-output HMM, Bengio and Frasconi](https://papers.neurips.cc/paper_files/paper/1994/file/8065d07da4a77621450aa84fee5656d9-Paper.pdf); [Chiu and Rush 2020](https://arxiv.org/abs/2011.04640). I searched for a trace that turns a blend round in animals and found no source, so that picture is the brief's and not evidence.

**Taken over unchecked:** the 62 nat for wandering, CCFL2's table of cuts, the present operation's counts.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
