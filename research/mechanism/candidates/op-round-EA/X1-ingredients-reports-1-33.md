# X1: ingredients from reports 1–33 (round EA, phase 1)

Extractor X1, 2026-12-21. Read: 00-brief.md (this folder); problem-core-operation.md (the operator decision of 2026-12-21); brief.md Principles; report.md lines 7964–11302 (Reports 1–33: the early mechanism and coupling searches, IS-1 to IS-9, IS-v2 rounds A–M, including the round-I and round-M reports that sit out of order). Opened only two design files where a report was too thin: is-v2-fresh/F5-yield-body.md §0 (the hysteron read/write) and is-v2-round-A/A7-coupled-dyadic-dynamics.md (the per-mode joint operator). Reports 34+ (rounds K, L, N, O onward) are not mine.

**Honesty about provenance.** Every source below is a report paragraph written by a separate summariser from designs and critiques. Numbers are the critics' scratch checks, never results on data. Where I recast a hand-written law as a learnable form, I say so ("recast"); the form is mine, the idea is the cited design's. Where several designs converged independently, I list all of them; convergence is evidence that the form is natural for the problem, not that it works.

**Notation used in the forms.** Per 100 ms window: x_t her features (face, voice, gaze, turn), u_t his features, s_t her state, y_t her output (her next features). σ sigmoid, sg stop-gradient, [·]₊ ReLU, ⊙ elementwise. θ are trained parameters unless said.

---

## 1. State structures

**S1. Joint dyad state (her modes × his modes).**
- Form: A_t ∈ ℝ^{n×m}; his evidence acts on the right, A_{t+1} = A_t M_θ(u_t); her state is the left Gram σ_t = A_t A_tᵀ, his is τ_t = A_tᵀ A_t.
- From: F2 (R23, fresh-eyes) → B2 (R24) → D2 (R26) → E5 (R28) → Gx1 (R29). Classical version suffices: CD3 (R26) shows D2's spending law is a classical identity; CB1/CB3 (R24) make the quantum structure a hypothesis the "classical shadow" ablation decides.
- Lets a trained operation learn: that his signal moves her only as far as the two halves are correlated (a stranger's smile does little; a partner's moves her in a learned direction: mirroring, complementing, following); "close but not nourishing" as high correlation without relief.
- Short because: one bilinear update and one Gram read; differentiable; the coupling is learned in M_θ.

**S2. Two coupled states with shared weights: hers, and her run of him.**
- Form: [s_t; ŝ_t] = f_θ([s_{t−1}; ŝ_{t−1}], [x_t; u_t]) with the same θ in both blocks and a learned cross-block coupling; the pair can be jointly unstable while each block is stable (spectral radius of the joint transition > 1).
- From: A1 (R22, one body model run twice), M4 "giver's seat" and M1 witness (R33, her core run in his seat), In3 seats (R32), J3 round-trip number (R31: pair above threshold while each body alone is below; shared laughter, escalating quarrel). Principle 3.
- Lets learn: inferring him by running her own operation; contagion and escalation that exist only between two people; learning about him changing her own body (A1: "her manner drifts toward the people she lives with").
- Short because: weight sharing adds no equation; the second state is a batch row.

**S3. A silent half that sets the dynamics (readout-null state).**
- Form: s = (v, h); y = C v (h never read out); the poles depend on h: v_{t+1} = exp(Δ (p₀ + U h_t)) ⊙ v_t + B x_t.
- From: C4 (R25) → E2 (R28) → H2 (R30); Gx2 tuning pegs (R29: held stress invisible at rest but shifts every vibration frequency); Fn2 "building without showing" (R27). Recast: the frames' equilibrium solves are dropped; the property kept is "state that changes response but not display".
- Lets learn: composure and held tension that show only as changed responsiveness to him; "fine on the surface, brittle underneath".
- Short because: a diagonal SSM whose poles are a linear function of a hidden half; one line.

**S4. Complex diagonal modes mixed by their own coherence.**
- Form: poles p_k = −γ_k + iω_k; coherence C_ij = 2√(γ_iγ_j)/|p_i + p̄_j| (the cosine of the two impulse responses, CD3, R26); content mixed by an exact rotation Cay(iκ C⊙H).
- From: P7 (R22) → F6 (R23) → B5 (R24) → D5 (R26) → E4 (R28). E4 states it "as attention is": score by overlap of futures, mix by rotation at that score.
- Lets learn: content flowing only between modes with matched timescales or rhythms; entrainment to his tempo kept through pauses; arousal (a loud mode shifting pitch) breaking attunement.
- Short because: an S4D/LRU state plus a mixing matrix computed from the poles with no extra parameters. Caveats carried: frequency learning by gradient is ill-conditioned (CB2, R24: envelope losses first, harmonic-grid init); per-step selectivity is weak (CD2, R26).

