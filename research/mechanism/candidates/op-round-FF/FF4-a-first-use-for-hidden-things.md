# FF4: a first use for hidden things

Designer FF4, round FF, 2026-12-22. Builds on FE3, FE4 and section 2.0 of CCFE2, inside the operation of the round FF brief. Numbers marked "example" illustrate a formula and are not evidence.

**The idea.** A hidden thing is inferred from its effects and then used to foretell them. Those are not two things to learn. *If a look is weighed by the same table that foretells looks, the inference costs nothing: it is the forecast read backwards.* So one use is enough to give a hidden thing its start.

**What comes out**
- **A general rule for what has a pull at birth** (§3.1). CCFE2's "fourth power" mixes two things: how much an ability is *worth*, which is a fact about people, and whether training *feels* it at birth. A first use changes only the second.
- **For FE4's shared whole, the obvious first use starves the tie** (§3.2). Once the whole shows itself directly, parts that hang on it earn nothing more until an act affects them differently under each whole.
- **A fault in the operation we carry.** It cannot let one part's expectation explain a look away from another part. Training can mend this only by filing the correction as *his influence on her*. In living the other half of the sum is missing, and his jokes would pull her away from the very condition that makes her laugh at them (§3.4).
- **The repair is shorter than what it repairs.** The table E goes, one number comes, and no assignment is added (§1).
- **What governs can come from the present and also be shared,** with exact doubt in silence, if parts decide *where* each other goes and not *how fast* (§3.6).

## 1. The operation

Changed parts only: line (2), and the look it hears. y^r is what r shows now, in the same measured numbers that the read is scored on. s runs over combinations of one place per pool, and c(s) is the product of the pools' shares.

$$
\textbf{(1)}\quad u^r=\frac{z^r_{1:8}}{z^r_{9:16}}\odot Q^{\top}\xi^{\bar r},\qquad \Lambda^r[k,i]=e^{\,L_{ki}\cdot(\omega^r,\,\omega^{\bar r},\,u^r)}\prod_{q}\big(M^{q}_{ki}\cdot c_q\big)
$$

$$
\textbf{(2)}\quad c^r_p(i)\leftarrow\mathrm{norm}\sum_{s:\,s_p=i}\big(c^r e^{\Delta t\,\sigma\Lambda^r}\big)(s)\;e^{\Delta t\,h^r(Fu^r)(s)}\,D(s,\eta^r)(y^r)^{\,\beta_{\omega^r}},\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p\big(Y^r_j\mid Y^r_{<j}\big)=\sum_{s}c^r(s)\,D(s,\eta^r)_j,\qquad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ_s}
$$

**Six assignments,** five trained, as before: u, Λ, c, z, read, s. The sum over s is longer to read than the old diagonal, and a strict reader may count it as a seventh. **Parameters: shorter.** E (20 × 32 and its "seen" column) goes. One number β comes.

**In words.** Moving is unchanged. Then the look is weighed. For every place of a pool, line (2) asks how well the look was foreseen from there, *averaged over where her other pools may be*. The answer is the telling.

**The marks**
- **β** is one learned positive number while r is *seen*, and 0 while r is *hidden* or *absent*. It says how much of a new look each window of 100 ms adds, since looks overlap and last.
- **ω, σ, h, v** are as in the brief. σ is 1 while the two are together. Apart, the speed is untrained (`own.time`). h is 1 only in recordings while r is withheld.
- **In living** nothing else changes. His looks tell about him, her looks tell her guess about herself, and her place moves by Λ alone. His row reads her guess, never her place.

**A share means *how sure*.** A place means *which*.

**Why y and not the learned summary ξ.** A density over features that are themselves learned is best when the features say nothing. So telling uses the fixed numbers that are scored. ξ stays where one person's look *moves* the other, and in ψ.

## 2. What is learned

- **State.** As in the brief: per person four pools of five shares and sixteen numbers for the pair. In living, one place per pool for her.
- **Inputs.** y and ξ: what each person shows now. ω: one mark each. η: what is already known about a person from other recordings.
- **D:** for each of the 20 places a centre in the space of y, added over pools, with η shifting the whole. Widths are shared by all places, learned after a learned change of axes, so that a loud but empty direction of the face weighs little. **β:** one number.
- **L, M, Q, F, ψ** as in the brief.
- **At birth:** D's centres are small and unequal, L's constants are spread, and L on the channels is zero. All M are 1. F is small.

## 3. What can be shown by hand

### 3.1 The general shape: one open road

