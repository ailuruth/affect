# HE9. The sizes

*"They" is the person she lives with. Values in sums are made up unless a source stands beside them. "Mine" marks my inference.*

## 1. The idea

*How bad is it? As bad as it is seldom. She has no scale on which hunger, a slight and an empty evening could be weighed against each other, but she has lived, and of each she knows how much of her life was at least that bad. A lack that is there every evening weighs little; one she has known for an hour in all her days weighs a great deal.*

### Why nobody ever found the sizes

A size is needed at one place only: where needs are **added**. x₁ + x₂ asks how many hungers make one slight. GY6 saw that no life can answer this: make her thirst twice as heavy, and nothing she lives tells her that it was wrong. I draw the other conclusion. If nothing could show a size to be wrong, there is nothing there to find. *So the line should be written so that it does not ask.*

What each need does tell by itself is order: this evening was worse than that one. Order gives a share: *how much of my life was at least this bad?* A share has no unit. It is the same whether thirst is counted in millilitres or in hours.

How do shares of different needs go together? One demand suffices: two lacks that have nothing to do with each other should weigh together what they weigh apart. The share of a life in which both were at least so bad is then the product, so the weight f must satisfy f(P₁P₂) = f(P₁) + f(P₂). Only the logarithm does that. **The weight of a lack is −ln P.**

### The lines

$$
\textbf{(1) living}\qquad x\leftarrow\alpha(y)\odot x+\delta(y)
$$

$$
\textbf{(2) recalling}\qquad W(q)=\sum_i\operatorname{softmax}_i\!\big(q\cdot k_i-d\ln\text{age}_i\big)\,\Big\langle \mathbf 1\!\cdot\ln P\big(x+x_t-x_i\big)\Big\rangle_{t>i}
$$