**S5. A log-spaced bank of timescales, slow fed by the overflow of fast.**
- Form: decays λ_i = exp(−Δ/τ_i), τ_i log-spaced from 0.1 s to months; level ℓ+1 receives only what level ℓ cannot hold (see U2).
- From: F3 (R23, 46 lenses, chronal attention with bias depending only on scale ratios); B3/D3 cascade (R24, R26); A7's Benna–Fusi chain (R22, design file); C5 log-time healing (R25).
- Lets learn: power-law forgetting, moods with a horizon, "a hard month of ordinary days" (D3 creep).
- Short because: an initialisation and a block-diagonal recurrence.

**S6. K replicas, weighted by fit, never averaged.**
- Form: s^k_{t+1} = f_θ(s^k_t, x_t, u_t) for k = 1..K; w_t = softmax(−ℓ_θ(s^k_t, x_t)); the output reads Σ_k w_k g(s^k), never g(Σ_k w_k s^k).
- From: In2 replica–cavity settle (R32; replicas at (+1,−1) and (−1,+1), average a state no replica is in).
- Lets learn: mixed feelings as incompatible states held at once.
- Short because: a batch dimension and one softmax. Carried repair (CI2): start replicas apart, keep commitment in [0.2, 0.9] by a hinge.

**S7. A per-partner low-rank seat on her own weights.**
- Form: W_j = W + U_j V_jᵀ, written online by U4-type writes while partner j is present.
- From: In3 seats (R32); C11 and D1 facets (R25, R26); B2 per-person layer (R24).
- Lets learn: person-specific reading and anticipation without a separate model of him.
- Short because: a LoRA-shaped fast weight. Caveat: Seamless has about 1.2 sessions per person (CJ2, R31), so only within-session adaptation is trainable there.

**S8. Episodic store whose values are filled in by what followed.**
- Form: keys k_τ written at τ; values V_τ = [y_{τ+h₁}, …, y_{τ+h_H}] written later, as each horizon passes; read a_t = softmax(q_t K_{<t}ᵀ/√d) V.
- From: A8 recollective state (R22); C10 ribbons (R25, "expectation recalled, not predicted"); Fx2 remembered survival (R27); J4 memory as patches (R31).
- Lets learn: anticipation and dread traceable to the past moments behind them; one-shot emotional learning ("the second time he does that").
- Short because: attention with a delayed value write; no new primitive.

## 2. Update and write forms

**U1. Fast-weight write with momentum (mood as the momentum of learning).**
- Form: S_t = β_t S_{t−1} + e_t k_tᵀ; W_t = W_{t−1} + η_t N(S_t), N(S) = S · min(1, c/σ_max(S)).
- From: A4 (R22) → B3 (R24 eq. 2) → D3 (R26). C7/C11 (R22): cap only the largest direction, not Newton–Schulz, or the relative strength of moods is erased. CD2 asks to cite Titans and Nested Learning, which it resembles.
- Lets learn: a mood that is about something (a bodily direction paired with a situation key), several at once.
- Short because: a delta rule plus one momentum line; σ_max by power iteration.

