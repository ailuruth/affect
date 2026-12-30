# HA3. The dead who stay

*Round HA, 2026-12-29. "He" is whoever she has lived with; they/them for the human in general.*

## 1. The idea

*She keeps every moment she has lived, and goes on from each new one as things once went on from moments like it. What reaches her from outside takes the place of what was going on in her; where nothing reaches her, the one within goes on by himself, and that too becomes a lived moment. Someone who is gone therefore stays, because nothing out there contradicts his answer, while her body, which is always there, slowly learns that his coming no longer warms.*

**What the field gave me.** About half of widowed people see, hear or feel the dead one (47 % of 293, Rees 1971; 53 % of 175 after four years, Kamp 2018).

- **He is not a recording.** These experiences "often contain new features and arise in new circumstances and tend to evolve with the experiencer" (Kamp 2020). What stays is a *way of answering*, fed by what is going on now.
- **Closeness makes him, more than loneliness.** He is met more after long and happy marriages; living isolated made no difference (Rees).
- **She knows he is dead, and he answers.** O'Connor and Seeley (2022) call this "gone-but-also-everlasting" and see two kinds of memory in conflict. I find that one is enough.
- **He does not always come when wanted,** and often he is no figure, only somebody there.

So the question is not what keeps the inner one alive, but *what could ever stop him.* Absence is no answer of his. It says something about the world and nothing about him.

**The lines**

> **X̂ = softmax( XQ (MQ)ᵀ ) M⁺**
>
> **a = â − (∂n̂/∂a)ᵀ n̂**
>
> **X′ = m ∘ O + (1 − m) ∘ X̂**

*How it goes on. What she does. What is out there takes its place.*

| Sign | What it is |
|---|---|
| X | the present moment, one row of numbers: her own move **a** (face, voice, body), her lacks **n**, the one with her **y** (who, and how they look and sound), and the rest around her |
| X̂; â, n̂ | how it goes on by itself; its parts: the move she would make out of herself, the lacks she would then have |
| X′ | the next moment |
| M, M⁺ | all moments so far, one row each; and beside each the moment that followed it. M begins with recorded moments of other people |
| Q | how moments resemble each other |
| O, m | what reaches her: her body with its lacks, the move she makes, the room, the other one; and how surely each number reaches her, 0 to 1, from the perceiving part |
| ∂n̂/∂a | how the lacks to come would change if her move were another, taken at â |

Every number is measured from its mean and in its spread over the recordings. The lacks run as in people, with what feeds them at first touch (evidence/04). The body answers to X, not to O: *it does not ask whether a face is out there or within.*

**How strongly someone is there within** needs no sign: it is how much the recalled moments agree. If they agree, their average is a clear figure; if not, it is pale. "Nobody" is an average over people so different that nothing is left. Between them lies the vague somebody.

## 2. State, trained, lived, inborn

**State:** X. **Trained:** Q. **Lived:** M, every moment, those with the one within as well. **Inborn:** the lacks, how they run, what feeds them at first touch. Blank cells in evidence/04 stay blank.

**Numbers.** Q: trained. M: recorded or lived. Means and spreads: measured. m: from the perceiving part. The softmax has no temperature; the size of Q does that work. There is no rate of learning, forgetting or fading.

**Two are chosen.** (1) The exchange between the size of a lack and the size of a move: set to 1 by measuring each in its own spread; nobody has measured it. (2) How long a "moment" lasts: it comes from the clock of the perceiving part, but it is somebody's choice. The softmax and the squares in the goal are chosen *forms*.

## 3. How it is trained

**On** Seamless Interaction, both people in turn as "she". **Goal:** from every point of a talk the first line goes on by itself, for the hidden person, to the end of the talk, and is compared at every moment with what they really did. Q is the matrix with the smallest sum of squared differences; the compared moment is left out of M. Nothing else is in the goal.

**This can teach** how faces answer faces, and *how much "the same person" weighs against "the same situation"*, because the earlier minutes of the same talk lie in M beside everyone else's.

**It cannot teach** hunger, the wish for company, touch, or how someone answers over months. In recordings the lacks are empty, so Q gives them no weight at first. That comes from living: Q is always the best matrix over *all* of M, her own life included, each moment counted once. No step size is needed.

## 4. What comes out by itself

### A. The evening after

She has lived K evenings like this one: she lays the table, he comes in, his face is y, and the lack falls by R. Now he no longer comes.

*First evening.* m is 0 for him. The first line finds his evenings, and he comes in, within: his answer is their average ȳ. The body answers to this face too, but it is paler than a seen one, and his hand is missing. The lack falls by r, less than R. *This moment is now lived too.*

