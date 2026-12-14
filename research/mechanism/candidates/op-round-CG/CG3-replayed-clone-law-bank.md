# CG3: The replayed clone law bank. CF6's bank with contentless places as its order layer, items as their bindings, and replay as the same descent the waking tick begins

Designer CG3, round CG (a deepening round), 2026-12-14. Slot (00-brief.md, CG3 row): *replay in the line. CF2's replay written once on CF6's own statistics: replace, not add; an exact gain; re-entry into the present belief; structural moves (clone-structured order nodes; split and merge) in the same objective; a descent that holds for the filter actually run; Mattar–Daw and state-splitting cited; how strength of feeling is kept apart from uncertainty (CCF3).*

**Binding sources read.** Round CG's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); the summary, Report 82 and the open-questions list in report.md; CF6 and CF2 in full; critic-CCF1.md (summary, X1–X6, §4 on CF2, §8 on CF6, §9–§10), critic-CCF2.md (§3 on CF2, §7 on CF6, §8–§11), critic-CCF3.md (summary, §3 on CF2, §7 on CF6, §8, §10–§13). problem-internal-state-v2.md and constraints.md §1–3 are binding as CF6 and CF2 carry them; I add nothing to what the operation reads or writes.

**No validation was run.** No simulation, scripted partner, gate or benchmark. The only computations are eight checks of single equations (K1–K8, §14) in /tmp/claude-0/cg3/checks.py.

**Independence.** I read no other round-CG design.

**A word on names.** CF2's contentless map nodes are called **places** here, so that "node" stays free for the causal node that his responses must be (CCF3 §8.1). An **item** is CF6's item: content plus a law of change.

---

## 0. The operation in one paragraph

Her state is CF6's bank, with one change of coordinates and one added mode. **The change:** in each head the hidden variable is a **place**. A place has no content. It carries only order: a row of Gamma leaving rates to its listed successors, with Beta loadings and a lived, zero-mean command modulation (CF6's row, written per destination). Each place points to one **item** through a many-to-one **clone map**. The item carries what the place stands for: a schema-level content, a per-context offset of that content, and a dynamic part with its MNIW law (CF6's item, made hierarchical over contexts as in CF2). Several places that point to one item are its **clones**. They share content and law and differ only in what follows them. A **binding context** is one more coordinate of the joint configuration, so the beam holds (context, place per head) jointly. **The added mode:** one operation Φ, a block step of one variational free energy 𝔉 over a store of recent stretches, runs in two modes. **Awake,** the block is the new tick: CF6's tick runs unchanged, and its expected statistics are added. **In replay,** the block is a stored stretch: a structured forward–backward sweep starts from the posterior the awake filter wrote for that stretch, its statistics **replace** what the stretch contributed before, the parameters take a monotone step, clones and contexts are split or merged only when 𝔉 falls, and the open stretch is replayed last, so that its final marginal becomes her present belief. Every step of replay lowers 𝔉 for the transition actually used and the filter actually run. The certainty she holds and acts on is not the free energy's internal posterior. It is that posterior with its information cut to what the stored world data actually carry (Louis's identity; linear-response VB), so replay can move certainty between causes and sharpen it by hindsight, but never create it.

**The one-line form.**

  S_{t+1} = Φ_{awake}(t+1; S_t, u_t),  and, when the fast loop has budget,  S ← Φ_{replay}(open) ∘ Φ_{replay}(e_k) ∘ ⋯ ∘ Φ_{replay}(e_1)(S),  e_i chosen by gain × reoccupancy,   (O)

with u_t drawn by CF6's act (Act) and Φ_{replay} non-increasing in 𝔉 (Props. 2–3, 5).

---

## 0.1 Objection ledger

### Serious objections against CF2

| Critic and objection | Answer | Where |
|---|---|---|
| **CCF1 S1:** the descent and the "conjugate M-step" fail for the transition actually used (command logit inside a softmax, teleport mixture, digamma plug-in); re-entry can raise 𝔉 | The softmax is gone. The transition is CF6's competing-rate row written as **per-destination Gamma rates** plus a **teleport stream**, with three augmenting latents (event time within the tick, stream, loading component). Under them every expected log-likelihood is closed form, the rate blocks are exactly conjugate, and the two non-conjugate blocks (η, φ) take backtracked steps on concave objectives, or on a tight quadratic majoriser (Böhning-type). Every block step is a generalised-EM step on 𝔉. Re-entry is a replay of the open stretch, inside the descent | §2, §3.3, Props. 2, 3 |
| **CCF1 S2:** Prop. 5 covers one module at fixed other factors; the filter run is mean-field across modules and context | Context and all heads are **joint in the beam's tuple** (CCF1's repair (i)), so the discrete message has no mean-field coupling. Its forgetting is Birkhoff's over the product kernel, whose projective diameter is the **sum** of the heads' diameters (K2). A residual floor keeps supports from vanishing. The remaining coupling, through continuous contents, is stated as a small-gain condition with its constants, and left to CG1 | Prop. 6 |
| **CCF1 S3:** the `seek.forecast` place is empty (K = 0 under diagonal noise) | The host's law items give his responses a causal place upstream of her body. "Off" is the randomised interventional analogue on that place, with configuration weights untilted. On pure co-emission it equals "on" by construction | §5.2 |
| **CCF2 S1:** need-tilted replay is Mattar and Daw's on-policy Need | Accepted. Claimed only: gain as the exact free-energy decrease of a block re-smoothing (which extends value-backup gain to inference of structure, content and laws), the act's own occupation reused as reoccupancy, and re-entry. Prioritised sweeping and value of computation cited | §3.4, §7 |
| **CCF2 S2:** clone splitting is HMM state splitting (STACS; Ostendorf–Singer); merging is Stolcke–Omohundro | Cited. Claimed only: the split runs in replay on hindsight, entry-conditioned statistics of a **continuous-time leaving process**, so a clone is born when history predicts *where she goes next or how long she stays* (K4). The test is 𝔉's own change at a constructed feasible posterior, so it keeps the descent | Prop. 5, §7 |
| **CCF3 S1:** on discrete nodes, intensity cannot be told from uncertainty | Places carry *which*, items carry *how much and how it moves*. Three coordinates are separate: which place (discrete posterior), how far the dynamic part is displaced (a continuous mean), and how sure she is of that displacement (its certified covariance). Each can move with the others fixed | Prop. 8 |

### Serious objections against CF6 that touch this join

| Critic and objection | Answer | Where |
|---|---|---|
| **CCF1 S3 / X1:** the law updates add complete-data information when the regressor is latent, so the ledger fails | Every stored stretch also stores its **missing information**. The certified posterior keeps the free energy's means and cuts each block's information to the observed information, prior + Σ_e(complete − missing), conservatively in the family's own form. Replay replaces both statistics, so the ledger holds under replay (Q4 of CCF1 reproduced as K5) | §1.6, Prop. 4 |
| **CCF1 S4 / X3:** stability stated per block, not for the filter run (beam, sweep) | For this slot's descent: the beam is a family restriction, and replay's lattice contains the awake support, so the awake posterior is feasible and every sweep from it is a descent. For forgetting: Prop. 6, with the floor. The ISS statement is CG1's | Props. 3, 6 |
| **CCF1 S2, CCF3 S1:** the satiation habit is never learned by living and decides an open question | The habit write carries CCF3's exponent ϑ on the density ratio, left open. Replay re-credits her acts to the places she was in by hindsight, but cannot create habit content (X4 holds under replay too). The three sources of content are named | §5.3 |
| **CCF1 S1, CCF2 S2, CCF3 S2:** (J-NDE) conditions on a co-effect; it is the interventional analogue at best | Adopted: untilted weights; edge intervention on the his-part → body-part coupling inside law items; equality with total effect on content co-emission. Named the randomised interventional direct effect | §5.2 |
| **CCF2 S1 (CF6):** (M) is a common quadratic Lyapunov function; the modulation is covariates in transition intensities | Cited where used. New use here: (M) enters replay's law step as a **convex constraint**, and the step is the free-energy projection onto it (a convex quadratic program in the posterior's own metric), which keeps the descent | Prop. 2(d) |
| **CCF3 m1 (CF6):** replay is constrained more strictly than needed | Replay writes item statistics, replace-not-add, under the certified ledger | §3, Prop. 4 |

