# FA2: competing populations, a state of exclusive conditions that may also give way by themselves

Designer FA2, round FA, 2026-12-22. New field: winnerless competition, heteroclinic dynamics, competition for shared resources. Three equations.

**The idea.** Her state is a few small populations. In each, nine unnamed kinds share a fixed total. A kind grows at the expense of the others when its *advantage* is above the average, and that advantage depends on what both people are doing and on which kinds are already large. Two abilities follow from this one rule:

1. **Any number of conditions that exclude one another.** Each of the N kinds in a population can hold the lead against all the others, with no condition above or below them. EZ2 cannot do this.
2. **Conditions that end by themselves.** A lead can carry the seed of its own successor: while kind i is large, kind j grows quietly, then takes over. How long the lead stands depends on the input and has a bound (§3.4).

Which conditions exist, whether they hold or give way, and to what, is all learned.

## 1. The operation

$$
\textbf{(1) advantage}\qquad z_t=h_t\odot\big(f_t-\langle p_{t-1},f_t\rangle-\epsilon\big),\quad f_t=g(\xi_t)+B\,p_{t-1},\quad h_t=\Delta t_t\,\rho(\xi_t)
$$

$$
\textbf{(2) shares}\qquad p_t\ \propto\ p_{t-1}\odot e^{z_t}+\tfrac{\epsilon}{N}\,h_t\odot\frac{e^{z_t}-1}{z_t}\qquad\text{(each population sums to 1)}
$$

$$
\textbf{(3) read}\qquad \big(\mu_t(\tau),\sigma^2_t(\tau)\big)=D\big(\Pi\,[\,\log(N p_t);\ \xi_t\,],\ \tau\big)
$$

Products and the quotient in (2) are entry by entry, with (eᶻ − 1)/z = 1 at z = 0. The bracket ⟨p, f⟩ is the average advantage within a population.

Three definitions sit inside line (1), so it holds more than EZ2's rate line. The count of equations is the same; the content is slightly longer.

**What line (2) is.** If the advantages stayed fixed during a step, the shares would follow

  ṗ = ρ [ p ⊙ (f − ⟨p, f⟩) + ε(1/N − p) ],

which is selection plus a small steady reseeding toward the even split. Line (2) is the exponential step for that flow. It takes any duration, a tenth of a second or a month, and shares always stay positive and sum to 1.

## 2. What is learned

- **State.** Four populations of nine shares: 36 numbers, 32 of them free. One joint state for the pair. The design works for any number of populations and kinds.
- **Input.** ξ_t is 64 numbers, 32 per person, from a small causal convolution over the last 0.8 s of that person's face, head and voice features and their validity. Its weights are shared by the two people and learned. It is zero for someone who is absent.
- **Output.** Mean and variance of both people's features at any horizon from 2 to 30 s.
- **Learned parameters.**
  - g, a small network from 64 inputs to 36 advantages.
  - B, a 36 × 36 matrix: how the presence of each kind helps or hinders every other, within and across populations. No sign, order or symmetry is imposed.
  - ρ, a small network giving each population a positive speed, chosen by the input and spread over scales from a second to a day.
  - ε, one small positive reseeding rate per population.
  - Π and D, the read; and the shares at the start of a life.
- **At the start of training B = 0.** The state then has one resting point at every input (§3.6). Every condition she can later hold is therefore found by training.
- The read sees the logarithm of the shares, so a rival that is still tiny but growing is visible before it takes over.

Nothing here names a kind, a condition, a situation or a feeling.

## 3. What it can represent, by hand

Take one population under a steady input. Only differences of advantages matter. Write δ for the smallest amount by which the leader's advantage exceeds any rival's.

### 3.1 The step adds no resting points of its own

**Claim.** For any step length, line (2) leaves p unchanged exactly when p is a rest of the flow.

