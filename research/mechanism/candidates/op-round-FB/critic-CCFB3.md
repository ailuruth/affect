# Critic CCFB3, round FB: consistency and hand-coding

2026-12-22. All five designs were read in full. Algebra is by hand.

**Main findings**
- **All five stay, with repairs.** None names a situation in its lines, except one flag in FB6. None rewards his expressions. All say that the forecast never trains her acts through his response. None claims that the recordings teach what longer time apart does, but two objectives (FB3, FB4) lean that way at the joins between recordings.
- **Unequal influence between two people can be learned only per pair.** FB1 ties the two directions. FB3 frees them, but as weights shared by all pairs, and there "she" is an arbitrary label. Only FB5's pair gains can show that he moves her more than she moves him. This also corrects round FA's repair S (§2, "All designs").
- **Three conclusions are partly put in by the form:** FB5's "only disagreement of direction ends", FB3's condition whose own record can only fill, and FB6's "only a change is kept". Each can be freed without a new assignment.
- **FB5 starts every new pair at no influence at all,** and calls that "the average pair".
- **FB1 and FB5 fit together exactly.** In FB1's movement, both the one-way part inside a person and the opposed part between two people cancel (§4).

## 1. Counting

| Design | Equations | Assignments, counted honestly | Against FA5 (3 equations, 4 assignments) |
|---|---|---|---|
| FB1 | 3 | 4: pull, state, speed, read | same count; shorter to write |
| FB3 | 3 | 6: attraction, rates; state, trace, course speed; read. As claimed | longer by 2 |
| FB4 | 3 | 7: mismatch, pull, conversion; condition, portrait, time seen; read. As claimed | longer by 3 |
| FB5 | 3 | **7, not 6:** rates, attraction, u; state, influence, **the running time n**; read. FB4 counts the same thing | longer by 3 |
| FB6 | 3 | **7:** trace, memory read, attraction, conversion; state; write; read. It offers "six, or seven" | longer by 3 |

## 2. The designs

**The test.** A choice is **structure** if it says *how* things compete, as attention's softmax does. It is **a law about people** if it settles, for every possible training result, something that could have been otherwise between two people.

### All designs: two shared points

**S1. "She" is only a label in the recordings.** Each person in turn takes her place, or the choice is arbitrary. The data then look the same with the two rows exchanged. Give the operation two shared cross matrices, C₁ (her row to his) and C₂ (his to hers). The loss is the same for (C₁, C₂) and (C₂, C₁). So any difference that training finds between them is an accident of the start, not a fact about people.
- *Consequence:* whether the two are tied (FB1) or free (FB3), the lean between two people cannot be shown.
- *This also applies to CCFA3's repair in round FA* (S = −Sᵀ across the rows). It can show that quantity i moves j more than j moves i. It cannot show that one *person* is moved more.
- *Repair:* a few gains that belong to the pair, as in FB5.

**S2. The state's speed in a real absence is never trained, in any design.**

| Design | Where the speed in an absence comes from |
|---|---|
| FB1 | the constant of a formula fitted in company |
| FB3, FB5 | a weight for a mark that never occurs, so it stays as it was at birth |
| FB4 | not said: the mark for "not there" is in the words but in no line |
| FB6 | the same speed as a hidden stretch, because the rates see only ξ, which is 0 in both |

FB6's case is a law by default: an absence is a very long hidden stretch.
- *Repair:* one rule for all. The speed reads the three-way mark, and its value for "absent" is openly the operator's `own.time`.

### FB1: hold and hand over

**Strongest form.** One free matrix. Its mutual part makes places to be in, its one-way part moves and removes them, and the designer builds neither. It is the shortest design of the round and fixes the least.

I rechecked §3.1 (the one-way part cancels because eᵀRe = 0), the numbers of §3.4 (3.56 near x = 0.66, and 5), and the step bound of §3.2. All agree with the lines.

