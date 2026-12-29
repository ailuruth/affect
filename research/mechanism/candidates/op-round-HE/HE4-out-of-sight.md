# HE4. When they are out of sight

Designer HE4, round HE, 2026-12-29. Design only. "They" is the person she lives with. *Values in sums are made up, to follow the lines.* [P] read in part, [A] abstract only.

## 1. The idea

*When someone leaves the room, their face is gone but their hunger is not. She knows how hunger, tiredness and hurt run, because hers run that way, and so in her the other person's go on running too. How much they weigh depends on how much the other person is in what comes to her mind, and she herself is in all of it.*

The answer to the row in one sentence: **what weighs on her out of sight is their lack and not their face.** A face can be left behind. A lack that goes on running cannot, as long as the one who has it is still in her mind.

### The lines

$$
\textbf{(1) living}\qquad X\leftarrow\alpha(Y)\odot X+\delta(Y)
$$

$$
\textbf{(2) recalling}\qquad (V,w)(q)=\sum_i\operatorname{softmax}_i\!\Big(\ln|\Phi_i|-d\ln\text{age}_i+\ln\big(1+e^{\,q\cdot k_i}\big)\Big)\,\Big(\big\langle X_t-X_i\big\rangle_{t>i},\;p_i\Big)
$$

$$
\textbf{(3) feeling and doing}\qquad \text{speed}(s\to s')=r_{ss'}\,\exp\tfrac12\underbrace{\Big(w_s^{\top}[X+V(q_s)]_+\mathbf 1-w_{s'}^{\top}[X+V(q_{s'})]_+\mathbf 1\Big)}_{\Phi}
$$

These are the lines of GY-the-page. Two things are new. Her lacks, a row of numbers, have become a table with **a row for each person she knows, herself among them.** And recalling reads two things out of each old moment instead of one: what has become of them all since, and **who was there.**

| Sign | Meaning |
|---|---|
| **X** | lacks: a row per person, a column per need. The first row is hers, the others are what she takes to be theirs. 0 is enough |
| **Y; α, δ** | what reaches each of them, as far as she knows of it, passing time included; what that does to a need at first touch. One and the same α and δ for every row. For another person, what their face and voice tell belongs to Y |
| **i; X_i; age_i** | a lived moment; the table when it began; how long ago |
| **⟨X_t − X_i⟩** | how those lacks have stood since, against how they stood then; later counts less, for each need at its own pace |
| **p_i** | for each person she knows, how like them the one was who was there (0 to 1). For herself always 1 |
| **q, q_s, k_i** | how things stand, X included; the same with her doing s; how things stood at i. Trained maps |
| **V** | what she expects to become of each lack, theirs too |
| **w; w_s** | how much of what comes to mind each person is in; the same at q_s |
| **Φ; Φ_i** | how much lighter things look after a step than before. When it has happened, it is what she feels; Φ_i is moment i's, as it was felt |
| **r; d** | how readily people turn from s to s′; how fast age tells |

**Out of one softmax come two answers:** what may become of us, and who this is about. As every weight lies between 0 and 1 and they add up to 1, w does too, and her own is always exactly 1. Nobody had to be told that she counts fully to herself: she was there each time.

**Where nothing recalls someone.** With a_i = |Φ_i| age_i^{−d} and A = Σa_i, exactly as for mood on the page,

> w = (A·P + Σ a_i e^{q·k_i} p_i) / (A + Σ a_i e^{q·k_i}), with P = Σ a_i p_i / A.

P does not contain the question. It is the share that a person has had in what has lately moved her. *That is what stays of someone when nothing here is like them.*

## 2. What research says about concern out of sight

