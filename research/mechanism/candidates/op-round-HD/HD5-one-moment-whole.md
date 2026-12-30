# HD5. One moment, whole

*Designer HD5, 2026-12-29. "They" is the human she lives with.*

## 1. The idea

At every moment she is *somewhere in her own life*: in one lived evening, whole, with her deed and their answer in it, and she reads on in it line by line. She leaves it only when something has shifted, in the room, in their face or in her body, and then only as far as it has shifted, over to the nearest evening that fits. She is torn when the evening she is in was itself close to the edge between two ways of going on, so that every glance tips her over and back.

**What I found in the page.** The page draws anew at every moment. Its trace "they do not want" gives .25 for going on. That is the chance *per draw*. If they sit there, still turned away, and she draws ten times, she has gone on at least once with 1 − .75¹⁰ = .94. Cut time twice as fine and it happens twice as fast. The page has a hold against this: what the outside does not reach stays as it was. But that hold is a rate too. If two evenings lie 4 apart in such places, she changes over with 1/(1 + e⁴) = .018 a moment. At five moments a second that is every eleven seconds; at ten, every five and a half. *So how often she changes her mind hangs on Δ, a chosen number.* The fault is not in the odds. It is in throwing the die again although nothing has happened.

**The lines**

> **(1)** uₖ = Σⱼ softmaxⱼ( −‖yₖ − yⱼ‖² ) ( uⱼ₊₁ − Δ Σᵢ b²ⱼ₊₁,ᵢ / 4τᵢ ) − ρ
>
> **(2)** w(k) = softmaxₖ( −‖y − yₖ‖² + uₖ )
>
> **(3)** m′ ~ Π(m, ·) / w₋(m),  Π = argmin Σⱼₖ Π(j, k) ‖yⱼ₊₁ − yₖ‖²,  rows summing to w₋, columns to w

*How well life went on from there. What fits now. Where she goes from where she was.*

| Sign | What it is |
|---|---|
| y | What is reported now: her real body, what her own face and voice are doing, whoever is there, the room |
| yⱼ, yⱼ₊₁ | A lived moment as it was reported, and the one that followed. The list grows by one each moment and starts with recorded people's moments |
| m, m′ | The lived moment she is in, and the one she is in next. **She feels, expects and does what is in it; her face shows it** |
| w, w₋ | How well each lived moment fits now, and how well it fitted a moment ago |
| Π | The cheapest way of carrying the old odds over into the new |
| u, ρ | How well life went on, on average, from moments like this; the number that makes (1) come out even |
| bⱼᵢ | How far need i was from rest in the reported body, in ordinary spreads |
| τᵢ, Δ | Need i's own time; the length of a moment |
| ‖·‖ | Distance as training has learned it |

Line (1) is the page's, with her deed read from her reported face and voice. The body stands outside the lines, as there. The page's x and G are gone. The outside no longer mixes numbers into her; it moves her to another lived moment. How far she lets herself be corrected is now the weight each place has in the distance.

**Three things follow from line (3), by hand.**

*a. An evening runs on by itself.* Suppose each memory fits as well one moment on as it did before: w(j+1) = w₋(j) for all j. Then the plan "each goes on to its own next moment" has the right rows and columns and costs Σ w₋(j) ‖yⱼ₊₁ − yⱼ₊₁‖² = 0. Nothing is cheaper. She goes on in the same evening *with certainty* (where two next moments are exactly alike the plan may swap them, and nobody could tell).

*b. The odds stay what they were.* If she was in j with chance w₋(j), she is now in k with Σⱼ w₋(j) Π(j,k)/w₋(j) = Σⱼ Π(j,k) = w(k). So the page's shares still hold at each moment, for whatever is really there, and however fine time is cut. Only the needless changing is gone.

*c. The die nearly vanishes.* Such a plan between M points needs at most 2M − 1 entries that are not zero (Reich 2013, opened). So on average a memory is split between fewer than two places. Most go over whole. *What looked like chance is which of her evenings she happened to be in.*

**Who goes over?** Let the next moment offer two ways on, A and B. For a memory standing at z the difference in cost is

‖z − A‖² − ‖z − B‖² = −2⟨z, A − B⟩ + ‖A‖² − ‖B‖².

So the memories are ranked along the line from B to A, and the share w(A) lying furthest towards A goes there. The edge between them moves when the odds move. How firmly she is in something is how far her evening lies from that edge.

## 2. State, trained, lived, inborn