*After T such evenings.* Each resembles tonight g times as much as an evening with him, because the empty room is alike. L is the weight of all other people's moments, whose faces cancel to nothing.

His answer on the first evening: Kȳ/(K + L) = cȳ. After T copies of cȳ:

(Kȳ + gT·cȳ)/(K + L + gT). Since Kȳ = c(K + L)ȳ, this is cȳ(K + L + gT)/(K + L + gT) = **cȳ.**

*An average does not change when the average is added to it.* To the same evening his answer stays as it was, for any T and g, and no number keeps it.

Her body's expectation (among these evenings alone):

(KR + gT·r)/(K + gT), which goes **from R to r**, half way at T = K/g.

With K = 300 and g = 3: half after 100 such evenings, three quarters after 300. Fast at first, then ever more slowly, as recovery after a loss runs (R10.7). With the expected relief goes the pull of the second line: she stops turning to the door. *He still answers when she lays the table.*

**Not asked for:** T counts evenings on which she *was there*. If she keeps away from his chair, T stands still for the chair, and years later the sight of it finds the old expectation. In 275 bereaved people, avoiding at 6 to 12 months went with more prolonged grief half a year later (β = .12, p = .021; not in the first year; Smith 2024).

**What makes him rarer** is not time but other moments that come to resemble her days more: L grows. Twenty years on, people thought of the dead one every week or two (Carnelley 2006).

*What I put in:* that he goes on answering is the third line. *What I did not:* that his answer does not wear out, that the body unlearns, that the two part company, that avoiding stops only the second.

### B. She wants him near; he does not want to be

One number of n is the touch she lacks, another the hurt of a slight (inborn, evidence/04 no. 12). He half turns away. She has lived twelve moments like this, equally alike. Her move: +½ reaching, −½ letting be; so on average 0, and â = 0.

What followed, as (touch lacking, slight): 3 times she reached and he came, (1, 0). 3 times she reached and he drew off, (2, 1). 6 times she let be, (2, 0).

*She lacks much.* n̂ = ((3·1 + 3·2 + 6·2)/12, 3/12) = (1.75, 0.25). The slope is here the mean of lack × move: touch (3·1·½ + 3·2·½ − 6·2·½)/12 = −0.125; slight (3·1·½)/12 = +0.125.
a = −(−0.125·1.75 + 0.125·0.25) = **+0.19. She reaches, although he turned away.**

*She has nearly enough* (touch lacking 0.4, and 0 after he came). n̂ = (0.3, 0.25), slopes −0.05 and +0.125.
a = 0.015 − 0.031 = **−0.02. She lets him be.**

*He drew off all six times, and she lacks much.* Slope for touch 0, for slight +0.25; n̂ for slight 0.5.
a = **−0.125. She lets him be, much as she lacks him.**

Whether she listens depends on how much she lacks and on what became of it *with him*. No rate is written anywhere. With a stranger the twelve moments are other people's.

*What I put in:* that lacks push; from the table, that a slight hurts and someone in want stirs caring. **Bitter, but true to the lines:** his unwillingness counts only as far as it reaches her needs.

### C. The quarrel in the shower

They have begun to disagree and he has left the room. m is 0 for him. She goes on, and so does he.

Of ten such beginnings he gave way in 8 (+1) and hardened in 2 (−1). She expected (8 − 2)/10 = +0.6. Now her own face is angry, and angry moments resemble the two hard ones more, say 8 times: (8 − 8·2)/(8 + 16) = −0.33. *He has become harder without having said a word.* She answers that, he answers her, and they settle in the quarrel most like all their quarrels.

Ten such rounds are now lived. They are paler than real ones and so resemble a real moment less, say with weight 0.4. At the next beginning she expects (8 − 2 − 10·0.4·0.33)/(10 + 4) = +0.33 instead of +0.6.

This is **mood**, and I had not looked for it. X calls up moments like itself, and so it lasts. She comes out of the shower with this face, and her next move toward anyone begins from it. When he comes in with a mild face, his real face stands where the hard one was. *The one within is corrected in a blink; her body and her own face follow at their own pace.*

### In passing

**A new person** is at first everybody: people's average answer. Then his own moments outweigh the crowd's. If he resembles the one before, she meets that one in him for a while; trust learned from a face does pass to look-alikes (R13.11). **Being silent and being away differ:** someone who sits there and does not answer has m = 1, his silence is his answer, and she learns it.

## 5. What comes out wrong

