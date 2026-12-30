# HA2. Whose is this? (from children with invisible friends)

*Round HA, row HA2. Not read: the older form and every other candidate.*

## What the field showed me

A researcher tells preschoolers that Hikaru is here and only she can see him. Later he has gone to the bathroom. A child says: "He may be pooping." "Because he is late." Then, looking at the door: "Hikaru came back!" (S1.) An invisible stone was given no life by anybody. Nobody had described Hikaru. The child *lent him a body like their own, with its needs, and let it run.* That is why he can come and go.

- **They act by themselves.** Of 632 adults who had ever had such a friend, 38% said it sometimes acted of its own accord, 49% said no (S2).
- **They carry what the child does not take as theirs.** When her father shouts, says a girl of seven, the friend "tells me to rebel against him ... But I say no because it would hurt my dad's feelings" (S3). In 11% of parents' posts the friend takes the blame (S4).
- **They leave when the seat is needed.** Two old studies, seen only in S5, let the friend vanish around the start of school, with more company.

So a mind with many in it has to answer one question at every moment: ***whose is this?***

## 1. The idea and the lines

Several live in her, all of one kind: each has a body like hers with the same needs, and answers the others. Whatever comes in, his face or her own racing heart, is taken by the one it fits best, and corrects that one; those to whom nothing comes simply go on. **She is the one her body keeps coming to; he is the one his face keeps coming to; an invisible friend is one nobody outside is like.**

> **① Z = β(X) + U∘W,  U = softmax(XQ(XK)ᵀ/√d) X**  *(each runs on, and answers what reaches it)*
>
> **② X ← Z + E,  E = softmax(−½‖Y − Z‖²)ᵀ (Y − Z) G**  *(whose is this? that one is put right)*
>
> **③ W ← W + UᵀE**  *(its way of answering changes)*

| Sign | What it is |
|---|---|
| X, Z | One row for each one within: a whole body in the coordinates of her own. Each lack, what face, voice and gaze do, how one looks, and a hidden part. X is now, Z what is expected next |
| Y | What comes in, one row for each body: her own always, his when he is there. Missing entries count as no difference |
| β | How a body runs when nobody answers. The lacks run as in file 04; the rest settles |
| Q, K, G | Shared by all: what one looks for, what one shows, how a seen difference puts the unseen right |
| U | What reaches each one from the others, itself included |
| W | One matrix for each one: *its own way of answering.* One by one: Z_i = β(X_i) + U_iW_i; W_i ← W_i + U_iᵀE_i |
| softmax in ② | Over the ones, for each row of Y; the shares add up to 1, so *nothing that happens is nobody's.* E_i adds up the differences to all rows of Y with these shares. ‖·‖ counts each feature in units of its usual error |

**Handed back:** her face does what the ones holding her body expect of it, the row of Z for her body with the shares of ②. A strict reader may count this as half a line. **Her body** stands outside the lines. It is the given one of file 04, filled by time, set off by events, stilled at first touch (food, warmth, a face or voice turned to her), and reports as her row of Y. *An answer from within never reaches it.*

## 2. State, trained, lived, inborn; the numbers

- **State:** X. A mood is that they have not come to rest yet.
- **Lived:** W.
- **Trained once, then fixed:** Q, K, G, the settling part of β, the units in ‖·‖, and the mean and spread from which every one starts. Before anybody has corrected them they are slightly different average people: *the strangers.*
- **Inborn:** the needs in β; in QKᵀ the pairing of each lack with its own ease (*lack looks at whoever has what it lacks*).

| Number | Origin |
|---|---|
| Weights, units, start | trained |
| How much one moment changes W | trained: it lies in G and the length of U. No rate |
| Speeds of the needs | inborn, file 04, for the nine that fill by themselves. **For most others nothing is measured** and something has to be put in; every design has this debt |
| How loudly lack asks, against the rest of QKᵀ | **chosen.** The nearest finding is tiny: hunger draws attention to food by r = .05 (R30.2) |
| How many can live in her; how wide a row is | **chosen,** two sizes |

*Three chosen, and the blanks of file 04.*

## 3. How it is trained

**On** Seamless Interaction: over 4,000 hours, one-hour sessions of two people in pieces of 2 to 10 minutes; about half of the 2,745 naturalistic hours with people who know each other (S8). One is taken as "she": their face and voice are her body's row, the other's are the second. Then the roles are swapped. All seats start as strangers, and all three lines run through the hour.

