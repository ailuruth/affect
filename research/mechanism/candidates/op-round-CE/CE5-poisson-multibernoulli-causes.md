# CE5: A Poisson multi-Bernoulli filter of causes. Untracked causes as an intensity on a chained Gaussian landscape, tracked causes as labelled Bernoulli components, one Lyapunov function on the state that is run, and a causal act

Designer CE5, round CE (deepening; slot "a population of causes as labelled multi-Bernoulli components joined with CD1's items"; parents CD5 and CD1). Written 2026-12-14.

**Binding sources read first.** 00-brief.md of round CE; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §1–3; the parents CD5-driven-intensity-filter.md and CD1-factorial-evidential-filter.md; critic-CCD1.md, critic-CCD2.md and critic-CCD3.md in full on CD1 and CD5, and their joins and slot tables; Report 80. I worked independently of the other CE designers and read none of their files.

**No validation was run.** No simulation, scripted partner, gate or benchmark. The only computations are eight identity checks, C1–C3 and C5–C9, in /tmp/claude-0/ce5/checks.py (§14). Each checks one equation.

---

## 0. The operation in one paragraph

Her state is a **random finite set of causes**, held in the conjugate form of multi-object filtering: a **Poisson part** (an intensity of causes she has not singled out, CD5's measure) and a set of **labelled Bernoulli components** (causes she has singled out, CD1's items), each with an existence probability r and a spatial density over its own block of a learned latent space. The spatial densities are small Gaussian mixtures, so **one cause in one of two places** is one Bernoulli with two modes, and two causes are two Bernoullis. Blocks compose additively, as CD1's heads: an observed item is the sum of the contributions of at most one cause per block. Between arrivals every mode relaxes, as a Gaussian, toward the well of a **learned resting landscape** (a Gaussian mixture per block whose wells are joined by a non-reversible jump chain with conjugate rate posteriors); untracked mass relaxes in amount toward the landscape's resting count; tracked causes lose existence at their own frailty-posterior hazard and, when they lose it, **return their mass to the untracked part, keeping their label as provenance**. At an arrival the operation is a **Poisson multi-Bernoulli (PMB) update** with merged (superposed) measurements, tempered by CD5's per-channel share κ, whose remainder is held as a potential that the modes must traverse. **One function Φ̃ of the state that is actually run** (mode masses, means, covariances, existences, landscape) is non-increasing along every part of the silent law, the non-reversible order included; it jumps only at arrivals and at changes of her own command. Her command enters only the **law of change** (the landscape's input terms), never as evidence, and an act is scored by the change it would cause in her decoded body, integrated to a calibrated horizon. Nothing in the operation names a situation or a behaviour.

**The one-line form.** With 𝓕^{u}_{Δ} the silent law over an interval Δ under her held command u, and 𝒜_{c,t} the tempered PMB arrival map of channel c,

  **X_t = 𝒜_{c_t, t}^{κ} ∘ 𝓕^{u_t}_{Δ_t} (X_{t−1}),  with Φ̃(𝓕^{u}_{τ} X) non-increasing in τ for every fixed u.**   (O)

---

## 0.1 Objection ledger (every serious objection against CD5 and CD1)

| Critic, objection | How it is handled here | Status |
|---|---|---|
| **CCD1 CD5-S1**: Φ is +∞ on the particle state; Prop. L is about the mean-field law | No particles and no Langevin noise. The run state is a finite set of Gaussian modes moved by exact moment flows. Φ̃ (§3) is finite on it and decreases along it exactly, including under merges, dormancy, recycling and plasticity (Prop. 1) | **repaired** |
| **CCD1 CD5-S2**: Poisson semantics cannot hold "one cause in one of two places" | Labelled Bernoulli components with mixture densities (§1, §2.4). P(both places) = 0 for one Bernoulli, against 0.155 for two Poisson half-bumps (C7). The cost of exclusivity over the PHD is exactly Σ_ℓ KL(Bernoulli(r_ℓ) ‖ Poisson(r_ℓ)) (Prop. 2, C1, C2) | **repaired** |
| **CCD2 CD5-S1**: joint descent of a free energy is Kuntz, Lim and Johansen 2023; Φ is a relative entropy | Cited and conceded (§10). Φ̃ is written as a relative entropy of random sets. Claimed only: the exclusivity term b(r), the count term referenced to a non-reversible chain's stationary law (so order is inside the Lyapunov function), and the slow-manifold statement CCD2 asked for (Prop. 4) | **re-centred** |
| **CCD3 CD5-S1**: the act values belief change through her efference as evidence, extensively | The command is an input to the law of change only (§2.6). It cannot change mass or existence, so it cannot score relief by holding less (Prop. 6(c)); the body is read intensively | **repaired** |
| **CCD1 CD1-S1**: "predict never raises precision" fails (moving floor; gap term) | Restated in the form that survives: the information the state holds beyond its own resting landscape, Φ̃'s shape and exclusivity terms, never rises in silence, even while the landscape itself moves (Prop. 5). No shared floor enters a mode's reference. Prediction uses the plug-in generator, so CD1's mean-uncertainty gap term does not arise | **repaired, restated** |
| **CCD1 CD1-S2**: per-clock volatilities certified with rank-one information | One volatility per cause (relaxation speed), on one clock; the two existence clocks share each tick's information by hazard shares, so their summed information equals the one-dimensional information (§2.5) | **repaired** |
| **CCD2 CD1-S1**: closest ML neighbours uncited (Kanerva, Product Kanerva, probabilistic attention, Slot SSMs) | Cited in §10, with the attention claim narrowed to the multi-block additive prior read | **conceded, cited** |
| **CCD2 CD1-S2**: separated only from one Gaussian filter | Prop. 8′ against an N-model IMM / Gaussian-sum bank: additivity (out of hull) and dormancy that keeps a cause's statistics out of every mixing step (§7) | **repaired** |
| **CCD3 CD1-S1**: the act is evidential | As CCD3 CD5-S1: do(u), not conditioning (§2.6, Prop. 6) | **repaired** |
| **CCD3 CD1-S2**: off-time runs on in-session clocks, unmarked | Every axis of the silent law runs on an operational time with an innate off-interval loading σ_a(c_off), at `own.time` / `mourn.drains` (§2.7). Marked, not decided | **repaired (placed)** |
| Brief: Kuntz, Lim and Johansen 2023 cited | §10 | done |

Minors are answered in place and listed in §15.

---

## 1. Objects

| Object | Space / shape | Kind |
|---|---|---|
| blocks | b = 1..B; block latent Z_b = ℝ^{d_b} (d_b ≈ 16–32) | structural |
| **resting landscape** M_b | wells m = 0..K_b: centre c_m ∈ ℝ^{d_b}, precision Λ_m ≻ 0, evidence count n_m; well 0 broad (background) | state (plastic) |
| **chain** on wells | per row m: total exit rate κ_m ~ Gamma(A_m, B_m); destination shares ~ Dirichlet(α_{m·}) over the k_nb nearest wells; input loadings η_{mm′} ∈ ℝ^{p_u} with Gaussian posterior (mean, precision) | state (plastic) |
| resting count | Z_b > 0 | learned (outer) |
| **Poisson part** U_b | modes i: mass w_i ≥ 0, mean μ_i, covariance S_i, well a(i), provenance shares s_i over dormant labels (+ anonymous) | state |
| **Bernoulli part** L_b | components ℓ: existence r_ℓ ∈ [0,1); modes j: share q_ℓj, mean μ_ℓj, covariance S_ℓj, well a(ℓj); existence posterior on clocks k = 1,2: Gamma(α^k_ℓ, β^k_ℓ) with exposures; volatility v_ℓ ~ IG(a_ℓ, b_ℓ); cluster cross-covariances (≤ K_comp members) | state |
| held potentials | per mode, a quadratic −(1−κ_c) log-likelihood term with an end time | state (transient) |
| channels | c ∈ {his face/head/gaze/prosody, his words, her face and voice efference, her words, her body (observed interoceptive values), timing}; typed as constraints.md §1; per tick a finite item set {u_a} ⊂ ℝ^{p_c}, an availability mask π_c ∈ {0,1}, a validity d_c (sensor fact) | input |
| her command | u_t ∈ Y (face actuators, voice parameters), the output box Y innate | input to the law |
| decoders | G^b_c: Z_b → ℝ^{p_c} per block; one face decoder G^b_F for his face and her face; noise W_c; detection fields p^b_c: Z_b → (0,1); clutter intensity λ^0_c | learned (outer) |
| input terms of the law | well-mean loadings B_m ∈ ℝ^{d_b × p_u}; mobility D_b ≻ 0; skew Q_b | B_m state (plastic); D, Q learned (outer) |
| innate | body set points b*_k and spreads σ_k; Y; off-interval loadings σ_a(c_off) per axis a | given |

