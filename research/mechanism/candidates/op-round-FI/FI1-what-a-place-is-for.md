# FI1: what a place is for

Designer FI1, round FI, 2026-12-22. Builds on CCFH2 §2.0, FH4 and FG6. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The idea.** A place should hold only what the last look does not already tell. This can be had without a rule about speed. Give D a few **kinds of small move**, shared by everyone and by all places. One is drawn afresh in each window, given only the last look and where the person stands. It is never kept. A blink, a mouth shape or a face that moves as a whole then has somewhere to go that costs no place.

**What comes out**
- **Places are paid from two purses:** what the past tells beyond the last look, and what D cannot say about the step from one look to the next. Only the first is what places are for (§3.1).
- **The scatter along P should go.** It does part of the job and does harm: P has eight columns, and it hands them to quick movements too (§3.2).
- **No single bell curve is enough, whatever its scatter.** A blink is not a wide wobble. In an example, a place spent on blinking earns about 880 nat per recording, and no choice of scatter changes that (§3.3).
- **With the kinds, quick and plain things earn a place nothing, and the order of what is left turns round:** at equal plainness, what lasts longer earns more (§3.4).
- **The price:** something lasting that is *always plain* no longer needs a place either, as long as he is in view. It gets one from his partner's effect on it, or from the first look after a gap (§3.5). This is the main doubt.

## 1. The operation

Lines (1) and (2) are the brief's, unchanged.

$$
\textbf{(1)}\quad \Lambda^r[s,s']=e^{\,\ell_{ki}+L_{ki}\cdot(g^r\odot Q^{\top}\xi^{\bar r})}\sum_{\bar s}c^{\bar r}(\bar s)\prod_{q}M^{q}_{ki}\big[(s,\bar s)_q\big]
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t\,\sigma\Lambda^r}\odot D^r(y^r\,|\,y^r_-)\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p=\sum_s c^r(s)\,D^r_s(y^r\,|\,y^r_-),\quad D_s(y\,|\,y_-)=\sum_j w_j\,\mathcal N\big(y-C_s;\,B_j+K_jx_-,\,S_j\big),\quad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ},\quad y\sim\begin{cases}D^\circ_{s^\circ}&\text{living}\\ p&\text{hidden, recordings}\end{cases}
$$

Here x₋ = y₋ − C_s, and the odds of the kinds are w = softmax over j of (o_j + A_j·x₋ + H_j·a_s).

**In words.** The place says where the look stands (C_s). A kind says how one moves about there: how far off (B), how the last look carries on (K), and which numbers move together (S). The last look and the place say which kinds are likely now. After the window, the kind is forgotten.

**What changes inside D**

| Goes | Comes |
|---|---|
| the scatter along P | S_j, which says freely which measured numbers move together |
| one κ for each number, the same for all | K_j |
| "the ninth number widens the bell" | the ninth number leans on the kinds. The other eight may lean too |
| – | b gets one companion in z: how restless this person usually is, added to the ninth number (§3.6) |

C_s = b + P(l ⊙ a_s[1…8]) and a_s with its factors m stay as they are. The smallest width stays, now for each S_j. With a sum of bells it is needed even more, because a bell of width zero would score without limit.

**Count.** Three equations, six assignments. A strict reader who counts the odds w as a step has seven. In living no step is added: the sum over j is part of the table D. Line (3) is longer by one sum, and honestly so.

**The marks.** *Seen:* D weighs the look. *Hidden, in recordings only:* the look is drawn from p, so first a place, then a kind, then the bell. *Not seen while together, in living:* D is 1, he pushes nothing, nothing is drawn. *Absent:* the same, and σ is untrained (`own.time`). Numbers that were not measured are summed out exactly in each bell. Where y₋ is missing, x₋ is put at zero and the spread it leaves, K_jVK_jᵀ, is added to S_j. For the odds w this is an approximation.

A share says *how sure*, a place *which*. A kind is neither: nobody keeps it.

## 2. What is learned

- **State:** as in the brief, plus one number per person in z. No kind is stored.
- **Input to D:** the asked person's own last look, and nothing of the partner. This matters in §3.5.
- **Shared numbers.** With some 30 measured numbers and a handful of kinds (say eight), each kind has 30 numbers in B, 30 in A, 9 in H, one in o, a 30 by 30 table K, and a symmetric S. V is one symmetric table. Together about 12,000 numbers, in place of about 70. That is the design's largest cost. It is all learned from looks alone, at every window, and §3.2 and §3.3 put the pay at hundreds of nats *per recording*. Kinds could share K or S if that proves too much.
- **At birth:** all kinds equal but for a small spread, so D starts as one bell. H starts at zero.
- **In living** none of this moves.

