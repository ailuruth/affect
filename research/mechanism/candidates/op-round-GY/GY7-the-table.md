# GY7. The table

Designer GY7, round GY, 2026-12-29. Design only. [P] = read in part by me; [A] = abstract only; [F] = through our own files. I read no paper whole. *Mine* = my inference. Simple values in the examples are mine and stand for nothing found.

## 1. The idea

*A newborn is moved by very little: a gentle voice, being answered, a harsh sound, something new, and what its body feels. Everything else, a smile, a word, a footstep on the stairs, means to her what came after it when it came before. So nobody writes the page: she reads it off her life, each time she looks.*

$$
\textbf{(1) living}\qquad x\;\leftarrow\;\alpha\odot x+\delta ,\qquad (\alpha,\delta)=\text{what touches her now}
$$

$$
\textbf{(2) meaning}\qquad c(o)\;=\;\operatorname{softmax}\!\Big(\frac{q(o)K^{\top}}{\sqrt d}\Big)\big[\,(\alpha-1)\odot x+\delta\;+\;\alpha\odot c(o^{+})\,\big]
$$

$$
\textbf{(3) doing}\qquad s\;\sim\;\operatorname{softmax}\big(\ln\pi(s\,|\,o)-\|x+c(o,s)\|^2_{g}\big)
$$

| Sign | Meaning |
|---|---|
| **x** | her lacks, one row per need, 0 enough, 1 the worst people report |
| **o; s** | this moment as she reads it, what she does in it included; a deed (waiting is one) |
| **α, δ** | the pair: the share of a lack that stays, and what is added. In (1) of this moment, in (2) of each kept one. *Only the touches of section 1a have one* |
| **q, K** | the trained reading of this moment, and of all moments she has lived |
| **o⁺** | the moment that came after a kept one; its meaning is looked up by the same line |
| **c** | what this moment stands for: how her lacks will change because of it |
| **π; g** | what people do next in such a moment; how much each lack weighs |

**What is new.** Line (2) asks its own question again of the moment that came next. And its bracket has no chosen horizon: what comes later counts by α, *by how much of the lack she has now will still be there then.* Once a lack has been met, the thread is cut, and what follows no longer belongs to this moment.

**What (2) gives is itself a pair.** Write c = −a⊙x + b. Putting the next moment's a⁺, b⁺ into the bracket, at the lack x′ = αx + δ:

> a = 1 − α + α²a⁺,  b = δ(1 − αa⁺) + αb⁺.

If b⁺ ≤ a⁺ ≤ 1 and α + δ ≤ 1, then a ≤ 1 − α + α² ≤ 1, and b ≤ (1 − α)(1 − αa⁺) + αa⁺ = 1 − α + α²a⁺ = a. So x + c stays between 0 and 1. ∎ **Every thing gets, by living, a pair (1 − a, b) of the same kind as the inborn ones. That is the page nobody has written.** *Where time alone moves every lack a little (α < 1) there is exactly one solution, since each step back shrinks a difference.*

### 1a. What must be given at first touch

| Touch | What it does | Ground | Can she sense it? |
|---|---|---|---|
| **Time** | each lack runs its own course | 04-the-needs-as-given.md | yes |
| **An answer** | being answered (noticed, company): **a ratio of two forecasts,** 1b | Newborns learned to suck so as to produce their mother's voice (DeCasper and Fifer 1980, 10.1126/science.7375928 [A]). They cried when an answering face went still; two other teams did not find it (Nagy 2017, 10.1371/journal.pone.0181688 [P, stored copy]). At six months a buzz caused by their own arm changes what infants do within minutes (Popescu 2021, 10.3389/fpsyg.2021.610002 [P]): *not only people answer* | yes, faces |
| **A gentle voice; warm skin** | closeness | Two-day-olds look longer for speech in the manner used with infants (10.1111/j.1467-8624.1990.tb02885.x [A]). After a strain, a mother's voice alone gave daughters nearly the hormone picture that contact did (Seltzer 2010, 10.1098/rspb.2010.0567 [A]). Skin: Harlow 1958 [P], monkeys | with ears; skin never |
| **A harsh or sudden sound** | hurt | Screams have an acoustic niche of their own that alarms (Arnal 2015, 10.1016/j.cub.2015.06.043 [A]). *That newborns feel it so: not opened* | with ears |
| **News** | the new: also a ratio, 1b | Sameness bores within minutes (03, R29 [F], adults) | yes |
| **The body:** sweet, food, breath, pain, sleep … | GU2's section 2a, 14 rows | there [F] | sleep by the clock; the rest has no organ: blank |