- **Early, and not in stages.** Concern for someone in distress was seen at three months, was fairly stable, and grew only a little to eighteen months; *helping* rose steeply in the second year (Davidov 2021 [A], 165 infants).
- **It does not need a face that shows it.** Children of 18 and 25 months watched someone's things being taken or torn. The person showed nothing. They looked more concerned than when nothing was harmed, and were kinder to that person afterwards (Vaish 2009 [A]). Two-year-olds help someone who has not noticed their own mishap (Warneken 2013 [A]).
- **It ends when the lack ends, not when one has helped.** In two-year-olds the pupils, a sign of being stirred, looked alike whether they helped or someone else did, and different when nobody did (Hepach 2012 [A]). In adults, five studies did not support the idea that people help for praise or to escape guilt (Batson 1988 [A]).
- **Going away is not enough.** People who felt much for someone helped as readily when leaving was easy as when it was hard; those who felt little helped less when it was easy (Batson 1981 [A]). The nearest study to this row made it easy to escape *in thought* as well. Those who felt for the other still helped more (Stocks 2009 [A]).
- **And yet people like to be spared.** Over 11 studies and 1,204 people, people given the choice tended to choose not to feel with others, as too much effort. When they were made to feel more able at it, the avoiding was gone (Cameron 2019 [A]).
- **For whom, is lived.** See section 7.

*What I did not find:* any measurement of how concern for an absent person runs from hour to hour. That it outlasts the sight is supported, its course is not.

**Inborn, then:** that the sum runs over people at all, and that others' lacks are taken to run like one's own. **Lived:** who they are, how much each weighs, and what usually becomes of them.

*This takes the place of need 19.* The page had "caring" as one more lack of hers, raised by the sight of someone in want. Such a lack is over when *she* feels better, whether or not they do, and looking away is as good as helping. Here caring is no need beside the others. It is the others' needs. One size and one pace fewer are missing.

## 3. State, trained, lived, inborn; the numbers

**State:** X. **Lived:** the moments, with what has become of everyone since, who was there, and what she felt. So P and w are lived. **Trained:** the maps to q and k, who resembles whom, how a face and a voice are read into someone's row, r, d. **Inborn:** α and δ for the body, first touch, and one course for everybody.

| Number | From where |
|---|---|
| **How much another person counts** | **lived; no number** |
| How their lacks run while they are away | the same table as hers (evidence/04); nothing added |
| Maps, resemblance, reading of faces, r | trained |
| d | trained within an hour. **For days: blank, 1.** It weighs more here than on the page, since it also decides how soon a stranger is forgotten |
| Sizes and paces of the needs | as on the page, less caring: **about 23 and 23 blank.** Each blank is now blank for them too |
| ½ | a unit |
| Width of q | chosen size, 1 |
| Felt twice as strongly, counts twice | chosen, 1 (from the page) |

**Chosen: one number and one size, both inherited, none new.** Forms: the page's four, and two of mine: *someone counts as much as they are in what comes to mind,* and *a need weighs the same in them as in her.* The first is a real choice, and section 9 doubts it.

## 4. Training

**On** pairs in talk (Seamless Interaction). Each of the two gets a table: their own row, and their picture of the other, made only from what *they* could see and hear. The goal is the page's: foretell everyone's next look and next turn.

$$
\mathcal L=-\,\mathbb E\sum_{r,t}\ln p\big(\text{next look and turn of }r\,\big|\,\text{all that reached }r\text{ up to }t\big)
$$

First lacks are unknown and summed over. No term asks that anyone feel better, smile or stay.

**What this teaches.** *Reading someone's lack from their face:* if Ann's own row foretells what Ann does next, then Ben, who sees only her face, foretells her better the nearer his picture of her comes to that row. *That people make room for each other's small lacks:* a pause is filled, a tired one is let off. If they do not, nothing in w can pretend that they do, since w has no dial of its own.

**What it cannot teach.** The camera always shows both. *Not one recorded second has the other person out of sight.* That a lack goes on running is therefore taken from the table of needs, and how it usually ends from living: they come home, and she sees. Nor can training tell well whether someone gives way out of concern or to be liked; both look the same.

## 5. What comes out by itself

### (a) They want to go to bed, she wants them to stay

