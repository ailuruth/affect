# EA1: the two-seat innovation SSM with a hysteretic bank

Round EA, phase 2, slot EA1 (a fixed-size recurrent state). Designer EA1, 2026-12-21. No experiments; the shape check in /tmp/claude-0/EA1/ is private and is not evidence.

## The operation (three equations)

For each seat s ∈ {her, him} (s̄ is the other seat), with the **same parameters θ in both seats**, at frame t with elapsed time δt_t:

**(1) Read and surprise**
  [μ̂^s_t, ŝ^s_t] = D_θ(h^s_{t−1}),  e^s_t = m^{s̄}_t ⊙ c · tanh( (o^{s̄}_t − μ̂^{s,oth}_{t,1}) ⊙ exp(−ŝ^{s,oth}_{t,1}) / c )

**(2) Fixed-size state, its own clock, its poles set by its silent part**
  z^s_t = exp(Δ^s_t ⊙ λ^s_t) ⊙ z^s_{t−1} + (exp(Δ^s_t ⊙ λ^s_t) − 1) ⊘ λ^s_t ⊙ ( B [u^s_t ; e^s_t] + C z^{s̄}_{t−1} ),
  with λ^s_t = −softplus(W_ρ p^s_{t−1} + b_ρ) − ε + iω and Δ^s_t = δt_t · softplus(W_Δ h^s_{t−1} + b_Δ)

**(3) Hysteretic bank (rate-independent memory of the largest swings)**
  p^s_t = clip( p^s_{t−1} + δt_t κ ⊙ (v^s_t − p^s_{t−1}),  v^s_t − r,  v^s_t + r ),  v^s_t = W_p [Re z^s_t ; Im z^s_t]

