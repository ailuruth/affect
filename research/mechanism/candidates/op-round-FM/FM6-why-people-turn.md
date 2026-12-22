# FM6: the reason why people turn

Designer FM6, round FM, 2026-12-22. Starts from FK2 §3.7 ("she turns as often as people do, without their reasons"). Builds on FI2, FL2, FL6 and the critiques of round FL. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The idea.** Today a person's state says *which of 512 ways* someone is in. Here it says *what they are still with*: up to four past moments, each kept whole. To turn is to give one of them up for another. So a turn does not *get* a reason afterwards. The new place **is** the reason, or it is one of a few places that belong to nothing heard.

**What comes out**
- **One rule for three sources** (§1). What takes a seat is what is happening now, what the other is taken to be still with, or nothing heard. Their rates add, so each turn carries an honest share for "it had no reason".
- **It can say things the present lines cannot** (§3.1): what a remark was *about* goes on mattering after it is over, and what concerns it can end it.
- **The ordinary speeds shrink to two things** (§3.4): how readily something is let go in a moment that holds nothing, and eight speeds for turns with no heard reason.
- **The weak point is a number this project already has.** Words foretold a listener's face with an R² of 0.0017. On that evidence most turns would stay without a reason (§3.3).
- **Hearing reasons and keeping them are two things.** The present operation can have the first for about 180 numbers. Only the second makes this a rival.

## 1. The operation

A **moment** j is one window of 100 ms. **h^r_j** = Qᵀx^r_j is what it was for person r, in twelve numbers between −1 and 1. ĥ is h with a 1 added. **U** is a set of eight learned contents that belong to no moment. s = (s₁, …, s₄) says what r is still with, each s_p a past moment or a member of U. s^{p→j} is s with seat p given to j.

$$
\textbf{(1)}\quad \Lambda^r[s,s^{p\to j}]=\Big(\underbrace{[\,j=\text{now}\,]}_{\text{happening}}+\underbrace{e^{\beta}\sum_{\bar s}c^{\bar r}(\bar s)\,[\,j\in\bar s\,]}_{\text{what the other is still with}}+\underbrace{e^{\,\epsilon_j}[\,j\in U\,]}_{\text{nothing heard}}\Big)\;e^{\,(g^r\odot\hat h^r_j)^{\top}\left(A\,\hat h^r_{s_p}+B\sum_{q\ne p}\hat h^r_{s_q}\right)}
$$

$$
\textbf{(2)}\quad c^r\leftarrow\Big\lfloor \frac{1}{p^r}\;c^r e^{\Delta t\,\sigma\Lambda^r}\odot D^r(y^r\,|\,y^r_-)^{\,a^r}\Big\rfloor_{512},\qquad z^\bullet\leftarrow z^\bullet+\frac{1}{h^\bullet}\odot\nabla_{z^\bullet}\ln p^\bullet
$$

$$
\textbf{(3)}\quad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ},\qquad y^\circ\sim D^\circ_{s^\circ}
$$

(In line (2), h^• is the evidence of the present operation and not a content.)

**Line (1) in words.** *How readily does j take the seat of what is there?* It is an attention score. The question is asked by what the person is still with, the answer is given by what might come next. **A** asks what j means to the thing it would replace. **B** asks what it means to the other three. The score is lived as a rate, so most of the time nothing changes.

**Line (2)** is the present one. p is the forecast of the look, taken before anything is dropped. ⌊·⌋ then keeps the 512 arrangements with the largest shares and scales them to sum to one.

**D** is the present D with another middle: C_s = b + P(l ⊙ Σ_p M h_{s_p}). *Being with nothing shows nothing,* so b keeps its meaning.

**What a moment holds (x).** Everything is counted from what is usual for that person. Nothing is zero.

| Of whom | What | Numbers |
|---|---|---|
| the other | the look of the last 0.8 s, as in ξ today | 32 |
| each of the two | voice: height, loudness, how much of the time voiced, hoarseness, unevenness | 5 |
| each | how unexpected the last words were, given what was said before | 1 |
| each | what the last phrase was about, as a point in a fixed space of sentences | 16 |

Timing needs no entry. When a voice stops or a phrase ends is in the windows themselves. That someone *has been* silent is known because the stopping is still held. **A person's own look is not among a person's own moments.** §4 says why.

**Marks.** *Heard:* a = 1. *Lost while together,* or not measured: a = 0, and his entries in x are 0. A moment without him still holds what she says. Then p = 1 and his numbers wait. *Absent:* the same, his table does not hear her, and σ is untrained (`own.time`).

