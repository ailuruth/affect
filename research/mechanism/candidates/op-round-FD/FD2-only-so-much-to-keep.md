# FD2: only so much to keep

Designer FD2, round FD, 2026-12-22. New field: limited memory, rate and distortion, efficient coding.

**The idea.** Every state so far is a row of exact fractions, and exact fractions can carry any amount of the past. Suppose instead that only so much can be carried from one moment to the next. Then the state cannot be a row of fractions. It must be *somewhere*: at one of a few places. Which places there are, and how many are used, follows from what they are worth in foretelling.

**What came out, in four sentences.**
1. If the limit is to hold however finely time is cut, separate places are not merely the best use of it; they are the *only* one (§3.1).
2. The movement is then FC2's table, lived as one course instead of an average over courses. That part is FC2 in other words.
3. The limit adds three things: a count of places that is learned, a reason to ignore many small contrary signs, and a hold that is kept whole and then let go whole.
4. **A forecast can never choose the limit.** It can only choose how to spend it (§3.2).

## 1. The operation

For each person r, with r̄ the other. A pool is a set of places; k and i are two places of one pool.

$$
\textbf{(1) rates}\qquad \Lambda^r[k,i]=(\pi^r_i)^{\gamma}\,\exp\big(v_i\cdot F_k\,\chi^r\big)\ \ (k\neq i),\qquad \chi^r=\big(1,\ \omega^r,\ \xi^r,\ \omega^{\bar r},\ \xi^{\bar r},\ z^r,\ z^{\bar r}\big)
$$

$$
\textbf{(2) place}\qquad z^r\ \sim\ z^r\,e^{\sigma\Delta t\,\Lambda^r},\qquad n^r\leftarrow n^r+[\omega^r{=}\text{seen}]\,\sigma\Delta t\,z^r,\qquad \pi^r=n^r/|n^r|
$$

$$
\textbf{(3) read}\qquad p(Y^r)=D(z^r,\eta^r)
$$

**Seven assignments:** χ, rates, their diagonal (it makes each row sum to zero), place, n, π, read. FC2 has five by the same count.

z^r marks one place in each pool. So z^r e^{σΔtΛ} is one row of a table: the chances of where she is next. "∼" means that **one place is drawn and only that place is carried on.**

**The three marks.** ω is *seen*, *hidden* or *absent*, one mark per person.

| | ξ | n counts | σ (does the clock run?) |
|---|---|---|---|
| seen | what r shows | yes | 1 |
| hidden | 0 | no | 1 |
| absent | 0 | no | σ_a, untrained |

**In words.** From where she is (F_k), what is happening (χ) forms a question. Every other place answers it (v_i). Places that this person has often been in answer a little more readily (π^γ). Then she moves, or more often stays. It is attention from the place one is in to the places one could be in, answered as a rate.

**What a share means here: neither *how sure* nor *how much*, but *which*.** She is at a place. The chances in line (2) are not known to her and are not carried. How sure to be is learned in the read of each place, so nothing grows surer by itself.

## 2. What is learned

- **State.** Per person, one place in each of a few pools. More pools and more places are offered than are expected to be used, for example six pools of twelve.
- **Lasting numbers.** n^r: how long this person has been in each place. It starts from a learned n⁰, not from zero. The rates read π as it stood *when the two last parted*. Otherwise the tally would become an uncounted memory of the last minutes.
- **Input.** ξ: a learned summary of the last 0.8 s of face, head and voice.
- **v_i,** a vector for each place; **F_k,** a matrix for each place; **γ,** one number per pool, of any sign; **D,** the read; **η,** what is known already (§4).
- Both rows use the same weights (Principle 3).
- **At birth** the entries of F_k for places are zero. The vectors that D gives to places start different from each other, so the first gradient reaches the rates.

## 3. What can be shown by hand

### 3.1 When are separate places the best use of a limit?

Let z_t be everything carried, and let R (in nats) limit what one moment can tell the next: I(z_t ; z_{t+Δ}) ≤ R. Assume that the state does not jump at every instant (its paths are continuous from the right).

**Claim 1.** The limit holds for every Δ, however small, *if and only if* the state has at most countably many places and the entropy of their use is at most R.

*Proof.* As Δ shrinks, the pair (z_t, z_{t+Δ}) tends in law to (z_t, z_t). Mutual information can only fall in such a limit, never rise. So I(z_t ; z_t) ≤ R. That quantity is the entropy H(z_t) if the state has countably many places, and infinite otherwise. Conversely I(z_t ; z_{t+Δ}) ≤ H(z_t) always. ∎

