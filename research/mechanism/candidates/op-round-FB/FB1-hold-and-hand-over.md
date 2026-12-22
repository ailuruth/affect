# FB1: hold and hand over

Designer FB1, round FB, 2026-12-22. Joins FA5 (reaction network on an energy) with FA2's one-way influence.

**The idea.** All three critics joined the two by *adding* a one-way part to FA5's influence matrix. It is shorter to *remove* FA5's rule that influence be mutual, and leave one free matrix W. Every matrix has a mutual part S = ½(W + Wᵀ) and a one-way part R = ½(W − Wᵀ), so training can find both and nobody has to build them.

One more change makes the join provable. The critics kept FA5's movement (conversion between neighbours). I take FA2's movement (growth in proportion to size) and keep FA5's entropy. In that movement the one-way part cancels *exactly* out of the law by which a condition holds (§3.1). The result: **the mutual part makes the places she can be in; the one-way part never loosens her hold on a place, it only moves the place, until it is gone.**

## 1. The operation

$$
\textbf{(1) pull}\qquad m_t=B\,\xi_t+W\,c_{t-1}
$$

$$
\textbf{(2) state}\qquad c_t=\mathrm{softmax}\big(e^{-\rho_t}\log c_{t-1}+(1-e^{-\rho_t})\,m_t\big),\qquad \rho_t=\Delta t_t\,(U\xi_t)^2
$$

$$
\textbf{(3) read}\qquad p\big(Y_{t,h}\big)=D\big(c_t,\ \xi_t,\ h,\ \eta\big)
$$

The softmax is taken inside each pool, and each pool has its own ρ. **Four assignments:** pull, state, speed, read. No critic's version is shorter.

**In words.** Her state is a few small pools. In each, a fixed total is shared among five unnamed quantities. The pull m says how attractive each quantity is, given what both people just did and what she already holds. The state moves towards softmax(m), at a learned speed, and asks again as it moves. It is **a softmax that takes time and listens to itself.** At speed zero it stands still. With unlimited time in one step it is softmax(m).

**The flow behind it.** For small steps, log c moves by ρ(m − log c) up to a shared constant, with ρ now per unit of time. So the lead of quantity j over i, y = log c_j − log c_i, obeys

> dy/dt = ρ (m_j − m_i − y).  (★)

The flow is the definition. A step longer than about 1/ρ is exact only while m stays constant; §3.5 says what that costs.

### The three critics' versions

| | What it adds to FA5 | What I keep | What I change, and why |
|---|---|---|---|
| CCFA1 | Ω − Ωᵀ, random push, speed floor | its question: when does one-way work beat the energy? | its inequality needs the state at every moment. §3.2 reads the answer from W |
| CCFA2 | PQᵀ − QPᵀ, small rank | its objective | P and Q must start unequally to avoid a dead start. A free W starts at zero with a gradient of first order in both parts |
| CCFA3 | S = −Sᵀ, strengths set by a body; nine formulas | speeds may reach zero | the body belongs to FB2 |

All three keep GᵀG, which can only support what is held. In a free W the mutual part may also tire of what it holds. That removes a law none of them removed.

## 2. What is learned

- **State.** c: eight pools of five positive numbers, each pool summing to 1 (32 free numbers). Four pools are hers. Four are her running picture of him.
- **Input.** ξ_t holds, for each person, a learned summary of the last 0.8 s of face, head and voice; a mark for "there but unseen"; and a constant 1. For a person who is not there, all but the constant is zero.
- **W,** 40 × 40, made of two free 20 × 20 blocks: how a person's row acts on itself, and how it acts on the other row. Both rows use the same two blocks and the same B, so she reads him by the law she runs on herself (Principle 3). No sign, symmetry or order is imposed. What the size of an unequal part says about a pair is FB5's question.
- **B,** from input to pulls. Its constant part is a standing leaning, the same in company and alone.
- **U,** one speed per pool, as the square of a learned reading of the input. Zero is an ordinary value it can reach. **No floor and no ceiling.**
- **D,** the read, which gives a distribution over how both people are later. η is who they are (§4).
- **At birth** W = 0: one resting state for every input. Any place she can hold is found by training.

## 3. What can be shown by hand

e = c − c* is a difference of two states, so it sums to zero in each pool. Input is steady unless said otherwise. A *condition* is a stable resting state that is not the only one.

### 3.1 One-way influence does not loosen a condition

**Claim.** Let c* be any resting state. Along the flow, for *any* W,

> d/dt Σ_pools KL(c*‖c)/ρ = −[ Σ (c − c*)·(log c − log c*) − eᵀS e ].

**R does not appear.**

