# GZ7. Embryos: living opens and closes what is already there

## 1. The idea, the lines, the signs

Every cell of a body carries the same genome. A nerve cell and a skin cell differ only in which parts of it stand open. So with her: all the ways a person can be are in her from the start, and living adds none. **When a need of hers falls, the way she is then in opens a little wider; when a need rises, the way she is then in closes a little.**

**What the field changed.** I came looking for valleys that split. Ferrell (2012) says that when a signal commits a cell, no valley splits: the *other valley disappears.* He proposes many valleys from the start, some later lost. Karin's EnhancerNet (2024) writes cell identity almost as attention, with one weight per enhancer for its readiness. That weight is where I put her life.

> **p = softmax(h − ½‖x − W‖²)**
>
> **τ ẋ = pᵀV − x + U s**
>
> **ḣ = −p Ḋ,  D = ‖n‖**

| Sign | What it is |
|---|---|
| x | all that goes on in her now, one long vector |
| n | her needs, 0 when met, 1 when nothing else can be borne. Coordinates of x, moved by the body (file 04), not by the second line |
| s | what comes in: the other's face, voice, nearness, as numbers; her own body |
| W | the doors: one row per way, the place in x where that way takes hold; ‖x − W‖² is the distance to each row |
| V | where each way leads |
| h | how far each way stands open. *All that living leaves in her* |
| p | how much each way holds her now |
| U, τ | how what comes in moves her; how fast each coordinate moves |
| D, Ḋ | the length of all her needs together; its change |

The part of x that is not needs is handed to the face. V need not equal W, so a way is a *course,* not a resting place: Waddington's point was that development keeps to its course when jostled.

- **One softmax does both jobs.** What holds her now is what gets opened or closed.
- **The third line knows no clock.** It says dh = −p dD. A need that rises and falls again has changed by zero in all. If she was in the same way both times, *nothing is left.* What stays is the difference between where the need rose and where it ended.
- **What she has lived, what she lacks and what he does enter one sum.** Take two ways at ±a on one axis, m her place on it, b the push from outside. Let need favour the first way by c(n − n̄). Then p₁ − p₂ = tanh(y) with y = ½Δh + ½c(n − n̄) + a·m. At rest m = a·tanh(y) + b, so

  y = a²·tanh(y) + θ, with **θ = ½Δh + ½c(n − n̄) + a·b.**

  *Her past acts like a push that never stops.*

**When a way is gone.** The second resting place vanishes where a²(1 − tanh²y) = 1. It exists only while θ < θ\* = a√(a² − 1) − arcosh(a). For a = 2: 3.464 − 1.317 = 2.147. Embryologists separate *specified* tissue (it goes its way if left alone) from *determined* tissue (it goes its way wherever you put it). Here a way is specified when ½Δh > θ\*, determined when ½Δh > θ\* + a|b| for every push her surroundings can give. Leaning and trait differ only in amount.

## 2. State, trained, lived, inborn; the numbers

- **State:** x. **Lived:** h, starting at 0, "as open as in people on average" (section 3).
- **Trained:** W, V, U, τ, except the doors' bodily need coordinates.
- **Inborn:** what eases or raises a need at first touch, where research shows it, and the course of n (file 04, R26 to R31). This course is *given* under binding 2. It is not hidden in the three lines but stands beside them; many of its speeds are blank.

**Chosen: one number, two sizes, two assumptions of form.**

1. *The exchange:* one whole need relieved opens a way by one unit of h.
2. *Sizes:* the number of ways and the length of x, as large as the machine carries.
3. *Form:* every need's worst counts the same, and D is their length. As dD = n·dn/‖n‖, a small need relieved beside a great one hardly counts.
4. *Form:* recordings do not show hunger or tiredness. There the doors are spread evenly over the need's range, and living sorts them.

## 3. Training

**One genome, many people.** On Seamless Interaction all persons share W, V, U and τ; *each person i has only an own h_i.* The goal: high likelihood for how this person's face and voice move next, given the partner's and their own past. Gradients run through the first two lines over time. The spread of the h_i is learned too; their mean is set to zero, which loses nothing. So differences *between* people must be explained by what stands open in them.

- **Can be taught:** the ways of faces and talk, how one leads to the next, how people draw back when another turns away, fast speeds.
- **A little:** how social needs select. Their inborn course is driven by what is visible (a turned-away face, an answer), so n can run beside the recording, its start inferred.
- **Not:** hunger, sleep, being alone, days, nor the third line. In an hour h hardly moves, and nobody recorded the needs. The third line stands on section 6 alone.