Take small effects. Evidence x reaches a later behaviour y through a hidden thing along a *road*: a chain of links with strengths a₁, …, aₙ. The forecast shifts by a₁a₂…aₙ·x. With squared error, the pull on one link is

> **(product of the other links) × C,** where C is how x and y still go together after everything else has been used.

*Proof.* Differentiate ½⟨(y − rest − a₁…aₙx)²⟩ by one link, at small values. ∎

Count the *closed* links, those near zero at birth:

| Closed links | Pull at birth | From size 0.01 to 0.3 (example, all closed links equal) |
|---|---|---|
| one | there from the first step | about 0.3/C |
| two | zero exactly at zero; from a small start it grows by a constant factor | ln 30 ≈ 3.4/C |
| three | nearly none | 1/0.01 − 1/0.3 ≈ 97/C |

*(The growth is a′ = C, a′ = Ca and a′ = Ca².)* This is the known picture of deep linear networks. So CCFE2's flat pass is passable at two links and bad at three.

**If a hidden thing has several ways in and several ways out,** the pull on a way out is the sum over the open ways in, and the reverse. Hence:

> **A hidden thing needs one open way in and one open way out. Every further link then hangs on it by a single closed link.**

There are three ways to open one:
1. *The form fills it.* FE3's case is where she was, so the way in is not learned.
2. *It is shown and seen directly,* like an ordinary pool. That is two closed links, but C is as large as it ever gets, because a look and the next look are so alike.
3. **The way in is the way out read backwards.** Then there is one set of weights, and whatever pays for the forecast pays for the inference. FE3's re-reading is of this kind, and so is FE4's tie: neither has weights of its own.

**What a first use cannot do.** The gain that remains at best is about C²/2 for one road of unit-sized signs. If C itself is a product of two weak facts about people, that is d⁴ whatever the form. CCFE2's 0.0001 nat therefore stays 0.0001 nat. *A first use buys a start, not a pay.* And C is what the *other* roads have left over. That is the next point.

### 3.2 On a shared whole, the first use eats the second

CCFE2's repair for FE4 is to let the read use the whole directly. That opens the whole. Here is what it does to the tie.

Let the whole be k = ±1 and slow. A part has the mean m and returns to a·k at rate r, and his acts push it: m′ = −r(m − ak) + push. What shows is b·m + b₀·k.

**Claim.** The same behaviour, on average, comes from a part that knows nothing of the whole, if the whole shows itself with b₀ + ab in place of b₀.
*Proof.* Put m̃ = m − ak. While k stands, m̃′ = −r m̃ + push, and what shows is b·m̃ + (b₀ + ab)·k. ∎

So as soon as D gives the whole a place in the face, the link a has C ≈ 0. **The direct use pays for the whole and starves the tie.** An added whole that does nothing but set where parts rest is a slow pool that shows. The operation has that already.

It also corrects what we have said about the operation. A slow place that shows in face, head and voice together already makes the read a mixture over "all this way" and "all that way". *Doubt about something that shows everywhere is shared already.* What is not shared is doubt about how separate pools belong together.

**What then pays for a link from whole to part?** Something that no shift of the axes removes: *the same act does something else under each whole.* The shift is then (what the whole is) × (what he does), with one closed link, because the whole is known by its own road and his act is seen. So FE4's whole has the same first use of its own as FE3's case. In our lines it is M between pools, on pairs of places that his acts drive. It lets the whole set how *strongly* an act takes. It cannot turn the act round (CCFE3's T3, FF6's question).

### 3.3 The same table backwards: what line (2) gives by form

**Claim.** If the pools are independent before the look, and β = 1, then line (2) gives each pool's share exactly, and its normaliser is the chance that line (3) had given this look.
*Proof.* It is Bayes' rule on s, summed over the other pools. The normaliser is Σ_s c(s)D(s)(y). ∎

So *what rescaling throws away is exactly what training is scored on.* The chained objective scores a piece, and showing it is the same sum taken once more. CCFD2 wanted E to come to match D through training. Here nothing is left to match.

**Where the old line was right, nothing changes.** If each pool moves its own aspects of the look, D is a product over pools, the sum separates, and the telling for pool p is ln D_p plus a constant: a diagonal, as with E. ∎ FE1's proof that living is faithful needs just this condition (CCFE1, FE1 point 4). Outside it, the old line is wrong at the first look. The new one is right at each look taken alone, and errs only by forgetting the tie afterwards (§3.5).