**Not given,** because I know no source that it feeds at first touch: a smile, a scowl, praise, words, eyes that meet hers, who the one person is. **Not needs of their own here:** being valued, safety, a foreseeable life, a home. *Mine:* most rows of the needs table are "set off by an event" and do not "fill with time". That is what a *foretold* lack looks like. A slight takes no closeness from her; it says that less is coming, so x + c jumps while x stands still.

### 1b. An answer has no number

Her forecast of their next look can be made twice: with her last looks heard, **p₁**, and as if she had not been there, **p₀** (operation.md can do both: their ears then say h₀). Read her lack as *how likely it is that nobody is answering her.* Then Bayes' rule is line (1), with δ = 0:

> α = p₀ / (x·p₀ + (1 − x)·p₁).  In odds: x/(1 − x) is multiplied by p₀/p₁ at every look.

*After a while the odds of her lack have shrunk by the chance that they would have done the same without her.*

- **What does not answer cannot feed her, on average.** If the looks come from p₀, the opposite odds (1 − x)/x are multiplied by p₁/p₀, whose mean is Σp₀·p₁/p₀ = Σp₁ = 1. ∎ A film of a kind face gives nothing, however often she hopes. *This holds if her p₀ is right.*
- **Silence where an answer was foretold hurts, by the same formula:** then p₀ > p₁. Silence where none was foretold does nothing.
- *News* is built alike: α = p(this look, as she was before it) / p(the same look, now that she has seen it), at most 1.

## 2. State, trained, lived, inborn; the numbers

| | |
|---|---|
| **State** | x; the running guess of operation.md |
| **Trained** | q and K's reading; π; g for the four rows that recordings show (answered, closeness, hurt, the new); p₁, p₀; how fast a hurt by a sound passes, within minutes |
| **Lived** | the kept moments, each with its touches and what came next; small further turns of q |
| **Inborn** | which touch works on which lack (1a), and how the needs run in time |

| Number | From |
|---|---|
| Answer, news | none: ratios |
| How closeness and company fill | .04 to .08 and about .03 an hour (04; GU2 [F]), "likely" and one laboratory |
| How much an hour of voice gives | a call undoes about 1.5 times its own length of being alone (02, N14 [F]); one laboratory, 30 women |
| How much a harsh sound hurts | falls into g while hurts are small: only their product counts |
| g for body needs | **no source.** Without organs not needed |
| The horizon, how age counts, a floor for harm, temperature, a price | not there |
| **Chosen** | **no number of a feeling or a need.** Two sizes of the machine: d, and what counts as one moment. *One form:* the square in (3). It says that a larger lack pulls more (as in Keramati and Gutkin). |

## 3. Training

On Seamless Interaction: two people, faces and voices. All four touches can be worked out for *both* people from the recording alone, without a label: who answers whom is p₁/p₀, and gentle and harsh are measured in the sound. So x runs through every recording for both, by line (1). The one goal is to foretell what comes:

$$
\mathcal L=-\,\mathbb E\sum_{t}\ln p\big(\text{next look, next sound, next deed of either}\;\big|\;\text{what came before}\big),
$$

with (3) as the forecast of the deed. Through (3) the error reaches g, q and K's reading. In her life the same goal goes on, with her own next touches foretold too. Nothing rewards a smile, a stay or a warm sound.

**What recordings teach:** how people answer; which moments are alike; how strongly someone unanswered for minutes leans toward what gets an answer. **What they cannot:** hours and days; anything of the body; g for closeness only faintly, since it hardly moves in an hour. **Her store starts empty.** What a smile *looks like* she brings along; what it *means* she does not. *A leak:* π knows that people smile back, so she begins with adult manners and an infant's meanings.

## 4. What comes out by itself

### 4a. A smile comes to mean something, and a footstep

Closeness .5. A moment of gentle voice leaves .9 of the lack, so its share is .1. In her life 8 of 10 smiles were followed by such a voice, and 2 of 10 of all moments.

- *Smile:* a = .8 · .1 = **.08;** any moment .02.
- *Footsteps,* followed by the smile in 9 of 10: .9 · .08 = **.072.**
- **The smile feeds nothing.** x changes in (1) only, and a smile is no touch. She feels lighter (x + c = .46) and still lacks .5. No rule forbids signs to feed; the lines leave them no way to.
- *Ten more smiles without a voice:* .8/20 = **.04.** Half is left. After a hundred empty ones, .8/110 = .007, less than any moment brings: *a smile has become a sign that less is coming.*

