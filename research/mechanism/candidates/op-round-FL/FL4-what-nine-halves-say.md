# FL4: what nine halves can say together

Designer FL4, round FL, 2026-12-22. Builds on FK6, FK5 §3.3, CCFK3 §2 and CCFK1 §4b. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The answer in short.** I change no line and add no number.

1. **A quiet channel is one question, asked about everything held.** Up to eighteen ways may use the answer. So two ties can share a channel if they ask the same question, and in general only then (§3.1).
2. **A channel can ask "are they all so?" or "how many are so?"** The second form was not noticed before. It is where every channel starts at birth (§3.2).
3. **How much at once?** Nine things that come and go freely. *Conditions that call back whatever strays* must differ in at least three halves. So there can never be more than 40. I can build eight of them with three channels, and nothing is then left free (§3.3, §3.4).
4. **One channel can hold a condition and its opposite,** but it shares firmness out between them. FK5 needed two channels (§3.4).
5. **Small things add up in the present lines,** on one channel and without an "and". But different things add up. The same thing again only lasts longer (§3.5).
6. **Training pays for each turn.** So quick things win the five channels, and slow ones may only use questions that quick ones already ask (§4). I expect exclusions, moods that change quick turns, and perhaps one loose group of three. I do not expect firm groups, or a third half that makes two turn together.

## 1. The operation

These are the brief's lines, unchanged. p̂s is s with part p turned over, and n_s = Π_{q≠p} n^q_{s_q}.

$$
\textbf{(1)}\quad \Lambda^r[s,\hat p s]=e^{\,\ell_{p s_p}}\sum_{\bar s}c^{\bar r}(\bar s)\;e^{\,L_{p s_p}\cdot\left(g^r\odot\, n_s\odot\,\nu_{\bar s}\odot\,[\,Q^{\top}\xi^{\bar r},\,1\,]\right)}
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t\,\sigma\Lambda^r}\odot D^r(y^r\,|\,y^r_-)^{\,a^r}\Big),\qquad z^\bullet\leftarrow z^\bullet+a^\bullet\Delta t\,\psi\big(\xi^\bullet,\xi^\circ,c^\bullet,c^\circ\big)
$$

$$
\textbf{(3)}\quad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ},\qquad y^\circ\sim D^\circ_{s^\circ}
$$

**Six assignments:** Λ, c, its divisor p (the forecast), z^•, her place, her look. Recordings use the first four.

**Marks.** *Heard:* a = 1. *Lost while together,* or not measured: a = 0, his resting face stands in ξ, nothing is drawn. *Absent:* the same, her own acts are not heard by her table, and σ is untrained (`own.time`). In his table a share says *how sure* she is. In her a place says *which*. All that follows is said of places. It holds in his table for each arrangement by itself.

## 2. What is learned

Everything is as in the brief: 512 shares per person, his z, and for her nine places. Inputs are both people's looks each 100 ms. The output is the chance of the next look. Each quiet channel has **36 numbers**: eighteen in L (what each way does with the answer), nine free ones in n and nine in ν (what is asked about the person's own halves, and about the other's). Five such channels are free. The sixth is the person's pace.

## 3. What can be shown by hand

In this section the looks are held steady and ν stands at one, except where I say otherwise.

### 3.1 When two ties can share a channel

On one channel each half q has a *quiet side*, where its factor is 1, and a side where its factor is α_q ≤ 1. Way p hears t = the product of the factors of all *other* halves, and uses it as L·t.

**Claim 1.** *Whatever a channel does to its eighteen ways, it is one number per way times one and the same question. Only the asking half is left out of the question.* This is line (1) read out. ∎

Three things follow.
- **Using an answer is free. Asking is not.** "While this mood stands, speech, smiles and glances all turn otherwise" is one channel.
- **A group that asks about itself needs one channel, not one for each member,** because each member is left out of its own question.
- **Two groups with different questions cannot share.** If both groups stand in the product, a turn in one waits for the other. Exclusion among mouth shapes and exclusion among gazes would become "nothing of either". CCFK2 is right about this.