**Count.** Three equations. **Seven assignments:** Λ, c, p, z^• with its evidence, her place, her look, and his file between meetings, as today. Recordings use the first four. Qᵀx is a product written in place. A critic who counts the cut to 512 apart has eight.

**A share** means *how sure* she is about what he is still with. Her own seats say *what*. In living only the states and his numbers move.

## 2. What is learned

| | Numbers |
|---|---|
| Q, from 76 entries to 12 | 912 |
| A and B, 13 × 13 each | 338 |
| U: eight contents and their speeds; β | 105 |
| M (12 to 8) and P (8 to 30) | 336 |
| the rest of D | 1,314 |
| starting shares over U and "nothing" | 9 |
| starts of z and its evidence; day spreads | 86 |
| **all** | **3,100** |

The present operation has about 2,550. **Gone:** the nine parts, ℓ, L, n, ν, μ, m and the quiet channels, together 648 numbers and eight kinds of thing.

*Borrowed and not counted above:* a frozen sentence model and a small frozen language model, which turn words into seventeen numbers. They have millions of weights that others trained.

**The seats have no names and no weights of their own.** All four obey the same A, B and M. More seats would add no learned number. What makes one quick and another slow is *what is in it*.

## 3. What can be shown by hand

### 3.1 What can now be said

**Claim 1.** *In the present operation, once a remark has left ξ, it can act on her in at most 512 ways. Here it acts through twelve graded numbers for as long as it is held.*
*Proof.* There, given her picture of him and all later events, her future depends on her place alone. Here it depends on h_{s_p}, which stays exactly as it was until it is replaced. ∎

**Claim 2 (it ends when what it was about is taken up again).** *Let two remarks be about +v or −v, and let a later phrase be about +v or −v. "The later phrase ends the earlier one if both are about the same thing" is one entry of A. No single gate that adds what is held to what is heard can say it.*
*Proof.* Take A = αvvᵀ. The exponent is α for equal signs and −α for unequal ones. A gate σ(w·h + u·x) would need w + u and −w − u both above a threshold, and w − u and u − w both below it. The first pair sums to zero and so does the second. ∎

The present lines can do this for one matter with two of the nine halves, and for each further matter with more halves. Here one A serves matters that no recording contained, as far as twelve numbers tell them apart. *Whether a phrase soothes or deepens is not written.* The sign of A is learned.

**Claim 3 (against attention).** *Take one seat, no looks, and moments as the only source. Let π_{jk} be the chance that k replaces j. The share of moment j now is*

> **(the chance that j was taken up) · Π_{k after j} (1 − π_{jk}).**

*In one layer of attention, the ratio of two moments' weights does not depend on any third. Here a third moment can remove one and spare the other, for good.* ∎ Two layers can learn to imitate this. They then hold no share that sums over the possible courses.

**With the same moment as he.** When she takes what he is still with, both are with *the same thing*, each from their own side: he said it, she heard it. The present operation can put two people into the same place, but not say that it is about the same thing. The rate reads his arrangement linearly, averaged over the guess. No share stands in an exponent.

### 3.2 A turn has a reason, or is known to have none

**Claim 4.** *Let a seat turn in this window. The chance that its reason was j is j's rate divided by the sum of all rates. A strong reason clears the unheard ones.*
*Proof.* Rates of exclusive events in a short window. ∎ This is FI2's point that a sum explains away and a product does not. FI2 needed an extra term for it. Here it is the form.

*Example.* All unheard turns together: 0.01 per second. A remark that grips takes a seat at 0.2 per second: the turn had a heard reason with chance 0.95. A bland one at 0.002: 0.17.

**Hindsight comes free.** The reason is the place, so every later look weighs it again. If he goes on looking as one does with u and not with j, the share moves to u. *But only looks tell.* Two remarks that show alike keep the odds they had at the start. So she may be sure *that* something is still with him and unsure *what*.

**In her** there is no doubt. She turned to a moment, or to a member of U, and which one is a fact.

**What "reason" does not mean.** FI2 §3.1 holds here too: whatever unseen thing drives both people, some law in which each is moved only by what was shown fits equally well. A reason here is *what the next state is copied from*. It is no proof of cause.

### 3.3 What a heard reason is worth, and how often there is one

Let a person turn f times in a recording. Let a share q of the turns come in the share φ of windows in which something gripping is heard, and the rest evenly. Against one even speed, a law that knows these windows gains

