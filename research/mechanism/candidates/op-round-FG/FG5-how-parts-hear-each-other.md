# FG5: how parts hear each other

Designer FG5, round FG, 2026-12-22. Builds on FF2, FF6 and the three critiques of round FF. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The two questions, answered**
- **Can added draws let a quick reaction leave something lasting without making a slow part forget?** Only as far as his look alone tells that the reaction is happening (§3.1). CCFF1's version meets CCFF2's objection in part, not in whole.
- **Can the averaged product be kept from a stuck life?** Not by its form. In silence it can be stuck for good. The guarantee I found for five places would cost it nearly all its strength (§3.4).

**What I propose.** Put the *haste* that other parts lend in front of a part's whole law, and let every pool both hurry and draw. The quick reaction then leaves something, the slow part does not forget in between, and there is always one rest. FF2 had haste in front but kept hurrying and drawing apart. The reason for keeping them apart went when rates began to read guesses (§3.2).

**The price** is two laws about people that the product does not impose (§5). I say which trained result would show that they are false.

## 1. The operation

Only line (1) changes. j runs over the five places of pool q.

$$
\textbf{(1)}\quad u^r=g^r\odot Q^{\top}\xi^{\bar r},\qquad \Lambda^r[k,i]=\underbrace{e^{\,a\cdot u^r}\prod_q\big(m^q\cdot c_q\big)}_{\text{how fast}}\Big(\underbrace{e^{\,\ell_{ki}+L_{ki}\cdot u^r}}_{\text{her own law}}+\underbrace{\sum_q\nu_q\sum_j c_q(j)\,\mathrm{softmax}_i\big(G^q_{ji}+T^q_{ji}\cdot u^r\big)}_{\text{where other parts draw her}}\Big)
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t[\,\sigma\Lambda^r+h^r\mathrm{diag}(Fu^r)]}\odot\big\langle D^r_s(y^r\,|\,y^r_-)\big\rangle\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p\big(y^r\,|\,\text{shown before}\big)=\sum_s c^r(s)\,D^r_s(y^r\,|\,y^r_-),\qquad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ}
$$

**Six assignments:** u, Λ, c, z, read, s. Five are trained. It is seven if the haste is given a name. The count is the brief's, but line (1) is longer by a factor and a sum. M goes.

- **m** is positive. m^q_j says how much this part is hurried while q is at j.
- **ν** and the softmax are the draw. At rate ν_q the part lets go of its place, whatever it was, and takes one that q offers. What q offers depends on where q is and on his look.
- a, m, ν, G, T, ℓ and L belong to the listening pool. The index is left out.
- *Seen* is the entry in ξ, and ⟨D⟩ is weighed. *Hidden* is h = 1, only in recordings. *Absent* is σ, which is untrained (`own.time`).
- **A share means *how sure*,** a place *which*. No share stands in an exponent and no pool reads itself.

## 2. What is learned

