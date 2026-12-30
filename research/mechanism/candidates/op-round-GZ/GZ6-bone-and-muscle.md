# GZ6. Bone and muscle: only what is overpowered while it holds is made anew

## 1. The idea

She is a tissue of many fibres; each was laid in some form she once was in and pulls her back towards it. The nearer she is to that form, and the more of what she lacks would be gone there, the more that fibre bears. When life moves her the way the bearing fibres pull, nothing in her changes; when life drags her away against them, they give, and are laid again where she now is.

**Taken from the field.** Muscle that is *stretched while it is pulling* is torn and rebuilt. In rabbits the stretching while active did the harm, not the force: equal stretch at very different forces left equal damage (Lieber and Fridén 1993). So nobody has to tell tissue what mattered: the lesson lies in which way it was moved while it held. That bends the round's idea: *no need has to act as teacher.* A need is a load; it decides which fibres bear.

### The lines

(1)  p = softmaxₖ( n·(n − nₖ) − ½|o − oₖ|² )

(2)  T ẋ = B (J[w, x] − x) + Σₖ pₖ (rₖ − x)

(3)  ṙₖ = pₖ [ (x − rₖ)·ẋ ]₊ (x − rₖ)

| Sign | What it is |
|---|---|
| x = (o, b, n) | How she is now. o: what she takes in, her own face, voice and doing, and an inner part without names. b: how her body's lacks stand. n: the same lacks as felt |
| rₖ = (oₖ, nₖ) | The form in which fibre k was laid. K fibres together are the ground. None is attached to b |
| pₖ | The share of the load that fibre k bears |
| w | What the reading part hands over, as numbers without names, and a constant 1 |
| J | What world and body push her towards. Its rows for b, n and the first reactions of the face are inborn, the others trained |
| T, B | How slowly each part moves; how firmly world and body hold it against the fibres |
| [ ]₊ | The value if positive, otherwise zero |

(x − rₖ)·ẋ says how fast fibre k is being stretched. There is no rate of learning and none of forgetting: line 3 runs on how far she is moved, not on the clock.

## 2. State, trained, lived, inborn

- **State:** x. **Lived:** all rₖ.
- **Inborn:** the needs, as rows of J and entries of T. "Fills with time" is an entry from the constant 1, "set off by an event" one from w, "shifts others" one from lack to lack; "made of others" gets no row. Source: evidence/04. *This table is much the largest thing put in by hand.* Sweet, hurt and a voice are rows of the same kind.
- **Trained:** the other rows of J, which also set the scale of what she takes in; T and B for o; the oₖ of the first day.

| Numbers left over | Origin |
|---|---|
| K and the length of x | **Chosen, 2.** As large as the machine carries |
| The 1 in front of line 3 | **Chosen, 1.** A lone fibre gives way at about the distance where its bearing falls off. No other scale absorbs it |
| B for the felt lacks: how far expectation colours a lack | **Chosen, 1.** No source found |
| Each lack measured by its usual spread in people | **A decision.** It fixes what hunger weighs against a slight |
| nₖ = 0 on the first day | **A decision:** nothing lived yet. It has consequences (4C) |
| Speeds of the needs | Known in order of size for food, water, sleep, company. For roughly twenty, mostly those set off by an event, the fading is blank: open gaps |

Four bare numbers, two decisions, about twenty gaps. The aim of none is not reached.

## 3. How it is trained

**On what.** Seamless Interaction (over 4,000 hours, by its abstract). Each of the two people is taken in turn as "she"; the other's face, voice and turns are w.

**With what goal.** Her own face, voice and turns, as line 2 lets them run, should come close to what that person did next: squared error, each channel by its own spread. A whole session runs without a reset, the ground wearing by line 3, and the error is differentiated through all three lines back to the ground of the first day. So training looks for a newborn ground and scales in which being worn by the first half helps in the second. Nothing asks for smiles, attention or time.

**What recordings teach.** How faces, voices and turns go together; inner parts as slow as a session.

**What they cannot.** Lacks are not recorded. The inborn rows run on what can be seen (being answered, turned to) and are not corrected. What eases *her* is only lived. And the recorded partner answers the recorded person, not her.

## 4. What comes out by itself

### A. She wants him, and he does not want to

Three measures: y, how far she turns to him; v, how far he is turned to her; c, her felt lack of company. Fibres A come from evenings on which she went and he was there: (y 2, v 2, c 0). Fibres Q come from evenings apart in lack: (0, 0, c 1). Now he has turned away: x = (0, 0, c).