*What I put in:* the frequencies. *What I did not:* that a voice can teach her a face. **Infants go the same way:** they tell feeling in face and voice together at 4 months, in the voice alone at 5, in the face alone at 7 (Flom and Bahrick 2007, 10.1037/0012-1649.43.1.238 [A]). *But that is telling apart, not being comforted.*

**A sign of a sign** is real in people but hard to obtain (Lee 2021, 10.3389/fnbeh.2021.672628 [A]). Mine come too easily.

### 4b. The one she knows feeds more, and hurts more

Nobody wrote "one loved person". But p₁ parts from p₀ only as far as she has *learned how this person answers.*

| | Answered three times, from x = .8 (odds 4) | Unanswered three times, from x = .2 (odds .25) |
|---|---|---|
| **Known:** p₀/p₁ = .5; unanswered .8/.4 = 2 | 4 · .125 = .5, so **.33** | .25 · 8 = 2, so **.67** |
| **New:** .9; unanswered .8/.72 = 1.11 | 4 · .729 = 2.92, so **.74** | .25 · 1.37 = .34, so **.25** |

*Three smiles let pass by a stranger cost her little; by the one she knows, half of all there is.* The sizes are mine; the direction follows from knowing. **It is half of love at most:** see 5.

### 4c. She wants to go on, and they do not

She is turned to them; their face closes and they turn away. No line knows this as a "no"; she has lived such moments. *Values:* closeness .5, g = 1, she lets three hours pass if she stops.

*What going on brought:* 6 times of 10 a sharp answer. It is an answer (.3 of that lack stays) and a harsh sound (.5). Four times nothing. So answered a = .6 · .7 = .42, b = .04; hurt b = .3.
*What stopping brought,* with two people:
- **One who came back** the same evening, warm, 7 times of 10: answered a = .7 · .7 · .83 = .407 (.83 = .97⁶ for three hours); closeness a = .7 · .1 · .78 = .055.
- **One who stayed away,** 2 of 10: .116 and .016.

What each deed would leave, Σ(x + c)², smaller is better:

| Lack of being answered | Going on | Stopping, *came back* | Stopping, *stayed away* |
|---|---|---|---|
| .2 | (.156)² + .25 + .09 = .364 | (.119)² + (.473)² = **.237** | (.177)² + (.492)² = **.273** |
| .9 | (.562)² + .34 = .656 (**less than .875**) | (.534)² + (.473)² = **.508** | (.796)² + (.492)² = .875 |

- **With the one who came back she leans to listening, however much she lacks:** .58x + .04 is never less than .593x, and the hurt comes on top.
- **With the one who stayed away it turns** where (.58x + .04)² + .34 = (.884x)² + .242, that is .445x² − .046x − .0996 = 0: **x = .53.** Above it she leans to going on.
- **With one who gives nothing when she goes on** (a = 0) she leans to stopping, at every lack.

*In words: she heeds the no of someone who comes back. She may run over the no of someone who does not, when she has gone unanswered for long, and only if going on ever got her anything, were it a sharp word.* "Leans", because (3) draws; how surely hangs on g. **What I put in:** the counts and values. **What I did not:** that it turns with her lack, and that three people come out differently.

### 4d. How far back a sign can lie

By α² per hour, the reach of a sign is halved after ln 2/(2·(−ln α)): hunger (.925) 4.4 hours, closeness (.92 to .96) 4 to 8½ hours. *So the reach of learning is the need's own course.* **For it:** rats whose bodies were cooled joined a taste with a sickness up to 225 minutes later; others not even after 90 (10.1006/nlme.2001.4048 [A]; its authors speak of a slowed inner clock). **Against it:** a taste was joined with sugar in the stomach after 30 minutes and not after 60 (10.1016/j.physbeh.2011.07.030 [A]). *The direction has something for it; the sizes are wrong.*

## 5. What comes out wrong

