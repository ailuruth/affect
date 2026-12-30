# HE10. Habit

*Designer HE10, round HE, 2026-12-29. Design only. [P] read in part, [A] abstract only, [F] through our own readings. "Mine": a sum or proof no opened source prints. "They" is the person she lives with. Values in sums are made up, to follow the lines.*

## 1. The idea, the lines, the signs

*When she has always done a thing here, being here already holds the good of it. So nothing pulls her to it any more: she just does it, and notices it only when it cannot be done. And what she has often done for nothing she does a little more readily, not because it speaks for itself, but because there is nothing left in it to be wary of.*

**The new way of seeing.** We looked for habit as a force, something that adds up with every doing. In these lines it is two things going missing. *Doing it often takes away the unknown. Doing it always takes away the wanting.* Neither is a vote.

**I changed nothing in the lines of GY-the-page.md.** Both answers were in them; nobody had asked.

$$
\textbf{(1) living}\qquad x\leftarrow\alpha(y)\odot x+\delta(y)
$$

$$
\textbf{(2) recalling}\qquad V(q)=\sum_i\operatorname{softmax}_i\!\Big(\ln|\Phi_i|-d\ln\text{age}_i+\ln\big(1+e^{\,q\cdot k_i}\big)\Big)\,\big\langle x_t-x_i\big\rangle_{t>i}
$$

