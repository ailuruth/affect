# HC3. A place that knows where it leads

*Designer HC3, round HC, 2026-12-29. Prose and equations only.*

## 1. The idea

Every place in her keeps two things: where it is, and where she went from there. Going on wears the way in, and going back the same way wears it out again, so only a round leaves her led anywhere. *Expecting* someone is being led on from where she stands; *missing* them is being drawn back to where they were.

**So the answer to the row is yes,** and more easily than the page thought. "Where she went from there" is a sum of steps, and a step back is a step with the other sign. The direction of a lead is just what a retraced way cancels.

### The lines

> **(1) p = softmaxₖ( −½|x − wₖ|² − ½|n + vₖ|² )**
>
> **(2) dx = [ b(u) + K(u − x) + T( Σₖ pₖ(wₖ + vₖ) − x ) ] dt**
>
> **(3) d(γₖvₖ, γₖwₖ) = ( pₖ dx, x dγₖ ),  γₖ = (1 − |vₖ|²)^(−½)**

| Sign | What it is |
|---|---|
| x | all that goes on in her: seen, heard, face, hands, the body's stir, needs, directions without a name |
| n | the part of x that is her needs; 0 is nothing lacking. In n + vₖ only the needs' part of vₖ counts |
| wₖ | where place k is |
| vₖ | where it leads: a direction with a length below 1 |
| p | how much each place has of her now |
| u, K | what the senses report, her own body included, and how firmly; closed eyes report nothing |
| b | the body: how needs fill, are raised and are eased by what the senses report |
| T | how fast each part follows the ground; needs do not follow it |
| γₖ | how sure place k is; 1 when it leads nowhere |

*Line 1 in words.* She is taken up by the place she is near, and by the place that leads to where the least is lacking. n + vₖ is the lack she would have where place k leads. *Line 2:* the senses hold her, the ground carries her on. *Line 3:* a place gathers the way she goes on from it, and settles at the middle of where she stood while it was growing sure.

### By algebra

Write q = γv, the *worn way.* Then line 3 says dq = p dx, and since γ² = 1 + |q|², dγ = v·dq = p v·dx.

- **A way gone back exactly leaves nothing,** in the lead or in the position. p depends only on x, w and v. So all of line 3 has the form dW = F(x, W)·dx; reversed, every step is taken back in turn. It holds for any number of places.
- **What a round leaves** in q is ∮pₖ dx. By Stokes this is the area of the round, weighted by how pₖ changes across it. A round over which no place gains or loses her leaves nothing: ∮dx = 0.
- **A place grows hard with use.** dv = p(dx − v(v·dx))/γ. A new place takes most of a lead at one stroke; a worn one hardly moves. Nobody set a rate.
- **She cannot fly off.** Whenever x is farther out than anything the senses report and than the farthest place and one step more, both forces in (2) point inwards (needs aside). The page's fraction, a chosen form against flying places, is gone. I have *not* shown that the places themselves stay bounded through endless undoing.

### What became of the height

The page feared that a ground which can lead in a circle is no slope, so E is no longer a height. That is so. But the retraced way never needed a height. It needs a law that writes by *steps.* I let the height go. What it did (easing draws, hurt repels) is now done by ½|n + v|², with one gain: it has content. A place that ends hunger calls her when she is hungry and not when she is lonely.

*A road tried first and left:* keep the page's lines and let part of x trail behind the rest, so that a place holds "now here, just come from there". That gives leads and keeps E. But the page's law pushes places away while hurt rises, so she could never learn that something leads *into* hurt.

## 2. State, trained, lived, inborn; the numbers

- **State:** x, needs included.
- **Lived:** v and w.
- **Trained:** the first v and w, how the senses become directions of x, K, T.
- **Inborn:** b, from the needs table (evidence/04), with first touch.

| Number | Origin |
|---|---|
| first w, v; coding; K; T up to an hour | trained |
| w, v afterwards | lived |
| how many places; how many directions | **chosen: 2** |
| a full lack against a change of scene | **chosen: 1** |
| how long a way fills a lead (the 1 inside γ) | **chosen: 1** (trainable for an hour, not for years) |
| the ½ before the second square in (1): being led to relief against being near | **chosen: 1** |
| speeds and first-touch sizes of most needs | **no source: some fifty blanks,** as on the page |

