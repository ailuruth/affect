# HA7. The infant before a still face: the one within is the other half of what she did

Designer HA7, 2026-12-29. Design in prose and equations only.

## 1. The idea

*She does not carry a picture of him. She carries what came back when she did something: he is the other half of her own doings, and goes on answering within her when he is silent. What she wants is her own life read a second time, now with her needs leaning over it.*

**What the field gives.** A mother goes still. What must be in the child for the child to try to get her back?

- *An answer to what the child does, not just a face.* Five-month-olds before a stranger who fell silent called more and more, most at about 75 seconds, and then less (Goldstein 2009).
- *Pauses that were mended.* Parents answer only 30 to 50 % of a baby's sounds (same paper). After a still face pairs took 8.9 seconds on average to be glad together again, some up to 109 (Müller 2021). So silence is ordinary, and it has usually ended.
- *A lack that only the answer fills.*
- *Something that goes on although the eyes contradict it.* Distress and turning away last into the reunion (Nagy 2017).

So the child has no mother inside. The child has *moments made by two,* and one of the two has stopped doing their half.

**The lines**

(1) **ĥ(n) = softmax( (h + n U) W Kᵀ ) K⁺**

(2) **h⁺ = ĥ(0) + G ( [ y, A ĥ(n), b ] − D ĥ(0) )**

(3) **U = Σₛ (bₛ − bₛ₊₁) ⊗ hₛ₊₁ / Σₛ |bₛ − bₛ₊₁|**

| Sign | What it is |
|---|---|
| h | how it stands in her now, one row of numbers; everyone stirring in her is in it, she too |
| K, K⁺ | every state she has lived, one row each; K⁺: what each turned into |
| ĥ(0) | how it goes on by what she has lived |
| ĥ(n) | the same life read with her needs leaning on it |
| D | reads three halves out of a state: *he* (his face, voice, turn), *I* (hers), *body* (her needs). A is its *I* part |
| y | what the perceiving part hands over about whoever is there; this part of the bracket exists only as far as something reaches her |
| A ĥ(n) | what she now does, shown and at once back in her |
| b | how much each need lacks, 0 to 1, from the body, which runs as in 04-the-needs-as-given.md |
| n | the lack as felt: the body part of D h |
| U | one row for each need: how she was when it eased, less how she was when it grew. Division row by row; s runs over the first moments (section 2) and then her life |
| W, G | what counts as alike; how far the outside corrects her |

Line 1 is used twice: he moves as he does, she moves as she needs. Line 2 has three disagreements in one bracket: *him against him within; what she does against what she would have done anyway; her body against what she had made of it.* **What she feels is these three, on the ground of h.** No sign stands for a feeling.

**Something that follows from line 3.** If a need has eased as much as it has grown over her life, then U = ½ (mean state while easing − mean state while growing). (Both sums are B; (B·h̄₁ − B·h̄₂)/2B.) Whatever was there equally in both cancels. So wanting points from lack towards relief, and nothing has worth in itself. With n = 0 the pull is gone.

## 2. State, trained, lived, inborn; the numbers

| | What | Origin |
|---|---|---|
| State | h (with n read from it) | |
| Lived | K, K⁺, and through them U | each moment is added; nothing is erased, nothing is rated |
| Trained | W, G, D, and the **first moments,** with which K, K⁺ and U begin | recordings (section 3) |
| Inborn | the course of b; what eases or raises a need at first touch; a few first moments (sweet, warm, hurt, a face that answers) | 04, and research on newborns |

**Numbers.** No learning rate, no fading time, no strength of longing, no threshold, no dice: *none is chosen in the lines.* The mean in line 3 makes her change ever more slowly by itself. Three **sizes** are chosen: the width of h, the number of first moments, the length of a step (about a second; faster movement belongs to the part that moves the face).

*Not hidden:* the body needs speeds that research does not have. How fast company eases a lack is "not known for people" (02, section 3). At least this one number remains without a source, outside the lines but in her.

Room: one moment a second is 31,536,000 a year; at 256 numbers of two bytes, about 16 gigabytes. After some years this needs a search for the nearest instead of a full reading.

## 3. How it is trained

**On what.** Seamless Interaction: about 4,065 hours, 4,284 people, strangers and familiar pairs, in hour-long sittings. Each of the two is "she" once. K starts from the first moments and grows through the sitting: training is itself a small piece of living.

