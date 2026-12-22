# FD1: agreement of parts

Designer FD1, round FD, 2026-12-22. New field: error-correcting codes, reliable memory from unreliable parts.

**The idea.** A code keeps a word although every part of it fails now and then, because the parts keep mending each other. The mending has a hidden danger, which people who build decoders know well: when parts pass on what they were told, the same news comes round again and is taken for fresh confirmation. So the question is not only *do the parts agree?* It is **how many times is an agreeing voice counted?** I make that count a learned number.

**The result.** Counted once in total, agreement gives an honest guess: doubt is shared among the parts, and nothing grows. Counted often enough beyond once to outrun the wear, agreement gives firmness, and doubt is lost. No setting does both in the same part. FC2's best guess is the count one, exactly. FB1's movement is the count without limit, exactly. **So this design is a bridge between the two movements of the round rather than a third one,** and training places her on it.

**What is not new.** For two quantities, the law I arrive at (§3.2) is already published as a model of how ambiguous pictures flip. See §5.

## 1. The operation

Each person r has a few *parts*, i. Part i shares a total of 1 among a few unnamed quantities; its shares are $c_i$. A *whole*, μ, is a learned pattern across parts. The sum over j runs over the parts of **both** people.

$$
\textbf{(1) what the voices say}\qquad g_i=\mathrm{softmax}_\mu\Big(b_i(\chi)+\sum_j v_j\,\alpha_{ij}\,\log\big(H_j\,c_j\big)\Big)
$$

$$
\textbf{(2) mending}\qquad c_i\leftarrow\mathrm{softmax}\Big(e^{-\rho_i}\log c_i+(1-e^{-\rho_i})\big[\log(G_i\,g_i)+E_i\chi\big]\Big),\qquad \rho_i=\sigma\,\Delta t\,e^{U_i\cdot\chi}
$$

$$
\textbf{(3) read}\qquad p\big(Y^r\big)=D\big(c^r,\ \eta^r\big)
$$

χ = (1, ω, ω̄, ξ, ξ̄): the marks of both people and what each of them shows. **Five assignments:** χ, g, ρ, c, read. FB1 and FC2 have four each by their own count; CCFC3 counts FC2 at five.

**In words.** Each part asks the others: *judging by you, which whole are we in?* Each answer is weighed by α. The part then moves towards what that whole would have it be, at a speed the moment sets, while the moment may also push that part directly. A part that leans nowhere says nearly the same about every whole, so it has almost no voice. A part that is very sure has a voice of limited size, set by H.

**The marks**

| | ξ (is anything shown?) | σ (does the person's clock run?) | v (do the person's parts have a voice?) |
|---|---|---|---|
| seen | yes | 1 | 1 |
| hidden | zero | 1 | 1 |
| absent | zero | untrained | untrained |

Each person has their own mark. When he is away his row is absent, and hers can stay seen, since she is there to herself. Whether her clock then runs is the operator's `own.time`. Nothing in the recordings can teach the two untrained entries.

## 2. What is learned

- **State.** Six parts of five shares for each person (24 free numbers each).
- **Input.** ξ is a learned summary of a person's last 0.8 s of face, head and voice.
- **H,** *what a part's condition says about the whole:* for each part a positive table, thirty wholes by five quantities. One set for one's own parts, one for the partner's.
- **G,** *what a whole asks of a part:* for each part a table, five quantities by thirty wholes, each column a distribution. H and G are not tied. Tying them would make all influence mutual.
- **α,** *how often a voice counts:* six listeners by twelve voices. Any sign, no bound, and **a part may hear itself** (§3.1 says why this needs no ban).
- **b** (a small learned function of χ, one per part), **E** and **U** (linear): what the moment does to the wholes, to single parts, and to speeds. All of them read both people, so whether his behaviour *tells* about her or *changes* her is left to training.
- **D,** the read. It is not told how much time has passed. It may be a mixture over wholes, so that it can say "all here or all there, I do not know which".
- Both people use the same weights (Principle 3).
- **At birth** H and G lean slightly towards a spread of patterns, each row of α sums to one, and E is small and random. She starts as an honest, forgetful guess, and every departure from it can be learned.

The *total* of a listener is $a_i=\sum_j|\alpha_{ij}|$.

## 3. What can be shown by hand

y is the *lead*: the log ratio of two shares. ρ is per unit of time where a rate is written.

### 3.1 If no listener counts more than one voice in total, nothing is held by agreement

Let two pasts of the same pair meet the same moments. Let d be the largest difference between them in any lead of any part. For a positive table X let τ(X) < 1 be Birkhoff's number, the most by which X can carry differences of lead through. Let $\kappa_i=\tau(G_i)\sum_j|\alpha_{ij}|\,\tau(H_j)$.