> f·[ q′ ln(q′/φ) + (1 − q)(1 − φ) ln(1 − q) ], with q′ = q + (1 − q)φ. ∎

*Example,* f = 8 plain turns, nat per person and recording:

| | q = 0.17 | q = 0.5 | q = 0.8 |
|---|---|---|---|
| φ = 1/12 | **0.9** | 5.6 | 12.6 |
| φ = 0.22 | **0.4** | 2.8 | 7.1 |

This pays for *when* and needs no hidden thing to be inferred first. **The present operation earns the same,** if voice and words are added to ξ.

**What do the recordings say about q?** Two things in the project's notes, both sobering.
- *Laughter.* About 2.4 laughs in a conversation of 61 utterances, and a listener laughs 0.3 to 2.0 s after an utterance in 1.4 % of cases. So about 0.85 of the 2.4 laughs fall there. By chance it would be 2.4 · (61 · 1.7)/(2 · 240) ≈ 0.53. Solving 0.35 = q + 0.22(1 − q) gives **q ≈ 0.17**. (Rough: the two counts may use different measures, and this uses only *that* something was said.)
- *What is said.* Words foretold the change of a listener's face with R² = 0.0017, and a later critique puts the true share at 0.0005 to 0.0009. That is ½ · 0.0017 · 61 = 0.05 nat per conversation, or some 1,100 nat in 21,500 conversations, and 330 to 590 by the critique. The meaning entries of Q cost 2 · 16 · 12 = **384 numbers. On this evidence they stand on the edge.**

Two things speak for more. That instrument asked how a remark changes a face *on average*, and not given what the person is still with. If A matters, averaging hides it. And nothing was measured about the voice. Neither is evidence.

*From outside:* in 1,469 recorded calls, a speaker's words grow less surprising up to a listener's "yeah" and more surprising right after it (Bergey and DeDeo 2024). So surprise and timing go together. It is about short words of assent, not about faces.

### 3.4 What is left for an ordinary speed

A seat empties itself when a window that holds nothing takes it. Then h_now = 0 and only the constant speaks. So in silence a held thing j is left at the rate

> **e^{A₀·ĥ_j + (the same for the other seats, by B)} + Σ_u e^{ε_u + …},**

where A₀ is the row of A that belongs to the constant. The first term is *letting go*, and it depends on what is held. The second is *turning to something for no reason she could name*.

- **What lasts, lasts because nothing that came could take its place.** That is a claim about what follows a moment and not about how old it is. In reports by students, how long a feeling lasts goes with how important the event was and how much one goes on thinking of it (Verduyn and Lavrijsen 2015).
- *Example.* Stays of one minute in ordinary talk, half of them ended by something heard. In silence the same stay is two minutes. The present ℓ gives one minute in both.
- **FL2's fault has a smaller home.** A scene that holds people spoils A₀ and the eight ε, and leaves the rest of A. In training, played scenes lean these.
- At q ≈ 0.17 the ordinary speeds still make **five turns in six.** Then this design says honestly that most turns have no reason she could hear, and changes little else.

**Her turns without a reason.** In recordings, U means *there was a reason and we did not hear it*. In her it means *there was none*. This is a change of meaning that no training can check. I keep the learned speeds, so that she turns as often as people do. Lowering the ε would make her more reasonable and less alive.

### 3.5 While he simply sits there

- He says nothing and rests: x ≈ 0. Her seats empty one after another at the rates of §3.4, members of U come and go, and she joins what she takes him to be still with. Nothing grows.
- **Old differences fade.** *All contents lie between −1 and 1, so every rate has a floor. Then there is a chance ε > 0, the same from every arrangement, that all four seats are given to "now" within one window. So two arrangements under the same moments differ by at most (1 − ε) as much after each window.* ∎ This is for the state before looks are weighed. With looks weighed in I have not shown it.
- FL6's Claim 1 carries over: p is taken before the cut and sums to one over looks. So at the true numbers the mean step in z^• is zero, up to what earlier cuts have dropped.

### 3.6 Late words

The live recogniser gives a word about 0.57 s after it ends. If he laughs sooner, his laugh comes *before* the machine has the word, and it is booked as reasonless. Voice does not wait. **And for what matters most, his answer to what *she* says, there is no delay,** since her words are known beforehand. In training, the words of the one in her seat should therefore come at their true times, and the other's when the recogniser would have given them.

## 4. Training data and objective

**Data.** As in the brief: single recordings, both people in full view, one of the two by lot in her seat with the numbers of the session's other recordings. The voices and words of both are shown and never scored. Only features are used, no labels.