So with a limit of R she uses about e^R places. Shares that are jostled a little do not escape this. Over a gap Δ jostling limits what is carried, but the limit rises without end as Δ shrinks.

**Suppose the limit is checked only once per gap.** Then a graded state is allowed, and here the common belief "few places are best" is *false* at first. Take one quantity spread like a bell curve, a limit of ln 4 per gap, and squared error.
- *Graded:* after n gaps the error is 1 − (1 − 1/16)ⁿ. That is 0.063, then 0.121, and 0.475 after ten.
- *Four places:* the best four give 0.1175. Their entropy is 1.32, below ln 4 = 1.39. If nothing pushes, the place can be passed on without loss, so the error stays 0.1175.

**Shades win once; places win from the second gap on.** The gain comes from passing things on, not from storing them.

**Claim 2.** Under a limit per gap, whatever is *never* lost can have only countably many values, with entropy at most R. *Proof.* If f(z_t) = g(z_{t+Δ}) always, then H(f) = I(f ; g) ≤ I(z_t ; z_{t+Δ}) ≤ R. ∎ What lasts must be a place. A shade can only be passing.

### 3.2 What sets the limit, and could training choose it?

**Not the forecast.** A larger memory can always do what a smaller one does. So the best forecast never gets worse with more memory, and training would take all it is offered. Averaging over courses inside the logarithm would also undo the limit: what is then carried is the whole row of chances, which is FC2's best guess.

**So there must be a price, in the same currency.** The forecast is counted in nats. Being at place i costs −ln π_i nats to say. The objective (§4) charges ν times this *once per question about later*, not per step, so cutting time finer changes nothing.
- On average the cost is at least the entropy of use, which is the quantity of Claim 1.
- **ν is a choice of ours.** It has a plain meaning. With ν = 1, a state must save on one question as much as it costs to name. With ν = 1/m, it is meant to serve m questions.
- Recordings kept aside could choose ν. That would say how much the recordings can teach, not how much a person can hold.
- The price asks *where* she is, never whether she stays or moves. It is no reward for holding. It does favour the usual (§6).

### 3.3 How many places, then?

**A place is earned by being telling, not by being frequent.** Let a condition take up a small share p of the time, and let G be what knowing it saves per question. A place of its own saves about pG. It costs ν[p ln(1/p) + p], to first order in p. So it is kept if

> G > ν(1 + ln(1/p)).

*Example.* At ν = 0.1, a condition present 1% of the time needs G > 0.56 nat; one present a hundred times less needs 1.02. Rarity matters only through its logarithm.

**Pools are not chosen either.** A pool that tells nothing costs least when always at one place, and then costs nothing. Two pools that say the same thing pay twice, since Σ H(z_g) − H(all z) is exactly their redundancy. So the price pushes pools towards saying different things. This is the *opposite* of FD1's many parts that agree. Both can be right: FD1 has unsteady parts, and here a place is passed on without error.

### 3.4 Many small contrary signs leave no trace

CCFC2 found that in a best guess, small contrary signs still add up. With limited memory they need not.

At place k the best forecaster's lead for one condition is some number ℓ. A contrary sign of strength e leaves ℓ − e. If e < ℓ, the best of the two places is still k. Being at k again means being at ℓ again, so the sign is gone.

**A case that agrees with itself.** Two conditions change unseen with chance 0.01 per step. One step in ten brings a strong sign (odds 9 : 1), the others a weak one (odds 2 : 1). She has two places and goes where the last strong sign pointed. The chance that the last strong sign is still right is (1 + q)/2, with

> q = 0.8 × 0.1/(1 − 0.9 × 0.98) = 0.678.

Before the next sign this gives a lead of 1.60. A weak contrary sign (0.69) is ignored each time, however many come. One strong sign (2.20) moves her at once. The rule makes the leads, and the leads justify the rule. ∎

*Limits.* This shows that the rule is best at each step given what the two places mean, not best among all rules of this size. For a related case (two conditions that never change), Hellman and Cover's near-optimal machine moves only on the most telling signs and leaves an end place only by small chance. More places allow in-between ones, and adding up small signs is then possible, at a price.

So small knocks and one large knock differ **without strength.** Nothing feeds on its own certainty. The state is too small to keep account.

### 3.5 Held whole, let go whole

