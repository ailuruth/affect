# HC8. Many places: thick ground and thin ground

*Designer HC8, 2026-12-29. Row: what happens with thousands of places? Is the fraction needed? How many are there, and who says so?*

## 1. The idea

Her ground is not a set of posts but something like sand, and living carries it from where things rise in her to where they ease. Where she has lived much the sand lies thick: a day moves it a little, and a way gone back smooths it again. Where she has hardly lived it lies thin: one hour can move all of it, and going back the same way no longer puts it back.

**The lines**

> **(1) E = ½|n|² − log ∫ exp(−½|x − w|²) μ(dw)**
>
> **(2) dx = [ b(x, u) + K(u − x) − T∇ₓE ] dt**
>
> **(3) dw = (w − x) · exp(−½|x − w|²) / ∫ exp(−½|x − w′|²) μ(dw′) · dE**

| Sign | What it is |
|---|---|
| x | all that goes on in her: seen, heard, face, hands, the body's stir, needs, directions without a name |
| n | the part of x that is her needs; 0 is nothing lacking |
| μ | the ground: how much of it lies at each point w of the space of x |
| w | any grain of the ground; line 3 holds for each |
| E | how high she stands: her lack, and her distance from anything familiar |
| u, K | what the senses report, and how firmly; closed eyes report nothing |
| b | the body: how needs fill, are raised and are eased |
| T | how fast each part slides downhill; needs do not slide |
| dE | the change of E through x, the ground held still |

Against the page, two things change. *Counted places became a quantity of ground,* and *the fraction is gone.* With places of weight one, line 3 is GZ12's old third line. Dividing the ground more finely then changes nothing, as long as its whole amount stays the same.

**One quantity decides everything in this row.** Write G for the squared slope of E along the ground. With places of weight one and shares pₖ, G = Σₖ pₖ²|x − wₖ|². For m places heaped at one spot, at distance r, it is r²/m. G says how easily the ground gives where she stands. By algebra:

- *Height at rest:* if she is lifted by h without anything else moving, the ground itself rises by about G·h.
- *Flying off:* if she moves away from a heap by ds, the gap grows by (1 + r²/m)ds = (1 + G)ds.
- *Not coming back:* take two equal places at the same distance r, and let one be nearer by a hair, Δ = ½r₁² − ½r₂². Then dΔ/dh = −r²·tanh(Δ/2) ≈ −½r²Δ, and here G = ½r². Going up, the difference shrinks by e^(−Gh). Coming down, it grows by e^(+Gh).

The third point matters most. On the way up, all near places are pushed out to one common distance, so *who had been nearest* is almost lost. On the way down, exactly that decides who is drawn in. Two cases, with a full lack, h = ½:

| | G | A hair's difference at the top is, at the bottom |
|---|---|---|
| thick ground | 0.35 | 1.2 times as large |
| thin: gap 10, only two places | 50 | e²⁵ ≈ 7 · 10¹⁰ times as large |

**So the page's sentence needs a condition.** "A way gone back exactly as it came leaves nothing" is always true on paper. *It is true of a life only where the ground is thick, G·h below about 1.* Nobody goes back without a hair's difference.

### The four questions of the row

**Do places fly off?** Not as the page feared. A lone place runs to infinity. With others about, a place that is pushed out soon stands as far away as the next one, and from then on they share the push. While x is still but for her needs, one law holds for any number of places:

Σₖ ln|wₖ − x| rises by exactly h.

*One unit of height always moves one place's worth of ground, however many places there are.* I have not proved that the whole ground stays bounded for every way she can take.

**Is the fraction needed, and where does its form come from?** It is the answer to a small question: move the ground as little as possible, but let it match the height. Minimise |dW|² + (∇_W E·dW − dE)². Setting the derivative to zero gives dW = ∇_W E·dE/(1 + |∇_W E|²). The 1 is therefore an exchange rate between two wishes, *a chosen number in disguise*. In the new words the fraction is a division by 1 + G. *Where the ground is thick it does nothing; where it is thin it removes what living ought to leave.*

The page's own example shows it. There, one blow in an unchanged room moved the room's place by 0.343. Let that place also miss her by 10 in all other directions together, which is little for a hundred directions:

