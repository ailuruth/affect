# FE2: what fixes the quantities

Designer FE2, round FE, 2026-12-22. Builds on FD5 and starts from CCFD1's first objection to it.

**The question.** A trained model says "this act of his *changed* her", "that look only *told* how she is", "she holds this *firmly*". CCFD1 showed that her five unnamed quantities can be mixed, with a read that undoes it, so that every forecast stays the same and *told* becomes *changed*. When do these words mean one thing?

**The answer in short**
- **The mixing is real but limited.** What limits it is how loudly she speaks *both for and against* each quantity, compared with how fast that quantity changes. In CCFD1's example the act tells in one direction only. Add an equally loud sign for the other side, and the false change falls from thirty times the base rate to at most about once the base rate (§3.2).
- **The weakest condition I found:** every quantity has its own look that speaks loudly for it while little changes (§3.3).
- **Taking her own look out of the rates is enough, but more than needed.** Of its 32 weights for each ordered pair of quantities, only *one* number is in doubt. I fix that one and leave the other 31 free (§3.4).
- **What she never shows cannot be fixed.** For it, "told or changed?" has no answer in these data.

**A share means *how sure*.**

## 1. The operation

For each person r, with r̄ the other; k → i is "from k to i" within one pool. Right-hand sides use the values from the step before.

$$
\textbf{(1)}\quad \Lambda^r[k,i]=\exp\big(L_{ki}\cdot\chi^r\big),\quad L^{\text{own}}_{ki}\perp(E_i-E_k),\qquad \chi^r=\big(\omega^r,\ \xi^r,\ c^r,\ a^r\odot Q^{\top}[\omega^{\bar r};\xi^{\bar r};c^{\bar r}]\big),\qquad a^r=z^r_{1:8}/z^r_{9:16}
$$

$$
\textbf{(2)}\quad c^r\leftarrow \mathrm{norm}\Big(c^r e^{\Delta t[\sigma(\Lambda^r-\mathrm{diag}(\Lambda^r\mathbf 1))+\mathrm{diag}(E\xi^r+g^rF_{\omega^r}\xi^{\bar r})]}\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,c^r,Q^{\top}[\omega^{\bar r};\xi^{\bar r};c^{\bar r}]\big)
$$

$$
\textbf{(3)}\quad p\big(Y^r_j\mid Y^r_{<j}\big)=D\big(c^r_{t_j},\eta^r\big)
$$

**Seven assignments:** Λ, the condition on L, χ, a, c, z, read. The diagonal is written out in line (2); a strict counter makes it eight.

**The new part** is the condition ⊥. L^own are the weights on what r shows, and E_i is what r's look tells in favour of i. In words: *her look may hasten or slow any change, but the part of it that tells for i against k is not also counted as driving her from k to i.*

**The marks,** as Report 155 fixed them. ω is *seen*, *hidden* or *absent*, one mark per person. ξ is zero unless that person is seen. σ is 1 while the two are together, seen or hidden; apart, it is untrained (`own.time`). g is 1 in recordings, and 0 for his row in living. v is 1 while both are seen, and 0 for her row in living. In recordings both rows are guesses. Whether her row is *drawn* in living is FE1's subject and changes nothing here.

## 2. What is learned

- **State.** c: per person four pools of five shares. z: per person sixteen numbers, eight sums and their eight weights.
- **Input.** ξ: 32 numbers that sum up one person's last 0.8 s of face, head and voice. ω: three marks per person.
- **L:** for each of 20 ordered pairs in each of 4 pools, one weight vector over χ. Its 32 entries on ξ^r have 31 free directions.
- **E:** 20 × 32. **F:** two such tables, for *r is seen* and *r is hidden*. Neither has a constant, so silence tells nothing.
- **Q:** 55 × 8. **ψ:** a small map to sixteen numbers, the last eight positive. **D:** the read. **η:** what is already known of the two people and the prompt.
- **At birth:** L's constants are spread from about a second to some minutes, its other columns are zero, and z starts at a learned value. All weights are shared by both rows and all pairs.

## 3. What can be shown by hand

For one moment, let Λ° be the table with its diagonal, and τ_k what is told in favour of k. Before norm, a pool moves by p′ = pG with G = Λ° + diag(τ).

### 3.1 Which renamings leave every forecast alone?

**Straight mixing.** Replace p by p̃ = pT with T invertible, and G by T⁻¹GT. The read undoes T. This is a model of the same kind if every off-diagonal entry stays non-negative at every moment that occurs.

