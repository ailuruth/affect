# CC6: The driven landscape. Selection and transport on a metastable landscape that her lived occupation shapes

Designer CC6, round CC (core operation; new-start slot), 2026-12-14. Starting field: nonequilibrium statistical physics.

**Binding sources.** 00-brief.md of this round; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md; constraints.md §1–3. I skimmed critic-CCB1 §1–2 and CB1 §0–1 only to see what has been tried. I did not build on the evidential flow. §9 says where I ended close to it, and what this field adds.

**No validation was run.** The only computations are six identity checks, K1–K6 (§3.10), in /tmp/claude-0/cc6/checks.py. There was no simulation of behaviour, no scripted partner, no gate and no benchmark.

---

## 0. The operation in one paragraph

Her state is a **cloud of N weighted particles** in a learned latent space, together with a **landscape** the particles move in. Experience does not write into the state. It is a **protocol**: a time-dependent energy term that couples each present input channel to the latent, through her own decoder.

Each change of the protocol does **work** on every particle. A learned fraction κ_c of that work, per channel, is absorbed at once by **selection**: the particle's log-weight drops by κ_c times the work it received (a Jarzynski / Feynman–Kac reweighting, which is a softmax over particles). The rest, 1 − κ_c, has to be absorbed by **transport**: overdamped Langevin motion under the new energy, with dissipation, a learned circulation, and a learned non-conservative drive between basins.

The work that is not absorbed is stored as **lag**: the distance between where she is and where the present would put her. The lag is erased only at the rate of her landscape's relaxation spectrum. Inside a basin that takes seconds. Across a barrier it takes Kramers times, which are exponential in learned barrier heights. So that lag is her memory.

The landscape is itself a slow degree of freedom. It has K log-sum-exp wells and a non-reciprocal K×K drive between them. These are fitted online, by maximum likelihood, to **her lived occupation**: wells deepen where she spends more time than her own free dynamics predicts, and the drive learns the order in which experience has moved her between basins. Over long gaps the same generator is used in its exact metastable limit, a Markov jump process between wells with Kramers rates.

Work, surprise (ΔF), dissipation (W − ΔF, which is the KL from her anticipated state to the new equilibrium), heat and entropy production fall out of the step as state readouts. None of them is a named variable.

---

## 1. Objects

| Object | Space / shape | Kind |
|---|---|---|
| latent point | z ∈ ℝ^d, d ≈ 128 | |
| particles (the fast state) | {(z_i, a_i)}_{i=1..N}, N ≈ 128. a_i ∈ ℝ is a log-weight, w_i = softmax(a)_i | state |
| ensemble | ρ_t = Σ_i w_i δ_{z_i}, the empirical measure | state |
| wells (the landscape memory) | for m = 1..K (K ≈ 256): centre c_m ∈ ℝ^d, depth b_m ∈ ℝ, diagonal precision Λ_m = diag(λ_m) with λ_m ∈ ℝ^d_{>0}, occupancy count n_m > 0 | state (fast-plastic) |
| inter-well drive | α ∈ ℝ_{≥0}^{K×K} with α_mm = 0, stored sparse over the k_nb ≈ 8 nearest wells | state (fast-plastic) |
| experience | x_t ∈ ℝ^p, split into typed channel groups c = 1..C (own face and voice, partner face and voice, word embeddings, body/interoception, timing), with mask m_{t,c} ∈ {0,1} and elapsed time Δt_t > 0 | input |
| slow parameters θ | decoder g_θ = (g_c): ℝ^d → ℝ^{p_c}; coupling precisions Π_c (diagonal); base confinement U_0; homeostatic weights ω; mobility D = diag(D_1..D_d); circulation Q = LRᵀ − RLᵀ (rank 2r, so Qᵀ = −Q); selection strengths κ_c ∈ [0,1]; readout maps | learned offline, slow in living |

The masks carry typing, missing channels and the own-voice echo (m = 0), as constraints.md §1–2 requires. The operation reads only the masked x. It never reads a label.

---

## 2. The operation

### 2.1 The energy (the protocol)

E_t(z) = U_0(z) + U_B(z) + V_{M_t}(z) + Σ_c m_{t,c} ℓ_c(x_{t,c} | z)

with these terms:

- **Wells:** V_M(z) = −log( 1 + Σ_m exp( b_m − ½ (z − c_m)ᵀ Λ_m (z − c_m) ) ).
  - The "1 +" is a flat background well of depth 0. It sets the gauge of the depths, so V ≤ 0 and V → 0 far from all wells. Its responsibility r̃_0 is the mass that no well explains (§2.5).
  - The responsibility of well m is r̃_m(z) = e^{b_m − ½‖z − c_m‖²_{Λ_m}} / (1 + Σ_k e^{…}), and ∇V_M(z) = Σ_m r̃_m(z) Λ_m (z − c_m).
- **Coupling:** ℓ_c(x_c | z) = ½ (x_c − g_c(z))ᵀ Π_c (x_c − g_c(z)) − ½ log det(Π_c / 2π). This is a normalised negative log-likelihood of the channel under her own decoder.
  - The partner's face and voice channels use **the same decoder blocks** that produce her own face and voice. So a perceived face is explained by the latent that would make her own face do that (Principle 3, structural choice S7).
- **Body:** U_B(z) = ½ Σ_k ω_k (g_{B,k}(z) − h*_k)². The h*_k are the innate body set points, and g_B is the decoder's body block. Its force is exactly zero wherever g_B(z) = h* (§3.9).
- **Confinement:** U_0(z) = ½ zᵀ diag(ε) z + u_θ(z), with u_θ a bounded MLP. The quadratic part guarantees confinement, and with it ergodicity.

### 2.2 The free generator: dissipation, circulation, drive

At fixed protocol, the particles follow the Itô SDE (temperature gauge T = 1; S2)