## 3. What can be shown by hand

### 3.1 The two purses

Let D stand for the best that can be done without any place, given the last look. For the true law and any past,

> E ln[ true(y | past) / D(y | y₋) ] = E ln[ true(y | past) / true(y | y₋) ] + E ln[ true(y | y₋) / D(y | y₋) ].

This is an identity: a factor is put in and taken out. The first term is **what the past tells beyond the last look.** The second is **how badly D fits the step from one look to the next.** ∎

Whatever places and z earn comes from these two purses. The second is where the trouble lies. It is filled by everything about the next look that a narrow D cannot say, and a place can always help there, because a place may shift many numbers at once and leave after a tenth of a second.

**Consequence.** If D could say any step from look to look, the second purse would be empty. Then a quick thing that is plain in the look, and whose next move depends only on what it is now, earns a place exactly nothing: once the last look is given, the past adds nothing about it. ∎ No speed was mentioned. *What is decided is not how quick a thing is, but whether the last look already tells it.*

So the question for D is: what do real faces do from one tenth of a second to the next that the brief's D cannot say?

### 3.2 Moving together: is the scatter along P right?

**It is needed.** Take n measured numbers with correlation r between every pair, after the last look has been used. Treating them as separate costs −½ ln[(1 − r)ⁿ⁻¹(1 + (n − 1)r)] per window. *Example:* n = 8 and r = 0.3 give 0.68 nat, about 1,600 per recording.

**Places win back nearly all of this,** more than CCFH2 supposed. Let a part with two places flicker at even odds and shift two numbers by ±√r. This gives exactly the right correlation. What is left is that two humps are not one bell. The first wrong moment is the fourth, −8r²/(1 + r)² along the shared direction, and it costs its square over 48:

> about (4/3)·r⁴/(1 + r)⁴ nat, against ½r² for the correlation itself. ∎ (small r)

*Example,* r = 0.3: 0.004 is left of 0.047. **One part with two places wins back nine tenths.** So training would indeed buy it.

**But it should not run along P.** The scatter pays hundreds of nats for each direction, and a lasting difference pays a few. If both must use the same eight directions, training gives these to the eight strongest quick movements. *The scarcity moves from the places to the columns of P.* Two things follow:
- A lasting difference outside those eight directions can never be shown by a place. That is a law about people: *what lasts shows only along lines in which faces also twitch.*
- Inside them it is hardest to hear. In the example, the shared direction has 1 + 3.4 = 4.4 times the variance of the others. A difference there gives 4.4 times less evidence. For a faint condition the pay goes as the square of the evidence (FG6 §3.3), so it is some twenty times less.

*The cure is to let S be free.* It costs 435 more numbers per kind, and numbers are not what is scarce. The bell remains exact, also for a half-measured face.

**It also removes the overcounting.** Evidence for a shift Δ is now ½ΔᵀS⁻¹Δ. For n numbers leaning alike by δ, that is ½nδ²/(1 + (n − 1)r), which CCFH2 gives as the true value. One movement is one witness.

### 3.3 A blink is not a wobble

Is one bell with free scatter enough? No.

*Example.* An eyelid number has unit noise when open and stands six widths away when shut. Blinks begin with chance 0.043 per window (26 a minute, the mean reported for conversation) and end with chance 0.5. Then the lid is shut 7.9 % of the time.
- **One bell, with the best carry-over.** The variance is 1 + 0.073·36 = 3.63. Consecutive windows correlate at 0.33. What is left has variance 3.23, which costs ½ ln 3.23 = 0.59 nat above the noise.
- **The truth.** Given the last look, what remains to be told is whether the lid moves: 0.921·H(0.043) + 0.079·H(0.5) = 0.22 nat, at most.

> A part that follows blinks earns at least 0.37 nat per window: **about 880 nat per recording.** ∎

No scatter, along P or free, touches this, since both moments were already right. The abilities discussed in round FH earned 0.1 to 2.3. The gain depends on how plain the blink is: at three widths the same bound leaves about 0.02 nat per window, still some 40 per recording. The jaw is similar, near zero most of the time and open in bursts.

