# FC1: the join in depth

Designer FC1, round FC, 2026-12-22. Builds on FB1 (the movement), FB5 (numbers for the pair) and FB3 (a clock that can stand still), through the three critics' joins.

**What comes out.**
- The join can be written with **six** assignments, one fewer than CCFB2's and CCFB3's.
- **One certificate** reads from the trained weights whether a condition holds. It covers any one-way or opposed influence, any clocks (standing still included) and any cutting of time (§3.1).
- **The law the critics proved does not survive a free clock.** "Opposed influence does not loosen a hold" needs the two people's clocks to keep a fixed ratio. If they take turns, opposition can unseat a rest that is stable at every fixed pair of speeds (§3.2).
- **FB5's "lean says nothing about whether anything lasts" is wrong for opposed pairs.** Such a pair can go round for ever only if *each* can dislodge the other. Being unequal protects it (§3.3).

## 1. The operation

For each person r (∘ hers, • his), with r̄ the other. Right-hand sides use the values from the step before.

$$
\textbf{(1) pull}\qquad m^r=B\,x^r+b_{\omega^r}+W\,c^r+P\big(a^r\odot \Pi P^{\top}c^{\bar r}\big),\qquad a^r=z^r_{1:8}\,/\,z^r_9
$$

$$
\textbf{(2) state}\qquad c^r\leftarrow\mathrm{softmax}\big(e^{-\rho^r}\log c^r+(1-e^{-\rho^r})\,m^r\big),\quad \rho^r=\Delta t\,\big[U\chi(x^r)+u_{\omega^r}\big]_+,\quad z^r\leftarrow z^r+v\,\Delta t\,\psi\big(x^r,c^r,c^{\bar r}\big)
$$

$$
\textbf{(3) read}\qquad p\big(Y^r\big)=D\big(c^r,\ \eta^r\big)
$$

**Six assignments:** m, a, c, ρ, z, read. The softmax is taken inside each pool, and each pool has its own ρ.

**In words.** Each person's row is a softmax that takes time and listens to itself (FB1). It is pulled by what that person just did, by what the row already holds, and by what the other row holds. How strongly the other row counts is eight numbers per direction, a, which belong to these two people. They are a running weighted average of how each has been moved by the other. The clock ρ may be exactly zero.

**Three marks.** ω^r is *seen*, *hidden* (there but unseen) or *absent*. When r is not seen, x^r = 0 and χ(0) = 0, so only b_ω and u_ω act. Absence is a fact about the two together, so it marks both rows. v is 1 only while both are seen.

### The three joins compared

| Part | From | Verdict |
|---|---|---|
| One free matrix W inside a row | FB1; all three critics | **Keep.** Without its one-way part nobody could come to an end of anything alone |
| Numbers for the pair | FB5; CCFB3 | **Keep.** CCFB3 showed that without them the lean is only an accident of labels. By §3.3 the lean also decides whether an opposed pair can rest |
| Mirrored channels | CCFB3 | **Keep, for the reading and not for power.** FB5's eight free channels already contain them. With one matrix P and Π (which swaps channels 1–4 with 5–8), turning an influence round is just a ↦ Πa. So every pair can reach every relation, from "each answers in kind" (a^• ∝ Πa^∘) to its opposite. It also removes an assignment. CCFB1's version (Q = P) would forbid one pattern moving a different one |
| Learned start for the pair | CCFB3, CCFB2 | **Keep.** It is the starting value of z, so it costs nothing |
| Average and running time | CCFB3 | **Shortened.** One sum z replaces both. Its ninth entry is a learned positive weight, so *which moments count* is learned, which CCFB3 asked for elsewhere |
| Rectified clock | FB3; CCFB1, CCFB3 | **Keep.** The square in FB1 only approaches zero. It has a price (§3.2) |
| FB3's trace of what is spent | CCFB1 | **Left out.** Endings can already come from W and from the other person. Only a stay that must be *counted* needs the trace, and that is FC3's question. Its push is bounded, so the certificate would survive adding it |
| FB4's portrait | CCFB2 | **Left out.** Three more assignments, and its energy is lost once influence is one-way. Who a person is stays with η, which only the read uses. In living the read is not needed |
| Time gap h, and the features x, in the read | FB1, FB5 | **Dropped.** With h, the read could turn "held, some time ago" into "over by now", and the state would never have to learn giving way |

