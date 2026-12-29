# HD2. When something fails

*Designer HD2, 2026-12-29. Prose and equations only.*

## 1. The idea

*When we know how a thing went, how often we did it says nothing more. When we do not know how it went, that we do it at all is the only sign that it must be good for something. So a habit is not a second voice beside the result: it is what stands in for the result where nobody noticed it.*

**Why the page fails here.** On the page a deed gets one vote for each time it was done, and besides that the mean of how it went. Take n such deeds of mean worth u and add one that went r. The weight n·eᵘ changes, in logarithms, by

ln((n + 1)/n) − (u − r)/(n + 1).

The first piece is never negative. A failure counts against the deed only if it was worse than usual by about one whole unit. Below that, being refused teaches pressing. The one unit is the vote itself. No milder version of the vote helps; the question is what the vote is *for*.

**What it is for.** The recorded strangers are the reason the count is there: they do this often and that seldom, and she must know it. But their needs are not recorded. Their count is all we have of how it went for them. Her own deeds are another matter. She did them because of how they had gone before, and those moments are still in her list. To count the deed as well is to count its reasons twice.

**The lines**

> **(1)** uₖ = Σⱼ softmaxⱼ( −‖qₖ − qⱼ‖² ) [ gⱼ ( vⱼ₊₁ − cⱼ₊₁ − ρ ) + (1 − gⱼ) ln sⱼ ]
>
> **(2)** m ~ softmaxₘ( −‖x − yₘ‖² + uₘ − ln nₘ )
>
> **(3)** x ← yₘ₊₁ + G ⊙ (y − yₘ₊₁)

*What a deed is worth: what came of it, and where she cannot tell, how commonly it is done. One moment, drawn whole. What is there corrects it.*

| Sign | What it is |
|---|---|
| x, y, yⱼ, qⱼ, j+1, m, G, ρ, ‖·‖ | as on the page of round HA |
| cⱼ | what the lacks of the reported body cost in moment j: Δ Σᵢ b²ⱼᵢ / 4τᵢ |
| **gⱼ** | how surely her body's report of what followed j reached her: 0 to 1. For recorded strangers 0 |
| **nₘ** | how many lived moments are like m in place and deed: Σⱼ exp(−‖qₘ − qⱼ‖²), the denominator of (1) |
| **sⱼ** | of the moments in a place like j's *whose result is not known*, the share with a deed like j's (each moment counted by its 1 − g) |
| vⱼ | how good it is to stand where j stood: ln Σₘ exp(−‖yⱼ − yₘ‖² + uₘ − ln nₘ), the denominator of (2) seen from there |

Line (3) is the page's. The new parts are the second half of the bracket and the "− ln n". The count goes into the worth where it is evidence, and is taken out of the draw, where it was only a vote.

**Check: a newborn.** All g are 0. Then u = ln s, and a deed done by n of N strangers has the weight n · (n/N)/n = n/N. She does what people do, as often as they do it. *The page's starting point is kept exactly.*

**Three small results by hand.**

*(a) A failure counts at once.* A felt moment (g = 1) does not touch s. So u′ − u = (r − u)/(n + 1), and nothing else in the deed's weight moves. **Its share falls exactly when it went worse than the deed was worth to her.** The unit is gone.

*(b) A habit stays.* The same formula has n + 1 below. How often she did it is no louder voice; it is *mass*. Each failure pushes in full, and a heavy thing moves little.

*(c) What habit and result each decide.* Suppose she notices a part g of what comes of her deeds here, the same for all. Then a deed is drawn with P ∝ s^(1−g) · e^(g·r̄), where r̄ is how it goes on average. Living adds P to s until both agree: s ∝ s^(1−g) · e^(g·r̄), hence sᵍ ∝ e^(g·r̄), hence **s ∝ e^(r̄): g has dropped out.** Close to that point the distance shrinks with the number N of such moments as N^(−g). *Result decides where she ends up; habit decides only how long it takes.* Living a hundred times longer leaves 100^(−.3) = .25 of the distance if she notices three tenths, and 100^(−.9) = .016 if she notices nine tenths. At g = 0 nothing pulls at all: a groove stays where chance has put it.

## 2. State, trained, lived, inborn; the numbers

**State:** x and the given body. **Lived:** the list of moments, each with its g. **Trained:** likeness, G for face, voice and room. **Inborn:** the needs, how they run, what feeds or hurts at first touch.

