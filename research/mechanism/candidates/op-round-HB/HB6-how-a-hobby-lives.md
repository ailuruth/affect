# HB6. How a hobby lives and dies

*Designer HB6, round HB. Prose and equations only.*

## 1. The idea

*Most wants live on something outside: water, warmth, a face. A hobby lives on what is still unknown and difficult in a thing, so it eats its own food up and lives on only where there is a next bit at the rim. When she stays away, the field lies fallow: the thing turns strange again, the dull last months lose their edge over the good years, and all it takes is an old pencil in a drawer.*

The field showed me first how interests end. Of 13 amateur musicians who had lapsed and come back, five named family, four moving, three no instrument, one loss of interest (Pitts and Robinson 2016, Table 2). Some came back through a horn seen on eBay one night, a borrowed cello, an invitation. A want without food mostly lies untouched; it does not die.

So there is no list of wants in her. There is only her life, moment by moment: where each moment was, and what it did to her needs. **A want is a clump:** many moments near each other that fed the same needs. It has no border and nobody founds it. Almost every moment stays a lone seed.

**The lines**

> **(1)** a(n) = softmax( ln S − |P(x − X)|² + F n )
>
> **(2)** (y, h) = ( a(n) − a(0) ) · (X, F)
>
> **(3)** Sᵢ(t) = Σₛ aᵢ(s) / (t − s)ᵈ

(1) Of all she has lived, that is awake which is still strong, resembles what is here, and once fed what she now lacks. (2) What she does and looks for is *the difference between two readings of the same life: one with her needs, one without.* (3) A moment is as strong as all its wakings together, each fading with age.

| Sign | What it is |
|---|---|
| x | where she is now: what the other part hands over (things, people, faces, voices, hour, her body), and her own last pull |
| xᵢ, X | the same for each lived moment i; all of them as rows |
| fᵢ, F | what moment i did to each need: relief positive, hurt negative; all as rows |
| n | how much each need presses now; needs run as in the given table (evidence/04) |
| P | what counts as near |
| a(n), a(0) | how awake each moment is, with her needs and with none |
| Sᵢ | strength of moment i; s runs from i to now; a moment is fully awake when it happens (aᵢ(i) = 1) |
| y | the pull: where she would have things go |
| h | what she looks for beyond what is simply to be expected here |
| d | how fast strength fades with age |

One entry of the given needs concerns this row. Need 20, the new, is worn down by sameness. I read "how new" off line 1: minus the logarithm of the share of her life that lies near x, −ln Σᵢ (Sᵢ/ΣS) e^(−|P(x−xᵢ)|²). *A strict critic may count this as half a line.*

**Where line 2 comes from.** Let W be how much better this place looks to her because she needs something: W(x, n) = ln Σᵢ aᵢ(0) e^(n·fᵢ). Its slope in x is 2PᵀP Σ(aᵢ(n) − aᵢ(0)) xᵢ; the terms with x itself cancel, since both sets of weights sum to one. That is y, up to a fixed factor. Its slope in n is a(n)F, what she hopes for; a(0)F is what is to be expected; h is the first minus the second. If she needs nothing, y and h are exactly zero.

**The want moves.** Moments in the middle of the clump relieved the need for the new little, moments at the rim more. So y points from the middle to the rim: to the harder drawing, the stranger light. A thing with no rim, such as a solved puzzle, is soon eaten.

## 2. State, trained, lived, inborn

- **State:** X, F and S; the needs n; her last pull.
- **Lived:** every row and every strength. She begins with none.

| Number | From where |
|---|---|
| all of P, with its scale | trained |
| d | trained on minutes to hours. For weeks one weak reading, about 0.4 (section 6). For years a bet |
| courses of the needs | inborn, by evidence/04; where that table is blank, so are they |
| what an event does to a need | inborn at first touch (sweet, warm, hurt, a face, a voice), else trained |
| the 1 in aᵢ(i) = 1 | **chosen:** a birth counts as much as one full waking |
| length of a time step; number of directions in P | **chosen:** two sizes of the apparatus |

**Three are chosen.** None says how much anything matters to her. The unit of time drops out, since it multiplies every S alike.

## 3. How it is trained

On two people face to face (Seamless Interaction and the like). Both are run through the lines, each with their own hidden needs and rows from the start of the recording. The one goal: *that what this person does next, in face, voice, gaze and turn, is as likely as possible given y, h and what the moment just did to them.* No label, no smile and no attention from the other stands in it. Without needs, y and h vanish, so training cannot explain what people do *towards* something while leaving need out.

**The recordings can teach** what counts as near, how a pull looks on a face, how strength fades over minutes, and some of what a look or a silence does to a need. **They cannot teach** hunger, years, hobbies or a return: those come from the inborn table and from living. The recorded people's own past is missing too, and the hidden needs will be blamed for part of it.

