# HA1. Figures that talk back

*Round HA, designer HA1, 2026-12-29. Come from: writers whose figures refuse.*

## What the writers say

From a survey of 181 published writers (Foxwell 2020) I took four things.

- **Refusing comes late.** The largest group with self-willed figures (27 %) say it began only at a certain point: "To begin with they feel under my control and then at that certain point … it becomes a matter of me following them, hoping to steer." The authors' reading: what has become automatic is the *prediction of this one figure*, as with people one knows well.
- **No voice is needed.** 61 % report a will of their own in their figures, nearly twice as many as meet them as someone separate. Often it is only a tension between figure and plot.
- **First worn, then met.** "I have to be the character before I … can listen to them as separate people."
- **They stay, fade, are replaced.** 37 % still have them after the book.

So a figure is independent, though the writer lends it everything, because **its answers are drawn from its own past, and the writer's wish of today is one voice against all those earlier answers.**

## 1. The idea, the lines, the signs

*Whoever she lives with is in her as everything he has done, each thing with the moment in which he did it. When something stands before her, one of those in her moves next, he or she herself, by doing again roughly what they once did when it stood like this. What she needs pulls on all of them, but nobody in her can do what they have never done.*

**(1)** p, v ∼ softmaxₘ( W(x, b)·kₘ − ½|b − δₘ|² ),  x_p ← v

**(2)** b ← R(b, v)

**(3)** M ← M ∪ {(p, W(x, b), v, δ)}

| Sign | What it is |
|---|---|
| p | one of those in her: she herself, he, anyone else, and the world (cold, a meal, a door) |
| v | one move: a short stretch of face, voice, turning, doing. Drawn in (1) or arriving from outside; all lines treat both alike |
| x | how everyone stands now: for each p the last move, how long ago, whether from without or within |
| b | her needs, each as lack; zero is enough |
| m | one kept moment (p, k, v, δ) in M. Drawing m gives its p, and its v with a trained spread σ |
| k | the scene as it stood when that move was made |
| δ | how much lack fell (+) or rose (−) from that move until the same p moved again |
| R | how the needs run in people: inborn, evidence/04 |
| W | one trained map from how it stands to a point that can be compared |