**U2. Yield: elastic springs back, the excess beyond a threshold is kept (or overflows).**
- Form: Z′ = (1 − Λ) ⊙ Z + δ_t; Π ← Π + shrink_θ(Z′); Z ← Z′ − shrink_θ(Z′), shrink_θ(z) = sign(z)[|z| − θ]₊. Equivalent read/write (F5's hysteron): out = Σ_m k_m clip_{r_m}(x − p_m), p_m ← x − clip_{r_m}(x − p_m).
- From: F5 (R23; design file §0: "the clipping that produces the output is the memory update") → B3 return map (R24 eq. 3) → D3 (R26) → Fx2 (R27). The same mathematics as Gn5 → J1 → Ix1's capped meaning rewrite (R29, R31, R32: past the cap every increment "lands as hurt"), where the excess is an output instead of a store.
- Lets learn: being moved (springs back) versus being changed (stays); forgetting by size, not recency; return-point memory; guardedness as a raised threshold.
- Short because: elementwise soft-threshold, one line. Carried repairs: elementwise or block-Frobenius form, not SVD (CB2, R24; CJ2, R31: 13 of 17 singular values exactly zero breaks the gradient); a noise deadband (CF2, R27).

**U3. Write gated by the partner's attention.**
- Form: W^w_t = W^w_{t−1} + σ(w_g · gaze^{him}_t) η (y_t − W^w_{t−1} k_t) k_tᵀ.
- From: J5 the Witness (R31: "her self-model, trained only on what he has looked at, with his gaze as its learning rate") → M1 (R33). Recast: the hand-defined exposure load and the flush reflex are dropped; the gated write is kept.
- Lets learn: a model of herself as he knows her; departures from it under his gaze as a learnable signal.
- Short because: a gated delta rule (as in gated DeltaNet) whose gate input is his observed gaze.

**U4. Write gated by influence in both directions.**
- Form: g_t = σ(a^{him→her}_t) · σ(a^{her→him}_t), a from a signed lead–lag statistic (U7); slow state c_{t+1} = c_t + g_t η Φ(s_t, ŝ_t).
- From: Gx1 (R29: closeness written only by exchange, he moved her and her lead moved him); Ix1 settled mutual stirring (R32); E5 repair (R28, CE1). Recast: the hand-set 20-s matching window becomes a learned lag.
- Lets learn: relationship memory that a mirror, a recording or time alone cannot write.
- Short because: a product of two gates. Carried caveat (CG3): the area confuses lead with polarity; align polarity and use several lags.

**U5. Consumable key mass (depletion and regrowth).**
- Form: a_t ∝ m_{t,j} exp(q_t·k_j/√d); m_{t+1,j} = m_{t,j} − α a_{t,j} + ρ (1 − m_{t,j}).
- From: J4 stocks deplete as read and regrow while away (R31); Gn2 susceptibility used up, waning immunity (R29); In1 reading uses things up (R32); P4 clones remove what they capture (R22); P2 ledgers drained by use and refilled (R22); J1 wear-out (R31); Gn4 slots closed by answers (R29). Two masses with separate learned gates give CG1/CJ1's protective versus sensitising memory (R29, R31).
- Lets learn: habituation and recovery, a joke wearing out and coming back, "one joke gets one laugh", a question pending until answered.
- Short because: one scalar per slot and one line of update inside the read.

**U6. State-dependent timescale.**
- Form: Δ_t = softplus(w_Δ · s_t + b_Δ), used in every decay of S3–S5.
- From: C2 binding window set by her own regularity (R25: calm binds a minute back, agitated binds only near-simultaneous events); Fx3 coherence gate (R27). The same as Mamba's selective Δ: convergent, not new.
- Lets learn: arousal narrowing the window over which events are bound.
- Short because: one linear map.

**U7. Order-sensitive accumulation (non-commuting updates).**
- Form: L_t = L_{t−1} + ½ (z_{t−1} ⊗ Δz_t − Δz_t ⊗ z_{t−1}), z = [P x; Q u] (the signed area between her channels and his); or, more generally, input-dependent transitions s_t = A_θ(x_t, u_t) s_{t−1} + …, which do not commute.
- From: lesson of Reports 1–2 (a running sum cannot tell "bad then good" from "good then bad"; Krohn–Rhodes reading); C3 → E1 → H1 braids (R25, R28, R30); Gx1's finding (R29) that the signed area carries who led (94–100 %) while E1's mirror heads were at chance; Gn1 orbit versus retrace (R29).
- Lets learn: who led, order of events, tempo-free records.
- Short because: one antisymmetric accumulator with learned projections P, Q. Carried caveats (CG3): at a 2-s lag the sign falls to chance; (CH3) bound transport gain if the full braid is used.

**U8. Conserved routing of mass with brake-gated release.**
- Form: m_{t+1} = P_θ(s_t) m_t + b_t − r_t, P column-stochastic (softmax by column); r_t = σ((m_t − β_θ(s_t))/τ) ⊙ m_t.
- From: F4 (R23) → B4 (R24) → D4 (R26) → Fx1 (R27), held acts and pending business; In3 compartments (R32); C1 tracers (R25). Recast: the four named exits and the hand ledger are dropped; conservation is kept by the parametrisation.
- Lets learn: holding and later release, a held laugh coming out bigger, unfinished business carried across a conversation.
- Short because: one stochastic matrix and one gated subtraction.

**U9. Asymmetric neutralisation.**
- Form: s_{t+1} = [s_t − N_θ x_t]₊ + B x_t, N_θ ≥ 0 elementwise.
- From: E3 (R28; CE1 named it the round's most original new operation: incoming content removes standing content it opposes, never the reverse).
- Lets learn: undoing specific to valence and order (positive after negative undoes; the reverse not), without naming valence.
- Short because: one nonnegative matrix and a ReLU.

**U10. Memory that carries its own uncertainty.**
- Form: K_t = P_t/(P_t + R_θ(s_t)); μ_{t+1} = μ_t + K_t (o_t − μ_t); P_{t+1} = (1 − K_t) P_t + Q_θ.
- From: Fn5 (R27, "a Kalman bandit with a risk term", CF4) → H6 confidence heads (R30); F7 star fix (R23, certainty per direction); B3's "Kalman write" (R24 §6).
- Lets learn: confidence in how her acts will be answered, a changeable partner keeping her uncertain.
- Short because: a diagonal Kalman step. Carried repair (CF4): Q > 0 so certainty has a floor.

## 3. Read forms

**R1. Read him through her own body.**
- Form: û_t = (D_θᵀ D_θ + λI)⁻¹ D_θᵀ u_t, where D_θ is her own trained expression decoder (the map from her state to her features); the residual u_t − D_θ û_t is what her body cannot make.
- From: Principle 3; B5 "the transpose of her own expression" (R24); C8 exact constrained solve (R25); F7 "where would I have to stand to make that face" (R23); A5, F6, F8, C9 (R22–R25); C2's focus quality (R25); Ix2/Gn3 reading in her own sheet's modes (R29, R32).
- Lets learn: his state in her coordinates with no separate reader; "how much of you my body can make" as a number.
- Short because: one ridge solve with weights tied to her decoder (or one gradient step of it).

**R2. Reflection kernel (cavity): what he did minus what she made him do.**
- Form: ũ_t = û_t − Σ_{l=1..L} K_{θ,l} y_{t−l} (a learned causal convolution over her own past outputs).
- From: In2 cavity (R32; CI3: "a reusable operation"); B3 eq. 6 (R24); C8 echo subtraction (R25); B2 reflection removal (R24); A7 split "what you put into me" (R22). Recast: the hand echo windows (1.5 s, 30 s) and the s_ans share are dropped; the kernel learns the lags.
- Lets learn: his own contribution separated from his echo of her; rapport not mistaken for his warmth.
- Short because: one convolution. Caveat (CC3, R25): a kernel run through a live coupling entrains on rapport; fix the kernel's input to her output, not the coupled state.

**R3. Budgeted sparse read with exact zeros and a price.**
- Form: a_t = [z_t − ν_t]₊ with ν_t chosen so Σ_j a_{t,j} = C_t, C_t = softplus(w_C · s_t) (sparsemax with a learned radius); ν_t is returned as a signal. General form: y = argmin_{y ∈ K(s)} ½‖y − ŷ‖², with duals as outputs.
- From: Gn3 → J2 → Ix2 rate budget and water level (R29, R31, R32); J4 marginal-value threshold, which CJ3 shows is close to sparsemax (R31); P2 ledgered transport (R22); In1 queue (R32); M3 grasp loads exactly zero (R33); P5/C9 exact absence (R22, R25); P6, P8, C11 binding limits and shadow prices (R22, R25).
- Lets learn: what she does not notice at all, narrowing when tired, the price of attention as an effort signal.
- Short because: sparsemax is a closed-form sort-and-threshold. Carried caveats: quadratic onset for the gradient (CG2); the budget must bind what downstream reads, not only a sampled code (CJ2, CJ3, R31).

**R4. Low-dimensional modulation of the operation's own parameters.**
- Form: μ_t = σ(W_μ s_t) ∈ ℝ^{12}; every gate, decay and learning rate φ of the operation becomes φ ⊙ (1 + G_φ μ_t).
- From: A5 twelve content-free "chemicals" (R22, emotion as a processing mode); C9 climate (R25); Fx3 "context sets only speeds" (R27).
- Lets learn: a state that changes how she perceives, binds and learns, not only what she holds; one face carrying different lessons.
- Short because: FiLM on existing parameters; no new equation beyond one linear map.

**R5. Occupancy forecast at several horizons.**
- Form: O^γ = (I − γ T_θ)⁻¹ for γ ∈ {γ₁..γ_H}, T_θ a learned transition among slots; read weighted by O^γ.
- From: C6 occupancy attention (R25: where the pair is expected to spend time, seconds to weeks ahead). Recast; low priority.
- Lets learn: anticipation and longing as a forecast at several horizons.
- Short because: the successor representation, closed form or one recurrence.

## 4. Constraints a parametrisation can carry by construction

**K1. Needs act only through a memoryless overlay; stored state sees an efference copy.**
- Form: y_t = y⁰_θ(s_t) + Σ_k [D_{k,t} − ε_k]₊ g_{θ,k}(s_t); s_{t+1} = f_θ(s_t, x_t, u_t, y⁰_t), i.e. the state is fed the need-free output, never y_t.
- From: A7 dead zone (R22, the shared repair for "the pull never reaches zero"); H2 memoryless overlay (R30); J2 need-free twin, J3 one-way overlay (R31); M3 overlay (R33; CM2 calls it the shared exact-zero pattern); CH1's rule (R30). Leaks found in nearly every round where her need-shaped display was read back (CM2, CI2, CH1, CJ3).
- Lets learn: everything the operation learns from data stays need-free; innate needs (Principle 2 body variables) can be added without contaminating what was learned.
- Short because: a ReLU multiplier and a routing choice. Caveat, stated plainly: the deficits D themselves cannot be learned from Seamless (CH2, R30; CJ1, R31: randomly sampled deficits carry no information; CI2, R32: the bond moves 0.001–0.05 within a pair against 0.08–0.18 between sessions). A trained operation can carry the slot; the need dynamics stay innate.

**K2. Context changes rates, not where the state rests.**
- Form: s_{t+1} = s_t − Δ M_θ(c_t) ∇_s E_θ(s_t), M_θ(c) positive definite (e.g. L Lᵀ + εI).
- From: P3 (R22: context binds catalysts, "provably not where it rests") → B1 (R24) → D1 theorem (R26) → Fx3 Proposition S (R27); A2 learned energy (R22). CD3 (R26): holds long-run only, within a conversation context can still decide the end point.
- Lets learn: temperament (the minima of E) separate from what the moment can do (the mobility).
- Short because: a preconditioned gradient step on a learned energy; one line.

**K3. Norm-preserving mixing.**
- Form: s_{t+1} = Λ ⊙ (Q_θ s_t) + B x_t with Q orthogonal or unitary (Cayley of a skew matrix, or a brick wall of 2×2 rotations), damping Λ the only sink.
- From: B5 exact unitarity (R24; CB2 repair: brick-wall rotations, no solve); E4 (R28; CE2: "the best stability over months of its three"); Fn1 conserved totals (R27).
- Lets learn: long-range carrying of content over hours without blow-up or vanishing.
- Short because: a standard unitary-RNN parametrisation.

## 5. Training signals and objectives

**T1. Multi-horizon prediction of both people's next features, bootstrapped.**
- Form: L₁ = Σ_i ‖μ_{θ,i}(s_t) − T_{t,i}‖², T_{t,i} = (1 − e^{−s_iΔ}) p̄_{t+Δ} + e^{−s_iΔ} sg(μ_{θ,i}(s_{t+Δ})), with p̄ the next features of her and of him.
- From: B3 eq. 1 (R24); A4 self-prediction (R22); F3 forward lenses (R23). CE2 (R28): report in nats per frame, not % relative NLL.
- Makes the state carry: what will happen to her body and to him over seconds to minutes. Seamless records both people, so every session trains both directions.

**T2. Her run of him distilled toward his own run (privileged or hindsight teacher).**
- Form: L₂ = ‖ŝ_t − sg(s^{(him)}_t)‖², where ŝ is her seat's state of him (S2) and s^{(him)} is the same operation run on his side with his own features, or with his next 300 ms of features as hindsight.
- From: A3 cross-perspective term (R22; critics 1–3 rank it the best mechanism to carry over); C8 teacher (R25); critic 2 and C6/C10 (R22): without privileged or hindsight inputs the teacher sees what the student sees and teaches little.
- Makes the state carry: an estimate of his inner state through her own operation (Principle 3), trained label-free.

**T3. Forcing prediction through the coupling.**
- Form: L₃ = ℓ(u_{t+1}, h_θ(C_t)), where C_t is only the coupling part (S1's correlation, S2's cross block), plus an ablation contrast.
- From: A7 (R22, C10: the coupling may stay unused under a pure prediction loss).
- Makes the state carry: relational structure that a model predicting each person alone would skip.

**T4. Controls written into training and comparison.**
- Turn state as a known input, and a test that the same turn phase lands in different regions (CC1, R25; CD1's five-part protocol, R26); a time-shuffled arm (CH2, R30); a matched GRU learnability gate before any full run (D1, CD2, R26); age-corrected or pre-aged slow parts (CE2, R28: slow state reaches 0.0006–11 % of its live size in a session).

## 6. Facts about the data that constrain any objective (not ingredients)

- Partners' faces co-vary minute by minute only in the smile muscles; a conversation holds about two laughs and two or three strained moments; most of what links two people runs through words and turns (R3, from the Mac's M3 counts).
- A person's own style dominates expressive behaviour; the partner barely matters for positive expressions (R5, Social Relations Model reading). Laughter is mostly the laugher's temperament, about 56 % actor and 4 % partner (CG1, R29).
- Seamless pairs do about 9 conversations per session (R5), but almost nobody appears on a second day (about 1.2 sessions per person, CJ2, R31).
- Regions learned on Seamless may just be turn phases (CC1, R25).

## 7. Dropped, by kind

- **Hand-derived behavioural laws:** catharsis sign orders (Ix3, J3); "showing protects, holding primes"; attachment-style corners and their switches (Fx1, Fx2); loyalty as a lowered leaving bar (M2); the fold threshold of play (Ix1); mourning flows between named compartments (In3); grievance pins (H5); Charnov's self-consistent leaving rate as a law (J4, kept only as R3's sparse threshold). Each decides a behaviour in advance.
- **Named situations, behaviours or affects in a mechanism:** shame, guilt, exposure, owing, protest, play frames, still face, bids, hurt crease classes, loss and reunion laws, rejection sensitivity terms. Each names what should emerge.
- **Hand-set bond machinery:** s_ans, echo and answer windows (1.5 s, 30 s), liveness thresholds, intake formulas, rate identities, Liu–Dulac constants. The learnable remainder is R2 and K1.
- **Ledgers and bookkeeping no forward pass needs:** provenance labels and tracers (B1, D1; CB3: "the labels carry none of its guarantees"), exit tallies, pending-business ledgers as accounts, precedence ledgers, snippet counts.
- **Certificates about hand-set dynamics:** conservation proofs, unitarity errors, cascade bounds, spiral thresholds, fixed points to five decimals. Useful once checked on trained weights, not ingredients.
- **Physical solvers whose cost is the point:** the watershed terrain (C1, E3), hologram media (C2), prestressed frame equilibria (C4, E2, H2), reaction–diffusion face mesh (Fn3, H4), vortex integration (Fn1, H3), nucleation lattices (Fn2; CF2: gradient descent learns the barriers away), crease lattices (Fn4, H5; CF3: saturated LSTMs also count exactly). Their transferable properties are kept as S3, U8, U9, K3.
- **Switch placements:** report 24 §7 (a)–(k), own-time, tact, disclose and protest valuation, guilt observed, filler snippets, the looking-glass rate. They stay on the operator's list, untouched.
- **Coupling to Claude:** K9 snippet rules, draft scoring, fixed prompt notes, max_tokens rules. Binding, but not part of the operation.
- **Patches of other hand parts:** twin-run audits, debts to keep intake bounded, still-face caps, contact counters, the logged-jitter instrument as live machinery (no jitter exists in recorded data).
- **Earlier searches (Reports 1–21):** the MiniCPM-o coupling frame, the F22 face safety net, ε_T budgets, the anti-copy guards K1–K8 (withdrawn by the operator, R14), the measurement specs (kept only as the data facts in §6).

## 8. Top 8, ranked by what each would add to a short trained operation

1. **R1, reading him through her own body** (ridge inverse of her own trained decoder): Principle 3 in one line, with weights shared with her output.
2. **S1, the joint dyad state** (bilinear, his evidence on the right, her Gram on the left): relational affect native to the state type; he moves her only as far as coupled.
3. **T1 + T2, multi-horizon prediction of both people, plus her run of him distilled toward his own run**: a label-free objective that makes the state carry both bodies' futures and her estimate of him.
4. **U2, yield** (elastic part decays, excess beyond a learned threshold is kept): what lasts is decided by size, one soft-threshold.
5. **U1, fast-weight write with momentum**: a mood that is about a situation key, learned while living.
6. **U5, consumable key mass**: habituation, wear-out and recovery inside the read, one scalar per slot.
7. **K1, need overlay with an efference copy**: what is learned from data stays need-free; innate needs added without leaks.
8. **R2, reflection kernel**: separates his contribution from his echo of her, a learned convolution in place of every hand echo window.

Close behind: S3 (silent half setting the poles), U3 (write gated by his gaze), U7 (signed lead–lag area), R3 (budgeted sparse read).
