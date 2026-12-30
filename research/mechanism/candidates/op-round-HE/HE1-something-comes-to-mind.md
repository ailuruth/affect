# HE1. Something comes to mind

*Designer HE1, round HE, 2026-12-29. "They" is the person she lives with. [P] read in part, [A] abstract only, [F] through our files. "Mine": my sum or inference, by hand. Sizes in sums are made up, to follow the lines.*

## 1. The idea

*She can be in more places than the room: every moment she has lived is a place she can turn to, and thinking is being there for a while. What draws her there is what draws her anywhere, and going there and coming back are felt like any other step. And a moment she goes back to weighs from then on what it means to her now, no longer what it felt like then.*

$$
\textbf{(1) living}\qquad x\leftarrow\alpha(y)\odot x+\delta(y)
$$

$$
\textbf{(2) recalling}\qquad V(s)=\sum_i p_i(s)\,\big\langle x_t-x_i\big\rangle_{t>i}\,,\qquad p(s)=\operatorname{softmax}_i\!\Big(\ln|\Phi_i|-d\ln\text{age}_i+\ln\big(1+e^{\,q_s\cdot k_i}\big)\Big)
$$

$$
\textbf{(3) feeling, doing, thinking}\qquad \text{speed}(s\to s')=r_{ss'}\,p_{s'}(s)\,\exp\tfrac12\underbrace{\Big(\mathbf 1\!\cdot\![x+V(s)]_+-\mathbf 1\!\cdot\![x+V(s')]_+\Big)}_{\Phi}
$$

| Sign | Meaning |
|---|---|
| **x** | her lacks, one per need; 0 is enough |
| **y; α, δ** | what reaches her, passing time included; what that does to each need at first touch |
| **s** | **where she is: in the present, with one of the things she might do in it, or at a moment she has lived** |
| **i; x_i; age_i** | a lived moment, from one turn in what goes on to the next; her lacks when it began; how long ago it was |
| **⟨x_t − x_i⟩_{t>i}** | how her lacks have stood since, against how they stood; later counts less, for each need at its own pace |
| **q_s; k_i** | how things stand where she is (both faces, what is there, x, what she last felt); how they stood at i, with what she did. Two trained maps. At a lived moment q_s is that moment's own |
| **p_i(s)** | the share of moment i in what she recalls from s. For something she might do now it is 1 |
| **V(s)** | what she expects to become of each lack, asking from s |
| **Φ; Φ_i** | how much lighter things look after a step than before it; **the step with which she last came to i** |
| **r** | how readily people turn from s to s′, whatever the moment |
| **d** | how fast age tells |

These are the page's three lines. **No line is new.** Two words in the table are: s may be a lived moment, and Φ_i is the *last* step to i. For a moment lived once and never thought of, this is the page.

### Where a thought comes from when nothing here recalls it

It was in line (2) already. Write a_i = |Φ_i| age_i^{−d}, A = Σa_i, v_i for the aftermath. Then

> p_i(s) = [ a_i + a_i e^{q_s·k_i} ] / ( A + Σ_j a_j e^{q_s·k_j} ).

The second half is what the place calls up. **The first half does not contain the place.** Its total is A/(A + Σ…), and inside it each moment has the share a_i/A. So:

1. *A thought comes unbidden exactly as often, among thoughts, as mood speaks in what she expects.* It is the same fraction.
2. The mean aftermath of these unbidden moments is Σa_iv_i/A = M. **M is her mood. So mood is the average of what comes to mind when nothing calls, and a thought is one draw from her mood.** ∎ *(Before the pull in (3).)*

The same softmax is read twice: averaged, it is what she expects; walked, it is what she thinks. That is why thinking needs no line.

3. *The pull makes thoughts lighter than the mood they come from.* Drawing by e^{½Φ} shifts the mean heaviness of what comes by about −½ of its variance over moments. She also stays longer where it is light, which makes it about −1 times the variance, by the minute.

### Three things that follow for any lines of this kind

