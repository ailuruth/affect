# FB3: until its course has run

Designer FB3, round FB, 2026-12-22. Builds on FA5 (a condition held by strength, under an energy) and FA1 (what is under way, and what moves it on). Design only.

**The idea.** A held condition carries its own slow trace, a record of how much of it has been spent. The trace tilts the condition's energy and leaves the fast step alone. So at every step the condition defends itself exactly as in FA5. It ends only when the trace has tilted it past the fold of its own well. The trace runs on a **course clock** whose speed is read afresh at each moment from what is happening and what is held. The clock can be exactly zero, so time alone, what the two do, or nothing at all can carry a course forward, and training decides which. A stay is then a fixed amount of course time and not of wall time. That is the exact sense of "until its course has run".

## 1. The operation

$$
\textbf{(1) attraction}\qquad m_t=B\,\xi_t+G^{\top}G\,(c_{t-1}-\tfrac15)-\Psi\,(f_{t-1}-\tfrac15),\qquad K_t[i,j]=k_{ij}(\xi_t)\,e^{\frac12(m_i-m_j)}
$$

$$
\textbf{(2) step}\qquad c_t=\Big(I+\Delta t_t\big(\operatorname{diag}(\mathbf 1^{\top}K_t)-K_t\big)\Big)^{-1}c_{t-1},\qquad f_t=f_{t-1}+\big(1-e^{-\Delta t_t\, r_t}\big)\odot\big(c_t-f_{t-1}\big),\qquad r_t=\big[\,U\chi(\xi^{\circ}_t,\xi^{\bullet}_t,\omega_t,c_{t-1},f_{t-1})\,\big]_+
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(h),\sigma^{2\,r}_t(h)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,c_t;\ \xi_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(h)\Big)
$$

**Honest count:** three equations and six assignments: m and K; c, f and r; the read. χ is a small learned feature map, used by name like an MLP. Against FA5 this adds one term to line (1) and two assignments to line (2), and removes FA5's speed band and random push (section 3).

