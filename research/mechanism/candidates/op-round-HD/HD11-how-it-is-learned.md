# HD11. How it is learned

*Designer HD11, 2026-12-29. Prose and equations only. "They" is whoever she lives with.*

## 1. The idea

Recordings of strangers give her two things that must be kept apart: *ears*, which she keeps (what counts as alike), and *manners*, which are a loan (what people do next). How fast the loan is paid back is not set by anyone: training learns it, because it is the same as how much people differ from one another. The one she lives with she comes to know as they are, since their answers come from outside; herself she makes, since her deeds are drawn out of her own past, and so out of everybody she becomes somebody.

**In short: ears for keeps, manners on loan. They are learned; she is made.**

**The lines** are those of the page. I found nothing in them to add for learning. What I change is what stands in the list, what a blank means, and what is trained.

> **(1)** uₖ = Σⱼ softmaxⱼ( −‖qₖ − qⱼ‖² ) ( uⱼ₊₁ − Δ Σᵢ b²ⱼ₊₁,ᵢ / 4τᵢ ) − ρ
>
> **(2)** m ~ softmaxₘ( uₘ − ‖x − yₘ‖² )
>
> **(3)** x ← yₘ₊₁ + G ⊙ (y − yₘ₊₁)

| Sign | What it is |
|---|---|
| x | What goes on in her: felt body, whoever is there, the room |
| y | The same places as reported. One place says whose moment it is: hers or not |
| yⱼ, qⱼ | A lived moment as reported; the same with the deed done in it. j+1 is the moment after it |
| m | One moment, drawn whole. She does its deed, and her face shows it |
| uₘ, ρ | How well life went on after moments and deeds like m; the number that makes (1) come out even |
| bⱼᵢ | How far need i was from rest, in ordinary spreads |
| τᵢ, Δ | Need i's own time; the length of a moment |
| ‖·‖, G | Distance, and how far each place is put right, as training has learned them |
| a blank | Averaged over what is ordinary there |

The last row is the only new one. In a recorded moment the body is blank. Averaged over the ordinary, b² is 1, because that is what "in ordinary spreads" means. And how alike a blank is to a lack b is the mean of e^(−s²(b − b′)²) over ordinary b′, with s the trained scale of that place: (1 + 2s²)^(−½) · e^(−s²b²/(1 + 2s²)). So a stranger's moment is neither nearest to her for want of a body nor out of reach.

## 2. State, trained, lived, inborn

**State:** x and the given body. **Trained once, before birth:** ‖·‖ and G. After birth nothing is trained. **Lived:** the list, and with it u and ρ. **Inborn:** the needs and how they run. **On loan:** the strangers' moments.

**Why the worth may stay blank.** The page says u is blank in recorded moments and leaves it there. It has to be, for two reasons.

- *It comes out as nothing.* In a list of strangers alone every b² is 1, so every moment costs the same c. Put u = constant into (1): the constant cancels and ρ = −c. All u are equal, and u drops out of the draw.
- *It would be counted twice.* Recorded people also acted from need. If their habit had the share h of a deed and their need weighed it with e^v, the recording shows h·eᵛ. Strangers' habit *is* strangers' need, already spent. To guess their needs and add them once more would be wrong.

So the recordings do not lack something. They hold what wanting has left behind in other people, and not a trace of what it is to want.

**The loan has no length.** The page counts "length of the starting list" as a chosen number. It is none. Let S be the summed likeness of the strangers' moments to now, and let the trained step between "hers" and "not hers" cost e^(−κ). What the strangers weigh, measured in moments of her own, is

**α = e^(−κ) S.**

Double the list and S doubles; training then finds κ larger by ln 2, and α is as before. Without the step it would be hopeless: 4,065 hours seen from both sides, at one moment a second, are 4,065 · 3,600 · 2 = 29.3 million moments. Three hours an evening give 10,800. She would need 2,710 evenings, over seven years, to outweigh the strangers.

| Number | Origin |
|---|---|
| ‖·‖ with the step κ, so α; G for face, voice, room; the spread in the goal (section 3) | trained |
| ‖·‖ on the nine or so needs that fill by themselves | from the given body running alone (section 3) |
| u, ρ, how fast she changes | lived |
| τ of about nine needs | inborn, table 04, roughly |
| Length of the starting list; worth of its moments | *gone:* one cancels, the other is a constant |
| Δ; the power *one* between likeness and need; the width of y | **chosen: three** |
| τ of about twenty needs set off by events, most rest points and spreads, G for her own body | open, as on the page: some fifty |
| ‖·‖ on those same twenty needs | **open: twenty more, which the page did not count** |

## 3. How it is trained

**On** Seamless Interaction: 4,065 hours, 4,284 people, sessions of an hour cut into pieces of two to ten minutes; about half of the natural pairs knew each other.

