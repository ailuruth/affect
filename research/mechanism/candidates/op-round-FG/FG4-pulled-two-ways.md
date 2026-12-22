# FG4: Pulled two ways

Designer FG4, round FG, 2026-12-22. New field: animal behaviour, acts in conflict. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The answer in short**
- **The operation can already do a third thing when it is pulled two ways, and nobody had noticed.** The reason is the averaged *product* in line (1). The lines stay as they are.
- **When it happens:** when each pull closes the other's way more than it opens its own. Then both ways are nearly shut, and what was always possible comes through.
- **The conflict itself never has to be in the recordings.** It follows from what each pull does alone. That is the difference from a place that was trained for the conflict.
- **Added draws (the sum tested by FG5) cannot do this at all** when both pulls are held. This is a new reason for the product.
- **The limits.** A conflict can *uncover* a third thing. It cannot *kindle* one that neither pull hurries. It fades fast with doubt. And she cannot tell from the third thing that someone was torn.

## 1. The operation

Unchanged from the brief:

$$
\textbf{(1)}\quad u^r=g^r\odot Q^{\top}\xi^{\bar r},\qquad \Lambda^r[k,i]=e^{\,\ell_{ki}+L_{ki}\cdot u^r}\prod_q\big(M^q_{ki}\cdot c_q\big)
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t[\,\sigma\Lambda^r+h^r\mathrm{diag}(Fu^r)]}\odot\big\langle D^r_s(y^r\,|\,y^r_-)\big\rangle\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p\big(y^r\,|\,\text{shown before}\big)=\sum_s c^r(s)\,D^r_s(y^r\,|\,y^r_-),\qquad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ}
$$

**Count:** six assignments (u, Λ, c, z, read, s), five trained. Added: nothing. Removed: nothing. One addition is held in reserve (§3.6). It would make seven.

## 2. What is learned

**State.** For each person, four pools of five shares, saying *how sure*. For her also one place per pool. For the pair, the numbers in z: resting face, loudness, and how much each channel moves a person.
**Inputs.** What each person shows in 100 ms windows, with its "seen" entry, and the two marks h and σ.
**Outputs.** The chances of the next look of the person asked about, and her next place.
**Parameters that matter here,** for each listening pool: the base speeds ℓ (five by five), what a look does, L (the same, for each of eight channels), and what each other pool does, M (the same, for each place of seven other pools). An entry of M below one *closes* a way. Above one it *opens* it. Nothing says in advance which it will be.

## 3. What happens when two pulls meet

### 3.1 What the field says

Tinbergen reported animals that, caught between two tendencies, preen or feed out of place. There were two accounts.
- **Overflow:** the blocked drive spills into another act. The conflict *drives* the third act.
- **Disinhibition** (van Iersel and Bol 1958; Rowell 1961; Sevenster 1961): each tendency holds down the other, and both hold down everything else. When they block each other, what was held down comes through.

They differ in one testable point. Under disinhibition, *which* act appears should depend on what else invites it at that moment. Rowell's abstract reports this for chaffinches: more stimulation of the skin gives more grooming, in conflict and outside it. The debate is not closed. Later writers object that such acts also appear under tension without conflict.

Line (1) turns out to be the second account, written as rates.

### 3.2 Two pulls multiply

Take one pool, now at place k. From there it can go to 1, 2 or 3. Two sources pull: p towards 1, q towards 2. A source may be another pool, or one channel of his look. Everything else is fixed.

**Claim 1.** For every way k → i,

> Λ(both) = Λ(p alone) · Λ(q alone) / Λ(neither).

*Proof.* Each source enters Λ[k,i] as one factor. For a held pool this is M·c. For a channel of a look it is e^{L·u}. Everything else cancels. ∎ It holds for any shares, plain or not.

Call w₁, w₂, w₃ the three speeds with no pull. Measured *against the third way*, let a pull multiply its own way by e^{x} and the other's by e^{−y}. Under both pulls, each of the two ways gets e^{x−y}. So the chance that the next move goes to 3 is

> w₃ / (w₃ + (w₁+w₂)·e^{x−y}).

**Claim 2.** *Pulled both ways, the third is likelier to be next than with no pull at all exactly when y > x. If also w₁e^{x} + w₂e^{−y} > w₁ + w₂, and the same with 1 and 2 exchanged, it is less likely than that under either pull alone.* ∎

So one sign decides:
- **y < x: she goes one way or the other,** and may swing between them.
- **y > x: she goes neither way.** If a third way is open, she takes it. If none is, she stays where she is, for longer.

