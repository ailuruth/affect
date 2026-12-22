# FB5: two people, one law

Designer FB5, round FB, 2026-12-22. Builds on FA5 (reaction network with an energy) and FA2 (influence that need not be equal).

**The idea.** She keeps two rows: her own state, and her running model of his. Both move by the same learned law. Each row is pushed only by its own person, and the rows move each other. How strongly each is moved by the other is a second, slow thing, learned from their time together.

**The main result.** "Unequal" means two different things.
- **Unequal in size:** he moves her five times as much as she moves him. This changes nothing about holding. An energy still exists, and what is held stays held (§4.1).
- **Opposed in direction:** what draws her towards him pushes him away from her. This alone can keep the pair from ever settling (§4.3).

So the join proposed in round FA (hold by the equal part, end by the unequal part) needs a correction between two people: inequality of size holds, and only disagreement of direction ends.

## 1. The operation

r is a row (∘ hers, • his) and r̄ is the other one.

$$
\textbf{(1) rates}\qquad K^r_t[i,j]=k_{ij}(\xi^r_t)\,e^{\frac12(m^r_i-m^r_j)},\qquad m^r=B\xi^r_t+G^{\top}\big(u^r+P\,(a^r_{t-1}\odot Q^{\top}u^{\bar r})\big),\quad u^r=G\,(c^r_{t-1}-\tfrac15)
$$

$$
\textbf{(2) conversion, and influence}\qquad c^r_t=\Big(I+\Delta t_t\big(\operatorname{diag}(\mathbf 1^{\top}K^r_t)-K^r_t\big)\Big)^{-1}c^r_{t-1},\qquad a^r_t=a^r_{t-1}+\frac{\delta_t}{n_t}\Big(\psi\big(\xi^r_t,c^r_{t-1},c^{\bar r}_{t-1}\big)-a^r_{t-1}\Big)
$$

$$
\textbf{(3) read}\qquad p\big(Y^r_{t,h}\big)=D\big(c^r_t,\ \xi^r_t,\ \eta^r,\ h\big)
$$

**Honest count: six assignments** (K, m, u, c, a, the read), each used for both rows. FA5 has four. The new parts are the term with P, a, Q in line (1) and the slow average a in line (2).

**In words.** A row is a few pools, and in each a fixed total is divided among five unnamed quantities. Content moves towards what is attractive now (m). That depends on what this person just did (Bξ), on what this row already holds (u), and on what the other row holds, let in through a. Then a is a running average of how each has so far been moved by the other.

**The read is per person.** The forecast of her sees her row and never his features or his row, and the same for him. Whatever he does to her must therefore pass through the influence between the rows, and nowhere else. Otherwise the decoder would learn "he smiles, so she smiles" and the influence would stay empty.

## 2. What is learned

- **State.** c: two rows of 4 pools of 5 shares (32 free numbers in all). a: two vectors of 8, one per direction, with either sign.
- **Input.** ξ^r, 32 numbers from the last 0.8 s of that person, with a mark for *seen, hidden, or not there*. When a person is not seen, ξ^r is zero and only the mark reaches the speeds k.
- **Output.** How each person will be over a later window (§3).
- **The law, one for everyone:**
  - B, 20 × 32, the push.
  - G, 16 × 20, patterns with mean zero inside each pool.
  - k, a small network giving symmetric speeds, which may be zero.
  - P and Q, 16 × 8, eight channels: "what is held along q in one moves the other along p".
  - ψ, a small network that reads how a person is being moved.
  - D, the read.
- **The pair:** only the 16 numbers a. Everything else was learned from all pairs. So little is left to learn from one man's few hours.
- δ_t counts only time in which both are seen. n_t is that time summed, plus a learned amount n₀ that says how much evidence it takes to leave the average pair (a = 0).
- η^r says who this person is. It enters the read only (§3).

**At birth** a = 0 and the rows do not touch. P and Q start at order one, so ψ has a first-order gradient. No direction, sign or equality is preferred.