**Objective.** CCFB2's equation in the chained form, with nothing added:

$$
\mathcal L=\mathbb E\Big[-\sum_j\log p\big(y^r_j\,\big|\,y^r_{<j},\;x_{<j},\ \Phi(c,z)^r\big)\Big]
$$

**The order in which it is paid**
1. D, and the voice of the person asked about: a speaking face is mostly speech.
2. The other's look and voice, taken up at once. *This is first-order pay.* The present halves must be inferred from their own effects before they can help. Here the content of a place is measured, so a seat that takes it with chance τ already shifts the next forecast by τ·M h. It needs M and Q to start unequal and away from zero.
3. When things turn (§3.3).
4. How long something is held, and what ends it. *Example:* a mood ends with the one related phrase among forty. A law that favours it five to one gains ln(40 · 5/44) = 1.5 nat over one that treats all forty alike. A has 169 numbers. So one such ending in every 380 recordings breaks even. For faint moods much less is gained.

**What it pays for beyond a portrait and a slow graded state:** the same phrase does something else a minute later, because of what the person is still with. A graded state that adds what it hears cannot say it (Claim 2).

**What would training rather do with four seats?**
- *Copy poses.* If a person's own look were part of a person's moments, a seat would point to the window in which a pose began and hold it. By CCFK2's figures that pays 105 to 275 nat, more than any mood. The "reason" for a face would then be that very face. Hence the exclusion. Poses must now go through U, eight for everybody, and they will take seats there.
- *Mark speaking.* One seat will probably do so.
- *Know the prompt.* What is said gives away the scene. The role is given in training as known, which takes only its average part.
- *Fill up.* Neighbouring windows hold nearly the same, so one gripping remark can take all four seats. B can learn to prevent it. If it does not, the number of seats a thing holds is a rough *how much*.

**Do turns pay for themselves?** A turn costs its surprise in time, plus the naming of where it goes: ln 8 for U, and *nothing* for a heard moment, since its content is known. So reasoned turns are the cheaper ones.

**Removal (Principle 5).** *Take the words out:* the forecast hardly changes, and what ends a mood no longer depends on what is said. *Set A to its constant row and column:* she is still moved, but nothing said later concerns what was said before. *Remove β:* she is moved only by what he does, never by what he is still with.

**A real absence, in one sentence:** what she was still with when he left stays whole or is let go, and nothing here teaches how fast.

## 5. The three questions

| | Present operation | Here |
|---|---|---|
| **What lasts, and why?** | a place, because its turn is slow | a moment, because nothing that came could replace it |
| **What is in doubt?** | which of 512 arrangements | which past moments he is still with, or that nobody heard one |
| **How does he reach her?** | his look, times what she takes him to hold | what he shows and says takes a seat; or she joins him in what he is still with |

**His face, his day, his mood, or wandering?** Only partly answered. A mood whose reason was heard starts with better odds. *Example,* by FL6's race (at most 4.8δ² of evidence for the mood): at a starting share of 0.2 it wins from δ = 0.54 on. If the remark lifts the share to 0.4, it wins from √(ln 1.5/4.8) = 0.29 on. ∎ A mood he *brings with him* has no heard reason, and nothing changes for it. And if she does take his mood for his face, what he said still takes a seat in her. So one of the present laws is loosened.

**The present operation with the same ears** would get §3.3, §3.6 and the 0.29 as well, for 22 · 8 = 176 further numbers in Q. It would not get Claims 1 to 3, the shared moment, the sum of §3.2, or a stay that depends on what follows.

## 6. What could no training result ever show, because this forbids it?

| Forbidden | Kind |
|---|---|
| that somebody is moved by their own face | **law,** chosen against pose copies. The largest price |
| that how someone speaks is a sign of their state | **law.** Voice and words are given and never scored. Scoring the voice would lift it |
| that a held thing changes while held, or that two merge into something new | **law.** It is kept or replaced. Seats read each other only when one turns |
| that a thing given up returns by itself | **law,** unless the other still holds it, or something like it is said again |
| that one of two held things muffles the other's look | size; m is gone |
| that four are too few, twelve numbers too coarse, eight unheard contents too few | size |
| that the words' space misses what matters | **form,** borrowed from others |
| that a reasonless turn in her had a reason | form (§3.4) |
| that something unseen struck both | law, as today; joining will be blamed for some of it |

**What depends on the operator:** whether his words and raw voice may move her state below Claude, and how soon. I only note that the design needs it. The sentence space is no classifier of feelings. Yet if he says how he feels, that is in it, and training may use it.

