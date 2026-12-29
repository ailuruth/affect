# HB8. Tunes that will not leave

## 1. The idea

*Everything she has lived is a tune: this came, then that came.* What goes on in her now calls up what is like it, and with it what came next. If the world sounds the next note, she perceives it; if her body can sound it, she does it; if nobody sounds it, she hears it inside, and that is a thought. *A want is a tune whose next note is missing; it grows by being awake when a need is met, and starves by being awake while the need rises.*

**The lines**

1. p = softmax( x W Mᵀ + w )
2. x⁺ = ( |o| o + |pM⁺| pM⁺ ) / ( |o| + |pM⁺| )
3. w⁺ = w − p · g(n⁺ − n)

| Sign | What it is |
|---|---|
| x | what goes on in her now, sense by sense: seen, heard, felt on the skin, done with face and body, and n |
| n | her needs, each from 0 (met) to 1 (wide open). They run as given in evidence/04, fed by what is in x |
| M, M⁺ | all her moments so far, one row each; the same rows moved on by one: what came next. Every new x becomes a row |
| w | the weight of each row: what it has lived on. A new row has 0 |
| p | how awake each row is; the shares add up to 1 |
| o | what reaches her from outside and from her own body |
| pM⁺ | the next note, sounding inside. Its *done* part goes to her muscles; o reports what they did |
| \|·\| | how loud, for each sense by itself |
| W, g | trained: what counts as alike; how much each need weighs |

Line 2: the louder is heard more; where a sense brings nothing, only the inside sounds. One thing follows that I did not expect. A face that is not there is *silence*, but an empty stomach is not: it reports, always. So a thought of someone can sound in their place and feed a little. A thought of bread cannot.

*Is a thought a want awake with nothing to eat?* Nearly. It is a want that nobody helps along. Some thoughts still eat, thinly.

**Mood and feeling** have no line. An open need is part of x, so it calls the rows lived with that need open: everything reminds her. A loud world covers this; in the quiet it is back. Her face shows the *done* part, faint when rows pull apart, clear when they pull together, also while she only thinks.

## 2. State, trained, lived, inborn

- **State:** x, with the needs in it.
- **Lived:** M and w. Nothing else in her changes for good.
- **Trained:** W and g, then fixed.
- **Inborn:** the needs, their course and what feeds them at first touch; a few first rows (sweet, warm, hurt, a face, a voice, and what a body does at them). Which exactly, I leave open.

| Number | Origin |
|---|---|
| W; g for needs that move in the recordings (company, being valued, the new) | trained |
| W and g for the other needs (food, sleep, warmth ...) | **chosen:** set to the average of the trained ones. One decision standing in for some two dozen numbers nobody has measured; surely wrong in detail |
| Courses of the needs | inborn; evidence/04 says which are shown and which blank |
| Length of a step | **chosen** with the recordings. Not innocent: like rows share the feeding, so shorter steps make wants change more slowly |
| Learning rate, forgetting, decay of a mood, tiredness, threshold for acting | *do not exist* |

**Left over: two.** Chosen too, though not numbers: the shape of the blend in line 2, and 0 as the start of a row.

*Line 3 needs no rate.* A row's gain is its share times the movement of the need, summed up. There is no clock in it.

*What line 3 forces.* Sum it over all rows. The shares add up to 1, so all weights together change by exactly −g(n⁺ − n). Apart from how well her needs stand right now, **the total of wanting never grows: what one want gains, others have lost.** Nobody wrote the competition in.

## 3. Training

- **On what.** Seamless Interaction and similar. Each recorded person in turn stands in for her: o is the other's face, voice and turns and their own body; M fills with their earlier moments; the needs run alongside. How open a need was at the start is fitted per recording and thrown away.
- **Goal.** That the *done* part of pM⁺ is what this person did next. Nothing about the other's smile, attention or time. The gradient runs through all three lines, since w sits in line 1.
- **What stays.** W and g; the recorded moments are deleted.
- **What it can teach.** What counts as alike between two moments with a face; how a small gain or loss of company shifts the next minutes.
- **What it cannot.** Hunger, sleep, warmth: they hardly move in minutes. Thought in silence: a partner is always there. Wants that take weeks. These come from living; the needs from birth.

## 4. What comes out by itself

### a. The tune that hangs, and the tune that comes round

Take supper as three rows. Each matching half (picture, need) counts 4.

| Row | Moment | What came next |
|---|---|---|
| A | set table, hungry | eating, hungry |
| B | eating, hungry | eating, less hungry |
| C | eating, full | to the window |