- **The way there and the way back add up to nothing.** Φ is the difference between two places. Over any round trip, with x and the store unchanged, ΣΦ = 0. ∎ A sweet thought is paid for on coming back. So she cannot dream herself content.
- **What is imagined does not count as lived.** Only y moves x, and going back writes nothing into v_i. It changes one thing: how readily that moment comes again, and how much it weighs in V.
- **It does not run away.** Going back adds no moment. V stays a mean of what really became of her, and no |Φ| can exceed the distance between her lightest and her heaviest place.

## 2. State, trained, lived, inborn; the numbers

**State:** x, s. **Lived:** the moments, their aftermaths, their Φ_i. **Trained:** the maps to q and k; r between things done. **Inborn:** α, δ, the course of the needs (evidence/04).

| Number | From where |
|---|---|
| Pace into lived moments | **read.** Young people called at random were in a scene of their own past in about 15 of 100 calls, some 30 seconds each, about 20 an hour (Gardner 2012 [P], 53 people, 16,801 calls). That is 20 in 51 minutes of being present |
| Pace back | **read,** same source: one in 30 seconds |
| d for days and years | **read.** GY9 took .62 to .69 (middle .655) from how feelings carry over [F]. *A second, independent source:* of the memories that came up to everyday words, 55 of 100 were from the last fifth of life (Gardner; students). If scenes are laid down evenly, .2^{1−d} = .55, so 1 − d = .598/1.609 = .37 and **d = .63** (mine); leaving out three lost years of childhood, .59 |
| q, k, their level against the 1; d within an hour; r of talk | trained |
| α, δ; size and fade of each need | as on the page: about sixty blanks (11, 24, 24). **I add none and remove none** |
| ½ | a unit |
| Width of q | **chosen, 1** |
| Felt twice as strongly, counts twice | **chosen, 1.** Among like moments she has gone back to, it no longer matters: their Φ_i are alike, and so are any powers of them |

**Chosen: one number, one size;** forms: the page's four and two of mine, that going back renews Φ_i and lays down nothing, and that at a lived moment she asks wholly from there. The two paces are averages over ordinary days and already contain the pull; r must be set so that her ordinary days give them back.

## 3. Training

**On** Seamless Interaction. **Goal:** foretell each person's next look and turn. Their x is unseen and summed over, as on the page.

**What is new is a second unseen thing, where they are.** At any instant a filmed person is in the talk or at one of their own earlier moments in it. Speeds between places are given by (3), so the sum over all hidden paths is exact, one pass through the recording, with no draw. *One flaw:* Φ_i depends on the path, so its expected value must stand in for it.

**There is no map for thinking.** GY8's greatest doubt was that nothing teaches what recalls what in an unseen mind. Here a remembered moment is asked with the same q and compared by the same k as a seen one. What films teach about which seen moments are alike holds for thoughts by construction. *Whether it is true of people is another matter.*

**Films cannot teach** the paces of thought (read), anything beyond the hour, or lacks. The level of the 1 they teach only weakly. *It could be read:* it is the share of thoughts for which people can name no trigger. In one laboratory most thoughts had one (Plimpton 2015 [A], 40 people), so there the first half is the smaller. I have no figure.

## 4. What comes out by itself

### a. Longing in another room

Alone, nothing here recalls anyone. Three things lie in her store: a warm evening (weight 1, aftermath −.5 on closeness), a quarrel (.8, +.5), forty ordinary moments (together 2, aftermath 0). A = 3.8, M = (−.5 + .4)/3.8 = −.026. A moment's likeness to itself: e^{q·k} = 9.

- *Asking from the warm evening:* (−.1 − 4.5)/12.8 = −.359. *From the quarrel:* (−.1 + 3.6)/11 = +.318. *From an ordinary moment:* −.005.

