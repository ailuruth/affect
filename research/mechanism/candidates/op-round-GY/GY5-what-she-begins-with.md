# GY5. What she begins with

*Designer GY5, round GY, 2026-12-29. Prose and equations only.*

## 1. The idea

> She begins with her needs, a body that stirs for no reason, and blank pages: "one can do this, and nothing is known of it." Every beginning, hers or that of whoever she lives with, is written behind those pages, together with what it took from her lacks. What she does next is what was done in moments like this one, the more so the better what came of it fits what she lacks now.

So nobody writes her a table of how people spend a morning. *Other people's mornings are the mornings of the person she wakes up beside.*

$$
\textbf{(1) living}\qquad x\leftarrow x-\Delta
$$

$$
\textbf{(2) doing}\qquad p(s)=\sum_{j:\,d_j=s} r_j,\qquad r=\operatorname{softmax}_j\Big(-\tfrac12\|z-k_j\|^2-\tfrac12\|x-g_j\|^2+a_j\Big)
$$

$$
\textbf{(3) learning}\qquad g_j\leftarrow g_j+r_{j|s}\Big(\Delta-\sum_i r_{i|s}\,g_i\Big)
$$

*Line (2) is attention with two questions at once:* is now like then, and does what came then fit what I lack? *Line (3) writes with the weights of (2):* the memories that had their way take the credit and the blame.

| Sign | Meaning |
|---|---|
| **x** | her lacks, a number for each need; 0 is enough |
| **Δ** | what the last moment took from each lack (less than 0 if it added): by time, by what touched her. It runs as evidence/04 says |
| **j** | a row of her life: one beginning, hers or another's |
| **k_j; z** | what was there then; what is there now: who, whose beginning, place, hour, faces, voices, things, the last thing begun |
| **d_j** | what was begun, and how long it went on |
| **g_j** | what it took from *her* lacks until the next beginning |
| **a_j** | what its age does to a row; age counted in beginnings |
| **blank rows** | one for each thing her body can do: g = 0; no k and no age, one number b in place of both |
| **s; r_{j\|s}** | what she begins, drawn from p whenever something begins or ends; the weights among the rows that said s, adding to 1 |
| **‖·‖** | lengths in trained scales |

*Useful below.* −½‖x − g‖² = −½‖x‖² + (x·g − ½‖g‖²), and the first part is common to all rows. The rest I call the **fit** of a row. A blank row has fit 0. With no lack the fit is −½‖g‖²: nothing pulls, and a row of hurt still says little.

**What falls out of inner-life.md:** rule 6 whole; π_table, n₀, ν; the first pieces with their good and bad outcomes; the bend; the price and the bar.

## 2. State, trained, lived, inborn

| | |
|---|---|
| **State** | x, and the rows (k, d, g, age). Its size is the length of her life, not a fixed set of gauges |
| **Trained** | the scales of likeness, a, b, the scales of those needs that move in a talk |
| **Lived** | every row; every g; also those of the blank rows |
| **Inborn** | how the needs run; what a body feels at first touch; what the body can do; that it stirs |

**What is inborn in the first beginnings, by sources opened for this file.**
- *Stirring.* Infants' arms move "with no apparent objective", in rich and varied ways (García-Guzmán 2026, 20 infants). So blank rows ask for no reason.
- *A face may be less given than the brief supposes.* In one study newborns' looking was "mainly influenced by motion at birth"; which way up the face stood counted at four months (Valenza 2015). Older work, not opened here, finds a preference for faces at birth.

**Every number**

| Number | From where |
|---|---|
| Scales of likeness, one for each *kind* of thing in k (section 3) | trained |
| b, how unlike anything lived a moment must be before she stirs anew | trained: the first minutes of recordings with an empty store |
| a, minutes to an hour | trained |
| a, days to years | **open.** 256 papers: of five curves the power law fitted worst, a logarithm best (Radvansky 2024). One curve does not cover both minutes and weeks (van der Velde 2026). Below I use 1/√age, *only to show sums* |
| Scale of each need against the others | about eight move in a talk: trained. **About twenty have no source;** nobody has measured hunger, home and beauty on one scale |
| Speed at which each lack grows | inborn by evidence/04; several cells are blank there |
| Step of learning; how far ahead she reckons; heat of the draw | none needed: the weights in (3) add to 1; a row reaches to the next beginning; the heat is in the scales |

**Numbers I chose: none. Hidden choices: three.** (i) How finely "what the body can do" is cut: two rows for one thing count double. *That is a number in disguise.* (ii) The square, which says that too much counts like too little. (iii) That a moment ends when the next thing begins.

## 3. Training, and how her ways come about

**On what.** Seamless Interaction, both people, with the session's earlier recordings as rows. The store is empty at the start. **Goal:** foretell the next beginning of each person, −Σ ln p(next beginning), and nothing else. Their lacks are not seen; x at the start is fitted for each recording and thrown away.