**What a wide bell also does**
- *It buries lasting things.* A slightly lower lid is heard 3.2 times worse for the whole recording, because of blinks that fill 8 % of it. A faint condition then earns ten times less.
- *It takes each blink for a sign.* Let two places differ in the lid by 0.3 widths. A fully shut lid then moves her guess by 0.3·6/3.23 = 0.56 nat (leaving the carry-over aside), towards the place with lower lids, every time he blinks.

**With the kinds** there is one kind for closing, one for opening again, and others for resting and moving. The odds read the last look, so an opening follows a closing. The blink place then earns nothing.

*Must the odds read the last look?* If they did not, a blink place would still earn what one window tells of the next: H(0.079) − 0.218 = 0.059 nat, about 140 per recording. That is enough to buy a place.

**What a place can now say that it could not before.** H lets a place change *how often* one blinks, how long a look goes on, or how lively the mouth is, at one lean and without a shift of the face. Before, "blinks more when tense" needed two parts, one of them following blinks. Three laws on earlier lists fall with this: one carry-over for everyone and every condition (FG6), a held-back face that cannot move more slowly (FH4, CCFH3), and restlessness that must be the same kind of unrest in every feature.

**FH4's repair still holds.** The ninth number no longer widens a bell but tilts the odds between still and moving kinds. A difference ε there tells about ½ε²·(variance of H_j over the kinds) per window. The factor m multiplies ε, so a mask can still hold unrest back.

### 3.4 What is left for places

Now let D be right about the step, and ask about the first purse.

Take one direction in which something wavers and fades by ρ per window, and let a share h of what one sees of it be the thing itself, the rest being fresh noise. The last look has then been used, but looks before it still help, since they average out noise. The gain from the second-last look alone is, for bell-shaped wavering,

> −½ ln(1 − φ²) with φ = ρ²h(1 − h)/(1 − ρ²h²). ∎ (the usual partial correlation; earlier looks can only add)

In nat per recording (*example*):

| fades within | h = 0.98 (plain) | h = 0.8 (noisy) |
|---|---|---|
| 0.14 s | 0.05 | 2.7 |
| 0.3 s | 0.4 | 16 |
| 1 s | 6 | 90 |
| 10 s | – | 230 |

φ grows with ρ. So **at equal plainness, what lasts longer always earns more.** ∎ In the brief's D the order was the reverse: flicker earned most, whether it lasted or not. And as h goes to one, everything goes to zero, quick or slow.

**Honestly:** this does not leave the places to things that last for minutes. Something plain-ish that lasts a second still outbids something faint that lasts a minute. The auction moves from thousands of nats to tens.

**Speaking keeps its part, and should.** In a pause of speech the last look says "silent" and cannot say whose turn it is. *Example:* half the time one holds the floor. Speech then starts again after silence with chance 0.25 per window, and otherwise with chance 0.01. If 14 % of silent windows are such pauses, knowing the turn is worth at most 0.053 nat in each, or some 70 per recording. Without the kinds, a part for speaking earned 0.26 nat per window *and per feature* (FG6), mostly for widths. So m keeps its first use, though a smaller one: in the pauses, not in every syllable.

**Three things that nothing in D can take:**
1. what outlasts the last look and is not plain in it;
2. what the partner does to a person, since L acts on places only and D never sees the partner;
3. what one part does to another, through M.

That is what a place is for.

### 3.5 The price: what is always plain

Suppose a smile stands for half a minute, plain in every look. The last look tells the next one. A kind "goes on as it was" carries it. In full view a place for it earns nothing beyond points 2 and 3 above.

Nor does hiding help by itself. The drawn looks go on smiling, since each is drawn from the last. This agrees with FH1 and FH5: a hidden stretch adds no evidence.

**One question does pay: the first look after a gap, which the brief scores without y₋.** There the last look is taken away, and only the table knows. If the smile was plain before the gap and the lean that survives is m, the place earns ln 2 − H((1 + m)/2): 0.13 nat at m = ½ and 0.37 at m = 0.9. It is known before it is used, so it is paid by the square and not by the fourth power (CCFE2 §2.0). A blink earns nothing there: after one second its memory is 0.457¹⁰, below a thousandth.

So this small rule, made to avoid punishing a wrong last frame, becomes the main lesson for lasting plain conditions. *It does not repeat a question asked in full view. It asks what is known when the last look is gone.* The gap must be well over a second. A few such returns per recording earn about as much as the abilities of round FH, which is little beside §3.4. So they must be asked often.

This is also the case that matters in living. When his face is lost for ten seconds, y₋ is lost and nothing may be drawn for him. **What was kept only by the last look is gone, and only what stands in places remains.** Without such questions she would forget a plain smile at the first turn of his head.