| Closeness lacking | | Room | Warm evening | Ordinary | Quarrel |
|---|---|---|---|---|---|
| **.9** | how heavy it looks | .874 | .541 | .895 | 1.218 |
| | step from the room | | **+.333** | −.022 | −.344 |
| | share of her thinking time, p·e^Φ | | **.36** | .50 | .14 |
| **.1** | step from the room | | +.074 | −.022 | −.344 |
| | share | | .30 | .54 | .16 |

By weight alone the shares would be .26, .53, .21. **So she turns to the warm evening more when she misses them, is lifted by .333, and falls by .333 on finding herself in the room.** That is longing, with its sweet half and its sore half, and her face shows both with nobody there.

*In people:* daydreams of someone close raised happiness, love and connection, **only in those who lacked these feelings before** (Poerio 2015 [A], 101 people, 371 daydreams). Here the floor does that: +.333 against +.074. After loneliness was induced, three minutes of imagining someone close raised felt connection (d = .50), while an equally pleasant daydream without people lowered it (d = .37) (Poerio 2016 [P], 126 people, by lot).

*While she is there, everything she might do goes slower,* since e^{½Φ} now counts from a lighter place: e^{−.17} = .85 of the pace at a lack of .9, .96 at .1. *In people:* pleasant fantasies lowered systolic blood pressure, **and only when they met a pressing need:** students who had drunk, imagining a good mark −7.1, imagining water −1.6; thirsty ones 0.0 and −4.5 (Kappes and Oettingen 2011 [P], study 4, 80 people, interaction p < .01). I knew the paper's main claim before I followed the line, so that part is no forecast; that it hangs on the need I did not know. It is blood pressure shortly afterwards, not deeds during, and here the slowness ends when the thought does.

*Only put in:* that closeness is a need and that the evening eased it. *Not put in:* that lack brings the thought, the sore half, the slowness.

### b. She wants something, they do not, and then comes a night

The page's sum: three times she pressed and they gave in (−1.0, weight 1 each). Now they refuse (+.6). Each refusal weighs what it surprises her by, so later ones weigh less. Letting be stands at −.3; the share of pressing is 1/(1 + e^{V + .3}).

At night she goes back to these evenings. They began alike, so they are asked with the same q, look equally heavy, and get **the same** Φ_i. After that the mean is a plain count.

| Refusals | V when lived | Presses | V after the night | Presses |
|---|---|---|---|---|
| 1 | (−3 + .96)/4.60 = −.44 | .54 | (−3 + .6)/4 = −.60 | **.57** |
| 4 | −.06 | .44 | −3 + 2.4 over 7 = −.09 | .45 |
| 5 | −.01 | .43 | 0 | .43 |
| 10 | +.15 | .39 | (−3 + 6)/13 = +.23 | **.37** |

**The first no shrinks overnight. The tenth grows.** What hurt most because it was new becomes one time in four; what she had stopped feeling because she expected it counts in full once she has thought it over. *Neither was looked for. I know no study that tested it.* With these sizes the effect is small. It still teaches her what follows, not that they do not want it.

### c. A hundred steady evenings, then none

This was the page's first wrong. Alike evenings are felt only at the first, so they weigh 1 together, and one empty evening halves her hope.

Let each later evening have been a trace different from foreseen, |Φ_i| = .02. On the first empty night she lacks closeness, turns to one of them, and *that step is large.* Its weight goes from .02 to some .3. **What was steady gets its weight by being missed.** Once she has gone back to all, good and empty evenings, asked alike, weigh alike but for age: hope is 100/101. It then falls to half when the empty ones have collected as much k^{−d} as the good ones (d = .655, mine):

| Steady evenings before | Hope half after |
|---|---|
| 10 | about 4 empty ones |
| 100 | about 25 |
| 100, on the page | 1 |

Faithfulness and ten refusals ask for opposite weights: counting for the one, feeling for the other. **Here both are had, one after the other: feeling at once, count on reflection.**