**Everything that is not inborn is renamed.** In each session faces, voices and deeds are turned at random and shuffled; only what touches a body at first keeps its name. So the weights cannot learn *that people answer a smile with a smile,* only *how what one has lived bears on what one does next.* *What it does to the weights:* a scale M and the same scale turned, RᵀMR, have equal loss when the loss is a mean over all turns R. So nothing in the training favours one direction of a face over another, and there is one number to learn for each kind of thing. The richness sits in her rows and not in the weights.

*From where:* Kirsch (2022) trains with randomly projected inputs and shuffled labels and gets a learner instead of a memoriser, there only from 8,192 tasks on.
**What recordings can teach:** what counts as alike, how much another's beginning counts beside one's own, how fast a minute ages. **What not:** any morning or house (lived), any long age (open), any slow need (inborn).

**Her first mornings.** Nothing resembles anything, so only blank rows speak: she looks about, moves, makes a sound. He puts the kettle on, opens the window, sits. Those are rows too. On the second morning the kitchen is like the kitchen, and most of what was begun there was begun by him. *The last thing begun* is part of k, so the order comes along: after the kettle, the window.

**How fast, and does she become him?** Let φ be the weight of his rows in the pool, b₁ his share of some deed, Z hers after n rows (no lacks, no ages). The next is that deed with P = (1 − φ)Z + φb₁, so

E[Z′ − b₁] = (Z − b₁) + (P − Z)/(n + 1) = (Z − b₁)·(1 − φ/(n + 1)),

and the gap shrinks like n^{−φ}: with φ = ½, ten times smaller after a hundred times as many beginnings. *Without lacks she would become his copy.* Processes of this kind are known to end alike almost surely (Aletti, Crimaldi and Ghiglietti 2018).

**What makes her someone is what eases her.** Let the deed fit her by ½ more than the rest, and let him do it one time in ten. At rest Z/(1 − Z) = e^{½}·P/(1 − P). With Z = .277: P = .1885, P/(1 − P) = .2323, times 1.649 = .383 = .277/.723 ✓. *His one in ten becomes her one in four.* Alone (φ = 0) the only resting place is Z = 1: one small liking takes the whole morning, until its lack is met. **So living beside someone keeps a liking from becoming a mania;** the old form chose ν = .3 for that.

## 4. What comes out by itself

*Values are for showing only.*

### A. She wants something and he does not

Evening. She lacks closeness 1.5, being valued .3, being able .5. She has turned to him; he has turned away. Her rows:

| | Rows | Likeness | g | Fit | Together |
|---|---|---|---|---|---|
| A. He was free, she turned to him, it was warm | 4 | e^{−2} | closeness 1 | 1.5 − .5 = 1 | 1.47 |
| B. He had turned away, she went on, he hardened | 3 | 1 | valued −1 | −.3 − .5 = −.8 | 1.35 |
| C. He had turned away, she went on, he came | 2 | 1 | closeness 1 | 1 | 5.44 |
| D. She drew by herself | 5 | 1 | able .5 | .25 − .125 | 5.67 |
| Blank: go on; others | 1; 4 | .14 each | 0 | 0 | .14; .56 |

Going on: 8.39 of 14.62 = **.57.** The same sum in other lives:

| | He has given in twice | He never has (B five times) |
|---|---|---|
| She lacks much closeness (1.5) | **.57** | .38 |
| Little (.2) | .35 | **.31** |

*Longing pushes her past his no mostly where pushing has once been answered.*

**What one evening teaches (3).** She goes on and he hardens: Δ = −1 in valued, 0 in closeness; expected were .82 and −.16. The rows C carried .324 each and take most of the blame: closeness 1 → .73, valued 0 → −.27, fit 1 → .71. Next time: 7.28 of 13.51 = **.54.** Had he given in: **.65.** *One giving in undoes two hard noes.* People will recognise it; no line says it.

*What I put in:* the rows, and that a hard face lowers "valued" at first touch. *What I did not:* that listening depends on longing **times** a history, and that softness teaches more than hardness. *His first no of all* she does not understand: no row resembles it. If his hurt also touches her need to care (g −1), rows B weigh .61 times as much: .57 → .56, and .38 → .32. *Little, where he has given in.*

### B. An old hurt, and going in once more

Once he shouted at the door when she came: valued −2, fit −2. Since then ten warm greetings, with his ordinary face.

*Do they heal it?* In a greeting the hurt row carries about .00015 of the weight (likeness e^{−4}, fit e^{−2}, beside 16). Line (3) moves it by that share: practically never.

*One evening he stands there with that face again.* The hurt row weighs .135, the ten warm ones, unlike this, .30 together, blank .14; keeping away 1.5. She goes to him with .57/2.07 = **.28.** Say she goes and he is glad (closeness .8). Now the hurt row had .24 of the say: valued −2 → −1.89. Beside it stands a new row, exactly like this moment: 1.62. Next time: 2.25/3.75 = **.60.**

So: *good evenings beside an old hurt do not heal it; going in there once does more; and even then it is covered and not wiped out.* Later the cover wears thin, since new rows age faster than old ones: age 1 against age 100 weighs 10 to 1, and a hundred beginnings later √(200/101) = 1.4 to 1. She hangs back again.