dz = [ −(D + Q) ∇E_t(z) + D F^nc(z) ] dτ + √(2D) dB_τ,    F^nc(z) = Σ_m r̃_m(z) Σ_{m'} α_{mm'} (c_{m'} − c_m).

The three parts of the drift are these.

- **−D∇E (dissipative).** This alone gives detailed balance with stationary density ∝ e^{−E}.
- **−Q∇E (circulation).** Q is constant and antisymmetric. It leaves e^{−E} stationary (§3.6, check K5), but it adds probability currents, rotation in phase-like planes and faster mixing. This is the "complete recipe" form of Ma, Chen and Fox (NeurIPS 2015, arXiv 1506.04696), with Γ = 0 because Q is constant.
- **D F^nc (non-conservative drive).** Inside well m it is a constant push toward the wells m' that α_m· names. Σ_m r̃_m(z) v_m is not a gradient, so this term breaks detailed balance, and the stationary state is a true nonequilibrium steady state (NESS). §3.6 argues why this term is needed and Q is not enough.

### 2.3 The one equation

On the density of her state, with the landscape as a slow field, the operation is a tilted, driven Fokker–Planck equation (Fokker–Planck–Feynman–Kac):

**∂_τ ρ = −∇·( [−(D+Q)∇E_τ + D F^nc] ρ ) + ∇·(D ∇ρ) − Σ_c κ_c ( Ẇ_c − ⟨Ẇ_c⟩_ρ ) ρ,**    Ẇ_c(z, τ) = ∂_τ [ m_{τ,c} ℓ_c(x_{τ,c} | z) ]   (O)

**∂_τ M = 𝒫(ρ, M)**   (plasticity, §2.5)

- Ẇ_c is the rate at which channel c's protocol does work on a particle at z. Experience arrives at discrete ticks, so Ẇ_c is impulsive: δ(τ − t) ΔE_{c,t}(z), with ΔE_{c,t}(z) = m_{t,c} ℓ_c(x_{t,c}|z) − m_{t−1,c} ℓ_c(x_{t−1,c}|z).
- Inputs are held between ticks. This is the protocol of Still, Sivak, Bell and Crooks (PRL 109, 120604, 2012; arXiv 1203.3271).
- A channel that stops is a tick with m = 0. The operation knows nothing of gaps as such.
- Changes the landscape makes to itself are absorbed by transport only (κ = 0 for ∂_τ V_M; S9).

(O) is the whole operation. Everything below is its particle realisation, its long-time limit, its plasticity, and identities about it.

### 2.4 One tick, as particles (t − 1 → t)

1. **Relax for the elapsed time** Δt_t under the held energy E_{t−1}.
   - *Fine part:* n_f = min(⌈Δt_t / h⌉, n_max) Euler–Maruyama steps of §2.2, with step h.
   - *Coarse part:* if Δt_t > n_max h, the remainder τ_r = Δt_t − n_max h is run on the metastable limit of the same generator (§2.6): P ← exp(τ_r K_θ) P over wells. Each particle is then reassigned to a well m by multinomial draw from P (weights kept), and re-drawn from that well's local equilibrium N(c*_m, H_m^{−1}), where c*_m is the minimum of E near c_m and H_m its Hessian (Laplace).
2. **Arrival (work and selection).** For each particle:
   - W_{c,i} = ΔE_{c,t}(z_i) and W_i = Σ_c W_{c,i};
   - a_i ← a_i − Σ_c κ_c W_{c,i};
   - resample (systematic) when ESS = 1/Σ w_i² < N/2, which resets a to uniform.
3. **Thermodynamic readouts at the arrival.** Per channel, with the pre-arrival weights w:
   - mean work W̄_c = Σ_i w_i W_{c,i};
   - free-energy change (surprise) ΔF_c = −log Σ_i w_i e^{−W_{c,i}};
   - dissipated work W^diss_c = W̄_c − ΔF_c ≥ 0.

   Over the relaxation of step 1:
   - heat Q̄ = Σ w (E(z_end) − E(z_start)) under the held E;
   - coarse activity A_t, the number of weighted well-to-well transitions;
   - the distance from rest, 𝒟_t = Σ_m P_m log(P_m / π^θ_m) (§2.5).
4. **Plasticity** 𝒫 (§2.5), with the particles as they lived the interval.
5. **Output.** The readout vector is
   s_t = [ attention-pooled particles (learned queries over {z_i}, weights including w_i); the well occupancy P projected; (W̄_c, ΔF_c, W^diss_c)_c, Q̄, A_t, 𝒟_t ].

   The outputs are y_t = R_θ(s_t). Her own face and voice are also coordinates of the decoder, so an alternative readout is g_own of a particle sampled by w. That is a commitment rather than a mean. The readout family is a structural choice (S10).

### 2.5 Plasticity 𝒫: the landscape fitted to lived occupation

Let:
- P_m = Σ_i w_i r̃_m(z_i), the occupancy of well m over the interval (averaged over the fine steps);
- π^θ, the stationary distribution of the coarse chain K_θ (§2.6) under the **free** landscape, with every exteroceptive coupling off, computed by warm-started power iteration on K states.

The three rules are:

- **Count:** n_m ← e^{−Δt/τ_n} n_m + Δt P_m.
- **Depth (contrastive):** b_m ← b_m + η_b Δt (P_m − π^θ_m).   (P1)
- **Centre and precision (online EM, natural step 1/n_m):**
  - c_m ← c_m + (Δt/n_m) Σ_i w_i r̃_m(z_i)(z_i − c_m);
  - λ_m^{−1} ← λ_m^{−1} + (Δt/n_m) Σ_i w_i r̃_m(z_i)((z_i − c_m)^{⊙2} − λ_m^{−1}), clipped to λ ≤ λ_max = 1/(2h max D).   (P2)
- **Drive (Poisson likelihood of coarse transitions):**
  - let n̂_{mm'} be the weighted number of particles that went from well m to well m' during the interval (tracked through resampling by parent);
  - let ê_{mm'} = Δt k_{mm'} P_m be the number the free chain predicts;
  - then α_{mm'} ← [ α_{mm'} + η_α Σ_{m''} (n̂_{mm''} − ê_{mm''}) ∂ log k_{mm''}/∂α_{mm'} ]_+.   (P3)
- **Recycling (no threshold):** the background is treated as well 0 with count n_0. When n_0 > min_m n_m, the least-occupied well is moved to the weighted mean of the background-assigned particles, with b = 0, λ = median λ, n = n_0, α row and column zeroed.

**What each rule is.**
- (P1) is the gradient of the coarse log-likelihood Σ_m P̄_m log π^θ_m with respect to b_m, in its reversible part, since ∂ log π_k/∂b_m = δ_km − π_m.
  - It is the Boltzmann-machine contrast: positive phase her lived occupation, negative phase her own free dynamics.
  - The negative phase is taken from the coarse chain in closed form, not from a second MCMC chain (§3.8).
- (P2) is matching of the within-well moments to the local equilibrium, whose negative phase (mean c_m, variance λ^{−1}) is analytic.
- (P3) is the gradient of the Poisson-process log-likelihood of the observed jumps.

All three use only quantities local to a well and its neighbours.

**The positive phase is the ensemble as she lived it, driven.** The transitions counted in (P3) include those that experience forced. So the free chain learns to make, by itself, the moves that experience has made her make. That is anticipation (§3.5).

### 2.6 The metastable limit (the gap operator), derived from the same generator

Write E^free for E without exteroceptive couplings. For each well m and each neighbour m' among its k_nb nearest:

- **barrier** along the straight path γ(s) = c_m + s(c_{m'} − c_m), using 16 points and a golden-section refine:
  B_{mm'} = max_{s∈[0,1]} E^free(γ(s)) − E^free(c*_m);
- **drive work to the barrier top:**
  W^nc_{m→m'} = ∫_0^{s*} D F^nc(γ(s))·γ'(s) ds, which is linear in α;
- **rate:** k_{mm'} = ν_{mm'} exp( −[B_{mm'} − W^nc_{m→m'}]_+ ), with Kramers–Langer prefactor ν_{mm'} = (D_γ/2π) √( E''_γ(c*_m) |E''_γ(s*)| ), the along-path curvatures and D_γ the mobility along the path.

K_θ is the generator with these off-diagonal rates.

This is the Eyring–Kramers / Freidlin–Wentzell limit of §2.2, with three approximations, all stated:
1. a straight transition path instead of the minimum-action path;
2. a one-dimensional prefactor instead of Langer's determinant ratio, and with no correction for Q (Bouchet and Reygner, Ann. Henri Poincaré 2016, arXiv 1507.02104, give that correction for irreversible diffusions; it changes the prefactor and not the exponent when the quasi-potential is E);
3. a drive's quasi-potential approximated by subtracting its work along γ (Bell-type barrier lowering).

All three can be refined (string method; the full Langer formula) without changing the operation. None adds a parameter: the gap operator has **no constants of its own**.

---

## 3. Derivations and identities

### 3.1 κ = 1 tracks the present exactly; κ = 0 is pure physics

Hold D, Q fixed and set F^nc = 0. Let π_τ ∝ e^{−E_τ}, so ∂_τ π = −(∂_τE − ⟨∂_τE⟩) π, and the Fokker–Planck operator annihilates π_τ for every Q. Then ρ = π solves (O) with κ = 1. That is Jarzynski's construction (Jarzynski 1997; Hummer and Szabo 2001), and the particle version is annealed importance sampling (Neal 2001).

Check K1, on a 1-D double well with an oscillating tilt (mean KL(ρ‖π_t)):

| κ | mean KL(ρ‖π_t) |
|---|---|
| 1 | 1.8·10⁻⁷ |
| 0.5 | 0.10 |
| 0 | 0.67 |

So κ_c is **one learned number per channel that interpolates exactly between Bayesian reweighting (she is where the present puts her) and physical relaxation (she gets there only by moving)**.

### 3.2 Memory is unabsorbed work stored as lag

Write ρ = ψ π_τ. Substituting into (O), with F^nc = 0:

∂_τ ψ = L̃ ψ + Σ_c (1 − κ_c)(Ẇ_c − ⟨Ẇ_c⟩_ρ) ψ,

where L̃ is the generator of the time-reversed process (Q → −Q), which is the π-adjoint of the forward generator.

- At an arrival, ψ ← ψ · e^{Σ_c (1−κ_c) ΔE_c} / norm.
- Between arrivals, ψ → 1 at the rate of L̃'s spectral gap, which is the reversible spectral gap.
- The gap is set by the landscape. Inside a basin it is of order D λ. Across a barrier it is the Kramers rate, of order e^{−B}.

So the **only** routes by which the past persists in the fast state are:
1. the injected lag (1 − κ_c)ΔE_c, decaying through her relaxation spectrum;
2. the landscape M, which the past wrote (§2.5).

There is no per-channel decay constant anywhere. Persistence is a property of *where she is* on the landscape.

### 3.3 Dissipation is the KL from her anticipated state to the new equilibrium

For an arrival on a state at equilibrium, ⟨W⟩ − ΔF = KL(π_{t−1} ‖ π_t). This is "dissipation and lag" (Vaikuntanathan and Jarzynski, EPL 2009) and the Kawai–Parrondo–Van den Broeck relation. Check K2: 1.05448 = 1.05448, and the Jarzynski average equals e^{−ΔF} to every printed digit.

For a general ρ, the Jarzynski estimator ΔF_c = −log⟨e^{−W_c}⟩_ρ is the predictive surprise. It is the log-ratio of the predictive densities of the new and the held input under her pre-arrival ensemble. W^diss_c ≥ 0 is the extra cost of having been in the wrong place.

Averaged over the signal, and for a state relaxed to equilibrium before each change, Still et al. (2012) identify the mean dissipated work with the **nostalgia**: the information her state holds about the past signal that does not predict the next one (I_mem − I_pred, in their notation; I read their statement from the abstract and summaries and did not check the PRL equations line by line).

So the decomposition **total work = surprise + dissipation** splits her per-tick cost into:
- what the world did that was unpredictable (ΔF);
- what her own state carried that did not help (W^diss).

This is the field's own account of prediction, and it is the outer objective's optional regulariser (§6).

### 3.4 Within a tick: an H-theorem

At held E with F^nc = 0, the free energy ℱ[ρ] = ∫ρE + ∫ρ log ρ obeys

dℱ/dτ = −∫ ρ ‖∇ log(ρ/π)‖²_D ≤ 0.

Q drops out because ∫ ρ ∇log(ρ/π)ᵀ Q ∇ log(ρ/π) = 0. The heat released over the relaxation is the lag erased. With F^nc ≠ 0 the stationary state is a NESS. ℱ relative to the NESS density (the Hatano–Sasa excess free energy) still decreases. Its density is not available in closed form, which is why (P1) uses the coarse chain's π^θ.

### 3.5 Plasticity has a fixed point, and the fixed point is anticipation

(P1)–(P3) are stationary when three conditions hold together:
- the lived well occupation equals the free chain's stationary occupation (P̄ = π^θ);
- the lived within-well moments equal the local equilibria;
- the lived transition counts equal the free chain's rates.

In words: **her undriven dynamics reproduce, on average, where living has held her and the order in which it moved her.** When this holds, the protocol has nothing systematic left to move her toward. The expected injected lag, and with it the average dissipation, is what remains of the unpredictable part. This is the field's sense of "adapted to the drive" (Perunov, Marsland and England, PRX 2016), made into a stated local learning rule.

A trivial fixed point (ignore the input) is not available to the fast rules, because the coupling ℓ belongs to θ and the fast rules cannot touch it. The outer objective (§6) keeps ℓ informative.

### 3.6 Why a learned drive, and not only circulation

Q-form dynamics keep e^{−E} stationary (check K5: |∇·J_Q| / |J_Q| = 1.2·10⁻³ on a grid, which is discretisation error). Near a saddle s, ∇E ≈ H_s(z − s). So the stationary current −Q∇E π through the dividing plane is odd in (z − s) around a symmetric Gaussian, and **its flux integrates to zero at leading order in the noise**.

I take this to mean that Q alone gives the coarse chain only a prefactor asymmetry: at low noise, between basins, it is reversible to leading order. This is my derivation by Laplace approximation, and I flag it for the critics. It is consistent with Bouchet and Reygner's result that the exponent is the quasi-potential, which here is E.

So a learned **order** between basins (A tends to be followed by B, not B by A) cannot be carried by any dynamics whose stationary density is the known Boltzmann one. It needs a genuine non-gradient force. That is F^nc, a non-reciprocal interaction between wells: m pushes toward m' without m' pushing back, as in non-reciprocal phase transitions (Fruchart, Hanai, Littlewood and Vitelli, Nature 2021) and the asymmetric Hopfield sequence term (Sompolinsky and Kanter 1986). The price is a stationary density that is not closed-form. The coarse chain pays it.

### 3.7 Time scales: exponential in learned geometry, power laws from experience statistics

- **Kramers.** Escape time from well m is of order ν⁻¹ e^{B}. With learned barriers B ∈ [2, 20], the range is e² to e²⁰ (7 to 5·10⁸ in units of ν⁻¹): from reflex to temperament, from O(1) learned numbers. A tilt that lowers a barrier by ΔB speeds escape by e^{ΔB}, which makes input-dependent rates **exponentially sensitive to content**.
- **Trap model** (Bouchaud, J. Phys. I 1992). Suppose well depths are exponentially distributed, with density ∝ e^{−b/b_0}. Then escape times τ ∝ e^{b} have a power-law tail ψ(τ) ∼ τ^{−1−1/b_0}, with aging.
- Under (P1), e^{b_m} grows with the lived share of well m (for separated wells, π_m ∝ e^{b_m}|Λ_m|^{−1/2}; check K4 gives 0.18/0.72/0.10 against 0.17/0.76/0.07, with the 1-D wells overlapping, so it is a Laplace approximation). If the occupation shares are heavy-tailed (Pareto with index a), the depths are exponential with b_0 = 1/a (check K6: mean log-Pareto 0.590 against 1/a = 0.588).
- So **power-law persistence follows from a Zipf-like distribution of lived states**, with exponent 1 + a. Nothing sets it by hand.

### 3.8 The negative phase without a second chain

For (P1), π^θ comes from K_θ by power iteration, in O(K k_nb) per sweep. This is the field's coarse-graining (Markov state models; Prinz et al., J. Chem. Phys. 2011) used as the negative phase.

It avoids the classical failure of persistent contrastive divergence (Tieleman 2008): a fantasy chain that cannot cross barriers underestimates deep wells and drives runaway deepening. In return, π^θ carries the approximations of §2.6.

### 3.9 Fluctuation and response: salience is fluctuation

At κ = 1 equilibrium (ρ = π_t), perturb input channel c by δ. To first order ΔE = −δᵀ e_c(z), with e_c(z) = Π_c(x_c − g_c(z)), the precision-weighted prediction error field. The static fluctuation–dissipation theorem gives, for any readout A,

∂⟨A⟩/∂δ = Cov_ρ( A, e_c ).

So her **sensitivity to a cue is the covariance, across her current hypotheses, between what she would do and what that cue would contradict.**
- It is content-dependent through e_c and state-dependent through ρ.
- It vanishes along any channel on which all her particles predict the same thing.
- It is need-dependent because U_B shapes where ρ sits.

The body force −∇U_B vanishes exactly at g_B(z) = h*, so the innate pull is zero at satiation (the IS-9 constraint), though fluctuations remain.

Away from equilibrium (κ < 1, Q ≠ 0, F^nc ≠ 0), the dynamic FDT fails. The Harada–Sasa equality (PRL 2005) turns the violation into the entropy production rate, given the known D, and a Cugliandolo–Kurchan–Peliti effective temperature per time scale (PRE 1997) is readable. These are readouts of the operation, not parts of it.

### 3.10 Checks run (/tmp/claude-0/cc6/checks.py)

- K1. κ = 1 tracks π_t, κ < 1 lags (§3.1).
- K2. ⟨W⟩ − ΔF = KL(p₀‖p₁), and the Jarzynski equality holds.
- K3. One gradient step of size 1/λ on V_M, with equal isotropic precisions and negligible background, equals softmax(λCz + b − ½λ‖c‖²)·C, to 2·10⁻¹⁶.
- K4. Well occupancy ∝ e^{b}λ^{−1/2} (Laplace, approximate).
- K5. Q-flux is divergence-free.
- K6. The log of a Pareto variable is exponential.

---

## 4. What it can represent

- **Multimodal state.** ρ is a cloud: several incompatible readings of her condition at once, with commitment by sampling (§2.4 step 5). An SSM's single mean cannot hold this, and neither can a fast-weight matrix read by a single query.
- **Persistence that depends on content and on location.** Lag decays at the local relaxation rate (§3.2). The same input persists for seconds in a shallow region and for days in a deep basin. Gated SSMs and delta rules hold a per-channel or per-head decay, whose value is set by the current input, not by where the state sits.
- **Regime structure.** K basins with a learned, non-reciprocal transition graph between them: discrete moods and modes, each with continuous content, and partial transitions in between.
- **Directed sequences and anticipation.** F^nc moves her toward the basin that has followed the current one, before the input arrives (§3.5–3.6).
- **Rhythms.** Q rotates in learned planes. Combined with F^nc cycles, this gives limit-cycle-like circulation between basins.
- **Tipping.** Driving a barrier toward zero gives an abrupt change of basin (a saddle-node in the tilted landscape), and the dependence on history follows from metastability. K11 says no hysteresis is demonstrated in daily life. Whether learned barriers are low enough to avoid it is for data to decide; the operation permits both.
- **Graded mixtures of reweighting and inertia,** per channel (κ_c).
- **Effective dimensionality.** The fast state has N·d particle coordinates. The landscape has K(2d + 1) numbers plus K·k_nb drives. The structure is a set (wells) with a graph (α) over a learned space, not a list of gauges. A low-dimensional version (K = 1, quadratic, N = 1) reduces to a linear SSM (§8.2). It loses multimodality, location-dependent persistence, regimes and order: four capabilities each tied to one piece of the structure, which an ablation could remove.

**What it cannot represent, or represents badly.**
- **Factorial composition.** Wells are a single partition of one space. Two independent factors need K₁·K₂ wells. (Repair, left as room: a product of landscapes over subspaces, wells per block.)
- **Exact symbolic counts and long ordered lists.** Order is first-order (Markov over wells) plus lag.
- **Extrapolation of rates beyond the training window.** Rates come from barriers learned at short scales and are exponentially sensitive to them (§11).
- **Interaction between particles.** Particles are alternatives, not parts. Mean-field interaction (a McKean–Vlasov drift through ρ, the transformer-as-particles view of Geshkovski, Letrouit, Polyanskiy and Rigollet, arXiv 2312.10794) is left as room and is not in the operation.

## 5. Inductive bias, and why it fits an internal state

1. **What is similar mixes fast; what is deep persists.** Time scales are not free per-channel parameters. They follow from geometry: distance, depth, width and drive.
2. **She becomes, at rest, what living has made her.** The free stationary state is fitted to lived occupation, so a temperament is literally the stationary distribution of her free dynamics.
3. **Experience moves her; it does not overwrite her.** The (1 − κ) part has to be traversed. The cost of being moved is a computed quantity.
4. **Sensitivity equals fluctuation** (static FDT). She is responsive along exactly the directions in which her current hypotheses disagree.
5. **Order needs breaking detailed balance.** Any learned "what comes next" shows up as entropy production, a measurable time asymmetry of her state.

These fit K11 (affine, expectation-relative updates, at least for κ near 1 and small inputs; time scales from seconds to hours; re-entry lengthens episodes) and the brief's "time scales from reflex to temperament". Item 5 adds something the earlier designs did not have: the time asymmetry of her own state can be read out.

## 6. Learning

**Outer objective (slow θ, GPU on Seamless; slow consolidation in living).** The predictive free energy of each arriving channel under her pre-arrival ensemble, plus an optional dissipation term:

J(θ) = Σ_t Σ_c m_{t,c} [ −log Σ_i w_i^pre exp(−ℓ_c(x_{t,c} | z_i^pre)) ] + λ_diss Σ_t Σ_c W^diss_{c,t}.

- The first term is the particle-filter marginal likelihood of the stream (the FIVO / AESMC / VSMC family: Maddison et al. 2017; Le et al. 2018; Naesseth et al. 2018). It is the operation's own ΔF readout with the old coupling switched off.
- λ_diss ∈ [0, 1] is a hyperparameter of learning. At λ_diss = 1 the objective is the total work, which by §3.3 penalises nostalgia. At λ_diss = 0 it is the evidence alone.
- Her own channels are in x (efference), so J also trains the generation of her own face and voice from recorded listeners (K4b's imitation route).
- The partner channels are predicted, never maximised. Whether prediction of his channels may train anything is L27's question; the term is separable per channel.

**Credit over time.**
- Backpropagation through time through the reparameterised Langevin noise, the selection weights, and the plasticity steps (P1)–(P3). So η_b, η_α and τ_n are meta-learned inside the graph, as in differentiable plasticity.
- Resampling is cut with a stop-gradient, as in FIVO. Truncated windows cover one interaction (about 4 min).
- The gap operator is differentiable through B and ν, but data never exercises it at hours-to-days scale. Those time scales are **inherited** from the same landscape parameters through Kramers' law, not fitted.

**Stability.**
- Confinement (ε > 0) makes the SDE ergodic, so particles cannot diverge.
- The λ cap keeps Euler–Maruyama stable (h λ D < ½).
- Count-based steps 1/n_m make (P2) a Robbins–Monro average.
- (P1) has the fixed point P̄ = π^θ, and its linearisation is −η_b(diag π − ππᵀ), negative semidefinite on the simplex, so it is locally stable for the reversible part.
- (P3) is a Poisson score step; the clipping and the decaying counts bound it.
- Selection degeneracy is handled by ESS resampling and Langevin rejuvenation.
- The coupled (ρ, M) system can still have self-fulfilling fixed points (§10, F3).

## 7. Cost

Per tick, with N = 128, d = 128, K = 256, n_f = 4 and a decoder MLP of d → 512 → p (p ≈ 300):
- wells: O(N n_f K d) ≈ 17 MFLOP;
- decoder and its gradient: about 3 × N n_f × 0.4 MFLOP ≈ 0.6 GFLOP.

At 30 Hz that is about 20 GFLOP/s, well inside the M1 Pro. State memory is under 1 MB.

The gap operator runs once per gap: barriers O(K k_nb · 16 · K d) ≈ 0.5 GFLOP, a 256×256 matrix exponential, and Laplace resampling, all under a second. π^θ is a power iteration on a sparse K-chain.

Training memory is dominated by the particle trajectories: N × n_f × (7200 ticks) × d × 4 B ≈ 1.9 GB per sequence before checkpointing. A single A100 class GPU suffices. Cost is comparable to CB1-class designs; I give no hour estimate because nothing was run.

## 8. Against existing operations (in the original)

### 8.1 Attention (softmax and linear)

Softmax attention is contained twice, as limits.
1. **Selection.** With Gaussian ℓ, the arrival's log-weight update −κ_c ℓ_c(x|z_i) is a softmax over particles of a quadratic score between the input (query) and g(z_i) (keys): attention of experience over her hypotheses, at inverse temperature κ_c.
2. **Retrieval.** At T → 0, one step of size 1/λ on V_M is the modern-Hopfield / attention update, softmax(λCz + b′)·C (K3; Ramsauer et al. 2021).

What attention lacks:
- noise and an ensemble;
- persistence (attention holds a cache with no time scale);
- an exact interpolation between re-selection and transport;
- a written memory whose occupancy and order are fitted to lived time;
- time asymmetry.

Linear attention is a fast-weight sum (§8.3).

### 8.2 SSMs (S4, Mamba)

Take one quadratic well, linear-Gaussian coupling, κ = 0, and the noise-free mean. The particle mean follows the OU process ż = −(D + Q)Λ(z − c) − DG ᵀΠ(Gz − x). That is a continuous-time linear SSM with A = −(D+Q)Λ − DGᵀΠG: dissipation plus rotation, exactly discretised over Δt. Δt-selectivity is Mamba's Δ (Gu and Dao 2023).

With κ = 1 and N → ∞, the same limit is the Kalman–Bucy filter.

What SSMs lack:
- multiple basins;
- persistence that depends on location;
- time scales exponential in learned geometry;
- plasticity of A from lived occupation;
- a multimodal state.

### 8.3 Fast-weight and delta-rule memories (Schmidhuber 1992; Schlag et al. 2021; DeltaNet; Longhorn)

(P2) is a competitive delta rule: c_m moves toward the particles by r̃_m(z − c_m)/n_m. That is online EM / soft k-means with count-annealed steps, closer to Kohonen than to an outer-product write. (P1) and (P3) have no analogue in fast-weight memories:
- (P1) writes the **depth** by a contrast with the memory's own predicted occupation;
- (P3) writes an **order** between memories, as a Poisson rate.

A delta rule stores associations. This stores where she lives, and how she moves.

### 8.4 Memory networks and NTM

Content addressing is the responsibility r̃. There is no location addressing, and no hand-set allocation: recycling compares two counts. Reads are not explicit. Memory acts by force on the particles, so it shapes the state's motion rather than returning a vector.

### 8.5 Hopfield networks and energy-based models

V_M is a modern Hopfield energy with depths, widths and a background. The learning rule is the Boltzmann-machine contrast (Ackley, Hinton and Sejnowski 1985), with two changes:
- its negative phase is computed from the metastable coarse-graining (§3.8), not sampled;
- it is fitted to a **driven** occupation, not to data presented as samples.

Equilibrium propagation (Scellier and Bengio 2017) and coupled learning (Stern, Hexner, Rocks and Liu, PRX 2021, arXiv 2011.03861) also contrast a free state with a nudged one. Here the nudge is experience itself, not a target, and the contrast is in occupation over time, not in one relaxed state.

An EBM is a static density. This operation adds what an EBM lacks: currents (Q), non-reciprocal drive (F^nc), the selection/transport split κ, and rates. Asymmetric Hopfield sequences (Sompolinsky and Kanter 1986) store order as a fixed asymmetric matrix. Here the order is a learned drive whose rate is Kramers-modulated.

### 8.6 Predictive coding and the free-energy principle

Friston's "particular physics" (2019) writes the flow of a system at NESS as f = (Q − Γ)∇ℑ, with ℑ the surprisal of the NESS density. That is the Q-form of §2.2. The differences:
- **(a)** ℑ is not given. It is fitted online from lived occupation by (P1)–(P2).
- **(b)** §3.6 argues that the Q-form cannot carry inter-basin order at leading order, so a non-gradient F^nc is required. The FEP's Helmholtz form contains such forces only implicitly, through an unknown ℑ.
- **(c)** κ, the split between selection and transport, has no counterpart. Predictive-coding updates are pure transport: gradient descent on the prediction error.
- **(d)** Metastability as memory, and the coarse gap operator, are absent there.

Variational free energy appears here as ℱ[ρ] (§3.4). Its descent is the H-theorem of the relaxation, not an inference rule.

### 8.7 The field's own operations

- **Langevin and Fokker–Planck.** These are the transport part. Birth–death Langevin (Lu, Lu and Nolen 2019, arXiv 1905.09863) adds selection to escape metastability. There the selection is toward a *fixed* target. Here it is by the work of a changing protocol, with a learned fraction κ_c.
- **Sequential Monte Carlo and Jarzynski / AIS.** κ = 1 is exactly these. κ < 1 deliberately departs from exact tracking to keep lag as memory.
- **Stochastic thermodynamics.** W, ΔF, W^diss, heat and the nostalgia identity are standard (Still et al. 2012; Seifert 2012). Here they are used as state readouts and as the outer regulariser.
- **Nonequilibrium steady states.** F^nc makes one. Its density is handled only at the coarse level.
- **Metadynamics** (Laio and Parrinello 2002) deposits hills to *fill* visited wells so that a sampler escapes. (P1) is its opposite in sign and in purpose: wells deepen where lived occupation exceeds the free prediction, and stop at a fixed point.
- **Markov state models and VAMPnets** (Prinz et al. 2011; Mardt et al. 2018) learn metastable coarse-grainings offline from simulations. Here the coarse-graining is the attractor set of the learned landscape itself, and it is updated online.
- **Diffusion models** (Sohl-Dickstein et al. 2015; Song et al. 2021). These learn a time-dependent score that reverses a *fixed* noising protocol, with no steady state, no metastability and no online plasticity. Here the protocol is experience, and what is learned is the free landscape and drive that anticipate it. Both are trained by quantities of the path measure. The score / force duality makes the coupling's ∇ℓ a guidance term in the sense of guided diffusion.

**Genuinely new, as far as I can see.**
1. The per-channel learned selection fraction κ_c in a Feynman–Kac / Fokker–Planck state update, read as an exact interpolation between Bayes and inertia (§3.1). It comes with the lag identity: memory is the unabsorbed work (§3.2).
2. A landscape fitted online to its own lived occupation, with a negative phase from its own metastable coarse-graining, together with a non-reciprocal inter-basin drive fitted by Poisson likelihood of driven transitions. Its fixed point is anticipation (§3.5).
3. The argument that order between basins needs a non-gradient drive (§3.6).
4. Power-law persistence derived from the occupation statistics through the trap model, rather than set (§3.7).
5. Salience as fluctuation through the static FDT on prediction-error fields (§3.9).

The ingredients are all known. The combination as a sequence-state operation is, to my knowledge, not.

## 9. Closeness to the evidential mobility flow (rounds CA/CB), stated

I ended **partly close** to it.
- My wells with counts n_m, softmax responsibilities and count-annealed online-EM moves (P2) are close to CA1/CB1's evidential items with natural-parameter counts.
- My drift −(D + Q)∇E is the deterministic part of CB1's (J − R)∇F mobility flow, with constant mobility instead of inverse Fisher.
- The SSM limit (§8.2) matches CB1's DPLR reading of dissipation plus rotation.

What this field adds, which the evidential flow does not have:
1. **Noise and an ensemble.** The state is a distribution of particles, not a point with item variances. Commitment is by sampling.
2. **κ.** The exact selection/transport split, and memory as lag (§3.1–3.2).
3. **Metastability as the source of long time scales.** Kramers rates exponential in learned geometry, the trap-model power law, and a gap operator that is the exact low-noise limit of the same generator with no constants of its own. CB2 needed separate learned clocks for this.
4. **Inter-basin order by a non-reciprocal drive**, with the argument that a one-energy (J − R)∇E flow cannot carry it at leading order between basins.
5. **The contrast with her own free chain** as the write of depth (P1), and the Poisson write of order (P3).
6. **Thermodynamic readouts** (work, surprise, dissipation, heat, entropy production, FDT violation) as general state observables, and total work = surprise + nostalgia as an objective.

CB1's settled dichotomy (a need may move the fast state but not write wishes into memory) has a counterpart here. The body term U_B moves particles. The landscape writes only lived occupation. So a deficit changes memory only through where she actually was. This was not designed in; it follows from (P1)–(P3) reading ρ.

## 10. Failure modes (each with a repair)

- **F1. Weight degeneracy** at κ near 1 with sharp Π: the cloud collapses. *Repair:* ESS resampling with Langevin rejuvenation (present); per-channel κ learned below 1; tempering Π in early training.
- **F2. Mixing failure.** The driven cloud cannot cross a barrier toward a better basin. Selection is the non-local move here (§8.7). *Repair:* κ > 0 on informative channels. When the injected lag (1−κ)ΔE exceeds the barrier, transport crosses. Learned D also helps.
- **F3. Self-fulfilling basins.** With κ < 1 and weak coupling, occupation is caused by depth, and (P1) then deepens what she occupies because she occupies it. Living stops writing, and her past holds her. *Repair:*
  - the outer objective penalises the surprise this causes, so Π and κ are learned against it;
  - τ_n bounds the memory of counts.

  This is also the operation's honest account of entrenchment. Whether it should be possible is not the search's decision (§12).
- **F4. Gap-operator error.** The straight path, 1-D prefactor and drive-work approximation make long-gap rates uncertain by factors of e per unit of barrier error. *Repair:* the string method for paths, the full Langer/Bouchet–Reygner prefactor, and online correction through (P3), whose transition counts at long scales refit α in living.
- **F5. High dimension.** In d = 128, barriers between distant Gaussian wells grow like ‖Δc‖²λ/8, so diffusion almost never crosses. Inter-basin traffic is then carried by selection and by F^nc. *Repair:* low-rank Λ_m (wells narrow in few directions); a learned per-well subspace.
- **F6. Non-identifiability.** Depth, width and drive all explain occupation, and T is a gauge. *Repair:* the gauge is fixed (T = 1, background depth 0). Identification beyond that is not needed for function.
- **F7. Dead wells.** *Repair:* count-comparison recycling (§2.5).
- **F8. The NESS density is not closed-form,** so (P1) is exact only at the coarse level and only for the reversible part of ∂ log π/∂b. *Repair:* differentiate π^θ through the K-chain exactly (an implicit function of K_θ), at O(K³) per update.

## 11. Breadth: what could emerge (illustrations only; none is a part of the operation)

All of the following are *illustrations* of what the operation could come to do after learning from data. None is built in.

- *Illustration:* moods as metastable basin occupancy. A mood shifts when an experience lowers a barrier, and the shift is fast because Kramers rates are exponential in the lowering.
- *Illustration:* "positive input speeds the decay of negative states" (K11) as a tilt that lowers the exit barrier of the occupied basin.
- *Illustration:* habituation as falling W^diss for a repeated input, as (P1)–(P2) dig a well where that input puts her. Novelty (high ΔF) and disruption (high W^diss) are distinct readouts.
- *Illustration:* anticipation. After repeated sequences, F^nc moves her toward the usual next basin before the input arrives, and the readouts show it as rising occupation there.
- *Illustration:* mimicry as the immediate coupling force −∇_z ℓ_partner. With the shared decoder, this pushes her latent toward the latent that would make her own face do what she sees. Its strength is the learned Π_partner (Principle 3).
- *Illustration:* specificity to a person. Partner features in x shape wells and drives over (partner × condition) regions, so a basin structure and a transition graph specific to him could form.
- *Illustration:* arousal-like readouts from activity A_t and entropy production, and valence-like readouts from the motion of 𝒟_t relative to the body term. Any such reading is a learned readout (Principle 2).
- *Illustration:* power-law forgetting from Zipf-like lived states (§3.7). Aging, in the trap-model sense: the longer she has stayed, the longer she stays.

## 12. Every constant, by class

| Constant | Class | Argument |
|---|---|---|
| g_θ, Π_c, u_θ, ε, ω_k, D, Q (L, R), κ_c, readout maps and queries, initial wells | **learned** (outer objective) | |
| c_m, λ_m, b_m, n_m, α_{mm'} | **learned in living** (fast plasticity) | |
| h*_k | innate body set points (given) | Principle 6: the body is innate |
| η_b, η_α, τ_n | learning hyperparameters; meta-learnable through BPTT | |
| λ_diss | learning hyperparameter | |
| BPTT window, optimiser, training N | learning hyperparameters | |
| S1. d, N, K, k_nb | structural (capacity) | richness from structure; fits the cost in §7 |
| S2. T = 1 | structural (gauge) | only E/T and D·T enter |
| S3. Overdamped Langevin (no inertia) | structural | internal state has no momentum to conserve; inertia, if needed, can live in Q's rotation planes |
| S4. Log-sum-exp Gaussian wells with a depth-0 background | structural | gives the attention limit (K3), analytic local equilibria (§3.8) and a gauge for depths |
| S5. Drift = −(D+Q)∇E + D F^nc | structural | the complete-recipe form plus the minimal non-gradient term that §3.6 shows is needed |
| S6. Euler–Maruyama step h, n_max, systematic resampling at ESS < N/2 | structural (numerics) | standard; the threshold only trades variance for diversity |
| S7. Shared decoder for own and partner F-channels | structural | Principle 3 |
| S8. Inputs held between ticks (Still protocol) | structural | makes the work well defined |
| S9. κ = 0 for the landscape's own changes | structural | selection by her own plasticity would be self-confirmation |
| S10. Readout family | structural | |
| S11. Gap operator: straight path, 1-D prefactor, drive work | structural (approximation) | §2.6; refinable |
| S12. λ cap = 1/(2h max D) | derived from numerical stability | not a free constant |
| S13. Plasticity runs on the dynamics' clock, in gaps too | structural | one clock, nothing named; the room for `own.time` sits here (§13) |

No term names a situation or a behaviour. The channel types are the signal typing allowed by constraints.md §1.

## 13. Room for operator switches (none decided)

Neutral reading only.

- **`own.time`, `ache.ages`:** whether the positive phase of (P1)–(P3) runs during gaps (S13). If it does, a lingering occupation deepens its own well. If it does not, gaps write nothing.
- **`mourn.drains`, `detach`, `letgo.operator`:** τ_n, together with the coarse chain's drainage toward π^θ, sets whether deep wells formed with a partner empty over long absence. The rate is Kramers, so it is set by depth, not by a clock.
- **`hostile.binds`, `bond.any`:** (P1) is blind to the body's sign. Wells deepen with occupation whether or not the body term was costly there, and the coupling is not identity-gated. A switch could weight the positive phase by the body term, or gate couplings by identity.
- **`protest.valued`:** whether a raised W^diss may be scored. It is currently only a readout.
- **L27:** whether J's term on partner channels may train θ.

## 14. Open weaknesses (plainly)

1. Long time scales are **extrapolated** through Kramers' law from parameters trained on minutes, and they are exponentially sensitive to them (F4). Living refits α, but the depths and barriers that set the hours-to-days behaviour come mostly from short-window training.
2. The leading-order reversibility of Q-form inter-basin flux (§3.6) is my Laplace argument, not a citation. It should be checked against Landim–Mariani–Seo and Bouchet–Reygner.
3. (P1) is exact only for the reversible coarse part. With strong F^nc the depth rule is a pseudo-gradient (F8).
4. Factorial composition is absent (§4).
5. In high dimension, diffusion barely crosses between wells, so the physics of inter-basin transport is mostly carried by selection and drive (F5). The Kramers story is cleanest in the low-rank well subspace.
6. Self-fulfilling basins (F3) are a real dynamic of the coupled (ρ, M) system, and no Lyapunov function for the joint system is given.
7. The nostalgia identity was read from the abstract and summaries, not checked against the PRL equations.

## 15. Sources

Confirmed by search this round:
- Still, Sivak, Bell and Crooks, PRL 109, 120604 (2012), arXiv 1203.3271;
- Ma, Chen and Fox, NeurIPS 2015, arXiv 1506.04696;
- Bouchet and Reygner, Ann. Henri Poincaré 17 (2016), arXiv 1507.02104;
- Lu, Lu and Nolen, arXiv 1905.09863;
- Geshkovski, Letrouit, Polyanskiy and Rigollet, arXiv 2312.10794;
- Stern, Hexner, Rocks and Liu, PRX 11, 021045 (2021), arXiv 2011.03861.

From prior reading, not re-checked this round:
- Jarzynski 1997; Hummer and Szabo 2001; Neal 2001 (AIS); Vaikuntanathan and Jarzynski 2009; Kawai, Parrondo and Van den Broeck 2007;
- Harada and Sasa 2005; Hatano and Sasa 2001; Cugliandolo, Kurchan and Peliti 1997; Seifert 2012;
- Kramers 1940; Langer 1969; Bouchaud 1992;
- Perunov, Marsland and England 2016;
- Fruchart et al. 2021; Sompolinsky and Kanter 1986;
- Ramsauer et al. 2021; Ackley, Hinton and Sejnowski 1985; Tieleman 2008; Scellier and Bengio 2017;
- Laio and Parrinello 2002; Prinz et al. 2011; Mardt et al. 2018;
- Sohl-Dickstein et al. 2015; Song et al. 2021;
- Maddison et al. 2017; Le et al. 2018; Naesseth et al. 2018;
- Friston 2019; Gu and Dao 2023; Schlag et al. 2021.

---

## Hand-back

**Core equations.**
- **State:** a particle cloud {(z_i, a_i)} in ℝ^d, plus a landscape of K log-sum-exp wells (c_m, b_m, Λ_m, n_m) and a non-reciprocal K×K drive α.
- **Energy:** E_t = U_0 + U_B + V_M + Σ_c m_c ℓ_c(x_c | z), with ℓ_c the normalised NLL through her own decoder.
- **One equation:** ∂ρ = −∇·([−(D+Q)∇E + D F^nc]ρ) + ∇·(D∇ρ) − Σ_c κ_c(Ẇ_c − ⟨Ẇ_c⟩)ρ.
  - As particles: per arrival, a_i −= Σ κ_c ΔE_c(z_i); then Langevin relaxation; over long gaps, the coarse chain with rates ν e^{−[B − W^nc]_+}.
- **Plasticity:**
  - Δb_m ∝ P_m − π^θ_m (lived occupation minus the free chain's stationary share);
  - online EM on c_m and λ_m;
  - α by the Poisson likelihood of driven transitions.
- **Readouts:** W, ΔF = −log⟨e^{−W}⟩, W^diss = W − ΔF = KL lag, heat, activity, 𝒟.

**What is new against the closest prior work** (SMC/AIS, Langevin with birth–death, modern Hopfield/EBMs with contrastive learning, the FEP's NESS flows, CB1's mobility flow):
- a learned per-channel κ that interpolates exactly between Bayes reweighting and physical transport, with memory = unabsorbed work stored as lag, erased at the landscape's spectral gap;
- a landscape fitted online to her own lived occupation, with its negative phase from its own metastable coarse-graining, and a Poisson-fitted non-reciprocal inter-basin drive whose fixed point is anticipation;
- the argument that inter-basin order needs a non-gradient drive (the Q-form is reversible between basins at leading order);
- time scales exponential in learned geometry, with power-law persistence derived from Zipf-like occupation through the trap model;
- salience = fluctuation (static FDT on prediction-error fields).

It is close to CB1 in its items-with-counts and (J − R)∇E parts. What it adds there: noise and the ensemble, κ, metastability, order through broken detailed balance, and thermodynamic readouts.

**Constants by class.**
- **Learned (outer):** g, Π_c, U_0, ω, D, Q, κ_c, readouts.
- **Learned in living:** c, λ, b, n, α.
- **Innate:** the body set points h*.
- **Learning hyperparameters:** η_b, η_α, τ_n, λ_diss, BPTT window.
- **Structural, each argued:** d, N, K, k_nb; T = 1 gauge; overdamped dynamics; LSE wells with a background; the drift form; numerics; shared decoder; held inputs; κ = 0 for self-change; gap-operator approximations; the plasticity clock.

**Main open weaknesses.**
- Hours-to-days behaviour is extrapolated through Kramers' law and is exponentially sensitive to barrier errors.
- The coarse reversibility claim is my own Laplace argument.
- The depth rule is exact only for the reversible part.
- There is no factorial composition.
- In high d, inter-basin traffic is carried by selection and drive rather than diffusion.
- Self-fulfilling basins, and no joint Lyapunov function.