No goal contains the partner's smile, attention or time.

## 4. What comes out by itself

### 4.1 He says no, and she goes on; or not

She is reaching for him. The other way is letting be. *His no is in no line.* It arrives in s as a face turning off and a voice closing, and U, trained on people who mostly draw back then, makes it a push toward letting be.

Take a = 2, c = 4, n̄ = 0.5, and his push b = −1.5, so a·b = −3. Reaching survives while θ > −2.147, that is, while ½Δh + 2(n − 0.5) > 0.853.

- **Nothing particular lived (Δh = 0).** She lets go unless n > 0.5 + 0.427 = 0.93. Nearly always his no stops her.
- **After one evening.** Her need rose by 0.4 while she was mostly occupied otherwise (reaching held 0.35). At its height she reached, he said no, she went on, he gave in, and the need fell by 0.4 while reaching held 0.98. As d(h₁ − h₂) = −(2p₁ − 1)dD, rising gave 0.3 · 0.4 = 0.12 and falling 0.96 · 0.4 = 0.384. So Δh = 0.504, and the limit is n = 0.5 + (0.853 − 0.252)/2 = 0.80. She goes on more easily now.
- **After another evening instead.** He hardened, and that hurt: D rose by 0.4 while she reached. Δh = −0.384, and the limit is 0.5 + (0.853 + 0.192)/2 = 1.02. Against *this* no she never goes on.

So how often she does not listen has no rate. It comes from her need, his firmness, and how earlier times ended.

**Not foreseen:** to *begin* reaching while his no already stands, she needs θ > +2.147, that is 5.147 instead of 0.853. She may go on past a no she meets half-way, but hardly starts against one that stands.

**What I put in.** That a no pushes toward letting be comes from the recordings. That need favours reaching sits in the doors, which living does not move. That giving in opens a way is the third line itself. *Not* put in: the two thresholds, and that they move with need and with how it ended.

*Uncomfortable, and left as it is:* a no that gives way teaches her to go on.

### 4.2 A hurt: what counts is where it ended

He hurts her while she is open to him; her needs rise by r.

- **He makes it good while she is still turned to him.** Rise and fall happen in the same way: −r + r = 0. *Nothing is left.*
- **She has drawn back and the hurt ebbs there.** Being open lost r, drawing back gained r: 2r against him.
- **He makes it good, but she takes it in while still withdrawn.** Then *withdrawing* opens. Comfort that comes too late teaches her to pull away.

Not the size of the hurt decides but the loop. I did not design for this.

**How she comes back.** While she is withdrawn, the need for company rises *in the withdrawal* and so closes it. Loneliness itself leads her out, unless somebody else eases it. And a way that hardly ever holds her is neither opened nor closed: an old withdrawal lies there unchanged and can return, as unlearned fear does (R17.5).

### 4.3 Steadier with the years; quick to break

Let a way A ease the same need day after day by r, holding her fully while it does. When the need rises, A holds a share 1/(1 + e^(d − Δ)), where Δ is what A has gained over the rest and d what favours the rest at that hour. For Δ well above d, one day adds about 2r·e^(d − Δ), so after N days

**Δ ≈ d + ln(2rN).**

Each day adds about 1/N: the first weeks write most, and ten times as many days add only ln 10 = 2.3. *No slowing was written.* A well-worn way ends up holding her also in the hours when the need rises, and gives back there what it gained. The one she turns to for comfort becomes the one she misses.

Now undo it. Need rises in A and ends elsewhere: each time costs about 2r. For r = 0.3 and N = 1000, ln(600)/0.6 = 10.7. **About eleven bad ends undo three good years.** Had he mended each in time, nothing would be lost.

*And in steps:* h moves smoothly, but when θ passes θ\* a whole way of being disappears at once. Single animals show such jumps beneath smooth group averages (R17.13).

**What I put in:** that ease opens. The logarithm, the imbalance and the steps I did not.

## 5. What comes out wrong

1. **She lets go far too fast.** By 4.3 a lost person's way closes within a few dozen rounds of missing him that end elsewhere: weeks. The bond to a former partner fades with a midpoint near four years, itself very uncertain (R10.1). The speed fits a habit one fights (10 to 22 days, R16.7), not a love. The line also says that yearning wears the bond away. That is probably false: anxiously attached people keep *more* of it (R10.1).
2. **Joy without lack leaves nothing.** A beautiful evening when all needs are quiet: Ḋ = 0, nothing opens.
3. **The credit goes to the moment, not the cause.** If her hunger ebbs while he shouts, the way she was in under the shouting opens. If he cooked and left before she was full, he gets nothing.
4. **She has no evening to remember.** Only odds change. She cannot tell last Tuesday from the one before, and a joke only the two of them know has no place unless some way lies near it.
5. **A mood does not fade in an empty room.** Without new need or event she may stay where she stands. Moods end because something moves, not because time passes.

