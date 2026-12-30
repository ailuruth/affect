# HE2. What a moment weighs

*Designer HE2, 2026-12-29. [P] = opened by me, read in part; [A] = abstract only; [F] = through our own readings. "Mine" = my inference. "They" is the person she lives with. Values in sums are made up, to follow the lines, unless a source stands beside them.*

## 1. The idea

*A moment weighs as much as it did to her, and on top of that as much as she felt at it. The hundredth good evening is hardly felt, since she saw it coming, but it lifted from her what the first one lifted, and so it counts. What she feels tells her what is new; what she keeps is what happened.*

The page weighs a moment by what was felt. That is surprise, and a faithful person surprises nobody. But a foreseen evening is two movements that cancel in feeling: a lack goes, and the hope of its going is used up. **Feeling is what is left after they cancel. The body keeps no such account:** the lack did go.

### The lines

(1) and (3) are the page's. (2) is changed in one place.

$$
\textbf{(1) living}\qquad x\leftarrow\alpha(y)\odot x+\delta(y)
$$

$$
\textbf{(2) recalling}\qquad V(q)=\sum_i\operatorname{softmax}_i\!\Big(\ln\big(\lVert x_{i+1}-x_i\rVert_1+|\Phi_i|\big)-d\ln\text{age}_i+\ln(1+e^{\,q\cdot k_i})\Big)\,\big\langle x_t-x_i\big\rangle_{t>i}
$$

