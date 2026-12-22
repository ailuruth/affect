# FD6: a state that is somewhere

Designer FD6, round FD, 2026-12-22. Builds on FB1's movement, FC6's product, FC1's numbers for the pair, CCFC1's join, and the "second way" in CCFC2 §1.4.

**The idea.** A share says *how much* of something a person holds. It never says how sure anyone is. Doubt is kept elsewhere: the same person is run forward several times, each time jostled differently, and doubt is how far these *courses* lie apart. Each course is somewhere. When she lives, there is one course, and it is her.

**What comes out**
- Strength and honest doubt no longer compete. A strong course with rare crossings gives the *right* fading guess, which FB1's form could not (§3.1).
- **The objective has to change.** Asked about one later moment, a forecast pays almost nothing for courses. Asked about several moments *of the same course*, it pays 28 times as much in the example, and from birth (§3.2).
- Strength is then paid where someone who has just changed is soon as settled as someone who has been there long. One slow pool without strength cannot do this. **Two slow pools in a row nearly can** (§3.3). So strength is the shortest way, not the only one.
- "She never leaves" becomes "she stays about this long", for any cutting of time (§3.4).

## 1. The operation

For each person r, with r̄ the other:

$$
\textbf{(1) pull}\qquad m^r=b_{\omega^r}+B\,x^r+W\,c^r+P\big((L^{\top}c^r)\odot a^r\odot Q^{\top}[x^{\bar r};c^{\bar r}]\big),\qquad a^r=z^r_{1:8}/z^r_9
$$

$$
\textbf{(2) state}\qquad c^r\leftarrow\mathrm{softmax}\big(e^{-\rho^r}\log c^r+(1-e^{-\rho^r})\,m^r+\sqrt{1-e^{-2\rho^r}}\;S_{\omega^r}\varepsilon^r\big),\quad \rho^r=\sigma^r\Delta t\,[u_{\omega^r}+U\chi(x^r,x^{\bar r})]_+,\quad z^r\leftarrow z^r+v\,\Delta t\,\psi(x^r,c^r,c^{\bar r})
$$

$$
\textbf{(3) read}\qquad p\big(Y^r_1,\dots,Y^r_n\big)=\mathbb E_{\varepsilon}\Big[\prod_{j}D\big(Y^r_j\,;\,c^r_{t_j},\,\eta^r\big)\Big]
$$

**Seven assignments,** counting the draw ε (standard normal): pull, a, draw, state, clock, z, read. CCFC1's join also has seven: its key k is written into line (1), and the draw takes its place. FB1 has four.

**The marks.** ω^r is *seen*, *hidden* or *absent*, for each person separately. x^r is zero unless r is seen. σ is 1 in company, seen or hidden, and untrained when the two are apart. v is 1 only while both are seen. When he is away his row is absent; hers may stay seen.

**In words.** A person's state is a softmax that takes time, listens to itself, and is jostled a little on the way. Two people pull each other, by amounts that depend on what each holds (L) and on who these two are (a).

**Why the jostling has this form.** The factor √(1 − e^{−2ρ}) makes it belong to own time and not to steps. For a given pull, one step of length ρ and many steps adding up to ρ give the same law of courses, which is CCFC2's demand. Where the clock stands, chance stands too, and everything stays exactly. CCFC2 proposed a *bounded* jostling. That needs either a memory of the last draw or a result that depends on the step. I give up the bound, and with it the word "never".

## 2. What is learned