A place cannot know how long it has been held. In a steady hidden stretch, a fixed rule would leave at once or never. **Chance is what a small memory has in place of a clock.**

Let her enter a place when a condition is certain. It changes unseen at rate μ each way. Questions come after a mean time of 1/κ. She may let go, at rate λ, to a place that claims nothing. Write s = κ + λ. Over the time spent in the place, the average correlation with the truth is ζ = s/(s + 2μ). The gain is κ I(ζ)/s, where I(ζ) = ln 2 − H₂((1 + ζ)/2), and H₂ is the entropy of a two-way chance. With x = s/2μ, I/x is 0.131 at x = 1, 1.1 and 1.2, and smaller far away on both sides. So

> **best rate of letting go: λ ≈ 2.2 μ − κ, or never, if questions come sooner than that.**

*Example:* at κ = μ/5, never letting go earns about a third of this (0.041 against 0.131). ∎

FC2's guess fades gradually at 2μ. Here each single course stays whole and ends at once. Only the average over many courses fades. Holding, firm and without strength, is therefore something the *forecast* pays for, once memory is small. The rent of the two places shifts λ further; I leave that out.

### 3.6 Places that belong to a person

In the known solution of the coding problem, a place is chosen in proportion to (how much it is used) × (how well it fits), and use is counted from the choices. Line (2) lets living do that counting: n is use, and π^γ puts it into the rates.

Take two places with rates π_i^γ times fixed parts, whose bias is b in log odds. The long-run use then has log odds γy + b, where y is the log odds of the tally. It rests at

> y = b/(1 − γ).

- **γ < 1:** a habit enlarges a person's leaning by 1/(1 − γ). One rest.
- **γ = 1,** the coding solution: with b = 0 every division rests, and early luck is never corrected.
- **γ > 1:** one place takes all.

Training chooses γ from people's other recordings. The tally needs no order, so it can be filled from undated recordings. It also counts places that hold by themselves, so it can learn "he is usually like this", which FC4's table could not.

## 4. Training data and objective

**Data.** The Seamless Interaction train split, both people every 100 ms, single recordings, never joined in time. Each person in turn takes her place. Mostly one person is hidden.

**Objective.** CCFB2's equation, with the price in it:

$$
\mathcal L=\mathbb E_{(r,t,h,H,E)}\ \mathbb E_{z\sim\Phi_h}\Big[-\log D\big(z^r,\eta_E\big)(Y^r_{t,h})\;-\;\nu\,\log\pi^r(z^r)\Big]
$$

Φ_h is lines (1) and (2) run for a time h with H hidden. In the price, log π^r is summed over pools. The average over courses stands **outside** the logarithm: one course is all she has. The read is not told h. π^r and η_E come from r's other recordings, or others on the same prompt.

**Why training would lead there**
- *Places that mean something:* a drawn place is scored alone, so its read must be right for the moments spent there.
- *Moves:* his visible acts while she is hidden, as in FC2.
- *Letting go:* questions at different h, with h withheld (§3.5).
- *Few places:* only the price.

**How the gradient passes a draw.** While pools do not read each other's places, which is so at birth, the average over courses can be taken exactly, by carrying the row of chances *as a calculation in training only*. Once they do, courses must be drawn and the gradient is unbiased but noisy. What is held in one pool and changes another is therefore learned last.

**What it pays for beyond others**
- *Beyond a portrait or a frozen state:* what his acts do to her while hidden.
- *Beyond a slow graded state:* strings of acts whose effect turns round with what is held.
- *Beyond FC2: nothing.* FC2 may keep the whole row and forecasts at least as well. **The recordings do not ask for the limit. We do.** This is the main doubt.

**What would go wrong first.** At birth places say little and cost something, so all may collapse into one. The price must therefore start near zero and rise. A place that loses all visitors may not come back.

## 5. When she lives by it