**Claim.** If every κ_i ≤ 1, d never grows. If every κ_i < 1, d shrinks to zero as long as the clocks run. This holds for **any moments, any speeds and any cutting of time.**

*Proof.* Differences of lead in log(H_j c_j) are at most τ(H_j)d. The sum in line (1) makes them at most Σ|α_ij|τ(H_j)d. The term b is the same for both pasts and drops out, and so does the softmax's scale. G_i shrinks them by τ(G_i). In line (2), E drops out, and the new lead is an average of the old lead and the pull. So the new difference is at most (e^{−ρ_i} + (1 − e^{−ρ_i})κ_i)d. ∎

Three consequences:
- **Total at most one, one resting place.** Since τ < 1, a total of at most one gives κ < 1. Several places under the same moments need at least one listener whose total is above one.
- **Banning self-hearing is neither enough nor needed.** What a part says comes back to it through the others. Loops do no harm when the total is at most one, however long they are, and a part may then hear itself too. The fault is not hearing oneself. It is counting too often.
- **Between two people.** The total is made of one's own voices and the other's. Two people may each have own totals below one and joint totals above one. Then something can stand between them that neither could hold alone. This is possible, not certain.

### 3.2 One law with two dials

Take two quantities. Let H and G copy with a small fault ε, and let all parts have the same lead y and total a. To pass y once through such a table gives 2 artanh((1−2ε)tanh(y/2)) = y − 2ε sinh y + O(ε²), because the derivative of 2 artanh(βz) in β at β = 1 is 2z/(1 − z²) = sinh y. Line (2) passes it through H, multiplies by a, and passes it through G. For a near 1:

> dy/dt = ρ[(a − 1)y − 4ε sinh y].

- **4ε sinh y is wear.** It is the best guess's own fade, 2λ sinh y, with λ = 2ερ.
- **(a − 1)y is agreement counted beyond once.**
- **In this law something is held exactly when a − 1 > 4ε,** at the lead where sinh y / y = (a − 1)/4ε.

**This repairs CCFC2's main correction to FB1** (its §1.3). FB1 has a single number for both dials. It cannot let a clear lead fade slowly in a quick pool, so it learns strength as a makeshift. *Its example:* stays of five minutes, a pool with ρ = 1 per second, a lead of 4. The right fade is 0.18 per second, and FB1 gives 2.1. Here, at a = 1 and 4ε = 1/150, the full formula gives 4 − 2 artanh(0.9933 × 0.9640) ≈ 0.17. The honest guess is within reach of a quick pool, so strength is no longer needed to imitate it.

### 3.3 The two movements are its two ends

**Count one is FC2's best guess, exactly.** Let a part hear only itself, once, at unlimited speed. Then line (2) reads c ← softmax(log(P(χ)c) + Eχ), with P(χ) = G·diag(e^{b(χ)})·H. Give each ordered pair of quantities a whole of its own: H says "it was k", G says "it is now i", and b is the log of the chance of that change at this moment. (Zeros in H and G are reached as limits.) P is then any table of change the moment writes, and this is the exact filter of FC2 with zero c-columns, one step per window. ∎ An act that turns round with what is held (CCFC2's repair) is an entry of P like any other.

