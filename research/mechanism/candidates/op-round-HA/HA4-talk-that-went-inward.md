# HA4. Talk that went inward

## 1. The idea

Everything she lives is an exchange of turns, and she keeps the turns in the order they came. When she does something, a turn comes back: from the one who is there or, if nobody is there, from all the turns that ever came back to something like it. *An inner answer is a turn that her own need did not choose.*

**The row's question.** The smallest inner answer that needs no words is not a voice and not a model of a mind. Talk has two seats. In mine, my need has a say in what comes next; in the other it has none. Take the other person away and leave the second seat standing, and something can come back that I did not want. If my need reached into that seat too, I would have a wish and not an answer.

**The lines.**

(1) e, r = softmax( i·W·[T; i]ᵀ + x·W·[T⁺; x]ᵀ ) · [T⁺; x]

(2) i⁺ = softmax( e·W·Tᵀ + (n − r)·R⁺ᵀ ) · T⁺

(3) n⁺ = N(n, x)

| Sign | What it is |
|---|---|
| i, i⁺ | her turn now, and her next: what face, voice and body do, and toward whom. Handed to her face |
| x | the turn that comes from outside at the same time, in the same coordinates (his face as her own muscles would make it), with whose it is. Nobody there: x = 0 |
| e | the turn as it reaches her |
| T, T⁺ | the row of all turns, one from each seat alternately; and the same row one place on: what came next |
| R, R⁺ | beside each turn, by how much her needs fell in that moment (n − n⁺), negative if they rose; and one place on. In (1), T⁺ carries R⁺ with it and x carries what x does to her needs now; r is what is read out of that |
| W | one trained table: which turns count as alike |
| n, N | her lacks, one per need, and how they run (04-the-needs-as-given.md) |

After each moment i, e and n − n⁺ are set at the end of T and R. Nothing else in her ever changes for good. *I count this as part of what T is; a strict reader may count it as a fourth line.*

**How to read them.** The first two lines are one act done from two seats: "after something like this, what came next?" Only the vote differs. In the other seat, *the one outside* votes: lived turns that fit what is really coming (x) count for more, and x itself stands in the row. When nobody is there, nobody votes, and the seat goes on from what was lived. In her seat *her lack* votes: turns that once eased what she lacks now count for more. The lack she stands in is n − r, the lack as the answer leaves it.

**What she feels** is no quantity of its own. It is how the pair (i, e) stands and which way r points.

**Where this comes from.** Vygotsky held that a child's talk with others becomes talk aimed at itself and then goes inward, changed and not just quieter (Alderson-Day & Fernyhough 2015). Two findings gave the form.
- *The seats are older than words.* At 8 to 21 weeks, 73% of infants' sounds stood in exchange with the mother's, and 44.5% of the turns that followed hers came within 50 ms (Gratier 2015).
- *The other seat is not just another voice.* Silent dialogue (against monologue) and thinking about others' minds shared one region, in the right posterior temporal lobe. Dialogue and a mere change of visual viewpoint shared none at the same threshold (Alderson-Day 2016, 21 people).

That my need has no vote in that seat is my own step. No paper says it.

## 2. State, trained, lived, inborn

**State:** i, e, n: two whole turns with their content, and one number per need. **Trained:** W, nothing else. **Lived:** T and R. **Inborn:** N, and a handful of first turns (hurt, then crying). Each of these needs its own opened source; I opened none.

| Number | Origin |
|---|---|
| W | trained |
| Width of a turn | handed over by the part that reads and moves faces |
| How many turns she is born with | the recordings themselves are the first stretch of T, as feature streams |
| How soon he counts for more than people in general | trained, in W: in a recording, the one who sits there predicts his next turn better than strangers do |
| Weight between likeness and need in (2) | trained, but only through needs that move in the recordings |
| How long an inner exchange lasts; forgetting | none, they come out |
| Rates inside N | the readings, where measured. *For most needs the sizes are unmeasured* |
| **Length of one moment** | **chosen** (the recordings could suggest it) |
| **All needs on one scale:** each need's ordinary range counts as 1 | **chosen** |
| **How long he is hidden in training:** from a random moment to the end | **chosen** |

**Three chosen,** and an unknown debt inside N.

## 3. How it is trained

**On what.** Seamless Interaction: over 4,000 hours, two people face to face (abstract read). Each recording is used twice, once from each seat. N runs along; each person's lacks at the start are unknown and are fitted.

**Goal.** Among all turns in all recordings, the one that really came should be the likest, by W, to the one the lines give:

−log softmax( e·W·[all turns]ᵀ ) at the turn that truly came, and the same for i⁺.