| Number | Origin |
|---|---|
| Distance; G for face, voice, room | trained |
| u, v, n, s, ρ, speed of change | follow from the list |
| g | handed over by the part that reads her body: how surely was it read. 0 where nobody's body was recorded. *On her side the same open question as the page's G for the body* |
| τ of about nine needs | inborn, table 04, roughly |
| Δ; the power *one* between need and likeness; length of the starting list; width of y | **chosen: four, as on the page** |
| other τ, rest points, spreads | **open: some fifty, no source** |

**Chosen forms:** squared distance, squared lack, and one of mine: *a place about which nothing is known counts as usual* (all strangers together weigh e⁰ there). The recordings cannot settle this: they show which deed is preferred in a place, never how well people were doing in it.

I have not lowered the number of blanks. What fell away is something that was not counted on the page: that one repetition weighs as much as one unit of need.

## 3. Training

**On** Seamless Interaction, each person once as "she". **Goal:** make likely what both did next, with the moment to be foretold left out of the list. Since g = 0 throughout, line (1) is ln s there, and training shapes only the distance and G.

**The recordings teach** what is common after what, and what counts as the same place and the same deed. The second matters more here than on the page: n, s and the mean all hang on it.

**They cannot teach** how anything went. That comes from her body and from living. Someone might be tempted to read a stranger's satisfaction off the face and set g above 0. I do not: it would be a guess stored as a report.

Nothing in the goal concerns his smiles, his attention or his time.

## 4. What comes out by itself

*All tallies are invented. Moments are equally alike, and in A to C her own results are fully noticed (g = 1). Worth is counted from the usual: a lack at its ordinary size (1) costs 1/8 = .125. At lack 3: he comes round, +.125; he stays away, −9/8 + .125 = −1.0; he refuses and it stings (a slight of 2, 4/8), −1.5. The strangers weigh like ten of her own moments: 2 went on, 8 let be (ln .2 = −1.609, ln .8 = −.223).*

### A. She wants, he does not

She has gone on 20 times; he came round 14 times. She has let be 20 times; he came by himself 10 times.

- Going on: (2·(−1.609) + 14·(.125) + 6·(−1.5))/22 = (−3.219 + 1.75 − 9)/22 = −.476.
- Letting be: (8·(−.223) + 10·(.125) − 10·(1.0))/28 = −.376.

The odds are e^(−.100) = .905: she goes on with .475. Now he refuses, once, and then eight times more.

| Chance that she goes on | before | after 1 refusal | after 9 |
|---|---|---|---|
| **These lines** | .475 | **.464** | **.402** |
| Same values, each deed also voting, as on the page | .416 | .416 | .427 |

*(After one: −11.969/23 = −.520, odds .866. After nine: −23.969/31 = −.773, odds .672. With votes the odds are multiplied by 22/28, 23/28, 31/28.)*

She still does not listen in four of ten. Nobody set that; it is what fourteen good endings are worth against nine bad ones at this lack.

**A young habit and an old one.** Say it had *always* gone well. After 2 times she goes on with .410, and one refusal makes it .373. After 40 times she goes on with .603, and one refusal makes it .595. The same refusal, equally felt, moves the young deed four times as far.

**When refusals are cheap.** At ordinary lack, with nothing stinging, a refusal is worth 0. Someone who never pressed starts at .2 and after nine cheap refusals stands at .483 (−3.219/11 = −.293 against −.223). So the page's fault is not gone, but it has changed its nature: she goes on more because she found that *asking costs nothing*. It has a ceiling: .556, and even odds once she has let be as often herself. On the page it climbs toward 1.

**What I put in:** that felt results are averaged and that the vote is out. **What I did not:** that the threshold falls exactly to zero, that old and young habits differ, that the cheap case gets a ceiling.

### B. The one who gives in after a no

Two people, equally kind. With the first she got what she wanted at the first asking, ten times. With the second he said no first and came round at the second asking, also ten times. Now each says no.

*Just after a no* is a place of its own, because what just happened is part of y.

- With the first she has never stood there. Only strangers speak: she goes on with **.20**.
- With the second she has stood there ten times: (−3.219 + 1.25)/12 = −.164, against −.223: **.515**.

Now neither gives in any more. After nine refusals the second stands at (−1.969 − 13.5)/21 = −.737, that is **.374**. The first gets there from (−3.219 − 13.5)/11 = −1.520 and stays at **.215**. *Not how often he gave in, but giving in after a no, is what makes her press, and it wears off slowly.*

