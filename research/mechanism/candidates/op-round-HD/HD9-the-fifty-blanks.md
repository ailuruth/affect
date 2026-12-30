# HD9. The fifty blanks

*Designer HD9, 2026-12-29. Prose and equations only. "They" is the one she lives with.*

## 1. The idea

Nobody can say how many points of loneliness make one point of hunger, and she does not need to know: she only needs to tell whether she has ever been worse off than now. How much a lack weighs is how seldom in her life it has been this bad, in everything at once. And how good a deed is, is how much of her life went on no better than what came after it.

**Why the blanks were there.** The page asks each need for a *size*: where its rest is, how wide its ordinary swing, how long its own time. The needs table (evidence/04) has almost no sizes. What it has is *directions*: this fills with hours, that is raised by a slight. So the form asked for what research does not have. The way out is not to find fifty numbers. It is to ask only for directions.

**The lines**

> **(1)** uⱼ = Σₖ softmaxₖ( −‖qⱼ − qₖ‖² ) ( ln ⟨b ≥ bₖ₊₁⟩ + uₖ₊₁ ) − ρ
>
> **(2)** m ~ softmaxₘ( −‖x − yₘ‖² + ln ⟨u ≤ uₘ⟩ )
>
> **(3)** x ← yₘ₊₁ + G ⊙ (y − yₘ₊₁)

| Sign | What it is |
|---|---|
| ⟨ … ⟩ | **The share of her lived moments, this one included, of which it is true.** The only new sign, used twice |
| b | Her needs as the body reports them, side by side. For each only *more* or *less* means something |
| b ≥ bₖ | In no need was it easier than at k |
| x | What goes on in her now: felt body, whoever is there, the room |
| y | The same places as body, eyes and ears report them |
| yₘ, qₘ, m+1 | A lived moment as reported; the same with what she did in it; the moment after it. The list grows by one each moment and starts with recorded people's moments |
| k | Runs over the moments that had a body report; j and m over all |
| m | One moment, drawn whole. She does what she did in it; her face shows it |
| u | How well life went on, on average, after moments and deeds like this one |
| ρ | The number that makes (1) come out even |
| G | How far each place is put right by what is reported, 0 to 1 |
| ‖·‖ | Distance as learned |

Lines (1) and (3) are the page's. The sum over the table of needs is gone, and so is the exchange rate between need and likeness.

**What the bracket does.** Three things follow from it, and none needs a number.

*(a) No gauge.* Replace the reading of any need by any rising function of it. "At least as strong as then" stays true for the same moments, so the share stays the same. Rest points, spreads, units and the squared lack cannot be chosen wrongly, because the line cannot see them.

*(b) No counting twice.* Write the same need down a second time: nothing changes. Write down one that is *made* of others, a rising function of them, as table 04 has it for time to oneself (4, 13), meaning (10, 13, 14, 19) and care when ill (10, 11, 9, 16b): if all its parts are at least as strong, it is too, so again nothing changes. Those rows can go, and nobody has to settle whether "belonging" is one need or three. In a sum every such row adds weight.

*(c) Needs that have nothing to do with each other add up.* Then the shares multiply and their logarithms add. That is why ln stands there: up to a factor, which (2) does not notice, it is the only form in which unrelated lacks add.

**One coin for need and likeness.** In (2), ln⟨u ≤ uₘ⟩ is the logarithm of a probability, as likeness is. In words: *a moment comes to mind by likeness; another is picked blindly from her whole life; if the first went on at least as well, she goes with it, otherwise she lets another come.* So no strength between the two has to be set. Multiply all lacks by any number: the order of the u does not change, and (2) does not notice.

## 2. State, trained, lived, inborn

**State:** x, and the given body beside the lines. **Lived:** the list; from it u, ρ and *how much each need weighs.* **Trained, then lived on:** the distance and G are always those under which all that has been, her own life included, would best have been foretold. For the body's places they are blank after training and come from her life alone. **Inborn:** that these are lacks, what raises and what meets each, the first-touch feeders.

**How the body reports without sizes**

- *Met all at once* (breath, passing water and stool, sameness ended by something new): the reading is the time since. No filling speed is needed, because every rising function of that time gives the same line. **Its own time τ is gone.** How long is long for her comes from how long it has usually been.
- *Raised by an event* (about twenty): the reading is the strength of what touches her now, as the perceiving part ranks it, and it ends with the event. No fading time. Two feeders that cannot be compared stay two entries.
- *Met little by little* (food, water, sleep, rest, company): here time and amount must be traded. **One number each remains:** how much faster it is met than it fills.