It is eleven at night. She lacks their company by .8; staying takes off .5, their leaving adds .2. They have been up since six. **They say nothing and hide a yawn.** By the clock their row stands at 1.2 for sleep; staying adds .3, bed empties it. They are here, so w = .9.

| | If they stay | If they go | Share of keeping them, at equal habit |
|---|---|---|---|
| **Without their row** (the page) | .3 | 1.0 | e^{.7}: **.67** |
| **With it** | .3 + .9 · 1.5 = 1.65 | 1.0 | e^{−.65}: **.34** |
| She has missed them for a week (lack 3, staying takes off 2) | 1.0 + 1.35 = 2.35 | 3.2 | e^{.85}: **.70** |
| They slept until noon (.2) and just do not feel like it | .3 + .9 · .5 = .75 | 1.0 | e^{.25}: **.56** |
| The same; she has pressed before and saw them hemmed in (own will +.6) | .3 + .9 · 1.1 = 1.29 | 1.0 | e^{−.29}: **.43** |
| A visitor whom she hardly knows (w = .1), up since six | .3 + .15 = .45 | 1.0 | e^{.55}: **.63** |

So she lets them go though nobody has said no; she does not after a week of missing them; and she keeps visitors up. She listens to a tired person sooner than to one who merely does not want to. The last becomes something to her only when she has seen what being pressed does to them.

*Put in:* that tiredness runs by the clock in them too, that their row is in the sum, all sizes. *Not put in:* that it works without a sign from them, and that company missed for long outweighs it. GY1 called it its worst fault that whoever suffers in silence is overrun. *That is mended for whatever runs by the clock or whatever she saw happen to them, and for nothing else.*

### (b) They are late

I did not look for this one. Let hunger grow by .1 an hour. On thirty working days they have been away ten hours and came back with .3, having eaten. Moments like this one hold .85 of what comes to mind. When she is alone, w = .7.

- *Hour 9.* Their row stands at .9. The moments of hour 9 say that soon after it was .3, so V = .85 · (−.6) = −.51. What weighs is .7 · .39 = **.27.** So it is, roughly, all day: the row climbs, and what she expects falls with it.
- *Hour 14.* The row says 1.4. She has never lived an hour 14. The nearest moments are those of hours 9 and 10, and they still say −.51. So .7 · .89 = **.62.**
- *Hour 20.* .7 · 1.49 = **1.04.**

Within what is usual, their being away weighs evenly and little. **Beyond it, it grows by the hour, and she feels every hour of it a little,** since nothing she has lived takes it off. Their lack stands in the question too, so it brings back evenings on which they came home starved, though nothing in the room recalls them. Then they step in and have eaten: the row falls to 0, Φ = .62. That is relief at something that never happened to her. And the evening is kept, so the next late one weighs less. *Nobody wrote "late", nor that worry wears off by being proved wrong.*

*Only put in:* that their hunger runs. *Wrong in it:* people worry that something has *happened.* She worries that they have not eaten. No clock raises their safety, and the line cannot be afraid of what it has never met.

### (c) Whose trouble can one walk away from?

A hundred days, ten moments a day, each felt .5, and in .8 of them her person was there. With d = ½ and age in hours they weigh 5 · Σ(24n)^{−½} = 5 · 18.59/4.90 = 19.0; theirs is .8 of that, 15.2. Now a stranger is crying in front of her: five moments, felt 1, six minutes old: 5 · .1^{−½} = 15.8. A moment that fits the situation counts five times (1 + e^{q·k} = 5), another once. Resemblance is left out.

| w | In front of her | She has turned to something else | Next day |
|---|---|---|---|
| **The stranger** | 79/(79 + 19) = **.81** | 15.8/(15.8 + 95) = **.14** | 1.02/(1.02 + 95) = **.01** |
| **Her person** | 76/(76 + 3.8) = **.95** | 15.2/(15.2 + 19) = **.44** | the same, and back to .95 at the next thing that recalls them |