**What I put in:** likeness, and that a place contains what just happened. **What I did not:** the difference between the two people.

A warning from the evidence. That what was rewarded only now and then is given up more slowly is an old finding. The explanation that comes out of my lines, that one has learned to stand after a failure, is the classic one, and the newest rat study speaks against it: there it was uncertainty that counted, not the order of trials (Wilcher and Harris 2026, abstract).

### C. The ice breaks, even when it goes badly

Something people hardly ever do in this place: one in twenty (let the strangers weigh like twenty moments here: 1 and 19; ln .05 = −2.996, ln .95 = −.051). At first she does it with .05.

- She does it and it goes as usual, 0. Worth −2.996/2 = −1.498, odds e^(−1.447): **.19**. After a second time (−.999): **.28**. It levels off at about a half.
- She does it and it goes *badly*, −1.5. Worth (−2.996 − 1.5)/2 = −2.248, odds e^(−2.197): **.10**. *It failed, and she is twice as likely to do it again.*

That is no slip in the sum. Everyone's avoiding it had told her it must be dreadful (−3.0); it was only bad (−1.5). **This is the same rule as in A:** a failure counts against a deed if it went worse than she had thought. It also shows how a habit begins: with doing, *the strangers in her fall silent about this one deed*, quickly at first and then ever more slowly.

**What I put in:** that rarely done means poorly thought of. **What I did not:** that failing can embolden, and the levelling curve. I have opened no study of shyness for this.

### In passing

- **A cup.** What she does without feeling any difference has g near 0. If she took the left cup seven times of ten, she goes on taking it with .7, for no reason, for as long as nothing is felt. One felt mishap (−1): (7·(−.357) − 1)/8 = −.437 against −1.204, that is .683. At once, and gently.
- **A rare evening.** Dividing by n means that a thousand dull hours, all alike, speak in the draw with one voice. One terrible evening unlike them (worth −2), equally near to what goes on now, comes to mind with .135/(1 + .135) = **.12**. By votes it would be .00014. I did not look for this; HD1 may want it.

## 5. What comes out wrong

1. **She is more sensible than people.** In people the deed outlasts its result. In seven data sets (594 people) learning was best described by two things: a fast, small, forgetful memory that knows how it went, and a slow, large one that keeps only what was done, "updating in the same direction for wins and losses". Under load, mistakes already made were hardly avoided any more, and late in learning in two data sets even preferred (Collins 2026). In my lines such a mistake needs a g near 0. *That a result was felt and later fades while the deed stays, she does not have.* The form has the place for it: g would sink with time. But I found no rate for it, and choosing one would be a chosen number.
2. **No slips.** Forced to answer within 300 to 600 milliseconds, people do the old practised thing although they know better (Hardwick 2019, abstract). In my lines she weighs just as well in haste.
3. **An old habit is too deaf.** If he has changed for good, nine refusals barely move what 300 good evenings have built: 9 · 1.6/309 = .05. Nothing here knows that *lately* counts more. Only a changed place helps.
4. **No burst.** People often try harder for a moment when something stops working. Here the first failure only ever weakens.
5. **Time in place of weight** is mended in the draw, not in the worth. A refusal that drags on through sixty moments still lays down sixty rows in the mean.
6. **Two good ways stay two.** With equal results she never settles; only unnoticed deeds get a groove. People have fixed ways even where they notice everything.

## 6. How she is changed by living

*One thing changes her: felt moments take over from the strangers' count, deed by deed and place by place.*

- **Repetition alone does little.** In a registered experiment, choices people were told to make, without reward, became slightly likelier later (b = .144, p = .039) and were not liked better (R16.5). Five attempts to make people deaf to results by overtraining failed; the authors say no procedure reliably does it (de Wit 2018). This speaks for *mass, not vote*.
- **It rises fast, then levels** (R16.1: early repetitions add more than later ones). In C the distance to the ceiling falls as 1/(n + 1). *Shape only; I have not matched the 66 days.*
- **Unlearned is not erased** (R17.5). Good evenings stay in the list, tied to their place. New since then: in rats, waiting seems to impair above all the memory of *non*-reward (Norton and Harris 2022, abstract). That again is the fault under 5.1.
- **More training, more resistance.** Behaviour resists being disrupted the more reward it was built on; the authors speak of momentum (Nevin 2012, abstract; animals). Mass is their picture. In theirs the mass comes from reward, in mine from the number of felt times, whatever they brought.