**Silence removes part of it.** A pool of five has 25 numbers in T, one of them an idle scale. In silence nothing may be told, so T⁻¹Λ°T **1** must be a multiple of **1**. Then T**1** is a positive eigenvector of Λ°, and by Perron's theorem T**1** is constant. ∎ (This is FD5's proof, now with mixing allowed.) **What is left is 20 numbers: one for each ordered pair.** Call it x_ki, the off-diagonal part of T close to "no change".

**Nothing curved.** Could a read undo a *curved* renaming? No, under three conditions: the rates read no shares, no quantity is spare, and some look separates all pairs by different amounts. *Proof sketch.* Such a look, set against silence, isolates each single conversion k → i, so together the moments generate all volume-keeping linear maps. A smooth renaming that carries one model's movements into the other's respects this whole group. The symmetries of the group are the mixings and the mirror map A → −Aᵀ. The mirror turns points into planes when there are more than two quantities, so it does not fit. After a mixing is undone, every point has the same movements that leave it at rest, so it is the same point. ∎ When pools read each other's shares, this is open.

### 3.2 Two quantities, exactly

Let p be the share of 1, b the rate 2 → 1, a the rate 1 → 2, and s what is told for 1:

> p′ = b(1 − p) − ap + s p(1 − p).

A mixing only moves the two places called "certain": from 0 and 1 to A and B, with p̃ = (p − A)/(B − A). The new rates are the flows at these places:

> b̃ = p′(A)/(B − A), ã = −p′(B)/(B − A), s̃ = s(B − A).

So **a mixing is allowed exactly when, at every moment, the flow points inward at both new ends.**

*CCFD1's example* is A = 0, B = 1/(1 − α), with rates λ both ways. It gives ã = λ(1 + α) + αf/(1 − α), as CCFD1 found. It is allowed because its act tells *for* 1 only.

*Now add a look that tells against 1 with strength f₋.* Put B = 1 + β. The flow at B points inward only if

> f₋ β(1 + β) ≤ λ(1 + 2β), so β is at most about λ/f₋.

With λ = 1/300 and f₋ = 1, β ≤ about 1/300. An act of strength f can then be given a false rate of about fβ:

> **false change ≤ about λ · f/f₋.**

With f = 1 this is 0.0033 per second, not 0.11: once the base rate, not thirty times. Moving the ends *inward* is limited likewise, by the looks *for* the end that moves.

**In words:** the freedom is as large as the doubt that is left when she is at her surest. There, the share of the other side rests at about λ/f₋.

**"How firmly" suffers far less.** In silence, A = −α gives b̃ = (b + α(a + b))/(1 + α + β). With α ≤ b/f₊, it exceeds b by at most the fraction (a + b)/f₊. In the example that is under one percent.

### 3.3 The weakest condition

**Claim.** Suppose every quantity has some look that speaks for it as strongly as one likes, compared with the rates at that moment. Then T only renames quantities.

*Proof.* As the look for i grows, the rates drop out of the comparison. So P_i = T⁻¹e_ie_iᵀT has no negative off-diagonal entry. The P_i add up to T⁻¹T = I, whose off-diagonal entries are zero. Non-negative numbers with sum zero are zero, so every P_i is diagonal. Each is then a single quantity, and T is a renaming with a rescaling, which silence removes. ∎

Nothing here uses the exponential, and her look need not leave the rates. Quantities need not be shown one at a time either: it is enough that some positive sum of the strong looks tells nothing, while together they separate all pairs.

**Weaker still, for small mixings.** To first order, a mixing changes the rate k → i at each moment by x_ki(τ_k − τ_i), beside terms without telling, which are smaller when looks are loud. The rate must stay positive, so

> −min Λ[k,i]/(τ_k − τ_i) ≤ x_ki ≤ min Λ[k,i]/(τ_i − τ_k),

each minimum over the moments where its denominator is positive. **So each pair needs one look for k over i and one for i over k, both loud and at a calm moment.** If looks go one way only, that side stays open; this is CCFD1's case. Whether pairwise looks also exclude *large* mixings, I leave open.

These ranges can be read from trained weights and the moments met. **A rate should be stated with its range,** not as a bare number.

### 3.4 Is taking her own look out enough?

**Yes, by form.** If ξ^r is not in the rates and E's rows differ, T⁻¹diag(Eξ)T must be diagonal, as CCFD1 proved. **But it removes 32 weights per pair where one is in doubt.**