$$
\textbf{(3) feeling and doing}\qquad \text{speed}(s\to s')=r_{ss'}\,\exp\beta\underbrace{\big(W(q_{s'})-W(q_s)\big)}_{\Phi}
$$

| Sign | Meaning |
|---|---|
| **x** | her lacks, one per need, each in whatever unit it comes in |
| **y; α, δ** | what reaches her, passing time included; what that does to each need at first touch |
| **P(z)** | for each need: the share of her life, older time counting less by the same d, in which she lacked it at least as much as z, this moment counted in |
| **i; x_i; x_t − x_i** | a lived moment, from one turn to the next; her lacks when it began; how she has stood since, against then |
| **⟨ ⟩_{t>i}** | mean over all the time since, each doubling of it counting the same |
| **q; q_s; k_i** | how things stand: both faces, what is there, ln P(x), what she last felt; the same with her doing s; how things stood at i, with what she did. Two trained maps |
| **W** | how ordinary her lot looks from here: 0 is "never better", far below 0 is "hardly ever so bad" |
| **Φ** | how much more ordinary or lighter things look after a step than before it, taken by her or befallen her (then each side with its own x) |
| **r; d; β** | how readily people turn from s to s′; how fast age tells; how strongly what may come moves people |

Against GY-the-page: the thought stands. *A moment keeps what has become of her since,* and it is laid on what she lacks today. New is only what the result is held against: her own life in place of a table.

### Three things that follow by algebra

**The sizes are gone.** Multiply a need by any c > 0: its δ, x, x_t, x_i and the whole record grow by c, and P(cz) in the new record is P(z) in the old. q reads P and not x. No speed and no Φ changes. ∎

**So is the floor.** Below enough, P = 1 and ln P = 0. "Nothing below enough" need not be said.

**Every need has the same say in a whole life, and a very unequal one in any hour.** Let a need be lacking for the share p of her life. While it is, P runs evenly over all values from 0 to p (that is what a share means). So its mean weight over the whole life is

> ∫₀ᵖ −ln u du = [u − u ln u]₀ᵖ = **p(1 + ln 1/p)**, and while the lack lasts it weighs on average **1 + ln 1/p**.

| Lacking this share of life | Mean weight while it lasts | Over the whole life |
|---|---|---|
| all of it, now more, now less | 1 | 1 |
| .3 | 2.2 | .66 |
| .1 | 3.3 | .33 |
| .015 | 5.2 | .08 |
| .001 | 7.9 | .008 |

The fourth row is not invented. Beeper studies found people ignored or shut out "two to three times per week on average" (Büttner 2025, abstract). If each presses for an hour (mine), that is 2.5/168 = .015. **A slight then weighs about five times an average moment of a need that is always there. Nobody has set a size; somebody has counted.**

### Roads I closed

- *Weigh by how long one is in want.* It has a common unit, time, but a minute of terrible pain counts as a minute.
- *Compare ratios* (ln of the lack). Free of size too, but halving an itch then counts like halving an agony.
- *The worst she has known as yardstick.* One terrible day would shrink everything after it.
- *What a lack drags along with it.* Loneliness spoils sleep. This needs no line: W adds over all needs since the moment.

## 2. State, trained, lived, inborn; all numbers

**State:** x. **Lived:** the record of x with its keys; P is read off it. **Trained:** the maps, r, β, d. **Inborn:** what feeds and what hurts, and how each need runs (evidence/04).

| Number on the page | Here |
|---|---|
| Size of each of 33 needs, 24 without origin | **gone, by algebra** |
| Pace at which each aftermath fades, 24 without origin | **gone.** A lack comes back at its own pace in line (1) already, so x_t − x_i dies down by itself. What is left is one form for all: each doubling the same |
| α, δ: 66 entries, 11 open | stay. δ now counts only *within* a need: how much sitting beside her does against talking with her (.25 to .75, N13). Between needs it says nothing any more. *How many such ratios are blank I did not count; nor did the page* |
| ½ | **was a unit, is now a number: β.** This is the honest price. Once the lacks have a unit of their own, how strongly they move her is a fact. One number for all needs, trained |
| d | trained within an hour; **for days blank, 1.** It carries more than before: how fast she gets used to things hangs on it too |
| Width of q | chosen size, 1 |
| The fixed 1; "felt twice as strongly counts twice" | gone. Where q tells nothing apart, W is what has lately become of her, by age alone: mood, as on the page |
| r | trained |

**Chosen: no number, one size, four forms** (each need counts for itself; every doubling of time alike; age by a power; the present moment counted in P, which keeps P above 0). **Blank: about twelve, where there were about sixty.**

*What a wrong pace costs.* Paces are left in α, and some are open. A size wrong by six is wrong by six. A pace wrong by six moves P by six, and so a weight by at most ln 6 = 1.8. Section 4a shows it.

**Do all 24 lose their size honestly?** By the lines, all. By what is known of people, not all: see 5.1.

## 3. Training

**On** Seamless Interaction and the like. **Goal:** foretell each one's next look and next turn, scored by its likelihood. Nothing else. All of it is smooth enough: between two turns a lack runs through all values between, so P has a slope almost everywhere.

**The lacks of filmed people.** Nobody sees them, and they must be summed over. In lacks one would have to invent how large they are in strangers. *In shares one does not:* taken at a random moment of a life, P is spread evenly from 0 to p, or is 1, by its very meaning. Only p is needed, how much of the time people lack this at all, and that can be **counted**. Beepers have done so for wishes: people report one at about half of the signals; of these 29 % are for food, 11 % for sleep, 7 % for company (Hofmann, chapter with the German figures). *For how many of the 33 such counts exist I did not look up. A wish is not yet a lack, and a film studio is not a random moment.*

**What an hour of talk teaches:** likeness, r, β, d within the hour. **What not:** days, bodies, d over weeks, r for errands. P comes from no training: it is her life.

**From others to herself.** Nothing of the filmed people's P goes over into her. She begins with an empty record.

## 4. What comes out by itself

### a. She wants another round, they do not

*Set by me:* a fifth of her life was at least as poor in play as tonight, ln .2 = −1.61. Three times she pressed and they gave in; what has become of her since then, laid on tonight, comes to ln .5 = −.69. Letting be comes to ln .25 = −1.39. A hard face hurts for an hour; looked at from a minute to a day later, that is ln 60/ln 1440 = .56 of the doublings. She has lived 100 days, 2,400 hours, one hour of them so hurt. Ages are taken alike, β = ½.

After the first refusal she has had 2 such hours: P = 2/2400, −ln P = 7.09, times .56 = 3.99. That moment comes to −1.61 − 3.99 = −5.60, and

> W(press) = (3 · (−.69) − 5.60)/4 = −1.92, Φ = −1.92 + 1.39 = −.53, share .59/1.59 = .37.

| Refusals | Weight of one hard hour | W(press) | Share of pressing |
|---|---|---|---|
| 0 | | −.69 | .67 |
| 1 | 7.09 | −1.92 | **.37** |
| 2 | 6.68 | −2.56 | .24 |
| **10** | 5.39 | −3.73 | **.09** |
| 10, never gave in | 5.39 | −4.64 | .04 |

- **Ten refusals make her press less.** That comes from the page: the deed stands in the question and the answer is a mean.
- **How far apart the ends lie no longer hangs on sizes.** On the page, halving them turned .67 and .29 into .59 and .39. Here it changes nothing.
- *With a wrong pace:* let the hurt last ten minutes, not an hour. Then P after ten refusals is 1.83/2400, −ln P = 7.18, times ln 10/ln 1440 = .32 gives 2.27; W = (−2.07 − 38.8)/13 = −3.14; share .15 in place of .09. Six times wrong, and she still draws back.
- **She does not always listen.** A lack she has known in only a hundredth of her life: giving in leaves .05 (−3.00), a refusal −4.61 − 3.99 = −8.60, letting be −4.38. After one refusal W(press) = (−9.00 − 8.60)/4 = −4.40, and the share is **.50**, not .37.
- **Not put in, and new:** *a no weighs by how seldom it comes.* The first hard hour weighs 7.1, the tenth 5.4, and old ones are weighed anew with it. Someone who is hardly ever hard is heard at once; someone who is hard every day has to say it often.

*What I put in:* that a hard face touches "being valued", that it lasts an hour, what letting be leads to. *What I did not:* how heavy any of it is.

### b. Bad weighs more than good, except when things are bad

No line says so. From the middle of her life (P = .5), the best that can come is ln 1 − ln .5 = **.69.** Down to the worst tenth it is ln .1 − ln .5 = **−1.61,** to the worst hundredth **−3.91.** Even a like step of a quarter of her life weighs .41 upward and .69 downward: 1.7 to 1.

In a bad time it turns round. From P = .05, back to the middle is ln(.5/.05) = **2.30,** more than three times the best an ordinary day can give.

*Held against what is found (I knew most of it before):*
- Spouses are moved more by what the other does in heavier times than in lighter ones (R06.4).
- People shut out twice in a week felt an inclusion more than others, while the hurt of the third exclusion was the same as that of the first (R30.9). Both fit: three more among some 130 a year change ln P by almost nothing.

*How far only put in?* The curve comes from the demand that needs may be added, not from a wish to have bad weigh more. That losses loom larger because of what one compares with is a known result of decision by sampling, not mine.

### c. A hundred steady evenings, then none

Let the empty evenings lie beyond anything she knew, and stay so. After a time t of them in a life that lasted T before, the share is (t/(T + t))^{1−d}, so the weight is **(1 − d) ln((T + t)/t).**

| (1 − d) taken as 1; for d = ½ halve all | First evening, 5 hours | After a month | After a year |
|---|---|---|---|
| after 100 days | 6.2 | 1.5 | .2 |
| after ten years | 9.8 | 4.8 | 2.4 |

- **Steady kindness has a weight after all: it is what its first absence weighs.** On the page a hundred like evenings counted once. Here each of them makes the missing one rarer. And as recall no longer weighs by what was felt, the hundred evenings also stand as a hundred in what she hopes for.
- **The longer it was good, the longer it is missed,** in proportion.
- **It wears off along a logarithm.** So did the return after great events in the pooled panels (R22.1). *The logarithm of t there and here is the same; the two rates I did not compare.*

*Put in:* the two forms. *Not put in:* any pace of getting used to things. *Not there:* that it was *this* person. Whoever sits down ends it.

## 5. What comes out wrong

1. **The worst itch of a year weighs as much as the worst pain of a year.** This is the heart of the matter: seldom is not the same as bad. What a pain drags along (sleep, moving, safety) makes some difference, and it is over later, but that does not save the line. People seem to have both: with pain, one part of the brain followed its rank among the others, *another its strength as such* (Winston 2014, abstract). When people judged made-up events as one person's life, about .71 went by rank and the rest by place in the range (Smith 1989). **Needs whose worst is never very bad, such as itch, dirt, beauty and the new, would need a size after all, and I have none.**
2. **What is always there and never changes weighs nothing.** P goes to 1. Someone cruel to her every hour in the same way would in the end be no reason to leave. A lack that has come to stay but goes up and down keeps the mean weight 1, against .33 when it filled a tenth of her days; that is half right, since a disability weighs −.70 SD at first and −.36 in the long run (R22.2). For a dead level it is false.
3. **Hurting them gets lighter the more often she does it.** The same algebra as in 4a, from the other side.
4. **Nothing can matter to her more than to others by nature.** Two with the same life weigh alike. Nor can one need become her life: over the whole of it none weighs more than 1. No passion, no calling.
5. **She only ever gets steadier,** never rawer. After repeated spells of depression young people were moved more by the same strain (R05.5), and a second unemployment is worse than the first (R22.14).
6. **Her first day is lukewarm.** After an hour of one-minute moments the worst weighs ln 60 = 4.1; after a year, ln 525,600 = 13.2. A newborn cries with its whole force.
7. **Left as they were:** what is wholly foreseen is not felt; everything that came before supper gets credit for supper; nobody is irreplaceable; nothing comes to mind that nothing recalls.

*The six faults:* 1 no, failure counts against. 2 half: one row per turn, not per second, but a talkative evening still lays down more rows than one that mattered. 3 no, −ln P has a sign. 4 no, only what was lived is in the record. 5 no. 6 mostly gone.

## 6. How living changes her

Two things change: which moments can come to mind, and **what counts as bad.** The second is the one this row adds. Each hard time makes the next one more ordinary, and at the same time raises the share p of life in which something is lacking.

> The next blow weighs less (−ln P falls), and the usual burden rises (p(1 + ln 1/p) grows with p, its slope being ln 1/p > 0).

*Lighter blows on a heavier life:* I had not looked for that. It is what 13 years of 2,069 older adults show within persons. Each earlier bad event took .06 SD off what new ones did, and each raised the standing low mood by .12 SD (Kok 2021, R05.2). **Direction yes, size no:** from 2.5 to 6.8 earlier events ln P moves by ln(6.8/2.5) = 1.0, a fifth of a weight of 5, where they found more than half; and a ceiling of the scale may explain theirs.

*That seldom things count for more also shows in learning.* Mice learned that a tone means sugar in 8.8 tries when these came ten minutes apart, in 94 when one minute apart, and it was in proportion for shocks too. At an hour apart it no longer was (Burke 2026). *It supports the direction only: theirs is learning per try, mine is weight.*

*Home:* her usual burden is the sum of p(1 + ln 1/p) over her needs. It hangs on **how much of the time** she lacks something, not on how sorely. Where home lies nobody has to say.

## 7. Nearest relatives

- **Decision by sampling** (Stewart 2006, abstract; Noguchi and Stewart 2018, part) is the parent: "there are no underlying psychoeconomic scales", a thing's worth is its rank among remembered ones. *Different:* there things on offer are ranked on price or chance; here the state of her own needs, as it stands since a moment. There ranks are tallied; here the log makes needs that know nothing of each other addable.
- **Range-frequency theory** (Smith 1989, model and part of the discussion) saw one of my results from its other side: judged by rank alone, every life comes out equally happy on average. *It differs here because "enough" is a tie:* time without lack counts 0, so a life seldom in want is lighter. Its mixture of rank and range fits people better than my pure rank.
- **Homeostatic learning** (Keramati and Gutkin 2014; from our files) sums powers of lacks, which needs every lack in a common unit. **One learner per need** (Dulberg 2023, part) adds up the answers of several, for four needs built alike, so the question of size does not come up there.
- **What people do with pain.** What they paid to be rid of it hung on the pains just before: "the absence of a stable valuation metric" (Vlaev 2009, abstract). *The missing table is missing in people too.*
- **Attention:** a value is stored and read. Here it is worked out at reading, from today's lack against a whole life. **State-space models:** line (1) is one; it keeps no distribution. **Memory networks and Neural Episodic Control** (from GY1's reading) store what an answer was worth. Here the same evening is worth something else ten years on, though nobody has touched it.

## 8. To the last, and in doubt

**I would defend to the last** that the sizes were not missing but wrongly asked for. A line that adds up lacks demands a table nobody can fill; a line that asks "how seldom?" demands a count. Even whoever finds rank too poor should keep that test: *change the unit of one need, and nothing may change.*

**I doubt most** that seldom is bad enough. −ln P is right for how *unusual* a time is, and I have let it stand for how *hard* it is. In between lies something people are born with, and 5.1 says for which needs it would be missed. The next best step I see is not a table of 33 but the one question: *of those few needs, which can never become really bad?*

## Sources

**Opened by me, in part, from copies earlier readers had fetched:** Burke 2026, 10.1038/s41593-026-02206-2 (introduction, first results); Smith, Diener and Wedell 1989, Journal of Personality and Social Psychology 56, 317 (abstract, model, part of results and discussion); Hofmann, Kotabe, Vohs and Baumeister, "Desire and desire regulation" (book chapter, the frequencies); Noguchi and Stewart 2018, 10.1037/rev0000102 (passages on rank and loss); Dulberg 2023, 10.1073/pnas.2221180120 (passages on adding up; from the stored copy, the site was not asked). **Abstract only:** Büttner 2025, 10.1037/pspi0000471; Winston 2014, 10.1523/jneurosci.1706-14.2014; Vlaev 2009, 10.1111/j.1467-9280.2009.02304.x; Stewart 2006, 10.1016/j.cogpsych.2005.10.003. **From evidence/ only:** R05, R06, R22, R30, N13. No paper was read whole.

**Sites:** none refused. Europe PMC's service answered twice with error 500 for the full text of Winston, and twice for Vlaev; neither was opened beyond the abstract.

**Working rules, where I slipped:** once two requests to that service stood in one command, with a pause between; and seven logarithms of sections 1 and 4a were checked in one calculator call instead of one by one.

**Not checked:** whether β and r can be told apart from talk; what d over days does to 4c; how many needs have been counted by beepers; whether anybody has already used −ln of a share as common coin between needs. I did not find it, and I did not look far.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
