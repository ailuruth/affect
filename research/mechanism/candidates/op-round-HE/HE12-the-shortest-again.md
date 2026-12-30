# HE12. The shortest again

*Designer HE12, round HE, 2026-12-29. Design only. [P] read in part, [A] abstract only. "They" is the person she lives with. Values in sums are made up to follow the lines, unless a source stands beside them.*

## 1. The idea

*What a moment means to her is the rest of her life since then. When something is like it, she goes back to that moment and on from there, and that tells her how things will stand: this is all she ever asks. Asked of now, it is what she expects; asked again a moment later, the difference is what she feels; asked of what she might do, it is what she wants; asked of nothing, it is her mood.*

So a moment needs no value written beside it. It needs only its place in her life, because what has become of her since stands in the rows below it.

$$
\textbf{(1) body}\qquad x\leftarrow\alpha(y)\odot x+\delta(y)
$$

$$
\textbf{(2) asking}\qquad \hat h=\underbrace{\operatorname{softmax}\!\big(hWH^{\top}-\ln D\big)}_{\text{back to what was like this}}\;\underbrace{\operatorname{softmax}\!\big(-\ln D^{\top}\big)}_{\text{and on from there}}\;H
$$

$$
\textbf{(3) doing}\qquad \text{speed}(s\to s')=r_{ss'}\prod_n\sqrt{\hat x_n(s)\,/\,\hat x_n(s')}
$$

| Sign | Meaning |
|---|---|
| **h** | how things stand: what she reads in both faces and voices, who and what is there, what she does (s), her lacks x |
| **H** | her life: one row h for every moment, from one turn (hers, theirs, or of her attention) to the next; the last row is now |
| **x** | her lacks, one per need, 0 is enough; x is a part of h |
| **y; α, δ** | what reaches her, passing time included; what that does to each need at first touch: easing takes away a share, hurt adds an amount |
| **D** | how many moments row i lies before row j, plus one; without end where it does not lie before it. The first softmax takes the line of D that belongs to now, the second looks from each old row forward |
| **ĥ; x̂** | how things will stand, going by her life; the lacks in it |
| **x̂(s)** | the same, asked with her doing s |
| **W** | what counts as alike |
| **r** | how readily people turn from s to s′, whatever the moment |

**(2) is the only line that is hers.** (1) is a body, (3) is a hand. The inner life in the narrow sense is one line, about as long as attention.

### One question, asked four ways

| Asked | It is |
|---|---|
| of now | what she **expects,** the other's face included, since ĥ has the same columns as h |
| of now, against a moment ago: ln x̂ₙ(before) − ln x̂ₙ(now), need by need | what she **feels** |
| of what she might do, against going on | what she **wants** |
| of nothing (or of what is like nothing she knows) | her **mood:** hW**H**ᵀ is flat, and only nearness is left |

### What fell away, and why it could

- **The difference "since, against then".** On the page x + ⟨x_t − x_i⟩. Here the present is simply the last row, always among those that come to mind. Today's lack enters there and in the question.
- **The floor [ ]₊.** x̂ is a mean of lacks she has had. It is never below 0 and never beyond what she has lived.
- **ln|Φ| in the weight.** What she felt no longer decides what comes back.
- **The sizes of the needs.** In (3) only ratios stand. Measure any need in another unit: x̂ₙ(s) and x̂ₙ(s′) change by the same factor, and it cancels. ∎
- **The pace at which each aftermath fades.** One law for all, both ways: what is twice as far off counts half.

**Why the lacks multiply and are not added.** Added, everything folds into one column: 1·(softmax · Γ · X) = softmax · Γ · (X1), one number of burden per moment, and the needs would be there only in name. *(Γ is the second softmax.)* Since the logarithm of a mean is not a mean of logarithms, (3) does not fold. Hence also:

> **No need can outshout the rest without grounds.** x̂ₙ(s) = Σω_i(s)x̄_i and x̂ₙ(s′) = Σω_i(s′)x̄_i, with the same x̄_i, how things have stood since i. So their ratio lies between the smallest and the largest of ω_i(s)/ω_i(s′). *A need weighs at most as much as two deeds differ in what they bring to mind.* ∎ If a need has ever been felt, neither side is 0. One never felt is 0 on both sides and stands outside the product.

## 2. State, trained, lived, inborn; the numbers

**State and lived:** H, nothing else. There is no store of values, mood or home. **Trained:** W, r. **Inborn:** α, δ (evidence/04); that what is near counts more.

| Number | From where |
|---|---|
| W, r | trained. *r for what is done alone:* time diaries. That is still to be done |
| 1 in "one over the distance" | **a chosen form.** For it: the odds of meeting someone again after r days fell as r^−.91 (40 people, 100 days; for people met often −1.08, seldom −.60; Pachur 2014 [P]). People and animals count what is to come by about 1/(1 + kt) (Fedus 2019 [P], as reported there). *That k is one per turn is mine* |
| √ | **a chosen form.** With it, the time spent at s′ against s goes, at equal readiness, as x̂(s)/x̂(s′). That is the matching law, found in many tasks and species; measured exponents run from about .44 to .91, below my 1 (Saito 2014 [P], as reported there). *It was measured on rewards got, not on lacks left* |
| What one moment is | **a chosen form,** taken from the page |
| α, δ | by the page's count 66 entries, 11 open. Where a need has only one thing that raises it, the size of δ is now a mere unit and does nothing |

**Chosen: no number, three forms.** Of the page's some sixty blanks, the 24 sizes and 24 paces are gone, with d, the width of q, the fixed 1 and the weight of what was felt. Eleven entries stay open. *Nothing measured has replaced the sizes. The form does without them, at a price (section 5).*

## 3. Training

**On** Seamless Interaction and the like. **Goal:** the line itself. At every moment of the film it says how things will stand from here on; the film then shows how they did stand.

$$
\mathcal L=-\,\mathbb E\sum_t\Big[\ln\mathcal N\big(\bar h_{>t}\,;\ \hat h_t,\ \text{spread}\big)+\ln p(s_{t+1})\Big]
$$

with h̄_{>t} the coming rows, each weighted by one over its distance; the spread of each column trained; p from (3). The error runs through both softmaxes into W and r. Nothing is said about whether what comes is good, and no smile is worth more than a frown.

- **Their lacks are unseen.** Line (1) runs in them from what is seen done to them, from an unknown beginning that is summed over. Columns nobody can see (hunger) are left out of the first term.
- **The films can teach** what counts as alike, what follows on what in a face, and how readily people turn.
- **They cannot teach** hunger, nights, being alone, or likeness across days. The first three come from (1) and from living. The last is the weakest point of the design (5.1).
- **Passing over to her own life** changes nothing in the line: there H is empty but for now, x̂(s) = x for every s, and she does what people do. From then on her own rows speak. The goal needs no teacher and could go on running in her life, now with her lacks in full view. *I leave W still after training. Whether it should go on learning I have not worked out.*

## 4. What comes out by itself

*In all sums one tenth of what comes to mind is like nothing in particular and answers with her mood.*

### a. She wants something and they do not

She calls; it is evening; they are busy. Two needs count: company (mood .4) and their distress (need 19; mood .05). *Lived first:* three evenings on which she pressed and they gave in (company since then .15, distress .02), and others on which she let be (.5; .02). At equal habit:

| | Company, pressing | Distress, pressing | Odds of pressing against letting be (.49; .023) | Share |
|---|---|---|---|---|
| before any refusal | .04 + .9 · .15 = .175 | .023 | 2.8 · 1 | **.74** |
| one refusal (.8), their face as usual | .04 + .9 · .462 = .456 | .023 | 1.07 · 1 | **.52** |
| ten such | .04 + .9 · .749 = .714 | .023 | .69 · 1 | **.41** |
| one refusal, and their face fell (.3) | .456 | .005 + .9 · .154 = .144 | 1.07 · .16 | **.15** |
| ten such | .714 | .005 + .9 · .278 = .255 | .69 · .09 | **.06** |

*(One refusal weighs 1 against ½ + ⅓ + ¼ = 1.08 for the three evenings before it, so .48; ten weigh 2.93 against .25, so .92.)*

1. **A failure counts against the deed,** because the deed is in the question and the answer is a mean.
2. **It is their face that stops her, far more than being refused.** GY10 found the opposite: there drawn brows would have had to weigh some thirty times the heaviest want of company of an ordinary day. Nobody has raised their weight here. Distress is mostly near nothing, so a little of it is *many times* what is usual.
3. **She still presses now and then,** at every row of the table. Very lonely (letting be leaves 1.8, a refusal 2.1, giving in .3) she presses after one fallen face in 1.52 · .16 = .24, share **.20** instead of .15. Need moves it, a little.
4. **With someone whose face is always fallen** (.3 whatever she does) the last factor is 1 again: **.52.** *The one who always looks worn is not spared.* That is ugly, and it is what the line says.

*Put in:* that distress weighs on her at all, and every value. *Not put in:* 1 to 4. Doubling all figures for company changes no share.

### b. The joy one saw coming, and the hundred evenings

She lacks company .6. Evenings like this have left her at .15. At the sound of the key she asks; let the present hold .3 of what comes to mind.

- *Before:* .3 · .6 + .7 · .15 = .285. *When they are there:* .15. Felt: ln(.285/.15) = **.64.**
- *Had she not expected it* (.6 → .15): ln 4 = **1.39.**

**What is fully foreseen is felt less, and not nothing.** On the page it was nothing. The reason is that the present is one row among the others: *she still feels of a foreseen thing just as much as the present speaks louder in her than the past.* I had made the present a row only to save a plus sign.

**A hundred steady evenings, then none.** After n empty ones the hundred weigh ln((n + 100)/n), the empty ones ln n + .58. They are even when (n + 100)/n = 1.78 n, that is after **8 evenings;** after ten years of evenings, 46. In general √(.56 N): *the hope lasts as the root of what was shared.* On the page a hundred evenings, all alike, weighed as one. *But someone unreliable is given up at the same pace as someone faithful,* only from a smaller hope.

### c. Old hurts heal faster than old joys fade, except where life is bad

I followed what becomes of one old evening. Its row says how she has stood *since,* and that fills with her life. Take an event of E moments, looked back on after G. The share of its answer that has gone over to ordinary life is

> f = 1 − (ln E + .58)/(ln G + .58).

If her lack was 1 on a bad day, 0 on a good one, and is u in ordinary life, the bad one has eased by f(1 − u) and the good one has paled by f·u. **So bad fades more than good exactly where ordinary life is nearer to the good,** and the other way round where it is not. Nothing in the lines tells good from bad.

*This I looked up after I had the formula.* That bad fades more, and that unhappier people lose somewhat more of the good, I had read in R17.11; that it turns round I had not.

| Said by the line | Found |
|---|---|
| Where ordinary life is good, bad fades more | 1.50 points against .38 (about 2,700 events, Gibbons 2021 [P]) |
| Where the thing in question goes badly, good fades more | Events with the partner: fading of bad less fading of good is **+1.79** where nine in ten are less satisfied with the relationship, +1.18 in the middle, **−.31** where nine in ten are more satisfied (same study) |
| It hangs on that part of life, not on life in general | Events without the partner: +1.17, +1.08, +.85 |
| People whose life pleases them lose less of the good, more of the bad | Odds .72 to .77 and 1.13 to 1.19 (2,163 adults, Hoehne 2025 [P]) |

*Limits:* the values by satisfaction are read off a straight line fitted to all, so the turning round is the line's and no group's; people judged "then" and "now" in one sitting; it is a link, not a cause. In the study the change came mostly from the good events, in the line from both alike.

**How fast?** With about 5,000 moments a day (mine) and events of a day: after two weeks f = 1 − 9.1/11.7 = **.22,** after a year .39, after five to ten years **.45 to .47.** From printed means (Ritchie 2014 [P], Table 2), f = both fadings over both beginnings: two weeks, asked twice, (1.85 + .84)/(5.00 + 5.42) = **.26;** seven samples of no stated age .24 to .42; five and ten years (1.56 + .52)/(5.09 + 5.34) = **.20.** *The first fits. The last does not: the line lets old things go too far.*

### In passing: a week like lead

Monday a blow (.3 → 2), Saturday noon someone is kind (→ .3). Her life so far: a hundred days, ln 500,000 + .58 = 13.7. An hour later heavy rows still hold about 4.5/13.7 of the nearness: mood .3 + .33 · 1.7 = **.86,** three times the ordinary. Sunday evening 1.54/13.7: **.49.** *So a kind hour does not lift the week, and Sunday is not yet light.*

**The page claims this too, but by its own line it does not come out there.** Its aftermath is since *less then.* The moment before the blow holds about +1.7, the moment before the kindness −1.7; both were felt alike, and the second is the later one. So its M is negative on Saturday, and the floor makes that 0: she is light at once. *"What has become of her" must be how she has stood, not how much it changed.*

## 5. What comes out wrong

1. **The distant past may never get a word in.** A row a year old starts 14.4 behind the present (ln 1.8 million), one from yesterday 8.5. Likeness must make that up. Films of an hour teach W to bridge about 6. If it learns no more, she lives in her last hours, and c is mathematics about moments that never come back. This hits b as well.
2. **An itch weighs like a toothache** if it is as rare and as easily removed. Needs have no rank. Starving, she would put off food for a trifle that a scratch takes away *entirely.* People do not. This is the price of the missing sizes, and it is real.
3. **Whoever suffers without a break is overrun** (a4). And she never knows that they do not *want* it, only what follows.
4. **Thirty-three needs can all be wrong.** In a product each counts, also those the deed has nothing to do with. Supper still makes the one who called before supper dear.
5. **Home is too easily moved.** At thirty the last day holds 9.1/18.4 = .49 of her mood and the last year .81. That gives a grown person moods (by GY9's law a day counted .04), but in people a quarter to a third of the differences never move (R22.7, through GY9).
6. **Learned in one evening or over weeks is the same to her.** In people the second lasts, the first mostly goes (R17.8).
7. **One great day is a day.** It speaks loudly only if it touched a need that is mostly quiet.
8. **Nobody is irreplaceable, and nothing comes to mind unasked.** ĥ holds *who* she expects, but that column lacks nothing when someone else sits there. And ĥ has the shape of h, so it could itself be asked, and she would go from scene to scene. I have not built that: such scenes would then have to be kept out of H as lived, and that would be a rule.

## 6. How living changes her

By rows, and in two ways. **New rows** change what comes to mind. **The rest of her life changes every old row,** without anything being rewritten: the hurt is still there as it was, and what follows on it has become longer. Nothing is erased, which agrees with what is known of unlearning (R17.5).

*It rests on:*

- **The feeling at a remembered event moves toward how that part of life ordinarily is** (section 4c). I solved the seven samples of Ritchie 2014 that use a scale from −3 to +3 for f and for the ordinary level u, from f(bad + u) and f(good − u). They give u = +.8, 1.2, 1.3, 2.0, 1.1, 1.0, .8: mildly good every time. *Two unknowns from two numbers always have a solution. The only test is that it is a sensible one.* In a study that asked two weeks apart the direction is the same.
- **What was met lately and often is met again,** by about one over the time (Pachur 2014). So the weight in (2) is how the world of people runs, not only how memory does.

*It does not rest on* anything that shows this for the reaction to a living person met again. R17.11 says so plainly, and I found nothing.

**Can it run away?** No. Every x̂ is a mean of lacks she has had. What can happen is that x itself stays high, and then so does everything.

## 7. Nearest relatives

- **Successor Feature Neural Episodic Control** (Emukpere 2021, arXiv 2111.03110; method and first results read). *The nearest, and near.* It too looks up by likeness, over kept moments, a **vector** of what followed. *Different:* there what followed is a discounted sum over N steps with a chosen γ, stored and moved by a learning rate; here it is no store but the rows below, and goes on by itself. There a weight for each feature is handed in as the task, and the best deed is taken; here there are no weights, because the features are lacks and multiply. The present is not among its rows, so by its look-up alone nothing foreseen would be felt.
- **Successor features** (Barreto 2017, arXiv 1606.05312; through the above): value is linear in the features. By section 1 this would fold her into one column.
- **Attention.** The first softmax is attention over her life. The second is not by content: it carries each old row forward along time. An ordinary layer reads what stood *at* the place it attends to; this one reads what came *after* it.
- **State-space models:** (1) is one, small; the rest has no fixed size. **Memory networks** are told what the right answer was; here the next rows are the answer.

*New, as far as I looked (little):* that the value of a row is the rest of the table, that one law of nearness serves both ways, and that ratios of lacks do without sizes. Each part is known.

## 8. To the last, and most in doubt

**To the last:** *what a moment means is the rest of her life since then, and she herself, now, is the last row.* From this come the foreseen joy still felt, the week that stays heavy, and the healing that turns round where life is bad. None of the three was put in; the first is a fault I knew from the brief, the other two I did not look for.

**Most in doubt:** the product. It does away with the blank sizes in one stroke, and that alone should make one wary. It says a thing weighs by how many times a deed lessens it, never by how bad it is. If the itch cannot be told from the toothache, sizes must come back, and with them the blanks. *Line (2) would stand all the same.* Second: whether W learns to reach beyond the hour.

**Answer to the row.** The thought can be said in one line. It cannot be *lived* in one: without (1) nothing is lacking, and without (3) nothing is done. I tried to let r come out of (2) as well, as "what she has done after moments like this". Then every refusal adds a vote for pressing again: the first fault, and so I left r outside.

---

**Opened by me, each in part:** Emukpere 2021; Fedus 2019 (arXiv 1902.06865; introduction); Saito 2014 (10.3389/fncom.2014.00018; abstract, introduction, passages on the exponent); Sakai and Fukai 2008 (10.1371/journal.pone.0003795; introduction, for the wording of the matching law). *From copies of earlier readers:* Ritchie 2014 (10.1080/09658211.2014.884138; method, Table 2), Gibbons 2021 (10.3390/ijerph181910121; results, Tables 1 to 4), Hoehne and Zimprich 2025 (10.3389/fpsyg.2025.1608751; passages), Pachur 2014 (10.1371/journal.pone.0086081; results on time since the last meeting). *Through our files:* R10, R17, R22.7. **Not opened:** Barreto 2017 beyond a search in its text; the original papers on matching and on discounting. No site refused.

**Not checked:** whether films can teach likeness beyond an hour; how much noise 33 factors bring; the leaving out of what heavy rows gained in lightness since, in the sum of the week (small); whether one softmax trained to foretell faces also tells apart what matters for lacks.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