**Five chosen,** one more than the page, for the wanting that E used to give. The square root in γ is also a chosen *form.*

## 3. Training

**On** Seamless Interaction: one of the two people's seat, whole meetings, line (3) running. **Goal:** foretell that person's own next face, voice and turns, a moment ahead. The error goes back through all three lines. Nothing in the goal concerns anyone's smiles or time.

**What the recordings teach.** Leads are the very thing recordings are full of: what follows what between two faces. This part is taught better than the page's ground was.

**What they cannot.** Any lead whose end lies outside the hour: evening to night, parting to return. Any bodily need. Which way *his* evenings go. These are lived, by the same line. What people lacked in the recordings is guessed through b, and wrong guesses go into the first v unseen.

**A check on the thought.** Compare moments in which someone went out of a posture or tone and came back by the same steps with moments in which they came back by other steps. If the lines are right, only the second should help to foretell the rest of the meeting.

## 4. What comes out

### 4a. She wants him to stay near, and he turns his face away

n is her lack of company, f his turned face (0 or 1), a her reaching. Two places, both at a = 0 and equally near in n. *R*, at f = 0: once she reached and was eased, so q = (a +1, n −1), γ = √3, v = (.58, −.58). *S*, at f = 1: from the recordings, one draws back at a turned face, q = (a −1), v = −.71. Then

ln(p_R/p_S) = ½ − f + .58 n − .17, and her reaching rests at a = .58 p_R − .71 p_S.

| lack | his face | p_R | a |
|---|---|---|---|
| 1 | open | .71 | +.21 |
| 1 | turned | .48 | −.09: she holds back |
| 2 | turned | .62 | +.09: she goes on |
| 0 | turned | .34 | −.27 |

The turn lies at a lack of 1.5. After ten such eased evenings q_R = (10, −10), v = (.71, −.71), and it lies at 1.07.

*Now ten refusals.*

- *She reaches, he stays turned, she draws back, as lonely as before.* That way is retraced. **Nothing is written:** not a habit of pressing, and no lesson either.
- *Each refusal also hurts* (being slighted, row 12 of the needs table), and the hurt fades only later, in her room. Now it is a round. Each time about half of the hurt's rise falls to each place: ten times .5 gives +5 in hurt for both. R becomes (.19, −.19, hurt .95), S (−.19, hurt .96). At lack 1 her reaching is .42 × .19 − .58 × .19 = −.03; at lack 2, −.01. *She neither reaches nor draws back; she goes still.* Any third place that leads to no hurt gains a factor e^.46 = 1.6 over both. Her room, which leads *out of* hurt, gains more.

*What I put in:* that lack chooses by where a place leads; that a slight hurts. *What I did not put in:* that the refusal which costs nothing teaches nothing, and that the end of many is stillness and turning elsewhere, not a firmer no to herself. *What she had to live first:* one eased evening; then ten that hurt and were got over somewhere else.

### 4b. At seven she expects him, at nine she misses him

Two directions held by the senses: t, how late it is (light, sounds, her own tiredness), and y, him being there. He is not: the senses report y = 0. Three places: *early, alone* (t 0, y 0), from where evenings went to him, q = (t 1, y 2, lack −1), v = (.38, .76, −.38); *late, with him* (t 2, y 2, no lack); *late, alone* (t 2, y 0), leading only to bed. Her lack is 1 throughout, and K = T, so she comes to rest at half of where the ground takes her in y.

| | share early-alone | late-with | late-alone | pull to him from **leads** | from **places** | he is there in her by |
|---|---|---|---|---|---|---|
| seven | .90 | .015 | .09 | .68 | .03 | .35 |
| nine | .14 | .08 | .78 | .11 | .17 | .14 |

At seven she is led to him: he is *about to* be there. At nine that lead has fallen to a sixth, because the hour itself moved her to another place, while the pull back to a late evening on which he *was* there has grown more than fivefold. Her lack has not moved at all.

**Expecting is v, missing is w.** One line carries both, and the clock between them is the light and her own tiredness, not a time I gave. The strain K(u − x) is the wish in both cases. I put in that places have two halves. I did not put in that they change over within the evening, nor this: expecting ends by itself with the hour; missing does not.

*If he never comes again.* Each empty evening adds 1 to t and nothing to y. After 30 evenings with him, v_y is .82; after 30 without, .67; it has halved after about 100. **Expecting wears off in proportion to how long he used to come.** The place late-with-him is not worn at all by evenings that do not pass through it.

