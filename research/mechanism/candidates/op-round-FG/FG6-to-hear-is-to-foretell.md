# FG6: to hear is to foretell

Designer FG6, round FG, 2026-12-22. Deepens FF4 and FF5 inside the operation of the FG brief. Numbers marked "example" illustrate a formula and are not evidence.

**The idea.** After each look the operation splits what it knows of a person into four separate pools and forgets how they hang together. *Do not split it.* Keep one table of shares over all combinations of places. The average ⟨D⟩ then disappears from the line, nothing new is learned, and guess and place follow one law for any way of showing.

**What comes out**
- **The split does more than blur.** Two slow pools that show alike push each other to a firm answer that no look supports, and the next look's forecast does not notice (§3.1). It happens when the evidence they share, per second, exceeds twice the (geometric) mean of the rates at which they change.
- **The cure is exact, and makes the line shorter** (§3.2). It also removes the condition "separate aspects" from CCFF3's proof.
- **A faint condition is paid by the fourth power of how plainly it shows; that it is a *place* and not a graded level, only by the sixth or eighth** (§3.3). His acts are its best teacher.
- **Speaking hides faint things mainly through the shared width of D.** Widths that depend on the place cure this (§3.4).
- **His rest, his loudness and the shares are parted by a second, *different* change,** not by more time and not by going back and forth (§3.5).

## 1. The operation

s is now a *combination*: one place in each of a person's four pools. c^r(s) is one table over all 625 combinations. c_q is its margin: the five shares of pool q.

$$
\textbf{(1)}\quad u^r=g^r\odot Q^{\top}\xi^{\bar r},\qquad \Lambda^r[k,i]=e^{\,\ell_{ki}+L_{ki}\cdot u^r}\prod_q\big(M^q_{ki}\cdot c_q\big)
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t[\,\sigma\Lambda^r+h^r\mathrm{diag}(Fu^r)]}\odot D^r(y^r\,|\,y^r_-)\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p\big(y^r\,|\,\text{shown before}\big)=\sum_s c^r(s)\,D^r_s(y^r\,|\,y^r_-),\qquad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ}
$$

**Six assignments,** five trained: u, Λ, c, z, read, s. A strict reader who counted ⟨D⟩ as a seventh no longer can.

| Change | Length | Learned numbers |
|---|---|---|
| c is one table; ⟨D⟩ goes | shorter | none; the running state grows from 20 shares to 625 |
| D's width may depend on the place | the same | one per place and measured feature |
| z keeps how rest and loudness go together | the same | none; one running number more per direction |

**In words.** Each pool moves by its own five-by-five table, as before, whatever the others do in that instant. Then every *combination* is weighed by how well it foresaw the look.

**The marks.** *Seen:* the look is weighed, and ξ carries its "seen" entry. *Hidden:* D is 1; h is 1 only in recordings, while the person is withheld from the model. *Absent:* D is 1, h is 0, and σ is untrained (`own.time`). v is 0 for her row in living.

**A share means *how sure*;** a place means *which*. All rates read guesses, hers too. No pool reads itself. His row reads her guess, never her place.

## 2. What is learned

- **State.** Per person: the table c, and z with b (the resting face, one number per measured feature), l and g (eight each), all with their evidence. For her also s.
- **Inputs.** y, y₋ and ξ of both people, the marks, the scene η.
- **Parameters.** ℓ, L, M, Q, F, ψ, κ, P and μ as in the brief. D is a bell curve around C_s + κ⊙(y₋ − C_s), with C_s = b + P(l⊙μ_s). Its log-width is a shared number for each feature plus a small one for each held place, added over pools, with a smallest width. Without a y₋ it stands on C_s at the full width that goes with κ.
- **At birth.** As carried; the added widths start at zero. The table starts as a product.

## 3. What can be shown by hand

### 3.1 How far do guess and place drift apart?

Two pools A and B, each ±1. A look is aA + bB plus unit noise, small per look, where a look counts as one *independent* look. (With memory κ, one window is worth (1−κ)/(1+κ) of one.)

**The forgotten tie always has one sign.** The log chance of a look is y(aA + bB) − ab·AB plus terms equal for all four combinations. So *every* look, whatever it shows, adds the same −ab to the tie between A and B. ∎ Only changes of place undo it. If the pools share no aspect, ab = 0, and nothing is lost.