*Proof.* Let s = εh/N and let X be the sum before normalising. A fixed point satisfies p_j(X − e^{z_j}) = s(e^{z_j} − 1)/z_j. The right side is positive, so X > e^{z_j}. From (1), Σ p_j z_j = −εh = −Σ s. Substituting p_j gives Σ s(e^{z_j} − 1)/(X − e^{z_j}) + Σ s = 0, that is Σ s(X − 1)/(X − e^{z_j}) = 0. Every denominator is positive, so X = 1. Then p_j z_j = −s for all j, which is the flow's rest condition. The converse is the same line read backwards. ∎

So what she can hold does not depend on how time is cut.

### 3.2 How many exclusive conditions can be held: all N

**Claim.** Fix θ between ½ and 1. Suppose that wherever kind i has at least the share θ, whatever the other populations do, it leads by at least δ. Then under the flow it never falls below θ if ε ≤ (1 − θ)δ. In line (2) it never falls below θ, for steps of any length, if

  ε ≤ δ · min( 1 − θ, (1 − θ)/(θ(N − 1)) ).

*Proof for the flow.* At p_i = θ, the share changes at least as fast as ρ[θ(1 − θ)δ − εθ], which is not negative.

*Proof for the step.* Put κ = f_i − ⟨p, f⟩ − ε, so z_i = κh, and E = e^{−δh}. A rival's advantage is at least δ lower. Let r = (1 − θ)/θ; we need the rivals' total before normalising to be at most r times the leader's.
- *If κ ≥ 0.* Divide by e^{κh}. The leader has at least p_i. The rivals have at most (1 − p_i)E + (ε/δ)(1 − E), since ε∫₀ʰe^{−δu}du = (ε/δ)(1 − E). With ε/δ ≤ 1 − θ and 1 − p_i ≤ 1 − θ, this is at most 1 − θ ≤ r p_i.
- *If κ < 0.* Write κ = −a. Since the leader is above average, 0 < a ≤ ε. Put q = e^{−ah}. The leader has q p_i + (1 − q)ε/(Na), at least q p_i + (1 − q)/N. The rivals have at most q[E(1 − p_i) + (1 − E)ε/δ] + (1 − q)(ε/δ)(N − 1)/N. The first part is at most q r p_i as before. The second is at most (1 − q)r/N when ε/δ ≤ r/(N − 1). ∎

**All N at once.** Let every kind hinder every other by w: B_ji = −w for j ≠ i, B_ii = 0, and no preference from the input. Then f_i − f_j = w(p_i − p_j), so a kind with share at least θ leads by at least w(2θ − 1). The flow's condition, at its best θ = ¾, is ε ≤ w/8. The step's condition, at its best θ = 1/√2, is

  **ε ≤ (3 − 2√2) w/(N − 1), about 0.17 w/(N − 1).**

The nine regions "kind i has more than θ" do not overlap, since θ > ½. **So any number N of exclusive conditions can be held at the same input, for ever, on any division of time.** An unequal preference of the input only lowers δ by its size. With four populations that hardly affect each other, 9⁴ = 6,561 combinations can stand.

**The price.** Each further condition costs one more number, and ε must shrink as 1/(N − 1) for the any-step guarantee. Holding with uneven B is a matter of the margin δ, not of a balance between two rates.

### 3.3 Why there is no condition above or below them all

EZ2's rates only push in agreement with what is held. Its conditions therefore form a lattice: any two force one above both and one below both.

Here the opposite tends to hold. Take ε → 0 and conditions that resist every small invasion (evolutionarily stable states). **The set of kinds present in one is never contained in the set present in another.** *Proof.* Let p be stable and q another such state using only kinds present in p. Those kinds all do equally well against p, so q does as well against p as p itself. Stability of p then requires that p does better against q than q does against itself. But q is a rest that nothing can invade, so nothing does. Contradiction. ∎ This is the known result of Bishop and Cannings. It speaks of invasion-proof states only; for a B that is not symmetric other attractors can exist.

### 3.4 What bounds a stay

