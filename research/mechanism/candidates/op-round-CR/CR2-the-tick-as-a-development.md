# CR2: The tick as a development. Her experience is one lifted path in a tensor algebra; her state is that path's image under one learned representation of the free Lie algebra on the path's letters, projected onto her carried family. Each copy of the join is the same path through its own garbling and its own representation. The join's tick is the event-ordered (or, as written today, Lie–Trotter) step of this development. Letters are typed by the order of their generators: transports are controls, multiplications are evidence. IS-9 follows from Chen's identity. What her state can carry of her history is measured by the Hankel rank of her reads. The party law's features and the store's keys become window log-signatures, with no hand-picked tuple. It enters the join at 2 write rules and 2 kinds of state

Designer CR2, round CR (widening; full pace), 2026-12-14. Slot (00-brief.md, CR2 row): **new field: rough paths and path signatures** (Lyons; Friz and Hairer; Kidger et al. on neural CDEs; signature kernels). *The tick as a controlled equation: the join's tick as a rough differential equation driven by the stream of experience; what the signature of her history can and cannot carry; whether the tick's state is a sufficient statistic of the signature for her reads; cost and stability; no new rule or kind of state.*

**Read.** Round CR's 00-brief.md (binding). research/mechanism/problem-core-operation.md. brief.md (Goal, Long-term goal, Principles). problem-internal-state-v2.md (through the record of IS-9 as carried) and constraints.md §1–3 (K4, K4b, K7, K9, K12, K13). report.md: the summary after round CQ, Report 93 and the open-questions list. Round CQ: CQ1 (the host) §§0–2, 4, 6–11; critic-CCQ1.md §§1–3 and its CR slots; critic-CCQ2.md §§9–10 and its CR slots; critic-CCQ3.md §§10–13. All three critics proposed a rough-path slot. Their questions are answered here:
- CCQ1's CR2: can a signature be the lift's feature map and a store key, how does it interact with identification and the tape clause, and what does it cost on the Mac (§§5.3, 6.6, 6.7, 9);
- CCQ2's CR2: which path functionals the join can and cannot represent, against Mamba and attention; whether the store's recall supplies the higher terms the filter lacks; tempo invariance as a bias for timing (§§6.5, 6.8, 8).

**Field.** Rough paths, signatures and controlled equations are not on the fields-used list. The nearest listed fields are dynamical systems and state-space models, path algebra and information geometry. This design does not restate them. It uses three objects that belong only to the new field: the tensor algebra and Chen's identity; the development of a path into a Lie group (the log-ODE form of an RDE); and the Chen–Fliess series with its Hankel rank. Filtering appears because the join is a filter. Its rough-path form, robust filtering (Clark; Crisan, Diehl, Friz and Oberhauser 2013), belongs to the new field and is credited.

**No validation was run.** I ran no simulation of her, no partner, no scenario, no gate and no benchmark. Nine equation checks (C1–C9, §12) are in /tmp/claude-0/cr2/checks.py, with output in checks.out. Each evaluates one identity on random or fixed matrices or paths. None models her.

**Independence.** I read no other round-CR design.

---

## 0. The operation in one paragraph

Everything that reaches her is written as one path X in a vector space V. Its letters are:
- time, e₀;
- the tracked chart coordinates of every channel group of every party, and the natural statistics of each observation event;
- her own tape draws and commands;
- the encoded words of every producer, Claude's included, as forward inputs.

Observations arrive as events at their own timestamps, so X is pure-jump in every letter but time. The path is lifted to its signature S(X) in the tensor algebra T((V)), with jumps lifted canonically (Marcus), so a jump Δ contributes exp_⊗(Δ).

Her model is one representation Φ_θ: V → End(ℳ) of the letters as operators on unnormalised measures over her latent and configuration. Φ_θ is determined by one generator per letter and extended to the whole tensor algebra as an algebra morphism. The generators are:
- for time, the generator of her latent dynamics;
- for an evidence letter, multiplication by its sensor's natural parameter, plus a transport when that letter's noise also drives the latent;
- for a control letter, a transport (her command's effect, the port's shift).

**The operation, defined once.** Her state at t is the development of her lifted history:

  ρ_t = Φ_θ(S(X)_{0,t})ρ₀,  q_t = Π_𝒬 N ρ_t,

where N normalises and Π_𝒬 is the join's moment-conserving projection onto the carried family 𝒬⁺. Composition over time is Chen's identity, S_{0,t} = S_{0,s} ⊗ S_{s,t}. One tick is the development of one tick's lifted segment applied to the carried point.

Each copy of the join is the same signature through its own garbling π_c (a tensor-algebra morphism) and its own representation Φ^{(c)}:
- the living copy;
- the need-free copy p⁰;
- under the strict K4 readings, the shadow p⁰Σ;
- the learning copies.

The same lifted window, read through the free representation (the signature itself, truncated), is the feature of the party law and the key of a store window.

**The one-line form.**

  q^{(c)}_{t+1} = Π_𝒬 ∘ N ∘ Φ^{(c)}_θ( π_c^⊗ S(X)_{t,t+1} ) q^{(c)}_t,   Φ_θ(e_{i₁}⋯e_{i_k}) = 𝒱_{i_k}⋯𝒱_{i₁},   (DEV)
  S(X)_{t,t+1} = ∏^{→}_{events τ_k ∈ (t,t+1]} exp_⊗((τ_k − τ_{k−1})e₀) ⊗ exp_⊗(ΔX_{τ_k})  (Chen; Marcus jumps),
  features and keys: κ_h(X)_t := log^{(N)} S(π⁰X)_{t−h,t} ∈ 𝔤^{(N)}(V)  (the free representation, truncated).

Everything the join already does around the development is left as it is:
- censoring decides what an event's multiplication is;
- rule 2 (the commit) changes the representation itself;
- the act is drawn from the party law, whose features are κ_h and development reads of p⁰;
- release is unchanged.

---

## 1. Objects