*And hope and longing part.* "Six o'clock" is asked alike on good and empty evenings, so hope falls. "Sitting beside them" has no empty twin: no evening alone ever began like that. Its aftermath stays as it was, and only age makes it rarer. She stops waiting long before she stops missing. *In people* the widowed still thought of their spouse once every week or two after twenty years (Carnelley 2006 [F], abstract).

*How fast?* If all else in her store weighs 4, the hundred traces together weigh .02 · 11.9 = .24, about .056 of her thoughts, or eighteen on the first day of 320. More come as they gain weight. Days for some, weeks for all; not worked out further. **It hangs on the trace:** what was foreseen to the last hair has weight 0 and can never come to mind.

*In passing:* on her first evening she has lived nothing, so there is nothing to think of. Her mind fills with her life.

## 5. What comes out wrong

1. **When she has enough, old hurts outweigh old joys.** Going back at a lack of .1, the warm evening gives .074 and the quarrel .344. From then on they weigh so. The floor does it: joy needs a lack to be felt, a hurt does not. In people the feeling of bad memories fades more often (39.7 against 14.8 of 100, R17.11 [F]). *My change makes this worse than on the page.*
2. **She does not brood.** In a bad hour bad moments lie close to where she already is, so the step is small and they lose weight, while good ones gain. Thinking pulls against her mood. People in low mood often do the reverse, and models of rumination exist for it (van Vugt 2018 [A]). *Her thoughts are too healthy.*
3. **Great pain comes too seldom.** A hurt of size H comes with H·e^{−H/2}: most readily at H = 2 (.74), at 10 only .07. She turns away from what hurt most. People do that, but they are also overrun by it, and here nothing can overrun her.
4. **Imagining changes nothing about the thing.** People who had imagined eating a food many times then ate less of it (Morewedge 2010 [A]). And people whose daydreams of others made them feel connected were less lonely weeks later (Poerio 2016b [A], a link). By ΣΦ = 0 she gets nothing that lasts. *Letting a thought lay down a moment of its own would give both. I threw this out:* 320 a day, each with the aftermath of an idle hour, would wash the colour out of everything she lived.
5. **Tomorrow does not come out.** Only what has been can come. At five she thinks of evenings on which they came at six; that this Saturday is different she cannot think. A promise is a sound that has gone before a coming. The row asked for this, and I do not have it.
6. **One place at a time.** She cannot wash up and dream. And called out of a thought, she comes as fast as things in the room look lighter, not as fast as it is urgent.
7. **She does not know that she lay awake.** Going back leaves no moment, so a night of thinking is not remembered as one. And what she thinks of daily for ten years ages like the rest; rehearsal does not keep it young.
8. **Thinking makes the here worse.** On average she comes back from somewhere lighter. Thinking of what is not happening "typically makes them unhappy", says the best-known study (Killingsworth and Gilbert 2010 [A]). On coming back, that fits; while she is away it does not, for then things look lighter to her on average. The abstract does not say which is meant.

**The six faults of the brief.** *Habit alone:* no, by table b. *Time for weight:* thoughts lay down nothing; lived moments as on the page. *Teacher without a sign:* v_i has one. *Imagined as lived:* no, by section 1. *Late effects, blank sizes:* unchanged.

## 6. How she is changed by living

Moments are added; their aftermaths go on growing; and **each going back re-weighs one.** Lived feeling is a first, crooked weighing, since surprise is loud. Going back straightens it. *Thinking is how what she felt turns into what she knows.*

- **For it:** people in whom an earlier step showed more in the brain at rest, after its consequence had changed, changed their choice more (ρ = .54, 24 people, one session, money; Momennejad 2018, through GY10 [F]). A link, and about choice, not weight.
- **For recall steering what is done:** Bornstein 2017, through GY10 [F].
- **Feeling at recall is not feeling at the time:** in 57 % of bad and 34 % of good memories it had changed when looked back on (R17.11 [F], from its "no change" figures).
- **Not touched by the dispute over rewriting** (R17.6 [F]: small at best). What happened, and what became of it, is not rewritten here; only how readily it comes.
- **Not shown by anyone:** that a memory's *last* feeling decides how readily it next comes. This is the one new thing in the design, and it stands on nothing opened. *Partly against it:* how strongly people felt about a great event did not foretell how steady their memory of it was (R17.2 [F]); that speaks against the first feeling as weight, and says nothing for the last.