**1. Speed zero is not "an ordinary value it can reach".** The speed is a square, (Uξ)². It is zero only where Uξ is *exactly* zero, and there its slope is zero too. Training can come near and never arrive. Near is not enough: 10⁻⁴ per second looks like standing still in a recording, but a month is 2.6 million seconds, or 260 natural times. The first row of its table ("speed zero: all of it, exactly") is then never a trained result.
- *Kind:* **a small law:** nothing waits exactly.
- *Repair, same length:* ρ = Δt [Uχ(ξ, mark)]₊, as in FB3. Zero is then reached over a whole region, and training needs a smooth stand-in for the slope there.

**2. Influence is free inside a person, not between them.** "No sign, symmetry or order is imposed" is too strong. Both rows use the same cross block, so her row moves his exactly as his moves hers.
- *Kind:* **a law about people:** everybody is equally easy to move. The tie *inside* a row is Principle 3. The tie across is not.
- *Repair:* pair gains (S1). Two assignments more.

**3. The leaning alone equals the leaning in company.** B's constant is fitted while people are together and then applies when nobody is there. No result could show that she leans elsewhere when alone.
- *Kind:* **a law by default.** The file states the fact but not that it is one.
- *Repair:* name it as form, or let the mark choose whether the constant acts.

**4. Words.**
- "The one-way part never loosens her hold" is proved for the flow. In line (2) it can fail for long steps. Near the even split of a ring, one step multiplies a deviation by α + (1 − α)(s + iq), where α = e^{−ρ}, s is the mutual part and q the one-way part. With s = 0 and α near 0 this has size |q|, which may exceed 1. *Repair:* add "for steps short against 1/ρ" to the headline.
- "The mutual part may also tire of what it holds": W has no memory, so nothing tires. It may *work against* what it holds.
- Whether U is shared by the two rows, and whether her row is pushed by his input directly, is not said. Both matter for Principle 3. *Repair:* one sentence.

**Structure, and rightly so:** sharing within a pool; one speed per pool; influence in pairs of quantities.

**Principles.** Serves 1, 2 and 10, and 3 through one law for both rows. 6 unserved, and it says so. For 5 it gives no prediction of what removing R or W should change. *Repair:* one sentence.

**Ruling: stays.**

### FB3: until its course has run

**Strongest form.** What is held keeps a record of its own holding, on a clock that may stand exactly still. The record leaves the step alone and tilts the ground under it. T1 and T2 are correct, and T2 is the only exact waiting in the search that is open to training.

**Is it a general operation, or a rule about how matters end?** An operation. Ψ starts at zero and may have any sign, so a condition may wear out, wear to a level, deepen, or keep no record. "Until its course has run" is one of these regions. The title promises more than the form, as FA6's did.
- *Repair:* describe it as "a hold that keeps a record of itself".

**One real rule remains inside it.**

**1. A condition's own record can only fill.** While quantity i is held, c_i is above f_i, and the trace moves only towards c. What the two do can speed the course up or stop it, but never turn it back. So nothing can *renew* a condition through its own record. Renewal must come from the push of the moment, or by way of another pool. Being finished and being used up also become the same thing.
- *Kind:* **a law about how matters end.**
- *Repair, no new assignment:* let the trace move to a learned target, f_t = f_{t−1} + (1 − e^{−Δt r}) ⊙ (s(χ_t) − f_{t−1}), with s between 0 and 1. χ already reads c, so "follow what is held" stays within reach. T1 needs only that f stands still during the step, and T2 only that r = 0. Both survive. T3 then holds where the learned target follows c.

**2. T3 is proved where its best use does not occur.** The bound on a stay assumes nobody there, so no push. But a course counted "in what the two do" runs only while they are there and pushing.
- *Repair, by hand:* let the push difference in the pool stay within ±p. The rest obeys y = tanh(Jy − ψd/2 + b/2) with |b| ≤ p. The well cannot vanish before d₋ = (2θ_c − p)/ψ, and has vanished by d₊ = (2θ_c + p)/ψ. Since y still lies between y_c and 1,

  ln[(1 − d₀)/(1 − d₋)] ≤ τ_stay ≤ ln[(y_c − d₀)/(y_c − d₊)], if d₀ < d₋ and d₊ < y_c.

  So the stay is an *interval* of course time, wider with a stronger push. "A fixed amount of course time" should become "a bounded amount".

