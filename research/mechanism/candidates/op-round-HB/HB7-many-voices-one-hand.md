# HB7. Many voices, one hand: she is what the hand leaves over

## 1. The idea

Many wants call in her at once, but she has only one body, so at each beat she does the one doable thing that comes nearest to all of them together. What was called for and not done is not thrown away: it stays as a remainder and is added to the next beat. Whatever she did, with what it brought her, becomes a new voice, so wants grow only where the hand has been.

**The lines**

(1) **w**ₜ = (**w**ₜ₋₁ − **a**ₜ₋₁) + softmax(**s**ₜKᵀ) [ (R**n**ₜ − ½|R|²) ⊙ A ]

(2) **a**ₜ = argmin over **a** in Bₜ of ‖**w**ₜ − **a**‖

(3) (K, A, R) ← (K, A, R) with one row more: (**s**, Σ**a**, **n** − **n′**)

| Sign | What it is |
|---|---|
| **s** | what goes on around her and in her body, as a learned vector |
| **n** | her needs now, each zero or above, running as given |
| K, A, R | one row for each moment lived: what was around at its start, the sum of her acts in it, how much each need fell across it (negative: rose) |
| moment | the stretch from one event at her needs to the next (events as in the needs table, not the slow filling) |
| \|R\|² | per row, the sum of squares. The round bracket is ½‖**n**‖² − ½‖**n** − **r**‖²: how much less lack if that moment came again now |
| ⊙ | each row of A times its own number |
| **w** | what she is called to do, old and new together |
| Bₜ | what her body can do here and now, rest (zero) included; legs, gaze, face, hands and voice add up |
| **w** − **a** | the remainder |

A printer makes grey from black dots like this: it puts down the nearest dot and hands the error on to the next. *Her inner life is the error that is passed on.*

A want is therefore no object in a list. It is all the lived moments that now call the same way. It sprouts with the first moment that eased something and grows as more join. It starves when it was tried and brought nothing, because the empty row takes a share of the same softmax. That share is the light, and it sums to one.

## 2. State, trained, lived, inborn; the numbers

- **State:** the needs, and the remainder, a vector as wide as the space of acts. The remainder is her mood.
- **Trained, then frozen:** the map into **s**; the map that places a movement, with what it is directed at, in the space of acts; the size of each need that stirs in the recordings.
- **Lived:** the rows K, A, R, and the remainder.
- **Inborn:** the needs and how they run (evidence/04), and a handful of first rows: a face is looked at, a voice turned to, warmth leaned into, sweet taken in, hurt drawn back from. Without them nothing would ever call.

| Number | From |
|---|---|
| Weights of the two maps, sharpness of the softmax (held in the length of **s**) | trained |
| Sizes of about ten needs that can stir in talk (company, being valued, own will and the like) | trained |
| Sizes of the other needs, about 25 | **no source.** The table does not say how much a full bladder weighs against loneliness |
| Relief in the first rows, about 5 | **no source** known to me |
| Length of a beat | the frames of the part that reads faces |
| Learning rate, fading rate, threshold, temperature, horizon, noise | none in the lines |

**Chosen numbers: none. Missing a source: about 30.** One *shape* is chosen: the square, for lack in line 1 and for distance in line 2. Keramati and Gutkin (2014, abstract) build reward from the fall of such a lack.

## 3. How it is trained

**On what.** Seamless Interaction, one person of the pair at a time. The other person, the room and the person's own last movements give **s**. K, A, R are filled from that person's own earlier minutes, and the remainder runs along.

**Goal.** Pick the movement this person really made next out of movements they made at other times: maximise exp(−½‖**w** − **a**‖²) of the real one over the sum of the same for all. This is a softened line 2, so lines 1 and 2 are differentiable from end to end. The needs are never labelled; they run as given, set off by the other's face and voice, from a trained mean start.

**What recordings can teach.** Which movements lie near each other, which exclude each other, and what people do later with something they were about to say when the other took the turn: the remainder.

**What they cannot.** Bodily needs, remainders over days, change by living. After training all rows are thrown away; a stranger's life is not hers. She starts with the inborn rows and learns without a gradient, only by line 3.

**New acts** come from the misfit: she does, and stores, the *nearest doable* thing, not the called one. When two wants call together, it can be a thing neither asked for.

## 4. What comes out by itself

### 4.0 Two properties, by hand

**Time is shared out by how strongly wants call.** Sum line 1 over T beats: the mean of what was called minus the mean of what was done is (last remainder − first)/T. If the remainder stays bounded, the two means become equal: a weak want gets a small share, but a share.

**When does it stay bounded?** Write **ρ** for the old remainder and **p** for the new call. Suppose **p** lies inside the span of mixtures of doable acts, with room ε left all round. Take a mixture **a′** whose mean is **p** + ε**ρ**/‖**ρ**‖. The nearest act does at least as well as this mixture on average:

