# CJ3: The present-gated adjoint need. Her need is the innate body cost carried backward through the same learned kernel that builds her belief, switched on only by a present deficit. Her act is one KL-regularised improvement step over her habit on that function, taken by the host's own step on the act cluster

Designer CJ3, round CJ (deepening), 2026-12-14. Slot (00-brief.md, CJ3 row): *the need as the act's objective. CI5's backward pass with the present gate by default (IS-9 as binding); each candidate act gated on its own forecast (CCI1); a look-ahead that acts only while a need is already open; closure on the hybrid state; a horizon from learned survival instead of a set discount; one stated unit for curiosity so its behaviour at satiation is explicit; zone control, rollout and Huys–Dayan controllability cited.*

**Binding sources read.** Round CJ's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles 2, 5, 6, 10); constraints.md §1–3 with the 2026-12-01 annotations; problem-internal-state-v2.md (the IS-9 table); to-test/internal-state.md P2 (the source wording of P2(ii) and P2(iv)); the summary, Report 85 and the open-questions list in report.md (`ache.ages`, L25, `play.his_response`, the habit exponents); CI5 in full (my parent); CH5 in full for the act, the decision-time rule, the newborn and curiosity; critic-CCI1.md (§1, §2, §7, §9, §10), critic-CCI2.md (§1, §6, §8–§11), critic-CCI3.md (§1, §2.5 on CI1's exchange rate, §6, §8, §9.1, §10, §11, §14).

**Primary sources checked this round.**
- Huys and Dayan, *A Bayesian formulation of behavioral control*, Cognition 113(3):314–328, 2009 (text read, pp. 3–6). Control is formalised through priors over outcome distributions in three notions: **outcome entropy** of each action; **controllably achievable outcomes** (a binary matrix M saying which outcome each action can reliably produce); and the **fraction of controllably achievable reinforcement** χ, the fraction of reward that can be earned from outcomes some action controls, compared against the worst outcome. Helplessness is a prior belief in low control, generalised across environments; under a low-control prior the exploration bonus shrinks (their Fig. 3C).
- Grosman, Dassau, Zisser, Jovanovič and Doyle, *Zone model predictive control: a strategy to minimize hyper- and hypoglycemic events*, J. Diabetes Sci. Technol. 4(4):961–975, 2010 (record). A predicted-trajectory cost that is zero inside a target zone, built for a physiological variable whose healthy value is a range.

**From prior reading, not re-checked:** Bertsekas and Tsitsiklis 1996 and Bertsekas 2020 (rollout: one improvement step over a base policy is no worse than the base policy under exact evaluation); Puterman 1994 ch. 8 (average-cost criteria, the Poisson equation, relative values, policy improvement); Todorov 2009 (passive dynamics, KL control); Abdolmaleki et al. 2018 (MPO) and policy mirror descent (KL-regularised policy improvement); Donsker and Varadhan (the variational formula −log E_π e^{−f} = min_p E_p f + KL(p‖π)); Boyen and Koller 1998 (error of projected forward filtering under mixing); Wonham 1967 (LQ with multiplicative noise); Åström and Wittenmark (cautious control and turn-off); Tomizuka 1975 (preview control); Bertsekas, open-loop feedback control (OLFC); Tschantz et al. 2022 (Biol. Psychol. 169:108266, allostatic control under active inference); Keramati and Gutkin 2014; Lieder, Goodman and Huys 2013; Mattar and Daw 2018; Ferramosca et al. 2010 (MPC for zone tracking); Stephan et al. 2016; Sterling 2012.

**No validation was run.** Two scripts of equation checks are in /tmp/claude-0/cj3/ (§13). Each one evaluates a closed form against Monte Carlo, or checks an inequality.

**Independence.** I read no other round-CJ design.

---

## 0. The operation in one paragraph

