# GZ9. Materials that remember

## 1. The idea

*She is like a stuff that living keeps bending a little. An hour in which her needs are where they always were in such moments adds one hour to what she is; an hour in which they are far from that, worse or better, adds as much as many hours. Nothing tells her what was good: when she is in want, the only movement that leads out of the want is the one that got her out, and that is what stays.*

**What the materials taught me.**

- *Nobody grades a material.* "The material itself decides how to evolve" (Pashine 2019). It learns what it was *held in*, not what was good.
- *How easily it gives depends on how deep it sits and how far it is strained now.* In a model of foams and pastes, a small region gives at the rate Γ₀·exp(−(E − ½kl²)/x): E the depth, l the strain, x the restlessness (Sollich 1998, eq. 3).
- *It has no clock of its own.* In that model an undisturbed sample takes about as long to relax as it is old (Fielding 1999).

I first wrote the natural line: rising need melts the ground, easing sets it. It breaks. Breath, thirst and hunger rise all day, so everything would melt all day and nothing would last a week. The way out: *strain does not erase; it makes lived time count for more.*

### The lines

**The motion**

ẋ = Σₖ cₖ vₖ + P(y − x) + ξ,  with cₖ = softmaxₖ( ln aₖ − ½|x − pₖ|² )

**The ground**

Ġₖ = cₖ · exp(½|n − nₖ|²) · (1, x, ẋ),  where Gₖ = aₖ·(1, pₖ, vₖ)

**The body**

ṅ = f + [R x]₊ − [M x]₊ ∘ n

| Sign | What it is |
|---|---|
| x | What goes on in her now, many numbers without names: what she senses, her needs as felt, what goes out to the face, and a hidden rest |
| y | What reaches her from outside and from the body: the reader's numbers, and n |
| P | How strongly each sensed part of x is drawn to y. Zero where nothing is sensed |
| ξ | Her flicker: x is never quite still. Its size is the unit of x, which is why no width stands in the softmax |
| Gₖ | One way in the ground, a running sum. aₖ is the lived time in it, pₖ its place (the mean of x there), vₖ where it leads (the mean of ẋ there) |
| nₖ | The need part of pₖ: the needs this way has known |
| n | Her needs. f: what fills by itself. R: what raises. M: what meets |

**Why this and not something else.** Take line 2 apart, with s = ½|n − nₖ|². From d(aₖvₖ)/dt = cₖeˢẋ and daₖ/dt = cₖeˢ follows

v̇ₖ = cₖ · exp( ½|n − nₖ|² − ln aₖ ) · (ẋ − vₖ)

This is the foam's law, with ln a as the depth, n − nₖ as the strain, and the flicker as the restlessness. *The depth of a way is the time she has lived in it, so the law needs neither Γ₀ nor a learning rate.* The same ln a sits in line 1: what is deep draws more of the motion and gives less.

**Content selects.** Line 1 is attention over the ground: the query is all that goes on, needs included; the keys are places, the values directions. With only one way, or with x one number, she could not smile toward someone in one want and turn away in another.

## 2. State, trained, lived, inborn

- **State:** x and n.
- **Lived:** G. Nothing else changes for good.
- **Trained:** how the reader's numbers enter x, P, how x reaches the face, and G at the start, with its ages.
- **Inborn:** f, R, M.

**Numbers.**

- *In lines 1 and 2: none.* The ½ belongs to the flicker, taken as normal; the unit of time cancels.
- *Two sizes are chosen:* how many ways, how wide x.
- *The nine times in f* are inborn; file 04 gives the order of size.
- *R and M are where I fail the brief.* What touches first is partly inborn (sweet, warm, hurt, a face, a voice). *How strongly* each need is raised and met, in units of how finely it is felt, I found nowhere. File 04 has 38 rows, so **up to 76 strengths are without a source.** They name no situation, but until someone fills them they are chosen, and they decide how deep a hurt can write. For being valued, own will and most rows from 23 on, I know of no inborn touch at all.

## 3. Training

**On what.** Seamless Interaction. Each person of a pair takes her place in turn: y is what reached them, the outgoing part of x is what their face and voice did.

**With what goal.** That the motion they made next is likely under line 1, with line 2 running through the talk: −log likelihood of the observed ẋ, summed. No smile counts as good.

**What it teaches.** How a person moves on when met by a face; the hidden part of x, as far as it helps; and the ages at the start. If the first half of a talk helps with the second, the ages must be small enough to let it. So *how stiff she is on her first day* is learned, not set.