Notation, not further equations: h^s = [Re z^s; Im z^s; p^s] (concatenation); u^s_t = LayerNorm(W_in [m^s_t ⊙ o^s_t; m^s_t; E_mimi(codes^s_t); W_txt text^s_t]) (a stated linear embedding of that seat's own features); λ and Δ in eq. 2 are each one matrix product through one named primitive (softplus), written inline; κ = softplus(κ̃), r = softplus(r̃). D_θ is a stated MLP (576 → 512 → 512 → 1104, GELU). `clip` takes elementwise tensor bounds (torch.clamp). Nothing else is computed in the forward pass.

**Counting honestly.** Three display lines. The only functions used are matrix products, softplus, tanh, exp (elementwise, complex), clip, LayerNorm, an embedding table and one stated MLP. The objective (§6) is the training loss, not part of the operation, exactly as attention's equation does not contain its training loss. One thing sits outside the three lines and is said plainly in §9: if the operator later attaches innate needs, the configuration chosen there may add a read-time term; nothing of it is trained on Seamless.

**In words.** Each seat holds 256 complex modes and 64 hysteretic coordinates. Each frame, the seat predicts both people at four horizons (eq. 1); the part of the *other* person it failed to predict, whitened by its own predicted spread, bounded, and masked where the other is not observed, is the only evidence that moves it. Its own acts enter as known input, never as evidence (eq. 2). The state's own clock (Δ) is read from the whole state, and how long each mode holds (its damping) is read only from the hysteretic part, which is never shown directly (eq. 2). The hysteretic part keeps, per learned direction, the largest excursion of the modes, and is overwritten only by a larger one, not by time (eq. 3). Her seat and her seat of him are the same operation, coupled by one matrix C, so his face and voice drive her own pathways, and her read of him is in her own coordinates.

---

## 1. Parameters, state, inputs and outputs (shapes)

Dimensions: F = 69 predicted channels per person; d_u = 128; n = 256 complex modes; q = 64 hysteretic coordinates; d_h = 2n + q = 576; horizons 𝓗 = {1, 5, 20, 50} frames (0.1, 0.5, 2, 5 s).

**Per-person features per 100-ms frame** (loader.py `Windows`, both A and B):

| Block | From loader | Width | Predicted? | Mask m |
|---|---|---|---|---|
| face | `face_bs` | 52 | yes | `face_present` |
| head | `head_deg` (scaled), `head_xyz` | 6 | yes | `face_present` |
| voice | `voice` (VOICE_COLS) | 9 | yes | finite-value indicator (f0 is nan when unvoiced) |
| speech | `speech` | 1 | yes (Bernoulli) | 1 |
| word onset | `word_onsets` clipped to {0,1} | 1 | yes (Bernoulli) | 1 |
| codes | `mimi` (first 8 of 32 codebooks; −1 → zero vector) | 8 × 8 → 64 | input only | 1 |
| words | `text_last` | 384 → 64 | input only | 1 (0 before the first segment) |

Continuous channels are z-scored with train-split statistics. o^s_t ∈ ℝ^69 and m^s_t ∈ [0,1]^69 are the person of seat s; o^{s̄}_t, m^{s̄}_t the other person.

**Parameters** (θ, shared by both seats):

| Name | Shape | Real count | Role |
|---|---|---|---|
| W_in, b_in; LayerNorm | 266 → 128; 2·128 | 34,432 | own-feature embedding u |
| E_mimi | 8 codebooks × 2048 × 8 | 131,072 | code embedding |
| W_txt | 384 → 64 | 24,640 | word embedding |
| B | ℂ^{256 × (128+69)} | 100,864 | input: own acts and innovation about the other |
| C | ℂ^{256 × 256} | 131,072 | coupling between the two seats |
| W_Δ, b_Δ | 256 × 576, 256 | 147,712 | state-set clock |
| W_ρ, b_ρ | 256 × 64, 256 | 16,640 | damping set by the hysteretic part |
| ω | 256 | 256 | mode frequencies |
| W_p | 64 × 512 | 32,768 | directions held by the bank |
| r̃, κ̃ | 64, 64 | 128 | radii and creep rates |
| D_θ | 576→512→512→1104 | 1,124,432 | read-out: |𝓗| × {own, other} × F × {mean or logit, log-scale} |
| c, ε | scalars | fixed (c = 3, ε = 10⁻⁵ s⁻¹) | bounded influence; a damping floor |

**Total ≈ 1.74 M parameters** (shape check: 1,744,016), plus 73,728 for the contrastive score W_c used only in training.

**State:** per seat, z ∈ ℂ^256 and p ∈ ℝ^64; her whole state is the pair of seats, 2 × 576 = 1,152 real numbers, fixed size for ever. Both seats start at zero at the start of a conversation in training; live, the state is never reset.

**Outputs per frame:** μ̂^{her,own}_{t,1} ∈ ℝ^69 is her next face, head and voice (live, her act; with a sampled or mean draw, an operator choice of the renderer, not of this operation); the other rows of D_θ(h^her) are her expectations of herself and of him at 0.5–5 s; D_θ(h^him) is her expectation of him run through her own body and of what he expects of her. Affect reads (§7) are computed from quantities already present.

**Cost per frame:** about 1.84 M multiply–adds per seat (D_θ 1.12 M, C 0.26 M, B 0.2 M, W_Δ 0.15 M, the rest < 0.1 M), so about 3.7 M per frame for both seats: about 37 MFLOP/s at 10 Hz, 110 MFLOP/s at a live 30 Hz. Memory per frame is constant.

---

## 2. The two seats (why the same law runs twice)

The seat "her" has own input o^{her} (her acts: live, what her body produced; in training, person A's features) and evidence e^{her} (what of him she did not predict). The seat "him" has own input o^{him} (his observed acts) and evidence e^{him} (what of her the seat of him did not predict). Both are computed in her head with her θ.

- **His face and voice drive her own pathways** (Principle 3): in the seat of him, his features enter through the same B and E as her own acts do, and C carries that seat into hers. Mimicry is possible and not prevented; whether and where it happens is set by training.
- **She reads him in her own coordinates:** what the seat of him predicts of him uses the rows of D_θ that, in her seat, produce her own face. There is no separate reader of him and no separate decoder for him.
- **The seat of him also carries what he expects of her**, because its evidence is her features minus its prediction of her.
- On Seamless both people are recorded, so one forward pass over a pair trains both seats, and the training signal per conversation is doubled. Because the seats are exchangeable there, the cross-perspective distillation of X1 T2 (her run of him toward his own run) holds by construction; it adds no loss.

---

## 3. What each part lets the trained operation learn (nothing named)

- **Evidence is surprise about the other, bounded and whitened (eq. 1).** What she expects selects what moves her: the same smile from him writes a lot when unpredicted and almost nothing when predicted, and a predicted response that does not come writes too (the error is nonzero). The scale ŝ is learned per channel and per moment, so the operation learns when to trust each channel; tanh bounds the influence of tracking glitches; the mask makes an unseen face missing data, not evidence.
- **Own acts are known input, never evidence (eq. 2, the u term).** Her state cannot be surprised by her own face; what her acts do to him is learned through their effect on his later innovation.
- **The state sets its own clock (Δ from h).** The operation can learn to run fast and integrate little, or slow and integrate much, depending on what it currently holds (X1 U6, X2 I13). A real gap of any length is one step with δt (X3 B7), so the same weights run at 100 ms in training and at any live frame rate.
- **A silent part sets how long things last (λ from p).** p is never read directly by the face; it changes how long each mode holds and, through Δ and D_θ, how she responds. A trained operation can carry something that changes her responsiveness while showing nothing (X1 S3).
- **Complex modes with a damping-only sink.** |exp(Δλ)| ≤ 1 for every parameter value, so no mode expands; modes can oscillate (entrain to a tempo) and can hold (damping toward the floor ε).
- **The hysteretic bank (eq. 3).** For learned direction k, p_k follows v_k only when v_k moves more than r_k from it, and otherwise stays put (apart from a learned creep κ_k). This is a Preisach/play-operator memory: it keeps the largest swings of a learned direction of her state and forgets small ones by being overwritten, not by time. It is path-dependent: the same set of inputs in another order leaves it in another place. Because p sets the damping, a large past swing can change how long later content lasts.
- **Coupling C between seats.** The pair of seats is one linear system per frame, [[a, φC], [φC, a]], whose joint gain can exceed each seat's alone, so co-regulation and escalation are possible as learned eigenstructure of C, never named.
- **Who wrote what, exactly, given the gates.** Given the sequences Δ, λ (computed once), z is linear in its three drives (own acts, innovation about him, coupling). Running eq. 2 three times with one drive each splits z exactly into the share she wrote, the share his surprise wrote, and the share that came over from the seat of him (X2 I1's origin split, conditional on the gates). This is a read-out for analysis, not an equation.

---

## 4. Comparison with existing operations

- **Attention (softmax(QKᵀ/√d)V).** Attention keeps every past frame and recalls any one exactly; this keeps a fixed 1,152 numbers and cannot recall an arbitrary past item (that is EA2's slot). What it has that attention lacks: constant cost and memory for months; a defined behaviour across gaps (δt); evidence as error against its own prediction rather than raw content; and a memory that is ordered by size of swing, not by position or similarity. Attention over a 60-s context cannot represent "the largest excursion two hours ago" once it leaves the window.
- **S4 / S4D / LRU.** Eq. 2 with Δ and λ fixed is S4D with zero-order hold. Here both depend on the state, so the recurrence is nonlinear and has no parallel scan; it gains a state that sets its own time and its own forgetting.
- **Mamba / Mamba-2.** Mamba's Δ, B, C depend on the current input; here Δ depends on the whole state and the damping on a hidden part of the state, and the input is the innovation produced by the operation's own read-out, which closes a prediction loop Mamba does not have. Mamba is the "Δ from input" ablation (§10).
- **Linear attention, DeltaNet, fast weights.** These keep a matrix of key–value associations (capacity ~ d² pairs) and write by an error term against a *key's* stored value. This state is a vector (capacity ~ n directions); its error term is against a predicted *future of the other person*, a world-model error, not an associative recall error. It cannot store many arbitrary pairs; EA3's slot covers that.
- **LSTM / GRU.** A GRU's update gate gives state-dependent forgetting, close to Δ from h. Differences: oscillating modes, elapsed-time steps, a damping set only by a hidden part, prediction-error input, and an exact hold. A saturated sigmoid gate can approximate a hold, but not the play operator's rule that the held value moves exactly when, and only when, the drive leaves a band of learned width; the gated cell has no notion of a band.
- **Memory networks (NTM, DNC).** No external memory, no addressing. Left to EA2.
- **Kalman filters and predictive coding.** Eqs. 1–2 have the shape of an extended Kalman filter with a learned nonlinear model, a learned, state-dependent gain, and a bounded (Student-t-like) error, but carry no covariance. The bank (eq. 3) has no counterpart in a filter.
- **Coupled oscillators (Kuramoto) and dyadic models.** C between complex modes of two seats can learn phase coupling; unlike a hand-set Kuramoto coupling, its strength and sign are fitted to two-person data.

What the combination does that none of these does in one operation: one set of weights run in two seats so that the other is read through her own body; evidence as surprise about the other only; a clock and a forgetting set from inside; and a rate-independent memory that a clock cannot express.

---

## 5. Ingredients used (cited to the X-files)

| Ingredient | Where in EA1 | X-file entry (and through it) |
|---|---|---|
| One law in two seats, weight-tied | both seats, same θ | X2 I2 (R41 S4, R44 V1, R39 Q4); X3 A8 (R92 CP5, R94 CR1); X1 S2 (R22 A1, R33 M4) |
| Read him through her own decoder | rows of D_θ shared across seats | X1 R1 (Principle 3, R24 B5); X3 A9 (R103 DA5, R108 DF6) — the tied decoder, not the ridge inverse |
| Signed coupling between two bodies | C | X2 I3 (R34 N2, CN1 repair); X1 S2 (R31 J3) |
| Write by innovation | e in eq. 1, its only evidence path | X3 B1 (R123 DU1, R124 DV1, R87 CK5) |
| Own acts as known input | u in eq. 2 | X3 B3 (R81 CE6, R96 CT2, R124); X2 I24 (R39 Q2) |
| Presence as missing data | m in eq. 1 and u | X3 B8 (R77 CA1, R120 DR1, R121 DS2) |
| Bounded influence | c · tanh(·/c) | X3 B11 (R89 CM1, R88 CL5) |
| Complex diagonal modes, damping the only sink | λ, |exp(Δλ)| ≤ 1 | X1 S4 (R22 P7 → R28 E4); X3 A2 (R77 CA2, R96 CT5, R98 CV6); X1 K3 |
| Log-spaced timescales | init of b_ρ | X1 S5 (R23 F3); X2 I4 (R42, R46 X3) |
| Silent half sets the poles | λ from p only | X1 S3 (R25 C4 → R30 H2, R29 Gx2) |
| State-set clock | Δ from h | X1 U6 (R25 C2); X2 I13 (R35 Kn2, R34 N2) |
| Elapsed-time step | δt in Δ | X3 B7 (R79, R80 CD4, R122, R124) |
| Play-operator memory with learned creep | eq. 3 | X3 A4 (R114 DL2, R115 DM2); kin to X1 U2 (R23 F5 hysteron) and X2 I14 (R37 O1) |
| Multi-horizon likelihood of both people | L_pred | X3 D1 (R57 AI6, R59 AK2, R61 AM2); X1 T1 (R24 B3); X2 I32 |
| Contrast against shifted or other partners | L_ctr | X3 D2 (R59 AK2); X2 I31 (R46 X2, R42) |
| Discrete-time hazard of onsets | Bernoulli rows of L_pred | X3 C3 (R106 DD5); a per-frame form of X2 I29 (R54 AF3) |
| Affect as reads of the operation | §7 | X3 C4 (R89 CM6, R112 DJ1) |
| Need only at read time or as precision | configuration §9 | X2 I23, I24; X1 K1; X3 D6 |
| Population weights, per-person adaptation | configuration §9 | X2 I5 (R53 AE1, R54 AF1); X3 D4 |

**Deliberately left out:**
- **Matrix and dyad states** (X1 S1 joint Gram, X3 A3 transported matrices, X1 U1 and X2 I9 fast-weight writes): these are EA3's kind of state; adding them would make eq. 2 a matrix recurrence and EA1 would stop being the fixed-vector candidate.
- **Slot memories and their reads** (X3 A1/C1, X1 S8, X2 I8, X1 U5 consumable mass, X2 I12 conserved write): EA2's slot.
- **Exact adaptation with the second port** (X2 I10–I11): the innovation already removes what is predicted of him, including his drift; a separate integral-feedback receptor would be a fourth line. A candidate for a later deepening round, as a replacement for the tanh in eq. 1.
- **Act residual** (X2 I28) as a separate regressor: inside EA1, her own acts enter as known input and his response is learned through his later innovation; I28's confound (passive data) is addressed only partly, by the contrastive loss. Said plainly as a limit (§8).
- **Asymmetric neutralisation** (X1 U9), **conserved routing** (X1 U8), **sparse budgeted read** (X1 R3), **global modulators** (X1 R4, X3 D5), **regime posteriors** (X3 A6, X2 I6), **energy descent** (X1 K2, X2 I15), **unitary transport** (X2 I16), **antisymmetric lead** (X2 I17–I18, X1 U7), **shrinkage of deviations** (X3 B9), **evidence-counted gains** (X3 B2): each is good and each would be a further line or a different state type. Order sensitivity, which U7 and I16 were for, comes here only from the nonlinear loop and the bank (diagonal transitions alone commute); this is a known weakness (§8).
- **Bottleneck pressure** (X3 D3), **knowable gap** (X2 I30), **consolidation gates** (X2 I19): optional training terms or [long]-scale mechanisms; not needed for the first comparison.
- Everything in the X-files' dropped lists stays dropped.

---

## 6. Training data and objective

**Data.** Seamless Interaction, `official_split = train`, both people, through `training/data/loader.py` `Windows(window_s=60, hop_s=60)` (consecutive, non-overlapping windows of one interaction, so state can be carried). Validation and test on `eval_disjoint` interactions (dev/test with no person seen in training). Similar real two-person data with the same features (the operator's choice of further corpora, computed by the same job) can be added without change. Nothing scripted, nothing simulated.

**Objective.** For seats s ∈ {A, B} of each pair (each person is "her" once and "him" once in the same pass), frames t, horizons τ ∈ 𝓗, and who ∈ {own, oth}:

  L_pred = Σ_s Σ_t Σ_τ Σ_who Σ_c m_{who,c,t+τ} · ℓ_c( o_{who,c,t+τ} ; μ̂^{s,who}_{t+1,τ,c}, ŝ^{s,who}_{t+1,τ,c} )

with ℓ_c the Gaussian negative log-likelihood ½((o − μ̂)e^{−ŝ})² + ŝ for continuous channels and the Bernoulli log-loss with logit μ̂ for speech and word onset (a discrete-time hazard of onsets). Reported in nats per frame per channel group (face, head, voice, timing), never as relative percentages.

  L_ctr = − Σ_s Σ_t log [ exp(h^s_tᵀ W_c ψ⁺) / Σ_{ψ ∈ {ψ⁺} ∪ 𝒩} exp(h^s_tᵀ W_c ψ) ]

where ψ⁺ is the other person's actual next 2 s (mean of u over 20 frames, stop-gradient), and 𝒩 holds 16 negatives: the same other person shifted by ±5 to ±60 s, and other people's futures from the batch.

  L = L_pred + λ_ctr L_ctr, λ_ctr = 0.1 (a training hyperparameter).

**Why this objective makes her state carry what the Principles ask.**
- To predict *him* at 0.5–5 s from her state, the state must carry an estimate of where he is heading; to predict him from the seat of him with her own decoder, that estimate must live in her own body's coordinates (Principle 3), and the shared weights force it.
- To predict *herself* at the same horizons from a state written only by her acts and by surprise about him, the state must carry how his surprises change her: the part of her future that his behaviour shapes. This is the learned, unnamed structure Principle 2 asks for; no variable is given a meaning.
- The contrast term makes the state distinguish the actual partner's future from the same partner shifted in time and from other people, which is only possible if the state carries the contingency between them (that he answers *her*), not just their co-occurrence with pauses (X2 I31's matched null).
- Because the evidence path is surprise only, a state that has learned him well is moved little by what he usually does; what moves her is what she did not expect. Habituation, expectation and its violation are then things the loss rewards, not things written in.
- Nothing optimises his face, smiles or engagement (Principle 6): every term is predictive likelihood or a discrimination of his real future.

**Honest limits of the data.** Sessions are about 30 minutes and almost every person appears once (X1 §6, X2 data note), so modes slower than about ten minutes receive little gradient, and day-scale temperament cannot be trained here; the slow modes are initialised (§10) and only their use, not their timescale, is fitted. Seamless has no body variables, so no need term can be trained (§9). Partners' faces co-vary mostly in smile muscles and most of the coupling runs through words and turns (X1 §6), so C may learn mostly turn-level coupling; that is what the data hold.

---

## 7. Affect reads (Principle 2, read out, never set)

Computed from what the forward pass already has, driving nothing in training:
- the size of the step, ‖z^her_t − z^her_{t−1}‖ or ‖e^her_t‖² (surprise; an arousal-like read, X3 C4);
- the mean clock Δ̄^her_t (how fast her state is running);
- a linear read of h^her fitted afterwards to whatever the operator chooses to evaluate against (e.g. a valence-like probe), never used as a target.

---

## 8. Objections I expect, each with a repair

1. *The recurrence is nonlinear, so there is no parallel scan; training is slow.* Repair: the state is small (1,152 numbers per pair); a 600-step loop over a batch of 64 is a few hundred thousand small kernel launches per epoch shard; use torch.compile or one fused Triton loop over time. The Mamba-style ablation (Δ and λ from the input only) is scannable and is trained as a baseline, so the cost of the nonlinearity is measured.
2. *Eq. 3's clip has zero gradient inside the band; W_p and r learn only at the edges.* Repair: the creep κ gives a gradient to v everywhere; in training use a straight-through clip whose backward slope inside the band is 0.05 (forward stays exact). If r collapses to 0 the bank becomes a copy of v; if r grows past the range of v the bank freezes; both outcomes are visible and are themselves a result.
3. *Joint instability of the two seats could blow up training.* Repair: spectral-normalise C and scale it by c_C · σ(γ), with c_C a configured ceiling (§9); the innovation is bounded by c; gradients clipped at 1.
4. *Diagonal transitions commute, so order is weakly represented.* Repair within three lines: the bank is order-dependent and the clock depends on the state, so order enters; if the first comparison shows order effects are missed (an ablation that time-reverses segments costs little), replace the diagonal by 2×2 blocks whose angle is read from the state (still one line).
5. *Exposure bias: in training her own acts are the recorded person's, live they are her own outputs.* Repair: scheduled sampling of her own input (replace o^{her} by her predicted mean with a probability rising to 0.25 during training).
6. *Seats are exchangeable on Seamless, so "her" is just "a person".* Granted: in training she is the population. She becomes someone by living: per-person adaptation is a configuration (§9), and the seat of him stays in her coordinates because it runs her θ, which live drifts from the population while his does not.
7. *Passive data confounds her effect on him with his on her (X2 I28).* Partial repair: own acts are never evidence, and the contrast term uses shifted negatives of him against her actual state. Full repair (her act residual as the input to the seat of him) is a candidate change for round EB that keeps three lines.

---

## 9. Configurations the operator chooses (nothing decided here)

- **Need placement** (once a body block exists; Seamless trains none of it): (a) none; (b) a read-time overlay on her act output only, with the state fed the need-free output (X2 I23–I24, X1 K1), which adds one read-time term outside the three lines; (c) need scales the precision of the innovation, m ⊙ (1 + W_d d) with W_d ≥ 0, inside eq. 1 (X3 D6), which writes the state.
- **Her own input live:** the act she issued, or her rendered face re-measured by the same face pipeline.
- **Living adaptation:** θ frozen; or the same loss applied online to a subset (C, B, the last layer of D_θ) on the operator's own feature streams (X2 I5, X3 D4).
- **Coupling ceiling c_C** between the seats (whether the pair may be more excitable than either seat).
- **Channels that count as evidence about him** (whether words, code embeddings or only face, head and voice enter e).
- Coupling to Claude is not part of this operation; it stays under Principle 4 and the operator's existing decisions. No new fixed text for Claude.

---

## 10. Implementation

**Initialisation.** b_ρ so that 1/softplus(b_ρ) is log-spaced over 0.1 s to 1 h across the 256 modes; W_ρ = 0 (the bank starts silent). ω: half the modes at 0, half log-spaced in [0.1, 2π·2] rad/s (seconds to half-second rhythms). W_Δ = 0, b_Δ = softplus⁻¹(1), so Δ = δt at the start. r̃ so that r is log-spaced in [0.05, 2] standard deviations of v; κ̃ so that κ = 10⁻³ s⁻¹. B, C with a small scale (C × 0.1).

**Forward pass (pseudo-code, shapes for batch b).**

```
# O, M: [b,2,T,69]  codes: [b,2,T,8]  txt: [b,2,T,384]  dt: [b,T]   seats 0,1 = A,B; swap = [1,0]
def forward(O, M, codes, txt, dt, z, p):                  # z: [b,2,256] complex, p: [b,2,64]
    Y_all = []
    for t in range(T):
        h  = cat(z.real, z.imag, p)                          # [b,2,576]
        Y  = D(h).view(b,2,4,2,69,2)                         # horizon x {own,oth} x channel x {mu,s}
        mu, s = Y[:,:,0,1,:,0], Y[:,:,0,1,:,1]               # each seat's next-frame guess of the other
        e  = M[:,swap,t] * 3*tanh((O[:,swap,t]-mu)*exp(-s)/3)  # eq 1  [b,2,69]
        u  = LN(W_in(cat(M[:,:,t]*O[:,:,t], M[:,:,t],
                         E_mimi(codes[:,:,t]).flatten(-2), W_txt(txt[:,:,t]))))   # [b,2,128]
        lam = -softplus(W_rho(p)) - 1e-5 + 1j*omega          # [b,2,256]
        Dl  = dt[:,t,None,None] * softplus(W_Delta(h))       # [b,2,256]
        a   = exp(Dl*lam)
        drive = cat(u, e).to(complex) @ B.T + z[:,swap] @ C.T   # [b,2,256]
        z  = a*z + (a-1)/lam * drive                         # eq 2
        v  = W_p(cat(z.real, z.imag))                        # [b,2,64]
        pc = p + dt[:,t,None,None]*softplus(kappa)*(v-p)
        p  = clip_st(pc, v-softplus(r), v+softplus(r))       # eq 3 (straight-through in training)
        Y_all.append(Y)                                       # Y from h_{t-1}: predicts frames t-1+tau
    return stack(Y_all, 2), z, p                             # [b,2,T,4,2,69,2]
```

**Training recipe.** Batches of 64 interactions, 60-s windows (600 frames), consecutive windows of an interaction in order with the state carried and detached at each window boundary (truncated BPTT, 600 steps); state zero at an interaction's start. Loss L (§6) summed over both seats, masked, averaged per valid channel-frame. AdamW, lr 3·10⁻⁴ with cosine decay, weight decay 0.01 (none on ω, b_ρ, r̃, κ̃), gradient clip 1.0, bf16 except the complex recurrence (fp32). Curriculum: first 10 % of steps with 20-s windows. Scheduled sampling of the own input to 0.25. Early stopping on eval-disjoint L_pred at the 2-s and 5-s horizons.

**Baselines it must beat** (same features, same loss, matched parameter count ≈ 1.75 M, same eval-disjoint split):
1. Persistence and a per-channel linear autoregression of both people (the floor).
2. A 2-layer GRU on the concatenated features of both people.
3. A 2-layer Mamba-2 on the same input.
4. A causal Transformer over the last 60 s.
5. Its own ablations, each with a prediction written before training (Principle 5): **no bank** (eq. 3 removed, λ from a learned constant): loses most at 2–5 s horizons late in conversations, little at 0.1 s; **untied seats**: worse on eval-disjoint people, more so with less training data; **raw input instead of innovation** (e replaced by the other's features): the state's step size stops tracking how unexpected he is, and the contrastive gap shrinks; **Δ and λ from the input only** (Mamba-like, scannable): loses where the same input should be weighed differently depending on what came before; **no coupling C**: the seat of him stops improving her prediction of herself; **small state** (n = 8, q = 4): lower participation ratio of z and higher loss at long horizons.

**Comparison measures.** Nats per frame per channel group and horizon; the contingency gap (loss with the real partner minus loss with the partner shifted by 30 s) for each model; the turn-phase control (how much of the state's information about the future remains after regressing out the loader's turn features); the participation ratio of z over a conversation (effective dimensionality).