**3. "Training decides which"** (time alone, what the two do, or nothing) is true in company and in hidden stretches. It is not true for an absence, as §4 of the file itself says.
- *Repair:* add "while they are together" to the opening.

**4. Joins between recordings with Δt = 0.** The state passes from one recording to another, in unknown order, as if no time had gone by. That pays her for carrying a condition and its half-run course unchanged over a break of unknown length.
- *Kind:* **a small law taught by the data,** the one round FA warned of.
- *Repair:* drop these joins. The hidden stretches already do the work.

**5. The cross blocks of Ψ** are "the one place where reciprocity is learned". By S1 it cannot be learned there.
- *Repair:* pair gains, or withdraw the sentence.

**Structure:** the read that does not see the trace. The file gives its reason and its cost.

**Principles.** Serves 1, 2, and 3 within rows. 6 is unserved and the file does not say so. A course that has run out is not a need that was met. For 5, it gives signs of failure rather than a prediction.

**Ruling: stays,** with the learned target.

### FB4: portrait and condition

**Strongest form.** One mismatch feeds a part that can rest only in a few places and a part that can rest anywhere. If she can hold nothing, all of today ends up as his character. That follows from the lines, and nobody put it there.

I rechecked result B, the six stable states at strength 4, and N₀ = TD/V. All agree.

**1. A portrait that moves ever more slowly.** The step is 1/(N₀ + N). For every training result, a change after ten years needs about ten years to be half believed, and no single evening can count for more than its minutes.
- *Kind:* **a law about people,** labelled as form for an honest reason: in random order, equal weights win. But that reason covers only *early against late*. It does not cover *which moments count*. These recordings could teach that, and the form forbids it.
- *Repair, no new assignment:* a learned weight g(ξ, c) > 0 on each moment, used in both places: P moves by gvΔt/(N₀ + N)·e zᵀ, and N by gvΔt. For the constant column P is then exactly Σ gyΔt/(N₀ + Σ gΔt), still free of order. With g constant it is the present design. The weight on early or late days stays form until dated days exist.
- *What remains:* a long evening counts by its length. If moods last a whole day, the best estimate gives each *day* about the same weight, however long it was. N₀ = TD/V hides this by giving all meetings one length. *Repair:* say so.

**2. That every person has a portrait.** This is nearly **structure.** Training can refuse it: with a large N₀ it hardly forms, and with U = Wᵀ it cancels out of the pull. But N₀ is finite and N grows without limit, so over a life with one person a portrait always forms in the end.
- *Repair:* say so in one sentence. That there is one table per person, and not two, is already listed.

**3. A condition looks the same in everyone.** W is shared, and a condition only *adds* its look to the portrait. No result could show that the same condition shows strongly in one person and faintly in another. The file names this only as open question 1.
- *Kind:* half Principle 3 (she reads him through herself), half **a law about people**.
- *Repair:* list it among the things forbidden. Letting the portrait scale the look is a good question for FC.

**4. "Separate by form" is only partly so.** §7 says "nothing marks where a day ends". The objective does mark it: the portrait is built from *other sessions*, and in question A the condition starts at the even split. The lines make separation possible. The session boundary tells training which part is which.
- *Repair:* say exactly that. It is not a fault, since the boundary is a fact of the recordings.

**5. Question C** pays the condition for fitting another recording of the same session, with no step taken. This is allowed, because it teaches what is the same in both. But strength learned from C is not evidence that anything lasts *through time*.
- *Repair:* one sentence, and judge holding by B alone.

**6. Small.** "−∂F/∂c = m up to a constant" leaves out the entropy's −log c. m is the slope of the rest of F.

**Principles.** Serves 1, 2 and 5 (it says what removal should show). Serves 3 well: W and its transpose are the inversion that Principle 3 asks for. 10 is best met here when U = 0. 6 unserved, and it says so.

**Ruling: stays,** with the weight g.

### FB5: two people, one law

**Strongest form.** Two rows under one law, 16 numbers for the pair, and each direction of influence taught by its own question. That unequal size costs no energy is correct (I redid §4.1 and the split into S and N), and it overturns a belief that round FA shared.