## 4. What comes out by itself

### a) The bad end loses its edge while nobody does anything

A return belongs to my row; this form of it I did not expect. She has drawn for three years, equally often: two good ones (f = 1 for the need in question) and a last, dull one (f = 0). Then life takes her away. I take d = ½ only because its roots can be done by hand. Moments laid evenly between ages A and B then have together the strength 2(√B − √A).

*On leaving* (days): good 2(√1095 − √365) = 2(33.09 − 19.10) = 28.0; dull 2√365 = 38.2. The good years hold 28.0/66.2 = **0.42** of what a pencil wakes.

*Ten years later:* good 2(√4745 − √4015) = 2(68.88 − 63.36) = 11.0; dull 2(√4015 − √3650) = 2(63.36 − 60.42) = 5.9. The good years hold **0.65**.

With the need at 1, W rises from ln(1 + 0.42·1.718) = 0.54 to ln(1 + 0.65·1.718) = 0.75. The limit is ⅔ for every d: two years of three. **Just after the end, the end weighs too much; from far away, every hour counts the same.** Without a cue nothing happens, since ten years of other life lie nearer.

Meanwhile drawing has turned new. Its strength went from 66.2 to 16.9. If she left at thirty, that of her whole life went from 2√10950 = 209 to 2√14600 = 242. Its share is (16.9/66.2)·(209/242) = 0.22 of what it was, and newness is up by −ln 0.22 = 1.5. After one month it would be up by about 0.17. *A month's break hardly helps a stale hobby; years do.*

Then the wall comes back. Drawing is as familiar as on the day she left when 2√k ≈ 66.2 − 16, so after about 630 days. The first time it took 1095. *The second spring runs through faster.* Someone torn away from a thing still growing has no dull year to come back to.

*What I put in:* fading by a power of age. With a fixed share lost per day, 0.42 stays 0.42 for ever. The result has been known since Devenport (section 7). Not put in is its reach: the last bad months with a person lose their edge in the same way.

### b) She wants him to look at her drawing, and he does not

She must first have lived this: five evenings she brought it while he was working. Once he looked (f = +1 for closeness). Four times he sent her off (f = −½: slight and hindrance, by the inborn table). Nothing in the lines knows what a no is. It is a scene, and what the scene did. Let all five be equally strong and equally near. On average it did not pay: 0.2·1 − 0.8·½ = −0.2.

| Her need | W = ln(0.2 eⁿ + 0.8 e^(−n/2)) | weight on the good evening | pull: that weight − 0.2 |
|---|---|---|---|
| ½ | ln(0.330 + 0.623) = −0.05 | 0.35 | 0.15 |
| 1 | ln(0.544 + 0.485) = 0.03 | 0.53 | 0.33 |
| 3 | ln(4.017 + 0.179) = 1.43 | 0.96 | 0.76 |

With a small need the scene is slightly worse than nothing, and other clumps carry her: she draws alone. With a large one she goes to him again, though four of five times were bad. Reckoning by averages, she would never go.

The *direction* is the second thing: y = 0.33·(x_good − x_bad) points from what the four evenings looked like to what the fifth looked like. She learns when, not only whether.

If he had never once looked, every f here would be negative and W below zero for every need.

*What I put in:* need stands in an exponent; that great need drowns out bad experience is this and nothing more. That a no stings at all is inborn. That she looks for the moment I did not put in.

### c) The needier she is, the more she is let down

Let the needs grow from nothing to n by a factor τ, and let G(τ) = ln Σ aᵢ(0) e^(τ n·fᵢ). Then G′ is the relief hoped for, and G″ is its spread among the awake moments, never negative. So

n·h = G′(1) − G′(0) = ∫₀¹ (spread) dτ ≥ 0.

*Need always lifts hope above what is to be expected, the more so the more uneven her past was.* Step by step: he is away long, her need grows, a(n) leans to the best evenings. He comes, and it is an evening like most. It relieves her and still falls short of a(n)F. With little need, the same evening is no letdown. Likewise a hobby with rare great hours, such as fishing, pulls more than an even one with the same average.

*What I put in:* only softmax. I opened no study showing this in people.

## 5. What comes out wrong