### 1.1 The driving space and its letters
V = ℝe₀ ⊕ V_E ⊕ V_U, a structural split argued in §3.3:
- **e₀**, time, read from the box's clock.
- **V_E, evidence letters.** Per channel group g of each party a, the event's natural statistic in tracked chart coordinates, T_g(z^{tr}_{g}) (for a Gaussian site, z^{tr} itself and its square). One count letter e_♯ per group increments by 1 at each event; its generator carries the log-partition. A censored event is coded by its cap point ϱ̃û and its ring index ι, which is the coarsening the exact copies condition on (CQ1 (CEN), (CC)). So the event's increment is bounded by the calibrated cap (§6.9). Residual chart coordinates carry no letter, as they carry no key (CQ1 §1.2).
- **V_U, control letters.** Her command u = (y, v, τ, s, k) and every tape draw (the plant's noise stage, the dither, the speech batch and choices). Also the encoded words f(w) of every producer, projected linearly to a few coordinates (§5.4), and Claude's output wherever definition D admits it as a regressor.

The dimension d = dim V is set by the tracked chart coordinates, which CQ5 identifies and gauges. Raw sensor dimensions never enter.

### 1.2 The lift
X_t = (t, Σ_{τ≤t}ΔX_τ) is càdlàg and of bounded variation in every letter. Its canonical (Marcus) signature is a group-like element S(X)_{s,t} ∈ G(V) ⊂ T((V)) = Π_{k≥0}V^{⊗k}. It is computed by Chen's product over the events in time order, as in (DEV) (Chevyrev and Friz 2019 for the canonical lift of jumps). Its truncation S^{(N)} at level N lives in the step-N free nilpotent group, and log^{(N)}S in the free step-N nilpotent Lie algebra 𝔤^{(N)}(V).

### 1.3 The representation
𝔛 := the operators on unnormalised measures ρ(dx, J) over the latent x and configuration J that are differential of order ≤ 2 in x and act as matrices across J. The learned generators are:

- **𝒱₀ = 𝓛*_θ − ½Σ_{i∈E}|h_{θ,i}|²·1[Gaussian letters]:** the adjoint generator of the latent's transition (f_θ, its noise, the configuration chain Q_θ), with the Itô–Stratonovich correction for Gaussian evidence letters.
- **Evidence letter i: 𝒱_i = M_{η_{θ,i}} − ∇_x·(c_{θ,i} ·):** multiplication by the sensor's natural parameter η_{θ,i}(x, J), plus a transport by c_{θ,i}, the cross-covariance between letter i's noise and the latent's transition noise. c_{θ,i} = 0 unless that emission is also a regressor of the transition, as it is when the addressee's emissions enter f_θ through the party law's features (CQ1 §2.8 ψ).
- **Count letter e_♯: M_{−A(η_θ)}.**
- **Control letter j: 𝒱_j = −∇_x·(b_{θ,j} ·):** a pure transport, mass-conserving. For her command this is the command's effect on her latent and body (the plant block). For a word on the living copy it is the port's row-R shift, CQ1 (R), written as a transport of the predicted mean. On p⁰ and p⁰Σ the word letters' generators are 0.

Φ_θ is the unique algebra morphism T(V) → 𝔛-generated operators that extends these generators (the universal property of the tensor algebra). Restricted to Lie elements, it is the Lie morphism 𝔤(V) → 𝔛. Nothing in Φ_θ is free apart from the generators. Its higher terms are products and brackets, fixed by the algebra.

### 1.4 Copies as garblings and representations
A garbling is a linear map π_c: V → V that keeps, zeroes or freezes letters. It induces π_c^⊗ on T((V)) with S(π_cX) = π_c^⊗S(X), because the signature is natural under linear maps (C3). The join's copies are:
- **living p:** π = the need-chosen sensing (CQ1 (S^φ)), Φ with port letters on;
- **need-free p⁰:** π⁰ = the need-free sensing, Φ⁰ = Φ with word letters at 0 (CQ1: γ ≡ 0, λ ≡ 0);
- **shadow p⁰Σ** (K4 (ii)/(iii)): π_Σ freezes his face letters at his neutral, so their increments are 0 and every word containing them has coefficient 0;
- **learning copies:** π⁰ (or π_Σ), with Φ at the learning weights m̂ entering as tempered multiplications M_{m̂η};
- **chart copy:** CQ5's p^χ, the same development on the chart's own predictive.

So "a copy" is not a new kind of object. It is a pair (garbling, representation) applied to the one lifted stream.

### 1.5 State
Unchanged: X_t = (q_t, 𝒮_t), CQ1 §§1.3–1.4. The store's windows also keep their event-ordered samples (CQ1 already stores the raw o with cells and rings), from which κ_h is computed when needed. κ_h of each closed window is stored as one more field of that window. **No new component of q is added.**

---

## 2. The forward map

### 2.1 Exact denotation
With the generators of §1.3 and a Gaussian evidence letter, (DEV) is the Zakai equation in Stratonovich form, driven by the lifted observation:

  dρ_t = 𝒱₀ρ_t dt + Σ_{i∈E}𝒱_iρ_t ∘ dX^i_t + Σ_{j∈U}𝒱_jρ_t dX^j_t,   (Z)

whose solution along a bounded-variation or geometric rough driver is ρ_t = Φ_θ(S(X)_{0,t})ρ₀. The expansion over words is the Chen–Fliess series, checked in C2 to 1.8·10⁻⁷ at level 8 on a random linear representation. For a non-Gaussian event, the jump of the event's statistic composes with the count letter to multiply by the exact likelihood exp(⟨η, T(o)⟩ − A(η)) (a Marcus jump in a commuting family). A censored event multiplies by the cell likelihood L_J(û, ⊤) of CQ1 (C⊤). That is still an element of the abelian group of positive multiplications, so the development is defined. Only its coding as letters is lossy, and the loss is the coarsening the copies already condition on.

### 2.2 One tick
A tick (t, t + 1] contains events τ₁ < ⋯ < τ_K with multiplications M_k = exp(Φ(ΔX_{τ_k})). The exact development of the tick's segment is

  𝔇_t = e^{(t+1−τ_K)𝒱₀}M_K e^{(τ_K−τ_{K−1})𝒱₀}⋯M₁e^{(τ₁−t)𝒱₀}   (event-ordered)

and the join's tick as written is

  𝔇^{join}_t = M_K⋯M₁e^{𝒱₀}   (predict, then condition every group at the tick's end).

**Prop. T (the join's tick is the rectilinear development; the order term).** 𝔇^{join} is the exact development of the rectilinear path that first moves along e₀ for the whole tick and then jumps in every evidence letter. To second order:

  log 𝔇_t − log 𝔇^{join}_t = Σ_k (1 − (τ_k − t))·[𝒱₀, log M_k] + O(Δ²),

the Lévy area between time and each event, times the bracket.
- Since [M_{η_i}, M_{η_j}] = 0, the order among evidence events inside a tick never matters (C8: Hilbert distance exactly 0). Only their order relative to the time letter matters (C8: 0.84 and 2.65 for two reorderings on a 4-configuration example).
- If c_{θ,i} ≠ 0, two evidence letters no longer commute: [𝒱_i, 𝒱_j] = M_{c_i·∇η_j − c_j·∇η_i} + (transport bracket). The Lévy area A^{ij} between two of his channels inside a tick then enters her belief. This is exactly Crisan et al.'s finding that with correlated noise the filter is a continuous function of the observation's rough-path lift and not of the observation path.

*Derivation.* Moving M_k past e^{δ𝒱₀} costs δ[𝒱₀, log M_k] + O(δ²) by BCH (C1: the remainder of log(e^{hA}e^{hB}) − h(A + B) − ½h²[A, B] falls as h³, 2.7·10⁻³ → 3.4·10⁻⁴ → 4.3·10⁻⁵ as h halves).

**What this changes in the join.** Rule 1 conditions each group at its own timestamp, in time order, with the closed-form predict between events. This is CQ1's coarse-tick predict (CT) applied between events instead of between ticks. It is a case of the tick, not a new rule. When every group is sampled at the tick's edge, 𝔇 = 𝔇^{join} exactly. The remainder of any synchronous implementation is an A1 item with the bound above.

### 2.3 Need, the gates and the act
- Need is **not a letter** of any representation that writes q or 𝒮.
- It enters (DEV) only through the living copy's garbling π (class 1: which channels are sensed and at what precision) and through the act.
- The act stays as CQ2's present-cost improvement (PCI) started from the self slot, with Z2's bounded estimator. It is a functional of (q⁰_t, γ_t, κ_h(X)_t) and of the tape.
- The gates are γ_{t,k} = 1 − exp(−c_k(C_θm⁰_t)), read from p⁰, which is Φ⁰'s development of π⁰X (CQ1 §2.3).

Prop. N (§6.3) states why this placement is forced, not chosen.

---

## 3. Composition and iteration over time

### 3.1 Chen
S_{0,t} = S_{0,s} ⊗ S_{s,t} and Φ is a morphism, so Φ(S_{0,t}) = Φ(S_{s,t})Φ(S_{0,s}). The development of a life is the ordered product of the developments of its ticks. Across a silence with no events, the segment is exp(Δt·e₀) and the development is e^{Δt𝒱₀}. That is CQ1's closed-form coarse tick, which is now the same operation rather than a special case.

### 3.2 Projection
The exact ρ_t is not in 𝒬⁺. The switching mixture grows by a factor M per tick, and the estimation algebra Lie(𝒱₀, 𝒱_i) is generically infinite-dimensional (Brockett 1980; Mitter 1979). After each tick the join's moment-conserving collapse Π_𝒬 projects. So q_t = Π_𝒬N𝔇_tq_{t−1} is an approximate development, and the projection remainder is A1's (CQ1 §6). The algebra makes one statement exact: where the projected family is invariant under the generators (one configuration, linear-Gaussian blocks), Π_𝒬 commutes with the development and q_t is the exact development. That is the Kalman case, whose estimation algebra is finite-dimensional.

### 3.3 Why the letter split is structural (argued)
The generators of 𝔛 split by their order in x:
- **zeroth order:** multiplications, an abelian ideal 𝔐;
- **first order:** transports, a Lie subalgebra 𝔗 of vector fields.

Their brackets satisfy [𝔗, 𝔐] ⊆ 𝔐 (C5: [c∂ₓ, M_h] = M_{c h′} exactly) and [𝔐, 𝔐] = 0. So Lie(𝔛) ⊇ 𝔗 ⋉ 𝔐, the semidirect product of vector fields acting on functions. The second-order part of 𝒱₀ (diffusion) brackets 𝔐 into 𝔗 and is where the two mix.

The split V_E ⊕ V_U is not a list of situations. It is the statement of which letters may have a zeroth-order generator (§6.2). Every typing clause of the join becomes a statement about where a letter's generator may lie.

### 3.4 Replay, imagination and commits
- **Replay** (CQ1 §2.12) is the development of a stored window's path under the present representation Φ_θ, not the one in force when the window was lived. That is the precise sense in which the store can re-supply what an earlier quotient discarded (§6.5(d)).
- **Rollouts** under `seek.forecast` (only in its "on" cells) are developments of imagined paths through the same Φ.
- **A commit** (rule 2) changes Φ itself: a new configuration adds a block to every generator, and a split changes 𝔛. A commit is not a development. This is the one place where the join does something the development cannot (§7).

---

## 4. Learning: how parameters and state change with experience

### 4.1 The representation's generators are the join's blocks
θ = (f_θ and its noise; Q_θ; the sensors' natural parameters η_θ through the chart and H_J, R_J; the cross-covariance c_θ; the command's and plant's effects b_θ; the port strengths λ inside the row-R transport). The only block added is **c_θ**, a cross-covariance per configuration and evidence group. Its prior is a spike at 0 (mass π₀^c ≥ ½) with a slab, read at its posterior median like λ (CQ1 §2.13), so it acts only once evidence has moved it. Under the slab, c_θ is learned by the same generalised-Bayes step as every transition block.

### 4.2 Credit over time: Fisher's identity along the development
The log evidence is log⟨1, Φ_θ(S_{0,t})ρ₀⟩. By Duhamel's formula for an ordered product,

  ∂_θlog Z_t = Σ_{events and dt} ⟨1, Φ(S_{s,t})·∂_θ𝒱_{i(s)}·Φ(S_{0,s})ρ₀⟩ dX^{i(s)}_s / Z_t = Σ_s E_{smoother}[∂_θ𝒱_{i(s)} at s] dX^{i(s)}_s,

where the backward factor ⟨1, Φ(S_{s,t})·⟩ is the backward development (the reversed path's signature is S^{−1}). This is Fisher's identity, and the backward–forward pair is the two-filter smoother. The join's typed sites (CQ1 §2.6, (GB)) are this gradient truncated at lag h on the learning copies, at weight m̂. Credit assignment over time is therefore not a new mechanism. It is the adjoint development, and its truncation is in A1. Kidger et al.'s adjoint for neural CDEs is the same object in the deterministic case.

Only multiplication letters have a nonzero ∂_θ⟨1, ·⟩ at first order. A transport conserves mass, so a control letter reaches the evidence for θ only through its brackets with evidence letters, which is through what was observed after it moved her (§6.2).

### 4.3 The party law's features: the free representation
CQ1's party law (MS) has natural parameter η_{J,a} = (Θ_J + Δ̄_J + Δ_{J,a})·φ(a, X), with φ a hand-chosen tuple (ξ_a, ψ_{a→ā}, ζ_a, ω_t). Here

  φ(a, X)_t := ( ξ_a[q⁰_t], w⁰_t, σ_a^⊗κ_h(X)_t ),   κ_h(X)_t = log^{(N)}S(π⁰X)_{t−h,t},   (FEAT)

with the following parts:
- ξ_a and w⁰ are development reads of p⁰: the actor's person block and the configuration weights. They are what a lifetime's development carries and a window's signature cannot (§6.5).
- κ_h is the window's log-signature in the need-free garbling, with time as a letter.
- σ_a is the channel permutation that puts the actor's letters first. It is a tensor-algebra automorphism, so party symmetry is exact by construction: his slot and hers read the same features through σ.

(FEAT) contains ψ, ζ and ω as linear functionals in the limit:
- ψ is the addressee's emissions, the level-1 terms of his letters with time-weighted words;
- ζ's lagged projection is the words e₀⋯e₀e_i;
- ω's encoded content is the level-1 word letters.

So the tuple is replaced, not extended (Prop. U, §6.6).

**The lift site is unchanged.** (LIFT) scores other parties' emissions through her own production maps, and features enter only through η.

**Her own acts in the window.** Her acts in (t − h, t] are letters of κ_h. Every one of them is therefore an argument of the features, and the design weight must cover all of them. CQ2's budgeted window (BDW) does this with its predictable log-second-moment budget, and the window length h is cut where that budget runs out. This is a real cost: a long window buys features at the price of weight variance (§9, failure mode 3).

### 4.4 Level widths: how much order matters is learned
With the exponential-family law in η, (MS) is a GLM in Θ for fixed features, so each lift site is log-concave in Θ whenever the production map is linear-Gaussian. Θ's prior is Gaussian per signature level k, and separately for words that contain e₀:

  Θ_{J}[w] ~ 𝒩(θ^{pop}[w], τ²_{|w|, 1[e₀∈w]}),

and the widths τ² are blocks with a type-II site of the same form as CQ1's width site (W). Their priors come from naturalistic population material under the source clause, with the factorial decay of signature terms (‖S^k‖ ≤ ‖X‖^k_{1-var}/k!) as the default shape. Two things are then learned rather than set:
- how much the order of events matters to her manner (the level-2 width);
- how much tempo matters (the e₀ width).

A learned linear projection P of words or of many channels before the lift is equivalent to a low-rank factorisation of Θ, since S(PX) = P^⊗S(X). It adds a structure on Θ, not a step.

### 4.5 Store keys
A closed window's key is κ_h of its event path in tracked chart coordinates. Recall scores keys with the truncated signature kernel k_N(κ, κ′) = Σ_{k≤N}⟨S^k, S′^k⟩ (or the untruncated kernel by the Goursat PDE of Salvi et al. 2021, at quadratic cost in window length). The join's recall gate and its matching kernel (CQ1 §2.2) then read keys that are universal and need no learned key map. CQ1 removed the free word key A^w in round CQ. This removes the remaining hand choice of what a key summarises.

---

## 5. Constants of the operation

| Constant | Class | Argument |
|---|---|---|
| the letter split V = ℝe₀ ⊕ V_E ⊕ V_U | structural, argued | §3.3: which generators may have a zeroth-order part; it is the typing grammar, not a situation list |
| event order from the box's clock; Marcus lift of jumps | structural (declaration, C2-type) | the only lift for which a jump is exp(Δ) and Chen holds with jumps (Chevyrev and Friz 2019); timestamps are a property of the sensors |
| truncation level N of κ_h | structural / computation | N = 2 is the first level that carries order (Lévy area); N = 3 is affordable (§9); higher levels are decayed by τ²_k anyway |
| window length h of κ_h | hyperparameter of learning that acts | bounded by (BDW)'s budget; bias against weight variance |
| generators of Φ_θ: f_θ, Q_θ, η_θ, b_θ, λ inside row R | learned | the join's blocks |
| c_θ (cross-covariance) | learned, spike-and-slab prior, posterior median acts | §4.1 |
| Θ over (FEAT) | learned | (LIFT) |
| level widths τ²_{k,e₀} | learned (type-II); priors borrowed | §4.4 |
| σ_a (channel permutation per party) | structural | party symmetry, exact |
| the projection Π_𝒬 | structural (the join's) | CQ1 |

No constant names a situation, behaviour or emotion category.

---

## 6. Propositions

### 6.1 Prop. D (the development is the Bayes filter, in every copy)
(a) For Gaussian evidence letters with independent noises (c = 0), (Z) is the Zakai equation and ρ_t = Φ_θ(S_{0,t})ρ₀ is the unnormalised conditional law. Its normalisation is the posterior given the sensed stream (Kallianpur–Striebel).

(b) For pure-jump events with likelihoods ℓ_k, the event-ordered 𝔇 of §2.2 is exactly the discrete-time Bayes recursion with transitions between event times.

(c) For each copy c, q^{(c)} is the development of π_c^⊗S(X) under Φ^{(c)}. In particular p⁰ is the development of the need-free garbling with port letters at 0, and p⁰Σ is the development of the shadow garbling. The shadow's words that contain his face letters have coefficient 0 identically, because those letters are frozen.

*Argument.* (a) is the Stratonovich Zakai equation, solved by the Chen–Fliess series along the lifted driver (C2 checks the series against the ordered product of exponentials). (b) is Chen's identity applied to a pure-jump path. (c) holds by naturality of the signature under linear maps (C3: S²(AX) = (A ⊗ A)S²(X) to 10⁻¹⁵, and translations vanish).

### 6.2 Prop. Ty (typing by the order of a generator)
(a) **A control letter carries no evidence by itself.** If 𝒱_j ∈ 𝔗 (a mass-conserving transport), then for any development, ⟨1, e^{s𝒱_j}ρ⟩ = ⟨1, ρ⟩. Control letters change the marginal likelihood only through the brackets [𝒱_j, 𝒱_i] ∈ 𝔐 with later evidence letters, which multiply by 𝒱_j-derivatives of η_i (C5). That is: through what was observed after she moved.

(b) **The tape clause, R1′ and producer typing are generator constraints:**
- every tape draw and every wire computed from her state is a control letter, so its generator lies in 𝔗;
- the generator of a signal she produced has a zeroth-order part only in latents that are arguments of its producer law;
- no letter's generator is the score of a block's own draw law.

(c) **The area route.** A need-chosen act u (a control letter) followed by an evidence event inside one tick contributes A^{u,i}·M_{b_u·∇η_i} to her belief. This is information, not tilt: a posterior under a known, need-chosen intervention is still a posterior. It is CCQ3's class 1 trace ("what earlier need-chosen garblings let her observe"), written as a bracket. It adds no route that the line does not already admit.

*Why it matters.* The join states its typing as a list of clauses. Here the clauses are one condition, "the zeroth-order part of a letter's generator", and the brackets show at once which compositions can turn a non-evidential letter into evidence: only [𝔗, 𝔐], and only through what is observed afterwards.

### 6.3 Prop. N (IS-9 from Chen's identity)
Let a persistent block of q or 𝒮 be the development of a representation in which some letter g of need's gate is a letter. Then IS-9 fails for that block.

*Argument.* By Chen, S_{0,t} = S_{0,s} ⊗ S_{s,t}, and the coefficients of every word containing g that were accumulated over (0, s] stay in S_{0,t} for all t. The block's development forgets them only through its contraction, which by Birkhoff is geometric (§6.8) and is never exactly zero at finite time. So at a tick where g's present deficit is 0, the block still carries past g by a nonzero amount on a set of histories of positive probability.

Hence, given IS-9 per tick and per need, a need letter can appear only in:
- (i) the garbling π, which decides what is sensed, never what is believed given it (class 1);
- (ii) a functional recomputed at each tick from the present gate alone. That is CQ2's (PCI) act, whose only need argument is γ_t.

This is the line's "need never biases an expectation" derived from the algebra rather than imposed. The operator's ϑ_N is the one place where a need-derived term would enter a persistent block (Δ₀ under CQ2's routing). Prop. N says that ϑ_N > 0 is exactly a relaxation of IS-9's class-2 reading for that block, and of nothing else (§10).

### 6.4 Prop. R (tempo)
(a) A block on which the time generator vanishes, 𝒱₀|_block = 0, has a development that is invariant under every increasing reparametrisation of the event times, because S(X ∘ ψ) = S(X) for paths without the e₀ letter. In discrete time, the analogous invariance (to inserting ticks without events) is that of the iterated-sums signature (Diehl, Ebrahimi-Fard and Tapia 2020).

(b) In the join, 𝒱₀ is learned per block (f_θ, relaxation clocks). Tempo invariance is therefore a learned degeneracy of the time generator, not a structural choice. The e₀-width τ²_{k,1} (§4.4) learns the same for the party law.

(c) With e₀ present, the lift is injective. A path is determined by its signature up to tree-like equivalence (Hambly and Lyons 2010; Boedihardjo, Geng, Lyons and Yang 2016 for rough paths). A path with a strictly increasing coordinate has no tree-like pieces, so her history is recoverable from S(X).

*Inductive bias, argued.* Full tempo invariance is wrong for an internal state with body clocks: costs relax in world time. Full tempo dependence is wasteful for features whose meaning lies in the order of events. A learned per-block degeneracy places that choice where her life decides it.

### 6.5 Prop. S (what her state carries of the signature, and whether it is sufficient)
(a) **Exact sufficiency.** For the exact development, π_t = NΦ_θ(S_{0,t})ρ₀ is a function of S(π_cX)_{0,t}. Given θ and her future controls, it is sufficient for every read that is a functional of the predictive law of her future stream. This is the Markov property of (latent, configuration) given the controls.

(b) **Capacity: the Hankel rank of a read.** A linear read r_t = ⟨c, ρ_t⟩ is a linear functional of the signature:

  r_t = ⟨𝔯_c, S_{0,t}⟩,  𝔯_c := Σ_w ⟨c, Φ_θ(w)ρ₀⟩·w,

a Chen–Fliess generating series. Let H_𝔯(u, v) := ⟨𝔯, uv⟩ be its Hankel matrix over pairs of words. Then rank H_𝔯 ≤ dim of the representation, and conversely every series of finite Hankel rank n has a minimal n-dimensional linear representation (Fliess 1981). C6: a 3-dimensional representation on 2 letters gives rank 3 on 31 × 31 words. So **the state needed to carry a family of reads is the rank of their joint Hankel matrix**. That is an exact, coordinate-free measure of her state's effective dimension, as the brief's richness requirement asks.

(c) **The join's carried point is not sufficient in general.** For a switching model the exact unnormalised law has infinite Hankel rank on generic reads: the mixture grows, and the estimation algebra is infinite. So q_t, a fixed-size projection, is an approximate quotient of the signature. The deficiency is the projection remainder (A1). It is zero exactly in the cases where the estimation algebra is finite-dimensional and the projected family is invariant (the Kalman and Beneš cases), as in §3.2.

(d) **What the store supplies.** A stored window holds its path. It does not hold a quotient of it. Replaying it (§3.4) develops that path under the present Φ, so for retained windows and only when they are replayed, the store re-supplies exactly what the carried quotient discarded: the words in the kernel of the earlier representation, read now through the current one. This answers CCQ2's question: the store does supply the higher terms the filter lacks, but only on what the release rule keeps, and only through replay, never through the carried point alone.

(e) **What no state of hers can carry.**
- Anything outside the sensed garbling: what π killed is gone from every copy that reads π.
- Under (ii)/(iii), every word containing his face letters, in every write.
- Tree-like retracings within letters without e₀, in the tempo-invariant blocks.
- Order among evidence events within a tick when their generators commute, which is not needed, since it changes nothing (Prop. T).

### 6.6 Prop. U (universal features, nothing named)
Linear functionals of S(X) are closed under multiplication: ⟨ℓ₁, S⟩⟨ℓ₂, S⟩ = ⟨ℓ₁ ⧢ ℓ₂, S⟩ (the shuffle identity; C4 to 4·10⁻¹⁷). With e₀ present they separate paths (§6.4(c)). By Stone–Weierstrass, linear functionals of the window signature are therefore dense in the continuous functions on any compact set of windows (in the p-variation topology). So (MS) with features (FEAT) can approximate any continuous dependence of the natural parameter on the recent joint stream, as N → ∞, with Θ linear. At finite N, it spans the polynomials of degree N in the window's iterated integrals.

**What the join loses by its tuple.** With φ = (ξ, ψ, ζ, ω), the natural parameter is linear in the addressee's emissions and in a fixed lag projection. It cannot depend on the order of two parties' emissions within the window beyond what that projection encodes: no level-2 cross terms between her letters and his. Under (FEAT), the window's Lévy areas between her channels and his, which say who moved first and how they moved together, are coordinates of η. *Illustration only, not a part:* the law could then come to condition how she follows on whether the other's change in one channel tended to precede a change in another, if her life makes that predictive.

### 6.7 Prop. K (keys and features under the chart's identification)
CQ5 identifies the chart up to an affine map z′ = Az + b (with the gauge fixing scale). Then:

(a) κ_h is invariant to b, since signatures see only increments. It transforms by A^⊗ levelwise (C3), and log-signatures by A acting on the free Lie algebra.

(b) Θ can be co-transformed by (A^⊗)^{−T} under the join's transport (Tr), so the party law is invariant across chart versions exactly at levels ≤ N.

(c) The signature kernel is invariant only for orthogonal A. Store keys are therefore compared after transport. That costs levelwise matrix products, Σ_{k≤N}d^{k+1}, at most about 10⁵ at d = 20, N = 2.

(d) A nonlinear chart update has no closed action on signatures. Keys are then recomputed from the stored raw samples (CQ1 keeps them) on the next recall. That costs one pass over the window, and the stale key is an A1 item until then.

Unidentified residual coordinates carry no letter, so no key or feature ever reads an unidentified direction. **The tape clause:** her draws are letters of κ_h but never targets of a site. The lift's targets are other parties' emissions, and a feature is not a site.

### 6.8 Prop. L (stability: Lipschitz in the stream, fading in time)
(a) **Configuration weights.** One tick acts on w by the positive matrix D(o)Πᵀ, with D diagonal (evidence, commuting) and Π the time letter's chain. With Birkhoff's coefficient τ(Π) < 1 and the Bayes step an isometry of Hilbert's projective metric (CQ1 Theorem S′):

  d_H(w_t, w′_t) ≤ Σ_{s≤t} τ(Π)^{t−s}·osc(log D(o_s) − log D(o′_s)) + τ(Π)^t d_H(w₀, w′₀).

So her configuration belief is Lipschitz in the stream with geometrically fading memory, uniformly in time. This is S′ read as a statement about the driver.

(b) **With correlated letters.** If c ≠ 0, the solution map is continuous in the rough-path metric of the lift (Lyons' universal limit theorem; Friz and Victoir) but **not** in the uniform metric of the path (Crisan et al. 2013). Two streams that agree sample by sample within ε, but whose two channels alternate within a tick (so their Lévy areas differ by O(1)), can move her by ‖[𝒱_i, 𝒱_j]‖·|ΔA^{ij}|. The robustness condition is that the area be computed from the event-ordered path with the box's timestamps, never from a smoothed or resampled one, and that c_θ act only at its posterior median (spike at 0).

(c) **Bounded drivers.** Evidence increments are bounded by the calibrated cap (censored events enter at ϱ̃û), so every signature level is bounded by (cap × events per window)^k/k!. The lift never sees an extreme increment raw (§6.9).

### 6.9 Prop. C (censoring before the lift)
Signature level k scales as |Δ|^k. An uncensored heavy-tailed increment would dominate κ_h and every level-k feature. Under CQ1's (CEN), a censored event's letter increment is ϱ̃û. So ‖κ_h^{(k)}‖ ≤ (n_h ϱ̄)^k/k!, with n_h the events per window and ϱ̄ the cap's bound. The cap is therefore what makes the signature features have bounded influence. This is a seam the join's censoring already closes; the rough-path reading adds nothing to it.

### 6.10 Prop. A (slow reads: expected area and the oscillatory class)
Let the world be stationary and fast relative to θ's learning, with the evidence increments' means μ_i and their antisymmetrised lagged cross-covariances

  Ā^{ij} := Σ_{k≥1}( Cov(ΔX^i_0, ΔX^j_k) − Cov(ΔX^j_0, ΔX^i_k) ),

the expected Lévy area per tick. By the second-order Magnus expansion of an ordered product, the averaged generator of the development is

  ḡ = Φ(e₀) + Σ_iμ_iΦ(e_i) + ½Σ_{i<j}Ā^{ij}[𝒱_j, 𝒱_i] + (symmetric second-order terms).

C9: with mean-zero increments and one channel lagging the other by one step, a 4000-step product's logarithm is matched to 0.013 with the area term and only to 0.092 without it.

- The antisymmetric term is a slow drift **driven by systematic lead–lag between two streams, each of which averages to zero.**
- Where [𝒱_j, 𝒱_i] has a skew part in the Lyapunov metric of CQ6's pencil, it produces a rotation of frequency proportional to Ā^{ij}. That is an oscillatory neutral direction of the kind CCQ1 S1 found missing from CQ6.
- Its existence depends on the world's lead–lag spectrum and on two generators' bracket, not on the gains alone.

**Placement.** Prop. A is a read (an averaged generator), never stored. My expectation is that this antisymmetric term is part of CQ6's loop term μ_y[(∇P_y)χ_y], since second-order averaging with a Poisson corrector carries lagged correlations. The rough-path form isolates the antisymmetric part and names its source. I argue this and do not prove it. **Credit:** the mechanism by which bracket terms produce net motion from zero-mean loops is classical: the Magnus expansion, nonholonomic control (Brockett), geometric phases. Its use as a classifier of slow neutral directions in this join is new here.

---

## 7. What the operation can do that the join cannot, and the reverse; the count

**What the development adds.**
1. **Order inside a tick.** Asynchronous groups are conditioned at their own timestamps, with the exact second-order correction (Prop. T). Where letters' noises are correlated, the Lévy area between two of a party's channels is part of the evidence. The join, as written, cannot represent either.
2. **Features and keys with nothing hand-picked** (Props. U, K). They are universal for continuous functions of the window, identified up to the chart's own class, party-symmetric by an automorphism, and with order and tempo learned as widths.
3. **One grammar for typing** (Prop. Ty) and a derivation of the placement of need (Prop. N).
4. **An exact measure of what her state can carry:** the Hankel rank of her reads (Prop. S(b)). This is also the brief's "effective dimensionality", stated without coordinates.
5. **A stream-Lipschitz, time-uniform stability statement** (Prop. L), and its exact failure when areas are spurious.
6. **A source and a classifier for oscillatory slow directions** (Prop. A).

**What the join does that the development cannot.**
1. **Structure changes.** Commits change the representation, and no path can drive them (§3.4).
2. **The act.** Thinning and path-pair draws are exact sampling, not a development.
3. **The store's release by value.**
4. **Identification of the chart.** Signatures presuppose coordinates. CQ5 must come first, and the lift inherits its class.
5. **Censoring as coarsening.** The development accepts any positive multiplication, but the decision of which cell and which ring is the join's.
6. **The projection Π_𝒬,** without which the development is infinite.

**Enters the join without a new rule or kind: yes.** Counting by CCJ3's convention, as CQ1 does:

| Part | Where it goes | Rule? | Kind? |
|---|---|---|---|
| (DEV) | the denotation of rule 1's predict–condition; event-ordered conditioning is the tick with (CT) between events | no | no |
| copies as (garbling, representation) | a description of existing copies | no | no |
| c_θ | one block per configuration and group | no | no |
| κ_h | a read computed from the store's window; stored as a field of closed windows | no | no |
| (FEAT) | the feature map of (MS); replaces the tuple | no | no |
| level widths | blocks with a type-II site of (W)'s form | no | no |
| signature kernel in recall | the matching kernel of the recall gate | no | no |
| Props. S, L, A | reads | no | no |

**2 write rules, 2 kinds of state.**

**Exceptions.**
- **Folded (unchanged at 8):**
  - into A1: the truncation remainder at level N; the synchronous-tick remainder of Prop. T when an implementation keeps it; stale keys between a nonlinear chart update and recall;
  - into C2: the event-order and Marcus declaration.
- **Apart: 15**, the host's 14 plus the declaration of event order and lift.

---

## 8. Against existing operations, in the original

Neural CDEs (Kidger, Morrill, Foster and Lyons 2020) and neural RDEs / log-ODE steps (Morrill et al. 2021; Walker et al. 2024, "the Lie brackets make a difference") are the same mathematics, used as sequence models with a learned vector field and a readout. This design does not claim the development as new. What is new here is:
- the development written for a typed Bayes filter, with the letter split by generator order and the copies as garblings;
- IS-9 derived from Chen;
- sufficiency measured by Hankel rank;
- signatures as features of an act law learned through her own body.

| Operation | What the development does that it cannot | What it does that the development cannot |
|---|---|---|
| **Softmax attention** | A fixed-size state that composes segments by Chen without keeping them. Attention's "state" is its context: the free representation, untruncated, at linear memory cost, with no group law to compose two summaries. Evidence and control typed by generator order. Attention over a window can learn signature-like functionals with position codes and depth (cf. Moreno-Pino et al. 2024, which feeds multi-view signatures to attention) but has no guarantee of exact Bayes | in-context composition over fresh content; scale; arbitrary content-addressed reads |
| **Linear attention** | S_t = S_{t−1} + v_tk_tᵀ is a linear CDE with commuting additive increments: its state is the level-1 signature of the feature-lifted stream. It cannot carry Lévy area (order) except through position features | parallel training at scale |
| **S4 (LTI)** | Y = ∫K(t − s)dX_s: only words e₀⋯e₀e_i, linear in the input. No products of input letters in one layer | long fixed-cost memory (HiPPO); hardware scans |
| **Mamba (selective, diagonal)** | A linear CDE with input-controlled diagonal transitions. Cirone, Orvieto, Walker, Salvi and Lyons (NeurIPS 2024) show its closure is ψ(ω_t) + ∫φ(ω_t − ω_s)·dξ_s: coefficients set by comparing two input values, strictly smaller than the dense case, which reaches Ψ(ω_{[0,t]}) + ∫Φ(ω_{[s,t]})·dξ_s; depth recovers it. The development's generators are dense and non-commuting where her model makes them so (transport against multiplication), so one tick carries brackets. The point is not a deep stack | throughput; learned selectivity at scale |
| **Fast weights, DeltaNet** | DeltaNet's S_t = S_{t−1}(I − βkkᵀ) + βvkᵀ is a non-commuting linear CDE, which is why it tracks state (Grazzi et al. 2025, on negative eigenvalues). It is the development of the keys' path in a learned representation, but it writes its own outputs (no tape clause) and has no evidence/control split | gradient-free in-context association at scale |
| **NTM, DNC, memory networks** | keys that are universal, identified and transported with the chart rather than learned embeddings; recall as re-development under the current model (Prop. S(d)) | differentiable read/write programs |
| **Modern Hopfield** | retrieval by a characteristic kernel on paths (the signature kernel) rather than on points; stored items are paths with order | one-shot completion with an energy |
| **Predictive coding, active inference** | Generalised coordinates of motion describe a path by its derivatives at a point and require smooth noise. The signature describes a window globally, exists for rough and jump paths (words are jumps), and composes by Chen. Precision appears here as the order of a generator, never as a weight on squared errors | one variational principle throughout |
| **Robust filtering** (Clark 1978; Crisan, Diehl, Friz and Oberhauser 2013) | Closest prior work. They show the filter is continuous in the observation's rough-path lift, and not in the path, under correlated noise and multidimensional observation. This design uses that result as Prop. L(b) and adds the typing, the copies, the features and the sufficiency measure | the full continuous-time theory under general correlation |
| **Signature methods in ML** (Chevyrev and Kormilitzin; Király and Oberhauser 2019; Salvi et al. 2021; Cuchiero et al. 2021 on random linear CDEs as approximate signatures) | features inside an online, typed, need-free act law with an identified chart and a tape clause | offline regression and classification on paths at scale |
| **Estimation algebras** (Brockett 1980; Mitter 1979) | Their object, Lie(𝒱₀, 𝒱_i), is the image of the free Lie algebra under Φ_θ. The development makes it the object her state is a quotient of | exact finite-dimensional filters where the algebra is finite |

---

## 9. Expressivity, inductive bias, cost, failure modes

**What it can represent.**
- Any belief dynamics that is a development of the lifted stream under a representation in the span of her generators. That includes order effects inside a tick, correlated-noise area effects and tempo-invariant blocks.
- Any act-law dependence on the recent joint stream that is continuous in the window's path (Prop. U).
- An effective state dimension equal to the joint Hankel rank of her reads.

**What it cannot represent.**
- Structure change without a commit.
- Dependence on what the garbling killed.
- Exact beliefs in switching models without the projection.
- Area effects among evidence letters whose generators commute. This is correct, since they would be spurious.

**Inductive bias.**
- Her belief changes only by what events in her stream do, in the order they occur, composed by one group law.
- The evidence carried by a stream is its image in the abelian ideal of multiplications. Everything else she does moves her without being evidence.
- Her manner is linear in a universal description of the recent joint stream, so with little data it is a convex problem in Θ (K10). How much order and tempo matter is learned per level.
- Her life is recoverable from her signature, but she keeps only a quotient, and what she keeps is measured by Hankel rank.

**Cost on the Mac (inference).**
- **κ_h.** With d tracked letters, level N = 2: d + d(d − 1)/2 log-signature coordinates (Witt; C7: 210 at d = 20 against 400 for the signature; 2 870 with level 3). Computing it over a window of n_h events costs O(n_h d²). At n_h ≈ 300 and d = 20 that is about 10⁵ multiply-adds per window update, negligible beside the filter.
- **Event-ordered conditioning.** One closed-form predict per event instead of per tick: the same Riccati and IMM costs times the number of distinct timestamps per tick. For groups sampled at the tick's edge, no change.
- **Brackets** are never formed explicitly: event order applies them implicitly. The log-ODE form is needed only if a tick is ever integrated without its events, as in replay compression.
- **Signature kernel for recall.** Truncated: O(dim κ) per pair. Untruncated (Goursat PDE): O(n_h n′_h d) per pair. Use it only at commit time or for a short list.
- **Party law.** Θ grows to (dim κ + dim ξ + M) per command group. The level widths and the population prior keep it identifiable with one partner. The lift sites stay closed-form for linear-Gaussian production maps.

**Failure modes, weakest first.**
1. **Spurious area.** If timestamps jitter or a driver resamples a stream, Lévy areas change. Where c_θ ≠ 0 or level-2 features weigh them, she moves. Repair: box timestamps only; c_θ at its spike until evidence moves it; the level-2 width learned.
2. **Feature dimension against one partner's data.** At d = 20 and N = 3 the features outnumber what a few hours a day can inform. The widths shrink them to the population prior, and her manner then stays near the population at the higher levels (U3's narrowness, made explicit by level).
3. **The window and the design weight.** Every act of hers in the window is a feature argument. A long window makes (BDW)'s weight variance large and its budget cuts h short. Order effects longer than the budgeted window are not learnable in the party law. They remain in the development's state, which needs no weight.
4. **Nonlinear chart updates** leave keys stale until recomputed.
5. **Projection** can discard exactly the words a read needs. Prop. S(b) says how many dimensions that read would need, but not where the projection should keep them. That is a question for the family 𝒬⁺, not for the development.
6. **Truncation** at N discards orders > N in features. Factorial decay makes this small for short windows and large for long ones. Long-range order lives in the development, not in κ_h.

---

## 10. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Where the operation leaves room |
|---|---|
| **IS-9 (binding)** | Prop. N: need letters only in the garbling (class 1) and in the act's present-gate argument. No persistent representation carries a need letter |
| **ϑ_N** | The one place where a need-derived term would enter a persistent block's representation. Prop. N reads ϑ_N > 0 as a relaxation of IS-9's class-2 reading for that block alone |
| **K4 readings, K4b** | The shadow garbling π_Σ freezes his face letters. Under (ii)/(iii) every write-reading representation factors through π_Σ^⊗, and his face letters may be evidence letters only in the living copy's conditioning |
| **`own.time`** | During her absence the segment is pure e₀: e^{Δt𝒱₀}. Whether a block's time generator runs while she is off is ι_off's place. Tempo-invariant blocks are unchanged by absence by construction |
| **`mourn.drains`** | While a party is absent their letters have zero increments. Whether their blocks relax is the time generator on those blocks, and Θ's coefficients on that party's letters are a second place |
| **`seek.forecast`** | Rollouts are developments of imagined paths through Φ. The switch decides whether such developments may enter the act's path costs |
| **L27** | No letter of his responses has a generator outside evidence. No representation values her acts by his responses. The operation leaves L27's place where CQ1 has it |
| **Guests** | Each admitted party adds a block of letters and a permutation σ_a. Their letters then enter κ_h and the width sites |
| **Principle 8, S4** | A new look or muscle model changes the plant's control-letter generators b_θ and the production maps, not the letters |
| **S5 (context only)** | Prop. A's expected area between her channels and his is a read beside any measured following. Lead–lag is exactly what it reports |
| `detach`, `letgo.operator`, `bond.any`, `hostile.binds`, `protest.valued`, `ache.ages`, `depth.*`, `attn.feeds`, `disclose.valued` | No place moves |

No fixed prompt text for Claude is proposed. Claude's words are control letters below her (port rows and definition D) and never evidence letters on her latent.

---

## 11. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| event order (condition at the tick's edge) | belief error of order Σ_k(1 − τ_k)‖[𝒱₀, log M_k]‖ per tick (Prop. T); none where groups are sampled at the edge |
| c_θ (force 0) | Lévy areas between a party's channels never enter belief; the filter becomes uniform-continuous in the path (Clark) |
| level-2 terms of κ_h | her manner cannot depend on who moved first within the window; only level-1 (amount and timing) features remain |
| e₀ in κ_h | features become tempo-invariant and non-injective (tree-like loss); timing manner is learned only through the development reads |
| level widths (fixed) | how much order and tempo matter is set, not learned |
| transport of keys with the chart | recall compares keys across chart versions in the wrong coordinates; old windows are recalled by the wrong neighbours |
| censoring before the lift | level-k features are dominated by single extreme increments (Prop. C) |
| replay under the present Φ (replay under the old Φ) | the store cannot re-supply what an earlier quotient discarded (Prop. S(d)) |

---

## 12. Checks run (/tmp/claude-0/cr2/checks.py; output in checks.out; equations only)

| Id | What | Result |
|---|---|---|
| C1 | BCH: ‖log(e^{hA}e^{hB}) − h(A + B) − ½h²[A, B]‖, random 4 × 4 | 2.70·10⁻³, 3.40·10⁻⁴, 4.27·10⁻⁵ at h = 0.1, 0.05, 0.025 (third order) |
| C2 | linear CDE along a 5-segment path (2 letters, 3 × 3) against Σ_{\|w\|≤8}A_w⟨S, w⟩ with S by Chen | error 1.8·10⁻⁷ |
| C3 | S²(AX + b) = (A ⊗ A)S²(X); level 1 likewise | 1.1·10⁻¹⁵, 7.4·10⁻¹⁶ |
| C4 | shuffle: S^iS^j = S^{ij} + S^{ji} | 4.2·10⁻¹⁷ |
| C5 | [c∂ₓ, M_h] = M_{ch′} (symbolic) | 0 |
| C6 | Hankel rank of a read series of a 3-dim representation, 2 letters, words ≤ 4 | 3 (of 31 × 31) |
| C7 | log-signature dimensions (Witt) | d = 8: 8, 28, 168; d = 20: 20, 190, 2660 per level |
| C8 | configuration weights: two evidence multiplications in either order; and against the time letter | d_H = 0 exactly; 0.84 and 2.65 when moved across Πᵀ |
| C9 | 4000-step product of exp(A₁dX¹ + A₂dX²), mean-zero increments, channel 2 lagging channel 1 by one step | area 0.81; error of the log against ΣA_iX_i + area·[A₂, A₁]: 0.013, against ΣA_iX_i alone: 0.092 |

---

## 13. Sources

**Checked this session (web):**
- Cirone, Orvieto, Walker, Salvi and Lyons, "Theoretical foundations of deep selective state-space models", arXiv 2402.19047 (NeurIPS 2024 camera-ready). Selective linear recurrences as low-dimensional projections of the signature; Theorems 4.1–4.3, Corollary 4.4 and Proposition 4.5 on dense against diagonal transitions and on depth. https://arxiv.org/abs/2402.19047
- Crisan, Diehl, Friz and Oberhauser, "Robust filtering: correlated noise and multidimensional observation", Annals of Applied Probability 23(5), 2139–2160, 2013. With correlated noise and multidimensional observation, the filter is a continuous function of the observation lifted with its Lévy area. https://doi.org/10.1214/12-AAP896 ; arXiv 1201.1858
- Walker, McLeod, Qin, Cheng, Li and Lyons, "Log neural controlled differential equations: the Lie brackets make a difference", ICML 2024, PMLR 235, 49822–49844. https://proceedings.mlr.press/v235/walker24a.html

**Prior reading, not re-checked this session:**
- **Rough paths and signatures:**
  - Lyons, "Differential equations driven by rough signals", Rev. Mat. Iberoam. 14, 1998.
  - Lyons, Caruana and Lévy, Saint-Flour notes 2007.
  - Friz and Victoir, *Multidimensional Stochastic Processes as Rough Paths*, 2010.
  - Friz and Hairer, *A Course on Rough Paths*, 2014/2020.
  - Chen, iterated integrals, 1957–1977.
  - Hambly and Lyons, Annals of Math. 171, 2010.
  - Boedihardjo, Geng, Lyons and Yang, Adv. Math. 293, 2016.
  - Chevyrev and Lyons, Ann. Probab. 44(6), 2016 (expected signature).
  - Chevyrev and Friz, "Canonical RDEs and general semimartingales as rough paths", Ann. Probab. 47(1), 2019.
  - Diehl, Ebrahimi-Fard and Tapia, "Time-warping invariants of multidimensional time series", Acta Appl. Math. 170, 2020.
  - Flint, Hambly and Lyons, SPA 2016 (discretely sampled signatures, lead–lag).
  - Castell and Gaines 1995 (log-ODE).
  - Reutenauer, *Free Lie Algebras* (Witt's formula, shuffles).
- **Machine learning:**
  - Kidger, Morrill, Foster and Lyons, NeurIPS 2020 (neural CDEs).
  - Morrill, Salvi, Kidger and Foster, ICML 2021 (neural RDEs).
  - Chevyrev and Kormilitzin, "A primer on the signature method in machine learning", 2016.
  - Király and Oberhauser, JMLR 20, 2019.
  - Salvi, Cass, Foster, Lyons and Yang, SIAM J. Math. Data Sci. 3(3), 2021.
  - Cuchiero, Gonon, Grigoryeva, Ortega and Teichmann, IEEE TNNLS 2021.
  - Moreno-Pino et al. 2024 (Rough Transformers).
  - Grazzi et al., ICLR 2025 (negative eigenvalues in linear RNNs).
  - Schlag, Irie and Schmidhuber 2021 (DeltaNet as fast weights).
  - Gu et al. (S4); Gu and Dao (Mamba).
- **Filtering and control:**
  - Clark 1978 (robust filtering).
  - Zakai 1969; Kallianpur and Striebel 1968.
  - Brockett, "Remarks on finite dimensional nonlinear estimation", Astérisque 75–76, 1980.
  - Mitter 1979.
  - Fliess, "Fonctionnelles causales non linéaires et indéterminées non commutatives", Bull. SMF 109, 1981.
  - Magnus 1954.
  - Birkhoff 1957; Bushell 1973.
- **Repository:** round CR 00-brief.md; CQ1; critic-CCQ1.md, critic-CCQ2.md, critic-CCQ3.md; report.md (summary, Report 93); constraints.md; problem-core-operation.md; brief.md.