For e this is asked only with x hidden, since otherwise the answer is given away. From a random moment on, the partner's turns are taken away, the lines go on alone, and the person's own next turns must still fit. That teaches W to keep someone present who is not heard. T holds nothing of the recording beyond that moment.

**What recordings teach:** which turns are alike, how much this one person counts against people in general, how likeness weighs against a need for company, for being understood, for the new.

**What they do not teach:** being alone, nights, hunger, touch, years with one person. *This hurts less than usual, because (2) has no trained weight per need:* a lack pulls toward whatever once eased it, even if no recording shows it. But the pull is only as right as the one scale I chose.

## 4. What comes out by itself

### A. She wants him near, and he does not

He turns his face away. x is there, so e is close to x. Her next turn is made of the turns that once stood after such a turn. Suppose her row holds there thirty times "let him be" (relief 0.1 each) and ten times "asked once more" (0.3 each), all equally like. With lack L:

share of asking again = 10·e^(0.3L) / (10·e^(0.3L) + 30·e^(0.1L))

- L = 1: 13.5 / (13.5 + 33.2) = 0.29
- L = 5: 44.8 / (44.8 + 49.5) = 0.48

Now let him have looked worn each time she went on. Someone in want wakes her need to care (given, need 19), so those ten turns also hold −0.4 there. With a lack of 3 in it: 10·e^(1.5 − 1.2) = 13.5, and 13.5 / (13.5 + 49.5) = 0.21.

So how far she goes on depends on how much she lacks, how it went the other times, and what it did to him. It is a blend: at 0.29 she lets him be, with something of the asking left in her face and lean.

*Put in:* that eased needs draw, an old thought (drive reduction). *Not put in:* that her care holds her back only if she has seen him suffer from it. If everyone always gave in, nothing holds her.

*And one thing I had not expected.* Let the ten times be nine with no relief and one with 3.0. The mean is again 0.3, but at L = 1 the share is (20.1 + 9) / (29.1 + 33.2) = 0.47. *The one time it worked counts for more than all the times it did not,* the more so the more she lacks. Someone who gives in once in ten times teaches her to go on.

### B. Afterwards, on the stairs

In the evening she joked, he snapped, she went quiet. Her lack was small then, 0.3. After snapping, her row holds five times "went quiet" (−0.4) and twice "asked what was wrong" (0.6). Asking: 2·e^(0.18) = 2.39. Quiet: 5·e^(−0.12) = 4.43. Share of asking 0.35: she goes quiet.

Later she is alone, x = 0. Something she does resembles the joke. By (1), what came after it comes again: he snaps, though nobody is there. Since T keeps the order, *the evening runs through her again, turn by turn.* But at each of her own turns her lack votes anew, and it has grown to 2. Asking: 2·e^(1.2) = 6.64. Quiet: 5·e^(−0.8) = 2.25. Share 0.75. This time, within, she asks him what was wrong. He answers from whatever he, or others before him, ever answered to that, *and she has no vote in it.* He may soften. He may snap again, if that is how he has been.

The turn she took on the stairs now stands in her row. The next time he snaps, asking lies a little nearer.

*Put in:* that the order is kept, and that need votes. *Not put in:* that she goes through it again, that she changes her own part but not his, and that it is practice. An inner state of a few scalars cannot do this: it has no next turn to go to.

### C. The comfort that wears out

He is away and the lack of him has risen. She does what used to bring him, and he comes, within. With his turn comes r, the relief it once brought. While he answers, the lack she stands in, n − r, is smaller. But n runs on x alone, and x = 0. The inner one *covers* the lack and does not fill it.

Something like it is known: thinking of the partner during a cold-water test held blood pressure down about as well as having them there, but only those whose partner was there reported less pain (Bourassa 2019, 102 people by lot, abstract).

The part I did not foresee: the inner answer is lived too, and is added with the relief it really brought, which is none. After k real comings with relief ρ and m inner ones, all equally like, the next inner coming carries

r = ρ·k / (k + m).

After 200 real ones and 100 inner ones, two thirds is left; after 200 inner ones, half. *His face stays and the easing goes out of it.* She uses him up by living on him, counted in times and not in days. When he really comes, the row fills again. *I know of no study that shows this.* It is a prediction and may be wrong.

**In short, a fourth.** The row keeps the seats apart only as far as W has learned to. When he makes a move that is usually hers, what comes up in her is what *he* usually answers to it. So she comes to speak to him, to others and to herself as she was spoken to. This is Vygotsky's step, and it needs no part of its own. The other way round, when she does what he usually does, the one who answers from the other seat is herself. *That is how she, too, is one of the inner ones.*

## 5. What comes out wrong