- Load of A: c·c − ½(4 + 4) = c² − 4. Load of Q: c(c − 1) = c² − c. With m fibres of each kind, the odds are m_A e⁻⁴ to m_Q e⁻ᶜ.
- One of each: at c = 1, A bears 1/(1 + e³) = 0.05, and she stays. At c = 4 it bears 0.5, at c = 5 0.73, and she goes although he turned away.
- Twenty of A to one of Q: halfway lies at c = 4 − ln 20 = 1.0. Someone nearly always welcome goes at a small lack.

*What I put in:* that lack pulls towards forms without lack is the first term of line 1. His turning away is only distance, so it weighs something and is no bar.

*What I did not put in:*

1. **Having been content alone makes her leave him be, however large the lack.** Let her have lived evenings beside him while he was busy and she lacked nothing: fibres L at (0, 0, c 0), with load c². The odds of A to L are m_A e⁻⁴ to m_L, *and c has dropped out.* More lack no longer makes her more insistent.
2. **What a bad evening does depends on how thick the bond is.** He is cross, and she is dragged 2 units away from where m fibres, sharing alike, hold her. With s the way travelled and d the stretch, line 3 gives d′ = 1 − d²/m, so d = √m · tanh(s/√m), and each fibre has moved s − d. For m = 2: 2 − 1.414 · tanh(1.414) = 0.74. For m = 20: 2 − 4.472 · tanh(0.447) = 0.12. The thin bond shifts six times as far. For small s the shift is s³/(3m): trifles leave next to nothing.

Point 2 agrees with an opened finding: swings in anxiety about a partner, also after fights, are larger in newer relationships (R03.3, abstract). For avoidance no such calming was found, which these lines cannot explain.

She had to live first: evenings with him, and evenings apart, in lack or content.

### B. The second blow

One fibre bears alone (p = 1) and lies at 0. A blow drags her to 2; then ordinary life brings her all the way back.

- Out: d = tanh(2) = 0.964, so the fibre lies at 1.036.
- Back: nothing gives until she passes the fibre. Then the way is 1.036, d = tanh(1.036) = 0.776, and it lies at 0.776.
- The same blow again: the way against it is 2 − 0.776 = 1.224, d = tanh(1.224) = 0.841, so it lies at 1.159. Back: tanh(1.159) = 0.821, and it lies at 0.821.

The first blow left 0.776, the second added 0.045, about a seventeenth. In muscle too, one bout protects against the next (Yu 2026: 35 studies, pooled g 1.18 for strength, differing widely).

What I had not expected: the second way out is 39 per cent shorter *because part of the blow has stayed in her.* In 2,069 older adults over 13 years the same pair was found: each earlier bad event made the next add less, while the usual low mood rose (R05.2). "Toughened" and "a little sadder" are one movement here. *Against it:* in the study every event raised the low mood; in mine the second hardly does. And after depression the opposite is found, strain bites harder (R05.5). That does not come out.

### C. The one who is not there

He is away: the world holds v at 0. Company runs low and c rises.

- *Longing.* With one A and one Q, A bears 0.05 at c = 1 and 1/(1 + e) = 0.27 at c = 3. It pulls y: she turns to the door. It pulls v, which the world holds: she half sees him. A wish for something absent is *a fibre pulling at an end that does not come.*
- *What it costs.* While c rises, x moves away from "with him, nothing lacking", and A gives, towards "without him, in lack". The amount is roughly ∫ p c dc from 0 to 3. At c = 0, 1, 2, 3 the products are 0; 0.047; 0.238; 0.807, so the area is 0.047 + 0.238 + 0.404 = 0.69. A lone A goes 1 − e^(−0.69), one half of the way. Of twenty against twenty, each goes 1 − e^(−0.69/20), 3 per cent.
- *When c no longer rises, nothing wears any more.* What is left stays.
- *When he comes,* she moves the way A pulls, and in A nothing tears.

If he never comes back, not time wears the bond but each new rise of lack in a life without him: much at first, then less, because a fibre drawn into lack bears less. The *shape* agrees with what was read about loss (R10.1, R10.11, R22.1); the speed cannot be compared.

And one odd thing: ways never lived carry nₖ = 0. In great lack she is drawn to the untried that lies near, as if it were good. It looks like hope, *but comes only from the blank start.*

### Mood, and one evening

A **mood** is no extra quantity. After something has dragged her, the fibres that gave lie close around where she now is and bear in every situation near it. **One evening** is a thin strand: as she leaves the thick of her fibres, softmax sharpens with distance and only a few edge fibres go along. An evening like all others takes none out of the bundle and cannot be recalled apart.

## 5. What comes out wrong