*Example.* w₁ = w₂ = 1, w₃ = ½, x = 2, y = 4.

| | rate to 1 | to 2 | to 3 | chance that 3 is next | mean wait |
|---|---|---|---|---|---|
| no pull | 1 | 1 | 0.5 | **0.20** | 0.40 |
| p alone | 7.39 | 0.02 | 0.5 | **0.06** | 0.13 |
| q alone | 0.02 | 7.39 | 0.5 | **0.06** | 0.13 |
| both | 0.14 | 0.14 | 0.5 | **0.65** | 1.30 |

Each pull alone makes the third thing rarer. Together they make it the likeliest. She also hesitates first, ten times as long as under one pull. *Where every place is entered at a speed that does not depend on where one comes from, the column of chances is also the share of time spent at each place, counting only these three.*

**Not only the mean, not only a winner.** The brief says that the operation averages opposed pulls or lets one win. That is true of what she *shows* when two pools share an aspect of the look. It is not true of where she *goes*. Three outcomes are possible, and the trained x and y choose between them for each pair of pulls. If the pulls act on two pools that show in separate aspects, a fourth appears: a mixed look, each part going its own way.

### 3.3 Torn is not the same as unsure

Let *one* source be at even odds between pulling to 1 and pulling to 2. The average gives both ways the factor (e^{2} + e^{−4})/2 = 3.70. In the example the third then has the chance 0.5/(7.40 + 0.5) = 0.06.

| | chance of the third |
|---|---|
| unsure which way she is pulled | 0.06 |
| no pull | 0.20 |
| pulled both ways | 0.65 |

*Doubt averages, conflict multiplies.* A linear state, in which opposed pushes add to zero, gives the last two rows the same answer.

### 3.4 Added draws cannot do it

CCFF1 proposes that held parts add offers to the rates instead of multiplying them. FG5 is testing this form.

**Claim 3.** *If held pulls add to the rates, and neither pull alone makes the third likelier to be next than no pull does, then both together do not either.*
*Proof.* Write R for the rate to 3 and S for the rate of leaving at all. Adding means R(both) = R(p) + R(q) − R(0), and the same for S. By assumption R(p) ≤ a·S(p) and R(q) ≤ a·S(q), where a = R(0)/S(0). Then R(both) ≤ a[S(p) + S(q) − S(0)] = a·S(both). ∎

*Example.* Let each pull add 6.39 to its own way. The third has 0.20 with no pull, 0.06 under one, and **0.03** under both. The more she is torn, the more surely she takes one of the two.

An offer can go somewhere. It cannot *close* a way. Looks are different: they stand in an exponent in that form too, so two channels of one look can still close each other's ways. Only held pulls lose the ability. For FG5 this is a third kind of loss, beside mutual support and a quick part that leaves something lasting. The price of the product stays as known: agreement can talk itself into firmness.

### 3.5 What a conflict cannot do here

**1. It uncovers, it does not kindle.** By Claim 1, if neither pull alone hurries k → 3, both together do not. The rate to 3 stays at 0.5 in every row of the table. It is only no longer pre-empted. In the same way, *which* third place appears, 3 or some 4, is decided by their ordinary speeds, by his look and by what else is held, never by the conflict. This is Rowell's side of the debate. The other side is forbidden inside one pool.
   *If the third act is hurried in people,* the form can say so only if each pull hurries everything a little. Two such pulls then hurry it by the product.

**2. It needs to be sure of both pulls.** Let each source hold its pulling place with share 1 − ε and otherwise be at a place that does nothing. A closed way is then open again by at least ε. In the example:

| ε | 0 | 0.05 | 0.10 | 0.20 |
|---|---|---|---|---|
| chance of the third | 0.65 | 0.34 | 0.24 | 0.16 |

Beyond about ε = 0.14 the third is no longer likelier than with no pull. For a strong closing the limit is close to e^{−x}: *the harder the pulls, the surer she must be of both.* For the guess about *him* this is as it should be. If she does not know that he is torn, she should not expect him to act so.

For *herself* it is a price of the rule that her rates read her guess and not her place. **If she is torn inside and it hardly shows, she will act as if she were undecided.** Pulls from his look carry no such doubt. So the sharpest conflicts in living will be a look whose parts disagree, and next a look against something she plainly holds.

**3. She cannot read a conflict from its result.** If he does the third thing, line (2) says that he is at 3. The shares of p and q hear nothing of it unless they show in the same aspect, because ties between pools are not kept. So she can foretell that a torn man will fidget. She cannot conclude from the fidgeting that he is torn.

