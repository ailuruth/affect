# CR4: The proximal port step. Every block of the join learns by one proximal step on its weighted site, θ⁺ = θ + G(u − ∇Ψ(θ⁺)), so each learner is, per tick and for any gain, an equilibrium-independent passive port. Its storage is the Bregman divergence of its own expected cumulant, its supply is the pairing of what it predicts with what its data say (nats per tick, coordinate-free under natural-gradient gains), and its dissipation is the symmetrised divergence. Her blocks, her copy of him, the plant, Claude, the body's needs and the world are ports of one interconnection. Stability of the coupled learners follows from one storage sum, globally and without knowing where they settle: strictly dissipative directions contract for every gain, lossless directions never grow and carry every lasting mark (conventions, memory), and an oscillatory neutral direction is a lossless direction the dissipation cannot observe. The storage, measured from where present life would settle her, is a slow read, never stored. Nothing named. 2 write rules, 2 kinds of state, 8 exceptions folded (14 apart); CQ2's L1′ and CQ6's Prop. L′ become special cases

Designer CR4, round CR (widening; full pace), 2026-12-14. Slot (00-brief.md, CR4 row): *new field: port-Hamiltonian systems and dissipativity (Willems; van der Schaft; passivity-based interconnection). The loop in energy terms. Her tick, the dyad, Claude and the plant as interconnected ports; a storage function for the join; stability of the coupled learners (CQ2's slow loop, CQ6's two-learner cycle) from passivity rather than eigenvalues; what the storage reads, if anything, as a slow affective quantity (a read, never stored).*

**Read.** Round CR's 00-brief.md (binding); research/mechanism/problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md (the carried IS-9 constraints); constraints.md §1–3 (K4, K4b, K9, K12, K13); report.md (the summary after round CQ, Report 93, the open-questions list). Round CQ: CQ1 §§0–5 (the host: objects, the tick, the commit, the reads, Props F and L); CQ2 §§0, 3 (F′, L1′, L2′); CQ6 §§0–5 (the loop pencil, the two-cycle, Prop. L′, Prop. N); critic-CCQ1.md (§§1–3, the checks table, the CR slots, of which its CR1 row is this slot's twin), the CR-slot sections of critic-CCQ2.md and critic-CCQ3.md.

**No validation was run.** No simulation of her, no partner, no scripted scenario, no gate, no benchmark. Eleven equation checks (P1–P8 and parts, §12) are in /tmp/claude-0/cr4/checks.py and checks2.py, output in checks.out and checks2.out. Each evaluates one identity or bound on random numbers or on a fixed small matrix. None is a model of her.

**Independence.** I read no other round-CR design.

**Where I start.** Not from the join. The field's question is: given subsystems that each store and dissipate something and exchange it through ports, when does the interconnection stay bounded, and what can persist? Willems (1972) answers with a storage function S and a supply rate s, S(x(T)) − S(x(0)) ≤ ∫s dt; Hill and Moylan (1976, 1977) turn a weighted sum of storages into a stability test for an interconnection; van der Schaft (2017; van der Schaft and Jeltsema 2014) writes such a system as ẋ = (J − R)∇H + Gu, y = Gᵀ∇H, with J skew (power-conserving interconnection), R ⪰ 0 (dissipation) and ports (u, y) whose pairing is power. Hines, Arcak and Packard (2011) add the property learning needs most: a storage that works for every equilibrium, so stability is certified without knowing the rest point. The join's slow learners move toward targets they do not know in advance, so this last property is not a convenience: it is the only form of the theory that can apply before she has settled.

What the field gives the join, once its learners are written as ports:
1. **A write with an exact energy balance per tick** (§2.1, Prop. D). The proximal form of a generalised-Bayes step. On exact copies the join already writes this way (generalised Bayes is a KL-proximal step); on learning copies it replaces one explicit natural-gradient step by its linearly implicit form, a shrunk gain (I + GF̂)⁻¹G. Same rule, same fixed points.
2. **Stability of all coupled learners from one storage sum, nonlinear and global, equilibrium-independent** (Prop. I). CQ6's Prop. L′(b) is its quadratic linearisation at the rest point; CQ2's L1′ is its max-norm counterpart, kept for gain paths the sum cannot cover (Prop. T).
3. **The neutral classification closed** (Prop. Λ, answering CCQ1's S1 on CQ6). Lasting marks live exactly on lossless directions. Kernel directions are neutral for every gain. Oscillatory neutral directions are lossless directions the dissipation cannot observe, which happens only on a resonant, non-generic set of gains, and they never grow at any gain.
4. **Complementary loops certified at any loop gain** (Prop. C), which no small-gain or norm condition gives.
5. **The outside as ports** (Prop. O): the plant's clip is firmly nonexpansive (passive with index 1); Claude is a port of bounded supply; the world is an uncertified port whose supply she can estimate from her record; the dissipation margin bounds the non-normal amplification CQ6 §4.3 feared.
6. **Needs as storages** (Prop. N). Each need's cost is the storage of its own port. IS-9 per need is the statement that a need's ports carry no power and no modulation at zero effort. The carried rate identity (relieving intake ≤ leak in the long run) is that port's dissipation inequality.
7. **A slow read** (§4): the join's storage measured from where present life would settle her, with its balance split by port.

---

## 0. The operation in one paragraph

**The objects.** Her state is the join's X_t = (q_t, 𝒮_t) (CQ1 §1), unchanged. Its **learners** are the blocks b ∈ 𝔅 (laws, the chart, the party law's shared part Θ, population part Δ̄ and per-party deviations Δ_a with their widths, recall and relation blocks, person copies, her copy of his learning of her ϑ_c, the need tilt and spread (D, κ), the calibration block, the plant's noise block, the committed tail scales). Each block b has a parameter θ_b ∈ Ω_b ⊂ ℝ^{d_b} and an exponential-family site: per tick an observed weighted moment u_{b,t} ∈ ℝ^{d_b} (the site's sufficient statistic, already multiplied by the design weight m̂·χ·ρ of the join) and a convex expected cumulant Ψ_b(θ_b) whose gradient is the moment the block predicts. Every exponential-family site has this moment-matching form: score = observed moment − model moment. The **body** has coordinates b ∈ ℝ^{|𝒦|} with innate flat-topped costs c_k. The **outside** is the plant 𝔓 (with its clip Π_Y), Claude 𝒞 (seen only through the encoder f and rows A, S, R), and the world (the partner and anything else that answers her).

**The operation, defined once (the proximal port step).** For every block b at each tick,

  θ_{b,t+1} = θ_{b,t} + G_{b,t}( u_{b,t} − ∇Ψ_b(θ_{b,t+1}) ),   (PX)

with G_{b,t} = h_t q_b Ī_b⁻¹ the join's own gain (CQ6 §1.2). Equivalently θ_{b,t+1} = argmin_θ { Ψ_b(θ) − ⟨u_{b,t}, θ⟩ + ½‖θ − θ_{b,t}‖²_{G⁻¹} }, a proximal step on the site's weighted negative log-likelihood. On exact copies the KL-proximal form q⁺ = argmin_q { E_q[−w ℓ] + KL(q ‖ q_t) } is used, which is exactly generalised Bayes, q⁺ ∝ q_t e^{wℓ} (Zellner 1988; Bissiri, Holmes and Walker 2016). On learning copies the join's single explicit step becomes its linearly implicit form

  θ_{b,t+1} = θ_{b,t} + (I + G_{b,t}F̂_b)⁻¹G_{b,t}( u_{b,t} − ∇Ψ_b(θ_{b,t}) ),  F̂_b = ∇²Ψ_b(θ_{b,t}),   (PX-lin)

which at a well-specified point (Ī_b = F_b) is the explicit step with gain hq/(1 + hq).

**Its port reading (what makes it one operation and not only an integrator).** Give each block the port variables

  effort ỹ_b := ∇Ψ_b(θ_b) − ∇Ψ_b(θ_b^∘),  flow ũ_b := u_b − ∇Ψ_b(θ_b^∘),  storage V_b := D_{Ψ_b}(θ_b, θ_b^∘),   (PV)

for **any** reference θ^∘ (D_Ψ the Bregman divergence of Ψ). Then every tick obeys, exactly,

  V_b(θ_{t+1}) − V_b(θ_t) = ⟨ỹ_{b,t+1}, G(ũ_{b,t} − ỹ_{b,t+1})⟩ − D_{Ψ_b}(θ_t, θ_{t+1})   (Prop. D)