### 4c. Why an announced shock spares the room

The page left this open. Directions: h, the hurt; s, the body's stir, which starts after the hurt and outlasts it. Two places, calm (0, 0) and stirred (1, 1), all leads still 0. The calm place's share is σ(1 − h − s). Way: hurt up, stir up, hurt down, stir down.

- Hurt up, at s = 0: ∫σ(1 − h)dh = ln(1 + e) − ln 2 = .62.
- Hurt down, at s = 1: −∫σ(−h)dh = −(ln 2 − ln(1 + e⁻¹)) = −.38.

**The calm room is left with +.24 towards hurt.** It leads there. If hurt and stir rise and fall as one, this is 0.

*Now a light goes on before the shock and off with it,* two steps away from no light. While it is on, the room keeps σ(−2) = .12 of the share, the light's own places .88; when it is off, the reverse. Hurt rises under the light: .55 to the light, .07 to the room. It falls without the light: −.05 to the light, −.33 to the room. **The light leads to hurt by +.50, the room leads out of it by −.26.** Unannounced, the room would hold +.21.

In Grillon and Davis (1997, abstract) people given the shock with its signal startled at the signal and showed "little contextual fear"; those given both apart showed "substantial contextual fear" 4 to 5 days later. The signs agree. Two things went in: that stir trails hurt, for which I opened no source, and that the shock ends the light.

*And here it goes wrong too.* By the same sum the room leads the *stir* down, −.24. She would shun the room, not tremble in it. The study measured the startle, which is the trembling.

### 4d. In passing: the old evening

An evening unlike others falls to places hardly used, and these are soft: each takes a lead of s/√(1 + s²) from one passage of length s. For the whole evening to run again, each lead must overcome the pull back halfway between two places. For places 3.8 steps apart the lead is .967 and the largest pull back .954; at 3.9 it is .969 against 1.01. **An evening lived once runs again, start to finish, if its places lie closer than about 3.8 steps** (needs left aside); wider gaps break it. It runs as fast as T lets her, not at the pace it was lived, once the senses hold her loosely. An evening like all others goes to hard places and leaves next to nothing.

Two things I did not look for. *She cannot get into it by the front door.* Its first place, the ordinary kitchen at six, is worn by a hundred evenings; the odd one turned its lead by a hundredth. She is taken in from the middle, by something only that evening had: its light. And *it has no end of its own:* it runs into bedtime, where all evenings go.

**The six faults**

| | |
|---|---|
| 1. Habit alone | A deed that changed nothing and was gone back on writes nothing. One that hurt counts against itself |
| 2. Time for weight | Ways count, not hours; restlessness on the spot cancels |
| 3. Teacher without a sign | Leads into hurt and out of it are opposite |
| 4. The imagined | It feeds no need: b hears only the senses. A wish that runs to him and drops straight back is a retraced way and leaves nothing. A long run through an evening, broken off at its end, leaves its middle firmer |
| 5. Late effects | **Not mended** (section 5) |
| 6. Blank sizes | **Not mended** |

## 5. What comes out wrong

1. **Dread without trembling** (4c).
2. **Brooding never makes it worse.** Pictures cannot raise a need, or daydreams would feed her. So a worry that wakes its own hurt does not come out. In people brooding and bad feeling raise each other.
3. **Too faithful, and too quick.** Twenty years of evenings would keep her expecting him for decades. And three evenings already give a lead of .95, where felt habits need weeks (section 6). Many places sharing an evening slow this down; I have not worked out by how much.
4. **No roundabout ways.** Line 1 looks one place ahead. She turns to what brought ease, not to what brings what brings ease.
5. **Late effects.** What he said at breakfast eases her at night only if it still goes on in x.
6. **The body's rounds are safe only while no place tells one breath from another.** A round of radius .05 has an area of .0079; 21,600 a day make 170. If two places differ by as little as .01 in the breath's directions, a lead of up to about .4 a day grows out of nothing but breathing. This is *worse* than on the page, where a small round left only ε³.
7. **An unlearned fear is erased if unlearned along the same way.** In people it can return (R17.5). An ordinary calming, though, is hardly ever the same way back, and then two leads stand side by side.
8. **Hours are not known:** ten times in an hour or over ten days, the same.

## 6. How living changes her

