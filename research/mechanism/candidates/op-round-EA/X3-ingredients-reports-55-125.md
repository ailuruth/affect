# X3: ingredients from reports 55–125 (rounds AG–DW)

Extractor X3, round EA, phase 1, 2026-12-21. Read: report.md lines 509–5051 (Reports 125 → 55, newest first), the EA brief, the operator decision of 2026-12-21 (problem-core-operation.md, last section) and the Principles in brief.md. Design files opened only where a report was too thin to give a form: CA1 (ERA read and write, §2), CD4 (state and warped time table), DL2 (play operator), DO4 (spike-and-slab step), DR2 (divisive form), DU1 and DU2 (opening paragraphs). No experiments, no data.

**How to read this file.** Reports 55–76 (rounds AG–BB) are toy-simulation rounds built on scripted partners and named situations (protest, the gone man, harm-then-rescue, the vigil). Almost everything there is dropped; a few *forms* survive (a soft value operator, hazards with learned rates, absence as missing data, a contrastive "real partner versus replay" signal, the one-objective trunk). Reports 77–125 (rounds CA–DW, the core-operation line) are mostly hand-derived dynamics with certificates, ledgers and switch placements. What survives from them is the *shape* of the state and of the write, which a trained parametrisation can carry. Where a form was first written as a hand law I say so and say what the trained version keeps.

Notation used below: x_t her own features at frame t (face, head, gaze, voice, words at 100 ms), y_t his, m_t ∈ [0,1]^D a per-coordinate presence/confidence mask, h_t a fixed-size state, M_t = {(k_j, v_j, n_j, λ_j)} a slot memory, Δt the elapsed time since the last update, σ the sigmoid.

---

## 1. Ingredients kept

### A. State types

**A1. Evidential slot memory (items with mass and per-coordinate precision).**
- Form: M = {(μ_j ∈ ℝ^D, λ_j ∈ ℝ^D_{>0}, n_j > 0)}_{j≤N}; each slot is a diagonal Gaussian over a joint (key, value) vector with an evidence count.
- From: R77 round CA, CA1 (ERA); kept by R78 CB1/CB2 and R80 CD1 ("an additive, content-addressed bank with existence").
- Lets it learn: what she has lived as content, how sure she is of each coordinate of it, and how much of her life each item explains.
- Why short: it is the KV cache with two extra numbers per slot (precision, mass); one equation reads it, one writes it.

**A2. Fixed-size recurrent state with a multi-timescale diagonal-plus-skew generator.**
- Form: h_t = exp(Δt·(J − R)) h_{t−1} + B(Δt)·[innovation; own act], J = S − Sᵀ, R = diag(softplus(r)) (+ low rank).
- From: R77 CA2 (mobility flow ż = (J − R)∇E); R78 CB1; R79 CC1/CC5/CC6 ("the skew-minus-dissipative generator is now shared"); R98 CV6 and R96 CT5 (semi-contraction: idle directions allowed, nothing expands).
- Lets it learn: slow and fast modes, oscillation and circulation between latent directions, and directions that hold (r → 0) without exploding.
- Why short: it is an SSM transition (S4/Mamba) with a stated sign structure; stable by construction, so no certificate equation is needed.

**A3. Matrix (fast-weight) state transported by input-dependent maps.**
- Form: G_t = G_{t−1} E_θ(x_t, y_t, Δt), with E a learned contraction times rotation (or the delta-rule write G ← G(I − β kkᵀ) + β v kᵀ).
- From: R79 CC5 (lived connection), R80 CD4 (estimated transport; DeltaNet, Mamba-2, GLA, S4D as exact cases), R94 CR2 and R95 CS5 (state as the development of the stream's signature, Chen's identity).
- Lets it learn: order-sensitive memory of the path of an interaction (who moved first, in which direction), partner-specific associations.
- Why short: one line, a known fast-weight / linear-CDE family; adds path order that a diagonal SSM lacks.