Let kind i lead, and suppose a rival j has the higher advantage while i leads. Let a be the least amount by which f_j exceeds the average while i's share is at least 1 − η, and suppose a > ε. Under a steady input and constant speed, the time i keeps at least 1 − η is

  **T ≤ ln( 1 + η(a − ε)N/ε ) / ( ρ(a − ε) ).**

*Proof.* There ṗ_j ≥ ρ[(a − ε)p_j + ε/N], with p_j ≥ 0 at the start and p_j ≤ η throughout. Integrate. ∎

A stay also has a floor. If A is the largest lead any rival has over i, and q₀ the rivals' total share at the start, then

  T ≥ ln( (ηA + ε)/(q₀A + ε) ) / (ρA),

because the rivals' total q grows at most as ρ(Aq + ε).

**So three things set a stay:**
- the **successor's advantage** a, which the input moves at every moment. Stays lengthen as a shrinks. Once a falls to about ε the rival can no longer be counted on to take over, and where the leader has a clear margin the lead is held (§3.2);
- the **reseeding** ε, only through a logarithm. Without it (ε = 0) no bound exists: a rival may start arbitrarily small. This is the known lengthening of cycles in May and Leonard's three-species model;
- the **speed** ρ, which stretches everything and changes nothing about which conditions hold.

*Example.* N = 9, ε = 0.01, η = ¼, a = 0.3, A = 0.4, q₀ = 0.02, ρ = 0.3 per second: between about 15 and 48 seconds.

A stay also remembers. If j was already partly grown, it takes over sooner, so what happened before the present condition shapes how long it lasts.

### 3.5 Conditions that keep following one another

**Claim.** Three kinds can succeed one another for ever under an unchanging input.

*Proof.* While i is present, let its successor gain b₁ > 0 and its predecessor lose b₂ > b₁. At the even split all advantages are equal, so it is a rest. A small deviation d obeys ḋ = ρ(Bd/3 − εd); on deviations that sum to zero, B turns them and has real part (b₂ − b₁)/2. The even split therefore repels, spiralling, when ε < (b₂ − b₁)/6. Without reseeding the only other rests are the three pure states, since no pair can coexist. With small ε a rest near a pure state would need the successor's share to solve p(b₁ − ε) + ε/3 ≈ 0, which is negative. So for small ε the even split is the only rest. The shares move in a triangle they cannot leave, and by Poincaré and Bendixson every other path approaches a closed orbit. ∎

The literature reports the same limit cycles for such games with uniform mutation.

**What makes this possible is the one-sided part of B.** If B is symmetric, the quantity

  V = ⟨g, p⟩ + ½ pᵀBp + Σ (ε/N) log p

never falls under the flow: with G = ∇V, V̇ is ρ times the variance of G under the shares, summed over populations. ∎ Then a condition may be left once, for a better one, but nothing can keep returning. **Holding needs mutual hindrance; succession needs hindrance that is not mutual.** The two abilities can therefore be tested separately.

**Limits.** This is proved for the flow. Line (2) approximates it; a stay shorter than one step is skipped, so in a very long absence cut into long steps, *which* condition of an endless succession she returns in is not meaningful. Held conditions are not affected (§3.2). How long the closed orbit takes, beyond §3.4's bounds per stay, is open.

### 3.6 With B = 0

There is one rest per input: at a rest p_j = (ε/N)/(ε + c − f_j), where c is the average, and only one c makes these sum to 1. The flow is then the exact update of a hidden Markov model's belief: evidence f, jumps at rate ε. **Everything new sits in B, the part by which the belief changes its own evidence.**

## 4. Training data and objective

**Data.** The train split of the Seamless Interaction recordings: both people's face, head and voice features every 100 ms, with interactions of the same pair chained into longer lives by labelled, made-up absences.

**Objective.** The likelihood of both people's features 2 to 30 s ahead. Each person in turn takes her place. Nothing rewards a condition, a switch or a stay, and nothing rewards or selects his expressions.