### Minors, answered in place
CCF1 on CF2: m1 the gain is a difference of free energies under the structured family, not one KL (§3.4); m2 counts against observed information (Prop. 4); m3 an instrument for command effects: the act residual ε_t is stored per tick, so whichever estimator the host uses, CF1's included, is replayed like any statistic (§1.5); m4 "a belief-driven act cannot keep a wrong belief alive" withdrawn and restated as forgetting along the realised sequence (Prop. 6); m5 Prop. 7(a) restated for a discrete content alphabet (Prop. 10); m6 the forgetting time given (K3: 1.28·10⁵ ticks, about 3.6 h at ε = 10⁻³ and β_min = 1/256). CCF2 on CF2: m1 Bakermans et al. 2025 and m2 Gershman, Blei and Niv 2010 and Sanders, Wilson and Gershman 2020 cited (§7); m3 the product-of-coefficients form replaced (§5.2). CCF3 on CF2: m1 need-tilted replay refining structure under a long deficit placed at `ache.ages` (§13); m2 as CCF1 m3; m3 as §5.2; m4 the appraisal is the host's, unchanged here (§5.4); m5 stationary counts: the host's discounts act on stored stretches and commute with replacement (Prop. 1); m6 re-entry as a jump: bounded (Prop. 7). CCF1 m3 on CF6: the metric P of (M) is fixed per refresh epoch, and replay does not move it (Prop. 2(d)).

---

## 1. Objects

Everything CF6 §1 defines is kept (ticks, typed blocks 𝒱 with the cut set 𝒱_u, her command u ∈ Y and its innate lift ψ, the plant, heads in two layers, the clock, the appraisal block 𝒱_A, the habit, keys and addressability, (L1⁺)). What changes is listed here.

### 1.1 Places, items, the clone map

Per head h:
- **places** s ∈ 𝒩_h, capacity S_h, with a null place s = 0;
- **items** ι ∈ ℐ_h, CF6's items (contribution, dynamic part z_ι, MNIW law K_ι, excess variability, drift, key, gate);
- the **clone map** κ_h : 𝒩_h → ℐ_h, many-to-one, with κ_h(0) = the null item. It is changed only by the structural moves of §3.5 and by recruitment.

Recruitment (CE1's, awake) creates an item together with one place that points to it. Splits create places, never items. So an item recruited for new content starts with exactly one place, and gains clones only when hindsight shows that its history predicts its future (Prop. 5).

### 1.2 Binding contexts and hierarchical content

A context c ∈ {1..C_t} (Chinese-restaurant prior, concentration α_c; capacity C_max) is one coordinate of the joint configuration. Its chain is sticky: stay with probability 1 − h_c per tick, switch to c′ ∝ use count or to a new context ∝ α_c (CF2 §2), with h_c Beta. The content an item adds in context c is

  θ_{c,ι} = θ̄_ι + δ_{c,ι},  δ_{c,ι} ~ 𝒩(0, diag ς²_h),   (H)

with θ̄_ι CF6's contribution posterior at schema level (with its frozen birth law and excess variability) and ς²_h the between-context spread (Inverse-Gamma, learned by empirical Bayes). The **law** K_ι and the dynamic part z_ι are shared across contexts. *Argued:* a law needs many transitions to be identified, so a per-context law would starve; how a cause moves is the more reusable half of what it is. A per-context law is the same hierarchical construction, available as one more structural move if evidence ever asks for it; it is not built.

### 1.3 Rows on places: per-destination rates

For place s and each listed successor s′ ∈ 𝒩_s (k_nb ≈ 16) and the remainder ⊥:
- a **leaving rate** λ_{ss′} ~ Gamma(a_{ss′}, b_{ss′});
- a loading φ_{ss′} ~ Beta (CF6), with exposure a_{ss′} = (1 − φ_{ss′})ε^w + φ_{ss′}ε^o_{s′}, where ε^o reads the addressability of the destination's item κ(s′);
- a command modulation m_{ss′}(u) = exp(η_{ss′}ᵀ(ψ(u) − ψ̄_s)), η_{ss′} ~ 𝒩(η̄, Λ_η⁻¹), prior mean 0 (CF6);
- an age e_s.

Each head also has a **teleport stream** of rate ε_h = ε_min + ε̃_h with destination law β_h (base measure over live places ∝ 1 + column count), ε_min > 0 structural, ε̃_h ~ Gamma learned from a prior at 0.

**Relation to CF6's rows (K6).** If λ_{ss′} ~ Gamma(a_{ss′}, b) independently with a **common** rate b, then K_s = Σλ ~ Gamma(Σa, b) and p_s = λ/K ~ Dir(a), independent of K. That is CF6's Gamma total × Dirichlet shares. Per-destination rates are that row when every destination has seen the same exposure, and they generalise it when loadings or modulation give destinations different exposures. CE1 Prop. 5(b)'s rule (share information accrues only where exposures differ) is then a property of the posterior, not a construction. The total and shares are kept as **reads**.

The event rate from s to s′ under command u is

  γ_{ss′}(u) = λ_{ss′}a_{ss′}m_{ss′}(u) + ε_hβ_h(s′),  Γ_s = Σ_{s′}γ_{ss′},   (G)

and the exact tick law is

  P(stay) = e^{−Γ_s},  P(s → s′) = γ_{ss′}·e^{f(Γ_s)},  f(Γ) = log ∫₀¹ e^{−Γσ}dσ = log((1 − e^{−Γ})/Γ).   (Tick)

This equals CF6's four-branch partition summed over the branches that land in s′ (one event, or two or more with the first event's destination), and it sums to 1 for every parameter value (K1b). f is convex, being the log of a Laplace transform (K1).

### 1.4 The joint configuration and the beam

J = (c, s_1, …, s_H). The message is CF6's beam B_t of joint tuples, now with the context as a coordinate, plus one **residual** tuple ρ that carries the pruned mass, with emission from the base predictive (baseline plus schema priors at inflated variance) and mass never below a floor ε_B. Per head the chain is CF6's directed coupled form (layer-2 heads conditional on layer 1). The emission is CF6's with (H):

  o^𝒱 = μ⁰ + Σ_h [θ̄_{κ(s_h)} + δ_{c,κ(s_h)} + C_hz_{κ(s_h)}] + ε,  on 𝒱 ∖ 𝒱_u, with R_A(f_w) on 𝒱_A.   (E)

### 1.5 The store

A set 𝓔 of stretches e = [t₀, t₁], L_e ≤ L ≈ 200 ticks, **never spanning her off-time**. A gap is always a boundary, and CF6's gap map (Gap) is part of the tag of the first stretch after it. Each stretch keeps:
- its feature streams on 𝒱 ∖ 𝒱_u, her commands u_t, her word features f_w, and, per decision, the act's quantities: Z_t, 𝒥_t(u_t) and the act residual ε_t = ψ(u_t) − E_{p*_t}ψ (for CF1's instrument, wherever the host uses it);
- its **tag**: the boundary message over joint tuples (with the residual), the boundary moments of the dynamic parts of items in that support, the clock's per-tick exposures Λ_t (held as known inputs; §3.3(f)), and the forgetting operator accumulated since t₁;
- its **statistics** Δ_e (§1.6), the entropy H(q_e) of the posterior that wrote them, the free energy F_e at that time, its occupation w_e over (context, place) and its missing-information summaries α_e (§1.6).

A stretch leaving the store freezes its current Δ_e into the compressed past Δ_past, as in CF2.

### 1.6 Statistics, the two posteriors, and the certified one

**Statistics.** Per stretch, expected complete-data sufficient statistics under its posterior q_e:
- rows: counts by destination, stream and loading component; exposures; event-time moments; for η, the event regressors and either the exact per-tick exposure terms or the moments Σs, Σs·x, Σs·xxᵀ of the majoriser (Prop. 2(c)); entry-conditioned leaving statistics for candidate places (§3.5);
- items: responsibility-weighted content moments per (c, ι) and per ι; law statistics E[xxᵀ], E[xz′ᵀ], E[z′z′ᵀ]; keys;
- contexts: use and switch counts;
- habit: the weighted regression moments (§5.3);
- appraisal: R_A's regression moments.

Global: Σ = Σ_prior + 𝒟(Δ_past) + Σ_e 𝒟_e(Δ_e) + Δ_open, with 𝒟_e the host's forgetting since e (row and law discounts toward thinned targets, gate refreshes). These are linear in the statistics (CE3 Prop. 2's semigroup), which is what Prop. 1 needs.