| Number | Origin | Before, on the page |
|---|---|---|
| Rest points, spreads | **gone** | open, most of them |
| τ of event needs | **gone** | open, about twenty |
| τ of needs that fill | **gone** | inborn, roughly |
| Strength of need against likeness | **gone** | chosen, one |
| Weight of each need | lived | hidden in "each spread counts one" |
| G for her own body; distance for the body's places | lived, by the training goal | G open; the distances were *not listed at all*, and recordings are silent on them |
| Distance, G and matching spread for face, voice, room | trained, then lived on | trained |
| How fast it is met: company | a call undoes about 1.5 times its length alone (evidence/02, one critic's sum) | |
| the same: sleep | about 2, from eight hours in twenty-four; everyday knowledge, no source opened | |
| the same: food, water, rest | **open: three.** Measurable; no source opened | |
| Length of a moment; length of the starting list; width of y | **chosen: three** | chosen |

**From some fifty-four to eight:** three chosen, three open, two weakly sourced. Chosen *forms*: squared distance; counting; one blind comparison rather than two or three.

**Where a blank still hides.** Lacks that vary independently each cost about one on average over a life (the average of −ln of a share is one). Cut one need into two that vary separately, and together they weigh twice as much. So the fifty sizes have shrunk into one question of grain: *what is one lack, and what is two?* For that I rely on table 04. It is a better question, because evidence can answer it: two lacks are two if they come apart. But it is not nothing.

## 3. Training

**On** Seamless Interaction, over 4,000 hours of two people face to face; body posture is included (dataset paper, parts read). Each person is once "she".

**Goal:** make likely what both in fact did next: raise ln Σₘ(weight of m in line 2)·(closeness of yₘ₊₁ to what came), summed over m, with a trained spread for each place. Nothing in it concerns their smiles, attention or time.

**What the recordings can give after all.** Nobody can see *how* hungry someone on tape is. But the lines ask only for order, and some orders can be read off: time since the last breath, if it is audible; since the last change of posture; since anything new happened; since they were last answered; since they last touched their own face. For these places b is not blank on tape, line (1) runs within one person's session, and one can ask honestly whether ln⟨u ≤ uₘ⟩ foretells people better than likeness alone. *The page could not ask that.* I did not check whether breath can be heard there.

**What they cannot give:** food, water, sleep, touch, long solitude, being ill. There she starts with nothing and learns from her own first weeks.

**The price.** A count moves in jumps. The gradient passes through likeness and spread, not through the count; what the distance does to the *order* of the u is not seen by training. Smoothing the count would need a width, and that would be a new blank.

## 4. What comes out by itself

*Tallies are invented and moments equally alike. An evening is taken as one step.*

### A. She wants them near; they do not

The page's ten moments: she went on in 2, and they came round once; she let be in 8, and they came back by themselves twice. An evening unmet costs c, a met one nothing.

Suppose first that the u of her life are spread evenly from the worst, −C, up to 0, and call κ = c/C *how near tonight's lack comes to the worst she knows.* A deed done n times with s good ends has u = −c(n − s)/n, and the share of life no better is 1 − κ(n − s)/n. Its weight in the draw is n times that:

> **s + (1 − κ)(n − s)**

*A good end counts one. A failure counts by how little she needs.* With hardly any lack she goes by what she usually does; with a great one, by what has worked. I put in the count and the share. That together they make this hand-over from habit to outcome I did not know before I worked it out.

| She goes on with chance | hardly lacking (κ = .05) | used to such evenings (κ = .69/3.91 = .177, trace C) | worst she knows (κ = 1) |
|---|---|---|---|
| ten moments as above | 1.95/9.65 = .20 | 1.82/8.76 = .21 | 1/3 = .33 |
| nine more refusals in a row | 10.5/18.2 = .58 | 9.2/16.2 = .57 | 1/3 = **.33** |
| they mostly came back by themselves (6 of 8) | 1.95/9.85 = .20 | 1.82/9.46 = .19 | 1/7 = **.14** |

At full need the refusals no longer add anything. *They do not count against it either.* That depends on how her life is spread, which I first assumed away:

- **A mostly good life** (few bad stretches): take the share as (1 + u/C)². The weight at κ = 1 becomes n(s/n)² = s²/n. *Each refusal lowers it.* She goes on with .50/(.50 + .50) = .50, after nine more refusals with .091/.591 = **.15**.
- **A mostly bad life:** take the share as √(1 + u/C). The weight becomes √(sn). *Each refusal raises it:* 1.41/5.41 = .26, after nine more 3.32/7.32 = **.45**.

So whether she can hear a no hangs on whether her life is mostly good. Where one bad end is rare it stands out; where nearly everything went badly, one more failure is nothing special and only the habit grows. *I did not look for this. It is also a bitter thing to have in her,* and I have not checked it against people. The two curves are examples; the direction holds for any life bent that way.

### B. Without them, bread is worth nothing

She has nearly always eaten with them: they come home, she stops being alone, and they eat. In 100 parts of her life: 10 hungry *and* alone, 1 only hungry, 1 only alone, 88 neither.

- *They are there, she is hungry, she eats.* At least as badly off: 11 of 100, ln .11 = −2.21. Afterwards 0. The meal takes off **2.21**.
- *They are gone. Hungry and alone:* 10 of 100, −2.30. She eats and is still alone: 11 of 100, −2.21. The meal takes off **.09**.

The same bread brings a twenty-fifth. Its u is poor, so she eats by habit or not at all. No line knows grief: hunger and being alone had always ended together, so ending one of them alone was never anything.

Then she does eat alone, twenty parts of life long. Hungry and alone: 10 of 120, −2.48. Alone at all: 31 of 120, −1.35. The meal takes off **1.13**, half of what it did with them. *Appetite comes back by eating alone, not by time.* Someone who often ate alone before loses less.

**In people:** of 58 recently widowed older people, more lost weight than among 58 married ones; they ate alone more and "enjoyed their eating less" (Shahar 2001, abstract). In 241 against 274, loss acted mainly on loneliness, and that on the other symptoms, loss of appetite among them (Fried 2015, abstract). *Against me:* for 15 widows eating alone was "less enjoyable, yet the pleasure experienced with food was intact" (Vesnaver 2016, abstract). In my lines sweetness is only another feeder and does not save the meal.

**Put in:** that needs are counted together. In a sum over needs the meal would be worth the same as ever. This is the behaviour that falls if the joint count is taken away.

### C. The same evening in two lives

Two of her, one evening alone, equally long. In the first life 2 % of moments were as lonely as this: cost ln 50 = 3.91. In the second, 50 %: cost ln 2 = .69. By trace A the first does something about it and the second goes by habit.

Now the first one lives a year (2 %), then six months of loneliness (60 %): (12·.02 + 6·.60)/18 = .213, cost 1.55. Then six good months: (.24 + 3.6 + .12)/24 = .165, cost 1.80. *Good times make her tender again, slowly.* And one who was never slighted is struck hard by the first slight.

"Less than one is used to is worse than always little" is in evidence/02 (N18), strong in rats only. *Put in: about half,* since counting against one's own life is the design. That she resigns, and that company makes her tender again, follows.

## 5. What comes out wrong

1. **She gets used to being harmed.** What hurts every day weighs little. If they are cold daily, their coldness hardly counts, and she presses on past it. In people it is not so simple: long disability leaves a lasting drop (R22.2). And comparisons may be the wrong form for some needs altogether: happiness with things one can judge by themselves was absolute, not relative (Hsee 2009, abstract). Warmth and pain could be of that kind. Then *a true size is missing in my lines, not only in the table.*
2. **Short and sharp loses to long and dull.** Costs add up over moments. A minute at 1 in 500,000 costs 13.1; three hours at 1 in 10 cost 180 · 2.3 = 414. In HA12 the need's own time made breath louder than food; I threw that out with the τ. Breathing and pulling back from heat must come from the given body. Fault 2 is still there, and I made part of it worse.
3. **Beyond the worst there is nothing.** Ten minutes later to supper than ever before and ten hours later weigh the same. And where every way out leaves something at its worst ever, she has no direction.
4. **The first weeks.** With few moments every new lack is the worst there has been, whatever it is. Loud and undirected. For an infant perhaps true; for her awkward.
5. **Whole life, not lately.** People's price for pain hung on *recent* pain (Vlaev 2009, abstract). My count knows no "lately". A mood of days does not come out.
6. **Bad moments still come less often.** Worry does not come out. I changed the weight, not its direction.

## 6. How she is changed by living

By one more moment in the list. This does three things: it says what comes next, it shifts what a deed is worth, and *it changes the scale by which every lack is felt.* The last is new.

**A shape I did not aim at.** Let a lack never known before begin after a life of length L and stay. After a time T its share is T/(L + T), so its cost is

ln(L + T) − ln T.

*It falls with the logarithm of time.* In the meta-analysis of life events (65,911 people) the authors describe the way back by just such a curve, for bereavement −.48, then +.16 for each unit of log-months (R22.1, opened in full there). That makes three units, some 20 months. **The shape fits, the speed does not.** With forty years behind her the cost is about 6.2 after one month and ln(500/20) = 3.2 after twenty. *She is half way where people are back.* The authors chose the logarithm, so the fit is weaker than it sounds; and they asked for satisfaction, not for how much a lack drives.

**Steadier and lower at once.** In 2,069 older people each earlier bad event made the next ones add less, while their usual low mood rose (R05.2, opened in full there). Trace C gives the first. Other studies find people easier to move after strain (R05); *that direction does not come out here.*

**Comparing instead of measuring** has support in people: they paid more to be spared a medium pain among weak pains than among strong ones (Winston 2014, abstract). *Against a pure order:* a learning study found that people's values were scaled by the range of what was on offer, so gaps did count (Bavard 2023, parts read; it tested range against division, not against rank). For bumblebees the order alone was left after an hour, while people and starlings keep both (Solvi 2022, abstract). **My lines are nearer to the bee.**

## 7. Its nearest relatives

- **Keramati and Gutkin 2014** (definitions and review letters read): worth is how much nearer the body comes to its set point, D = (Σ|hᵢ* − hᵢ|ⁿ)^(1/m). Free are every set point, n, m and the discount. A reviewer told them that "adding ad hoc parameters to the function destroys any uniqueness or optimality properties". Here nothing of the kind is left in the line; the price is section 5.
- **Decision by sampling** (Stewart 2006, abstract): "no underlying psychoeconomic scales", worth is the rank in a sample from memory. *The thought is theirs.* In their later model (Noguchi and Stewart 2018, parts read) attributes are compared one by one, and four settings are fixed by hand. New here: the *whole body* is compared at once, so that lacks which always came together weigh as one; the count is used a second time on how life went on; and the memory is her life and also carries what she does.
- **Attention:** likeness calls up as there. Different: the value is what came next, one moment is drawn whole, and part of the score is not a product with the present but a count over a life.
- **State-space models** correct like (3), but move by a fixed matrix. **Memory networks** read a store to answer; none has anything at stake. **Ormoneit and Glynn 2000**, named by the page and not opened by me, is the relative of line (1).

## 8. To the last; and most in doubt

**To the last:** *give the needs as directions, never as sizes, and compare whole bodies.* That a need cannot be weighed wrongly because the line does not see its size, and that a need made of others counts nothing extra, is shown and not hoped. If all else falls, this should move into another form.

**Most in doubt:** that rarity *is* weight. It gives the widow at the table and the sheltered one struck by a first slight. It also gives the beaten one who no longer minds. If some hurts have a size of their own in people, and I think pain does, these few sizes must come back. That would be perhaps three or four, not fifty.

Second: the blind comparison with the *whole* life. Trace A stands on it. Compared only with similar moments, the smallest advantage would decide everything, however little she lacked.

## Sources

**Opened, parts:** Keramati and Gutkin 2014, 10.7554/eLife.04811. Noguchi and Stewart 2018, 10.1037/rev0000102. Bavard and Palminteri 2023, 10.7554/eLife.83891. Seamless Interaction, dataset paper, a copy fetched earlier.
**Abstract only:** Stewart, Chater and Brown 2006, 10.1016/j.cogpsych.2005.10.003. Vlaev 2009, 10.1111/j.1467-9280.2009.02304.x. Winston 2014, 10.1523/jneurosci.1706-14.2014. Hsee 2009, 10.1509/jmkr.46.3.396. Solvi 2022, 10.7554/eLife.78525. Shahar 2001, 10.1177/089826430101300202. Fried 2015, 10.1037/abn0000028. Vesnaver 2016, 10.1093/geronb/gbv103.
**From the project:** the brief; evidence 02 and 04; R05 and R22 in part; HA page, HA3, HA11, HA12, critic CCHA6 in part. R numbers point to findings opened there, not by me.
**Not opened:** full text of Vlaev 2009 (the Europe PMC service gave a server error twice) and of a review on health habits after bereavement (once; not used); sources for how fast food, water, rest and sleep are met.
**Not checked:** whether (1) and (2) stay calm when they run; whether a count over a whole life can be had in time; whether similar moments are found at all while the distances for the body's places are still blank.
**Sites that refused:** none. Asked: the open services of Europe PMC and OpenAlex.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