*Proof.* In a pool, dc/dt = ρ c ⊙ (g − c·g) with g = m − log c. So d/dt KL(c*‖c) = −Σ c*_i (dc_i/dt)/c_i = ρ (c − c*)·g. At rest g is constant within a pool, so g(c*) may be subtracted: ρ (c − c*)·[W e − (log c − log c*)]. Divide by ρ and sum over pools. Since eᵀRe = 0, only S is left. ∎

Let F be FA5's energy with S as the influence, F(c) = Σ c log c − (Bξ)·c − ½cᵀSc. Then:

1. **In any convex region where F is strictly convex there is at most one resting state, whatever R is, and it is stable.** For two of them, the bracket above would have to be zero and positive at once. So S sets how many places there can be. R decides which of them are occupied.
2. **Without a mutual part there is neither holding nor handing over.** If the largest eigenvalue of S is below 2, all pasts end in one state, however strong R is. The first term of the bracket is at least Σ_pools(Σ|e|)² ≥ 2|e|² (Pinsker twice; e sums to zero), which beats eᵀSe. So one-way influence alone can never make a succession. It needs places to pass through.

In FA5's own movement I can show only the local half: a resting state where F is strictly convex stays stable. The exact cancellation belongs to growth in proportion to size. This is why line (2) changed.

### 3.2 How much one-way influence can a condition bear?

Take a pool of N quantities. Let the *margin* of j be how much better j does than any rival while j is everything, less whatever else may ever push against it:

> d = min_i (W_jj − W_ij) − p.

Here p bounds the push against j from inputs, constants and other pools. Let V be the largest |(W_jj − W_ij) − (W_jk − W_ik)| over rivals i, k: how much a margin can change as the rivals' share changes.

**Claim.** If V ≥ 1/(N − 1) and **d ≥ 1 + ln((N − 1)V)**, the region "j leads every rival by at least a = ln((N − 1)V) in log share" is never left: for any W, any input within p, any speeds, and **any division of time into steps.**

*Proof.* In the region the rivals share at most (N − 1)e^{−a}/(1 + (N − 1)e^{−a}) < 1/V. So every m_j − m_i ≥ d − V·(1/V) = d − 1 ≥ a. By line (2), a new lead is a weighted average of the old lead and m_j − m_i. Both are at least a. ∎

**Addition.** Under a steady push the region holds exactly one resting state, and the flow goes to it. *Proof.* Softmax(m) maps the region into itself, so there is one (Brouwer). For a difference e, let s be the sum of |e_i| over the rivals. Substituting e_j = −Σe_i gives eᵀSe = eᵀWe ≤ V s². The entropy's curvature is at least Σe_i²/c_i ≥ s²/(rivals' share) > V s². So F is strictly convex there, and 3.1 applies. ∎

**What the condition says.** With p the push actually present, d > 0 is needed for any nearly pure condition: j must do best where j is everything. The extra 1 + ln((N − 1)V) is the price of forgetting, and it grows only as a logarithm. This is a one-sided demand, as in FA2, not a balance. R enters mainly by lowering the margin of j against its successor.

**How sharp is it?** Take three quantities in a ring: mutual strength w (S = w on differences), and each helps the next and hinders the one before by r.

- **Held if r ≤ w − ln(3w) − 1.** *Proof.* The lead over the successor has m_j − m_i ≥ w(c_j − c_i) − r. With all leads at least a, c_j − c_i ≥ 1 − 3e^{−a}. Choose a = ln(3w). The lead over the other rival is helped by r. ∎
- **Impossible if r ≥ w.** *Proof.* Write c = even split + e. At rest the centred log c equals we + Re. In the plane of differences, R turns e by a right angle and scales it by √3 r. So the angle between e and the centred log c has tangent √3 r/w. Both vectors have the same order of entries, and two such vectors are less than 60° apart. So √3 r/w < √3 at any rest except the even split. ∎
- **For r ≥ w > 3 she never comes to rest.** The even split repels, the state stays bounded inside a triangle, and there is no other rest. By Poincaré and Bendixson every other path tends to a closed orbit: succession without end. ∎

**So a condition can bear one-way influence almost as strong as its own mutual strength, short of it by a logarithm.** This also gives CCFA3 a proof of succession for a movement of FA5's kind.

### 3.3 What sets the length of a stay, and has it a bound?

Everything is in (★). While j leads, let the *deficit* γ be the least amount by which m_j − m_i falls short of the present lead over the successor i. If γ > 0 throughout,

> stay ≤ y₀/(ργ), where y₀ is the lead at the start.