| Pattern | Question asked | Quiet channels | Extra halves |
|---|---|---|---|
| shut each other out, any number | is any *other* one on? | 1 per group | 0 |
| call back, one condition | are all others so? | 1 | 0 |
| call back, a condition and its opposite | how many others are so? | 1, less firm (§3.4) | 0 |
| the same, both firm | all so? all otherwise? | 2 | 0 |
| hold a third one in place | is it on? | 1 | 0 |
| make a third one deaf to looks | the same, by n on *look* channels | **0** | 0 |
| hold back a third one's look | the same, by m in D | **0** | 0 |
| always turn together | – | 0, one half with a broad look | **one fewer** |
| sometimes turn together | is the third one on? | 1 (below) | 1 |
| small things add up | how many are on? | 1 | 0, if they are there already |
| late answer | am I open, and does he hold it? | 1, with n and ν on it | 0 in her. In him CCFK1 wants a tie too |

"Hold a third one silent" is therefore three different things, and two of them cost no quiet channel.

**Turning together needs one channel, not two.** CCFK3 used a second channel to make the third half r leave when its work is done. r can simply be quick to leave. *Example:* r comes 0.02 times per second and always leaves at 10. While it is on, p and q follow at 200. Let r come at a random moment of a window. Both have followed before the window ends and before r leaves with chance

> 1 − 2·0.0930 + 0.0482 = **0.86.** ∎

*(M is the time until r leaves or the window ends. The two numbers are the averages of e^{−200M} and e^{−400M}.)* The loss is 0.15 nat per joint turn. FK6 had 4.4, and CCFK3 0.35 with slower followers.

### 3.2 "All" and "how many"

**Claim 2.** *If the factors stand near one, a channel counts.* Write α_q = 1 − ε_q and let w_q = Lε_q stay fixed while L grows. Then

> L·t = L − Σ w_q (over the other halves not on their quiet side), with an error of at most (Σw_q)²/(2L). ∎

The constant L goes into ℓ. So the channel says a *weighted count*. Between α = 0 ("all, or nothing") and α near 1 ("how many") lies everything else.

**What five channels can say about pairs.** In the counting form, the effect of each half on each way is a table of eighteen by nine, without the nine halves' effects on themselves: 144 numbers. Five channels give all such tables that are sums of five products. These have 5·(18 + 9 − 5) = **110** free directions at most. FK6 said nine channels are needed for *every* tie between pairs. That stands. But five reach much of the way. **Ties between pairs are not what is scarce. Separate questions are.**

**Every channel is born counting.** The brief starts the free entries within a few hundredths of one, and L wide. So each tie has a slope from the first step, of size L times how unusual the held thing is when the way turns. A real "all" must be reached later, by a long way: α from 0.97 to near 0. I cannot show that training gets there.

**A count costs something in people.** g multiplies the whole L·t, the constant too. *Example:* L = 10 and g = 0.9 make every such way e^{−1} = 0.37 times as fast, whatever is held. So on a counting channel "how firmly he holds together" is mixed with "how quick he is". The more exactly it counts, the worse this gets. CCFK3 found the same for exclusion. The pace channel can repair it only if the two numbers of a person move together.

### 3.3 The most that can be held firmly

Say that a half *prefers* a place if, with the other halves as they are, the way into it is quicker than the way out. **An arrangement is firm** if

- every half prefers to be where it is, and
- after any one half has strayed, no other half prefers to leave.

The strayed half then wants back, because it does not read itself, and nothing else has started.

**Claim 3.** *Two firm arrangements differ in at least three halves.*
*Proof.* If they differ in one half, that half hears the same in both and cannot prefer both places. If they differ in p and q, let p stray in the first. This is the same arrangement as the second with q strayed. In the first, q must not prefer to leave its place. In the second, q must prefer the *other* place. Both cannot be. ∎