‖**ρ**ₙₑw‖² ≤ mean ‖**ρ** + **p** − **a′**‖² = ‖**ρ**‖² − 2ε‖**ρ**‖ + mean ‖**p** − **a′**‖² ≤ ‖**ρ**‖² − 2ε‖**ρ**‖ + D²,

with D the widest distance between two doable acts. So the remainder shrinks whenever it is above D²/(2ε). Adler and others (2004) prove more, for acts at the corners of a polytope: it stays bounded without spare room too (Theorem 1.1), and when the polytope changes among finitely many (Theorem 6.2).

In plain words: *how much can stay undone in her depends on how much room her life leaves over what calls in her.* If the room halves, this ceiling doubles. If calls keep lying outside what can be done, the remainder grows without end. Nobody wrote "a narrow life weighs"; it follows from having one hand.

### 4.1 She wants something and he does not

She has asked him to play. Being answered lacks 0.8. In five earlier moments like this one he joined in and that need fell by 0.5. Each such row calls with 0.8·0.5 − ½·0.25 = 0.275.

Now he turns away curtly, and being valued rises by 0.4. While this still hurts, the new row calls with 0.4·(−0.4) − ½·0.16 = −0.24. Once it has healed, with −0.08.

The next time the surroundings are alike (equal shares, healed):

| What she has lived | Call for asking, per beat |
|---|---|
| five good, one curt | (1.375 − 0.08)/6 = 0.216 |
| one good, one curt | (0.275 − 0.08)/2 = 0.098 |
| one good, three curt | (0.275 − 0.24)/4 = 0.009 |

An ask of size 1 is made when it reaches ½, and leaves about −½ behind. Until the next ask a full 1 must gather: about 5 beats, 10 beats, 114 beats. While the hurt is fresh the last value is (0.275 − 0.72)/4 = −0.11, and she is drawn the other way.

So whether she asks again, and how soon, comes from how much she lacks and what she has lived with him. Two things follow that I did not look for. Right after asking she is quiet for a while even without an answer: she has had her say. And if he simply does not react, the row is empty and only dilutes: 1.375/6 = 0.229.

*What was put in:* that a slight hurts (the needs table) and that hurt counts against (the square). The spacing, the quiet and the difference between two lives were not.

### 4.2 Drawn to him and away from him: the eyes stay, the hands find something

Let the space have three directions: *has to do with him*; *nearer (+) or farther (−)*; *folding the paper*. Suppose training has placed going to him at (0.6, 0.8, 0), leaving at (0.6, −0.8, 0), looking at him at (0.5, 0, 0) and folding at (0, 0, 0.5). Folding can be done only while she sits.

*Only going calls, 0.3 per beat.* After two beats **w** = (0.36, 0.48, ·). The squared distance is 0.16 to going, 0.25 to looking, 0.36 to rest. She goes.

*Going and leaving both call, 0.3 each, folding with 0.1.* Per beat this adds (0.36, 0, 0.05). Near and far cancel; *has to do with him* does not.
- Beat 1: distance 0.022 to looking, 0.132 to rest, 0.70 to going. She looks at him.
- From then on she looks in 0.36/0.5 = 72 of 100 beats and never gets up.
- Beat 6: folding stands at 0.30, past the half-way mark of 0.25. She folds the paper.

The small voice got its turn because the two large ones held each other still. This is ethology's old "disinhibition" account of displacement acts; I know it from memory and could not open its first sources. In men under a stress test such acts go with state anxiety, and those who do more of them report less stress (Mohiyeddini 2013, abstract).

*Then the part I did not expect.* If the folding brings something, say a little of the new, it leaves a row, and from then on this table calls for folding without any conflict. **A want can sprout in the gap between two others.**

If going calls 0.30 and leaving 0.25, the second direction gains 0.04 per beat. At the twelfth beat **w** = (0.46, 0.48, ·) and going is nearest: she gets up, from outside quite suddenly. With half the difference it takes about twice as long.

*What was put in:* that going and leaving share a direction. Training must yield this. If it sets them exactly opposite, the eyes do not stay.

### 4.3 A thing begun

One old moment holds the sum "go over + ask", because its row runs to the relief. It calls until **w** = 0.6 go + 0.6 ask. Only going can be done from the chair, so she goes. The remainder is −0.4 go + 0.6 ask. Then he has to leave the house, and asking is no longer among the doable things.

Nothing makes the 0.6 fade. In the evening he comes in, asking is doable, 0.6 > ½, and she asks *at once and with no new call*, even if the need has been met elsewhere in the meantime.

So the order of a sequence need not be stored: what can be done from here goes first. And the unfinished returns when it becomes possible. People with unfinished tasks on Friday got less distance from work over the weekend, and progress on them helped (Weigelt and Syrek 2017, diaries, 83 people, abstract). *What was put in:* that the remainder does not fade; so this is half a discovery.