**Three things come without being learned:**
- *Stillness speaks.* With the quiet place centred on 0 and the other on m, the evidence is mξ − ½m². The second term is what CCFE3 had to add by a "seen" entry. The partner's "seen" entry is still needed for F.
- *A look is weighed against this person.* η shifts the centres. So the smile of someone who always smiles says little. With E it said the same about everyone, and the portrait entered only the read. This is a well-paid part, since η is known from the start.
- *An explained look says little,* as follows.

### 3.4 What his act already explains

Let k = ±1 be a slow condition at even odds, and v = ±1 a quick reaction that his act u = ±1 has just brought to a lean of g·u. A look x = ±1 comes with chance ½(1 + x(ak + hv)). Write R = gh for how far his act alone foretells the look. Then line (2) moves the lean of k from 0 to

> **x·a / (1 + x·R·u).**

*Proof.* Averaged over v, the chance is ½(1 + x·ak + x·R·u). Take the two values of k, subtract and divide by the sum. ∎

*Example, a = 0.3 and R = 0.5, after his joke (u = +1):* she laughs, +0.20. She does not, −0.60. Without a joke, ±0.30. FE4 found this for its tie. It needs no tie and no larger state.

**What it is worth.** The spread of the lean, squared and averaged, is a² without the correction and

> ½(1+R)·a²/(1+R)² + ½(1−R)·a²/(1−R)² = **a²/(1 − R²)** with it.

So the gain is the share R²/(1 − R²) of what a look tells about k at all: a third in the example, and 4 % at R = 0.2. *It is worth as much as his acts explain her looks.* In ordinary talk this may be small.

**What the present operation does instead.** For ±1 signs,

> xa/(1 + xRu) = a·x/(1 − R²) − **a·R·u/(1 − R²)**.

*Proof.* x² = u² = 1, so multiply above and below by 1 − xRu. ∎ The first term is a fixed telling, which E can learn. The second depends on **his act alone.** For someone who is seen, only one part of the present lines can carry it: L, on his channels. So training is paid for writing *"his joke moves her away from k"*, where k is the condition in which she laughs at jokes.

- *In a recording* this does little harm. The laugh follows and puts back more than was taken.
- *In living* her place hears no look of her own. It gets the joke and never the laugh. In the example each joke pulls her lean by 0.15/0.75 = **0.2 the wrong way,** and nothing gives it back.

The brief hopes that when both are seen, his effect "has only one place to go, the table she lives by". It has. **But the reading of her own look goes to the same place,** with the opposite sign. This is no question of what he saw and the model did not. It happens even if both saw everything.

**How much of it training would take up.** It is right only if a look follows. Let π be the share of acts after which her look is shown before she is asked about, and suppose the lines cannot tell the two cases apart. The best push P for a needed P* minimises π(P − P*)² + (1 − π)P², so P = πP*. Hiding her more often makes it smaller, never zero. The price of the compromise is of order π(1 − π)P*².

With line (2) as written, the correction is already in the telling. L is no longer paid for it, and what remains in L is what his act does. *So two models with nearly the same forecasts would give her two different lives, and here the form chooses the right one.* That matters more to me than the gain in nats.

*Limits.* The exact formulas are for ±1 signs and an even start. The false push appears wherever two pools show in the same aspect of a look and his act drives one of them. If training keeps pools in separate aspects, there is no fault and no gain.

### 3.5 What is still forgotten, and what a tie would add

After an unprompted laugh, "a good evening" and "a quick reaction" compete. If one is false, the other is likelier. The exact tie left between them is −a·h (for even starts: ⟨kv⟩ − ⟨k⟩⟨v⟩ = 0 − xa·xh). Line (2) keeps both shares and drops this.

It can be kept without a new assignment: *carry each other pool given one chosen pool,* and take every average, in lines (1) and (2), given that pool. That is FE4's table with its voices already inside the sum. Parts may then move the whole and the guess about him reaches her, which answers the main objections of CCFE1 and CCFE3 to FE4. The price is 64 free numbers for a person's shares instead of 16, and one pool singled out by form.

**I do not carry it.** By §3.2 its first use is an act that differs by whole. By this section its second is a product of two sizes that are small already. It should come in only if trained tables show M between a person's own pools clearly away from 1.

A look that goes on for a long time is also not solved. FE4's voice falls silent once its part is sure. Here a whole that shows itself goes on being told, window after window. Only β slows that, by one factor for all looks.

### 3.6 Can what governs come from the present and be shared?

FE4's proof needs a whole that hears no part. FE3's taking-over needs a governor that hears the present. FE4 and CCFE2 call the join open or impossible for several parts. That is so if *pair tables* must stay exact. **For the shares themselves it is not.**

