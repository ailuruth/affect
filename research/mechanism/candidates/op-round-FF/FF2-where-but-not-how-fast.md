# FF2: where, but not how fast

Designer FF2, round FF, 2026-12-22. Builds on FE1, FE4, FE5 and CCFE1 §4b. Changes one factor of the operation. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The idea.** One part of a person can act on another in two ways. It can *draw* it somewhere, or it can *hurry* it. The operation mixes both in one table of products. I separate them: **draws are added, haste is multiplied in front.**

**What comes out**
- **CCFE1's class is exact, and nothing wider is.** All of it is one act: at a fixed rate, a part lets go of its place and takes one that another part offers (§3.1).
- **Being shaken by what he shows needs no departure at all.** The class restricts only what one *held* part does to another (§3.2).
- **The smallest safe departure is a haste that scales a part's whole law.** The guess can then still not talk itself into firmness, for any number of parts, at any strength (§3.3).
- **Adding is not enough.** Added voices that may also hurry can give a false firm rest with only four parts (§3.4).
- **For the present product, several unequal voices have one exact threshold** in the two-place case (§3.5).
- **The line gets shorter inside:** 560 numbers instead of 2,800, and the same six assignments.
- **The price:** parts that agree no longer hold each other up. Lasting must be written in a part's own rates (§5).

## 1. The operation

Only line (1) changes. Lines (2) and (3) stand as in the brief.

$$
\textbf{(1)}\quad u^r=\frac{z^r_{1:8}}{z^r_{9:16}}\odot Q^{\top}\xi^{\bar r},\qquad \Lambda^r[k,i]=\underbrace{\prod_{h}\big(m^{h}\cdot c_h\big)}_{\text{how fast}}\Big(\underbrace{e^{\,L_{ki}\cdot(\omega^r,\,\omega^{\bar r},\,u^r)}}_{\text{her own law, and what he shows}}+\underbrace{\sum_{q}N^{q}_{i}\cdot c_q}_{\text{where other parts draw her}}\Big)
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t[\,\sigma\Lambda^r+\mathrm{diag}(E\xi^r+h^rFu^r)]}\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p\big(Y^r_j\mid Y^r_{<j}\big)=\sum_{s}c^r(s)\,D(s,\eta^r)_j,\qquad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ_s}
$$

**Six assignments:** u, Λ, c, z, read, s. Five are trained. Nothing is added.