- **State:** the real body, and m: one place in her life. That is little to store and much to hold, for a place is a whole scene with two people in it.
- **Trained:** the distance.
- **Lived:** all moments in their order; u and ρ follow. w₋ is worked out, not stored.
- **Inborn:** how the needs run, and what feeds them at first touch (evidence/04).

| Number | Origin |
|---|---|
| Distance in face, voice, room | trained |
| u, ρ, speed of change, how long she stays in something | lived; follow from the lines |
| τ of about nine needs | inborn, roughly |
| Power *one* between likeness and need; length of the starting list; width of y | **chosen: three** |
| Δ | chosen, but once short **nothing hangs on it**: in (1) costs add up over time; in (2) all counts double alike; by (a) and (b) line (3) makes no extra changes |
| τ of about twenty needs, most rest points and spreads; how much each need counts in the distance | **open, no source: some fifty** |

Gone is one set of blanks: the page needed both a weight and a G for each part of her body. *That does not touch the rest of the fifty.* Chosen *forms:* squared distance, squared lack, cheapest plan.

## 3. How it is trained

**On** Seamless Interaction, each person once as "she".

**Goal.** From every moment t of a talk, w is worked out by (2), and every memory reads on in its own talk. What both people really did at each later moment t + s should have been likely: raise ln Σₖ w(k) · N(yₜ₊ₛ ; yₖ₊ₛ), averaged over all s to the end of the talk. N is the bell curve belonging to the same distance, made to sum to one, so that the distance cannot win by shrinking to nothing. The sum runs over all memories, so nothing has to be drawn, and the gradient goes through. The talk's own later moments are left out. Needs are not recorded, so u is blank.

**The recordings can teach** what counts as alike, whom to trust more, how strangers go on with each other. **They cannot teach** hunger, touch, days, being alone, and how much a lack weighs in likeness.

**Line (3) has nothing of its own to train.** It is a claim that recordings could contradict: *people change course when something has shifted, not at a steady rate.*

The goal does not mention their smiles, attention or time.

## 4. What comes out by itself

*All tallies are invented to show the course.*

### A. She wants them near, and they do not want to

*Lived first:* ten evenings on which she turned to them, more or less eagerly. Call her lack on them 1 to 10. And ten moments in which they turned away, as in the page: twice she went on, eight times she let be. Suppose she was, on average, more in want on those two.

1. She turns to them. She is in one of the ten evenings and in it they come. Her face already shows it.
2. They turn away. By (2) and the page's sum, "went on" now has .25, "let be" .75.
3. By (3) the memories go over in order of lack: evenings 10 and 9 wholly to "went on", 8 by half, 1 to 7 to "let be". *If she had turned to them out of great want, she goes on although she sees the no. Out of half a wish, she lets be.* A die is left for one evening in ten.
4. Her face moves from the evening in which they came to one in which they did not. How far that is, is how disappointed she looks. Nobody wrote down a size.
5. They stay turned away. Nothing shifts. **She is not asked again.** Drawn anew ten times, she would have pressed with .94.
6. Her lack rises from 3 to 4 and stays unmet. The page's cost b²/8 goes from 1.125 to 2. The worths differ by a quarter of it, so the odds go from .25 · e^.281 to .25 · e^.5, the share from .249 to .292. Of the evenings in "let be", .043/.751 go back to pressing: one in seventeen. It is evening 8, the one at the edge.