- **There is a bound whenever there is a deficit, from any past.** Leads cannot exceed the largest difference of pulls for long, so y₀ is bounded. FA2 needed its reseeding for this. Here the fading of log c does the work.
- **Near the limit, stays grow without bound.** Just past the point where a place vanishes, the deficit is smallest at a narrow passage. With the third quantity small, (★) reads dy/dt = ρ(w tanh(y/2) − r − y). At w = 10 the place vanishes at r ≈ 6.06. The guarantee of 3.2 already covers r ≤ 5.6. A little beyond, by η, the passage takes about 4.7/(ρ√η): some 15 natural times 1/ρ at η = 0.1, and 47 at η = 0.01.
- **Three things set a stay:** speed (stretches all stays), the deficit (as one over its square root near the limit), and the rival's size at the start (only when the deficit is large). What the two people do moves the deficit at every moment. The same matrix can therefore hold her while he does one thing and let go when he stops, with no event marked as an ending.

There is no bound that holds for every trained result, and there should not be: that would be a law.

### 3.4 Must a faint leaning at goodbye grow?

No. Training can reach three outcomes. In one pool of five with mutual strength w and no push:

- **Speed zero:** everything stays exactly as it was, shades included.
- **w below about 3.56:** every leaning fades.
- **w between about 3.56 and 5:** *a faint leaning fades and a clear one lasts.*
- **w above 5:** a faint leaning grows. This is what CCFA3 found in FA5.

*Where the numbers come from.* A condition with share x for its leader needs w = 4 ln(4x/(1 − x))/(5x − 1). At the even split this tends to 5. It dips to about 3.56 near x = 0.66 and rises again. The even split is unstable only above 5. ∎ The middle band exists because a pool has more than two quantities; with two it is empty. It is the known sudden transition of Potts models.

### 3.5 What is left of the guarantee across an absence?

| Her situation at goodbye | What remains |
|---|---|
| Speed zero while nobody is there | all of it, exactly |
| Inside a region of 3.2 | the condition, for any length and any cutting, **with one-way influence present**. Shades inside it are lost |
| W symmetric, below every pass of F | FA5's guarantee. If S has no eigenvalue below −2, every step of any length lowers F. *Proof.* Line (2) minimises −m·c + Σc log c plus a multiple of KL(c‖c_old), which gives F(c′) − F(c) ≤ −Σ_pools KL(c‖c′) − ½ΔᵀSΔ, with Δ = c′ − c. The first term is at least \|Δ\|² in size. ∎ Shrinking the step to zero gives a path that never rises, as in FA5 |
| Held, but outside both | stable against small disturbance. No promise about long steps |
| Handing over | the succession goes on. Where she is on return depends on how long he was away. If the absence is cut more coarsely than about 1/ρ, it also depends on the cutting, and then means nothing |

So FA5's promise survives the join where a condition is clear enough. It is lost only where conditions really give way. The last row is an honest cost: the absence must then be followed at the state's own pace.

## 4. Training data and objective

**Data.** The Seamless Interaction train split: both people's face, head and voice every 100 ms, in uncut recordings of three to five minutes. Each person in turn takes her place. Long stretches are hidden and marked "there but unseen". Recordings are not chained, and no absence is made up.

**Objective.** CCFA2's:

$$
\mathcal L=\mathbb E_{(t,h)}\big[-\log p\big(Y_{t,h}\mid \Phi_h(c_t),\ \eta\big)\big]
$$

Φ_h is lines (1) and (2) running through the hidden time. Y is how both people are over a later half-minute. η is who they are, taken from another session. The ordinary 2–30 s forecast stands beside it and trains the fast parts; the ratio of the two is a choice. When she lives with him, this likelihood never trains her own acts through his response.

**What it pays for beyond a portrait.** For the best read, the state earns what the past tells about later *given who they are*. A place she holds because of who they are earns nothing. Where η is missing (people recorded once) this protection is missing too, and nothing should be claimed from those cases.

**Why training could find holding.**
- *The gradient is there from birth.* At W = 0 the derivative with respect to W is of first order in both parts, since W multiplies a state that inputs have already tilted.
- *The reward does not stop just below the threshold.* Near the even split a trace fades at rate ρ(1 − w/5). The irrelevant part of real behaviour jostles it. FA5's formula then says that a slower fade always means a clearer trace, through the threshold and beyond. I need no artificial push, because real behaviour supplies the noise. In the middle band of 3.4 the state also lingers where a place is about to exist, so the gain begins before the place does.

**Why training could find handing over.** In a hidden stretch longer than a stay, "what is held now" is the wrong answer and "what usually follows it" is the right one. Φ must get there by itself. The gradient falls on the margin between j and its successor, and near the limit a stay is very sensitive to that margin.

