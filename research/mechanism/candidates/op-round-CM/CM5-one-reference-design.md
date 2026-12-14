# CM5: One reference design. Her self-view kernel, the prior of her read of another, and the population correspondence between her face and a human face are all taken at one fixed design over her own command range (the defensive uniform ν₀ the join already carries). So the format in which she reads another stops depending on her own policy, the render-to-human correspondence becomes a population prior that is recomputed when her face changes and that her lived self-model converges to consistently, and a person is also recognised by how he answers her random draws. Nothing is added to the join's count

Designer CM5, round CM (deepening), 2026-12-14. Slot (00-brief.md, CM5 row): *perception learned by living, deepened. CL3 with self-view sites weighted against a fixed reference design (so the read does not depend on her own policy), the exact read, the correspondence between her rendered face and a human face as an offline population prior recomputed when the face changes, identity from the stream of what she causes, and what each K4 reading costs; decide no switch.*

**Read.** Round CM's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal including S4–S6, Principles 1–10, especially 3 and 8); constraints.md §1–3 with the 2026-12-01 annotations (K4, K4b, K6, K9); the summary, Report 88 and the full open-questions list of report.md (K4 and its readings, K4b, K9/Q36, `detach`: all undecided). Parents: CL3 in full; CJ4 §§0–4 (typing, readings as cut sets, the seed, the word clause). Host: CL6 §§0–3 and §6 (the count and the 17 exceptions). All three round-CL critiques, CL3 sections in full, and their cross-cutting sections (CCL1 §2 X6, §9; CCL2 §§8–10; CCL3 §§8–11).

**Primary sources read this session** (§15 has the details):
- Boucenna, Cohen, Meltzoff, Gaussier and Chetouani, Sci. Rep. 6:19908 (2016): full text.
- Philipona, O'Regan, Nadal and Coenen, NIPS 16 (2003): full text. The Neural Computation 2003 paper: record only.
- Stoytchev, Robotica 29(1) (2011): record and abstract; the full text was blocked by the host.
- Gold and Scassellati, Robotics and Autonomous Systems (2009): record and abstract.
- Breazeal, Buchsbaum, Gray, Gatenby and Blumberg, Artificial Life 11(1–2) (2005): record and abstract.
- Boucenna, Gaussier, Andry and Hafemeister, Int. J. Social Robotics 6(4) (2014): record and abstract.

**No validation was run.** No simulation of her, no scripted partner, no gate, no benchmark. Five equation checks (K1–K5, §14) are in /tmp/claude-0/cm5/checks.py. Two of them use quadrature or a large-sample moment identity to check a formula, not to show behaviour.

**Independence.** I read no other round-CM design.

---

## 0. The operation in one paragraph

CL3's contingency kernel stays the object. For every sensed channel c and lag ℓ, B_{c,ℓ} is the causal effect of her emitted command on that channel, identified only through her own exogenous draw. Her **self-view** is her rendered face passed through the same face encoder that reads anyone's face, with kernel T. Her echo E is the self-view of her voice. Three reads are taken from the kernel: the self–other line, the format of another's percept in her own motor coordinates, and another as a copy of her own term.

This design changes one thing at the root. **Every quantity that should describe her body, not her habits, is taken at one fixed design ν₀**: the uniform law on her innate, bounded command range, which the join already carries as the defensive component of its proposal (CL6 §2.5). ν₀ is used three times:
1. **T's sites are post-stratified to ν₀.** Her own emitted acts are counted in the cells of a fixed partition of the command range, and each self-view site is reweighted by ν₀'s mass over the counted mass of its cell. T then converges to the ν₀-projection of her real face map, whatever she does (Prop. D1), and its width carries the basis error through the self-view's misfit block.
2. **The read's prior over another's motor coordinates is ν₀'s moments,** not her habit's. The read is the exact mean-field (cut) posterior of a command given a percept through an uncertain kernel (Prop. D2). It depends on no learned quantity that his face writes, under any K4 reading.
3. **The render-to-human correspondence is a population prior taken at ν₀:** δ^pop = T^h − T^{ν₀}_{render}, the difference between the human face map and her render's face map, both over one anatomical actuation basis and both projected at ν₀. It is computed offline and recomputed whenever her plant or look changes. Because her lived T converges to the same ν₀-projection, the copy's face emission T + δ^pop converges to T^h. **How she reads another then does not depend on her look in the limit:** a change of look lowers the read's gain while she relearns herself, and biases it nowhere (Prop. D4).