**What the split does.** Let x be half the log-odds of a pool, and m = tanh x its lean. Averaging over the other pool gives, to second order,

> A: x grows by a·y − ab·m_B, B: x grows by b·y − ab·m_A.

Take a = b, and let the truth be A = +1, B = −1. The looks are then pure noise around 0. All they can say is "one of each", and which one stays a toss. The noise moves both pools alike, so it leaves the difference d = x_A − x_B, which grows by a²(m_A − m_B). *Any small difference feeds itself.*

With changes of place at rates λ_A and λ_B, a small x fades at 2λ. The pair of equations grows exactly when the product of the two cross terms exceeds that of the two fadings:

> **the split invents firmness when e > 2√(λ_Aλ_B),** where e is the shared evidence ab per second. ∎

*Where it stops,* for equal rates and leaving the noise aside: e·tanh x = λ·sinh 2x, so **m² = 1 − 2λ/e**.

*Example.* a = b = 0.4 and κ = 0.8 give about 1.1 independent looks a second, so e = 0.18. For two pools that stay 50 seconds, 2λ is 0.04: a difference grows e-fold every 7 seconds and ends at a lean of 0.88, about 16 to 1. The truth is 1 to 1. If one of the pools stays only a second, the threshold is 0.28 and nothing happens.

**It can also be firmly wrong where the looks do decide.** Let b < a < 2b, with the truth A = +, B = −. Put the guess at the opposite corner. The average push on A is a(a − 2b) < 0, and on B it is b(2a − b) > 0, so both hold the wrong guess in place. ∎ Every look contradicts that pair by 2(a − b)² on average, and the split has nowhere to add this up. Such a corner is left only by a change of place or rare noise. How often it is entered I have not shown.

**What this means**
- *The forecast hardly notices.* When a = b, both corners foretell the same look. Only later, when one pool changes, do they part.
- *Her life does.* Her rates read the guess, so her other parts would be moved for a minute by a condition she is not in, while her place, and what works on Claude, say the opposite.
- *It hits slow pools.* A quick reaction and a slow condition may share a smile, as in FF4's example. Two slow conditions may not.
- Boyen and Koller show that the error of such a split stays bounded, because change contracts it. That is no contradiction. The slower the change, the weaker the contraction.

This is a different false firmness from FF2's, which arises in silence, between rates. This one arises from *hearing*.

### 3.2 The cure

**Claim.** In the lines of §1, for *any* D: given all that was shown, her place has exactly the law c°, and her next look has exactly the forecast's chances. *Conditions:* her numbers are at their start, and he answers only what was shown.
*Proof.* Suppose it holds at one moment. Her rates depend on looks and guesses, and guesses are functions of what was shown. So table and place move by the same known chances. She shows y from D at her combination s. The chance of s given y is then c(s)D_s(y), rescaled. That is line (2), with nothing dropped. ∎

CCFF3's proof needed pools with separate aspects. That condition is gone, and with it the question how far they drift: *not at all*. In recordings, line (3) is now the exact chance of the looks under the model, so training no longer bends weights to repair a rounding that living does not have.

**Is it cheap?** In length it saves a symbol. In learned numbers it costs nothing. It asks for 625 running shares per person. The count grows as five to the number of pools, so it is right for four pools and wrong for ten.

