# CB1: Evidential mobility flow (EMF). One surprise, descended by memory, read by action

Designer CB1, round CB (core operation), 2026-12-14. Slot: the join of CA1 (evidential re-entrant attention) and CA2 (mobility flow), written as one operation.

**Binding sources.** 00-brief.md; problem-core-operation.md; round CA (CA1, CA2, critic-CCA1 §4 and §6); brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md; constraints.md §1–3.

**No validation was run.** The only computations are seven identity checks (C1–C7, §4.6), in /tmp/claude-0/cb1/checks.py. No simulation, no scripted partner, no gate and no benchmark.

---

## 0. The operation in one paragraph

Her state is a set of items. Each item is a diagonal Gaussian over one joint space (key ⊕ latent ⊕ raw typed content), and it carries its evidence: a mass count and per-coordinate evidence counts. These counts are the item's natural parameters.

There is **one scalar function**: the tempered surprise F(P | M) of a partial presentation P under the memory M, where F = −log Σ_j n_j p_j(P)^π. Everything the operation does is a descent of F, in one of three senses.

1. **Memory descends F over what was presented as evidence.** The mobility is the inverse of each item's retained Fisher information, modulated by content and given a low-rank part. A skew circulation built from the items' own attention asymmetries is added. The flow is (J − R)∇F. Its exact proximal discretisation, at J = 0 with no modulation, is CA1's conjugate write.
2. **Her outputs descend F over the present-and-future presentation.** That presentation is the current key, plus her body's set point presented with precision equal to the deficit in units of the body's own spread, plus her candidate output. The fixed point of this descent is the completion of her output coordinates under that presentation.
3. **The outer parameters descend the time-sum of F** on the next content, through the writes.

The need moves her fast state: her outputs, and the addressing loop through read-outs. It never moves her memory (§5). I show that, inside one energy, a need that selects among stored items must either write wishes into them or blind them to the evidence that bears on the need. So the join splits *which presentations count as evidence* (past) from *which are only read* (future). That is the same split active inference makes between learning and preference, here derived rather than assumed.

---

## 1. Objects

**Joint space.** R^D = 𝒦 ⊕ 𝓛 ⊕ 𝒱.
- 𝒦 is the key block, d_k coordinates: where an item is addressed from.
- 𝓛 is the latent block, d_ℓ coordinates. It is observed by no sensor, only through learned linear observations (§2.2). Rhythm, phase, and the S4 and linear-attention special cases live here.
- 𝒱 is the value block, d_v ≈ 280 coordinates. It holds raw typed content, as in CA1 §1:
  - her own face and voice, y (own, F-typed);
  - his face and voice, y^H, a^H (partner, F-typed, the same AU coordinates);
  - his words and hers, w^H and w (T-typed; a frozen encoder plus a fixed projection);
  - timing, τ;
  - her innate body variables, b.

  Availability masks m_t ∈ {0,1}^{d_v} carry typing, missing channels and the own-voice echo (π = 0).