1. **The dead one never surprises her.** An average holds only mixtures of what he once did; the bereaved tell of new things. Here the form fails at the core of the round: he answers anew, but he never thinks of anything.
2. **Seeking him should help, and does not.** By trace A, keeping up his routines unlearns *faster*. In people, seeking closeness to the dead predicted more grief half a year later (β = .22; Smith 2024). I have not mended it.
3. **Only one at a time.** There is one place for "the one with her". While he sits before her, her mother cannot speak within. She is inhabited only in turn.
4. **She is short-sighted.** The second line looks one moment ahead.
5. **Giving in teaches pressing.** In trace B, someone who gives way every second time brings up a person who presses when she lacks. Nothing here holds it back.
6. **Nothing fades by itself.** Trust in a face fell to about 57 % within a week (R13.10); hers would not move. He as he was ten years ago weighs as much as he as he is.
7. **Longer together, longer grief** (half way at K/g). After break-ups the length made no difference (R10.14). And a new partner should pale the old one; he hardly did (R10.1).
8. **She cannot be told.** That he has died she learns only from evenings. People know it at once *and* learn it slowly.
9. **At first she hopes too much:** recorded moments hold no lacks and so promise that none will come.

## 6. How she is changed by living

One thing changes her: moments are added. From this follows:

- **How much one more moment moves her falls as one over the number of moments like it.** Steep, then level, a missed day hardly matters: the shape found for habits (E7). A rare thing can do much at once (E11). *I have checked shapes, not sizes.*
- **What is learned belongs to that person and spreads by likeness** (E5, R13.11).
- **Years together make the inner one clearer.** Opened: of 175 widowed people, those who still met the dead one had been married longer (r = .23; odds 1.05 times higher a year in the full model; Kamp 2018). The authors suppose "well-established communication and behavioral patterns" could be the ground. A link, asked afterwards, not a cause.
- **An inner one acts on the body.** 102 people by lot, a hand in ice water: blood pressure rose less if the partner was there *or was only thought of* (d about −0.54 against thinking of the day), about alike. *Pain* was less only with him there (Bourassa 2019). That the inner one works *more weakly* is my assumption: supported for pain, not for blood pressure.

## 7. Nearest relatives

- **Attention:** the first line is attention, with one matrix for question and key. But the memory is her life, the value is *the moment that followed*, and the result is written back as if lived.
- **Modern Hopfield networks** (Ramsauer 2020) show that such a step, repeated, settles in one stored moment or in an average over similar ones: my clear figure and my vague somebody. Their store is fixed; there is no body and nobody outside.
- **State-space world models** (PlaNet, Hafner 2019) also run by themselves and are corrected by what is seen, like the third line. There what is imagined is not kept as experience. Here it is, and only so do voice and body part.
- **Memory networks:** Neural Episodic Control (Pritzel 2017) also appends each experience and answers by likeness, but stores the reward to come. Here no value is stored.
- **The nearest published model,** "Adapting to loss" (2026, abstract only): grief as replay that unlearns old habits so as to reach more reward. Here nothing is replayed for a purpose: the evening calls him, and only what the body contradicts is unlearned.

## 8. To the last; and most in doubt

**I defend** that *absence is not an answer*, with the small sum it leads to: the average stays when the average is added. One memory, without a number, lets someone be gone and everlasting, and lets grief pass without the bond being cut.

**I doubt most** that what was only imagined should count as lived. Trace A rests on it, and trace C shows its price: she can turn bitter about someone in a quarter of an hour, alone. Only the paleness of the inner one holds this back, by an amount that hangs on Q, which has never seen anyone alone. Second, I doubt that one who can only mix what he has done deserves to be called someone.

## Sources

**Read in part:** Kamp 2018, manuscript, 10.1080/07481187.2018.1458759. Kamp 2020, review, 10.1093/schbul/sbaa113 (most). Steffen and Coyle 2012, chapter manuscript, Surrey repository. Smith, Wild and Ehlers 2024, 10.1016/j.psychres.2024.116060. arXiv 2008.02217, 1811.04551, 1703.01988.
**Abstract only:** Rees 1971, 10.1136/bmj.4.5778.37 (47 % from Steffen and Coyle). O'Connor and Seeley 2022, 10.1016/j.copsyc.2021.08.019. Bourassa 2019, 10.1111/psyp.13324. Carnelley 2006, 10.1037/0022-3514.91.3.476. "Adapting to loss", 10.1037/rev0000567.
**From evidence/:** 01, 02, 04, R10; two findings of R13. E and R numbers point there.
**Not opened:** full texts of Rees, and of O'Connor and Seeley (server errors at Europe PMC's service). No site refused me.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