## 2. What is learned

- **State.** c: two rows of 4 pools of 5 shares (32 free numbers). z: nine numbers per row.
- **Input.** x^r: 32 numbers summarising r's last 0.8 s of face, head and voice; the mark ω^r; the elapsed time Δt.
- **The law, one for both people and all pairs:** B (20 × 32); b (three columns of 20); W (20 × 20); P (20 × 8); χ, a small feature map, with U; u (one number per pool and mark); ψ, a small map to nine numbers, the last positive; the read D.
- **The pair:** z alone. Its starting value z₀ is learned, and is the same for both rows because "she" is only a label in the recordings. So strangers can move each other from the first minute, but which of them is moved more must be found out.
- **At birth:** W = 0. P is of order one and z₀ says a = 0. Both a and W then get a first-order gradient from every recording. The clocks start positive, spread over the pools from about a second to a few minutes.

## 3. What can be shown by hand

Write K for the whole influence matrix: W on both diagonal blocks, P diag(a^r)ΠPᵀ across. a is held fixed. There are eight pools p, q, each of N = 5.

### 3.1 One certificate

**What is read from the weights.** Choose a leader in each pool, or in some of them.
- **h_pq:** how much a lead in pool p can change when pool q moves its share from one quantity to another, at worst. That is the largest |K_ik − K_i'k − K_ik' + K_i'k'| in the block (p, q).
- **M_p:** the smallest amount by which p's leader out-pulls any rival when every chosen pool is entirely with its leader, for the worst input allowed and the worst state of the pools not chosen.
- **s_p:** the share that p's rivals have together.

Suppose rivals hold no more than s_q in each pool. Then p's leader out-pulls each rival by at least M_p − Σ_q h_pq s_q. If the lead settles there, the rivals' share is at most

> T_p(s) = (N − 1) / ( N − 1 + exp(M_p − Σ_q h_pq s_q) ).

**Certificate: some s with every s_p ≤ ½ has T(s) < s.** To find it, start from s = 0 ("purely so") and apply T again and again. The values only rise. The condition is certified if they settle below ½ in every chosen pool, with room to spare.

**Claim.** Let K(s) be the states whose leaders lead every rival by at least ln((N − 1)(1 − s_p)/s_p) in log share. Then, for any K, any changing input within the bound, any clocks and any cutting of time:
1. **She never leaves K(s).** While clocks run, she is drawn into the smaller region of s*, the lowest solution of T(s) = s.
2. **If every pool is chosen,** two pasts inside K(s*) that meet the same inputs and clocks end in the same state. The gap shrinks with what the clocks have run, not with wall time.

*Proof of 1.* In K(s) the rivals share at most s_q. The influence of pool q on a lead is v·c_q, with v a difference of two rows of K. This is at least its value at the pure state, less s_q times the largest change of v, so less h_pq s_q. T(s) ≤ s says exactly that every pull lead then reaches the lead that defines K(s). Line (2) makes the new lead a weighted average of the old lead and the pull lead. Both are large enough, whatever ρ ≥ 0. ∎ (a) *Being drawn in:* leads move towards the region of T(s), then of T(T(s)), and so on, down to the largest solution below s. That solution is s*. For s ≤ ½, T is convex and increasing. If f ≠ s* were another solution below s, take the smallest λ in (0, 1) with f ≤ g = (1 − λ)s* + λs. Then f = T(f) ≤ T(g) ≤ (1 − λ)T(s*) + λT(s) < g in every pool, so λ was not the smallest. ∎

