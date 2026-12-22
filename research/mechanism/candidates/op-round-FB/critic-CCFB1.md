# CCFB1: depth and originality, round FB

Critic CCFB1, 2026-12-22. I checked each central claim by hand. Each one is marked **true**, **true if** (with the condition named) or **false**. I did all the algebra myself and ran nothing.

## 1. Count

| Design | Equations | Honest assignments | Against FA5 (4: K, m, c, read) |
|---|---|---|---|
| FB1 hold and hand over | 3 | 4 (m, c, ρ, read) | same count, shorter lines |
| FB3 until its course has run | 3 | 6 (m, K, c, f, r, read), plus the named map χ | longer by 2 |
| FB4 portrait and condition | 3 | 7 (e, m, L, c, P, N, read) | longer by 3 |
| FB5 two people, one law | 3 | 6 (K, m, u, c, a, read) | longer by 2 |
| FB6 memory of what mattered | 3 | 6, or 7 if m is counted apart from L (k̄, r, m, c, M, read) | longer by 2 to 3 |

All five designs report their own counts honestly.

## 2. The designs

### FB1: hold and hand over

**Strongest form.** FB1 has one free influence matrix W and FA2's movement: growth in proportion to size, with an entropy term. Its step is a geometric average in log space, c_t = softmax(e^{−ρ}log c + (1−e^{−ρ})m). Around any resting state, the skew part R of W drops out of the rate at which the divergence shrinks. A margin read from W then certifies a held condition for any influence, any input within a bound and any cutting of time.

**Claim checks.**
- **R cancels from the holding law: true if** the flow runs with steady input and every pool has ρ > 0. I redid the proof. The flow is ċ = ρc⊙(g − c·g) with g = m − log c. Then d/dt KL(c*‖c) = ρ(c − c*)·g. Subtracting g(c*), which is constant within each pool, gives eᵀWe − e·(log c − log c*), and eᵀRe = 0.
  - *Corollary 1 is true:* if F_S is strictly convex on a convex region, that region has at most one resting state, and it is stable.
  - *Corollary 2 is true:* if λ_max(S) < 2, the past is forgotten. Two Pinsker bounds give e·(log c − log c*) ≥ ‖e‖₁², and ‖e‖₁² ≥ 2|e|² when e sums to zero.
  - **The slogan is false as worded.** "R never loosens her hold on a place, it only moves the place" holds only where F_S is convex. Elsewhere R can loosen a hold, as the ring shows. It can also *create* one. Take a pool of three at the even split with S having eigenvalues 4 and 0 on the plane of differences. The Jacobian there is (1/3)(S − 3I + R), and R acts as a rotation scaled by √3·r. Its trace is −2 and its determinant is (1)(−3) + 3r². The even split is a saddle of F when r = 0 and a stable rest when r > 1. Outside convex regions, one-way influence can therefore hold a state that the mutual part alone cannot.