**One way: from places she passes, she comes to be led where she in fact went on to.** Three findings.

- **Which way round decides what is learned.** A picture shown before a pain later raises people's startle; the same picture shown as the pain ends lowers it (Andreatta 2010, as reported in Gerber 2014, doi 10.1101/lm.032995.113, human part read). That is the sign of dx in line 3. The authors set this beside the rule at single synapses: earlier-then-later strengthens, later-then-earlier weakens. *Against me, as on the page:* people still *rated* both pictures as bad, unless the pain could be foreseen.
- **People take in a way with its direction.** Taken six times along a route of twelve crossings, people then chose rightly at 71 % going the same way and at 49 % going back, in 109 students (doi 10.1177/17470218241231447, methods, results and discussion read). *Against me:* 49 % was still above chance, though nobody had gone back; and the paper reports from earlier work that people name the *next crossing* equally well either way. Recall of word pairs runs equally well in both directions (Kahana 2002, abstract). So what was there *together* is known both ways, which w can carry; the order of places also seems known both ways, which v cannot.
- **A daily act wears in fast, then levels off.** "Early repetitions result in larger increases in automaticity than those later" (Lally 2010, opened in R16.1): the shape of N/√(1 + N²). The time does not fit: 66 days in the median, against my few.

**What of the thought itself?** I found nobody who tested whether a way gone out *and back* leaves less than one gone round. Everyday life seems to speak against it: whoever walks to a shop and back knows the way. The lines answer that the way back looks different, since the route paper says crossings "are approached from a different direction", so it was a round. That may be right. It also shows a weakness: **exact retracing hardly ever happens, so the theorem says less about people than it seems to.** What carries weight is the softer form: the more alike the way back, the less is left.

**Dearness.** Someone new has no place of his own at first; he falls to the nearest one, with whatever that has lived. As it grows sure, it moves to him: by 1 − 1/γ, that is .29 of the distance after one full way with him, .55 after two, .90 after ten. It becomes *his* place by being right about where evenings with him go. If the way is undone, the place goes back to whom it belonged to before.

## 7. Nearest relatives

- **The nearest published model:** Blum and Abbott 1996 and Gerstner and Abbott 1997 (abstracts). As a rat explores, one-way strengthening between place cells (in the words of the second paper) "shifts the location encoded by place cell activity in such a way that it indicates the direction from any location to a fixed target". That is w + v, for rooms. Mine differs in four ways: the places are of everything that goes on in her and not of a floor; lack takes part in choosing the place; the writing has no time window, so a retraced way cancels exactly; and a place hardens and moves. The idea "a place holds its onward direction" is theirs.
- **Chaudhry and others 2023** (arXiv 2306.04532, first pages and the section on variable timing read): networks with a term that holds a pattern and one that pushes to the next. Again w and v. Their sequences are given, not lived, and want nothing.
- **Attention.** Line 2 is one attention read: query x, key w, value w + v. On the page key and value were one, and that is why the page could not lead. *New:* the query's lack is matched with where the value goes, not only with where the key is.
- **GZ11** had a ground that leads, on places that could not move, and written by the size of a need's movement, so breaths counted a hundredfold.
- **State-space models** hold the past in a state that leaks by the clock. **Memory networks** give each event a slot. Here nothing leaks and no event has a slot; an evening is a chain of leads among places other evenings use too.

## 8. To the last, and most in doubt

**To the last:** a place has two halves, and from this alone expecting parts from missing. And: a lead made of steps cancels when the steps are taken back. The row's two wishes were one.

**Most in doubt:** first, the need's second square in line 1. It gives up the page's one height for a weighing whose weight I chose. Second, 5.6: whether training keeps places blind to the breath, on which everything else rests. Third, whether people really forget a retraced way, or merely never walk one.

**Not read or checked:** Grillon and Davis, Blum and Abbott, Gerstner and Abbott, Kahana only as abstracts; Andreatta 2010 not opened; most of R01 to R31. "Brooding and bad feeling raise each other" is taken from CCGZ6's reading of an abstract (10.1037/emo0000946). All sums are by hand with a calculator, for two or three places, checked by nobody. **Sites:** none refused. The open copy of Gerstner and Abbott lies on a site already on the list and was not asked; for a second one (citeseerx) the connection broke off, and I left it. Europe PMC's full-text service gave one server error and answered the second time.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