- hurt rises by 1: nothing along the stir, as its gap is 0
- stir 0 → 1: the gap becomes 1 + 1/303 = 1.003
- hurt falls by 1: 1.003 × e^(−1/102) = 0.993
- stir 1 → 0: 0.993 − 1 − 0.003 = −0.010

A third has become a hundredth. *With many directions the fraction makes her nearly unmarkable.* It also gives up firmness: m places heaped together each move r/(m + r²) per unit of height, and as long as m is far below r² that is no less than one place alone. **I strike it.** In the bare line a heap of ten moves by 0.09 in this example, whatever the other directions do.

**Do they crowd, starve, mix up?**

- *Crowd:* yes, at particular spots (4b). What gathers there is missing elsewhere.
- *Starve:* what lies out of reach is not touched. It does not fade either: someone from long ago stays as they were. That is a cost only while ground is scarce.
- *Mix up:* two equal heaps closer than 2 have one common low point. To her, those two scenes are one.

**How many are there, and who says so?** Nobody has to, if there are enough: when twice as many of half the weight change nothing. What remains is the *amount* of ground, M. "Number of places" and "how far the ground gives" were one number counted twice.

*But enough is a great many.* Let ground and life both be spread with width 1 over d directions. For a typical x the integrals give G = (4d/9) · e^(0.31d)/M.

| Directions that truly vary | M for G = 1 |
|---|---|
| 16 | 1,020 |
| 22 | 9,000 |
| 100 | 1.4 · 10¹⁵ |

*A thousand places carry sixteen directions, and each tenfold buys six or seven more.* Beyond that a softmax lets one place take everything. Lucibello and Mézard give the border for random patterns; for 1,000 patterns in 100 directions it lies at sharpness √(2 · 6.9/100) = 0.37, and ours is 1.

## 2. State, trained, lived, inborn; the numbers

- **State:** x. **Lived:** μ. **Inborn:** b (evidence/04).
- **Trained:** the coding of the senses, K, T within an hour, the first ground, and M.

| Number | Origin |
|---|---|
| Coding, K, fast T, first ground | trained |
| Ground afterwards | lived |
| M, the amount of ground | trained by one hour; whether it fits years is unknown |
| How finely it is divided | the machine's limit; the test is that doubling changes nothing |
| How many directions x has | **chosen** |
| A full lack against a change of scene | **chosen** |
| Speeds and first-touch sizes of needs, the slowest T | **no source: some fifty blanks,** as before |

**Two chosen instead of four.** The blanks are untouched. One relief: *M says how soon, not where to.* The resting points in 4b do not contain it, so a wrong M makes her change too fast or too slowly, but not into someone else.

## 3. Training

**On** Seamless Interaction. **Goal:** foretell a recorded person's own next face, voice and turns, with line 3 running, the error passed back through all three lines. Nobody's smile, attention or time is in it. The ground is stepped at the middle of each small move, otherwise a retraced way does not cancel.

**Two things training must bring about here.** Directions that only tremble must shrink in the coding, or they use up the sixteen. And M must fit how much less a person shifts late in an hour than early. The lines predict this: *the same rise and fall should leave less the more often that spot has been lived.* Recordings can test that without knowing anything about needs.

**They cannot teach** bodily needs, weeks, or one loved person.

## 4. What comes out by itself

### 4a. She wants something and someone does not

GZ12's two scenes, now two heaps of ten. She reaches when wanting, before an open face: (want, turned face, reach) = (1, 0, 1). She is still before a turned face: (0, 1, 0). The reach settles at a = σ(want − face + a − ½). *At equal weight 0.50, with doubled want 0.78.* That stands as before.

Now she has reached at (2, 1, 0.78), and it lifts her by 1. The shares are 0.78 and 0.22, so the gaps grow by e^0.078 = 1.081 and e^0.022 = 1.022. The heaps stand at (0.919, −0.081, 1.018) and (−0.044, 1, −0.017). At (1, 1) half the difference of the squared distances is −0.561 + 1.035a, and

a = −0.017 + 1.035 · σ(−0.561 + 1.035a), which gives **a = 0.485.**

With one place each the same evening gave −0.12 (CCGZ6). In heaps of ten it takes *ten such evenings* to get there, by the same equation. The violence that GZ12 disliked came from having two places.

