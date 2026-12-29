# GY9: Mood and home

*Designer GY9, round GY, 2026-12-29. "They" is the person she lives with. [P] read in part, [A] abstract only. GS10 and GX10 were read with their critics.*

## 1. The idea

Mood is not something she has beside her memories. It is what all of them together answer when she asks about something they say nothing about; and since no question is ever quite clear, a little of that answer is in every answer. Home is the same answer, given by the oldest part of her life.

$$
\textbf{(1) living}\qquad x\leftarrow[\alpha_0\odot x+\delta_0]_+
$$

$$
\textbf{(2) asking}\qquad E(q)=\sum_I\omega_I(q)\;\mathbf 1\!\cdot[\alpha_I\odot x+\delta_I]_+\,,\qquad \omega(q)=\mathrm{softmax}_I\,(q\,W k_I)
$$

$$
\textbf{(3) turning}\qquad s'\sim\sum_I \mathrm{softmax}_I\big(z\,Wk_I-E(z,s_I)\big)\,s_I
$$

*What goes on works on her lacks. Of anything she may ask: how heavy would I be with it, going by what I have lived? She does again what comes to her here, the more readily the lighter it promises to leave her.*

| Sign | Meaning |
|---|---|
| **x** | her lacks, need by need, in the measure in which each weighs; 0 is enough. How they run by themselves: evidence/04 |
| **I; 0** | the pieces she has lived; the present one, always among them and the youngest |
| **α, δ** | what a piece did to her lacks: a fall is kept as a share, a rise as an amount |
| **k** | where, when, with whom, how their face stood, what she did; and ln(age) |
| **q; z** | a question in the same terms; how things are now. Both begin with a 1, so that age speaks in every question |
| **s** | what she did in a piece; going on with the present one is included |
| **W** | one trained table: what counts as alike. Its entry between the 1 and ln(age) is **−d** |

**Mood is not in the table.** Nothing reads it, because it is in what is read.

### Where it is (by hand)

Write a_I = age_I^{−d}, c_I for what likeness adds, F_I for the burden with piece I, A = Σa_I. Then ω_I ∝ a_I e^{c_I}. Split e^{c} into 1 + (e^{c} − 1):

$$
E(q)=\frac{A\,M+\sum_I a_I(e^{c_I}-1)F_I}{A+\sum_I a_I(e^{c_I}-1)},\qquad M=\frac1A\sum_I a_IF_I
$$

Exact, and M does not contain the question. ∎ **Whatever she asks, the answer is M, moved toward what she knows of that very thing, by as much as she knows.** M is her mood: *how heavy her lacks would be if things went on as they have, the latest counting most.*

**The least a mood needs:** (1) what past pieces did to her is kept; (2) an older one counts for less, never for nothing; (3) no question silences all that does not belong to it. The third is what a softmax does anyway. Take away any one and there is no mood.

### What became of each

| In the fifth state | Here |
|---|---|
| **Mood** as a store; **μ**; **home** | Out. Read from line (2); pieces age, without a lifetime; home is the slow end of the same sum |
| **H⁺, H⁻** | Out. Each lack weighs as itself |
| **Φ** (she stays while it is better than lately) | **Comes out,** where it should. Of something of which she knows nothing, E = M; so going on counts e^{M − E(going on)} against it. Where she knows what else there is, she goes by that |
| **The bend** | **Does not come out.** A good evening after long neglect can hold her some fifty times as long (4 lighter than mood: e⁴ = 55) |
| **η** (disappointment) | **Does not come out.** She misses what did not come; that it was hoped for adds nothing |
| **go** | Half. Tired, she is drawn to lying down, since that takes this lack away. That everything gets smaller does not come out: g₁ in operation.md must read rest, sleep and illness from x, or fall |

## 2. State, trained, lived, inborn; the numbers

**State:** x and the store of pieces. **Trained:** W, and how a situation is written as k. **Lived:** every α and δ; so mood, home, and what a face means to her. **Inborn:** the needs and their course; what sweet, warm, hurt, a face, a voice do at first touch (GY7).

| Number | Origin |
|---|---|
| W; in it **d** for seconds to five minutes | trained |
| **d beyond five minutes: .66** (.62 to .69) | read from one diary study, below |
| Strength of E in (3): 1 | none: it is the unit in which lacks weigh |
| **How much each need weighs against the others: 29** | inborn in people, **measured by nobody.** I choose none; somebody would have to |
| Clocks of the needs | evidence/04 |

**Chosen for mood and home: none.** *Forms* are chosen: that age enters by its logarithm; that a fall is a share and a rise an amount; that a piece runs from turning to something until turning from it.

### One number, four findings

If what happens comes at random and counts t^{−d}, two moods a stretch L apart agree in proportion to L^{1−2d} (½ < d < 1; put t = Lu into ∫t^{−d}(t+L)^{−d}dt).

**Read off** (Lücke 2026 [P]): of bad feeling .280 is carried over 2.6 hours, .190 over 13.7; of good .355 and .186. ln(.280/.190)/ln 5.27 = .233; ln(1.909)/ln 5.27 = .389. So d = .617 and .694, middle **.655.** Now it is fixed.