**What it cannot teach.** Hunger, pain and parting do not occur, so the ground at the start holds no ways for them: what she does when hungry must be inborn reflex, or lived. The recordings say nothing about weeks. For needs raised within a talk (company, sameness), n is a guess from faces and may be badly fixed.

## 4. What comes out by itself

### First: a want finds its way out without a teacher

Over one stay in a place of want, her tally of direction grows by ∫ẋ dt. With even weight that is simply *where she went out minus where she came in*. Trying things that do not help goes to and fro and adds nothing; the time adds to a. Only what led out leaves a direction. So no reward is needed.

*Its dark side comes with it:* v = way out ÷ time stayed. A low evening she stays in long makes the next one harder to leave.

### Second: she wants them near and they do not

One place: evening, want of company, the other in the room. Let u be the direction toward them.

*She had to live first:* 100 such evenings, an hour each, each ending near them (+1). So a = 100 h, the directions sum to 100, v = 1.

*Tonight they turn away* and the want rises 2 units above what this place has known. Weight at first: e² = 7.4. The place comes to know the want while she stays, so an hour adds about 6.5 h, and nₖ becomes 13 ÷ 106.5 = 0.12. Say she then turns to something of her own (−1), at weight e^(½·1.88²) = 5.9:

v = (100 − 5.9) ÷ 106.5 = **0.88**

*The same again tomorrow:* the strain is now 1.88, the hour adds 5.4 h, the turn weighs 4.9:

v = (94.1 − 4.9) ÷ 111.9 = **0.80**

Each such evening writes less than the one before. *With five good evenings behind them instead of 100,* the first one gives (5 − 2.1) ÷ 8.2 = **0.35.**

*Will she listen?* Two things meet in line 1. The sight of them draws her through P, and near this place lie other ways, those of being turned away from; at the start these come from the recorded people, who I expect mostly ease off. Against them stands the 0.88 with the weight of its hours. The higher the want, the nearer she is to the ways lived in high want. So she goes on sometimes, more after many good evenings and in greater want. Where her going on once made the other come after all, the turn is +5.9, v stays at 105.9 ÷ 106.5 = 0.99, and she has learned to go on. No line says how often.

*What I put in:* that she turned away in the end, and that the want rose by 2. *What I did not:* the falling steps, that a long past holds and a short one turns, and that giving in teaches pressing.

### Third: bad strikes harder than good, until she has lived in want

The strain counts both ways: needs better met than this way has known also make the hour heavy. But a need cannot fall below zero.

- *An ordinary life,* where this way has known a need of 1. The best evening eases it by 1: weight e^0.5 = 1.6. A hurt that lifts it by 3: e^4.5 = 90.
- *A life in want,* where it has known 4. An evening in which it is wholly met: e^8 = 2,981. A further hurt of 1: 1.6.

The same lines give "bad is stronger" to one and "good is stronger" to the other. The evidence is as divided (R17.9). It fits in direction that children who came from institutions into families showed much more pleasure and no change in displeasure (R19.1, by lot). *What I put in:* the floor at zero and the square. The turning over I did not look for.

## 5. What comes out wrong

1. **Nothing comes back by itself.** A glass or a crumpled sheet, held one way long, another way briefly and then left alone, first moves back (Lahini 2017). People do likewise: a learned reach returns after unlearning (R23.8), a learned fear after a day (R17.5). I was sure it would appear. By hand: two ways in one place, S the sum of their directions, A of their times. Left alone she moves at S/A, so S grows by S/A and A by 1, and S/A stays as it is. *No return.* The old comes back only when she is again in the old place or the old need.
2. **She does not get used to things.** The hundredth time the same joke is met as the first, only a moment earlier. People do get used to one unchanging thing; that is very firm (E6). In my lines getting used changes what is *written*, not what is *shown*.
3. **She hardens without end.** Ages only grow. After ten years in a way, an ordinary year turns it by about a tenth. In people the rate at which rank order is lost showed no dependence on age (R23.1). Only new places and unaccustomed needs keep her soft.
4. **What follows late teaches nothing.** If a word of hers hurts someone and they show it an hour later, the weight falls on that hour, not on the word. Only the hidden part of x could carry it over, and I cannot show that it does.
5. **She cannot tell of one evening.** It is in the mean and cannot be had out again, unless it was so heavy that it has a way nearly to itself.

## 6. How living changes her