**4. The three ways must meet.** The simple form needs 1, 2 and 3 in the same pool. Across pools it works by one more step: if places 1 and 2 both close a way in a second pool, and she is at neither, that way is free. Training decides what shares a pool.

### 3.6 If people do kindle: one more pool, or the reserve

**By the lines as they are.** A place in a further pool can stand for the meeting itself. Let its odds be 1 to 1000, each pull raising them a hundredfold. Its share is then 0.001 with no pull, 0.09 under one and 0.91 under both. If that place speeds a way elsewhere by 20, the averaged factors are 1.02, 2.7 and 18.3. The last is 2.5 times what Claim 1 allows from the other three. ∎ So what one pool cannot kindle, two can. The price is a pool, a delay, and a pull at birth only if that place already shows by itself.

**The reserve.** Each listening pool gets one *meeting*: the share of p's pull times the share of q's. Both are picked by learned weights over the places held elsewhere, and the meeting speeds each way by a learned amount. That is a seventh assignment, with 95 numbers per pool. The product of two shares is an honest chance only when the two weights fall on different pools. On the same pool it would read doubt twice, which was set aside in round FF.
Its pay goes as the *square of the product* of the two leans. At leans of one half that is a sixteenth of the plain case, so it should wait. FF6's turned aim T is the same quantity for a *look* and a held place. It too is in reserve, and it should come first, since a look is never in doubt.

**When to call it:** if a trained model, at moments when it is plain about both pulls, keeps giving too small a rate to one particular way.

### 3.7 How this differs from a pool trained with that place

| | A place that both pulls raise | The third way of §3.2 |
|---|---|---|
| Must the conflict be in the recordings? | yes, often enough | **no;** each pull alone and quiet times suffice |
| What each pull does to it alone | raises it a little | lowers its chance |
| Which act appears | always the same one | whichever is most open just then |
| Two pulls that never met before | nothing particular | the same rule applies |

The first is something learned *about* conflict. The second follows from how pulls combine. The operation can hold both, and x, y and w, read from the weights, say which one a trained pool uses. The third place itself must of course exist. The operation makes no new places.

**One small consequence for two people.** g multiplies the whole exponent of a look, so x and y grow together with it. In the example, half the g gives x = 1, y = 2 and a third way of 0.40 instead of 0.65. So a person who is moved more strongly is not only moved further. A look whose parts disagree takes him somewhere *else*. In living, only his g is written.

## 4. Training data and objective

**Data.** Seamless Interaction, both people, single recordings, never joined. Each person takes her seat in turn.
**Objective.** CCFB2's equation in CCFD2's chained form, unchanged: score a piece, show it, score the next. The usual questions: both seen; one plain and then acted on; one hidden; both hidden; some with the asked person's numbers at their start. Nothing rewards the third thing, or conflict.

**Why training would lead there.** Each pull is learned from the times when it acts without the other. Its size then fixes the conflict. Conflicts in the data only correct it.

**What is paid, and in which order.** For a way whose true speed is λ·f, while the model says λ·f̂, the loss is λ[f ln(f/f̂) − f + f̂] per second. With x = 2 and y = 4:

| Learned | Pay per second of pull | When |
|---|---|---|
| that a pull opens its own way (from no effect) | 8.39 λ | first |
| that it closes the other way (from no effect) | 0.91 λ | later: it is learned from what does *not* happen |
| that it closes by 4 and not by 2 | 0.08 λ; 0.03 λ at a doubt of a tenth | last |
| which way she goes when torn, against the mean of the two pulls | 1.17 nat per move | at once, but such moments are rare |

*Example:* at λ = 0.02 per second, with plain conflict for a twentieth of the time, the last row gives about 0.03 nat per half-minute. Doubt lowers it.

M's entries have a slope from the first step, as far as the pulling pool shows (d² in CCFE2's sense). Nothing new has to be inferred from its own effects.

**The main doubt is the third row.** With x = 2, a y of 2 gives no third thing beyond rest, and a y of 4 gives a strong one. This is exactly the difference that single pulls teach worst. And at a doubt of ε a closing beyond ln(1/ε) can hardly be seen at all.
**So the simplest solution** training could take is pulls that open and hardly close. She then goes one way or the other, and nothing here is refuted: y came out below x. Whether people's faces and voices show y > x in ordinary talk is not known to me.