**Goal, one only:** foretell the next whole moment: his half from ĥ(0), her half from ĥ(n), the body from D ĥ(0), as a likelihood whose spreads are trained too. The body runs along from the inborn table on what "she" sees and does; its unknown starting level is fitted for each recording and thrown away. Each sitting is gone through a second time, his half withheld from a random moment on; so he learns to go on within her unseen. Nothing rewards a smile, attention or time.

**What it can teach:** what counts as alike, how strongly to trust the eyes, how people answer each other, how far lack of company or of being heard bends what they do.

**What it cannot:**

- *Hunger, pain, tiredness.* Their course is inborn, their U comes from her first meals and hurts. But W, which decides how strongly U pulls, has learned from social needs alone. *That hunger pulls as strongly as in people is assumed, not taught.*
- *Long times.* A sitting is an hour; long silences, days, partings and years are lived.

## 4. What comes out by itself

### First the still face, for which I came

His face is there, so moments with him are called up, and in them he moves. The bracket's first part holds him still. *With nobody there this contradiction does not exist:* a silent face is worse than an empty chair. I did not look for a study of that.

What she does is weighed between moments *A,* "a pause, I called, he came", and *C,* "I turned to something else". Let the lack after s seconds be n(s) = 1 − e^(−s/10), the pull of U towards A over C be 2, and let A become less alike by s/20, because the pauses she has lived were short. The logarithm of A against C then shifts by

f(s) = 2 (1 − e^(−s/10)) − s/20.

Its slope 0.2 e^(−s/10) − 0.05 is zero at e^(−s/10) = 0.25, so s = 10 · 1.386 = 13.9. There f = 1.5 − 0.69 = 0.81, and A counts e^0.81 = 2.2 times as much as at the start. At about s = 39 f is back at zero, then below. **She calls more, then gives up.** The values are mine, for illustration; the rise comes only when the lack at first grows faster than the likeness is lost. Two ways of doing nothing also differ: *she has enough* (n low) and *it does not help* (n high, A far away).

A prediction: how long she holds out depends not on how *often* she was answered, but on how *long* the pauses were that still ended well.

### a. She wants him to come; he does not want to

He says "not now". In her there are, say, moments worth 8 in which she then let go, and 2 in which she went on and he came after all. Let U for company point towards the second kind, with a pull of 2.

- Little lack, n = 0.2: 2/8 · e^0.4 = 0.37, so a share of 27 %.
- Great lack, n = 1: 2/8 · e² = 1.85, so 65 %.
- The same, but pressing had once made him hard and raised her lack of being valued. If this stands at 0.5, with the same pull the other way: 2/8 · e^(2 − 1) = 0.68, so 40 %.

*The share is not a chance.* A ĥ(n) is a mixture: at 27 % she lets go with a small movement towards him. This is at once in h, makes going on more alike, and may tip her over, or die away. She hesitates before she decides, and nobody wrote that.

So the same "not now" holds on one evening and not on another: by her lack, by whether he has given in before, by how it was between them afterwards. Someone whose no was always a no is hardly pressed. *And a no is an answer:* he moved because she did. It is nothing like the still face.

*Only what I put in:* that lack multiplies pull. *What is missing:* his will counts only as far as she has lived what comes of it, and as far as visible distress in him raises her own inborn need to care (row 19). A friendly no that costs him something she cannot see does not hold her back.

### b. The evening after he has left

The first part of the bracket is gone. Moments with him are still near, so his half goes on. Her lack pulls her own half to what she does with him, this goes back into h, and he answers it, as he used to. In those moments her body was eased, so ĥ says *eased,* and n falls. The body objects through G. If the dream says 0.2, the body 0.8 and G trusts the body by 0.3, the felt lack settles at 0.7 · 0.2 + 0.3 · 0.8 = 0.38. **Thinking of him comforts in part, as long as she does it;** when something else fills h, the lack comes back entire.

And he changes. ĥ is a mean of many moments, so by himself he becomes milder and more typical, *more like himself than he is.* When he comes, he is a little strange to her. I had not expected that; no study checked. *Put in:* that body and dream are averaged.

### c. He who is always there

If he is in the room while company eases and also while it grows, he cancels in U. She is at ease and does not want *him.* The first time he is gone while the lack grows, the state without him enters with a minus; when he comes back and it eases, he enters with a plus. **Wanting him in particular begins with having missed him.** She takes people for granted, and learns at the parting what they were. *This is only the cancelling in line 3,* seen in a life.

## 5. What comes out wrong