1. **A rare terrible thing weighs almost nothing.** Nine good times (+½) and one dreadful (−5) with one person, need 1: W = ln(0.9 e^½ + 0.1 e^(−5)) = ln(1.484 + 0.001) = +0.40, though the average is −0.05. She goes back gladly. The same exponent makes her ask again in (b). I leave it.
2. **His hurt counts only by way of hers.** Not listening costs her something only if his face touches her need to care, or if it turns unpleasant for her. Otherwise nothing holds her.
3. **Noise never gets boring.** A flickering screen resembles nothing lived and feeds the need for the new without end, unless P has learned to see nothing in it.
4. **No hand rusts.** People who came back spoke of weak lips and slow fingers; one found "technically, I just wasn't up to it". Here only the wanting comes back, unless the body part brings the rest.
5. **Nobody in her says "I am someone who draws".** Rachel in the same study feels that otherwise "I've lost like ten years of my life". Such holding on to oneself does not come out.
6. **Interests settle in the wrong shape.** The more life there is, the less one day changes, so she settles smoothly. In people stability is flat through adolescence, jumps at about 18 to 22, then stays (Low 2005, abstract).

## 6. How she is changed by living

In one way only: rows are added, and wakings strengthen. Set against opened findings:

- **Steep, then flat.** Practice M against a fixed background B takes the share M/(M+B), and M grows as T^(1−d). In people early repetitions add most and one missed day hardly matters (Lally 2010, R16.1); the levelling curve fits only some of them (R16.2).
- **After a pause as long as the practice** there is left ((2T)^(1−d) − T^(1−d)) / T^(1−d) = **2^(1−d) − 1**, whatever T is. In a trial with 120 people paid to train for four weeks, the effect was 0.188 visits a week, and 0.096 after a pause of similar length (Acland and Levy, R16.9). That is 0.51, so 1 − d = ln 1.51/ln 2 = 0.59 and **d ≈ 0.4.** This is weak: with its error of 0.074, the second figure allows anything from "nothing left" to "all left".
- **The end weighs most only at first.** People judged an experience by its peak and end after a short interval, not after a long one, with the border probably between 3 and 7 weeks (Geng 2013, abstract). This speaks for (a).
- **Against (a):** in rats an older preference returns well under 48 hours. Over days to weeks it came back less than this kind of fading foretells, and in a newer experiment no change showed (Van Allsburg and Shahan 2024, 2025). I found no test over ten years.
- **Not supported:** that *why* she left decides whether the return lasts. In Pitts and Robinson the 13 who came back and the 7 who did not gave the same sort of reasons.

## 7. Nearest relatives

- **Instance-based learning in ACT-R** is very near: strength ln Σ tⱼ^(−d) plus similarity, softmax, then the average outcome, with d set to 0.5 (model section of doi 10.1111/tops.12773). *Lines 1 and 3 are nearly this;* I came from hobbies and arrived at a known house. Different: many needs stand inside the softmax; near is learned; what need wakes grows stronger; and line 2 has no counterpart. There an action is picked from a list by its average. Here there is no list.
- **Devenport's temporal weighting rule** averages worth by 1/age. Result (a) is his. He has no needs, no place, no fallow.
- **Attention:** line 1 with n = 0 is attention over her life with a bonus for recency. The difference of two softmaxes exists (Differential Transformer), but there both are free and the second cancels noise. Here the second is the *same* reading with need taken out.
- **State-space models** forget by fixed shares; for such an average "the passage of time alone cannot change the relative valuation" (Van Allsburg and Shahan). Many rates side by side can imitate a power for a while: the fair test.
- **Memory networks:** reading leaves no trace there. Here it keeps a moment alive.
- **Transformers with ACT-R fading** exist for songs (PISA); *Ex2Vec* gives liking a chosen arch over repetition.

## 8. What I defend, what I doubt

**To the last:** line 2. *What she does is the difference between her life read with her needs and the same life read without.* One difference gives direction, strength and rest.

**Most in doubt:** that one d holds from seconds to ten years. The gaps between hearings of a song already fall with a slope of 0.86 within a week and 1.74 within a year (Reiter-Haas 2021). After that, the exponent for need: not listening, and going back to harm, come in one piece.

## Sources

*Opened:* Pitts and Robinson 2016, 10.1017/S0265051716000152 (nearly whole); Van Allsburg and Shahan 2025, 10.1007/s10071-025-01982-x (introduction, discussions, appendix; their 2024 study, 10.1007/s10071-024-01840-2, through this and its abstract); in parts Reiter-Haas, arXiv 2108.02138, PISA, 2408.16578, Ex2Vec, 2311.10635, Differential Transformer, 2410.05258, and 10.1111/tops.12773. *Abstract only:* Geng, 10.1002/bdm.1755; Low, 10.1037/0033-2909.131.5.713. *By earlier readers:* R16; I looked up Acland and Levy's figures again. *Not opened:* Devenport 1998, 10.3758/bf03199210. I found no long study that follows hobbies through a dry time.

**Refused (browser check):** www.revistas.unam.mx, learnmem.cshlp.org.

**Sums** by hand, roots by calculator; two calls took two and three roots at once, not singly as instructed.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