This is FK5's "two parts gain nothing", now for any number of conditions. It is also the rule of codes that repair one error, and the table for these is known:

| Halves in the group | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|
| firm conditions, at most | 2 | 2 | 4 | 8 | 16 | 20 | **40** |
| halves left free | 6 | 5 | 4 | 3 | 2 | 1 | 0 |

*(By hand only: each firm condition needs itself and its nine neighbours, so at most 512/10 = 51. The 40 is from the literature.)*

**So firmness is paid in things.** Nine halves are nine free yes-or-no things. Made firm, three halves hold one thing, five hold two, and six hold three. All nine hold hardly more than five.

### 3.4 What five channels can build

**One channel for each firm condition.** Let the channel ask "are all others as in this condition?" and hurry only the ways into it. If the conditions differ in three halves or more, no channel answers yes in the neighbourhood of another. ∎ Five channels give five conditions, for which six halves are needed. With n halves, each straying after T and called back in τ, such a condition lasts about

> T²/(n(n−1)τ). ∎

This is FK5's sum for any n. *Example,* T = 20 min and τ = 2 s: 33 hours for three halves, 10 for five, under 7 for six. **More halves make a condition weaker and not firmer,** as long as only one straying can be mended.

**A condition and its opposite on one channel.** Three halves, and the channel counts how many of the other two are on. Let a half stray after T against two, and return after τ if two call.

**Claim 4.** *If one channel serves both, then*

> lasting of "all on" × lasting of "all off" ≈ T³/(36τ). ∎

*Proof.* Let u₁ and d₁ be the speeds of turning on and off when the two others disagree. The logarithms of both speeds are straight lines in the same t. One runs from 1/T to 1/τ and the other from 1/τ to 1/T. So u₁d₁ = 1/(Tτ), wherever t lies in between. "All on" is lost if one of the two that stayed leaves during the straying. This gives T/(6d₁τ), and T/(6u₁τ) for the other. ∎

- **Evenly shared,** each lasts T/6·√(T/τ). *Example:* 82 minutes, where two channels gave 33 hours.
- **An uneven share is easier.** Evenness needs α near one and thus a very large L. At α = ½ the pair of 82 minutes becomes about half an hour and four hours.
- By Claim 3's words these are only just firm: when one has strayed, the others are undecided.

**Several groups.** Three groups of three take three channels and hold 2³ = **eight** conditions. Two channels are left, and no half.

**Claim 5.** *One counting channel alone can hold at most four conditions of this just-firm kind, and they lie in one row, like the steps of a ladder.*
*Proof.* Let S be the weighted count of halves that are off. A half that is off hears S less its own weight a, one that is on hears S. Each half has a border. Some prefer *on* below it (supporters), some above it (rivals).

Take two conditions with S < S′.
- *Supporters:* on in the second means S′ below the border. Then S is below it too, and the half is on in the first.
- *Rivals.* Let p be on in the first and off in the second, and q the reverse. In the second, let q stray. p must not prefer to leave, so S′ + a_q − a_p ≤ border of p < S. In the first, let p stray: S + a_p − a_q ≤ border of q < S′. The first says a_p > a_q + S′ − S. The second says a_p < a_q + S′ − S. Both cannot be. So one kind only.
- If the only rivals that differ are p's kind, everything on in the second is on in the first. Then S′ − S is at least a_p. But p at home in both needs S′ − a_p < border < S. Again both cannot be.

So as S grows, supporters only go off and rivals only come on. The case S = S′ goes the same way. Each half turns at most once along the row. Neighbours differ in three or more (Claim 3), so nine halves allow three steps and four conditions. ∎
*It can be reached:* three groups of three with equal weights and borders at 1, 4 and 7.

I do not expect a trained ladder, since it uses every half. What matters is the comparison: one channel orders conditions in a row, and only different questions can cross them.

