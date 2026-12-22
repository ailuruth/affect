# FG1: when

Designer FG1, round FG, 2026-12-22. New field: music, metre and playing together. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**What comes out**
- **I looked for a small state that expects a moment. The operation already has one, and I add no line.** A pool that shows nothing, and that a look sets back, is a clock.
- **Last round's change made it a sharp one.** A *place* in a pool of five cannot time anything better than to 45 % (§3.1). But the *guess* about a silent pool moves without chance, and since round FF all rates read guesses. One such pool can time to about 23 to 32 %, two to about 13 % (§3.2).
- **So FF6's "it knows what comes next but not when" needs a limit.** It holds for going *round*. It does not hold for one interval counted from something shown.
- **The same look early, on time, late or not at all can already do four different things** (§3.3), because the averaged product lets a held stage choose where a look leads.
- **Two things it cannot do:** keep a beat going through a missed one, and conclude from his silence that he is slow.
- **What it needs is a condition at birth,** not a term: his looks must unsettle her pools from the first step. Otherwise timing starts on a flat pass (§4).
- **The main doubt** is people. The one figure I found on how long smiles last asks for no more than a plain graded state.

## 1. The operation

Unchanged from the brief:

$$
\textbf{(1)}\quad u^r=g^r\odot Q^{\top}\xi^{\bar r},\qquad \Lambda^r[k,i]=e^{\,\ell_{ki}+L_{ki}\cdot u^r}\prod_q\big(M^q_{ki}\cdot c_q\big)
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t[\,\sigma\Lambda^r+h^r\mathrm{diag}(Fu^r)]}\odot\big\langle D^r_s(y^r\,|\,y^r_-)\big\rangle\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p\big(y^r\,|\,\text{shown before}\big)=\sum_s c^r(s)\,D^r_s(y^r\,|\,y^r_-),\qquad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ}
$$

**Six assignments:** u, Λ, c, z, read, s. Five are trained. *Added:* nothing. *Removed:* nothing. §3.6 weighs the one term I would have added and says why it waits.

All symbols and marks keep the brief's meaning. *Seen:* the look is heard, and ξ carries its "seen" entry. *Hidden:* that entry is 0, ⟨D⟩ is 1, and h may be 1 in recordings. *Absent:* σ is untrained.

**How a clock arises in these lines.** Take a pool whose five places all look alike in D. Let a look of the other person drive it to place 1 from wherever it is (through L). When there is no look, let it step 1 → 2 → 3 → 4 → 5 (through ℓ). Its shares then say how long ago that look was. Every other pool reads them through M.

*Nothing in the form says that a pool must do this.* Which look sets it back, how far, how fast it steps, and who reads it are all weights.

## 2. What is learned

- **State, inputs, parameters:** as in the brief. Per person there are four pools of five shares and the pair numbers in z. In living there is one place of hers in each pool.
- **What a clock uses:** in L, which looks set it back; in ℓ, its steps; in M, how its speed depends on what is held elsewhere, and what its stages do to the other pools; in D, how little it shows.
- **Which clock counts from what.** A pool in his row hears *her* looks, so it holds "how long since she last reached him". A pool in her row holds "how long since he last reached her". Each person's rates read both rows, so she can wait for an answer to a look of her own. This does not make her act news about him, and it is no new road for her act to change her: it is a guess about him, moved by what he saw.
- **His pace.** The "seen" entry of ξ is 1 all the time she is seen. If Q gives it a channel of its own, his g on that channel multiplies every step of his clock by one factor. So "he answers slowly" can be a number *about him* and be learned by living, without a new group in z. Her own pace keeps its start, as the standing rule asks.
- **At birth:** L on the looks is spread and *not* near zero. This is the only thing I ask for that the brief does not have (§4).
- **A share means** *how sure*. For a silent pool, that is how sure anyone who saw the same looks could be about its stage.

## 3. What can be shown by hand

### 3.1 Why a place cannot keep time

Suppose rates read *places*, as in FF6. Let a clock place take steps by chance, and let a second pool change once the clock has got far enough. The wait is then the time a chain with five stages takes to end. By Aldous and Shepp, the spread of such a wait, divided by its mean, is at least 1/√5 = **0.45**. Hundreds of stages would be needed for a musician's precision.

### 3.2 Why a guess can

**Claim 1.** *Let a pool be silent (all its places have the same D). Then, given what was shown, its shares move without chance.*

*Proof.* If D is equal across its places, ⟨D⟩ is too, and norm cancels it. What remains is c ← c·e^{ΔtΛ}. Λ depends on the looks and on guesses, and these are fixed by what was shown. ∎

So the shares do not step by chance, as a place does. They slide. Another pool that reads them changes at a rate that is an exact function of the time since the look.