*What she had to live first:* for 0.50 nothing beyond training; for the slow drawing back, evenings that lifted her while she went on. How often she still goes on hangs on her want, their face, and how thick the ground is that she reaches from. *If heaps differ, ln(m₁/m₂) is added inside σ:* a way long gathered is harder to talk her out of. This is not habit by count, since only easing gathers and lifting scatters.

*What was put in:* that seeing them hurt lifts her (row 19 of the needs table), and the two scenes.

### 4b. Growing used to someone

Each day her lack of company rises by A while they are away (s = 0) and falls by A with them (s = 1). In thick ground one day moves little, so coming and going cancel to first order. What is left for a grain at w is

A·[ w·p₀ − (w − 1)·p₁ ], p₀ and p₁ being its share away and there.

If most of the weight nearby belongs to other ground, p₁/p₀ = e^(w − ½), and the drift stops at two points.

- **w = 1.54 holds:** 1.54/0.54 = 2.85 and e^1.04 = 2.83. All grains above the other point come here.
- **w = −0.54 parts:** grains beyond it are carried off to the other side.

*The ground splits.* One part gathers a little beyond what they give. Another, her being alone, moves away from her. A does not appear: a day with doubled longing, eased in the same way, moves her no further once she has settled.

**The page's figure falls.** "He draws her six times as strongly when away" (the critic had twelve) holds for one lone place. With thick ground GZ12's first answer returns: the pull is *equal* in both. In a lone heap of 100 the two gaps, in the bare line, are 11.05 and 9.05, a ratio of 1.2.

What grows with others missing from her life is something else. Let the heap have amount m, and let b be the weight of all other ground nearby:

| b/m | large | 0.24 | 0.006 | 0 |
|---|---|---|---|---|
| resting point | 1.54 | 2 | 3 | about √m further out |

*The less other ground she has, the further what she looks for lies beyond what this one person can give.* I did not look for that. *Put in:* the daily round.

### 4c. A great hurt reaches wide, an easing does not

Lay the ground evenly along one direction, 0.4 per unit, so that about one unit is in reach. Leave everything but the need still.

- **Lifted by 2** (and eased elsewhere). By the law in section 1 the ground is swept out to R with 2 · 0.4 · R = 2, so R = 2.5. The amount in reach falls from 1.0 to about 0.10, and the ground rises by ln 10 = 2.3. It is raised out to about 1.8.
- **Eased by 2** (after being lifted elsewhere). What lay within about 1.25 comes together at one point. In reach are now 1.21, so the ground sinks by 0.2, out to about 1.1.
- **Lifted by 1:** raised out to about 1.2.

*A hollow has no floor and widens with the hurt. A heap is never wider than one place and can hold no more than lay nearby.* So hurts of this size count more than easings and spread further, and nothing in the lines says so. For small heights the two are mirror images. With more directions there is more to gather from and the difference shrinks. The figures are rough: I treated what was swept as lying exactly at R.

*In people:* tones that had brought a loss were generalized more widely than tones that had brought a gain, and these more than neutral ones (Schechtman 2010). A stronger unpleasant stimulus gave wider generalization than a weaker one, though learning itself was alike (Dunsmoor 2017). *Against it:* with smells a shock made the gradient steeper (10.1037/bne0000476). All three read as abstracts.

**And it cannot be taken back.** Where the ground is thin, the hair's difference at the top decides which ground returns. Unlearning such a hurt gathers *other* ground at that spot. She becomes calm there, but she is not the one she was.

### The six faults, looked at

1. *Habit alone:* no. 2. *Time for weight:* a dull hour writes nothing, and a scene lived often moves less each time, which here is firmness. 3. *Without a sign:* no. 4. *The imagined:* open; a daydream that lifts and eases her writes like life. 5. *Late effects:* only what still goes on in x is credited. 6. *Blanks:* unchanged.

## 5. What comes out wrong

