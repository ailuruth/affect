# Critic CCB1 on round CB: CB1 (evidential mobility flow) and CB2 (learned clocks and factorial depth)

Critic CCB1, round CB, 2026-12-14. I am bound by:
- problem-core-operation.md (the operator's decision of 2026-12-13);
- 00-brief.md of this round;
- critic-CCA1.md (its form, §4 on the join and §6 on the slots);
- brief.md (Goal, Long-term goal, Principles);
- problem-internal-state-v2.md;
- constraints.md §1–3.

I judged each operation on depth, originality, internal consistency and hand-coding. Every objection carries a repair. Nothing was simulated.

My only computations are eight identity and counterexample checks, D1–D8, in /tmp/claude-0/ccb1/checks.py. I read both designers' checks (/tmp/claude-0/cb1/checks.py, /tmp/claude-0/cb2/checks.py) and did not edit them. Primary sources I confirmed by search this round are listed in §8. Everything else is cited from prior reading and marked that way.

---

## 1. Summary verdicts

| | CB1: evidential mobility flow (EMF) | CB2: learned clocks and factorial depth |
|---|---|---|
| Fatal | 0 | 0 |
| Serious | **3.** (S1) Two rules write the same mean: the count step and the mobility flow both move μ. The state is overdetermined, the variance read off it can go negative (D1), and the Lyapunov check C2 covers only the count half. (S2) The latent block's "retained Fisher information" is not the retained Fisher information when the observation map varies. As a result, GLA, DeltaNet and Longhorn are reached through the free modulation, not through evidence. (S3) The claim of one objective is not yet well posed. A tempered outer loss is degenerate (D2), and the loss used in living conditions on the set point while scoring the same coordinates | **3.** (S1) The clock updates are not the exact Bayes updates they are presented as. (T2) counts survival twice (D6). (T3) sharpens the hazard posterior on tests that carry no information (D7), which turns the power law back into an exponential with the prior's rate. (T5) counts coordinates, not information. (S2) The factorial model has no written count algebra, and its variance split cannot be identified. (F2) is a moment-matched update, not a mean-field one. The bundling theorem argues for separately tested heads, which independent heads already provide. (S3) Factor emergence: the mean-field gap penalises exactly the explaining away that (F1) creates, and the clock pressure is absent offline |
| Minor | 9 | 8 |
| Situation-naming hand-coding | none found | none found |
| Hand-set constants presented as structure | the deficit-precision form \|δ\|/σ̂ (exponent 1, unit gain, and a σ̂ clock tied to ρ); θ per block | the test weight w = ½(p + r) |
| Novelty | Narrower than claimed. The memory half is an instance of the Bayesian learning rule. The family is close to test-time regression, Longhorn and MesaNet. The dichotomy is the optimism problem of control as inference, restated for (J − R)∇E flows. Genuinely new: the Fisher-sandwiched skew flow, whose default time scale is Bayes and whose gate is a departure from it; HiPPO-LegS's low-rank part read as evidence-scaled dissipation; the dichotomy as a geometric statement about one-energy flows; the need precision in the body's own units | Narrower than claimed on the clocks. A power law from a Gamma mixture of exponential rates (Kahana and Adler 2002), rate priors giving power-law forgetting and spacing (Anderson and Milson 1989), and an inferred hazard (Wilson, Nassar and Gold 2010) all exist. Genuinely new: a **pair** of clocks per item (an ending hazard on mass, a drift volatility on evidence) on a content-addressed mixture used as a sequence state, tested by the item's own r/p; the bundling argument; and the factorial write that splits surprise by mobility |

**Picks.** Most original: **CB2**. Boldest: **CB1**.

**Can they be one?** Yes, and the designers built them to be. CB2 attaches to CB1's objects. CB1 flagged the interface ("per-item retention breaks Φ unless forgetting is a dynamic-model prior"). CB2's clocks are already such a prior, in form: a survival hazard on mass and a random-walk drift on content. The price is that CB1's global Lyapunov function Φ becomes a **per-tick filtering free energy**: it descends within each tick, and the filter converges to a stationary point under held input (§4). The strongest operation is the join written as one variational filter. §6 gives the two slots.

---

## 2. CB1: evidential mobility flow

### 2.1 Strongest form

One scalar function, the tempered surprise F(P | M) of a partial presentation under a memory of evidential items, is used in three ways:
- memory descends it over what happened, by a natural-gradient flow;
- her output descends it over what is asked: the current key, plus the set point presented with precision equal to the deficit in units of the body's own spread;
- the outer parameters descend its time-sum through the writes.

At its strongest, the design makes four claims:
- the inner rule has no learning rate, because the step is the inverse retained evidence;
- one family contains untied softmax attention (the read), DPLR S4 with its bilinear discretisation, GLA, DeltaNet, Longhorn and online EM, as settings of (N, latent shape, θ, priors);
- action is completion of her own coordinates under the need presentation;
- "only selects" is impossible in any single-energy flow. So the split between evidence and act is derived, not assumed, and a need moves her fast state but writes into memory only through lived consequences.

That last claim is the most consequential argument of the round.

### 2.2 Equation audit (re-derived)

**CA1's write as a natural-gradient step: holds.** I re-derived 4.1 (i) and (ii). The explicit step with the updated Fisher information and the proximal step with the retained Fisher information plus the ν_0 trust both give E4 (C1). (iii), the consistent-prior version, is the conjugate recursion of §3.1. Sato's identity holds item by item.

**Energy non-increase with the counts moving: holds for the count half, not for the state as written.**
- The proof in §4.2 is correct as far as it goes:
  - the E-step is exact (Neal and Hinton);
  - the count step moves each item's normalised mean coordinates along the segment to the MAP-EM optimum η_0 + N_eff t̂;
  - d/ds D_{A*}(m*, m_s) = −(1 − s) vᵀ∇²A* v ≤ 0 (I re-derived it; it is the standard Bregman derivative along a segment);
  - the Dirichlet part behaves the same way on the simplex.
- C2 confirms this, but C2 runs only the count recursion. It does not include the mean step of §3.2 (with S, L or F^int) or J. → S1.

**DPLR S4 and HiPPO-LegS: the symmetric-part claim holds; the discretisation claim holds only for an unsplit step.**
- With P_n = (n + ½)^{1/2}, the off-diagonal entries −√((2n+1)(2k+1))/2 equal −P_nP_k, and the diagonal −(n + 1) equals −(½ + P_n²). So sym(𝐀) = −(½I + PPᵀ), exactly as stated. This is S4's own NPLR fact (Gu, Goel and Ré 2022; from prior reading), now read as dissipation.
- Because J is sandwiched (J_R = R^{1/2}JR^{1/2}), the skew part of LegS is reached with J = R^{−1/2} skew(𝐀) R^{−1/2}, which is still skew. That is fine.
- Bilinear = implicit midpoint holds for linear ODEs (C3). But §3.2 runs the dissipative part as a θ = 1 proximal step and *then* the circulation by midpoint. That is a splitting, and it is not the bilinear transform of J − R. D4: they differ by 0.17 on a random 4×4 instance. → m2.

**GLA, DeltaNet, Longhorn: correct as algebra (C5), with two conditions.**
- GLA needs a presentation pre-scaled by (1 − α)^{−1} and a mobility set by the modulation alone.
- DeltaNet and Longhorn need the latent observation A = k_tᵀ, which depends on the input. In §3, A_s is written without an argument. → part of S2 and m8.
- In all three, the evidential part plays no role. → S2.

**Untied softmax by norm-augmented keys: the read is exact for items written by one key.**
- ‖q̃ − k̃‖² = ‖q‖² − 2q·k + R², so the score is βq·k plus a query constant (C4).
- But an item mean that has averaged several augmented keys leaves the sphere. D5: ‖k̃_mean‖² − R² = −30 for three keys. The score then carries an item-dependent bias −½β‖μ̃_j‖².
- So the identity holds in the cache limit and for single-key items, not for consolidated items. → m3.

**Action is completion: the fixed point holds (C6).**
- In the limit π_y → 0, the speed of the descent also goes to zero. To reach rest within a tick, Γ must scale as 1/π_y.
- The temperature claim is wrong. Langevin dynamics on F with temperature T has stationary density ∝ exp(−F/T). So T_y = 1/π_y gives exp(−π_y F), not exp(−F). T = 1 gives exp(−F), which is the mixture widened to variance s²/π_y (D3: stationary variances 14.1 against 7.3). → m1.

**The scale-invariance proposition holds.** The −½ log c shift of ½ log λ is common to all items and cancels in the softmax.

**The dichotomy (§5.1) holds, with one gap and one reframing.**
- *The gap.* The memory velocity also contains the cross block (J − R)_{μŷ}∇_ŷE. The argument needs J_{μŷ} = R_{μŷ} = 0, which the design has but should state.
- Given that, (J − R)v = 0 with R ⪰ 0 forces Rv = 0 and Jv = 0. So the range of the memory operator is orthogonal to v, and memory cannot move along the need-relevant direction at all. "Blind" is the right word.
- *The reframing.* This is the optimism problem of control as inference. Exact conditioning on optimality biases the inferred transition model toward favourable outcomes. Levine (2018, arXiv 1805.00909) fixes it with a structured variational family whose dynamics are held equal to the true dynamics, which is exactly an evidence/act split. Active inference's split between learning and preference is the same fix, assumed rather than derived. CB1 restates the phenomenon as a geometric fact about (J − R)∇E flows, and §5.2 computes the stationary "wish" mean. That is a contribution of form. → m7.

**One objective: not well posed as written.** → S3.

### 2.3 Prior work and novelty

Closest prior work. I confirmed by search this round: Longhorn, test-time regression, MesaNet, and Levine 2018. Everything else is from prior reading or the designer's citations.

- **The Bayesian learning rule** (Khan and Rue, JMLR 2023): a natural-gradient update of a posterior's natural parameters, which recovers Kalman, Newton and Adam. EMF's memory half is an instance of it. The designer says so.
- **Test-time regression** (Wang, Shi and Fox, arXiv 2501.12352) and **Longhorn** (Liu et al., arXiv 2407.14207): sequence layers as online regression, and SSMs as implicit (proximal) online regression. That is EMF's θ = 1 latent step.
- **The Mesa layer and MesaNet** (von Oswald et al. 2023; arXiv 2506.05233, ICLR 2026): the *locally optimal* (recursive least squares) test-time regression layer, made chunkwise parallel. The designer does not cite it. It matters, because it is what EMF's latent step becomes once its Fisher information is truly retained (S2).
- **Port-Hamiltonian and GENERIC flows; gated and LEM time scales** (as in CCA1 §3.3).
- **Probabilistic attention** (Movellan and Gabbur 2020; Gabbur et al. 2021) and **online EM** (Sato and Ishii 2000; Cappé and Moulines 2009).
- **Control as inference and active inference** (Levine 2018; Friston et al. 2016) for the split.

**What is genuinely new (my reading):**
1. **Mobility = inverse retained Fisher information × learned modulation, sandwiching a skew circulation.** The Bayes time scale is the default and the gate is a departure from it, inside a flow that is Lyapunov for every θ. Neither the BLR (no circulation, no content gate, weights rather than state) nor gated RNNs (no evidence) have this.
2. **HiPPO-LegS's low-rank term as evidence-scaled dissipation.** The identity is S4's. Reading it as the dissipative part of a Fisher-sandwiched flow, whose poles move with evidence, is new.
3. **The dichotomy as a statement about every one-energy flow**, with the wish-writing stationary point computed. The phenomenon is known (above), but this form is not, as far as I know.
4. **Need precision as the deficit in units of the body's own spread.** It is exactly zero at satiation and exactly invariant to scale. CA1's deficit precision plus σ̂.

**Overstated:**
- "One family that contains …": the containment is real, but GLA, DeltaNet and Longhorn sit inside it through free parameters, not through the evidential part (S2).
- "Derived, not assumed": the split is derived *within* the one-energy class. Its logic is Levine's.

### 2.4 Breadth: what could emerge, and what it cannot represent

**What could emerge.** Everything CCA1 §2.4 listed for CA1:
- multimodal expectations;
- dormancy and return;
- modification versus a new memory;
- need-dependent salience with an exact zero.

Plus what CA2 contributed:
- persistent rhythms on the latent block;
- drift toward mutual consistency in gaps (F^int);
- mode-seeking commitment between incompatible acts (the ŷ descent with π_y > 0), which a mean read cannot do;
- need-directed effort that tapers when its outcomes do not relieve the body. This is a strong illustration because it follows from one line: the evidence is written at its natural-gradient gain.

**What it cannot represent, or represents badly:**
- **Factorial composition.** Heads are independent and concatenated (CB2's slot).
- **Slow time scales beyond the training window.** ρ is per head and learned within about 600 ticks (CB2's slot).
- **Smooth extrapolation outside the hull of stored means**, except through the latent block.
- **Multi-step consequences of an act.** The act presentation scores one step ahead. Iterating it for rollouts is mentioned in CA1, not written here.
- **The latent block may go unused** (the designer's failure 7). Nothing makes the latent block's likelihood a contributor of its own.

### 2.5 Hand-coding table

No term names a situation or a behaviour. The illustrations in §12 are marked.

| Item | Class as given | My reading | Repair |
|---|---|---|---|
| π^a_b = \|δ\|/σ̂ | structural, "no weight chosen" | Exponent 1 and unit gain across body variables are hand choices presented as the absence of choice. σ̂ is the forgetting-weighted second moment of δ with ρ_σ tied to ρ. Under a chronic deficit δ ≡ d, σ̂ → \|d\| and π^a → 1 for any size of d. So the urgency of any sustained deficit tends to one fixed value, on a time scale set by ρ. That is an implicit structural answer at the place where `ache.ages` acts (§7) | π^a = g_θ(\|δ\|/σ̃) with g_θ monotone, g(0) = 0, learned in replay. This keeps exact satiation and scale invariance. σ̃ is either the innate tolerance (fixed) or σ̂ on its own clock (CB2's volatility posterior). Which of the two is not the design's to decide; state it as the place where the switch acts |
| θ ∈ [½, 1] per block, "structural setting" | structural | an integrator parameter | learn θ per latent block, or fix θ = ½ on the latent and θ = 1 on the evidence coordinates, and say why |
| ρ_σ tied to ρ | statistic | a hand tie | as in the first row |
| Untied keys, norm radius R_𝒦 | structural | fine | m3 |
| Evidence/act split ω ∈ {0, 1} | structural, argued | well argued (§5.1). It also gives a clean place for K4 (see m9) | keep |
| J on the latent block only | structural, argued | well argued: evidence coordinates must not move without evidence | keep. It also removes the need to split the integrator (m2) |
| No per-item latent variance | structural, argued | correct against collapse | keep. Add an evidence-derived latent *precision* (S2), which is a count and carries no collapse route |

### 2.6 Objections and repairs

**S1 (serious): two rules write the same mean.**
- §1 says "the counts are the state; means and variances are read off them" (μ = m/ν, s² = Q/ν − μ²). §3.1 updates m along with n, ν and Q. §3.2 then moves μ again by the mobility flow, with the EM majoriser for the same evidence plus F^int, J, S and L.
- With S = 1, L = 0 and F^int = 0, the two coincide at the stationary point but not in transit. The second step re-applies the evidence (effective gain ≈ 2g − g²).
- If μ is moved while Q is kept, s² = Q/ν − μ² can go negative. D1: −0.08 with S = 1 and −2.3 with S = 4.
- The proof in §4.2 treats the two moves as successive MM steps on Φ. That is valid only if the variance is held fixed in the mean move and the mean is not moved in the count move. The state as written does neither.

**Repair (keeps the core).** Write one step in natural parameters, as the Bayesian learning rule does.
- Let the state be (n, ν, m, Q).
- Let the per-tick update be a mirror-descent (natural-gradient) step on Φ + F^int with step multiplier S per coordinate: η ← η + S ⊙ [(1 − ρ)(η_0 − η) + ω t̂ − ∂_{μ}F^int-term mapped through the Fisher].
- J and L then act on the latent block only, which has no count of its own.
- Equivalently, keep (n, ν, centred second moment) in the count step and let the flow alone move μ.
- Either way, re-prove Φ's non-increase for the combined step, and extend C2 to include S ≠ 1 and F^int.

**S2 (serious): the latent block's "retained Fisher information" is not retained, and the special cases are reached through the free modulation.**
- 𝒥 on 𝓛 is ρν^𝓛 · diag(AᵀΠA) at the *current* A. When the observation varies (A = k_tᵀ in the DeltaNet case), the Fisher information actually retained is Λ_j = Σ_τ ρ^{t−τ} r_{jτ} A_τᵀΠA_τ, a d_ℓ × d_ℓ matrix.
- A natural-gradient step with that metric is recursive least squares (a Kalman update with no process noise): the Mesa layer's locally optimal regression.
- As written, GLA needs a gate-scaled observation and a mobility set entirely by σ_θ. DeltaNet and Longhorn need a fixed metric β. So the evidential part (the design's headline, "the Bayes default") is idle in exactly the cases that connect it to modern sequence layers.
- D8 illustrates the gap: on a 3-d regression the RLS step converges, and a count × diagonal metric does not. My diagonal variant is a reading, not CB1's code.

**Repair.**
- Give each item a latent precision Λ_j ← ρΛ_j + (1 − ρ)Λ_0 + ω r_j A_tᵀΠA_t, kept as diagonal plus low rank r_L. The low-rank part L is then *evidence-derived*, and σ_θ stays the learned departure.
- The default latent step is then RLS/Kalman (Mesa/MesaNet), and the special cases become ordered approximations:
  - Longhorn and DeltaNet: Λ frozen at I/β;
  - GLA: Λ forgotten at a gated rate;
  - S4: Λ at steady state.
- This also gives the latent block a likelihood of its own (the designer's failure 7) without a collapse route, because Λ is a count.

**S3 (serious): the claim of one objective is not yet well posed.**
- (a) **Tempering.** The outer loss Σ[F(P^s_{t+1}) − F(P^key_{t+1})] uses the tempered F of P^s, which includes π_𝒱. Since p^π is not normalised, the loss tends to 0 as π_𝒱 → 0. D2: 3.93, 2.05, 0.42, 0.04 for π_𝒱 = 1, ½, 0.1, 0.01. The temperings π_𝒱 are listed as learned by this loss, so training drives them to zero. The chain-rule identity −log p(u | q) = F(key + u) − F(key) holds only at π = 1 on the scored coordinates.
- (b) **Living.** "Scored with the need present in the presentation" places b* on 𝒱_b as an observation while scoring the actual b_{t+1} on the same coordinates. That is not a density.

**Repair.**
- The outer loss is the *untempered* conditional NLL (π = 1 on scored coordinates). The temperings are inner temperatures, learned through their effect on later reads. Say plainly that it is one function used at two temperatures.
- In living, score the next body under the selection she acted on: −log Σ_j r_j(P^a_t) p_j(b_{t+1}). This is a proper score of whether need-selected items predict their outcome. It is K4b-compatible: it does not score his face.
- "No hand weight between prediction and body" then holds, because the likelihood is the unit.

**Minor objections:**
- **m1. Langevin temperature (D3).** Use T_y = 1 for the exp(−F) stationary density, or say that T_y = 1/π_y samples a sharpened power of the mixture. Scale Γ with 1/π_y in the π_y → 0 limit.
- **m2. Splitting is not the bilinear transform (D4).** J acts only on the latent block, so the latent block can be stepped unsplit: the θ-method on the linearised (J_R − R) is one DPLR solve, which is S4's own kernel computation. Keep the proximal θ = 1 step on 𝒦 ∪ 𝒱, where J = 0. "Including its discretisation" then holds as written.
- **m3. Augmented keys after averaging (D5).** Store the augmentation coordinate as a *derived* function, √(R² − ‖μ_j^𝒦‖²), of the item's current key mean, not as an averaged coordinate. The untied-softmax read is then exact for consolidated items too, with key variance pinned on 𝒦.
- **m4. The deficit-precision form** (the table in §2.5).
- **m5. F^int is not "the same surprise".** It drops masses and fixes the precision, so it is an attention energy of the Hopfield or Energy Transformer kind. Say so. Its Lipschitz constant is not bounded by normalised keys, because it depends on φ_Q's derivatives. Keep the backtracking.
- **m6. "Never moves her memory" is overstated.** Need-shaped read-outs enter c_t and therefore the write key k_t. The need moves *where* evidence is filed (key coordinates). Restate the property as "never writes content that did not happen", which is what the dichotomy guarantees.
- **m7. Novelty statement.** Cite Levine 2018 (the optimism problem, solved by a structured variational posterior), Mesa and MesaNet, and the BLR as a frame for the whole memory half. Restate the novelty as in §2.3, items 1–4.
- **m8. A_s(c_t).** Make the latent observation explicitly a function of context. DeltaNet and Longhorn require it.
- **m9. K4 seam (both designs).** The evidence presentation writes his F-blocks as content, the outer loss predicts them, and the posterior r that writes masses depends on them. constraints.md K4/K6 say no write rule reads his face; Principle 6 as rewritten (D172) says his affiliative signals are learned from. Whether strict K4 still binds is the operator's (his existing question on K4's strictness). The operation already has the clean place to switch it: present his blocks with ω = 0 (conditioning only, K4b) or ω = 1. State this beside the switch and decide nothing.

---

## 3. CB2: learned clocks and factorial depth

### 3.1 Strongest form

Every item carries a second level of posterior, about how its cause behaves in time:
- a Gamma posterior over a **hazard** of ending, which governs its mass;
- an Inverse-Gamma posterior over a **volatility** of drift, which governs its evidence and so its mobility.

Both are tested by the item's own surprise, the ratio (1 − r)/(1 − p). Marginalising the hazard makes forgetting a per-item power law, (1 + e/β)^{−α}. The mobility floor becomes s²(v/(fr))^{1/2}, an estimate rather than a set constant. One confirmation after a long gap certifies an item more than many after short gaps. No time constant is set anywhere.

Heads become additive factors of one posterior. The E-step for each head is the join's operation applied to the residual the others leave, and the write splits surprise by mobility (explaining away by evidence). The bundling argument says a conjunction's hazard is the sum of its aspects' hazards. So factorisation is not only a matter of combinatorial generalisation: it is what lets different aspects of one experience keep different clocks. This is the round's most original idea.

### 3.2 Equation audit (re-derived)

**(T1), the Gamma-averaged survival: holds.** E[e^{−κe}] = (β/(β + e))^α (K1). The instantaneous rate α/(β + e) falls with the gap.

**(T2), the alive posterior: the algebra holds, but the model counts survival twice.**
- K2 checks the algebra: if j holds, the content is drawn from the mixture with weights p; if j has ended, from the mixture without j. That gives (1 − r)/(1 − p).
- But p_j is computed from n_j = n_0 + mφ(e), which *already* marginalises over survival, and φ is then used again as the prior of the hypothesis.
- With n_j = n_0 + mφ as the stated semantics, the consistent model has weight (n_0 + m) under "holds" and n_0 under "ended", with prior φ. D6: T2 gives 0.343 and the consistent posterior gives 0.377.
- The error biases every test toward "ended" when φ is small, which is exactly after long gaps.

**(T3), the hazard write: wrong for tests that carry no information.**
- When the presentation is uninformative about j (r = p), the exact posterior over κ is the prior. By the law of total probability, the survived and ended branches mix back to it.
- (T3) still adds α += (1 − φ) and β += e. D7: from (2, 10), one test gives (2.09, 10.5), against an exact moment-matched update that gives (2, 10).
- At 10 Hz over an hour of exposure, α/β stays at its prior mean while α grows. Over months, the Gamma concentrates at the *prior* mean rate. The power-law tail, which comes from uncertainty about κ, then collapses into an exponential whose rate is the population hyperprior's.
- So the time constant CB2 promised to remove comes back, set by the window-limited hyperprior. → S1.

**(T5), volatility: the moment is right, the count is not.**
- I re-derived the smoother moment. Var(δ | ε) = v s² e (1 − k), which equals the designer's k(s² + P_0). Correct.
- But the shape a grows by ½Σπ per tick, about 140 per tick at D ≈ 280. The information an innovation carries about v scales as k_c², which is about (v e)² and negligible at e = 0.1 s.
- So a grows by millions per hour with almost no information, and the posterior over v becomes falsely certain. The designer's failure 4 names this; the repair below makes it principled.

**(T6), the gap equation: holds.**
- Kalman prediction gives d(1/Π)/dt = v s² (K4).
- ∫ dt/Π = Δ/(λ(ν + ν_0)) + v̄Δ²/(2λ) matches the stated s_hj(Δ).
- The steady state N* = (fr/v)^{1/2} is correct.
- One consequence should be stated: (T6) also decays the prior pseudo-count ν_0. After a long gap, a volatile item's Π → 0 and its first re-presentation overwrites it (gain → 1). That is a Kalman random walk from a vanishing prior. It also means K5 (stabilised forgetting) is no longer the mechanism in use, since (T6) replaces ρ. Say which governs.

**(F1)–(F3), the factorial model: the mean write holds, the rest is incomplete.**
- (F3) is the joint-Gaussian conditional for a sum of independent uncertain contributions, given the assignment (K3).
- (F2) is not the mean-field coordinate-ascent update. The exact update takes E_{q_{−h}} of a Gaussian log-density whose variance Σ_h s²_{hj_h} depends on the other heads' items. The designer instead treats the other heads as one Gaussian with the mixture mean and variance (moment matching).
- The tempered form N(o; μ, s²)^{s²/(s²+V)} matches the exponent of N(o; μ, s² + V) but not its normaliser: −½(s²/(s² + V))·log s² against −½ log(s² + V). The two rank items differently by variance.
- The count algebra (ν, Q) under additivity is not written, and the per-head noise variances are not identifiable from the sum. → S2.

**The bundling theorem: true, but it argues for something narrower than claimed.**
- Survival Π_f φ_f ≤ min_f φ_f (K6) is elementary.
- The conclusion "only a factorial state lets each aspect keep its own clock" does not follow against the join as it stands. CB1 already has H **independent** heads, each a full mixture keyed by its own untied map, and CB2's clocks would be tested per head with that head's own r/p. A head keyed on identity cues can hold a slow item whose r ≈ p under fast content changes, so its hazard stays low.
- What the bundling argument requires is *separately tested* aspects. What additivity adds on top is different: content generalisation outside the hull (sums of contributions) and explaining away.
- The ablation table compares against H = 1, not against independent heads. → part of S2.

**Factor emergence without labels: partly.**
- Pressure 1 is misstated. The optimal mean-field gap is bounded by KL(Π_h p_h ‖ p), the reverse total correlation (lautum information) of the exact posterior. It is not the mutual information, though both vanish when the posterior factorises.
- More importantly, the gap is *large exactly when explaining away is active*, because explaining away is posterior coupling between causes. So training under the mean-field bound pushes toward heads whose assignments the keys alone determine (r ≈ p) or whose contributions occupy disjoint coordinates (MCVQ-like). That works against (F1)'s additive overlap on the same face coordinates.
- Pressure 3 (clocks) cannot act offline. The outer window is about one minute, and Seamless's gaps between a pair's interactions are outside it.
- Pressure 2 (separate cues) is real, but it means the factors follow the partition of the input channels (identity descriptors, transcript, body, clock). That is not hand-coding, because no situation is named. But "emergence" here is largely cue selection. → S3.

### 3.3 Prior work and novelty

Closest prior work. Confirmed by search this round: Wilson, Nassar and Gold 2010; Kahana and Adler 2002 (its framing; the Gamma derivation via secondary sources); Anderson and Milson 1989 (its scope: the power law of forgetting and the spacing × retention interaction; I could not confirm its exact rate prior this round). The others are from the designer's sources and prior reading.

- **Anderson and Milson (1989), "Human memory: an adaptive perspective", Psych. Rev. 96:703.** Memory as Bayesian estimation of each item's need probability from its history of use, which yields power-law forgetting and the spacing × retention interaction. CB2's "spacing-type certification from a conjugate update" and its power law have their rational-analysis ancestor here, not only in Pavlik and Anderson's or Mozer's hand-set multiscale traces. CB2 does not cite it.
- **Kahana and Adler (2002); Murre and Chessa (2011).** A power law from exponentials with Gamma-distributed rates, and the Gamma as the unique mixing distribution that gives an exact power function. (T1) is this result applied to the posterior rather than to a population.
- **Wilson, Nassar and Gold (2010), Neural Computation 22:2452.** The hazard rate of change points inferred hierarchically instead of set. CB2 cites Nassar 2010 but not this paper, which is the direct precedent for "the hazard is inferred".
- **Piray and Daw (2020, 2021); Mathys et al. (HGF); Behrens et al.** Volatility posteriors that scale the learning rate, and stochasticity separated from volatility.
- **Aitchison et al. (2021).** Per-synapse uncertainty with drift, and a learning rate proportional to uncertainty.
- **Factorial models.** Zemel and Hinton 1994; Ghahramani 1995; Ghahramani and Jordan 1997; Ross and Zemel 2006 (MCVQ); TEM.

**What is genuinely new (my reading):**
1. **Two clocks per item, an ending hazard on mass and a drift volatility on evidence, on a content-addressed mixture used as a sequence model's state, tested by the item's own r/p.** Each prior line has one of these, for one stream or one weight. None has the pair per item of an addressable state, with "ending" leaving the content dormant rather than erased.
2. **The bundling argument** as a link between multi-timescale memory and factorisation. Its correct form is "separately tested aspects" (§3.2).
3. **Splitting surprise by mobility across factors** (F3 with clocks): an established factor is protected by its own evidence and its estimated stability.
4. **Depth as more factors of one posterior, with upper items storing interaction residuals:** an online ANOVA-like decomposition. It is close to TEM's conjunctive memory, but on one posterior.

### 3.4 Breadth

**What could emerge (from T1–T6 and F1–F4, none named):**
- per-item power-law fading, with regression toward durable structure after long gaps;
- item-specific re-opening after absence (mobility rising linearly with the gap at the inferred volatility);
- certification by spaced confirmation;
- dormancy with possible return, including recovery driven by the asymmetry of hazards: after a gap the durable old item outweighs a fresh one with a high hazard;
- generalisation to combinations never met;
- protection of established aspects by explaining away;
- interactions stored only as exceptions.

**What it cannot represent, or represents badly:**
- **A learned rate of return.** Items have a posterior over *ending* but none over *coming back*. A dormant item only fades, at n_0 + mφ(e), and return is left to the generic floor and to hazard asymmetry. A two-state (on/off) semi-Markov item with a Gamma posterior for each rate would estimate return as it estimates ending (m3).
- **Hazards that change.** α, β, a and b never decrease (argued: no third level is estimable). A cause whose stability changes is tracked only by accumulating endings.
- **Non-additive mixing of aspects at one layer**: left to depth, on purpose.
- **Anything in the offline window beyond about 30 minutes of the same pair.** Honest, and stated.

### 3.5 Hand-coding table

No term names a situation or a behaviour. The illustrations are marked. **No time constant is set**, but the hyperprior's mean rate becomes one under the defect in (T3) (S1).

| Item | Class as given | My reading | Repair |
|---|---|---|---|
| Test weight w = ½(p + r) | structural, argued | A hand constant ½, and redundant under exact Bayes: with an exact update, a test that carries no information changes nothing, so no test weight is needed to protect dormant items | w = 1 with the exact moment-matched update (S1) |
| ζ (world versus opportunity clock), left undecided | structural, "operator's" | learnable, see §4.3 | two hazards per item, one per clock (§4.3) |
| Two clocks, conjugate families, two levels | structural, argued | well argued | keep |
| Zero-mean gauge on non-first heads; head order | structural | fine for the mean; the variance gauge is missing | S2 |
| Raw body coordinates in every key block | structural, argued | fine. Broad initial variances keep them soft, but every head seeing the body weakens pressure 2 | per-head learned masks over raw body key coordinates, initialised open |
| Effective-sample-size correction for a | hyperparameter of learning | patches what should be Fisher-weighted increments | S1 |
| Clock features (time of day, interval) in context | structural | fine: a sense that names no situation | keep |

### 3.6 Objections and repairs

**S1 (serious): the clock updates are not the exact Bayes updates presented.**

Repair, closed form and O(1) per item:
1. **(T2) with consistent weights.** Holds: weight n_0 + m. Ended: weight n_0. Prior φ. Then A* = φL_H/(φL_H + (1 − φ)L_E), with L_H and L_E the two mixtures' likelihoods (D6).
2. **(T3) as exact assumed-density filtering.**
   - The posterior is A*·Gamma(α, β + e) + (1 − A*)·[Gamma(α, β) − φ Gamma(α, β + e)]/(1 − φ).
   - Moment-match its first two moments to a Gamma (D7 does this). It returns the prior exactly when A* = φ.
   - The power-law tail then survives as long as the tests are uninformative, and narrows only as real survival evidence arrives.
3. **(T5) with Fisher-weighted shape increments.** a += ½ r Σ_c π_c k̃_c², where k̃_c = v̄s²e/(s² + P) is the relative gain. The certainty about v then grows only with gap-bearing evidence. This replaces failure 4's learned effective sample size.

**S2 (serious): the factorial count algebra and its identifiability.**

Repair:
- In (F1), put the observation noise in one shared per-coordinate term σ²_c (learned, or written by its own conjugate count). Carry each item's *mean uncertainty* P_hjc = 1/Π_hjc from its counts. That is the factor-analysis gauge: the noise split across heads, which cannot be identified, is not represented at all.
- Write each head's expected sufficient statistics from the K3 conditional, E[x_h | o, J] and Var[x_h | o, J], averaged under q, and feed them to CB1's count step. ν increments become fractional information shares, and (F3) is then the natural-gradient step of that count algebra rather than a separate rule.
- State (F2) as Gaussian moment matching of the other heads, with the untempered N(õ; μ, s² + V).
- Add to the ablation table the row "H independent heads with per-head clocks (the join as written)". Say what additivity adds over it: (i) out-of-hull content, (ii) explaining away, (iii) one coherent predictive density instead of H separate ones.

**S3 (serious): factor emergence.**

Repair:
1. Do not train on the mean-field bound where it penalises explaining away. Score the outer loss on a *structured* posterior: the exact posterior over the top-k tuples (a beam over Π_h K_h, with k small) or pairwise-coupled heads. The E-step for the write can stay mean-field.
2. Give the clock pressure an offline signal without backpropagating through gaps. Carry the state across a pair's successive Seamless interactions (about 9 per session), and add to the outer loss the first minute of each next interaction, scored under the carried state with the gap (T1, T6) applied. Gradients flow within windows, and the clocks act as state across them.
3. Say plainly that the factors align with the separation of cues in the context. That is expected and allowed, and it is not a slot.

**Minor objections:**
- **m1. w = ½(p + r):** see the table.
- **m2. ζ:** see §4.3.
- **m3. No return rate:** see §3.4. Adding one is a breadth gain at the cost of two scalars per item.
- **m4. The mean-field gap is the reverse total correlation, not the mutual information.** Restate pressure 1.
- **m5. Novelty statement.** Cite Anderson and Milson 1989, Kahana and Adler 2002 and Wilson, Nassar and Gold 2010. Restate the novelty as in §3.3, items 1–4.
- **m6. (T6) replaces ρ, so K5 is not in use.** Say which mechanism governs, and that a volatile item's first post-gap re-presentation overwrites it.
- **m7. Correlated tests at 10 Hz** for the hazard as well. β grows with presented time, which is consistent. After the S1 repair, increments from correlated uninformative ticks vanish on their own.
- **m8. K4 seam:** as CB1 m9. The hazard and volatility tests use r, which depends on his face when his blocks are evidence.

---

## 4. Can they be one? The interface, the join, and ζ

### 4.1 CB1's flagged interface is genuine, and CB2 already meets it in form

With per-item retention ρ_j used as a *weight* (N_eff,j), the E-step no longer minimises a single free energy, because the log-sum over items cannot carry item-specific multipliers. CB1's failure 6 is right.

CB2 does not use ρ_j. Its forgetting is a dynamic model:
- a survival prior on each item's existence, (T1)/(T4);
- a random-walk drift prior on each item's mean, (T6).

That is exactly "forgetting as the prediction step of a dynamic model". The join is therefore a **variational filter**. Each tick:
1. **Predict**: apply the gap's survival and drift (T1, T6) and the learned departures (η_θ on the ending log-odds, S on mobility).
2. **Update**: the E-step, and then CB1's natural-gradient step (after S1's repair, one mirror step in natural parameters), plus F^int and J on the latent block.

**What survives of the Lyapunov property.**
- Within a tick, the update does not increase the one-step free energy F_t = E_q[−log p(o_t | M)] + KL(q ‖ predicted prior). CB1's MM argument applies unchanged.
- Across ticks, the prediction step raises F by a bounded amount: the drift inflation and the survival discount.
- Under held input, the filter converges to its stationary point. For the evidence, that is CB2's N* = (fr/v)^{1/2}. For the masses, it is the balance of the r-increments against the hazard.
- A single monotone Φ exists only in the limit v → 0, κ → 0 (or, with CB1's uniform ρ, as written).

That is the honest statement for the join. It costs nothing that matters: stability for every θ is kept, as per-tick descent plus a bounded prediction step.

### 4.2 One real conflict the join must settle: what content does in a gap

- **CB1**, with consistent-prior forgetting (ν_0 > 0), makes item means **revert toward the innate field m⁰** as data counts decay. That is an Ornstein–Uhlenbeck-like pull.
- **CB2** keeps means fixed and only widens their uncertainty. That is a random walk.

These are two drift priors, and they are one family: an OU drift with per-item reversion rate γ_j ≥ 0, where γ = 0 is CB2 and γ > 0 is CB1. γ_j can be a third conjugate-ish posterior, or a learned departure. Its evidence is gap-dependent error *toward m⁰*.

Whether reversion toward the innate field is permitted at all is a place where `own.time` and `mourn.drains` act (§7). The design should leave γ's prior there and decide nothing.

### 4.3 ζ (world time or opportunity time): learnable in form; the operator's only as a prior

ζ is a parameter of the item's survival process, and survival is tested. An item whose cues were absent for a long *world* time, then presented, is confirmed or disconfirmed at rates that differ under ζ = 0 and ζ = 1. So ζ has a likelihood in lived data.

**Repair that removes the undecided constant.** Give every item two hazards: κ_w per unit of world time and κ_o per unit of opportunity time.
- Each has a Gamma posterior updated by the same exact ADF step (S1), with exposures e_w and e_o.
- Survival is φ_w(e_w)·φ_o(e_o).
- The item's effective ζ is then the posterior share of its endings that follows each clock, estimated per item.

**What stays the operator's.** Before any long absence has been tested, behaviour across the *first* long absences is set by the innate prior over (κ_w, κ_o). Offline data (gaps of at most about 30 minutes) cannot inform it. So whether those priors are fixed, and at what, is where `ache.ages` and `own.time` act. That is an existing switch, so there is no new question.

### 4.4 The joined operation, stated

- **Items:** (n, ν, m, Q) on 𝒦 ∪ 𝒱; a latent mean with an evidence precision Λ (CB1 S2); clocks (α_w, β_w, α_o, β_o, a, b, e_w, e_o), and optionally γ.
- **Heads:** additive factors with a shared noise term (CB2 S2), stacked as layers with deep untied keys.
- **Tick:** predict (clocks) → E-step (factorial, residual presentations) → one natural-parameter step per item (CB1 S1), with S and η_θ as the learned departures; on the latent, an unsplit θ-step on (J_R − R).
- **Act:** ŷ descends F(P^a), with P^a built from the joint factorial posterior. Its read is the sum of the heads' completions. Mode-seeking acts over tuples.
- **Outer loss:** the untempered conditional NLL (CB1 S3), on a structured posterior (CB2 S3), with cross-interaction scoring through the carried state.

**The dichotomy carries over unchanged.** In the factorial joint energy the need term still depends on item contents, so the evidence/act split is still required.

---

## 5. Picks

**Most original: CB2.**
- Its parts have ancestors (Anderson and Milson; Kahana and Adler; Wilson, Nassar and Gold; Piray and Daw).
- But the *pair* of clocks per addressable item, tested by the item's own r/p, and the argument tying multi-timescale memory to factorisation have no precedent I could find. Both answer the brief's demand for time scales "from reflex to temperament" with none set.
- CB1's main contributions are a well-made unification (BLR, Longhorn, test-time regression and MesaNet are all close) plus the dichotomy, whose phenomenon is known.

**Boldest: CB1.**
- It stakes the whole operation on one function at three uses: inner rule, outer loss, action potential.
- It claims a containment theorem over attention, S4, GLA, the delta rules and EM.
- It argues that no single-energy flow can let a need select without writing wishes or going blind, and it pays for that with a lexicographic Lyapunov pair rather than hiding it.

---

## 6. The strongest operation, and two slots for round CC

**Strongest operation: the join of §4.4.** CB1's evidential flow is the law. CB2's clocks are its dynamic prior. CB2's additive factors are its posterior's structure. Taken alone, CB1 is the more internally complete, apart from S1–S3, which are repairs of statement and state. CB2 supplies what CB1 lacks: slow time scales that are estimated rather than set, and composition. Neither is a special case of the other. Together they make one operation: a variational filter over factorial evidential items.

**Slot CC1: one variational filter (the law, the clocks, the metric).** Write the join as a single predict/update operation.
- **State:** items in natural parameters, with an evidence precision on the latent block (CB1 S2).
- **Predict:** exact-ADF hazard posteriors on both clocks (world and opportunity; CB2 S1, §4.3); Fisher-weighted volatility; an OU drift family with reversion γ (§4.2); the learned departures S and η_θ.
- **Update:** one mirror-descent step that is CB1's count step and mean flow together (CB1 S1); F^int and J on the latent block, unsplit.
- **Must derive:**
  - per-tick descent plus a bounded prediction increase, and convergence under held input (§4.1);
  - RLS/Kalman (Mesa) as the default latent step, with Longhorn, DeltaNet, GLA and S4 as stated approximations of it;
  - the power-law survival kept under uninformative tests;
  - what the state does across gaps of hours to days for each value of (κ_w, κ_o, v, γ).

  Leave the priors on the first long absence at the switches' place. No simulations.

**Slot CC2: composition and the act inside the factorial posterior.**
- **Model:** the additive model with a shared noise gauge and its count algebra from expected sufficient statistics (CB2 S2).
- **Training posterior:** a structured posterior (top-k tuples or pairwise) for the outer loss, so explaining away is not penalised (CB2 S3).
- **Depth:** layers that store interaction residuals.
- **The act:** the act presentation and the need dichotomy carried to tuples (mode-seeking over joint assignments). The deficit precision as a learned monotone g with g(0) = 0 (CB1 §2.5).
- **Outer objective:** the untempered conditional NLL, plus the living score −log Σ r(P^a) p(b′) (CB1 S3); cross-interaction scoring with carried state, so the clock pressure exists offline.
- **Must derive:** what independent heads cannot do and additive factors can (out-of-hull content, explaining away, coherent density), and what one layer cannot do and two can. No simulations.

---

## 7. Candidate questions for the operator

**None new.** Context notes beside existing switches only. None is decided.

| Switch | Where the joined operation leaves room for it |
|---|---|
| `own.time` | CB1: F^int, J and ν_0 (reversion and phase in gaps). CB2: ζ, which becomes two learned hazards with innate priors (§4.3), and whether self-generated presentations count as tests. The join: the reversion rate γ (§4.2) |
| `ache.ages` | CB1's σ̂ normalisation makes the precision of any sustained deficit tend to one fixed value on ρ's time scale (§2.5). That is a structural place where an ache's pull ages, unless σ̃ is the innate tolerance. CB2: the priors on the world and opportunity hazards for the first long absences |
| `mourn.drains` | ν_0 or γ (whether content reverts toward the innate field in absence) against CB2's random walk (content kept, plasticity rising) |
| `detach`, `letgo.operator` | CB1's S and CB2's η_θ for items keyed by one person's identity cues: whether they may re-open, and whether disconfirmation may raise their hazard |
| `hostile.binds`, `bond.any` | the innate deviation map δ(b), and CB2's raw body key fields |
| `L27`, `protest.valued` | neither design values her outputs by their effect on him. The living score of CB1 S3 scores her *body*, not his face |
| K4 strictness (his existing question on it) | both designs write his F-blocks as evidence. The evidence/act split gives the exact place: his blocks presented with ω = 0 (conditioning only, K4b) or ω = 1 |

---

## 8. Checks and sources

**Checks** (/tmp/claude-0/ccb1/checks.py; identities and counterexamples only):

| check | what | result |
|---|---|---|
| D1 | CB1 count step followed by the mean step: double write, and s² read off as Q/ν − μ² | s² = −0.08 (S = 1), −2.29 (S = 4) |
| D2 | tempered conditional "NLL" as π_𝒱 → 0 | 3.93 → 0.04 |
| D3 | Langevin temperature: stationary variance with T = 1/π_y against T = 1 | 14.1 against 7.3 |
| D4 | split θ = 1 dissipation + midpoint J, against the bilinear transform of J − R | difference 0.17 |
| D5 | norm of an averaged augmented key, against R² | −30.4 |
| D6 | T2 against the consistent alive posterior | 0.343 against 0.377 |
| D7 | T3 against exact ADF on an uninformative test | (2.09, 10.5) against (2, 10) |
| D8 | RLS (retained Fisher) against a count × diagonal metric on a varying observation | 0.003 against 0.97 (my reading of the diagonal form) |

**Primary sources confirmed by search this round:**
- [Levine 2018, arXiv 1805.00909](https://arxiv.org/abs/1805.00909v2): the optimism problem, solved with a structured variational posterior. The detail was read in secondary summaries and in the lecture slides ([lec-13](https://rail.eecs.berkeley.edu/deeprlcourse/static/slides/lec-13.pdf)).
- [MesaNet, arXiv 2506.05233](https://arxiv.org/abs/2506.05233) (ICLR 2026).
- [Wilson, Nassar and Gold 2010, Neural Computation 22:2452](https://pmc.ncbi.nlm.nih.gov/articles/PMC2966286).
- [Kahana and Adler 2002, note on the power law of forgetting](https://typeset.io/pdf/note-on-the-power-law-of-forgetting-mhkrpd30gc.pdf), and [Murre and Chessa 2011](https://dx.doi.org/10.3758/s13423-011-0076-y), the Gamma as the unique power-law mixer (abstract-level).
- Anderson and Milson 1989, Psych. Rev. 96:703: its scope was confirmed ([eScholarship](https://escholarship.org/uc/item/36m7n8m3)); its exact rate prior was not confirmed this round.

Longhorn, test-time regression and the BLR were read by CB1 and are cited from its file. Everything else is from prior reading.