**Claim 2.** *Write H(t) for the rate of a change, and s = 1 + d ln H/d ln t for its* **sharpness.** *One silent chain of five can give a sharpness of up to 5. Several silent pools read by the same rate add up: s = 1 + (sum of their slopes).*

*Proof.* Let the steps have speed w. The number of steps after t is a Poisson count, so the share of the last stage is P(count ≥ 4). For small wt it is (wt)⁴/24, with slope 4. The slope is never larger, since w⁴t⁴e^{−wt}/6 ≤ 4·P(count ≥ 4). The rate is a product over pools, so logarithms add, and so do slopes. ∎

If H grows as a fixed power of t, the wait follows Weibull's law with shape s. Its spread divided by its mean is about 1.28/s when s is large.

| | sharpness s | spread / mean |
|---|---|---|
| constant rate (no clock) | 1 | 1 |
| one graded state, rising from zero | up to 2 | 0.52 |
| best place in a pool of five | – | 0.45 |
| one silent chain, moderate weights | about 3.5 | about 0.32 |
| one silent chain, strong weights | about 4.2 | about 0.27 |
| the same, at the limit | 5 | 0.23 |
| two silent chains, at the limit | 9 | 0.13 |

**The price is weight, not places.** Let the change typically come at t\*, and let K be the rate it would have with the clock fully at stage 5. With two clock steps by then (wt\* = 2), K must be about 27/t\*. With one step (wt\* = 1), it must be about 230/t\*. *She acts on the thin early edge of the last share.* The limit asks for K without bound.