- **A guess of 60/40 needs no extra step to become an act.** She is at one place and acts from there.
- **She can be wrong about him and not know it.** Her picture of him is also one place, with its doubt only in the read. One could run the same table drawn for her own row and averaged for his: she *is* somewhere, and about him she *guesses*. I think this is the better way to live by it, but then the limit covers her alone.
- **Her own row is not taught by living** (CCFC3's S1). It foretells her own acts. Her tally moves with her own luck, held in only as far as γ < 1.
- In living only z and n move. The shared weights never change from material in which she acted.
- **A real absence.** σ_a is untrained and belongs to `own.time`. The form leaves only this: on return a place stands whole or has been let go whole, never half faded, and minute-long rates would have emptied most places overnight.

*If the limit is removed* (rows averaged, no price), she should again add up small contrary signs, and fade by degrees rather than let go.

## 6. What could no training result ever show?

- **That memory is limited, or how much.** ν is ours, and so is the draw.
- **A fine shade that lasts.** Shades live in the moment's input, or in combinations of a few places. Claim 1 makes this unavoidable for any strict limit. *This is the real price of the idea.*
- **That holding something unusual costs no more than holding something usual.** The price says it does. It acts only in training, through ν, and γ is free to counter it.
- **What tells and what changes, as two things.** Both only move her. FC2 separates them; this gives that up, and with it CCFC3's objection to those names.
- **Doubt that spans pools.** It could only be a place of its own.
- **That one person is moved more than the other by the same act,** beyond how readily each goes to a place. n is about places, not about influence. I claim no more.
- **One event that settles something.** n is a sum (FD3's subject).

## 7. How it differs

- **Attention** weighs stored moments and returns a mixture. Here nothing is stored, the question comes from the place one is in, and the answer is one place.
- **State-space models** carry real numbers, whose content no one counts. A diagonal one can filter out small pushes at its input. What it cannot do is let the size that counts as small depend on what is held; here it does (e < ℓ).
- **Memory networks** address many slots. This has one occupied place per pool.
- **FC2.** Same table, factored through places. With averaging, no price and γ = 0 it *is* FC2 without FC2's separate telling. Gained: the count of places, §3.4, §3.5, a state that is somewhere. Lost: the exact best guess, and some forecast.
- **CCFC2's "second way"** also has single courses, but averages inside the logarithm, so many courses are remembered. In FB1's movement it lets a share mean "how much". This cannot.
- **A holding promise carries over.** If R_k is the highest rate of leaving k, the chance of still being there after T is at least e^{−R_kT}, for any cutting. Independence from cutting is otherwise exact only while the inputs, including the other places read, stand still.

**Close relatives, plainly**
- **DreamerV2** (Hafner and others) carries sampled categories with a cost against a learned prior. As I understand it, it also has an ordinary recurrent state beside them, so memory is not limited there, and the cost is on what is *taken in*, not on what is *kept*.
- **Brand's entropic estimator** (1998) trims surplus states of a hidden Markov model by an entropy cost on parameters. Mine is on use.
- **The information bottleneck** applied to prediction (Still; Tishby and others) is the parent of the trade in §4.
- **Lai and Gershman:** choice under a limit is a softmax with the log of past use added. That is π^γ at γ = 1.
- **DA4** in this search priced what is *read* at a moment. This prices what is *carried*.
- **Rose (1994):** for squared error, optimal codes are discrete once the limit is tight enough, and the bell curve is the exception. §3.1 agrees.

**What I believe is new,** after a short search: Claim 1 as a reason for places in a trained state (its proof is elementary and may be known); the price per question, which does not depend on cutting; §3.5; and the tally by which living goes on with the coding. The ingredients are all known.

## 8. Open

1. Is a limited memory something we want in her, although no recording asks for it? §3.4 and §3.5 are the case for it; lost shades are the case against.
2. Is the rule of §3.4 best among all two-place rules when conditions change?
3. Do few places survive the birth, or collapse to one?
4. Is γ paid at all, once η already knows the person?

## Sources

Read only as abstracts, search extracts or summaries: [Rose 1994](https://scilit.com/publications/18e973f38983a23ef8e704da6eb5292d); [Hellman and Cover 1970](https://projecteuclid.org/journals/annals-of-mathematical-statistics/volume-41/issue-3/Learning-with-Finite-Memory/10.1214/aoms/1177696958.full), whose machine I know through extracts of a [survey on inference with limited memory](https://arxiv.org/pdf/2312.15225); [Still 2014](https://dblp.uni-trier.de/rec/journals/entropy/Still14.html); [Brand 1998](https://papers.nips.cc/paper_files/paper/1998/hash/3fb451ca2e89b3a13095b059d8705b15-Abstract.html); [Hafner and others, DreamerV2](https://arxiv.org/pdf/2010.02193). Lai and Gershman 2024 through this repository's note. From memory: the lower semicontinuity of mutual information, the Blahut–Arimoto solution, the best four places for a bell curve (the error and entropy were rechecked by hand).

A search on information passed along chains of limited links found nothing on Claims 1 and 2. That is weak evidence of novelty.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