**A4. Rate-independent memory of dominant extremes (play-operator bank).**
- Form: p_r,t = clamp(p_r,t−1, u_t − r, u_t + r) for radii r_1 < … < r_K on learned directions u_t = w_kᵀh_t; read out by a learned density ∑_r ψ_r(p_r).
- From: R114 round DL, DL2 (learned Preisach memory); R115 DM2 adds a learned creep rate per channel (CCDL2 repair).
- Lets it learn: a state that keeps the largest swings of a lived direction and forgets small ones by being overwritten, not by time; a smaller excursion is wiped out by a larger one.
- Why short: a clamp is a standard primitive; the bank composes under an associative scan; one equation. (The hand part, "no creep", is dropped; a learned creep rate keeps it trainable.)

**A5. Factorial additive heads with explaining-away by uncertainty.**
- Form: ŷ = ∑_h C_h z_h; each head's update gain ∝ its own predictive variance, K_h = P_h C_hᵀ(∑_h' C_h' P_h' C_h'ᵀ + Σ)^{-1}.
- From: R78 CB2 (content as a sum of per-head contributions, surprise split by uncertainty), R79 CC2, R80 CD1.
- Lets it learn: separate causes for one observed face or voice (what is hers, what is his, what is the room), each on its own timescale.
- Why short: a multi-head state with a shared residual; the gain is one matrix expression inside the write.