- **State, input, L, Q, F, ψ, D, z:** as in the brief.
- **Per listening pool:** 35 numbers m and 8 numbers a for haste; 7 rates ν; 175 numbers G and 1,400 numbers T for the offers. The product has 700. Nearly all the growth is T.
- **What T is for.** In the product, his look can open two ways and another part can choose between them (FF6's third way). In a sum without T this is lost. If T proves too large, it is the first thing to shrink, and that ability is the price.
- **At birth:** m near one and spread, ν small and not zero, G small and unequal, T and a zero.

## 3. What can be shown by hand

### 3.1 What a reaction leaves, and how long it is kept

**Each side at its strongest**
- *CCFF2:* a voice that asks at one rate wherever it is must ask all day in order to be heard for one second.
- *CCFF1:* the rate may hear his look. His look sets off the reaction, so the voice asks loudly just then.

**Claim.** In the draws, let R be the rate at which a slow part lets go. It may follow his looks in any way, but not what is held. Let κ be the chance that one reaction is carried over (small), and N the number of reactions the slow part remembers. Then

> κ · N ≤ ρ, the share of all letting go that falls inside reactions.

*Proof.* κ is at most R summed over one reaction. What was carried fades by R summed over a whole cycle, from one reaction to the next, so N is one over that sum. The product is the ratio of the two sums. ∎

- *Constant R:* ρ is the share of time spent in the reaction. In CCFF2's example it is 1/30. A carry of 0.1 is kept for a third of a cycle, his ten seconds.
- *R hears his look:* ρ is near one if every look of that kind sets off the reaction and the reaction ends with the look. If one look in five does, ρ is at most 1/5: the other four looks wash the slow part out although nothing happened in her. If a reaction starts without a look, or outlasts it, that part leaves nothing.

**So CCFF1's repair works exactly where the quick part is not needed,** because his look already says what it says.

**A road neither side names.** If the reaction lives in the *same* pool, the draws lose nothing. A passing place (FE5), 1 → 1′ → 2 and 2 → 2′ → 1, is part of a part's own law. It needs four of five places and serves one pool only.

**With haste in front,** R depends on q. *Example:* a haste of m in the reaction and 1 at rest, at a time share φ, gives

> ρ = mφ/(1 − φ + mφ).

At m = 20 this is 0.41, the same as the product with M = 20. At m = 100 it is 0.78. With ν = 0.001 per second and m = 100, a one-second reaction carries over 0.1, and the slow part keeps it for about 230 seconds instead of ten.

### 3.2 One rest, whatever hurries whom

**Claim.** Let his looks be steady or absent and nothing be told. Then the guesses about both people have exactly one resting state. It is always reached, for every m, a, ν, G, T, ℓ and L.

*Proof.* Leave the haste out. The flow is then linear in the shares and has a rest c\*. Haste multiplies the *whole* flow of a pool, so c\* rests under any haste. Let D_p be half the summed distance between c_p and c\*_p. Own rates are positive, so they bring p closer at some rate β_p > 0. An offer table never enlarges a distance. Hence

> dD_p/dt ≤ H_p · [ −β_pD_p + Σ_q ν_q(D_q − D_p) ].

For the pool that is furthest away, the sum is zero or below. H_p has a floor above zero. So the largest distance shrinks to zero. ∎

This is FF2's proof with one thing noticed: *it never uses what the haste depends on.* One pool may hurry and draw at once.

**Why FF2 kept them apart.** If a voice both hurries and draws, its two effects go together, and a guess that averages them separately is wrong by their covariance (FF2, Claim 1). That was a flaw when her parts read her *places*. Now they read her guess, and CCFF3 showed that her place then has the law of the guess, given what was shown, as long as pools show in separate aspects. That proof holds for any Λ that reads guesses. **For her own life the flaw is gone.**

**For a person who is hidden it stays.** Suppose the state thinks with chance w that he just reacted. Truly, w of the carry-over should follow. This form gives about w², and it loosens him by about w(1−w) instead. *Half-known reactions are heard as unrest and not as direction.* The product keeps haste and direction together within each voice and is better here.

### 3.3 What the one rest does and does not promise

It holds for steady looks. **Under lively looks, two histories may stay apart.** Let looks push a part to A and to B in quick turns, with equal strength. Let its haste be n equal factors, from n other parts that follow it at once and, by T, turn with the look. Each factor is x + ε(1−x) during a push to A, and (1−x) + εx during a push to B, where x is the share at A. On average x moves by

> H(x)(1−x) − H(1−x)x, with H = (x + ε(1−x))ⁿ.

The slope at one half is H′ − 2H.
- For n = 1 it is negative for every ε > 0, so the part always comes back to the middle.
- For n = 2 it is positive once ε < 1/3. ∎

So with two hurrying parts, whichever side she was on, she takes in what fits it quickly and what does not fit it slowly, and she stays. When the looks stop, this ends. *Holding can come from what goes on between the two, and never from silence.* This is a possibility in a limit. I do not claim that recordings teach it.

### 3.4 Can the product be kept from a stuck life?

**Its strongest form.** The danger needs many voices in a closed loop and no news. With news it is small. Take three pools of two places, each hearing the other two, with e^{2J} = 4, so t = 0.6 and 2t > 1. When all three leads equal m, the drift is

> 2a·m·[(2t−1) − t²m²], with a = λcosh²J, and rests at m = ±0.745.

Let each pool's looks give e nats of evidence per second for its true place. In the filter's own noise, which her looks supply, the chance per second of changing sides falls as exp(−B). Along the line of equal leads,

> B = 3 · 2∫₀^{0.745} f/(1−m²)² dm / s² ≈ 0.55a/s² ≈ 1.7 λ/e, with e = 2s².

(The formula is for faint news. Another path could only make B smaller.) **So while she is seen, she is stuck only in parts that move much faster than they show.** Slow parts that show at all are safe.

**In silence** e is zero and B has no limit. Her rates read her guess, the guess rests on one side, and her chances stay on that side for ever. Reading places would not do this, since three parts always change sides in the end. So CCFF1's warning is right, and it concerns what is faint, hidden or absent.

**Can a condition on M prevent it?** For two places, FF2's ϱ(t) < 1 does. It had no rule for five. Here is a sufficient one. For voice q, let Δ_q be the logarithm of the largest cross-ratio in its table of 20 rates by 5 places, and τ_q = tanh(Δ_q/4).

*Claim.* If the largest eigenvalue of the table 4τ_pq is below one, the product has only one rest.
*Proof.* Measure the distance between two sets of shares by the largest logarithm of a ratio of ratios (Hilbert's). By Birkhoff, voice q passes on at most τ_q of its own distance to the logarithms of the 20 rates. By the matrix-tree theorem, the resting share of a place is a sum of products of four rates, one product per tree. So the resting shares of p differ by at most 4Σ_qτ_pqd_q. Under the condition, two rests must coincide. ∎

With seven equal voices this needs τ < 1/28. No cross-ratio in a voice may then exceed 1.15. The condition is not necessary, but it shows the trouble: a cap that is safe for *every* trained table leaves the product almost nothing. FF2's count points the same way. Seven voices that each change odds by 35 % are already over.

**Would training keep it below?** Only where a wrong firmness shows within a recording. For slow parts it does not.

### 3.5 What agreement does

CCFF3 objects that with draws someone whose parts all pull one way "could never be shown to stay that way longer than one whose parts differ". As put, this is not so. Let p leave its place by its own law at rate a, and hear others at rates ν. If all others offer the same place, p leaves at a. If all offer another, it leaves at a + Σν. *A part that agrees stays longer, without limit to the ratio.*

What is lost is finer. **When one part has given way, how often does the whole follow it?**
- *Draws of equal strength, own rates small.* The number of parts on a side goes up and down with equal chances, so the whole follows with chance 1/n. With unequal draws, the chances *over all parts add to one*, since a weighted share is kept on average.
- *Product,* four parts with e^{2J} = 4. The odd part returns at rate e^{3J}. One of the other three follows at 3e^{−J}. So the next step goes on with chance 3/19, then it is even, and the whole follows with **0.08** instead of 0.25.
- *Haste in front* can lower the chance for one side, but raises it for the other. With two sides whose m differ twofold it is 1/15 and 8/15.

So in the product the whole can be firmer than its parts. In the draws, *one* side can be firm and the other brittle, but not both.

### 3.6 The three forms

| | Product | Draws that hear his look | Haste in front of draws |
|---|---|---|---|
| κN for a quick reaction | up to 1 | up to ρ, what his look foretells | up to 1 |
| one rest in silence | only under a cap | always | always |
| shares exact in silence | no | yes | no: §3.2 |
| a part stays longer in agreement | yes | yes | yes |
| both sides outlast a part that gives way | yes | no | no |
| what another part does depends on the place left | yes | no | no |

## 4. Training data and objective

**Data.** Single Seamless Interaction recordings, both people in 100 ms windows, never joined in time. Each person in turn takes her place.

**Objective.** CCFB2's equation in CCFD2's chained form, unchanged. Score a window, show it, score the next:

$$
\mathcal L=\mathbb E\Big[-\sum_j\log p\big(Y^r_j\mid Y^r_{<j},\ \Phi(s_t;x_{\setminus H})^r,\ \eta_E\big)\Big]
$$

The questions are the brief's: both seen; one plain and then acted on; one hidden; both hidden; some with the asked person's numbers at their start. No reward for holding, firmness or change.

**How each part is paid**

| Part | From birth? | First use |
|---|---|---|
| draws ν, G | by the square, once q leans and p shows | this part follows that one a little later |
| haste m | by the square, once q leans | a change is likelier just after something quick, wherever it goes |
| a | from the first step | the same, just after his look |
| T | one closed link (its slope at zero needs only ν and a leaning q) | a look leads elsewhere while something is held |
| one rest | **never** | none; it is in the form because no recording can teach it |

- **Haste and draw have separate first uses,** so "a reaction leaves something" does not begin at a flat pass.
- **CCFF2 expected ν to fall to zero,** because offers cost memory. With haste in front, ν can be small and still work, so that reason goes.
- *Example of size.* A slow part changes with chance 0.1 in one second of reaction and never otherwise, once in 30 s. Knowing when is worth 0.1·ln 30 = 0.34 nat per reaction, if the slow part shows at once. For a faint one it is far less, and I cannot say how much.
- **Beyond a portrait and a slow graded state,** this pays for *when* a slow part changes. It is left over after the last look, the resting face and the scene, since none of these says that she reacted and is now loose.
- **The simpler solution:** all m at one and ν at zero, with his look moving each part alone. If that wins, parts do not hear each other in these recordings.

**A real absence, in one sentence.** Its speed is untrained (`own.time`), and at any speed above zero the form alone brings both guesses, and her chances, to the one rest.

**Removal (Principle 5).** *All m at one:* a reaction leaves almost nothing, or the slow part forgets between reactions. *All ν at zero:* a change in one part no longer leads another anywhere.

### Which trained result decides the rest

Train the product beside it on the same recordings, as a witness. Then read four things.

1. **Does the place left matter?** For one voice at one place, the logarithms of M are 20 numbers, one per way k → i. They split into 1 for haste, 4 for destination, and 15 that depend on the place left. *If the 15 are near zero, this form loses nothing.* If they are not, and the product also forecasts better after a reaction, this form is wrong about people. Read this in pools that show plainly, since faint ones can be renamed (FE2).
2. **Does the whole follow?** Take moments when one part has given way and the others show plainly. If the whole follows clearly less often than §3.5 allows, *for both sides,* parts hold each other up and the product is right.
3. **Is haste needed?** If all m come out near one, or his looks foretell nearly every reaction, CCFF1's shorter sum is enough.
4. **Is the product over its threshold?** If it is well below in every loop, the danger is not real, and results 1 and 2 decide alone.

**Until then I would carry haste in front of draws.** A wrong law in it shows up in results 1 and 2. A stuck life in the product shows up nowhere in the score. If 1 or 2 goes against it, the honest next step is a joint table for the few parts that hold each other up (FE4), and not a cap on M.

## 5. What could no training result ever show, because this forbids it?

- **That a held part eases one way out and not another.** What hurries, hurries every way out. *Law about people;* result 1 tests it.
- **That both of two sides outlast the parts that give way.** *Law about people;* result 2 tests it.
- **That something outlasts any length of silence.** With σ above zero, one rest is reached and it is the same for every pair, because their numbers enter only through looks. *Form.* CCFF1 calls it a condition of correctness, since any finite set of parts with positive rates has one long-run law. What lasts about him is in z.
- **That a half-known reaction points somewhere** as strongly as a known one. *Form;* §3.2.
- **That what she hides in one part moves her other parts** (CCFF3). Kept from the brief.
- **Which pools are quick and which slow** is *not* fixed, nor which hurry or draw.

## 6. How it differs

- **Gated recurrent networks are the closest relative.** Haste is an update gate and the bracket is a candidate state. Here the gate reads the *other* parts and his look, never the part itself, and the candidate is a mixture of proper chances. A gated network can imitate all of this, but it has no guarantee of one rest.
- **Attention.** The offers are a small attention in which his look is the query, over places she may go to and not over stored moments. Attention alone has no speed of change.
- **State-space models.** With m at one and a fixed look, this is a linear one. An input can change its speed in selective versions, but not what another part of the state currently holds.
- **Memory networks.** No slot is addressed.
- **Nearest earlier designs.** FF2 had haste in front of draws, with one pool set apart for it. CCFF1 had offers that hear his look. New here: the split is not needed once rates read guesses; the bound κN ≤ ρ; the escape while she is seen; the condition for five places; the split 1 + 4 + 15; and the correction in §3.5.

**In the literature.** Chains whose rates read their own chances are called nonlinear Markov chains, and when they have one rest is an active question. "The whole follows one part" is the fixation probability of the voter model, whose tie to a stationary law is known. The trade between how strongly something is written and how long it lasts is known from models of synapses, where a transfer from quick to slow parts under a gate is one answer. I found no source with this exact line, after one search per topic. That is weak evidence.

## 7. Open

1. Do people's parts hold each other up within minutes? Results 1 and 2 are the only way I see to know.
2. How far does the covariance of §3.2 bend m? Hidden people ask for a larger m than seen ones, and one m must serve both.
3. When pools share an aspect of a look, place and guess drift apart (FG6). A strong haste may widen the drift.
4. Does the holding under lively looks (§3.3) survive with noise and with lag?

## Sources and what was read

**In the repository, in full:** the common instructions, brief.md, problem-core-operation.md, the FG brief, Report 157, FF2, FF6, CCFF1, CCFF2, CCFF3. **In part:** Reports 152 to 156, CCFB2 (section 1.3), CCFD2 (section 2.0), CCFE1 (sections 1 and 2, parts of the rest), CCFE2 (section 2.0), FE5 (its passing place), seamless-interaction.md (first two thirds). **Not read:** FF1, FF3, FF4 and FF5 except through the critics; FE1 to FE4 and FE6; all other files of this round.

**On the web, only search extracts, no paper opened:** [nonlinear Markov chains and uniqueness, arXiv 2303.15898](https://arxiv.org/html/2303.15898v8); [their convergence, arXiv 2407.00314](https://arxiv.org/pdf/2407.00314); [Masuda and Ohtsuki on fixation in directed networks](https://arxiv.org/abs/0812.1075v2); [theory of gating in recurrent networks, arXiv 2007.14823](https://arxiv.org/pdf/2007.14823); [Roxin and Fusi on moving memories from quick to slow parts](https://pmc.ncbi.nlm.nih.gov/articles/PMC3723499); [Lindsey and Litwin-Kumar on gated consolidation](https://elifesciences.org/reviewed-preprints/90793). **From memory:** Birkhoff's contraction, the matrix-tree theorem, the filter equation for two places, the escape formula for faint noise.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