**Why training could reach the first ability.** The last 0.8 s reach the read directly, so the state is useful only for what the recent frames do not show. If a pair is in one of several lasting kinds of exchange, and single frames are ambiguous, the best forecast needs to know which one. B gets a gradient of first order already at B = 0: raising a kind's advantage where it is large makes it outlast ambiguous frames. The threshold is low. In the mutual-hindrance example the even split is lost once w > Nε, so a small ε brings many conditions within reach.

**Why training could reach the second.** Here the horizon helps. Suppose a stretch usually lasts 20 s. Then how far into it the pair are changes the forecast 10 s ahead. In this state, that is the size of the growing rival, which the read sees. Getting the stay wrong is punished directly, because the change falls inside the forecast window. While a rival is above its reseeded level, a small change in its log-share is carried forward almost undiminished, so the gradient reaches across the stay.

**What training would probably prefer.** Three simpler answers exist:
- **Slow forgetting.** B = 0 with a small ε already carries evidence for a long time. If that is enough, the first ability will not appear.
- **Memoryless stretches.** If how long a stretch has lasted says nothing about when it ends, the second ability is worth nothing, and the hidden Markov case is the right model. This is a fact about people that the training will reveal, not one I can assume.
- **The start of a condition.** Once a lead is settled, the gradient through it fades, as at any attractor. Holding must be learned from the undecided moments. Stays much longer than the stretch over which gradients are carried will be learned weakly.

Absences are made up, so training teaches her to carry one pair's condition across a gap. It does not teach what a real month apart does.

**What would refute each claim.** Both comparisons remove part of B and nothing else:
- If B = 0 forecasts as well, exclusive holding is not needed on this data.
- If a symmetric B forecasts as well, succession is not needed.
- If the same number of kinds in a gated recurrent cell forecasts as well, across absences too, the form itself is not worth its restriction.

**Why this serves the Principles.** Conditions emerge from predicting two people, with no labels or named variables (1, 2). Both people push the same state, so his conduct can move hers (3). A lead that ends by itself is **not** satiation and does not make this state a need; a satiable body still has to stand beside it (6).

## 5. How it differs

| Operation | What it does | What is different here |
|---|---|---|
| **Attention** | weighs stored moments by similarity, afresh each time | with ε = 0, line (2) is a softmax over N learned kinds whose scores accumulate and answer back. It keeps no past moment and cannot recall one |
| **State-space models** (S4, Mamba) | a linear state with input-chosen fading; at a steady stable input all pasts end alike | several pasts stay apart at one input, or keep changing at a constant input. It gives up the fast parallel scan |
| **Memory networks** (NTM, DNC), fast weights | write and address many items | a few bits: which condition, and how near its end. It cannot store associations |
| **Gated cells** (LSTM, GRU) | can represent both abilities | no added power is claimed over them. What this has is a step valid at any duration, conditions that can be checked from B, g and ε, and a bound on a stay |
| **Hidden Markov models** | the case B = 0 | one rest per input; jumps carry no memory of elapsed time. A model with explicit stay lengths has that memory, but must be given it as a separate part |

**Against EZ2 (reaction network).**
- EZ2 cannot hold three exclusive conditions without one above and one below them all; this can hold any number.
- EZ2 needs up and down rates in near balance: at twice its threshold a shared 14 % imbalance removes the switch. Here the tolerated preference grows in proportion to the mutual hindrance.
- EZ2's ordered form cannot have an attracting succession. An attracting closed orbit would also attract some state lying above two neighbouring points of it. Order is kept in time, and no point of a closed orbit can lie above another in this order. So that state would have to end in step with both points at once, which is impossible. This agrees with Hirsch's theorem that almost all paths of such systems settle.
- EZ2 keeps a true graded mixture through its chain of neighbours. Here strong hindrance pushes toward one winner, so graded holding is worse.