**What is left for it.** The last look, the resting face and the scene can say that someone fidgets a lot here, and that a fidget goes on. They cannot say *when* one begins. **Beyond a portrait and a slow graded state,** the pay is for that moment, and for the hesitation before it.

**A prediction by removal (Principle 5).** Put the sum in place of the product and train again. Forecasts under single pulls stay nearly as good. At moments of two plain, opposed, held pulls the third thing falls below its quiet level.

**A real absence.** What is held goes on pulling, so a held conflict would keep both ways shut. How fast anything then happens is σ, which nothing here trains (`own.time`).

## 5. How it differs from other operations

- **Attention.** The arithmetic is the same as in a softmax. If two queries add their scores and cancel, a third key gains weight. So attention *can* represent the third choice, and I claim no advantage in that. Two things differ. A layer of attention returns a mixture of values at that moment, while here she has *moved* and stays when both pulls are gone. And doubt and conflict combine differently here, while a layer that receives one averaged input cannot tell them apart.
- **State-space models.** With a linear update, two opposed pushes that cancel leave the state as if nothing had come. "Torn" and "left alone" are then the same. A gated or bilinear one can imitate the difference.
- **Memory networks** find a stored case that resembles this one. For two pulls that never met there is none.
- **Close relatives.** *Competing risks* in survival statistics: a factor with no effect on the rate of one event can change how often that event comes first, by changing the others. That is Claim 2's core, and it is known. *Products of experts* (Hinton) prefer what no expert forbids. In genetics, Claim 1 would be called *no epistasis* on a log scale. *Models of action selection* from the basal ganglia use mutual inhibition, but in one search I found none in which a third act comes out of it.
- **Earlier designs.** DD5 (round DD) read McFarland's disinhibition from a chain of needs: where the leading need is indifferent, others decide. Here no needs and no order are involved, and conflict and indifference are different things. FF2 and CCFF1 compare sum and product for honesty and slowness, not for opposed pulls. FF6 gives one look two aims, depending on what is held.

**What is new,** as far as I can tell: that this operation already contains the field's second account; that the sum rules it out for held pulls; how sure she must be; and that a conflict can be foretold but not read back. The algebra is elementary.

## 6. What no training result could show, because this forbids it

| Forbidden | Kind |
|---|---|
| two held pulls hurry something that neither hurries, in one step | **a law about people;** lifted by a further pool (size) or by the reserve |
| the conflict itself chooses which third thing | the same law |
| a third act tells an onlooker that someone was torn | **law;** ties between pools are dropped |
| what she hides pulls at her as strongly as what she shows | **law,** from the standing choice that her rates read her guess |
| that a held pull and a pull from his look combine in different ways | form: both multiply |

No situation, act or emotion is named in the lines. Grooming and fidgeting stand in this text only as examples from the field.

**Recommendation.** Keep the averaged product and add nothing. When a model has been trained, read x and y for each pair of pulls. Hold the reserve until the sign in §3.6 appears.

## 7. What I read, and what stays open

**In the repository, in full:** the common instructions, brief.md, the two operator decisions, the FG brief, Report 157, the three critiques of round FF. **In part:** CCFB2 §1.3, CCFD2 §2.0, CCFE2 §2.0, FF6 (§§3.3 to 4), DD5 (its opening), EZ2 (its first half), and search hits in FF2 and in the notes on the recordings. **Not read:** FF1, FF3, FF4 and FF5, except through the critics; the other FG designs.

**On the web.** I read no primary paper in ethology in full. [Rowell 1961](https://doi.org/10.1016/0003-3472(61)90049-5) is known to me from an extract of its abstract; van Iersel and Bol 1958 and Sevenster 1961 only from later papers that cite them. The objection about tension without conflict comes from a search extract, probably of [this review](https://link.springer.com/article/10.1023/A:1000912204181), which I could not open. A [mouse study of grooming after threat](https://pmc.ncbi.nlm.nih.gov/articles/PMC11801231/) I know from a machine summary of most of its text. There, grooming comes *after* the threat signal ends, not while two pulls hold. That does not support the form used here. On competing risks I saw only [search extracts](https://academic.oup.com/jrsssa/article/187/3/580/7700140). Tinbergen's work and products of experts are from memory.

**Open**
- Whether y > x in people, and whether three to five minutes teach it.
- How long a conflict lasts once her third act has been seen and answered.
- Claim 2 speaks of the next move. For shares of time with arbitrary speeds between places I have only the special case named there.
- Whether a trained M closes ways between places that rival each other, or whether training puts rivals into separate pools, where they would mix instead.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