Nothing names a condition, a role, or who follows whom.

## 3. Training data and objective

**Data.** The Seamless Interaction train split, both people every 100 ms, single recordings uncut. Each person in turn takes her place.

**Where a comes from in training.** From the *other* recordings of the same pair, with the scored one left out (a session has a median of nine). Their order was not released. An average does not need it: a is what is the same across them. This is the one thing that joining recordings can teach honestly.

**Objective: hide one person, not both.**

$$
\mathcal L=\mathbb E_{t,h,r}\big[-\log p\big(Y^{r}_{t,h}\,\big|\,x^{r}_{\le t},\ x^{\bar r}_{\le t+h},\ \eta^r\big)\big]
$$

From time t the features of person r are hidden and marked "there but unseen", while the other stays visible up to t + h. Y^r is how r is over the half-minute that follows (means and spreads, CCFA2). η^r is a summary of r from another session, left out where there is none. The ordinary 2–30 s forecast stands beside it, and the ratio is a setting.

**What it pays for.** With r hidden, r's row can change only by itself or through the influence. So the influence is paid for exactly the information

> I( his visible course ; how she is later | her own past, who she is ).

A portrait of her gets nothing for this, because it is already given, and a portrait does not move with what he does meanwhile. If the people do not move each other, a earns nothing, and that is the true answer.

**Why training would reach it.**
- **The two directions have separate lessons.** Hiding her gives a first-order gradient on what moves her. What moves him enters there only in second order, through his row. Hiding him does the reverse. So inequality is learned as two facts, not guessed as a difference.
- **Freezing does not pay.** CCFA3 rightly objected to FA5's speed floor, and I drop it. Here the pressure comes from the question itself: a frozen row cannot be moved by the other, so it misses exactly what is asked.
- **Every recording gives two examples of one law,** one per person.

**What training would prefer, and what could go wrong**
- **Turn-taking first.** One speaks, the other is quiet. This is mutual hindrance in the seconds. The half-minute window averages most of it out. The ordinary forecast does not, so some channels will be about speech.
- **A shared cause looks like influence.** Both people answer the same prompt or acted scene. If one simply reacts more slowly, he will look led by the other. *a is therefore predictive influence, not proven cause.* These recordings cannot settle this.
- **A smuggled portrait.** a^∘ times a steady condition of his is a steady push on her. Giving η reduces this; it does not exclude it.
- **Is it the pair, or the person?** Many participants met several partners. If a taken from the same person with someone else forecasts as well, it describes people and not pairs, and the word "relationship" should be withdrawn.
- **Holding itself may not be learned.** Without floor and random push, strength may stay below the threshold of §4.2. Every statement there is then about what it could do.

**Her own acts.** The forecast includes how he is moved by her. That knowledge must never train or choose her acts through his response; it is only a reading of him.

## 4. What it can hold, by hand

Write A^r = P diag(a^r) Qᵀ, so m^r = Bξ^r + Gᵀ(u^r + A^r u^{r̄}). Inputs are steady, a is fixed during a stay, and G^⊤G is each row's influence on itself.

### 4.1 Unequal size costs nothing

**Claim.** Suppose A^∘ = α_∘S and A^• = α_•Sᵀ, with any two positive numbers α. Then the pair has an energy

> F = Σ_r (1/α_r) [ Σ c^r log c^r − (Bξ^r)·c^r − ½|u^r|² ] − u^∘·S u^•,

and every step lowers it, of whatever length and at whatever speeds, if √(α_∘α_•)‖S‖ ≤ 1.