### 3.6 Different people, or one who changes?

People differ in how much they blink and fidget. *Example:* half of them blink 15 times a minute and half 35 times. Knowing which is worth ½·0.025·ln(0.025/0.0417) + ½·0.0583·ln(0.0583/0.0417) = 0.0034 nat per window, about 8 per recording. That is enough to buy a place, and the place would never move. **A mixture of people would look like a very lasting condition.**

So z needs a home for it: one number, the usual restlessness, read with b. It is paid from the first step and is a number about him, which living may write. *What it does not cover:* people who differ in another kind, for example in how much the mouth moves but not the eyes. Eight more numbers would do it, if a trained table asks for them.

Hence the sign to trust is not a long stay. It is a place that is *left and entered within a recording*, in people who do both.

### 3.7 What a failed table looks like

**Failure 1: places spent on the quick.** Speed alone is no proof. The proof is that *the last look alone gives the same shares as the whole past.* Such a part holds nothing. It goes with these:
- places within one part differ mainly along lid and jaw;
- after a gap of a second or two, the part is back at its usual shares;
- parts that show along overlapping numbers appear to support each other in M, though the tie lies in the look (CCFH2);
- all kinds have come out alike, so the places do their work.

In her life this means that a blink of hers would move her other parts, and each blink of his would be news about him.

**Failure 2: the opposite, places left empty.** D is so good that shares stay at their usual values, and L and M stay where birth put them. The forecast hardly suffers. This is well known elsewhere as a latent that a strong decoder ignores (§5). It shows in the first look after a gap, which is then no better than b and the scene.

## 4. Training data and objective

**Data.** Single Seamless Interaction recordings, both people every 100 ms, never joined in time.

**Objective.** CCFB2's equation in CCFD2's chained form, with FH1's average over K courses where someone is hidden:

$$
\mathcal L=\mathbb E\Big[-\log\frac1K\sum_{\text{courses}}\ \prod_{(r,t)\ \text{seen}}p\big(y^r_t\,\big|\,y_{<t},\,\eta_E\big)\Big]
$$

Nothing rewards holding, slowness or few changes.

| Step | What is learned | How it is paid |
|---|---|---|
| 1 | b, the scene, S, K, the kinds | looks alone, from birth. Kinds have a small slope while they are alike, and part early on what is loud, such as blinks |
| 2 | usual restlessness; speaking, as whose turn it is | looks alone, in pauses |
| 3 | plain lasting places, ℓ | at the first look after a gap, by the square |
| 4 | L, M, and leans on the kinds (H) | by the square, once places show |
| 5 | faint lasting places | the first purse: square if something plain moves them, else the fourth power (FG6) |

**Does training get there?** The order speaks for it: kinds and places start alike, and kinds need no memory to be learned. But a part may still catch the blinks first. Then kind and place share the work, and once the kinds are right, the place earns nothing more from it and is free to be drawn elsewhere. *Nothing pushes it out, however.* I have not shown that it leaves.

**Beyond a portrait and a slow graded state.** The kinds alone are paid far more than anything else here, and a portrait with the same D would earn that too. So a better score after this change is *no* evidence for the state. What the state adds must be read at returns, and where the partner moves someone.

**A real absence, in one sentence:** the form says that only places and lasting numbers are kept while the last look is not, and how fast places then move is the untrained `own.time`.

**Removal (Principle 5).** *One kind only:* a blink of his changes what she takes him to hold, and a part of hers goes with her own blinks. *Scatter of each number alone:* one smile counts as several witnesses, and imagined faces come apart. *Odds deaf to the place:* no condition can show as more blinking or a livelier mouth.

**What it does for other designs.** FH1's main doubt was that imagined faces scatter number by number. They now move as wholes, and blink. A window in which face tracking froze, which FH4 feared would cost a place, can be a kind of its own: "exactly as before, at the smallest width".

## 5. How it differs

- **Attention.** Gated bells are easily written as attention over a few fixed keys. Attention over the past would, however, take over the first purse as well, and nothing would be left that is *held*.
- **State-space models.** A switching one keeps its switch. Here one switch is kept (the place) and one is not (the kind), and only the kept one is moved by the other person.
- **Memory networks** store looks. Here the last look is precisely what need not be stored.
- **The brief's D** is the case of one kind with K a list and S running along P.