$$
\textbf{(3) feeling and doing}\qquad \text{speed}(s\to s')=r_{ss'}\,\exp\tfrac12\underbrace{\Big(\mathbf 1\!\cdot\![x+V(q_s)]_+-\mathbf 1\!\cdot\![x+V(q_{s'})]_+\Big)}_{\Phi}
$$

| Sign | Meaning |
|---|---|
| **x** | her lacks, one per need, each in the size at which it weighs; 0 is enough |
| **y; α, δ** | what reaches her, passing time included; what that does to each need at first touch |
| **i; x_i; age_i** | a lived moment, from one turn to the next; her lacks when it began; how long ago |
| **⟨x_t − x_i⟩_{t>i}** | how her lacks have stood since then, against how they stood; later counts less, for each need at its own pace |
| **q_s; q_{s'}; k_i** | how things stand, with her doing what she does now; the same with her doing s′; how things stood at i |
| **V** | what she expects to become of each lack |
| **Φ; Φ_i** | how much lighter things look after a step than before it: what she feels; moment i's, as it was felt |
| **r; d** | how readily people turn from s to s′; how fast age tells |

*Used below, and no part of the lines:* **M,** the answer she gets where she knows nothing (her mood; proof on the page). **ε,** the share of M still left in an answer: near 1 for a deed she does not know, near 0 for one she knows well. **p,** the share, among the moments like this one, of those in which she then did s′.

### Answer one. A deed done always here no longer asks what it is for

The moment "I sit here at six" is kept with what has become of her *since*. That goes on growing after the moment is over, so it takes in the supper that followed. If in the share p of such moments she then went to supper (V′ is what comes of it) and otherwise did something else (V″), then

> V(q_s) = p V′ + (1 − p) V″, so V(q_s) − V(q_{s'}) = (1 − p)(V″ − V′).

Cutting at the floor never makes two numbers differ more. So, for **every** x,

> |Φ(s → s′)| ≤ (1 − p) · Σ over needs of |V″ − V′|. ∎ *(mine)*

**At p = 1 Φ is nothing, however hungry or full she is,** and the deed starts at the bare pace r. No size of any need enters. *What each says by itself is that a moment keeps what came after it.*

The choice *between* two deeds from here goes with exp ½(1·[x + V″]₊ − 1·[x + V′]₊). There p has dropped out. **So habit takes the question out of beginning and leaves it in choosing.**

*Supper takes 2 off a hunger of 2; everything else brings nothing.*

| p | Readiness to begin, hungry | Full | Share of supper against one other thing, hungry | Full |
|---|---|---|---|---|
| 0, first time here | e^{1} = 2.72 r | r | .73 | .50 |
| .5 | e^{.5} = 1.65 r | r | .73 | .50 |
| .9 | e^{.1} = 1.11 r | r | .73 | .50 |
| 1 | **r** | **r** | **.73** | **.50** |

*Three limits.* The leak from M is left out; what has always been done here is well known on both sides, so it is small on both. The deed must follow soon, measured by the need's own pace; otherwise the moment before it holds only part of the good, and the wanting stays by that part. And p is a share *here*: elsewhere she asks as on the first day.

**Against what is found**

- *Rats, long trained.* With two levers for two foods, spoiling one food lowered its lever's use. With one lever, the other food coming by itself, spoiling the food changed nothing (Kosaki and Dickinson 2010 [A]). *Here, by hand:* two levers, p = ½ each, each food takes 1 off a lack of 1; now she is full of food a. Before: .5 + .5 against 0 + 1, so Φ = 0 for both. After: toward a (0 + .5) − (0 + 1) = −.5, .78 r; toward b .5 − 0 = .5, 1.28 r. Share of a: .50 → **.38,** however long the training. One lever: r before, r after; the free food stands on both sides and cancels. **Both halves come out.** *But* they spoiled the food by sickness and I by fullness, and rats always have something else to do, so p is never quite 1.
- *People, more or less training:* no difference between moderate and extensive training in any of five studies (Pool 2022 [P]); five failed attempts (de Wit 2018 [P]). *Here* the number of times is not what counts; the share is. That fits, though a null result fits much.
- *Popcorn:* people used to eating it in the cinema ate it stale too, there and not in a meeting room (Neal 2011 [F], and as told in de Wit). *Here:* in the cinema p is high and there is nothing else to do; in the meeting room it is not.

### Answer two. A deed done often for nothing is a little likelier

What she has never done is answered by M. What she has often done, and nothing came of it, is answered by εM. If she lacks nothing just now, the first weighs H, the sum of all rows of M that point upward, and the second εH. **The known empty thing is lighter, by what is left to fear in the unknown.** Repetition pushes nothing: all it can give is H, and then it is used up.

*How much?* Let one deed have been done k times as often as another. With equal weights ε = 1/(1 + u) and 1/(1 + ku); the difference is greatest at u = 1/√k, and there it is

> (√k − 1)/(√k + 1) · H. ∎ For k = 4: **⅓ H.** *(mine)*

With the page's weights (a moment counts as it was felt) every doing adds εH, which gives ε = (1 + u)^{−½}, and for k = 4 at most **.26 H.**

*Found:* told 480 times to choose one picture and 120 times its partner, nothing coming of either, people later took the first a little more often: .22 in log odds by GY11's count, .012 to .43 by the printed interval (Nebe 2024 [P]). *Here* .22 asks for H ≥ .85, which is a lot of wariness in front of two pictures; the lower end asks for .05. **I expect the form to give less than was found.** A count of votes gives ln 4 = 1.39, six times too much.

**The sign may turn.** If she lacks much and life has lately been easing her (M below 0 on balance), the unknown looks lighter and she takes the new. *Found:* a glad mood removed the liking for familiar things that a sad mood left standing, also in the smiling muscle (de Vries 2010 [A]). In Nebe the effect differed far more between people (.97) than it measured on average (.14). *Against me:* there the more anxious or strained people did not show stronger habits in the tasks; such links as there were went up to −.14 and −.23.

**When she lacks nothing,** no deed can give her anything, for all gains end at the floor. Then only εH tells deeds apart, and with H = .4 the well known goes before the untried by 1 to e^{−.4} = .67, that is **.60 to .40.** *Full and content, she does what she has always done, and it is for nothing.*

## 2. State, trained, lived, inborn; the numbers

**State:** x, what she is doing, the present moment. **Lived:** the moments and what has become of her since each; so p, ε, M and H. **Trained:** the maps to q and k, r, d within the hour. **Inborn:** α, δ, the course of each need.

| Number | From where |
|---|---|
| p, ε, M, H | lived; none is stored, all are read off line (2) |
| How strong a habit is, how it levels off, what a mood does to it | no number of its own |
| Maps q, k, with their level against the 1; r; d within an hour | trained |
| d for days | **blank;** the page puts 1 |
| Felt twice as strongly counts twice; width of q | **chosen: one number, one size,** both taken over |
| ½ | a unit |
| Sizes of 24 needs, paces of 24 aftermaths, 11 entries of α, δ | **blank,** taken over |

**I add none.** Taken over: one chosen number, one chosen size, four chosen forms, about sixty blanks. Answer one is the rare result that needs no size: zero is zero in every unit. Answer two needs H, and with it the blank sizes.

## 3. Training

As on the page: foretell the next look and turn of filmed people (Seamless Interaction) who have needs, their lacks unseen and summed over. Everything is differentiable, V included.

**A consequence for training (mine).** What a filmed person's beginning tells about their lack shrinks with 1 − p, and what can be learned from it with (1 − p)². *What people do most regularly tells nothing about what they need.* Their needs show where they choose between two things, where they are interrupted, and where a place is new to them. Whoever weighs all turns alike learns wishes mostly from turns that hold none.

**The recordings can teach** which moments are alike, how readily people turn, and perhaps the level of the 1: how much an unknown thing is answered by how things are in general. **They cannot teach** habit. That would take the same person in the same place, once in want and once not, over weeks. Her habits she must live. The habits of mankind she has from r.

## 4. What comes out by itself

### a. She calls them, and they do not want it

Every evening at eight they sit down with a book. She calls, they look up, and that takes .5 off her want of company. By now she does it nine evenings in ten.

1. **She calls without wanting anything.** With company lacking by 1, Φ = .1 · .5 = .05, so 1.03 r. When she has had plenty of company: r. *She disturbs them almost as readily on the evenings when she needs nothing.*
2. **They no longer like it, but look as friendly as ever.** Then "here" has not changed, and calling is what one does here. Take p = 1 and the page's values: calling stood at −1.0, letting be at −.3; after ten refusals calling stands at +.15. Since *now* holds whatever calling holds, the readiness to call is r before and after. What changes is letting be: Φ from −1.0 + .3 = −.7 to .15 + .3 = .45, readiness from .70 r to 1.25 r. Calling's share at this turn falls from 1/1.70 = .59 to 1/2.25 = **.44.** *The refusals do not hold her back from calling. They make her readier for something else.* If nothing else is to be done there, she goes on calling.
3. **Their face closes.** Now it is another place, one in which she has not always called. V(now) loses the good that was in it, and calling must again promise something: with half the old good carried over by likeness, Φ = .25 if she lacks company, 0 if she does not. **A changed face does not stop the habit. It turns it back into a question,** and what she lacks tonight has its say again. From there the page's sum runs its course: .67, .54, .49 … .39 after ten.

*She must first have lived* many evenings on which they looked up, and then some on which they did not.

*Put in:* that a look feeds and a refusal weighs. *Not put in:* the calling without a want, that refusals work through what else there is to do, that a face can wake a habit. **Someone who says no with a friendly face is heard late.** I had not expected that.

### b. The wanting goes, the missing stays

Supper again, worth 2. Setting out feels like (1 − p) · 2. If the door is locked, *now* falls from p · 2 to 0, and that is felt too.

| p | Felt on setting out | Felt when it cannot be had |
|---|---|---|
| 0 | 2 | 0 |
| .5 | 1 | 1 |
| .9 | .2 | 1.8 |
| 1 | 0 | **2** |

**(1 − p)G + pG = G.** *(mine)* What leaves the wanting goes into the missing, and the sum stays. The first time she wants it and hardly misses it; after years she does not want it and would miss it sorely. Nothing here speaks of loss.

*The same without a door:* it is seven, and she still sits there. That has rarely happened, so V(now) goes back toward M, Φ rises toward 2, and **the wanting comes back when the habit is late.**

*In people:* while doing what they did almost daily in the same setting, people thought of other things and felt less strained (Wood, Quinn and Kashy 2002 [A]). *Only half of my claim:* the missing I found measured nowhere. *Put in:* nothing beyond the lines, but the foreseen joy that is not felt is the page's known fault seen from its other side.

### c. In a new place she asks again

They move house. Nowhere has she always done anything. Every p falls, every start is weighed anew by what she lacks, and the unknown weighs H for everything alike. For some weeks she is more easily changed, wants more, and is more easily put off. Then the shares fill up again.

*Found:* when an office moved, the old way of travelling was weaker after one week and still partly there after four, the new one not complete (R16.8 [F]); students who changed university kept a habit only if its setting stayed (R16.6 [F]). *Put in:* that likeness of place counts in q. *Not put in:* that breaking a habit gives back a want.

## 5. What comes out wrong

1. **A habit does not start sooner; it starts later.** Its readiness falls from 2.72 r to r. In people practice makes a deed quick, and habits show precisely in haste: people who had practised for four days and then learned the opposite did the old thing when they had only 300 to 600 ms (Hardwick 2019 [A]). My lines know no haste. She slips as often with a minute to think as with none. **This is half of what people mean by habit, and it is missing.** Only r could hold it, and r does not learn. I add nothing.
2. **One missed day costs about ten times too much.** After forty evenings kept the good ones weigh √81 − 1 = 8.0 (next section); one that fails is strongly felt and weighs .89, so p drops from 1 to .90. In people one missed day cost .29 points on a scale of 42, not significantly (Lally 2010 [P]). *The cause is the weight by feeling:* habits are not felt, so they hardly weigh. Equal weights without age give 1/41 = .02; but then one burnt hand among a thousand harmless times counts nothing. **To HE2:** an unfelt moment must weigh clearly more than nothing, and a terrible one more than a thousandth. And age: with equal weights and d = 1 yesterday alone holds 1/4.3 = .23 of forty days. That speaks for a much smaller d over days.
3. **"Nothing came of it" is hardly ever true here.** Everything that followed is credited. In the long run an empty deed holds a sample of her life, much like M, and the small gain of answer two melts away. It is safest in dull hours like Nebe's. *To HE5.*
4. **Where nothing else can be done, a deed done always is not slowed by failing.** See 4a. The fault "doing by habit alone" is gone from choosing and has a remnant in beginning.
5. **"A thousand times" as such does nothing.** In rats the amount of training counts (as reported in Pool). Someone who does two good things in turn for thirty years wants each like on the first day. I am not sure that this is wrong.

## 6. How she is changed by living

Only moments are added, and what became of her since goes on changing. For habit, three things follow.

- **It levels off by itself.** Let a deed bring the same each time, M be 0, and the rest of her life leak in with weight A. Each time she feels the gap A/(A + W), and by the page's weight that is what the time adds to W. So (A + W)² = A² + 2An. ∎ Steep at first, then flatter, without a ceiling having been set. *Rests on* Lally: early repetitions add more than later ones; the median is 66 days, 39 of 82 people fitted the curve well. The shape I can claim, not the days.
- **An old habit is given up slowly, but not in proportion to its age.** Let the good stop. Then each vain try adds what is still hoped for, and the hope is halved after 3(A + W)²/(2W) tries. With A = 1: after 10 good times 3 · 21/(2 · 3.58) = **8.8,** after 100 3 · 201/(2 · 13.2) = **23,** after 1,000 3 · 2001/(2 · 43.7) = **69.** A hundred times as much practice holds eight times as long. *(Mine; age left out, A and M held still.)* **This also corrects the page:** a hundred steady evenings do not weigh 1 there. With the leak they weigh 13.2, because what is foreseen is never foreseen quite. *How large A is, compared with a felt moment, is lived and unknown.*
- **It hangs on the place** (4c), and nothing is erased: back in the old place the old moments are the likest again. A review says the same of people (Wood and Rünger 2016 [F]).

*No study shows any of this for calling someone, for a look or for a smile.* The step from health habits and levers to those is an analogy.

## 7. Nearest relatives

- **Keramati, Dezfouli and Piray 2011 [P]** is the nearest model. It too explains why a choice keeps the question open: there are two systems, a quick one that has stored values and a slow one that knows today's worth, and the slow one is asked only when its answer may gain more than the lost time costs. *Different here:* no second system, no cost of thinking, no referee. The question goes because its answer is already in the now. *Theirs is better at one thing:* it has time in it, and explains quicker answers.
- **Habits without values** (Miller, Shenhav and Ludvig 2019 [A]): habit is a strength that grows with doing, whatever comes of it. That is the counting of votes this row was to avoid. It gets repetition easily, and by its nature lets a failing deed grow.
- **Advantage learning.** Φ is, in that language, what a deed is worth above what the place is worth. That this goes to nothing as the choice becomes certain is known there, and I believe Dayan and Balleine (2002) linked it to habit. *I could not open it; if so, the core of answer one is theirs.* New would then be that it falls out of kept moments whose aftermath grows, need by need with a floor, that it holds for every lack, and that the missing grows by what the wanting loses.
- **Bouton 2021 [A]:** a deed becomes habit as what it brings is well foretold; surprise and a new place bring the question back. *Nearest in thought,* and found in rats. 4a.3 and 4c say the same.
- **Attention** would give answer two, if its keys leak, but not answer one: there a value is fixed when written, and "sitting here at six" would never come to hold the supper. **A state-space model** can hold a habit only as a strength in its state. **A memory network** or Neural Episodic Control (through GY10) stores a worth per deed. It has no worth of the *now* that fills up with what she always does.

## 8. To the last, and most in doubt

**Defended to the last:** *habit is not a force. It is the good of a deed having moved into the moment before it.* This needs no line, no sign and no number, holds for every size of every need, and says of itself when it breaks: another place, another face, a second good thing to do, a locked door. **If a later form keeps a separate strength for habit, it has habit twice.**

**Doubted most:** whether this is the habit people mean. I get a deed that no longer asks, is not felt and is missed. I do not get one that is quick, slips out in haste and runs by itself. Second: answer two. It has the right smallness and a sign that can turn, but it leans on H, on sizes nobody has, and on an emptiness that line (2) hardly allows.

*To the row's question:* the second half comes out, by a proof and without any count, for beginning and not for choosing. The first half comes out small, and only as far as she is wary of what she does not know.

## Sources

**Opened, each in part:** Pool 2022, 10.1101/lm.053413.121 (first result, discussion). de Wit 2018, 10.1037/xge0000402 (abstract, parts of the discussion). Keramati 2011, 10.1371/journal.pcbi.1002055 (abstract, model, results on training and choice). Nebe 2024, 10.1525/collabra.92949 (unrewarded task, box 4, the paragraph on anxiety; not the tables behind it). Lally 2010, 10.1002/ejsp.674 (missed days, discussion). *The last two from copies of earlier readers.*

**Abstract only:** Kosaki and Dickinson 2010, 10.1037/a0016887. Hardwick 2019, 10.1038/s41562-019-0725-0. de Vries 2010, 10.1177/0956797609359878. Wood 2002, 10.1037/0022-3514.83.6.1281. Bouton 2021, 10.3758/s13420-021-00488-z. Miller 2019, 10.1037/rev0000120.

**Not opened:** Dayan and Balleine 2002, 10.1016/S0896-6273(02)00963-7. *What I say of it is from memory.*

**Sites:** none refused. Europe PMC's service gave server errors: twice for Bouton's full text, and later for three searches. The one address I guessed at gatsby.ucl.ac.uk for Dayan and Balleine does not exist.

**Not checked:** likeness is taken as all or nothing in every sum; age is left out of all but one; how large A and H are in a life; whether p, a share weighted by feeling, comes near 1 in an ordinary day.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