1. **Quiet suffering teaches her nothing.** If they answer politely while it hurts them, going on stays good in her store. Only silence, a harsh sound or staying away counts. Newborns do more: another baby's cry distresses them more than their own (Dondi 1999, 10.1037//0012-1649.35.2.418 [A]), and older infants answer it more than an equally harsh noise (10.1111/desc.13608 [A]). I have no measure of a cry that is not a label, and leave it out rather than write a rule. **Caring (need 19) does not come out.**
2. **An answer is an answer.** Anger lightens the lack of being noticed as much as warmth, and a strong reaction faster than a mild one. People are near this for "I exist" (.87 of the way, one role-play [F]). *So provoking pays in that one row.* Closeness is not fed by it.
3. **With eyes alone, closeness has no food at all.** A smile and a scowl can then stand for the same: an answer.
4. **Probably too quick.** Minutes of lively answering may bring that lack near 0; one laboratory suggests 30 to 70 minutes for half (02 [F]).
5. **Nobody is irreplaceable.** Someone new whom she has learned to know feeds her as well as the one who is gone. No grief beyond unanswered signs.
6. **Signs die too fully.** Harlow held just this against such accounts: affection does not die out when the food stops. In people, learned liking was still there two months later (R13.8 [F], contested).
7. **Silence that has become expected stops hurting** (p₁ comes down to p₀). Nagy's newborns cried as much the second time.
8. **There is no mood;** what she feels now is only x + c. Nothing touches beauty, fairness, meaning or making, so they never stir.

## 6. How she is changed by living

**Two ways, one goal.** Each moment is kept; and q turns slowly, so that what helps to foretell her touches comes to count as likeness. After months the same smile finds other moments.

- *It rests on:* the feeling toward one's partner grew warmer when their picture was joined with pleasant ones every three days for six weeks (McNulty 2017, 144 couples, R17.12 [F, abstract]); reward learning spread over two weeks kept 87 % after three more weeks (Wimmer 2018, R17.8 [F, read in part by the reader]).
- *It reaches strangers.* A new face finds, by likeness, all faces she has known. Who was answered expects to be. Children moved from an institution into a family showed more pleasure to an examiner too, d about .65, by lot (Ghera 2009, R19.1 [F, full text by the reader]). *Against it:* infants of blind mothers behaved with a stranger much as others do (R19.9 [F]).
- *An old moment changes its meaning* when what followed it does, since o⁺ is looked up anew. Value spreads to things merely remembered together (Wimmer and Shohamy 2012, 10.1126/science.1223252 [A]).
- ✗ That spread-out living lasts longer than the same crammed into a day does *not* come out.

## 7. Nearest relatives

**An older one that failed.** Psychologists once held that love is learned from milk. Harlow's monkeys spent their time on the cloth mother, whichever gave the milk. *My reading:* learning was not the mistake, the list was: touch was missing from it. **So this form stands or falls with its short list being complete.**

| | What is the same | What is different |
|---|---|---|
| Attention | the softmax | values are not contents: each holds what it did to her and asks on |
| State-space models | line (1), α, δ set by the input | they cannot go back to one evening |
| Memory network: Neural Episodic Control (Pritzel 2017, arXiv 1703.01988 [P]) | a store read by likeness | one number for one goal; here worth is made anew by today's lacks |
| **Successor features** (Barreto 2017, arXiv 1606.05312 [P]), **the nearest** | what will come is kept apart from what it is worth now | one chosen discount; here each need brings its own. Discounts that vary by step are known (White 2017, arXiv 1609.01995 [P]), but set by the author |
| Hunger as learned reward (Keramati and Gutkin 2014, 10.7554/eLife.04811 [P, stored copy]) | worth is a lack made smaller | a discount must be chosen; what a taste gives is written in |
| Influence as reward (Jaques 2019, arXiv 1810.08647 [P]) | forecasts with and without me | there more is always better; here one can have enough |

## 8. To the last, and most in doubt

**To the last:** the table is a question and not a page: a short list of touches, and line (2) that lets everything else stand for them. Within it, 1b.

**Most in doubt:** whether two forecasts of real faces lie far enough apart. If people's faces answer each other so weakly that p₁ and p₀ hardly differ, she starves in good company. *This can be seen in the recordings before anything else is built.* Next: that gentle and harsh can be measured in a sound without a judge.

**For the operator:** without their voice this form has no closeness. Whether she may hear it is still open.

**Not opened, would matter:** the full texts of Flom and Bahrick, Seltzer, Arnal, and Balsam and Gallistel 2009 (10.1016/j.tins.2008.10.004, on the gap that learning bridges): server errors at Europe PMC's service, twice each (Arnal once); Mollick 2020, a model of inborn and learned value. **Not checked:** whether a gentle voice feeds adults; numbers taken from our files; my sums by anyone else. **Sites:** none refused openly; digitalcommons.fiu.edu sent an empty page (202) and should count as refusing. No request named a browser, a person or this project.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