**Unlimited count is FB1, exactly.** Give each quantity of each part a whole of its own. Let b_i close the wholes of other parts and equal Bξ on its own, let G copy without fault, let E = 0, all α_ij = a, and H = 1 + W/a. As a grows, a·log(1 + Wc/a) → Wc, because the shares of a pool sum to one. So the pull becomes Bξ + Wc in FB1's own movement. ∎ **FB1's strength is agreement among endlessly many voices, each of them nearly unsure.** (Check: for one pool of two quantities with mutual strength w, κ tends to w/2, which gives FB1's threshold, w = 2.)

So α alone is not the thing to read, since a blunt H can offset a large count. The safe readings are κ (§3.1) and the growth rate of a faint lead.

### 3.4 Can two parts doubt together?

Yes, at count one. Let there be no wear and no telling, fixed speeds, α ≥ 0, every row of α summing to one, and every part reachable from every other. Let π be the resting weights of α as a chain (πα = π).

**Claim.** All parts come to the same lead, and Σ_i π_i y_i / ρ_i never changes.

*Proof.* dy_i/dt = ρ_i(Σ_jα_ij y_j − y_i). Weigh by π_i/ρ_i and sum: πα − π = 0. The spread between parts closes as in any averaging over a connected set. ∎

So **what was told is kept once:** neither lost nor counted again. Told to one part, it reaches them all. If all lean 60/40, they go on leaning 60/40. With the count above one, the common doubt is taken for several witnesses, and 60/40 becomes near certainty. That is false firmness, and it is the price of holding in any design of this kind.

*A fault that remains.* At equal speeds, news told to part i ends as π_i of itself in everyone. E must learn to speak louder to make up for it, so for a while one part is surer than it should be.

### 3.5 Firmness without any self-hearing: it takes three

Let each part hear each *other* part once, and itself never. Two quantities, fault ε, β = 1 − 2ε, and z = tanh(y/2).

- **Two parts** pull each other to β²z, always less than z. They can only slow each other's fading. (With any tables at all, §3.1 says the same.)
- **Three parts** pull to 2β²z/(1 + β²z²). There is a held place at z² = (2β² − 1)/β² exactly when 2β² > 1, that is, ε below about 0.146.

In general K parts can hold if (K − 1)β² > 1. The same expression decides whether news survives being passed down a branching tree (the Kesten–Stigum bound).

### 3.6 Small knocks and one large one: breadth counts, not size

Same setting, K parts. Write v(x) for one pass through a table and L = ln((1 − ε)/ε) for the loudest a voice can be.

**Claim.** Suppose v((K − 1 − m)·v(Y) − mL) ≥ Y. Let all but m parts lead by at least Y, and let the m others be knocked by **any** amount, in any direction. Then the rest keep their lead, and the struck parts come back, for any cutting of time.

*Proof.* An untouched part hears K − 1 − m voices of at least v(Y) and m voices of at worst −L. Its pull is at least Y by assumption, and its new lead is an average of two numbers that are both at least Y. A struck part hears one friendly voice more and one hostile voice fewer. So its pull is strictly above Y, and it gets there. ∎

*Example.* K = 5, ε = 0.01, m = 1, Y = 3.7. Then v(Y) = 3.36, the sum is 3 × 3.36 − 4.60 = 5.48, and v of that is 4.25, which is above 3.7. **One part in five may be struck as hard as one likes.** Mending a part thrown back to a lead of −10 takes about ln(14.6/0.9) ≈ 2.8 natural times, and only the logarithm of the knock enters.

- **Many small or narrow knocks** leave no trace, in any number, if they come one part at a time with time to mend in between.
- **The same knocks close together** strike several parts at once, and she gives way.
- **One broad act** of moderate size does what a violent narrow one does not.

A single pool under FB1 is overturned by any knock that throws it far enough. In FC2 the chance of leaving grows with the size of the act. Several pools that read each other can do the same as here in either design. What is gained is that it can be promised and read off.

**The price.** By §3.1 this protection exists only above count one, and in the example a faint lead grows almost fourfold per round. *Protection from knocks and honesty in doubt are bought with the same coin.*

## 4. Training data and objective

**Data.** Single recordings of the Seamless Interaction train split, both people every 100 ms, never joined. Each person in turn takes her place.

**Objective.** CCFB2's equation, unchanged:

$$
\mathcal L=\mathbb E_{(r,t,h,H,E)}\big[-\log p\big(Y^{r}_{t,h}\mid \Phi_h(s_t;\,x_{\setminus H})^{r},\ \eta_E\big)\big]
$$

(Here H is what is hidden and E the evidence behind η.) Mostly one person is hidden, sometimes both. The very next moment is among the questions. Nothing rewards holding.

**What a share means.** This is what the count settles. A part whose total is at most one can only carry *how sure*. A part whose faint leads grow carries *how much*, since a best guess never grows surer by itself. Different parts may take different meanings. Nobody chooses.

**What teaches the count.** Hide someone who leans a little, and ask later. If people like that turn out as mixed as expected, the count is one. If they turn out clearly one thing or the other, *and the lean told which*, it is above one. The two dials leave different marks: the count acts in proportion to the lead, while wear acts mostly on clear leads. So faint and clear leaders together tell them apart. The count has a first-order gradient as soon as the state leans at all, and it leans once E and D have learned from the ordinary forecast.

**What I expect.** By FC2's theorem and CCFC2's, most counts should settle near one. They rise above it only where people visibly go from faint to clear. I looked at one makeshift that could raise the count falsely, a mix of settled and unsettled people. By §3.2 the *relative* fade is (1 − a) + 4ε sinh y / y. Such a mix needs clear leads to fade relatively more slowly than faint ones, which pushes the count *below* one, not above. So growing faint leads would be better evidence about people here than a passed certificate is in FB1. Other makeshifts (too few quantities, news that arrives late) are not excluded.

**What it pays for beyond others.** Beyond a portrait: what changed in this recording. Beyond a frozen state: his acts while she is hidden. Beyond a slow graded state: acts whose effect depends on what was held (FC2's point, with the same doubt), and faint conditions that complete themselves.

**The simpler solution, and my main doubt.** One part that hears itself once does all that a best guess can do. That is FC2. Several parts earn their place only if people can be struck in one respect and mended from the others, inside a few minutes and often. If they cannot, the parts will copy each other or stand alone, and **the design collapses into FC2 with one extra number.** That number would still answer a question the round is asking.

**What would go wrong first.** Overlapping windows tell the same thing about eight times, and turn-taking will claim some parts.

**What the forecast cannot teach.** Her own row in living: it would foretell acts that come from itself (CCFC3's S1). In life only c moves; shared weights never change from material in which she acted.

**If removed (Principle 5).** With α cut to self-hearing alone, a strong act that reaches one part should leave a lasting trace in it that the other parts no longer mend.

## 5. How it differs

- **Attention.** Line (1) resembles attention with parts as queries and learned wholes as keys. But votes are added as logs of probabilities, there is no store of past moments, and what is read is written back into the state.
- **State-space models** run linearly between inputs. At count one, so does this, before it is scaled to sum to one. Above one it does not, and several places can stand under one input.
- **Memory networks** address slots. The wholes here are weights, not memories: nothing she lives through is stored in them.
- **Modern Hopfield networks** also complete a pattern from its parts by a softmax over patterns. They have no counted voices, no wear, and settle on a stored pattern by design.
- **FC2 and FB1** are its ends (§3.3). FC2's table with c-columns already contains a best guess and FB1's resting places. This design adds FB1's own movement, a forgetting theorem under any moments, and one reading that says which regime a part is in. The cost is one assignment more and three tables in place of one.
- **ED4** (two-seat, "error-correcting") corrects forecasts and not a held state, as far as its line in candidates.md shows.

**Closest relatives, plainly**
- **Leptourgos, Bouttier, Jardri and Denève (2020),** "dynamical circular inference". Their law for the log-odds is a leak built from switching rates plus aL plus input, with places splitting apart when a passes the leak. **This is my §3.2.** They treat two readings of one picture, with a few numbers fitted to behaviour.
- **Bouttier, Jardri and Denève (2024),** Circular Belief Propagation. They learn how far each message is discounted, to undo double counting, and give a spectral condition for a single resting place. This is the idea of α, for binary networks and static problems. Mooij and Kappen have the earlier condition of this kind.
- **Pooling of opinions:** logs averaged with weights summing to one are the known way to pool without distorting shared news. §3.4 is that fact plus DeGroot's averaging.
- **Taylor and Kuznetsov:** memory kept by a decoder that is itself faulty.

**What I believe is new,** after a short search: a persistent, trained state of many parts whose count of voices is learned; the exact statement that the hidden-Markov filter and FB1 are its two ends; §3.1 for changing moments and any cutting; and the breadth law of §3.6 as a property that can be read from weights. Each is a small step.

## 6. What could no training result ever show?

- **A count that changes with the moment.** α is constant. That someone counts agreement more when frightened, say, is out of reach. This is form, chosen for brevity. The moment reaches the wholes, the parts and the speeds.
- **One person moved more than the other,** or this pair unlike others. All weights are shared. FC1's numbers for the pair would belong on the partner's α, where they would mean *how much your voice counts with me*. That makes seven assignments. I claim nothing about it.
- **Anything lasting beyond c.** The Goal asks for more, and FC1's numbers would be the first step.
- **Lasting protection from knocks and honesty about doubt in the same part.** This follows from §3.1 and is not a choice.
- **Long stays.** Hours are the first minutes' rates carried on by the form.
- **An exact standstill in company.** Speeds are above zero. In an absence, σ = 0 gives one.

Needs (Principle 6) are not served here.

## 7. Open

1. Is there a common kind of moment in the recordings that strikes one part of a person and is mended from the rest?
2. Does training reach differing parts from birth, or do all six become copies?
3. The breadth law is shown for two quantities and symmetric tables only.
4. With three or more quantities and three or more parts, a narrow range exists in which faint leads fade and clear ones last. *Three parts, three quantities, equal faults:* with θ the share of the time a table copies truly, a held place needs θ²(2 + x)/(1 + 2x²) = 1 for some x > 0. This is possible from θ² ≈ 0.485, while faint leads grow only from 0.5. I do not know how wide the range is for learned tables.

## Sources

Read in part, through page summaries: [Leptourgos and others 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7769606/); [Bouttier, Jardri and Denève 2024](https://arxiv.org/abs/2403.12106). Only as abstracts or search extracts: [Mooij and Kappen](https://arxiv.org/abs/cs/0504030); [log-linear pooling](https://arxiv.org/abs/1502.04206); [Varshney on faulty decoders](https://arxiv.org/abs/0806.1215) and [an analysis of the Taylor–Kuznetsov memory](https://experts.arizona.edu/en/publications/analysis-of-taylor-kuznetsov-memory-using-one-step-majority-logic/); [Sly on the Potts model](https://arxiv.org/abs/0811.1208), for the Kesten–Stigum bound. From memory: Birkhoff's contraction of positive tables, DeGroot's averaging, modern Hopfield networks.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