(supply ⟨ỹ, Gũ⟩, dissipation ⟨ỹ, Gỹ⟩ + D_Ψ ≥ 0). The block's flow ũ_b is a function of other blocks' efforts and of the outside, through the data law: at the slow scale ū(y) = Φ(y, outside), the **interconnection**. The join's tick is then a discrete-time port-Hamiltonian system,

  Δθ = W( 𝒥 − ℛ )∇𝓗 + supply from the outside ports,  𝓗 = Σ_b (p_b/r_b) V_b,   (pH)

with 𝒥 the P-skew part of the interconnection (lossless), ℛ the self-dissipation minus the P-symmetric part of the interconnection, W = Ĝ P⁻¹ (§2.4). Iterated over ticks, (pH) is the join's slow law; at the fast scale the filters' Bayes steps are its lossless part and their predicts its dissipation, in Hilbert's projective metric (§2.5).

**What is learned and what is read.** Blocks are learned by (PX), as now. Nothing else is learned. The weights p_b, the reference θ^∘ and the storage are reads: p_b from a diagonal certificate (an LMI over block scalars, computed when rule 2 commits a change to a block's site set), θ^∘ from 𝒜's settled target in her current basin (CQ6 §2.1).

**The one-line form.**

  θ_b⁺ = argmin_θ { Ψ_b(θ) − ⟨u_b, θ⟩ + ½‖θ − θ_b‖²_{G_b⁻¹} }  for every b ∈ 𝔅 (KL-proximal on exact copies), with ũ_b = Φ_b(ỹ, outside);
  certificate: ∃ P = diag(p_b) ≻ 0, α ≥ 0 with sym(P(J − I)) ⪯ −αP for all J ∈ conv ∂Φ;  read: 𝔖_t = Σ_b(p_b/r_b)D_{Ψ_b}(θ_{b,t}, θ̄*_b) + Σ_k c_k(b_t).   (O^CR4)

---

## 0.1 What the slot asks, and where each answer is

| The slot asks | Answer | Where |
|---|---|---|
| Her tick, the dyad, Claude and the plant as interconnected ports | Port table: sensing, act, self-view, partner, word (out and back), need, store; each with effort, flow, power and class | §2.2, Prop. O |
| A storage function for the join | 𝓗 = Σ(p_b/r_b)D_{Ψ_b} + Σc_k; exact per-tick balance under (PX) | Prop. D, §2.4, Prop. N |
| Stability of coupled learners from passivity, not eigenvalues | Prop. I (global, equilibrium-independent); Prop. T (gain paths); Prop. C (complementary loops); Prop. Λ (lossless directions, oscillatory ones included) | §3 |
| CQ2's slow loop, CQ6's two-learner cycle | Both re-derived as cases of Prop. I; CQ6's L′(b) is its quadratic linearisation; CCQ1's D3 counterexample placed exactly | §3.2, §3.3 |
| Whether need's costs can be storages without becoming a value of his responses (CCQ1's CR1 row) | Yes: a storage is a certificate, not an objective; nothing maximises supply; IS-9 per need is zero power at zero effort | Prop. N |
| What the storage reads as a slow quantity | 𝔖: distance of her learned state from where present life would settle it, with its balance per port; a read, never stored | §4 |
| What it can do that the join cannot, and the reverse; whether it enters without a rule or kind | §6: one integrator change in rule 1, no new kind; replaces L1′/L′; count unchanged | §6 |

---

## 1. Objects

### 1.1 Learners
For each block b: θ_b ∈ Ω_b ⊂ ℝ^{d_b} (open, convex). Its site at tick t is the join's typed site (CQ1 §2: lift sites of the party law, the chart site, counting sites of the occupancy chains, pinball sites of the levels, the width site, ϑ_N's site at ϑ_N > 0 only), multiplied by its weight w_{b,t} (m̂, χ^{K4}, the design weight ρ). For an exponential-family site with design φ and statistic T,

  ℓ_{b,t}(θ) = w_{b,t}( ⟨θ, φ_tT(o_t)⟩ − A(θ·φ_t) ),  so  ∇ℓ = u_{b,t} − ∇Ψ_{b,t}(θ),
  u_{b,t} := w_{b,t}φ_tT(o_t),  Ψ_{b,t}(θ) := w_{b,t}A(θ·φ_t).   (EF)

Averaged over the fast fibre (CQ6 §2.2) at slow coordinates y: ū_b(y) := μ_y[u_b], Ψ̄_b(θ; y) := μ_y[Ψ_{b,t}(θ)]. Ψ̄_b is convex in θ_b; its Hessian is the block's restoring information F_b (CQ6's F_b, the averaged negative score Jacobian).

**Latent-variable sites.** A lift site ℓ^{lift} = log∫𝔓_self(o | u)Λ_θ(du) has score E_𝔏[φ(T(u) − μ_θ)]: a posterior-expected moment minus the model moment. Its observed moment u_b = E_𝔏[φT(u)] depends on θ_b itself through the posterior 𝔏. In port terms this is a **self-loop** of block b with gain equal to the missing information (Louis 1982: F_obs = F_complete − F_missing). The block's passivity index is then F_obs, positive exactly where the block is identified. At F_missing = F_complete the self-loop is lossless: CQ6's identity C_bb = F_b for a site on her own draws is the extreme case, which the tape clause excludes (CQ1 §1.2).

### 1.2 The body
b ∈ ℝ^{|𝒦|}, with innate costs c_k(b) = ½(dist(b, S_k)/σ_k)² (CQ1 §1.1), convex and flat-topped, zero exactly on the set region S_k. The body moves by intake and leak (its innate physics, plus satiers learned by living, Principle 6).

### 1.3 The outside
- **The plant 𝔓**: render ∘ clip, u ↦ Π_Y(u) then render; Π_Y the Euclidean projection onto the innate physical box Y (K12: the face's and voice's physical limits).
- **Claude 𝒞**: a stochastic kernel from the context she composes to text. It reaches her only through f(w) on rows A, S, R with strengths λ ∈ [0, 1] and row R's bounded shift D_R (CQ1 §2.11, §2.13). It never reads her state (Principle 4).
- **The world 𝔚**: whatever answers her displays and words. Under the model law (CQ6 §1.2) his learning of her is her block ϑ_c, a learner of §1.1's form. Under the record law it is the real person.

### 1.4 Shapes
y = (∇Ψ̄_b(θ_b))_b ∈ ⊕ℝ^{d_b}; Φ: ⊕ℝ^{d_b} × (outside) → ⊕ℝ^{d_b}; P = diag(p_b I_{d_b}); Ĝ = blockdiag(G_b); body efforts e_k = ∇c_k(b) ∈ ℝ^{|𝒦|}.

---

## 2. The operation

### 2.1 The write (PX), and why it is the join's rule 1
(PX) has a unique solution for every G ≻ 0 because θ ↦ θ − θ_t + G(∇Ψ(θ) − u) is the gradient of a strongly convex function. It is solved by a monotone root search (P1b uses bisection in the scalar case) or, at one solve per tick, by (PX-lin).