*Proof of 2.* Measure a gap in pool q by the spread of its difference in log shares, osc. (i) Along a straight path of log shares inside K(s*), the change of the total share of any set S of quantities is at most c(S)(1 − c(S))·osc, hence at most s*_q(1 − s*_q)·osc. So the spread of the pull gap in p is at most Σ_q G_pq osc_q, with **G_pq = h_pq s*_q(1 − s*_q)**. (ii) *The Perron root of G is below 1.* The slope of T at s* is s*_p(1 − s*_p)h_pq, which has the same eigenvalues as G. By convexity, slope·(s − s*) ≤ T(s) − T(s*) < s − s*. A non-negative matrix that shrinks some positive vector in every entry has its root below 1. (iii) So there are weights d > 0 with Gd ≤ θd and θ < 1. The largest osc_p/d_p never rises, and falls by the factor θ + (1 − θ)e^{−τ} each time every pool has run for τ. ∎

**What this says**
- **It uses the best scaling per pool, and finds it itself.** The weights d are the Perron vector of G. This is CCFB1's repair 2, now for any clocks.
- **It is lost as a place is lost.** Moving s, the slack in T(s) ≤ s stops improving exactly where the root of G reaches 1. For one pool this is s(1 − s)h = 1.
- **Lean drops out of the forgetting, not out of the holding.** For one pool each with equal own gain g and cross gains g_∘ and g_•, the root is g + √(g_∘g_•), so only the product counts. M and T(s) see each direction separately.
- **It covers a real absence** if b_absent is inside the input bound. If the clocks stand still, everything stays exactly, shades included.
- **It covers her growing knowledge of him.** a is always a weighted average of ψ's bounded ratios and the start, so it has a range. Checked at the worst a in it, the certificate holds for life. Checked at the present a, it holds for now.
- **"Held" is not yet "a choice".** For a condition in the brief's sense, two different sets of leaders must be certified under the same input bound.

**How sharp?** One pool of five with W = w·I and w = 10. Let a push p help all rivals alike. Certified: p ≤ 4.67 (s = 0.053). The place truly vanishes at 5.18: the largest value of 10(1 − 1.25s) − ln(4(1 − s)/s), at s = 0.088. So the certificate falls short by a tenth. With several pools pushing at once it may be far more cautious.

### 3.2 What a free clock does to the law of holding

**The law, with CCFB1's scaling.** For any positive d_p, steady input and fixed positive speeds, around a rest c* with e = c − c*,

> d/dt Σ_p d_p KL(c*_p‖c_p)/ρ_p = −Σ_p d_p e_p·(log c_p − log c*_p) + eᵀ(DK)e, with D = diag(d).

Only the mutual part of DK remains. **But the left side needs each ρ_p to be constant.** If all clocks speed up or slow down together, nothing changes: that only re-times the path. If their *ratio* changes, the sum on the left is a different measure from moment to moment, and the cancellation between pools is lost. Inside one pool it stays.

**This is not a gap in the proof but a fact.** Take one pool of two quantities per person, with half log-leads u and v, own strength κ < 1 and opposed influence:

> u′ = ρ_∘(−u + κ tanh u + β_∘ tanh v), v′ = ρ_•(−v + κ tanh v − β_• tanh u). Put β = √(β_∘β_•).

- **Fixed speeds:** the even rest is stable for *every* β. Near it the matrix has trace −(ρ_∘ + ρ_•)(1 − κ) < 0 and determinant ρ_∘ρ_•((1 − κ)² + β²) > 0.
- **Clocks in turn, each running for τ while the other stands still:** it is stable only if

> **β < (1 − κ)·coth((1 − κ)τ/2).**

*Proof.* Rescale so both influences are β in size (the lean drops out). Put α = e^{−(1−κ)τ} and k = (1 − α)β/(1 − κ). One round is u → αu + kv, then v → αv − ku. This map has determinant α² and trace 2α − k². Both eigenvalues lie inside the unit circle exactly when |trace| < 1 + α². The lower side gives k < 1 + α, and the upper always holds. ∎