**Goal:** the logarithm of Σ_i exp(−½‖Y − Z_i‖²), summed over both bodies and all moments (with the usual term that keeps the units honest). It is the denominator of ②: *someone within should have seen this coming.* Where one of the two is turned away or cut out, the lines run on without their row and are asked again on return (how long to cut is a choice of the training). No smile, attention or need appears in the goal.

**What recordings teach:** how people answer each other and themselves; how fast one gets to know somebody (③ runs inside the hour); how much looks count against manner in "whose is this?".

**What they do not teach:** lack. Nobody knows who was hungry or lonely; the given body can run alongside, but that yields no true link. Days without the other. How long W should hold: an hour sets it, years use it.

## 4. What comes out

### a. She reaches for him, and he turns away

*Lived before:* months in which her reaching was mostly answered. One feature, +1 turned towards, −1 away, in units of the usual error; G = 1. Expected: he within +0.8, she herself +0.6, a stranger 0. For her and the stranger the wrong look costs 1. He turns away: −1.

- He: difference −1.8, exp(−1.62) = 0.198. She: −1.6, exp(−1.28 − 1) = 0.102. Stranger: −1, exp(−0.5 − 1) = 0.223. Sum 0.523.
- Shares: he 0.38, she 0.20, stranger 0.43.
- He within goes to 0.8 − 0.38 · 1.8 = **0.12**: *still slightly turned to her.* She goes from 0.6 to 0.29.

**The largest part of his no is taken as not his;** a stranger within has said it. By ① her lack goes on looking at a him who has not refused, and she goes on reaching: she has not quite heard him. Yet a part has gone into *herself*, and she draws back a little: contagion, from the same softmax.

He turns away again. He is now expected at 0.12, she at 0.29, the stranger at −0.43. exp(−0.63) = 0.534, exp(−0.83 − 1) = 0.160, exp(−0.16 − 1) = 0.313; his share is 0.53, and he goes to 0.12 − 0.53 · 1.12 = **−0.47**. *Now he has said it.*

*Lived otherwise:* he has often said no; he within stands at −0.2. exp(−0.32) = 0.726, against 0.102 and 0.223; share 0.69; he goes to −0.75 **at the first time.**

So: **she hears a no as far as someone within her can say it as him.** Lack does not enter ②; in ① it looks past the one who refuses to the one with ease. If that is she herself on an evening when he held her, what comes from there is the reaching. If it is someone else, she turns elsewhere. *Which one it is, I cannot derive.*

*What I put in:* that a surprise is shared out by fit. What I did not: that the no of someone who always gives weighs less; that it is heard at the second time; that it enters her own body.

### b. He is away for days, and somebody comes

Only her body reports. Its lack of company fills. He within runs on uncorrected: by β *he is lonely too,* so he does not have what she lacks, and she looks at him less. One of the strangers happens to stand at ease; her lack looks there. That one answers in the way of people in general, for nobody ever corrected it. After a while its own lacks fill (tiredness, the bladder), it stops answering and is gone; later it is back. Nobody decided that.

When someone turns up whom it fits, ② gives that person's face to it, and from then on it is that person. **The friend is not forgotten. It is taken.** I did not design for this.

Does it still her need? Its answer lowers the lack in *her row* by δ at each step; her body, which got nothing, corrects the share g of the difference. It rests at x lower, with g·x = (1 − g)δ, so x = δ(1 − g)/g. With g near 1, nearly nothing: nobody is fed by an imagined meal. With g = 0.2, 4δ. So a friend within should help with company and hardly with hunger *if* the body reports company softly. I know of no measurement; it is a prediction.

### c. Something in her that is not she

Her body flares up at being held back: harsh, −1. She has lived herself as gentle, +0.5; the friend from (b) has become rough, −0.5. exp(−1.125) = 0.325, exp(−0.125) = 0.882; shares 0.27 and 0.73. **The anger is his.** He goes to −0.87, she only to 0.10. In the next moment he stands there, harsh, and she answers *him.* Her face: 0.27 · 0.5 − 0.73 · 0.5 = −0.23. It shows anyway.

*What I put in:* that her body has to find its owner like anybody else's. Everything here hangs on that.

### In passing: how long a quarrel lasts

He leaves angry. The one within stays angry until he comes round, in *his* way, for W has learned it. Her mood would last as long as the *other* one usually needs. Diaries of couples could test that.

## 5. What comes out wrong