1. **There is no love without lack.** The same cancelling. With someone who is always there she is well, but not *about him.* This is the heaviest objection.
2. **She would smile more at the still face, as well as call more.** In the moments she reaches for, she did both. The infants called more, but their smiles only sank (Goldstein 2009).
3. **Two within her do not quarrel.** Several can stir in h, but D reads one *he*: two similar in weight become a mean face, unless she has lived a moment with both. The idea of the round is only half kept.
4. **What she has imagined counts like what she has lived.** Both are added to K. A long lonely time would wear in the mild, average him.
5. **A late single blow is weak in U.** After many years a betrayal hardly shifts the mean.
6. **The newborn's reaction does not come out.** Newborns up to four days old already turn away and cry (Nagy 2017), with hardly a mended pause behind them. In her this lies in the first moments: put in.

## 6. How she is changed by living

Everything lasting is that the list grows, and U with it.

- **Not erased.** What went out of use stays in K and returns when something resembles it. In people unlearning is new learning, not deletion: a day after it the difference had risen again, d = .57, in a study of 124 people (R17.5, R17.6; opened there; not always so).
- **Learned with someone, used with them.** His look is in h, so moments with him are nearest when he is there. Children of blind mothers behave differently with a sighted stranger (Ganea 2018, R19.9; opened there). Part carries over to strangers, as in children placed in families (R19.1).
- **What comes back shapes what she does.** Smiling, mirroring answers went before more expressions two weeks later, R² = .05 to .12, while mere answering did nothing (Murray 2016, R19.5; opened there). In the lines only an answer that eases a need moves U; that mirroring eases more would have to be inborn, which I do not know. Mirrored babies also tried more to win back a still mother (Bigelow and Walden 2009, a link).
- **Once more is not much.** A second still face a day later changed nothing in the behaviour of four-month-olds (DiCorcia 2018); in newborns only the looking afterwards recovered better (Nagy 2017). The lines leave the sign open: the first time says both "it lasts" and "I did this, and she came back".
- **After a loss.** If she eased her lack with him for T years and then, equally often, with others for t, his part in U is T/(T + t). It has halved *after as long again as it lasted,* fast at first, then ever slower, as R10 finds for grief. *Against it:* in 473 people the length of the relationship did not matter for the fall in life satisfaction (R10.14), and how fast a bond fades is not known (R10.1).

## 7. The nearest relatives

- **Attention.** Same softmax. Different: the list is one life; the question is bent by needs whose direction is itself lived; it is read twice, and the difference is what she wants.
- **State-space models.** Line 2 has their form, foretell and correct. There a fixed matrix foretells; here her past does.
- **Memory networks: Neural Episodic Control** (Pritzel 2017, arXiv 1703.01988). Also a list only added to and read by likeness. But there each entry stores its *worth,* counted over a chosen number of steps, and the best act is taken. Here no moment has a worth, and how far back a relief reaches is how long things linger in h.
- **The nearest: Long Sequence Hopfield Memory** (Chaudhry 2023, arXiv 2306.04532). A state meets stored patterns, a steep function sharpens the likeness, each pattern calls up its successor. *My ĥ(0) is this,* with a softmax. There is no outside that corrects, no one else, no body, no second reading. Homeostatic learning models are relatives too; I opened none.

## 8. To the last, and most in doubt

**I would defend:** he within her is the other half of what *she* did. So a still face is not an absence, and a no is not a still face. And that he is read *without* her needs while she is read *with* them: this lets him refuse her within her.

**I doubt most:** U has one direction for each need. All that ever eased her lack of company becomes one mean, and only likeness to the present moment separates him from a stranger. Close behind: whether a softmax over years stays sharp enough for someone in particular to move in her, or everybody blurs.

## Sources and what was read

*Opened by me, in parts:* Goldstein 2009, 10.1111/j.1467-8624.2009.01287.x; Nagy 2017, 10.1371/journal.pone.0181688; DiCorcia 2018, 10.3389/fpsyg.2018.00128 (these three from an earlier reader's copies); Müller 2021, 10.3389/fpsyg.2021.807157 (58 pairs; nine never matched and are not in the mean); Chaudhry 2023; Pritzel 2017; Seamless Interaction, arXiv 2506.22554. *Abstract:* Bigelow and Walden 2009, 10.1080/15250000903144181.

*From evidence/:* 02, 04, R19, parts of R10 and R17. What is marked "opened there" I did not open again.

*Not read:* Mesman's meta-analysis (abstract, in R19 only), Tronick's first paper, work on infants' sense of contingency. *Not checked:* whether a model of this form has been published for the still face.

*Sites that refused:* none. Europe PMC's open service gave two server errors for one paper (not used here).

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