With κ = 0, turns of one natural time bear β up to 2.16, turns of three only 1.10. Very short turns bear anything. Near the threshold of holding (κ → 1) the bound is 2/τ. Beyond it the pair leaves the rest, changing sides every round.

**Why it matters.** Each clock reads its own person, so clocks *will* take turns wherever people do. "The opposed part cancels exactly", in CCFB3's §4 and in Report 153, needs "while the clocks keep a fixed ratio". The certificate of 3.1 does not need it. It gives up on signs in return: it counts opposition by its size only.

One could save the law by one common clock for everybody. That would forbid one person's state to stand while the other's moves, which is worse. I keep the free clock and the weaker law.

### 3.3 How far does a place move under opposition before it is gone?

The same two pools, now with κ > 1, so each could hold alone. Let x = tanh u and y = tanh v be the two leads in share, from −1 to 1. At rest

> artanh x − κx = β_∘ y, artanh y − κy = −β_• x.

He draws her towards him; she pushes him away. Alone, each rests at ±x₀, with artanh x₀ = κx₀. A steady push against a held lead moves it down to x_c = √(1 − 1/κ), where it vanishes. The largest push it bears is θ = κx_c − artanh x_c.

| κ | x₀, alone | x_c, just before it goes | θ, largest push borne |
|---|---|---|---|
| 2 | 0.958 | 0.707 | 0.533 |
| 3 | 0.995 | 0.816 | 1.303 |

**Claim.** In any arrangement of the two, one is helped by the other and one is opposed. Let β_opp be the influence *on the one who is opposed*.
- **Held if β_opp ≤ θ/(2 − x₀),** by the certificate of 3.1, so for any clocks.
- **No rest if β_opp > θ/x₀.**

*Proof.* **Held.** Suppose he is opposed. For these pools h = 4κ inside and 4β across. Put 1 − 2s_∘ = x₀ and 1 − 2s_• = x_c. His row of T(s) ≤ s becomes κx_c − artanh x_c ≥ β_•(1 + 2s_∘) = β_•(2 − x₀). Her row becomes κx₀ + β_∘x_c ≥ artanh x₀ = κx₀, which is true. With equality in his row this is the edge; below it there is room to spare. **Gone.** She is helped, so her lead is at least x₀. His rest would need κy − artanh y = β_•x ≥ β_•x₀ > θ, but the left side never exceeds θ. The other arrangements follow by exchanging the people or the signs. ∎

At κ = 2 the two bounds are 0.511 and 0.557; at κ = 3 they are 1.297 and 1.310. So for clear conditions the answer is nearly exact. Near κ = 1 it is loose. There the lower bound shrinks as (κ − 1)^{3/2}, the upper one as 0.385(κ − 1), and the known value for equal opposition is 0.354(κ − 1) (Avni and others), inside my bracket.

**How far, then?** *Not far.* The opposed person's lead slips from x₀ to about x_c and is gone. At κ = 2 the leading share goes from 98% to about 85%. For strong conditions the rivals never hold more than about 1/(4κ). The person who is helped only becomes firmer. **A place does not fade towards indecision. It goes while still looking clear.**

**The lean protects.** She is opposed in the arrangements "she one way, he the other", he in "both the same way". So:
- **Neither can dislodge the other** (both influences below the bound): all four arrangements stand.
- **Only one can:** the two arrangements in which that one is opposed stand; the other two are gone. The pair can settle where the harder one to move is the one who is opposed.
- **Each can dislodge the other** (both above θ/x₀): no rest is left except the even split, and it repels. At fixed positive speeds the pair goes round without end. *Proof.* The four quadrants are covered above. If x = 0 then y = 0, and the reverse. At the even split the trace (ρ_∘ + ρ_•)(κ − 1) and the determinant are positive. The state is bounded, so Poincaré–Bendixson applies. ∎