$$
\textbf{(3) feeling and doing}\qquad \text{speed}(s\to s')=r_{ss'}\,\exp\tfrac12\underbrace{\Big(\mathbf 1\!\cdot\![x+V(q_s)]_+-\mathbf 1\!\cdot\![x+V(q_{s'})]_+\Big)}_{\Phi}
$$

| Sign | Meaning |
|---|---|
| **x** | her lacks, one per need, each in the size at which it weighs; 0 is enough |
| **y; α, δ** | what reaches her, passing time included; what that does to each need at first touch |
| **i; x_i; age_i** | a lived moment, from one turn (hers or theirs) to the next; her lacks when it began; how long ago |
| **‖x_{i+1} − x_i‖₁** | **what the moment did to her:** how far each lack moved from its beginning to its end, up or down, all added |
| **⟨x_t − x_i⟩_{t>i}** | what has become of her since: how her lacks have stood against how they stood then; later counts less, for each need at its own pace; it goes on changing |
| **q; q_s; k_i** | how things stand (both faces, what is there, x, what she last felt); the same with her doing s; how things stood at i, with what she did |
| **V(q)** | what she expects to become of each lack |
| **Φ; Φ_i** | how much lighter things look after a step than before it. When it has happened, it is **what she feels**; Φ_i is moment i's, as it was felt |
| **r; d** | how readily people turn from s to s′; how fast age tells |

Below, w_i is the bracket after the first ln: *what it did plus what was felt.*

### Why not another weight

Four ways to weigh, put to the same three questions. *First:* evenings that each ease .5; an empty one adds .15 and, by the clock alone, moves her .14. *Second:* the page's three give-ins at −1, then refusals at +.6. *Third:* someone who came every time against someone who came every second time, both then gone; empty evenings here move nothing. Ages and mood are left out.

| A moment weighs | Hope half gone after a hundred steady evenings | Pressing, after ten refusals (from −1; never gave in: +.6) | The unsteady one is hoped for how many times as long | A dull hour cut into sixty moments |
|---|---|---|---|---|
| **what was felt** (the page) | the first empty evening | +.15 | **100** | counts once |
| **1 each** | 62 evenings | +.23 | 1 | **counts sixty times** |
| **what it did** | 223 | +.07 | *never given up, either of them* | counts once |
| **both, as in (2)** | **50** | **+.22** | **1.5** | counts once |
| *Rats, a sign followed by food every second time* | | | *about 2 (Chan and Harris 2019 [A])* | |

*The +.15 is as printed there, where all three give-ins were felt in full. By the page's own rule only the first was.*

Two things in it I had not expected.

- **Counting does well.** "Number makes ten refusals nothing" holds for votes that are summed, not for a mean. What it lacks is an answer to *what one moment is*: whoever cuts time finer gives the dull hour more say. What a moment did to her needs no such answer. Where a lack moves one way through a, b, c, then |x_c − x_a| = |x_b − x_a| + |x_c − x_b|: **cut it as you like, the weight is the same.**
- **What it did is not enough by itself.** What fails to come does nothing to her body. She would wait for ever. It takes the feeling, the hope that fell, to make an absence weigh.

*So the two are not a compromise. One lets what is faithful count, the other lets what is missing count.*

## 2. State, trained, lived, inborn; the numbers

**State:** x, her reading of both faces, what she last felt. **Lived:** the moments, each with x_i, what it did, what was felt, and what became of her since. **Trained:** the maps to q and k, r, d within the hour. **Inborn:** α, δ and the course of each need.

| Number | Origin |
|---|---|
| **The 1 between what it did and what was felt** | **chosen, 1.** It replaces the page's "felt twice as strongly, counts twice" |
| Width of q | **chosen, 1** (the page's) |
| d within an hour | trained |
| **d for days** | **blank.** Section 5 shows how much hangs on it |
| α, δ | inborn (evidence/04); on the page's count 11 of 66 entries open |
| Size of each need; pace at which its aftermath fades | **24 and 24 without origin** (the page's count) |
| ½ | a unit |

**Chosen: one number, one size.** Forms: the page's four, and that movements are added as amounts. *I take away no blank. And I make one sort worse:* the sizes of the needs now also say what she keeps.

**Can the 1 be bought?** Give the feeling a factor λ. For someone who comes every second time, the ratio in the table's fourth column is ½ + λ (section 4b). Rats give 2, so λ = 1.5. But they give 3 at one time in three and 5 at one in five, and with λ = 1.5 my lines give 2.1 at one in three. *One number would hit one case and miss the law. I leave the 1 and call it chosen.*

## 3. Training

**On** filmed pairs (Seamless Interaction): each person has their own x, unseen and summed over, and an own store, empty at the start. **Goal:** foretell each one's next look and turn,

$$\mathcal L=-\,\mathbb E\sum_t\ln p\,(\text{look}_{t+1},\text{turn}_{t+1}\mid\text{all before}).$$

Nothing is rewarded. The weight multiplies e^{q·k}, so it may be 0 without harm, and the gradient passes through it into the maps, α and δ where a face or voice is what reaches someone.

**It can teach** which moments are alike and how the last minutes tell on the next. **It cannot teach** what this file is about. In an hour nothing becomes steady: no lack is met a hundred times, nobody stays away. Whether people keep what was done to them or what they felt shows only over weeks. The weight therefore comes from the findings in section 6 and not from film. *That should be said wherever this line is called "learned".*

## 4. What comes out by itself

### a. She wants something and they do not

She wants another round. Three times they gave in: she felt the first, −1, in full; the second and third she foresaw. Weights 1 + 1, 1, 1: together 4, and V = −1. Letting be stands at −.3. A refusal does +.6 and is felt .6 − V, so it weighs **1.2 − V.**

| Refusals | Weight of the last | Sum of weights | V of pressing | Share of pressing, equal habit |
|---|---|---|---|---|
| 0 | | 4 | −1.00 | .67 |
| 1 | 2.20 | 6.20 | −.43 | .53 |
| 2 | 1.63 | 7.83 | −.22 | .48 |
| 5 | 1.21 | 11.75 | +.06 | .41 |
| **10** | 1.00 | 17.07 | **+.22** | **.37** |

*First row:* (−4 + 2.2 · .6)/6.2 = −.43. *Last:* 3.84/17.07 = .22; e^{−.3 − .22} = .59; .59/1.59 = .37. The floor is .29.

**Had they given in thirty times** (weights 31), ten refusals bring V only to −.40, and she still presses in **.53** of the cases. On the page those thirty would have counted as one. *Someone who has always given in cannot take it back in ten evenings.*

**A mild no.** They do not want to, stay friendly, and nothing in her is hurt. What it did is 0; it weighs only the hope it took, −V. Let G be the sum of weights and S = −V·G. The aftermath is 0, so S stays at 4 while each mild no adds S/G to G; hence G² grows by about 2S = 8 each time. After ten, G = √(16 + 80) = 9.8 and V = −.41: share **.53.** After a hundred, √816 = 28.6, V = −.14, share .46. *A mild no can take away her hope and never make her wary.* She will not listen to gentle people as soon as to sharp ones.

*Put in:* that a hard no hurts and how much, and what letting be is worth. *Not put in:* the two kinds of no, and that a long yes outlasts ten noes.

### b. Someone unsteady is hoped for more than they bring, and disappoints on balance

I did not design this. Someone comes with chance p. When they come it eases 1; when not, nothing happens. Let h be what she hopes for (h = −V). A coming does 1 and is felt 1 − h: weight 2 − h. An empty evening does 0 and is felt h: weight h. So

$$h=\frac{p(2-h)}{p(2-h)+(1-p)h}\qquad\Longrightarrow\qquad \frac{h}{1-h}=\frac{p}{1-p}\cdot\frac{2-h}{h}.$$

Since h < 1, (2 − h)/h is above 1, so **h > p for every p below 1.** ∎ She hopes for more than comes. What she feels on average is then p(1 − h) − (1 − p)h = **p − h, below 0.**

| p | 1 | ½ | ⅓ | ⅕ |
|---|---|---|---|---|
| She hopes for h | 1 | .67 | .56 | .46 |
| Felt, on average, per evening | 0 | −.17 | −.23 | −.26 |

Someone steady who brings the same on average would leave her at 0. **So it is not only how much someone gives; that it comes and goes costs by itself, evening after evening, and it does not wear off.** Among parents of a first child, swings in the support they got went with falling satisfaction, "above and beyond the effect of mean levels", in two samples (Eller 2023 [A]). *A link, and a stressful time; but the same shape.*

*How long is she hoping afterwards?* Let G be the weights and S = hG. Each empty evening adds S/G to G and nothing to S. V has halved when G has doubled: 3G₀² = 2Sn, so n = 3G₀/2h. After N evenings of the steady one G₀ = N, h = 1: **n = 1.5 N.** At p = ½, G₀ = N, h = ⅔: **2.25 N.** With the factor λ the same steps give the ratio ½ + λ. She clings to the unsteady one half as long again, measured by the share of what she began with. *Counted to a fixed level it turns round:* to fall to h = .25 takes 7.5 N for the steady, 4.6 N for the unsteady. On the page the steady one was dropped a hundred times sooner.

### c. Feeling and believing come apart

After a hundred evenings that each eased .5 (weights 50.5, V = −.50), one harsh evening: it does +.6, is felt .6 + .5 = **1.1,** weighs 1.7. V becomes (−25.25 + 1.02)/52.2 = **−.46.**

*It hurts as much as it would have after ten good evenings, and changes almost nothing.* On the page the hundred weigh .5, V jumps to (−.25 + .66)/1.6 = +.26, and one harsh evening overturns them all.

The other way: a hundred cold evenings at +.6 (weights 60.6), then a kind one, −.5. She feels 1.1, very good, and expects +.57 where it was +.60. **She is glad and does not yet believe it.** That is one line reading two different things from the same evening. *Put in:* the two parts of the weight. *Not put in:* that trust has inertia and feeling has none.

And the first evening they are missing is felt .14 + .5 = .64, **whether there were ten evenings before it or a hundred.** Only how long it goes on differs. One study fits the first half: how much a break-up lowers satisfaction did not depend on how long the couple had been together (R10.14 [F]). The second half I found nowhere.

### d. Twenty kindnesses in an evening are not twenty evenings

A lack can be met only as far as it has come back. The first visit eases .5; nineteen more, ten minutes apart, find .035/6 each (N2's rise by the hour): together .11. Twenty such visits weigh little more than one. Twenty evenings weigh twenty. In general, for whoever meets all there is, **the weight adds up to how fast the need comes back times how long they have been meeting it, however often they came.** Nothing about spacing was put in; it lies in needs that refill.

*It ends where a lack levels off.* Someone who comes so seldom that it has long stopped rising loses what lay between. *And it does not hold for hurts:* twenty noes in an evening are each a new hurt.

## 5. What comes out wrong

1. **Whoever never lets a lack arise weighs nothing.** Someone who is simply there, all day, keeps company from ever falling short. Nothing moves, nothing is felt, nothing is kept. *Coming home counts; being home does not.* This is the row's fault again, one floor down: I have saved the faithful visitor, not the faithful presence. People too take that for granted, but not wholly. Counting what flows in and out apart would mend it, and would need a part this line does not have.
2. **How long the hundred last hangs on d, which is blank for days.** With the evenings of the table and the good ones just before: d = 0, half after **50** evenings; d = ½, about **19;** d = 1, **the third.** *For d = 1, after three:* good, ½(1/4 + … + 1/103) = 1.69; empty, .55 + .30 + .26 = 1.11; V = (−.85 + .17)/2.81 = −.24. *The page's provisional 1 undoes most of what this file gains.* The weight answers half the row's question; age answers the other half, and nobody has sourced it.
3. **The rats' law does not come out.** Trials to give up went as 1/p: three times as many at one in three, five times at one in five [A]. Mine: 1.5, 1.5, 1.5. And in rats the steady one really is given up sooner, not only by share.
4. **What is strong counts twice,** in what it brought and in its weight. One blow ten times an ordinary evening weighs 5 + 5.5 = 10.5 and turns a hundred good evenings around: (−25.25 + 52.5)/61 = +.45. That may be right for a terrible thing. It is also why seldom, strong things are hoped for too much.
5. **Her mood is made mostly of meals and sleep.** They move her lacks furthest every day, so they lead in M, what she expects where she knows nothing. On the page they weighed nothing and one quarrel was the whole mood. Now it is a part, *how large a part hangs on sizes nobody has.*
6. **Flutter counts.** The cutting proof needs a lack or a feeling that moves one way. In lively talk feeling goes up and down at every turn, and each turn adds. Some of fault 2 is still there.

## 6. How she is changed by living

Moments are added, and what became of her since goes on changing in them. Nothing else changes. *What is new here is what makes a life sink in: being met again and again, even unnoticed.*

- **Both parts are found, side by side.** People learned what pictures were worth in money and were later asked which they had seen (81, 331 and 354 people). Pictures shown with a surprising outcome were remembered better, whether better or worse than expected (β = .19, .09, .11). *Separately,* the pictures that announced a high worth were remembered better, more so as the worth became known (β = .08, .09). The authors: "both unexpected outcomes and the predictive value of cues" (Rouhani and Niv 2021 [P]). *For me:* what is foreseen and good is kept too, not only what surprises. *Not the same:* it is the sign that gains there, not the foreseen outcome, by its worth and not by what it did; and it is pictures and cents.
- **It adds up by time, not by number.** Thirsty mice needed 94 pairings of a tone with a drop when these came a minute apart, 8.8 when ten minutes apart: the same time in all. When only every second tone brought a drop, 45 drops did what 94 did (Burke 2026 [P]). That is the law of 4d. **But the cause is not mine:** a drop meets no thirst, so each drop should have weighed alike in my lines. Shape agrees, reason does not. *In their data the dip at a missing drop also came long after the tone had begun to tell* (107 against 25 missing drops), as here, where absence weighs only by the hope there was.
- **Spread over weeks it stays.** Worth learned in four sittings over two weeks was kept to 87 % three weeks later, in one sitting to 30 % (R17.8 [F]; money). In my lines this follows only for things that meet a need.
- **People.** Someone paid only now and then chose the paid thing *less* while it lasted and somewhat more after it stopped; the first effect was much the larger, and over all the balance was against the unsteady where something else was good (Hochman and Erev 2013 [A]). In 4b the hope is likewise lower while it lasts and falls more slowly afterwards.
- **Against me:** how strongly people had felt about one great event did not tell how steady their memory of it stayed (R17.2 [F]).

**What I cannot settle: out-voted, or not asked?** Hochman and Erev fitted their people best by letting them recall past stretches *that had begun like the last four outcomes.* "What she last felt" stands in q. So a third empty evening running is like nothing in a hundred steady ones, and those may simply not come to mind. Say the hundred weigh 50 against 300 for the rest of her life, whose mean is 0. At a likeness e^{q·k} of 20: V = −.5 · 1000/1300 = −.38. At 2: −.5 · 100/400 = −.13. **Hope is gone within days, and nothing of the hundred is lost:** one evening like the old ones, and they all speak again. That would give the rats' order as well, and what is known of feelings that fell silent and return (R17.5 [F]). It needs maps that learned to tell such evenings apart, and film does not show them. *If it holds, the weight says how much is kept, and likeness says how soon she stops hoping.* I believe this is how it is in people, and I have not derived it.

## 7. Nearest relatives

- **Prioritized experience replay** (Schaul 2016, arXiv 1511.05952 [P], section 3) is the page's weight almost to the letter: a stored step is recalled by |δ| + ε, the size of its surprise plus "a small positive constant that prevents the edge-case of transitions not being revisited once their error is zero". **They met the page's fault and put in a number. Here what the moment did to her stands where their ε stands,** and it differs from moment to moment. They also show that recalling by surprise bends the average, and correct for it. I do not correct: 4b *is* that bend. *Different besides:* theirs decides what a network trains on; here it decides what she expects.
- **Two old theories of learning,** attention to what surprises and attention to what foretells reliably, joined in models that Rouhani and Niv fit. The sum is theirs in spirit; that its second part is a movement of needs is mine, as far as I looked.
- **Attention over a diary:** (2) is a softmax with a value column. What ordinary attention lacks: the weight is a fact about what happened to her, not a score between question and key, and the values go on changing. **State-space models** fold a hundred evenings into a fixed size and cannot let them fall silent and speak again. **Memory networks** have no weight of their own per entry. **Neural Episodic Control** (through GY10) weighs by likeness only: number, in the table above.

## 8. To the last, and most in doubt

**Defended to the last:** *what is felt and what is kept are two different things.* Any weight made of feeling alone makes faithfulness worthless, because to be faithful is to be foreseen. And whatever is counted must not depend on how time is cut.

**Doubted most:** that net movement is the right measure of "what it did". It misses whoever keeps a lack from arising (5.1), and that may be the greater part of what one person is to another. After that, d: until it has a source for days, nobody can say whether she remembers a faithful year.

**The answer to the row:** what it did plus what was felt gives both, ten refusals and a hundred evenings, with one chosen number and only if age tells slowly.

## Sources

**Opened, in part:** Rouhani and Niv 2021, 10.7554/eLife.61077 (introduction, learning and memory results; through Europe PMC's service). Burke 2026, 10.1038/s41593-026-02206-2 (first results, the part on partial reward, discussion; an earlier reader's copy). Schaul 2016, arXiv 1511.05952 (section 3).
**Abstract only:** Chan and Harris 2019, 10.1037/xan0000190 (the 2 at one in two is read off their rule; they tested one in three, one in five and two in three). Hochman and Erev 2013, 10.3758/s13423-013-0432-1. Eller 2023, 10.1037/pspi0000408. Also seen, and against a simple count: a 2026 paper from Harris's group, 10.1037/xan0000428, finds that rats cling only where they could not foretell *when* food would come.
**From evidence/ only:** N2, R10.14, R17.2, R17.5, R17.8. From the brief's round: the page, GY1, GY6, GY10, critics CCGY3 and CCGY5.

**Sites:** none refused. Europe PMC's service gave a server error twice for Eller's full text and a web page in place of 10.1037/xan0000354, which I did not use.

**Not checked:** sums with ages, mood and leak together; the 50 in the table rests on Simpson's rule by hand over three points, the 19 on a rough mean weight. No study was found that follows what steady against unsteady kindness from *one known person* leaves behind once it stops.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