**Relatives, plainly.** Each piece is known.
- D is a *mixture of experts with autoregressive experts* whose gate reads the last value. Zeevi, Meir and Adler studied this for time series. Wong and Li's mixture autoregressive model has fixed odds.
- With the kinds kept instead of forgotten, one has the *autoregressive hidden Markov model* used to cut animal movement into short "syllables". Its keypoint version reports a close cousin of our fault: jitter in tracking was read as changes of behaviour until noise got a place of its own.
- That separate scatter costs hidden states is an old lesson of speech recognition, where shared full scatter and factor analysis were brought in for it.
- **The nearest idea is Chen and others' *Variational Lossy Autoencoder* (2017).** A decoder that sees a small neighbourhood models texture itself, and the latent gets what is global. They choose the neighbourhood so that the latent *is* used. This is the same division, over time, and it brings the same danger (Failure 2).

**What may be new,** in small steps: the two purses as a test of what a place would be spent on; that scatter along P moves the scarcity instead of curing it; that at equal plainness the order of pay turns round; and that the first look after a gap is what keeps plain lasting things in the state. One search per topic, so this is weak.

## 6. What could no training result ever show, because this forbids it?

| Forbidden | Kind |
|---|---|
| what lasts shows along other lines than what twitches; a condition shows as more blinking; a condition slows or quickens a look | **freed here** |
| that the kind of move two windows ago matters, beyond the last look and the places | **law**, small for what is plain. It falls to places, by the table in §3.4 |
| that one window is the wrong length for "the last look" | **form.** 100 ms is the data's window and not a finding. A longer last look would take more from places. ξ of the person's own last 0.8 s is at hand for this. I do not take it, because it would also take what lasts a second |
| that partners time their blinks to each other directly | structure. His blink reaches her through ξ and L, so through a place |
| that people have small moves of their own (a private smile) | **law**: kinds are shared, only their usual unrest is personal |
| that a kind of move changes what is held | structure: the accidents of a look move nobody (FH4) |
| more kinds than there are | size |

On the fourth row: long blinks of a listener do work as signals in conversation (Hömke, Holler and Levinson 2018). She can still be moved by one. What she cannot do is hold a place only because he blinked, unless L learns it.

## 7. Verdict

- **Is the scatter along P right?** The fault it answers is real. The tie to P is wrong.
- **Is it enough?** No. Blinks and bursts are not scatter.
- **Is it the shortest?** A free scatter alone is shorter than what I propose, and it should replace the scatter along P in any case. If the critics find the kinds too long, take this alone and expect one part to go to blinks and one to speaking.

**This changes the operation,** inside D and in one number of z.

**The main doubt.** With a strong D, the state may be left nearly empty: score almost perfect, and nobody inside. Everything then hangs on returns after a gap and on how much people move each other, and both may be thin among strangers in five minutes.

**Open**
1. Whether a part that caught the quick things first ever lets go of them.
2. How many kinds are needed. Mouth shapes in speech depend on the word and not only on the last shape, and they may leave more for places than the examples say.
3. The true correlations, and how plainly the face numbers show a blink. All figures here are examples.
4. How much is lost by putting the missing last look at zero in the odds.

## Sources and what was read

**In the repository, in full:** the common instructions, brief.md up to its list of files for foundations, problem-core-operation.md, the FI brief, Report 159, the three critiques of round FH, FH1, FH4, FG6, seamless-interaction.md. **In part:** CCFB2 (§1), CCFD2, CCFE2 and CCFG2 (§2.0). **Not read:** FH2, FH3, FH5 and FH6 except through critics; the other files of this round; earlier rounds.

**On the web, no paper read in full.** Search extracts only: [Chen and others 2017](https://arxiv.org/abs/1611.02731); [Bentivoglio and others 1997](https://pubmed.ncbi.nlm.nih.gov/9399231/) (17 blinks a minute at rest, 26 in conversation, 4.5 reading); [Hömke, Holler and Levinson 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6291193/); [Zeevi, Meir and Adler](https://www0.gsb.columbia.edu/faculty/azeevi/PAPERS/mixar.pdf); [Wong and Li 2000](https://ideas.repec.org/a/bla/jorssb/v62y2000i1p95-115.html); [keypoint-MoSeq](https://pmc.ncbi.nlm.nih.gov/articles/PMC11245396); [Rosti and Gales, factor analysed hidden Markov models](https://mi.eng.cam.ac.uk/reports/abstracts/rosti_tr453.html). **From memory:** the expansion of relative entropy in the fourth moment, and the formula for partial correlation.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