- **q** runs over the first three pools of both people: they draw. **h**, as an index, runs over the fourth pool of each person: these hurry. (The mark hʳ in line 2 is the brief's.) No pool reads itself.
- **One condition on N.** For each q, the entries N^q_i[j], summed over i, give the same number ν_q for every place j. So q offers places at a fixed rate, wherever it is.
- **m** is positive. With all m at 1, the operation lies inside the exact class.
- The marks are the brief's. ω is *seen*, *hidden* or *absent*. ξ is zero unless its owner is seen and carries the "seen" entry. σ is 1 while the two are together and untrained when they are apart (`own.time`).
- **A share means *how sure*.** A place, in s, says *which*. Λ_s puts her own places where her shares stood. His pools stay a guess.

## 2. What is learned

- **State, input, L, Q, E, F, ψ, D:** as in the brief.
- **N,** for each drawing voice: a table of five offered places by five places held, and one rate ν. **m,** for each hurrying voice: five positive numbers. That is 525 + 35 = 560 numbers. M has 4 · 20 · 7 · 5 = 2,800.
- **At birth.** The ν are small but not zero, spread like the constants of L. The offers are even and m is 1. If ν were zero, the offers would get no slope.

Nothing says what the fourth pool is about. Only its *grammar* is fixed: it can hurry, and it cannot say where to.

## 3. What can be shown by hand

"Silence" means that nothing is told. s is the full combination of places, and P its true law with all ties.

### 3.1 The exact class, and nothing beyond it

**Claim.** The shares of a part follow from shares alone, *whatever ties the parts have*, **if and only if**

> Λ(s)[k,i] = B[k,i] + Σ_q n^q_i(s_q), with Σ_i n^q_i(s_q) = 0 for every q.

*Proof.* "If" is CCFE1's. For "only if", the flow into i is the mean of the function f_i(k, s) = Λ(s)[k,i] under P. Take two parts, two places in each, and the other parts fixed. Move a little chance from two opposite corners of this square to the other two. No share changes, so the flow may not change either. Hence f_i has no second difference in any two parts. That makes it a sum of functions of single parts: a_i(k) + Σ_q n^q_i(s_q). Rows of Λ sum to zero for every s, so Σ_i n^q_i(s_q) does not depend on s_q. Move that constant into a. ∎

**Every member is letting go and taking.** Put μ^q_i = −min_j n^q_i(j) and ν_q = Σ_i μ^q_i. Then N^q_i[j] = n^q_i(j) + μ^q_i is never negative, and its sum over i is ν_q for every j. What remains, B[k,i] − Σ_qμ^q_i, is the smallest rate from k to i over all s, so it is a proper rate too. ∎ In words:

> At rate ν_q the part lets go of its place, without asking which it was, and takes one that q offers.

It may take the same place again. So another part *can* make her leave k sooner or later. What it cannot change is how often she is asked.

**Two consequences**
- *Pairs close as well.* The same step shows that the joint table of two parts depends only on tables of two parts. Exact doubt about "both here or both there" could be had later, at 25 numbers per pair.
- *Draws do not pile up.* They move a row towards the average of what is offered, never past it, however many voices agree.

### 3.2 When is the average of her courses exactly the guess?

| How her parts hear each other | in silence | while her looks tell |
|---|---|---|
| rates read her guess, in any form (FE1 §3.1) | exact | exact, on FE1's conditions |
| rates read her places, inside the class | **exact, for any number of parts and any ties** | exact for the part just told; news for the others comes late |
| rates read her places, outside the class | not exact in general | no |
| one autonomous whole, kept as a joint table (FE4) | exact | only in FE4's three cases |

CCFE3 found that FE1 promises a *faithful* life and writes a *coherent* one. **Inside the class the two agree in silence:** reading her places or her guess gives the same shares, and only the ties differ.

*What is lost when something is told.* Take two parts with two places each, own flips at rate a each way, each drawn to the other at rate ν. Their agreement settles at ⟨s₁s₂⟩ = ν/(2a + ν), because its rate of change is −4[(a + ν/2)⟨s₁s₂⟩ − ν/2]. Show part 1 plainly. The truth knows part 2 at once, as far as this number goes. The guess learns it only by drawing, and the two parts then meet near one half instead of near (1 + ⟨s₁s₂⟩)/2. So the guess is too unsure. It is not too firm.

**What he does is outside the class's reach.** For her row in living, what he shows is given, and so is her guess about him, since both are functions of what was shown. The proof lets B depend on given things in any way. So through L his act may hurry her, slow her, or hurry her from one place only, and doubt stays exact. FE5's passing place, 1 → 1′ and back, is such a B. **To be shaken by him, with her side kept, needs no departure.** It costs places in the pool. This holds also when one look of his shakes all pools at once.

One caution. In a *hidden* stretch of a recording the two did see each other, and the model did not. There what is held for the other stands for looks the model missed, so ties between the two people are real. That is why line (1) treats his drawing pools like hers, and does not leave them in a free product.

### 3.3 The smallest safe departure

What the class forbids is that one held part *hurries* another. Let haste stand in front of the whole law of a part. The truth is Λ(s) = m(s₄)·G(s), with G in the class.

**Claim 1: the size of the error.** The guess misjudges the flow into place i by exactly

> Cov( m(s₄), G(s)[s_p, i] ).

*Proof.* The true flow is the mean of a product. The guess takes the product of the means, and the mean of G is exact by §3.1. ∎ So at the first step, from independent parts, the error is zero. *This is why a pool either hurries or draws.* If one voice did both, its own two effects would already be tied, and the guess would be wrong at once. FE5's shaken example keeps its right factor, 0.9 + 0.1 · 50 = 5.9.

**Claim 2: one rest, always reached.** With steady input, the guess has exactly one resting state, for any number of parts, any N, any m and any L.
*Proof.* First the drawing pools of both people. Without the haste factors, their law is linear and has a resting point c\*. Haste multiplies the whole flow of a pool, so c\* rests under every haste. Let D_p be half the summed distance between c_p and c\*_p. Two rows under one table of positive rates approach each other at least at some rate β_p > 0, and a draw brings p no further from rest than q is. So

> dD_p/dt ≤ (haste of p) · [ −β_p D_p + Σ_q ν_q (D_q − D_p) ].

For the pool that is furthest away, every term of the sum is zero or below. So the largest distance shrinks at least at β times the smallest haste. ∎ Then the hurrying pools: their input settles, their own law is of the same kind, and the same argument applies.

**In words: agreement can never make the guess firm by itself.** FE1 had this for two two-way pools. CCFE1 showed that its product loses it with more voices. Here it holds for all of them.

**Claim 3: where the error points.** Let a part with two places hear only a haste X = ∫m dt that does not listen to it. A lead fades truly as E[e^{−γX}], and in the guess as e^{−γE[X]}. By Jensen the truth is never smaller. ∎ So the guess forgets too quickly. It never holds too long. (FE1's 0.28 against 0.04 is this case.) For a haste that itself comes and goes at rate ρ, the fade is misjudged by the share

> γ · Var(m) / (ρ · E[m]), as long as this is small.

*Example,* with m = 50 at a chance of 10 % and otherwise 1, a return in 5 s, and a quiet fade of γ = 1/3,000 per second: E[m] = 5.9, Var(m) = 216, and the error is 0.06. **A brief shaking costs the doubt almost nothing. A long one costs much.** If the hurried part also draws the hurrying one, the error can point either way. Claim 2 still holds.

**Can haste be exact too?** Yes, if each drawing pool is kept as a table with the hurrying pool, and nobody draws the hurrying pool: 4 + 3 · 5 · 4 = 64 numbers per person in place of 16. The draws then close on these tables by the step of §3.1. This is FE4's table with haste as the shared whole. It stays in reserve.

### 3.4 Why the condition on N is needed

Drop it. Rates still add, but a voice may now ask more often from one place than from another. *Example:* four parts, A, A′, B, B′, each *up* or *down*. A part that is up asks at rate 1: its fellow to go up, each of its two rivals to go down. A part that is down asks nothing. Alone, a part goes up at 0.01 and down at 0.2. With shares x for the A side and v for the B side, a rest needs

> x = (0.01 + x)/(0.21 + x + 2v), and the same with x and v exchanged.

Subtracting, and assuming x ≠ v, gives x + v = 0.79. Adding then gives xv = 0.01. So x = 0.777 and v = 0.013, or the reverse. Linearised there, the flow has trace −1.58 and determinant 0.58, so both rests are stable. The even one, x = v, is a third. ∎ The guess is firm for ever, on either side, though every real course changes sides in time.

The condition costs four numbers per voice, and it separates "always one rest" from this.

### 3.5 How far does the averaged product err with unequal voices?

This concerns the present line (1). Take pools of two places without a lean of their own. Voice q multiplies a flip rate of p by e^{±J_pq}. Put t_pq = tanh J_pq.

**Claim.** The rest obeys artanh m_p = Σ_q artanh(t_pq m_q). For t ≥ 0, with every pool reaching every other, a false firm rest exists **exactly when the largest eigenvalue ϱ(t) of the table t exceeds one.**
*Proof.* The two flip rates of p are in the ratio Π(1 + t_pq m_q)/(1 − t_pq m_q), which gives the equation. Suppose m ≠ 0 rests, and let y_p = artanh|m_p|. Since artanh is convex and zero at zero, artanh(t|m|) ≤ t·artanh|m|, strictly for 0 < t < 1 and m ≠ 0. So y ≤ ty, strictly where some voice counts. Weighing by the positive left eigenvector gives ϱ > 1. Conversely, if ϱ > 1, a small lean along the positive eigenvector grows, and the flow keeps order, so it climbs to a firm rest. ∎

**What this says**
- Equal voices give back n·t > 1 and CCFE1's table.
- **What counts is the sum of the t, not of the strengths, and only around closed loops.** A loud voice counts as at most one. *Example:* one voice with e^{2J} = 40 alone gives t = 0.95 and no false firmness. In an exponent it counts 1.84 and gives it. But seven faint voices with e^{2J} = 1.35 give 1.04 and are over.
- So averaging protects against one loud voice and hardly against many faint ones. Training starts with many faint ones.
- With voices of either sign, ϱ of the absolute values is a safe bound. For five places I have no exact rule.

**And before any threshold,** starting from independent parts, the flow error grows at first like Σ_j c_j · c_p(Λ(j) − Λ̄)², plus a term from the other part's own answer. Both terms vanish in the exact class.

## 4. Training data and objective

**Data.** Single Seamless Interaction recordings, both people every 100 ms. They are never joined in time. Each person in turn takes her place.

**Objective.** CCFB2's, in CCFD2's chained form, unchanged:

$$
\mathcal L=\mathbb E\Big[-\sum_j\log p\big(Y^r_j\mid Y^r_{<j},\ \Phi(s_t;x_{\setminus H})^r,\ \eta_E\big)\Big]
$$

Mostly one person is hidden. In some questions both are. The read is not told the time.

**How each part is paid** (CCFE2 §2.0)
- **Draws:** by the square, from the first step, as soon as pool q leans and pool p shows. First use: "this part follows that one a little later". At birth a sum teaches this as well as a product does.
- **Haste:** as soon as the fourth pool leans. It needs a use of its own first, and it has one: D reads it, E tells it, his acts move it. Its later pay is mostly loosening (FE5: about 0.15 nat per clear case). Bunched against spaced acts pays about 0.004 nat per act.
- **The one rest: nothing pays for it.** A firm rest that is false shows only after a long silence, and recordings end after a few minutes. *This is the reason to put it in the form.* It matters most where no recording reaches: when he is away, nothing tells, and a guess about him runs on alone for hours. With the product, a trained table may then hold an opinion of him for ever that no evidence supports. Here it cannot.

**Beyond a portrait or a slow graded state,** the objective pays for one part following another after a delay, and for the same act counting more at one time than at another.

**The simpler solution:** ν falls towards zero, m stays at 1, and the parts ignore each other. This is the risk of every form in which parts hear each other. It can be read off 35 + 21 numbers.

**A real absence, in one sentence.** Nothing here teaches its speed, which is `own.time`; the form gives only this, that whatever time does run brings every guess nearer to its one rest.

**Removal (Principle 5).**
- *All m at 1:* an act that comes just after another counts as if it came alone, unless a pool has its own passing place.
- *All ν at 0:* a change that he causes in one part stays in that part.

## 5. What could no training result ever show, because this forbids it?

- **That agreement makes things last.** This is the dearest one. With draws, the side that symmetric parts share fades at 2a, the speed of a single part, however many agree. If people's parts really multiply each other's rates, the truth is different. *Example:* four such parts, with e^{2J} = 4, need 20 times as long to go from "all agree" to two against two as four parts that ignore each other. Here such lasting must be learned as small own rates, or through the fourth pool: parts can draw it to a calm place that slows them all. The guess then errs towards forgetting.
- **That what another part does depends on where she is.** A draw is the same from every place. "From 1 to 2, but from 3 to 4" can be said only by her own law and his acts. This matters for FF6's rounds.
- **That a part both hurries and says where.** Form, with its reason in Claim 1. Two pools moved by the same look can share the work.
- **That his act opens her to her own other parts.** ν does not depend on u. The class would allow it. Left out for length.
- **How many pools hurry:** size. The split of one and three is my choice.
- **Doubt about "all here or all there"** is still not held. §3.1 only says how it could be.

**What is freed: CCFE3's T3.** In the product, an act shifts the resting balance between two places by the same amount whatever other parts hold. In a sum it does not, and its aim can even turn round. *Example:* the own rates both ways are 1. An act multiplies 1 → 2 by e² and 2 → 1 by e, so without draws it favours 2. Let another part draw to 2 at rate 20: the balance falls from 21 : 1 to 10 : 1, *away* from 2. Let it draw to 1: the balance goes from 1 : 21 to 1 : 3, *towards* 2. No term was added for this. It is the kind of turn that loosens. An act that strengthens whichever side is held is not shown here.

**Do I recommend the change?** Yes, if the critics accept the first item of this list. If parts turn out to hold each other up, the product fits people better, its guess is then the wrong instrument, and FE4's table is the honest repair.

## 6. How it differs

- **Attention** weighs stored moments. Here N·c is an average over places held now. Haste, a factor on the whole flow, has a relative in time-warped gates, not in attention.
- **State-space models.** With m = 1 and in silence, this *is* a linear one, over all shares together, with a positive table. The marks and his acts change that table. A diagonal model with a fixed table cannot imitate this.
- **Memory networks** address slots. None here.
- **A large gated network** can imitate all of it, without the guarantee of one rest.
- **Nearest earlier designs.** CCFE1 found the class. FE4 had "copying" for one voice and set it aside. FE1 and FE5 had the average. New against them: "only if", the split into draw and haste, one rest for any number of parts, and the threshold ϱ(t).

**Close relatives, plainly.** The draw is the *influence model* (Asavathiratham; Basu and others), which this search has cited several times. The continuous-time paper on opinions, arXiv 1711.09802, is closest. It proves that single-agent chances obey a closed linear law when own rates are joined by "linear emulative" influence, with *equal strength for all opinions*. That equal strength is the condition on N. It also has a closed law for pairs in a special case, and convergence to one rest. It does not ask whether linearity is *necessary*, and it has no haste. The noisy voter model is the case of two places. In physics it is well known that such copying shows no true ordering, while multiplied rates (the Glauber and Ising kind) do; ϱ(t) = 1 is Bethe's threshold in that family. Factors in front of a whole generator are *time changes* of a Markov chain. Mean fields for continuous-time Bayesian networks (Cohn and others) average coupled rates in general.

**What may be new,** each a small step: haste in front of the draws as the departure that keeps one rest; the covariance as its exact error; and the counterexample with four parts.

## 7. Open

1. Do parts of a person hold each other up? This decides between sum and product, and forecasts of a few minutes may not show it.
2. How large is the covariance of Claim 1 when pools 1 to 3 draw the fourth? Not bounded beyond the product of the two spreads.
3. Is one hurrying pool enough? It may be claimed first by "who is talking".
4. The guess is too unsure of parts that were not shown (§3.2). Does the chained objective bend N to make up for it? Her courses would then follow each other too closely.

## Sources and what was read

**In the repository, in full:** the common instructions, brief.md, problem-core-operation.md, the FF brief, FE1, FE4, FE5, CCFE1, CCFE2, CCFE3. **In part:** Report 156 (from its second section to the end), CCFB2 (section 1.3), CCFD2 (section 2.0), seamless-interaction.md (search hits). **Not read:** FE2, FE3 and FE6 except through the critics; earlier rounds, of which I only searched the op-round files for the influence model. The other FF files were not opened.

**On the web.** Through a page summary: [Opinion influence and evolution in social networks, arXiv 1711.09802](https://ar5iv.labs.arxiv.org/html/1711.09802). Only as search extracts: [Asavathiratham's thesis](https://dspace.mit.edu/handle/1721.1/33546); [Peralta and others on the noisy voter model](https://arxiv.org/pdf/1807.04615), which says that such equations are closed or open depending on the form of the rates; [Cohn and others](https://www.jmlr.org/papers/v11/cohn10a.html), whose text I could not open, so I do not know how they average. **From memory:** Birkhoff-type and coupling arguments, Bethe's threshold, Glauber and Ising, time changes. One search per topic, so "may be new" is weak.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