- **The margin certificate: true if** the bound p covers every push in every step: from inputs, from constants and from other pools. Other pools' pushes are bounded because states lie on the simplex, so p can be read from W and B alone. With that condition the proof is exact:
  - Σ_k(W_jk − W_ik)c_k ≥ (W_jj − W_ij) − V·(rivals' share).
  - The rivals' share is at most 1/(V+1) < 1/V.
  - Line (2) makes the new lead a convex mix of the old lead and m_j − m_i, so the bound holds for any ρ ≥ 0 and any cutting.
  - The uniqueness addendum is true. The region {c_j ≥ e^a c_i} is cut out by linear constraints, so it is convex. I checked that the identity eᵀWe = Σ e_i e_k[(W_jj − W_ij) − (W_jk − W_ik)] has exactly the form that defines V.
- **The ring of three.**
  - *"Held if r ≤ w − ln(3w) − 1": true if* w ≥ 2/3. That is needed so the lead over the predecessor is also helped: m_j − m_k = w(c_j − c_k) + r(c_j + c_k − 2c_{j+1}) ≥ 0 once e^{−a} ≤ 1/2. The general certificate of 3.2 would give only ln(4w), because V = 2w (the i = k terms). FB1 rightly uses a direct proof here.
  - *"Impossible if r ≥ w": true if* there is no input push and S is exactly w on differences. Two vectors whose entries come in the same order lie in the same 60° chamber of the A₂ plane, so tan θ = √3r/w < √3.
  - *"Never at rest for r ≥ w > 3": true for the flow.* The eigenvalues at the even split are ρ((w ± i√3r)/3 − 1). The log state is bounded because u̇ = ρ(m − u). Poincaré–Bendixson then applies.
  - *Numbers:* I recomputed w tanh(y/2) − y ≤ 6.057 at w = 10, the guarantee 5.60, the passage time π/(ρ√(0.447η)) = 4.70/(ρ√η), and the Potts band 3.56–5 (the minimum is 3.564 near x ≈ 0.66). Two-leader states need w ≥ 4.85, so below 3.56 there is indeed one rest. All true.
  - *"A proof of succession for a movement of FA5's kind": false.* It is FA2's movement. Repair: change one word.
- **Absence row "S has no eigenvalue below −2": true.** Line (2) is the minimiser of −m·x + H(x) + τKL(x‖c_old), and relative strong convexity gives F(c′) − F(c) ≤ −(1+τ)KL(c‖c′) − ½ΔᵀSΔ. FB1's form, which drops the τ terms, is weaker but correct.

**Objections and repairs.**
1. *The slogan.* Repair: state 3.1 for F_S-convex regions only, and add the finding above as a fourth outcome: a condition held by rotation. 0 tokens.
2. *The "one-way part" is not R.* FB5's result (checked below) generalises 3.1. Weight each pool's divergence by any positive d_p: d/dt Σ d_p KL_p/ρ_p = −Σ d_p e_p·(log c − log c*)_p + eᵀ(DW)e. What cancels is the skew part of DW, for *any* positive per-pool D. So influence unequal only in size does no work against holding either. The certificate should use the best D. Repair: one sentence, no new line.
3. *There is no slow, pair-specific part.* With W shared by all pairs, nothing in FB1 is learned about *this* man except through c. This is a limit, not an error, and the join in §4 does not repair it either.

**Originality.** By its own account FB1 is a logit-space leaky RNN with an input-set speed: it adds no representational power over a gated RNN. Its movement is Sato and Crutchfield's coupled replicator dynamics with Boltzmann exploration. Their rock-paper-scissors case is FB1's ring, and they found limit cycles there too. FB1 cites Leonardos and colleagues but not Sato and Crutchfield. The new parts are the certificate and the two-sided ring bounds for a *trained* state. **Ruling: in.**

### FB3: until its course has run

**Strongest form.** FB3 keeps FA5's fast step and adds a slow trace f of what is held. The trace tilts the energy. It runs on a course clock r = [Uχ]₊, which can be exactly zero. A held condition then lasts a bounded amount of *course time* and ends at the fold of its own well.

**Claim checks.**
- **T1: true.** With f frozen, −Ψ(f − 1/5) is a constant tilt. FA5's R2 needs only that the step is a Markov step towards softmax(m) with detailed balance, plus the Gram sign. I rechecked: F(c′) − F(c) = KL(c′‖π) − KL(c‖π) − ½|GΔ|².
- **T2: true if** the input is steady over the stretch. That covers absence, and hidden stretches with ξ = 0. The sentence "the same holds for any stretch of time, with someone there or not" is **false** with changing input, because the well itself moves. Repair: claim T2 for steady input, or replace R3 with FB1's margin certificate. That certificate survives changing input within p, and the trace's own push is bounded by ‖Ψ‖ because f ∈ [0, 1].
- **T3: true if** the pool has two quantities, the speeds in the pool are equal, and conversion is fast against the course, so c stays on its branch.
  - The rest equation is y = tanh(Jy − θ).
  - I rederived y_c = √(1 − 1/J) and θ_c = 0.533 at J = 2, the leading term θ_c ≈ (2/3)ε^{3/2}, the threshold ψ > 2θ_c/y_c = 1.51, and the monotonicity argument, which uses ψ > 0 and Y decreasing on the upper branch.
  - The stay bounds follow from y ∈ [y_c, 1] in dd/dτ = y − d. Both are exact.
- **T4: true if** the pool has two quantities and a single slow rest. The equilibrium x = u/(a + b) is right. det = r(a + b) and trace = −(a + r) are right. "Oscillates" needs Poincaré–Bendixson. In the reduced pair (y, d) it applies, because b > −a is the same condition as J − ψ/2 < 1, which is also the condition for the slow rest to be unique. With more than one pool this is only linear instability.

**Objections and repairs.**
1. T2 as worded: see above. 0 tokens.
2. *Originality against latching.* With constant r, line (2) is an adaptive Potts unit, and T3 is the two-state latching boundary, as FB3 says. Short-term synaptic depression produces the same itinerancy (Pantić, Torres and Kappen; Chen and Miller 2020). The **new** part is the clock: content-gated, exactly zero on an open set, so a stay is measured in an operational time. The nearest statistical relative is the explicit-duration semi-Markov model, which has learned dwell distributions but no defended state. FB3 gets the rising hazard from dynamics, with no duration table. Repair: cite both.
3. *f follows c exactly.* This is form, and FB3 says so. A trace of the input cannot tire a condition. Keep it, labelled as form.

**Ruling: in.** It is deeper than it claims: it turns "how long" into "how much of what".

### FB4: portrait and condition

**Strongest form.** One mismatch e moves a multistable condition c fast and a linear map P (how he answers her) ever more slowly, at rate 1/(N₀ + N). With U = 0 both descend one energy. In long steady company, P absorbs exactly what c cannot hold by itself. Holding and separating "today" from "always" are therefore one ability.

**Claim checks.**
- **The single energy: true if** U = 0, the input (ξ, z) is steady, and the steps in company are small.
  - −∂F/∂c = Wᵀe + GᵀGc̃ (less log c) is the pull.
  - −∂F/∂P = ezᵀ is the write.
  - The continuous flows give dF/dt ≤ 0. The step on P is explicit, so long company steps are not covered. With v = 0, e = 0 and FA5's R2/R3 apply exactly.
- **What stays out of the portrait: true if** U = 0, and with "steady" taken literally.
  - Minimising over q = Pz gives q = ξ − Wc̃ and leaves F₀(c).
  - The joint Hessian's Schur complement is H″ − GᵀG, so strict minima correspond exactly.
  - Σ 1/N diverges, so P does arrive, but only algebraically, like N₀/(N₀ + N).
  - The theorem gives the *set* of resting pairs. Which pair is reached depends on the path, and FB4's open point 3 admits this.
  - Under fluctuating company, P absorbs the time average of ξ − Wc̃. A condition held half the time is half written in.
- **The six stable states at GᵀG = 4I: true.** The rest equation is ln(4s/(1−s)) = 5s − 1, and I checked s ≈ 0.37 and 0.885. At s = 0.885 the curvature along "leader against the rest" is 1.13 + ¼·4·34.8 ≈ 9.8 > 4·1.25, so it is stable. At s = 0.37 it is 2.70 + 1.59 = 4.29 < 5, a saddle. States with several leaders need w ≥ 4.85, so there are none at w = 4. This is the same Potts first-order band as FB1's 3.4.
- **The best trust constant N₀ = TD/V: true if** all meetings have equal length T and the portrait starts at the population mean. The operation weights each meeting by mT/(N₀ + mT), and the best linear guess weights by m/(m + D/V). The two agree for all m exactly at N₀ = TD/V, leaving error VD/(mV + D). I checked both examples (½ and ⅕). With unequal meetings, weighting by the second is not best, because D is a per-meeting variance, and no single N₀ is best. **This is Bühlmann's credibility factor** Z = n/(n + k), with k = within-variance over between-variance. It is a known result and should be cited as such.

**Objections and repairs.**
1. *U ≠ 0 loses the energy.* Repair, 0 assignments: write P with (e + Uᵀc̃)zᵀ in place of ezᵀ. Then F_U = H + ½|e|² − ½|Gc̃|² − c̃ᵀU(Pz) gives exactly line (1)'s m, with the matching write. Minimising over q gives the condition energy F₀^U = H − c̃·Uξ − ½c̃ᵀ(GᵀG + UUᵀ − UW − WᵀUᵀ)c̃. In words: what is usual in him moves her through a push and changes her strength. Result B then holds with F₀^U in place of F₀.
2. *Meetings against seconds.* Under unequal lengths, N₀ is a compromise. Name this as form.
3. *Originality.* The whole is predictive coding in the Rao and Ballard sense: fast inference and slow learning on one energy. Here the latent prior is multistable (Potts) and the learning rate is Robbins–Monro. Other close relatives are Hinton and Plaut's fast and slow weights, the two-rate motor model, and Bühlmann credibility. **Result B is new as far as I can find:** the multistability of the latent decides what is explained away and what is written into the weights. It also gives a second, independent reason for training to reward strength.

**Ruling: in.**

### FB5: two people, one law

**Strongest form.** FB5 has two rows under one law, coupled by a slow, pair-specific gain vector a. Influence that is unequal only in size leaves an energy, and only influence opposed in direction (the angle) can unsettle a pair. A product a∘a• > 0 lowers the threshold for holding, giving conditions that exist only between two people.

**Claim checks.**
- **Unequal in size still has an energy: true if** A^∘ = α∘S and A^• = α•Sᵀ with α∘α• > 0, the input and a are steady, and √(α∘α•)‖S‖ ≤ 1 for steps of any length (small steps need no size limit). I redid the whole computation. Each row's gradient is (1/α_r)(log c^r + 1 − m^r), and ΔF = Σ(1/α_r)[KL change] − E with E = ½Σ|v^r|²/α_r + v∘·Sv•. The bound on E is right.
  - **But under one law it is non-generic.** Both rows use A^r = P diag(a^r)Qᵀ. The energy needs P diag(a∘)Qᵀ ∝ Q diag(a•)Pᵀ, which holds only for symmetric channels (Q = P up to signs and scales) with a∘ = ℓa•, ℓ > 0. More importantly, the angle θ between A∘ and A•ᵀ is set largely by PᵀQ, which is part of the *law*, and only partly by a. If the columns of P and Q are orthogonal, θ = 90° for every pair. So "what the angle says about a pair" is **true only if** Q = P. Repair: tie Q = P, so each channel couples a pattern to itself. Then lean and angle are those of the two 8-vectors a∘ and a•, fully the pair's. This costs cross-pattern influence, which a second, untied channel set could restore.
- **"This corrects round FA's join": true, as a correction of what the parts mean, not of the form.** Write the joint matrix as W = [[GᵀG, α∘X], [α•Xᵀ, GᵀG]]. Its skew part, ½(α∘ − α•)[[0, X], [−Xᵀ, 0]], is non-zero, yet an energy exists, because DW is symmetric for D = diag(1/α∘, 1/α•). The right line between holding and ending is not "symmetric against skew". It is "symmetrisable by a positive per-row (or per-pool) diagonal against not", which is Parter and Youngs' diagonal similarity as used for Cohen–Grossberg energies. It also corrects FA5's own sentence that an energy forces equal influence both ways. The FA join's free skew part could already represent the case; it only misread it.
- **4.2 (pair-only conditions, four arrangements, roles): true.** The pattern is the slowest mode of a five-node path. The growth rates κ(σ − 1 ± σ√(a∘a•)) are right, and the existence argument by boxes is right.
- **4.3 (opposition prevents rest): true if** there is one pattern, no input, and σ just above 1. I checked M(z) < z/2 = M′(0)z term by term: 2p²/(2n+1) < 1 for n ≥ 1, with p² = 0.905. The quadrant argument and the determinant κ²[(σ−1)² + σ²|a∘a•|] are right.
- **4.4 (lean drops out): true.** In the Frobenius norm, ‖N‖ = tie·sin(θ/2), and the extra term v∘·Nu• − u∘·Nv• is first order, so N does real work.

**Objections and repairs.** (1) Tie Q = P, as above. (2) The "influence model" of the Pentland line and the actor–partner interdependence model, where actor and partner effects play the part of the lean, are the statistical relatives. FB5 should say that a is a dynamical, signed version of the partner effect. **Ruling: in.**

### FB6: memory of what mattered

**Strongest form.** FB6 writes nothing but her own change, Δclr c, under a short key trace. Below the bound the memory is the iterated integral ∫k̄⊗d(clr c). A moment's weight is her susceptibility: weak when she is firmly held, of order one when the moment tips her. One sign ρ moves the memory between a record, habituation (Rescorla–Wagner on her change) and sensitisation.

**Claim checks.**
- **"Only net change is kept": true if** the key is constant over the stretch and M is below its bound. In general the write is ∫k̄⊗dc, which by parts is k̄c|ₑₙ𝒹 − ∫c⊗dk̄. Since the key is a trace of the same ξ that moves c, that second term (a signed area between context and change) is generally non-zero. FB6's own result C depends on it: a moment that moved her and let her go writes χ(1 − e^{−aT})/(1 + aτ)·p, not zero, because the key faded while she returned. Repair: say "net change within a constant context; otherwise the area between context and change". That is the more interesting statement.
- **C: true if** the response is linear, along one direction, with a short trace. I recomputed the return integral, −z₁aτ/(1 + aτ). The deep and near-pass limits are b/(a²τ) (needing aτ ≫ 1) and bT.
- **"Differs from surprise-gated memory only on a multistable state": false as worded.** D proves the collapse only for updates linear in the innovation with a fixed or input-chosen gain. FB6 differs wherever the gain depends on *what she holds*. That is already true on a monostable but nonlinear state: the softmax susceptibility c_i(1 − c_i) falls near the simplex edge with λ < 2. Multistability is what makes the ratio *unbounded*, near a pass. Repair: "differs wherever the gain depends on the state; without bound only on a multistable state".
- **E: true.** μ_{n+1} = (1 + ηwρ_v)μ_n + ηwu. The ρ < 0 region is the Rescorla–Wagner rule applied to her change.
- **The "second way of holding" diagnostic, 5ρη|k₀|²: true.** Near the even split, clr c ≈ 5c̃. This is Hebbian attractor formation by fast weights, and it could be a feature: conditions *born* from lived change.

**Originality.** The write is differential Hebbian learning (Kosko, Klopf, ISO learning), and FB6 says so. The key trace is an eligibility trace, so line (2) is a three-factor rule whose third factor is her own change. New are C (weight equals susceptibility) and E (one sign spanning record, Rescorla–Wagner and sensitisation). **Ruling: in.**

## 3. Most promising and boldest

- **Most promising: FB1.** It has the fewest assignments, no imposed symmetry, and exact certificates that read holding off the weights for any cutting of time. As §4 shows, it absorbs FB3, FB5 and FB6 without losing their results.
- **Boldest: FB4.** Its result B says something about minds as well as about this operation. A state that cannot hold turns every lasting mood of the other person into his character, so holding and knowing someone are one ability. The claim is falsifiable from trained weights.

## 4. The best join: FB1's movement, FB3's course, FB5's reading

$$
\textbf{(1)}\quad m_t=B\xi_t+W c_{t-1}-\Psi f_{t-1}
$$

$$
\textbf{(2)}\quad c_t=\mathrm{softmax}\big(e^{-\rho_t}\log c_{t-1}+(1-e^{-\rho_t})m_t\big),\ \ \rho_t=\Delta t_t(U\chi_t)^2,\ \ f_t=f_{t-1}+(1-e^{-\Delta t_t r_t})(c_t-f_{t-1}),\ \ r_t=[V\chi_t]_+
$$

$$
\textbf{(3)}\quad p(Y_{t,h})=D(c_t,\xi_t,h,\eta)
$$

Here χ_t = χ(ξ_t, ω_t, c_{t−1}, f_{t−1}) is a named map. The assignments are m, c, ρ, f, r and the read: **six**, seven if χ is counted. W is free. FB5's two rows are W's two blocks, read with the best positive per-pool D.

**What carries over to FB1's form.**
- **FB3: yes, and it gains.** Both movements rest where c = softmax(m(c)), so T3's branches, fold and stay bounds are unchanged. T2 improves. The trace's push is at most ‖Ψ‖, because f ∈ [0, 1], so FB1's margin certificate with p including it gives exact waiting even under *changing* input within p. FB3 could promise this only for steady input. Lost: T1's energy at every step when W is not symmetric. It survives inside the certified regions.
  - Conditions can now end in two learned ways. R ends one by moving the place until it vanishes, with stays near the limit growing as η^{−1/2}. Ψ ends one by spending, with a rising hazard in course time. Training chooses.
- **FB5: yes, and it sharpens FB1.** FB1's cancellation holds for the skew part of DW, for any positive per-pool D, so a lean is harmless and only the angle does work. FB5's slow pair gain a is lost. Restoring it adds one assignment.
- **FB4: only for symmetric W.** With R = 0, FB1's flow descends F, since dF/dt = −Σρ·Var_c(∇F) ≤ 0, and result B is a statement about minima, so it carries. With R ≠ 0 there is no energy and B is lost. The portrait could then soak up rotation. Joining it costs three more assignments.
- **FB6: yes, and it simplifies.** In FB1's form, Δ log c = (1 − e^{−ρ})(m − log c), centred: the write is the step's own increment. Speed zero writes nothing, and susceptibility is ρ·(1 − local strength). It costs two assignments (key trace, write), which would put the join at eight.

## 5. Ideas for round FC (operations only)

**Six designers.**
1. *Conditions held by rotation.* A one-way part that stabilises a saddle of F (the pool-of-three example in §2). What do they look like, do they survive cutting, and can training find them?
2. *Holding up to a metric.* Write W = D⁻¹(S + R) with a learned positive per-pool D. Find the best certificate over D, and what D means (who yields to whom).
3. *Course time in FB1's form.* Fold and stay bounds for five quantities and overlapping patterns, and the two routes to an ending side by side.
4. *A portrait of the pair.* FB4's slow P, extended so that the tie, lean and angle (FB5) are part of what is slowly learned about him, using the U-energy repair.
5. *Conditions born from lived change.* FB6's write on FB1's log state, where the "second way of holding" is how new places form. Can it be bounded so that it never freezes?
6. *Shapes of stays.* Which dwell-time distributions each operation can represent (fold passage, course time, rotation), set against explicit-duration models. Start from a new field, for example renewal theory.

**Two designers and one critic.**
1. The join of §4, deepened: the certificate with the trace and the best D, and the five-quantity fold.
2. FB4 against FB1's form with R ≠ 0: does a non-gradient condition still keep the portrait clean? The critic checks by hand.

**Operator switch.** Every one of these designs leaves the speed in a real absence to the operator's `own.time`. Nothing here decides it.

## 6. What I read and did not read

- **Read in full:** the critics' common instructions; the round FB brief; both operator decisions in problem-core-operation.md; Report 152; FA5; FB1, FB3, FB4, FB5 and FB6.
- **Read in part:** brief.md (Goal, Principles and the start of the foundations section); FA2 (its first three sections).
- **Not read:** the three FA critiques, which I only glimpsed; research/seamless-interaction.md; any paper in full. I read only web abstracts and search excerpts for:
  - Treves and colleagues on latching;
  - Chen and Miller, and Pantić and colleagues, on synaptic depression;
  - Sato and Crutchfield;
  - Kosko and Porr and Wörgötter;
  - Cohen–Grossberg with diagonal symmetrisation (Parter and Youngs);
  - the actor–partner interdependence model;
  - Hinton and Plaut;
  - Yu's review of semi-Markov models.
- **From memory, not checked:** Bühlmann credibility, Rao and Ballard predictive coding, Rescorla–Wagner, eligibility traces, the Potts first-order transition.

Sources: [Russo, Treves et al., latching](https://ar5iv.arxiv.org/html/1203.1067); [Chen and Miller 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7486362); [Pantić et al.](https://www.mbfys.ru.nl/staff/stan/pantic.pdf); [Sato and Crutchfield](https://arxiv.org/abs/nlin/0204057); [Kosko, differential Hebbian](https://sipi.usc.edu/~kosko/DifferentialHebbian.pdf); [Cohen and Grossberg 1983](https://maxim.ece.illinois.edu/teaching/fall20/final/Cohen83.pdf); [actor–partner interdependence model](https://en.wikipedia.org/wiki/Actor%E2%80%93partner_interdependence_model); [Hinton and Plaut 1987](https://www.cnbc.cmu.edu/~plaut/papers/abstracts/HintonPlaut87CogSciConf.fastWeights.html); [Yu, hidden semi-Markov models](https://www.cs.ubc.ca/~murphyk/Teaching/CS540-Spring10/projects/Yu-hsmm09.pdf).

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
