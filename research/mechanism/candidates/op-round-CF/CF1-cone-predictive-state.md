# CF1: The cone predictive state. Her state is what she expects to observe if she acts, held in a learned cone and updated by observation-selected operators indexed by her command

Designer CF1, round CF (core operation; widening slot), 2026-12-14. Slot (00-brief.md, CF1 row): *new field: predictive state representations and observable operator models. State as action-conditioned predictions of what she will next observe, with no latent causes, so her act is causal by construction. The operation as one update of a predictive state; how needs enter; how it learns online; what it can represent that a latent-cause filter cannot, and the reverse.*

**Binding sources read.** 00-brief.md of round CF; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §1–3 with the 2026-12-01 annotations; the summary and Report 81 in report.md; CE1 (§§0–4.8) and CE6 (§§0–3) of round CE; critic-CCE1.md, critic-CCE2.md and critic-CCE3.md (summaries, the CE1 and CE6 sections, the cross-cutting seams, the slot tables).

**Primary sources for the field** (§13 says which were confirmed by search this round and which come from prior reading): Littman, Sutton and Singh 2001 (PSRs); Jaeger 2000 (OOMs; the probability clock); Singh, James and Rudary 2004 (the system-dynamics matrix); Hsu, Kakade and Zhang 2012 (spectral HMM learning, the observable representation); Rosencrantz, Gordon and Thrun 2004 and Boots, Siddiqi and Gordon 2011 (transformed PSRs; closing the learning–planning loop); Boots, Gretton and Gordon 2013 (Hilbert-space embedded PSRs); Hefny, Downey and Gordon 2015 (two-stage instrumental regression); Downey, Hefny, Boots, Gordon and Li 2017 (PSRNNs, bilinear updates); Hefny et al. 2018 (recurrent predictive state policy networks); Bowling, McCracken, James, Neufeld and Wilkinson 2006 (learning PSRs from non-blind policies); Zhao and Jaeger 2010 (norm-observable OOMs, the negative-probability problem); Thon and Jaeger 2015 (multiplicity automata, OOMs and PSRs unified); Rudary, Singh and Wingate 2005 (predictive linear-Gaussian models); Sutton and Tanner 2004 (TD networks) and Sutton et al. 2011 (Horde, general value functions); James, Singh and Littman 2004 (planning with PSRs). From outside the field, used as tools: Birkhoff 1957 and Bushell 1973 (contraction of positive maps in Hilbert's projective metric); Loewy and Schneider 1975 (operators that preserve the ice-cream cone); Krein–Rutman; Robinson 1988 and Nie and Wager 2021 (residualised treatment in partially linear models); VanderWeele, Vansteelandt and Robins 2014 (interventional analogues of direct effects).

**No validation was run.** No simulation, scripted partner, gate or benchmark. Five identity checks K1–K5 (§12) are in /tmp/claude-0/cf1/checks.py. Each checks one equation.

**Independence.** I read no other round-CF design.

---

## 0. The operation in one paragraph

Her state is not a belief about causes. It is a point q_t in a learned convex cone 𝒦 ⊂ R^d, read in learned coordinates as **what she expects to observe next and over the next few ticks, if she issues a given command**. Nothing in it names a cause, and nothing in it is hidden: every coordinate is a prediction about features of the world she will receive. One tick is one map:

  q_{t+1} = Σ_k κ_k(o_{t+1}) T_k(u_t) q_t / Σ_k κ_k(o_{t+1}) σᵀT_k(u_t) q_t.   (Q)

- o_{t+1} is what the world returned (his face and voice features, her own body, timing, a state-free appraisal of his words). Her own face, voice and words are never in o.
- u_t is her command. It indexes the operators; it is never conditioned on.
- κ_k are K density kernels over observations (a learned perceptual dictionary); T_k(u) are cone-preserving operators, affine in a lift of her command; σ is the evaluation functional.

The same map read in another order is **softmax attention with a predicted prior** (Prop. 1): the observation is the query, the kernels' centres are the keys, the logit of key k is its fit plus the log of the state's own prediction that key k comes next, and the value of key k is the current state carried by T_k(u). All reads are linear functionals of q, or of a resolvent applied to q. The act is her habit tilted by the expected need cost read from the interventional resolvent of the same operators, which is risk-neutral without being asked to be (Prop. 4). The operators are learned online by regressions on the predictive features, with **her own act's noise as the instrument** for what her command does (Prop. 6). Because every operator maps the cone strictly inside itself, the filter forgets its starting point at a learned rate in Hilbert's projective metric, for every observation and every command, which gives a stability statement across ticks for the closed loop of act and filter (Prop. 2).

---

## 1. What the slot asks, and where each answer is

| Slot item (00-brief.md, CCE2 §12) | Answer | Where |
|---|---|---|
| state as action-conditioned predictions, no latent causes | q_t in transformed-PSR coordinates, predictions of future features under a fixed blind reference command law | §2, §3 |
| the operation as one update of a predictive state | (Q), with gaps by uniformisation of the same operators | §3.1–3.2 |
| how needs enter | as observations (her body is observed, so it selects operators jointly with his features) and as the act's cost read (Ω_t only there) | §3.4, Prop. 4 |
| how it learns online | two-stage instrumental regression on running moments; command effects from the act's own residual; matrix-normal precisions; cone projection | §4 |
| what it represents that a latent-cause filter cannot, and the reverse | rank versus positive rank; the probability clock; identity and provenance are not predictive properties | Prop. 7, §8 |
| satiation and the cut with no latent | satiation is exact; the cut is native and the echo impossible | Props. 4, 5 |
| need-conditioned queries over futures | the act's cost read is a general value function of the state; perception is need-conditioned through the joint keys | §3.4, Prop. 1(c) |
| a weighted-automaton form related to linear attention | (Q) unnormalised is a weighted automaton; linear attention, DeltaNet and Mamba are automata with restricted operators | Prop. 1, §7 |
| CE's open items | stability across ticks (Prop. 2); `seek.forecast` (Prop. 8); her own words (§3.3); curiosity and replay (§9, placed, not solved) | — |

---

## 2. Objects

**Observation.** o_t ∈ 𝒪 = R^{d_o} with an availability mask m_t ∈ {0,1}^{d_o}. Blocks: his face and voice features x^p; her body b (the innate body variables, Principle 6); timing; and an **appraisal channel** a_t: features of a Claude pass over his words and the shared transcript that does not receive her state (CCE3 §7.5's repair; this design needs it, see §3.3). Her own efference (face, voice, timing commands), the features of her own words, and her own voice heard back through the microphone are **not** in 𝒪.

**Command.** u_t ∈ Y ⊂ R^{n_a}, a compact box (the face's and voice's innate limits) times the feature box of her words. An **affine lift** ψ(u) = (1, U_θ u) ∈ R^{1+d_u}, d_u ≈ 8. Affine is a structural choice (§10): it makes ψ(Y) a polytope, so a constraint that is linear in ψ holds on all of Y once it holds at the polytope's vertices.

**State.** q_t ∈ 𝒦_α ⊂ 𝒦 ⊂ R^d, d ≈ 256, where
- 𝒦 = {x : x_0 ≥ ‖x_{1:}‖} is the Lorentz (second-order, "ice-cream") cone in learned coordinates;
- 𝒦_α = {x : x_0 ≥ α‖x_{1:}‖}, α > 1 learned, is the cone every operator must map into;
- σ = e_0, so σᵀq = q_0, and the state is held normalised, q_0 = 1. Its cross-section is the ball ‖q_{1:}‖ ≤ 1 (and ≤ 1/α after any tick).

**What a coordinate means.** Fix a blind reference law ρ on command windows (commands drawn independently of observations; a hyperparameter of learning). Let ϕ(o_{t+1:t+w}) ∈ R^{d_f} be features of the next w ticks (w ≈ 5). Then

  q_t = V E_ρ[ϕ(o_{t+1:t+w}) | h_t],   (S)

with V ∈ R^{d×d_f} a learned projection (the transformed-PSR coordinates of Rosencrantz et al. and Boots et al.). The predictions under any other command sequence are computed from q_t by the operators, so q_t is sufficient for every interventional future of the model. That is the PSR property: the state is a set of predictions, and a sufficient statistic of the history for all of them.

**Perceptual dictionary.** K kernels κ_k(o) = 𝒩(o_{m}; μ_{k,m}, Λ_{o,m}^{−1}), Gaussian densities on the available coordinates (masked coordinates integrated out, so κ_k stays a density on what is seen). K ≈ 512. The centres μ_k span all blocks jointly: one key holds a pattern of his features *and* of her body at once.

**Operators.** For each kernel k,

  T_k(u) = Σ_{j=0}^{d_u} ψ_j(u) T_k^j,  T_k^j ∈ R^{d×d},   (T)

with two constraints:
- **(C-norm)** σᵀ Σ_k T_k^0 = σᵀ and σᵀ Σ_k T_k^j = 0 for j ≥ 1. So Σ_k σᵀT_k(u)q = σᵀq for every u: the kernel weights σᵀT_k(u)q are a probability vector whenever they are nonnegative.
- **(C-cone)** T_k(ψ) 𝒦 ⊆ 𝒦_α for every k and every vertex ψ of ψ(Y), hence (by linearity in ψ and convexity of 𝒦_α) for every u ∈ Y.

The **averaged operator** T̄(u) = Σ_k T_k(u) is the law of the next state when the observation is not seen (all channels masked); by (C-norm) and (C-cone), σᵀT̄(u) = σᵀ and T̄(u)𝒦 ⊆ 𝒦_α.

**Habit kernels.** M kernels on commands, 𝒩(u; a_m, Σ_m), and M functionals e_m ∈ 𝒦* (the dual cone) with Σ_m e_m = σ. Her habit is

  π_hab(u | q) = Σ_m 𝒩(u; a_m, Σ_m) e_mᵀq,   (H)

linear in q. For the self-read only (§3.5), each e_m is the marginal of an operator P_m with σᵀP_m = e_mᵀ and P_m𝒦 ⊆ 𝒦.

**Parameter posteriors.** Every operator block (T_k^j, V, the habit weights) is held as a matrix-normal posterior: a mean and a row precision built from regressor energy (§4). These are the only uncertainties held; the state itself carries none apart from what it predicts.

---

## 3. The operation

### 3.1 One tick (t → t + 1, 0.1 s)

**Update (Q).** With r_k = κ_k(o_{t+1}) σᵀT_k(u_t)q_t / Σ_l κ_l(o_{t+1}) σᵀT_l(u_t)q_t,

  q_{t+1} = Σ_k r_k · T_k(u_t)q_t / σᵀT_k(u_t)q_t.   (Q′)

(Q) and (Q′) are the same map (Prop. 1, K1). The denominator of (Q) is the predictive density of the tick, p(o_{t+1} | h_t, do(u_t)) = Σ_k κ_k(o_{t+1}) σᵀT_k(u_t)q_t, so −log of it is the tick's surprise, and it is the only quantity the outer objective needs (§4.5).

**Partial observation.** Masked coordinates are integrated out of every κ_k. A tick with everything masked gives r_k = σᵀT_k q, and (Q′) becomes q_{t+1} = T̄(u_t)q_t: the predict alone.

### 3.2 Gaps and off-time

Over a world interval Δ with no ticks, the state is carried by the **uniformised** averaged operator

  q(Δ) = exp((Δ_eff/h)(T̄(u_rest) − I)) q = Σ_n e^{−Δ_eff/h} ((Δ_eff/h)^n / n!) T̄(u_rest)^n q,   (G)

with Δ_eff = Δ_on + σ_off Δ_off (σ_off ∈ [0,1] innate, at `own.time`; Δ_off = 0 in session) and u_rest the command at rest (ψ = e_0 unless she emits). (G) is a Poisson mixture of powers of a cone-preserving, σ-preserving map, so it stays in 𝒦 and keeps q_0 = 1 for every real Δ_eff ≥ 0. No new learned object is introduced for time: the generator is (T̄ − I)/h, the operators' own average. As Δ_eff grows, q(Δ) tends to the **rest state** q*(u_rest), the Perron vector of T̄(u_rest) in 𝒦 (Prop. 3).

### 3.3 Her own words

Claude writes her words from a context that includes his words, which are world. CCE3 §7.5 shows that cutting her words also discards Claude's reading of him. Here the split is structural:
- the features of **her own words** are part of her command u (a lift block), so they index the operators and are never observed;
- the **appraisal channel** a_t (a pass that sees his words and the transcript but not her state, at the language layer's pace) is an observation block like his face. It is caused by the world and computed from nothing she holds.

Her words therefore regulate her state only through what they are learned to do (zero at birth, §4.3), and Claude's reading of him informs her state as evidence from the start. The cost is one extra state-free pass at Claude's pace, never on the fast loop.

### 3.4 Reads (never written)

Every read is a linear functional of q or of a resolvent applied to q.
- **Next-tick feature means.** For any feature f of o, with per-kernel moments f̄_k = ∫ f κ_k: E[f(o_{t+1}) | h_t, do(u)] = Σ_k f̄_k σᵀT_k(u)q_t. For the body, f = b and f = bbᵀ give the predicted mean and second moment in closed form (Gaussian kernels).
- **Horizon predictions.** Under a command held at u with exponential termination at rate λ_c and habit afterwards, the discounted occupation of future states at horizon rate s is

  ν_s(u) q = s [I + λ_c(sI − L_hab)^{−1}] (sI + λ_cI − L_u)^{−1} q,  L_u = (T̄(u) − I)/h,  L_hab = (T̄(ψ̄_hab) − I)/h,   (O)

  with ψ̄_hab = E_{π_hab(·|q_t)}[ψ(u)], frozen at the time of choosing. This is CE6's (O), now acting on a vector of predictions. σᵀν_s(u)q = σᵀq (K4: column sums 1), so it is a normalised occupation.
- **The cost read.** With Ω_t = diag g_k(|b_k − b*_k|/σ_k) (CE6's learned monotone need precisions, g(0) = 0) and per kernel ē_{k,t} = ½E_{κ_k}[(b − b*)ᵀΩ_t(b − b*)] (closed form), define the row ℓ_tᵀ = Σ_k ē_{k,t} σᵀT_k(ψ̄_hab). Then ℓ_tᵀx is the expected need cost of the next body read at predictive state x.
- **Valence, arousal and any other read-out** are learned linear or small nonlinear maps of q and of a few resolvents (several s). Nothing is named.

### 3.5 The act and the self-read

**Act.** The score of a held command u is

  𝒥_t(u) = Σ_k ℓ_{t,k}ᵀ ν_{s_k}(u) q_t,   (J)

one horizon rate s_k per body coordinate (CE6's calibrated rates), and her command is one draw from

  p*_t(u) ∝ π_hab(u | q_t) exp(−𝒥_t(u)/T_y),  T_y > 0,   (A)

projected onto Y. T_y is a structural positive temperature: it is what makes her own act's noise usable as an instrument (§4.3).

**Self-read of him.** A second predictive state q^o, propagated by **her own** operators with his face standing in her command slot and his face also taken as evidence through her habit:

  q^o_{t+1} ∝ Σ_k κ_k(o^{−p}_{t+1}) T_k(Ψ(x^p_t)) H(Ψ(x^p_t)) q^o_t,  H(u) = Σ_m 𝒩(u; a_m, Σ_m) P_m.   (R)

Ψ is the typing identity now, her inverse model at S4. o^{−p} is the observation without his face block. (R) asks: "for one who issues this face, by my operators, what comes next; and what does issuing this face reveal, by my habit". In her own filter H is never applied (Prop. 5); for him it is, because his face was caused by his state. Never written into q.

---

## 4. How it learns (online, by living; the outer loop)

All learning is regression on running moments of observed features. Nothing is fitted by back-propagation through her life, and nothing is fitted to a target that her own output computes.

### 4.1 Features of the history and of the future

- **Future features:** ϕ_t = ϕ(o_{t+1:t+w}), importance-weighted for the commands inside the window: ω_t = Π_{i=1}^{w−1} ρ(u_{t+i}) / p*_{t+i}(u_{t+i}), clipped at ω_max. This is the non-blind-policy correction Bowling et al. 2006 identify: the window's later commands depend on observations inside the window, and the weight restores the blind reference law ρ under which q is defined. She can compute it because she knows her own p*.
- **Extended features:** ξ_t = r(o_{t+1}) ⊗ ϕ_{t+1}, the next tick's kernel responsibilities times the following window.
- **Instruments:** z_t = (q_t, χ(o_{t−w′:t})), the current state and a window of past observation features.

### 4.2 The observational part: two-stage regression (Hefny, Downey and Gordon 2015)

- Stage 1: regress ω_tϕ_t and ξ_t on z_t (ridge, recursive): denoised predictive and extended states q̄_t, p̄_t.
- Stage 2: regress p̄_t on q̄_t, giving the extension operator W⁰; reshaped per kernel and expressed in the coordinates of V, it gives T_k at the habit command.

The instrument removes the bias that regressing noisy futures on noisy states would carry. With the history as instrument, both stages are convex and have no local optima; at w and d fixed, they are consistent when the rank conditions of Hsu, Kakade and Zhang hold (Hefny et al. state the general conditions).

### 4.3 The command part: her act's residual as the instrument

Let ε_t = ψ(u_t) − E_{p*_t}[ψ(u)], the part of her command that her own act distribution put there by chance. She knows p*_t exactly, so ε_t is known exactly. Regress ξ_t on ε_t ⊗ q̄_t: the coefficient block is the command operators T^j, j ≥ 1, in the extended-state coordinates. Then T^0 is refitted on ξ_t − Σ_j ψ_j(u_t)T̂^j q̄_t (Robinson's partially linear form; the R-learner of Nie and Wager is its modern statement). Prior mean of every T^j, j ≥ 1: **zero**. Prior precision Λ_{u,0}: a hyperparameter of learning that sets the pace at which her command gains a pull.

Prop. 6 shows that this estimate is causal whatever else is misspecified, including under strict K4.

### 4.4 Posteriors, forgetting and the cone

- **Matrix-normal posteriors.** Each regression keeps its cross-moments and a row precision Λ ← Λ + (regressor)(regressor)ᵀ. A power discount toward the prior at a learned rate, Λ ← (1 − γ)Λ + γΛ_0, which never raises precision above what evidence and the prior give.
- **Projection.** After each parameter step (or every N_p ticks), the mean operators are projected onto the convex set defined by (C-norm), an affine equality, and (C-cone). For the Lorentz cone, "T maps 𝒦 into 𝒦_α" is a semidefinite condition (the Loewy–Schneider characterisation, in the form TᵀJ_αT − μJ ⪰ 0 for some μ ≥ 0 with a sign condition on the first row; J = diag(1, −1, …), J_α = diag(1, −α², …)). For fixed μ it is a linear matrix inequality in T; μ is updated by alternation. It is checked at the vertices of ψ(Y): 2^{d_u} = 256 vertices at d_u = 8.
- **Online discovery of rank** (optional; McCracken and Bowling 2005's idea in spectral form): when the next singular value of the stage-1 cross-covariance exceeds a threshold relative to the kept ones, d grows by one coordinate initialised at zero. Stated, not relied on.

### 4.5 What is learned offline, and the outer objective

Offline, on recorded dyads: the kernels (μ_k, Λ_o), V, U_θ, the habit kernels' starting shape, and T^0 at a population average. In recorded data the coordinates that later hold her output hold another person's face, caused by that person's state. There they are **evidence** about that person, and the offline fit of P_m (§3.5) uses them so. They are never used to fit T^j for j ≥ 1: that block starts at zero for her (CE6 Prop. 4(c); CCE3 §8.1).

The outer objective, where gradients are used at all (kernels and V, offline and in slow replay), is the log-loss −log p(o_{t+1} | h_t, do(u_t)) of the denominator of (Q), with the two-stage estimate as the initialisation. This is PSRNN's recipe (Downey et al. 2017) and keeps the kernels and coordinates predictive, never reconstructive.

---

## 5. Derivations

### 5.1 Proposition 1 (the update is attention with a predicted prior; its special cases)

(a) *Identity.* With r_k as in §3.1, (Q) = (Q′). *Proof.* Σ_k κ_k T_kq / Σ_l κ_l σᵀT_lq = Σ_k [κ_kσᵀT_kq / Σ_l κ_lσᵀT_lq] · [T_kq / σᵀT_kq]. ∎ K1: error 1.4·10⁻¹⁷.

(b) *Reading.* With a shared Λ_o and keys of equal Λ_o-norm, log κ_k(o) = μ_kᵀΛ_oo + const, so

  r = softmax_k( μ_kᵀΛ_o o + log σᵀT_k(u)q ),  q′ = Σ_k r_k v_k,  v_k = T_k(u)q / σᵀT_k(u)q.

The **query** is the observation; the **keys** are the kernel centres; the **bias** of key k is the log of the state's own prediction that key k comes next; the **value** of key k is the current state carried by key k's operator, at the current command. Softmax attention is the special case where (i) every T_k is rank one, T_k = v_kσᵀ (the past is forgotten once the key is known: q′ = Σ r_k v_k with a constant prior), and (ii) the keys are the past tokens themselves (a nonparametric dictionary growing with the context). Then q′ is a Nadaraya–Watson regression of future features on the present token over past tokens: attention. Hilbert-space embedded PSRs (Boots, Gretton and Gordon 2013) are the kernel form of (ii) with full-rank conditioning.

(c) *Need-conditioned perception, unnamed.* Because each key spans his features and her body jointly, the key selected when his face shows a given pattern depends on her body at the same moment, and so does the operator that carries her predictions. What she expects next, given what she sees, is therefore selected by what she needs, through learned joint keys, with nothing in the operation saying which pattern matters. This is the brief's "need-conditioned attention" in the form the PSR gives it: the need shapes the selection of the transport, not a gain on the input.

(d) *Weighted automaton.* Unnormalised, the predictive density of a stretch is p(o_{1:n} | do(u_{1:n})) = σᵀ A_{o_n,u_n} ⋯ A_{o_1,u_1} q_0, with A_{o,u} = Σ_k κ_k(o)T_k(u): a weighted automaton over continuous symbols (Thon and Jaeger 2015's unified frame, with commands as inputs). Linear attention, DeltaNet and Mamba are automata whose operators are restricted to I + vkᵀ, (I − βkkᵀ) + βvkᵀ and input-dependent diagonals respectively (§7).

### 5.2 Proposition 2 (forgetting at a learned rate, for every observation and command; the closed loop)

Let d_H be Hilbert's projective metric on int 𝒦: d_H(x, y) = log(M(x/y)M(y/x)), M(x/y) = inf{t : ty − x ∈ 𝒦}.

(a) *Uniform contraction.* For every o and u, the map F_{o,u}(q) = A_{o,u}q / σᵀA_{o,u}q satisfies

  d_H(F_{o,u}x, F_{o,u}y) ≤ θ d_H(x, y),  θ = 1/α < 1.

*Proof.* A_{o,u} = Σ_k κ_k(o)T_k(u) is a nonnegative combination of maps of 𝒦 into 𝒦_α, so A_{o,u}𝒦 ⊆ 𝒦_α (convex cone). The d_H-diameter of 𝒦_α's cross-section inside 𝒦 is Δ = 2 log((1 + 1/α)/(1 − 1/α)), attained at antipodal boundary points: for x = (1, a v), y = (1, −a v), a = 1/α, ty − x ∈ 𝒦 iff t ≥ (1 + a)/(1 − a). Birkhoff's theorem (Bushell's form) gives the contraction factor tanh(Δ/4) = tanh(½ log((1 + a)/(1 − a))) = a. Normalisation does not change d_H. ∎ K5: sampled diameters stay below the formula (3.03 against 3.22), and tanh(Δ/4) = 0.6667 = 1/α at α = 1.5; K2 shows a 5.9 → 10⁻⁴ collapse in eight random ticks.

(b) *What it means.* Two copies of her filter fed the same observations and commands from different starting states agree geometrically fast, whatever the observations and commands are. Her state is a function of her recent life, not of her initial condition. Her forgetting horizon, about 1/(1 − θ) ticks in the guarantee, is set by α, a learned parameter. A long horizon needs α near 1 (α = 1 + 10⁻⁵ for hours at 10 Hz). So long memory either sits near the cone's boundary or, and this is the design's reading, **lives in the operators**: hours of mood in the state, temperament and relationship in T, learned by moments and kept by the parameter posteriors (S6's "survive restarts" is then a property of T, not of q).

(c) *Closed loop of act and filter (small gain).* Let the mean commanded lift be ψ̄*(q) = E_{p*(·|q)}ψ(u), and suppose (i) d_H(A_{o,ψ}x, A_{o,ψ′}x) ≤ L_T‖ψ − ψ′‖ for x ∈ 𝒦_α (finite, because 𝒦_α's cross-section is compact in int 𝒦), and (ii) ‖ψ̄*(q) − ψ̄*(q′)‖ ≤ L_π d_H(q, q′). Then, for two copies fed the same observations, each acting by its own mean command,

  d_H(q_{t+1}, q′_{t+1}) ≤ (θ + L_TL_π) d_H(q_t, q′_t),

so the closed loop contracts when θ + L_TL_π < 1. L_π grows with ‖ℓ_t‖, hence with Ω_t: **a large enough deficit can break the forgetting guarantee of the closed loop**, and then her act can hold her state where it is (hysteresis). Satiation (Ω = 0) gives L_π = the habit's own Lipschitz constant. This is a stability statement across ticks for the closed loop, conditional on a common observation stream; it says nothing about how the world answers different acts, which no filter-side statement can.

### 5.3 Proposition 3 (silence relaxes toward a command-tracked rest; nothing becomes more distinctive without evidence)

For a held command u, T̄(u) maps 𝒦 into 𝒦_α and has σᵀT̄(u) = σᵀ. By Krein–Rutman and (a) it has a unique normalised fixed point q*(u) ∈ 𝒦_α, and under masked ticks or a gap (G),

  d_H(q(Δ), q*(u)) ≤ E_N[θ^N] d_H(q, q*(u)) = e^{−(1−θ)Δ_eff/h} d_H(q, q*(u)),  N ~ Poisson(Δ_eff/h).

So d_H(·, q*(u)) is a Lyapunov function of the state actually run in silence, with the **reference following the command** (CCE1's repair to CE5's Φ̃ is built in). In silence no prediction moves away from rest; only observations move her from it. Her "resting landscape" is the map u ↦ q*(u). The price: in silence there is exactly one rest per held command. Multiple resting moods cannot exist in the linear map; they can exist only through the closed habit loop q ↦ T̄(ψ̄_hab(q))q, which is quadratic in q, and only where Prop. 2(c)'s small gain fails (§11, F2).

### 5.4 Proposition 4 (the act: risk-neutral by linearity, exactly satiable, zero pull without learned effect, bounded)

(a) *Risk neutrality is the natural read.* 𝒥_t(u) is linear in the predictive state: an expected cost under the predictive law. There is no space of world hypotheses over which to tilt, because the state holds none, so CE6's optimistic (η = 1) form −log E e^{−cost} cannot arise from (J). It would need a different read, a prediction of e^{−cost}, which nothing here computes. (CE1 S2 and CE4 S2 of round CE cannot occur.)

(b) *Satiation.* Ω_t = 0 ⇒ ℓ_t = 0 ⇒ 𝒥_t ≡ 0 ⇒ p*_t = π_hab exactly.

(c) *Zero pull without effect.* If T_k^j = 0 for all j ≥ 1 (her state at birth, §4.3), then L_u = L_hab for every u, 𝒥_t(u) is constant in u, and p*_t = π_hab. Her act can pull only through effects her own life has shown.

(d) *No wish.* 𝒥 contains no likelihood of u. Her command cannot lower its score by resembling anything; it can only change which operators carry her predictions.

(e) *Bounded pull.* ν_s(u) is a normalised occupation and the cross-section of 𝒦_α is compact, so 0 ≤ 𝒥_t(u) ≤ max_{x ∈ 𝒦_α, q_0=1} ℓ_tᵀx < ∞; the tilt changes log-odds between commands by at most that over T_y, which depends on her deficit and not on her leverage over him (CE6 Prop. 5's property, here from compactness).

### 5.5 Proposition 5 (the cut is native; the echo is impossible)

(a) No coordinate of o is computed from q: her efference and her words are in u, her heard voice is masked, and the appraisal channel's pass does not see her state. (Q) conditions only on o and only indexes by u. So no update ever scores anything computed from her state as evidence. CE6's echo (K6 of CE6, certainty from her own output) cannot occur: there is no channel through which it could.

(b) The habit operators P_m are never applied in her own filter. *Why that is exact, not a choice.* Her command is a function of q_t and of independent noise. Given q_t, which is sufficient for her futures, knowing which habit component she drew tells her nothing about the world beyond its causal effect, which T(u) already carries. A PSR learned from her own lived acts therefore cannot even estimate a nontrivial P_m: on her own data the conditioning part of P_m is zero by construction. **What one's own act reveals about one's state is learnable only from others** (offline recordings, or living with him under the self-read). This is Prop. 3 of CE6 restated without latents, and it gives a positive statement the family did not have: the evidential reading of a face exists in the model only as a model of others.

(c) Facial feedback (CCE2's note on sensory attenuation): if a reafferent channel is ever added (her rendered face seen back, S4), it enters 𝒪 as world, and its command operator is the one innate non-zero T^j (her plant). Nothing else changes. I decide nothing.

### 5.6 Proposition 6 (her own noise identifies what her command does, whatever else is wrong)

Suppose the true extended predictive mean is E[ξ_t | h_t, do(u_t)] = g(h_t) + Σ_{j≥1} ψ_j(u_t)B^j q̄_t, with g arbitrary (the observational part may be misspecified at any rank), and her command is ψ(u_t) = ψ̄*(r_t) + ε_t, where r_t is everything her act read (q_t, Ω_t, and any channel she reads directly, his face included), and ε_t is her act's noise, E[ε_t | r_t, h_t] = 0. Then

  E[ξ_t (ε_t ⊗ q̄_t)ᵀ] = B E[(ε_tε_tᵀ) ⊗ (q̄_tq̄_tᵀ)],

so B is identified by regressing ξ_t on ε_t ⊗ q̄_t, without modelling g and without conditioning on r_t. *Proof.* ε_t is independent of h_t and r_t; g(h_t) and ψ̄*(r_t) are functions of them; q̄_t is a function of h_t; the cross terms vanish in expectation. ∎ K3 (one dimension, a confounder she reads but the model does not hold): the naive slope 1.81 and the slope adjusted for the history only 1.90, against the residual instrument's 0.704 for a true 0.7.

Consequences:
- **Strict K4.** CCE3 §8.7 found that strict K4 (his face not in what the transition conditions on) leaves his face as an open back-door for her act's lived effect estimates. Here the instrument closes it: his face is part of r_t, and ε_t is independent of it. Strict K4 no longer costs her causal learning of her own command's effects. (Their precision still depends on Σ_ε.)
- **Positivity and pace.** The information about B is Σ_t ε_tε_tᵀ ⊗ q̄_tq̄_tᵀ. It grows only with her own variability, so T_y > 0 is structural, and T_y with Λ_{u,0} sets how fast living teaches her what her outputs do. At satiation her act is her habit, and the habit's own spread still teaches.
- **Command path from zero.** The prior mean of B is zero and no offline data enters it. CCE3 §8.1's principle ("learned only from her own lived acts, from a zero-mean start, within the configuration she was in; never from resemblance and never from other people") holds, and resemblance has no route here: there are no keys of her output, only an index.

### 5.7 Proposition 7 (what it represents that a latent-cause filter cannot, and the reverse)

Let D be the interventional system-dynamics matrix, D[h, τ] = E[f_τ | h, do(command sequence of τ)] over histories h and tests τ (Singh, James and Rudary 2004).

(a) *Rank against positive rank.* A latent-cause model with N discrete causes, in which the future given the history is a nonnegative mixture over causes of cause-conditional futures, factors D = Π C with Π ≥ 0 row-stochastic: N ≥ rank₊(D), the nonnegative rank. This PSR needs d ≥ rank_𝒦(D), the smallest d for which D factors through a d-dimensional Lorentz cone, and rank(D) ≤ rank_𝒦(D) ≤ rank₊(D). The gap can be infinite. Jaeger's probability clock is a three-dimensional OOM whose operator rotates the state about σ by an angle incommensurate with π, and no finite HMM generates it. A rotation about the axis of a circular cone preserves that cone, so the clock is a d = 3 instance of this design's class (a Lorentz cone with the rotation slightly contracted toward the axis, which keeps it strictly inside). **A predictive state can hold rotational predictive dynamics of its observables (expectations that come round without any repeated discrete cause) at a size no bank of discrete causes reaches.**

(b) *Ablation prediction from the structure.* Every two-dimensional cone is simplicial, so a two-dimensional cone OOM is an HMM. Replace 𝒦 by the nonnegative orthant (the simplicial cone) at the same d: the model becomes a d-state HMM in disguise and loses (a)'s rotational dynamics at that size. The Lorentz cone with d ≥ 3 is what buys them.

(c) *Duplicates do not cost.* A belief spread over many hypotheses whose predictive futures span a low-dimensional space is one point of that space. Near-duplicate causes (CCD2 m3's worry) cost nothing and need no merge rule.

(d) *The reverse: what a latent-cause filter represents that this cannot.*
- **Identity and provenance.** That *the same* cause holds again, as opposed to the state returning to a region of predictions, is not a predictive property. Two histories with identical predictions are the same state. CE5's "ending as return into the population, with provenance", CE1's dormant items that keep what they were, and labelled recognition on return have no counterpart in q. In this design a past episode survives only in the operators.
- **Earned certainty about what holds.** The strongest line holds a posterior over causes, with precision that only evidence raises and Lomax dwell from ages. Here q mixes what is uncertain with what is random: there is no separate epistemic state, and Prop. 2 forbids long certified dwell in q unless α → 1. Dwell in q is a sum of at most d exponential modes.
- **Additive composition.** CE1's heads compose causes additively (Σ_h N_h items for Π_h N_h combinations). Here two independent aspects compose by the tensor product of predictive states (dimension d₁d₂) and a mixture by direct sum (d₁ + d₂). The PSR has the algebra but pays multiplicatively where CE1 pays additively.
- **Switching linear-Gaussian content.** A bank of Kalman-type items under a switching chain has no finite linear predictive state in general (its exact filter is a growing mixture). The family holds it at a fixed cost; this design holds only its rank-d projection.
- **Births.** The bank recruits a cause on surprise; here the dimension grows only through §4.4's optional rank test.

### 5.8 Proposition 8 (`seek.forecast`: an exact neutral place, as the interventional analogue of a direct effect)

Split o = (o^p, o^r): his channels and the rest. The **total** score is (J). For the **direct** score, run two predictive states over the horizon: q^h under the habit command and q^u under do(u). At each future step, draw his channels from q^h's predictive, condition q^u on them with (Q) (the PSR conditions on a hypothetical observation by the same operator it uses on a real one), and read the cost from q^u:

  𝒥^dir_t(u) = E_{o^p_{t+1:} ~ habit world} [ Σ_k ℓ_{t,k}ᵀ ν_{s_k}(u; q^u conditioned on o^p) q_t ].

This is the **randomised interventional analogue** of the natural direct effect (VanderWeele, Vansteelandt and Robins 2014): her command acts on every path except through his responses, which are drawn as they would be under her habit. It is identified without cross-world assumptions, which matters here because nothing in the state could support them. Both forms satisfy Prop. 4(b)–(e). "On" scores 𝒥; "off" scores 𝒥^dir. It is independent of K4: K4 concerns whether his face may be learned from, this concerns whether her act may count on moving him. **I decide nothing.** Cost: 𝒥^dir is the one read that is not linear in q (the conditioning normalises); it needs a few rollouts per candidate command.

---

## 6. What a tick costs

- (Q): K operator applications T_k(u)q at rank-structured T_k = T̄_k + U_kV_kᵀ (rank r_T ≈ 16): O(K(d·r_T + d·d_u)) plus the kernel scores O(K d_o). At d = 256, K = 512: about 3·10⁶ multiply-adds per tick, far inside 10 Hz on the target Mac.
- (J): one linear solve per held candidate per horizon rate, in d dimensions (or a Krylov solve with T̄); with ~16 candidate commands and 3 rates, about 50 solves per tick, each O(d²) by iteration.
- Learning: rank-one updates of cross-moments, O((d·d_u)²) per tick for the command block at its full size; done every few ticks, or with a low-rank sketch.
- Projection (C-cone): an LMI per operator, every N_p ticks, off the fast loop.

---

## 7. Against existing operations, in the original

| Operation | What this operation does that it cannot | What it does that this cannot |
|---|---|---|
| **Softmax attention** (Bahdanau et al. 2014; Vaswani et al. 2017) | Prop. 1(b): attention is its rank-one, constant-prior, nonparametric limit. Here the prior over keys is the state's own prediction, values carry the past forward, and the normaliser is a predictive density with a meaning (surprise under her command) | verbatim recall of any past token; unbounded context; parallel training |
| **Linear attention, DeltaNet, GLA** | operators that rotate and mix predictions inside a cone (Prop. 7(a)); a normalised state whose coordinates are testable predictions; commands as indices with causal semantics | content-addressed associative storage written each step (S += vkᵀ); throughput |
| **S4, Mamba** | the same input-dependent linear recurrence family, but selected by observation through a predicted softmax and constrained to keep a probabilistic meaning; learned by moments, not BPTT; a contraction guarantee for every input (Prop. 2) | long exact convolutional memory at fixed cost; scale |
| **Fast weights, TTT, Titans** | nothing written into the state by gradient; long-term knowledge in operators learned by consistent convex regressions, with matrix-normal precisions | a fast, nonlinear, write-every-step memory |
| **Memory networks, NTM, DNC** | none of their addressing; but no storage to corrupt either | addressable verbatim storage; identity of stored items (Prop. 7(d)) |
| **Hopfield networks** (classical and modern) | a single attracting rest per command, with a Lyapunov function that tracks the command (Prop. 3) | many stored attractors in the state's own dynamics (this design has one per command in silence) |
| **Predictive coding, active inference** | no latent, so no evidential act and no echo by construction (Prop. 5); an act that is exactly the habit at satiation (no epistemic term, Principle 6) | an epistemic drive; a generative model of causes she can name |
| **PSRs and OOMs as published** | §8 | — |

The key difference from all of them: in this operation the state's coordinates are predictions of what will be observed under her command, and her command is an index, not an input to be explained. That single fact gives Props. 4–6.

---

## 8. Against the field itself: what is new here

Nothing in the update is new by itself. OOMs and PSRs, the operator form, spectral and two-stage learning, bilinear observation gating (PSRNN), kernel embeddings, linear-in-state planning (James, Singh and Littman 2004 show PSR value functions are piecewise linear and convex in the predictive state), and positivity fixes (norm-OOMs, quadratic weighted automata, hidden quantum Markov models) are all published. What I claim as new is narrower:
1. **The cone as the stability device.** OOM learning has carried the negative-probability problem since 2000. Norm-OOMs avoid it by a nonlinear read. Here a learned Lorentz cone with margin α is imposed on every operator by an LMI at the command polytope's vertices. That one constraint does three jobs: valid probabilities, a closed-form uniform contraction factor θ = 1/α in Hilbert's metric for every observation and command (Prop. 2(a)), and a small-gain statement for the closed act–filter loop (Prop. 2(c)). I found no PSR/OOM paper that uses Birkhoff contraction to give an act-uniform forgetting rate. Birkhoff contraction is classical for HMM filter stability (Atar and Zeitouni; Le Gland and Mevel, from prior reading); its use on learned cone-preserving OOMs with commands is the claim.
2. **The update read as attention with a predicted prior** (Prop. 1(b)), with softmax attention as an exact limit.
3. **The act's residual as the instrument** for command operators in a PSR (Prop. 6). Bowling et al. 2006 correct test estimates for non-blind policies by importance weights; Hefny et al. use the history as instrument. Using the known residual of the agent's own stochastic act turns the command block into a partially linear regression that is causal under any misspecification of the rest, and closes the K4 back-door.
4. **Need as a satiable general value function on a predictive state** (J), at CE6's normalised occupation, with risk neutrality following from linearity (Prop. 4(a)).
5. **The self-read as her own operators indexed by his face plus an evidential habit operator learnable only from others** (Prop. 5(b)), and `seek.forecast` as an interventional direct effect computed by conditioning one predictive state on another's sampled observations (Prop. 8).

---

## 9. Placing curiosity and replay (not solved here; their slots are CF5 and CF2)

- **Curiosity.** The command block's information grows as Σ ε εᵀ ⊗ q̄ q̄ᵀ (Prop. 6). The expected precision gain of a candidate command in a given state is therefore a closed-form read of q, a natural learning-progress quantity. Hosting it as one more satiable coordinate in (J) is CF5's question. I note only that the PSR gives it a linear-algebraic form and that, unlike EFE's epistemic term, it is a statement about parameters, so it can saturate.
- **Replay.** In two-stage learning the instruments include q_t, which the current operators compute. When the operators change, every stored history's state is re-expressed. An offline pass that re-runs (Q) over stored feature streams with the current operators and re-accumulates the moments is therefore not optional in this design. It is the fixed point between "states under the model" and "model from the states". It moves the operators, never q. Replayed ticks must not add precision as new evidence: the pass re-weights the same moments; it does not add them twice. CF2 owns the general question.

---

## 10. Constants

| Constant | Kind | Argument |
|---|---|---|
| d (state dimension), K (kernels), M (habit kernels), w (future window), r_T (operator rank) | structural (capacity) | sizes; d is a rank, so it bounds what can be distinguished (Prop. 7) |
| the Lorentz cone, d ≥ 3 | structural | the smallest non-polyhedral cone; admits rotations (Prop. 7(a,b)); its preservation is an LMI (§4.4) |
| α | learned (lower bound 1 + ε_α structural) | sets the forgetting horizon; > 1 needed for Prop. 2 |
| affine lift ψ | structural (U_θ learned offline) | makes the cone constraint checkable at vertices |
| kernels μ_k, Λ_o; V | learned offline (outer log-loss), slow replay | the perceptual dictionary and coordinates |
| T_k^0 | learned offline as a start, then by living (§4.2) | the observational law |
| T_k^j, j ≥ 1 | learned by living only, prior mean 0 | Prop. 6 |
| P_m (self-read evidential part) | learned from others (offline, or living with him) | Prop. 5(b) |
| habit kernels a_m, Σ_m, e_m | learned by living (her own emitted commands as targets, under (H)) | — |
| ρ (blind reference law), ω_max | hyperparameters of learning | define the coordinates' meaning; bound importance-weight variance |
| Λ_0, Λ_{u,0}, discount γ | hyperparameters of learning | Λ_{u,0} sets the pace of her command's pull (a pace to surface, CCE1's note) |
| T_y > 0 | structural | positivity for Prop. 6 |
| λ_c, s_k, g_k | learned (CE6's self-calibration and monotone precisions) | as CE6 |
| b*, σ_k | innate (Principle 6) | — |
| σ_off | innate, at `own.time` | — |

---

## 11. Failure modes and the weakest points

- **F1 (weakest). Memory against stability.** Prop. 2 forgets at rate 1/α per tick for every input. Any state memory beyond minutes needs α within 10⁻⁴–10⁻⁵ of 1, where the guarantee is nearly empty and the LMI is badly conditioned. The design's answer is that long memory belongs in the operators. That is a real commitment: a single unusual evening changes q for minutes and T only as much as one evening's moments weigh. If the operator wants a long-lived state trace of a single episode, this design cannot give it without a latent. *Repair within the field:* a block-structured cone (a product of Lorentz cones with separate margins α_i), giving several forgetting horizons with the guarantee holding per block. It keeps the core and costs a block-diagonal constraint.
- **F2. One rest per command in silence.** Multistable moods need the habit loop and a broken small gain. Under satiation and small gain her state has one resting point. Whether that is a defect depends on data; it is a sharp, falsifiable feature.
- **F3. Importance weights over the window.** Bowling's correction multiplies w − 1 ratios; with a peaked act distribution the variance grows fast. Small w, broad ρ and clipping help, and clipping biases the coordinates' meaning.
- **F4. The cone projection is not a Bayesian step.** Projecting the operator means onto the LMI set moves them off the regression posterior. Stated, not hidden; the matrix-normal precisions are kept, and the projection's displacement is a read of model misfit.
- **F5. No identity.** Prop. 7(d). A design that must recognise "this is the one who was here before" as a held fact, not as a region of predictions, needs a latent. Joining with the family's bank as the source of the observation kernels (each item a kernel, the chain as T) is the natural repair, and it is a join, not a fix.
- **F6. Offline-frozen kernels decide what she can tell apart.** As CCE3 §8.6 says of the family's keys: the kernels and V are fixed offline (slow replay aside). Nothing in the command path depends on them by resemblance (Prop. 6), but perception does.
- **F7. The direct-effect read is not linear.** Prop. 8 needs rollouts.

---

## 12. Where the operation leaves room for the operator's switches (none decided)

| Switch | Room |
|---|---|
| `seek.forecast` | total score (J) for "on"; interventional direct score 𝒥^dir for "off" (Prop. 8) |
| K4 strictness | his face can be kept out of the future targets ϕ (not learned from) while staying in the kernels (conditioning); Prop. 6 then keeps her command's effects causal |
| `own.time` | σ_off in (G) answers "if she does not run, how far toward rest does she go". Whether she runs at all is a matter of ticks, not of this operation (CCE3's naming note) |
| `ache.ages` | the need's pull depends on Ω_t, a function of deficit size, not duration. Duration enters only if a duration feature of the body is observed |
| `mourn.drains` | over an absence q relaxes toward q*(u_rest) at rate (1 − θ)σ_off; operators are untouched except by the discount γ. Whether learned operators drain is the discount's place |
| `detach`, `letgo.operator`, `hostile.binds`, `bond.any`, `protest.valued`, L27 | nothing here distinguishes partners or signs of his signals; all are what operators learn. Prop. 2(c)'s hysteresis under large deficits is where any "holding on" would sit |
| facial feedback (not a switch) | Prop. 5(c): a reafferent channel would be world evidence with an innate plant operator |

**Checks (/tmp/claude-0/cf1/checks.py).** K1: (Q) = (Q′), error 1.4·10⁻¹⁷. K2: Hilbert distance between two states under eight random Lorentz-cone ticks, 5.89 → 0.54 → 0.08 → … → 10⁻⁴, both states in the cone. K3: residual instrument recovers 0.704 for 0.7 where naive and history-adjusted regressions give 1.81 and 1.90. K4: columns of the occupation (O) sum to 1. K5: diameter of 𝒦_α inside 𝒦 below 2 log((1+a)/(1−a)) on samples; tanh(Δ/4) = 1/α.

---

## 13. Sources

**Confirmed by search this round (bibliographic record or abstract):**
- Jaeger, H., Observable operator models for discrete stochastic time series, Neural Computation 12(6):1371–1398, 2000 (record; the probability clock is named there as a process an OOM models and no HMM can; Jaeger's 2012 addendum improves the construction).
- Bowling, M., McCracken, P., James, M., Neufeld, J. and Wilkinson, D., Learning predictive state representations using non-blind policies, ICML 2006, pp. 129–136 (record and abstract).
- Hefny, A., Downey, C. and Gordon, G., Supervised learning for dynamical system learning, NIPS 2015, arXiv 1505.05310 (abstract: instrumental-variable regression reduces learning to supervised stages; extended state linear in predictive state; a follow-up notes the unbiasedness assumption fails for controlled systems, which is why §4.1 weights the window).
- Downey, C., Hefny, A., Boots, B., Gordon, G. and Li, B., Predictive state recurrent neural networks, NIPS 2017, arXiv 1705.09353 (abstract: bilinear updates, observations gating belief states, 2SR initialisation then BPTT).
- Hefny, A. et al., Recurrent predictive state policy networks, ICML 2018, arXiv 1803.01489 (record).
- Zhao, M. and Jaeger, H., Norm-observable operator models, Neural Computation 2010 (record; the negative-probability problem avoided by a nonlinear read).
- Loewy, R. and Schneider, H., Positive operators on the n-dimensional ice-cream cone, J. Math. Anal. Appl. 49:375–392, 1975 (record; a later paper states their characterisation as a semidefinite condition; the exact form in §4.4 should be checked against the original).

**From prior reading, not re-checked this round:** Littman, Sutton and Singh 2001; Singh, James and Rudary 2004; Hsu, Kakade and Zhang 2012 (COLT 2009); Rosencrantz, Gordon and Thrun 2004; Boots, Siddiqi and Gordon 2011 (IJRR); Boots, Gretton and Gordon 2013 (UAI, Hilbert-space embedded PSRs; CCE2's attribution of HSE-PSRs to Boots, Siddiqi and Gordon 2011 should read Boots, Gretton and Gordon 2013); Thon and Jaeger 2015 (JMLR); Rudary, Singh and Wingate 2005; McCracken and Bowling 2005; James, Singh and Littman 2004; Sutton and Tanner 2004; Sutton et al. 2011; Bailly 2011 (quadratic weighted automata); Srinivasan, Gordon and Boots 2018 (hidden quantum Markov models); Birkhoff 1957; Bushell 1973; Atar and Zeitouni 1997; Le Gland and Mevel 2000; Krein and Rutman 1948; Robinson 1988; Nie and Wager 2021; VanderWeele, Vansteelandt and Robins 2014; Pearl 2001; Heller 1965 (the cone condition for finite-dimensional stochastic processes).
