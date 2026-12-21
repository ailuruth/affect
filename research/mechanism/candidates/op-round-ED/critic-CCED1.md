# Critic CCED1, round ED: mathematics and depth

Critic CCED1, 2026-12-21. This review covers ED1–ED6 against 00-brief.md (ED), the operator decision of 2026-12-21 (at most three equations; learned, not derived; trained end to end on Seamless Interaction), Report 128, the EC designs and the three EC critiques.

**My angle:**
- I re-derive each equation.
- I check the claimed identities and nestings.
- I compare expressivity with attention, SSMs, linear attention and fast weights, gated cells, memory networks, point processes and Kalman/Bayesian fast weights, reading the primary sources where a claim turns on them.

**Private checks** are in /tmp/claude-0/CCED1/ (adf.py). They are not evidence. Each one only confirms algebra that the text below derives. The one check run here is: assumed-density filtering under a recurring spread key, against the exact posterior (ED1-C, ED2, ED3).

**Counting convention (CCEB1's, kept by CCEC1):**
- One linear map followed by one named primitive is a projection.
- A stated MLP, convolution, quadrature or ring buffer is a primitive.
- A recurrence, or a selection that changes state, is an equation.
- A line that assigns two stored state variables counts twice.
- An underbraced or comma-named sub-expression that is not stored is accepted (EC2's M̄, EC6's Λ̄).

**Primary sources read for this review** (§10):
- Gated Slot Attention (eq. 6).
- The VB Student-t filter, in the Särkkä-group form that Agamennoni et al. 2012 also derive (eqs. 2–4 and Algorithm 1).

The other sources, as read by CCEC1 and the designers, were checked where a claim turns on them.

---

## Summary

| | Count (first check) | Against its EC parent | Serious | Minor | Out? |
|---|---|---|---|---|---|
| **ED1** one map code base | **3 per setting, strict** (M, S or Λ, read) | **State lines the same length as EC1 and EC6** (1S 44 against 43; 2S and 2C identical; 1C equal). The read is longer (61 against 51 in EC1; 61 against 20 in EC6), because the harness head and a shared spread term are written out. **About 10 % longer overall than EC1** | 1 | 4 | no |
| **ED2** certainty that counts confirmations | **3, at the edge** (comma clauses Λ̄, M̄ still sit in line (1), underbraced) | **Lines about 2 % shorter than EC6** (137 against 140). The where-list is about 25 % longer (Student-t, φ, per-slot surprise, r_min) | 2 | 3 | no |
| **ED3** store and map with certainty (J-C) | **3** (read with two moments; M; Λ). M̄ and Λ̄ are "where" sub-expressions | **About 20 % longer than EC2** (260 against 217 symbols) and about 5 % shorter than EC6. It is half the length of its two parents written side by side | 2 | 3 | no |
| **ED4** two-seat SSM made error-correcting | **3** (e, z, M; gates as comma clauses, as in EC3) | **About 10 % longer than EC3** in one consistent convention (385 against 350) | 1 | 3 | no |
| **ED5** event-time state relaxing to a lived map (J-M) | **3** (flow, fast jump, map jump; C̄ named after a comma) | **About 12 % longer than EC4** (218 against 195), all of it in line (3) | 1 | 3 | no |
| **ED6** two towers, selective correcting memory | **3 per layer** (o, M, F), stacked as attention is stacked | **About 5 % longer than EC5**, all in the where-list. The lines are about equal | 1 | 3 | no |

- **No design is out.** Every serious objection has a repair that adds no line. None makes a design longer than three equations.
- **Most promising: ED1.** It is one code base at equal state for "size decides", "certainty decides" and "time decides". Every identity in it re-derives. Its one serious defect is a missing factor that ED2 already supplies.
- **Boldest: ED3.** Replay raises certainty after the fact, in three lines. With the repair in ED3-S1 below, its certainty is consistent with its mean.
- **New findings in this review** (each derived below; the first was checked privately):
  1. **Under a recurring spread key, every diagonal certainty (ED1-C, ED2's moment-matched line, ED3) drifts from the exact posterior in two directions.** The certainty of each slot becomes overconfident, approaching the mean-field rate (125 against an exact 1.33 after 2,000 touches). The read *along the same key* becomes underconfident by the key's participation ratio, about 4 at a 4-slot key. Moment matching fixes the first touches only.
  2. **ED3's pooled mean step and its exact-diagonal certainty are inconsistent** for writers with different addresses. One line repairs it, and the repair turns ED3's certainty line into ED2's moment-matched line with a scalar gain. That is a join.
  3. **ED4's default write, ED6's default write and NTM's erase–add with the add tied to the erase are the same per-slot convex write.** In GSA's terms (eq. 6) it is a coupled-gate slot update whose gate is the key. It is hull-bounded, and it cannot superpose. That gives the whole map family a fourth "write form" arm.
  4. **The Student-t weight that ED1, ED2 and ED3 call "one VB iteration from the prior" is not that.** The VB weight is (ν + d)/(ν + E_q[(y − kᵀx)²]/R), taken over the *posterior* and including its variance (Algorithm 1, lines 12–14). The designs use the score weight of the marginal Student-t predictive. This is a naming correction, and the predictive form is arguably the better choice.
- **Layout consistency:** ED2 and ED3 do **not** use ED1's fixed layout. Both use F = 68 (P = 952 or 1,360, not 910). ED2 uses EC1's late-half bins. Both write two closings separately rather than pooled. ED3 recomputes keys from the stream rather than from stored logits. Each is repairable by a flag. Until those flags are set, the S-against-C comparison is not at equal state (ED2-S1, ED3-S2).
- **For the home desktop:** (1) the ED1 code base, with ED2's certainty defaults inside setting C; (2) ED3 with the S1 repair and its store-only arm; (3) ED4 as the vector-family entrant. About 70–80 GPU-hours (§8).

---

## ED1: one map code base, implement-ready

### Count, and longer or shorter

**Three per setting, strict.**
- (1S), (2S) and (3) assign M, S and the read. (1C), (2C) and (3) assign M, Λ and the read.
- M̄, U and Λ̄ are underbraced and not stored. The 2 × 2 solve is one Kalman step with two simultaneous observations.
- γ, σ, χ, α and ρ are entries of closed-form exponentials, in Mamba's Ā place.
- EC6's comma clauses are gone: Λ̄ is inside M̄'s fraction.
- **Against the parents:**
  - the state lines are the same length;
  - the read is longer, because it carries a state-spread term that is zero in S and the harness head written out (H1 path, VIB, D_θ).
  - The growth is presentation, not mechanism. It is the same growth that CCEC1 accepted for EC1 against EB3.

### Strongest form

One code base, two settings at equal state (two P × K matrices). Gated DeltaNet sits inside both.

**What I re-derived:**
- **(1S) with (2S) is EC1 exactly,** with K̂ = K/‖k‖∞ on the outer key.
  - M̄ − W₀ = γW + (σ + χ)S, which is the exact two-rate step: W′ = γW + χS, S′ = σS.
  - The plastic-part identity W_t = γW + χS + shrink(σS + U, τ) holds.
  - σ + χ − γ = −γ(1 − e^{−Δtρ})·softplus/ρ ≤ 0, so the elastic part never outlasts the plastic part.
- **No reflection.** Per row, the error path is M̄(I − Σ_r β^r k^r k^{r⊤}/‖k^r‖∞).
  - Each term is PSD with eigenvalue ‖k‖₂²/‖k‖∞ ≤ 1 on the simplex, and Σβ ≤ 1 (seat softmax × gain ≤ 1 × Huber ≤ 1 × m ≤ 1). So every eigenvalue is in [0, 1].
  - Pooled keys are convex combinations of simplex points, so the bound holds for them too.
- **(1C) is the exact two-observation posterior mean** under a diagonal prior.
  - Push-through gives Π(I + BΠ)⁻¹ = (I + ΠB)⁻¹Π = (Π⁻¹ + B)⁻¹ when Π is invertible, with B = 𝐊Σ̄𝐊ᵀ.
  - The code (`kalman2`) solves exactly I + BΠ: A₀₁ = a₀₁π₁, as it should.
  - The forgetting step is Kulhavý–Zarrop's geometric mixture q^ρ p₀^{1−ρ}: precision ρΛ + (1 − ρ)Λ₀, mean W₀ + ρΛ(M − W₀)/Λ̄. It is right.
- **The read's spread (3).** Var(Σ_j M_pj k_j) = Σ_j k_j²/Λ_pj under the diagonal posterior.
  - Rows are independent in this model, because each row has its own observations. So pushing the row variances through G_τ and L with elementwise-squared weights is exact *given* the diagonal posterior.
- **Gaps.** In S, clip(σS) = σS on a gap, and the 2 × 2 exponential composes. In C, ρ₁ρ₂ composes. A gap is one step in both, and rates are held.
- **Nestings, exact:**
  - GDN-λ (τ = ∞, r_ζ = 0): S_t = σS(I − βk k̂ᵀ) + β(Y − W₀k)k̂ᵀ, a DeltaNet with gain β/‖k‖∞.
  - GDN-γ (τ = 0): W′ = γW + U.
  - GDN-κ (Λ ≡ Λ₀): two-seat normalised LMS. **Precision:** it is preconditioned by the per-entry Λ₀ ∈ ℝ^{P×K}, so it is a diagonally preconditioned GDN (KDN's diagonal variant with a frozen covariance), not plain GDN. State that beside the three GDN arms.
- **The pooled closing rule.** It is exact for one closing moment. The innovation of a pooled write is the lived-time-weighted mean of the individual innovations when presence is equal; only the outer key is pooled. That is right, and it is the cleanest answer to the jitter question in the round.

### Serious objection

**ED1-S1. Setting C counts a far bin's overlapping windows as independent evidence, up to ~450× per window.**
- π carries the factor ΔT_h/0.1 s, so every 100-ms step adds one full observation to every bin, including bin 6, whose window is 45 s wide.
- Consecutive moments' bin-6 windows overlap by 44.9 s of 45 s. So about w_h/Δt = 450 nearly identical observations of one stretch of future each enter as fresh evidence.
- With the initial forgetting at 1/60 s, a far-bin association touched every step reaches Λ*/Λ₀ in the hundreds within a minute. Its gain then winds down to about rΔt (ED2 §3.5, derived and correct). This is CCEC2's EC6-S1 wind-down, reintroduced through the far bins.
- **Repair (no new line; ED2's factor):** replace ΔT_h/0.1 by φ_h = min(1, ΔT_h/w_h), with w_h = e_{h+1} − e_h ED1's tiling widths.
  - Bin 0 is unchanged (w₀ = 0.1 s).
  - Setting S needs nothing: its gain rate is already initialised at 1/max(1 s, e_{h+1}).
  - Keep `evidence_clock = per frame` as an arm, so the data can show what the overcount costs.

### Minor objections

1. **The Student-t weight is unbounded as ν → 0.**
   - ED1 sets ν_g = softplus(b_ν). At ε̃ → 0 the weight is (ν + 1)/ν, so §7.1's ceiling Λ ≤ Λ₀ + 2π_max/(1 − ρ_max) is wrong: it lacks the factor (ν + 1)/ν, which is unbounded.
   - Repair: ED2's parametrisation, 1/ν = sigmoid(b_ν), so ν > 1 and the weight is < 2. Then state the ceiling with that factor.
2. **"One VB iteration" is a misnomer** (shared with ED2 and ED3).
   - The variational Student-t filter (Algorithm 1 in the Särkkä-group form; Agamennoni et al. 2012) sets λ̄ = (ν + d)/(ν + γ̄), with γ̄ = tr(D R⁻¹) and D = E_{q(x)}[(y − h(x))(y − h(x))ᵀ] over the **posterior** obtained with λ = 1. For one scalar row that is γ̄ = (δ²ω²/(b + ω)² + bω/(b + ω))/ω, with b = kᵀΣ̄k.
   - ED1 and ED2 use δ²/(b + ω), the IRLS (score) weight of the marginal Student-t predictive (Masreliez-type robust gain). The two agree as b → 0.
   - When b ≫ ω, the VB weight goes to about (ν + 1)/(ν + 1) = 1 whatever δ, while the predictive weight goes to (ν + 1)/ν. Neither discounts a new, uncertain association, which is the intent.
   - Repair: rename it "the predictive Student-t weight", and keep `t_weight = vb1` as an arm.
3. **The read's state spread is miscalibrated along a recurring spread key, in the conservative direction.**
   - Under repeated writes with one key spread over s slots, the diagonal certainty gives Λ_j ≈ nπk_j², so the read variance Σ_j k_j²/Λ_j ≈ s/(nπ). The exact posterior gives kᵀP⁻¹k ≈ 1/(nπ).
   - Private check (s = 4, π = 1, 2,000 touches): read variance 0.0020 (mean-field), 0.0020 (moment-matched), 0.0005 (exact). The read is underconfident by the participation ratio of the key.
   - The decoder can only *add* variance, so it cannot correct this.
   - Repair (a projection, no line): divide the state term of (3) by the key's participation ratio n_eff = (Σk_j²)²/Σk_j⁴. That is 1 for one-hot keys and s for an even spread. Or use a learned per-row-group scale in (0, 1]. Log PIT by key support either way.
4. **The count is at the edge in the where-list of setting C.** π contains ε̃, which is a second read of the state (δ over the state's own predictive variance), and a rational Student-t weight.
   - Under the convention these are stateless projections, so the count holds.
   - Repair: name the predictive Student-t weight as a primitive in the primitives list, as softplus is.

### Expressivity and originality

- **Against Gated DeltaNet, GLA, Mamba-2 and mLSTM:**
  - delayed per-row keys;
  - in S, a play operator per entry;
  - in C, gain and forgetting set per entry by precision.
  - No input-gated linear recurrence reproduces a transition that depends on the entry's own history.
- **Against KDN (per key channel, shared over values) and KLA (token-state filter):** per association, forgetting toward a prior, a state spread scored in the common likelihood, and two seats solved jointly.
- **Against the Mesa layer:** C's information-form arm is a diagonal Mesa layer per association.
- **Against EWC:** (2C) at Λ₀ = 0 with one-hot keys is online EWC's running Fisher per association.
- **Against memory networks:** values are what followed, so no link matrix is needed.
- **What it cannot do:** recall one moment exactly, or keep two branches within a slot (the Zoology bound).
- **Originality: high.** The new pieces are the pooled closing rule, which makes the late write exact in elapsed time under any tick, and one code base on which three answers to "what lasts" meet at equal state.

---

## ED2: certainty that counts confirmations

### Count, and longer or shorter

**Three, at the edge.**
- Line (1) still writes "Λ̄_t = …, M̄_t = …" as two assignments under one brace inside the display line. They are not stored, so they are accepted, as EC6 was.
- ED1's (1C) shows that they fit inline (M̄ contains Λ̄). Write line (1) that way.
- G is underbraced in (1) and reused in (2), as EC1 reuses U.
- **About 2 % shorter in the lines; about a quarter longer counting the where-list.** All of the additions were asked for.

### Strongest form

EC6 inside a map layout, with four changes:
- the exact marginal certainty in place of the mean-field one;
- evidence discounted by a Student-t weight on the row's normalised surprise;
- evidence counted per independent second of future (φ);
- forgetting that reads per-slot surprise explicitly (a learned Fortescue-type variable forgetting factor).

**What I re-derived:**
- **Line (2) is the exact marginal posterior precision.**
  - Σ_post,jj = Σ̄_j − Σ̄_j² 𝐤_jᵀ(𝐊Σ̄𝐊ᵀ + Π⁻¹)⁻¹𝐤_j, and G = Π(I + 𝐊Σ̄𝐊ᵀΠ)⁻¹ = (Π⁻¹ + 𝐊Σ̄𝐊ᵀ)⁻¹. So Λ_j = Λ̄_j/(1 − Σ̄_j𝐤_jᵀG𝐤_j).
  - The Schur-complement reading Λ_j = Λ̄_j + 𝐤_jᵀ(Π⁻¹ + 𝐊_{−j}Σ̄𝐊_{−j}ᵀ)⁻¹𝐤_j holds. So does the bound "never above the mean-field increment", because adding a PSD matrix to Π⁻¹ shrinks the inverse.
  - (1) and (2) together are ADF with the forward-KL projection (Opper; Minka).
- **No reflection for any n_o.**
  - With A = Σ̄^{½}𝐊ᵀ, Woodbury gives I − A(Π⁻¹ + AᵀA)⁻¹Aᵀ = (I + AΠAᵀ)⁻¹, with eigenvalues in (0, 1]. So "two closings cannot break stability" is right.
- **The closed form of g(ν, κ) = E[(ν + 1)/(ν + κz²)].**
  - It follows from ∫e^{−z²/2}/(a + z²)dz = (π/√a)e^{a/2}erfc(√(a/2)) with a = ν/κ.
  - Its limits are (ν + 1)/ν as κ → 0 and (ν + 1)√(π/(2νκ)) as κ → ∞. Both are right.
  - My own value at ν = 5, κ = 1 is 1.04, inside the stated [1, 1.31].
- **The lifetime.**
  - With Λ_t = ρΛ_{t−1} + (1 − ρ)Λ₀ and M̄ − W₀ = ρΛ_{t−1}/Λ_t·(M − W₀), the deviation telescopes to m(t) = m₀e^{−at}Λ(0)/Λ(t) = m₀ce^{−at}/(1 + (c − 1)e^{−at}).
  - The half-life is (1/a)ln(1 + c). With c = 1 + fπ₀φg/(aΛ₀) this gives t½ = (1/a)ln(2 + fπ₀φg/(aΛ₀)). **Right.**
  - It assumes one-hot keys, a constant a (but w_g·ℓ makes a depend on surprise), and κ exogenous (but ω is a context head that can absorb κ, §11.6). These are fair idealisations, and they are stated.
- **The redescending influence.** The step along the key is ∝ (ν + 1)ε/(ν + ε̃²), largest at ε̃ = √ν. So ν is a learned bound on one moment's influence on the mean. That is right, and it is a good reading.

### Serious objections

**ED2-S1. The design does not use ED1's layout, which the brief fixes.**
- ED2 uses F = 68 (with `head_xyz`) and EC1's late-half bins (b/2, b]; it quotes P = 952 or 1,360.
- ED1 fixed F = 65, the tiling edges (0, 0.1, 0.5, 1, 2, 5, 15, 60) s and P = 910. ED1's closings are pooled to one write per seat and bin; ED2 writes up to two closings separately (n_o = 4).
- So "equal state with ED1's setting S" fails until this is changed, and that equal-state comparison is the purpose of the shared code base.
- **Repair (flags, no line):**
  - adopt P = 910 and ED1's bins (φ uses w_h = e_{h+1} − e_h);
  - make ED2 *the* setting C of ED1's code: `cov_form = moment` and φ as C's defaults;
  - keep n_o = 4 as ED1's `closing = split` arm for setting C. ED1 said that arm needed a joint solve; ED2's 4 × 4 solve is that solve.
  - Nothing in ED2's three lines depends on the layout, as the designer says.

**ED2-S2. Moment matching removes overconfidence only for the first touches. Under a recurring spread key it converges to the mean-field rate, and the read along that key becomes underconfident.**
- Per step the marginals are exact. Across steps, once Σ̄_jπ ≪ 1, line (2) gives Λ̄_j/(1 − Σ̄_jk_j²π/(1 + πkᵀΣ̄k)) ≈ Λ̄_j + πk_j², which is the mean-field increment to first order.
- Private check (s = 4 slots, one key repeated, π = 1, no forgetting, 2,000 touches):

  | | Mean-field | Moment-matched | Exact |
  |---|---|---|---|
  | Slot certainty | 126 | 125 | 1.33 |
  | Read variance along the key | 0.0020 | 0.0020 | 0.0005 |

  With forgetting 0.99 per step the slot certainties are 7.2 (mean-field), 7.1 (moment-matched) and 1.3 (exact).
- So two claims hold only early in an association's life:
  - §3.2 "the overconfidence ... removed per step";
  - §4's item 5, "certainty cannot be manufactured by an encoder that spreads keys".
- In the regime where certainty matters (often-touched associations), ED2's certainty behaves like EC6's.
  - The designer notes "ADF ... drives each marginal toward 0". But the consequence, that the default line and its arm then nearly coincide, is not drawn.
- The read along the same key is miscalibrated the other way, by the participation ratio (ED1-m3).
- **Repairs (no line):**
  1. Restate the claim: per-step exactness, asymptotic equivalence with mean-field.
  2. Correct the read's state variance by n_eff (ED1-m3). That fixes the calibration that the likelihood scores.
  3. Gate the comparison of `cov_form` on key support: if the median support is ≤ 2, the arms coincide, and one full run suffices.
  4. Keep the dense-key arm. It is where the two projections differ most.

### Minor objections

1. **Naming of the Student-t weight** (ED1-m2). The text cites Agamennoni et al. and Roth et al. for "one VB iteration from the prior". The VB weight uses the posterior residual plus posterior variance over ω. Repair: rename, and keep the `vb_iters` arm defined by that formula.
2. **ω and u compete.** Through ω, a context head can learn to inflate the noise wherever futures scatter. Then κ → 1 and u is inert, as §11.6 says.
   - Repair: give ε̄² of the slot (already computed for ρ) to the ω head as well. That makes the division of labour learnable rather than confounded. Report ω against ε̄².
3. **The `clamp_min(1e-6)` on 1 − Σ̄q** is a numerical cap, stated as such. Fine. Log the share where it binds.

### Expressivity and originality

- ED2 is a robust (heavy-tailed) ADF Kalman fast weight per association.
- Against KDN (Bui et al. 2026), its covariance is per association rather than per key channel, and its evidence depends on the data.
- Against Bayesian synapses (Aitchison et al. 2021), the variance is read out as a forecast spread scored by the common likelihood.
- **Line (2)'s observed Fisher of a Student-t observation** is a precise, new reading of "importance as contribution" (SI), placed inside the forward pass.
- **Originality: high.** It should, however, live as setting C of ED1, not as a separate code.

---

## ED3: store and map with certainty (J-C)

### Count, and longer or shorter

**Three** (a read returning two moments, M and Λ).
- Line (2) still writes "where M̄ = …, Λ̄ = …". These are named sub-expressions, not stored, and accepted.
- The read returns (o, o₂) as one kernel returns a value and its normaliser.
- **About 20 % longer than EC2, about 5 % shorter than EC6.** The growth is the second moment in (1) and the Kalman gain in (2). Line (3) is much shorter than EC2's yield line.

### Strongest form

EC2's read, with exact ring episodes and map columns competing per value block, over EC6's certainty map. Late writes and learned replay enter as further observations, and replay raises certainty only as far as the map has drifted from what the episode showed.

**What I re-derived:**
- **The pooled step**, per row: M_p = M̄_p + Σ̄_p ⊙ Σ_j π_jδ_ja_j / (1 + Σ_jπ_ja_jᵀΣ̄_pa_j).
  - **Exact for one writer.**
  - **Exact for writers sharing one address:** the exact update is Σ̄a(Σπ_jδ_j)/(1 + (Σπ_j)aᵀΣ̄a).
  - **Conservative in the mean for disjoint addresses:** the shared denominator is at least each separate one.
  - **Never reflecting:** in the Σ̄-metric the error map is I − GΣπ_ju_ju_jᵀ with G = 1/(1 + tr), and λ_max(Σπuuᵀ) ≤ tr. So the eigenvalues are in [1/(1 + tr), 1].
- **The information form over-reads spread addresses by s.** With η = πYa, Λ = πa² and a = 𝟏_s/s, M = sY on the support and Ma = sY. Right, and a good reason to keep it as an arm.
- **The read's spread.** o₂ − o² is the mixture variance (the law of total variance) over episodes, with Σ̂ = 0, and columns, with Σ̂ = Σ̄. Right.
- **Replay's evidence** is w^conf·w^drift = (ν + 1)ε̃²/((ν + ε̃²)(ν_d + ε̃²)).
  - It is zero at ε̃ = 0 and largest at ε̃² = √(νν_d), where it equals (ν + 1)/(√ν + √ν_d)².
  - So replay certifies moderate drift most, neither what is already held nor what contradicts. A guard with a learned peak is a strong answer to "repeated replay inflating certainty".

### Serious objections

**ED3-S1. The pooled mean and the exact-diagonal certainty are inconsistent whenever writers with different addresses touch a row in one step, which is every step with replay on.**
- Line (3) adds the full Π(A ⊙ A), the exact posterior precision diagonal for all writers. Line (2) moves each writer's slots by π_jδ_jΣ̄a_j/D with D = 1 + Σ_iπ_ia_iᵀΣ̄a_i, less than the exact step when other writers are present.
- So after the step an association is credited with all the certainty of the evidence but has moved its mean by only part of it.
  - With one late writer and eight replays of comparable π aᵀΣ̄a ≈ 1, the mean moves about a fifth of the exact step while certainty rises fully.
  - That is certainty without content, the overconfidence the guard is meant to prevent, arising from the algebra rather than from replay.
- §3.1's claim that one-hot addresses make (2)–(3) "exactly the information form" is false whenever two writers with different one-hot addresses act in one step. It holds when at most one writer touches each row per step, or as Σπ aᵀΣ̄a → 0.
- **Repair (same length; it is ED2's line (2) with a scalar gain):**

  **(3′) Λ_t = Λ̄_t ⊘ (𝟏 − Σ̄_t ⊙ (Π_t(A_t ⊙ A_t)) ⊘ D_t)**, with D_t the denominator already formed in (2).

  - **For one writer** it is the exact moment-matched marginal: Λ̄/(1 − Σ̄πa²/(1 + πaᵀΣ̄a)). For a one-hot address that equals Λ̄ + π, which is exact.
  - **For disjoint one-hot writers** each slot's increment is π_j/(1 + Σ_{i≠j}π_iΣ̄_i). That is exactly the evidence π′_j for which the *exact* single-writer step would move the mean as far as the pooled step does (solve Σ̄π′/(1 + π′Σ̄) = Σ̄π_j/D).
  - **So certainty is credited exactly in proportion to the content moved.**
  - The mean-field line stays as the arm `cert_form = meanfield`. The stationary-point statement of §3.1 then holds with ε_k read as the effective evidence.

**ED3-S2. The design does not use ED1's layout, and its default keys break ED1's ring contract.**
- F = 68 and P = 952, not 910.
- Closings are separate writers with a late-share split, not ED1's pooled write.
- Episode keys are recomputed from the stream by φ_θ. ED1 §1.8 keeps "sparsemax keys from stored logits".
- The first two are flags: the design itself scales by 0.956 to P = 910, and ED1's `split` arm covers the closings.
- The third is a real design choice, and a good one for a store, because the keys of any episode can be recomputed at any age.
- **Repair:**
  - adopt P = 910 and ED1's pooled closing for the late writers (replays stay separate writers);
  - declare `key_source = stream` as an *addition* under ED1 §1.8, with `key_source = context` (ED1's ring, exactly) as the arm that keeps A2 identical to ED1's setting C;
  - say which is default for the store-only test of EB2's claim.

### Minor objections

1. **With replay on, Λ is no longer a posterior precision.** Replayed evidence is pseudo-evidence, which EWC forbids as double counting, as §5 says. Λ is "held evidence", and the read's state spread is no longer a posterior variance; it is calibrated only through the likelihood.
   - Repair: say so in §3.4, and report PIT separately for `replay_evidence = drift` and for β^R = 0.
2. **The read is truncated to the top 64 settled and top 64 filling episodes.** It is exact as 64 → N.
   - Repair: report on dev the mass outside the truncation and how much the read moves when the truncation is doubled.
3. **The Student-t weight's name** (ED1-m2).

### Expressivity and originality

- (1) is masked softmax attention with a Mahalanobis kernel and per-key forgetting (FoX-like). With 𝒦 = ∅ it is one layer of the whole-session Transformer with future values.
- (2)–(3) are a robust Kalman fast weight with replayed observations.
- Against complementary learning systems, MbPA, MERLIN and prioritised replay:
  - the slow learner is a state, so consolidation runs live with θ frozen;
  - replay is chosen by content;
  - replay's evidence is gated by drift.
- Against EWC, replay adds Fisher information for re-presented data under a learned guard.
- **Originality: the boldest of the round.** "A replay that restores an association's certainty only in proportion to how far it has drifted" is new as an operation, and it is three lines.

---

## ED4: the two-seat SSM made error-correcting

### Count, and longer or shorter

**Three** (e, z, M).
- Line (2) carries a and Δ as comma clauses. Line (3) carries H, Γ and η. All are gates (projections through named primitives), as accepted for EC3.
- **About 10 % longer than EC3** in one convention. The growth is W₀, the convex form and the map rows in the guess. The ρ flag left.

### Strongest form

EB5/EC3's stable two-seat damped-oscillator SSM. Two things are new:
- Its in-loop guess adds the map's bin-0 forecast, so surprise is "what neither the population nor this life's map expected".
- Its silent map of seven delayed bins to 60 s is written by a **per-entry convex** step toward lived data, relaxing to W₀.

**What I re-derived:**
- **The hull bound.** M_pj ← (1 − h)[W₀ + Γ(M − W₀)] + hV with Γ, h ∈ [0, 1] is a convex combination of the old entry, W₀ and V. So min(W₀, min V) ≤ M ≤ max(W₀, max V) at any floor, clock or gap. **Right.**
  - This is the bound "that says something" that EC3 lacked: about 8 SD at the 8-SD clip, against EC3's ~2·10⁴.
- **The Jensen descent.** (V − Mk)² ≤ Σk_j(V − M_j)² ≤ Σk̃_j(V − M_j)², and each term is multiplied by (1 − h_j)². Right.
  - One qualification: the preceding decay toward W₀ can raise ℓ_p. The write descends it; the step as a whole need not.
- **The fixed point.** D* = h̄(E[V|j] − W₀)/(1 − (1 − h̄)Γ). Right. Its first-order form and the residual table follow.
- **The coupled pair.** The ‖z‖∞ ball max(‖z₀‖, d_max/(1 − c_C)) is invariant, because |a| < 1, the row sums of C̃ are ≤ c_C, and the drive is bounded through the hull bound. Right.
- **The counter-example to the delta arm** (M = (1, −1), k = (½, ½), V = 1 reaching (2, 0)) holds.

### Serious objection

**ED4-S1. The default write cannot superpose. At the initial key spread it makes the map a kernel smoother of slot means, not a regression, and "error-correcting" means each slot's own error, not the guess's.**
- The per-entry form is NTM's erase–add with the add vector tied to the erase vector, as §4 says. In GSA's terms (eq. 6: K̃_t = Diag(α_t)K̃_{t−1} + (1 − α_t) ⊗ k_t, read in the original) it is a coupled-gate slot update whose per-slot input gate is ηm k̃_j.
- Its fixed point is M_j → E_k[V | j], the key-weighted conditional mean per slot. Its recall Mk is then Σ_jk_jE[V | j]. That is a Nadaraya–Watson smoother over slots: biased wherever a key spreads over slots whose means differ, and unable to fit a value that needs a combination of slots.
- At sparsemax supports of ~8 (the shared initialisation), the effective capacity is well below K. The delta arm has least-squares capacity but no hull bound.
- The write moves M toward the full V, not toward V minus G's guess. So the "error" it corrects is the slot's, and G must learn to complement a map that keeps changing live while G is frozen.
- **Repairs (no line):**
  1. **The key's sharpness is the lever.** Initialise T so that supports are 1–2 for ED4 (not 8), anneal it, and log support size. The hull bound and the Jensen descent are then nearly exact for the recall itself.
  2. **Run the delta arm in the first full wave, not only at the gate**, so that capacity is weighed against boundedness on data.
  3. **State plainly** that the error corrected is the slot's.
  4. An arm `value = residual` on the bin-0 other rows (V minus the detached G guess) tests whether the map should learn what G misses.

### Minor objections

1. **Two maps (one per seat), K = 64 and F = 68 are outside ED1's layout.** The brief binds only ED1–ED3, but J-B needs the map in ED1's code.
   - Repair: an arm with ED1's layout (P = 910, K = 128, `maps = two`), so that ED4's map *is* an ED1 setting read by an SSM.
2. **"Error-correcting" in the title over-claims** for the default (see S1). Repair: "slot-correcting" or "convex", with the delta arm named "error-correcting".
3. **The scannable nesting** (line (3) as a Mamba-form recurrence when gates read the input) is correct, and it is a cheap baseline. Make it a decisive arm, not baseline 8 only.

### Expressivity and originality

- Line (3) is an elementwise selective SSM over R × K channels with factored, delayed selection and a fixed point at W₀. Nothing in Mamba, GLA or GDN gives it.
- Against NTM, the tie between erase and add is what buys the bound.
- Against GSA/ABC, the slots' gates are the delayed key itself, and the values are lived futures.
- Against KalmanNet, the gain is learned, but the stored association is content-addressed and lasting.
- **Originality: moderate.** The bound is the real contribution. **It is the most stable of the six.**

---

## ED5: event time joined to a map (J-M)

### Count, and longer or shorter

**Three** (flow, fast jump, map jump). C̄ is named after a comma.
- **About 12 % longer than EC4**, all of it in line (3): the delta error term and ‖q‖∞.

### Strongest form

Mei and Eisner's continuous-time LSTM in two seats. The target the cells relax toward between events is read from a lived D × K map by the last event's key. The map is corrected at the next event by a delta rule, toward the new event's content, under the previous key. Between events everything is in closed form in τ.

**What I re-derived:**
- **The flow.**
  - For dc/dt = −δ(c − c̄), dc̄/dt = −ε(c̄ − C₀q) and c̄(0) = C_iq: c = C₀q + e^{−δτ}(c_i − C₀q) + δτφ((δ − ε)τ)e^{−ετ}(C_i − C₀)q.
  - At ε = 0 and K = 1 it is c̄_i + e^{−δτ}(c_i − c̄_i), Mei–Eisner eq. (7). **Right.**
  - It stays exact only because q is fixed over the interval and C decays per row. Both hold.
- **The error term.** z − C̄q_i is exactly z minus the target's left limit. Right.
- **No reflection.** The eigenvalues of I − gqqᵀ are 1 and 1 − ῑ‖q‖²/‖q‖∞ ∈ [0, 1]. Right.
- **The read after a write** is a convex combination of the old read and z. Right.
- **The K = 1 nesting.**
  - At K = 1, (3) is C_{i+1} = c̄₀ + (1 − ῑ)e^{−ετ}(c̄_i − c̄₀) + ῑ(z − c̄₀). That is EC4's (3) with **f̄ tied to 1 − ῑ** and z measured from the rest.
  - §1.7's table says so correctly. **§5's "Mei–Eisner's model is its K = 1, ε = 0 case" is wrong**: Mei–Eisner's (f̄, ῑ̄) are independent.
  - CCEC1's EC4-S1 sketch ("EC4 is its K = 1 case") had the same imprecision.

### Serious objection

**ED5-S1. The map's value is a learned function of the state, so the write can feed on its own output, and entries are bounded only by decay.**
- z = tanh(W_zu + b) with u containing h(t) of both seats, and h relaxes toward Cq. So line (3) writes into C a function of C's own read.
  - That is EC3's S1 (a write that feeds on its own output) in a new place.
  - The delta form bounds the *read along the written key*, not the entries.
- With near-collinear simplex keys the least-squares solution the delta rule approaches can be large. With q₁ = (½, ½), z₁ = 1 and q₂ = (0.6, 0.4), z₂ = −1, the solution is (−9, 11) with |z| ≤ 1 (ED4's counter-example in another form).
- The decay toward C₀ at ε, initialised at rates down to 1/(30 days), then decides the bound. The private check's "below 4" holds for random keys, not for adversarially close ones.
- **Repair (same length): make ED4's per-slot convex write the default of line (3)** and keep the delta rule as an arm:
  - C_{i+1} = C̄ ⊙ (𝟏𝟏ᵀ − ῑq̂ᵀ) + (ῑ ⊙ z)q̂ᵀ, with q̂ = q/‖q‖∞;
  - every entry then stays in the hull of C₀ and (−1, 1) at any ε;
  - the flow is unchanged;
  - K = 1 is unchanged (the same tied gate).
- Then log ‖C − C₀‖_max under the delta arm against stream length.

### Minor objections

1. **Correct §5's nesting sentence** (above). Keep EC4 itself (independent f̄) as an arm, since the tie is a restriction.
2. **The map reaches one event ahead per write.** Anything longer has to pass through the learned z. That makes J-E (ED1 at events) the decisive comparison for 10–60 s. The designer's pre-registered expectation is the right one. Run J-E at full scale, not only as A8 at the gate.
3. **The coupling between seats is only at events.** It is correct for a jump process. Say so beside ED4, whose seats couple every frame.

### Expressivity and originality

- ED5 is a neural jump ODE whose flow is a closed-form two-rate relaxation toward a content-addressed memory read.
- That combination is not in Mei–Eisner, THP, neural jump SDEs (Jia and Benson), intensity-free TPPs (Shchur) or GDN.
- With the fast cells off it is an event-time GDN with a prior.
- What the event clock adds is inductive bias, not information (EC4 §4, re-derived by CCEC1).
- **Originality: high.** It is the boldest *form* in the round, but its payoff rests on the frozen units.

---

## ED6: two towers with a selective, correcting memory

### Count, and longer or shorter

**Three per layer** (o, M, F), stacked with the standard residual block.
- The write stream is the same lines applied to filtered inputs. It is accepted; it is not a fourth line.
- **About 5 % longer than EC5,** in the where-list. The lines are equal.

### Strongest form

dGSLM's weight-tied towers with FoX attention over a 30-s window of both streams, and a per-stream memory beneath it:
- what leaves the window is written by a learned eviction gate;
- every column moves *toward* the evicted value;
- the normaliser row is written by the same rule.

**What I re-derived:**
- **Column-wise convexity.** m̄_j is a convex combination of m_j and M₀,j. The write (1 − βa_j)m̄_j + βa_jṽ is convex because β, a_j ∈ [0, 1].
  - Since ṽ's last entry is 1, n_j ∈ [n₀,j, 1] for ever.
  - **The bounded normaliser is right**, and it is the cleanest answer to CCEC2's EC5-S1.
- **The β bound.** β = w·e^{F_t − F_{t−W}}·sigmoid ∈ [0, 1], since F is non-increasing.
- **"The expected delta update under a one-hot address drawn from φ, with gain over ‖φ‖∞."** Right.
- **The corrected nestings are right:**
  - W = 0 additive is scalar-decay normalised linear attention, not GLA;
  - W = 0 default is a coupled-gate slot memory;
  - W = ∞ is two-tower FoX;
  - EB6's whole-session Transformer is not nested.
- **The Infini-attention reading is right** (from the cited eqs.): the normaliser z stays additive in its delta variant, so the delta variant alone would not have bounded it.

### Serious objection

**ED6-S1. The slot asked for the delta write by default. The default is a GSA-type per-column convex write. It corrects only per column and gives up evidence counting entirely.**
- In GSA's eq. 6 (read in the original), (K̃_t)_i = α_i(K̃_{t−1})_i + (1 − α_i)k_t, and Ṽ likewise.
- ED6's write is that update on values, with 1 − α_j = βa_j. The forget gate of each slot *is* the eviction gate times the key's feature map.
- So W = 0 with the default write is a normalised, prior-relaxing GSA/ABC memory with a tied gate. That is worth saying, because it places ED6 against a published operation.
- Consequences:
  1. no superposition across columns (ED4-S1);
  2. a column written once at β = 1 and one written ten thousand times have the same mass (the designer states this).
- So "selects and corrects" holds; "counts" does not.
- **Repair (no line):**
  - name the default as a coupled-gate (GSA-type) write;
  - run `memory_write = delta` with a *per-column convex normaliser* (the delta write on value rows, the convex rule on the coverage row) in the first wave. That keeps n bounded and gives cross-column correction on the values.
    - If the delta rule on values and the convex rule on n are judged two rules in one line, write it as one line with a row mask: M̄ + β[(ṽ − M̄â)âᵀ ⊙ 𝟏_val + (ṽ − M̄) diag(a) ⊙ 𝟏_n].
  - Evidence counting can enter as a slow coverage: initialise n₀ near 0 and keep β small, so n_j counts fills, as §2 notes.

### Minor objections

1. **The memory's retention is tied to the window's forget clock F.** A head that attends sharply to recent frames also forgets its memory fast.
   - Repair: a per-head memory rate offset, M̄ = M₀ + e^{κ_h(F_t − F_{t−1})}(M − M₀) with κ_h ≥ 0 learned. It is a scalar in the same line.
2. **The write stream doubles the forward pass whenever an operator factor filters something.** In training it is sampled, so the cost is ~1.5× on average.
   - Repair: report the GPU-hours with that factor. Consider sampling filters per chunk rather than per stream, so that a chunk runs one pass when no filter is active.
3. **φ halved to sum to 1 makes the memory read ω-scaled pseudo-moments.** At W = 0, ω only weighs the two streams' memories. That is stated. Report ω per head.

### Expressivity and originality

- ED6 spans FoX attention (W = ∞) to a GSA-type slot memory (W = 0). In between it has an exact window and a bounded lasting memory, and it trains in parallel.
- It is the only design here whose upper envelope is attention itself.
- **Originality: moderate.** Its value is as the parallel-trainable, attention-anchored entrant and as the whole-session envelope.

---

## 7. Joins and special cases (each at most three equations)

1. **ED2 is ED1's setting C** once the layout matches. Set φ, `cov_form = moment` and `t_param = sigmoid` as defaults, and `closing = split` (n_o = 4) as an arm. This is not a join; it is one code. **Recommended.**
2. **ED3 with the S1 repair contains ED2's certainty line.**
   - Repaired line (3′) is ED2's line (2) with G replaced by the scalar Π/D. The two coincide for one writer and for writers that share an address.
   - J-C over ED1's layout is therefore: ED3's read, ED3's pooled mean, and certainty (3′).
   - With R = 0 and the read made linear (𝒦 only, one block), it is ED1's setting C with a pooled instead of joint two-seat solve.
3. **A fourth "write form" for the map family:**
   - per-slot convex (ED4 default, ED6 default, ED5's repaired default; NTM tied erase–add; GSA eq. 6) against the delta rule (ED1's GDN arms, ED4's and ED6's delta arms, ED5 as written).
   - On ED1's code it is one flag (`write_form = slot | delta`) on GDN-γ, and it adds the hull bound. Run it at gate scale.
4. **J-B** (ED4's map as ED1's GDN-γ, or slot form, in ED1's layout, read only by an SSM). It is three lines, and ED4 is already in that shape. It needs the layout arm (ED4-m1).
5. **J-E** (ED1 written at ED5's events) is ED5's A8. **ED5 with its fast cells off** is an event-time GDN (or, after S1, an event-time slot memory). EC4 is ED5 at K = 1 *with independent f̄* only under arm A9 (and then only where f̄ + ῑ ≤ 1).
6. **ED6 at W = 0** with the default write is a normalised GSA-type memory relaxing to M₀. With `memory_write = additive` it is scalar-decay linear attention. ED6's memory with a delta write on values is EC2's transfer-at-eviction arm in two towers.
7. **What cannot be joined in three lines:** size and certainty together (M, S, Λ, read is four); ED3's store with ED1's yield (A8 is an arm at equal state, not a join).

---

## 8. Most promising, boldest, and training on the home desktop

**Most promising: ED1.**
- It is strictly three lines per setting, and every identity re-derives.
- The pooled closing rule is exact under any tick.
- Size, certainty and time share one code at equal state.
- Its serious defect (S1) is one factor that ED2 already wrote.

**Boldest: ED3.**
- It is the only design in which consolidation during an absence changes how *firmly*, not only *what*, is held.
- Its replay guard has a learned peak.
- With (3′) its certainty is credited in proportion to the content it moved.

**Training on the home desktop (three, from all rounds since EA):**

| Pick | Contents | Estimate |
|---|---|---|
| 1. **The ED1 code base** | Settings S and C. C takes ED2's defaults (φ, moment-matched certainty, ν > 1, n_eff read correction), with the joint n_o = 4 `split` arm. GDN-λ, GDN-γ and GDN-κ; the EB1 arm; the `write_form = slot` arm at gate scale | ED1's ~30 GPU-hours, plus ~5 for ED2's arms at gate scale (not ED2's separate 16–20) |
| 2. **ED3** | With (3′), P = 910 and ED1's pooled late writes. Arms A1′ (store only, the test of EB2's claim), A6 (certainty frozen) and A8 (yield) | ~25 GPU-hours, ~10 of which overlap with pick 1 |
| 3. **ED4** | As the vector-family entrant: the 60-s layout, K = 128 at T giving supports 1–2, and the delta arm in the full wave | The lean ~15 GPU-hours |

- **In all about 70–75 GPU-hours.**
- **Second wave:** ED6 (as the whole-session envelope, and to test GSA-type against delta on values), then ED5 once stage 0 has measured unit rates.

---

## 9. Slots for round EE (a deepening round)

### If EE starts before 2026-12-23 03:00 KST (6 designers, 3 critics)

| Slot | Deepens | Content |
|---|---|---|
| **EE1** | ED1 + ED2 | **The map code base, final.** ED2 as setting C (φ, moment-matched, ν > 1, predictive Student-t weight named, n_o = 4 split arm). The n_eff read correction. `write_form = slot \| delta`. GDN-κ named as preconditioned. One recipe and budget for all arms. |
| **EE2** | ED2 | **Certainty that stays calibrated across steps.** The across-step drift of diagonal certainty under recurring spread keys (CCED1 ED2-S2) answered inside three lines: a participation-ratio or along-key correction derived, or a low-rank certainty per row group within equal state. The read's PIT by key support as the pre-registered test. |
| **EE3** | ED3 | **J-C with consistent certainty.** (3′); ED1's layout and pooled late writes; `key_source` declared; Λ's meaning under replay (held evidence) and how its calibration is scored; the drift guard's peak as a learned bound. |
| **EE4** | ED4 | **The anticipating SSM in ED1's layout.** J-B as an ED1 setting read by the SSM; key sharpness and the slot-against-delta choice on capacity; `value = residual` for the guess's rows. |
| **EE5** | ED5 | **The event-time map, bounded.** The per-slot convex map write by default; independent f̄ as EC4's arm; J-E at full scale; what of the map's value can be lived data rather than learned z. |
| **EE6** | ED6 | **The two towers with counting.** The delta write on value rows with a convex coverage row (one masked line); a per-head memory rate; coverage as slow evidence; its place against GSA and Infini-attention stated in their own equations. |

**Critics:**
- CCEE1, mathematics (count first; (3′) and any along-key certainty re-derived);
- CCEE2, trainability (the EE1 code base's arms on one 24-GB GPU);
- CCEE3, goal and principles, with the standing checklist.

### If EE starts after 2026-12-23 03:00 KST (2 designers, 1 critic)

| Slot | Content |
|---|---|
| **EE1** | **The map code base, final** (EE1 and EE2 above merged): ED1 with ED2 as setting C, the n_eff read correction, `write_form` arm, one recipe. The main training entrant. |
| **EE2** | **J-C with consistent certainty** (EE3 above): ED3 with (3′), ED1's layout, the store-only arm. The boldest training entrant. |

**One critic:** mathematics and trainability together. CCED3's checklist (K4 with its word clause, ϑ_N, `own.time` and `mourn.drains` as separate rows and what `partner_drain` acts on, the singular evening with its data clips and caps, `seek.forecast`, nothing decided, no fixed Claude text) goes into the critic's brief as a fixed list to tick.

ED4, ED5 and ED6 wait for a round with more designers. ED4 goes to training as pick 3 without further design.

---

## 10. Sources

**Read in the original for this review:**
- Zhang, Yang et al., *Gated Slot Attention for Efficient Linear-Time Sequence Modeling*, arXiv 2409.07146 (eq. 6: K̃_t = Diag(α_t)K̃_{t−1} + (1 − α_t) ⊗ k_t; o_t = Ṽᵀ softmax(K̃ᵀq)).
- The variational Bayes Student-t filter in the Särkkä group's form (Piché, Särkkä and Hartikainen, MLSP 2012; users.aalto.fi/~ssarkka/pub/studentFiltering_MLSP.pdf): eqs. (2)–(4) and Algorithm 1, λ̄ = (ν + d)/(ν + γ̄) with γ̄ = tr(E_{q(x)}[(y − h(x))(y − h(x))ᵀ]R⁻¹) over the posterior. The same scale-mixture VB update is in Agamennoni, Nieto and Nebot, IEEE Trans. Signal Process. 60(10), 5024–5037, 2012 (bibliographic record checked).

**As read in the original by CCEC1 or the designers, and checked here where a claim turns on them:**
- Kalman Delta Networks (Bui, Huang and Ying, arXiv 2609.07816).
- Kalman Linear Attention (Shaj et al., arXiv 2602.10743).
- MesaNet (arXiv 2506.05233).
- Infini-attention (Munkhdalai et al., arXiv 2404.07143, eqs. 7–10).
- Gated DeltaNet (arXiv 2412.06464, eq. 10).
- Mei and Eisner (arXiv 1612.09328, eqs. 4–7).

**From prior knowledge of the originals:**
- Ba et al. 2016; NTM (Graves et al. 2014).
- Opper 1998; Minka 2001.
- Kulhavý and Zarrop 1993; Fortescue, Kershenbaum and Ydstie 1981.
- EWC, online EWC, SI.
- Smith, Ghazizadeh and Shadmehr 2006.
- Zoology (Arora et al. 2023).
- Sparsemax (Martins and Astudillo 2016).
- LoLCATs and Hedgehog; Forgetting Transformer; dGSLM; ABC (Peng et al. 2022); THP; neural jump SDEs; intensity-free TPPs.

No switch is decided here, no fixed text for Claude is proposed, and nothing was trained or run on data.