| Not used for it | Foretold | Found |
|---|---|---|
| Hours after a football defeat, from 7.8 in the first (Dolton and MacKerron 2018 [P]); at .5, 1.5 … 4.5 hours: 3^{−.655} = .49, .35, .28, .24 | 3.8, 2.7, 2.2, 1.9 | 3.1, 3.2, 1.7, 2.0 |
| The day after an exam, against the first eight hours' mean (D'Ottone 2026, through GS10): t^{−d}/(8^{−d}/.345) at 16 and 24 hours | .22, .17 | .20 (.14 to .28) |
| Satisfaction over decades, five-year means, .69 after 5 years (Headey 2010 [P]); after 10, 15, 20: .69 · 2^{−.31}, · 3^{−.31}, · 4^{−.31} | .56, .49, .45 | .52, .48, .45 |

*From an evening to twenty years with one number nobody chose.*
**Do not trust it too far.** Lücke's model took out each day's level first. The third row is judged satisfaction, compared between people, and many flattening curves would fit. A cause that lasts looks like a mood that lasts. *Later days after an exam fade too slowly for it:* .05 foretold after a week, about .13 by the printed line. Self-esteem in four adults over 512 days wanders more freely too ("The fractal dynamics of self-esteem and physical self" [A]). **People's slow end is stickier than mine.**

## 3. How it is trained

**On** the pairs of Seamless Interaction, some minutes a recording. A piece is one turn of either person; the store is what both have done so far. **Goal:** foretell the next turn, 𝓛 = −Σ ln p(s_next | pieces so far), by line (3) with E at 0, since nobody recorded what those people lacked. The error runs through the softmax into W and into how faces are written. In her life E stands beside it.

**They can teach** what is alike, what follows on what, how long people stay at a thing, how fast a minute-old turn loses its say.

**They cannot teach** any α or δ, anything beyond five minutes (sessions carry no dates or order), or a mood. The needs are given; the rest is lived. *Does an age-weight learned on short stretches hold on longer ones?* For text, yes: the same logarithm, trained at length 512, held at 16,384 (Chi 2022 [P]). For lives nobody knows.

## 4. What comes out by itself

*None of these three was aimed at.*

### a. They do not want what she wants

Evening; they are reading, their face shut. She lacks company 2.0, all else .5. What she has lived with such a face before her *(simple values, equal age, leak of mood left out)*:

- 8 times she turned to them all the same. Twice they came round (company to .3 of itself): F = 1.1. Six times not, which crossed her will and hurt (δ = .8): F = 3.3. Mean 2.75.
- 10 times she let them be and read beside them (company to .9): F = 2.3.

8e^{−2.75} = .51 against 10e^{−2.3} = 1.00: **she turns to them in .34 of the cases.**

| What she has lived | Wants much (2.0) | Wants little (.4) |
|---|---|---|
| Twice in eight they came round | .34 | .31 |
| Never | .23 | .26 |
| Twice; the six times their face fell, and that hurt her (need 19, δ 1.5 more): 8e^{−3.875} = .17 | **.14** | .13 |

1. **Wanting more makes her press only if pressing has eased her more than letting be.** The log of the ratio changes with the want by (mean α of letting be) − (mean α of pressing): .900 − .825; with "never", .900 − 1. ∎
2. **Mood is in it.** Add ten pieces' worth of other things of which she knows little. After good weeks they stand at 1.3, after dreary ones at 2.5. Pressing: .51/(.51 + 1.00 + 2.73) = .12; after dreary weeks .51/(.51 + 1.00 + .82) = **.22.** *She listens least when the rest of her life has little to offer.*
3. **She had to live first** what such a face was followed by. Before the first such evenings it says nothing to her, and she does not listen.

*Put in:* the want, that being crossed weighs, that a fallen face hurts her; the .14 rests on that alone. *Not put in:* 1 and 2.

### b. She grows calmer with the years

Pieces come evenly, her life is T long. The last stretch L then holds (L/T)^{.345} of all weight. The last day's say in her mood: after a week of life **.51,** a month .31, a year .13, thirty years **.04.**

In her first weeks one bad evening turns everything grey; later it hardly does. *Found:* from 13 to 18 the day-to-day swings of happiness, anger and sadness fell, those of anxiety not steadily (Maciejewski 2015 [A]; foretold: a tenth less). At 70 to 80 people swung less than at 20 to 30 (Röcke 2009 [A], 37 people). ✗ **Children swing less than adolescents** (10.1002/hbm.26766 [A]); by the line the youngest should swing most.

### c. Low, she turns to what lifts; well, she does what there is to do; after too long in vain, neither

A walk, done once in this setting, takes a want to .3. Washing up, done three times, does nothing for it.

| | Walk | Washing up | Share of the walk |
|---|---|---|---|
| Want 3.0 | e^{−.9} = .41 | 3e^{−3} = .15 | **.73** |
| Want .3 | e^{−.09} = .91 | 3e^{−.3} = 2.22 | **.29** |
| Want 3.0, after months in which walks did nothing (to .95) | e^{−2.85} = .058 | .15 | **.28** |