- **State.** c: two rows of 4 pools of 5 shares. z: nine numbers per row, the only lasting thing. A *course* is one run of both rows.
- **Input.** x^r: 32 numbers from r's last 0.8 s of face, head and voice.
- **One law for both rows:** B (20 × 32), W (20 × 20), P (20 × 8), L (20 × 8), Q (52 × 8), U with a small map χ, ψ with a positive ninth output, and D.
- **Per mark:** a leaning b, a speed per pool u, and the jostling S, a 5 × 5 block for each pool. All signs are free. The clock hears both people, so slowness is not forbidden and strength is not forced (CCFC3's S3).
- **D is plain:** one single-peaked distribution per piece, its centre linear in c. A read with several peaks could hold the doubt itself, and the courses would earn nothing.
- **a** is an average of bounded values (CCFC1's repair).
- **At birth:** W = 0 and P = 0. L, Q and a's start are of order one. Clocks are spread from a second to a few minutes. S starts positive, because at zero its slope is zero (§3.2).

**What the jostling is.** While r is seen, S stands for what moves r but does not show. While r is hidden, it also stands for everything r is doing unseen. Hence one S per mark.

## 3. What can be shown by hand

For two quantities of one pool, y is the lead in log share, w its own strength, s the size of the jostling of y, and time is own time:

> dy = (w tanh(y/2) + push − y) dt + √2 s dB.  (★)

### 3.1 The guess stays honest while the person is firm

**The guess never grows surer.** Let two different pasts give two laws of courses. In a hidden stretch both pass through the same chances of moving, so the total difference between them never grows, for any W. This is CCFC2's A. It binds the *spread*. The single course may deepen its leaning. ∎

**Strong courses give the right fading.** Let w > 2 and s be small. A course sits near one of two clear places and crosses at a rare rate λ each way. The share p of courses on one side then obeys p′ = λ(1 − 2p). In log odds this is −2λ sinh(·), the best guess of CCFB2. FB1 misses this fade by a factor of eleven in CCFC2's example, and grows strength to make up for it. Here that reason is gone.

*What a passing certificate now means:* the model's *course* commits itself. That is evidence about people only if S has not shrunk to zero. If it has, this is FB1 again and CCFC2's objection returns in full. **W and S must be read together.**

### 3.2 One question cannot see a course; several can

Suppose r is in one of two conditions, evenly likely as far as anyone knows. Each piece of behaviour then has its centre at +g or −g, with scatter τ. Let ϱ = g²/(g² + τ²), which is the correlation between two pieces of the same person.

Compare the true law with the best *single* course and a plain read.
- **One later piece.** The single course answers with one broad peak. If the peaks overlap, it loses only about ϱ⁴/12. (The loss is the squared excess kurtosis, (−2ϱ²)², over 48.)
- **Two pieces.** The single course must treat them as unrelated. It loses *at least* −½ ln(1 − ϱ²). *Proof.* The loss is the distance from the truth to a normal law with the same covariance, plus the distance from that law to the product of its margins. The second is −½ ln(1 − ϱ²). ∎

| g/τ | one piece, nats | two pieces, nats |
|---|---|---|
| ½ | 0.00013 | at least 0.020 |
| 1 | about 0.005 | at least 0.14 |
| 2 | at least 0.11 | at least 0.51 |

**From birth.** Let the courses be shifted by a small random amount that moves the centres of pieces 1 and 2 by δ₁ and δ₂. Expand the log of the average to second order. If the read's scatter is already fitted, each piece's own terms cancel, and what is left is

> gain ≈ Cov(δ₁, δ₂) · E[r₁r₂]/τ⁴, with r the part of a piece that the state did not foresee.

So **the jostling is paid at birth for what two moments of the same person share beyond the forecast, and for nothing else.** With one piece the gain is zero at this order. ∎ The gain goes with s², so its slope in s vanishes at s = 0. Hence the positive start.

CCFC2's second way asked about one half-minute. That is nearly blind to the difference this design rests on. This is my main change to it.

### 3.3 When is strength truly paid?

**At first, strength and slowness are the same thing.** For faint leanings, w tanh(y/2) ≈ wy/2. Then (★) with strength w and clock ρ is *exactly* a pool without strength, with clock ρ(1 − w/2), jostling s/√(1 − w/2) and an input louder by 1/(1 − w/2). No forecast can tell them apart, and the birth clocks decide which is found. The difference starts with the next term, −wy³/24, so only where leanings have become clear. ∎

**A slow, loudly jostled pool is the real rival.** The softmax pushes its shares to the edges, so it too looks like someone who is in one condition or the other. Here is what it cannot do.

**Claim.** Take one pool of two quantities with w = 0, hidden, with no lean, at any clock and any loudness. Look at three moments with equal gaps. *Among courses that changed sides between the first two, at most √½ ≈ 71 % are on the same side at the third.*

*Proof.* y is a stationary normal process with correlation q over one gap and q² over two. The chance that all three signs agree is ¼ + (2 arcsin q + arcsin q²)/2π, and that two neighbours agree is ½ + (arcsin q)/π. This gives

> R = arccos(q²) / (2 arccos q).

With θ = arccos q, let f = cos²θ − cos(√2θ). Then f″ + 2f = 1 − cos 2θ ≥ 0 and f(0) = f′(0) = 0. So f ≥ 0 for θ ≤ π/2, which says arccos(q²) ≤ √2 θ. ∎

A person whose changes come at a constant rate λ gives ½(1 + e^{−2λ·gap}), whatever came before: 95 % at λ·gap = 0.05. Holding 71 % for true against 95 % costs about 0.19 nats per unseen change, if the sides show plainly. A strong pool gets this right, because a course that has crossed runs down into the new place within a few natural times.

**How far this goes.** It is about *one* pool. If a second slow pool pushes the first, the first moves smoothly and carries a direction. Then the correlation falls as 1 − κ over one short gap and 1 − 4κ over two, and R tends to 1. Likewise, a pool that lets only large acts through, placed before a slow one, imitates §3.4's defence against small pushes. So nothing in the forecast *demands* strength. With four pools per person it is the shortest way, and training may still find the longer one.

**Strength is paid, then, when all of these hold:**
1. the conditions differ clearly in several pieces of behaviour (ϱ not small);
2. people change *inside* the stretch asked about, and are soon as settled in the new condition as in the old;
3. pools are scarce.

If 1 fails, one graded course is enough. If 2 fails, slow and loud is enough. This replaces CCFC2's three conditions. "Seldom in between" and "long stays" are met by the slow, loud pool as well.

### 3.4 How long she stays, and what a push does

Take a region certified in FB1's or FC1's way with room to spare: *inside it, every pull lead is at least a + d, and leaving means that some lead falls below a.* Let s_i be the jostling of lead i.

**Claim.** From a start with all leads at a + d or more, the chance that she has left after own time T is at most

> Σ_i T / Θ(d/s_i), Θ(q) = ∫₀^q e^{v²/2} ∫₀^v e^{−x²/2} dx dv,

*for any W, any input within the bound, any clocks and any cutting of time.*

*Proof.* While she is inside, line (2) moves each lead as the process dy = (M − y)dt + √2 s_i dB with M ≥ a + d would over the same own time. With the same draws, y therefore stays above the process z with M = a + d that is also held down at a + d from above. So she cannot leave before some z_i has fallen by d. Θ(q) is the mean time z needs for this. With f the solution of s²f″ − zf′ = 1/Θ, f′(0) = f(0) = 0 (z measured from a + d), we have f ≥ 0 and f(−d) = 1, and f(z_t) − t/Θ is a fair game. So the chance of a fall within T is at most T/Θ. Add over the leads. Each step's clock is fixed before its draw, so the clocks do not matter, and looking only at the ends of steps can only miss falls. ∎

Θ is about 43, 1,000 and 70,000 natural times at d/s = 3, 4 and 5.

**A stay grows as the exponential of (room/jostling)².** For one pool at w = 4, whose places are at 98 % and 2 %, the known small-noise formula gives a mean stay of 6.9·e^{2.61/s²} natural times. At one second per natural time:

| s | 0.8 | 0.7 | 0.6 |
|---|---|---|---|
| mean stay | 7 min | 24 min | 2.7 h |

So long stays are cheap in the weights. But recordings of three to five minutes hardly separate the last two. *Training teaches how readily conditions end within minutes. Hours are form.*

**Small spaced pushes do not add up.** Let an act lower the pull lead for a while, so that the lead is δ lower at its end. Acts that end at least u of own time apart lower the lead together by at most δ/(1 − e^{−u}), however many there are. The claim above holds with this taken off d. ∎ At u = 2 that is 1.16δ for ten acts or for a thousand. Bunched acts do add up, and one act larger than the room carries her across. For small jostling, a push p on the lead multiplies the rate of leaving by about e^{p·y*/s²}, with y* the resting lead: CCFC2's "rates that rise steeply with the push", found here and not written in. FC2's table (without its c-columns) gives ten acts the same effect spaced or bunched.

### 3.5 Doubt that two pools share

Let two pools support each other: both up, or both down, and nobody knows which. Half the courses are one way and half the other. FC2's shares are ½ and ½ in each pool, which its read must take as four equal cases. If the pieces show both pools plainly, that costs ln 2 ≈ 0.69 nats each time. (FC2 can spend a further pool on *which*.) Here it costs nothing extra, for any number of pools and across the two people.

## 4. Training data and objective

**Data.** The Seamless Interaction train split, both people every 100 ms, single uncut recordings, never joined in time. z starts from the pair's other recordings in the session, as in FC1.

**Objective.** CCFB2's equation with one change: several pieces of the *same course* stand inside the logarithm.

$$
\mathcal L=\mathbb E_{(r,\,t_1<\dots<t_n,\,H,\,E)}\Big[-\log\frac1K\sum_{k=1}^{K}\prod_{j=1}^{n}D\big(Y^r_{j};\,c^{r,k}_{t_j},\,\eta_E\big)\Big]
$$

The K courses see the same visible behaviour and differ in their draws. Mostly one person is hidden, sometimes both or nobody. The pieces do not overlap. They range from the very next moment to a later half-minute, with gaps from seconds to a minute. The read is not told the times.

**What it pays for**
- *Beyond a portrait:* η_E has the portrait. What η_E misses about someone will also look like a lasting condition, since it too is shared by all pieces. So where E is empty, the case must not teach W and S.
- *Beyond a frozen state:* what the visible person does meanwhile, and changes between the pieces.
- *Beyond a slow graded state:* only §3.3 and §3.5.

**Is strength reached from birth?** Step by step:
1. B and D learn from the ordinary forecast.
2. S is paid through what pieces share (first order in s²). P is paid through the visible person (first order).
3. W has a first-order gradient once courses lean. At first it only does what a slower clock does.
4. Past that, the way is smooth. In FB1 a second resting place appears at a sharp threshold. Here the law of the courses changes smoothly in w, since its resting law is proportional to e^{−U(y)/s²} and U is smooth in w. *There is no jump to get over.*

What I cannot show is that training takes step 4 and not the slow, loud pool, which is just as near. If most clocks are born slow, the slow one will probably win. **Reached is possible, not assured.**

**Three costs in training**
- *Too few courses.* With finite K the loss is too high by about Var/(2K), where Var is the spread of the courses' scores relative to their mean. That punishes courses for differing and pushes S down. If the pieces tell I nats about the course, about e^I courses are needed. So few pieces, perhaps two to four.
- *Rare crossings teach little.* A stay's length is learned only from courses that come near the border. FC2 learns the same length directly from a count of endings.
- *No reweighing.* Behaviour moves each course, but does not make wrong courses count less. Ten faint signs, spaced out, should add up for a guess (CCFC2). A strong course ignores them. A second, slower pool can gather them, or B can be loud. Weights on the courses, as in EU5, would mend it, but in living there is only one course and nothing to weigh.

## 5. When she lives by it

One course runs: her row and her picture of him. Her next act comes from D at the next moment, and she hears herself.
- **She needs no step from "60/40" to an act.** She is already somewhere.
- **What she does not show, she can keep.** In FC2 a condition that shows in nothing fades at its rate (CCFC3). Here it stands until it is jostled out or pushed out.
- **The price: she takes him to be somewhere too.** She can be wrong about him without doubting it, until he shows otherwise. One law for both rows makes her as firm in her picture of him as in herself.
- Only c and z move in living. Shared weights never change from material in which she acted, and the forecast never trains, chooses or times her acts through his response. Her own row is not taught by living (CCFC3's S1): it foretells acts that come from itself.

**For a real absence, in one sentence:** σ, and for a person marked absent also b, u and S, are untrained, so whether and how far she moves is the operator's `own.time`; the form gives only that at σ = 0 everything stands exactly, while if time runs she may have crossed by chance and *not* have faded.

## 6. Simpler than FD5, or only longer?

FD5 was not written when I wrote this, so I compare with FC2's movement and the joins of CCFC2 and CCFC3.

| | FC2's movement | This |
|---|---|---|
| Assignments with the pair's numbers | 6 to 7 | 7 |
| A share means | how sure | how much |
| Doubt in one pool | exact, no draws | approached with many courses |
| Doubt shared between pools or people | needs a further pool | present |
| How firmly | a rate, read directly | exponential in (room/jostling)², read from W and S |
| Faint signs add up | yes | not in a strong pool |
| Unshown condition | fades | stands |
| To act | must draw from its guess | already is somewhere |

**In the limit they meet.** With strong pulls and small jostling, a course only jumps between clear places, at rates set by what presses on it. The average over such courses, within one pool, *is* FC2's table. So for that case FC2 is this design with the average already taken.

**My judgement.** As a forecaster of these recordings, FC2's movement is simpler, and in one pool nothing here beats it. As a state for someone who lives, this one is simpler. The seven assignments do not decide between them; what a share is *for* does. If training drives S to zero, or finds only slow and loud pools, this design has added nothing but length.

## 7. What could no training result ever show?

- **"Never leaves", or an ending on a schedule.** While the clock runs and S is not zero, chance can always end a stay, and a long one ends as readily in hour six as in minute two. Form.
- **Conditions that are restless in themselves.** S does not read c. Places can still differ in depth.
- **One blow of chance that hits two pools or both people at once.** Draws are separate. Shared movement must come through W, P or the scene. Form, needed so that pools with different clocks do not depend on the cutting.
- **Firm in herself, unsure of him.** Principle 3 and one course.
- **Being in two minds for good, by strength,** and more than eight channels between two people: as in FB1 and FC1.

The clocks taking turns still break the exact law of holding (FC1 §3.2). §3.4 does not need it. As in FB1, a long absence with a running clock must be followed at its own pace. Principle 6 is not served.

*Removal (Principle 5).* Replace W's own strengths by a slower clock that forgets faint leanings equally fast. Someone who has just changed unseen should then slip back far more often.

## 8. How it differs from known operations

- **Attention** compares with stored moments and answers at once. Nothing here is stored or recalled.
- **State-space models,** also with noise, have one normal cloud under steady input. Here the cloud can stay in several parts.
- **Memory networks** address slots. None here.
- **Gated networks** with a random input can represent all of this if large enough. What is added is a readable meaning: W and S say which places there are and for how long.

**Close relatives, plainly.** *The class is known.* It is a stochastic recurrent network trained on a many-sample likelihood (STORN, stochastic RNNs, the importance-weighted bound). Pals and others (2024) fit stochastic low-rank networks to neural data with particle methods. In game theory the movement is exponential learning with noisy payoffs. Prat-Ortega and others (2021) compare a two-well model with an integrator of evidence in human choices; their question is close to §3.3. Two findings bear on training:
- Heck and others (2025) report that latent stochastic differential equations trained the usual way *underestimate* the noise, and test this on a system with two resting places. The loss is another one, but the danger is the same.
- Alet and others (2025) train weather courses on single-place scores and still get good joint structure, which they put down to a small shared source of noise. So one-moment questions may teach more than §3.2 credits them with, through the form of the network and not through the objective.

**What I believe is new,** after a short search: that asking the same course about several moments is what pays for the spread, with the birth slope; the 71 % bound as the mark of slowness against strength; and the length of stay for any clocks and any cutting. Each is a small step from known mathematics.

## 9. Open

1. Do people settle soon after changing, often enough and unseen, to pay for strength? The main doubt.
2. Does training take the strong pool or the two slow ones?
3. How large is the loss from not reweighing courses while people are seen?
4. How cautious is §3.4 when several pools push each other?

## Sources

**In the repository, in full:** the common instructions, brief.md, problem-core-operation.md, the FD brief, Report 154, the three FC critiques, FB1, FC1, FC2, FC6. **In part:** CCFB2 (objective, FB1, FB3), FB5 and EU5 (beginnings), seamless-interaction.md (search hits). **Not read:** the other FB and FC designs except through critics; the other FD files.

**On the web, only search extracts, no paper read:** [Heck, Gelbrecht, Schaub and Boers 2025](https://arxiv.org/abs/2412.17499); [Alet and others 2025](https://arxiv.org/abs/2506.10772), through third-party summaries; [Pals and others 2024](https://arxiv.org/abs/2406.16749); [Prat-Ortega and others 2021](https://www.nature.com/articles/s41467-021-21501-z); [stochastically perturbed learning in games](https://arxiv.org/abs/1412.6565). **From memory:** STORN, stochastic RNNs, the importance-weighted bound and its Var/(2K), the small-noise formula for mean stays, the sign probabilities of normal variables, the kurtosis approximation.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