**Two posteriors over parameters.**
- r = M(Σ): the variational posterior, conjugate (or Gaussian for η, Beta for φ) in each block. It is a **coordinate of the free energy** 𝔉 and is used only inside Φ's E-step.
- r^cert: the **certified** posterior. It has r's means, and in each block b its information is cut to the observed information:

  ℐ^cert_b = ℐ_{0,b} + Σ_e 𝒟_e(α_{e,b}C_{e,b}),  α_{e,b} = clip_{[0,1]} λ_min(C_{e,b}^{−1/2}(C_{e,b} − M_{e,b})C_{e,b}^{−1/2}),   (Cert)

  with C_{e,b} the complete-data information that stretch adds to block b and M_{e,b} = Cov_{q_e}[score_b] its **missing information**. This is Louis's identity (observed = complete − missing; Louis 1982; Orchard and Woodbury 1972), taken in the conservative scalar form that keeps each family's shape: a matrix-normal evidence stays E ⊗ Σ⁻¹, a Gamma shape stays a shape. M is closed form: for the laws the score is Σ_tΣ⁻¹(z′_t − Kx_t)x_tᵀ with z Gaussian under the smoother, so its covariance needs only fourth Gaussian moments (Isserlis); for rows it is the variance of counts and exposures over the path posterior.

Everything outside Φ's E-step uses r^cert: CF6's predictive widths in the awake select step, the act's variances V_κ, the reads, the gate thresholds and Theorem S(c)'s ledger. *Why two:* mean-field variational posteriors under-state uncertainty along the directions coupled to latent variables, which is exactly X1. The standard repair keeps the variational means and corrects the covariance by linear response (Giordano, Broderick and Jordan 2015, 2018) or by supplemented EM (Meng and Rubin 1991); (Cert) is that correction in closed, conservative form. The free energy may be over-certain inside its own coordinates; the state she holds, acts on and reads out is not.

---

## 2. The one free energy

For a block b with commands u_b, observations o_b, a path J_b of joint tuples, the items' dynamic parts z_b, and the augmenting latents ξ_b (§2.1), conditioned on its tag:

  p(o_b, J_b, z_b, ξ_b | u_b, θ, tag_b),

the product of (Tick) per head in augmented form, the context chain, the dynamic parts' MNIW laws with her command in the regressor, and (E). Over the store and the open stretch,

  𝔉(Q, r; 𝒮) = KL(r ‖ p₀) + Σ_{b ∈ 𝓔 ∪ {open}} E_{q_b r}[log q_b(J_b, z_b, ξ_b) − log p(o_b, J_b, z_b, ξ_b | u_b, θ, tag_b)],   (F)

with 𝒮 the structure (places, clone map, contexts, listed successors). It is −log evidence up to the gaps of the family:
- the **block cut** at stored tags (CF2 §3);
- the **beam family**: q_b(J_b) is supported on a lattice B_{b,t} ⊂ {joint tuples} ∪ {ρ} at each tick;
- the **structured mean-field**: q_b = q(J_b)·Π_ι q(z_{ι,b})·q(ξ_b), with each factor's form free (Ghahramani and Hinton 2000's structured variational family for switching state-space models);
- r factorised by block.

### 2.1 Augmentation: the transition actually used, made exponential-family

For a tick in which the path leaves s for s′:
- σ ∈ [0, 1], the **event time** within the tick (in operational time, from the clock's exposure), with density ∝ e^{−Γ_sσ}, which recovers e^{f(Γ_s)} on integration;
- ℓ ∈ {row, teleport}, the **stream**, with weights ∝ (λa m, εβ);
- ϱ ∈ {w, o}, the **loading component** of a row event, with weights ∝ ((1 − φ)ε^w, φε^o).

A stay tick has σ ≡ 1 and no event. Given (σ, ℓ, ϱ), the complete-data log-likelihood of the tick is

  ℓ = row, ϱ:  log λ_{ss′} + log[(1 − φ)ε^w or φε^o_{s′}] + η_{ss′}ᵀx_t − σ Σ_{s″}λ_{ss″}a_{ss″}m_{ss″}(u) − σε_h,

with x_t = ψ(u_t) − ψ̄_s. Under the factorised r:
- E[λ] and E[log λ] are Gamma moments;
- E[a] is linear in E[φ];
- E[m] = exp(η̄ᵀx + ½xᵀΛ_η⁻¹x);
- E[log φ], E[log(1 − φ)] are digamma differences.

So E_{qr}[log p] is closed form for the transition as used: command modulation, loadings, teleport and exact tick law. **That is what CF2's (T) lacked** (CCF1 S1).

---

## 3. The operation Φ(b, mode)

### 3.1 Awake (b = the new tick)

CF6's tick runs unchanged: predict (the clock, the conservative projection, the chain under (G) with the age-conditioned stay), select on the beam, update on world-caused coordinates, test, using r^cert's widths. Its forward two-slices, the dynamic parts' one-step smoothed moments, the augmenting latents' expectations at those two-slices, and the content moments are written as Δ_t, and

  Δ_open ← Δ_open + Δ_t,  r ← M(Σ),  r^cert ← (Cert).

The awake filter is not required to be the exact partial E-step of (F). It is required only to leave, for the open stretch, a **feasible** member q^cur of (F)'s family: the forward chain joint q(J_{t₀})Π_tξ_t(J_{t−1}, J_t)/q_{t−1}(J_{t−1}) on the beam, times the dynamic parts' forward-smoothed Gaussians, times the augmentation posteriors. CF6's tick leaves exactly that. Its age-conditioned (Lomax) stay is a collapsed predictive that (F)'s uncollapsed family does not contain as a factor, which is harmless: q^cur is still a distribution over paths, and only feasibility is used (Prop. 3).

### 3.2 Replay (b = a stored stretch e)

1. **E-step with hindsight, from the awake posterior.** Start at q_e^cur, the stored posterior. Enlarge each tick's lattice to B^rp_t = supp q^cur_t ∪ {the top k_rp tuples under one backward pass}. Sweep the structured coordinates to convergence or budget:
   - q(J_e): forward–backward on the lattice, with the other factors' expected log-likelihoods (the contents' and dynamic parts' contributions subtracted head by head, as CF6's sweep does);
   - q(z_ι), for items in the support: Kalman smoothing with expected assignments as observation weights (Ghahramani–Hinton); items never assigned in e are propagated by their law, which is exact for them;
   - q(ξ): closed form (a truncated exponential for σ; Bernoulli for ℓ and ϱ).
2. **Replace, do not add.** Σ ← Σ − 𝒟_e(Δ_e) + 𝒟_e(Δ_e(q_e^rp)); Δ_e ← Δ_e(q_e^rp); store H(q_e^rp), the new missing-information summaries α_e and the occupation w_e.
3. **Parameter step** on r (§3.3), then r^cert ← (Cert).
4. **Structural moves** (§3.5) on e's hindsight statistics, each accepted only if 𝔉 falls.
5. **Re-tag** the next contiguous stretch's boundary from q_e^rp at t₁.

### 3.3 The parameter step, block by block, for the transition actually used