*Found:* people turned to what lifts when they felt bad and to chores when they felt well (Taquet 2016, 28,000 people [A]); in low mood and after depression less so (Taquet 2020, through GS10). *The first row is half put in,* since lacks pull; the others are not. That walks in vain are like depression is my reading.

### In passing

- **Mood colours most what she knows least.** People in good mood gave more than people in bad mood only to a faceless someone, not to a named one with a photograph (Västfjäll 2008, through a review, 10.3389/fpsyg.2016.00325 [P]: "initial support").
- **Forgetting what happened does not end the mood.** Patients without a working hippocampus stayed sad after a film they no longer knew (Feinstein 2010 [A]). Lose k and keep α, δ: every c is 0 and *every* answer is mood.- **A lack is in the mood at once and leaves with it,** since F is worked out from x as it stands. That fits a gap that stood within two hours and grew no further (evidence/02, N2).

## 5. What comes out wrong

1. **A grown person would hardly have moods.** After thirty years a whole day counts .04. The *shape* of fading fits, the *size* is several times too small. Her present life must speak louder than the rest; W can do that, but how much, no five minutes teach. **The greatest hole.**
2. **Bad counts no more than good.** In people it does (7.8 after a defeat, 3.9 after a win).
3. **No inborn home,** though a quarter to a third of the differences in satisfaction never move (R22.7).
4. **No brooding.** She asks only about what she might do. An old quarrel never comes by itself.
5. **Gladder people stayed longer** at the same bush (van Dooren 2021, through GX10). She would leave sooner, since elsewhere promises more.
6. **No good or bad days without a cause.** Hours alone took people's energy; here only the want grows.
7. **Nothing beyond the piece counts.** What eases now and costs tomorrow is taken.
8. **Her face does not show it.** Mood changes what she turns to and how long she stays; no look is a low look.

## 6. How she is changed by living

Only by pieces being added. What follows, not written down:

- **Home moves ever more slowly.** The latest year holds all of her mood at one, (1/30)^{.345} = .31 at thirty. *Rests on:* people's level of satisfaction moves, and the rate of change "diminishes over time" (Headey, Muffels and Wagner 2010, 10.1073/pnas.1008612107, 853 people over 25 years; passage opened).
- **Every single event is outgrown.** At the same lacks an event of weight w moves M by at most (w t^{−d}/A)·|F_e − M|; t and A grow, so it goes to 0. ∎ *No resting value was needed.* Lasting burdens stay, since x does. People: R22.1, R22.2.
- **What she avoided comes back within reach.** It gets no new pieces, its old ones age, so E of it drifts toward M, and she tries again, sooner in good mood. *I know no study of this.*

**A low mood cannot feed itself by how it colours things:** what is kept is what a thing did, never how it was judged beforehand. It can last through what she no longer does; two resting moods are not excluded.

## 7. Nearest relatives

- **Attention.** Line (2) is attention, and the learned logarithm of distance is known (KERPLE, Chi 2022 [P]). *New is the reading:* what leaks from keys that do not match counts there as noise; here it **is** the mood. And values are worked out anew from what she lacks now.
- **State-space models** need a state for mood, with a rate. **Memory networks** use what matches; here what does *not* match does the work.
- **The nearest model of mood by memory** (Cohen and Kahana 2022, 10.1037/rev0000334 [P]): feeling is part of a context that drifts at a fitted rate and is refreshed by what is recalled. Mood is a state there, good and bad two named cells. It has what I lack: intrusions, and a mood kept up by what comes back.
- **Mood as a leaky sum of how much better acts went than expected** (Bennett 2022, 10.1037/rev0000294 [A]) has the disappointment I lack.

## 8. Held to the last, and doubted most

**To the last:** the split in section 1. If what she expects is read from what she has lived, by likeness and age, a mood is there whether one writes it or not. A design with such a line *and* a mood store has two moods.

**Most in doubt:** the size (5.1). If W must learn how loud the present chapter speaks, and nothing teaches it, the number I struck comes back by the back door. Second: that mood is only expectation. A person can be low and expect nothing bad.

---

**Read, none whole.** *In part, from copies of earlier readers:* Lücke, Dolton and MacKerron, Headey, Cohen and Kahana. *In part, fetched:* Chi 2022 (arXiv 2205.09921), the 2016 review. *Abstracts:* Feinstein (10.1073/pnas.0914054107), Maciejewski (10.1111/cdev.12420), Röcke (10.1037/a0016276), Bennett, Taquet 2016, 10.1002/hbm.26766, the self-esteem series. *Through our files:* D'Ottone, Taquet 2020, van Dooren, R22.

**Not opened:** full texts of Feinstein and of Cohen and Kahana at Europe PMC's service (error 500, twice each). memory.psych.upenn.edu broke off the connection once and was not asked again. **No site refused.** Single sums on a calculator.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