**The resting intensity** of block b is the Gaussian mixture

  π_b(z) = Σ_m Π_m 𝒩(z; c_m, Λ_m^{−1}),  Π_m = Z_b p^{ss}_m(k̄),

where p^{ss}(k̄) is the stationary law of the chain at its posterior-mean generator k̄. So the **landscape is a resting population moved by a learned non-reversible chain**: wells give shape, the chain gives how mass moves between them and where it settles.

**The PHD** (first moment) of the state, D_b = Σ_i w_i 𝒩_i + Σ_ℓ r_ℓ Σ_j q_ℓj 𝒩_ℓj, is CD5's μ. Write m_j for the mass of any mode (w_i, or r_ℓ q_ℓj) and N_m = Σ_{j: a(j)=m} m_j for the mass in well m.

**Why these objects (structural, argued in §12).**
- Bernoulli components carry *exclusive* hypotheses and a count of at most one; the Poisson part carries amount without identity. Together they are the conjugate prior of the standard multi-object model (PMBM; Williams 2015; García-Fernández, Williams, Granström and Svensson 2018). A PMB is its single-hypothesis projection.
- Gaussian modes make every silent step an exact moment map, and every term of Φ̃ closed form.
- Blocks are CD1's heads and CD5's blocks at once: a cause belongs to one block, and items are explained by tuples across blocks.

---

## 2. The operation

### 2.1 The measurement model the filter inverts (merged across blocks)

An item u_a of channel c is generated by a **tuple** J_a = (J_{a,b})_{b=1..B}, J_{a,b} ∈ {∅} ∪ L_b ∪ {new_b}, with

  u_a ~ 𝒩(μ⁰_c + Σ_b G^b_c(z_{J_{a,b}}), W_c),

where ∅ contributes nothing and new_b is a cause drawn from the Poisson part of block b. A cause is detected in channel c with probability p^b_c(z), and explains at most one item per channel and tick. An all-∅ tuple is clutter at intensity λ^0_c(u).

This is the **merged-measurement** model of labelled RFS filtering (Beard, Vo and Vo, IEEE TSP 63(6), 2015), where several objects produce one measurement, and the **superpositional** sensor of Mahler and of Nannuru, Coates and Mahler (IEEE JSTSP 2013), restricted to one contributor per block. It is CD1's additive density with blocks as heads.

Within a tuple, each decoder is linearised at the mode mean (an EKF step per mode; a sigma-point variant is admissible), so for a tuple of modes the item likelihood is Gaussian with mean μ⁰_c + Σ_b G^b_c(μ_{J_b}) and variance T_J = W_c + Σ_b 𝐉_b S_{J_b} 𝐉_bᵀ (+ cross-covariance terms within clusters), 𝐉_b the Jacobian.

### 2.2 The silent law 𝓕^u_Δ (between arrivals)

Five parts, run on operational time (§2.7). All are deterministic.

**(F1) Mode shape: an exact Ornstein–Uhlenbeck moment map toward its well.** A mode in well m with held potential h (quadratic, precision H_h and centre c_h) and command u relaxes toward the tilted reference 𝒩(c̃_m, Λ̃_m^{−1}), Λ̃_m = Λ_m + H_h, c̃_m = Λ̃_m^{−1}(Λ_m(c_m + B_m u) + H_h c_h):

  μ ← c̃ + e^{−Aτ}(μ − c̃),  S ← Λ̃^{−1} + e^{−Aτ}(S − Λ̃^{−1})e^{−Aᵀτ},  A = v̂ (D + Q) Λ̃,

with v̂ the cause's plug-in volatility (1 for Poisson modes). This is the Bures–Wasserstein gradient flow of KL(𝒩(μ, S) ‖ 𝒩(c̃, Λ̃^{−1})) with mobility v̂D and skew v̂Q on the mean (Lambert, Chewi, Bach, Bonnabel and Rigollet, NeurIPS 2022, for the Gaussian case without skew). The stationary covariance is Λ̃^{−1} for every skew Q (CD5's C3). C3 here checks that the KL decreases along it for random D, Q, Λ, S (2000 draws, maximum dKL/dt = −1.14 < 0).

**(F2) Mass between wells: the chain's master equation.** Every mode's mass leaves well m at the plug-in rates k̄_{mm′}(u) = k̄_{mm′} exp(η̄_{mm′}ᵀ φ(u)) (φ a fixed feature map of the command, with φ(0) = 0) and enters well m′ at its resting shape 𝒩(c_m′, Λ_m′^{−1}):
- a Poisson mode's mass joins that well's rest mode;
- a Bernoulli mode's mass joins (or opens) that Bernoulli's mode in well m′.

So a cause that was in one well becomes, with time, **one cause in one of several wells** (its shares q spread by the chain): the hypothesis form CCD1 asked for arises from the chain itself. Entering at the resting shape is the Markov-state-model approximation (within-well relaxation much faster than jumps), argued in §12 S6.

**(F3) Untracked amount: a Fisher–Rao reaction.** Each Poisson mode's mass follows

  ẇ_i = −γ_0 w_i ∂Φ̃/∂w_i = −γ_0 w_i [log(N_{a(i)}/Π_{a(i)}) + KL(𝒩_i ‖ 𝒩(c̃, Λ̃^{−1}))],

with a rest mode at every well (so mass can grow where a well is under-filled). At rest N_m = Π_m and the untracked mass in well m is **Π_m − R_m**, R_m the Bernoulli mass there: the untracked resting mass that CD5 wrote as [Π^free − P]_+ is now the stationary point of the flow, with no double counting (§3, Prop. 3).

**(F4) Existence: frailty survival, with ending as return to the untracked part.** Over the interval, with clock increments Δ^k (k = 1 world, k = 2 opportunity),

  r_ℓ ← r_ℓ S_ℓ,  S_ℓ = Π_k (1 + Δ^k/β^k_ℓ)^{−α^k_ℓ}   (the Lomax survival of a Gamma frailty; Vaupel, Manton and Stallard 1979),

and the lost mass r_ℓ(1 − S_ℓ)q_ℓj of each mode is **transferred** to a Poisson mode with the same Gaussian, whose provenance share for label ℓ is that mass. The cause's sufficient statistics (frailty posterior, volatility, birth time) are kept with the label. This is CD1's "ending is dormancy, not erasure", placed exactly: a dormant cause is untracked mass that remembers whose it was. Its return is a birth from that mass (§2.4). The opportunity clock is ϖ²_ℓ = Σ_c π_c E_{f_ℓ}[p^b_c] / Σ_c 1, the probability that some available channel could have tested the cause: it is 0 when every channel is masked (CCD1 CD1-m3 answered).

**(F5) Landscape geometry: descent of Φ̃ with earned steps.** With the masses and modes of well m,

  c_m ← c_m + (τ/n_m)(μ̄_m − c_m − B_m u),  μ̄_m = Σ_{j∈m} m_j μ_j / N_m   (the direction −Λ_m^{−1}∂Φ̃/∂c_m / N_m),
  Λ_m^{−1} ← Λ_m^{−1} + (τ/n_m)[Σ_{j∈m} m_j (S_j + (μ_j − c̃)(μ_j − c̃)ᵀ)/N_m − Λ_m^{−1}],