Every block step either minimises 𝔉 over that block exactly or is a backtracked step on it. That is generalised EM (Dempster, Laird and Rubin 1977; Neal and Hinton 1998), so 𝔉 does not rise.
- **(a) Rates λ_{ss′}, teleport excess ε̃_h, contents, schema level, spreads, keys' Normal–Gamma, laws' MNIW, context Beta and counts, habit and appraisal regressions:** closed-form conjugate optima from Σ. Rates are exactly conjugate because the exposure term −σλ·E[a]E[m] is linear in λ.
- **(b) Loadings φ_{ss′}:** the objective in the Beta family is n_o E log φ + n_w E log(1 − φ) − c·E[φ] − KL(Beta ‖ prior), with c = E[λ](ε^o − ε^w)·Σσ E[m]. It is concave in the point form (the proposal's mean is the root in (0, 1) of cφ² − (n_o + n_w + c)φ + n_o = 0, K7), and is taken as a backtracked natural-gradient step within the Beta family.
- **(c) Command modulation η_{ss′}:** the Gaussian-family objective n·η̄ᵀx̄ − Σ_tσ_tE[λa]exp(η̄ᵀx_t + ½x_tᵀSx_t) − KL is jointly concave in the mean and the Cholesky factor of S for this log-concave likelihood (Challis and Barber 2013). Take Newton steps with backtracking. The cost is per tick of lived exposure in that row. Alternatively, on the bounded set |ηᵀx − y₀| ≤ B (bounded by Y's compactness and the margin), the majoriser e^y ≤ e^{y₀}(1 + (y − y₀) + ½e^B(y − y₀)²) (K8) turns the term into stored moments of x, and the step minimises a bound tight at the current point (minorise–maximise; Böhning 1992). Both keep the descent.
- **(d) The common-metric margin (M) as a convex constraint.** With P fixed for the current refresh epoch (CCF1 m3), C_M = {K : ‖K_0‖_P ≤ 1 − ε₀, Σ_i max_Y|ψ_i − ψ̄_i|·‖K_i‖_P ≤ ε₀ − ε₁} is convex in the law's mean. With the MN covariance at its optimum, 𝔉 is a convex quadratic in the mean, ½tr(E(K − K*)ᵀΣ⁻¹(K − K*)) + const. So the constrained optimum is the projection of the unconstrained K* onto C_M in the posterior's own metric: a second-order-cone program, the exact optimum of 𝔉 over the constrained family. This **replaces CF6's ad hoc shrinkage of the command columns** by the projection that keeps the descent. It still errs toward no known effect, because it shrinks only command-column norms.
- **(e) Gate and forgetting.** The forgetting operators are applied to stored statistics, not stepped. A gate refresh is a change of the prior (the host's discount toward thinned targets), and it happens between replay steps, never inside one (Prop. 2(e)).
- **(f) The clock** is held at its stored per-tick exposures. Holding a block fixed is a valid coordinate (no step). Re-smoothing CE2's renewing speed would be the same Φ on its run-length chain, but its EP projections are not descents, so it is not claimed.

### 3.4 Which stretch: exact gain × reoccupancy

**Gain.** For stretch e under the current r,

  G_e = F_e(q_e^cur; r) − F_e(q_e^rp; r) ≥ 0,   (Gain)

which is exact and computed after replay. It is not one KL under the structured family (CCF1 m1). Its **first-sweep part** is exact and cheap: one forward–backward on the path factor with the other factors held gives

  G_e^{(1)} = KL(q^cur(J_e) ‖ q^{(1)}(J_e)) ≤ G_e,

because the path factor's coordinate optimum is the restricted posterior q^{(1)}, and the free-energy drop of a coordinate step to its optimum is the KL to it. The forward chain's joint is Markov, so the KL is a sum over two-slices: O(L_e|B|²).

**Preselection, without any E-step.** Two quantities are read from stored statistics alone:
- staleness [F_e(q_e^cur; r_now) − F_e(q_e^cur; r_then)]₊, which is linear in Δ_e for the exponential-family parts and O(L_e) for η's term;
- the hindsight left unspent when the stretch closed, KL(forward ‖ smoothed), written once by a backward pass at close (CF2 K3).

Their sum ranks candidates; G^{(1)} is computed exactly for the top few, and the best are replayed.

**Reoccupancy.** The act already computes, per decision, the normalised occupation ν_κ(p*_t) over configurations under the held intervention (CF6 (Occ)). Reuse it:

  R_e = Σ_κ ν_κ(p*_t)·w_e(κ),   P_e = G_e^{(1)}·R_e,   (Pri)

where w_e is e's hindsight occupation over (context, place per head) and κ is projected onto those coordinates. At rest, or while she does not perceive, ν is the stationary law of the habit chain. *Cited as imported:* this is Mattar and Daw's Need, the discounted future occupancy under the current policy (CCF2 S1), with her act distribution as the policy. Under a deficit the act tilts and ν follows, so stretches that lie where her acts would lead are replayed first. At satiation p* is habit, and replay is consolidation along habitual occupancy. The order of replay changes which local optimum 𝔉 reaches, never whether it descends.

### 3.5 Structural moves, in 𝔉

**Entry-conditioned leaving statistics.** At 10 Hz most ticks are stays, so the predecessor that matters is the place she **entered from**. For a candidate place s (the top few by staleness or by low row evidence), replay's forward–backward runs on the lattice augmented by the entry source g ∈ 𝒩⁻_s (listed predecessors, top k_h), at cost ×k_h on that place only. It yields, per entry group, expected departures n_{g,s,s′} and expected exposures C_{g,s,s′}.

**Split (a clone is born).** Partition the entry sources into g₁, g₂ by 2-medoids on their leaving profiles. Build the candidate structure 𝒮′: a free place s₂ with κ(s₂) = κ(s) (shared item, so the binding term is unchanged), entries from g₂ redirected to s₂, s's row and listed successors copied with statistics split by group. Construct q′ from q^rp by relabelling every path that entered s from g₂ as being in s₂ until it leaves. That is a deterministic map, so q′ is feasible and H(q′) = H(q^rp). Then

  Δ𝔉_split = −Σ_{s′} [ ev(n_{g₁ss′}, C_{g₁ss′}) + ev(n_{g₂ss′}, C_{g₂ss′}) − ev(n_{ss′}, C_{ss′}) ] + log κ_s,   ev(n, C) = log Γ(a + n)/Γ(a) + a log b − (a + n)log(b + C),   (S)

the Gamma–Poisson evidence of each destination's rate under (Tick)'s exposure (with the deflated counts of (Cert) when α < 1, which is conservative toward no split). Accept iff Δ𝔉_split < 0, then sweep. Because exposure enters ev, **a clone is born when history predicts where she goes next or how long she stays**:
- K4: same destination, 20 departures in 20 s from one entry group and 20 in 200 s from the other gives Δlog-evidence +19.7 nats (split);
- the same counts in equal exposure give −2.8 (no split).

That is the clone graph's phase-type timing (CF2 Prop. 7(b)) learned from dwell, not only from order.

**Merge (two clones become one).** Places s, s′ with κ(s) = κ(s′): relabel to one place, sum statistics, accept iff 𝔉 falls (Stolcke–Omohundro's merging; the Dirichlet case of Bayesian model reduction). A merge frees a place.

**Item merge.** Two items whose schema contents, laws and context offsets agree (Normal–Gamma and MNIW evidence): merge the items and union their places as clones. **Context merge:** two contexts whose offsets agree on shared items. **Births** happen awake only (CE1 recruitment, the CRP term).

**No pruning by disuse.** A place or context leaves only by merge into another or into the base law when its evidence says so. Whether disuse alone may remove it is `mourn.drains`, and CF6's reclaim rule at capacity (predictive value of re-entry) is kept as that switch's default (§13).

### 3.6 Re-entry: the offline pass moves the present

After a replay batch, the open stretch is replayed last: Φ(open, replay), steps 1–3, with the structural moves skipped. Her **present belief is the last-tick marginal of q_open^rp.** That marginal uses only data up to now (a backward message at the last tick is 1), so the present stays causal. The open stretch's statistics are hindsight statistics up to now. The next awake ticks continue from that marginal with forward conditionals, so the open stretch's posterior stays a feasible joint. Re-entry is therefore inside the descent (CCF1 S1's alternative repair), and it moves what she believes now: which context, where in each head's structure, how each bound item's dynamic part stands, and through them her act and her reads.

**When.** Replay runs when the fast loop has budget: between turns, at rest, and, only if the operator's `own.time` allows it, while she is not running (§13). The fast loop never waits for it (Principle 4's timing rule, applied to the core).

---

## 4. Derivations

### Prop. 1 (replacement conserves evidence weight, under forgetting)

For every block, replaying e leaves unchanged:
- the total expected count of transitions, Σ n (per head, L_e − 1 at weight 𝒟_e);
- the total responsibility weight on contents, the context use weight, the habit weight, and the law regression's sample weight.

Structural moves preserve them (splits divide, merges sum). *Derivation:* filtered and smoothed two-slices are both distributions over (J, J′) at each of the L_e − 1 transitions (CF2 K2). The same holds for the augmentations: each moving tick's ξ is a distribution. Replacement subtracts 𝒟_e of the old totals and adds 𝒟_e of equal new ones. 𝒟_e is linear, so **discounts commute with replacement**: a stretch replayed after its weight has aged by γ is replaced at that aged weight. That answers CCF3 m5 on CF2: drift is the host's forgetting, applied to stored statistics, not context churn.

### Prop. 2 (the parameter step is a descent for the transition actually used)

At fixed Q, each block step of §3.3 does not increase 𝔉:
- **(a)** conjugate blocks reach their exact coordinate optimum, because under §2.1's augmentation their expected complete log-likelihood is linear in their sufficient statistics;
- **(b, c)** φ and η take backtracked steps on objectives that are concave (φ in point form; η jointly in mean and Cholesky factor by Challis–Barber), or minimise a majoriser tight at the current point (K8);
- **(d)** the (M)-constrained law mean is the exact minimiser of a convex quadratic over a convex set;
- **(e)** forgetting and gate refreshes change the prior between steps, so the descent is stated per epoch of fixed prior. The free energy is re-referenced at each refresh, as in any tracking filter, and this is stated, not hidden.

*Why CF2's version failed and this one holds:* CF2's (T) put the command inside a softmax over successors and the teleport inside a log of a mixture, and it used the digamma plug-in as if it were the transition. Here the transition is a sum of Poisson streams, (Tick) is exact, and the three augmenting latents turn each log of a sum into an expectation of a log (Jensen with its optimal weights, which is the E-step for ξ). The command enters as a log-linear rate, whose expected exponential is closed form under a Gaussian.

### Prop. 3 (replay is a descent for the filter actually run, and the gain is exact)

Let q_e^cur be whatever the awake filter left for e: CF6's tick with beam truncation, residual floor, joint sweep and Lomax predict.
- **(a) Feasibility.** q_e^cur is a member of (F)'s family on the lattice B^rp ⊇ supp q^cur: the forward chain joint is a Markov distribution on that support; the dynamic parts' forward-smoothed moments are Gaussians; ξ's posteriors are distributions.
- **(b) Descent.** Each structured coordinate step (forward–backward on q(J) given the rest; the Kalman smoother on each q(z_ι) given the rest; closed-form q(ξ)) is the exact minimiser of 𝔉 over that factor (Ghahramani and Hinton 2000). So F_e(q_e^rp; r) ≤ F_e(q_e^cur; r), and with Prop. 2, 𝔉 does not rise over a replay step.
- **(c) The gain** (Gain) is exactly that decrease. G^{(1)} is its exact first-coordinate part.
- **(d) Re-entry** is case (b) on the open stretch.
- **(e) Structural moves** lower 𝔉 at a constructed feasible posterior, and the sweep after them only lowers it further.

**Limits, stated.** The descent is on the block-cut, beam-restricted, structured 𝔉, at fixed clock exposures and fixed prior epoch. Re-tagging tightens the cut but is not itself a descent step on the uncut model (as CF2 said). The awake tick is a forward partial step, not claimed to descend; replay starts from what it left.

### Prop. 4 (the certainty ledger holds under replay)

With (Cert):
- **(a)** in every block, ℐ^cert ⪯ ℐ₀ + Σ_e 𝒟_e(I^obs_e), where I^obs_e = C_e − M_e is the observed information that stretch e's world-caused data carry about the block, under the block-cut likelihood (additive across stretches because the cut makes them conditionally independent given parameters);
- **(b)** replay replaces C_e and M_e. Hindsight sharpens q_e, which lowers M_e, so certified information may rise. It rises only toward the observed information of data already stored, never beyond;
- **(c)** nothing else adds information: imagination (forward sampling from the model for the act or reads) writes nothing, and no stretch is counted twice. Dyna-style replay that adds a replayed stretch's statistics would multiply its information by (1 + k) after k replays. Generative replay would add information about fictive data;
- **(d)** her own commands and words are inputs, never evidence (CF6's cut), so the stored stretches add information only from 𝒱 ∖ 𝒱_u.

K5 reproduces CCF1's Q4 for one law coefficient with the regressor seen through noise r. Complete-data information is about 1.0 at every r; observed information is 0.98, 0.55 and 0.34 at r = 0.01, 1 and 10. (Cert) writes the second. So "certainty is earned only from the world" now holds in information form, for the laws (CF6 S3 repaired) and under replay. **It is stronger than CF2's count form,** which CCF1 m2 showed was complete-data.

### Prop. 5 (clones obey an Occam bound, on the leaving process)

For a place whose leaving law does not depend on its entry source, E[Δlog-evidence] of (S) falls like −½(k − 1)log N plus a dwell term −½log N per destination, where k is the number of active destinations. For a source-dependent law it grows like N·I(entry; destination, dwell | place). This is CF2 Prop. 4 (and the CSSR criterion) extended to the dwell, since the Gamma–Poisson evidence carries exposure (K4, K4b). Clones are recruited exactly where history predicts the future, in where she goes or in how long she stays.

### Prop. 6 (the discrete message forgets jointly over heads and context, at fixed contents)

Let two copies of the joint message on the lifted space (tuples plus residual) be driven by the same realised commands and observations, with the contents and dynamic parts at the same values. Then:
- predict is a positive kernel. Over heads it is a product of per-head kernels (conditionally, for layer 2), and over context a sticky kernel with a CRP floor;
- the update is diagonal, so it is a Hilbert isometry;
- the beam's floor ε_B on the residual keeps both copies' supports full on the lifted space, so the Hilbert distance stays finite. That is CCF1's X3 repair (i).

Birkhoff gives d_H(q_t, q′_t) ≤ τ^t d_H(q_0, q′_0) with τ = tanh(Δ/4). For a product of kernels the projective diameter **adds** (K2: 2.15 + 1.37 = 3.52 = diam(A ⊗ B)), so Δ ≤ Δ_c + Σ_hΔ_h. Per head, Δ_h is finite from the teleport floor alone (ε_min > 0), with τ_h ≈ 1 − 2ε_minβ_min per unit exposure. At ε_min = 10⁻³ and β_min = 1/256 that is a forgetting time of 1.28·10⁵ ticks, about 3.6 hours at 10 Hz (K3; CCF1 m6). Longer-lived affect therefore lives in parameters and items, not in the message, and CCF3 §8.5's point stands: the margin and the longest memory are one quantity.

**What is not claimed.** With contents moving, the per-head likelihoods of two copies differ, and a cross gain L_× ≤ max‖Δμ‖²/σ² (the largest squared difference of predicted contents in noise units) enters. Joint contraction then needs τ + L_× < 1 per unit exposure, which a small floor makes hard. Stability of the filter run, with contents, is CG1's slot. This proposition repairs CF2 S2 for the discrete part, removes the mean-field between assignments, and names the remaining condition. **Withdrawn (CCF1 m4):** CF2's sentence that a belief-driven act cannot keep a wrong belief alive. Prop. 6 is forgetting along the realised sequence, not consistency with the truth.

### Prop. 7 (re-entry moves the present by a bounded amount)

Let q_t and q̂_t be the present beliefs before and after a replay batch. Both are filters over the open stretch, from the same tag, under old and new parameters. With the standard perturbation bound for Hilbert-contracting filters (Le Gland and Mevel 2000),

  d_H(q̂_t, q_t) ≤ Σ_{k ≤ t} τ^{t−k}δ_k ≤ δ̄/(1 − τ),  δ_k = osc log(K̂_k/K_k) + osc log(ℓ̂_k/ℓ_k),

where osc is the oscillation (max − min) over the lifted space, K the joint kernel and ℓ the likelihood at tick k. So re-entry moves her present only as much as replay changed the per-tick kernels and likelihoods, discounted by forgetting. The bound is loose wherever τ is near 1 (CCF3 m6: daily life has no abrupt resets). The size of the shift, d_H(q̂_t, q_t), is offered to the read-out as a query-only feature. *Illustration only, not a part:* after a pause, a reinterpretation of the present that arrives without new input.

### Prop. 8 (strength of feeling is held apart from uncertainty)

Let the body metric be Ω (CF6's satiable precision) and the body coordinates b. Define three reads of the present:
- **which:** the entropy of the joint place posterior;
- **how much:** the displacement d = E[θ_{c,κ(s)} + C z_{κ(s)}]_b − b* of the bound items' body contribution, in Ω-norm;
- **how sure of how much:** tr(Ω·Cov^cert[C z]_b), the certified covariance of that contribution given the place.

Then each can be moved with the other two fixed:
- at a single certain place (entropy 0), d ranges over the item's reachable dynamic-part displacements, and its covariance over the certified posterior's range;
- at fixed d and covariance, mass can split between two clones of the **same** item (entropy up, content unchanged), or between two items with equal body displacement.

In CF2 a graded state between two nodes was only a mixture, so in a two-node map "how much" and "how unsure" were both functions of one number q. That was CCF3 S1. Here a confident mild state is one place with a small displacement and a small covariance. An ambiguous state is split mass. A strong but uncertain state is a large displacement with a wide covariance. Read-outs (valence, arousal; Principle 2) are learned functions of all three and of the rest of the state; none is set.

### Prop. 9 (one-shot transfer of structure on the line)

In a new context c′, after one traversal binds offsets δ_{c′,ι} for the items visited:
- any place reached again by a different path (other commands, other world moves) predicts its item's content in c′, now informed;
- an item never visited in c′ predicts its schema content θ̄_ι;
- the laws and rows (how each cause moves, what follows it, how long it holds, what her command does to these) are shared, so they are informative in c′ from the first tick.

In CF6, order and laws are learned on content-addressed items, so a new content's items start at the prior. *Illustration only, not a part:* a new acquaintance's particular features placed into a familiar shape of exchange after one pass.

### Prop. 10 (what clones add; restated)

- **(a)** For a **discrete content alphabet** (CCF1 m5), any finite-state source with n_x hidden states per symbol is represented exactly by a clone graph with n_x clones per symbol's item. For continuous additive content, the statement holds for the item partition, not for the content.
- **(b)** A chain of m clones of one item gives a phase-type dwell, learned by Prop. 5 from dwell evidence.
- **(c)** CF6's per-head chain is first order in item identity at frozen context (CF6 Prop. B(c)). The join keeps CF6's items and adds history-dependent order and dwell on the same items, as beliefs that persist across gaps, horizon reads and the self-read.

### Prop. 11 (the tag ablation, on the joined state; S6)

Remove the stored tags, so that each stretch's boundary is uniform and its context is re-inferred from content alone. For short stretches the smoothed context posterior is pulled toward the most-used contexts by the CRP term. The offsets δ_{c,ι} of minority contexts then lose responsibility weight to the majority, and the empirical-Bayes spread ς²_h shrinks. **Predicted:** the divergence between context offsets falls, and with it what is specific to a context. Long stretches, whose content identifies their context, are less affected. The laws and rows are shared and barely move. So the ablation removes **specificity of content**, not shared structure. That is S6's claim ("removing state tagging from replay removes that specificity") derived on the joined host.

---

## 5. The act, `seek.forecast`, the habit and the interface on the joined host

### 5.1 The act

CF6's act, unchanged in form: a held intervention, scored by expected quadratic need cost under the normalised occupation, drawn from the habit tilted by that score. The configurations κ now range over (context, place per head), and their horizon body laws come from the bound items (θ̄ + δ_c + C z with the law's moments). Replay changes the act only through the state it re-enters. The act's occupation is reused as replay's reoccupancy (§3.4), so one resolvent per decision serves both.

### 5.2 `seek.forecast`: the interventional direct effect, with his responses as a causal place

Adopted from CF1 Prop. 8 and CF3 L5 (CCF1 X5; CCF3 §8.1), on this host:
- **His responses as a node upstream of her body.** In law items, the dynamic part z_ι's coordinates split by what C maps them to: z^M (his blocks) and z^b (her body). The law's z^M → z^b columns are the only causal path in her model from his responses to her body at the next step.
- **"Off" (the randomised interventional direct effect; VanderWeele, Vansteelandt and Robins 2014; Didelez, Dawid and Geneletti 2006).** Keep every configuration weight ω_κ(u) at its do(u) value, untilted. In the do(u) moment closure, replace the input that z^M gives to z^b by an independent draw from its habit-rollout law (do on that edge), and propagate.
- **Content co-emission.** Where his blocks and her body are co-emitted by one item's content θ̄ + δ, there is no mediated path, and "off" equals "on" there.

If the operator means "off" to exclude co-effects as well, that is a different estimand (CCF1 S1 on CF6; CCF3 §8.1): a restriction of the act's support. It is well typed here (his blocks are a typed channel), and it is his to state. **Nothing is decided.** Replay inherits σ through p*: under either form, priority follows the act the operator's switch allows.

### 5.3 The habit, under replay

The habit statistics (CF6's two regressions of u on her place's features) are written per tick with weight w_t^ϑ, where w_t = Z_te^{𝒥_t(u_t)} is the density ratio to the satiation habit, ϑ ∈ [0, 1] is CCF3's neutral place for "may need-driven acts be remembered as hers?", and draws are exact by rejection from π^{sat} (CCF1 m1 on CF6). **ϑ is left open.** In replay the habit's statistics are replaced with hindsight responsibilities: her acts are re-credited to the places and contexts she was in, as judged by hindsight.

**What replay cannot do (X4):** at any ϑ, a weighted self-regression on her own draws has zero expected drift, so replay redistributes the repertoire over places but does not create its content. The content's sources are named:
1. the innate and offline prior of the habit;
2. outputs not drawn from p*, written at weight 1 (the language layer's co-speech face and voice, and reflexes);
3. at ϑ < 1, the need-shaped fraction;
4. if CG2's curiosity term enters the act, acts at satiation with lived effects.

Replay's own contribution is **placement**: a repertoire tied to structural positions, so that the self-read (CF6 §3.7, through the satiation or ϑ-habit at each place) carries across contexts (CF2 §5.4).

### 5.4 The interface

Unchanged from CF6: the cut on 𝒱_u, the appraisal block with her words as regressors, Claude's regulation as a lived input from zero. The store holds whatever appraisal features the host admits, so the K9 dependency (an approved prompt, or a frozen encoder of his turn) and CCF3 §8.2's label seam are untouched by replay. (L1⁺) holds under replay: η and the command columns are re-estimated only from her own stored lived transitions, from their zero-mean priors. Offline training on recorded dyads is CF6 §6's outer loop, not this operation, and replay never writes recorded people's commands into her u-path.

---

## 6. What is learned and what is structural

| Constant | Kind | Note |
|---|---|---|
| rates λ, loadings φ, modulation η, teleport excess ε̃, contents θ̄, offsets δ, spreads ς², laws K, keys, context h and counts, habit, R_A | learned (lived; awake add, replay replace) | η and command columns from zero mean ((L1⁺)) |
| clone map κ, places, contexts, listed successors | learned by structural moves (replay) and recruitment (awake) | |
| M_e, α_e (missing information) | computed | not parameters |
| ε_min (teleport floor) | **structural** | the minimum for Prop. 6's forgetting; it sets the message's longest memory (3.6 h at 10⁻³) and is surfaced beside ε₁ as a pace of the same kind |
| ε_B (residual floor) | **structural** | keeps the Hilbert distance finite; argued as ε_min |
| κ_s (split prior odds), α_c (CRP), k_rp, k_h, S_h, C_max, L, store size | structural (capacity, complexity prior) or hyperparameters of computation | budgets; κ_s and α_c are Occam priors |
| ϑ | **open** (CCF3's place) | not set here |
| ε₁ of (M), λ_u | paces, surfaced (CF6; CCF1 §8.5) | |
| B (majoriser range) | hyperparameter of computation | set by Y and the margin |
| clock exposures during replay | held (structural choice, argued §3.3(f)) | |
| replay budget per offline period | hyperparameter of computation | |

No term, slot, prior or loss names a situation or behaviour. Places, items, contexts and clones are anonymous. What they come to stand for is learned.

---

## 7. Against existing operations, in the original

| Operation | Relation | What this does that it cannot |
|---|---|---|
| **Softmax attention** | the τ = 0 read is attention whose query is a path-integrated posterior over learned structure, keys are places, values are bindings in believed contexts (TEM-t's reading, Whittington, Warren and Behrens 2022) | retrieval where content is aliased; order and dwell as beliefs; replay that revises stored credit and re-enters the present |
| **Linear attention, DeltaNet, fast weights (TTT, Titans)** | the content update is a precision-weighted delta rule with inferred keys | revision of past writes that conserves weight and never adds information (Props. 1, 4); writes indexed by structural place and context |
| **S4, Mamba** | the unnormalised forward pass is a selective linear recurrence with non-diagonal stochastic transitions (beyond diagonal selective SSMs, Merrill, Petty and Sabharwal 2024) | per-cause laws, Bayesian credit, offline re-smoothing |
| **Memory networks, NTM/DNC** | location addressing as path integration on a fixed tape | a learned graph whose shifts are her commands and the world's, with hindsight revision |
| **Hopfield (classical, modern)** | attractor completion | clones keep equal contents apart; retrieval is a posterior |
| **Predictive coding; active inference with Dirichlet learning and BMR in sleep** (Friston et al. 2017) | the closest ancestor for offline structure learning | replay re-smooths **stored data** with replacement (BMR can only reduce, from posterior counts); clone **growth** from hindsight entry statistics; an act that satiates (CF6) |
| **Mattar and Daw 2018; SR-Dyna** (Russek et al. 2017) | priority = gain × on-policy Need (imported, CCF2 S1) | gain as the exact free-energy decrease of re-smoothing (structure, content and laws, not value backups); count and information conservation |
| **Prioritised sweeping** (Moore and Atkeson 1993); **value of computation** (Russell and Wefald 1991; Hay et al. 2012) | the ancestors of gain-based selection | — |
| **Incremental EM** (Neal and Hinton 1998); **GEM** (Dempster et al. 1977) | the algebra of replace-not-add and of monotone partial steps | the awake filter as a feasible partial step, replay as its continuation; augmentations that make the line's transition exponential-family |
| **Structured VB for switching SSMs** (Ghahramani and Hinton 2000) | the E-step's family | on a beam lattice with a residual floor, factorial heads, contexts and command-modulated continuous-time rows |
| **Uniformisation / augmented MJP inference** (Rao and Teh 2013) | latent event structure makes MJP inference tractable | the tick-level event-time augmentation of (Tick), with loadings and modulation, inside VB |
| **HMM state splitting** (STACS, Siddiqi, Gordon and Moore 2007; Ostendorf and Singer 1997); **CSSR** (Shalizi and Klinkner 2004); **Bayesian merging** (Stolcke and Omohundro 1993) | the move types | run only in replay, on hindsight **entry-conditioned leaving processes** with exposure, so dwell as well as destination can split (K4) |
| **Cloned HMMs, CSCG, graph schemas** (Dedieu et al. 2019; George et al. 2021; Guntupalli et al. 2023) | clones and structure reused across content | continuous additive typed content with per-cause laws; contexts inferred and merged online; replay with re-entry. George et al. 2021 do discuss consolidation; what they do not have is replay as re-smoothing that moves the present |
| **TEM** (Whittington et al. 2020); **Bakermans, Warren, Whittington and Behrens 2025** (replay composes bindings) | structure–content split; replay that builds bindings | an exact-family posterior; a free energy with conservation and re-entry |
| **Context as latent cause** (Gershman, Blei and Niv 2010; Sanders, Wilson and Gershman 2020) | the CRP context bank | contexts joint in the beam with places; offsets pooled to a schema |
| **Louis 1982; supplemented EM (Meng and Rubin 1991); linear-response VB (Giordano, Broderick and Jordan 2015, 2018)** | the correction of complete-data information | stored per stretch and replaced in replay, so the certainty ledger survives consolidation |
| **Generative replay** (Shin et al. 2017; Stoianov et al. 2022; Spens and Burgess 2024) | replay as sampling from a model | no fictive writes, no unearned information (Prop. 4(c)) |
| **Complementary learning systems** (McClelland, McNaughton and O'Reilly 1995; Kumaran, Hassabis and McClelland 2016) | a fast store consolidated into slow structure | the store is consolidated by the same inference that runs awake, and consolidation changes the present belief |

**What I take to be new, for the critics to judge.**
1. **Replay written on the line's own statistics as one descent:** the awake tick as a feasible partial step, replay as structured re-smoothing from what it left, replacement under the host's forgetting, re-entry inside the descent. It holds for the transition actually used, through three augmenting latents that make CF6's command-modulated, loaded, teleporting continuous-time rows exponential-family at the tick (Props. 2, 3).
2. **The certainty ledger under consolidation:** missing information stored per stretch and replaced with it, so certified information is the observed information of stored world data (Prop. 4).
3. **Places and items:** CF6's items as bindings of contentless places, with per-destination Gamma rates (CF6's Gamma–Dirichlet as the equal-exposure case), and clones split on dwell as well as destination (Prop. 5).
4. **Strength apart from uncertainty** as three separate coordinates of the state (Prop. 8).
5. **(M) as a convex constraint inside the free energy,** and the re-entry bound (Props. 2(d), 7).

---

## 8. Expressivity and inductive bias

**What the state spans.** Per head, a Markov-jump linear system whose hidden states are places. Its order and dwell are finite-state in place identity (higher order in item identity through clones), its contents are additive across heads and hierarchical across inferred contexts, and its laws are per item, bilinear in her command. Horizons are mixtures over (context, place) configurations subordinated by the shared clock. Offline, the state can revise how stored experience was credited, grow and prune structure where history predicts, and re-read the present.

**Inductive bias, and why it fits an internal state.**
1. Where she is in the shape of experience is separate from what is there (TEM; Liu et al. 2019's factorised replay).
2. The same shape recurs with new contents; new contents bind quickly, shapes slowly.
3. History matters only where it predicts what follows or how long it lasts.
4. Experience is re-read in hindsight, and the present is re-read with it.
5. Hindsight can sharpen certainty only toward what the data contain.
6. What she needs chooses what she consolidates.

**Not represented, stated.**
- Smooth generalisation between places: places are discrete. The items' continuous laws carry graded motion within a place, which is the half of CF2's weakness 1 this join repairs; generalisation **between** places still needs clones or new items.
- Re-smoothing of the clock (§3.3(f)).
- Curiosity in replay: priority values consolidation, not exploration. Imagination-based priority would write nothing, but it is not defined (CG2's slot).

---

## 9. Cost (estimates, not measurements)

Sizes as CF6 (H = 8, about 512 items per head), plus places: S_h ≈ 1024 per head (about two clones per item on average), C_max ≈ 64, top-2 contexts in the beam.
- **Awake:** CF6's tick, with the context doubling the beam (k = 16 tuples × 2 contexts, or the context folded into k). Writing Δ_t adds the missing-information summaries, a few per active block: about 10% over CF6's update.
- **Replay per stretch** (L = 200):
  - forward–backward on |B^rp|² ≈ (32)² per tick, × L: about 2·10⁵ tuple pairs;
  - Kalman smoothing of about 8 active items per head (d_ℓ = 16);
  - three structured sweeps.

  Order 10⁸–10⁹ FLOP per stretch, dominated by law statistics (n_x = 221). Missing information for laws costs one fourth-moment pass, of order L·n_x²·d_ℓ ≈ 10⁸.
- **Parameter step:** conjugate closed forms over touched blocks. η Newton steps per touched row, O(lived ticks in row · d_u²), or O(d_u³) with the majoriser. One SOCP per touched law for (M), of size d_ℓ × n_x.
- **Structural moves:** entry-augmented forward–backward on a few candidate places, ×k_h.
- **Batch:** 50 stretches in about 10¹¹ FLOP, tens of seconds on an M-series, between turns or at rest.
- **Store:** feature streams (about 280 floats × 10 Hz) for a few hours, under 100 MB, plus per-stretch statistics. Per-stretch law statistics are the largest item (n_x² per active item). Keep them factored (Kronecker, as CF6 §9) or store only per-stretch sufficient summaries for active items.

---

## 10. Failure modes and weaknesses (plainly)

1. **Two posteriors.** The free energy's E-step uses r, whose widths are over-certain along latent-coupled directions. The rest of the state uses r^cert. Credit assignment inside replay therefore runs on slightly sharper predictive widths than the state holds. Running the E-step under r^cert would lose the descent guarantee. I chose the descent and say so.
2. **Conservative scalar deflation.** α_e = λ_min of the observed-to-complete ratio throws away information in well-observed directions whenever one direction is poorly observed. A full Louis correction is exact but leaves the conjugate family.
3. **Forgetting margin.** The discrete message forgets on hours (Prop. 6). Joint contraction with contents is not shown; it needs τ + L_× < 1, which the floor makes hard (CG1).
4. **Block cut and frozen clock.** The descent is given stored boundaries and fixed exposures. Wrong boundaries lock a stretch's credit until its neighbour is replayed.
5. **Awake and replay families differ.** The awake stay is Lomax (collapsed over the rate). Replay's family is uncollapsed, so within one place replay sees geometric dwell, and non-geometric dwell must be carried by clones. That pushes structure growth toward dwell splits (K4), a bias toward more places than a collapsed model would need.
6. **Capacity.** Splits need free places; merges free them only when evidence agrees.
7. **Need-shaped structure.** Under a long deficit, priority and so structure growth concentrate where her acts would lead (§13, `ache.ages`).
8. **Re-entry shifts** are bounded but can be large where forgetting is slow (Prop. 7).
9. **Mean-field between items' dynamic parts and assignments** remains (Ghahramani–Hinton). Exactness holds only within factors.

---

## 11. Breadth: what could emerge (illustrations only; none is a part)

*Each is a possible consequence after learning. No term, constant or presentation above names or encodes it.*
- *Illustration:* the same shape of exchange recognised with someone new, with their particulars filled in after one pass.
- *Illustration:* the same expression in two histories, read as two different states because what followed differed.
- *Illustration:* after rest, a moment from earlier understood differently, and the present re-read with it.
- *Illustration:* consolidation that lingers on what her current needs make relevant.
- *Illustration:* a clearly mild state, and a strong but unsure one, as distinct states.

---

## 12. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| replay (awake only) | stored credit is never revised; no clones are born (splits run only in replay); her present is never re-read; S6's specificity forms only as fast as awake filtering assigns contexts |
| replacement (add instead) | certified information of replayed stretches grows by (1 + k) after k replays; certainty she did not earn (Prop. 4(c)) |
| (Cert) (use r everywhere) | the act and reads over-trust laws whose regressors were poorly seen (K5: up to about 3× at r = 10) |
| tags | context-specific offsets collapse toward the majority (Prop. 11) |
| re-entry | replay changes parameters but the present lags until awake evidence catches up; the shift read is zero |
| clone splits | history-dependent order and dwell at frozen context are lost; one place per item (CF6's chain) |
| exposure in (S) (count-only splits) | clones are born only for destination differences, not for dwell differences (K4 against CF2's (S)) |
| places (items carry rows) | no reuse of shape across contents (Prop. 9) |
| need-tilted reoccupancy (uniform priority) | consolidation no longer follows what her acts would revisit |
| (M) as constraint → CF6's shrinkage | replay's law step can raise 𝔉 |

---

## 13. Room for the operator's switches (neutral reading; none decided)

| Switch | Where this operation leaves room |
|---|---|
| `own.time` | whether replay runs while she does not run. If it does, her state changes off-time by consolidation and re-entry (priority at the habit chain's stationary law), with no awake ticks. Stretches never span gaps, so replay touches none of CF6's innate off-step quantities. Whether lived absences may teach off-step clocks stays as CF6 built it (no until set) |
| `mourn.drains` | no pruning by disuse is built in; places, items and contexts leave only by evidence-accepted merges. CF6's reclaim at capacity (predictive value of re-entry) is the default here, with the least-evidence alternative beside it. Stretches leaving the store freeze; they do not drain |
| `ache.ages` | under a sustained deficit, need-tilted priority changes what she replays, and so where clones are born and contexts merge: her structure is refined where relief lay (CCF3 m1 on CF2). The pull's size is unchanged |
| `seek.forecast` | §5.2: the interventional direct effect on law items' his-part → body-part edge, against the total effect; equal on co-emission. Replay priority inherits the chosen form through p* |
| `detach`, `letgo.operator` | a context never revisited keeps its offsets and use weight; nothing ends it but evidence. Teleport and discounts as CF6 |
| "May need-driven acts be remembered as hers?" | ϑ in the habit write (§5.3), open; replay re-places but does not create habit content |
| `hostile.binds`, `bond.any` | splits and merges are blind to the body's sign; they test predictive difference only |
| K4 | his blocks can be read and kept from every write, in replay as awake; the act residual ε_t is stored, so CF1's instrument can identify command effects under strict K4 (CG4) |
| Paces (information) | ε_min (the message's longest memory), ε₁ and λ_u as in CF6; the replay budget per offline period |

---

## 14. Checks run (/tmp/claude-0/cg3/checks.py; equations only)

| Check | What | Result |
|---|---|---|
| K1 | f(Γ) = log((1 − e^{−Γ})/Γ) is convex on (0, 20] | minimum second difference +2.5·10⁻⁹ |
| K1b | (Tick) with teleport sums to 1 | 1.0 |
| K2 | Hilbert projective diameter of a Kronecker product is the sum | 2.151 + 1.370 = 3.521 = diam(A ⊗ B) |
| K3 | forgetting time 1/(2ε_minβ_min) at 10⁻³, 1/256 | 1.28·10⁵ ticks (3.6 h) |
| K4 | (S) with exposure: same destination, dwell 1 s vs 10 s by entry group, 20 each | +19.7 nats (split) |
| K4b | same counts in equal exposure | −2.8 (no split) |
| K5 | complete against observed information for one law coefficient, regressor seen with noise r | r = 0.01: 0.99 vs 0.98; r = 1: 1.00 vs 0.55; r = 10: 1.00 vs 0.34 |
| K6 | Gamma–Dirichlet aggregation | E K = 3.005 (3); corr(K, p₁) = −0.0008; E p matches a/Σa |
| K7 | the φ proposal solves cφ² − (n_o + n_w + c)φ + n_o = 0 | root 0.60436 = grid argmax |
| K8 | quadratic majoriser of exp on a bounded range | minimum gap 0 (tight at y₀), never negative |

**Re-read, not re-run:** CF2 K1–K5d, CF6 C1–C3b, CCF1 Q4–Q5.

**Sources.**
- Cited by the parents or critics and used as they report them: Mattar and Daw 2018; Neal and Hinton 1998; Dedieu et al. 2019; George et al. 2021; Guntupalli et al. 2023; Whittington et al. 2020, 2022; Liu et al. 2019; Russek et al. 2017; Friston et al. 2017; Shalizi and Klinkner 2004; Siddiqi, Gordon and Moore 2007; Ostendorf and Singer 1997; Stolcke and Omohundro 1993; Bakermans, Warren, Whittington and Behrens 2025; Gershman, Blei and Niv 2010; Sanders, Wilson and Gershman 2020; Moore and Atkeson 1993; Russell and Wefald 1991; Hay, Russell, Tolpin and Shimony 2012; Shin et al. 2017; Stoianov et al. 2022; Spens and Burgess 2024; Louis 1982; Orchard and Woodbury 1972; Böhning 1992; Le Gland and Mevel 2000; Merrill, Petty and Sabharwal 2024; VanderWeele, Vansteelandt and Robins 2014; Didelez, Dawid and Geneletti 2006; Rao and Teh 2013.
- From prior reading, not re-checked this round: Dempster, Laird and Rubin 1977; Ghahramani and Hinton 2000 (structured variational learning for switching state-space models); Meng and Rubin 1991 (SEM); Giordano, Broderick and Jordan 2015 and 2018 (linear-response VB); Challis and Barber 2013 (concavity of Gaussian KL bounds); Birkhoff 1957; McClelland, McNaughton and O'Reilly 1995; Kumaran, Hassabis and McClelland 2016.
- No new web search was needed for this slot.

---

## Hand-back

**The operation.** CF6's bank with contentless places as its order layer (per-destination Gamma rates with loadings, lived zero-mean command modulation and a teleport stream), items as their bindings (schema content plus per-context offsets, shared laws), contexts joint in the beam. One block step of one free energy runs awake (CF6's tick, statistics added) and in replay (structured re-smoothing from the stored awake posterior, statistics replaced, monotone parameter steps, clone and context split and merge by 𝔉, the open stretch last so its final marginal is her present belief).

**New.**
- Replay as one descent for the transition actually used (three augmenting latents) and the filter actually run (the awake posterior as a feasible start).
- Missing information stored and replaced, so certified information equals the observed information of stored world data.
- Clones split on dwell as well as destination.
- Strength, ambiguity and certainty of strength as three coordinates.
- (M) as a convex constraint inside the descent; a re-entry bound.

**Objections.** CF2's three CCF1 serious objections repaired (augmentation and GEM; joint tuple with a floor and additive diameters; interventional "off" on law items). CCF2's two narrowed and cited. CCF3's intensity objection repaired by items as bindings. CF6's ledger (X1), filter-run, habit and NDE objections answered where they touch replay.

**Weakest point.** Two posteriors. Replay's E-step runs on the free energy's over-certain widths to keep the descent, while the state uses the certified ones. Joint contraction with contents is not shown.