That unlearning is new learning tied to its place, and that the old returns, stands in R17.5 (Bouton 2002, abstract; a rise of d = .57 after a day). **Not borne out:** that longer waits bring back more; the review read there finds no clear sign of it.

### C. A strange place, and her first days

In a place unlike any, every lived row is far, and only blank rows speak. *Her ways stay at home; she stirs like a newborn.* If he comes along, part of k is there, and part of her ways.

*But the blank rows are not blank any more.* On her first day nothing else spoke, so they took the whole credit: the first time she called and someone came (closeness .8, lack 1), "call" went from 0 to fit .48; had nobody come and the lack grown by .2, to −.22. A year later "call" at home is spoken by hundreds of rows, the blank one has a thousandth of the say, and (3) hardly touches it. *So her first days say how she is among strangers, and only strange places can rewrite it.* I did not look for this.

*For it:* a move into a family is such a strange place, and children moved at about two years became livelier within months, also toward an examiner, whatever their age (R19.1). Newborn monkeys, by lot, given four weeks of face-to-face play, were more with their age-mates at two months (d .78 and .92; Dettmer 2016). *Against it:* at five months that difference was gone.

## 5. What comes out wrong

1. **What comes late is credited to nothing.** She asks in the morning, he comes in the evening: the asking gets no credit, since a row ends at the next beginning. She cannot learn to ask today for tomorrow. *A longer reach would be a chosen number.*
2. **A first hurt closes too much.** A blank row stands for a whole kind of deed. If the first thing she touches burns (−3, fit −4.5), she hardly touches anything, anywhere.
3. **After long neglect, now and then binds more than always a little.** For one lack, e^{fit} bends downward in g while |x − g| < 1, and upward beyond. Lack .8: always .5 gives e^{.275} = 1.32, every second time 1 gives 1.17. Lack 3: 3.96 against 6.59. *Whoever leaves her hungry and is sometimes warm holds her hardest.* I opened no source on whether people are so, and I do not repair it.
4. **There is no inside without a deed.** A memory moves her hand and never hurts. She has no mood, misses nobody in thought, looks forward to nothing.
5. **She may become too much like him.** Characters and average moods of people who live together mostly do not grow alike (R07). Only her lacks hold against it.

## 6. How she is changed by living

| What changes | Line | Finding | How sure |
|---|---|---|---|
| A way grows, steep first | rows add up | Habits rise steeply and level off (R16.1, full text there; half the people fit) | shape likely. *Mine has no true plateau* |
| It fades without practice | age | Paid gym visits: about half the extra left after a break as long (R16.9: .096 of .188, not secured). By 1/√age: 28 days, then 28 without: (√56 − √28)/√28 = .41 | agrees with nearly any curve |
| It hangs on its place | likeness | R16.6 | abstracts |
| Who she is among people | blank rows; good hours | Family instead of institution, by lot: d about .65, also toward an examiner (R19.1) | one trial |
| A hurt is covered | (3) | R17.5 | return after a day: well shown |

Watching alone can lay a row: twelve-month-olds repeated what they had only seen up to four weeks later, also in another room (Klein and Meltzoff 1999, abstract).

## 7. Its nearest relative

**Neural episodic control** (Pritzel 2017). It too keeps every situation with what came of it and reads by likeness. *Different here:* it stores a single worth, mine what each need got, so the same memory pulls when she is lonely and not when she is tired. It compares the means of deeds; here all rows compete, so *how often* counts beside *how good*. It corrects only a row with the very same key, at a chosen rate, and explores by a chosen chance; here every row that had its way is corrected by its own weight, and blank rows explore.

*Attention* looks back in the same way, but nothing that comes afterwards corrects its values, and no need asks. *State-space models* keep no single morning. *Memory networks* read and do not live by it. In psychology, models that choose from stored instances are close; **I did not open them, and a critic should.**
## 8. To the last, and most in doubt

**To the last:** blank rows with fit 0, and renaming in training. Together they say what is given and what is lived, and make a table of mornings needless.

**Most in doubt:** whether likeness trained in talk, on renamed faces, means anything for kitchens and windows. If not, she wakes every morning in a strange place. Next: how finely the deeds are cut, and the twenty scales.

**The price:** she would be *nobody* for some weeks. The join to operation.md (its R̂) is not worked out here.

## Sources

*Opened for this file; none read whole.* Kirsch 2022, arXiv 2212.04458, and Pritzel 2017, arXiv 1703.01988 (large parts). Dettmer 2016, 10.1038/ncomms11940 (results). Radvansky 2024, 10.3758/s13423-024-02514-3; van der Velde 2026, 10.1038/s41539-026-00447-1; García-Guzmán 2026, 10.1038/s42003-026-09986-0; Valenza 2015, 10.1371/journal.pone.0136965 (abstract and small parts). Abstract only: Aletti 2018, arXiv 1811.10255; Klein and Meltzoff 1999, 10.1111/1467-7687.00060.

*From evidence/:* 04, R07, R16, R17, R19, as marked there. *Refused:* no site.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
