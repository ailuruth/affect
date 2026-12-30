# GY1. The no

## 1. The idea

*When she wants something, evenings like this one come to mind, each with everything that came after it. Your closed face does not forbid her anything: it changes which evenings come to mind. She lets go when those in which she went on ended worse than those in which she let be, and goes on when they did not.*

A no is therefore not a message, a kind of piece or a price. It is **a change of place:** a moment ago she stood before an open face, now before a closed one, and other things have happened to her there.

$$
\textbf{(1) living}\qquad x\leftarrow\big[\,x+\kappa(x)+T(y)\,\big]_+
$$

$$
\textbf{(2) recalling}\qquad \hat x(s)=\Big[\,x+\sum_i\operatorname{softmax}_i\big(q_s\!\cdot k_i\big)\,d_i\Big]_+,\qquad d_i=\sum_{j\ge i}\Lambda^{\,j-i}\,\Delta_j
$$

$$
\textbf{(3) doing}\qquad \text{speed}(s\to s')=r_q(s\to s')\;e^{\frac12\,\mathbf 1\cdot[\hat x(s)-\hat x(s')]}
$$

| Sign | Meaning |
|---|---|
| **x** | how hard each need presses, a row for each; 0 is enough |
| **κ** | how each need runs by itself and shifts the others (04-the-needs-as-given.md) |
| **y; T** | what reaches her now; what a body takes from it at first touch |
| **Δ_j** | what T did to x at moment j, in truth, after the floor |
| **i, j** | moments she has lived; one of them, "nothing known", has d = 0 |
| **d_i** | all that has touched her since moment i, need by need; it goes on growing after i is over |
| **Λ** | how fast a touch stops counting for a moment before it: for each need, the time in which it comes back or dies down by itself |
| **q_s, k_i** | the moment, now with deed s, and then: her picture of the other (operation.md), the things there, the deed, x, and *e*, the touches of the last while, faded by the same Λ backward. Two trained maps turn it into q and k |
| **x̂(s)** | what would press on her after s, as far as she has lived it |
| **r_q** | people's pace of turning from this to that in such a moment |

Mood is no separate thing here. It is *e,* what has touched her lately, and it acts by choosing what comes to mind.

*Gone from the fifth state:* all rules, the curve B, the table (α, δ), R₀, H, home, the bend and the chosen numbers. **Gone with them:** idle thoughts, and looking forward to a named day. The form does less.

## 2. State, trained, lived, inborn

- **State:** x; the moments with their d; the picture of the other.
- **Trained:** the maps to q and k (so also how sharply likeness counts), the place of "nothing known", r, and the sizes of those touches that come from a face or voice.
- **Lived:** every moment and its d. Nothing else changes in her.
- **Inborn:** κ and Λ, from the table of needs; the direction of T.

**T, with its sources.** Food, water, warmth, rest, hurt, nausea: the table. A face that was with her and goes still or away: the still-face finding, over 80 studies (R19, Mesman 2009, abstract). A warm or a forbidding voice: at five months infants smiled more at approving voices, and what bad feeling they showed came rather to forbidding ones, also in languages they did not know, except Japanese (Fernald 1993, abstract; small). Someone in pain: concern is seen from three months on (Davidov 2021, abstract). Nothing in T says that somebody *does not want* something.

**The numbers**

| Number | From where |
|---|---|
| ½ | a unit: it fixes what "1" of pressing means |
| step of 100 ms | operation.md |
| κ, and Λ where a need's course is measured | read. *That one time serves both is my form.* For it: animals bind a taste to a sickness up to 12 hours later (10.1101/2025.11.08.687292, abstract) |
| Λ for needs raised by events (safety, being valued, own will) | **not known** |
| sizes of face and voice touches | trained |
| sizes of bodily touches against each other and against these (a missed meal against a sad face) | **not known, about eight** |

**Chosen: none. Missing: about a dozen.** The values below are made up to show the steps. What cannot be read is part of who she is: people differ in it. Somebody must then still say it.

## 3. Training

**On** pairs of people (Seamless Interaction and the like). Each of the two gets an own x and an own store, empty at the start. **Goal,** as in operation.md: foretell each one's next look and next turn,

$$\mathcal L=-\,\mathbb E\sum_{r,t}\ln p\big(y^r_{t+1},s^r_{t+1}\,\big|\,\text{all before}\big).$$

Nothing is rewarded. The gradient runs through (3), the softmax and d into the maps and the social part of T.

**They can teach** what counts as a like moment, the ordinary pace, and how people give way in small things. Talk is full of these: a topic not taken up, eyes that go aside; and the other drops it, or does not.

**They cannot teach** hunger, days, what follows after hours, or real hurt. Strangers in a studio are polite; from them she learns to give way more readily than people do at home. No piece there is older than an hour, so how *age* counts in likeness stays untrained. x is never measured, only guessed from what people do. The rest comes from the table of needs and from living.

## 4. What comes out

### In general

Write Δ for how much less would press on her after letting be than after going on; the balance between the two is e^Δ times what is usual. With all recalled moments alike,

$$\Delta=\underbrace{h}_{\text{his face, if she goes on}}+\underbrace{\min(b,\,x_{\text{him}})}_{\text{his turning back, if she lets be}}-\underbrace{\min(p\,w,\,x_{\text{want}})}_{\text{what going on has got her}}$$

*(h is added, so the floor does not cut it; b and w are taken off, and nothing falls below 0.)* Her listening hangs on four things, none written for it:
 **what his face did when she went on,** which never runs dry, however content she is; **whether he came back when she let be,** and only as far as she lacks him; **whether going on ever got it;** and **which evenings come to mind,** which her need decides too, since x stands in q.

e^Δ is never 0: at every strength she sometimes does not listen. And only the *difference* between the two sorts of evening counts. **A no that looks the same whatever she does weighs nothing.**

### (a) She wants another round, he does not

*Made-up touches.* The round takes 1.0 off "the new and play". He turns away: +.3 on closeness. He is sharp or worn: +.6 on safety or caring. He turns back warmly: −.5 on closeness (lack there .8). Shares are what the softmax gives.

| | Going on | Letting be | Δ | e^Δ |
|---|---|---|---|---|
| **First time.** No closed face lived yet; open evenings (.7) and "nothing known" (.3) come | −.70 | 0 | −.70 | **.50** |
| She goes on. He sighs, turns away, no round: that moment now holds +.9 | | | | |
| **A minute later** it is the likest there is: .6 · .9 − .3 · 1.0 | +.24 | 0 | +.24 | 1.27 |
| **Third time:** .75 · .9 − .2 · 1.0 | +.48 | 0 | +.48 | 1.61 |
| She lets be; later he turns back: that moment holds −.5 | | | | |
| **Next evening:** the same, and .6 · −.5 | +.48 | −.30 | +.78 | 2.17 |
| **After weeks:** .9 · .9 − .1 · 1.0; .9 · −.5 | +.71 | −.45 | +1.16 | **3.2** |

*The first no is not heard. It becomes one by what follows.*

**After weeks, with one thing changed**

| | Δ | e^Δ |
|---|---|---|
| Bored for days. Bored evenings come to mind, and in those a round took off 2.0: .5 · .9 − .5 · 2.0 = −.55, against −.45 | −.10 | .90 |
| She has had enough of him today: his turning back takes nothing off | +.71 | 2.0 |
| He has always given in at the fourth asking: +.9 − 1.0 − .5 = −.6; .9 · −.6 − .1 = −.64, against −.45 | −.19 | .83 |
| He plays on politely and shows nothing | −1.0 | **.37** |
| He is sharp these weeks whatever she does: .71 − .81 | −.10 | .90 |

- **Need does not outshout his face. It changes which evenings she is reminded of.** *Take x out of q and this is gone:* longer boredom then hardly makes her deafer. No single gauge of "want" can do it.
- **Listening has two roots:** his coming back, which fades when she has enough of him, and his face, which does not. On an evening when she wants nothing from him she listens only for his sake.

*Only put in:* that a hurt face weighs and a warm one eases; every size, so every figure. *Not put in:* that the first no goes unheard, that listening comes earlier each time, the two roots, that need works through memory, that yielding late teaches her to press.

**Against what is found** *(I knew some of this before I wrote, so it is no forecast):*

- Obedience at 9 to 12 months went strongly with how sensitively mothers answered, and not with how often they commanded or stepped in by force (Stayton 1971, abstract; 25 infants). *Here:* commands are in no line, b is.
- Children of three and four did more of what their mother asked after she had been trained to answer their play well, **and also after she had not interacted at all,** than after ordinary free play (Parpal and Maccoby 1985, abstract; 39 children). *Here:* the first raises b, the second x_him, the two halves of min(b, x_him). One small study, and its authors weigh several explanations.
- At home, mothers gave way in 2.5 % of cases where the child had hurt someone, 7.0 % where it might hurt itself, 10.3 % where it made a mess; children stopped at once in 59, 42 and 46 % (Dahl 2016, results read; 26 families). *Fits* for the first against the third. **Against me:** stopping at once did *not* rise from 14 to 24 months (p = .32). My "earlier each time" is a course within one matter, which nobody measured there.

### (b) She looks up before she asks

*I did not design this.* Suppose looking at his face is among the things she can do, and he is open half the time.

- *Asking straight:* half the moments hold −1.0; in the other half he was disturbed, +.6, and she got nothing. Mean **−.20.**
- *Looking up first:* half hold −1.0, since she then asked. In the other half she saw a closed face and, by (a), mostly let be: about 0. Mean **−.50.**

Looking first leaves .30 less to press: 1.35 times as often. The gain is there because d holds *everything* that came after, also what she herself did on seeing his face; so plain averaging already values finding out. **His no moves forward,** from the sharp word to the turned head to the look she takes before she speaks. *It does not come out* if he hides his face, or while she does not yet let be at a closed one. *Put in:* that looking costs nothing.

### (c) She wants him, and he wants to be alone

Closeness 3 after a week apart. Staying close to a closed face: he gets up and goes, +.9. Letting him be: he comes by himself an hour later, −1.5.

Does she ever connect the two? Λ for company runs over hours. *With 8 hours, made up:* e^{−1/8} = .88, so the moment of letting be holds −1.32. Then Δ = .9 · .9 + .9 · 1.32 = .81 + 1.19 = **2.0,** 7.4 times. *With a memory that bridges a minute* it is e^{−60}, and she could never learn it.

*If he never comes when she lets him be,* the second part is 0. If besides that clinging holds him one time in three (−1.0), Δ falls to .9 · (2 · .9 − 1.0)/3 = **.24,** 1.27 times.

**So what lets her leave him in peace is that he comes back.** Long missing does not in itself make her cling: it makes his return worth *more.* She clings where being left has never ended. I had expected that the greater need always listens less. That holds for what he does not give himself, such as a game; for himself it turns round.

**In short, she does not listen** the first time; when he does not show it; when going on has mostly got it; when he is the same to her either way; when a strong lack brings back the evenings on which it went well; and otherwise now and then.

## 5. What comes out wrong

1. **She never knows that he does not want it.** She knows what comes after a face. Someone who suffers in silence is overrun, and nothing corrects it. *This is the worst, for it falls on the most considerate.*
2. **Alone, his no wears off.** He was hurt when she opened his diary. Alone with it, that evening still comes to mind, because the book is the same, and holds her back somewhat. But each unseen reading brings something new and no face, and soon these are the likest. *Conscience does not come out.* If he finds out later, only moments Λ still reaches take it in.
3. **Whoever gets sharpest is heard best.** Fear and care count in one sum. She can be cowed, or learn to ask when he is too tired to be sharp.
4. **"Never again" is one evening like others.** A reason or a given word does nothing.
5. **Today almost none of it works.** *Kind* and *their distress* are blank in operation.md; only his turning away reaches her. By the values above h is then .3 and not .9.
6. **Someone who has changed for good is believed late,** since age in likeness is untrained. **And she never broods on a no:** it comes back only when she is about to do something like it.

## 6. How she is changed by living

Only by moments and what came after them. The maps, κ, Λ and T stand still after training. His no can grow, wear off, and differ from another person's, because his face stands in q.

- *What a face did stays bound to it:* after 14 occasions trust learned from a face was there at once, and about 57 % of it a week later (R13.10; 46 adults, one study for the week). It spreads to strangers in step with likeness (R13.11).
- *Learned over weeks it stays, in one sitting it mostly goes* (R17.8: 87 against 30 % after three weeks; money, not affection). **The lines do not give this:** twenty noes in an evening count as twenty. ✗
- *A thing's worth for a need is learned in that need:* until a food had been met under an appetite, that appetite did not change how animals worked for it (10.64898/2026.06.14.732213, abstract). This comes out unasked, since Δ is taken after the floor and x stands in the key: what she only ever got when she had enough is worth nothing to her until she has it once in want.

## 7. Nearest relatives

**Neural Episodic Control** (Pritzel 2017, arXiv 1703.01988; method and set-up read) also keeps what was lived, looks it up by likeness and answers with what came after. *Different:* its answer is one score; here it is a change in each need, whose worth is settled only now, by x and the floor. Its question holds no lack; here her lacks choose what comes. It takes the best deed; here deeds only come sooner or later. Its horizon (100 steps, .99) is picked; here each need brings its own.

**Attention:** line (2) is attention over her own life. But there a value is fixed when written; d_i goes on growing, and only so can an evening turn, in hindsight, into one in which she should have stopped. **State-space models:** x and *e* are such, and alone keep no single evening. **Memory networks** read out what was said; here, what it did to her.

*Honestly:* each part is known. New, as far as I looked, is that the present need is at once question, floor and horizon.

## 8. Defended to the last, doubted most

**To the last:** that his no is a place and not a thing, and that d holds all that came after.

**Most doubted:** (1) *T for a hurt face.* Here a critic should look for the old rule. I hold it to be a sense and not a rule, because it says nothing of what she then does; but without it only b is left, and she listens only for what she gets. (2) *One Λ for "comes back" and "is bound to what went before".* It carries (c) wholly and rests on one comparison from animals. (3) *The averages.* Each evening is credited with all its aftermath, much of it chance; in the first weeks she will be superstitious about his face.

**My own sources.** *Read in part:* Dahl 2016 (10.3389/fpsyg.2016.01448); Pritzel 2017. *Abstract only:* Stayton 1971 (10.2307/1127792); Parpal and Maccoby 1985 (10.2307/1130247); Fernald 1993 (10.2307/1131209); Davidov 2021 (10.1111/desc.13016); the two preprints above. *From evidence/, not reopened:* R13, R17, R19. **Refused:** learnmem.cshlp.org.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