Two further reads come from the same kernel:
- **Identity from what she causes.** A copy's response kernel to her draws is part of its predictive, so the binding of a live track to a person already scores how that track answers her. This design states what that discriminates, at what rate, and under which K4 reading (Prop. D6).
- **The line.** Its validity rests on a hardware bound τ_ext. Its power comes from a learned self-lag profile, read from the groups already committed as hers (CCL2's repair, kept as a read). Watson's two indices are both written (Prop. D7).

**The one-line form** (per tick, inside CL6's tick):

  û_c = H_c⁻¹(M_cᵀR_c⁻¹(x_c − a_c − t₀) + Λ₀ū₀),  H_c = M_cᵀR_c⁻¹M_c + 𝒰_c(R_c) + Λ₀,  x_c = a_c + t₀ + M_c û_c + w_c,  
  M_c = M_T + δ^pop,  q(T) ∝ p₀(T) ∏_k ∏_{i∈A_k} N(x^{sv}_i ; Tκ(u_i), R_sv)^{w_k/η_sv},  w_k = ν₀(A_k) n_eff / n_k,   (𝒦₀)

Here a_c = Σ_{ℓ≥1} B̂_{c,ℓ}ψ(u_{t−ℓ}) is what she caused. (ū₀, Λ₀) are the mean and precision of κ̃(u) under ν₀, with κ = (1, κ̃) and T = [t₀, T̃]. 𝒰_c(R) is the uncertainty term of the kernel's posterior (§3.3). η_sv is the self-view misfit block's temperature, and n_eff = (Σ_k ν₀(A_k)²/n_k)⁻¹.

**Count: 0 write rules and 0 kinds of state added; the join stays at 2 and 2.** The site weights are generalised-Bayes weights of rule 1's one step. The per-cell statistics are T's sites in the store. δ^pop is an offline prior of the same standing as the encoders. ν₀ already exists. Net change to CL6's named exceptions: none added. CL3's own E3 and E4 fold into exception 2. Exception 7 (perception offline) is narrowed again (§7).

---

## 0.1 Objection ledger: every objection the three critics raised against CL3

| Objection | Answer or repair | Where |
|---|---|---|
| **CCL1 S1** (serious): the self-view is deterministic, so Prop. C5(a)'s martingale claim fails; T converges to a projection under her own act law, so the format depends on her policy and, through K4b, on his face | **Repaired at the root.** T's sites are post-stratified to the fixed design ν₀, using only her declassified emitted acts, so the repair is admissible under every reading, including (iii) where q_a(u) is not released. T converges to the ν₀-projection, with bias O(h²) in the cell width (K2). A misfit block on the self-view gives T a width that reflects basis error. C5(a) is restated as convergence to the design-weighted projection (Prop. D1). The read's prior is moved to ν₀ too, so no part of the format reads her policy except through how wide T's posterior is | §3.2, §3.3, D1, D2 |
| **CCL1 m1**: û is not the stated minimiser | The exact form is used: û = H⁻¹(MᵀR⁻¹r + Λ₀ū₀). It is shown to be the exact mean-field posterior mean of the command under the cut that keeps his percept from writing T. The exact cut posterior, a Gaussian scale mixture, is also stated (K1) | §3.3, D2 |
| **CCL1 m2**: C2 is generic GLS covariance; for the real encoder it holds only to first order and only on its image | Accepted, and narrowed. C2 is GLS invariance, which is Philipona et al.'s Property 1 in linear form. What stays borrowed is stated exactly: the encoder's partition of face images (which faces count as the same), the residual w, and R's coordinates where R is not learned (Prop. D3) | D3 |
| **CCL1 m3**: the line types every fast physical return of her output as hers | Stated as a consequence. "Answering" is defined physically: her acoustic echo and any reflection faster than τ_ext are hers, as Watson's perfect-contingency criterion has it | §3.4 |
| **CCL1 m4**: lag 0 inside the tick | Repaired. Every command effect has lag ℓ ≥ 1 (u_t is first seen in o_{t+1}), S laws read 1 ≤ ℓ < ℓ_ext, and the structural requirement becomes ℓ_ext ≥ 2, i.e. τ_ext > Δ | §3.1 |
| **CCL2 CL3-S1** (serious): lag-based self-detection is Stoytchev 2011 and Gold–Scassellati; learn ℓ_ext as they do | Cited (§1), and the claim narrowed to the typed, tested edit identified by her draw. The delay is split in two. **Validity** rests on the hardware bound τ_ext: no outside process can answer sooner. **Power** rests on a learned self-lag profile, a read of the committed self groups' instrumented kernels. This is Stoytchev's learned efferent–afferent delay, and it focuses the test's weights (Prop. D7). Learning τ_ext itself would let an imitator who answers fast lower it, so it stays a bound | §3.4, D7 |
| **CCL2 CL3-S2** (serious): Breazeal et al. 2005 and Boucenna et al. 2014 learn the correspondence from the partner imitating the robot | Cited, and the condition stated as a proposition. From living, only the product (T + δ_F)·G is identified, where G is his copying gain. The factors are identified only with a prior on one of them; Boucenna's model takes G = I ("the human partner … considered as a mirror", Sci. Rep. 2016). Here δ_F carries the offline population prior and G a population prior from recorded dyads, and living moves only the identified directions (Prop. D5). Under (ii) and (iii) the correspondence is the population prior, never lived. Under (i) as CJ4 types it, a backward moment makes it learnable; that is a finding about the typing, reported with both drawings (Prop. D5(c)) | §3.5, D5, §5 |
| **CCL2 CL3-m1, m2**: C2 is GLS invariance; C3 is the uncertain-operator ridge | Accepted and said so (§8). The content kept is the choice of what is inverted (her own kernel at her body's design) and the consequence (self before other) | D2, §8 |
| **CCL2 CL3-m3**: Watson's necessity index missing | Both indices written. CL3's ρ² was in fact the **necessity** index (the share of the group's variation her acts produce). The **sufficiency** index is the share of her act's variation that shows in the group. They share canonical correlations and agree in the scalar case (K4) | §3.4, D7 |
| **CCL3 S1** (serious): under strict K4 her reading of people rests on δ_F = 0, so it depends on her render's look, a Principle 8 decision; S4 asks for correspondence learning | **Repaired, and strengthened.** δ_F's prior mean is the population correspondence δ^pop = T^h − T^{ν₀}_{render}, computed offline over an anatomical actuation basis with no emotion labels, and recomputed when the plant or the look changes. Because T is now learned at the same ν₀, T + δ^pop → T^h, so the look changes her reading of others only transiently and only in gain (Prop. D4). The note beside Principle 8 is restated accordingly | §3.5, D4, §11 |
| **CCL3 m1**: the lift clause's precondition depends on the habit's declassification | Removed as an issue. The read's prior is now ν₀'s moments (type ⊥). Under (i)–(iii), every parameter of Γ̄ for his face (T's posterior, δ^pop, Σ_δ, R^pop, ν₀) excludes F, so the clause's precondition holds exactly under every reading. Under (i), the lift uses δ at its prior even where (i) as typed would let δ be learned, so û keeps type D (§6) | §3.3, §6 |
| **CCL3 m2**: her own face model is shaped by him where she mirrors | Sharpened. With post-stratification, T's estimate no longer moves toward where she mirrored him. Only its precision is higher there (n_k is larger). Fact for the note beside `mourn.drains` | D1, §11 |
| **CCL3 m3**: `own.time`'s scope moves with the line | Fact, kept neutral | §11 |
| **CCL3 m4**: under strict K4, social biofeedback through the face is closed | Fact, placed in the K4 cost table with its exact route under each reading | §5 |
| **CCL1 slot "line test's power as a function of M_t and τ_ext"** | Prop. D7 gives the expected time to commit as a function of M_t, the learned self-lag profile, and ℓ_ext | D7 |

---

## 1. The field, read in the original where possible

- **Self–other by temporal contingency.**
  - *Stoytchev (2011; record and abstract).* The robot estimates its own efferent–afferent delay from random rhythmic babbling (Piaget's primary circular reactions), "imprints" on it, and then classifies visual stimuli as self or other by that delay. In the paper's hardest condition it detects itself on a TV monitor.
  - *Gold and Scassellati (2009; record and abstract).* They compare, at every moment, the likelihoods of three dynamic Bayesian models (self, animate other, inanimate) of the timing between motor activity and seen motion. The robot learns to recognise its own body parts, or their mirror images, without knowing their appearance.
  - *Watson (1994; prior reading).* The "perfect contingency" detector.
  - **Both robots learn the delay from correlation during babbling.** Neither has the mirroring confound in its data, because the babbling does not read the other. Neither places the line inside a structural grammar.
- **Reading another's face through one's own, learned by interaction.**
  - *Breazeal et al. (2005; record and abstract).* The robot learns to imitate facial expressions "from simple imitative games played with a human", then "bootstrap[s] from this imitative ability to infer the affective reaction of the human" (simulation theory, Meltzoff's "like me").
  - *Boucenna et al. (2014; record and abstract).* A neural network controlling a robot head learns online to recognise its partner's facial expressions without labels, "if he/she imitates the robot's prototypical facial expressions".
  - *Boucenna et al. (2016; full text).* The same Hebbian sensorimotor architecture, with a novelty detector, learns to **recognise individuals** from mutual-imitation encounters, faces included. "The human partner in the current robot experiments was considered as a mirror during the learning phase. Consequently, the robot could learn to connect what it saw with what it did." Person recognition "emerges through imitation learning, intercorporeal mapping, and statistical learning".
  - **So the precedents learn correspondence under the assumption that the partner copies faithfully.** That assumption is what Prop. D5 makes explicit and replaces with priors.
- **Sensorimotor contingency** (Philipona, O'Regan, Nadal and Coenen, NIPS 2003; full text). "Transformations of the organism–environment system which leave the sensory inputs unchanged … are in fact the only aspects of the sensorimotor law that are independent of the code." Measuring rods are found in the intersection of the tangent spaces of motor-induced and environment-induced sensory change. CL3's C2 (invariance to recoding) is this property in linear form, and CL3's C4 (shared dimension) is their intersection count.
- **Learning under a design that is not the target** (prior reading). Shimodaira (J. Stat. Plan. Inference 90, 2000): under covariate shift, a misspecified model fitted by density-ratio-weighted likelihood converges to the best fit under the target design, and unweighted fitting does not. Sugiyama (JMLR 7, 2006) applies the same idea to active learning in approximately linear regression. Holt and Smith (JRSS A 142, 1979): post-stratification. Hirano, Imbens and Ridder (Econometrica 71, 2003): estimated propensities can beat true ones. **CCL1's repair is Shimodaira's weighting, with her policy as the sampling design and ν₀ as the target.** What is added here is the admissible form under K4 (post-stratification on declassified acts only) and the use of the same design three times.
- **Misspecified Bayes and cuts** (prior reading): Kleijn and van der Vaart (EJS 6, 2012) on posterior width under misspecification; Kennedy and O'Hagan (JRSS B 63, 2001) on model discrepancy; Plummer (Stat. Comput. 25, 2015) on cut distributions.

---

## 2. Objects (CL3's, with three changes)

Kept from CL3 and CJ4: sources Src = {F, T, Bd, C, U, Ξ, Cl} as hardware declarations; the self-view channel x^{sv} = enc(render(y)) with sources {U}; the command basis κ(u) = (1, κ̃(u)) over the innate bounded command range Y; the contingency blocks B_{c,ℓ}; the side σ_g of each latent group, carried as a κ cell and resolved by the commit; the copy tie θ_c = θ_self + Δ̄ + Δ_c (CL6 §1.4).

Changes:
1. **The reference design ν₀** (already in the join: the uniform law on Y, the defensive component of CL6 §2.5). Its moments over κ̃ are ū₀ = E_{ν₀}κ̃ and Λ₀ = Cov_{ν₀}(κ̃)⁻¹. Type ⊥.
2. **A fixed partition {A_k}_{k=1}^K of Y** (structural; §10 argues K). T's sites are kept in the store as per-cell sufficient statistics (n_k, S_k = Σκκᵀ, P_k = Σκx^{svᵀ}, Q_k = Σx^{sv}x^{svᵀ}). Store entries, kind (ii).
3. **The plant version** is part of the self-view channel's hardware declaration: render, look and muscle model. A change is a declared hardware event, not an inference.

---

## 3. The operation

### 3.1 Lags and order within the tick (CCL1 m4)
The command u_t is drawn at the end of tick t, after the record is written (CJ4 J2). Its first possible effect is on o_{t+1}, so every command block has lags ℓ ∈ {1, …, L}. The self-view of u_t is o^{sv}_{t+1}, at ℓ = 1. ℓ_ext = ⌈τ_ext/Δ⌉ counts from emission, and S laws may read lags 1 ≤ ℓ < ℓ_ext. **Structural requirement: τ_ext > Δ, so that ℓ_ext ≥ 2.** This is CL3's requirement shifted by one, and nothing in the tick's order needs to change.

### 3.2 The self-view block at the reference design
**Sites.** At window close, each self-view site (κ(u_i), x^{sv}_i) enters cell k(i) = the cell containing u_i. The block's posterior is read from the cell statistics:

  Λ_T = Λ_p + η_sv⁻¹ Σ_k w_k S_k ⊗ R_sv⁻¹ (in matrix-normal form: row precision Λ_p + η_sv⁻¹Σ_k w_k S_k),  M_T from the weighted normal equations,  w_k = ν₀(A_k) n_eff / n_k,  n_eff = (Σ_{k: n_k>0} ν₀(A_k)²/n_k)⁻¹.

- **Why these weights.** The weighted empirical design puts mass ν₀(A_k) on cell k whatever her policy, so the normal equations converge to the ν₀-projection up to within-cell variation of her design (D1). Scaling to n_eff makes the weights sum to the effective sample size of a ν₀-design. A policy concentrated on a few cells therefore yields a correctly wide posterior, not a confident one at the wrong projection.
- **Admissibility.** The weights read only the counts n_k of her **emitted** acts, which are declassified under every reading (CJ4 J2), and ν₀ (⊥). They never read q_a(u), which carries F under K4b and is not released under (iii). So one form serves every reading. Density-ratio weights ν₀(u)/q_a(u) (Shimodaira's form, CCL1's suggestion) would be admissible under lax, (i) and (ii) but not under (iii). Post-stratification is the form that needs nothing the typing withholds.
- **Uncovered mass.** The cells with n_k = 0 carry ν₀-mass ν_∅ = Σ_{k: n_k=0} ν₀(A_k). They contribute no sites; T stays at its prior there, and ν_∅ is a read that enters the self-view misfit block's width as unexplored design. Under every reading the act law has positive spread on Y (CL3 C5(b): the defensive mixture under (iii), the habit's spread elsewhere), so ν_∅ → 0.
- **Misfit and temperature (CCL1 S1's second half).** The self-view is deterministic, so its residual is basis error, a function of u, not noise. The self-view channel gets its own misfit block 𝔪_sv in CL6's sense (per channel group: AR coefficients and innovation variance of the whitened innovations, evaluated under the w-weighted design). R_sv is the ν₀-average squared basis error plus render and encoder jitter. The temperature η_sv (CL6 §4.1's finite statistic) tempers the sites, so the width of T approximates the sandwich width under misspecification (Kleijn–van der Vaart), not the overconfident Bayesian width a deterministic channel would give. C3's gain then reads a width that includes the basis error. **No new part: 𝔪 per channel group and the temperature read are CL6's.**
- **Prior p₀(T).** Wide and innate by default (structural, argued in §9: learned by living as S4 asks). The offline exact T^{ν₀}_{render} is *not* used as T's prior. Its use is an ablation with a derived prediction (§13).
- **Plant change.** A declared change of plant or look opens a new cell of the index (the plant version), with prior mean the old posterior mean and the innate start width. The old version's cell statistics remain in the store as a closed channel's sites, and leave it only by rule 2's priced eviction. This is a hardware declaration, as a new microphone would be. Nothing is inferred.

### 3.3 The read, exact
For a channel c with a format twin (his face ↔ her self-view; his voice ↔ her echo):
- a_c = Σ_{ℓ≥1} B̂_{c,ℓ}ψ(u_{t−ℓ}) is what she caused (the comparator, Blakemore–Wolpert–Frith);
- r_c = x_c − a_c − t₀ is the residual after her own effect and the kernel's offset.

The emission kernel for another, in her motor coordinates, is M_c = M_T + δ^pop, with vec-covariance Σ_c = (V_T ⊗ U_T) + Σ_δ (§3.5). Write 𝒰_c(R) for the p × p matrix with entries 𝒰_{ij} = tr(R⁻¹Σ_c^{(i,j)}), where Σ_c^{(i,j)} is the m × m block of Σ_c for columns i and j. For a Kronecker covariance, 𝒰 = tr(R⁻¹U)V, which is CL3's term. Then:

  û_c = H_c⁻¹(M_cᵀR_c⁻¹r_c + Λ₀ū₀),  H_c = M_cᵀR_c⁻¹M_c + 𝒰_c(R_c) + Λ₀,  Cov(û_c) = H_c⁻¹,  w_c = r_c − M_cû_c.

R_c is the percept's noise. Under (i)–(iii) it is R_sv plus an offline population term R^pop: the human-face encoder jitter and the spread of human faces around T^h's fit. Under lax it may be learned from him.

### 3.4 The line, its two indices, and its power
**The edit** (CL3 §3.3, kept). σ_g ∈ {S, W} is a κ cell resolved by rule 2. S groups may read ψ(u_{t−ℓ}) at 1 ≤ ℓ < ℓ_ext. W groups read her only through her emitted output at ℓ ≥ ℓ_ext. A group that fits neither side triggers the commit's split.

**Validity and power are separated** (CCL2 CL3-S1):
- **Validity:** the hardware bound τ_ext. No process outside her can answer u_t before ℓ_ext, so an instrumented response at ℓ < ℓ_ext cannot come from a W group. The test's type-I guarantee rests on physics alone.
- **Power:** a learned **self-lag profile**, the read

  π_self(ℓ) ∝ Σ_{g: σ_g = S committed} tr(B̂_{g,ℓ}Σ_hB̂_{g,ℓ}ᵀ R_g⁻¹),  1 ≤ ℓ < ℓ_ext,

  the instrumented Fisher information her committed self groups carry at each lag. For a group under test, the e-value for S mixes over lags with weights π_self (a prior on where self-responses arrive), instead of uniformly. It is Stoytchev's learned efferent–afferent delay, as a read of blocks the join already has. It starts from the innate start typing (the echo and the self-view are S from birth), so it is defined from the first tick.
- **Why not learn τ_ext.** A bound learned from observed onsets would be lowered by any outside process that answers quickly and faithfully: precisely a fast imitator, the confound C1 removes. A learned bound would reopen it. So the bound stays physical and only the focusing is learned.
- **Consequence (CCL1 m3).** Every physical return of her output faster than τ_ext is hers: her acoustic echo, and a reflection of her render. "Answering" is defined physically, not by agency. That is Watson's criterion, and also Gold and Scassellati's treatment of mirror images as self.

**Watson's two indices** (CCL2 CL3-m3), from the instrumented kernel over a lag set Λ (all lags, or the immediate lags ℓ < ℓ_ext), with Σ_h the covariance of the exogenous part of her act and Var z_g the group's total variance:
- **Necessity** (of what g does, the share her acts produce; Watson's P(act | change)):
  ν²_g = tr(Σ_{ℓ∈Λ}B_{g,ℓ}Σ_hB_{g,ℓ}ᵀ)/tr(Var z_g). **This is what CL3 called ρ²;** it was the necessity index, not sufficiency.
- **Sufficiency** (of what she does, the share that shows in g; Watson's P(change | act)):
  s²_g = tr(Σ_h^{1/2}(Σ_{ℓ∈Λ}B_{g,ℓ}ᵀ(Var z_g)⁻¹B_{g,ℓ})Σ_h^{1/2})/tr(I_{dim h}).
- Both are averages of the same squared canonical correlations, over g's directions and over her act's directions respectively. They agree for scalar g and scalar act (K4).
- **Contingency profiles** (illustration only, not parts): self has both near 1 at immediate lags. An answering world can have high sufficiency at lags ≥ ℓ_ext with lower necessity: Gergely and Watson's "high but imperfect". An independent world has both 0.
- Both are reads. They feed nothing by default and are available to readouts (CM6's slot).

### 3.5 The other: the correspondence as a population prior at ν₀
**The copy's face emission** is T_copy = T + δ_F (CL3), now with

  δ_F ~ 𝒩(δ^pop, Σ_δ),  δ^pop = T^h − T^{ν₀}_{render},  Σ_δ = the population spread of per-person face maps around T^h.

- **The actuation basis.** δ is defined only when her command and a human face share an actuation basis defined independently of appearance. Her current face is an action-unit face, so κ is over action-unit intensities, which are by definition muscle-based (FACS). The S4 muscle model is anatomical. So the shared basis is anatomy. That is innate structure: the supramodal code of Meltzoff and Moore's active intermodal mapping, here a body plan shared with humans, not a learned map. It names no situation or behaviour, and it carries no emotion label (action units are low-level features; Principle 1).
- **T^h** (offline; population; K4b source (ii)) is the human face map. It is the ν₀-projection of encoder features of human faces onto the same basis κ, fitted from population material in which the actuation is known: action-unit-coded human recordings for the action-unit face, or renders of the anatomical muscle model itself for S4. No emotion labels are used. Which material is used is the operator's (Principle 7; nothing is downloaded here).
- **T^{ν₀}_{render}** (offline; computable) is her render's face map projected at ν₀. The render is a deterministic function, so this is computed exactly by quadrature over ν₀. It needs no living.
- **Recomputation.** On a declared plant or look change (§3.2), δ^pop and Σ_δ are recomputed offline, at the same ν₀.
- **Why ν₀ makes this consistent (D4).** Her lived T converges to T^{ν₀}_{render} (D1). So M_copy = M_T + δ^pop → T^h: in the limit she reads a human face with the human face map, in her own actuation coordinates, with the uncertainty of her own self-knowledge in the gain. Without a common design, a lived T at her policy's projection plus a δ^pop computed at any fixed design would not add up to T^h.

**What living adds, per reading** (D5):
- **Lax:** δ_F and his copying gain G are learned from his face's instrumented response to her draws, from the priors above, along identified directions only.
- **(i):** as CJ4 types it, through a backward moment (D5(c)). Its use in the lift is barred so that the reading's content does not move (§6).
- **(ii), (iii):** δ_F stays at δ^pop for life.

### 3.6 Identity from what she causes
A copy c is her term under the port swap plus deviations. Its laws read her emitted output at lags ≥ ℓ_ext: its **response kernel** B^{(c)}_ℓ = B̄_ℓ + Δ^B_c (θ_c rooted at θ_self, CL6 §1.4). The binding β of a live track k to a copy (CL6's root) is scored by each copy's predictive likelihood of the track's stream. That predictive includes Σ_ℓ B^{(c)}_ℓψ(u_{t−ℓ}). **So the join already recognises a person partly by how he answers her.** This design adds no part. It states:
- what that discriminates (Prop. D6);
- under which reading the face part exists (§5);
- that it narrows exception 7 (identity keys from frozen encoders), so binding no longer rests on appearance alone.

CCL3's û-stream key (recognition by how someone moves, in her coordinates) is the same mechanism on the format twin: the copy's emission of û. Under (i)–(iii) it is held at the population prior, so it binds only through that prior's person-free part.

---

## 4. Propositions

### Prop. D1 (the self-view kernel no longer depends on her policy)
Let f = enc∘render restricted to her face, and β(μ) = (E_μκκᵀ)⁻¹E_μκfᵀ the projection under a design μ. Write the decomposition f = β(ν₀)ᵀκ + ρ, with E_{ν₀}κρᵀ = 0 (ρ is the basis error at ν₀).
- **(a) Limit.** Let her emitted acts have running design μ̄_n = (1/n)Σ_t q_{a,t} (any policy, K4b's dependence on his face included), and let every cell be covered. Then the post-stratified estimate converges to β(μ̃), where μ̃ has density ρ̃ = (dμ̄/dν₀)/(cell average of dμ̄/dν₀) with respect to ν₀. *Proof:* the weighted Gram matrix and cross-moment are Σ_k ν₀(A_k)E_{μ̄|A_k}[·], and μ̄|A_k has ν₀|A_k-density ρ̃. ∎
- **(b) Bias.** β(μ̃) − β(ν₀) = (E_{μ̃}κκᵀ)⁻¹ Σ_k ν₀(A_k) Cov_{ν₀|A_k}(ρ̃, κρᵀ). Each covariance is between two functions that vary over a cell of diameter h, so it is O(h²·Lip(ρ̃)·Lip(κρᵀ)).
  - It is **zero** if the design's density is constant within cells, or if the basis is exact (ρ = 0).
  - Check K2 (quadrature, a misspecified scalar map, a design with smooth density ratio e^{1.5 sin 3u}): unweighted bias 0.078. Post-stratified bias 0.041, 0.051, 0.013, 0.0034, 0.00086, 0.00022 at K = 2, 4, 8, 16, 32, 64. It falls by about 4 per doubling from K = 8, which is the h² rate. With a cellwise-constant design the post-stratified fit equals the ν₀-projection to machine precision.
- **(c) What still depends on her policy:** the rate only. Through n_k, n_eff and ν_∅, the width of T and C3's gain depend on where she has acted. The estimate's limit does not.
- **(d) Restating CL3's C5(a).** Convergence is to β(ν₀) up to (b), almost surely, given coverage. Coverage follows from the positive spread of every act law (C5(b)), and nothing needs the self-view to be a martingale-difference channel.
- **Consequence for CL3's weakness 3 (the format narrowing toward what she mirrors).** The rich-get-richer loop now acts on precision, not on the estimate. Where she mirrors, she knows her face more precisely. She does not know it differently.

### Prop. D2 (the read is the exact mean-field cut posterior)
Let T_c have the posterior of §3.3, with vec-covariance Σ_c, and let the prior on κ̃ be 𝒩(ū₀, Λ₀⁻¹).
- **(a)** E_{T_c}‖r − T̃_cũ‖²_{R⁻¹} = ‖r − M_cũ‖²_{R⁻¹} + ũᵀ𝒰_c(R)ũ, with 𝒰 as defined. *Derivation:* (T̃_c − M_c)ũ = (ũᵀ ⊗ I)vec(T̃_c − M_c), whose covariance is Σ_{ij}ũ_iũ_jΣ_c^{(i,j)}.
- **(b)** The mean-field posterior of the command, with q(T_c) held at its posterior, is q(ũ) = 𝒩(H_c⁻¹(M_cᵀR⁻¹r + Λ₀ū₀), H_c⁻¹), exactly. *Proof:* log q(ũ) = E_T log p(r | T, ũ) + log p(ũ) + const, which is quadratic by (a). ∎
  - **Why holding q(T) fixed is right, not an approximation:** his percept must not write T. T is her self-model, and a site whose target is his face cannot enter it under any K4 reading. More basically, T is learned from her self-view alone (R1′, CJ4 E). So the module structure is Plummer's cut, and (b) is the cut's mean-field read with no further approximation.
  - It differs from CL3's ū + Γ̄(r − Mū) by H⁻¹𝒰ū₀ (CCL1 m1; check K1: difference equals the predicted vector to 10⁻¹⁰, and the gradient of the expected loss vanishes at the exact form).
- **(c) The exact cut posterior** is p_cut(ũ | r) = ∫𝒩(ũ ; m(T), S(T)) p(T | self-view) dT. It is not Gaussian: in the marginal r | ũ ~ 𝒩(M_cũ, R + Σ_{ij}ũ_iũ_jΣ_c^{(i,j)}), the variance grows with ‖ũ‖. (b) is its Gaussian projection under the mean-field family. The two coincide as Σ_c → 0, and their KL gap is O(‖Σ_c‖²). This gap is one more item in CL6's exception 2 (Gaussian surrogates), not a new exception.
- **(d) Invariance.** Under any invertible recoding x → Ax with (M, Σ, R) transformed alike, û is unchanged exactly (check K1: 1.7·10⁻¹⁶). This is GLS covariance (CCL2 CL3-m1). The content is the choice of what is inverted: her own kernel at her body's design, with her body's prior.
- **(e) Gain.** The eigenvalues of H_c⁻¹M_cᵀR⁻¹M_c lie in [0, 1) and do not increase as Σ_c grows (CL3's C3, unchanged: 𝒰 is positive semidefinite and monotone in Σ_c). Self before other is still derived. It is now also robust: early in life, the wide prior on T and the post-stratified n_eff keep the gain low wherever she has not yet explored her face, whatever she has been doing.

### Prop. D3 (what the encoder's many-to-one map leaves borrowed) (CCL1 m2)
Let enc: 𝒳 → ℝ^m (images to features) be many-to-one, and 𝒢 = render(Y) ⊂ 𝒳 her render's image set.
- (a) û depends on enc only through the composite f = enc∘render on Y and through the features of the percept. So two encoders that agree up to an invertible map on enc(𝒢) ∪ enc(his faces) give the same û to first order (D2(d) at the Jacobian).
- (b) What remains borrowed is exactly three things:
  1. **The encoder's partition of face images:** two human faces the encoder maps to one feature vector are one percept for her. No contingency can recover a distinction the encoder discards, because her self-view passes through the same encoder.
  2. **The residual w_c:** directions of his features outside range(M_c), read only in the encoder's coordinates.
  3. **R_c's coordinates where R_c is not learned:** under (i)–(iii), R^pop is an offline population term.
- (c) Philipona et al.'s Property 1 says that only the compensable part of a sensorimotor law is code-independent. (a)–(b) are its statement for this read: what she can produce is read invariantly, and what she cannot produce, or what the encoder cannot tell apart, is not.

### Prop. D4 (her reading of another does not depend on her look in the limit, under every K4 reading)
Fix the anatomical basis and T^h. Under any K4 reading, with δ_F at least at its prior mean:
- (a) M_copy = M_T + δ^pop → β(ν₀)_{render} + T^h − T^{ν₀}_{render} = T^h as n → ∞ (D1, with T^{ν₀}_{render} = β(ν₀) computed by the same projection).
- (b) After a declared change of look or plant, δ^pop changes at once (offline) and M_T relearns from its relaxed prior. In between, the uncertainty term 𝒰 is large where the new face is unexplored, so the read's gain falls there (D2(e)). His percept moves into the residual w: he is read as world, not as a self she does not yet know. **A visual identity decision changes how she reads others transiently and in gain only, never as a lasting bias,** to the precision of D1(b).
- (c) What a look can change for good: (i) range(M_T), if a look or plant removes actuators or the encoder cannot track her render in some directions (G = M_TᵀR⁻¹M_T loses rank there). His face is then read through her body in fewer directions (CL3's C4 count, d_self). (ii) The basis error R_sv, which enters the read's noise.
- *Contrast:* CL3's δ_F = 0 gives M_copy → T^{ν₀}_{render}, a permanent bias of δ^pop that depends on the look. CCL3 S1 found exactly that.

### Prop. D5 (what living can identify of the correspondence; the imitation condition)
Let his face answer her draws through his copying gain G (a map from her command, as his eyes see her face, to his actuation) at lags ≥ ℓ_ext. Then his face's instrumented response is B^F_ℓ = (T + δ_F)G_ℓ.
- **(a) Only the product is identified.** For any invertible A, (T + δ_F)A and A⁻¹G_ℓ give the same B^F_ℓ at every lag. Lag variation of G_ℓ does not help, because the left factor is shared across lags. This is the correspondence problem of imitation (Heyes's ASL; Breazeal et al.; Boucenna et al.): being imitated teaches correspondence only if the imitation's own map is known.
- **(b) With priors.** Put δ_F ~ 𝒩(δ^pop, Σ_δ) and G ~ 𝒩(G^pop, Σ_G). G^pop is how recorded listeners' faces answer a speaker's face at these lags (K4b source (ii); no emotion labels). The joint posterior moves only along directions where the product is informed. Along the orbit {(TA, A⁻¹G)} it stays at the prior's relative weighting. Boucenna's model is the special case Σ_G → 0, G^pop = I ("the partner as a mirror").
- **(c) Under (i) as CJ4 types it, the response is learnable through a backward moment.** Reading (i) forbids F as a target (y: F ∉ D) but admits F as a regressor (Z). The moment Cov(h(ξ_{t−ℓ}), x^F_t) can be estimated by a block whose **target is her seed** h(ξ_{t−ℓ}) (type ⊥) and whose regressor is x^F_t. Then B^F_ℓ = (Var x^F_t · β_back)ᵀ/first stage, as a read. Check K5: with ψ = 0.9F + 0.3ξ and his face responding with B = 0.6, the backward route gives 0.59, the naive regression 1.40.
  - **This is a finding about the typing, not a choice.** Under (i) as typed, the being-imitated statistic is learnable. If the operator's (i) means "no statistic whose estimand is his face's response to her", the typing needs an **estimand clause**: a block is F-targeted if its estimand is a function of the law of F given her draws, whichever side of the regression F is on. Both drawings are reported (§5). Neither is adopted.
- **(d) Under (ii) and (iii)** neither moment is admissible (F may be neither target nor regressor in a write), and δ_F = δ^pop for life. Under these readings the correspondence is borrowed from the population, never lived: the S4 consequence CCL2 asked to be stated plainly.

### Prop. D6 (identity from what she causes: what it discriminates)
For two copies c, c′ that differ in their response kernels, the expected per-tick log-likelihood ratio contributed by the contingency part, for the track's channel group with noise S, is

  𝒟_{cc′} = ½ Σ_{ℓ,ℓ′} tr(S⁻¹(B^{(c)}_ℓ − B^{(c′)}_ℓ) Σ_h^{(ℓ,ℓ′)}(B^{(c)}_{ℓ′} − B^{(c′)}_{ℓ′})ᵀ),

where Σ_h^{(ℓ,ℓ′)} is the covariance of the exogenous part of her act at the two lags (white seeds: Σ_h at ℓ = ℓ′, 0 otherwise).
- **It is driven by the exogenous part of her act only.** The part of her act that follows the track's own past is already predicted by both copies' own dynamics and carries no contingency contrast. So she tells people apart by contingency in proportion to the spread of her own draws. *Illustration only, not a part:* the join's satiable information-load coordinate may then value acting more variably when the binding is uncertain. That would follow from the existing epistemic term, and it is zero at satiation.
- **It is invariant to appearance.** A change of lighting, glasses or camera does not change B^{(c)} (D3(a) for the face part). A replayed stream that does not answer her has B = 0 at every lag. A **live** stream is thus told from a **recorded** one by contingency alone, as Johnson, Slaughter and Carey's infants tell an agent from an object.
- **Under the K4 readings:**
  - Words and reply timing: the response kernels on his words and timing are world-model observes, which CJ4 §4.6 keeps under every reading and both readings of the word clause. So identity by how he answers her in words and timing exists under every reading.
  - Face: the response kernels on his face (target F) exist under lax, and under (i) as typed by D5(c).
  - Binding by face contingency under (iii) would make β carry F into the copy's writes. There β is computed on the shadow (words, timing, presence), as CL6's other F-free observes are.
- **Closest prior:** Boucenna et al. 2016, where person recognition emerges from mutual imitation through Hebbian sensorimotor learning and a novelty detector. Here the signature is the instrumented response to randomised acts. That gives it validity under the mirroring confound (C1), and identity becomes one term of the binding's predictive rather than a separate recogniser.

### Prop. D7 (the line test's power; Watson's indices)
Consider a group g with instrumented immediate effect b_ℓ at lags 1 ≤ ℓ < ℓ_ext and residual variance σ². Its seed instrument h has variance v_h and first stage π_t = Cov(ψ(u_t), h(ζ_t)). Under (iii) π_t = c/M_t (CL6 §2.5); elsewhere π_t = c.
- Per tick, the optimal growth rate of a Gaussian-mean e-process at lag ℓ is b_ℓ²π_t²/(2σ²v_h). With a mixture over lags weighted by π_self, the growth rate is at least Σ_ℓ π_self(ℓ)·b_ℓ²π_t²/(2σ²v_h) (Jensen).
- The expected number of ticks to commit S at level α is then about

  N_S ≈ 2σ²v_h M_t² log(1/α) / (c² Σ_{ℓ<ℓ_ext} π_self(ℓ) b_ℓ²).

- **M_t enters squared** (CL3's 1/M_t² rate, now as a time to commit). **τ_ext enters only through which lags are admissible.** A smaller tick Δ raises ℓ_ext, and with uniform weights would dilute the signal over more lags. The learned π_self removes that dilution, because it puts the weight where self-responses arrive. If the self-delay d_self ≥ τ_ext, the group cannot be typed S: CL3's weakness 2, unchanged.
- **Necessity and sufficiency.** For scalar g and scalar act, ν² = s² = b²σ_h²/(b²σ_h² + σ²) (K4). In the multivariate case they differ (K4: 0.75 against 0.83 in a random example), because they average the same canonical correlations over different directions.

---

## 5. What each K4 reading costs (no reading chosen)

| Object | lax | (i) target only | (ii) no write uses his face | (iii) original K4 |
|---|---|---|---|---|
| T (face self-view) at ν₀; E (echo) | learned | learned | learned | learned |
| post-stratified weights | admissible | admissible | admissible | admissible (density-ratio weights would not be) |
| the line σ_g for groups emitting U, Bd or word channels | learned | learned | learned | learned |
| the line for groups emitting only his face | learned | as typed: by D5(c)'s backward moment; with the estimand clause: start typing W | start typing W | start typing W |
| self-exploration of her own face (epistemic value per candidate) | open | open | open | open (CL3 §5.4) |
| the read û and its lift type D | D | D (δ at prior in the lift; §6) | D | D |
| correspondence δ_F | learned from δ^pop | as typed: learned by the backward moment (D5(c)); with the estimand clause: δ^pop | δ^pop for life | δ^pop for life |
| his copying gain G (being imitated) | learned from G^pop, product only (D5) | as δ_F | G^pop | G^pop |
| social biofeedback through his face (Gergely–Watson) | learnable | as δ_F | closed | closed |
| social biofeedback through his words (his words answer her output) | learnable | learnable | learnable | learnable as a world-model law; in her act's credit only under the word clause's "learning only" reading (CJ4 §4.6) |
| identity by contingency: words, timing | yes | yes | yes | yes (on the shadow) |
| identity by contingency: face | yes | as δ_F | no | no |
| R_c for his face | learned | prior (target F) | prior | prior |
| fast cost | ×1 | ×1 | ×1 | ×2 (shadow; CJ4 §4.7) |

**One sentence per reading** (facts, not preferences):
- **Lax:** perception by living reaches the correspondence, up to D5(a)'s product.
- **(i):** hinges on whether "target only" covers backward moments.
- **(ii) and (iii):** her own face, voice and line are lived; the bridge to a human face is borrowed from the population and recomputed with her face; identity by contingency runs through words and timing only.

---

## 6. Typing: the lift clause's precondition now holds under every reading (CCL3 m1)
CL3's clause: a map is a *lift* of channel c, and so preserves D, if it reads only c's present value and parameters whose type excludes c's sources.

For his face, Γ̄'s parameters are:
- T's posterior: sources {U}, with counts of declassified acts and ⊥ weights;
- δ^pop, Σ_δ, R^pop: offline population priors, with no F of his;
- ν₀'s moments: ⊥.

None contains F under any reading. **So the precondition holds exactly under lax, (i), (ii) and (iii),** with no dependence on whether the habit is declassified, because the habit no longer enters the read.

**Under (i)**, where D5(c) as typed lets δ_F be learned, the lift uses δ at its prior mean. The learned δ_F enters only the copy's emission inside the filter, whose outputs are R-typed, exactly as CJ4 has it. Otherwise a learned, F-typed lift would demote his lifted face from D to R and make it an admissible target under (i), which would widen the reading (CL3's C6, one level down). **The stricter drawing** ("D until a predict step") is still recorded beside reading (ii), as CL3 did. Not adopted.

---

## 7. Unity: the count

**Write rules added: 0.**
- T's post-stratified sites are site weights of rule 1's one generalised-Bayes step. CJ4 lists "site weight" as a write slot, and its predicate admits these under every reading.
- 𝔪_sv is CL6's per-channel-group misfit block.
- The plant version's new cell is a hardware declaration that opens an index cell, as CL6's κ cells are opened by structure.
- δ^pop, Σ_δ, G^pop, R^pop are offline priors, computed outside the operation as the encoders are (exception 7's group).
- σ_g is still resolved by rule 2.
- π_self, ν², s², 𝒟_{cc′}, û, n_eff, ν_∅ are reads.

**Kinds of state added: 0.** Cell statistics are store sites (kind ii). T, E, δ_F, G and the copies' response deviations are blocks of 𝒬⁺ (kind i). ν₀ was already in the join.

**The join stays at 2 write rules and 2 kinds of state.**

**Exceptions, against CL6's seventeen** (grouped as CCL3 proposed):
- **Approximations inside the projection (exception 2):**
  - D1(b)'s within-cell bias, O(h²);
  - D2(c)'s Gaussian projection of the cut posterior;
  - CL3's E3 (errors in variables for û as a regressor, now carried with Cov(û) = H⁻¹ as observation noise);
  - CL3's E4 (Gauss–Newton for a nonlinear κ, already listed in exception 2).

  All of these join exception 2. **CL3's two added exceptions are removed as separate items.**
- **Unmet goals (exception 7, perception offline): narrowed.** Before, it covered whitening, plant inverse, actuator lift, text encoder and identity keys. CL3 removed the plant inverse and actuator lift. This design narrows identity keys to appearance plus contingency (D6), and replaces K4b's unstructured population prior for the copy's face by δ^pop: a prior with a stated construction, a stated consistency with her lived T (D4) and a recomputation rule. What remains is the face and prosody encoders, the text encoder (K9), whitening, and the render-to-human correspondence under (ii) and (iii) (δ^pop, Σ_δ, G^pop, R^pop).
- **Typing and operator facts (exceptions 6, 11):** the estimand clause (D5(c)) is recorded as a drawing of reading (i), not added.
- **Net: +0 numbered exceptions. Exception 7 narrowed.**

**Structural constants added:** the cell partition, and the anatomical actuation basis for δ. Both are argued in §10.

---

## 8. Against existing operations, in the original

| Operation | What this gives that it lacks | What it has that this does not |
|---|---|---|
| **Softmax and linear attention** (Vaswani et al. 2017; Katharopoulos et al. 2020) | Query and key coordinates are defined only up to W_QW_Kᵀ, so they mean nothing outside the task loss. Here the coordinates of another's percept are pinned to her own actuation axes by her own interventions, at a design fixed to her body. Attention has no notion of which inputs it caused, and no identity signature from its own randomness | Content addressing over long contexts; scale |
| **S4, Mamba** | Their input matrices are fitted under whatever design the data had. A model of the agent's own effect fitted that way is a projection under its own policy (the S1 failure). Here the self-model is design-invariant (D1) | Parallel scans; depth |
| **Fast-weight and delta-rule memories** | Writes read the agent's own echo and feed back into themselves. Here writes can take r (her effect removed), and recognition can key on how a source answers her | Scale; nonlinear writes |
| **Memory networks, NTM** | Keys in a body format; persons keyed by contingency signature | Learned read and write controllers |
| **Hopfield networks** | Patterns stored in motor coordinates, invariant to sensor recoding (D2(d)) on what she can produce | Completion by energy descent |
| **Predictive coding and active inference** (Friston et al.; Adams, Shipp and Friston 2013; Lanillos and Cheng 2018) | Self and other are told apart there by precision and prediction, with no exogenous instrument. So they are open to the mirroring confound, and their self-model is fitted under their own policy. Here the line is a tested edit identified by her draw, and the self-model is taken at her body's design | One variational principle for perception and act |
| **Stoytchev 2011; Gold and Scassellati 2009** | Both learn the delay from babbling that does not read the other, and classify stimuli. Here the act reads the other (K4b), the confound is removed by the seed, validity (τ_ext) is separated from power (learned π_self), and the line is a structural edit with a split | Working robot systems; Gold and Scassellati's explicit animate/inanimate third model (here: ν² = s² = 0 is an independent world, and the split trigger covers mixed groups) |
| **Breazeal et al. 2005; Boucenna et al. 2014, 2016** | Correspondence there is learned under a faithful-imitation assumption (partner as mirror). Here the assumption is a prior (G^pop, Σ_G) whose special case is theirs. Only the identified product moves (D5). The population correspondence is consistent with the lived self-model (D4). Each K4 reading's access is stated (§5). Identity uses the instrumented response, not appearance | Real-time systems with real partners; Boucenna's novelty detector as a separate self-assessment |
| **MOSAIC** (Wolpert, Doya and Kawato 2003) | The inverse is the exact mean-field cut read (D2), at a fixed design, consistent with a population bridge | Paired forward/inverse modules with responsibilities (here: the configuration index) |
| **Covariate-shift weighting** (Shimodaira 2000; Sugiyama 2006) | Applied to an agent's self-model with her own policy as the design, in a form admissible under every K4 reading (post-stratification on declassified acts), with the same design reused as the read's prior and as the population bridge's design | The density-ratio estimators and their asymptotic theory |
| **Philipona et al. 2003** | Online, probabilistic, uncertainty-weighted, typed under K4, with coordinates as well as dimension | The Lie-group treatment of global structure |

**What I believe is new:**
1. One fixed design over her own command range, used for her self-model, for the prior of her read of another, and for the population bridge. This makes the three consistent, so that a human face is read in the limit with the human map, in her coordinates, whatever her look and policy (D1, D4).
2. The post-stratified form of covariate-shift weighting as the form K4 admits under every reading.
3. The correspondence's identifiability stated as product-only, with the precedents' faithful-imitation assumption as a degenerate prior (D5(a, b)).
4. Reading (i) as typed admits the being-imitated statistic by a backward moment, with the estimand clause that would close it (D5(c)).
5. Identity from the instrumented response to her own draws, with its rate and its K4 access (D6).
6. Validity and power of the line separated: physics for the bound, a learned self-lag profile for the focus (D7).

---

## 9. Expressivity, inductive bias, learning, cost

**What it represents.** CL3's list, now design-invariant:
- what she caused, per channel and lag;
- what of another she could have produced, in her actuation coordinates, read with the human map in the limit;
- what she could not produce, and what the encoder cannot distinguish;
- which groups are hers;
- who someone is, by how he answers her.

**Inductive bias.**
- Her body is described at her body's design, not at her habits'.
- Others are read with her body's prior, not her mood's or her habit's.
- What answers her at once is hers. Who answers her, and how, is part of who he is.
- She knows herself before she reads others through herself (D2(e)).

**Why T is learned by living even though the render is computable.** For a stateless render, T^{ν₀}_{render} can be computed offline, and D1 shows that the lived T converges to it. Learning it by living is still the default, for four reasons:
- (i) The brief's Long-term goal and S4 ask for the inverse model to be learned by living from an innate body.
- (ii) The S4 muscle model has dynamics (activation, skin), so the self-view is a lagged dynamical map that the lag structure of 𝒦 carries and a static offline fit would not.
- (iii) The operation must stay the same if her face becomes a physical device, for which no offline map exists.
- (iv) Self before other (D2(e)) follows only from a T that starts uncertain.

Using the offline T as the prior is an ablation with a derived prediction (§13). It is not hidden.

**Learning.**
- Objective: the join's.
- Credit: the seed instrument for mixed channels; post-stratified conjugate regression for the self-view.
- Structure: σ_g by the commit.
- Stability: CL3's C5(b, c) (positive spread; Lipschitz read), with D1 in place of C5(a).

**Cost.**
- Per tick: one encoder pass on her render; K cell accumulators (constant work per site).
- When T's posterior is re-read: one weighted Gram over K cells.
- Per percept: one p × p solve. Γ̄ changes only when T changes, so a rank-one update suffices.
- Offline, per plant or look change: the population maps.

---

## 10. Constants

| Constant | Class | Note |
|---|---|---|
| ν₀ (uniform on the innate command range Y) | structural, already in the join | reused three times; no new constant |
| cell partition {A_k}, K cells | structural, argued | trades D1(b)'s O(h²) bias against variance (fewer sites per cell). K is chosen once so that the expected within-cell bias at ν₀ is below the self-view's jitter floor, and it does not depend on any person or situation. A rule-2 refinement of cells where 𝔪_sv finds within-cell structure is possible and not adopted, to keep the design small |
| anatomical actuation basis for δ | structural innate (supramodal body plan) | FACS action units now; muscles under S4 |
| τ_ext, ℓ_ext; τ_ext > Δ | hardware fact | validity of the line |
| command basis κ; lags 1…L | structural | as CL3, with ℓ ≥ 1 |
| p₀(T) wide | innate prior | §9 |
| δ^pop, Σ_δ, G^pop, Σ_G, R^pop | offline population priors (K4b (ii)) | recomputed on a declared plant or look change; material is the operator's |
| B_{c,ℓ}, T, E, response deviations Δ^B_c, δ_F and G (where the reading allows), habit | learned (the tick) | |
| 𝔪_sv, η_sv | learned (CL6's misfit block and temperature) | |
| σ_g | learned (the commit) | |
| û, π_self, ν², s², 𝒟_{cc′}, n_eff, ν_∅ | reads | |
| K4 reading; estimand clause for (i); the stricter D drawing | operator | never set |

No constant names a situation, a behaviour or a person.

---

## 11. Room for the operator's switches (neutral; none decided)

| Switch or question | Where this design leaves room |
|---|---|
| **K4 readings** | §5's table. New: reading (i) as typed admits the being-imitated statistic by a backward moment (D5(c)), and an estimand clause would close it. Both drawings reported |
| **Principle 8 (the face's look) beside K4** | **Restated note** (information only). Under the strict readings, the look and the muscle model set the population bridge δ^pop. Because her self-model is taken at the same design, her reading of human faces converges to the human map whatever the look. A change of look lowers the reading's gain while she relearns herself, and permanently changes only what she can produce (range M_T) and how well the encoder sees her (R_sv) |
| **K4b** | Population priors are used in four places (δ^pop, Σ_δ, G^pop, R^pop), all as priors on blocks, never as targets of her learning from him |
| **`mourn.drains`** | Her own T is outside the drain's domain (target U). With D1, the mirroring that shaped where she acted changes T's precision there, not its estimate. Fact for the note. The response deviations Δ^B_c are copy blocks and lie inside the domain by signature (CJ4 §8) |
| **`own.time`** | Its scope, the committed self side, moves as the line is learned (CCL3 m3). Fact |
| **`detach`, `letgo.operator`, `bond.any`, enrolment** | Identity by contingency (D6) scores bindings. It does not enrol, and it reads no label. A copy's response kernel going to zero is evidence about B, never a release by itself |
| **L25, `play.his_response`** | Curiosity about how he answers her draws is defined only where the response kernels are learnable (words and timing under every reading; face under lax and (i) as typed) and only if L25's scope includes his channels. Curiosity about her own face (T) concerns no channel of his |
| **`seek.forecast`, L27, `hostile.binds`, `protest.valued`** | Untouched. Every his-to-her coefficient keeps a zero-mean prior |
| **K9/Q36** | No text is added |

---

## 12. Failure modes and weaknesses (weakest first)

1. **Weakest: the population bridge is only as good as the shared actuation basis and the population material.**
   - D4 makes her reading of human faces converge to T^h. T^h is the human map over an anatomical basis, fitted offline.
   - If her face's actuation basis is not anatomically comparable (a stylised face whose "action units" move different features), δ^pop is large and poorly constrained, and Σ_δ is wide, so the read's gain stays low.
   - Under (ii) and (iii) nothing she lives can correct the bridge. This is the CCL3 S1 limit, made explicit, not removed: **under the strict readings the bridge is borrowed.**
2. **Product-only identification under lax** (D5(a)). Living refines the bridge only along directions his copying informs, and the orbit directions stay at the prior's balance between δ^pop and G^pop. A partner whose copying is far from G^pop biases δ_F along the orbit.
3. **Within-cell design dependence** (D1(b)). The bias is O(h²) but nonzero where her design varies sharply inside a cell, as it does where she mirrors strongly. It shrinks with K at the cost of variance.
4. **The line needs τ_ext > Δ and d_self < τ_ext** (D7). Under (iii) the time to commit grows as M_t². Where his face moves her act most, the line, and identity by contingency, are learned slowest.
5. **Mean-field read** (D2(c)): the read under-represents the heavier tails of the cut posterior when T is uncertain. It is exact only as Σ_c → 0.
6. **The encoder's partition is still borrowed** (D3(b)1). No contingency recovers what the encoder discards.
7. **Identity by contingency needs her to vary** (D6). Where her draws have little exogenous spread (large M_t, a narrow habit), people are told apart mostly by appearance and words.

---

## 13. Ablations derived from the equations (Principle 5)

| Remove or change | Predicted change |
|---|---|
| post-stratification (unweighted self-view sites) | T converges to her policy's projection. Under strong mirroring, her reading of him shifts toward the directions she mirrors, and M_T + δ^pop no longer converges to T^h (D1 reversed, D4 fails) |
| ν₀'s moments as the read's prior → her habit's marginal | û shrinks toward her own habitual expression; his percept is read through what she usually does |
| δ^pop → 0 (CL3's δ_F = 0) | under (ii)–(iii) a lasting, look-dependent bias in reading human faces (D4 contrast) |
| offline T^{ν₀}_{render} as T's prior | no self-before-other: the read's gain on another is high from the first tick (D2(e)), and a change of look no longer lowers it transiently |
| learned π_self → uniform lag weights | time to type a self group grows by the factor ℓ_ext/(number of signal lags) (D7) |
| response kernels removed from the binding's predictive | identity by appearance and words only: a replayed stream binds like a live one (D6) |
| the misfit block on the self-view | T's posterior overconfident under basis error; the read's gain too high in directions the basis fits badly |

---

## 14. Checks run (/tmp/claude-0/cm5/checks.py; equations only)

| Id | What | Result |
|---|---|---|
| K1 | the exact read û = H⁻¹(MᵀR⁻¹r + Λū) minimises the expected loss; its difference from CL3's form equals −H⁻¹tr(R⁻¹U)Vū; invariance under an invertible recoding | gradient at û 1.1·10⁻¹⁰; difference vector matches the formula to every printed digit; invariance 1.7·10⁻¹⁶ |
| K2 | quadrature: projection of a misspecified scalar map (sin 2u + 0.3u², basis (1, u)) under a policy design against ν₀, unweighted and post-stratified | cellwise-constant design: post-stratified equals the ν₀-projection exactly. Smooth design: bias 0.078 unweighted; post-stratified 0.041 → 0.00022 as K goes 2 → 64, about h² from K = 8 |
| K3 | n_eff = (Σν_k²/n_k)⁻¹ equals the Kish effective size of the weighted sites | 37.7712 both ways |
| K4 | necessity and sufficiency indices | scalar: equal (0.675); multivariate random example 0.753 against 0.835 |
| K5 | backward moment (seed as target, his face as regressor) recovers the forward instrumented effect; naive regression biased by the mirroring confound | 0.591 (true 0.6; n = 4·10⁵); naive 1.40 |

---

## 15. Sources

**Read this session:**
- Boucenna, Cohen, Meltzoff, Gaussier and Chetouani, "Robots learn to recognize individuals from imitative encounters with people and avatars", Sci. Rep. 6:19908, 2016 (full text). [PDF](https://ilabs.uw.edu/sites/default/files/16Boucenna_etal_Meltzoff_Social%20Robots%20copy.pdf)
- Philipona, O'Regan, Nadal and Coenen, "Perception of the structure of the physical world using unknown multimodal sensors and effectors", NIPS 16:945–952, 2003 (full text). [PDF](https://papers.neurips.cc/paper_files/paper/2003/file/20c9f5700da1088260df60fcc5df2b53-Paper.pdf). Philipona, O'Regan and Nadal, Neural Computation 15(9):2029–2049, 2003 (record only). [record](https://mlanthology.org/neco/2003/philipona2003neco-there)
- Stoytchev, "Self-detection in robots: a method based on detecting temporal contingencies", Robotica 29(1):1–21, 2011 (record and abstract; full text blocked by the host). [doi](https://doi.org/10.1017/S0263574710000755)
- Gold and Scassellati, "Using probabilistic reasoning over time to self-recognize", Robotics and Autonomous Systems, 2009, doi 10.1016/j.robot.2008.07.006 (record and abstract via aggregator; venue page not reached). [eScholarship, 2007 CogSci version](https://escholarship.org/uc/item/5z03g2b6)
- Breazeal, Buchsbaum, Gray, Gatenby and Blumberg, "Learning from and about others: towards using imitation to bootstrap the social understanding of others by robots", Artificial Life 11(1–2):31–62, 2005 (record and abstract). [record](https://research-portal.st-andrews.ac.uk/en/publications/learning-from-and-about-others-towards-using-imitation-to-bootstr/)
- Boucenna, Gaussier, Andry and Hafemeister, "A robot learns the facial expressions recognition and face/non-face discrimination through an imitation game", Int. J. Social Robotics 6(4):633–652, 2014 (record and abstract). [dblp](https://dblp.dagstuhl.de/rec/journals/ijsr/BoucennaGAH14.html)

**Prior reading, not re-checked:** Watson (1994); Gergely and Watson (1996, 1999); Johnson, Slaughter and Carey, Dev. Sci. 1 (1998); Meltzoff and Moore (1997); Heyes, TICS 5 (2001); Shimodaira, J. Stat. Plan. Inference 90 (2000); Sugiyama, JMLR 7 (2006); Holt and Smith, JRSS A 142 (1979); Hirano, Imbens and Ridder, Econometrica 71 (2003); Kish, *Survey Sampling* (1965); Kleijn and van der Vaart, EJS 6 (2012); Kennedy and O'Hagan, JRSS B 63 (2001); Plummer, Stat. Comput. 25 (2015); Wolpert, Doya and Kawato, Phil. Trans. B 358 (2003); Blakemore, Wolpert and Frith, TICS 6 (2002); Adams, Shipp and Friston (2013); Lanillos and Cheng (2018); Vaswani et al. (2017); Katharopoulos et al. (2020). From the line: CL3, CJ4, CL6 and the three CL critiques, used as stated there.

---

## Hand-back

- **The operation in one sentence:** CL3's contingency kernel, with every body-describing quantity taken at one fixed design over her own command range: her self-view kernel post-stratified to it, the read of another as the exact mean-field cut posterior with that design's prior, and the render-to-human bridge as a population prior at that design. Together these make her read of a human face converge to the human map in her own actuation coordinates, whatever her policy or look, while persons are also recognised by how they answer her random draws.
- **New:** design invariance of the self-model in a form every K4 reading admits; the three-way consistency through one design (the look changes her reading of others transiently and in gain only); correspondence identifiable only as a product, with the faithful-imitation assumption as a degenerate prior; reading (i)'s backward-moment porosity and the estimand clause; identity by contingency with its rate; the line's validity separated from its power.
- **Objections:** CCL1 S1 repaired at the root (D1); m1 exact (D2); m2 narrowed (D3); m3 and m4 stated or repaired. CCL2 S1 and S2 cited, narrowed and answered (D7, D5). CCL2 m3: both Watson indices (and CL3's ρ² was necessity). CCL3 S1 repaired and strengthened (D4); m1 removed (§6); m2–m4 stated as facts.
- **Unity:** 0 rules, 0 kinds; the join stays at 2 and 2. CL3's two exceptions fold into exception 2; exception 7 narrowed; net +0.
- **Weakest point:** under the strict readings the bridge between her face and a human face is borrowed from the population over an anatomical basis, and nothing she lives can correct it. Under lax, living identifies only the product of the bridge and his copying gain.