*Which one.* Take small looks, and rates small beside what looks tell. The mixing adds x_ki(E_k − E_i)·ξ to a rate Λ₀. In the exponent this is

> L^own_ki → L^own_ki − (x_ki/Λ₀)(E_i − E_k), and likewise for his look, along F_i − F_k, with the *same* x_ki.

So her look's weights can slide along E_i − E_k and nowhere else. Requiring L^own_ki ⊥ (E_i − E_k) gives x_ki = 0 for every pair whose E rows differ. ∎ (To first order. The terms left out are smaller by about the rate, times the size of L, over the size of E_i − E_k.) His look needs no condition of its own: with x fixed, F is fixed too.

| | her look and her changes | what it forbids |
|---|---|---|
| FD5 | free | nothing; one number per pair is fixed only by how loud looks are |
| CCFD1's repair | none, except through another pool | that a look marks a readiness to change, or the start of something |
| here | all but one direction per pair | that the *same* aspect of a look both says "she is at i" and brings her there |

**Is anything lost that recordings could have shown?** For faint looks, no: the forecasts are equal. For loud ones, a little. A look that truly does both would show it by its shape, since e^x and x part. That is booked as telling here. It is form, and I name it.

**CCFD1's open question: how firm is the repair when E is weak?** A mixing x that the form cannot copy leaves an error of about x·f in a rate λ. That costs at most about (xf)²/2λ nats per second, and only if changes were plainly seen. So the repair, CCFD1's or this one, holds only as firmly as looks are loud. At E_i = E_k it says nothing at all.

### 3.5 Which readings survive any mixing?

| Reading | Any mixing? |
|---|---|
| Every forecast, and where a long unchanging moment leads it | **survives** |
| How fast the start is forgotten in an unchanging moment (for two quantities a + b) | **survives:** T⁻¹GT has the same eigenvalues |
| Whether the order of two acts matters | **survives:** GH − HG is zero in all versions or in none |
| How many quantities are needed at all | **survives** |
| At which *forecasts* an act changes nothing | **survives** |
| How long one single quantity lasts; how sure she is | within the range of §3.3 |
| How much an act tells, how much it changes, whether it "drives her out of i" | within the range; **no meaning without loud looks both ways** |
| FD5's bounds on keeping and forgetting | true in every version, but their numbers differ |

The fifth line gives telling a meaning without names: **an act only tells if there is a state sure of the opposite that it leaves unmoved.** What a mixing shifts is what counts as *sure*. This is why loud looks settle it: they show how sure she can be.

*Spare quantities.* If two quantities behave alike in L, E, F and D, any division between them is equal. Read their sum only.

## 4. Training data and objective

**Data.** The Seamless Interaction train split, both people every 100 ms, single recordings of some minutes. z comes from other recordings of the same session, whose order is unknown.

**Objective.** CCFB2's equation in CCFD2's chained form: score a piece, show it, score the next.

$$
\mathcal L=\mathbb E\Big[\sum_j-\log p\big(Y^r_j\mid Y^r_{<j},\ \Phi(s;\,x_{\setminus H})^r,\ \eta_E\big)\Big]
$$

Usually one person is hidden, sometimes both.

**What it pays for, plainly.** It pays for forecasts, never for words. Two versions that differ by a mixing cost the same, so *no objective built on forecasts can prefer the true one*. What the design claims is narrower: with loud looks both ways, only a narrow range of versions exists, and the condition ⊥ picks one within it.