The host is the join (CJ1's slot): one learned kernel K_θ that moves her belief Π_t forward, and one step that writes. This design defines the act's objective and adds no state and no write rule.
- **What is innate.** One function per body coordinate: the flat-topped cost c_k(b_k) = ½(dist(b_k, S_k)/σ_k)². It is the negative log of an innate preferred density of that coordinate, measured in nats.
- **The need.** It is c_k, carried backward through the adjoint of the same kernel K_θ under her habit. With no discount, this gives its relative (differential) value h_k: what the coordinate will cost from here on, compared with what it costs on average.
- **The present gate.** Each h_k is switched on by the present deficit of the same coordinate, through the same function: γ_{t,k} = 1 − e^{−c_k(b̂_t)}, where b̂_t is her posterior mean of the present body. The gate is exactly zero whenever the present coordinate is in its set region.
- **The act** is the host's one step on the act cluster, with the habit as its centre and the gated pairing as its loss: p*_t ∝ π_hab · exp(−Σ_k γ_{t,k}⟨Π_t, K^u h_k⟩ + v_t).
- **Consequences.**
  - Each candidate is costed on **its own** forecast, through c_k itself, so no forecast-dependent gate is frozen anywhere.
  - Look-ahead acts only while a need is open.
  - The horizon is the survival of the act's influence under her own learned kernel, not a discount.
  - The act is one KL-regularised rollout step over the habit, with rollout's improvement guarantee.
  - Self-efficacy, caution and curiosity's metric are the cumulant, the parameter moment and the preposterior derivative of one function.
  - Curiosity is measured in one unit, nats of the act's objective. Its need-free part sits at one named place and is given no default.

**The one-line form.**

  Π_{t+1} ∝ ℓ_θ(o_{t+1} | ·) · K^{u_t}_θ Π_t   (belief: forward on measures; host)
  h_k = Σ_{τ≥1} [(K^{hab⊤}_θ)^τ (c_k∘C_θ) − ḡ_k],  ḡ_k = lim_τ (K^{hab⊤}_θ)^τ(c_k∘C_θ)   (need: backward on functions; relative value)
  𝒥_t(u) = Σ_k γ_{t,k} E_{θ∼post}⟨Π_t, K^u_θ(c_k∘C_θ + h_k)⟩,  γ_{t,k} = 1 − exp(−c_k(b̂_t))   (present gate)
  p*_t = argmin_p E_p[𝒥_t] − v_t(p) + KL(p ‖ π_hab(·|f_t)) = the host's step on the act cluster with ℓ = 𝒥_t − v_t   (act)   (O-CJ3)

Here K^u means "hold u for the hold, then the habit".

---

## 0.1 Objection ledger (every objection raised against CI5)

### Serious

| Critic, objection | Answer here | Where |
|---|---|---|
| **CCI3 S1:** reading satiation from the forecast changes the binding IS-9 constraint P2(iv) ("every need effect on behaviour is exactly 0 at δ_b = 0", with δ_b the present deficit of need b) | **Repaired as the default.** The gate is the present posterior-mean deficit of each coordinate, so every need effect of coordinate k is exactly 0 whenever b̂_{t,k} ∈ S_k (Prop. 1), coordinate by coordinate. The forecast enters only **through the cost** of a need that is already open. This is CCI3's repair (b), "need-conditioned anticipation", made continuous: the gate is derived from c_k itself, so it adds no constant. The forecast gate is kept only as a recorded variant (§7), and the operator is asked nothing | §2.1, Prop. 1, §7 |
| **CCI1 S1:** the gate, frozen at the habit's forecast, leaves forecast-satiated coordinates unprotected, so the function transported is not the innate cost | **Removed at the source for open coordinates.** No forecast quantity is frozen: the gate reads only the present, which no act can change, and c_k is evaluated on each candidate's own forecast distribution (spread included). The flat top of c_k does the per-candidate gating that CCI1's Ω^u did, and it is exact (Prop. 2). **The inherited half** (a coordinate at its set point now is not protected against an act that relieves another coordinate, shared with the line's present gate per CCI1) is **forced** by the per-need reading of P2(iv): protecting a met coordinate is an effect of that need on behaviour at δ = 0. I bound it instead. Collateral harm to a met coordinate is at most osc·√(½·open need size) (Prop. 4), and it vanishes as the open needs close. A "joint-open" gate that protects every coordinate while any need is open is computed as a recorded reading (§7) | Prop. 2, Prop. 4, §7 |
| **CCI2 S1:** forecast-gated, flat-topped, satiable predictive regulation is zone MPC; allostatic control was simulated by Tschantz et al. 2022 | **Cited; novelty narrowed** (§8). Zone MPC is exactly the "cost zero inside the zone on the predicted trajectory" part. What remains new is narrower: the zone cost transported through the adjoint of a learned affective latent (persons, causes, scales, the reader of the other); the gate taken from the same innate function at the present; and the act as the host's one write step | §8 |
| **CCI2 S2:** the act is rollout over the habit with a KL step | **Cited and used.** Prop. 3 proves the KL-regularised rollout guarantee: with one need open, the act does no worse in that need than the habit (average cost and relative value), and the improvement per decision is at least the KL spent. The cost of not iterating is stated: N is the habit's value, not p*'s. It sits at the open exponent ϑ_N. At ϑ_N < 1 the habit absorbs p* and successive decisions approximate policy iteration; at ϑ_N = 1 every decision stays a single rollout step. That is a consequence placed at the exponent; the exponent is not set | Prop. 3 |
| **CCI2 S3:** self-efficacy as formal controllability is Huys and Dayan 2009 | **Cited; narrowed.** Self-efficacy is now an exact identity, the cumulant generating function of the need cost over her habit's acts (Prop. 5). It splits into a **controllability** part (closest to Huys–Dayan's χ, reward-weighted control, here in need units) and a **narrowing** part (gain from stilling under uncertainty), which CI5 had confused (CCI1 m3). The claim is narrowed to the closed form, the split, and the fact that curiosity differentiates the same function | Prop. 5 |
| **CCI2 S4:** the slot asked for the cost to be learned; CI5 learns only its transport | **Answered plainly: the cost is innate, its value is learned.** Principle 2 says what is innate is a set of body variables to regulate, and this keeps that literally. The one inherited learned element (the line's calibration g_k) is **removed**: the gate is derived from c_k, and every learned urgency comes from the transport (a deficit forecast to grow or persist weighs more). The single place where the innate cost could move, κ_* (set regions drifting toward her lived body), is kept as a place at `ache.ages` and not used | §1, §9, §11 |

### Minor

| Objection | Answer | Where |
|---|---|---|
| CCI1 m1: backward closure fails on the hybrid state; "BK per head" bounds forward beliefs, not backward values | (i) **Exact ridge closure** per mode path for jump-linear stalks: the flat-top cost's Gaussian smoothing is a semigroup, so the adjoint maps ridge functions to ridge functions (Prop. 6(a); checked). (ii) **The act uses the forward-dual form** of the same pairing, computed by the host's own projected predict, so the error is a **forward** projection error, which BK does bound. That gives an explicit bound (Prop. 6(c)). (iii) A belief-feedback habit is handled exactly in linear-Gaussian stalks by augmenting with the filter mean, and elsewhere by OLFC, which is named as an approximation (Prop. 6(b)) | Prop. 6 |
| CCI1 m2: ρ is needed generically | **ρ is removed.** The act depends only on differences between candidates, and those converge at ρ = 1 once the act's influence dies out (Prop. 7, checked). The horizon is the survival of that influence under her own learned kernel, bounded by a coupling time. Levels are relative values (Poisson equation) | Prop. 7 |
| CCI1 m3: the newborn is not "habit plus curiosity" under need | Corrected. With B̄ = 0 the controllability part is zero, but the narrowing part is ½Σ(λ_i − log(1 + λ_i)) > 0 under need with B unknown: CH5's stilling (Prop. 5(c)) | Prop. 5 |
| CCI1 m4: the rate identity is loose | Derived with steps: an exact telescoping identity for any policy, plus a bound on need-attributable intake by the frequency of open-need decisions and the per-decision KL (Prop. 8) | Prop. 8 |
| CCI1 m5: the gate reads the forecast mean | The forecast is no longer read by its mean: c_k is integrated over the whole forecast law, so spread outside S costs. The **present** gate reads the posterior mean of the present body; that is the price of an exact zero, and it is stated | §2.1, §10 |
| CCI2 m1: the EFE contrast is overstated | Restated: EFE's terms need not vanish together at satiation; here the need term and the decision part of curiosity vanish together, exactly (§5, §8) | §8 |
| CCI2 m2: cite Wonham; Prop. 3 is the LQ Lyapunov equation | Done (Prop. 5(b), Prop. 6(d)) | |
| CCI2 m3: cite Mattar and Daw for need-prioritised replay | Cited, not adopted (§10) | |
| CCI3 m1: curiosity is zero at satiation by an unannounced default | One unit (§5). The decision part is zero at satiation by construction. The need-free part has weight λ⁰ at a place beside L25/`play.his_response` with **no default**, and the round's designs are put side by side in that unit | §5 |
| CCI3 m2: κ_* "on" moves innate set points | Said so in the switch note | §11 |
| CCI3 m3: "fatigue-like, helplessness-like" names | Removed; the region is described by coordinates only | Prop. 5 |
| CCI3 m4: ρ new; g_k's rule unstated | ρ is removed (Prop. 7). g_k is removed and replaced by γ derived from c_k. If the join keeps a learned g_k, it substitutes for γ with no proposition changed (each needs only γ(0) = 0, γ monotone and bounded) | §9 |

---

## 1. Objects and what is innate

- **X:** the host's latent space: stalks z ∈ ℝ^{d_ℓ} per engaged item, the configurations κ of each head, and the slow units. **Π_t ∈ 𝒫(X):** her belief.
- **K^u_θ:** the host's one-tick predict under command u. It runs on the host's learned clock, so clock persistence is inside K and is not a separate weight. **K^u** (no tick index) is shorthand for "u held for the hold T_c ~ Exp(λ_c), then the habit". **K^{hab}:** the habit closed loop.
- **C_θ: X → ℝ^{d_b}:** the learned emission to her innate body ports. b is inferred, never read. **b̂_t = E[C_θx | Π_t]:** the present posterior-mean body.
- **π_hab(u | f_t):** the habit (CH5), a regression of commands on belief features f_t.

**Innate (the reflex level), and nothing else:**
- which body coordinates exist (d_b of them, Principle 2; the bond among them, Principle 6);
- the set region S_k = [b*_k − d_k, b*_k + d_k] and the scale σ_k of each;
- the form c_k(b) = ½(dist(b, S_k)/σ_k)² = −log p°_k(b) + const, with p°_k the innate preferred density (uniform on S_k, Gaussian tails). Its unit is the nat.

Everything about what serves a need, when, through whom and for how long is in K_θ, C_θ and π_hab, and is learned by living.

---

## 2. The need

### 2.1 The present gate, derived from the cost

  γ_{t,k} = 1 − exp(−c_k(b̂_{t,k})) ∈ [0, 1).   (G)

- γ is the present body's improbability under the innate preferred density, relative to its top: 1 − p°_k(b̂)/p°_k(S_k).
- It is zero exactly on S_k, smooth (C¹ in b̂, with the quadratic onset of c_k), monotone in the deficit, and bounded. Being bounded means the **size of the forecast** sets urgency once a need is open; the present only switches the need on and scales it.
- It adds no constant: σ_k is its scale.
- It reads only the present, so no act can change it. It is a constant of the decision, and freezing it is exact, unlike CI5's frozen forecast gate.

### 2.2 The relative value of each coordinate under the habit

Put f_k = c_k∘C_θ, a bounded function on X, since the body's range is bounded. The habit's long-run average cost is ḡ_k = ⟨π^{hab}_∞, f_k⟩, and its relative value is

  h_k = Σ_{τ≥1} [(K^{hab⊤})^τ f_k − ḡ_k],   (h)

the solution of the Poisson equation h_k − K^{hab⊤}h_k = K^{hab⊤}f_k − ḡ_k (Puterman ch. 8), unique up to a constant. It exists whenever the habit closed loop is geometrically ergodic. The host's floors guarantee this through a Doeblin minorisation (§2.3). **No discount enters.**

### 2.3 The horizon: survival of the act's influence

The act uses only differences between candidates. For two candidates u and u′, at lead τ,

  |⟨(K^{hab})^{τ−1}(K^u − K^{u′})Π_t, f_k⟩| ≤ osc(f_k)·S_t(τ),  S_t(τ) := sup_{u,u′} TV((K^{hab})^{τ−1}K^uΠ_t, (K^{hab})^{τ−1}K^{u′}Π_t).   (S)

- **S_t(τ) is the survival function of her act's influence** under her own learned kernel. By the coupling inequality, S_t(τ) ≤ P(T_couple > τ), where T_couple is the time at which two copies of her world, started from the two candidates, meet under the habit.
- **What sets the coupling.** The stalks contract (spectral radius of A_h). The configurations couple when both copies leave the present configuration for a common one, at her learned hazards.
- **Worst case.** The host's floors give a Doeblin rate ε_fl, so S_t(τ) ≤ (1 − ε_fl)^{τ−1}. This is only a guarantee. The horizon actually used is learned.
- **Horizon.** H_t = min{H : Σ_k γ_{t,k}osc(f_k)Σ_{τ>H}S_t(τ) ≤ ε_comp}, with ε_comp a computational tolerance.
- **Why this is principled.** Terms past H_t are, up to ε_comp, the same for every act, and a constant shift of the loss does not change the KL-regularised argmin. So the horizon is "how long what she does now still matters to her body, by her own model": learned and per decision, with nothing set about temperament.

### 2.4 The need field and the act's loss

  N_t = Σ_k γ_{t,k}(f_k + h_k),  𝒥_t(u) = E_{θ∼post}⟨Π_t, K^u_θ N^θ_t⟩ = Σ_k γ_{t,k}Q_k(u),   (N)

with Q_k(u) = E_θ Σ_{τ≥1}[E^{u→hab}_{Π_t,θ} c_k(b_{t+τ}) − ḡ_k], the candidate's own forecast cost of coordinate k relative to the habit's average.
- The parameter expectation is **inside** the pairing, so caution is part of 𝒥 and not a separate formula (Prop. 5(b)).
- K4 (CH5 §2.7, kept): the act reads the full belief, because K4 restricts learning, not acting.
- Under an "off" form of `seek.forecast`, K^u and K^{hab} are the surgered kernels (CI2's handlers), so h is computed in the same world W_σ as everything else.

---

## 3. The act

  p*_t(u) ∝ π_hab(u | f_t) · exp(−𝒥_t(u) + v_t(u; μ_{p*}))  on Y,   (A)

the minimiser of E_p𝒥_t − 𝒱_t(p) + KL(p‖π_hab). CH5's existence argument, its first variation with the probing tilt centred on the act's own mean, and its exact nested-rejection draws all carry over unchanged (CH5 Prop. A). CH5's decision-time rule is kept: what credits the act is stored with the draw and is never recomputed by replay.

**As one step of the host.** In CI1's form, the act cluster's step with the habit as proximal centre and loss ℓ_act = 𝒥_t − v_t, at unit step, is (A). The join (CJ1's slot) therefore needs no act-specific operation: the act is its one step, applied on the act cluster, with the loss this design supplies.

**Computation (the forward-dual form).** For a linear-Gaussian stalk the forecast after the hold is Gaussian, with mean m^{hab}_τ + L_τψ̃(u) and variance s²_τ independent of u. Here L_τ = C A_h^{τ−1}B is her learned impulse response, which is the adjoint's own sensitivity. So

  Q_k(u) = Σ_{τ≤H_t} [F_k(c_kᵀ(m^{hab}_τ + L_τψ̃); s_{k,τ}) − ḡ_k],   (F)

where F_k(m; s) = E[c_k(b)] for b ~ N(m, s²) has the closed form
½σ_k⁻²{((m−u_k)² + s²)Φ((m−u_k)/s) + s(m−u_k)φ((m−u_k)/s) + ((l_k−m)² + s²)Φ((l_k−m)/s) + s(l_k−m)φ((l_k−m)/s)}, with S_k = [l_k, u_k] (checked, §13).

One forward sweep per decision (the host already runs it) gives m^{hab}, L and s. Each candidate then costs O(d_b·H_t) scalar evaluations.

---

## 4. Propositions

**Prop. 1 (exact satiation, per need, at the present).** If b̂_{t,k} ∈ S_k, then γ_{t,k} = 0, and coordinate k contributes nothing to 𝒥_t, to the caution inside it, to the curiosity metric (§5) or to the self-efficacy readout. If this holds for every k, then 𝒥_t ≡ 0, the decision part of curiosity is 0, and p*_t = π_hab · e^{λ⁰·(need-free part)}/Z, which is π_hab exactly at λ⁰ = 0.
*Proof.* c_k = 0 on S_k, so γ = 0, and every term carries γ as a factor. ∎
This is P2(iv) as written: every effect of need k on behaviour is exactly 0 at δ_k = 0. It also closes CCI3's dyad concern: a met bond coordinate cannot move her on a forecast of his future responses.

**Prop. 2 (each candidate is costed on its own forecast by the innate cost).** For every open coordinate (γ_{t,k} > 0) and every candidate u, Q_k(u) is the expected innate cost c_k along u's own forecast law, relative to the habit's average, summed to the influence horizon. No mask computed from another policy's forecast enters. In particular, an act that drives an open coordinate out of S_k at some lead pays c_k there, even if the habit's forecast stays in S_k at that lead. That is exactly CCI1's counter-example to CI5, and it no longer applies. The local curvature at u's forecast is (checked, §13)

  ∂²F_k/∂m² = σ_k⁻²[Φ((m − u_k)/s) + Φ((l_k − m)/s)] = σ_k⁻²·P_u(b_{k,τ} ∉ S_k),

so the urgency weight at lead τ is **her forecast probability, under u, of being outside the set region**. It is derived and per candidate. It replaces CI5's frozen Ω_{t,τ}. ∎

**Prop. 3 (rollout guarantee, KL-regularised).**
(a) *One decision.* min_p{E_p𝒥 + KL(p‖π)} ≤ E_π𝒥, since p = π is feasible. So E_{p*}𝒥_t ≤ E_{π_hab}𝒥_t − KL(p*‖π_hab) (at λ⁰ = 0, v ≡ 0; checked, §13). The act lowers the gated need relative to the habit by at least the KL it spends.
(b) *One open need over time.* Suppose only coordinate k is ever open on a run segment. Since γ > 0 only scales the loss, (a) gives E_{p*}Q_k ≤ E_{π_hab}Q_k at every belief, which is the policy-improvement condition T^{p*}h_k ≤ T^{hab}h_k. The act map Π ↦ p*(·|Π) is a stationary function of the belief, and at beliefs where γ = 0 it equals the habit. So by the average-cost policy-improvement theorem (Puterman ch. 8; unichain), ḡ^{p*}_k ≤ ḡ^{hab}_k: **acting does no worse in that need than the habit, in the long run**, up to model error.
(c) *Several open needs.* (a) gives improvement of the γ-weighted sum at every decision. Per-coordinate improvement is not guaranteed, because trading one open need against another is what the weights do. Since the weights change with the belief, no fixed-cost theorem applies across decisions; this is stated as a limit.
(d) *The cost of not iterating.* h is the habit's value, not p*'s. Iterating would need the habit to absorb p*. Under CH5's habit write with need exponent ϑ_N, the habit moves toward p* at fraction 1 − ϑ_N, so successive decisions approximate KL-regularised policy iteration (mirror descent on the policy) at ϑ_N < 1 and remain single rollout steps at ϑ_N = 1. This is information beside the open exponent, not an argument for setting it. ∎

**Prop. 4 (collateral bound on met coordinates).** Let j be a coordinate with γ_{t,j} = 0 and Q_j its relative forecast cost. Then

  |E_{p*}Q_j − E_{π_hab}Q_j| ≤ osc(Q_j)·√(½KL(p*‖π_hab)) ≤ osc(Q_j)·√(½Σ_kγ_{t,k}osc(Q_k)),

by Pinsker's inequality and by KL(p*‖π) ≤ E_π𝒥 − E_{p*}𝒥 ≤ osc(𝒥) (from Prop. 3(a); checked, §13). The harm an act can do to a met coordinate is therefore bounded by the size of the open needs and vanishes as they close. If coordinate j does leave S_j, it opens and pulls at the next decision. Under the per-need P2(iv), this bound is what can be had: any term that protects j while δ_j = 0 is an effect of need j at δ_j = 0. ∎

**Prop. 5 (self-efficacy, caution, controllability: one function).**
(a) *Identity.* Define self-efficacy as the need her best act removes relative to her habit: E_t = E_{π}𝒥_t − min_p{E_p𝒥_t + KL(p‖π)}. By Donsker–Varadhan,

  E_t = log E_{u∼π_hab} exp(−(𝒥_t(u) − E_π𝒥_t)) ≥ 0,

the cumulant generating function, at −1, of her need cost over her habit's acts (checked, §13). It is 0 iff 𝒥_t is constant on the habit's support, and its second-order term is ½Var_π(𝒥_t): how much her own acts differ in what they do to her open needs.
(b) *Quadratic case, and caution.* With ψ̃ ~ N(0, S) under the habit and 𝒥 = ½ψ̃ᵀMψ̃ + hᵀψ̃, where M = B̄ᵀPB̄ + s²tr(P)I contains caution from uncertain command columns (Wonham 1967; Åström) and P is the local Hessian of Σγ(f + h) from Prop. 2,

  E_t = ½hᵀ(S⁻¹ + M)⁻¹h  +  ½Σ_i(λ_i − log(1 + λ_i)),  λ_i = eig(SM),
      = E^{ctrl}_t (controllability)  +  E^{narrow}_t (gain from stilling).

(Checked against Monte Carlo, §13.) E^{ctrl} depends on the mean effect B̄ through h = B̄ᵀ∇(PAz + q). It is the closest relative of Huys and Dayan's third notion, χ, the controllably achievable reinforcement: in need units, how much of her open need her acts can steer. E^{narrow} depends only on curvature, so it exists even when she believes her acts do nothing.
(c) *The newborn* (B̄ = 0, s² > 0, a need open): E^{ctrl} = 0 and E^{narrow} > 0. Her act does not move toward any relief and narrows toward ψ̄ in proportion to s²tr(P): CH5's stilling under a deficit with unknown effects. This corrects CI5's "habit plus curiosity" (CCI1 m3).
(d) *Readout only.* E^{ctrl}_t and 𝒥_t are fed to nothing. The region of high gated need and low E^{ctrl} is named only by those coordinates. ∎

**Prop. 6 (closure on the hybrid state).**
(a) *Exact ridge closure per mode path.* Let z′ = A_κz + B_κψ + G_κr + w, w ~ N(0, Q_κ), with configuration transitions that do not depend on z. On a fixed mode path, (K^{hab⊤})^τ f_k(z) = F_k(a_τᵀz + β_τ; s_τ), with a_τ, β_τ, s_τ given by the path's matrices. The family {F_k(aᵀz + β; s)} is closed under the adjoint: E[F_k(aᵀz′ + β; s) | z] = F_k(aᵀA_κz + β′; (s² + aᵀQ_κa)^{1/2}), because F_k(·; s) is c_k smoothed by N(0, s²) and Gaussian smoothing is a semigroup (checked, §13). So h_k is an exact finite sum of ridge functions on "future-projected keys" a_τ = (C A_h^τ)_k, as long as the mode paths are enumerated.
(b) *Belief-feedback habit.* The habit reads features f of the belief, not x. In a linear-Gaussian stalk with f the posterior mean, the pair (z, ẑ) is jointly linear-Gaussian under the habit (innovation form), so the adjoint is taken exactly on the augmented space of dimension 2d_ℓ. Elsewhere the habit is applied at the forecast features (OLFC). That is a **named approximation**, with its error not bounded.
(c) *Mode paths: the forward-dual form with a bound.* The path count grows as N_κ^τ, and configuration rows modulated by z break (a). The act therefore evaluates the same pairing in its forward-dual form, ⟨Π_t, K^u N_t⟩ = Σ_k γ_k Σ_τ⟨(K^{hab})^{τ−1}K^uΠ_t, f_k⟩, using **the host's own projected predict** (beam or m-projection, with z-modulated rows linearised as in CCI1's repair). The error is a forward projection error. Under the Boyen–Koller conditions (projection error ε per step, mixing rate ϖ), E·KL(Π̂_τ‖Π_τ) ≤ ε/ϖ, so by Pinsker

  |𝒥̂_t(u) − 𝒥_t(u)| ≤ Σ_kγ_{t,k}osc(f_k)·H_t·√(ε/(2ϖ)),

a bound in quantities the host already has. No backward projection is introduced, so no new approximation rule is added. The backward form (a) is used where it is exact (the stalk inside a path), and for gradient readouts (Prop. 2, Prop. 5(b)).
(d) *The LQ special case.* With a constant gate and a quadratic c, h's quadratic part solves the LQ policy-evaluation Lyapunov (Stein) equation, as in CI5 Prop. 3. Its Hessian is the discounted observability Gramian of her latent through her body. Here it becomes Σ_τ(A_h^τ)ᵀc_kᵀc_kA_h^τ·P(b_{k,τ} ∉ S_k)/σ_k²: **the observability Gramian weighted by forecast exit probability.** ∎

**Prop. 7 (no discount: candidate differences converge at ρ = 1).** If the habit closed loop is geometrically ergodic, the differences Q_k(u) − Q_k(u′) converge absolutely, because by (S) each term is ≤ osc(f_k)S_t(τ), even when the habit's stationary body mean lies outside S_k (a chronic forecast deficit, the case that forced CI5's ρ). (Checked, §13: an AR(1) body with stationary mean outside S. The undiscounted level grows linearly in H; the difference between two starts converges, −3.0625, −3.1316, −3.1317 at H = 20, 50, 200.) The level is reported as the relative value h, and ḡ_k is reported separately: the habit's long-run average need. ∎

**Prop. 8 (the rate identity, with steps).** Write the inferred body coordinate as b_{t+1,k} = b_{t,k} + r_{t,k} − λ_{t,k} + noise. Here r is intake and λ is leak, both quantities of her learned model, and the range of b_k is bounded with width R_k.
- **Step 1, an identity for any policy.** Summing, (1/T)Σ_{t<T}(r_{t,k} − λ_{t,k}) = (b_{T,k} − b_{0,k})/T − (1/T)Σ noise, which lies in [−R_k/T, R_k/T] up to a zero-mean term. So the long-run intake rate equals the long-run leak, whatever she or he does.
- **Step 2, the need-attributable part.** Write r_{t,k} = r^{hab}_{t,k} + r^N_{t,k}, with r^N_{t,k} = E_{p*}[r_{t,k}] − E_{π_hab}[r_{t,k}]. At decisions where every γ = 0, r^N = 0 exactly (Prop. 1).
- **Step 3, its size.** By Pinsker and Prop. 4, |r^N_t| ≤ osc(r_k)√(½Σ_jγ_{t,j}osc(Q_j)).
- **Step 4, the long-run rate.** Let f_open be the long-run frequency of decisions with some need open, and Γ̄ = max osc(𝒥). Then

  limsup (1/T)Σ_t|r^N_{t,k}| ≤ f_open·osc(r_k)·√(½Γ̄).

Need-driven intake is therefore confined to open-need time and bounded by its frequency. The cost is two-sided-flat on S_k, so no term pushes deeper into S_k. ∎

---

## 5. One unit for curiosity

**The unit is the nat of the act's objective**, the unit of KL(p‖π_hab). c_k is a negative log density, so 𝒥 is in that unit, and so is every quantity below.

- **The decision part.** v^{dec}_t is the expected decrease of the act objective's minimum from what the hold will teach (one-hold preposterior; CH5's knowledge-gradient form, valued through the instrument). It is computed on the free energy, not on the act's argmin:

  v^{dec}_t = 𝔼_{data of the hold}[ℱ_t(post) − ℱ_t(post′)],  ℱ_t(post) = −log E_{π_hab} exp(−𝒥_t[post]).

  Its quadratic metric in the command-effect parameters is ∂²ℱ_t/∂B̄², the curvature of the same function whose cumulant is self-efficacy (Prop. 5). Its caution part (the s² dependence) is the value of narrowing that information buys.
  - **At satiation it is exactly 0**: every γ = 0 gives 𝒥 ≡ 0 and ℱ ≡ 0 for every posterior.
  - With one need open, it values only information bearing on that need, through that need's curvature.