*Put in:* that need tilts the odds (the page's), and least change. *Not put in:* that a no is asked once; that the want with which she set out decides; that growing lack brings back the undecided first. *Bitter:* if she was more in want on the eight evenings when she let be, step 3 turns round. Then wanting makes her quiet.

### B. She has something to say and does not say it

*Lived first:* equally many evenings on which she spoke in such a moment and on which she kept quiet, with equal worth.

A speaking and a closed face lie 3 apart (squared). Her real face follows the moment she is in only as fast as muscles do.

1. She is in an evening on which she spoke. Her lips begin to part. Halfway her real face is ¾ from both, so it speaks for neither: .5 to .5.
2. They glance up kindly, and the odds shift by .4: e^.4/(1 + e^.4) = .599. Of the quiet evenings .099/.5, a fifth, go over: those nearest to speaking. The glance goes, and about the same ones go back.
3. If she is in one of these, she starts, breaks off, starts again. *If she is in a clear one, the same glances do nothing to her.* Same odds, same room: once torn, once calm. The difference is which evening this one is like.
4. Once her face has got all the way to speaking, it speaks for itself: e³/(1 + e³) = .953. The same shift against her leaves e^2.6/(1 + e^2.6) = .931. Now .022/.953 turn back, one in 44, where halfway it was one in five.

**So hesitating ends when her own body has arrived somewhere.** While something wavers faster than her face can follow, the face stays in between, and there everything tips her. It feeds itself.

*On the face:* two beginnings in turn, each broken off, and between them a mixture that no evening held. The mixture is made by muscles, not by the inside. An evening that runs on shows instead a whole lived move, with its own rise, height and fall.

*Put in:* that her own face is part of y (the page's). *Not put in:* the edge, the ending, the difference between torn and calm.

*In the research.* In the orbitofrontal cortex of choosing animals, states "alternated" between the two options, and how they did foretold "whether a subject would decide quickly or vacillate" (Rich and Wallis 2016, abstract). A model in which the movement begun feeds back into the choice came nearest to people's mouse paths, with a chosen strength for this "commitment effect" (Lepora and Pezzulo 2015, in part). Here that strength is the trained distance.

**Against it.** In running rats two possible futures alternated constantly, eight times a second (Kay 2020, abstract), whether or not anything shifted. Line (3) says: nothing shifts, nothing alternates. And people watching a bittersweet film reported happy and sad *at once*, beyond mere vacillating (Larsen and McGraw 2011, abstract). In her that needs one evening that was both.

### C. The mood that comes along through the door

*Lived first:* evenings of waiting alone, half of them low, half light. And a hundred moments of their coming in cheerfully: 30 in which she was low all the same, 70 light.

1. She sits alone, in a low evening. They come in, cheerful. The whole room is another; w has moved to the hundred moments.
2. In all of these they come in and are cheerful. So this does not decide where she goes. *What is left to decide is how she was.* The lowest go to low: .30/.50 = **.6** stay low, .4 brighten. From a light evening nobody becomes low. Drawn anew, both would be low with .3.
3. They cook together. There she was low in 20 of 100. Of the .3, .2/.3 stay low; of those who began low, .6 · .667 = .4.

**This is mood: what the outside leaves undecided goes with her into the next scene.** Three kinds of ending come out. The scenes thin it. The low evening she reads in brightens in its course, as it did then. Or she gets into a scene in which she never was low, and it is gone at once. No line holds a speed. It lasts as long as such moods have lasted in her life.

In people, how long feelings linger does depend on the situation: announcing a social stress lowered it (Koval and Kuppens 2012, abstract, R06.11). That supports the dependence, not this form.

*Put in:* that she goes to the nearest. I had written this for the flicker and did not expect a mood. *Honestly also put in:* the 30 low moments. Without them there is none.

*In passing:* an evening that comes to her at the window stays whole. Its share is small, because the chair is empty, but once in it she reads on, smile and all, until her body or a sound shifts the odds. Kept is only what was reported: she alone, smiling.

## 5. What comes out wrong

1. **What was just now pulls hardest of all.** The last minute lies in the list too, and nothing is more like now. If 1,000 old moments lie 2 away, they weigh 1000 · e⁻² = 135. At five moments a second the last 27 seconds weigh as much. The longer nothing happens, the more she goes on doing nothing. This is the fault "time in place of weight". The page has it as well. Leaving the last minutes out would be a rule and a number.
2. **She sees only what she has seen.** A look they have never had is taken for the nearest she knows, until it has itself become a memory, a moment later. The page could mix; here everything in her was once whole.
3. **The evenings compete.** In C she brightens because even lower evenings took the 30 places. Where she goes depends on where the evenings go that she is *not* in. I know nothing in people that looks like this.
4. **A restless eye makes her restless.** If the camera's report trembles, the odds tremble, and near the edge she trembles with them. What lies far from it does not.
5. **Moods of days do not come out.** The recorded ones last minutes, and her own can only last as hers have lasted. A heavy week must come from the body: sleep, illness.
6. **Memories in people do not read on like this.** When one memory brings up another uncalled, the second usually shares its people or theme, in more than 80 %, and is seldom from the same event. With events up to a year old it is about even (53 to 47), over nine years 85 to 15 (Mace 2014, opened). Jumping to the nearest fits that. But in my lines the thread of an evening never wears out, and theirs does.
7. **The page's holes stay.** Bad moments still come less often, for (2) carries the same u, so there is no worry. A row of cheap refusals still raises the *share* of pressing. Line (3) only stops that share from being asked again and again.

## 6. How she is changed by living

By one thing: more moments. Nothing is overwritten, and there is no rate.

- **Fast at first, then level.** Among n like moments one more shifts the odds by about 1/n. Repeating a daily act shows this shape: early repetitions add more than late ones, nearly flat after a median of 66 days, with a huge spread, and the curve fitted well in 39 of 82 people (Lally 2010, R16.1, read in full there). The size is not tested, and it is about acts, not feelings.
- **The old stays, bound to its place.** After an office move the old way of travelling was still partly there after four weeks (R16.8). Here an old evening comes back when room and tone are near it.
- **More paths, smaller steps.** Living with someone lays evenings between her evenings, so she goes over more gently; with a stranger the nearest is far, and she moves in jolts. I know no finding for or against.

**Against me:** learning spread over days lasts longer than the same amount at once (R17.7). Here a moment is a moment.

## 7. Nearest relatives

- **Attention.** (2) is attention over a life. (3) is close to it too: soften the cheapest plan a little and it becomes exp(fᵢ + gₖ − cost), attention made to come out even in rows *and* columns. Different: how much a memory may receive is fixed, one moment is lived whole, and where she was decides where she goes.
- **State-space models.** There a state moves by a trained step and is corrected by a gain. Here the step is what came next, and the correction is a move to another memory.
- **Memory networks** read a blend out of a store. Here nothing is blended.
- **The nearest published form: the ensemble transform filter** (Reich 2013, method read) and its differentiable version (Corenflos 2021, in part). Line (3) without its arrow is Reich's step: carry equal guesses over to new weights by the cheapest plan in squared distance. *I did not invent it.* There a swarm of guesses estimates one hidden state and is averaged. Here there is one, and she lives it; the points are her life, each with a successor; need sits in the weights.
- **The nearest published model of mood and memory: CMR3** (Cohen and Kahana 2022, in part). Recalled moments bring back the feeling they were lived in, and so a low mood lasts. That is close. But there the context is a blend that drifts at fitted speeds, five of them, and 17 numbers are fitted. No other person answers in it.

**Against "a few gauges".** Put an average evening and a warmth level in place of the memories: then there is no nearest, and torn, calm and the mood at the door are gone.

## 8. To the last; and most in doubt

**I defend** that *chance may be asked only when something has shifted, and only as far as it has shifted.* A design that draws anew at each moment turns every small chance into a certainty and hangs her will on the length of a moment. Whoever keeps the page's draw has to answer this.

**I doubt most:**

1. **The competing evenings** (5.3). The sums need it. Whether a person needs it I do not know. If it falls, the odds of the page no longer hold.
2. **One distance for three jobs:** what is alike for judging, for fitting, for staying near. It is trained only on the second. In C the mood hangs on how much *how she was* counts in it, and the recordings hardly teach that.
3. **That nothing alternates when nothing shifts.** The rats speak against it.
4. **The cost.** The cheapest plan over a whole life at every moment is a definition, not a way of working it out.

**Answer to my row.** *What keeps an evening running on:* that nothing has shifted. *What makes her torn:* an evening near the edge, and something that wavers. *What makes her hesitate:* that her face is not yet anywhere. *What a draw shows on a face:* one whole lived move; mixtures come from muscles. The thought "what came next" does not fail here. Its throwing of a die at every moment does.

## Sources and access

**Read in part:** Reich 2013, arXiv 1210.0375 (introduction, method, first examples). Corenflos and others 2021, arXiv 2102.07850 (abstract, parts of sections 1 to 4). Lepora and Pezzulo 2015, 10.1371/journal.pcbi.1004110 (models and trajectories). Cohen and Kahana 2022, 10.1037/rev0000334 (parts on context, mood and fitting; copy fetched earlier).
**Read nearly whole:** Mace 2014, 10.3389/fpsyt.2014.00183, an opinion article that reviews mostly its author's own studies.
**Abstract only:** Rich and Wallis 2016, 10.1038/nn.4320; Kay and others 2020, 10.1016/j.cell.2020.01.014; Larsen and McGraw 2011, 10.1037/a0021846.
**From evidence/:** 02, 04, findings of R06, R16, R17.
**Not opened:** full texts of Rich and Wallis (Europe PMC's service gave error 500 twice), of Healey and others 2019 on neighbouring memories, 10.3758/s13423-018-1537-3 (error 500, once), and of Griffin and Sayette 2008 on ambivalent faces, 10.1037/0893-164x.22.4.551 (error 500, once); any description of Seamless Interaction. **Not checked:** whether the edge is as clean with many ways on as with two; whether the whole stays calm when it runs. No site refused a request.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