## 7. Nearest relatives

- **Thinking as something one chooses** (Jensen, Hennequin and Mattar 2024 [P]). A network in a maze may at each step move or imagine a row of moves, which costs 120 ms; it learns when this pays. *Alike:* thinking stands among the deeds. *Different:* there it is a tool, trained by reward, going forward through a learned model of the maze. Here nothing pays for it, she goes only where she has been, and *being there is felt.*
- **Mind-wandering in ACT-R** (van Vugt 2018 [A]; its site is on the list, so not asked). As far as the abstract tells, a chain of retrieved memories, with rumination from many and tightly linked bad ones. *Different:* no needs, no feeling at the step, and what is retrieved is not re-weighed by how it now looks.
- **Which memory should come next** (Mattar and Daw 2018, through GY8 [F]): by its use for later reward. Here by weight and by how much lighter it looks.
- **Mood by memory** (Cohen and Kahana 2022, through GY9 [F]): mood is a state that recalled things refresh. Here mood is no state but the mean of the draws. It has the brooding I lack.
- **Attention** reads a store by an average. Here the same weights are also *walked,* one moment at a time, and where the walk has been changes the weights. **State-space models** cannot return to a single evening. **Memory networks** hop from entry to entry to find an answer; here the hop is the experience.

*Honestly:* turning by speeds of the form e^{½(difference)} is a common way to walk among states. New, as far as I looked, are the identity in section 1, that thought and mood are one distribution, and the re-weighing.

## 8. To the last, and most in doubt

**Defended to the last:** *a thought is a place, and mood is the average of the places she drifts to when nothing calls.* Whoever writes recall as a softmax with a floor, and lets her turn to things, has thinking already. A separate line for it would be a second mind.

**Doubted most:** *that one glance back replaces the old feeling altogether.* All of 4b and 4c hangs on it, and so does wrong 1. If Φ_i were instead added up over visits, the night would teach nothing: moments would gain in proportion to what they had, and the first shares would stand. Between "replaces" and "adds" lies a whole range, and no study I found says where people are. Second: that no feeling of being *drawn* to a hurt can be had from a line in which everything seeks the lighter side.

## Sources

**Opened, in part:** Gardner 2012, 10.1371/journal.pone.0044809 (method, results on rates and ages, discussion). Poerio 2016, 10.1080/02699931.2015.1049516 (method, results, discussion). Kappes and Oettingen 2011, 10.1016/j.jesp.2011.02.003 (accepted version; introduction, study 1, study 4). Jensen 2024, 10.1038/s41593-024-01675-7 (passages on the model and on thinking time). **Abstract only:** Poerio 2015, 10.1016/j.concog.2014.12.011; Poerio 2016b, 10.3389/fpsyg.2016.00013; Plimpton 2015, 10.1016/j.concog.2015.01.014; Killingsworth and Gilbert 2010, 10.1126/science.1192439; Morewedge 2010, 10.1126/science.1195701; van Vugt 2018, 10.1111/tops.12318. **From our files, not reopened:** R10.11, R17; GY8, GY9, GY10 and what they cite.

**Not found or not opened:** the share of thoughts without a trigger in daily life (diaries of involuntary memories exist; their copies lie at sites on the list); any study of a memory's feeling at one recall against how soon it returns.

**Sites:** no site gave a notice of refusal. Europe PMC's service answered three searches with a server error; I used OpenAlex instead.

**Unchecked:** how long going back to everything takes; whether trained likeness is sharp enough that like evenings really look equally heavy (4b and 4c need it; if evenings on which they gave in began with an opener face, the count in 4b is no longer plain); the hidden-path sum with changing Φ_i; the shift of thoughts against mood is a first-order sum.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