She is hungry and there is no supper. The table calls A, and she *thinks* of eating. Now x holds the picture of eating, but the stomach reports hunger. B matches in both halves (8), C only in the picture (4). C's share against B is 1/(1 + e⁴) = **.02**. The thought stays at the plate. If she really eats, the match turns round, C has **.98**, and her mind goes to the window.

So: *a thought cannot get past the point where her body would have had to change.* Nobody stored "unfinished", and the memory is not stronger; it even loses a little, awake while the need rises. The meta-analysis of interrupted tasks reports just this: "no memory advantage for unfinished tasks", but "a general tendency to resume" (Ghibellini and Meier 2025, abstract).

With *a person* it runs differently. The room is silent, so the thought of them sounds, company falls a little, the rows of "after" now match, and her mind moves on. Company rises again; the thought is back. Hunger hangs; longing comes round. When 126 people were made lonely, daydreaming about a loved one restored the feeling of connection and lowered the wish to interact (Poerio 2016, abstract).

A real earworm has no need behind it. Here it loops where she does not know how it goes on: the nearest match is then the start, and a chorus resembles itself. The review of the field finds loops mostly in choruses, more often in less known songs and idle hours, no more for songs broken off, and calls looping unexplained (Liikkanen and Jakubowski 2020). That loops start where memory breaks off is Hyman's idea, still without support.

*Only what I put in?* That one thing recalls what followed it: yes. That the body's report decides whether a thought can end: no.

### b. How liking becomes longing

One want against all the rest, whose weight is 9. While she waits, nothing much resembles it. When its food comes, the moment is alike, and that counts 2 more. The need rises by 1 while she waits and falls by 1 when met. One round gives the want *its share at the meal minus its share while waiting.*

| Weight w | Share waiting | Share at the meal | Gain this round |
|---|---|---|---|
| 0 | 1/(1+9) = .10 | 7.4/16.4 = .45 | **.35** |
| 2 | .45 | 54.6/63.6 = .86 | **.41** |
| 4 | .86 | 403/412 = .98 | **.12** |
| 6 | .98 | .997 | **.02** |

At first it is awake only when fed. After some ten rounds it fills most of the waiting. *She has begun to miss it, and nobody told her to.* Then it hardly grows on, because it now pays for the waiting it occupies. **A want is full-grown when it is as awake in lack as at the meal.**

If something else meets the need while this want is not in mind, it loses by the same table, read backwards: a strong want at first almost nothing, then much: long loyalty, then a quick end. And if nothing at all meets the need, it reaches its ceiling and stops moving, and line 3 stands still. *Longing in lasting, even lack does not fade.*

*Only what I put in?* "Fed grows, unfed shrinks" is put in. The missing, the ceiling and the late collapse are not.

### c. She wants to be near, and he does not

*What she must have lived.* If he has never turned away, no row knows a face turned away. The nearest rows are those of being near him, and there she reached. **At first she does not hear a no, because she has no ear for it.**

He draws back. Company and being valued open by .5 together while the reaching is awake (.90): it loses .45. Later he comes by himself, they fall by .5 while "sat apart and let be" is awake (say .90): that gains .45. The odds of 9 to 1 become 9 · e^(−.90) = 3.7 to 1. And so on:

| His no, number | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Share of reaching | .90 | .79 | .61 | .43 | .28 | .17 | .11 |

These are shares, not dice. At .43 her hand goes *half* out and stops. What his face does then tips it.

*When does she still not listen?* When she is very lonely **and** has lived that he gives way on such days: the rows with that need open are then rows of reaching that were fed. If they match better by 2, the odds of .124 become .124 × 7.4 = .92, the share .48 instead of .11. If his no was as firm on lonely days, there is no difference. So the rate is set nowhere; the two of them write it. If he always gives in, she learns that a no is an opening bid. If her reaching hurts him, her need to care opens (evidence/04, row 19), and the reaching pays for that too.

*Only what I put in?* Largely, yes: this is the old law of effect, and what hurts her in his drawing back is given. New: not hearing, half-hearing and lonely insisting fall out of the same lines.

## 5. What comes out wrong