1. **A great harm out of the blue hardly touches him within.** The further from what is expected, the more surely it is a stranger's. The first blow by a beloved one leaves the beloved whole and puts a second one beside him with nearly his face. As a rule for all that is wrong; bad is often learned more strongly than good (R17.9; contested). I leave it so.
2. **Nothing holds her together but her body.** If the units come out small, every strong feeling becomes somebody. She could fall apart, and the lines would call it a good fit.
3. **Stones get hungry.** What comes from a thing must sit in someone too, and everyone has needs. Children do *not* do this with an invisible stone (S1).
4. **Everybody within has her needs.** He misses her when he is glad to be alone, because only his face is seen, never his lacks.
5. **She does not learn what works.** ③ makes her expect what usually follows, good or bad. Only the glance of lack at an earlier ease prefers the good. A way of reaching that once helped can go on long after it has stopped.

## 6. How she is changed by living

W changes only where there is a difference, and only in the one who took it.

- **Abruptly makes a second one, gradually changes the first.** Rats had learned to fear a tone. Where the shock stopped at once, the fear came back later; where it became rarer step by step, it did not; as many shocks in the reverse order did not help (S6, two experiments). In my lines a large difference goes to another one, and the old one stays and answers again some day; small differences go to the old one and change it. *For people's faces over months nobody has shown this.*
- **What was learned with one stays mostly with that one.** Infants of blind mothers behave differently with the mother and not with a stranger (R19.9). In adults change towards the partner goes only thinly with change towards mother or friend (r .08 to .28; R03.5). This is the share that falls to those who resemble him.
- **A bond fades to the level of a stranger, not to nothing** (R10.1; the speed is not secured). In the lines his seat takes a small share of everybody else and so moves towards people in general. *But* then new company should speed it up, and there a new partner made almost no difference.

## 7. Nearest relatives

- **Attention** is the second half of ①. There rows pass through once; here they stay.
- **Slot attention** (S7) is nearest to ②: "slots compete for explaining parts of the input". There a slot is an object in a picture, found anew each time. Here it stays for years, moves by its own W without input, and *one of the inputs is her own body.*
- **Recurrent Independent Mechanisms** (S9) are nearest to ①: modules with their own dynamics that talk through attention. But those not activated "remain unchanged". Here those who get nothing are the point: they live on.
- **Sorting experience by inferred cause** is nearest to ② with ③: the account in S6, and contextual inference in motor learning (Heald 2021, abstract). There the causes neither meet nor want anything.
- **State-space models** have one state and no owner; in **memory networks** the stored rows do not move.

Every piece is known. New, as far as I know: the self as one of the slots, found by its body; slots that go on with inborn needs when nothing comes; lack as the question they put to each other. With only two, she and he, §4b and c vanish and most of §4a does.

## 8. To the last, and most in doubt

**To the last:** one softmax for "whose is this?" over all bodies *including her own.*

**Most in doubt:** whether it stays alive after training. If looks count strongly, every face goes safely to its owner, every feeling to her, and §4 shrinks to ordinary prediction. If they count weakly, she falls apart. Only the recordings put her between the two, and they hold no friend nobody sees and, I assume, hardly a hard no between lovers.

## Sources

S1 Moriguchi & Shinohara 2012, 10.1371/journal.pone.0044463: whole; 50 and 34 children; Hikaru was introduced by the researcher. S2 Fernyhough 2019, 10.3389/fpsyg.2019.01665: parts; self-report. S3 Yazdi Panah 2023, 10.1186/s12888-023-05360-0: nearly whole; 34 only children, interviews, no counts. S4 Jellesma & Hoffenaar 2013, 10.5334/pb-53-1-117: whole; 89 posts. S5 Welch, thesis, Oklahoma State University 1990: only the passage on vanishing, which reports Svendsen 1934 and Hurlock & Burstein 1932, calls such information "difficult to obtain", and also puts the last appearance most often after the age of ten. S6 Gershman 2013, 10.3389/fnbeh.2013.00164: parts; its correction 10.3389/fnbeh.2021.786900: whole. S7 Locatello 2020, arXiv 2006.15055: parts. S8 Agrawal 2025, arXiv 2506.22554: parts. S9 Goyal 2019, arXiv 1909.10893: parts. Abstract only: Heald 2021, 10.1038/s41586-021-04129-3. Evidence folder: 02 and 04; of R03, R10, R17, R19, R30 only the findings named.

**Not opened:** Taylor's book (1999) and chapter on autonomy and control (2007), the main sources of the field; Gleason 2014. **Against my picture of lack:** children who had lived in foster care had such friends no more often than others from poor homes (Aguiar 2017, 60 children, abstract). §4b leans on need more than the evidence does.

**Refused or behind a browser check:** repository.wellesley.edu, digitalcommons.unomaha.edu. The Europe PMC service answered with error 500 for PMC5663238 (twice) and PMC8809113 (once).

All sums were done by hand with invented starting values; they show the direction, not a size.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