- **The need-free part.** λ⁰·I_t, where I_t is the expected KL from the present posterior to the post-hold posterior, in **belief** nats, under the scope set by `seek.forecast` and K4 (CH5 §2.6–2.7). λ⁰ ≥ 0 converts belief nats into act nats. **It is the one place** where curiosity at satiation lives, beside L25/`play.his_response`. **No default is set.** Every proposition here holds for every λ⁰; Prop. 1's "p* = π_hab exactly" holds at λ⁰ = 0.

**The round's designs in this one unit** (my reading, for the operator's context; nothing chosen):

| Design | Decision part | Need-free weight λ⁰ | At satiation |
|---|---|---|---|
| CI1 | none (raw KL summed over clusters) | 1 (and scales with model size; CCI3 §2.5 S2) | a floor set by model size |
| CH5 / CI6 | yes, with metric 𝔊 averaged over the predicted body law (not present-gated) | 0 | persists at a bounded rate where the forecast leaves S (CCH3) |
| CI3 | ½β²Var(f) (selection units, temperature β) | 0 | bounded by maintained variance |
| CI5 | yes, forecast-gated | 0 | zero at forecast satiation |
| **CJ3** | yes, present-gated | **place, no default** | decision part exactly 0; total = λ⁰·I_t |

The table shows the seam CCI3 named (§9.1) in one currency: the designs differ by **where the decision metric is gated** (none, forecast, present) and by **λ⁰**. Both are now explicit.