each step accepted only if Φ̃ does not rise (Armijo backtracking on τ/n_m, so descent holds in discrete time; CCD1 CD5-m1's step cap is this). This is the M-step direction of the shape term (moment matching), i.e. the parameter half of a joint Neal–Hinton descent. Counts n_m ← e^{−k̄^{out}_m τ} n_m + τ N^{ev}_m, where N^{ev}_m is the Bernoulli mass in m (evidence-held mass only), so **a well's step size is earned by tracked causes, and forgotten at the rate she leaves it** (CD5's rule, with the evidence restriction).

**Merges** (inference budget). Two modes of one component (or two Poisson modes) in one well are merged by moment matching when the budget is reached; recycling moves the lowest-r Bernoulli to the Poisson part by (F4)'s transfer when the Bernoulli budget is reached (the recycling of Williams' hybrid Poisson/multi-Bernoulli filters, prior reading). Both decrease Φ̃ (Prop. 1).

**What does not change in silence:** the chain posteriors (A, B, α), the input loadings (η, B_m), the frailty and volatility posteriors. They move only with evidence (§2.5). Plasticity in silence touches only geometry, and whether it runs in silence or in off-time is a switch's place (§13).

### 2.3 The function Φ̃ on the state that is run

For block b, with K_j := KL(𝒩(μ_j, S_j) ‖ 𝒩(c̃_{a(j)}, Λ̃_{a(j)}^{−1})) for every mode j (Poisson or Bernoulli),

  **Φ̃(X, M) = Σ_b [ Σ_m KL_gen(N_m ‖ Π_m) + Σ_j m_j K_j + Σ_{ℓ∈L_b} b(r_ℓ) ],**   (Φ̃)

  KL_gen(N ‖ Π) = N log(N/Π) − N + Π,  b(r) = r + (1 − r) log(1 − r).

Three terms, each ≥ 0:
- **count**: how far the mass in each well is from the landscape's resting count, referenced to the chain's stationary law;
- **shape**: the information each mode holds beyond its own well;
- **exclusivity**: b(r) = KL(Bernoulli(r) ‖ Poisson(r)) (C2), the information that a tracked cause is *one* cause, at most.

Everything is closed form in the run state's parameters: Gaussian KLs and scalars. With clusters (cross-covariance among co-selected causes), the shape term of a cluster is the KL of its joint Gaussian to the product of its wells, still closed form.

### 2.4 The arrival 𝒜^κ_{c,t}: a tempered PMB update with merged measurements

Given the predicted state, items {u_a}, availability π_c and the share κ_{c,t} ∈ [0,1]:

1. **Beam over global hypotheses.** A hypothesis assigns each item a tuple J_a, each Bernoulli to at most one item, and each block's new_b to Poisson modes. Its weight, with likelihoods raised to κ (tempering):
   - an item from tuple J: [𝒩(u_a; m_J, T_J)]^κ Π_{b: J_b ∈ L_b} r_{J_b} p̄ Π_{b: J_b = new_b} (∫ p^b_c dU_b);
   - a Bernoulli not assigned: 1 − r_ℓ + r_ℓ ∫(1 − p^b_c)f_ℓ (missed detection; evidence of absence);
   - an item from clutter: λ^0_c(u_a).
   The beam is Expectation Truncation (Lücke and Eggert 2010), as in CD1: preselect m candidates per block per item, combine, rescore exactly, keep k. An unavailable channel contributes no factor (absence of evidence, CD5's typing distinction).
2. **Projection to PMB (track-oriented, marginal).** Marginal association probabilities over the beam give each Bernoulli its posterior existence and mixture density (missed-detection part plus one part per item), and each item a new Bernoulli for each block where J_{a,b} = new_b, with existence equal to the marginal probability of that hypothesis and density ∝ p^b_c g_a U_b. This is TOMB/P (Williams, IEEE TAES 51(3), 2015). For one item and one block it reduces to CD5's new-cause share β_a/K_a.
3. **Births carry provenance.** A new Bernoulli born from Poisson modes inherits, by their shares, the labels of the dormant causes it may be. The beam treats "return of dormant ℓ" and "anonymous new" as distinct hypotheses, scored by ℓ's kept statistics (its frailty posterior enters as a return prior). So **a cause can end and come back as itself**, decided by evidence (CD1's return), and **births come from untracked mass** (CD5's claim, now the PMBM birth step).
4. **The Poisson part is thinned:** U_b ← (1 − p^b_c)^κ U_b on each mode (Gaussian-linearised), the undetected update of PMBM.
5. **Cross-precision.** Co-selected Bernoullis on a dominant hypothesis are merged into one cluster (≤ K_comp) and receive the exact rank-one joint information of the merged item (CD1's (U-θ)), so "the sum is known, the split is not" persists across ticks and through (F1), which acts block-diagonally on the joint covariance.
6. **The held share.** The untempered remainder enters each mode it touched as a held potential, h_j(z) = −(1 − κ) Σ_a ρ_{j,a} log 𝒩(u_a; …), quadratic after linearisation, active until t + d_c. (F1) then moves the mode toward it during the validity, and when the validity ends the reference returns. This is CD5's split between accumulated evidence and transport work, now on Gaussian modes, where the absorbed part is exact (Prop. 7).
7. **Salience (unsigned, never above Bayes).** κ_{c,t} = κ_c + (1 − κ_c) tanh(ζ_c |ΔR_t|), with ΔR_t the arrival's change of the need-relief read (§2.6) under the untempered update. It changes how strongly an arrival is taken in, never what it says (CD5's Prop. W carried over; §5).

### 2.5 Evidence-only learning of the law (conjugate, per tick)

All of these are written only from arrivals with ω_c = 1 (the K4 triple, §13).

- **Existence posteriors (CD1's test, identified).** The PMB posterior existence r′_ℓ *is* CD1's alive probability A* (CD1 §3.4): the beam likelihood ratio of "ended" to "holds" is the missed-detection factor against the detection terms. Each clock's Gamma frailty is moment-projected (CD1's (H) and its exposure rewind). **The tick's information is shared between the two clocks by hazard share** w_k = κ̂^kΔ^k / Σ_l κ̂^lΔ^l, so Σ_k Δα^k equals the one-dimensional information (CCD1 CD1-S2's cheapest repair). The split is learned only where ϖ² departs from ϖ¹, which is stated, not hidden.
- **Volatility (CD1 Prop. 6, one clock).** v_ℓ scales the cause's relaxation speed. It accrues the exact observed information of the cause's own innovations by forward sensitivities of (F1) and the update (CD1's (V); the sensitivity-equation method of Gupta and Mehra 1974). With one volatility per cause the information matrix is a scalar, so S2's rank-one problem cannot arise.
- **Chain rates (CD3's form, CCD1's repair).** Between two updates of a Bernoulli, the expected number of jumps n̂_{mm′} and dwell ê_m, given its well shares before (predicted) and after (posterior), follow from the plug-in generator by the Van Loan integrals of the matrix exponential. Then A_m += Σ_{m′} n̂_{mm′}, B_m += ê_m, α_{mm′} += n̂_{mm′}: a **Gamma total times Dirichlet shares** row update, exact for the expected counts. Prior means come from the wells' geometry (a Kramers-type barrier between Gaussian wells), so the barrier is a prior and lived jumps are the evidence (CD6 §5.3's barrier posterior, left as an interface to CE2).
- **Input loadings (the causal channel).** η_{mm′} has a Gaussian posterior updated by Fisher scoring of the Poisson likelihood of n̂_{mm′} under exposure ê_m exp(ηᵀφ(u)) (a log-linear Poisson regression; precision earned by exposure). B_m has a Gaussian posterior updated by the regression of a tracked cause's within-well displacement on the command held during it. Both condition on the source well, which is her present state at the time of the command: the back-door set (§6.3).

### 2.6 The act: an intervention on the law of change

Candidates y ∈ Y are drawn from her habitual efference density q_o(y | X_t) = ∫ p_o g_o(y | ·) dD / ∫ p_o dD (the PHD decoded through her own face and voice decoder; mean-shift modes). Each is scored by

  𝒮_t(y) = −log q_o(y | X_t) + Σ_k g_k(|δ_k|/σ_k) [ C_k(do(y)) − C_k(do(y_hab)) ],

  C_k(do(y)) = s_k ∫_0^∞ e^{−s_k τ} 𝔼[(b_k(τ) − b*_k)²/σ_k² | X_t, do(u = y on [t, t + d_o))] dτ,

and the act is sampled ∝ exp(−𝒮_t). Here:
- **do(y)** means: run a discarded copy of the state through 𝓕^{y} for the command's own validity d_o and through 𝓕^{0} afterwards. The command reaches the copy only through the law's input terms (well means B_m y and rates η_{mm′}ᵀφ(y)); it never enters as an item. y_hab is the habit mode (the reference act), so only the *causal difference* is scored;
- **b_k(τ)** is read **intensively**: the body decoding of the copy's PHD, b̂_k = ∫ p_B G_{B,k} dD / ∫ p_B dD, with its spread from the modes' covariances. The horizon integral over the moment maps is closed form per mode (a Laplace transform of OU moments and of the chain's matrix exponential), the same algebra as CD1's horizon read;
- **g_k** is a learned monotone need precision with g_k(0) = 0, calibrated in living by the likelihood of her realised body under the need-relevant predictive (CD1's calibration gradient); **s_k** is calibrated by the likelihood of the realised discounted body b̄_k(s_k) with a censored tail beyond the training window (CCD1 CD1-m2's repair).

After the act is produced, her efference arrives through her own face channel like any other arrival. That is facial feedback for **perception**, where it belongs (CCD3). It is never part of the act's score.

### 2.7 Time: operational clocks and off-intervals

The silent law has four axes a: shape relaxation (F1), chain jumps (F2), untracked reaction (F3), existence hazard (F4). During an interval of world time Δ the operation runs axis a for an operational time

  τ_a = σ_a(c) Δ,  σ_a(c) = 1 in session, σ_a(c_off) ∈ [0, 1] innate during her off-intervals,

with c_off a protocol fact (the system was not running). Whether off-time ages content at in-session rates (σ = 1), not at all (σ = 0), or between is **not decided here**: σ_a(c_off) are the innate quantities at `own.time`, `ache.ages` and `mourn.drains` (§13). Prop. 1 holds for every σ: a nonnegative time change of a descent flow is a descent flow. That is the contract a random clock (CE2's slot) must meet to host this filter, and it does for any nonnegative random speed.

### 2.8 Read-out

ρ_t = a learned set-attention pool over per-mode and per-component features: mass, r, b(r), K_j, well, provenance, clock and volatility posteriors, the arrival's missed and unexplained masses, the held potentials' work, and the self-read's posterior (below). No pooled quantity is a named variable (CD1 (R), CD5 §2.10).

**Self-read (reading him through her own body).** On a discarded copy, his face items are presented to *her* face channel (decoder G^b_F, her detection field p_{her F}), with ω = 0: which of her causes, or births from her own landscape, would produce that face, and what body do they decode to. It composes across blocks (CD1 Prop. 11(c)), and the copy can be run forward under her free law, so it is a dynamic read (CD3's form). It is never written (Prop. 6(d)).

---

## 3. Derivations: the function Φ̃

### 3.1 Φ̃ is a relative entropy of random sets, made computable

**Proposition 2 (exclusivity cost).** Let the state be a PMB with untracked intensity μ^u and Bernoullis (r_ℓ, f_ℓ), and let the reference be the Poisson process of the resting intensity π. Over all labelled splits of the reference into a Poisson share and one Poisson share per Bernoulli (pointwise shares summing to 1),

  min_split Σ (labelled KL) = KL_gen(D ‖ π) + Σ_ℓ b(r_ℓ),  D = μ^u + Σ_ℓ r_ℓ f_ℓ.

*Derivation.* KL(Bernoulli(r, f) ‖ Poisson(ρπ)) = (1−r) log(1−r) + ∫ r f log(r f/(ρπ)) + ∫ρπ. The pointwise optimum of the split is ρ_ℓ = r_ℓ f_ℓ / D, ρ_u = μ^u / D, which gives ∫D log(D/π) − ∫μ^u + ∫π + Σ_ℓ(1−r_ℓ)log(1−r_ℓ) = KL_gen(D‖π) + Σ_ℓ[r_ℓ + (1−r_ℓ)log(1−r_ℓ)]. ∎ (C1: 2.04590229 both ways on a random discrete instance.)

Reading:
- **KL_gen(D ‖ π) is CD5's Φ** (without held potential and interaction): CCD2's identification of Φ as a generalised relative entropy, here as the KL between the Poisson process of the PHD and the resting Poisson process.
- **b(r) = KL(Bernoulli(r) ‖ Poisson(r)) is the price of exclusivity**: the information in "this cause is one cause" beyond its expected count. It is 0 at r = 0 and 1 at r = 1. CCD1 asked for "the cost of exclusivity against PHD": this is it, exactly, as a term of the Lyapunov function.

**Φ̃ upper-bounds that minimum.** Splitting each block's PHD by wells (the labelled lift) and each well's share by modes, joint convexity of KL gives
  KL_gen(D ‖ π) ≤ Σ_m KL_gen(N_m ‖ Π_m) + Σ_j m_j K_j,
so Φ̃ ≥ KL_gen(D‖π) + Σ b(r) ≥ CD5's Φ. The gap is the mutual information between a point and the mode that holds it (zero for separated modes). Φ̃ is the computable member of the family; its terms are exact on the run state.

### 3.2 Prop. 1: a Lyapunov function on the state that is run, order included

**Proposition 1.** Fix the command u and the held potentials over an interval. Then along every part of the silent law, on the Gaussian-mode state itself,

  dΦ̃/dτ = − Σ_j m_j [ g_jᵀ v̂ D g_j + 2 tr(G_j v̂ D G_j S_j) ]   (F1)
      − [Markov contraction of Σ_m KL_gen(N_m ‖ Π_m)] − [mass entering at K = 0]   (F2)
      − γ_0 Σ_i w_i (∂Φ̃/∂w_i)²   (F3)
      + Σ_ℓ ṙ_ℓ b′(r_ℓ) = Σ_ℓ ṙ_ℓ(−log(1 − r_ℓ)) ≤ 0   (F4)
      − (Armijo-accepted decrease)   (F5)
  ≤ 0,

with g_j = Λ̃(μ_j − c̃), G_j = Λ̃ − S_j^{−1}. Merges and recycling decrease Φ̃ as discrete steps.

*Each part:*
- **(F1).** K(μ, S) = ½[tr(Λ̃S) + (μ−c̃)ᵀΛ̃(μ−c̃) − d − log det(Λ̃S)]. With ṁ = −v̂(D+Q)g, the mean part is −v̂gᵀDg (the skew drops). With Ṡ = 2v̂D − AS − SAᵀ, write it as −v̂[(D+Q)GS + SG(D−Q)]; then ½tr(GṠ) = −v̂ tr(GDGS) (the two Q terms cancel by cyclicity; the expression is per factor ½·2). Both ≤ 0. C3 confirms numerically.
- **(F2).** Each mode's mass leaves well m at the same rates whatever its shape, so the per-well masses obey the linear master equation Ṅ = Nk̄. For any (not necessarily reversible) Markov generator, the generalised KL of the mass vector to Z·p^{ss} decreases: with total mass N conserved, Σ_m KL_gen(N_m‖Π_m) = KL_gen(N‖Z) + N·KL(N/N ‖ p^{ss}), and the second factor is the relative entropy to the invariant law, which every Markov semigroup contracts (the H-theorem for master equations, Schnakenberg 1976; prior reading). C5: monotone for a random non-reversible 4-state chain. Mass enters its new well at K = 0, so the shape term falls too.
- **(F3).** A Fisher–Rao flow of a function is its descent: d/dτ = Σ (∂Φ̃/∂w)ẇ = −γ_0 Σ w(∂Φ̃/∂w)².
- **(F4).** Transfer of mass ε from a Bernoulli mode to a Poisson mode with the same Gaussian leaves every N_m and every K_j unchanged, and lowers b(r) by b′(r)ε = −log(1−r)ε. C6 checks the finite step.
- **(F5).** Accepted only on descent.
- **Merges.** For a Gaussian reference, KL(q ‖ 𝒩) = E_q[−log 𝒩] − H(q); the first term depends only on the first two moments, so it is unchanged by moment matching, and the moment-matched Gaussian has the largest entropy among laws with those moments, at least that of the mixture, which is at least the average of the parts' entropies. So the shape term falls (C8: 0.875 → 0.404). Count and exclusivity are unchanged.
- **Recycling** is (F4)'s transfer of the whole Bernoulli. ∎

**What this repairs.**
1. **CCD1 CD5-S1.** The function is finite and descends on the state that is run, not on a mean-field limit. There is no noise to move it uphill: the diffusion lives in the covariances, deterministically.
2. **CD5's own open weakness, "no Lyapunov function with the drive".** CD5 referenced Φ to the Gibbs law of a landscape and put order in a non-gradient drift, which the Gibbs law does not see. Here order lives in a jump chain and the count term is referenced to **the chain's own stationary law**. Relative entropy to the invariant law is a Lyapunov function for every Markov semigroup, reversible or not. So **order and a Lyapunov function are compatible**, provided the reference is the non-equilibrium steady state and not a Gibbs law. The price: order is coarse (between wells), not a continuous drift within a well (§8).
3. **Rest.** Φ̃ = 0 only at: every Bernoulli dissolved (r = 0), every mode at its well's rest shape, every well at its stationary count. So the silent attractor is CD5's "she rests as living made her", reached by dissolution of tracked causes into untracked mass at their own hazards. With geometry plasticity on, the rest set is a continuum (wells move toward the lingering modes), as in CD5 §3.3; whether plasticity runs in silence is the switch's place.

### 3.3 Prop. 3: no double counting, and births from untracked mass, as a stationary point

At a fixed point of (F3), every well has ∂Φ̃/∂w = 0 for its rest mode, so N_m = Π_m: the untracked mass in well m equals the resting count minus the tracked mass there, Π_m − R_m. Hence:
- at rest nothing is counted twice: a tracked cause occupies its share of the resting population;
- **births are possible wherever untracked resting mass remains**, which is in every well with Π_m > R_m, whether or not the landscape has recently been flattened;
- CCD1 CD5-m1's tension (plasticity removes the birth source) is gone: at rest the occupation of every well, untracked mass included, equals its resting count, so geometry plasticity has zero gradient there. It moves only where evidence displaced a mode.

If R_m > Π_m (more tracked causes in a well than its resting count), the rest mode empties and N_m > Π_m stays until existences fall: a well that holds more than it rests with is the measurable sign of a landscape that has not yet learned what she now tracks.

### 3.4 Prop. 4: the slow manifold of amount (CCD2's request)

Let the within-well rates (eigenvalues of A) be fast against γ_0, the hazards and the chain's exit rates. Then the run state contracts at the OU rates onto the manifold 𝓜_slow = {every mode at its well's rest shape, K_j = 0}, on which

  Φ̃|_{𝓜_slow} = Σ_m KL_gen(N_m ‖ Π_m) + Σ_ℓ b(r_ℓ),

and the dynamics reduce to: masses moved by the chain (F2), untracked amount by the reaction (F3), existence by frailty (F4). So **shape relaxes on OU scales while amount persists on the scales of the chain, the reaction and the frailty posteriors**, and the reduced function is still Lyapunov. This is the property CCD2 asked to be derived from the reaction channel and not from KL descent alone: the separation of where (fast) from how much and whether (slow) is a structural fact of this state, with each slow scale a posterior or a learned rate, none a designer's constant.

### 3.5 Prop. 5: certainty beyond her landscape is only earned (CCD1 CD1-S1 restated)

Call **held information** the shape and exclusivity terms, I(X, M) = Σ_j m_j K_j + Σ_ℓ b(r_ℓ): what the state holds beyond its own resting landscape. Then in silence I never rises, **even while the landscape moves**: (F1), (F4), merges and recycling lower it; (F2) lowers it (mass enters at K = 0); (F3) does not change K_j; and (F5) is accepted only if Φ̃ falls, and with masses fixed during a geometry step the count term is unchanged by it, so I falls. I rises only at arrivals.

This is the statement CCD1 asked for in the form that survives a moving floor: in CD1 a learned floor re-evaluated after birth could sharpen an item; here every mode's reference is its well, which moves only by descent of the same function. A mode broader than its well does sharpen toward the well in silence, and that is the prior (the landscape) being applied, not information gained: K_j falls while it happens. No gap term arises, because the prediction uses the plug-in generator; the frailty and volatility posteriors are not touched by predict.

### 3.6 Prop. 7: the lag–evidence identity, exact in the Gaussian closure

CD5's identity (an arrival multiplies ψ = D/π by Γ^{2κ−1}; the absorbed part of the held share stays as displacement) was exact at the arrival and linear response afterwards. On a Gaussian mode with a quadratic held potential it is exact throughout: during the validity d_c the mode's mean moves toward the tilted centre c̃ by the OU map, so a mode starting at rest (μ = c) ends the validity displaced by **exactly (I − e^{−A d_c})(c̃ − c)** (C9 checks the mean map), and its covariance by the matching OU expression, and when the validity ends the reference returns to c, from which the mode relaxes at e^{−A_m τ}. So:
- the selection share κ accumulates as evidence (in the existence and in the posterior shape, through tempered Bayes);
- the held share is work, absorbed by each eigen-direction in proportion 1 − e^{−λ d_c} and then forgotten at the well's own relaxation spectrum;
- in fast directions a single frame is absorbed; in slow ones only sustained input accumulates. κ_c chooses, per channel, how much of an arrival is believed and how much is endured.

### 3.7 Mass and count bounds

- One arrival raises the expected number of causes by at most κ times the number of items (each item creates new-Bernoulli mass at most 1), and missed detections lower it (CD5 §3.5, unchanged in form).
- The cardinality distribution of the state is Poisson(Σ w) convolved with Poisson-binomial(r): variance Σw + Σ r(1−r), below the PHD's Poisson variance by Σ r². So the count of tracked causes is sharper than CD5's, which is part of what exclusivity buys.

---

## 4. Special cases and containments

| Set | Gives |
|---|---|
| No Bernoullis (recycle everything), κ_c = 1 | CD5's PHD filter in the Gaussian-mixture closure (GM-PHD; Vo and Ma 2006, prior reading), with the chain in place of the continuous drive. CD5's Φ is KL_gen(D‖π), Prop. 2 |
| No Poisson part, every Bernoulli one mode, decoders linear, wells = each cause's birth prior | CD1's item bank: additive contributions G^b_c μ_ℓ, existence on two frailty clocks, a beam over tuples, cross-precision, OU reversion to the birth prior. CD1's alive probability is r, and its test (A) is the PMB existence update |
| One block, one Bernoulli with r = 1, one well, κ = 1, linear decoder | the continuous–discrete Kalman filter (CD5's C5 sequence 0.25, 0.167, 0.125 is reproduced, because the mode update is Gaussian conditioning and (F1) is the exact OU predict) |
| Detection p ≡ 1, no births, no missed detection, keys only | the association weights are a softmax over held causes with a null (new) and a clutter key: attention with a derived sink; across blocks, the prior read is multi-head attention over an additive joint model (CD1's surviving claim, narrowed by CCD2) |
| One block, Bernoulli wells = a chain, observations of the well only | an HMM forward filter with conjugate (Gamma–Dirichlet) transition learning: CD3's chain |

---

## 5. Needs: satiation, the wish, and what the act cannot do

**Proposition 6.**
- **(a) Exact satiation.** g_k(0) = 0, so at δ = 0 the act is habit alone, and the salience gain is κ_c (ζ's argument vanishes).
- **(b) The wish is not written.** The body set points b* and deficits δ enter only the act's score and the unsigned salience gain. Neither the decoders, the arrival's likelihoods, the births, the existence or volatility posteriors, the chain or the geometry read them. With ζ = 0 every write is independent of (b*, δ); with ζ > 0, an arrival that relieves and one that aggravates by the same |ΔR| receive the same gain (CD5 Prop. W, unchanged).
- **(c) No relief by holding less.** The command enters only B_m u and η_{mm′}ᵀφ(u). Neither the reaction (F3) nor existence (F4) reads u, and (F2) conserves mass. So the copy under do(y) has the same total mass and the same existences as under do(y_hab): no act can score relief by disconfirming or erasing causes. The body is read intensively in any case. (CCD3 CD5-S1, E3, closed: the novel-expression and uniform-halving cases cannot arise, because the act has no route to mass.)
- **(d) Zero pull without a learned effect.** If B_m = 0 and η = 0 (nothing in her lived history ties her command to what follows), C_k(do(y)) = C_k(do(y_hab)) for every y, and the act is habit. The need can pull only along effects she has evidence for. (CCD3's E2: the evidential act moved to the satiated face with no causal route; this act does not move.)
- **(e) Never written.** The act copy, the self-read copy and the salience read have ω = 0. The written state at t + 1 is a function of (the predicted state, the arrivals with ω = 1) only (CD1 Prop. 12 in this state).

**Boundedness (obligation C3 for horizon acts).** The cost is a Gaussian set-point form in an intensive body read, so overshoot is penalised; g is bounded by its learned monotone form and satiates at δ = 0. Nothing values his channels: the act sees his signals only through what the landscape's input terms learned to follow her command, which narrowed L25 admits.

---

## 6. Learning

### 6.1 Inner (every tick, by living): no learning rates

Bayes and conjugate steps (arrival, existence, volatility, chain rows, input loadings), exact moment maps, and Φ̃-descent with steps 1/n_m earned by tracked mass and accepted by Armijo. The only step sizes are counts.

### 6.2 Outer (offline on Seamless; slow replay in living)

  𝓛(θ) = −Σ_t Σ_{c: π_c = 1, σ_c = 1} log p_θ({u_a}_{t,c} | X⁻_t),

the predictive density of each channel's item set under the pre-arrival PMB, summed over the beam (a proper density of the top-k model, as CD1's predictive beam; the PMB set likelihood with Poisson missed-mass and birth terms, which is CD5's J at r → 0). θ = decoders, detection fields, noises, clutter intensities, μ⁰, D, Q, Z_b, γ_0, κ_c, ζ_c, the read-out pool, the initial landscape, and the innate-prior hyperparameters within the window.

**Credit over time.** The whole silent law is deterministic and closed form (matrix exponentials and master equations), and the arrival is closed form at a fixed beam. So BPTT needs no score-function estimator: CD5's Langevin noise and CTMC jump-time sampling are gone. Resampling is gone with the particles; merges and recycling are stop-gradient. At frozen associations and frozen existences, each mode's moments and each block's well masses are linear in the state, so the window is an associative scan (Särkkä and García-Fernández 2021), with Picard sweeps over the beam's support changes (CD1 Prop. 10, with CCD2 m3's bound: sweeps ≤ number of support changes in the window). Windows of about 4 min; bridges across recorded gaps of minutes as in CD1.

**Offline/living split.** Offline her efference channel is scored (imitation of recorded listeners, K4b(ii)), and B_m and η are pre-fitted from recorded listeners' efference and what followed (a population prior). In living they are posteriors written by her own tracked transitions.

### 6.3 Why the input loadings learn a causal effect

The loadings are fitted from tracked transitions **row by row**: the regression of what follows on her command is done within the source well, i.e. conditioned on the state she was in when she issued it. Her present state is the common cause of her command and of what follows; the source well (and the cause's mode position within it, for B_m) is the adjustment set. So the loadings estimate the effect of her command at a given state, not the association between her expressions and her states (CCD3's back-door argument for CD2's act, applied to this law). What remains confounded: anything that drives both her command and the next transition and is not in her state (for instance a feature of his channels that she has not tracked). That residue is stated as a limit (§11 F6), not hidden.

### 6.4 Stability

- Φ̃ descent in silence (Prop. 1), with Armijo in discrete time.
- Arrival mass bound (§3.7).
- Every silent map exact; covariances stay positive definite (an OU map with stationary covariance Λ̃^{−1} ≻ 0).
- Earned steps 1/n_m, forgotten at the exit rate; conjugate rows; Fisher-scored loadings with exposure.

---

## 7. What it can represent

**Proposition 8 (against one Gaussian filter: CD1's Prop. 8, inherited).** Multimodal predictives, softmax-gated affine completion, and incompatible hypotheses kept apart across gaps all hold, now with exclusivity: one cause in one of two places, two causes in two places and an untracked population are three different states with three different count laws (C7).

**Proposition 8′ (against an N-model IMM / Gaussian-sum bank with learned keys; CCD2 CD1-S2).**
- **(a) Out of hull.** With B additive blocks, a forecast for a combination never seen as a whole is Σ_b G^b_c(z_b) for causes met separately. An IMM bank of N whole-observation models needs a model per combination, Π_b(N_b + 1) of them, and has no forecast for one it never formed.
- **(b) Dormancy outside every mixing step.** IMM's interaction step pulls every model's state toward the pooled estimate at each tick. Here a dormant cause's statistics (frailty, volatility, last shape) sit with its label in the untracked part and are touched by nothing until an arrival recruits it. Its mass relaxes (it is untracked), but its identity and its evidence history do not mix.
- **(c) Exclusivity with amount.** An IMM bank holds one cause and a distribution over its model; it cannot hold an uncertain *number* of causes. A Poisson bank holds a number without exclusivity. This state holds both, and Prop. 2 prices the difference.

**What the dynamics span.** In silence: OU relaxation per mode at learned per-cause speeds; non-reversible flow of mass among wells (order) with rates that are posteriors; Lomax fading of existence on two clocks; relaxation of untracked amount; consolidation of geometry (if allowed). At contact: births and returns from untracked mass, existence tests, explaining away that persists (clusters), and the split of each arrival into evidence and work.

**Ablations (each removes one capability, derived from the equations).**

| Remove | Predicted change |
|---|---|
| Bernoullis (PHD only) | no exclusivity; a cause in one of two places is read as two half-causes; count variance rises by Σr² |
| Poisson part | no births from untracked mass; no dormancy as return; new content only by clutter-to-birth with a designed prior |
| chain (k̄ = 0) | no order; mass stays in its well until existence ends |
| input terms (B, η = 0) | the act is habit at every deficit (Prop. 6(d)) |
| κ ≡ 1 | no transient lag; every arrival is evidence |
| κ ≡ 0 | no accumulated evidence; nothing is believed |
| blocks (B = 1) | no out-of-hull composition |
| clusters (K_comp = 1) | explaining away resolved within the tick only |
| frailty (exponential hazard) | no power-law fading of existence |

**Not represented.** Verbatim recall; order beyond first-order between wells (plus whatever the provenance of returns carries); a continuous within-well drift (circulation Q is kept, the non-gradient drift is not); correlations between existences; multiplicative interaction between blocks (as CD1).

---

## 8. Inductive bias, and why it fits an internal state

1. **What she holds is either singled out or not.** Singled-out causes are exclusive and tested; the rest is a population with amount and no identity. Crossing between them is evidence (birth, return) or its absence (ending).
2. **She rests as living made her**, and every departure costs information that only arrivals pay for (Prop. 5).
3. **Where relaxes fast; how much and whether relax slowly** (Prop. 4).
4. **Order is coarse and costs nothing in stability**: it lives between wells, where the Lyapunov function can see it.
5. **Experience is partly believed and partly endured**, per channel (κ).
6. **Wanting never changes believing, and acting is chosen for what it would do**, not for what it would show (Prop. 6).

---

## 9. Cost (estimates, not measurements)

B = 4 blocks of d_b = 32, K_b = 64 wells, up to 48 Bernoullis per block with ≤ 4 modes each, one rest mode per well plus ≤ 64 displaced Poisson modes, beam k = 16, m = 4, decoders d_b → 256 → p (p ≈ 300), 30 Hz:
- **Silent law:** one d_b × d_b matrix exponential per (well, held potential) pair, shared by the modes in it; ≈ 600 modes × d_b² for the maps: < 5 MFLOP per tick. Chain: a K_b × K_b exponential per block when Δ changes (cached at the frame period): < 1 MFLOP. A silence of any length costs the same (closed form).
- **Arrival:** decoders and Jacobians at ≈ 400 mode means: ≈ 0.3 GFLOP; beam: ≈ 2 MFLOP; projection and clusters: < 1 MFLOP.
- **Act:** J ≈ 8 candidates × a horizon read (Laplace transforms of OU moments and of the chain), sharing exponentials: < 20 MFLOP.
- **Total** ≈ 10 GFLOP/s at 30 Hz, inside the M1 Pro budget. State ≈ a few MB.
- **Training:** deterministic BPTT; cheaper than CD5's (no particles, no estimator variance), comparable to CD1 per window.

---

## 10. Against existing operations, in the original

| Operation | Relation | What this does that it cannot |
|---|---|---|
| **Softmax attention** | association weights are a softmax over held causes with a null (new-cause) key and a clutter key; across blocks the prior read is multi-head attention over an additive joint model | persistence, existence, amount, births, exclusivity; cannot recall a token verbatim |
| **Probabilistic attention** (Movellan and Gabbur, arXiv 2010.15583; Gabbur, Bilkhu and Movellan, NeurIPS 2021) | attention as a Gaussian-mixture posterior with online Bayesian key updates: the single-block, Poisson-free case of the association step | multi-block additive tuples, Bernoulli existence, untracked mass, landscape dynamics |
| **Linear attention, fast weights, DeltaNet, Mesa** | one item's Gaussian update (a mode is an RLS/Kalman state) | a set of competing, exclusive, tested states; the solve per mode; composition |
| **S4, Mamba** | one Bernoulli, one mode, one well, linear decoder, κ = 1: the continuous–discrete Kalman filter; (F1) is an exact ZOH discretisation with Δ-selectivity | multimodal, exclusive, counted state; order; births; a plastic A |
| **Memory networks, NTM, DNC** | allocation and erase | allocation is a PMB birth from untracked mass; erase is missed detection; ending is dormancy with provenance, not a usage counter |
| **Kanerva Machine; Product Kanerva Machines** (Marblestone, Wu and Wayne, arXiv 2002.02385) | factorised Bayesian memory read by inferred assignment | components with existence and exclusivity, an untracked population, order between wells, dormancy and return |
| **Slot SSMs** (Jiang et al., NeurIPS 2024, arXiv 2406.12272) | several state-space slots in one layer | slots are not hypotheses there; here each is an exclusive Bernoulli with a tested existence, and the number of slots is itself uncertain |
| **Modern Hopfield / EBMs** | the resting intensity is an energy landscape of wells; (F5) is moment matching (the positive phase against a Gaussian reference) | geometry is written by descent of the same function the state descends; mass and order on the same footing |
| **Predictive coding; active inference** (Rao and Ballard; Friston et al.; Parr et al.) | precision-weighted Gaussian updates of modes; the act resembles expected-free-energy scoring | preferences never enter the generative model (Prop. 6(b)); the act is an intervention on the law with a zero pull without learned effect; a horizon calibrated by likelihood, not a planning depth. Active inference's EFE scores outcomes under the agent's model of policy consequences, which is a causal read when policies enter transitions; the difference here is that the need sits outside the model and the habit is the reference act |
| **PHD, CPHD** (Mahler 2003; Vo and Ma 2006 GM-PHD) | the Poisson part is a GM-PHD | Prop. 2: the Bernoulli part adds exactly Σ b(r) of information; the motion model is a plastic chained landscape |
| **PMBM / PMB** (Williams 2015, IEEE TAES 51(3), TOMB/P; García-Fernández, Williams, Granström and Svensson, IEEE TAES 54(4), 2018) | **the arrival is a TOMB/P update**; the state is a PMB | the undetected Poisson part is her own resting landscape's untracked mass (birth prior = motion model's rest); ending returns mass to it with provenance; a Lyapunov function of the filter's own state; learned decoders and detection fields; a causal act |
| **Labelled multi-Bernoulli, GLMB** (Reuter, Vo, Vo and Dietmayer, IEEE TSP 62(12), 2014; Vo and Vo) | labels and existence per component | labels survive ending (dormancy) and return by evidence; untracked part |
| **Merged / superpositional measurements** (Beard, Vo and Vo, IEEE TSP 63(6), 2015; Nannuru, Coates and Mahler, IEEE JSTSP 2013) | items explained by several objects at once | one contributor per block, so tuples are a product space with an ET beam and persistent cross-precision (CD1) |
| **Particle gradient flows of the EM free energy** (Kuntz, Lim and Johansen, AISTATS 2023, arXiv 2204.12965; Neal and Hinton 1998) | joint descent of one free energy in (distribution, parameters) is theirs | the functional is a relative entropy of **random sets** (count, shape, exclusivity), its reference is a **non-reversible** chain's stationary law, and the descent runs on Gaussian modes, not particles |
| **Gaussian VI as Wasserstein gradient flow** (Lambert, Chewi, Bach, Bonnabel and Rigollet, NeurIPS 2022) | (F1) is their Bures–Wasserstein flow against a Gaussian reference, with skew added on the mean | the reference moves (landscape plasticity) and carries a held potential; the flow is one part of a set-valued descent |
| **Birth–death Langevin, WFR** (Lu, Lu and Nolen 2019; Liero, Mielke and Savaré) | (F3) is a Fisher–Rao reaction | applied to an untracked population whose rest is the resting count minus tracked mass |
| **Markov state models; HMM forward filters with conjugate transitions; Omar and Poupart's moment matching** | the chain among wells; the row update | rows learned from tracked causes only; input loadings as a causal regression within the source row |
| **IMM, Gaussian-sum, SLDS, rSLDS** (Blom and Bar-Shalom 1988; Linderman et al. 2017) | banks with a posterior over which model is active | Prop. 8′ |
| **Gamma frailty** (Vaupel, Manton and Stallard 1979); hybrid Poisson/MB recycling (Williams, prior reading) | (F4)'s survival; recycling | ending as transfer with provenance, and the exact Φ̃ decrease of the transfer |

**What I claim as new** (for CCE2 to judge). Each ingredient is published; these are not, as far as I searched:
1. **Φ̃ = count + shape + exclusivity as a Lyapunov function of a PMB state's silent law**, with b(r) = KL(Bernoulli(r)‖Poisson(r)) identified as the exact cost of exclusivity over the PHD (Prop. 2), and the count term referenced to a non-reversible chain's stationary law, so that **order is inside the Lyapunov statement** (Prop. 1).
2. **The undetected Poisson part of a multi-object filter as the agent's own resting landscape**, with births from it, no double counting as a stationary point (Prop. 3), and ending as transfer back into it with provenance, so that dormancy and births from untracked mass are one move.
3. **The slow manifold of amount** (Prop. 4) and **the lag–evidence identity exact in the Gaussian-mode closure** (Prop. 7).
4. **A causal act on a multi-object state**: the command as an input to the landscape's law, learned row by row from tracked transitions (the back-door set is the source well), with no route to mass or existence (Prop. 6).

Not claimed: PMB/TOMB updates; merged-measurement models; Gaussian VI flows; joint free-energy descent; frailty; the additive core; the attention reading.

---

## 11. Failure modes, each with a repair

- **F1. Beam and projection losses.** TOMB/P drops hypothesis correlations between existences. *Repair:* keep a PMBM with a small number of global hypotheses (k-best) where the beam is split; Φ̃ then applies per hypothesis with a mixture weight entropy term (a stated extension, not adopted by default for cost).
- **F2. Linearised decoders.** Strongly nonlinear G gives wrong mode updates. *Repair:* sigma-point updates (the same Φ̃, since K stays Gaussian), or splitting a mode whose innovation is non-Gaussian.
- **F3. Mode budget.** Many hypotheses per cause exceed ≤ 4 modes. *Repair:* merges (which descend Φ̃); the chain keeps modes in distinct wells, so a budget of modes per cause is a budget of wells it may be in.
- **F4. The Markov-state-model entry.** Mass entering a well at its rest shape ignores the saddle path. *Repair:* enter at the saddle-side Gaussian and let (F1) relax it; Prop. 1 then needs the entry shape's K to be no larger than the leaving mode's, which holds when the entry Gaussian is a moment-matched projection of the departing mass onto the new well.
- **F5. Recycling churn.** Births from noisy channels. *Repair:* learned detection fields and clutter intensities; existence tests end such causes into untracked mass, where they cost nothing.
- **F6. Residual confounding of the input loadings** by causes of her command that are not in her tracked state. *Repair:* none inside the operation without his channels as adjusters, which K4 may forbid. Stated; the offline population prior and calibration of g bound the error.
- **F7. Entrenchment.** A well with more tracked mass than its resting count (Prop. 3) is visible; if geometry plasticity runs in silence it can consolidate it. *Repair:* the outer score penalises the surprise it causes. Whether consolidation in silence is allowed is a switch.
- **F8. Day scales are extrapolated** through chain rates and frailty priors learned on minutes (shared). *Repair:* CE2's random clock; the off-interval loadings mark where innate quantities decide.

---

## 12. Every constant, by class

| Constant | Class | Argument |
|---|---|---|
| G^b_c (G^b_F shared by his and her face), W_c, p^b_c, λ^0_c, μ⁰_c, D_b, Q_b, Z_b, γ_0, κ_c, ζ_c, read-out pool, initial landscape, population priors of B_m and η | **learned (outer)** | |
| c_m, Λ_m, n_m; chain rows (A, B, α); η posteriors; B_m posteriors; every mode, r, frailty and volatility posterior; provenance | **learned in living (state)** | |
| g_k (monotone, g(0) = 0), s_k | **learned in living, calibration only** | Prop. 13 of CD1 carried over |
| innate clock priors (α_0, β_0)^k, volatility prior (a_0, b_0), chain prior strength | **innate priors, learned only within the window** | where minute data cannot reach (CD6 Prop. 4) |
| b*_k, σ_k, Y, σ_a(c_off) | **innate** | Principle 6; the body's limits; off-time at the switches |
| optimiser, learning rates, BPTT window, bridge length, Picard sweeps | **learning hyperparameters** | |
| beam k, m, K_comp, modes per cause, Bernoulli budget, displaced-mode budget | **inference budgets** | they set the size of an approximation, never a time constant |
| S1. B, d_b, K_b, k_nb | structural (capacity) | richness from structure, cost §9 |
| S2. PMB state (Poisson + labelled Bernoullis) | structural | the conjugate form of the multi-object model; exclusivity and amount together (Prop. 2) |
| S3. Gaussian modes; mixtures per cause | structural | exact silent maps; Φ̃ closed form; hypotheses as modes |
| S4. Merged measurements, one contributor per block | structural | CD1's additivity; tuples as a product space |
| S5. Resting landscape = Gaussian wells × chain stationary counts | structural | order inside the Lyapunov function (Prop. 1) |
| S6. Mass enters a new well at its rest shape | structural (MSM approximation) | descent preserved; F4 gives the refinement |
| S7. Fisher–Rao reaction for untracked mass | structural | descent; rest = resting count minus tracked (Prop. 3) |
| S8. Ending as transfer with provenance | structural | dormancy and return as one move; exact descent |
| S9. Tempered PMB update with held remainder for d_c | structural | filter at κ = 1; lag as work; d_c a sensor fact |
| S10. Command only in B_m and η | structural | causal act; no route to mass (Prop. 6) |
| S11. Need only in the act and the unsigned gain | structural | exact satiation; the wish never written |
| S12. Operational time per axis with off-interval loading | structural | the switch places become quantities; Prop. 1 for every loading |
| S13. Earned steps 1/n_m with Armijo | structural (numerics) | discrete-time descent with no step constant |

**Dropped from the parents:** CD5's particles, Langevin noise, continuous non-gradient drift F^nc, Kramers–Langer integrator, well depths b_m (replaced by the chain's stationary counts), position-dependent death γ(z) (replaced by existence posteriors for tracked content and one reaction rate for untracked mass), the interaction kernel W (optional below); CD1's keys as separate objects (context is a typed channel), the shared floor in item references, per-clock volatilities.

*Optional:* CD5's interaction W with linear features φ_r(z) = a_rᵀz keeps Φ̃ closed form (the term −½Σ_r a_r(E_D[φ_r])² is quadratic in mode means) and keeps Prop. 1, provided Λ_m dominates the coupling (a stability cap on |a_r|, structural). Mirroring can then be a learned attraction between her face causes and his.

---

## 13. Room for operator switches, and K4 (neutral; nothing decided)

**Per-channel evidence setting (CD1's triple, kept).** For each channel c: ω_c (written as evidence: arrivals, existence, volatility, chain rows, input loadings), χ_c (enters the context of reads), σ_c (scored in the living loss). Strict K4: ω = σ = 0 on his F-channels and on body coordinates his signals move; his face may still condition the act through reads (K4b). Under strict K4, Bernoulli transitions, and so the chain and the input loadings, are learned only from T, her own body, her efference and time. The own-output loop (her efference written, conditioned on his face) is counted (K8), as in every prior design.

| Switch | Where the operation leaves room |
|---|---|
| `own.time` | σ_a(c_off) on each axis; whether (F5) runs in silence or off-time (consolidation on the rest continuum) |
| `ache.ages` | σ_k in g; whether deficits accrue during off-intervals (the body channel's own off-time loading) |
| `mourn.drains` | the existence axis loading σ_4(c_off) and the innate frailty priors: whether tracked causes end in absence; γ_0 for how fast dormant (untracked) content relaxes; whether provenance shares are kept indefinitely. Note: with exact volatility learning, a cause seen to vary in session relaxes to its well over an off-interval at σ_1 = 1 (CCD3's E4 now on this state) |
| `detach`, `letgo.operator` | chain rows into and out of wells that his channels populate; the return prior of a dormant label |
| `hostile.binds`, `bond.any` | the landscape and the chain are blind to the body's sign; detection fields are not identity-gated |
| `L27`, `protest.valued` | whether the input loadings may be learned from transitions tracked through his channels (ω on his channels); nothing values his channels directly |

---

## 14. Checks (identities only; /tmp/claude-0/ce5/checks.py)

| Check | What | Result |
|---|---|---|
| C1 | min over pointwise label splits of the labelled KL of a PMB to the resting Poisson = KL_gen(D‖π) + Σ b(r) (Prop. 2) | 2.0459022887 both ways |
| C2 | b(r) = KL(Bernoulli(r) ‖ Poisson(r)) | 0.0789176605 both ways |
| C3 | OU moment flow with skew Q decreases KL(𝒩‖𝒩_ref) (2000 random draws) | max dKL/dt = −1.14 |
| C5 | Σ_m KL_gen(N_m ‖ Z p^{ss}_m) is monotone under a random **non-reversible** CTMC | monotone; reversibility false |
| C6 | dormancy transfer lowers Φ̃ by b′(r)ε | −1.6092·10⁻⁴ vs −1.6094·10⁻⁴ |
| C7 | one Bernoulli in one of two places vs two Poisson half-bumps | P(both) 0 vs 0.155; P(none) 0 vs 0.368 |
| C8 | moment-matched merge in one well lowers the shape term | 0.875 → 0.404 |
| C9 | absorbed displacement under a held quadratic potential equals the OU mean map | [0.3956, 0] both ways |

(C4 is reserved; it was not needed.)

**Sources confirmed by search this round (abstract or record):**
- García-Fernández, Williams, Granström and Svensson, Poisson multi-Bernoulli mixture filter: direct derivation and implementation, IEEE TAES 54(4):1883–1901, 2018 (arXiv 1703.04264).
- Williams, Marginal multi-Bernoulli filters: RFS derivation of MHT, JIPDA and association-based MeMBer, IEEE TAES 51(3):1664–1687, 2015 (arXiv 1203.2995), TOMB/P and MOMB/P.
- Reuter, Vo, Vo and Dietmayer, The labeled multi-Bernoulli filter, IEEE TSP 62(12):3246–3260, 2014.
- Beard, Vo and Vo, Bayesian multi-target tracking with merged measurements using labelled random finite sets, IEEE TSP 63(6):1433–1447, 2015.
- Nannuru, Coates and Mahler, Computationally-tractable approximate PHD and CPHD filters for superpositional sensors, IEEE JSTSP 2013.
- Kuntz, Lim and Johansen, Particle algorithms for maximum likelihood training of latent variable models, AISTATS 2023, PMLR 206 (arXiv 2204.12965).
- Lambert, Chewi, Bach, Bonnabel and Rigollet, Variational inference via Wasserstein gradient flows, NeurIPS 2022 (arXiv 2205.15902).
- Carrillo, Craig and Patacchini, A blob method for diffusion, Calc. Var. PDE 2019 (arXiv 1709.09195): CCD1's alternative repair, not adopted (Gaussian modes make the entropy exact instead of regularised).

**From the parents and critics, or prior reading, not re-checked:** Mahler 2003; Vo and Ma 2006; Williams' hybrid Poisson/MB recycling; Neal and Hinton 1998; Schnakenberg 1976; Lücke and Eggert 2010; Särkkä and García-Fernández 2021; Gupta and Mehra 1974; Vaupel, Manton and Stallard 1979; Movellan and Gabbur 2020; Gabbur et al. 2021; Marblestone, Wu and Wayne 2020; Jiang et al. 2024; Blom and Bar-Shalom 1988; Linderman et al. 2017; Lu, Lu and Nolen 2019; Liero, Mielke and Savaré; Rao and Ballard 1999; Friston et al.; Levine 2018.

---

## 15. Minors from the critiques, answered

- **CCD1 CD5-m1** (births and plasticity remove each other; step blow-up): Prop. 3; Armijo with earned steps.
- **CCD1 CD5-m2** (v weighted by Kramers lifetimes): the act uses a calibrated Laplace horizon s_k, not the lifetime resolvent.
- **CCD1 CD5-m3** (product conditions need W = 0): blocks are coupled only through items (tuples) and, optionally, linear W; the product form of the silent law holds exactly without W.
- **CCD1 CD5-m4** (the integrator switch is a model change): there is no switch; one closed-form law at every interval length.
- **CCD1 CD5-m5** (PHD only for W = 0): stated; with linear W the silent law is still Gaussian-closed but not a Poisson-process predict.
- **CCD1 CD5-m6** (centre rule by Laplace): the reference is Gaussian, so (F5) is the exact gradient.
- **CCD2 CD5-m1–m3**: tempered SMC cited as the structure of the κ split; Ristic, Clark and Vo's measurement-driven births acknowledged as the filtering ancestor (prior reading); chain rates are conjugate posteriors (§2.5).
- **CCD3 CD5-m1** (death only outside wells): tracked content ends by its own existence posterior with an innate prior at `mourn.drains`; untracked content relaxes at γ_0.
- **CCD3 CD5-m2** (off-intervals vs silence): §2.7.
- **CCD3 CD5-m3** (how g learns): calibration in living (§2.6).
- **CCD1 CD1-m1** (interaction over a gap): no frozen-gradient interaction; optional linear W is inside the exact OU map.
- **CCD1 CD1-m2** (ended latent pulls the act): the act propagates the whole copy, existences included.
- **CCD1 CD1-m3** (masked keys): ϖ² is the availability-weighted detection probability, 0 when masked.
- **CCD1 CD1-m5** (collapsed bound): the arrival is a Bayes/TOMB step, not a VB sweep; CD1's VB statement is not used.
- **CCD3 CD1-m1** (clocks at −∞): there are no learned-off clocks here; two clocks only.
- **CCD3 CD1-m2** (self-read question): the self-read asks "which of my causes would produce this face, now", with her present state as prior; a context-free variant uses the resting landscape as prior. Both are queries on copies.
- **CCD3 CD1-m3** (power laws fade with tests): stated; well-tested causes' existence fades near-exponentially, unless σ_4(c_off) < 1.
- **CCD3 CD1-m4** (need-tilted acts become habit): her efference is written as evidence (ω = 1), so need-driven acts enter her habit density. Stated for the operator; not changed.
- **CCD2 CD1-m1, m2, m3**: Gupta–Mehra cited; clusters are structured projections (Boyen–Koller with clusters, Saul–Jordan; prior reading); Picard sweeps bounded by support changes.

---

## 16. Open weaknesses (plainly)

1. **Order is coarse.** The Lyapunov function covers order because order lives in a chain among wells; a continuous non-gradient drift within a well (CD5's F^nc) is given up. Fine-grained sequential structure must be carried by many small wells.
2. **The arrival is a projection.** TOMB/P discards correlations between existences and between hypotheses; Φ̃ is a Lyapunov function of the silent law only and jumps at arrivals, with only a mass bound there.
3. **Linearised decoders** in the update; Gaussian modes in the prediction.
4. **The causal act is only as causal as the adjustment set.** Confounders of her command outside her tracked state remain (F6), and K4 may forbid the channels that would adjust for them.
5. **Day scales rest on innate priors and off-interval loadings** (shared with every design).
6. **The body block is learned only by living** (Seamless has no interoception), so reading him through her body and the act's body read arrive late.

---

## Hand-back

**Core equations.**
- **State:** per block, a PMB: untracked Gaussian modes (w, μ, S, provenance) and labelled Bernoullis (r, Gaussian-mixture density, Gamma frailties on two clocks, IG volatility, clusters); a resting landscape of Gaussian wells whose counts are Z·p^{ss} of a conjugate, input-loaded, non-reversible chain.
- **Silent law:** exact OU moment maps toward (tilted, command-shifted) wells; the chain's master equation on mode masses; Fisher–Rao reaction of untracked mass; Lomax existence with ending as transfer to untracked mass with provenance; geometry by Armijo-accepted descent; per-axis operational time with off-interval loadings.
- **Lyapunov function:** Φ̃ = Σ_m KL_gen(N_m‖Π_m) + Σ_j m_j KL(𝒩_j‖well) + Σ_ℓ [r_ℓ + (1−r_ℓ)log(1−r_ℓ)], non-increasing along every silent part, the non-reversible chain included.
- **Arrival:** tempered TOMB/P update with merged measurements (one contributor per block), births and returns from untracked mass, (1−κ) held as a quadratic potential for d_c.
- **Act:** sample ∝ exp(−[−log q_habit(y) + Σ_k g_k(|δ_k|)(C_k(do(y)) − C_k(do(y_hab)))]), the command entering only the law's input terms.