**Against EW4 (unnamed categories).** EW4 files each moment by its likeness to past ones and remembers what followed. Its placement is computed afresh from the present, so "being in" a category does not persist or end. It can open new categories and recall outcomes; this cannot.

**Against EW2 (slow manifold).** Under a steady input EW2's main form has one resting point and all pasts drift together. It can neither hold one alternative against another nor leave a condition by itself.

**Against the neural field of EZ4.** The field also passes a softmax back into its state, but its feedback is symmetric, so it can hold places and cannot sustain a succession.

**Against the two hand-derived forerunners.** F4 gave competing acts named brakes, needs and releases. P5's community was built to have one equilibrium per input. Here nothing is named, and several equilibria, or none, are the point.

**Is it new?** The parts are not: the flow is the replicator equation with uniform mutation, and Rabinovich and colleagues (2010) already coupled such systems for emotion and cognition, with modes named and parameters set by hand. A search found methods that recover such networks from switching signals (Voit and Meyer-Ortmanns 2019), and none that trains one end to end as the state of a forecaster. The step with no resting points of its own, the any-duration holding condition, and B split into a part that holds and a part that succeeds are, as far as I know, new in this use.

## 6. Limits, and what depends on the operator

- Reseeding ε pulls every population slightly toward the even split, always. A held lead is not worn down by it; a trace without a lead fades at rate ρε. It is learned, and it is not the operator's permanence floor. If he sets a floor, its rate adds to the reseeding, and a lead outlasts any absence only if its margin still exceeds the sum as in §3.2.
- Whether the flow runs during an absence is his choice. If it does, a succession can go on while he is away. If it does not, she returns exactly as she left, apart from a floor.
- One unusual evening can tip a condition that then lasts. The state cannot say which evening did it.
- Both people share one state, so his part cannot be cleared alone. Giving each person their own populations, joined through B, would allow it; what stayed in hers could then rebuild his.
- **Main open question:** do stretches of real interaction have stays that are informative about their end? If not, only the first ability has a use.

## Sources

Found by web search; I read abstracts or search extracts, not the full papers. Every claim proved above rests on the proof given.

- May and Leonard 1975, SIAM J. Appl. Math. 29:243. Three competitors; ever longer cycles.
- Rabinovich and others 2001, Phys. Rev. Lett. 87:068102. Winnerless competition.
- Afraimovich, Zhigulin and Rabinovich 2004, Chaos 14:1123. Reproducible sequences of saddles.
- Stone and Holmes 1990, SIAM J. Appl. Math.; Ashwin and Postlethwaite 2016, arXiv 1602.06135. Stays grow as the logarithm of small noise. Here ε plays a similar part.
- Hofbauer 1985, J. Math. Biol. 23:41. Selection with target-only mutation has a Lyapunov function; other mutation allows cycles.
- Hofbauer and Sigmund 2003, Bull. Am. Math. Soc. 40:479. Replicator dynamics.
- Bishop and Cannings 1976, Adv. Appl. Prob. 8. The containment result, as quoted by later authors.
- Hirsch 1985, SIAM J. Math. Anal. 16(3). Ordered systems settle almost everywhere.
- Akyıldız 2017, arXiv 1712.07879. Replicator with mutation as a hidden Markov recursion.
- Rabinovich and others 2010, PLoS ONE 5:e12547. Voit and Meyer-Ortmanns 2019, Front. Appl. Math. Stat. 5:63.
- Hochbruck and Ostermann 2010, Acta Numerica 19:209. Exponential steps.
- Toupo and Strogatz 2015, Phys. Rev. E 91:052907. Limit cycles of three-kind games with mutation.

**Disclosure.** Before the design-only rule reached me, I wrote and ran private scripts: a symbol count, and one step of line (2) on independent random draws. Neither is used here. Everything claimed in this version rests on the hand arguments shown.

No code, experiments or simulations were written or run for this version. No operator switch is decided, and no fixed text for Claude is proposed.