**In words.**
- **Attraction.** As in FA5, the state c is eight pools of five quantities. Each pool sums to one. Each quantity is drawn towards what both people just did (B) and towards what is already held (the Gram matrix GᵀG). The new part is a pull −Ψ(f − 1/5) from the trace f.
- **Step.** Content converts between neighbours towards the attractive quantities, with FA5's implicit step. Then the trace f moves towards what is now held, quantity by quantity, at the course speed r.
- **Course speed.** r is read from the moment (both people's summaries ξ and the mark ω), from what is held (c) and from the trace itself (f). The rectifier makes r exactly zero over a whole region, and that region can be learned.
- **Read.** FA5's read, from c alone. The trace is not read directly. It shows only through what it does to c.

ω is one of three marks: *seen*, *there but unseen* (a hidden stretch) or *absent*. κ gives the read the same mark and the time since the last observation.

## 2. What is learned

- **State.** c: 8 × 5 positive numbers, each pool summing to one (32 free numbers). f: 40 numbers. Each is a running convex mixture of past values of its own c_i, so it lies in [0, 1]. Pools 0–3 are hers and 4–7 are her running model of him, as in FA5.
- **Inputs.** ξ°, ξ•: 32 numbers each, a learned causal summary of that person's last 0.8 s, exactly 0 for someone who is not there. ω: the three-way mark. Δt: elapsed time.
- **Parameters.**
  - B (40 × 64, no constant), G (16 × 40, zero mean inside each pool) and the speed network k (to 32 symmetric positive speeds) are FA5's.
  - Ψ: 40 × 40, any sign, the effect of a quantity's trace on attraction. The diagonal says whether being held for long weakens a quantity or deepens it. The off-diagonal entries say which quantity a spent one leans towards.
  - χ: a one-layer map from 64 + 3 + 80 numbers to about 32 features, with one constant feature.
  - U: 40 × 32, any sign, so that each quantity has its own rule for what moves its course on.
  - The read is FA5's.
- **Per person (Principle 3).** The blocks of Ψ inside her rows and inside his rows are one shared block, and so are the rows of U, with ξ° and ξ• swapped. She runs his courses by the law she runs her own. The cross blocks of Ψ, from her trace to his row and from his trace to hers, are two separate free matrices. Influence between them through spent conditions need not be equal. That is the one place where this design lets reciprocity be learned rather than imposed. The fast part, G, stays symmetric, as in FA5.
- **Output.** Mean and variance of both people's features at horizon h, or of their half-minute summaries (section 4).

## 3. What the form guarantees, by hand

**T1. Defence is exact at every step.** Hold f fixed at f_{t−1}. Then −Ψ(f − 1/5) is a constant tilt, just like the input Bξ, and the energy

  F_f(c) = Σ c log c − (Bξ − Ψ(f − 1/5))·c − ½|G(c − 1/5)|²

is FA5's with a different constant input. FA5's R2 goes through word for word: the step is a Markov step towards softmax(m), KL to its rest contracts, and the Gram term has the right sign. So F_f(c_t) ≤ F_f(c_{t−1}) for every Δt. ∎ The trace moves only *after* the step, so the one-way influence never enters the fast step. This is the difference from the join that all three FA critics proposed. There the antisymmetric part sits inside m and does work against the energy at every step, so the guarantee is lost wherever it acts. Here the guarantee is lost only as fast as f moves, and f moves only at speed r.

**T2. Exact waiting.** Suppose that for the whole sublevel component S of F_f that holds c when nobody is there, r = 0 (that is, Uχ(0, 0, absent, c, f) ≤ 0 for all c in S). Then f_t = f_{t−1} exactly, since 1 − e⁰ = 0. F_f is the same function at every step, and by FA5's R3 c stays in S for an absence of any length, however it is cut. By induction on steps, ∎. The same holds for any stretch of time, with someone there or not, on which r = 0 over the well: the condition neither fades nor runs out. Unlike FA1, there is no slowest rate that finishes everything within 41 days. Zero is inside the form, on a set of positive measure in the parameters, and training can reach it.

**T3. A course ends, and its stay is bounded in course time.** Take one pool with two quantities (the five-quantity case reduces to FA5's x = M(x) and has a fold by the same argument, but no closed form). Write c = ((1 + y)/2, (1 − y)/2), one pattern G = (γ, −γ), J = γ², Ψ = ψI on this pool, d = f₁ − f₂ and θ = ψd/2. With nobody there, the rest of the chain is y = tanh(Jy − θ). This is the mean-field equation of a two-state magnet in a field. For J > 1 an upper branch, "quantity 1 held", exists exactly while θ < θ_c, where

  y_c = √(1 − 1/J),  θ_c = J y_c − artanh(y_c),

which follows from setting the slope J(1 − y²) of the right side to 1. At J = 2: y_c = 0.707, artanh(0.707) = 0.881 and θ_c = 0.533. Near J = 1 + ε, θ_c ≈ (2/3)ε^{3/2}, so a shallow well needs little to run out. With equal speeds in the pool, the trace obeys ḋ = r(y − d). Define **course time** τ = ∫ r dt. Assume conversion is fast against the course, so that c follows its branch. Then:

- **Ending or enduring.** The course runs out if and only if d* = 2θ_c/ψ < y_c, that is ψ > 2θ_c/y_c (1.51 at J = 2). *Proof.* On the branch, y decreases from Y(0) to y_c as θ goes from 0 to θ_c. The slow rest d = Y(ψd/2) exists below d* exactly when d* − y_c ≥ 0, because d − Y(ψd/2) increases in d and is negative at d = 0. ∎ So one inequality read from trained weights says whether a condition tires and ends, or tires to a lasting level ("held, but worn"). With ψ < 0 it deepens the longer it is held. All three are learnable.
- **The stay.** While held, y_c ≤ y ≤ 1, so r(y_c − d) ≤ ḋ ≤ r(1 − d). Integrating from entry at d₀ < d* to d*:

  ln[(1 − d₀)/(1 − d*)] ≤ τ_stay ≤ ln[(y_c − d₀)/(y_c − d*)].

  The stay is a bounded amount of course time, whatever r(t) does. Moments with r = 0 do not count. With r from time alone, it is a bounded wall time. With r from what the two do, it is a bounded *amount of that activity*. ∎
- **Refractoriness comes free.** d₀ is what the trace held on entry. If quantity 2 had just been held, d₀ < 0 and the next stay of quantity 1 is longer. If quantity 1 was left only recently, d₀ is near d*, and the stay is short or never happens. No recovery rule is added, because the trace simply follows what is held.

**T4. The first thing it can learn is plain adaptation.** Below the hold threshold, near the even split, linearise one direction: ẋ = −ax − bf + u, ḟ = r(x − f), with a > 0 and b the effective Ψ. Under a sustained push u, x first goes to about u/a and then settles at u/(a + b). So responses that fade, or build, under sustained input pay at first order from birth, through the same Ψ and r that later end conditions. The step from adaptation to a course that runs out is continuous in the weights. In the same linearisation, with a < 0 (holding), the Jacobian [[−a, −b], [r, −r]] has determinant r(a + b) and trace −(a + r). If b > −a and r < −a, the rest is unstable at positive determinant, and the pair oscillates. *Conditions then alternate by themselves.* Section 5 says where this matters.

**Cutting time when r > 0.** T2 is exact for any cut. With r > 0, a single long step holds c (T1) and moves f towards the held c, so a release falls due at the next step rather than inside the gap. Many short steps release inside the gap and may go on alternating. So when courses run, the result depends on the cut. The form's answer is a rule on the step: no step longer than a fixed fraction of 1/max r, which the state itself supplies. I claim cut-independence only for T2.

## 4. Training data and objective

**Data.** The Seamless Interaction train split: both people's 65 features and validity marks per 100 ms. Three kinds of stretch:
- **Seen** (ω = seen).
- **Hidden stretches** inside one recording, from a second to a few minutes, with the clock running and ω = *there but unseen*.
- **Joins between recordings of one session**, in unknown order, with no time step (Δt = 0): the state passes as it stands.

The mark *absent* never occurs in training, and nothing here invents an absence length.

**Objective.** CCFA2's window objective beside the ordinary 2–30 s forecast: the log-likelihood of both people's half-minute summaries starting h after the state, given the state propagated through h by the operation itself and η, a learned summary of who the two people are from another session where one exists. No term reads c, f or r. None rewards any expression of his. The likelihood never trains her own acts through his response.

**What it pays for that a portrait does not.** A portrait η is constant over a recording, so it cannot say how what follows depends on *how long, or how much, has passed since something took hold*. A leaky trace can, but its endings are memoryless: it forgets at a constant hazard. T3 gives a rising hazard. A condition lasts a fairly fixed amount of course time and then ends, and the amount is counted in whatever r reads. The objective pays for this wherever windows after a hidden stretch or a pause differ in a step-like way between short and long gaps (time-run courses), or between gaps with and without some activity just before (activity-run courses). Pauses inside seen stretches do the second job. In a pause ξ is near zero, so r learns whether stillness stops a course (FA1's argument, now with an exact zero).

**Why training would reach it, and where it would not.**
- *From birth.* Start Ψ at zero and U at order one, so that r is positive with speeds spread from about a second to a few minutes. Then ∂m/∂Ψ = −(f − 1/5) is nonzero wherever c has moved, and Ψ gets a first-order gradient. U gets its gradient once Ψ ≠ 0. This avoids the second-order saddle CCFA2 found in FA6, where both parts had to move together. Adaptation (T4) pays first. Ending a held condition pays once G crosses its threshold.
- *The rectifier.* Where r = 0, nothing flows back to U. Training needs a smooth stand-in for its slope. This belongs to training, not to the operation, and it is what lets a waiting course be learned *out* of waiting again.
- *Near the fold* c relaxes slowly (critical slowing down, about (θ_c − θ)^{−1/2}), so gradients about release times are large and noisy there. This is a known cost of learning folds. I have no bound.
- *Long courses are never seen to end.* A recording lasts about four minutes. A course longer than that is cut off unfinished, so training learns only "not yet over". Courses of seconds to a minute or two are teachable. Longer ones are extrapolated by the form.
- *Simpler solutions training may prefer.* (a) Ψ ≈ 0: nothing runs out, and the design is FA5. (b) r constant: ordinary adaptation with a fixed clock, a rivalry model. (c) G below threshold: f is only a slow filter on a graded state. Each has a plain sign in the trained weights (Ψ, the spread of Uχ, λ), and each would withdraw the matching claim. Section 3 of FA5 noted that a frozen pool is the cheap way to keep the past. I do not close it with a speed floor or a random push. A frozen pool ignores m entirely, so its trace can never end it. Where the data reward ending at a learned time, freezing loses. Whether that pressure is enough is open, and CCFA3's objection that a floor chooses the answer no longer applies.

**What is left to the form for a real absence, in one sentence.** Because the mark *absent* is never trained, the course speeds in an absence (Uχ with ω = absent) are not learned. They are the configuration the operator's `own.time` sets: either exactly zero, when every course waits and every held condition stands (T2), or equal to the hidden-stretch speeds, when courses run as if company continued unseen, at the risk of T4's alternation while nobody is there. I decide neither.

## 5. Can a course be finished by something that did not exist when it began?

**Yes, in two senses, by form.**
1. *A kind of moment never met during the course.* r reads the present through χ. The finisher is a direction in feature space, not a stored event. Any later moment with a positive projection moves the course on, even one unlike anything seen while the course ran. FA1 wrote its speeds at onset. Here what moves a condition on belongs to the condition and its context, read anew at each step.
2. *A condition that arose later.* χ reads c and f, so a course in one pool can be moved on, stopped or started by a quantity in another pool that took hold mid-course. That includes her model of him: her condition can run on his. Because χ also reads f, a course can have stages, so that what moved it early is not what moves it late.

**No, in one sense.** A finisher outside the span of χ, a kind of moment the trained features do not separate, cannot finish anything. New kinds of finisher come only from changing U and χ, which is learning, not the operation.

**A finisher need not resemble what it finishes.** U is free of G and B. This removes, here, the hidden rule CCFA3 found in FA6, that what meets a need must resemble it.

**A course need not end where it started.** Through the off-diagonal entries of Ψ, a spent quantity leans towards particular successors. Ordered sequences then follow from one matrix, each step held and defended until its own course has run. This is FA2's succession, routed through the slow trace so that T1 survives.

## 6. Answers to the FA critiques it inherits

- **FA1's 41 days (CCFA1, CCFA2, CCFA3).** Gone. The rectified speed reaches exactly zero (T2). One speed with any learned dependence replaces FA1's two hand-divided speeds (CCFA3 repair 2).
- **FA1 "keeps but does not defend".** Defence is FA5's, exact at every step (T1).
- **FA1's absence result assumed she was absent too (CCFA3).** Here the mark is the moment's, and T2 is stated for "r = 0 over the well", whoever is there.
- **FA5's equal influence (CCFA3).** The fast part stays symmetric. The influence between rows through spent conditions is free in both directions (the cross blocks of Ψ).
- **FA5's speed floor and random push (CCFA2, CCFA3).** Removed (section 4).
- **FA5's "softmax that takes time" called attention (CCFA1).** Not repeated. At an infinitely long step, c becomes a mean-field Potts update, not attention.
- **Hidden is not absent (Report 152).** It is the three-way mark.

**What the form forbids (CCFA3's question).**
- *The trace follows what is held.* No training result can show a slow trace of something else, such as of the input, acting on attraction. That is the design's central choice, not neutral.
- *The read does not see f.* No result can show how far a course has run affecting her outward behaviour except by changing what she holds. I chose this so that f cannot become a free second memory and a trained Ψ ≈ 0 is a clean finding. Reading f as well is the alternative, and its cost is that answer (a) above becomes cheaper.
- *The fast part is a Gram matrix.* As in FA5, this is a law of mutual support inside the fast step. It is relieved only through Ψ.
- *Within-row ties.* These are Principle 3, not a choice of mine.
- *Pool sizes, and the 1/5 centring.* Capacity and a gauge, with no content.

## 7. How it differs

- **Attention** recalls stored moments by content. This stores none. It keeps a condition and how much of it is spent.
- **State-space models.** The f-line taken alone *is* a selective diagonal SSM: f ← e^{−Δt r}f + (1 − e^{−Δt r})c is Mamba's zero-order-hold step with an input-chosen Δ. I say so plainly. There are two differences. Its speed can be exactly zero, where Mamba's softplus step cannot. And its output feeds back into a multistable state that descends an energy. A linear SSM has one rest for a fixed input, so it cannot hold a condition across empty time except by being slow, and it cannot end a held condition after a stored amount of its own clock. Stacks with nonlinear layers can approximate both over bounded lengths. What they lack is the guarantee: exact waiting for any length and any cut (T2), and a stay bounded in course time (T3).
- **Memory networks** (NTM, DNC) address slots. Nothing is addressed here.
- **Close relatives in the literature, which I found only now.**
  - *Hopfield networks with dynamical thresholds* (Horn and Usher 1989), where a threshold grows with accumulated activity so that attractors become transient.
  - *Latching in adaptive Potts networks* (Treves 2005; Russo, Namboodiri, Treves and Kropff 2008; Kang, Naim, Boboeva and Treves 2017), where adaptation makes a Potts network hop from attractor to attractor, and where the strength of local attractors and the speed of adaptation decide whether hopping occurs. **Line (2) with constant r is close to an adaptive Potts unit, and T3's dichotomy is the two-state version of their latching/no-latching boundary.**
  - From memory and not checked: adaptation-driven switching in binocular rivalry (Laing and Chow 2002), heteroclinic sequences (Rabinovich and colleagues), and sequence recall by delayed synapses (Sompolinsky and Kanter 1986).

  **What I believe is new against these:** the adaptation speed is selected by content and can be exactly zero, so a course waits for its own finisher; the fast step lowers an energy at any step length with the trace frozen (T1); and the whole is trained end to end on a forecast. I did not search further than abstracts.
- **Nearest earlier designs.**
  - FA5 holds but never ends.
  - FA1 ends but never defends, and cannot wait exactly.
  - The FA critics' join (FA5 with an antisymmetric part in m) ends conditions by spending the energy guarantee at every step. Here it is spent only at the rate of the course.
  - FB1, as briefed, asks the same question by the other route.

**Representational limit, plainly.** 72 numbers: a few held conditions and how much of each is spent. One trace per quantity, so a condition re-entered mid-course resumes its old spending rather than starting a new course. No order of events beyond what Ψ's successors encode. No single remembered event.

## 8. Open

1. Do the recordings contain conditions that end after a fairly fixed amount of something, with a rising hazard, within a few minutes? If not, Ψ stays near zero, and that is the answer.
2. T3 is for two quantities and equal speeds in a pool. With five quantities, overlapping patterns and unequal speeds, the stay bound has no closed form.
3. Can the step rule (no step longer than a fraction of 1/max r) be dropped by an exact joint step for c and f? I did not find one.
4. When conditions alternate by themselves (T4) and `own.time` lets courses run in an absence, is that a defect or a mind wandering? The form allows it, and the data cannot say.

---

**Read for this file:** in full, the round FB common instructions and brief, problem-core-operation.md (all decisions), FA1, FA5, the three FA critiques, and Report 152. brief.md: Goal and Principles in full. **Not read:** the other FA designs (FA2, FA3, FA4, FA6) beyond the critics' accounts; EZ2 and EZ3; research/seamless-interaction.md (I relied on the FB brief and CCFA2 for what the recordings are); any paper in full. Horn and Usher 1989 and the Potts latching papers were read only as abstracts and search summaries. Laing and Chow, Rabinovich, and Sompolinsky and Kanter are from memory. The mean-field fold of T3 is standard and was redone by hand. I did not check whether earlier designs in this repository already used content-gated adaptation.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