1. **She does not dread.** The moments *before* a hurt lose weight, the hurt itself ends about even, what she did while it eased gains. She learns to flee when it looms again. But the bad scene does not come at night, in the quiet, and people lie awake with exactly that. I do not add a line for it.
2. **A new love frees her too fast.** By 4b, a want for someone gone dies when others feed the same need. In the one study at hand a new partner made almost no difference, and the bond faded over years (R10.1; the rate is loose).
3. **A plan does not quiet her.** In people a firm plan ends the intrusions though nothing is done yet (Masicampo and Baumeister 2011, abstract). In her only the body's report does.
4. **She could live on dreams.** One sharp memory in a silent room is as loud in line 2 as the person, feeds company as well, and grows by it. In people, thinking of someone close helped only a little more than thinking of a stranger (d = .26, R28.10). Many memories sounding together are paler; I cannot show that this is enough.
5. **Nothing wholly new.** She can do what she once did, and mixtures of it.

## 6. How she is changed by living

For k alike rows of equal weight, their joint pull is k·e^w. So two things change her:

- **Repetition (k).** What is often done becomes likelier, with no need met. Found: frequency alone nudged later choice, with no more liking (R16.5, one registered experiment, b = .144).
- **Feeding (w).** This is the want.

From both together:

- **Old things are hard to turn.** A round that moves one row by .4 moves each of a hundred alike rows by .004. Early on everything changes her; after a hundred evenings one evening hardly does. Found: habits build steeply, then level, over about two months or some 220 occasions, with huge spread (R16.1, R16.3). The kind fits; the times are not derived.
- **Spread out beats all at once.** Once a need is met, more of the same moves nothing; it must open again first. Found: reward learning spread over two weeks kept 87 % after three weeks, massed 30 % (R17.8, about 30 people, money). It also holds for word lists (R17.7), so mine is not the whole reason.
- **What sleeps does not fade.** A row that is not awake keeps its weight for ten years, and its place calls it back. Found: a learned pull on attention after 7 to 9 months (R17.4, 13 people); what is unlearned is not erased (R17.5).

## 7. Nearest relatives

- **Attention; modern Hopfield networks** (Ramsauer 2020, abstract). Line 1 is attention over her own life, with a lived weight on each row. A Hopfield net returns the pattern and comes to rest; mine returns *what came next* and may never rest.
- **State-space models** carry the past through trained decays. Here nothing decays.
- **Memory networks.** Neural Episodic Control (Pritzel 2017) also appends every moment and looks it up by likeness, but stores an estimated return per action, with chosen discount, learning rate and horizon.
- **Nearest: latching networks** (Ryom 2021). A cortical model that hops by itself from memory to memory, because what is active tires: thresholds rise, with chosen time constants. The authors note that this keeps their model from repeating an item at once, as people can. In mine nothing tires: a thought leaves because waiting costs it or the need fell, and *stays* when neither happens.
- **Klinger's current concerns** (2013), nearest in psychology: goals make people respond to cues, in thought when they cannot act. There a goal begins, is held and ends. Here no goal exists as a thing.
- **Drive reduction as reward** (Keramati and Gutkin 2014, not opened) is the parent of line 3. New: no value function, no rate; credit goes by how awake something was; the total is conserved.

A hint from outside: in 3,359 records of thinking aloud, words about the great worry of the time *rose* up to the point where the mind jumped away, against the authors' expectation (Mildner and Tamir 2024, β = .064). A tune that breaks off at the missing note would look so. So would other things.

## 8. To the last, and most in doubt

**I defend** line 3 with its two consequences: the total of wanting is conserved, and a want grows by the difference between being awake at the meal and awake in the waiting. And: *a thought cannot get past the point where the body would have had to change.*

**I doubt most** line 1 over a whole life. W is trained on hours. After a year millions of strange rows stand against a few right ones, each with its small share, and her thoughts turn to porridge unless likeness sharpens with the number of rows. I have no line for that. Next: that she cannot dread.

## Sources

*Opened, in part:* Liikkanen and Jakubowski 2020, 10.3758/s13423-020-01750-7 (passages found by search words). Klinger 2013, 10.3389/fpsyg.2013.00415 (passages). Mildner and Tamir 2024, 10.1093/pnasnexus/pgae230 (introduction, results, part of the discussion). Ryom 2021, 10.1371/journal.pcbi.1008809 (introduction, passages). Pritzel 2017, arXiv 1703.01988 (model section). *Abstracts only:* Ghibellini and Meier 2025, 10.1057/s41599-025-05000-w; Poerio 2016, 10.1080/02699931.2015.1049516; Masicampo and Baumeister 2011, 10.1037/a0024192; Ramsauer 2020, arXiv 2008.02217. *Hyman:* only through the review. *R-numbers:* from the project's readings, papers not opened again.

No site refused. Poerio 2016 had no full text in the open service. All sums were done by hand; the values in section 4 are made up to show the course.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