*Three remarks.*
- **This rests on last round's decision.** It exists because her rates read her guess and not her place. It adds no gap between forecast and life: the clock is fixed by what was shown, so CCFF3's proof that she lives what was scored (section 5 there) goes through as it stands.
- **Speed alone sets the length.** If one factor multiplies all steps and the reading rate as well, every wait is stretched and the ratio of spread to mean stays the same. In people and animals this ratio is roughly constant (Weber's law for time). Here it is allowed and not imposed.
- **A clock can be as unsure as its start.** If it is set back by a *held* thing ("since he became quiet") and not by a look, it starts as gradually as that guess rises.

### 3.3 Early, on time, late, not at all

**Early, on time, late.** While a look is there, let it open three ways out of place k, to A, B and C, equally. Let M let the clock's stages 1–2 favour A, stages 3–4 favour B, and stage 5 favour C. *Example,* one step per second:

| His look comes after | to A | to B | to C |
|---|---|---|---|
| 1 s | 0.74 | 0.25 | 0.02 |
| 3 s | 0.20 | 0.45 | 0.35 |
| 8 s | 0.00 | 0.04 | 0.96 |

It is one look, and it leads to three places. The middle window is wide. It narrows if two clocks are read, since their factors multiply.

**Not at all.** Give k a fourth way out, to E, which a look closes (L negative) and stage 5 opens. While he is seen and still, the rate to E rises with the sharpness of §3.2. *An event made of nothing happening then has its own moment.* If he is hidden, the "seen" entry is 0. L can tell the two apart, and training decides whether not seeing him counts as his not answering.

**Before it comes.** If one of her pools that show reads stages 3–4 of his clock, her face begins to move *before* his look. People do something like this: Heerey and Crossley found muscle activity in expectation of genuine smiles, but not of polite ones.

**After a look, the count need not start again.** The rates to stage 1 have a weight for each stage left. So an early look may move the clock only a little and a late one set it back fully. In tapping together, such partial correction is what people do. How much is learned.

### 3.4 What it still cannot do

- **Keep a beat.** To expect a second and a third moment with no event between, a clock must go round. There FF6's bound stands: after one full turn, at most 1 % of the swing is left in a silent pool of five under steady input. One missed beat, and the expectation is over. Whether several clocks that read each other could do better is open.
- **Conclude from silence that he is slow.** An exact listener would reason: he has not answered, so his clock is probably behind. Here clock and answer are separate pools, the tie is dropped, and his silence leaves the clock as it was. In PIPPET, the field's own model, expectation shifts the estimated phase even when no event occurs. That is the clearest thing it has and this lacks. Pace in z makes up for it slowly, over many answers.
- **Turn one and the same change round.** Time can choose *between* ways out. It cannot make a look speed up k → A when early and slow the *same* change when late, because look and stage enter as separate factors. FF6's T would lift this, and it stays in reserve.
- **Count below about a second.** ξ blurs its last 0.8 s. A quick exchange of turns falls inside that window and needs no clock.
- **Be told by words.** The *place* in a clock pool wanders by chance and nothing in the lines reads it. If words read places, she could say "that was long" while her face acts as if it were not. Where Claude is coupled to a silent pool, it should be to the guess. That coupling is not designed here.

### 3.5 What this says about draws (for FG5)

With added draws, a rate is a *sum* over voices. The slope of a sum is an average of slopes and never exceeds the largest. So with draws, however many clocks are read, s stays at 5 or below. The rate at which a voice asks also cannot depend on its stage, so an early stage cannot simply keep quiet: it must pull to some place. *The product can wait. The sum must always say something.*

### 3.6 The term I weighed and leave out

Let u fade instead of vanish: each channel keeps a trace of past looks with its own learned speed. That adds no assignment (u becomes a state) and eight numbers. Traces are not doubt, so they may stand in the exponent, where u already is.

*What it gives.* Take two channels that fade as x = e^{−wt} and x². With weights 4A and −4A the exponent is 4A(x − x²). It is 0 at once, A at x = ½, and 0 much later: an expected moment at t = ln 2/w. Its slope against ln t is 4A·wt(2x² − x), at most about **0.43 A**, near wt = 0.28.

*Why it waits.*
1. To match one silent chain's slope of 4, the height must be A ≈ 9, a factor of about 10⁴ in the rate. A chain gets most of that slope with far less.
2. The exponent is proportional to the size of the look. A faint look gives hardly any expected moment. A look of the opposite sign turns the moment into a gap. That is a law about people by form. A pool that has been set back has forgotten how large the look was.
3. A slow trace beside a quick pool is a slow graded state. It would pay for holding with something that is not held.

*In its favour:* it costs no pool and has one closed link where a clock has two. It is the first thing to try if trained pools never become clocks.

## 4. Training data and objective

**Data.** Seamless Interaction: both people in 100 ms windows, inside one recording, never joined. Waits of about one to thirty seconds occur often enough within a few minutes to be learned.

**Objective.** CCFB2's equation in the chained form, unchanged: score a window, show it, score the next. Keep one person hidden in some stretches. *Nothing rewards being on time, being answered, or expecting.*

**Why it pays for "when".** Every still window is also scored. A model whose rate has already risen loses a little in each window where nothing happens, and gains when the change comes. Together these are the ordinary likelihood of a waiting time. If people's waits have sharpness s, knowing it instead of only the mean rate is worth, per change,

> ln s + ln Γ(1 + 1/s) − 0.577·(1 − 1/s) nat.

| s | 1.5 | 2 | 3 | 5 |
|---|---|---|---|---|
| nat per change | 0.11 | 0.28 | 0.60 | 1.06 |

*Proof.* It is the cost ln(mean) + 1 of a constant rate, less the entropy of Weibull's law, 0.577(1 − 1/s) − ln s + 1. ∎ Near s = 1 it is (π²/12)(s − 1)², so it is paid by the square. This assumes that the start is seen and that nothing else foretells the moment.

**Is it paid from the first step?** Only on a condition. A clock has two closed links: a look must set the pool back, and another pool must read it. If both are near zero at birth, the pay goes by the fourth power and training starts on a flat pass. The brief starts L near zero.
*Repair, no term:* start L on the looks spread, at order one. Every pool is then unsettled by a look and slides back at its own speed. The shares already carry elapsed time, and M has a slope at the first step. This gives at most s = 2. Sharper timing then grows by putting the steps in a row, each gaining on the one before.

**The first use** is probably how long a look itself lasts. Its start and end are both seen, and it happens all the time. After that comes the wait for an answer.

**What is left once the last look, the resting face and the scene are used?** The last look says what is on the face, not since when. ξ covers 0.8 s. The scene knows how long things usually last, and not when this one began. What is left is every change whose chance depends on more than 0.8 s of waiting.

**What it pays for beyond a portrait and a slow graded state.** A portrait has no moments. A slow graded state, averaged into a rate, reaches s = 2 and no further. *So only waits more regular than about 0.52 need what I describe.* The one figure I found: backchannel smiles last 3.2 s on average, with a spread of 1.7 s. That is a ratio of 0.54, or s ≈ 1.9. It is pooled over people, which widens it, so single people may be more regular. As it stands, **a graded state would do.**

**Simpler solutions training may prefer.**
1. *Pools that each remember a little,* and no chain. That is "when" in its blurred form, and a sound result.
2. *Spending the pools elsewhere.* A clock takes one of four pools for something that shows only through others. Who is speaking comes first.
3. *A clock that shows a little.* If a stage has a look of its own, such as a smile being prepared, hearing corrects the clock. It is then no longer fixed by the time alone, but it follows *him*. This may be better than a silent one. It is the operation's version of what PIPPET does with events.

**What is left to the form for a real absence, in one sentence.** With σ at 0 all clocks stand, and she is on his return exactly as late as when he left. With any other speed, whatever she was waiting for runs out unanswered, at a pace learned in company. The recordings teach neither, and the choice is the operator's `own.time`.

**Removal (Principle 5).** Hold the shares of the silent pools at their average whenever another pool reads them. How often she changes stays the same. But a look after one second and after eight then lead to the same places, his not answering has no moment of its own, and her face no longer moves ahead of his.

## 5. What could no training result ever show, because this forbids it?

- **That his silence tells about his clock.** *Form:* ties between pools are dropped.
- **That an expected rhythm outlasts a missed beat.** *Size* for one pool, by FF6's bound.
- **That time turns what a look does to one and the same change.** *Law,* with T in reserve.
- **That she herself becomes quicker or more patient by living.** The standing rule.
- **That the times of her unseen inner changes can be regular beyond the forecast.** *Form:* only what was shown starts a sharp clock.
- **That something shorter than 0.8 s is timed.** ξ's window is now the one length of time in the operation that we set. Since pools can hold what has passed, it could be shortened towards the newest look alone. I do not decide this.

*Not forbidden, and not favoured:* that late is bad, or that on time is good. A, B, C and E are places without names.

## 6. How it differs

- **Attention** can weigh stored moments by their age if it is given their positions. That is being told the time. Here nothing is told, and the state carries it.
- **State-space models** are the honest rivals. A bank of fading traces with a nonlinear reading (Shankar and Howard's scale-invariant memory is the clean case) can express any interval. What they lack: the start and speed of the count do not depend on what is held, unless they are gated, and there is no doubt about a person that the count belongs to.
- **Memory networks** store what happened and need a stamp to know when.
- **Models with explicit stay lengths** (hidden semi-Markov models) are given a counter by rule. The brief forbids that, and it is not needed.
- **The neural Hawkes process** (Mei and Eisner) lets a fading state set the rates of events, and it scores waiting as §4 does. It needs named events. Here there are only looks.
- **FB3 and FC3** in this search built a course clock with its own lines. Here a clock is one use of a pool.
- **Plainly:** a large gated network can imitate all of this.

**The closest relative is from the study of timing.** In Machado's *Learning to Time*, an event starts a wave of activation through a row of states, each state's activation follows a Poisson count, and learned links from the states to an act give its strength. A silent chain read through M is that model, reached from another side. It should be named wherever this is used. The differences: several rows multiply, what is held can change their speed, and the wave is a guess that forecasts another person.

**What may be new,** in small steps: that a trained guess becomes a sharp clock as soon as rates read guesses instead of places; that sharpness adds over parts in a product and not in a sum; and the comparison with a fading trace.

## 7. Open

1. Are people's waits, within one person and one recording, more regular than 0.52? If not, no trained pool will become a chain, and "when" stays blurred. **This is the main doubt.**
2. Can the strong readings of §3.2 be learned without making the guess wrongly firm elsewhere? They are large factors, and CCFF1's worry about the product applies to them.
3. Claim 2's limit is shown for a chain of equal steps. I have not shown that no other five-place table exceeds a slope of 4.
4. How far does a clock lose its sharpness when it also shows, since each look it hears then jostles it?

## Sources

**In the repository, in full:** the common instructions, the FG brief, problem-core-operation.md, Report 157, the three critiques of round FF, FF6, FB3, FC3. **In part:** brief.md (Goal, Principles, foundations section), CCFB2 (§1.2 to the start of §2), CCFD2 (§2.0), CCFE2 (§2.0), seamless-interaction.md. **Not read:** FF1 to FF5 except through the critics; the other files of this round.

**On the web, read in part through an extraction tool:** [a review of timing models that describes Learning to Time](https://pmc.ncbi.nlm.nih.gov/articles/PMC2771665) (about half; it also reports data against that model); [the press release on Heerey and Crossley 2013](https://www.psychologicalscience.org/news/releases/people-anticipate-others-genuine-smiles-but-not-polite-smiles.html), not the paper.

**Abstracts or search extracts only:** [Cannon 2021, PIPPET](https://dspace.mit.edu/handle/1721.1/132791), whose full text I could not open; [Aldous and Shepp's result, through O'Cinneide](https://projecteuclid.org/euclid.aoap/1177005935); [Konvalinka and others 2010, playing together as mutual following](https://orbit.dtu.dk/en/publications/follow-you-follow-me-continuous-mutual-prediction-and-adaptation-/); [scale-invariant memory](https://ar5iv.labs.arxiv.org/html/1712.07165); [neural Hawkes process](https://arxiv.org/abs/1612.09328); [the backchannel smile durations](https://arxiv.org/abs/2402.08837), whose definition of a smile's length I did not check.

**From memory:** Weber's law for time, partial correction in tapping, Weibull's formulas. One search per topic, so "may be new" is weak.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