## 7. How it differs

- **Attention** weighs all stored moments afresh at each step. Here a moment is held or gone, and Claim 3 parts the two.
- **State-space models** let everything fade at set speeds and add what is heard. Claim 2 shows what adding cannot say. Gated ones with products can imitate it, without honest shares.
- **Memory networks** store what was and look it up. Here nothing is stored that nobody is still with. *What is let go is lost.*
- **Bayesian change-point detection** (Adams and MacKay 2007) is the nearest relative: a table over *when the present stretch began*, in which a stretch goes on or starts afresh, and small shares are dropped. Here there are four such pointers, the beginning gives the stretch its content, and the chance to end depends on what is held and what is heard.
- **Declustering of earthquakes** (Zhuang, Ogata and Vere-Jones 2002) gives each quake a chance of being background or set off by an earlier one. This is §3.2. It has also been found that such shares can badly misjudge how much is background. That warning applies here.
- **Skip RNN** (Campos and others) copies or updates a state by a yes-or-no gate, without a table over which update it was.
- **In this repository:** EC4 let events raise the rates of later events, through a graded state. FD2 was attention lived as a rate, over fixed places. FI2 gave turns an unseen common reason. *New here,* as far as I know: places that are past moments, a second person who can take the same one, and "nothing heard" as places among them. Two searches found no such operation. That is weak evidence.

## 8. Verdict

**A rival, and not yet the better one.** It removes eight kinds of thing, is as long as the present lines, needs some 550 more numbers, and gives up exactness for a list of 512. What it gains is a state *about something*. On the present evidence training would use that seldom.

1. **Take now, whatever becomes of the rest:** voice and words as entries of ξ in the present operation, counted from what is usual. It is an addition and not a rival. If it earns nothing there, this design falls with it.
2. **Deepen if the critics agree:** places that are moments. Their worth hangs on A, that is, on whether *what ends a mood* depends on *what it was about*.
3. **An answer to the brief's last question:** what remains for an ordinary speed is how readily things are let go when nothing happens, and turns whose reason nobody heard. At present that is probably most of them.

**The main doubt.** The recordings may hold few reasons that can be heard. If q is near 0.17, this is an elaborate way to say "I do not know why he turned".

**Open**
1. Whether A is paid at all. The 1.5 nat are for plain moods with one related phrase.
2. How much the cut to 512 loses when many neighbouring windows hold the same remark. Merging them would help, and would be one more rule.
3. Whether poses leave a seat free. If not, eight contents and four seats do worse than nine halves.
4. Forgetting with looks weighed in.

## Sources and what was read

**In the repository, in full:** the common instructions, problem-core-operation.md, the FM brief, Report 163, FL2, FL6, seamless-interaction.md. **Critiques of round FL:** sections 3 to 7 and the counts of all three, not their reviews of single designs (§2), apart from the start of CCFL2 §2.0. **In part:** brief.md (nearly to the end of its foundations section), Report 162 (start), FI2 (to §4), FJ3 (to §3.5), FK2 §§3.7 to 4, FD3 §§1 and 2, EC4 (start), CCFB2 §1.3, CCFD2 §2.0, CCFE2 §2.0, CCFG2 §2.0, notes/mac-m3-measured-dyad-facts.md (R² of words, laughter), questions.md (single entries), and single lines of constraints.md, seamless-spec.md and the data loader's description. **Not read:** FL1, FL3, FL4 and FL5 themselves, FK1, FK3 to FK6, most earlier designs, and the other files of this round.

**On the web, read through a page tool that quotes and summarises:** [Adams and MacKay 2007](https://arxiv.org/html/0710.3742); [From "um" to "yeah", 2024](https://arxiv.org/html/2403.08890v1). **Search extracts only:** [Verduyn and Lavrijsen 2015](https://ppw.kuleuven.be/okp/_pdf/Verduyn2015WELLA.pdf); [on the limits of declustering](https://arxiv.org/pdf/0903.3217) and [a review that describes Zhuang and others](https://arxiv.org/pdf/1708.02647); [Skip RNN](https://arxiv.org/pdf/1708.06834.pdf).

**Taken over without checking:** 648, 1,314 and 2,550 learned numbers; 43,000 person-recordings; CCFK2's 105 and 275 nat; FL6's 4.8δ²; the project's counts of laughs and utterances and its R². **Rough:** q ≈ 0.17; a conversation taken as 240 s; R² turned into nats for one bell-shaped number and one listener per utterance.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