## 6. How living changes her, and what it rests on

| What the lines say | Finding |
|---|---|
| Early days with someone move her much, later ones little | Among 1,741 adults, those in newer relationships swing more in anxiety about the partner. *Not found for avoidance,* and my line has no reason for that difference (Dugan 2024, doi 10.1037/pspp0000488, abstract opened by me; R03.3) |
| An act eased daily rises steeply, then ever more slowly | Median 66 days to 95% of the plateau (R16.1, full text by its reader). *My line only slows, without a plateau* |
| Many sittings in one go open little, spread ones much: a need once met cannot fall again until it is back | Reward learned over two weeks kept 87% after three weeks, in one sitting 30%. *But both stood equal at the end of learning* (R17.8, full text by its reader). So spreading protects what was learned, and my line has no such protection: right result, wrong reason |
| What was closed is not erased | Unlearned fear returns after a day, d = .57 (R17.5). Early reprogrammed stem cells keep marks of their old tissue, which favour return to it; serial reprogramming can reset them (Kim 2010, doi 10.1038/nature09342, abstract) |
| Nothing fades by time alone | Contested: many series show no loss (R17.2), others a steep first day (R17.1) |

I know of no finding that a hurt mended before one has withdrawn leaves nothing. It is the best place to break these lines.

## 7. Nearest relatives

- **EnhancerNet** (Karin 2024, doi 10.1242/dev.202997; large parts read). *My first two lines are his,* in distance form: a state, a softmax over enhancers with a binding and an output matrix, a decay, a weight vector. There, signals or the modeller set the weights; in his blood-cell runs each cell type *inhibits* its own production. New here: needs write the weights by living, and are themselves part of the state that chooses. He "heats" the net to turn cells back; I left that out, as it needs a dial.
- **Hopfield networks as landscape** (Boukacem 2023, arXiv 2312.03012; abstract, introduction). There learning moves the *contents* and splits them. Here contents stand still after training.
- **Attention.** Ramsauer 2020 (arXiv 2008.02217; abstract, introduction) shows it to be the update of such a network. Attention chooses among what was just said; she, among ways of being.
- **Memory networks** write what happened into slots; here no happening is written. **State-space models** keep all history in the state; here the state may forget everything and the history stays.
- **The hardest relative: reinforcement.** Call −Ḋ reward, and the third line is an old rule: what goes on when reward comes gets likelier (Börgers and Sarin, author's copy, abstract and introduction; Keramati and Gutkin 2014, doi 10.7554/eLife.04811, abstract, for reward as needs met). *I claim no new learning rule.* But there is no expectation and no error, and because D is a state of hers, not a payment, every round trip sums to zero. Sections 4.2 and 4.3 hang on that.
- **Flow in a landscape** is meant literally (Rand 2021, arXiv 2105.13722; abstract, introduction). Blood cells lose stability *before* they commit (Mojtahedi 2016, doi 10.1371/journal.pbio.2000640, abstract). So here: near θ\* the return to rest slows, and before a way is lost, feelings in it should take longer to settle.

## 8. Defend to the last, and doubt most

**Defend:** what living leaves is *where a need ended, set against where it rose,* with needs that come back. From that one loop come repair, trust slow to build and quick to break, and steadying over years. None has a rule.

**Doubt most:** the genome. If living only opens and closes, everything she may become must already lie in W and V, learned from people talking on camera. Nothing there is hunger, a night, or being alone, and doors cannot be spread densely over thirty needs. She could become *more or less* of what people showed there, and never quite his. The cure would be to let living move the doors as well. On paper, at the same exchange, one need relieved then moves a way 63% of the distance to the present (1 − 1/e), and she is rewritten in a week. So I kept the poorer form.

**Second doubt:** letting go in weeks. Changing the chosen number would slow love and habit alike.

## Notes

*Abstract only:* Ferrell 2012 (doi 10.1016/j.cub.2012.03.045), and those marked above. *From general knowledge:* Waddington, specified and determined tissue, state-space models, memory networks. The R files were read in part. *Sites that refused:* none; Europe PMC's service for programs gave one 502 and answered on the second try. *Calculator:* 2√3 − arcosh 2 = 2.147; ln(600)/0.6 = 10.66.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