**In all.** With five channels, eight firm conditions can be built and 40 cannot be passed. Where the most lies in between is open.

| Use of everything | Come and go freely | Held firmly | Channels left |
|---|---|---|---|
| no ties | 9 things | 0 | 5 |
| one group of three, one channel | 6 | 1 thing | 4 |
| the same, both sides firm | 6 | 1 | 3 |
| two groups, two exclusions | 3 | 2 | 1 |
| three groups | 0 | 3 | 2 |

### 3.5 Small things that add up

CCFK3 built this with an "and" of k halves. The count does it more simply. Let several halves be turned on by several small looks, each for a while. A way of another half hears on one channel how many are on, and each multiplies its speed by e^w.

*Example,* e^w = 5, and a turn once an hour if nothing is on:

| on at once | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| mean time to the turn | 1 h | 12 min | 2.4 min | 29 s |

Two together add (e^w − 1)² more to the speed than two apart. **"Nothing, nothing, and then it turns" needs no threshold.** It comes from the exponent. ∎ An "and" is needed only if one small thing alone must do nothing at all. So FK5's row "small things do not add up" is size, as CCFK3 said, and small size.

**What it cannot do.**
- **They must overlap.** If a small thing stays S on average, it is still there after a gap G with chance e^{−G/S}. Small things of two seconds do not add up over an evening.
- **The same thing again does not add.** A half that is on is on. A repetition makes it stay longer and gives the turn more time. To count repetitions, several halves must listen for the same look. With k of them, each turned with a small chance h, all are on after two looks 2^k times as likely as after one. It works, and I see nothing in the recordings that would pay for such look-alikes.
- **It fades.** While he simply sits there, the small things go off one by one and the turn is again as unlikely as before. This is a state and not a law.

## 4. Training data and objective

**Data and objective** are the brief's, unchanged: single Seamless Interaction recordings, both people in view, one of the two by lot in her seat with numbers that stand still, CCFB2's equation in CCFD2's chained form, the scene η_E given.

$$
\mathcal L=\mathbb E\Big[-\sum_j\log p\big(y^r_j\,\big|\,y^r_{<j},\ \Phi(s_t;x)^r,\ \eta_E\big)\Big]
$$

### 4.1 What a tie is paid

**Claim 6.** *A tie is paid, for each turn it bears on, by how unlike an ordinary moment the moment of turning is:*

> pay per turn = KL( what is held when it turns ‖ what is held at any time it could turn ) ≤ ln(1/y),

*where the tie is a yes-or-no question and y is the share of time in which the answer is yes.*
*Proof.* Let the speed be λ·f(s), with f averaging one over the time in which the turn could happen. Against a steady λ the score gains λ·E[f ln f] per second, since the time spent waiting costs both the same. Divide by λ turns per second. And f times the ordinary share *is* the share at turning moments. If the answer has two values, the largest gain is when all turns fall under yes, with f = 1/y. ∎
These are upper figures. They hold where places are plainly seen. Where they are guessed, both sides blur and the pay falls.

So **a channel earns the sum, over its ways, of turns times unlikeness.** *Examples,* four minutes:

| Tie | Per turn | Turns | Per recording |
|---|---|---|---|
| glances that exclude each other (another is on 30 % of the time) | ln(1/0.7) = 0.36 | 50 | **18** |
| speaking turns at 1.5 or 0.5 times its speed, by a mood that is there half the time | 0.13 | 40 | **5** |
| two halves that sometimes turn together, by a third half (§3.1) | 4.25 | 2 to 5 | 9 to 20, **but it costs a half** |
| a mood turns five times faster, a fifth of the time, because small things are there | 0.31 | 1 | **0.3** |

### 4.2 What training would build, and from what first use

A free ninth half earns 36 nat with a further cut of a pose and 65 with a mood (CCFK2).