**1. One law for both people** is Principle 3 taken at its word, the operator's decision and not a hidden one. What it forbids, a condition of his that she could not be in, is stated. *No repair needed.*

**2. "Only disagreement of direction ends" is partly the form's own doing.** Inside a row the influence is GᵀG, which can never let go. So whenever anything ends at a steady input, the cause *must* lie between the two. The file calls this "a strong statement about people", keeps it for the sake of the proof, and then states the result without the condition.
- *Kind:* **a law about people:** nobody ever comes to an end of something alone.
- *Repair:* use FB1's free W inside each row. Nothing is lost in FB1's movement (§4). Then one can ask which ends more, the person or the pair.

**3. A new pair does not touch.** The influence starts at a = 0 and n₀ holds it there. The file calls this "the average pair", but it is *no influence at all*. So no result could show that strangers move each other from the first minute, although about two thirds of the sessions are labelled as strangers. It also bars mirroring at first sight, which Principle 3 expects to be possible.
- *Kind:* **a law about people,** and a contradiction in words.
- *Repair, no new assignment:* start from a learned a₀, shared by all pairs.

**4. The angle is not only about the pair.** Her influence is P diag(a^∘)Qᵀ and his is P diag(a^•)Qᵀ, with the same P and Q for everyone. "Each answers in kind" needs A^∘ to be proportional to (A^•)ᵀ = Q diag(a^•)Pᵀ. If the directions in P are unrelated to those in Q, no gains can bring this about. The angle's cosine is tr(A^∘A^•)/(‖A^∘‖‖A^•‖). If every column of Q is at right angles to every column of P, it is 0 for *every* pair, so all pairs would look half opposed.
- *Kind:* **a law about pairs,** hidden in a shared matrix.
- *Repair:* give each channel its mirror image, A(a) = Σ_k (a_k p_k q_kᵀ + a′_k q_k p_kᵀ). Four channels with their mirrors use the same 16 numbers. Then a^• = a′^∘ and a′^• = a^∘ give angle 0, the opposite signs give 180°, and both are open to every pair.

**5. The slow average of influence.** As in FB4: it stiffens, early time counts as much as late, and good days count like bad ones. The file lists all this. That it stiffens is **a law,** forced by undated data. That every moment teaches equally is not forced.
- *Repair:* the learned weight g of FB4.

**6. The read per person** is **structure,** and it is what makes the influence identifiable at all. The caution "predictive influence, not proven cause" is right and should stay beside every use of tie, lean and angle.

**Principles.** Serves 1, 2 and 10, and serves 3 best of the round. 6 is unserved and the file does not say so. For 5, "if a earns nothing, it stays at zero" is close to a prediction.

**Ruling: stays,** with a₀, the mirrored channels and FB1's W.

### FB6: memory of what mattered

**Strongest form.** What is written is her own change, so what did not move her needs no gate. Result D says exactly when this is only surprise under another name. It is the most honest section of the round.

**1. Only a change is kept.** No result could show that something mattered *because it kept her as she was*. Steady company, or a word that stopped her from slipping, writes nothing. By the telescoping of §3A, being shaken and then calmed within one context also counts as nothing.
- *Kind:* **a law about people.** The brief asked for this form, so it is not a fault of execution. But the file presents telescoping only as a merit.
- *Repair, one learned number:* write (clr c_t − clr c_{t−1}) + λΔt clr c_t, with λ of any sign. λ = 0 is the present design. Otherwise what she *was* in a moment also counts. Training then answers whether mattering is only change.
- *A repair that fails:* writing the difference the input made to her step. In FB1's movement this is (1 − e^{−ρ})Bξ whatever she holds, which by result D is only a memory of the input.

**2. "Her" change includes her picture of him.** c is FA5's state, and half of its pools are her running model of him. So a change she only noticed in him is stored as something that mattered.
- *Kind:* words and lines disagree.
- *Repair:* two rows of M under one law (Principle 3), so that "it moved me" and "it moved him" are told apart. No new assignment.