Three facts place it inside rule 1, not beside it:
- **Exact copies.** Generalised Bayes q⁺ ∝ q_t e^{wℓ} is the KL-proximal step with unit step (Zellner 1988's optimal information processing rule; Bissiri et al. 2016), followed by the join's moment-conserving projection. For conjugate exponential families the posterior mean of the statistic moves as μ⁺ = μ + g(T − μ⁺), g = 1/λ₀: the conjugate update is the backward-Euler step, exactly (P1). That the Bayesian update is one implicit step of a gradient flow is Trillos and Sanz-Alonso (2020); that natural-gradient variational learning is mirror descent in mean parameters is Raskutti and Mukherjee (2015) and Khan and Rue (2023).
- **Learning copies.** The join moves a learning block by one natural-gradient step of gain G = hqĪ⁻¹ (CQ6 §2.4). (PX-lin) is the same step taken linearly implicitly. At Ī = F the matrix (I + GF)⁻¹G = hq/(1 + hq)·F⁻¹: the gain is mapped g ↦ g/(1 + g). For a delta-rule block (Ψ quadratic in the key) this is the normalised delta rule, β/(1 + β‖k‖²), the form that the adaptive-filter literature proves stable without a step-size condition (Rupp and Sayed 1996; Hassibi, Sayed and Kailath 1996).
- **Fixed points.** (PX), (PX-lin) and the explicit step have the same fixed points (zeros of the averaged score), so every target the join states (CQ6 Prop. N(a): need sets no target) is unchanged. The averaged drift differs at O(h²), a remainder of the join's A1 kind (§6).

### 2.2 Ports
| Port | Between | Effort | Flow | Power | Class |
|---|---|---|---|---|---|
| Sense | world, plant, store → block b | ỹ_b (what b predicts, minus reference) | ũ_b (what b's data say) | ⟨ỹ_b, G_bũ_b⟩, nats per tick in the Fisher pairing | interconnection |
| Self-loop (latent site) | b → b | ỹ_b | the posterior part of u_b | ≤ ⟨ỹ_b, F_missing ỹ_b⟩ | internal, lossless at F_obs = 0 |
| Act | her act → plant | her command u | the emitted display Π_Y(u) | ⟨Π_Y(u) − Π_Y(u′), u − u′⟩ ≥ ‖Π_Y(u) − Π_Y(u′)‖² | static, passive, index 1 (P5) |
| Self-view and echo | plant → chart and plant blocks | as Sense | as Sense | as Sense | interconnection |
| Partner | her displays → his learner → his displays → her lift sites | ỹ_ϑ, ỹ_Θ | his moments, hers | model law: certified (Prop. I); record law: estimated (Prop. O(c)) | interconnection or outside |
| Word, out | her speech batch → Claude | none | none | no pairing: Claude reads text only | not an energy port |
| Word, back | Claude → rows A, S, R | ỹ of the living copy's predicted mean | row R's shift | |s_𝒞| ≤ λ^R D_R‖ỹ‖ per tick | outside, bounded supply |
| Need k | body ↔ intake, leak | e_k = ∇c_k(b) | ḃ | ⟨e_k, ḃ⟩ | storage c_k; zero power on S_k (Prop. N) |
| Store | store → blocks (replay) | as Sense | stored moments | bounded by the store's finite content | finite-energy source |

**Why the Fisher pairing.** Under an affine change of the statistic, T ↦ AT + c, natural parameters transform as θ ↦ A⁻ᵀθ and moments as μ ↦ Aμ + c. The Bregman storage is invariant. The supply ⟨ỹ, Gũ⟩ is invariant exactly when G transforms as an inverse metric, which the natural-gradient gain Ī⁻¹ does. So the power the join's learners exchange is coordinate-free. A Euclidean pairing would not be, which is the root of chart-unit dependence (CCQ2 on CQ2's share; §5).

### 2.3 The storage of a block: Prop. D
**Prop. D (per-tick dissipation identity; equilibrium-independent).** For any reference θ^∘ ∈ Ω_b and any G ≻ 0, (PX) gives

  V(θ_{t+1}) − V(θ_t) = ⟨ỹ_{t+1}, G ũ_t⟩ − ⟨ỹ_{t+1}, G ỹ_{t+1}⟩ − D_Ψ(θ_t, θ_{t+1}),

with V = D_Ψ(·, θ^∘), ỹ = ∇Ψ(·) − ∇Ψ(θ^∘), ũ = u − ∇Ψ(θ^∘).

*Proof.* The three-point identity for a Bregman divergence: D_Ψ(θ′, θ^∘) − D_Ψ(θ, θ^∘) = ⟨∇Ψ(θ′) − ∇Ψ(θ^∘), θ′ − θ⟩ − D_Ψ(θ, θ′). Put θ′ = θ_{t+1} and θ′ − θ = G(u − ∇Ψ(θ′)) = G(ũ − ỹ′). ∎ (P1: Bernoulli and Poisson in the conjugate mean form, max error 1.6 × 10⁻¹³; P1b: the logistic GLM form at gains e^{±4}, max error 1.2 × 10⁻¹⁴.)

Readings:
- **Output strict passivity per tick, for any gain.** With G = gI (or G = gĪ⁻¹ and the Ī-pairing), ΔV ≤ g(⟨ỹ⁺, ũ⟩ − ‖ỹ⁺‖²). No condition on g. The explicit step instead adds +D_Ψ(θ_{t+1}, θ_t) on the right, which can exceed the dissipation when g is large, as in early life when Bayes gains are 1/n with n small.
- **Equilibrium independence** (Hines, Arcak and Packard 2011). The identity holds at every reference. Taking θ^∘ = the interconnection's equilibrium, whatever it is, gives the certificate without computing it.
- **(PX-lin)** satisfies Prop. D exactly when Ψ is quadratic and up to a third-order term O(‖G‖²‖∇³Ψ‖‖ũ − ỹ‖³) otherwise.

### 2.4 The interconnection, and the storage of the join
At the slow scale, ũ_b = Φ_b(y) − Φ_b(y^∘) for the averaged data law Φ (CQ6's feedback C is its Jacobian ∂Φ/∂y composed with the restoring information). Write J for any Jacobian of Φ in conv ∂Φ (compact: the saturating link (SAT) and the clip bound it). For a frozen diagonal gain Ĝ = diag(g_bI), a common clock g_b(t) = c(t)g_b⁰ with gain ratios r_b := g_b⁰ (constant), and weights p_b > 0:

  𝓗 := Σ_b (p_b/r_b)V_b,  Δ𝓗 ≤ c(t)·ỹᵀ P(J − I) ỹ,  so the interconnection is dissipative iff sym(P(J − I)) ⪯ 0 on conv ∂Φ.   (DI)

In the linearised, quadratic case (V_b = ½‖θ̃_b‖²_{F_b}), the slow law ẏ = Ĝ(J − I)y equals the port-Hamiltonian form ẏ = W(𝒥 − ℛ)∇𝓗 with 𝓗 = ½yᵀPĜ⁻¹y, W = ĜP⁻¹, 𝒥 = skew(P(J − I)), ℛ = −sym(P(J − I)) (P4). So:
- the **lossless part** 𝒥 is the share of the interconnection that only moves storage between learners;
- the **dissipation** ℛ is each learner's restoring minus what the interconnection injects;
- **mirroring injects**: a positive entry of P J on a coordinate (each learner moves toward the other's display) is a P-symmetric, power-generating interconnection. Full mutual mirroring injects exactly what both learners dissipate: the convention cycle of CQ6 §4 is a lossless cycle.

### 2.5 Over time: fast and slow scales in one form
- **Slow scale.** (PX) iterated is the join's slow law (CQ6 2S′). Prop. I and its companions are statements about it.
- **Fast scale.** The filters are exact Bayes steps and predicts (CQ1 Theorem S′). In Hilbert's projective metric d_H the Bayes step is an isometry and the predict contracts by Birkhoff's coefficient. In port terms: conditioning is lossless, prediction dissipates, and d_H between two filters run on the same data is an incremental storage whose dissipation inequality is Theorem S′. Nothing is added to the fast scale. The fast pair's polytopic certificate (CQ2 F′) is kept, because at the fast scale delays are first-order (Prop. O(d)).
- **Across silence.** The coarse tick (CQ6 §2.6) is the closed system with all outside ports open-circuited: only ℛ acts, so 𝓗 is non-increasing across a gap, and lossless directions are frozen, since no party site is present and the self slot has no site.

### 2.6 How parameters and state change with experience
Blocks by (PX), with their sites, weights and typing exactly as in the join. Index roots, commits, store: unchanged. The certificate weights p_b are recomputed when rule 2 commits a change to a block's site set (a feasibility LMI in |𝔅| scalars over the vertices of conv ∂Φ). The reference θ̄* is read from 𝒜. **Nothing new is carried.**

---

## 3. Propositions: the coupled learners from passivity

### 3.1 Prop. I (interconnection; global, equilibrium-independent)
Let every block obey (PX) with frozen gains or a common clock (any positive measurable c(t) with ∫c = ∞). Suppose Φ is C¹ with Jacobians in a compact convex set 𝒥_Φ, each Ψ̄_b is Legendre (steep, strictly convex) with m_bI ⪯ ∇²Ψ̄_b ⪯ M_bI on the region the blocks can visit (compact, because (SAT) and the clip bound every moment), and there are p_b > 0 and α > 0 with

  sym(P(J − I)) ⪯ −αP  for every J ∈ 𝒥_Φ.   (C_α)

Then the averaged interconnection has exactly one equilibrium y*, and 𝓗 (with θ^∘ = θ*) decreases at least at rate α·c(t)·(min_b m_b/max_b‖∇²Ψ̄_b‖), so every block converges to θ* from every start.

*Derivation.* Incremental form: for two states, Φ(y) − Φ(y*) = J̄(y − y*) with J̄ = ∫₀¹∂Φ(y* + s(y − y*))ds ∈ 𝒥_Φ (mean value; convexity of 𝒥_Φ). Sum Prop. D's continuous-time limit with weights p_b/r_b: d𝓗/dt = c(t)Σ_bp_b(⟨ỹ_b, ũ_b⟩ − ‖ỹ_b‖²) = c(t)ỹᵀP(J̄ − I)ỹ ≤ −αc(t)ỹᵀPỹ. The Bregman storage is sandwiched by ½m‖θ̃‖² ≤ V ≤ ½M‖θ̃‖² and ‖ỹ‖ ≥ m‖θ̃‖. Uniqueness: two equilibria would both be zeros of a strictly decreasing function. Existence: I − Φ is strongly monotone in the P-weighted pairing under (C_α), hence onto (Browder–Minty), so y = Φ(y) has a solution. ∎ This is Moylan and Hill's (1978) large-scale theorem, with Hines, Arcak and Packard's (2011) equilibrium independence and Bregman storages in place of quadratic ones.

**What is new against CQ6's Prop. L′(b).** L′(b) is the case "𝒥_Φ = {J at the rest point}, quadratic storage": a local, linearised statement at a rest point that must be known. Prop. I is global in θ, holds over the whole saturated range of Φ, and needs no rest point. It is also stated in the coordinates in which the interconnection is naturally written (others' displays enter a learner's data as moments), so the storage is the KL-type divergence of each block's own averaged law, parametrisation-free.

### 3.2 The two-learner cycle and CQ2's slow loop, as cases
At satiation (CQ2 L1′): her shared law moves toward Θ^pop + S(M₀ + Kϑ − Θ^pop); his learning of her toward D(Θ + Δ_0). So J = [[0, SK], [D, 0]] and (C_α) reads, with r = p₁/p₂,

  [[−r I, ½(r SK + Dᵀ)], [½(r SK + Dᵀ)ᵀ, −I]] ⪯ −α diag(rI, I)  ⇔ (at α = 0) ‖r SK + Dᵀ‖ ≤ 2√r for some r > 0.   (C2)

- If SK and Dᵀ are aligned (both learners move toward each other's displays), (C2) is implied by ‖SK‖‖D‖ ≤ 1 (AM–GM at r = ‖D‖/‖SK‖): CQ2's L1′ and CQ6's L′(b) are recovered.
- If they are opposed, (C2) can hold at any loop gain (Prop. C).
- At equality the cycle is lossless on a subspace (Prop. Λ).
- The learned share S enters as a factor of her row: the hierarchy's pooling is dissipation added to her learner, which is CQ2's L2′(a) in energy terms ("the learned share makes the dyad strictly contracting wherever people differ").

### 3.3 Prop. Λ (what can persist: the lossless class; closes CCQ1's S1 on CQ6)
Assume (C_0): sym(P(J − I)) ⪯ 0 at the rest point, with N := P(J − I) and S := sym(N). Let A := Ĝ(J − I) for a frozen diagonal gain. Then:
- (a) **Never grows, for every gain.** No eigenvalue of A has a positive real part, for every diagonal positive Ĝ (𝓗 = ½yᵀPĜ⁻¹y is non-increasing).
- (b) **Contracting iff observable from the dissipation.** A direction is neutral iff it lies in the largest A-invariant subspace of ker S: the pair (A, S) is unobservable there (LaSalle; zero-state detectability of a port-Hamiltonian system, van der Schaft 2017 ch. 3, 6).
- (c) **Kernel directions are neutral for every gain.** If (J − I)v = 0, then vᵀSv = 0, so Sv = 0 (S ⪯ 0), and Av = 0 for every Ĝ. These are CQ6's co-referential directions (N4 conventions) and its unit self-loops: lossless for every gain, and diffusing with the learners' noise.
- (d) **Oscillatory neutral directions are lossless directions at resonant gains.** A pair ±iω, ω ≠ 0, exists only where (A, S) loses observability. That happens on an algebraic, measure-zero set of gain ratios. Off it, the same lossless subspace contracts. At every gain it never grows.
- (e) **Uncertified.** If no diagonal P gives (C_0), eigenvalues are needed and the class is gain-dependent and possibly unstable: reinforcing loops beyond unit gain, CQ6's multistable conventions and their basins. Prop. Λ says nothing there, and CQ6's pencil and exit exponents keep that ground.

**CCQ1's D3 example, placed (P2).** J − I = [[−I, I], [D, −I]], D with eigenvalues 0.75 ± i (so KD has eigenvalue (1 + 0.5i)²). With P = diag(1.25I, I): eig S = (−2.25, −2.25, 0, 0). The interconnection is lossless on a 2-dimensional subspace and dissipative elsewhere. At equal gains the observability matrix of (A, S) has rank 2: the ±0.5i rotation is unobserved and neutral. At gains (1, 3) the rank is 4 and it contracts (−0.041 ± 0.766i, as CCQ1 found). Over 20 000 random block-scalar gains spanning e^{±4}, the largest real part is −1.1 × 10⁻¹⁰: never positive. That r = 1.25 is the only certifying ratio follows from (C2): for normal D = ρR(ϑ) with SK = I it reads r² + 2rρcos ϑ + ρ² ≤ 4r, which at ρ = 1.25, cos ϑ = 0.6 is (r − 1.25)² ≤ 0. The loop sits exactly on the boundary of the passive cone, which is why its neutrality depends on the gains.

**The inductive bias this states.** Under the certificate, what can last in her slow state is exactly what is lossless. Conventions shared with a partner, any memory-like persistence of a block, and her unit self-loops are lossless directions. Everything else decays at a rate the dissipation fixes. Forgetting is dissipation; persistence is losslessness. The join's lasting marks (CQ6 §6.4 by class) are therefore a statement about 𝒥 and ℛ, not about eigenvalues.

### 3.4 Prop. C (complementary loops)
If on a coordinate group PJ is skew, i.e. p_aJ_{ab} = −p_bJ_{ba}ᵀ (one learner moves its display toward the other's, the other moves away, in the P-weighted sense), then S = −P on that group: strictly dissipative at any loop gain, for every Ĝ. (P3: ‖K‖‖D‖ = 9, eig S = −3 (×4), largest real part over 20 000 random gains −0.020.) No small-gain or norm condition (CQ2's κ < 1, CQ6's ‖K‖‖D‖ < 1) certifies such a loop. This is the passivity theorem's signature: negative feedback between passive systems is stable whatever the gain. *Illustration only, not a part:* a pair could come to settle into a division of some display coordinate between them, one high where the other is low, and that loop would be stable however strongly each responds. Nothing in the operation names or favours it.

### 3.5 Prop. T (gain paths)
- (a) **Common clock**, g_b(t) = c(t)r_b: Prop. I holds for any positive c(t).
- (b) **Ratios of bounded variation.** With r_b(t) := g_b(t)/c(t) and 𝓗_t := Σ(p_b/r_b(t))V_b, d𝓗/dt ≤ −αc(t)𝓗′ + Σ_b|d log r_b/dt|·𝓗. So 𝓗_t ≤ 𝓗_0·exp(Σ_bTV_{[0,t]}(log r_b))·exp(−α′∫₀ᵗc). Bayes gains of the form hq_bĪ_b⁻¹/n_b(t) have ratios that converge whenever each block's visit rate does, so TV(log r_b) < ∞ and convergence holds.
- (c) **Arbitrary independent paths.** The sum storage can fail. CQ2's L1′(a) max-norm storage (Bertsekas–Tsitsiklis asynchronous contraction) remains the certificate there; it is the ℓ∞ form of the same small-gain content, and it cannot certify complementary loops. Both are kept: (C_α) where gain ratios settle, the max form where they do not.

### 3.6 Prop. S (noise: storage injected by weight variance; CQ6's Prop. N in energy terms)
Per tick, with u_b = ū_b + ν_b (ν the site's noise, including the variance of need-removing weights), the conditional expectation of Prop. D gives

  E[ΔV_b | ℱ_t] ≤ g(⟨ỹ, ũ̄⟩ − ‖ỹ‖²) + ½g²E‖ν_b‖²_{∇²Ψ*} + o(g²),

(∇²Ψ* the dual Hessian at the new point). So:
- **targets are untouched by noise** (the first term is need-free under the join's P2 criterion);
- **noise injects storage**, ½g²E‖ν‖²;
- the stationary expected storage of a certified learner is O(g·tr Cov ν/α). For the scalar Gaussian mean learner the exact value is E V_∞ = g s²/(2(2 + g)) (P6: 0.04546 against 0.04545). The ratio is the learner's temperature.

Need-removing weights have variance (CQ6 Prop. N(c), Σ̄^need), so **past need injects storage, never moves where storage is zero.** Prop. S puts CQ6's second-order leak into one balance: the need temperature 𝔗_need is the share of a block's injected storage that comes from weight variance, and the basin-occupancy leak (CQ6 check C7) follows because a heated storage spends more time far from θ*. The bound and the place of ϑ_N are CQ6's, unchanged.

### 3.7 Prop. O (the outside as ports)
- **(a) The plant.** Π_Y is firmly nonexpansive (P5): ⟨Π(x) − Π(x′), x − x′⟩ ≥ ‖Π(x) − Π(x′)‖². It is incrementally passive with index 1, and so is every monotone static map with slope in [0, 1]. The saturating link (SAT) is slope-restricted in [0, σ′_max]. A slope-restricted static map between OSP learners keeps (C_α) when it enters with a nonnegative sign. Its conservatism can be reduced with Zames–Falb multipliers (Zames and Falb 1968; Megretski and Rantzer 1997) instead of a Lipschitz bound. The self-view loop (command → clip → render → chart site → chart block → perception → act) is thus certified by passivity where small gain sits at the borderline Lip(Π) = 1.
- **(b) Claude.** Claude's words reach the blocks only through rows A, S, R with λ ≤ 1 and the row-R shift bounded by D_R, so its supply per tick is bounded: |s_𝒞| ≤ λ^R D_R‖ỹ‖. Under (C_α) the storage is input-to-state stable from that supply: limsup 𝓗 ≤ (λ^R D_R)²/(α²·min p) per unit gain. **A change of Claude's kernel** moves the certified rest point by at most

  ‖Δy*‖_P ≤ ‖ΔΦ‖_P / α,   (AMP)

because (I − J) is P-strongly monotone with constant α (P7: largest ratio 0.92 ≤ 1 over 5000 random certified loops). This is Prop. U′(i)'s mark in energy terms, and it **bounds the non-normal amplification** CQ6 §4.3 warned of: in the storage norm no pseudospectral surprise is possible under a margin α. The Euclidean bound costs κ(P)^{½}. Without a margin (lossless directions) the mark is a lasting displacement or a ramp, as CQ6 §3.3 states.
- **(c) The world.** Under the model law his learner is her block ϑ_c and Prop. I certifies the pair. Under the record law his learning is an unknown operator from her displays to his. Its dissipativity can be **estimated from her record**: whether Σ_t⟨his display deviation, her display deviation⟩ stays above −β for finite β, and with what index. Data-driven dissipativity tests from input–output data (Maupong, Mayo-Maldonado and Rapisarda 2017; Romer, Berberich, Köhler and Allgöwer 2019) compute this. The read **world-port index** ν̂_𝔚 sits beside S6. A pair whose real loop is not dissipative while her copy says it is, is exactly CQ6 §4.6's model–record gap, now as one signed number.
- **(d) Delays.** The averaged interconnection is static. A delay of τ ticks in a loop (act → his reply → her site) perturbs the averaged Jacobian by O(ετ‖Ĝ‖‖J‖²) (averaging, CQ6 2S′), so (C_α) with α > c·ετ‖Ĝ‖‖J‖² survives the delay. At the fast scale delays are first-order. Passivity is then lost through a delayed channel unless one writes it in scattering (wave) variables (Anderson and Spong 1989; Niemeyer and Slotine 1991), so the fast certificate stays CQ2's F′. I claim nothing at the fast scale.
- **(e) Replay.** Replay is a source of finite total energy: the store holds finitely many entries with bounded sites. A finite-energy input to an OSP interconnection leaves a finite, decaying mark on every dissipative direction and a bounded displacement on lossless ones.

### 3.8 Prop. N (needs as storages; IS-9 as zero power)
Each need k is a port with storage c_k(b), effort e_k = ∇c_k(b) = (b − Proj_{S_k}b)/σ_k², and flow ḃ = intake − leak.
- **(a) IS-9 per need, as a port property.** On S_k, e_k = 0: every pairing ⟨e_k, ·⟩ is zero, so need k exchanges no power with anything. The join's gate γ_k is a function of k's present deficit that vanishes on S_k (CQ2's present-cost start, PCI), so it is a modulation of the interconnection by k's effort, and zero effort means zero modulation. "Every effect of a need is exactly zero when the present deficit is zero" is then the statement that need k's ports are power-free and modulation-free at zero effort. That holds per need, per tick, whatever the other needs do. Nothing is added to the join for this: it is a reading of PCI.
- **(b) The rate identity as a dissipation inequality.** By convexity, c_k(b_{t+1}) − c_k(b_t) ≤ ⟨e_k(b_{t+1}), b_{t+1} − b_t⟩. Summing, with relieving power ρ_t := −⟨e_k, intake_t⟩ ≥ 0 and leak power λ_t := ⟨e_k, leak_t⟩:

  Σ_{t<T}ρ_t ≤ Σ_{t<T}λ_t + c_k(b_0) − c_k(b_T) ≤ Σ_{t<T}λ_t + c_k(b_0).

  So the long-run average relieving power never exceeds the long-run leak power. This is the carried constraint "relieving intake ≤ the leak in the long run" (problem-internal-state-v2.md), shown for any intake process, any satier learned by living, any partner, with no rule. Satiation is the case in which leak power is zero (b ∈ S_k): then no intake can relieve anything, and **the pull is gone because the effort is.**
- **(c) Presence.** Bond intake only while the partner is present (carried) is a switched port: the intake edge is closed when absent. Since c_k depends on b alone, switching injects no storage (van der Schaft and Camlibel 2009), and (b) holds across switches.
- **(d) Principle 6.** A storage is a certificate, not an objective. Nothing in the operation maximises or targets the supply through his port, his expressions or his time. The act still reads γ_kQ_k exactly as in the join. Using c_k as storage adds no gradient to any act, write or score. The field has a method that would cross the line: **energy shaping** (passivity-based control, IDA-PBC; Ortega, van der Schaft, Maschke and Escobar 2002) chooses an act to shape the closed loop's storage, including the other system's. Applied to his port, it would make him an actuator to be shaped. The operation never does that (§9).

---

## 4. The storage as a slow read (never stored)

**Definition.** In her current basin D (CQ6 §2.5), with θ̄*_b the zero of the averaged law there (a read of 𝒜) and p_b, r_b from the certificate,

  𝔖_t := 𝔖^learn_t + 𝔖^body_t,  𝔖^learn_t := Σ_b(p_b/r_b)D_{Ψ̄_b}(θ_{b,t}, θ̄*_b),  𝔖^body_t := Σ_kc_k(b_t),

with its balance per tick split by port:

  Δ𝔖_t = Σ_{ports π}s_{π,t} − δ_t − (discretisation terms ≥ 0) + (noise injection),

where δ_t is the dissipation and s_π the supply through the world, Claude, plant, store and need ports.

**What it is.** 𝔖^learn is the information distance (a KL-type divergence of each block's own averaged law, weighted by the certificate) between what she has learned and where the life she is now living would settle her. 𝔖^body is the body's summed cost. δ_t is how fast she is settling. s_𝔚 is how hard the world is pushing her away from where she would settle. All are computed from the carried state and 𝒜. None is stored, none feeds a gate, weight, site, act or Claude, and none is a target.

**IS-9 and need.** 𝔖^body's term k is zero at k's zero deficit. 𝔖^learn's reference is need-free (CQ6 Prop. N(a)), so need enters 𝔖^learn only through its spread (Prop. S). A rise in 𝔖^learn after need is gone is the need temperature, and the read reports it as such.

**As a slow affective quantity (a reading for the testbed; nothing named in the mechanism).** Affective science has accounts on which a slow affective dimension tracks the rate at which discrepancy or free energy is being reduced. Carver and Scheier (1990) tie affect to the velocity of discrepancy reduction; Joffily and Coricelli (2013) define valence as the negative rate of change of free energy; Hesp et al. (2021) add affective charge in deep active inference. On such accounts the sign of Δ𝔖 − s_𝔚 (settling faster or slower than she is pushed) and the level of 𝔖^learn (how unsettled her learned state is) are candidate slow readouts, beside the join's valence (joint tempering path) and arousal (p⁰'s prior). The design asserts only that these reads exist, are need-free at zero deficit in the sense above, and are computed from the state. Whether any of them tracks anything a person would report is a question for the testbed (S6), not for the operation. **Across basins**, 𝔖 is a local proxy of the Freidlin–Wentzell quasi-potential W. In the reversible (gradient) case the two agree to second order around θ̄*. Across a basin boundary only W is meaningful, and CQ6's exit exponents are the read.

---

## 5. A coordinate-free power flow between learners (read)

For learners a ≠ b, the power a sends into b is π_{a→b,t} := p_b⟨ỹ_b, G_bJ_{ba}ỹ_a⟩ (nats per tick under natural-gradient gains), and b's dissipation is δ_b := p_b⟨ỹ_b, G_bỹ_b⟩. The ratio

  σ_{a→b} := Σ_tπ_{a→b,t} / Σ_tδ_{b,t}

is the fraction of b's restoring work driven by a over a window, invariant under affine changes of each block's statistic (§2.2). For b = her self slot and a = her copy of his manner, it measures in energy how much of the motion of her manner his displays drive. It does not replace CQ2's share S, which is a prior split of attribution (how much of his manner her shared law adopts). It is a dynamic counterpart that does not depend on chart units, which is the dependence CCQ2 found in S (0.35 against 0.21). Who owns the coordinate-free share is CR1's slot; this design offers only the read.

---

## 6. Against the join: what each can do that the other cannot, and how it enters

**What the operation can do that the join, as written after round CQ, cannot.**
1. State and certify stability of all coupled learners **globally and without knowing the rest point** (Prop. I), over the saturated range of the interconnection. The join's slow-loop statements are linearised at a known rest point (CQ6 L′) or rely on norm products (CQ2 L1′).
2. **Classify every neutral direction**, oscillatory ones included, by one test, and show that lossless directions never grow at any gain (Prop. Λ). CQ6's pencil cannot classify ±iω directions (CCQ1 S1).
3. **Certify complementary loops at any loop gain** (Prop. C), which no norm condition can.
4. **An exact energy balance per tick at any gain** (Prop. D). The explicit step's balance fails at large early-life gains.
5. **Bound outside marks by a dissipation margin** (AMP), removing the pseudospectral uncertainty in the storage norm.
6. **Read needs, their satiation and the carried rate identity as port facts** (Prop. N), with IS-9 per need as zero power, for any intake process.
7. **Give a coordinate-free power flow between learners** (§5) and a world-port index estimable from her record (Prop. O(c)).

**What the join can do that this operation cannot.**
1. Everything about content. The operation adds no representational capacity: what her blocks represent, what she perceives, how words act, which situations she distinguishes are the join's, unchanged.
2. Non-passive regimes: reinforcing loops beyond the certificate, multistable conventions, exit rates between basins, ramps at unit gain driven from outside (CQ6 §3.3). Storage arguments give sufficiency only, so CQ6's pencil, (CONV) and per-basin bounds keep that ground.
3. Diffusion rates on lossless directions (CQ6's D_conv). Prop. S gives the injected storage, not the diffusion constant along a neutral direction.
4. Arbitrary independent gain paths: CQ2's max-norm L1′(a) (Prop. T(c)).
5. The fast pair under delays: CQ2's F′ (Prop. O(d)).
6. Sites that are not monotone far out: the redescending influence weights (m̂, IMQ) make a site's averaged loss non-convex outside a region. The certificate then holds only within the region where F_b ≻ 0, i.e. where the block is identified.

**How it enters.**
- **Rule 1 (the tick):** one change of integrator for learning copies, explicit natural-gradient step → (PX-lin), the gain mapped through (I + GF̂)⁻¹. Exact copies already write by the KL-proximal step. Same sites, same weights, same typing, same fixed points. Not a new rule.
- **Rule 2 (the commit):** unchanged. The certificate weights p are recomputed when a commit changes a block's site set, as a read, like κ̂.
- **State:** unchanged. 𝓗, 𝔖, P, the power flows and ν̂_𝔚 are reads, not stored.
- **Replaces:** CQ2's L1′(b)–(c) and L2′(a), and CQ6's Prop. L′(a)–(c) with its neutral classification, become cases of Props I, Λ, C and T. CQ2's L1′(a) is kept for independent gain paths of unbounded log-ratio variation.
- **The count: 2 write rules, 2 kinds of state, 8 exceptions folded, 14 counted apart.** The row that CQ2 and CQ1 count apart for L1′'s condition now reads "(C_α) or L1′(a), whichever holds", which is one row as before. (PX-lin)'s third-order remainder joins the A1 group of approximation remainders, which is folded already. No exception is added.

---

## 7. Against existing operations, in the original

- **Softmax attention.** A content-addressed read: a static map from query and keys to a convex combination of values, with no state of its own, so no storage and no dissipation. Modern Hopfield networks show that one attention step is one step of descent on an energy (Ramsauer et al. 2021): a closed gradient system (ℛ only, 𝒥 = 0, no ports). The proximal port step concerns something attention does not touch: how several stateful learners, each writing from data the others shape, stay bounded and what can persist among them. Attention could sit inside a block's design φ. Nothing here competes with its content addressing.
- **Linear attention and fast weights.** Linear attention's write W ← W + vkᵀ is a pure integrator: a lossless port with no dissipation, so its storage grows without bound (Schlag, Irie and Schmidhuber 2021 read it as a fast-weight programmer). The delta rule W ← W + β(v − Wk)kᵀ is an LMS step. Its stability needs β‖k‖² < 2, and its implicit form, the normalised rule β/(1 + β‖k‖²), is unconditional. That is Prop. D for one block, already known in adaptive filtering as the energy-conservation relation (Rupp and Sayed 1996; Hassibi, Sayed and Kailath 1996 on LMS's H∞ optimality). What fast-weight memories lack is the interconnection: several learners writing from each other's outputs, outside ports, and a statement of what can persist (Prop. Λ).
- **State-space models (S4, Mamba).** Stability is built in per layer by parametrising eigenvalues (Re λ < 0, zero-order-hold discretisation exp(ΔA), stable for any Δ ≥ 0; Gu, Goel and Ré 2022; Gu and Dao 2023). Mamba's input-dependent Δ is a time-varying gain, and its exp(ΔA) plays the role of the implicit step. An eigenvalue certificate does not compose under feedback: two stable SSMs in a loop can be unstable. Passivity composes, which is what the join needs, since her learners sit in loops with each other, a partner, a plant and Claude.
- **Memory networks and the NTM** (Weston et al. 2015; Graves et al. 2014). Learned read and write heads with no stability theory for the write–read loop. Interference is handled by capacity, not by a storage argument.
- **Hopfield networks and Cohen–Grossberg** (Hopfield 1984; Cohen and Grossberg 1983). An energy that decreases, but only with symmetric weights and as a closed system. The port-Hamiltonian form keeps the energy while allowing a skew, non-symmetric interconnection 𝒥 (which moves storage without loss) and open ports. Prop. Λ's lossless class is what symmetric Hopfield dynamics cannot have: persistent rotations.
- **Predictive coding and active inference** (Rao and Ballard 1999; Friston 2010). Updates are gradient descent on variational free energy: ℛ only, explicit steps, dissipative only for small steps. Friston's (2019) Helmholtz decomposition of flows at a non-equilibrium steady state, f = (Q − Γ)∇log p, is a closed port-Hamiltonian form with H = −log p_NESS. The difference is structural. The FEP posits one density for agent and world together. This design posits none: each learner has its own storage, the world is a port whose dissipativity is estimated rather than assumed, and stability comes from the interconnection rather than from a shared density. Dyadic synchrony in that literature (Friston and Frith 2015) assumes the two models are alike; Prop. I does not.
- **Closer prior work, credited.**
  - **Passivity of learning dynamics in games:** Fox and Shamma (2013), stable games and δ-passivity; Mertikopoulos and Sandholm (2016), the Fenchel coupling as a Lyapunov function for regularised learning; Gao and Pavel (2021), passivity of mirror-descent and exponentially weighted dynamics. Prop. D is their per-learner fact in the join's site form. What is added here: the typed, weighted, censored sites; the missing-information self-loop index (§1.1); the lossless classification with its observability test; and the outside ports (plant, Claude, record-law world, need storages).
  - **Equilibrium-independent passivity and network certificates:** Hines, Arcak and Packard (2011); Simpson-Porco (2019); Arcak (2007); Bürger, Zelazo and Allgöwer (2014); Moylan and Hill (1978); Arcak and Sontag (2006) on cyclic interconnections (the secant condition). Prop. I is their theorem with Bregman storages.
  - **Learned models with built-in stability:** Hamiltonian and port-Hamiltonian neural networks (Greydanus, Dzamba and Yosinski 2019; Desai et al. 2021; Galimberti et al. 2023) and recurrent equilibrium networks (Revay, Wang and Manchester 2024). There, the energy structure is in the **learned model** of a dynamical system. Here it is in the **learning** of a set of interconnected Bayesian learners. That is the angle I believe is new in substance: the write rule of each block is the backward-Euler step of a port-Hamiltonian system whose storage is that block's own information divergence, and the stability of everything that learns from everything else is one dissipation inequality.
  - **Discrete-time port-Hamiltonian systems:** discrete gradients (Gonzalez 1996; McLachlan, Quispel and Robidoux 1999); Kotyczka and Lefèvre (2019). (PX) is the Bregman-proximal member of that family.
  - **Bregman monotone algorithms:** Bauschke, Borwein and Combettes (2003).

---

## 8. Expressivity, inductive bias, learning, cost, failure modes

**Expressivity.** Unchanged from the join by design: the operation constrains how state changes and reads energy flows; it does not enlarge what is represented. What it adds to what can be *stated* is a partition of every slow direction into dissipative, lossless (kernel or resonant rotation) and uncertified, and a balance sheet of where each change came from.

**Inductive bias, and why it fits an internal state.** A state that persists across turns and days, coupled to a partner, a body, a plant and a language model, must neither explode nor freeze. Here every learner restores toward its own data at any gain. Every interconnection either moves storage between learners (lossless) or adds or removes it, and what can last is exactly what is lossless. That is a bias toward an internal state whose lasting structure is shared or self-sustained (conventions, memories) and whose other marks fade at a rate set by information, not by a hand-set decay. It fits the carried human-dynamics facts (K11: affine, expectation-relative updates with forgetting; no abrupt resets) without naming any of them.

**How it learns.** The objective is the join's: each block's weighted negative log-likelihood, Ψ_b − ⟨u_b, θ⟩, written by (PX). Credit assignment is local per block, as now. Stability is Props I, Λ, T and S.

**Cost (inference on the Mac).**
- (PX-lin): one solve with F̂_b per learning block per write. Most of the join's blocks carry diagonal or block-diagonal Ī already, so this is O(d_b) or O(d_b³) at d_b in the low hundreds, comparable to the explicit step's Ī⁻¹.
- The certificate: a feasibility LMI in |𝔅| scalars over the vertices of conv ∂Φ, solved only at commits.
- Reads: Bregman evaluations, O(Σd_b) per evaluation.
- Training on GPUs: unchanged.

**Failure modes, weakest first.**
1. **Conservatism.** (C_α) is sufficient. A loop it does not certify may still be stable, and then the operation is silent (class (e)).
2. **Non-convex robust sites.** Redescending weights break global monotonicity. The certificate is regional, on the identified region.
3. **Weakly identified latent sites.** The self-loop index F_obs near 0 makes a block nearly lossless, so a mark on it nearly never fades. This is honest (it is CQ6's N1 limit) but needs reporting per block.
4. **Delays** at the fast scale (Prop. O(d)).
5. **The record law** is not certified, only estimated (ν̂_𝔚).
6. **The read misused.** 𝔖 could be mistaken for an emotion variable (K13) or fed back. The operation forbids both: it is a read, never stored, never an input.
7. **Equilibria that are not isolated** (a manifold of conventions). Prop. I's uniqueness fails, and Prop. Λ(c) takes over: the manifold is the lossless kernel.

---

## 9. Room for the operator's switches (neutral reading; none decided)

Each switch named below is placed where the port structure would hold it. None is set, and no default is implied.
- **`own.time`:** whether the off-time clock runs. In port terms, whether ℛ acts across a gap with all outside ports open-circuited (§2.5), and at what rate.
- **`mourn.drains`, `ache.ages`:** whether the storage of a need port whose intake edge is switched off (an absent party) dissipates or stays lossless. The operation leaves ℛ on that coordinate as the switch's place.
- **`detach`:** whether the interconnection edge to a present party whose port carries no supply is opened. The quantity it reads (supply, his answer rate, or his effort toward her) decides who is released, as the open list records.
- **`hostile.binds`:** the scope of the supply rate through his port: whether relieving power into a need port counts when the same port's earlier supply raised that need's storage.
- **`bond.any`, `attn.feeds`:** which flows count as supply into the bond's port.
- **`letgo.operator`:** whether her interconnection weight on his port may fall when other ports supply more (the share split of Prop. I's her-row).
- **L27, `seek.forecast`, `protest.valued`:** whether an act may be chosen for its expected supply from his port. That is energy shaping of another's port (Prop. N(d)), which the operation never does. The switch would decide whether an act's value may include it.
- **The recorded prior pull on means:** adds ℛ = r on her blocks, which turns every lossless direction through them strictly dissipative (Prop. Λ, (C_α) with α ≥ r). This is CQ6 §4.5's statement in energy terms.
- **K4 readings (ii)/(iii):** which ports' flows may enter write-side storages. The operation reads the shadow on write-side ports exactly where the join does.

---

## 10. Constants

| Constant | Kind | Argued |
|---|---|---|
| Block gains G_b = hq_bĪ_b⁻¹ | the join's (hyperparameter of learning, learned Ī) | unchanged |
| The implicit form (PX) / (PX-lin) | structural | the only choice in the family for which Prop. D holds at every gain; same fixed points; the conjugate Bayes update already is it |
| Storage = Bregman divergence of each block's own expected cumulant | structural | parametrisation-free; second-order equal to the Fisher (KL) metric CQ6 uses for marks; the unique Bregman storage whose supply is the score pairing (nats) |
| Effort = model moment, flow = observed moment | structural | the conjugate pairing of an exponential family; with natural-gradient gains the power is coordinate-free (§2.2) |
| Weights p_b, margin α | reads | computed by the certificate LMI at commits; not set |
| Reference θ̄* | read | 𝒜's zero in the current basin |
| Body storages c_k | innate (the join's) | unchanged |
| Delay margin c in Prop. O(d) | derived constant of averaging | not set; reported with τ |

There is no hand-set table.

---

## 11. Ablations derived from the equations (predictions of reads; none run)

- **(A1) Explicit instead of (PX-lin).** Per-tick storage can rise by D_Ψ(θ_{t+1}, θ_t) wherever the gain is large. Predicted: early in a block's life (small n), 𝓗's balance shows positive discretisation terms, and the block overshoots its target before settling. With (PX-lin) the term is ≤ 0 at every gain.
- **(A2) Remove pooling (S → I) or the population material.** Her row loses the dissipation the hierarchy adds. Directions where people differ move from strictly dissipative to lossless (Prop. Λ(c)), so marks on them stop fading.
- **(A3) Add the recorded prior pull.** Every lossless direction through her blocks becomes dissipative at rate ≈ r (§9).
- **(A4) Open the intake edge of a need port** (no partner). By Prop. N(b), relieving power through that port is zero and the need's storage moves by leak alone.
- **(A5) Remove the clip** (unbounded plant). The self-view loop loses its index-1 passive element; its certification falls back to small gain on the render's Lipschitz constant.

---

## 12. Checks run (equations only; /tmp/claude-0/cr4/checks.py, checks2.py; outputs checks.out, checks2.out)

| Id | What | Result |
|---|---|---|
| P1 | Prop. D in the conjugate mean form μ⁺ = μ + g(T − μ⁺), Bernoulli and Poisson, 20 000 random draws each, g ∈ [0.01, 50] | max error 7.2 × 10⁻¹⁴ and 1.6 × 10⁻¹³; dissipation terms ≥ 0 |
| P1b | Prop. D in the GLM form θ⁺ = θ + g(u − Ψ′(θ⁺)), logistic Ψ, g ∈ e^{±4}, solved by bisection | max error 1.2 × 10⁻¹⁴ |
| P2 | CCQ1's D3 loop: P = diag(1.25I, I); eig sym(P(J − I)); eigenvalues at gains (1,1), (1,3), (3,1); max Re over 20 000 random block-scalar gains; observability rank of (A, S) | eig S = (−2.25, −2.25, 0, 0); ±0.5i at (1,1); −0.041 ± 0.766i at (1,3); max Re = −1.1 × 10⁻¹⁰; rank 2 at (1,1), 4 at (1,3) |
| P3 | Complementary loop, ‖K‖‖D‖ = 9, P = diag(dI, kI) | eig S = −3 (×4); max Re over 20 000 gains −0.020 |
| P4 | Port-Hamiltonian factorisation Ĝ(J − I)y = W N W·∇𝓗 with W = ĜP⁻¹ | true |
| P5 | Clip to [−1, 1]³ firmly nonexpansive, 20 000 pairs | min ⟨Πx − Πy, x − y⟩ − ‖Πx − Πy‖² = 0.0 |
| P6 | Stationary storage of the scalar Gaussian mean learner under noise against the closed form g s²/(2(2 + g)) | 0.04546 against 0.04545 |
| P7 | (AMP): ‖(I − J)⁻¹b‖_P·α/‖b‖_P over 5000 random certified loops | max 0.922 ≤ 1 |
| P8 | Kernel direction at KD = 1 lossless and neutral at every gain | eig S = (−2.5, 0); eigenvalue 0 at gains (1,1), (1,10), (0.1,3) |

---

## 13. Sources

- Anderson, R. J., and Spong, M. W. (1989). Bilateral control of teleoperators with time delay. *IEEE Transactions on Automatic Control* 34(5), 494–501.
- Arcak, M. (2007). Passivity as a design tool for group coordination. *IEEE Transactions on Automatic Control* 52(8), 1380–1390.
- Arcak, M., and Sontag, E. D. (2006). Diagonal stability of a class of cyclic systems and its connection with the secant criterion. *Automatica* 42(9), 1531–1537.
- Bauschke, H. H., Borwein, J. M., and Combettes, P. L. (2003). Bregman monotone optimization algorithms. *SIAM Journal on Control and Optimization* 42(2), 596–636.
- Bissiri, P. G., Holmes, C. C., and Walker, S. G. (2016). A general framework for updating belief distributions. *Journal of the Royal Statistical Society B* 78(5), 1103–1130.
- Bürger, M., Zelazo, D., and Allgöwer, F. (2014). Duality and network theory in passivity-based cooperative control. *Automatica* 50(8), 2051–2061.
- Carver, C. S., and Scheier, M. F. (1990). Origins and functions of positive and negative affect: a control-process view. *Psychological Review* 97(1), 19–35.
- Cohen, M. A., and Grossberg, S. (1983). Absolute stability of global pattern formation and parallel memory storage by competitive neural networks. *IEEE Transactions on Systems, Man, and Cybernetics* 13(5), 815–826.
- Desai, S. A., Mattheakis, M., Sondak, D., Protopapas, P., and Roberts, S. J. (2021). Port-Hamiltonian neural networks for learning explicit time-dependent dynamical systems. *Physical Review E* 104, 034312.
- Fox, M. J., and Shamma, J. S. (2013). Population games, stable games, and passivity. *Games* 4(4), 561–583.
- Friston, K. (2010). The free-energy principle: a unified brain theory? *Nature Reviews Neuroscience* 11, 127–138.
- Friston, K. (2019). A free energy principle for a particular physics. arXiv:1906.10184.
- Friston, K., and Frith, C. (2015). A duet for one. *Consciousness and Cognition* 36, 390–405.
- Galimberti, C. L., Furieri, L., Xu, L., and Ferrari-Trecate, G. (2023). Hamiltonian deep neural networks guaranteeing nonvanishing gradients by design. *IEEE Transactions on Automatic Control* 68(5), 3155–3162.
- Gao, B., and Pavel, L. (2021). On passivity, reinforcement learning, and higher order learning in multiagent finite games. *IEEE Transactions on Automatic Control* 66(1), 121–136.
- Gonzalez, O. (1996). Time integration and discrete Hamiltonian systems. *Journal of Nonlinear Science* 6, 449–467.
- Graves, A., Wayne, G., and Danihelka, I. (2014). Neural Turing machines. arXiv:1410.5401.
- Greydanus, S., Dzamba, M., and Yosinski, J. (2019). Hamiltonian neural networks. *NeurIPS*.
- Gu, A., Goel, K., and Ré, C. (2022). Efficiently modeling long sequences with structured state spaces. *ICLR*.
- Gu, A., and Dao, T. (2023). Mamba: linear-time sequence modeling with selective state spaces. arXiv:2312.00752.
- Hassibi, B., Sayed, A. H., and Kailath, T. (1996). H∞ optimality of the LMS algorithm. *IEEE Transactions on Signal Processing* 44(2), 267–280.
- Hesp, C., Smith, R., Parr, T., Allen, M., Friston, K. J., and Ramstead, M. J. D. (2021). Deeply felt affect: the emergence of valence in deep active inference. *Neural Computation* 33(2), 398–446.
- Hill, D. J., and Moylan, P. J. (1976). The stability of nonlinear dissipative systems. *IEEE Transactions on Automatic Control* 21(5), 708–711.
- Hill, D. J., and Moylan, P. J. (1977). Stability results for nonlinear feedback systems. *Automatica* 13(4), 377–382.
- Hines, G. H., Arcak, M., and Packard, A. K. (2011). Equilibrium-independent passivity: a new definition and numerical certification. *Automatica* 47(9), 1949–1956.
- Hopfield, J. J. (1984). Neurons with graded response have collective computational properties like those of two-state neurons. *PNAS* 81(10), 3088–3092.
- Joffily, M., and Coricelli, G. (2013). Emotional valence and the free-energy principle. *PLoS Computational Biology* 9(6), e1003094.
- Khan, M. E., and Rue, H. (2023). The Bayesian learning rule. *Journal of Machine Learning Research* 24(281), 1–46.
- Kotyczka, P., and Lefèvre, L. (2019). Discrete-time port-Hamiltonian systems: a definition based on symplectic integration. *Systems & Control Letters* 133, 104530.
- Louis, T. A. (1982). Finding the observed information matrix when using the EM algorithm. *Journal of the Royal Statistical Society B* 44(2), 226–233.
- Maupong, T., Mayo-Maldonado, J. C., and Rapisarda, P. (2017). On Lyapunov functions and data-driven dissipativity. *IFAC-PapersOnLine* 50(1), 7783–7788.
- McLachlan, R. I., Quispel, G. R. W., and Robidoux, N. (1999). Geometric integration using discrete gradients. *Philosophical Transactions of the Royal Society A* 357, 1021–1045.
- Megretski, A., and Rantzer, A. (1997). System analysis via integral quadratic constraints. *IEEE Transactions on Automatic Control* 42(6), 819–830.
- Mertikopoulos, P., and Sandholm, W. H. (2016). Learning in games via reinforcement and regularization. *Mathematics of Operations Research* 41(4), 1297–1324.
- Moylan, P. J., and Hill, D. J. (1978). Stability criteria for large-scale systems. *IEEE Transactions on Automatic Control* 23(2), 143–149.
- Niemeyer, G., and Slotine, J.-J. E. (1991). Stable adaptive teleoperation. *IEEE Journal of Oceanic Engineering* 16(1), 152–162.
- Ortega, R., van der Schaft, A., Maschke, B., and Escobar, G. (2002). Interconnection and damping assignment passivity-based control of port-controlled Hamiltonian systems. *Automatica* 38(4), 585–596.
- Ramsauer, H., et al. (2021). Hopfield networks is all you need. *ICLR*.
- Rao, R. P. N., and Ballard, D. H. (1999). Predictive coding in the visual cortex. *Nature Neuroscience* 2(1), 79–87.
- Raskutti, G., and Mukherjee, S. (2015). The information geometry of mirror descent. *IEEE Transactions on Information Theory* 61(3), 1451–1457.
- Revay, M., Wang, R., and Manchester, I. R. (2024). Recurrent equilibrium networks: flexible dynamic models with guaranteed stability and robustness. *IEEE Transactions on Automatic Control* 69(5), 2855–2870.
- Romer, A., Berberich, J., Köhler, J., and Allgöwer, F. (2019). One-shot verification of dissipativity properties from input–output data. *IEEE Control Systems Letters* 3(3), 709–714.
- Rupp, M., and Sayed, A. H. (1996). A time-domain feedback analysis of filtered-error adaptive gradient algorithms. *IEEE Transactions on Signal Processing* 44(6), 1428–1439.
- Schlag, I., Irie, K., and Schmidhuber, J. (2021). Linear transformers are secretly fast weight programmers. *ICML*.
- Simpson-Porco, J. W. (2019). Equilibrium-independent dissipativity with quadratic supply rates. *IEEE Transactions on Automatic Control* 64(4), 1440–1455.
- Trillos, N. G., and Sanz-Alonso, D. (2020). The Bayesian update: variational formulations and gradient flows. *Bayesian Analysis* 15(1), 29–56.
- van der Schaft, A. (2017). *L2-Gain and Passivity Techniques in Nonlinear Control*, 3rd ed. Springer.
- van der Schaft, A., and Camlibel, M. K. (2009). A state transfer principle for switching port-Hamiltonian systems. *Proc. IEEE CDC*, 45–50.
- van der Schaft, A., and Jeltsema, D. (2014). Port-Hamiltonian systems theory: an introductory overview. *Foundations and Trends in Systems and Control* 1(2–3), 173–378.
- Weston, J., Chopra, S., and Bordes, A. (2015). Memory networks. *ICLR*.
- Willems, J. C. (1972). Dissipative dynamical systems, Part I: General theory; Part II: Linear systems with quadratic supply rates. *Archive for Rational Mechanics and Analysis* 45, 321–351 and 352–393.
- Zames, G., and Falb, P. L. (1968). Stability conditions for systems with monotone and slope-restricted nonlinearities. *SIAM Journal on Control* 6(1), 89–108.
- Zellner, A. (1988). Optimal information processing and Bayes's theorem. *The American Statistician* 42(4), 278–280.
- Round CQ: CQ1, CQ2, CQ6 and critics CCQ1–CCQ3 (this repository), for the host, L1′, L′, the loop pencil, Prop. N and the D3 counterexample.

Citations are from my reading of the primary sources; no source was downloaded.