**Claim.** Let every pool p, the whole among them, move from k to i at the rate B_p[k,i] + Σ_q n_{p,i}(place of q), where the n for one place of q sum to zero over i. Then in silence all shares are exact, whoever hears whom.
*Proof.* The flow into i is Σ_k c_p(k)B_p[k,i] + Σ_q Σ_j c_q(j)·n_{p,i}(j), summed over both arrivals and stays. Only single shares appear. ∎

This is CCFE1's class "where, not how fast", used in both directions at once. It is the known influence model.

*The construction.* The whole goes to where one leading part is now, at rate γ: B[k,i] = γ/5 for i ≠ k, and n_i(j) = γ − γ/5 if i = j, and −γ/5 otherwise. This gives rate γ to the leader's place and zero elsewhere. The leader is drawn back to where the whole is, at rate β₁, and strays at rate α. All other parts are drawn towards the whole too. Then:
- what governs is where the present was;
- all parts share it;
- it lasts by FE3's race, with mean life 1/α + (α + β₁)/(αγ) if one treats all places away as one;
- the guess about each part is exact in silence, with no table over pairs.

If several parts lead, each at its own γ_p, a single straying part can carry the whole over, and the others can carry it back. The balance is one of numbers. This is the voter model: it has no threshold, so it invents no firmness.

**Do our lines contain it?** M is multiplied over pools, not added. With *one voice per listener* the product is a single average and the class is reached, up to zeros as limits, under a steady input. So one leader, one whole and two followers fit in the four pools as they are. With several voices per listener it is not exact. (FF2 asks how far off it is.)

**Its pull at birth.** The whole shows itself, so the link leader → whole has one closed link. The link whole → follower starts with the starved C of §3.2.

**What the class forbids is what a case is best for.** "The same act draws her elsewhere under each whole" is inside it, if the total haste stays the same. Our lines cannot say it, because act and other pool are separate factors. That is the one missing term, and it is FF6's.

## 4. Training data and objective

**Data.** Seamless Interaction, both people, single recordings, never joined in time. Each person in turn is r. η and the start of z come from other recordings.

**Objective.** CCFB2's equation in CCFD2's chained form, nothing added:

$$
\mathcal L=\mathbb E\Big[-\sum_j\log p\big(Y^r_j\mid Y^r_{<j},\ \Phi(s_t;\,x_{\setminus H})^r,\ \eta_E\big)\Big]
$$

(s_t is the state (c, z).) A piece must be as long as one look (CCFE2 on FE1, point 3), since D now weighs looks. The half-minute questions stay, asked about several such pieces inside the half-minute. One person is still often hidden.

**What pays, and when**

| Part | Closed links at birth | First use |
|---|---|---|
| D, forwards and backwards | two, one set of weights | the next look, which is much like this one |
| η inside the telling | one, once D is open | habitual faces |
| β | one, once D is open | looks that last |
| explaining away | none of its own | follows from D and L |
| F | one, once D is open | a hidden person |
| L on his channels | one, once D is open | his effect on someone seen |
| M between pools | one, once a pool is known | acts whose strength depends on what else is held |

**Beyond a portrait and a slow graded state.** A portrait is not moved by a look. A slow graded state adds each look at a fixed weight. Here the weight depends on what was expected just then. That is paid by R²/(1 − R²).

**The simpler solution.** Pools that take separate aspects of the look. Then line (2) is the old line with E tied to D: nothing gained except stillness, the portrait and the shorter form.

**My main doubt.** A free E can listen for a *faint* sign that foretells much. D must describe looks, so its places may be spent on what is loud. Tied tables of this kind often forecast worse than free ones when the description is wrong, and a face is not a bell curve. The learned widths help, but one number β cannot repair every wrong shape. Training still scores only forecasts of later pieces, so D is bent towards what foretells. How much is lost cannot be shown by hand. *If it is too much,* put a small free table back beside β·ln D, starting at zero. That costs its parameters and no assignment, and its size would measure the misfit.

**A real absence.** Nothing here teaches it. β is 0, nothing tells, and whether anything moves is `own.time`.

**If removed (Principle 5).** Replace the average over the other pools in line (2) by an even one. She then takes a laugh after a joke to say as much about him as a laugh out of nowhere. And her own place begins to drift with his acts, against the condition that makes her answer them.

## 5. What could no training result ever show, because this forbids it?