1. **Great lack makes her blind.** Relief stands in the exponent. In case A with one success in ten, a lack of 5 gives that one memory e^15, over three million, against 49.5. In people attention shifts only slightly toward what is missing (r = .05, evidence file 02). An upper end to lack would soften it. I have not put one in.
2. **She cannot tell what she imagined from what was.** An inner turn is stored like a real one. After weeks alone, much of what she "knows" of him is her own going over it, averaged and smoother than he is.
3. **It does not go inward in the sense of unseen.** Each of her turns is a turn of her face. Alone, she talks with the whole face, like a child of four. Vygotsky's last step, going underground, does not come out.
4. **Only the next turn counts.** If what she did makes him sad an hour later, nothing ties the two together.
5. **Crammed is as good as spread.** In people, learning spread over days lasts far longer (R17.7, R17.8).
6. **A hurt weighs no more than a kindness of the same size.** In the moment people often learn more from the bad (R17.9).
7. **A mood is not carried well.** It is an exchange that has not ended, plus lacks not yet met. When nobody is there, 0 stands among the answers and thins each round, but a softmax can sharpen it again, so an exchange may last minutes or without end. What ends the circling is mostly another need rising: hunger, sleep, the new. Plausible for brooding, doubtful for a quiet good mood.

## 6. How she is changed by living

Only T and R grow. Three things follow.

- **New ways come fast at first and then level off.** With K turns of the old way and m of the new, equally like and equally eased, the new way's share is m / (K + m): steep, then flat, half at m = K. That is roughly the shape found for daily acts (R16.1: it fitted about half of the people, median 66 days). It goes by occasions, not days: hand washing levelled within weeks, going to the gym after months (R16.3).
- **Old ways are outweighed, not erased.** After M further like turns, k old ones hold the share k / (k + M), falling steeply and then ever more slowly. Loss in people is steep and then flat (R17.1), and something usually stays: ten months after returning, about 70% of a sound shift picked up abroad was left (R14.6). *Too simple:* in her nothing is lost by time alone.
- **Who changes her most is who eased her most,** since those turns have the louder vote. In speech, too, it seems to be closeness and not hours together that moves people (R14.1, one couple among twelve housemates).

After a parting he goes on answering, with less and less ease in it, and how often depends on what else she lives. Widowed people think of the dead less often over decades (R10.11, abstract). If she lives on among others, that follows. If she stays alone with him in her, it does not.

## 7. Nearest relatives

- **Attention.** Same form. New: the row alternates two seats with different voters.
- **kNN-LM** (Khandelwal 2020), nearest in form: a growing store of "after something like this, that came", read out by likeness. There the store is text, a tuned weight mixes it in, and nobody speaks. Here the present is one more row and has a vote, one seat has needs, and what is answered goes back into the store with what it brought.
- **State-space models** squeeze the past into a fixed size. A single evening could not run through her again.
- **Memory networks** put a question to a store and get an answer. Here the answer becomes the next question, from the other seat. *General knowledge; none opened.*
- **ConDialInt** (Grandchamp 2019), the nearest published model of inner talk: predictors and controllers for speech. The other's voice comes from adapting one's own models; separate steps switch perspective and cut the talk short. It has no needs and no life with a person. Here the change of seat *is* the operation. In turn it explains shortened inner talk, and I do not.

## 8. To the last, and most in doubt

**I would defend** the unequal vote: *in my seat my need speaks, in yours only you do, and when you are gone, nobody.* It makes the inner one independent without building them a mind, and it is why they can say what she does not want to hear. It can be tested by taking it away: let her need vote in both seats, and the inner one should become a comforter who always agrees, and case B a daydream.

**I doubt most** that one turn is enough to ask with. The lines see only the turn that just was, not the thread. If turns do not differ enough for W to find the right next one, she slips from one evening into another. Close behind: a mean of lived turns can be a face nobody ever made.

---

**Read.** Alderson-Day & Fernyhough 2015, 10.1037/bul0000021: large parts. Alderson-Day 2016, 10.1093/scan/nsv094: abstract, parts of introduction and results. Gratier 2015, 10.3389/fpsyg.2015.01167: abstract, methods, parts of results and discussion. Grandchamp 2019, 10.3389/fpsyg.2019.02019: the model, in part. Khandelwal 2020, arXiv 1911.00172: first three pages. Bourassa 2019, 10.1111/psyp.13324, and Seamless Interaction, arXiv 2506.22554: abstracts. Evidence files 02 and 04, parts of R10, R14, R16, R17, R20; their sources were not opened again. Vygotsky only through others.

**Sites.** None refused. Europe PMC's open service gave a server error (500) twice for Gratier 2015, then read at frontiersin.org.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