**A hurt writes steeply, then creeps.** A way 1,000 h old, a strain of 5, all of the motion in it. With w the added weight, the strain is 5·1000 ÷ (1000 + w), and w grows at e^(½·strain²).

- After about a minute and a half the strain is 4 and w = 250 h: a fifth of this way is that minute and a half.
- If the hurt lasts an hour: strain about 3.2, share about a third. If a day: about 2.35, and half.

*Any shock, however great, soon meets a way that knows it.*

**Brief strain, taken back, steadies.** Let the hurt end after that minute and a half, and let her go back the way she came. Out and back pass the same strains and nearly cancel in direction, but the 250 h stay. So the way draws her at 1000 ÷ 1250 = four fifths of its pull, and the next equal hurt starts at strain 4 and writes about 58 h instead of 250. If she got out some *other* way, nothing cancels, and she has been turned.

*It rests on:* ten one-hour separations, one a week, each with a return, made young monkeys steadier for two to three years, by lot, in small groups (R05.9). In 2,069 older people each earlier bad event made later ones add less, while their usual low mood rose (R05.2). *No study shows* that going back the same way matters; that is a prediction.

**What is repeated comes to lead.** A way walked t hours beside rivals of weight A carries t ÷ (t + A) of the motion: fast at first, then levelling. That is the shape of habit (R16.1, median 66 days, 18 to 254); the spread would come from A, how much was there before. *Against it:* a levelling curve fits only part of the people (R16.2).
**Someone gone.** Where they are not sensed, P is zero and the ground moves the parts of x that stand for them: at their hour she is carried toward them. Every such hour adds time and no arrival, so the pull falls as S ÷ (a + t), fast at first, never to zero. Widowed people thought of the dead every week or two after twenty years (R10.11, abstract).

**Mood** is where x stands in its hidden part, with needs not yet eased. Two evenings with the same face can go on differently.

**The night** has no line. With the senses shut the ground runs on itself; by the sum in 5.1 this deepens ways and turns none.

**Closest to line 2 in people:** the influence of an outcome depended on the error "and the number of similar outcomes experienced previously" (Nassar 2010, abstract). That is 1/a. That *need*, and not surprise, makes an hour heavy, I found no study to show.

## 7. Nearest relatives

- **The material model** (Sollich 1998). The same law of giving. *Different:* there a region that gives forgets and starts again at a random depth. Here it moves toward what is going on, and its depth is its history. There x and Γ₀ are free; here neither is.
- **Attention.** Line 1 is one. *Different:* keys and values are not made from a stored past but worn by it, and each has a depth.
- **State-space models.** x is such a state; here its law is itself moved by living.
- **Memory networks.** No slots are written by address and none read out. Without the exponential, line 2 is running-mean clustering. *That part is old.*
- **Titans** (Behrouz 2025), nearest among learners: a memory that goes on learning in use, moved more by what surprises it, with a gate for forgetting. *Different:* there surprise is the error of a stored loss. Here the body decides how heavy an hour is, and nothing is erased, only outweighed.

## 8. The last to give up, and the most doubtful

**I would defend:** *an hour counts by how far her needs are from what this way has known.* It replaces a learning rate, a reward, a rule for good and bad and a rule for forgetting, and it limits itself.

**I doubt most:** the exponential of the square, in units nobody has measured. If needs are felt finely, every small thing writes at once; if coarsely, nothing ever does. After that, 5.2: an inner life that never gets used to anything is not yet a human one.

## Sources and what was read

- Sollich 1998, arXiv cond-mat/9712001: abstract, introduction, the model.
- Fielding, Sollich, Cates 1999, arXiv cond-mat/9907101: abstract, first page.
- Pashine, Hexner, Liu, Nagel 2019, arXiv 1903.05776: first half.
- Lahini, Gottesman, Amir, Rubinstein 2017, arXiv 1608.02429: nearly the whole.
- Keim and others 2019, arXiv 1810.08587; Amir and others 2011, arXiv 1112.3371: parts, background only.
- Behrouz, Zhong, Mirrokni 2025, *Titans*, arXiv 2501.00663: part of the section on the memory.
- Nassar and others 2010, 10.1523/jneurosci.0822-10.2010: abstract.
- R05, R10, R16, R17, R19, R23, files 01, 02, 04: findings as the readings give them; not opened again.

**Not checked:** all values are by hand and rounded; the times in section 6 come from an estimate of the integral. Running-mean clustering is from general knowledge. **Sites that refused:** none. Europe PMC's open service gave a server error twice for the full text of Nassar 2010.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