**3. The flag a_t concerns a parting.** With nobody there the trace k̄ dies within seconds by itself, so nothing more would be written anyway. The flag therefore acts only just after he leaves, where it forbids linking her change to what was present last. This is the one place in the round where a line serves an occasion, in a design meant to work without a flag.
- *Kind:* **hand-coding,** small.
- *Repair, shorter:* delete it. M then changes for a few τ after any end of observation and stands still from there. §3F needs the matching small change.

**4. What mattered never fades with time apart.** The file labels this honestly as form. It joins the two other lasting parts, FB4's P and FB5's a, which stand still for the same reason.

**5. One capacity, one trace, log-proportions.** The first two are **structure.** The third is called "a law of weighting" with no short repair. There is one: in FB1's movement log-proportions are the state's own coordinates, and the choice stops being arbitrary.

**Principles.** Serves 1, 2 and 5. 3 is weak until repair 2. 6 is unserved and the file does not say so.

**Ruling: stays as an ingredient,** with λ, two rows and no flag. By its own result D it needs a multistable state under it.

### Principles at a glance

| | 1, 2 | 3 | 5: removal predicted | 6: needs | 10 |
|---|---|---|---|---|---|
| FB1 | yes | yes, once U and B are specified | no | no | yes |
| FB3 | yes | within rows | partly | no | yes |
| FB4 | yes | **yes** | **yes** | no | **yes, at U = 0** |
| FB5 | yes | **yes, best** | partly | no | yes |
| FB6 | yes | weak | **yes** | no | yes |

4 holds in all, since nothing goes to Claude. 7, 8 and 9 are not touched. **Principle 6 is served by nobody,** because FB2 was not written. This is the largest gap of the round.

## 3. Most promising and boldest

**Most promising: FB1.** It has the fewest assignments and the fewest laws. Holding, giving way, standing still and doing none of these are all open to training. Its three laws have short repairs, and the others' best results carry over to it.

**Boldest: FB4.** It claims that knowing someone and being able to hold a condition are one ability, and derives it. If that is true of people, it reaches further than any other result here.

## 4. The join I find best

FB1's movement with FB5's pair gains, and FB3's speed that can be exactly zero. For each row r, with r̄ the other:

$$
\textbf{(1)}\quad m^r_t=B\,\xi^r_t+W\,c^r_{t-1}+A(a^r_{t-1})\,c^{\bar r}_{t-1},\qquad A(a)=\textstyle\sum_k\big(a_k\,p_kq_k^{\top}+a'_k\,q_kp_k^{\top}\big)
$$

$$
\textbf{(2)}\quad c^r_t=\mathrm{softmax}\big(e^{-\rho^r_t}\log c^r_{t-1}+(1-e^{-\rho^r_t})m^r_t\big),\quad \rho^r_t=\Delta t_t\,[U\chi(\xi^r_t,\omega^r_t)]_+,\quad a^r_t=a^r_{t-1}+\frac{\delta_t}{n_t}\big(\psi^r_t-a^r_{t-1}\big),\quad n_t=n_{t-1}+\delta_t
$$

$$
\textbf{(3)}\quad p\big(Y^r_{t,h}\big)=D\big(c^r_t,\ \xi^r_t,\ \eta^r,\ h\big)
$$

ω is *seen*, *hidden* or *absent*. ψ^r is FB5's reading of how r is being moved, from ξ^r and both rows. The gains a start at a learned a₀ and the count n at a learned n₀. **Seven assignments** (m, A, c, ρ, a, n, read). The objective is FB5's: hide one person at a time.

**What holds, by hand.** Take steady inputs, fixed a and positive speeds. Let ℓ be any positive number. Split the influences as FB5 does: A^∘ = √ℓ(S + N) and (A^•)ᵀ = (S − N)/√ℓ. Let W_s be the mutual part of W, and e^r = c^r − c^{r*} the distance from a resting state. Give her row the weight w_∘ = 1/√ℓ and his w_• = √ℓ. FB1's calculation in each row gives

> d/dt Σ_r w_r Σ_pools KL(c^{r*}‖c^r)/ρ = −Σ_r w_r[ e^r·(log c^r − log c^{r*}) − e^r·W_s e^r ] + 2 e^∘·S e^•.

*Proof.* The cross terms are w_∘ e^∘·A^∘e^• + w_• e^•·A^•e^∘ = e^∘·(S + N)e^• + e^∘·(S − N)e^• = 2e^∘·Se^•. The one-way part of W drops out, as in FB1. ∎

**So neither the lean, nor the opposition N, nor the one-way part inside a person appears in the law of holding.** They act only by moving the resting places, until these are gone. In FB5's own movement the opposition does work against the energy at every step.

**What it leaves open to training:** whether a person can come to an end alone or only between two; whether one is moved more; whether strangers move each other; and whether anything waits.

**What it still forbids:** influence that depends on the moment; speeds that depend on what she holds (letting χ read c keeps FB1's region result, but not the law above); and lasting change of a that is not an average.

### Do the other ideas carry over to FB1's form?

Both movements come to rest exactly where c = softmax(m), so every statement about *resting places* carries over unchanged.

| Idea | Carries over? | Gained | Lost |
|---|---|---|---|
| **FB3's trace** (add −Ψf to the pull) | Yes. T2 is exact. T3 is unchanged, since its equation is about rests. T1 holds when W is symmetric with no eigenvalue below −2 | wearing out and being succeeded become two things training can tell apart | T1 for any length of step once W has a one-way part |
| **FB4's portrait** | Yes for the rests: e = 0 still gives c = softmax(Wc), "what she could hold alone" | conditions that hand over can stand beside a portrait | stability with a one-way part is not proved. During an endless succession the portrait absorbs its average |
| **FB5's pair gains** | Yes, and better (above) | the opposition cancels exactly; W may be free | the energy for one very long step, unless influences are mutual |
| **FB6's memory** | Partly. The change is now simply (1 − e^{−ρ})(clr m − clr c) | log-proportions become natural | much of result C, see below |

**FB6's loss, by hand.** In FB1's movement one step's push shifts log c by (1 − e^{−ρ})Bξ, whatever she holds. Firmness shows only in how fast she returns. Where influence supports what is held, that rate a lies between 0 and ρ. Deeply held, c hardly changes, so a ≈ ρ, and FB6's own formula gives the weight (1 − e^{−ρT})/(1 + ρτ). Near a pass it gives ρT. For a given moment the ratio is therefore bounded, where FB6 had none. Only a real crossing still stands out.

## 5. Ideas for round FC

**For six designers**
1. **The join of §4.** How far does a place move under opposition before it is gone, now with two people?
2. **Needs with an object, on FB1's movement.** FB2 again. Can a lack be a change in W's mutual part alone, so that Principle 6 enters without a new equation? It should avoid FA6's three hidden rules.
3. **A record that can be turned back.** FB3 with a learned target. When does what two people do renew a condition rather than use it up?
4. **One law of lasting change.** FB4's portrait, FB5's gains and FB6's memory are all sums of products, written slowly and still while apart. Are they one matrix with one learned weight for which moments count?
5. **Openness as a condition.** Influence that depends on what a person holds. What remains of the law in §4?
6. **How the same condition looks in different people.** Can FB4's portrait scale the look of a condition without breaking result B?

**For two designers and one critic**
1. Ideas 1 and 2 together: the join with a need, in at most seven assignments.
2. Idea 4: one law of lasting change, asking which of the three uses survive in it.

The critic should ask of every shared matrix: *could any pair show otherwise, or has it been settled for all pairs at once?*

**Switches these ideas touch, undecided:** `own.time` (all designs), and `mourn.drains` (two rows, where his can be refilled from hers).

## 6. Read and not read

**Read in full:** the common instructions, brief.md, problem-core-operation.md, the FB brief, Report 152, all five designs, FA5, FA2 and CCFA3's critique. **In part:** research/seamless-interaction.md, only the lines on sessions, order, partners and counts. **Not read:** FA1, FA3, FA4 and FA6 except through CCFA3; the critiques of CCFA1 and CCFA2; constraints.md; every cited paper; the other FB critics' files. No web search was made.

**Not rechecked:** FB1's ring results and its passage times; FB5's §4.3, part (i), and its box argument; FB4's remark on the order of two writes; FB3's oscillation condition. Novelty and whether training would arrive are left to CCFB1 and CCFB2.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