*Proof.* Let Δ^r be the change of row r and v^r = GΔ^r. The part of F that is linear and quadratic in c changes by −Σ(1/α_r) m^r·Δ^r − E, where E = ½|v^∘|²/α_∘ + ½|v^•|²/α_• + v^∘·S v^•. Here α_∘GᵀS u^• is his part of m^∘, and α_•GᵀSᵀu^∘ is her part of m^•. The entropy change minus m^r·Δ^r is the change in divergence from softmax(m^r), which a Markov step with that rest never raises (FA5, R2). So ΔF ≤ −E. Since |v^∘·Sv^•| ≤ ‖S‖√(α_∘α_•)·½(|v^∘|²/α_∘ + |v^•|²/α_•), E is not negative. ∎

**What follows**
- FA5's result on absence carries over. If the pair is below every pass out of a condition, it is still there after any length, however cut. (Shorten both rows' steps together: the path back never rises above the start.)
- Without the size limit, time in short steps still lowers F. A single very long step is then not covered.
- **A tie wholly one way** (α_• = 0) has no such energy, but it does not need one. He settles by his own energy, and she then settles as FA5 does under a push that has stopped changing (if the resting states are isolated points).

FA5 made influence equal both ways and called that the price of an energy. **The price was not necessary.**

### 4.2 What two can hold that neither can alone

Take one pattern g with strength λ = |g|². Its shape is cos 18°, cos 54°, 0, −cos 54°, −cos 18° in every pool it uses, up to a common scale. This is a natural mode of conversion between neighbours with equal speeds; let κ be its rate. Put σ = λ/5, and let a_∘ and a_• be the two influences along it. Near the even split, with x hers and y his,

> ẋ = κ[(σ − 1)x + σa_∘ y],  ẏ = κ[(σ − 1)y + σa_• x],  growth rates κ(σ − 1 ± σ√(a_∘a_•)).

- **Alone** (either influence zero) a row leaves the even split only when σ > 1.
- **Together,** with a_∘ and a_• of the same sign, the pair leaves it when σ(1 + √(a_∘a_•)) > 1. For σ < 1 this is a condition that exists between them and in neither.
- **Only the product counts.** However strongly she is moved by him, if he is not moved by her, the tie lowers no threshold. It then only carries his condition into her.
- **Four arrangements.** When σ is large against the influences, resting states exist with each row on either side: both one way, both the other, or she on one side and he on the other, and the reverse. *Proof.* Rest means x = M(x + a_∘y), y = M(y + a_•x), with M increasing, odd and bounded by M̄. If x₀ ≤ M(x₀ − |a_∘|M̄), and likewise for y₀, these equations map the box x₀ ≤ x ≤ M̄, y₀ ≤ y ≤ M̄ into itself, so it contains a rest. Mirror images give the other three. ∎ (This shows that the rests exist, not that each is stable.)
- **Roles without roles in the law.** For two people who are alike and draw apart (a_∘ = a_• = −b, 0 < b < 1), the *difference* of the rows grows when σ(1 + b) > 1, and the *sum* only when σ(1 − b) > 1. Between these marks, only an unequal arrangement can form. Which of the two takes which side is their history.

### 4.3 Opposed direction: neither can stay

**Claim.** Let a_∘a_• < 0, no input, and σ just above 1. Alone, each row holds a condition for ever. Together the only resting state is the even split, and it repels. So almost no history ever comes to rest.

*Proof.* **(i) M(z) < σz for z > 0.** Take the pattern at unit scale, with p = cos 18° and q = cos 54°, so that p² + q² = 5/4. In M(z) = 2(p sinh pz + q sinh qz)/(1 + 2cosh pz + 2cosh qz), compare 2(p sinh pz + q sinh qz) with (z/2)(1 + 2cosh pz + 2cosh qz) power by power. At z¹ both are 5/2. At z^{2n+1} they are 2(p^{2n+2} + q^{2n+2})/(2n+1)! and (p^{2n} + q^{2n})/(2n)!. The first is smaller, since p, q < 1 and 2/(2n+1) < 1. Scale and number of pools only rescale z and M.
**(ii) No rest at σ = 1.** Say a_∘ > 0 > a_•. If x, y > 0, then y = M(y − |a_•|x) < y, a contradiction. If x > 0 > y, then x = M(x − a_∘|y|) < x, a contradiction. Mirror images cover the other two quadrants. On an axis, one coordinate at zero forces the other to zero.
**(iii) Just above 1.** By continuity new rests could only appear near the even split. There the linear part has determinant κ²[(σ − 1)² + σ²|a_∘a_•|] > 0, so none do. Its growth rates κ(σ − 1 ± iσ√|a_∘a_•|) have positive real part. Only a set of zero volume can approach it. ∎