**Cheaper cures, and why not**
- *Hear less* (FF4's β): guess and place no longer match (CCFF3).
- *Give each pool its own features:* no drift, but it forbids that two conditions both show in a smile.
- *Draw her place anew from the guess:* they agree, but she jumps.
- *Pair tables* (FE4): more to carry in the line, and still not exact for four pools.

**One further step, which needs a rule lifted.** The rule "all rates read guesses" was made because a split guess and a place obey different laws. With one table they need not. Let a person's rates read their own other pools *at the combination s*, M^q_{ki} at s_q in place of M^q_{ki}·c_q, for the table and for her place alike. The other person is still read as a guess. No line gets longer. The proof above goes through unchanged, because her rates now depend on what was shown and on her own combination.
- *No firmness out of nothing within a person.* With steady input and a steady guess about the other, the table moves by a fixed linear law with all rates positive. Such a law has one rest and always reaches it. ∎ So FF2's two rests cannot occur inside one person. Between the two people's guesses they still can.
- *Agreement may still last.* Two parts leave agreement at λ/x each and disagreement at λx each. From one agreement to the opposite takes on average (x + 1/x)/λ. (*Proof.* Each round lasts 1/(2λ/x) + 1/(2λx) and ends on the opposite side half the time. ∎) At x = 10 this is ten times a lone part's stay, and the rest is still an honest even split.
- *A quick part can still leave something lasting,* since the product stays.
- *What she hides in one part moves her other parts.* CCFF3 listed the opposite as a law.

This seems to me the better operation. I keep the rule in §1 because it stands. The step should be weighed beside FG5.

### 3.3 How much of a slow and faint condition can be learned?

A pool ±1, each side left at rate λ, shows with strength δ. Its evidence per second is e = δ² × independent looks per second.

> **Whatever lets her lean, the pay per second is ½·e·⟨m²⟩.**

*(A lean m shifts the forecast by δm, which is worth ½δ²m² per look.)* There are two sources of a lean.

**(a) Its own earlier looks.** When faint, the best guess is a fading sum of past looks, with ⟨m²⟩ = e/(4λ). The pay is **e²/(8λ)** per second: the fourth power of δ.

*But most of this belongs to the resting face.* In a recording of length T, all that faint looks say lies in how looks go together over time. The pay is ¼δ⁴ times the sum, over all pairs of looks, of the squared co-variation. Take away what the best constant already explains. The remaining share is

> G(2x) − G(x)², with x = 2λT and G(x) = 2(x − 1 + e^{−x})/x².

| x | 1 | 2 | 4 | 5 | 8 | 20 |
|---|---|---|---|---|---|---|
| mean stay, in recordings (2/x) | 2 | 1 | 0.5 | 0.4 | 0.25 | 0.1 |
| share left | 0.026 | 0.055 | 0.076 | 0.077 | 0.069 | 0.040 |

**So recordings teach faint conditions best when they last about two fifths of a recording, a minute and a half. Even then 92 % of the pay goes to a resting face.** The part left is 0.019·(eT)² nat per recording.

*Example.* With 40,000 recordings, ten nats in all need eT ≈ 0.11. She then leans by about 0.1 within an evening. **Such a law can be learned from the crowd and read in nobody.** Reading it in one evening needs eT near one. This assumes the rest of D is right, and leftover habits of a few seconds are paid the same way and are probably larger. Only FF5's sign parts them: a condition moves three or more directions together.

**(b) Something plain that moves it.** If his acts, or a plain part of her own, foretell a lean, ⟨m²⟩ does not contain δ, and the pay goes as **the square**. It beats (a) as soon as the foretold ⟨m²⟩ exceeds e/(4λ). *His influence is thus the best teacher of a faint condition, as well as something it is needed for.* A faint condition that nothing plain moves is the hardest case.

**That it is a place.** A fading sum of looks *is* a slow graded state. A pool that jumps differs from a graded level with the same co-variation first in how three looks go together (if its places are uneven), or four (if they are even). That is paid by the sixth or the eighth power. For a condition that stands, the ratio to (a) is about (eT)²/3. So below eT of about one, *training cannot tell whether she has a faint condition or a faint level,* and orders among faint places (FF6) are out of reach. This is true of people and data and not of the form.

### 3.4 Beside who is speaking

If it is plain that someone speaks, the table subtracts what speaking does to the face. While it is in doubt, the tie is kept, so a parted mouth is not booked twice. Loud and faint then do not compete for one look. They compete at birth for pools. The first takes the loudest, and once it has settled, the rest see only what is left. Four pools suffice only if speaking does not take more than one or two.

**The real mask is the shared width.** *Example.* A feature wavers with variance 1 in silence and 9 in speech, half the time each. One shared width fits 5. Then
- the evidence of a faint sign falls from ½(1 + 1/9)δ² = 0.56δ² to δ²/5, 2.8 times less. By the fourth power its pay falls nearly eightfold;
- the forecast itself loses ½ln 5 − ¼ln 9 = **0.26 nat per feature and look,** far more than any new part of round FF is worth.

So widths that depend on the place pay from the first step after a pool knows who speaks, and faint things gain by the way. One shared width also forbade something about people: *that being in a condition shows as steadiness or restlessness, with the same average face*. Now this can be learned. The cure of §3.2 holds unchanged, since it holds for any D.

### 3.5 Rest, loudness and shares within one evening

Look along the eight directions of showing, and let the looks be plain, so that noise is not the question. While he stays in one combination, only the sum b + l⊙μ_s is seen.

- **No change yet: nothing is parted.** For every s and every l, some b fits.
- **One change: rest and loudness are parted, given a name.** The jump is l⊙Δμ. For *every* pair of places whose Δμ is nowhere zero, l = jump/Δμ fits exactly.
- **Going back teaches nothing more about this.** It is the same jump reversed.
- **A second, different change tests the name.** l is already fixed by the first, so eight numbers must come out right. ∎

"Different" may mean a third place in the same pool or a change in another pool. An evening of one mood on and off settles what his face does, and not *what it means*.

**Until then what is ordinary decides,** and quickly if many directions move. *Example.* People's loudness spreads by 0.3, and a wrong name needs an l that is off by 0.5 in each direction. That costs ½(0.5/0.3)² = 1.4 nat per direction: 11 nats for eight directions, 1.4 for one. So a condition that shows in one direction only is easily misnamed.

| Moment | What it parts |
|---|---|
| he is steady, for however long | nothing |
| a first plain change | rest from loudness, given the name |
| a different second change | loudness from name |
| a return after being hidden | habit from both: D stands on C_s, without the last look |
| another recording, in any order | rest from shares: b goes on, the table starts anew |
| his answer to a plain look of hers | the name, as far as g is ordinary |

**Loudness against lean.** While she is unsure, looks show only l·m. "Quiet and surely moved" and "ordinary and half sure" look alike. So l should be learned from plain pools, and is: what is written to it weighs as m². But l belongs to a direction and not to a pool. *Whoever talks with a large mouth will be heard as smiling loudly.* That is a law of the form. It could be freed with one l per pool, at 24 numbers more, once a trained table shows the need.

**The same fault in z, and the same cure.** b and l are two explanations of one look. If each keeps its own sum, each correction of one leaves the other wrong by the factor ⟨μ̄⟩²/⟨μ̄²⟩, where μ̄ is what was expected. This is near one if he was mostly in one condition, and what was written under old values stays in the sums. *Cure:* z also keeps the sum of μ̄ itself, one number per direction, and b and l are read together, as a straight line through all moments. Its slope is l and its height is b. While μ̄ has not varied, the learned start decides the slope.

This needs an expectation that is right on average, or l is learned wrongly. §3.2 gives that by form, once the weights are right.

## 4. Training data and objective

**Data.** Seamless Interaction, both people, single recordings, each in turn as r. b and l start from r's other recordings, in random order. Nothing is joined in time.

**Objective.** CCFB2's equation in CCFD2's chained form, nothing added: score a moment, show it, score the next, given the asked person's own last look:

$$
\mathcal L=\mathbb E\Big[-\sum_j\log p\big(y^r_j\mid \Phi(s_t;\,x_{\setminus H},\,y^r_{<j})^r,\ \eta_E\big)\Big]
$$

(s_t is the state (c, z).) The questions are those of the brief: both seen; one plain and then acted on; one hidden; both hidden; some with the asked person's numbers at their start.

| Part | Paid when | First use | What is left after last look, rest and scene |
|---|---|---|---|
| one table | **hardly paid by the forecast**, but nothing in it has to be learned | from the first look on which two pools overlap | how conditions exclude each other |
| width by place | once a pool knows who speaks | foretelling how much a face wavers | all of it: none of the three carries a width |
| slow faint pool | fourth power alone, square if his acts move it | foretelling after his act | about 8 % at best |
| tie of b and l | at the first plain change | the next change | his loudness |

**Beyond a portrait and a slow graded state.** A portrait has only the rest. A graded state equals the operation wherever things are faint (§3.3). The operation earns more only where conditions are plain, by jumps, by widths, and by acts whose effect hangs on what is held.

**The simplest solution training could take:** pools with separate aspects. Then the table stays a product by itself, and nothing is lost or gained. Next to that: speaking, a quick echo, and good resting faces.

**A real absence, in one sentence:** the form leaves b, l, g and the shared weights as they stood, and whether the table and her place move at all is the untrained σ (`own.time`).

**Removal (Principle 5).** *Split the table after each look:* two slow conditions that show alike get decided without evidence, the next look is foretold nearly as well as before, and her other parts move by the invented answer. *One width for all places:* faint signs in a silent face go unheard, and so does steadiness.

## 5. What could no training result ever show, because this forbids it?

- **A look tells more, or less, than it is expected from a place.** *Structure:* Principle 3 written out.
- **What she hides in one part moves her other parts.** *A law,* lifted by the step at the end of §3.2.
- **He is loud in one condition and quiet in another; his faces are steadier than other people's.** Laws: one l per direction, shared widths. Size would lift both.
- **A look goes on longer by itself in one condition.** One κ for all. The same.
- **A condition grows firmer the longer it has lasted.** A place has no age.
- **What she shows changes her; living changes how she is moved.** The first is form, the second the standing rule.
- **What he saw and the model did not** is still booked as influence (FF1). The table does not touch this.

## 6. How it differs

- **Attention** over the whole past can imitate the table, but has no promise that a life drawn from it has the law that was scored.
- **State-space models** with fixed input weights are what this becomes in faint conditions. They cannot hold "one of the two, and I do not know which" while each half looks undecided. A Kalman filter holds such ties for amounts, not for places.
- **Memory networks** look things up. Nothing here is addressed.
- **FF4 and FF5** share the turned-round read. Changed: the split, the shared width, and b and l read together.
- **Close relatives, plainly.** As an algorithm the table is *not new*. It is the exact forward pass of a factorial hidden Markov model with inputs (Ghahramani and Jordan), and the split is Boyen and Koller's projection. FF4 names both and set ties aside for length. In this search CC2 and FE4 kept some of them, by longer routes. That mean-field methods are too sure is well known. For §3.3, Balanov, Bendory and Edidin prove that samples needed go as the signal to the power −2r, with r the order at which the unknown first shows. My second, third and fourth orders agree with that, though their abstract does not speak of chains. Kaddouri and Ndaoud find, for a two-state chain that changes slowly, that the number of changes counts and not the number of looks. §3.5 has the same flavour.
- **What may be new,** in small steps: the threshold e > 2√(λ_Aλ_B) for firmness made by hearing; that a next-look forecast cannot see it while a life lived by the guess can; and the 0.4 of a recording. One search on the first found nothing close, which is weak evidence.

## 7. For the critics, and open

**Changes the operation:** the table, the widths. **Small:** b and l read together. **Explains:** §3.3 and §3.5. **For decision beside FG5:** rates that read a person's own combination.

**The main doubt.** Whether two slow pools ever come to share an aspect strongly enough. If not, the cure is idle, though it costs no length. The recordings may hold few slow conditions besides speaking and the course of the prompt.

1. The threshold is shown for two pools of two places, small looks, equal strengths. For pools of five and four at once I expect the same and have not shown it.
2. How often the wrong corner of §3.1 is entered.
3. Widths by place let a place describe *noise in measurement* (a turned head, a lost face). It may then be spent on the camera and not on the person.
4. The exact law is exact for the model. If people do not move as it says, the guess is honest about the wrong people.
5. §3.3 leaves out leftover habits. They could eat the 8 %.

## Sources and what was read

**In the repository, in full:** the common instructions, brief.md, problem-core-operation.md, the FG brief, Report 157, FF4, FF5, CCFF1, CCFF2, CCFF3. **In part:** CCFB2 (section 1), CCFD2 (section 2.0), CCFE2 (sections 2.0 and 2.1), seamless-interaction.md (most), FE4 (its first half); one line of CC2, from a search. **Not read:** FF1, FF2, FF3 and FF6, except through the critics; CC1, CD1 and CE1; the other files of this round.

**On the web, abstracts or summaries only:** [Boyen and Koller 1998](https://arxiv.org/abs/1301.7362); [Balanov, Bendory and Edidin 2026](https://arxiv.org/abs/2610.24770); [Kaddouri and Ndaoud 2026](https://arxiv.org/abs/2610.09123). **From memory and through FF4:** Ghahramani and Jordan; the overconfidence of mean-field methods (seen also in search extracts).

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