1. **What always turns together becomes one half.** That gives a half back.
2. **Exclusions,** from quick looks that show. First use: glances and mouth shapes. *Steps of one thing* do better packed into two halves as 00, 01, 11, 10, without a channel. Rivals that all pass through "none" do not fit that square and take a channel.
3. **"While this stands, quick things turn otherwise."** Slow halves are *asked about*, quick ones *use* the answer. First use: speaking and smiles.
4. **Adding up rides along.** 0.3 nat cannot win a channel against 18 or 5. But if "how many of these are on?" is already asked for a quick way, the slow way hears it for one or two entries of L. Then 0.3 nat in some 43,000 recordings, about 13,000 in all, is ample for these. So I expect that *what adds up towards a turn of mood is what already changes how she speaks and smiles.* This can be read off L and n: one column, several entries in n, quick and slow ways together.
5. **A loose group of three, perhaps,** and for thrift. Suppose a mood shows in mouth, brow and liveliness, and each flickers by itself. The honest account is a silent leader and three followers: four halves, one channel. A group that calls itself back needs three halves and one channel. *Example:* each strays after 30 s and is back after one. The group forecasts worse by about 6 nat per recording, because the two others waver whenever one strays. The half it saves is worth 36 or more. **So the group wins** as long as straying is rare. At 10 s it costs about 23 nat, and the case is close. The group also has a plain start, by the square, where a silent leader must first be guessed.
6. **Not a third half for joint turns,** unless there are more than about 36/4.25 = 8 joint turns in four minutes.
7. **Not two channels for a group firm on both sides.** The second channel serves only for the moment when two of three have strayed. In the first example of point 5 that is one or two moments per recording.

**Who ended the stay?** If a scene holds two smiles off for four minutes, "called back" and "held by the scene" look alike. A group is told from this only by *returns*: a half strays while the others stand and is back quickly, and again a second time in the same person. A stay without strayings teaches no group.

**Are six quiet channels enough?** Just. Two exclusions, one mood that is asked about, one group and one late answer make five. The late answer cannot share with the mood's question: a factor for *his* half would change every other use of that channel. I would keep six and not ask for more now. If all are in use after training, more come at 36 numbers each.

**Beyond a portrait and a slow graded state** it pays for this: how soon something turns depends on *which* other things stand. A graded state can hold a count. It cannot say that a strayed thing is called back while two others stand.

**A real absence, in one sentence.** Her groups go on calling their halves back and her small things go off one by one, at a speed σ that nothing here teaches.

**Removal (Principle 5).** *One quiet channel's L at zero:* all ties that ask its question vanish together, and no other. If exclusion of gazes goes and the mood's effect on speech goes with it, the two had shared a question. This prediction comes from Claim 1 and is easy to refute.

## 5. What could no training result show, because this forbids it?

| Forbidden | Kind |
|---|---|
| that conditions a single half apart, or two, both call back what strays | **form:** it follows from a half that does not read itself, in any table of speeds |
| more than 40 firm conditions | size, by the same reason |
| that two questions are asked on one channel | size. A further channel frees it |
| that how firmly someone holds together is free of their pace, on a channel that counts | **law,** small: g multiplies the constant too (§3.2) |
| that the same small thing, repeated, counts up | size. It takes look-alike halves, and I see no pay for them |
| that small things add up after they are gone | **law** in effect, for everything that is over. Something must still be held |
| that one half turns two at once in *two people* | law (FI2) |

*Can the repetition be built from the halves there are?* Yes (§3.5), so I do not call it a law about people.

## 6. How it differs