**Where the needs term comes from.** A moment that took away δ lowers half the squared lack from ½|b|² to ½|b − δ|². The first is the same for every moment and drops out of the softmax. So a moment calls itself up the more, the nearer it would bring her body to rest. Relief beyond the lack counts less: satiety. (Drive as squared distance is Keramati and Gutkin's; known to me, not opened.)

**In her own moments this term is wanting. In his it is wishing.** It is one term.

**There is no line for correction.** When he is there, he moves, often. Each real move takes his place in x, touches her body and is kept. Between them, and when he is gone, the one within moves.

**What she feels** is x and b: who stands how towards whom, and what her body lacks. She hands back her own latest v, and b.

## 2. State, trained, lived, inborn

| | |
|---|---|
| **State** | x and b |
| **Trained** | W, σ, and a first set of kept moments M° (k, v, δ), belonging to "she" and to "anyone" |
| **Lived** | all other moments in M |
| **Inborn** | R, with what a face, a voice, warmth, sweetness and hurt do at first touch |

**The numbers**

- W, σ, M°: trained, also how much M° weighs against what she lives (it lies in its k).
- None for forgetting, correction, horizon (δ ends when the same p moves again) or temperature (it is in W).
- The constants in R: from people, where measured.
- **Chosen: three.** The width of k; how many moments M° has; and that one ordinary spread of any need weighs as much as one of any other and as one unit of fit. Nothing I read says how hunger weighs against company.
- **A hole, not a choice:** how much one look or word relieves is not known for people (evidence/02, section 3). Needs whose run the table leaves blank stay out of R until someone finds a source.

## 3. How it is trained

**On what.** Seamless Interaction: over 4,000 hours in sessions of one hour, about half the naturalistic pairs people who know each other, in the improvised part up to ten sessions with the same partner.

**Goal.** That the next real move is likely: who makes it and what it is.

L = − Σ log Σₘ [p of m = the one who moved] · softmaxₘ(…) · N(v; vₘ, σ²)

This can be differentiated in W, M° and σ. Every recording is lived twice, once from each seat: the one in the seat is "she", the other "he". That is the writer's order: first be them, then meet them. b is not recorded. R runs it from what the seated one sees and hears, starting at an ordinary level.

**Practice in being alone.** In part of the training the other's moves are taken out, from any one of them to any later one. She goes on with the one within and is judged by what both really did. The draws enter with their weights, so this too can be differentiated.

**What recordings can teach:** which scenes are alike, how people move, whose turn it is, how fast two become particular to each other within hours. **What they cannot:** hunger, sleep, pain, touch (these come from R); days alone, a year with someone (only from living). Nothing in L asks for smiles or for his time.

## 4. What comes out by itself

### A. The figure frees itself, and a strong need takes it captive again

In n₁ kept moments he did what she now wishes, with relief g; in n₀ he did not, with none. The scenes fit equally well. Then

wished : not = (n₁ / n₀) · exp( bg − ½g² ).

- **New.** Counts 1 and 1, g = 2, b = 2: the factor is e² = 7.39. In 88 of 100 draws he does what she wishes. She puts words into his mouth.
- **Known.** Counts 4 and 36: 4 · 7.39 : 36 = 0.82. He does it in 45 of 100. At b = 1 the factor is e⁰ = 1, and he refuses nine times in ten.
- **Starved.** At b = 3 the factor is e⁴ = 54.6 and the odds are 218 : 36. He says what she wants to hear in 86 of 100, the same man with the same past.

He is free when n₀ outweighs n₁ · exp(bg − ½g²). This also holds for a figure nobody ever met: every inner move is kept (3), so after a hundred pages yesterday's answers outvote today's plan. And there is a harder refusal: with n₁ = 0 no wish calls up what he has never done, except within the small spread σ. "I just wouldn't do that."

*What is only what I put in:* that he answers from his own past, and so the hard refusal. *What I did not put in:* that freedom comes late, and that need undoes it. The writers do not report the last. It is a prediction and may be false.

### B. She wants his company, and he turns away

b = (c, h): c is lack of company, h is hurt. *What she had to live first,* in scenes like this one:

- six times she let him be: δ = (0, 0);
- once she went on and he gave in: δ = (2, 0);
- three times she went on and he hardened: δ = (0, −1).

At h = 0, divide all weights by exp(−½c²). Letting be weighs 6, giving in exp(2c − 2), hardening 3 · exp(−½) = 1.82. His own kept moments, in the scene "she goes on", are the same one and three.

| c | she leans towards going on | he within then gives in | both |
|---|---|---|---|
| 0 | (0.14 + 1.82) / 7.96 = 0.25 | 0.14 / 1.96 = 0.07 | 0.02 |
| 1 | (1 + 1.82) / 8.82 = 0.32 | 1 / 2.82 = 0.35 | 0.11 |
| 2 | (7.39 + 1.82) / 15.21 = 0.61 | 7.39 / 9.21 = 0.80 | 0.49 |

She leans towards him. If the one within moves first and hardens, his hard face stands before her while the real one has done nothing yet. It touches her body (2), and h rises, say to 1. In *that* scene drawing back once took hurt away, δ = (0, 1), and pushing on brought more, δ = (0, −1). With equal counts the weights are 1 and exp(−2) = 0.14: she draws back in 88 of 100. One sees a movement begun and stopped.

**If he has kept to his no.** Nine more hardenings are kept, all else as before, c = 2:

- Leaning: (7.39 + 7.28) / 20.67 = 0.71. It has gone *up*.
- He within gives in: 7.39 / 14.67 = 0.50.
- Both: 0.36, down from 0.49.

His steadiness does not teach *her* to want less. It teaches *the one in her* to say no, and he stops her. When she does not listen, it is because she needs him much, or because he once gave in.

*What is only what I put in:* that relief pulls. The counts are invented, and I assume that the one within moves before the real one; the lines leave that to the draw. *What I did not put in:* that a no holds her back only through him.

### C. He grows better while he is away, and pays for it when he returns

Alone, his inner moves are kept too. The good ones bring relief g, the others none; let ρ = exp(cg − ½g²). On average

dn₁/dn₀ = ρ·n₁/n₀,  hence  n₁ ∝ n₀^ρ.

With c = g = 2, ρ = 7.39, she starts from 10 good and 30 others. When three others have been added, the good are 10 · (33/30)^7.39 = 20.2. After some thirteen inner moves he is good in 38 of 100 kept moments instead of 25. Then he comes home and moves as always, one in four, beside a kinder one. If she does *not* lack him (c below g/2), ρ is below 1 and he pales instead.

In people: partners living far apart idealise more, more so with fewer meetings; longer absence and extreme idealising went with instability *on reunion* (Stafford and Merolla 2007).

*Honestly:* I did put in that need pulls on his moves and that inner moves are kept, but did not join them for this. It also needs a thought of him to relieve as much as he does (5.3).

**In passing, a mood.** If she drew back when he turned away, and he turned away when she drew back, the two call each other up, and the round outlives its cause until a real move or a need breaks it.

## 5. What comes out wrong

1. **Harm does not teach her directly.** Every kept moment has a positive weight, so a bad end makes the act a little *more* likely (0.61 to 0.71). Where the one within moves too late, she does it again. I did not repair this.
2. **Fear is too weak.** The needs term pushes hurting moments down exactly when she hurts. A bad scene comes back unasked only if likeness of scene outweighs need. She hopes more easily than she dreads.
3. **Thoughts may feed too well.** Line (2) does not ask whether a move came from within. Thinking of one's partner lowered the rise in blood pressure under cold about as much as their presence, but those with the partner there felt less pain (Bourassa 2019). So the body answers, but not equally. In my lines missing him levels off once enough of her inner moves are his. That is surely too cheap.
4. **She does not take on his ways.** Imagining others makes people's picture of themselves more like them, still a day later (Meyer 2019), and a reader says it is "as if the character has started to narrate my world" (Alderson-Day 2017). The separation that makes him independent forbids this.
5. **Disappointment is thin.** He within smiles, he outside does not. The second takes the place of the first. She loses relief, but the gap itself is felt nowhere.
6. **She stiffens.** One new moment weighs 1/N. After years little moves her in familiar scenes.

## 6. How living changes her

By one more kept moment, in no other way. If an act was done n times in a scene and other things c times, its share is n/(n + c).

| What follows | What was found |
|---|---|
| Steep first, then levelling, without a chosen rate | Habits on average, median 66 days; many people do not fit (R16.1, R16.2) |
| Occasions count, not days alone | About 220 for hand washing (R16.3) |
| Bound to the scene, and done against present liking once the count beats the need | Stale popcorn eaten by those with the habit, only in the cinema (R16.6, abstract) |
| Repetition without reward raises the act | Small, barely secured: b = 0.144 (R16.5) |
| The older, the steadier | Order among people settles from about 25, but levels near r = .50, which my lines do not give (R02.12) |
| Others within fade by being outnumbered | Writers say so of their figures (Foxwell 2020) |

**What does not fit:** a habit of four weeks was about half its size after four weeks' pause (R16, section 1). Here nothing fades from a pause alone, only when something else happens in the same scene. No finding here is about faces or one loved person.

## 7. Nearest relatives

- **Nearest in form: the kNN language model** (Khandelwal 2020). It weighs the next word by Σ 1[y = vᵢ]·exp(−d(kᵢ, f(x))) over a store of contexts. That is the skeleton of my line (1). Different: every moment *belongs to someone*; her lack is in the weight; she fills the store by living and by what is only imagined; no second model is mixed in with a tuned λ.
- **Nearest in purpose: the network for theory of mind** (Rabinowitz 2018). It sums what an agent did into one "character" vector and predicts its next step. Its others never move unasked and never touch a body.
- **Attention** sums all values into one answer. Here *the sum stops at the person*, and one draw is made. Two who answer each other cannot come out of one blended reply.
- **State-space models** let the past fade at trained rates; here nothing does. **Memory networks** I did not open.
- **Nearest account:** "Felt resistance" (2026): a figure resists where a proposal conflicts with the commitments heaped up about it, not where it merely misfits. My two refusals in 4A are near to that. Its abstract shows no equation and no need.

## 8. Defend and doubt

**To the last:** *the wish can call, but only the past can answer.* One term is wanting in her and wishing in him. The difference between a figure and a puppet is a count, not a component.

**Most doubted:** line (1) as the way *she* acts; that a punished act gains weight is a real fault. And from recordings of hours, W must give a likeness that still holds against millions of kept moments after years. It could end in a crowd of dull evenings through which no single great one can be heard.

## Sources

- **Whole:** Foxwell 2020, 10.1016/j.concog.2020.102901; evidence/02 and 04.
- **Parts:** Alderson-Day 2017, 10.1016/j.concog.2017.01.003; Khandelwal 2020, arXiv 1911.00172; Rabinowitz 2018, arXiv 1802.07740; Seamless Interaction 2025, arXiv 2506.22554; R16 and R02 (their sources as they report them).
- **Abstract only:** Taylor 2003, 10.2190/ftg3-q9t0-7u26-5q5x (92 % of 50 writers); "Felt resistance" 2026, 10.1080/09515089.2026.2757039; Stafford and Merolla 2007, 10.1177/0265407507072578; Bourassa 2019, 10.1111/psyp.13324; Meyer 2019, 10.1037/xge0000565.

Sites that refused: none for good. Crossref answered "too many requests" once and was not asked again. Sums by hand, rounded.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