**Which moments in ordinary talk teach the split, in order**
1. **Plain moments on both sides.** She is clearly one way for a while, elsewhere clearly another, and little changes. These fix the quantities. They are common and paid for early, through E and D. The chain helps, because a scored piece is then heard through E.
2. **His act against what she plainly held,** with her hidden just then (CCFD2's question). Suppose her own looks of strength f left the opposite side at λ/f. An act of his that only tells, with strength F, moves her by about λF/f per second. A real change moves her at its rate. *So the smallest change that can be told from a sign is λF/f, which is also the limit on false change in §3.2.* What the data can show and what the model can mean stop at the same place.
3. **Silence.** It teaches how fast things fade, which survives any mixing.

Moments at an even split teach nothing about it (FD5).

**The simpler solution.** A good face reader, with L near zero on his channels. The condition does not prevent it. It only makes that result readable: near-zero L then *means* that he tells and hardly changes.

**CCFD2's shared channels** (one set for telling and changing) fit the condition too. But they lose a help: in the operation above a real change scales with the pair's a, and a false one does not.

**In living,** only c and z move, and z only about him. The split matters most here, because g silences what was booked as *telling*. A false change would still let her act move her picture of him. By §3.2 that leak is at most about λF/f per second, and zero to first order under ⊥. The same limit holds for a drawn row, which hears no telling.

**A real absence, in one sentence:** nothing here teaches it, so its speed and L's columns for *absent* are left to the form and to `own.time`, and nothing is claimed about them.

**Beyond a portrait or a slow graded state:** what FD5 already earns, namely clear leads fading faster than faint ones, and acts whose effect depends on what is held. The condition adds no forecast. It adds meaning.

**Removal (Principle 5).** Without the condition, forecasts stay nearly the same, but two trainings may disagree on how much his acts change her. In living, her picture of him then drifts with her own acts by that much.

## 5. What could no training result ever show, because this forbids it?

- **That one aspect of a look both tells of a change and brings it.** Form (§3.4).
- **Whether his act tells or changes something she never shows.** This is not our choice. Where E_i = E_k, no forecast can say, and *how firmly she keeps it* is loose too. Such readings should be left blank.
- **That telling differs between pairs:** FD5's law, unchanged. Such a difference is booked as change.
- **That her own act is news about him** (g): form, proved in FD5.
- **That any of this is cause.** The split concerns forecasts. If the room upsets her and he winces first, his wince is still booked as a change.

## 6. How it differs

- **Attention** has the same kind of freedom: keys and queries can be mixed against each other and nothing shows. There it is harmless, since nobody acts on their names. Here g and a drawn row do act on them.
- **State-space models** can be mixed without limit, since their state has no signs to keep. Here positivity and plain looks limit it. What this can *represent* is no more than a dense, positive, input-driven state-space model can.
- **Memory networks** have places fixed by address, but what a place means is as free as here.
- **FD5, the nearest:** same movement, one relation more and 20 numbers fewer per pool.

**Close relatives, plainly.** The geometry is known: which positive cones all movements respect is the *positive realization problem* (Benvenuti and Farina). In *non-negative matrix factorisation*, uniqueness follows when data are spread over the faces of the cone (Donoho and Stodden; Huang, Sidiropoulos and Swami). §3.3 is a cousin of this for movements in place of data points. Bilinear systems are known to be fixed only up to a similarity. Equivalent hidden chains have long been studied for ion channels. David and others prove that input-output hidden Markov models are identifiable under their conditions, which I have not read.

**Perhaps new, in small steps:** the limit λ·f/f₋ on mistaking telling for change; that one number per ordered pair is in doubt, and along which direction; and that what can be learned and what can be meant stop at the same point.

## 7. Open

1. Do people show both sides loudly? Warmth may have its look while its absence has none. Then one side stays open.
2. Can renamings depend on what *another* pool holds, once rates read shares? §3.1 does not cover it.
3. For more than two quantities, the range in §3.3 is first order only.
4. Training may stop short of the best forecast. A mixed version that is only *nearly* as good is then not excluded.

## Sources and what was read

**In the repository, in full:** the common instructions, the FE brief, Report 155, FD5, CCFD1, CCFD2, CCFD3, problem-core-operation.md. **In part:** brief.md (Goal and Principles in full, then part of the foundations section), FC2 (to its §3.6), CCFB2 (the objective), Report 154, research/seamless-interaction.md (lines on sessions, partners and lengths). **Not read:** FD1 to FD4, FD6 and other earlier files, except through the critics; the other FE designs.

**On the web, search extracts only, no paper and no full abstract:** [Benvenuti and Farina](https://ieeexplore.ieee.org/abstract/document/1298991/); [Benvenuti's survey](https://iris.uniroma1.it/bitstream/11573/1644446/1/Benvenuti_preprint_Minimal_2022.pdf.pdf); [on uniqueness in non-negative factorisation](https://arxiv.org/abs/1709.00614); [bilinear systems](https://www.researchgate.net/publication/224384612_Input_Classes_for_Identifiability_of_Bilinear_Systems); [aggregated Markov processes](https://www.cambridge.org/core/journals/journal-of-applied-probability/article/abs/canonical-representation-for-aggregated-markov-processes/D21B644D94227A9591ADE4D32708960E); [David and others](https://link.springer.com/article/10.1007/s11222-023-10364-7). **From memory:** Perron's theorem and the symmetries of the group in §3.1. One or two searches per topic, so "perhaps new" is weak.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