**What sets the pace.** Near this threshold one round takes about 2π/(κ√|a_∘a_•|). The *product* sets it, not the difference. Example: κ = 0.4 per second and a product of 0.25 give about half a minute; κ ten times smaller gives five minutes, longer than most recordings.

**What a condition can bear.** Every well-formed resting state of 4.1 survives a small opposition, because a non-degenerate rest moves only a little. At large σ, §4.2 shows that rests remain whatever the signs. So strong conditions bear opposition and those near the threshold do not. The exact boundary with many patterns is open. When opposition wins and nobody is there, the phase after a long absence depends on how time is cut (CCFA3's objection to FA2 applies here too).

**One more fact.** Two people who are moved in exactly the same way (a_∘ = a_•) cannot do this along a single pattern, since the product is then a square. It takes two unlike people, or two patterns. With two patterns or more, even two identical people under one law can unsettle each other: the lean is then 1, but the angle need not be 0.

### 4.4 What the unequal part says about a pair

Take the two influences A^∘ and (A^•)ᵀ and compare them as arrows. Three numbers describe the pair, whatever rotation of the patterns training happened to choose:

| | Definition | What it says |
|---|---|---|
| **Tie** | √(‖A^∘‖‖A^•‖) | how much is held *between* them; zero if it goes one way only |
| **Lean** | ‖A^∘‖ / ‖A^•‖ | who is moved more. **It says nothing about whether anything lasts** |
| **Angle θ** | between A^∘ and (A^•)ᵀ | 0: each answers in kind. 180°: what draws one pushes the other. **Only this can unsettle** |

*Proof that the lean drops out.* Let ℓ be the lean, S = ½(A^∘/√ℓ + √ℓ(A^•)ᵀ) and N = ½(A^∘/√ℓ − √ℓ(A^•)ᵀ). Then ‖N‖ = tie · sin(θ/2). Repeating 4.1 with α_∘ = √ℓ and α_• = 1/√ℓ gives

> ΔF ≤ −E + ( v^∘·N u^• − u^∘·N v^• ).

The only thing that can raise the energy is the work of N. ∎ The condition of 4.1 becomes tie ≤ 1, since ‖S‖ ≤ tie.

**A consequence that could prove the reading wrong.** If θ = 0, then at any stable rest, pushing him and watching her must match pushing her and watching him, quantity by quantity, up to the one factor ℓ. (The response is the inverse curvature of F, which is symmetric, times 1/α.) Any mismatch in a trained operation is opposition, not lean.

These numbers are read from the outside. They are not inputs, targets or feelings, and nothing in the operation uses them. They describe *her model of the pair*, not the pair itself.

## 5. What the form forbids

- **What he can feel but she could not.** One law means the two rows have the same possible conditions when left alone. That is Principle 3 taken at its word: she can only recognise in him what she could be in herself. People differ here only in how they are moved, how they start and what they do.
- **Being moved by something in him that leaves no trace in her model of him.** His features reach her only through his row. Principle 3 again.
- **A condition that ends by itself inside one person.** G^⊤G is mutual, so at a steady input only the other person can unsettle a row. This is form, and a strong statement about people. I keep it so that what happens *between* two people can be proved separately. FA2's one-way part could be added inside a row; the statements above would then need its work added.
- **Influence that depends on the moment.** a is the same on good and bad days. Letting a depend on what a row holds would let openness itself be a condition, but I found no energy for it with more than one pattern.
- **Recent time counting more than early time.** The plain average grows stiff over a life. A rate of forgetting cannot be learned from recordings without dates, so this is left to the form.

**For a real absence:** the average a stands still, and whether the two rows go on moving each other, and how fast, is given by the form and by the operator's `own.time`, not learned here. If they do, she goes on being moved by her picture of him. His row can be set back without touching hers, but her row can then refill it through the influence (EZ3 found the same).

## 6. How it differs

**Against one joint state, plainly.** A joint state with free influence contains this one as a special case. Two rows add **no** power to represent. They add three other things:
- What she has seen only in others is available to her own row, because the law is the same.
- "Between" and "within" are defined, so tie, lean and angle exist.
- The pair is 16 numbers instead of a whole matrix.

Against FA5's joint state, whose influence must be equal, there is real added power: lasting change under a steady input (4.3).

| Operation | Difference |
|---|---|
| **Attention** | Cross-attention between two streams is directed and unequal, but it is computed afresh from stored moments. It has no state in which a tie can be held, and no statement about when it holds |
| **State-space models** (S4, Mamba) | Two coupled linear rows can oscillate, but at a steady decaying input they have one rest. They cannot have four arrangements, or a condition only the pair can hold |
| **Memory networks, fast weights** | a is a very small fast weight, written slowly and only as gains on fixed channels. No event can be recalled |
| **Coupled recurrent networks** (two LSTM or GRU streams feeding each other, studied for two people) | The nearest trained relatives. They can represent all of this. They give no energy, no separation of size from direction, and nothing exact for uneven time |
| **The influence model** (Asavathiratham; Basu, Pentland and others; Pan and others) | The nearest idea: Markov chains whose next step is influenced by the others, with learned unequal strengths, applied to conversation. As described there, influence *mixes* transition probabilities, which cannot push away. Here it is signed and competes with what each row holds, so there can be several conditions |
| **Models of couples** (Strogatz; Rinaldi; Gottman and Murray) | The same picture of two coupled people, in one or two named variables, fitted by hand. Strogatz's Romeo and Juliet already cycles by opposed signs |
| **EZ3, FA5, FA2** | EZ3 had one sign and equal strength. FA5 per person had equal strength. FA2 had one joint state in which no part was hers |

**What is known already.** That influence equal up to a rescaling still allows an energy is known for neural networks (Fiedler and Gedeon, extending Cohen and Grossberg). That coupling which is not mutual gives states that never rest is known in physics (Fruchart and others). **What I believe is new:** the energy result for this conversion step at any length; a lean and an angle that separate what is harmless from what unsettles; and hiding one person of two, so that each direction is taught by its own question.

## 7. Open

1. Is there, in half-minute windows, directed influence beyond who the people are and the scene they share? If not, a stays at zero and the design is two separate copies of FA5.
2. With many patterns at once, how much opposition can a condition bear before it gives way, and how long is a stay close to that limit?
3. Is the tie ever strong enough for a condition to exist only between two people, as 4.2 allows?
4. Is a the pair's, or each person's?

## Sources

Found by web search; read as abstracts, search extracts or secondary descriptions only, none in full.
- Fruchart, Hanai, Littlewood and Vitelli 2021, Nature 592 (arXiv 2003.13176).
- Basu, Choudhury, Clarkson and Pentland, MIT Media Lab TR 539; Pan, Dong, Cebrian, Kim, Fowler and Pentland, arXiv 1009.0240.
- Fiedler and Gedeon 1998, on Lyapunov functions beyond symmetric weights, as described in a later survey; Cohen and Grossberg 1983.
- Strogatz 1988, Mathematics Magazine; the Gottman and Murray line, through later papers (arXiv 2206.06468, 2406.07403).
- Sharma 2021, RIT thesis on coupled recurrent networks for two people; Sun and others, coupled recurrent network.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