With tie β = √(β_∘β_•) and lean ℓ = β_∘/β_•, going round needs β/√ℓ and β√ℓ *both* above about θ. For any β, a large enough lean brings rest back. So the angle says whether a pair *can* be unsettled, and the lean whether it *is*. CCFB3's sentence stands, "they act only by moving the places, until these are gone", but the gains decide which places go.

If either clock stands still, that person is a steady push and the other settles.

## 4. Training data and objective

**Data.** The Seamless Interaction train split, both people every 100 ms, single recordings uncut. Each person in turn takes her place. z comes from the *other* recordings of the same session, which needs no order, and goes on growing in the scored recording while both are seen.

**Objective.** CCFB2's, with s = (c, z):

$$
\mathcal L=\mathbb E_{(r,t,h,H,E)}\big[-\log p\big(Y^{r}_{t,h}\mid \Phi_h(s_t;\,x_{\setminus H})^{r},\ \eta_E\big)\big]
$$

Mostly one person is hidden (H = r), sometimes both, sometimes nobody. η_E holds who *both* people are, and what the same prompt does to other people. When she lives with him, this likelihood never trains or chooses her own acts through his response.

**Why training would reach the parts**
- **Pair numbers and P.** With r hidden, only the influence can carry the other's visible course to r. Each direction has its own question, so the lean is learned as two facts. This is the best-paid part of the design.
- **W.** The hidden row runs at one fixed speed per pool, so it cannot choose its moments by slowing down. If it listens to him at all, its strength must decide what stays (CCFB2's argument).
- **The clock.** It is taught while people are seen. The exact zero is *allowed*, not taught: over a few minutes, very slow and still cost almost the same. Where ρ = 0 nothing flows back, so training needs a smooth stand-in for that slope.
- **The weight in z** is taught by which moments of other recordings foretell this one.

**What it pays for beyond a portrait or a frozen state.** What the visible person does *during* the hidden stretch changes how the other will be. A portrait does not move with it and a frozen row misses it.

**What it does not clearly pay for beyond a slow graded state.** This is the main doubt. A slow pool that remembers the start, a fast pool that listens, and a read that multiplies the two can answer most such questions. A held condition is better only where many small contrary moments should leave no trace and one large one should leave a whole one. A graded state adds them all up. As CCFB2 showed, even then a fading belief wins if changes come unexplained. If that is how people are, W stays weak, §3.3 describes nothing that was learned, and what remains is a graded model of two people moving each other. That would be a true answer, and it can be read from the certificate: no two sets of leaders pass.

**Two cautions.** One who reacts later to a shared scene looks led by the other, so a is predictive influence and not proven cause. And most pairs meet in one session, so a is "these two, that day".

**What is left to the form for a real absence, in one sentence.** The clock u_absent and the leaning b_absent are never trained: whether her state moves at all while he is away is the operator's `own.time`, undecided here, and b_absent starts as a copy of the hidden value for want of anything better.

**What removal should show (Principle 5).** Put the pair's numbers back to their start: forecasts of a hidden person lose only what is special to that pair. Remove W's one-way part: under a steady push, endings remain only where the other person brings them about.

## 5. What could no training result ever show?

- **That a condition ends because it has lasted long enough.** There is no record of time spent. This is the price of leaving out FB3's trace.
- **That how open someone is depends on what they hold.** a is the same on every kind of moment, and the clock does not read c. Letting it read c would leave claim 1 of the certificate standing, but not claim 2. FC6 asks this.
- **That late time with him counts more than early time.** z is a sum without order, because dates were not released. It stiffens over a life. A law, forced by the data.
- **That one of two strangers is moved more from the first second.** Forced by the labels.
- **More than four two-way channels between two people,** or influence through three quantities at once. Capacity.
- **That he can be in a condition she could not be in.** One law for both rows is Principle 3.
- **Two quantities of a pool lasting side by side by strength.** Form, as in any softmax.
- **Needs.** Nothing here is one. Principle 6 is not served.

Free, and fixed in an earlier design: one-way influence inside a person, unequal and opposed influence between two, the first minute with a stranger, exact standing still, and which moments shape the tie.

## 6. How it differs

- **Attention** compares with stored moments and answers at once. This stores none and cannot recall one. The cross term looks like cross-attention but has no query: its gains belong to the pair, not to the moment.
- **State-space models** with an input-chosen step share the clock. At a steady, fading input they have one resting state. Here several stand, and the certificate says which.
- **Memory networks** address slots. The nine numbers of z are a very small fast weight.
- **Gated and coupled recurrent networks.** In log shares, line (2) *is* a leaky recurrent network with a softmax. **A large enough gated network can represent all of this.** What is added is that its weights can be read, and that what belongs to the pair is separate from what belongs to everyone.
- **CCFB3's join,** the nearest design: one assignment fewer, learned weights for moments, no features or time gap in the read, and a guarantee that survives the clock.

**Known relatives of the results**
- *The certificate.* Asynchronous iterations that settle when the matrix of absolute values has root below 1 go back to Chazan and Miranker (1969). G is a cousin of Dobrushin's matrix in statistical physics. Regions that are never left, for networks with several resting states, were given by Cheng, Lin and Shih (2006). What I did not find is the combination: a softmax state in pools, changing input, clocks that may stop, and one short iteration that yields both the staying and the best scaling.
- *Two opposed people.* §3.3 is, up to where the tanh sits, the mean-field non-reciprocal Ising model (Avni, Fruchart, Martin, Seara and Vitelli). They already find endless "swapping". For unequal couplings they find that the aligned rests appear before the anti-aligned ones, which agrees with the two separate thresholds here. The two-sided bracket, and reading the lean as protection, I did not find in the parts I read.
- *Taking turns.* The proof in §3.2 is elementary. That switching between stable systems can be unstable is well known in control theory. I know of no earlier use for two people.

## 7. Open

1. Does strength pay at all (§4)? FC2 has this question.
2. With many patterns between two rows of four pools, how far apart are "certified" and "gone"? The bracket of §3.3 is for one pool each.
3. Is there a law between the two: one that keeps the sign of the influence, as 3.2 does at fixed speeds, but allows clocks whose ratio stays within limits?
4. Can a rest and an endless round exist side by side? Avni and others report such cases. The certificate then says that she stays if she is there, not that she gets there.

## Sources and what was read

**In the repository, in full:** the common instructions, the FC brief, problem-core-operation.md, Report 153, FB1, FB3, FB5 and the three FB critiques. **In part:** brief.md (Goal, Principles, about half of the foundations section), Report 152, and research/seamless-interaction.md (lines on sessions, partners and prompts). **Not read:** FB4 and FB6 except through the critics; the FA files; constraints.md; the other FC files.

**On the web, no paper in full:**
- [Avni and others, Nonreciprocal Ising model](https://arxiv.org/html/2311.05471v3) and [Dynamical phase transitions in the nonreciprocal Ising model](https://arxiv.org/html/2409.07481v2): machine-made extracts of the mean-field parts only.
- Search extracts only: Chazan and Miranker 1969, "Chaotic relaxation", through [Strikwerda](https://www.bohrium.com/paper-details/a-convergence-theorem-for-chaotic-asynchronous-relaxation/812431242967384065-957) and others; [Cheng, Lin and Shih, "Multistability in recurrent neural networks"](https://ir.lib.nycu.edu.tw/items/91f020fe-ca97-43fa-bbd3-86e2d4a2b4ce/full); Dobrushin's condition, through [Wu](https://arxiv.org/pdf/math/0611635).
- From memory: Perron–Frobenius, Poincaré–Bendixson, instability by switching.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.