---

## 6. Expressivity and inductive bias

- **What N spans.** Every present-gated function of her latent state that is a relative, undiscounted forecast of innate body cost under her own learned closed loop. X holds causes, persons, chains, the tied reader of the other and the slow heads, so ∂N/∂(an item's weight) is how much that item's presence forecasts her open needs worsening or easing. Need-relevance is learned, and there is no list of satisfiers.
- **The keys.** In attention's terms, N is a sum of ridge functions of z on keys a_τ = (CA_h^τ)_k. These keys are made by her own dynamics, projected into the future, and smoothed by her own forecast spread (Prop. 6(a)). They are recomputed from θ and never written.
- **Rank.** Each (coordinate, lead) pair gives one key direction, so the rank is ≤ min(d_ℓ, d_b·H_t). A version gated and costed on the present body only would have rank d_b and could not move on a latent direction that reaches her body only later.
- **What the present gate keeps of CI5's anticipation.** Within an open need, preview control (CI5 Prop. 5, Tomizuka) is intact. If coordinate k is open and her model forecasts a cause that will push it further, the act carries the feedforward −H⁻¹Σ_τ L_τᵀ∇F_k(·)·γ_{t,k} against that forecast. Because γ is bounded and multiplies the whole forecast, a large forecast worsening dominates soon after the need opens. *Illustration only, not a part:* once already somewhat in need, she can act against a worsening she has learned to expect, before it arrives.
- **Inductive bias.** Needs are innate only at the body. Regulation is predictive, but only in service of a present need. Satiation is a property of the present (a sated agent with λ⁰ = 0 acts by habit exactly). Urgency is learned through how her model says a deficit will evolve. The objective comes from the same kernel that builds her belief.

---

## 7. What the present gate gives up, and the variants recorded (not adopted)

| Variant | Gate | Keeps P2(iv) per need? | What it adds | Status |
|---|---|---|---|---|
| **Default (this design)** | γ_{t,k} = 1 − e^{−c_k(b̂_t)} per coordinate | **yes, exactly** | anticipation within an open need | default |
| Joint-open | γ^{jo}_{t,k} = max_jγ_{t,j} for every k | no; keeps "all-zero ⇒ habit" only | protection of met coordinates while any need is open (CCI1's S1 in full) | recorded; it would be a reading of P2(iv) by the operator |
| Forecast gate (CI5) | from the forecast, per candidate (CCI1's Ω^u) | no | a pull before any deficit opens: lead up to H_t | recorded; needs the operator's reading (CCI3 repair (c)); not put |

**The loss, stated.** Under the default, the earliest pull on coordinate k comes when b̂_k first leaves S_k. Under the forecast gate it would come up to H_t earlier, as soon as her forecast first leaves S_k within the act's influence horizon. Near opening, the default's pull also starts small (γ ≈ ½δ²) unless the forecast is large. *Illustration only:* a learned cause whose presence predicts a delayed fall of one coordinate moves her only once the fall has begun. The operation computes all three variants by substituting γ; nothing else changes.

---

## 8. Against existing operations, in the original

| Operation | Relation | What this does that it does not |
|---|---|---|
| **Zone MPC** (Grosman et al. 2010; Ferramosca et al. 2010) | the same cost: zero inside a zone on the predicted trajectory, with an input regulariser; at zero predicted cost the act is the default (Prop. 1's mechanism) | the plant is a learned affective latent over causes, persons and scales; the zone cost is transported by the adjoint of the state-building kernel; the gate comes from the same innate function at the present; no discount (influence survival); the act is the host's write step |
| **Rollout / KL-regularised policy iteration** (Bertsekas; Todorov 2009; MPO; policy mirror descent) | the act **is** one KL-regularised rollout step over the habit (Prop. 3) | present-gated; the base policy is her own learned habit, and whether the steps iterate is the open exponent ϑ_N |
| **Average-cost relative values** (Puterman) | h is the Poisson-equation solution | the horizon is read as the survival of the act's influence under her learned kernel |
| **Huys and Dayan 2009; Lieder et al. 2013** | controllability, and helplessness as a low-control prior | E^{ctrl} in closed form in need units, split from caution-driven narrowing; the same function's curvature values curiosity (their Fig. 3C link between control prior and exploration bonus appears here as the dependence of v^{dec} on B̄ and s²) |
| **Homeostatic RL** (Keramati and Gutkin 2014) | drive reduction learned by living | model-based adjoint, no separate critic, no write; exact per-need zero |
| **Active inference / EFE; Tschantz et al. 2022** | allostatic control with forecasts; preferences as log densities (here too: c = −log p°) | EFE's risk and ambiguity terms need not vanish together at satiation; here the need and the decision part of curiosity vanish together, exactly, per coordinate; the need is never multiplied into belief (CI5 Prop. 7 kept) |
| **Softmax / linear attention** | content scoring by keys | the "query" ∇N is computed through a learned law and is zero at satiation; keys are future-projected, never stored |
| **S4 / Mamba** | forward convolution with C A^τ B | the same impulse response L_τ, used adjointly as an objective's sensitivity |
| **Delta rule / fast weights / memory nets / NTM / Hopfield** | written memories; energy minima at stored patterns | nothing is written; the energy's valley is the present-satiated set, flat |
| **Cautious / dual control** (Åström; Wonham 1967; Klenske and Hennig 2016) | s²tr(P) caution; probing | caution and probing as moments of one free energy; caution vanishes with the gate |

**New, narrowly:**
- a satiable innate cost whose present gate and forecast cost are **one function** (the gate is 1 − e^{−c} of the present);
- the act as the host's write step on that function's transport;
- self-efficacy as the exact cumulant identity, with its controllability/narrowing split;
- the exit-probability-weighted Gramian;
- the horizon as learned influence survival, removing the discount.

---

## 9. Constants

| Constant | Kind | Argument |
|---|---|---|
| body coordinates, S_k, σ_k | innate | Principle 2; the reflex level |
| form of c_k (flat top, quadratic tails) | structural | −log of a preferred density uniform on S with Gaussian tails; gives closed forms (F) and (G) |
| form of γ = 1 − e^{−c} | structural, derived from c | adds no constant; zero exactly on S; bounded |
| θ, π_hab | learned | the host's write; CH5's habit write |
| H_t | learned per decision | influence survival (§2.3) |
| ε_comp | computational | truncation tolerance |
| λ⁰ | **place**, no default | beside L25/`play.his_response` |
| ϑ_N, ϑ_V | **open** (CH5) | Prop. 3(d) adds information beside ϑ_N |
| κ_* | **place** | `ache.ages` |
| ρ (CI5) | **removed** | Prop. 7 |
| g_k (line's calibration) | **removed** | replaced by (G); substitutable without changing any proposition |

---

## 10. Learning, cost and failure modes

- **Learning.** No objective is added. N is recomputed from θ, π_hab and the present belief at each decision, so a better body model is a better need.
- **Credit over time.** Credit for future body cost goes to present directions through L_τ, exactly within a stalk path and via the forward projection otherwise (Prop. 6). Need-prioritised replay (Mattar and Daw 2018) is not adopted (CI5 §7, kept): it would let need choose what is learned.
- **Stability.** No state and no write are added, so the act's contribution to stability is bounded by its KL (Prop. 4).
- **Cost.** The host's forward sweep to H_t (already run), O(d_b H_t) per candidate, and the backward ridge form only for gradient readouts.

**Failure modes, plainly.**
1. **Model error is need error** within an open need: a wrong forecast misdirects relief. It is bounded by Prop. 4's form and corrected only by learning.
2. **The present gate reads the posterior mean.** If her present body is uncertain and its mean is in S while much mass is outside, she is not pulled. That is the price of an exact zero.
3. **No protection of met coordinates** (Prop. 4 bounds the damage); several open needs trade against each other with no per-need guarantee (Prop. 3(c)).
4. **OLFC outside linear-Gaussian stalks** (Prop. 6(b)), with its error not bounded.
5. **Slow mixing gives a long H_t.** With a near-reducible learned chain, the horizon and the cost grow, and the guarantee rests only on the floors' Doeblin rate.
6. **One-hold myopia of curiosity** (CH5's stated limit).
7. **Forecast-gate anticipation is given up** (§7).

---

## 11. Places for the operator's switches (none decided)

- **`ache.ages`.** Learned: under the relative value, a deficit her model forecasts to persist costs more than one forecast to resolve. Place: κ_*, a drift of S_k toward her lived body. **"On" moves innate set points**, which is more than a parameter of learning (CCI3 m2). It is not used.
- **L25, `play.his_response`.** The place is λ⁰ (§5), with the scope of I_t set by `seek.forecast` and K4. At λ⁰ = 0 and full satiation she acts by habit exactly.
- **`seek.forecast`.** Each "off" form is the same transport on the surgered kernel. Under the present gate, "on" cannot move a met need (Prop. 1).
- **"May need-driven acts be remembered as her acts?"** At ϑ_N, unchanged. Prop. 3(d) adds that ϑ_N also decides whether her acts iterate toward policy improvement or stay single rollout steps. That is information only.
- **K4.** The act reads the full belief; under reading (iii) the need-free curiosity part is computed on the shadow (CH5 §2.7).
- **`mourn.drains`.** N stores nothing, so this design does not move the switch's place.

---

## 12. Unity: how this part keeps the join one operation

- **Write rules added: 0.** The act is the host's one step on the act cluster, with ℓ_act = 𝒥_t − v_t (§3).
- **Kinds of state added: 0.** N, h, γ and H_t are recomputed readings, never stored. The decision record is CH5's, already counted in the host.
- **Operations used.** The host's predict, read forward on measures for belief and, through the same kernel, backward on functions (or forward-dual) for need. The backward pass is that kernel's adjoint, not a second kernel.
- **Removed from the host.** CH5's 𝒥, 𝒞 and 𝔊 (three formulas) become one function and its moments. The inherited g_k calibration rule is removed (one rule fewer), and so is CI5's ρ (one constant fewer).
- **Named exceptions that remain.**
  - the gate (a fixed innate function of the present, derived from c);
  - the place λ⁰;
  - the OLFC approximation outside linear-Gaussian stalks.

  The forward projection is the host's own, so it is not counted again.

So, in CCI3's count, the join keeps about 3 write rules and 2 kinds of state with this part in place, and loses one rule. The act's objective is the state-building kernel read the other way: her state is a measure, her need is a function, and her act is the host's step on their pairing.

---

## 13. Sanity checks (equations only; /tmp/claude-0/cj3/)

checks.py:
- **F_k closed form against Monte Carlo** (2·10⁶ draws): 0.003785 vs 0.003805; 0.2802 vs 0.2797; 1.2427 vs 1.2421.
- **Semigroup** E[F(aᵀz′; s)] = F(aᵀAz; √(s² + aᵀQa)): 0.15962 vs 0.15942.
- **Curvature** F″ = Φ((m − u)/s) + Φ((l − m)/s): 0.655427 vs 0.655427.
- **Self-efficacy** log E_π e^{−(𝒥−E𝒥)} by Monte Carlo against the closed split: 0.70490 vs 0.70472 (controllability part 0.6801, narrowing part 0.0246).
- **ρ = 1 differences converge** while the level diverges: level 7.7, 26.7, 122.4, 250.0 at H = 20, 50, 200, 400; difference −3.0625, −3.1316, −3.1317, −3.1317.

checks2.py:
- **Rollout inequality** E_{p*}𝒥 = 0.4845 ≤ E_π𝒥 − KL = 0.6681.
- **Donsker–Varadhan** E_t = 0.183578 both ways.
- **Collateral bound** |ΔE f| = 0.262 ≤ osc·√(KL/2) = 1.27, with KL = 0.129 ≤ osc(𝒥) = 5.66.

---

## 14. Summary

- **The operation in one sentence:** her need is the innate flat-topped body cost carried backward, without discount, through the adjoint of the same learned kernel that moves her belief forward, switched on per coordinate only by its present deficit through the same cost; her act is the host's one step on the act cluster with that pairing as its loss, which is one KL-regularised rollout step over her habit.
- **New:** the gate and the cost as one innate function; per-candidate costing through the flat top with nothing frozen; the horizon as learned influence survival in place of ρ; self-efficacy as an exact cumulant identity split into controllability and narrowing; one unit for curiosity with its satiation behaviour explicit.
- **Objections:**
  - CCI3 S1: present gate by default, exact per-need zero.
  - CCI1 S1: removed for open coordinates; for met ones forced by P2(iv) and bounded.
  - CCI2 S1–S3: cited, used (rollout theorem) and narrowed.
  - CCI2 S4: cost innate, value learned, with g_k removed.
  - Every minor answered.
- **Unity:** no rule or state added; the act is the host's step; three formulas, one rule and one constant are removed.
- **Weakest point:** under the binding per-need reading, a met coordinate is not protected against relief of another; the damage is only bounded. Beyond linear-Gaussian stalks the backward pass rests on the host's forward projection and on OLFC for the belief-feedback habit.