**What training would probably prefer instead.**
1. *Going slow.* A pool that writes when something telling happens and otherwise has speed near zero keeps shades as well as conditions. FA5 closed this way out with a floor. I leave it open, as CCFA3 asked. Holding by strength wins only if the telling and the irrelevant arrive in the same moments, so that no speed can let in one and keep out the other. **I think this is the likeliest reason for conditions not to form,** and it would be a finding about people, not a fault.
2. *Letting the read work out the successor.* The read knows h, so it can turn "this was held, some time ago" into "that by now". Handing over in the state is needed only when several changes follow one another, or when what follows depends on more than a fading trace still shows. In recordings this short that will be rare.
3. *Turn-taking.* The first succession found may be who speaks. The half-minute target blunts this.

Stays longer than a recording are never seen to end. Training can teach giving way over seconds to about a minute, no more.

**What the design leaves to the form for a real absence.** Nothing in the recordings teaches the speed when nobody is there. Whether her state then moves at all is the operator's `own.time`, and 3.5 says what follows from each answer.

## 5. What could no training result ever show?

- **Sharing within a pool.** What one quantity gains, others lose. Form, as in a softmax. Between pools anything may go with anything.
- **Being in two minds for good, by strength.** Strong holding favours one winner. Mixtures last only through slowness or across pools. A real restriction.
- **A long absence that itself says something.** An absence pushes only with the standing leaning. She has no "he is not here" unless the operator lets that mark in. Form, because these recordings could only fill it falsely.
- **One speed per pool.** Two quantities in one pool cannot fade at different rates.
- **One law for both people.** The rows cannot follow different laws. This is Principle 3.

No longer fixed, compared with FA5: equal influence, support for whatever is held, the speed band, the random push, and "nothing leans when alone".

A condition that gives way is not a need that was met. Principle 6 is not served here; that is FB2's part.

## 6. How it differs

- **Attention** compares with stored moments and answers at once. This stores none and cannot recall one. It uses attention's normaliser on its own state, over time.
- **State-space models** are linear in the state: at a steady, fading input all pasts end alike. Here several stay apart, or follow one another.
- **Memory networks** address and write slots. There are none here.
- **Gated cells and continuous-time recurrent networks** are the honest parent. In log shares, line (2) *is* a leaky recurrent network with an input-set speed and a softmax for its nonlinearity. **It can represent nothing that a large enough gated network cannot.** What it adds is that its matrix can be read: which places are certain (3.2), whether any can exist (3.1), and how near one is to giving way (3.3).
- **FA5.** Shorter; same energy; different movement; mutual influence no longer imposed. Lost: conversion between neighbours, so there is no order among a pool's quantities.
- **FA2.** Same movement, but entropy replaces the reseeding rate, and holding no longer weakens as one over the number of kinds.

**Close relatives.** The movement is known in game theory as smooth, or Boltzmann, Q-learning: replicator dynamics with an entropy term. Leonardos and others proved that it converges in zero-sum games, which is the case S = 0 of 3.1. Hofbauer and Sandholm did related work for "stable games". That asymmetric couplings carry a network from pattern to pattern goes back to Sompolinsky and Kanter and to Kleinfeld (1986); they set the couplings by hand and add slow connections. Splitting a trained recurrent matrix into symmetric and skew parts is also known (Lipschitz and antisymmetric recurrent networks).

**What I believe is new,** after a short search: this movement as a *trained* state driven by two people; the certificate of 3.2 for any matrix, any changing input within a bound and any cutting of time; and the two-sided answer for the ring. The mathematics is a small step from known results. The gain is mostly clarity.

## 7. Open

1. Will people's behaviour reward strength over slowness at all (§4)? This is the main doubt.
2. The impossibility bound is proved for a ring of three. For a general W there is a wide gap between "certainly held" and "certainly not".
3. With several pools pushing each other, p is a worst case and may be far too cautious.
4. How regular a succession is under changing input, and whether many overlapping ones form.

## Sources

Found by web search; I read only search extracts, no full papers. The proofs above do not depend on them.
- Leonardos, Piliouras and Spendlove 2021, NeurIPS, "Exploration-Exploitation in Multi-Agent Competition"; [arXiv 2012.03083](https://arxiv.org/pdf/2012.03083) on smooth Q-learning.
- Hofbauer and Sandholm, ["Stable games and their dynamics"](https://users.ssc.wisc.edu/~whs/research/sg.pdf).
- Sompolinsky and Kanter 1986, Phys. Rev. Lett. 57:2861, ["Temporal association in asymmetric neural networks"](https://cris.huji.ac.il/en/publications/temporal-association-in-asymmetric-neural-networks/); [Kleinfeld 1986, PNAS](https://pmc.ncbi.nlm.nih.gov/articles/PMC279945).
- From memory, not looked up: Lipschitz RNN (Erichson and others), AntisymmetricRNN (Chang and others), the Potts transition, Pinsker's inequality, Poincaré–Bendixson.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