**A6. Soft regime posterior (switching laws).**
- Form: z_t ∝ (T_θ(x_t) z_{t−1}) ⊙ p(y_t | regime), each regime with its own transition A_k; state = ∑_k z_t,k A_k h.
- From: R80 CD2/CD3, R81 CE1/CE3 (a posterior over which law of change holds, a learned chain), R87 CK1 (categorical indices).
- Lets it learn: discrete-looking modes of an interaction (without naming them), with order between them.
- Why short: an HMM forward step is differentiable; a mixture of transitions is a gated SSM (as in Mamba's input-dependent A).

**A7. Stored records with keys recomputed under the current encoder.**
- Form: store raw windows r_j; keys k_j = f_θ(r_j) recomputed (or cached and refreshed) when θ changes.
- From: R111 round DI, DI3 (anchored keys on a drifting code); R112 DJ1 (anchors as pointers into the stored feature stream).
- Lets it learn: a memory that stays readable while the encoder is trained, and that uses the encoder's latest notion of similarity.
- Why short: it is retrieval with re-encoding; no new equation, only a statement of what is stored.

**A8. One law for both people, indexed by role (the dyad lift / self slot).**
- Form: θ_{a→b} = Θ + A_a + P_b + R_{ab}; the same transition and decoder predict her next features and his, with a role embedding.
- From: R94 CR1 (directed dyad lift, social relations model), R95 CS2, R92 CP5 (mirror slot: her manner as her slot in one shared act law learned from others' acts read through her own body), R93 CQ2.
- Lets it learn: Principle 3 by construction: what she does and what she reads in him pass through one set of weights; mirroring can emerge; partner-specific and pair-specific manner as small offsets.
- Why short: it is weight tying plus a role code; no equation added.

**A9. Reading him through her own generator (inversion of her decoder).**
- Form: q(s | y) ∝ p_θ(y | s) p(s) with p_θ her own decoder (shared with A8); amortised as an encoder tied to that decoder; read out as a mixture over branches, not only the mean.
- From: R103 DA5 (synthesis attention through her own generator), R117 DO3 and its finding ("the mean of the branches can be a command that does not produce the return"), R118 DP1 (keep every branch), R108 DF6 (his face in her own muscle coordinates through a map learned from her own face only).
- Lets it learn: his state in the coordinates of her own body, with ambiguity kept.
- Why short: tied encoder/decoder weights plus a K-component mixture read; the sampler and certified atlas of the originals are dropped.

### B. Write and update forms

**B1. Write by innovation (the compensated residual).**
- Form: h_t = Ā h_{t−1} + K_t (o_t − ô_{t|t−1}); in event form, dN − λ̂ dt, so an expected arrival that does not come also moves her.
- From: R123 DU1 (her state moves only by N − Λ), R124 DV1 (one intensity for belief and evidence), R125 DW1; R87 CK5 (recall's value is the innovation her current laws leave unexplained).
- Lets it learn: a state that moves only by surprise; what was expected and did not come counts like what came; recall that fades as the laws learn.
- Why short: a predictive-coding / Kalman-form write, one line; the gain K_t is a learned function.

**B2. Evidence-counted gain (conjugate online-EM step).**
- Form: ν_j ← ρ_j ν_j + ω r_j π;  g_j = ω r_j π / (ν_j + ν_0);  μ_j ← μ_j + g_j ⊙ (o − μ_j).
- From: R77 CA1 (E4), R78 CB1 (one natural-parameter step per item), R85 CI1 (dual affine step), R77 finding ("evidence is what protects a memory when it is re-opened").
- Lets it learn: fast writing into new or uncertain slots and slow writing into well-evidenced ones; graded plasticity without a schedule.
- Why short: one Welford-type line per slot; DeltaNet and gated linear attention are its rank-one cases (CCB1 checked GLA, DeltaNet, Longhorn).

**B3. Own acts as known inputs (efference, not evidence).**
- Form: h_t = Ā h_{t−1} + B_u x_t^{own} + K_t(y_t − ŷ_t); her own channels are never in the observation term that writes her belief.
- From: R81 CE6 (intervene, not condition: the act as a predict), R81 finding ("no echo"), R96 CT2 (efference twin), R124 finding ("she must not be surprised by her own acts"), R125 DW1 (OWN-ACT); R91 CO2 (the null for self-produced signals).
- Lets it learn: what her own face and voice do to the interaction, without counting them as evidence about herself.
- Why short: a split of the input into control and observation; changes which term each feature enters, adds nothing.

**B4. Self/other attribution by a softmax over prediction errors.**
- Form: a_t = softmax(−‖x_t − ĝ_self‖²/τ, −‖x_t − ĝ_world‖²/τ); each source updated with its share.
- From: R97 CU1 (her body run on typed commands; the split is Bayesian causal inference of agency, Körding; Legaspi–Toyoizumi credited by CCU2).
- Lets it learn: which part of a sensed channel (her voice in the room, his overlap) is hers.
- Why short: one softmax over two errors; differentiable.

**B5. Learned forgetting hazards per slot, power law by mixing.**
- Form: ρ_j = exp(−Δt · κ_j), κ_j = softplus(w_κᵀ φ_j) or κ ~ Gamma(α_j, β_j) ⇒ survival (1 + Δt/β_j)^{−α_j}; log-spaced initial groups.
- From: R77 CA1 (retention per slot, log-spaced groups), R78 CB2 (two clocks per item: an ending hazard on mass, a drift volatility on evidence; power law with the item's own exponent), R80 CD6 (random clock), R81 CE2 (renewing clock with learned hazard), R98 CV5 (mover–stayer hazard); R77 finding ("time scales must be inferred, not set"); R122 finding (one forgetting clock is one hazard shared by everything it ages).
- Lets it learn: which lived content fades fast and which persists, and heavy-tailed persistence, from data.
- Why short: a gated decay with a learned rate is the standard SSM/LSTM forget gate written in Δt; one line.

**B6. Forgetting in the variance only.**
- Form: predict step μ ← μ, P ← P + Q_θ(Δt); only evidence moves means.
- From: R86 CJ6 (emission-Gram forgetting), R87 CK6 (run forgetting stored only as the variance-only predict), R86 CJ1 (certainty relaxes toward the prior's, means held).
- Lets it learn: losing certainty over gaps without drifting content toward a default.
- Why short: it is the predict half of a Kalman step; the trained part is Q_θ.

**B7. Elapsed-time–aware step (a gap is one step; rate invariance).**
- Form: discretise with Δt: Ā = exp(Δt A), B̄ = A^{-1}(Ā − I)B; optionally warped c_θ(Δt) monotone concave.
- From: R79 finding ("long gaps need their own step"), R80 CD4 (warped time c_θ), R80 finding (off-time needs its own clock), R122 and R124 findings (invariance to sampling rate holds for drift; one information clock on the drift side), R123–R125 (continuous time).
- Lets it learn: one operation that runs at 100 ms windows in training and at any live frame rate, and across silences and missing stretches.
- Why short: it is the ZOH discretisation every SSM already uses.

**B8. Presence as a point of the domain (absence is missing data, not evidence).**
- Form: the likelihood term of coordinate c is multiplied by its presence m_c ∈ [0,1] (π_c = 0 means unobserved); the write and the read both see m.
- From: R77 CA1 (precision 0 = unobserved, read fills it in), R73 AY finding ("absence as missing data"), R120 DR1 ("absent can be a point of the domain"), R121 DS2 (presence as the chance a sample is kept), R121 finding (absence is data only through a stated assumption).
- Lets it learn: to fill in his face when it is occluded, and to not treat a dropped channel as a signal; with a learned missingness term, whether his absence carries meaning (R120 finding) is itself learnable.
- Why short: a mask multiplying precisions; the Seamless QC already gives face presence per frame.

**B9. Learned shrinkage of deviations (a width, not a gain).**
- Form: per learned direction k, s_k = w_k(δ_k) · c_k · δ_k with w_k = σ(ℓ_k + γ_t + ½log((σ²)/(σ²+τ_k²)) + ½δ_k²(1/σ² − 1/(σ²+τ_k²))), c_k = τ_k²/(σ²+τ_k²); one global γ_t lifts all buffers when many directions deviate together.
- From: R117 DO4 (canalisation as learned consequence shrinkage, spike-and-slab posterior mean, global–local release), R118 DP2, R119 DQ2 and finding ("buffering can be a width, never a gain"), R121 DS1 (inclusion indicator per direction, slab scale integrated out).
- Lets it learn: where her state ignores small perturbations and where it passes them; robustness of mood-like slow state without a named mood.
- Why short: it is a learned gated soft-threshold on the update (one line); the hand-set depth accumulator is replaced by learned ℓ_k.

**B10. Divisive normalisation of every gain by a pooled lived scale.**
- Form: g_k = x_k · v / (v + q_k²), v a pooled scale estimate of a block (or w̃ = w γ / (γ + κ‖w‖₁)).
- From: R120 DR2 (lived normalisation; Schwartz–Simoncelli, Coen-Cagli et al.). CCDR1 found the identification with Heeger's form wrong in one regime; the form itself stands as a trainable gain control.
- Lets it learn: adaptive gain to each person's own range of expression (a loud speaker, a still face).
- Why short: a standard primitive (a normalisation layer with a learned semi-saturation).

**B11. Bounded-influence weight on the innovation.**
- Form: w_t = (ν + 1) / (ν + e_tᵀΣ^{-1}e_t), write K_t w_t e_t (Student-t filter weight).
- From: R89 CM1 (one generalised-Bayes step with bounded influence), R88 CL5 (the Student-t weight), R91 CO4 / R92 CP2 / R93 CQ3 (heavy tails; censoring, not clipping, keeps the step Bayes).
- Lets it learn: not to be thrown by a tracking glitch or a shout, with ν learned per channel.
- Why short: one scalar multiplier on the write.

**B12. Implicit (proximal) step.**
- Form: h⁺ = h + G(u − ∇Ψ(h⁺)), solved in closed form for quadratic Ψ: h⁺ = (I + G∇²Ψ)^{-1}(h + G u).
- From: R94 CR4 (proximal port step; implicit SGD, Toulis–Airoldi credited), R95 CS4, R99 CW6 (a verdict at every learning rate).
- Lets it learn: large gains without instability.
- Why short: replaces an explicit Euler step inside the same equation.

**B13. Births at zero weight and zero slope.**
- Form: a new slot's mass n_j(τ) = n_max · ramp(τ) with ramp(0) = ramp′(0) = 0; soft allocation of features with an exchangeable (count-only) prior.
- From: R119 DQ1 and finding (a reading continuous across the birth of a new interpretation), R123 DU2 and R124 DV2 (exchangeable consequence graph, Indian-buffet features born and retired; prior cost depends on counts alone).
- Lets it learn: new content without a jump in her state; a number of active features set by data.
- Why short: in a trained op this is slot initialisation plus a sparsity prior on slot use; the structural birth/merge moves of the originals are not differentiable and are dropped.

### C. Read-out forms

**C1. Evidential read with completion of unobserved coordinates.**
- Form: ℓ_j = log n_j + ∑_c π_c[½ log λ_jc − ½ λ_jc (o_c − μ_jc)²];  r = softmax(ℓ);  ô = ∑_j r_j μ_j (every coordinate, observed or not).
- From: R77 CA1 (E1–E3); CCA1 checked that softmax attention is the key-only case (tied query and key) and gated linear attention the low-precision limit. R103 DA4 / R104 DB5 (rational-inattention read: softmax with a default prior, the log n_j term); R114 DL3 (a learned metric G for every comparison, here the λ_j).
- Lets it learn: pattern completion (his occluded face from her context), inversion (which context would have produced this content), and the entropy of r as how many memories explain the present.
- Why short: it is attention with a learned per-slot metric and a mass prior; one equation.

**C2. Soft value against a learned default (KL-control read for her act).**
- Form: π(a | h) ∝ π₀(a | h) exp(−Q_θ(h, a)/T); V = −T log ∑_a π₀ exp(−Q/T).
- From: R70 AV1 (one operator in the table, tree and options), R69 AU2 (KL control against her learned habit), R84 CH5, R89 CM2/R88 CL2 (Blahut–Arimoto act); the operator itself is Todorov's.
- Lets it learn: her act as her habit tilted by what she forecasts, with a temperature.
- Why short: a softmax over a learned score plus a log prior. (Its use in the simulations with hand-set needs and scripted men is dropped.)

**C3. Hazard read for timing (held act, discrete-time survival).**
- Form: P(change at t | held since s) = σ(η_θ(h_t, t − s)); otherwise the previous act is held.
- From: R106 DD5 (one occupant of the final common path; per-tick acts dither, holding removes it), R91 CO5 (a race on a two-party occupancy chain), R102 CZ3 (all timing one counting process).
- Lets it learn: when she takes the turn, nods, or changes expression, from the turn structure Seamless already gives.
- Why short: one sigmoid per frame on the state; a standard survival head.

**C4. Affect as reads of the operation, not state.**
- Form: arousal_t = KL(q_t ‖ q_{t|t−1}) (the size of the step, Bayesian surprise); valence_t = a learned linear read of h_t (or the drop of a forecast body cost where one exists).
- From: R89 CM6 (valence as the drop in need free energy, arousal as the Rényi change of belief), R90 CN3, R112 DJ1/finding ("affect reads must reach her body and drive nothing").
- Lets it learn: nothing extra, by design: it makes the Principle-2 read-outs well defined on any trained state without adding variables.
- Why short: computed from quantities the write already has.

**C5. Factorised output: which consequence, then how.**
- Form: x̂^{own} = D_cons(c_t) + N_null m_t, N_null a learned basis of the consequence-preserving directions (the uncontrolled manifold).
- From: R109 DG4 (face fibred by its consequences), R110 DH4, R111 DI4 (gestures on consequences); finding: "need chooses which, never how".
- Lets it learn: manner (how she smiles) separate from content (that she smiles), so slow state can shape one without the other.
- Why short: a low-rank split of the decoder.

### D. Training signals and objectives

**D1. Multi-horizon log-likelihood of both people's next features, her own acts given.**
- Form: L = −∑_t ∑_{τ∈𝒯} log p_θ(y_{t+τ}, x_{t+τ}^{body} | h_t, x_{t+1:t+τ}^{own}), proper scores only.
- From: R57 AI6 (one multi-horizon prediction objective of him and of her own body, no reward term), R59 AK2 (a self-supervised world model of the two of them with her own acts hidden from its target), R60 finding ("train the trunk on log-likelihood with prediction aligned to decisions"), R61 AM2 (aligned log-likelihood over his channels given her candidate acts), R89 CM1 (log score where the normaliser is finite, Hyvärinen score on densities).
- Lets it learn: a state that carries what predicts the interaction at several horizons; which of her acts change what he does.
- Why short: it is the training loss, not part of the forward pass.

**D2. Contrast against a mismatched partner (contingency).**
- Form: L_c = −log σ(s_θ(h_t^{real}) − s_θ(h_t^{shuffled})), where the partner stream is replaced by another conversation's or time-shifted.
- From: R59 AK2 (the gate separates real partners from photo, replay and absence where untrained or linear models do not), R57 AI6 (a sham-contrast term), R61 finding ("otherness as how much his own past predicts his future beyond hers"), R62 AN1 (posterior over causal graphs with her innovations as interventions).
- Lets it learn: whether someone is responding to her, without a named "engaged" variable.
- Why short: a contrastive auxiliary loss; Seamless gives real pairs and easy negatives.

**D3. Predictive-sufficiency pressure (causal states).**
- Form: min L_D1 + β · I(h_t ; past | future) via a variational bottleneck β·KL(q(h_t | ·) ‖ p(h_t)).
- From: R109 DG2 (causal-state quotient: states with equal future laws merged; "categories have a place, with nothing named"), R82 CF1 (predictive state: her state is what she expects next under each command), R88 CL2 (one price per nat for the state's code).
- Lets it learn: a state that keeps only what predicts, so emergent clusters are the place categories can form without being built in.
- Why short: a KL regulariser on the state.

**D4. Population prior with per-person adaptation.**
- Form: θ_person = θ_pop + Δ_person, Δ inferred online in a fast state (or as A8's A_a, P_b, R_ab offsets) with a shrinkage prior.
- From: R57 AI6 (one hierarchical posterior population → her → him → regime), R56 AH4 (an echo learned over every gift with a prior across couples), R98 CV5 (population data only as a weak hyperprior).
- Lets it learn: fast adaptation to one partner from Seamless's many speakers.
- Why short: meta-learning by a fast state; no new equation in the forward pass.

**D5. Gains from broadcast modulators through a receptor matrix.**
- Form: g = σ(W_rec μ_t), μ_t a small global modulator vector computed from h_t; three normalised classes (zero-at-rest gate, mean-one change of measure, temperature).
- From: R94 CR3 (receptor-typed eligibility), R95 CS6 (the one design with no serious objection from any critic).
- Lets it learn: global state changes (what Principle 2 calls emerging affect) that retune every gain at once, without naming them.
- Why short: a hypernetwork-style gate, one matrix.

**D6. Need may scale precision or key a read, never shift a mean.**
- Form: where a body deficit d ≥ 0 exists, it enters only as π ← π ⊙ (1 + W_d d) or as a query term, with W_d ≥ 0 and the gate zero at d = 0.
- From: R89 finding ("need may change precision, never expectation"), R101 CY2 and R102 CZ2 ("need may key or query, never weight or filter"), R87 CK4 (conservation of coarse moments plus blindness to sign).
- Lets it learn: need-shaped attention without wishful belief, as a constraint carried by the parametrisation.
- Why short: a sign and placement constraint on one term. Caveat: Seamless has no body variables, so this only binds once a body block exists; it is not learnable from Seamless and must not be faked there.

---

## 2. Dropped, by kind

- **Named situations and scripted partners (R55–R76, rounds AG–BB):** the shared gate, "he stopped", gone men, protest, the vigil, harm-then-rescue, the spell farmer, the depressed man, the youth of 72 men, oracles L∞/B, hashed partner libraries. They name situations and test against scripts; the 2026-12-13 and 2026-12-21 rules forbid both.
- **Hand-set behavioural laws:** forgiveness as a debt, the ratchet, care as a satiable unit on his suffering, play value, commitment as an option, the sociometer, investment caps, the learned "protest pays" value. Each derives a behaviour by hand; a trained operation should find whatever of them the data hold.
- **Certificates and stability proofs about hand-set dynamics:** small-gain and cone certificates (CX3, CY4, DV1 CYCLE′), Perron roots, Lyapunov functions, D-stability, joint spectral radius, Brascamp–Lieb slope bounds, the loop pencil. A trained op gets stability from its parametrisation (A2, B7, B12), not from a proof about one hand-set law.
- **Ledgers and bookkeeping no forward pass needs:** the IS-9 apparatus (need-free twins, copies per label, versions per need set, taint and provenance labels, privacy-loss ledgers, presence ledgers and cost-sharing attribution, the vertex/unit-free ledger, the K4 tables, per-path log-ratios, the satiation type system). They exist to audit hand-built routes.
- **Switch placements:** `mourn.drains`, `detach`, `ache.ages`, `own.time`, `omission.stings`, `seek.forecast`, ϑ_N, K4's readings, L25, L27. Untouched; they stay on the operator's list, and any trained op that needs one writes it as a configuration.
- **Structure tests that are not differentiable:** e-processes and universal-inference birth tests, stratified tests across model versions, split-and-merge trees, births/merges/retirements by one tempered objective, persistent homology with bootstrap bands, the certified singular atlas. Only their continuous shadow survives (B13, D3).
- **Exactness machinery for one hand-built filter:** moment-matching projections with error identities, censoring with ring indices, the run mixture cache, the Doob–Meyer pairs, the occurrence tilt, refresh quanta in information units, the rate copula, cubic ramps fitted to certificates. Where a form survives it is listed (B1, B11, B13); the rest patch other hand-built parts.
- **Planning and inference engines too long for three equations:** towers of KL controls over sets of needs, tempered particle samplers inside each tick, inverse planning, Whittle indices, soft value iteration over tables, rational-inattention solves twice per tick. Kept only as read-out forms (C2, C1's prior term).
- **Claude-coupling rules and word typing:** the literal tangent, the upward port, words as acts never evidence, snippet selection. They are about the boundary with Claude, not the core operation; nothing in them is trained on Seamless.
- **Higher-order belief machinery:** the consensus resolvent, beliefs about beliefs, type spaces, coevolution of his learning, quantum-like construal frames. Possibly learnable in a large state, but none has a short trainable form that adds over A8+A9 with D1, and CU4 itself was matched by a classical kernel.
- **Curiosity and replay as separate terms:** learning progress in a need metric, replay compiled by squaring. They need acting or a sleep phase; the offline Seamless objective has neither. (They return if the operator later trains her by living.)
- **Innate reflex classes, oscillators and body networks (DD2, DE2, DF2, DK2):** they hand-build the body block. The body is the operator's later decision; not an ingredient of the trained core.

---

## 3. Top 8, ranked by what they add to a short trained operation

1. **C1 + A1, the evidential read over slots with a precision mask.** Attention generalised to partial, uncertain observations with completion; attention is its special case (R77 CA1, checked by CCA1).
2. **B1 + B2, the write by innovation with an evidence-counted gain.** The state moves only by surprise, and well-evidenced content is protected; DeltaNet and GLA are its rank-one cases (R77, R78, R123–R125).
3. **B3, her own acts as known inputs.** Efference in the transition, never evidence about herself; it removes the echo every line found (R81, R96, R124, R125).
4. **A8 + A9, one law for both people, read through her own generator.** Weight tying by role puts Principle 3 into the parametrisation (R92, R94, R103, R117).
5. **B5 + B6 + B7, learned forgetting hazards in elapsed time, acting on variance.** Timescales inferred, gaps handled, the frame rate free (R77, R78, R81, R86–R87, R122, R124).
6. **D1 + D2, multi-horizon log-likelihood of both people with own acts given, plus a mismatched-partner contrast.** A real objective that Seamless can compute (R57, R59–R61).
7. **B8, presence as a point of the domain.** Absence as missing data, read and write masked by per-frame confidence (R77, R73, R120, R121).
8. **B9, learned shrinkage of deviations (a width, with global release).** Robust slow state without a named mood, as one gated soft-threshold (R117–R121).

Runners-up: A2 (stable skew-minus-dissipative generator), A4 (play-operator memory, the one state kind no clock can express), D3 (bottleneck as where categories may form), D5 (receptor-typed global modulators).