1. **Sixteen directions are too few for a person.** Some forty needs, a face, a voice and a room do not fit into a thousand places if they all vary freely. Many needs are at 0 most of the time, which helps, but I cannot say how far. The way out I see is several grounds side by side, each seeing a trained part of x, as attention has several heads. The costs are one more chosen number, and that every ground is written by the whole height, whoever caused it. *I did not put it in.*
2. **Her ground never grows.** M is fixed, so every new scene is paid for by the nearest old one. A heap of 5 at distance 3 from something new, eased there by ½, moves 3 · (1 − e^(−0.1)) = 0.29 towards it. The wider she lives, the thinner she lies. She would get *softer* with age.
3. **Unlearned fear still does not return by itself.** In people it does within a day, d = .57 (R17.5). The lines say only that the old state is not restored.
4. **One evening in one go, and undoing it, exclude each other.** To write itself at once an evening needs G·h well above 1, and there no way back cancels. This may be true of people, but I have no evidence for it, and it means she must meet the great things where she has hardly lived.
5. **In thin ground tremor writes too.** At gap 10 a tremor of 0.1 is a height of 1, more than a full lack. Until training has made the ground thick wherever she lives, noise outweighs need.
6. **The page's bad week** is only half repaired. Seven days now weigh about seven times one kind day, but the kind day still takes its seventh back, also from what had nothing to do with it.

## 6. How living changes her, and on what it rests

Only by ground carried along line 3: scattered where she is lifted, gathered where she is eased.

| What the lines say | Finding | Opened |
|---|---|---|
| Going back does not restore | Unlearning a fear "does not reflect a destruction of the original learning" (Bouton 2002); return after a day, d = .57 (Chalkia 2020) | through R17.5: abstract; full text by the reader |
| A greater hurt reaches wider and is harder to undo from beside it | Dunsmoor 2017, people. In rats, after stronger shock, unlearning at a *similar* tone left more fear of the first; the authors say poorer keeping may explain part or all of it (10.1101/2024.11.29.625989, preprint) | abstracts |
| Daily sameness settles | Nothing opened that measures this for a person | none |

*Where this departs from people:* R17.13 reports that single animals often learn in one step, while thick ground learns smoothly. Only thin ground jumps. That suggests a test: steps in what is new to someone, slopes in what is old.

## 7. Nearest relatives

- **Many grains in honey.** The page's picture is the scallop in a thick fluid. The same physics has asked my row's question. Shearing such a fluid to and fro returns every particle exactly; but particles that come too close change their paths irreversibly. Repeated equally often enough, the suspension reaches a state in which a further round changes nothing, and beyond a critical amplitude it never does (Keim and others 2019, reviewing Pine 2005 and Corté 2008; sections IV and VII B read). *Different:* there, contact breaks the return. Here it is the softmax, and only in the sense that tiny differences grow.
- **Mean-field view of networks** (Mei, Montanari and Nguyen 2018; pages 1 to 8 read). Many units become a mass carried by a flow, and the result stops depending on their number once there are many. *Different:* theirs flows down an error, by step. Mine flows up and down with her own height, which returns. Their proof does not cover my line; that it carries over is my assumption.
- **Dense associative memory** (Lucibello and Mézard 2024; pages 1 to 5 read) has almost my line 1 and shows when one place holds everything. There the places are fixed.
- **Attention** reads places and leaves them alone. The √d in it does what G < 1 asks for here: it keeps the scores small enough for more than one place to count. **State-space models** forget by the clock; nothing here does. **Memory networks** have a slot per event; here nothing belongs to an event.
- **The nearest learning rule** remains Falk and others (arXiv 2312.17723, through CCGZ6). They need fast rise, slow fall and a threshold. Here thin ground does part of that work without either.

## 8. To the last, and most in doubt

**I would defend to the last:** how much a day leaves, whether it can be undone, and whether ground flies off are *one* quantity, G. The fraction hides it. "Going round" is a law for thick ground. In thin ground every way is a way round.

**I doubt most** that thick ground can be had at all. If a moment of hers truly varies in thirty directions, no machine holds enough of it, and she would live in thin ground everywhere: marked by tremor, never able to go back. Then the page's thought would be correct mathematics about somebody who cannot be built this way.

**Not read or checked:** Purcell, Pine and Corté in the original; most of R01 to R31 (R17 used in part). All sums are my own, mostly for one direction or for heaps, and checked by nobody. Left out throughout, as on the page: a place's own gap in the need. That trained codings keep few directions alive is a hope. The minimal-change form is, from general knowledge, close to normalised step rules in signal processing; I opened none.

**Not opened in full:** Schechtman 2010, 10.1523/jneurosci.2377-10.2010 (server error, twice); Dunsmoor 2017, 10.1037/bne0000186 (server error, once), both at Europe PMC's service. **Sites that refused:** none. Used: arxiv.org (1810.08587, 1804.06561, 2304.14964) and the open services of Europe PMC and OpenAlex.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