Turning away takes off five sixths of what the stranger's trouble weighs, and by the next day nearly all. Of the other's it takes off half, and that only until a cup or an hour of the day brings them back. When it does, w jumps while no lack has changed: Φ = −.51 for each unit of their lack. **A pang, and nothing has happened.**

Helping takes off all of it in both cases. For the stranger, walking off is nearly as good as helping; for her person it is not. That is the pattern of Batson 1981: little concern, and easy leaving puts an end to it; much concern, and it does not. That people like to be spared (Cameron) comes out as well, though there it was the effort that put them off, and effort is not in this sum.

*Put in:* that who comes to mind decides who counts. *Not put in:* the difference between stranger and friend, that a stranger's trouble grips so hard while it is there, and the pang. *Doubtful:* she can half forget her person by keeping busy. People do that. Stocks 2009 suggests that they do it less than here.

### In passing

- **Someone else has looked after them.** The row falls just the same and so does what weighs on her. Who did it stands nowhere in Φ. As Hepach found.
- **She was sharp this morning, and they left without a word.** A sharp word reached them, so their row for being valued rises as hers would. It goes with her through the day and gives way at the need's own pace, or when she has done what once made it lighter. On the page there was nothing if they showed nothing.
- **Nobody else can fill it.** Another person at the table feeds her own row for company, not the row of the one who is out in the rain. *This is a small part of being irreplaceable (HE3).*

## 6. What comes out wrong

1. **Someone who never comes back.** Their row runs on, up to where each need levels off, and nobody returns to set it right. Years after a parting she takes them to be tired and hungry. Only w falls, slowly. *She cannot tell gone from late.* This is the worst.
2. **She shares trouble and not joy.** Below 0 nothing counts. If they come home beaming, that is nothing to her beyond what it does for her own row. In people it is something.
3. **Someone who has hurt her often weighs heavily.** |Φ| does not ask whether it was good. She would be concerned for a tormentor because they are in all her memories. That does occur in people, but as a rule it is false.
4. **She takes them to be like herself.** What would hurt her hurts them, until she reads otherwise. V corrects this for what she has lived with them often enough. Someone who hides that it is different for them she goes on misjudging.
5. **What does not reach them is nothing.** She reads their diary while they are out. They do not know, so their row does not rise. Conscience does not come out here either.
6. **Being of use is gone.** That *she* was the one who helped is worth nothing extra, and she never misses being needed. Evidence/04 has a slow state for this (○).
7. **Nobody ever weighs more than she does herself, and her person perhaps too much.** Whoever lives with one human alone has them in nearly every moment, and w comes near 1. I know of no finding for this height. As it concerns lacks, she cannot buy anything with their smile: someone who has enough is left alone.
8. **Worry is about a picture.** What she thinks of them while they are away goes into what a moment keeps, and is set right only from their return on. *The fault "the imagined counts as lived" is here in small.*

## 7. How she is changed by living

Only by moments: who was in them, how much they moved her, what became of everyone since. Whoever shares her life comes to weigh. Whoever drops out of it weighs less, slowly.

**The finding, opened** (Ben-Ami Bartal 2014, results read). A rat can free another that is trapped. Of rats that had never lived with the other strain, 4 of 16 learned to free a stranger of it. After two weeks of sharing a cage with one, 5 of 7 freed that one, and 8 of 12 freed *strangers* of its strain. Rats raised from birth among the other strain did not free their own kind (1 of 8), but did free the strain they grew up with (5 of 8). *So it is not inborn for whom, not even for one's own kind. It is lived with one and spreads to those like them.* That is why p_i is a likeness and not a name.

**Against me, in the same study:** cagemates were not freed more often than strangers of a familiar kind (6 of 8 against 10 of 12). *Familiar or not* counted; that *more shared life weighs more* did not show. They were only livelier before opening for a cagemate. Meeting the trapped stranger for an hour on twelve days did not suffice either, while here a stranger's crying grips her within minutes. And in people there is no sound evidence that more hours of care make anyone respond more strongly to a child's face (R18.7). *My w grows evenly with shared life; that is a form and not a finding.*