1. **Rest does nothing.** This is the worst: it is half of my row. A bad day followed by a still night leaves her exactly as bad; in people such strain fades over hours and days (R05.11). The same experience spread over weeks lasts far longer in people (R17.7, R17.8); here it does not. Rats' bone formed over twice as much with eight hours between loadings as with none (Robling 2001). Fibres torn but not yet laid anew would bring rest in, at the price of a fourth line. I leave it out.
2. **A foretaste of hurt does not hold her back.** If she once pressed on and was snubbed, that fibre bears a little as she turns to him and draws her *felt* slight up before anything has happened. But this only stops the snub fibre from bearing. A and Q both carry no slight, so their odds do not change. She winces and goes on. What restrains her is only that the snub drew fibres out of A.
3. **She takes "I was well there" for "it did me good".** A fibre is a form, not a cause. If she had just eaten and sat by the window, hunger will draw her to the window. Only slow inner parts could hold before and after together, and recordings teach these for a session at most.
4. **Holding still teaches nothing.** Maximal pulling without stretch protects muscle for up to four days (Lima 2015). Here it leaves no trace.
5. **Repetition soon stops thickening a habit** (B). In people a daily act goes on becoming more automatic for about two months (R16.1).
6. **Good and bad weigh the same.** Between groups, bad meetings count for more (R17.9).
7. **Trembling wears her.** Small jerks far from a fibre add up, since only the way out counts. The shake of a face tracker would count too.

## 6. How she is changed by living, and on what it rests

| What changes | Finding | Opened |
|---|---|---|
| Only what is overpowered while bearing | Damage follows active stretch, not force (Lieber and Fridén 1993, 10.1152/jappl.1993.74.2.520). *Fits half:* in mine the share borne matters too | Abstract |
| The first time does most | Yu 2026, 10.3389/fphys.2026.1815013 | Full text, parts |
| No fixed target; the zero moves with what was lived | Bone's reference state shifts with its history (Turner 1999, 10.1007/s002239900734). In 15 weeks of loading, bone answered in the first weeks, then stopped, in proportion to the *first* peak (Schriefer 2005, 10.1016/j.jbiomech.2004.08.017) | Abstracts |
| Steadier and sadder together | R05.2 | Project reading |
| Thick bonds shift less | R03.3 | Project reading, abstract |
| A lasting state of life shifts her, a single event hardly | R05.12. *Only partly here:* one large blow leaves too much | Project reading, abstract |

## 7. Nearest relatives

- **Attention and modern Hopfield networks** (Ramsauer 2020, arXiv 2008.02217; abstract, a glance at the rest). Without lacks, lines 1 and 2 *are* such a network: retrieval by softmax over stored patterns. New are the lack term, which prefers forms *unlike* the present exactly where she lacks something, and a state held by world, body and memory together.
- **Titans** (Behrouz 2024, arXiv 2501.00663; abstract and memory section). Nearest in purpose: it writes while living, more when surprised. It needs an error between stored and actual and gates for writing and forgetting; mine has neither. But "stretched against its pull" is surprise by another name.
- **Moving prototypes.** pₖ(x − rₖ) by itself is ordinary soft clustering. *Only the bracket in line 3 is mine.*
- **State-space models** have transitions that are trained and then fixed; hers are what living wears.
- **Directed aging** (Pashine 2019, arXiv 1903.05776; about the first half). Nearest in its field: a foam held under strain changes where it is stressed, over time, *while it is held*. Here a fibre gives only while drawn further.

**Richness.** What bears depends on all of x at once, by content. With a single fibre for each outer situation, both points in 4A vanish.

**If taken away:** without the bracket, quiet good times wear her like blows. Without the lack term, his turning away decides by distance alone. With line 3 frozen, the second blow is like the first.

## 8. What I would defend, what I doubt

**To the last:** the bracket. She changes only where something in her held and was overpowered. No rate, no reward signal, no forecast set beside an outcome, and still the first time weighs most, a bond bears a bad evening by its thickness, and absence wears only while lack grows.

**What I doubt most:** that a living being can do without the clock. My own field says that tissue is built in the rest *after* the load, and my lines have no after. Second, the inborn table: with its many blanks, much of what looks like her character may come from numbers nobody has measured.

**Reading.** Papers came through Europe PMC's service for programs, preprints from arXiv. Read as abstracts only: Robling 2001 (10.1242/jeb.204.19.3389), Lima 2015 (10.3389/fphys.2015.00300), Seamless Interaction (arXiv 2506.22554). No site refused. Not looked for: studies of one bond through many short absences, or of faces in A, B or C. The sums are by hand, with a calculator for single values of tanh.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