**Against me, plainly.** In human choice tasks a tendency to repeat, independent of result, explains the data well: in one web experiment better than any lopsided learning from good and bad (Sugawara and Katahira 2021). In nine others some lopsidedness remained beside it (Palminteri 2023, abstract). These people *saw* their results. On my reading the results must have faded or gone unregistered within minutes. That is a reading, not a finding.

## 7. Nearest relatives

- **Habits without values** (Miller, Shenhav and Ludvig 2019). Two controllers, one that counts deeds, one that weighs results, and an arbiter with three parameters of its own that mixes them. My bracket is that arbiter with one sign, and the sign is not a preference but a fact: was the result noticed?
- **Policy compression** (Gershman 2020, abstract). There a deed is drawn by its past frequency times e to its value, because remembering many special cases is costly. That is the page's form, and at 1(c) mine has the same shape. The difference is the power 1 − g on the frequency. With a full power of one, frequency feeds on itself and the better deed ends up taking everything; below one it settles at e^(r̄). And the reason differs: there habit saves effort, here it fills a gap in what is known.
- **Attention.** Line (1) is attention over a life. New is that some values are missing and are filled in from how many keys there are, and that this same number is then taken out of the draw.
- **State-space models** have no count at all: a fixed matrix cannot tell a deed done once from one done a thousand times.
- **Memory networks** such as the page's relatives (Ormoneit and Glynn's averaging, named on the page; not opened by me) average known results. They have no notion of a memory whose result is unknown.

## 8. What I would defend, what I doubt

**To the last:** *how often is what one knows of a deed when one does not know how it went.* It says why the strangers' count belongs in her and her own does not. It puts the threshold for failure at zero without a number. And it says what a habit is, not only how strong.

**Most in doubt:**

1. **Everything hangs on "alike".** If the trained distance finds every moment unlike every other, n is 1 throughout, each row stands alone, the votes are back and so is the angel in the draw. If it is too coarse, a refusal tonight drowns among all refusals ever. The page has this too; I lean on it harder.
2. **g.** I say it comes from whatever reads her body. If that part reports the body as perfectly known at all times, g is 1 always and she has no grooves; if it reports badly, felt failures count for little. This one quantity now decides how much of a creature of habit she is, and it is open.
3. **"Unknown counts as usual."** It gives her a kind of hope: when all she knows has gone badly, what others do looks better than what she does. I like this, but it is put in, not found. A side effect of v: a place where she knows many ways to go on counts as better for that reason alone, by the logarithm of their number. It could pass for feeling at home. It is an artefact until shown otherwise.
4. **The human evidence for a true count** may simply win. Then habit and result are two things, as Collins says, and the honest form is a memory of deeds that lasts beside a memory of results that fades. My lines would survive this only with a fading g.

**Does the row's question come out?** Half. "A failure counts at once and yet a habit stays" comes out, by one idea and without a new number of its own. "As in people" does not: people forget why they do things, and she does not.

## Sources and access

**Opened by me.**
*In large part:* Collins 2026, 10.1038/s41562-025-02340-0 (results and discussion whole; methods begun).
*In part:* de Wit and others 2018, 10.1037/xge0000402 (abstract, start of the general discussion); Sugawara and Katahira 2021, 10.1038/s41598-020-80593-7 (introduction, main results, start of discussion); Miller, Shenhav and Ludvig 2019, 10.1037/rev0000120 (abstract, part of the introduction, the model).
*Abstract only:* Gershman 2020, 10.1016/j.cognition.2020.104394; Hardwick and others 2019, 10.1038/s41562-019-0725-0; Palminteri 2023, 10.1037/bne0000541; Nevin 2012, 10.1016/j.beproc.2012.02.006; Norton and Harris 2022, 10.1037/xan0000319; Wilcher and Harris 2026, 10.1037/xan0000428. For the burst in 5.4 only abstracts on rats and small human samples, among them 10.1016/j.beproc.2026.105431.
**From the project:** the brief, HA-the-page, HA12, HA3, evidence 02 and 04, R16, R17 (numbers with R point there); passages of the critics CCHA1, CCHA2 and CCHA6.
**Not opened:** any description of Seamless Interaction; the full text of Nevin 2012 (server error 500, twice).
**Not checked:** whether the lines stay calm when run; whether (1) has one solution now that v stands inside it; result 1(c) holds for one place, equal g and near the end point only.
**Sites that refused:** none. Only the open service of Europe PMC was asked.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