**Goal: every recorded person is born once.** Take each as "she". Her list is her own earlier moments, marked hers, and everyone else's, marked not hers. What both people really did next should have been as likely as possible under (2), with u = 0:

> **max over ‖·‖, G:  Σ ln Σₘ softmaxₘ( −‖x − yₘ‖² ) · N( y₊ ; yₘ₊₁ )**

N is a normal density with trained spread. The sum runs over all m, so no draw stands in the way of the gradient. It is her own line, asked how it does as a beginner with a loan. The rule behind it is that of matching networks: "test and train conditions must match" (Vinyals 2016). Nothing in it asks for smiles, attention or time.

**What this teaches: how fast to stop being everybody.** Look at one kind of moment and one deed. People do it with different inclinations θ. The lines foretell it, after n own moments of which a had the deed, with

(αp + a)/(α + n), p being the strangers' share.

This is exactly the best foretelling if the θ of people are spread as Beta(αp, α(1 − p)). That spread has variance p(1 − p)/(α + 1). So training sets α where the share ϱ of all variance that lies *between people* is 1/(α + 1), which gives

**α = 1/ϱ − 1.**

*Where people are all alike, strangers stay in her long. Where people differ, a few moments of her own outweigh them.* (HA10 had the same quotient for the partner's mark.) The distance must be allowed to make the step κ long for one kind of moment and short for another; a plain weighted distance could not.

**What the recordings cannot teach, and where it comes from**

1. *How alike two states of her body are.* No body is recorded, so nothing ever pulls on that part of the distance; it stays where someone happened to set it. **This is a hole in the page.** "It hangs on her lack" is true only if the distance tells a lack of 3 from a lack of 1, and nobody has taught it to. My answer: before she meets anyone, the given body runs by itself, with nobody there, under the same goal: foretell your own next state. Whoever must foretell hunger has to tell hungry from full. That teaches ‖·‖ for the needs that fill by themselves. The twenty needs that wait for an event stay silent in there, and their part stays open.
2. *Which lack goes with which deed.* Strangers have deeds without bodies, and the body running alone has lacks without deeds. The two halves have never stood in one moment. **The first time they do is her first hour of life.** This can only be lived.
3. *How exactly she feels her own body* (G there). If every report were exact, training would set G to 1 and no daydream could ever move her. It needs a source on how people feel their bodies. I have none.
4. *Long times.* An hour is the longest life in there. People came about twice each (3,205 natural training sessions, so 6,410 seats, for 3,243 people), and that is all it can know of "another day".

The set also holds notes in which people say what they felt: 751 of them, 1.1 hours. I leave them out. They are labels, and the project wants none.

## 4. What comes out by itself

*Tallies are invented and moments of one kind are taken as equally alike.*

### A. Out of everybody she becomes somebody

She begins as the average stranger: p = .2 for going on after a turned head, α = 4. She has no inclination of her own. She draws, does what she drew, and *that* joins the list as hers.

- The first time she happens to go on: her share becomes (.8 + 1)/5 = .36.
- The first time she happens to let be: .8/5 = .16.
- On average .2 · .36 + .8 · .16 = .20. *Living alone does not move the average at all; it only moves her away from it, to one side or the other.*

This is an old urn (Pólya's): each ball drawn goes back with another of its colour. The share settles, and where it settles is random, spread as Beta(αp, α(1 − p)) (Pemantle's survey, after Blackwell and MacQueen). But that is, letter for letter, the spread of people from which training took α. So:

**In the end she is as different from the crowd as the people in the crowd are from one another.** Here the variance is .16/5 = .032, a spread of .18 around .20. Nobody asked for a character. The recordings hold no "she", training aims at foretelling others, and what comes out is one more person.

*When is it settled?* After n moments the variance is p(1 − p)/(α + 1) · n/(n + α); with n = 1 that is .16/25 = .0064, and by the two cases above .2 · .16² + .8 · .04² = .0064. **Half of who she will be is settled after α moments,** as many as it takes to outweigh the strangers. The first deed moves her by up to .16, the hundredth by less than .01.

*And them?* Their answer does not come from her list. If strangers come round half the time and they do so one time in ten, then after 36 moments she expects (4 · .5 + 3.6)/40 = .14, and later .10, whatever she drew. *One and the same line learns them and makes her.*

**Put in:** that deeds join the list. **Not put in:** that the end is a person and not an average, that her spread is people's spread, and the difference between learning someone and becoming someone.

### B. She wants, and they do not: the first evening, the tenth time, the four hundredth

They turn away. A lack b that stays for half its own time costs b²/8: 1.125 at lack 3, and the ordinary .125 for a stranger's moment.

*First evening.* All u are equal. She goes on with **.20, at lack 0 and at lack 3 alike.** She feels the lack, and it does nothing. She behaves like a guest.

*After ten such moments.* Twice she went on and they came round once; eight times she let be, and they came back in a quarter. With the strangers' .8 and 3.2:

- going on: u = (−2 · .5 · 1.125 − .8 · .125)/2.8 = −.438
- letting be: u = (−8 · .75 · 1.125 − 3.2 · .125)/11.2 = −.638

Odds (2.8/11.2) · e^.201 = .306: she goes on with **.23**. At lack 1 it would be .204. Had they come back by themselves in three quarters, letting be would stand at −2.65/11.2 = −.237, and she goes on with **.17**.

*Much later.* The strangers have faded, and between the two deeds stands the difference δ from her own life alone, .281 here (−.563 against −.844). Now her deeds feed the list from which they are drawn. If a deed is drawn with N·eᵘ, then d ln N₁/d ln N = e^(u₁)/w̄, w̄ being the average weight, and so for small differences

**the odds of a habit grow as (n + α)/α to the power δ.**

At n = 396 that is 100^.281 = 3.65. The odds of her *habit* went from .25 to .91. In the hour of lack she goes on with .91 · 1.325 = 1.21, that is **.55**. With the one who mostly comes back it is .25/3.65 = .068, in the hour of lack .052, that is **.05**.

The same beginner has become two people, and nobody's rate of coming round has changed in all that time. *What need tilted a little each time has turned into manner.* That the wish is in the habit even when she lacks nothing follows as well: at lack 0 she now goes on with .48 with the one and .06 with the other.

And it slows: every tenfold of life does as much as the last. Fast at first, then slowly, without a rate.

**Put in:** that need tilts the draw. **Not put in:** that wants are mute at first, the two people, the power, the slowing. *Honest limit:* lack held at 3 and equal likeness are kind assumptions, and .55 is not a forecast.

### C. In the great rare moments the strangers come back

After n moments of a kind her own share is n/(n + α). With α = 4:

| Kind of moment | n | Her own share |
|---|---|---|
| Answering a look, twenty times an evening, after one evening | 20 | .83 |
| Supper, after 76 days | 76 | .95 |
| A quarrel once a month, after a year | 12 | .75 |
| The first long parting | 0 | 0 |

A year with them, and nobody is left of the strangers at supper. But when they stand in the hall with a suitcase for the first time, she has no moment of her own, and *everybody* speaks out of her. The first year does not overgrow the loan evenly: it is paid back in small coin, and what is borrowed for the great moments stays borrowed.

**Put in:** likeness. **Not put in:** this unevenness. **And it goes badly wrong,** see 5.1.

## 5. What comes out wrong

1. **At the first real quarrel she acts one.** The makers had "rare and challenging" scenes played by professional actors with experience in improvising, 1,320 of the 4,065 hours. Exactly where her own life is empty, the nearest strangers are actors. What nobody recorded, a refusal in earnest between two people who need each other, she will take from people performing it. Leaving the actors out of the list, and using them for the ears only, needs no number. Then she would meet the first quarrel with whatever is a little like it: helpless, and more truthful.
2. **She is born mute in her wants.** On the first evening hunger, cold and loneliness change nothing in what she does or shows. In people it is the other way round: wanting is there first, manners come years later. The only help lies in the given body: if it cries by itself at hurt, the cry is reported, joins the list with the lack beside it, and is drawn from then on. That holds for the few reflexes research shows, and not for wanting someone.
3. **Who she is hangs on the dice of the first hours.** For how much a face moves, the person explained 58 and 32 % of the variance between five-minute calls (R20.1). So α = .42/.58 = .73 and .68/.32 = 2.1 calls. *Half of how lively she will be would be settled by lot within the first quarter of an hour.* Worth can pull against it later, but only by a power of time.
4. **She becomes someone in general quickly, and someone with *them* slowly.** Between strangers the partner explained .77 %: α = .9923/.0077 = 129 calls. Between spouses the pair's own part is at most 37 % (R20.2, error included): α = .63/.37 = 1.7. The recordings are nearer to the first kind. HA10 saw this danger; it stands.
5. **Seconds count as if they were moments** (the brief's fault 2). A hundred seconds of one supper are a hundred draws for the lines and one for a person. Training on whole hours will find *some* discount, right for an hour and untested for a year. All n above mean occasions.
6. **A deed that failed still counts for itself.** In A the average does not rise with refusals, but a run of going on by chance lifts her share even if every one was refused, until u outweighs it. I have not mended this.

## 6. How she is changed by living

Only by more moments. What the lines say about it, and what is known:

- **One stays oneself.** Expressivity in one call against the person's other calls: r = .74 and .59; after four months or more .55 and .36 (R20.1). In the lines a settled share hardly moves. Agrees in direction.
- **Starting alike does not end alike.** *Opened:* Laskowski and others 2022. Genetically identical fish, each put into near-identical surroundings right after birth, were followed for ten weeks (26 of them completely). They fanned out: differences between them grew step by step, and early ones foretold later ones. The authors take this pattern as a sign of positive feedback. **Against me:** the differences were already large on the *first day* (repeatability .65 for swimming speed), and the authors look for the cause before birth. In my lines everyone starts at zero. In mice, 40 of one inbred line living in one large cage also grew apart over time (Freund 2013, abstract). Animals, and movement; no faces.
- **Repeating alone makes a choice a little likelier,** b = .144, without its being liked better (R16.5). That is the urn without worth: one registered study, hardly significant.
- **A daily act levels off after a median of 66 days** (R16.1). n/(n + α) = .95 means n = 19α, so α ≈ 3.5 (HA10's sum). My 4 is near it by choice, not by proof. A trained α far from this for daily acts would speak against the design.
- **The measure of answering is learned at home.** Two-month-olds were less responsive to a stranger who answered either more *or* less than their mother did (Bigelow and Rochat 2006, abstract, 29 infants). This fits "they are learned".
- **People do not begin with strangers' deeds.** In 106 infants seen four times in their first nine weeks no copying of any gesture was found (Oostenbroek 2016, abstract). A list of adults' moments is therefore *not* how anyone starts.

That last point meets the project's own aim, that she start "from an innate body and reflexes, the way an infant does". The split into ears and manners leaves both ways open **without touching a line.** With the loan she can sit with someone on the first evening and is a polite nobody. Without it she has trained ears and an empty list, can do only what the given body does by itself, and has to be brought up. I do not decide this. I say only that the loan is a convenience and the ears are not.

## 7. Nearest relatives

- **kNN language models** (Khandelwal 2020, parts opened): nearest published model. It draws from stored moments by squared distance, and its makers find that "learning similarity between sequences of text is easier than predicting the next word", and that swapping the store carries the model into another field without training. That *is* ears against manners, and it is theirs. Different here: the store takes in what she herself did, so she changes by speaking; what need made of a moment weighs in the draw; one moment is drawn whole, both people in it; outside corrects it. Their mixing weight is tuned; here it is α and has a meaning.
- **Matching networks** (Vinyals 2016): the goal's form. They sort pictures and do nothing that joins their own list.
- **Urns with reinforcement** (Pemantle's survey; Roth and Erev named there): the mathematics of 4A. In Roth and Erev's learning the *payoff* is what is added to the urn. Here one moment is always added, and worth only tilts the draw; hence a character even where nothing pays.
- **Attention** reads a list that someone else wrote. **State-space models** go on by fixed matrices and have no "hers". **Memory networks** store and answer, and are not changed by their own answers.

**What I believe is new,** and have not searched for widely: if one and the same weight α is trained to foretell people and then left to feed on its own draws, it yields a person spread as people are. The two halves are textbook; I have not seen them joined for this purpose.

## 8. To the last, and most in doubt

**I would defend to the last:** that the worth of recorded moments must stay blank, since strangers' habits are their needs already spent; and that learning them and becoming herself are one line with two sources, one outside and one within.

**I doubt most:**

1. **The body's part of the distance.** Everything that makes this an inner life and not good manners goes through it, and the recordings say nothing about it. With thirty needs in it, hardly any two moments of hers are alike in all. The averaged blank keeps the strangers from winning *on average*. In the typical hour they may win all the same, and then she never pays back the loan. I could not settle this by hand.
2. **"Kinds of moments."** α, n and the urn are clean only if moments fall into kinds. In truth likeness is graded, and one draw leads to the next. The direction should hold; that the spread comes out exactly as people's does not follow there.
3. **Going on alone is never trained.** The goal looks one moment ahead with open eyes. What she does at the window for an evening is hoped for.

## Sources and access

*Read in part:* Seamless Interaction, arXiv 2506.22554 (introduction, chapter 2); Khandelwal 2020, arXiv 1911.00172 (to section 5); Vinyals 2016, arXiv 1606.04080 (to 2.2); Pemantle, arXiv math/0610076 (passages of 3.2, 4.2, 4.4); Laskowski 2022, 10.1038/s41467-022-34113-y (abstract, results and discussion in parts, through Europe PMC's open service).
*Abstract only:* Bigelow and Rochat 2006, 10.1207/s15327078in0903_3; Oostenbroek 2016, 10.1016/j.cub.2016.03.047; Freund 2013, 10.1126/science.1235294.
*From the project, not opened again:* evidence 01, 02, 04; R16.1, R16.5, R20.1, R20.2; HA page, HA3, HA10, HA12, critic CCHA6.
*Not opened:* Blackwell and MacQueen 1973, Roth and Erev 1995 (both through Pemantle). *Not checked:* how far apart one person's sessions in the recordings lie; whether the goal has one best distance.
*Sites that refused:* none. Crossref's service gave an empty answer once.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