- **Attention** also has channels in which one weight pattern serves many outputs. But its question is asked anew each time about contents. It has no answer that stands until something turns.
- **State-space models** count well: a leaking sum is their natural element. They would do §3.5 with less, also for repetitions. They do not call back a strayed part unless they are gated.
- **Memory networks.** A Hopfield network is the near one. It stores conditions as resting points and calls strayed parts back. Its later forms, with higher powers of the overlap, store many more. "One channel for each condition" is the hard limit of that idea. Here, though, the resting points are not stored from examples. They are what is left when speeds were learned from a forecast, and there is doubt about them in another person.
- **Nearest earlier designs.** FG3 had one factor for each pair of parts and no "all". FK6 had Claim 3 (exclusion) and Claim 4 (nine channels for all pairs). FK5 had the group of three with two channels. *New against them:* the count, the bound of three apart, one channel for both sides with its law of sharing, Claim 5, and pay by turns.

**Relatives, plainly.** Most pieces are old.
- That patterns must lie three apart for one error to be repaired is the first theorem of coding.
- Claim 6 is known in the study of nerve cells as the information carried by one event (Brenner and others 2000). There it measures a cell. Here it ranks what training will build.
- Many small marks with a combined effect are studied in the biochemistry of proteins with many sites. Gunawardena (2005) found that they make a good threshold but can make a poor switch. §3.5 agrees: the speed rises steeply, and the turn itself is still by chance.
- I looked once for a result like Claim 5 on networks with a single coupling pattern and found none. The search was one query, so "may be new" is weak.

## 7. Verdict

**It explains and changes nothing:** three equations, six assignments, 512 shares, fourteen channels. To take over, in this order:
1. *A channel is a question.* Two ties share it only if they ask the same.
2. *Quick turns buy channels, slow ones ride along* (Claim 6).
3. *Firm conditions lie three halves apart* (Claim 3), so firmness is paid in things.
4. "Small things add up" leaves the list of laws for good, with its two limits.

**What it means for her.** In these lines she can have many passing things or a few that hold, and not both. With recordings of four minutes I expect the first, with one loose group at best.

**The main doubt.** Claim 6 ranks ties for halves that are plainly seen, and moods are not. How much blur takes from the mood's 5 nat, and whether two exclusions leave room for it at all, no algebra here decides.

**Open**
1. The most firm conditions five channels can hold, between 8 and 40.
2. Whether training ever moves a channel from counting to "all". If it does not, exclusion still works, since a second one is seldom on, and groups stay loose.
3. Whether g on counting channels does harm, or whether training simply keeps L small there.
4. Whether real moods show in three places that flicker by themselves. The loose group hangs on that.

## Sources and what was read

**In the repository, in full:** the common instructions, problem-core-operation.md, the FL brief, Report 162, FK1, FK5, FK6, FG3. **Nearly in full:** the three critiques of round FK (a short stretch missing near the end of CCFK1). **In part:** brief.md (Goal, Principles, part of the foundations section), CCFB2 §1.3, extracts of CCFD2, CCFE2 and CCFG2 §2.0. **Not read:** FK2 to FK4 themselves, which I know through the critics; seamless-interaction.md; all other earlier designs; the other files of this round.

**On the web, search extracts only; no paper was opened:** [Östergård, Baicheva and Kolev 1999, codes of length 10](https://scilit.com/publications/5cf50db67e66c807a265dcdbece103f1) and [a later paper on the same codes](https://arxiv.org/pdf/1104.4013), for the 40 (due to Best, shown unique by Litsyn and Vardy); [Brenner and others 2000, Synergy in a neural code](https://arxiv.org/abs/physics/9902067); [Gunawardena 2005, multisite phosphorylation](https://pmc.ncbi.nlm.nih.gov/articles/PMC1253599). A search for products of gates in the speeds of continuous-time Bayesian networks found nothing nearer than models with one factor per condition. **From memory:** the smaller entries of the table in §3.3, Hopfield networks and their later forms, the count of free directions in a table of given rank.

**Taken over without checking:** 36 and 65 nat for the ninth half (CCFK2), 43,000 recordings, fifty glances (FK1). **Rough:** the lasting times in §3.4 hold only while straying is much rarer than return; the 6 and 23 nat in §4.2 assume plain halves and mirrored speeds; every number of turns in §4.1 except the glances is my own example.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.