## 5. What comes out wrong

1. **What is left over never fades by itself.** After a break-up, sadness has mostly fallen and is flat within about four weeks (R10.2). In her only doing something in the same direction takes it away. A call for someone who will not come back finds nothing doable, and each reminder adds to it without limit. New life in the same rooms weakens the *calls*, not what has piled up. This is the gravest fault; a fading rate would only hide it.
2. **Venting always helps her.** What is shouted is subtracted. In people, activities that raise arousal did nothing against anger on average (g = −0.02; those that calm, −0.63; Kjærvik and Bushman 2024, abstract).
3. **Two exactly opposite wants leave nothing.** She would be torn and feel nothing of it.
4. **The unchosen learns nothing.** In five experiments (612 people) an unchosen option came to seem better when the chosen one had failed, and worse when it had paid (Biderman and Shohamy 2021, read in part). In her it stays as it was. Regret does not come out.
5. **Unused wants do not weaken.** A gym habit paid for over a month was no longer clearly there after about a month's break (R16.9).
6. **The credit is blind.** Whatever she fiddled with while waiting shares the relief, and good that comes only after another event is not credited at all.
7. **Packed and spread experience count the same.** In people spread learning lasts far longer (R17.7).

## 6. How she is changed by living

Only by line 3, and only by doing. The pull of a kind of moment is an average over its like, so the thousandth moves her less than the second: steadier where she has lived much, open where she has lived little.

What it rests on (the first three were opened by earlier readers; I read their reports):
- *It is the doing.* In 192 people, those who did an act daily reached far more automaticity than those who did it on a quarter of days (R16.2, full text; a link, not a cause).
- *Old and new stand side by side.* After an office moved, the old travel habit was still partly there after four weeks while the new one grew (R16.8, full text).
- *Unlearned is not erased.* An extinguished fear came back in part a day later (R17.5, d = .57, full text), and the classic account ties the new learning to its place (abstracts). Here the old rows remain, and in other surroundings they have the word again.
- *What is avoided is not corrected.* Supported only halfway: people paid to give up a safety behaviour unlearned the warning, yet later fear rose as much as in others (10.1007/s00426-021-01490-w, abstract).

Whether a *person* works as a surrounding the way a place does is an inference (R16.6).

## 7. Nearest relatives

**The Dynamics of Action** (Atkinson and Birch 1970), in Revelle and Condon's account (2015; theory part read; the 1970 book not opened). It is close. There too a wish "would persist until satisfied", grows while it is stirred and not acted on, and is taken down by doing. What differs:
- They list tendencies, each with its own constants. Here tendencies are lived moments, and the act itself is subtracted, not a rate.
- Theirs are single strengths. Mine have directions, so an act can satisfy part of a want, or parts of two. With one number per want, "about him, but neither near nor far" (4.2) cannot be said.
- The older theory takes the strongest; mine takes the nearest to *all*. Learning is an extension there, a line here.

**Attention:** line 1 reads like it, but reading alone takes nothing away. **State-space models:** their state fades by a learned rate; here only doing empties it. **Memory networks and episodic control** (Blundell 2016, abstract) also act from stored moments, but keep nothing of what they did not pick. **Error diffusion** (Adler 2004) is the mathematics of lines 1 and 2, but its picture does not depend on what was printed. **Redgrave and others** (1999, abstract) see such a central switch in the basal ganglia.

## 8. To the last, and most in doubt

**I defend the subtraction:** *w − a*. A choice does not end what was not chosen. From this one minus sign come the sharing of time, the quiet after asking, and the thing begun that returns.

**I doubt most the single hand from beat to beat.** Line 2 looks one beat ahead and pays nothing for switching. In the older theory this made acts start and stop at once ("chatter"), and extra parameters were needed (Revelle and Condon). I hope her own posture in **s** will call for going on; I have not shown it. If it fails, she flickers.

**Sources.** *Read in part:* Adler and others 2004, arXiv math/0402115 (introduction, section 6; not the main proof). Revelle and Condon 2015, 10.1016/j.jrp.2014.12.006 (author manuscript). Biderman and Shohamy 2021, 10.1038/s41467-021-24907-x. *Abstracts:* Redgrave 1999, 10.1016/S0306-4522(98)00319-4; Kjærvik and Bushman 2024, 10.1016/j.cpr.2024.102414; Mohiyeddini 2013, 10.3109/10253890.2012.707709; Weigelt and Syrek 2017, 10.3390/ijerph14121606; Keramati and Gutkin 2014, 10.7554/eLife.04811; Blundell 2016, arXiv 1606.04460. R numbers: the project's readings. The newborn's first reactions were not looked up. *Not opened:* the first papers on displacement acts, Atkinson and Birch 1970. No site refused; the Europe PMC service gave server errors for two full texts.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