**Items: the state.** H heads (heads are independent here; their composition is CB2's slot). Head h holds N items. Item j carries:

| symbol | space | meaning |
|---|---|---|
| n_j | R_{>0} | mass count (the Dirichlet natural parameter) |
| ν_jc | R_{>0}, c ∈ 𝒦 ∪ 𝒱 | evidence count per coordinate |
| m_jc = ν_jc μ_jc | R | first-moment natural parameter |
| Q_jc = ν_jc(μ_jc² + s²_jc) | R | second-moment natural parameter |
| μ_j^𝓛 ∈ R^{d_ℓ}, ν_j^𝓛 ∈ R_{>0} | | latent mean and one latent evidence count. The latent block has no per-item variance (§2.2) |

The derived parameters are μ_jc = m_jc/ν_jc, s²_jc = Q_jc/ν_jc − μ²_jc and λ_jc = 1/s²_jc. **The counts are the state. Means and variances are read off them.**

**Her output coordinate (fast state).** ŷ ∈ Y ⊂ R^{d_y} is the output she is about to emit. Y is the box of the face's and voice's innate physical limits (Principle 3).

**Context.** c_t = [x_t, b_t, ρ_{t−1}], where:
- x_t is the current raw input, plus frozen identity descriptors that are used only for addressing;
- b_t is the body;
- ρ_{t−1} is the previous tick's read-out vector (§3.4).

Two learned deep maps act on it:
- **write key** k_t = φ_K(c_{t−1}, x_t);
- **read query** q_t = φ_Q(c_t).

They are untied: different networks. Both end in the norm-augmentation of §4.3a, so all keys have norm R_𝒦. φ_K sees both the preceding context and the present input, so which lag a key encodes is learned. This replaces CA1's hand-set one-tick lag.

**Presentation.** P = (o, π, A, Π, ω). The parts:
- o is an observation, on 𝒦 ∪ 𝒱 coordinates and/or a latent observation o^𝓛 ∈ R^{d_o};
- π ∈ R_{≥0}^{𝒦∪𝒱} is a per-coordinate tempering (π_c = 0 means unobserved);
- A ∈ R^{d_o × d_ℓ} and Π ⪰ 0 are a linear observation of the latent block and its precision;
- ω ∈ {0, 1} marks whether P counts as **evidence**: something that happened, as opposed to something asked of the memory.

---

## 2. The one function

### 2.1 Item score and surprise

ℓ_j(P) = log n_j + Σ_{c∈𝒦∪𝒱} π_c[ ½ log λ_jc − ½ λ_jc (o_c − μ_jc)² ] − ½ ‖o^𝓛 − A μ_j^𝓛‖²_Π

**F(P | M) = −log Σ_j e^{ℓ_j(P)} + log Σ_j n_j**   (tempered surprise)

r_j(P) = softmax_j ℓ_j(P)   (posterior over items)

Read, every coordinate (observed or not):
- ô_c = Σ_j r_j μ_jc;
- v̂_c = Σ_j r_j(s²_jc + μ²_jc) − ô²_c;
- ô^𝓛 = Σ_j r_j μ_j^𝓛.

This is CA1's E1–E3 plus one latent term. Everything below is a use of F.

### 2.2 Why the latent block has no per-item variance

The latent block is scored only through learned observations A. If items could shrink their own latent variance, they would gain likelihood without explaining anything: the latent analogue of the embedding collapse CA1 avoided by keeping content raw. With item-free precision Π, the latent block can carry state (S4, linear attention, phase) without a collapse route. It is a structural choice, argued here.

### 2.3 The token interaction is the same surprise, presented by the items themselves

Each item presents itself to the others. Let ĉ(μ_i) be the context its content would produce: its value block in place of x, and its latent mean in place of the read-outs. Then

F^int(M) = Σ_i −log Σ_{j≠i} exp( −½ π_int ‖φ_Q(ĉ(μ_i)) − μ_j^𝒦‖² ),  a_ij = softmax_{j≠i}(·).

This is F for the self-presentation o_i = φ_Q(ĉ(μ_i)) on 𝒦. Two deliberate simplifications keep it a function of means alone, which §4.2 needs:
- masses are not used;
- key precision is fixed at 1.

The gradient with respect to μ_j^𝒦 pulls item j's key toward what the items that lead to j predict. The gradient with respect to μ_i (through φ_Q∘ĉ) moves i's content so that its successors become better addressed. This is CA1's implicit item graph ("item j's value, through W, points at item i's key") made an energy term. a_ij is the attention of item i over the others, and its asymmetry builds the circulation (§3.2). π_int ≥ 0 is learned, initialised at 0. φ_Q is bounded because keys are normalised, so ∇F^int is L-Lipschitz with a finite L.

---

## 3. The operation

Each tick t runs two presentations through F, plus the items' self-presentation.

**Evidence presentation (ω = 1).** What happened, addressed from where it was addressed:
P^s_t = ( [k_t ; u_t], [π_𝒦 1 ; π_𝒱 ⊙ m_t], A_s, Π_s(c_t), 1 ), with latent observation o^𝓛 = B_θ(c_t).

**Act presentation (ω = 0).** The present key, the set point on her body, and her own output about to be emitted:
P^a_t(ŷ) = ( [q_t ; b* on 𝒱_b ; ŷ on 𝒱_y], [π_𝒦 1 ; π^a_b(t) on 𝒱_b ; π_y on 𝒱_y], –, 0, 0 ),
with **π^a_{b,k}(t) = |δ_{t,k}| / σ̂_k**, where δ_t = b_t − b*.

σ̂²_k is the forgetting-weighted second moment of δ_k in her own life, a count statistic of the same algebra:
- σ̂²_k ← ρ_σ σ̂²_k + (1 − ρ_σ) δ²_{t,k};
- prior: the innate body's tolerance until data exist.

So the need presents the set point with a precision equal to the deficit measured in units of how far this body usually strays. It is exactly 0 at satiation. No weight is chosen anywhere.

**Optional own-coordinate presentation.** CA1's mirror presenter: his F-blocks routed by Γ (identity) into her own F-coordinates, with write weight ω_mir learned from 0. When ω_mir > 0, only the completed blocks are written (CCA1 m7). I keep it as CA1 wrote it and do not develop it here.

### 3.1 Count dynamics (evidence only)

For every item j and coordinate c, with r_j = r_j(P^s_t) and retention ρ per head (CB2 makes it per item, §11.6):

η_j ← ρ η_j + (1 − ρ) η_0 + ω · t̂_j

Here η_j = (n_j, ν_jc, m_jc, Q_jc), η_0 = (n_0, ν_0, ν_0 m⁰_jc, ν_0(m⁰²_jc + s⁰²_c)), and the expected statistic is t̂_j = (r_j, r_jπ_c, r_jπ_c o_c, r_jπ_c o²_c).

This is the online EM / stochastic variational step of Cappé and Moulines (2009) and of Hoffman et al. (2013): step size 1 − ρ toward η_0 + t̂/(1 − ρ). It also carries CCA1's m1 repair: the prior pseudo-count is forgotten consistently, so the recursion is exactly an exponentially weighted conjugate posterior. The latent count follows the same rule: ν^𝓛_j ← ρν^𝓛_j + (1 − ρ)ν_0 + ω r_j.

### 3.2 The memory law (means): evidential mobility flow

In continuous time:

**μ̇ = (J_R − R) ∇_μ 𝔉,   𝔉 = Σ_{P: ω_P = 1} F(P | M) + F^int(M) + F^0(M)**

F^0 = Σ_{j,c} ½(1 − ρ)ν_0 λ_jc(μ_jc − m⁰_jc)² + (latent analogue) is the conjugate prior at its per-tick weight.

**Mobility.** R = 𝒥^{-1/2} (S(content) + L Lᵀ) 𝒥^{-1/2}, where:
- 𝒥 = diag(ρν_jc λ_jc) on 𝒦 ∪ 𝒱 and diag(ρν^𝓛_j)·AᵀΠA (its diagonal) on 𝓛 is the **retained Fisher information** of each item. This is inverse Fisher information from counts.
- S = diag(s_jc), with s_jc = softplus(σ_θ(μ_j, r_j(P^s), o)) > 0, is the **learned content modulation**. s ≡ 1 is Bayes. s > 1 re-opens an item beyond what its evidence warrants; s < 1 protects it.
- L_j ∈ R^{d_ℓ × r_L} is a **learned low-rank term** on the latent block of each item (a function of μ_j^𝓛 and the context).

**Circulation.** J acts on latent coordinates only:
- J_ii = Σ_r χ_θ,r(μ_i^𝓛) S_r, with S_r learned skew bases;
- J_ij = a_ij M − a_ji Mᵀ for i ≠ j, with M ∈ R^{d_ℓ×d_ℓ} learned and arbitrary. This is skew because J_jiᵀ = a_ji Mᵀ − a_ij M = −J_ij (CCA1's repair).

It is sandwiched by the mobility, J_R = R^{1/2} J R^{1/2}, so it stays skew. Hence circulation, like dissipation, cannot move a well-evidenced item.

Key and value coordinates get no circulation. They hold recorded evidence, and moving them losslessly would change what was seen without new evidence. Rhythm, phase and the lossless routing of tension belong to the latent block (structural, argued).

**Discrete step (what runs per tick).** A θ-method on the majorised energy:

μ⁺ = argmin_μ { 𝒬(μ; r) + ⟨∇F^int(μ⁻), μ⟩ + (L̂/2)‖μ − μ⁻‖² + ½‖μ − μ⁻‖²_{R^{-1}} }   (dissipative part, θ = 1)

then the circulation sub-step by the implicit midpoint (a discrete gradient). The terms:
- 𝒬 is the EM majoriser of Σ_{ω=1}F: Σ_j r_j ½‖o − μ_j‖²_{πλ_j} plus the latent quadratic, with r frozen at μ⁻ (Jensen; tight at μ⁻);
- F^0 is quadratic and is kept exactly.

The minimiser has a closed form: diagonal on 𝒦 ∪ 𝒱, and diagonal plus rank r_L on 𝓛 by Woodbury. For the latent quadratic energies of the special cases (§4.3), θ ∈ [½, 1] is the integrator's one parameter.

### 3.3 The act law (fast state)

**ŷ̇ = −Γ ∇_ŷ F(P^a_t(ŷ) | M_t) + √(2T_yΓ) ξ_t, projected onto Y,**

∇_ŷ F(P^a) = Σ_j r_j(P^a(ŷ)) π_y λ^y_j (ŷ − μ^y_j).

Γ ≻ 0 and T_y ≥ 0 are learned. With T_y = 1/π_y the stationary density is exp(−F(P^a)) restricted to ŷ. That is exactly the need-conditioned predictive mixture of her own next output (§4.4). Within a tick ŷ is run to near rest. It is emitted, and at t + 1 the emitted y_{t+1} enters P^s_{t+1} as sensed efference.

### 3.4 Read-outs and recurrence

The read-out vector, concatenated over heads, is

ρ_t = [ô(P^a_t) on 𝒦, 𝓛 and 𝒱, v̂(P^a_t), H(r(P^a_t)), F(P^s_t), D_t, F(P^a_t)],

where D_t = KL(r(P^s_t) ‖ r(key-only part of P^s_t)) is the evidence shift.

c_{t+1} = [x_{t+1}, b_{t+1}, ρ_t]. There is no other recurrent state. Depth (stacking the operation, the next layer's context being this one's read-outs) is CB2's slot. It needs nothing new here.

### 3.5 Gaps

Across a gap of length Δ with no evidence:
- the counts decay geometrically (ρ^{Δ/tick});
- the means follow the memory law with only F^int + F^0 (and J) present.

So in absence:
1. items lose mass and regain plasticity (dormancy);
2. they revert toward their innate means m⁰ once ρ^tν falls to the order of ν_0. Content is held for about log(ν/ν_0)/(1 − ρ) ticks, so better-evidenced content is held longer. With ν_0 → 0 this tends to CA1's no-erasure;
3. if π_int > 0 or J ≠ 0, items drift toward mutual consistency and latent phases keep turning.

Which of 2 and 3 happen, and how strongly, is set by learned ν_0, π_int, M and χ. That is where the operation leaves room for `own.time` (§13).

---

## 4. The required derivations

### 4.1 CA1's write is the natural-gradient step

Take one evidence presentation, J = 0, F^int = 0, S = 1 and L = 0. For coordinate c of item j, ∂F/∂μ_jc = −r_jπ_cλ_jc(o_c − μ_jc).

**(i) Explicit form (CCA1 C5).** Use the Euler step with mobility R_jc = ω/(λ_jc(ν′_jc + ν_0)), where ν′ = ρν + ωr_jπ_c is the *updated* evidence. It gives μ′ = μ + ωr_jπ_c(o_c − μ_jc)/(ν′_jc + ν_0). That is CA1's E4.

**(ii) Proximal form.** Minimise ½ωr_jπ_cλ_jc(o_c − μ)² + ½(ρν_jc + ν_0)λ_jc(μ − μ_jc)². The minimiser is the same μ′. So CA1's write is an implicit natural-gradient (proximal) step, whose metric is the Fisher information of the *retained* evidence plus a trust ν_0.

C1 confirms (i) = (ii) = E4 to 10⁻¹⁷, for ρ < 1.

**(iii) This design's write.** It is (ii) with the trust replaced by the prior carried at its per-tick weight, (1 − ρ)ν_0 centred on m⁰. That gives exactly the conjugate update of §3.1 (the m1 repair). CA1 is the ν_0-trust version. This design is the consistent-prior version. They coincide at ρ = 1.

Either way, **Sato's identity, "online EM is a natural-gradient method", holds here item by item, with the step size equal to the inverse retained evidence.** That is why the inner rule has no learning rate.

### 4.2 Energy non-increase under held input, with the counts included

Hold the evidence presentations fixed (external input and body held), and let ρ < 1, N_eff = 1/(1 − ρ). Define

**Φ(M) = −N_eff Σ_{ω_P=1} log Σ_j w_j p_j(P)^π − log p_0(w, μ, s²; η_0) + N_eff F^int(μ),**

where w = n/Σn and p_0 is the conjugate Dirichlet–Normal–Gamma prior with natural parameters η_0. This is 𝔉 written with the counts as state. One tick is three moves, and each one is non-increasing.

1. **E-step** (r recomputed at the current M). This is exact minimisation of the free energy over r (Neal and Hinton 1998).
2. **Count step** (§3.1) at fixed r. Its target is η* = η_0 + N_eff t̂. In each item's normalised mean coordinates, the step moves along the straight segment from the current point to the M-step optimum, with a monotone reparameterisation of s ∈ [0, 1].

   Along that segment, the M-step objective, written through convex duality as −D_{A*}(m*, m_s) + const, satisfies

   d/ds D_{A*}(m*, m_s) = −(1 − s) vᵀ∇²A*(m_s) v ≤ 0,  v = m* − m_0.

   So the surrogate does not rise, and the EM inequality transfers this to Φ. Masses are the same statement for the multinomial (KL along a segment to its minimiser). F^int depends on means only, so it is untouched by count and variance moves.
3. **Mean step** (§3.2) with any PSD metric R^{-1}, including any content modulation S and any low rank L. It minimises a function that upper-bounds Φ(μ) − Φ(μ⁻) and is tight at μ⁻. The majorisers are the EM majoriser for evidence and the L̂-quadratic bound for F^int, valid when L̂ ≥ L locally. So Φ does not rise (majorisation–minimisation).

**Circulation sub-step.** In continuous time J_R conserves Φ, because ∇Φᵀ J_R ∇Φ = 0. The implicit midpoint conserves it exactly for quadratic Φ (C7, θ = ½), and a discrete-gradient integrator does so in general (Itoh–Abe; McLachlan, Quispel and Robidoux 1999).

**Hence Φ is non-increasing tick by tick, for every θ.** C2 confirms this on random instances: five runs of 400 ticks with two held presentations, counts, means and variances all moving. The largest single-step increase was 4·10⁻¹⁴, which is rounding. The one condition is L̂ ≥ the local Lipschitz constant of ∇F^int. A backtracking check costs one extra evaluation of F^int, or L̂ can be taken from the bound implied by normalised keys.

**Fast state.** ŷ descends F(P^a). At fixed memory, dF(P^a)/dt = −Γ‖∇_ŷF‖² ≤ 0 (noise off; projection onto a box preserves descent).

**The pair.** (Φ, F(P^a)) is a lexicographic Lyapunov pair:
- Φ never rises;
- F(P^a) never rises at a fixed memory;
- under held input the memory converges to a stationary set of Φ (EM convergence, Wu 1983), after which F(P^a) is non-increasing.

**A single Lyapunov function for both exists only if the need may write into memory.** §5 proves this and gives the reason for not taking it.

### 4.3 Special cases of what is written (actual, with the limits stated)

**(a) Untied softmax attention: exact read, write in a stated limit.**

*Read.* Keys are norm-augmented: k̃ = [W_K c ; (R_𝒦² − ‖W_K c‖²)^{1/2}] with ‖W_K c‖ ≤ R_𝒦, and q̃ = [W_Q c ; 0]. Take key variance 1, equal masses, and presentation precision π_𝒦 = β on 𝒦 only. Then

ℓ_j = −½β‖q̃ − k̃_j‖² + const = β q·k_j + const,

so r = softmax(β qᵀ W_K c_j) with **arbitrary, untied W_Q, W_K**. The bilinear form W_Qᵀ W_K is indefinite and asymmetric. C4 confirms the posterior equals softmax(q·k) to 4·10⁻¹⁵, with an asymmetric W_QᵀW_K. This resolves CCA1 S2. Any value and output map is the linear read-out of ô^𝒱 = Σ r_j u_j, because the read is linear in item means: W_O W_V Σ r_j u_j = Σ r_j W_O W_V u_j. This is the standard norm-augmentation from maximum inner product search (Bachrach et al. 2014).

*Write (the KV cache).* Take these settings together:
- the context carries a position coordinate;
- the evidence presentation observes it with π_pos → ∞, and the act presentation does not (π_pos = 0);
- the innate item field assigns free item f a position mean f;
- ρ = 1;
- the Normal–Gamma prior has mean pseudo-count → 0 and variance pseudo-count → ∞ with s_0² = 1 on 𝒦 (the variance pinned at 1, mean free);
- n_0 → 0.

Then the write is one-hot on the item whose position matches, with gain 1, and unwritten items carry no mass. The memory is the KV cache and the read is causal attention. This is a limit inside the family, not an exact interior point. Attention writes by position; EMF writes by posterior.

**(b) DPLR S4: exact, including its discretisation.**

Take N = 1, the latent block only, a quadratic energy F = ½‖o^𝓛 − μ^𝓛‖²_Π with o^𝓛 = W u (A = I), counts at their steady state (constant 𝒥), and J = J_11 constant. Then

μ̇ = (J_R − R)Π(μ − Wu) = 𝐀μ + 𝐁u, with 𝐀 = (J_R − R)Π and 𝐁 = −𝐀W.

So any pair (𝐀, 𝐁) with 𝐀 Hurwitz is reached by W = −𝐀^{-1}𝐁. The question is which 𝐀 the mobility allows. HiPPO-LegS, the S4 matrix, has

**sym(𝐀_LegS) = −(½I + PPᵀ), with P_n = (n + ½)^{1/2}**

(C3, exact to 4·10⁻¹⁵ at N = 16). So 𝐀_LegS = J − R with R = ½I + PPᵀ. That is exactly this design's mobility, diagonal plus rank one, with Π = I, 𝒥 = I and S = ½I. J = skew(𝐀_LegS) is a constant skew matrix.

This is the normal-plus-low-rank form of Gu, Goel and Ré (2022): there the normal part is −½I + skew, and here the low-rank part is the dissipative part. The read-out C is a linear map of ô^𝓛, and D is a skip.

The discretisation is θ = ½, the implicit midpoint, which equals the bilinear transform S4 uses (C3, 4·10⁻¹⁶). Mamba's selective Δ is the content modulation S as a function of the input. Mamba's ZOH (exponential) discretisation is not a θ-method, so Mamba is a special case in continuous time only.

**(c) Gated linear attention: exact.**

Take N = 1 and the latent block as a matrix, μ^𝓛 ≡ S ∈ R^{d_k×d_v}, with a presentation o^𝓛_t = diag(1 − α_t)^{-1} k_t v_tᵀ. Its routing is a learned function of input, as B_θ is. Content-modulated mobility gives row i the proximal gain g_i = 1 − α_{t,i}. Then

S⁺ = diag(α_t) S + k_t v_tᵀ,

which is GLA's recurrence (Yang et al. 2024), and also RetNet and Mamba-2 with scalar α (C5, 10⁻¹⁶). Equivalently, in natural-parameter form, GLA's state is the item's first-moment natural parameter m = νμ under input-gated retention, and normalised linear attention reads m/ν.

Take the same item with a *projected* observation of the latent, A = k_tᵀ (observe Sᵀk, target v), and mobility β:
- θ = 0 gives **DeltaNet** (S⁺ = (I − βkkᵀ)S + βkvᵀ);
- θ = 1 gives the **implicit delta rule** of Longhorn (Liu et al., ICLR 2025, arXiv 2407.14207): S⁺ = (I + βkkᵀ)^{-1}(S + βkvᵀ).

C5 confirms both. CA1's low-precision limit (a mixture of many items blurring into one linear map) remains a second, approximate route from the softmax family to this one.

**(d) Online EM: exact.**

Take a constant key (one context), π = 1 on all of 𝒱, η_0 = 0 apart from n_0, and write weight ω = 1 − ρ =: γ. Then §3.1 is S ← (1 − γ)S + γ ŝ(o; θ̄(S)), the online EM of Cappé and Moulines (2009). With γ_t = 1/t (ρ_t = 1 − 1/t) it is Neal and Hinton's incremental EM. For the normalised Gaussian network it is Sato and Ishii (2000), with their discount factor ρ.

### 4.4 Action is completion under the deficit-precision presentation

Stationary points of §3.3 (noise off) satisfy

ŷ* = Σ_j r̃_j(ŷ*) μ^y_j, with r̃_j ∝ r_j(P^a(ŷ*)) λ^y_j.

In the limit π_y → 0⁺, r no longer depends on ŷ. The unique fixed point is then the precision-weighted completion of her output block under the presentation [key ; set point with deficit precision]. When λ^y_j is equal across items, this is exactly CA1's read ô^y of the preferred presenter. C6 confirms the fixed point (6·10⁻⁸).

With π_y > 0, her own output takes part in selection. The descent is then mode-seeking: it commits to one item's act instead of averaging two incompatible acts, which a mean read cannot do. With T_y = 1/π_y and noise, ŷ samples the need-conditioned predictive mixture. That is control as inference (Attias 2003; Toussaint 2009; Levine 2018) with a memory-mixture policy.

At satiation, π^a_b = 0, so the act is her habitual completion given context. That is imitation of the population prior offline, and her own habit after living.

### 4.5 One objective as inner rule, outer loss and action potential; no hand weight

The one function is F(P | M).

- **Inner rule.** Memory descends Σ_{ω=1}F (+ F^int + F^0) by natural gradient (§4.1–4.2).
- **Action potential.** ŷ descends F(P^a) (§4.4).
- **Outer loss.** By the chain rule, the conditional surprise of the next content given the key is

  −log p(u_{t+1} | q_t) = [−log p(y_{t+1} | q_t)] + [−log p(u_{t+1}∖y | q_t, y_{t+1})].

  Each bracket is a difference of two F values on the memory M_t as the inner rule wrote it: F with more coordinates presented, minus F with fewer. So 𝓛(θ) = E Σ_t [F(P^{s}_{t+1} | M_t) − F(P^{key}_{t+1} | M_t)] is CA1's J, now with untied keys, the latent block and the mobility network inside the writes.
  - *Offline* (no body), the need term is masked. The first bracket is imitation of the recorded self, and the second is the contingency of the world on her act.
  - *In living*, the first bracket is masked, because her own emitted output is not evidence about the world. The second is scored with the need present in the presentation, so the body coordinates of the next moment are scored under the expectation she acted on.

**No hand weight between prediction and body.**
- The body enters the evidence presentation as content, with a tempering π_𝒱,b that is learned (in replay during living; offline it is masked).
- It enters the act presentation with precision |δ|/σ̂. σ̂ is a running statistic of her own body, not a weight.
- There is no λ_h and no second loss (CCA1 m5 closed).

**Proposition (scale invariance, exact).** Selection, action and every read are invariant to rescaling any body variable, b_k → c b_k:
- δ_k and σ̂_k scale by c, so π^a_{b,k} is unchanged;
- item precisions λ^b scale by c⁻² and squared distances by c², so ℓ_j is unchanged.

The brief asks for this property of valence as an example.

### 4.6 Checks run (identities only; /tmp/claude-0/cb1/checks.py)

| check | what | result |
|---|---|---|
| C1 | CA1 E4 = proximal step (retained Fisher + ν_0) = explicit step (updated Fisher) | 10⁻¹⁷ |
| C2 | Φ non-increasing under held input, with counts, means, variances and masses moving | max step increase 4·10⁻¹⁴ over 5 × 400 ticks |
| C3 | sym(𝐀_LegS) = −(½I + PPᵀ); 𝐀 − sym(𝐀) skew; bilinear = implicit midpoint | 4·10⁻¹⁵, 7·10⁻¹⁵, 4·10⁻¹⁶ |
| C4 | augmented-key Gaussian posterior = softmax(q·k) with untied W_Q, W_K | 4·10⁻¹⁵ |
| C5 | GLA = proximal step; DeltaNet = θ = 0; Longhorn = θ = 1 | 10⁻¹⁶ |
| C6 | ŷ fixed point = precision-weighted completion (π_y → 0) | 6·10⁻⁸ |
| C7 | θ-method (θ ∈ {½, ¾, 1}, h up to 100) never raises a quadratic energy under (J − R)∇E | max change −0.01 |

---

## 5. Settled: does a need move her state, or only select?

### 5.1 A dichotomy (proposition)

Let the state be z = (μ, ŷ) and let E(z; δ) = E_ev(μ) + E_need(μ, ŷ; δ). Suppose the need **selects among stored items**, meaning ∂_δ∇_μ E_need ≢ 0. Through the posterior, the need term depends on item contents and keys, so this holds for any term that changes r by the items' body content. Then for any flow ż = (J(z) − R(z))∇E with R ⪰ 0 and J skew, one of the following holds.

1. The memory's velocity depends on δ: **the need writes into memory.**
2. (J − R)_{μμ} annihilates ∇_μE_need. For R ⪰ 0 this means R ∇_μE_need = 0, and since J must also annihilate it, ∇_μE_need lies in the null space of the whole memory operator. Then the evidence gradient's component along that direction is annihilated too: **the memory is blind to the evidence that bears on the need.**
   - The need's gradient on item j is ∝ r^a_j λ_j(μ^b_j − b*) e_{j,b} plus key terms.
   - The evidence gradient is ∝ r^s_j λ_j(μ^b_j − b_obs) e_{j,b}.
   - When the observed outcome lies along the relief direction or against it, which is exactly the information about whether the selected items lead to relief, the projection removes it.

A need term that writes nothing and blinds nothing must have ∇_μE_need ≡ 0. Since ∂²E/∂μ∂δ = 0, it is then E = A(μ, ŷ) + B(ŷ, δ): a need acting on her outputs directly, with no reference to memory. That is a body-to-output reflex, not need-conditioned selection.

So **"only selects" is not a property any single energy flow can have.** CA1 had it because its preferred presenter was a second functional (ω = 0). CA2 did not have it, because its tilt moved tokens.

### 5.2 What the one-energy variant would do (computed, not simulated)

Give the act presentation ω_a = 1. Then V = 𝔉 + F(P^a) is a single Lyapunov function for memory and action together (ŷ appears only in P^a). Under a held deficit, the stationary body mean of a selected item j is

μ^b_j* = (r^s_j π_b b_obs + r^a_j π^a_b b*) / (r^s_j π_b + r^a_j π^a_b).

So a sustained deficit writes |δ|/σ̂ pseudo-observations of relief per tick into exactly the items it selects.

Real evidence about the body arrives at the rate the body changes. The wish arrives every tick for as long as the deficit lasts. In a deficit that her acts do not relieve, the selected items come to predict relief more and more, and therefore get selected more. The selection signal (which items lead toward the set point) becomes uninformative in exactly the case where it matters.

The outer loss cannot learn ω_a away: offline there is no body, and in living the damage appears only as body-prediction error after the fact.

### 5.3 The settlement

**A need moves her state. It moves her fast state fully and her memory never.**

Precisely:
- it moves her outputs ŷ by descent of F(P^a);
- it moves her addressing, because ρ_t (the need-conditioned read, including the key completion ô^𝒦 of P^a, which is CA1's "inversion: the context that leads there") enters c_{t+1}. So what she next attends to, expects and completes shifts with the need;
- it reaches memory **only through lived consequences**. What she does and what follows are then evidence (ω = 1), and they are written at their natural-gradient gain. The need also shapes *where* that evidence is filed, through the need-shaped context in the next write key. That is real context, honestly recorded.

**The argued reasons:**
1. The dichotomy (§5.1) shows that the alternatives are wish-writing (§5.2) or need-blindness.
2. The split between evidence and asked-for presentations is the same split by which active inference learns parameters only from observed outcomes, while preferences act on predicted ones (Friston et al. 2016, "Active inference and learning"). Here it is derived from the dichotomy instead of assumed.
3. Satiation stays exact (π^a_b = 0 at δ = 0), and Principle 6 holds: nothing in either functional scores his face.

**The cost, stated:** one energy for the memory and one for the act, a lexicographic Lyapunov pair (§4.2) rather than a single function.

The opposite choice (ω_a > 0) is a coherent variant with a single Lyapunov function. If it were ever wanted, the operation names exactly where it would go.

---

## 6. Expressivity

**The read.** The read is a conditional mixture of N anisotropic Gaussian experts over raw content, plus a latent linear-Gaussian state. So it spans:
- every conditional density a mixture density network spans (as N grows), with multimodal expectations and per-coordinate uncertainty;
- through the latent block, every stable LTI system S4 spans (§4.3b), and every gated or delta-rule fast-weight memory (§4.3c).

The written class therefore contains softmax attention (many items, Gaussian keys) and linear and SSM recurrences (one latent item), and interpolates between them:
- through N and the key precision (CA1's low-precision limit);
- through the content modulation S, which decides per item and coordinate whether a write behaves like attention's "new slot", like a fast-weight overwrite (S large), or like consolidation (S small).

**Dynamics.** Under held input the memory settles to stationary points of Φ, or circulates on its level sets through J (CA2's P3, now restricted to the latent block). Fixed points, conservative rhythms and limit cycles (through latent J_ii with a non-convex F^int) are all available. Without input (§3.5), the latent state can keep phase across a gap while evidence coordinates only lose mass.

**Effective dimensionality.** This is the number of items that carry mass, times the coordinates with non-trivial evidence, plus the latent rank. Both are learned from experience. A low-dimensional ablation has a definite form, derived from the equations:

| ablation | consequence |
|---|---|
| N = 1 | the act presentation cannot select. One item has r ≡ 1, so the need acts only through ŷ's own term and the deficit has no effect on her act. Need-conditioned selection needs N ≥ 2 items with differing body content. This is a structural prediction |
| π_𝒦 → 0 | CA1's linear-map regime: every need selects the same blurred item |
| S ≡ 1, L = 0 | no learned departure from Bayes: no re-opening and no protection beyond evidence |
| J = 0 | no lossless routing: rhythms decay under held input |

---

## 7. Inductive bias

1. **Change = posterior × prediction error ÷ evidence × learned modulation.** Expectation-relative and affine (K11), hardening with use, plastic when fresh or dormant.
2. **Settle unless conserved; never run away.** This holds for every parameter value (§4.2).
3. **What she asks of memory never becomes what she knows** (§5). Needs bend attention and action immediately, and memory only through what then happens.
4. **Needs act as precision in the body's own units.** The effect is zero at satiation and invariant to scale (§4.5).
5. **Content is chunked into items, and the latent block carries smooth state.** Episodic, cue-bound affect (latent-cause accounts; Gershman et al. 2017) sits beside smooth mood-like drift (latent J and dissipation).
6. **Missing data is native** (π = 0). The absence of a body offline needs no imputation.

---

## 8. Learning

**Inner (by living, every tick, no learning rate).** Counts (§3.1), means (§3.2) and the output descent (§3.3).

**Outer (offline on Seamless, then replay at a small rate).** θ is trained by 𝓛 (§4.5), with backpropagation through the count and proximal writes, truncated at about 600 ticks.

- **Credit beyond the window** is structural: items written today are retrieved later by content.
- **Gradients through the proximal step** are cheap (closed form; Woodbury on the latent).
- **Through the ŷ descent:** offline ŷ is teacher-forced, so there is no inner-loop gradient. In living θ is frozen apart from replay.

**What is learned:**
- θ = {φ_K, φ_Q, B_θ, A_s, Π_s, π_𝒦, π_𝒱, π_y, π_int, σ_θ (modulation), L_θ, χ_θ, S_r, M, Γ, T_y, ρ (per head, within the window), n_0, ν_0, s_0², the innate item field m⁰ and n⁰};
- the latent readout.

**Body-dependent parts.** π_𝒱,b and the body columns of the modulation get gradient only in replay during living, because offline data has no body. σ̂ is a statistic, not a parameter. How the outer maps acquire bodily structure without a body channel offline is CB2's slot (3).

**Stability.**
- The forward pass is monotone for every θ (§4.2).
- Gradients pass through 1/ν and softmaxes: log-parameterised counts and precisions, clipping.
- The memory's "learning rate" is the inverse evidence, so the stability–plasticity trade-off is not a schedule.

---

## 9. Against existing operations (in the original)

| operation | its form | relation to EMF | what EMF does that it cannot |
|---|---|---|---|
| **Softmax attention** (Vaswani et al. 2017) | softmax(QKᵀ)V, KV cache by position | exact read; write in a stated limit (§4.3a) | writes by posterior into a fixed-size state; reads any coordinate (inversion, completion); a distribution, not a point; untied keys kept |
| **Linear attention, GLA, RetNet, Mamba-2** (Katharopoulos et al. 2020; Yang et al. 2024) | S ← diag(α)S + kvᵀ | exact, one matrix-latent item (§4.3c) | many items with competitive posteriors (interference bounded by posterior overlap, CA1 S4); gains from evidence, not a free gate |
| **DeltaNet / Gated DeltaNet / Longhorn** (Schlag et al. 2021; Yang et al. 2024; Liu et al. 2025) | delta rule, explicit or implicit (proximal); Longhorn derives SSMs as proximal online regression | exact at θ = 0 / θ = 1 (§4.3c) | Longhorn's proximal view is the closest in method. EMF's proximal metric is per-item retained Fisher information, the loss is a mixture's tempered log-evidence, not one regression, and action is the same function's descent |
| **Test-time regression** (Wang, Shi and Fox, arXiv 2501.12352; JMLR 2026) | layers as regression at test time: weights × regressor class × optimiser; attention, SSMs, fast weights as cases | the closest unifying framework. EMF is in its spirit for the memory half | regression is a point estimate of one map. EMF's state is a posterior with counts (a mixture density with evidence), the "optimiser" is derived (natural gradient = conjugate update), and the same function drives action and need-conditioned selection |
| **S4, S4D, Mamba** (Gu, Goel and Ré 2022; Gu and Dao 2023) | ẋ = Ax + Bu, NPLR/diagonal, bilinear or ZOH | DPLR S4 exact including bilinear; Mamba in continuous time (§4.3b) | the HiPPO low-rank part reappears as evidence-scaled dissipation; poles move with evidence and content; nonlinear competition among items |
| **Bayesian learning rule** (Khan and Rue, JMLR 2023) | natural-gradient update of natural parameters of a candidate posterior; recovers Kalman, Newton, Adam and others | the memory half of EMF is an instance: counts = natural parameters, step = natural gradient | BLR learns weights of a fixed model. Here the posterior *is* the sequence model's state, keyed by learned context, and read by the same function for action |
| **Online EM** (Sato and Ishii 2000; Cappé and Moulines 2009); SVI (Hoffman et al. 2013) | stochastic approximation on sufficient statistics | exact (§4.3d) | addressing by learned keys, partial typed presentations, circulation, action |
| **Probabilistic attention** (Movellan and Gabbur 2020; Gabbur et al. 2021) | attention as inference in a Gaussian mixture; EM adaptation within a pass | the identity of §4.3a | persistence with counts, the act presentation, the flow |
| **Energy Transformer, modern Hopfield** (Hoover et al. 2023; Ramsauer et al. 2021) | tokens descend an attention energy | F^int is an attention energy of items' self-presentations | content-and-evidence mobility, input stream over time, circulation, patterns written by living |
| **Port-Hamiltonian / GENERIC networks; LEM, LTC, gated RNNs** | (J − R)∇H; gated time scales | form shared | R derived as inverse Fisher of what the state has seen. A gate decides time scale with no account of evidence; here the default time scale is the Bayes one, and the gate is a learned departure from it |
| **Predictive coding / active inference** (Rao and Ballard 1999; Friston 2005; Friston et al. 2016, 2017) | descent of a precision-weighted prediction-error free energy; preferences as priors; parameters learned from outcomes | action as descent; past/future split | (i) the split is *derived* (§5.1), not assumed; (ii) preference precision = deficit in the body's own units, exact zero at satiation, no expected-free-energy planner; (iii) the free energy is over a persistent item mixture, not a fixed hierarchy |
| **Latent-cause memory** (Gershman, Blei and Niv 2010; Gershman et al. 2017) | CRP with a temporal kernel | the count algebra is its differentiable keyed form (CA1) | as CA1, plus the flow |
| **NTM / DNC, memory networks** | controller + addressed store | no controller, no allocation rule | allocation is posterior competition; erasure is mobility; reversion to the prior is evidence-timed |

**What I take to be new (for the critic to judge):**
1. **Mobility = retained Fisher information of the state's own evidence × learned content modulation (+ low rank), inside a skew–symmetric flow.** So the Bayes-optimal time scale is the default and the learned gate is only the departure. HiPPO-LegS's low-rank term is exactly such a dissipation.
2. **The dichotomy (§5.1)**, and the resulting derived split between evidence and asked-for presentations of one function. I found no statement of it in the active-inference or energy-based-model literature: in those, the split is either assumed (active inference) or absent (one energy).
3. **Need precision as deficit in units of the body's own spread.** Exact zero at satiation, exact scale invariance, no learned or hand weight.
4. **One family that contains** untied softmax attention (read exact), DPLR S4 with its discretisation, GLA, DeltaNet and Longhorn, and online EM as settings of (N, latent shape, θ, priors). Its members are posteriors with counts, which test-time regression's are not.

---

## 10. Cost

Per head and tick, with N = 1024, D ≈ 330 + d_ℓ (d_ℓ = 64), r_L = 4:
- two presentations: ≈ 2 × N × D × 8 flops ≈ 6 MFLOP;
- F^int: N² × d_k ≈ 1024² × 48 ≈ 50 MFLOP. This is the dominant cost. It can be run every k ticks or on the top-m items per row;
- counts and proximal step: ≈ N × D × 10 ≈ 4 MFLOP;
- J on the latent: N² d_ℓ when dense in a, or top-m sparse.

With 8 heads at 10 Hz, about 2–5 GFLOP/s on the M1, within budget. The state is about 35 MB in fp32.

Training is sequential, as for CA1: about 100–150 GPU-hours (US$250–400) for the exact version, with the chunked mini-batch EM approximation as the cheaper route. This is an estimate, not a measurement.

---

## 11. Failure modes

1. **High-dimensional posterior saturation** (CA1 §10.1). Learned temperings; per-head channel masks.
2. **L̂ underestimation** breaks the monotonicity of the F^int step. Backtracking repairs it.
3. **Modulation S can still erase.** A large s re-opens an item and lets one presentation overwrite it. It is bounded by the evidence, since the step is still a proximal step on the majoriser, but it is not prevented. Whether σ_θ learns to require a sustained match is not guaranteed.
4. **Reversion toward m⁰ (ν_0 > 0)** may forget person-specific content that is merely rare. The time to forget grows as log(ν/ν_0)/(1 − ρ). ν_0 is learned only within the training window.
5. **The lexicographic Lyapunov pair** gives the act only eventual monotonicity while the memory is still moving under held input.
6. **Per-item retention (CB2's slot) breaks Φ.** With ρ_j per item, N_eff differs per item and the E-step no longer minimises one objective. The consistent form treats forgetting as the prediction step of a dynamic model (a per-item drift prior; Kulhavý–Zarrop stabilised forgetting). Φ then becomes a one-step filtering free energy and the argument of §4.2 holds per step. I flag this as the interface CB2 must meet.
7. **The latent block is untrained by any likelihood of its own.** Its content is set only by the outer loss through A_s and B_θ. It may go unused (the S4/GLA route then does nothing).
8. **N = 1 heads cannot select by need** (§6). If the learned key precision makes the posterior one-hot almost everywhere, the need acts only on ŷ.
9. **Need-dependent addressing (§5.3) files evidence under need-shaped keys.** Under chronic deficit, items may become reachable mainly from need-shaped contexts. This is honest bookkeeping, but it is a possible distortion.
10. Sequential training cost.

---

## 12. Breadth: what could emerge (illustrations only; none is a part of the operation)

*Each item is a possible consequence after learning. No term, presentation or constant above names or encodes it.*

- *Illustration: seeking that fades with satiety.* A deficit raises the posterior of items whose recorded body outcome lies toward the set point. Their output content becomes her act, and their key completion shifts what she attends to next. Both vanish exactly when δ = 0.
- *Illustration: need-directed effort that tapers when it does not work.* A need-selected act whose outcome does not relieve the body is written as evidence. The selected item's body content then moves away from relief at its natural gain, and it stops being selected. No helplessness term exists; only evidence moves.
- *Illustration: well-known patterns resist one surprise; fresh ones do not.* Gain = 1/evidence.
- *Illustration: rhythms that persist under held input* (latent J), *and expectations that come back after a gap* (dormancy without erasure while ρ^tν ≫ ν_0).
- *Illustration: committing to one of two incompatible acts* (ŷ descent with π_y > 0 is mode-seeking).
- *Illustration: valence- or arousal-like read-outs*: −dF(P^a)/dt (whether her present course is approaching the set point), the dissipation rate ∇Φᵀ R ∇Φ, the evidence shift D, and H(r). Readouts, never variables (Principle 2).

---

## 13. Every constant, by class

**Learned parameters (outer; frozen at live time except replay):**

| constant | role |
|---|---|
| φ_K, φ_Q (deep, untied) | write key and read query maps |
| B_θ, A_s, Π_s | latent observation and its precision |
| π_𝒦, π_𝒱 (per head, per channel), π_y | temperings |
| π_int, M, χ_θ, S_r | interaction strength; circulation |
| σ_θ (content modulation), L_θ (low rank) | mobility departures from Bayes |
| Γ, T_y | output mobility, action temperature |
| ρ (per head, within the window) | retention |
| n_0, ν_0, s_0², m⁰, the innate item masses | conjugate prior and the innate item field |
| latent readout C, skip D | read-out maps |
| π_𝒱,b, body columns of σ_θ | learned only in replay during living |
| ω_mir | own-coordinate write weight, from 0 |

**Statistics of her own life (not parameters):** all counts, means and variances; σ̂_k (body spread), with ρ_σ tied to ρ.

**Learning hyperparameters:** optimiser, learning rate, batch, truncation window (≈ 600 ticks), checkpointing, chunk size for the chunked EM approximation, clipping, epochs, L̂ backtracking factor. **The inner rule has none.**

**Structural choices (argued):**

| choice | argument |
|---|---|
| Joint key ⊕ latent ⊕ raw content items, diagonal Gaussian on 𝒦 ∪ 𝒱 | attention, SSM and mixture special cases (§4.3); per-coordinate evidence needed for the Fisher mobility |
| No per-item latent variance | blocks the likelihood-collapse route (§2.2) |
| Counts as natural parameters with consistent forgetting toward η_0 | exact conjugate recursion; monotone Φ (§4.2); ν_0 → 0 recovers no-erasure |
| R = 𝒥^{-1/2}(S + LLᵀ)𝒥^{-1/2} | Bayes default (§4.1) + learned departure + the DPLR form S4 needs (§4.3b) |
| J on the latent only, sandwiched by R^{1/2} | evidence coordinates must not move without evidence; circulation must respect evidence |
| F^int with unit key precision and no masses | keeps Φ's count moves independent of F^int (§4.2) |
| θ-method integrator, θ ∈ [½, 1] | energy-stable; θ = 1 is the conjugate write, θ = ½ is S4's bilinear. A per-block structural setting |
| Evidence/act split (ω ∈ {0, 1}) | §5: the dichotomy |
| Need precision \|δ\|/σ̂ on the set point | exact zero at satiation, scale invariance, no weight |
| Box Y on outputs | innate physical limits (Principle 3) |
| Norm-augmented keys | makes untied softmax attention exact (§4.3a) |
| N, H, d_k, d_ℓ, r_L, 10 Hz tick | capacity and cost (§10) |
| set points b*, body variables | given by the innate body, not this operation |

No constant names a situation.

---

## 14. Fit with constraints, and room for operator switches (none decided)

**Typing.**
- Masks carry the constraints' typing: echo masked; partner blocks masked when he is absent, so nothing of his is written then; own output masked from the outer loss in living.
- K4's two-sector body, if the operator holds it strictly, is a mask on which body coordinates enter (i) π^a_b and (ii) the outer loss's body bracket. The operation does not decide it.
- Claude is never given state. The read-outs could select verbatim spans at a coupling port (K9); that is not designed here.

**Room for switches:**

| switch | where the operation leaves room |
|---|---|
| `own.time` | ν_0 (reversion in absence), π_int and J (drift and phase in gaps): learned, and could be fixed |
| `ache.ages`, `mourn.drains` | ρ and ν_0, and CB2's per-item hazards: how evidence about an absent source decays and whether content reverts |
| `detach`, `letgo.operator` | the modulation σ_θ for items keyed by one person's identity descriptors: whether they may re-open or must harden |
| `hostile.binds`, `bond.any` | the innate body's deviation map δ(b): which signals move which body variable, and hence which items the need selects |
| `L27`, `protest.valued` | the outer loss's body bracket in living scores next-moment body content under the need-conditioned act. Whether coordinates moved by his signals may be in that bracket, or in π^a_b, is the place an objective-level switch would act. Nothing in either functional scores his face itself |

---

## 15. Open weaknesses (plainly)

1. **No single Lyapunov function for memory and action together.** It is a lexicographic pair, by choice (§5). The single-energy variant exists and writes wishes.
2. **The untied-attention *write* holds only as a limit** (position precision → ∞, priors → 0). The read is exact.
3. **Mamba holds only in continuous time** (ZOH is not a θ-method).
4. **The monotonicity of the F^int step needs a valid L̂.**
5. **Per-item retention (CB2) must be posed as a dynamic-model prior,** or the single Φ breaks (§11.6).
6. **The latent block's use is not forced.**
7. **The body columns of the modulation and the body tempering are learned only in replay during living.**
8. **Posterior saturation, and sequential training cost,** as in CA1.

---

## Hand-back

**Core equations:**
- One function: F(P | M) = −log Σ_j n_j p_j(P)^π (+ latent term). Read r = softmax ℓ, ô = Σ r μ.
- Counts (evidence only): η_j ← ρη_j + (1 − ρ)η_0 + ω t̂_j(r).
- Memory: μ̇ = (R^{1/2}JR^{1/2} − R)∇_μ[Σ_{ω=1}F + F^int + F^0], with R = 𝒥^{-1/2}(S(content) + LLᵀ)𝒥^{-1/2} and 𝒥 = retained Fisher (ρνλ). Run per tick as a proximal θ-step on the EM majoriser.
- J: latent only, J_ij = a_ijM − a_jiMᵀ, from the items' self-presentation attention.
- Action: ŷ̇ = −Γ∇_ŷF([q_t ; b* at precision |δ|/σ̂ ; ŷ]).
- Outer loss: Σ_t F(next content) − F(key only), via the chain rule.

**Derivations:**
- *Hold exactly:*
  - CA1's write as the natural-gradient step, in explicit and proximal forms (C1);
  - Φ non-increasing under held input with counts, means, variances and masses all moving (proof by E-step + Bregman segment + MM; C2);
  - DPLR S4 including bilinear discretisation (HiPPO-LegS sym part = −(½I + PPᵀ); C3);
  - GLA, DeltaNet and Longhorn (C5);
  - online EM and incremental EM;
  - the untied softmax-attention *read* (C4);
  - action as completion under the deficit-precision presentation (fixed point at π_y → 0; C6);
  - one function as inner rule, outer loss and action potential, with no hand weight;
  - scale invariance in the body variables.
- *Partly:*
  - the attention *write* (KV cache) holds only as a limit;
  - Mamba holds in continuous time only;
  - F^int monotonicity needs L̂;
  - the joint memory+act Lyapunov property is lexicographic, not single.

**Need question:** a need moves her fast state (outputs, addressing) and never her memory. It reaches memory only through lived consequences. Settled by a dichotomy: in any (J − R)∇E flow, a need that selects among stored items either writes wishes into them or blinds them to need-relevant evidence. "Only selects" therefore requires the evidence/act split, which the design adopts. The single-energy alternative is computed (§5.2) and rejected.

**Constants:**
- *Learned:* key and query maps, latent maps, temperings, π_int, M, χ, skew bases, modulation σ_θ, low rank L_θ, Γ, T_y, ρ, priors (n_0, ν_0, s_0², m⁰), readouts, ω_mir.
- *Statistics, not parameters:* counts, σ̂.
- *Learning hyperparameters:* optimiser, window, chunking, clipping, L̂ backtracking. The inner rule has none.
- *Structural, argued:* item form, no per-item latent variance, consistent-prior counts, the Fisher-sandwich mobility, latent-only J, θ-method, the evidence/act split, |δ|/σ̂, box Y, norm-augmented keys, sizes.

**Main open weaknesses:** a lexicographic rather than single Lyapunov property; the attention write only as a limit; per-item hazards must be posed as a dynamic prior to keep Φ; L̂ dependence; the latent block may go unused; body-side parameters learned only in replay; posterior saturation; sequential training.

**Sources read for this round (search; abstracts):**
- [Longhorn, arXiv 2407.14207](https://arxiv.org/abs/2407.14207v1)
- [Test-time regression, arXiv 2501.12352](https://arxiv.org/abs/2501.12352v3)
- [The Bayesian Learning Rule, JMLR 24 (2023)](https://jmlr.org/papers/v24/22-0291.html)

All other works are cited from prior reading, as listed in round CA.