- **That a look tells more, or less, than it is expected from a place.** *Form.* Principle 3 asks for it: she reads another by inverting her own generative mapping. The old E had no such tie, so this brings the operation closer to the Principle. The price is the doubt above.
- **That a slow and a quick reading of one look stay in competition** after the look (§3.5). *Size.*
- **That some looks wear out faster than others.** One β. *Size.* One per direction of y would lift it.
- **That his act changes how her look should be read, without changing her.** *Form,* and still open to a small version of the old fault: "he told a joke, so any laugh is politeness" can be said only if the joke moved some pool.
- **That his look about a hidden person is itself explained by how he is.** F stays a fixed table. The same fault may live there, but only in training.
- **That her own look changes her, that living changes how she is moved, and that doubt itself moves her.** Unchanged from the brief.

## 6. How it differs

- **Attention** weighs stored moments by a match. Line (2) is also a softmax, but over places. Its score is how well each place foresaw the look, averaged over the rest of her. An attention layer over the whole past could imitate it.
- **State-space models** in their common form add an input at a fixed weight. Gated ones let the weight depend on the state, and a large one can imitate this. A Kalman filter subtracts what was expected, as here, but its weights do not depend on what was seen.
- **Memory networks** address slots. Nothing here is addressed.
- **FE4** gets the explained look from a table over pairs and two more assignments. Here it comes from the read, at no cost in state. FE4 keeps ties between looks, which this does not.
- **FE3** remains the clean way to have a hidden thing filled by form.

**Close relatives, plainly.** With β = 1 and no partner this is the forward pass of a **factorial hidden Markov model** (Ghahramani and Jordan), kept as a product after each step, which is **assumed-density filtering** in Boyen and Koller's sense. "Explaining away" is a textbook property of such models. In psychology it is Kelley's **discounting**: one infers less about a person when the situation explains the act. The pull at birth is the theory of **deep linear networks** (Saxe, McClelland and Ganguli). Tying the reading to the forecast, and the risk in it, is the old question of **generative against discriminative** training (Lasserre, Bishop and Minka study the ground between). §3.6 is the **influence model** and the **voter model**.
**In this search:** rounds CC to CJ already had factorial filters with explaining away and with ties kept across time (CC1, CC2, CD1, CE1), in long derived forms. The short line lost it when E became a free diagonal. This file brings back the part that costs no length.

**What may be new,** in small steps: that a filter with fixed telling must file "I expected that" as influence, and that living as a course then turns this into a real push of the wrong sign; that a shared whole's direct use starves its tie; and worth against pull as two separate questions for every new part.

## 7. For the critics, and open

- **Changes the operation:** line (2), with E gone. **Explains it:** §3.1, §3.2. **Set aside for now:** the pair tables of §3.5. §3.6 is something the present lines can come to do.
- **For FF1:** §3.4 is a second source of false influence, beside what he saw and the model did not.
1. Do pools come to share aspects of a look at all? If not, the fault and its repair are both idle.
2. How large is R for real acts within seconds?
3. How far does false influence shrink with η and with hiding, when places are five and starts uneven? Only the ±1 case is shown.
4. FE1's proof that place and guess have one law holds here only for separate aspects, as before. Outside them both lines break it. I have not shown which breaks it more over a long time.
5. Is a bell curve over measured faces and voices good enough for telling?

## Sources and what was read

**In the repository, in full:** the common instructions, the FF brief, problem-core-operation.md, Report 156, CCFE1, CCFE2, CCFE3, FE1, FE3 and FE4. **In part:** brief.md (Goal, Principles, part of the foundations section), FD5 (most of it), CCFB2 (section 1.3), CCFD2 (section 2.0), seamless-interaction.md, CE1 (its opening), CD1 and other CC to CJ files (search hits on explaining away only). **Not read:** FE2, FE5 and FE6 except through the critics; constraints.md; the other files of this round.

**On the web, search extracts or abstracts only:** [Saxe, McClelland and Ganguli](https://arxiv.org/abs/1312.6120); [Ghahramani and Jordan 1997](https://link.springer.com/article/10.1023/A:1007425814087); [Lasserre, Bishop and Minka 2006](https://mlanthology.org/cvpr/2006/lasserre2006cvpr-principled); [Ong, Zaki and Goodman 2015](https://cascoglab.psy.utexas.edu/desmond/pubs/2015_Affective_Cognition.pdf), who treat reasoning about emotion as Bayesian inference in a causal model. My search did not confirm that any of them states §3.4's point for smiles. From memory: Kelley's discounting, the voter model, the Kalman filter. Through FE4 and CCFE1: Boyen and Koller, and the influence model. One search per topic, so "may be new" is weak.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