*Also:* practising to share others' pain made people easier to distress (R15.6, one small study). Here likewise: each time she was moved for someone adds to their weight.

## 8. Nearest relatives

**The nearest: Yoshida and Man 2024,** arXiv 2412.12103 (main text read; appendices not). Two agents with needs that run down; one has food and can pass it on. The drive is D = own + w · partner's, with **w = .5, set by hand.** Their result supports the core here: an agent that only *sees* the other's lack passes on almost nothing; only when the other's lack counts in its own does it share. *This is why I did not leave it at putting their lacks into the question q.*

| There | Here |
|---|---|
| w is one fixed number | w is read from what comes to mind; it differs by person, by moment and by what she does |
| the partner's state is handed over directly | she makes a picture of it from their face and from what she saw happen, by her own needs' course |
| no absence: the state is given at every step | the picture runs on, and living teaches her what usually becomes of it |
| learns by reward, over many lives | one life; the moments themselves say what became |

- **Attention.** (2) is attention with two values per key. The usual kind reads out what was stored; here one of the two goes on changing after it was written, and the other sets how much whole rows count in the next line.
- **State-space models.** (1) is one, run once per person. What is missing there is the choice of whom it is about.
- **Memory networks and Neural Episodic Control** give back an answer or a worth. Neither says whose.

*New, as far as I looked:* how much another counts is read from the same recall that says what will happen. *I did not search widely.*

**What shorter versions lose.** Without other rows, (a) turns round and (b) is gone. With one fixed w, the difference between stranger and friend in (c) is gone, and the pang. With one row "others", feeding anyone eases her worry about everyone.

## 9. To the last, and most in doubt

**I would defend to the last** that their lacks run on in her by the same line as hers. It costs no equation and no number, it says what is inborn in concern and what is not, and it gives the page something that happens in her when nothing here recalls it. Seeing somebody in want and *having* somebody in want are then two different things, and only the first ends at the door.

**I doubt most** that how much someone counts is how much they are in mind. It gives for nothing what others set by hand, and the difference between stranger and friend. But it does not know love from fear (6.3), the rats did not grade by it, and it lets her lighten her heart by forgetting. If it falls, the rows stay and w is once more a number without a source.

**To the row's question: yes, it weighs on her.** Inborn is that others' needs are there for her at all. By living come who, how much, and when there is reason to worry. *How fast it lets go of her out of sight nobody seems to have measured. Here it hangs on d, and d for days is blank.*

## Sources

**Opened in part:** Yoshida and Man 2024, arXiv 2412.12103 (main text). Ben-Ami Bartal 2014, 10.7554/eLife.01385 (introduction, results, parts of the methods).
**Abstract only:** Davidov 2021, 10.1111/desc.13016. Vaish 2009, 10.1037/a0014322. Warneken 2013, 10.1016/j.cognition.2012.09.011. Hepach 2012, 10.1177/0956797612440571. Batson 1981, 10.1037/0022-3514.40.2.290. Batson 1988, 10.1037/0022-3514.55.1.52. Stocks 2009, 10.1002/ejsp.561. Cameron 2019, 10.1037/xge0000595. *So nearly all that is said here of people rests on abstracts.*
**From evidence/, not reopened:** evidence/04, R15.6, R18.7. *From this round's starting files:* the page, GY1, GY8, GY10, GY11.
**Sought and not obtained:** Singer 2006 (whether an unfair person's pain moves others less, which bears on 6.3; no abstract given); Engert 2014 on closeness and shared stress (title only).

**Sites:** none refused. Europe PMC's service gave a server error twice and an empty answer several times.

**Unchecked:** whether training can tell w's part from r's; how a picture of someone with several needs at once is read from a face; the leak from P in (a) and (b), where w was simply set; critiques of Batson's line of work, which exist and which I did not open.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
