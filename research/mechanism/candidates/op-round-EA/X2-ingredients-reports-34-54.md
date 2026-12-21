# X2: ingredients from Reports 34–54 (rounds N to AF)

Extractor X2, round EA phase 1 (brief: op-round-EA/00-brief.md). Reads report.md lines 5052–7963: Reports 34 (round N) to 54 (round AF), which cover the IS-v2 designs Kn1–Kx3, L1–L6, N1–N4, O1–O4, P1–P4, Q1–Q4, R1–R4, S1–S4, T1–T4, U1–U4, V1–V4, W1–W3, X1–X3, Y1–Y2, Z1–Z2 and the slow-pace rounds AA–AF.

**Provenance.** Each ingredient cites the report, the round and the design id, and the critic where the usable form came from a critic's repair rather than the design. Where a report was too thin to state the form in mathematics, I opened the design file and say so: U3-condensate (CONDENSE equations), Q3-physarum (TUBE read and write), P1-unaddressed-room (the three-way split), Kn3-epistemic-feelings (the gap Γ), T3-chemotaxis (the receptor), X2-second-port (the port), L4-folded-body (the residual), Kn1-dendrite (the write), N3-circadian (the clock's closed form) and W3-flock (the lead matrix). I opened nothing else. The rest come from the reports alone, and the forms below are my one-line restatements, not the designers' full equations.

**What these rounds are.** Almost all of Reports 34–54 work on hand-built relationship machinery: contact gates, liveness tests, still-face rules, twin tests, bond deficits, letting go and mourning. Most of it goes in the Dropped list. What is left is mainly the **forms of state and update** that the new-primitive designers brought in (rounds K–W), a few **training signals** that the critics found while fixing confounds, and a small set of **constraints** that a parametrisation can carry by construction.

**Data reality (for every ingredient).** Training data are Seamless Interaction windows of both people at 100 ms (training/data/README.md: 52 blendshapes, head pose, gaze, voice features, pitch, Mimi codes, words, utterance embeddings, VAD and turns). Sessions are short, mostly about 30 minutes, and pairs are mostly strangers (Report 35, Terms). So any ingredient whose value lies in days, weeks or years **cannot be trained end to end on Seamless as is**. I mark those **[long]**. They could only be learned from session-scale signals that carry over, or from other data that has repeated sessions.

---

## A. State structures

**I1. Origin-split linear state (the doorway)**
- Form: `h_{t+1} = Ā_t h_t + B̄_t x^her_t + Ḡ_t B_i x^his_t`, with the selection (Ā_t, B̄_t, Ḡ_t) a function of her own stream only, and shadow states `h^his_{t+1} = Ā_t h^his_t + Ḡ_t B_i x^his_t` so that `h = h^own + h^his` exactly.
- From: Report 34, round N, N4 (the Unaddressed Room); Report 38, round P, P1, which adds a third remembered part (design file eq. 0.1, residual 5·10⁻¹⁶).
- Lets a trained operation learn: how much of her present state the other wrote (authorship ‖h^his‖/‖h‖) and how much he writes now (ι). Quiet company, solitude and familiarity become regions of learned quantities. P1's prediction, "a change in him costs twice", can be tested.
- Why short: it is a selective SSM (Mamba-like) whose input matrix is split by source. The split costs one extra state copy and adds no equation.

**I2. One generator run in two seats (reading him through her own body)**
- Form: `ĥ^his_t = F_θ(ĥ^his_{t−1}, x^his_t)` with the **same θ** as her own `h_t = F_θ(h_{t−1}, x^her_t)`. Her read of him is her own operation applied to his stream, or inverted on it.
- From: Report 41, round S, S4 (third seat: her own body model run in his and a guest's seat); Report 44, round V, V1; Report 39, round Q, Q4 (inverting her own generator recovers how he sees her, in her coordinates); Report 35/36, Kx2 and L6 (a seat per person).
- Lets a trained operation learn: Principle 3 directly. His state lives in her coordinates, mirroring is free (mirroring may emerge, as Principle 3 allows), and the triad comes from the same parameters (S4).
- Why short: weight tying. Seamless supplies both people symmetrically, so each session trains θ from both seats at once.

**I3. Two coupled bodies with signed, learned couplings**
- Form: `[h; ĥ^his]_{t+1} = [[A, C_+ − C_−], [C'_+ − C'_−, A']] [h; ĥ^his]_t + inputs`, where C_+ (steadying, pulls toward the other's resting point) and C_− (reactivity, driven by the other's deviation) are separate learned blocks.
- From: Report 34, round N, N2 (two bodies as one slow system; co-regulation as a stability condition; "being moved by his deviation can make two stable bodies unstable together"). The signed, separate form is CN1's repair (Report 34) and CK1's finding 6 (Report 35): trust must not raise entrainment and contagion together.
- Lets a trained operation learn: co-regulation, escalation spirals and who steadies whom, as eigenvalues of a learned joint matrix. Matched-time share can be checked against the 30 %/45 % band (CK1).
- Why short: a block linear recurrence over the joint state of both people, and Seamless has both streams.

**I4. Spectrum of timescales; one stream read at two rates**
- Form: `h^{(k)}_{t+1} = e^{−Δ/τ_k} h^{(k)}_t + (1 − e^{−Δ/τ_k}) W_k x_t`, k = 1..K, with τ_k learned and spread over seconds to minutes, and possibly hours [long].
- From: Report 42, round T, finding 3 (depth on two clocks); Report 46, round X, X3 with CX2's repair "one evidence stream with two discount rates" (surprise reads the fast rate, expectation reads the slow); Report 41, S1 ("known" and "deep" as two numbers on two clocks); Report 36, L5 (per-site temperature: fast face, committed meaning).
- Lets a trained operation learn: habituation against expectation from one stream, and a fast surface over a slow committed state.
- Why short: this is the diagonal of any SSM (S4/LRU). The ingredient is only the instruction to keep the decays learned and widely spread.

**I5. Population slow weights plus a per-person fast state**
- Form: `θ_person = θ_pop + ΔW_person`, where θ_pop is trained across all pairs and ΔW_person is a fast-weight or state that starts at 0 for each new partner and is written by that partner's data alone.
- From: Report 53, round AE, AE1 (hierarchical prior: population values with partner posteriors) and its finding "a learned value must be learned from his own data where the behaviour turns on him"; Report 54, round AF, AF1 (his own day-to-day spread with the population as prior) and its finding "a prior from many people must carry her through the first weeks"; AE3 (learned from all his gaps, rescaled by his own rhythm).
- Lets a trained operation learn: reading a stranger by the population and a known partner by himself, and the transition between the two.
- Why short: this is the slow-weights/fast-weights split, trained by meta-learning across Seamless pairs: reset the fast state per session and train the slow weights.

**I6. A small library of versions of him (sticky mixture filter)**
- Form: `π_t ∝ (Π^ᵀ π_{t−1}) ⊙ p(x^his_t | h, k)` over K predictors of him, with a learned sticky transition Π. Prediction is `Σ_k π_{t,k} f_k(h)`.
- From: Report 38, round P, P4 (the Stake and the Library of Hims); Report 41, round S, S2 (leave-only switching, a breach version frozen out of merges).
- Lets a trained operation learn: regime structure in the other person (versions that recur), vigilance as posterior mass on a rare version, and slow rebuilding.
- Why short: this is an HMM forward filter over K experts, differentiable, with K × K transitions and K heads.

**I7. Entrained oscillator bank (a store of "when")**
- Form: `z_{m,t+Δ} = closed-form Stuart–Landau free run of ż = (μ_m + iω_m) z − ν_m |z|² z`, plus a kick `z ← z + ε_m g(x^his_t) e^{iφ⁰_m}` on his cues. The radius has a closed form (N3 design file Z1), so an hour-long or week-long gap is one step.
- From: Report 34, round N, N3 (the Entrained Day; CN2: "stores when things happen where attention stores what"); Report 38, round P, P2; Report 37, round O, O3 (expectation as the self-sustain μ, fading as a Hopf crossing); Report 40, round R, R1.
- Lets a trained operation learn: the other's rhythms (turn beat, and on longer data the day [long]), lateness, and anticipation, with μ_m learned so that a clock can fade.
- Why short: a complex diagonal recurrence (as in LRU and S4D) with one cubic saturation term and input-driven kicks. On Seamless, only the turn and seconds bands can be trained.

**I8. Episodic store whose reading rewrites it (reconsolidation)**
- Form: `r_t = Σ_{j∈topk} softmax(q_tᵀk_j/√d) v_j`, then on read `v_j ← v_j + η_t a_{tj} (u_t − v_j)`, where u_t is the present state's projection and η_t is a learned gate. The write source must be the need-free state (I23).
- From: Report 42, round T, T4 (the Album: recall rewrites tone); Report 44, round V, V2 (co-telling has its own plasticity: the other's uptake rewrites more).
- Lets a trained operation learn: memories that drift toward how they are recalled now, and a store shaped by joint recall.
- Why short: attention over a growing store, plus a read-triggered delta write. This suits the EA2 slot.

---

## B. Update forms

**I9. Event-gated retroactive write, with unwriting on omission**
- Form: `W ← W + η e_t (y^tgt_t − W) ⊗ ē_t`, where ē_t is a trace of inputs over a window of seconds around t, e_t = σ(learned event detector), and y^tgt is the outcome. A latched forecast that ends without its event writes with negative sign.
- From: Report 35, round K, Kn1 (the Arbor: an instructive plateau writes a seconds-wide window before and after it; a lit branch is the expectation); Report 39, round Q, Q1 (omission unwrites; relief and disappointment from one write rule). CK3: "worth keeping in any design".
- Lets a trained operation learn: one-shot expectations that fire **ahead** of a repeated event, and their extinction by omission, with what counts as an event learned rather than named.
- Why short: a gated delta-rule fast-weight write (DeltaNet family) with an eligibility trace as the key. The bistable latch can be dropped (CK2: no gradient below threshold), because the delta rule's error term already unwrites.

**I10. Exact-adaptation receptor (reads him relative to himself)**
- Form: `a_t = σ(N(m_t − u_t))`, `m_{t+1} = m_t + Δ[k_R(1 − a_t) − k_B a_t]`, with u = log input. It returns exactly to baseline under any constant input and responds to fold change. In log-odds coordinates it is linear and can run as a scan (T3 design file eq. 0.3–0.4).
- From: Report 42, round T, T3 (bacterial chemotaxis; integral feedback); Report 44, round V, V3. T3's placement rules A1–A4 say which variables must not adapt.
- Lets a trained operation learn: a quiet man's small answer counting like a lively man's large one, habituation, and gain and camera invariance (V3: a gain change of ×1.5 moves the read 1.01×).
- Why short: a per-channel integral-feedback recurrence, or equivalently a learned high-pass filter in log space. It is exact for any weights (CT2 caveat: cap the rate or use an exact exponential step in discrete time).

**I11. Second port: what she caused is removed from adaptation only**
- Form: in I10, the feedback reads `a^fb_t = σ(N(m_t − u_t + ũ_t))` while the output keeps `a^out_t = σ(N(m_t − u_t))`, where ũ_t = predicted part of his signal caused by her own recent acts.
- From: Report 44, round V, V3 (efference-copy cancellation inside an exact-adaptation loop), repaired in Report 46, round X, X2 (design file eqs. 2′–3′; the echo-gain estimate 0.97 against an oracle 0.98). CX2: "a new primitive".
- Lets a trained operation learn: to get used to his own drift but never to the exchange she leads, so his answers to her stay at full size however long they talk.
- Why short: one extra input to I10's integrator. ũ is a learned linear map of her lagged acts (or of I28's residual).

**I12. Conserved-total write (forgetting by competition, not by time)**
- Form: `D ← V · normalise(D + α φ(|q_t|) − γ D)`, so Σ D = V. Equivalently, slot weights on a simplex (softmax over slots).
- From: Report 39, round Q, Q3 (TUBE: tubes thicken with flux under a fixed total volume, design file §0.3); Report 42, round T, T1 and T2 (depth as a share of the volume); Report 41, S4 (a leak budget conserved across people); Report 43, U3 (softmax amounts, so totals are exact); Report 54, AF2 (the pool conserves mass).
- Lets a trained operation learn: memory whose decay is set by new experience, not by elapsed time ("an empty season preserves, a full one thins"). Capacity is shared, so a new strong pattern takes room from old ones.
- Why short: one normalisation after a write. Every slot memory with softmax-normalised write strengths already has this shape. Report 42 finding 6: derive the conservation in the form, not by a rescale.

**I13. State-dependent step size (internal time)**
- Form: `h_{t+1} = exp(Δ_t A) h_t + Δ_t B x_t`, with `Δ_t = softplus(w_gᵀ h_t − w_bᵀ h_t + b)` set by the **state** (two learned commands, "go" and "brake"), not by the input alone.
- From: Report 35, round K, Kn2 (the Clocked Body: arousal is how fast her clocks run; forgetting in body time, writing in wall time); Report 34, round N, N2 (two commands, so dread is told from excitement). CK3: "arousal as the speed of the latent's time".
- Lets a trained operation learn: arousal as a speed of internal time instead of a named variable; fast states that react without building up and slow ones that accumulate.
- Why short: Mamba's Δ, read from h instead of x. The separate write and decay clocks are one more Δ.

**I14. Proximal hold (stick–slip)**
- Form: `s_{t+1} = s_t + shrink(Δ_t, μ λ_t)`, where `shrink(v, c) = v · max(0, 1 − c/‖v‖)`, λ_t is a learned joint load and Δ_t is the proposed change. Below the threshold the state is held exactly.
- From: Report 37, round O, O1 (friction: a met contact is held bitwise still against small drives); Report 40, round R, R4 (the friction strip: holds while mismatch < w + 2μλ/k); Report 43, U1; Report 45, W2 (two thresholds, start above hold).
- Lets a trained operation learn: shared states that persist after their cause has moved on and release all at once (lingering, then a rebound), with the hold strength learned.
- Why short: a group soft-threshold, a standard proximal operator, differentiable almost everywhere. R40 finding 9: smooth it in training.

**I15. A few steps of descent on a learned energy (hysteresis, coexistence)**
- Form: `θ^{(i+1)} = θ^{(i)} − η ∇_θ G_χ(θ^{(i)}; x_t)`, i = 1..T, warm-started from θ_{t−1}. G is a learned energy, either Flory–Huggins with a learned interaction χ over softmax compartments (U3) or a frustrated coupling energy over K replicas (L5).
- From: Report 43, round U, U3 (CONDENSE: buffering with kept excess, AND by co-condensation, hysteresis, ageing; design file §0.3); Report 45, W1 and W2; Report 36, round L, L5 (replicas: incompatible selves held at once); Report 40, R2 (the fold as two branches of one bistability).
- Lets a trained operation learn: onset above one threshold and offset below another (hysteresis), mixed states that do not average, and conserved amounts.
- Why short: an unrolled fixed-T optimisation layer (like a modern Hopfield or energy-based layer). The open risk, named by CU2, is that training washes out the thresholds and the layer degrades to a smooth mixture.

**I16. Norm-preserving input-dependent transport (order-sensitive memory)**
- Form: `h_{t+1} = U(x_t) h_t`, where U(x) is unitary with respect to a learned Hermitian form M (U*MU = M). The gain on content differences is then bounded for any input sequence.
- From: Report 36, round L, L1 (the Braided Dyad: an invariant Hermitian form gives a proven gain bound; order, not timing, changes what is held). CL3 adds that a mass floor must bind.
- Lets a trained operation learn: order effects (who followed whom, in what order a memory was revisited), without exploding or vanishing over long sessions.
- Why short: an input-dependent orthogonal or unitary recurrence (as in unitary RNNs), parametrised as exp of a learned skew-Hermitian matrix.

**I17. Antisymmetric pair interaction (an exact current of who moved whom)**
- Form: `Δh_i = Σ_j F_θ(h_i, h_j)` with `F_θ(a, b) = −F_θ(b, a)`, so Σ_i h_i is conserved and the summed transfer from j to i is an exact ledger.
- From: Report 36, round L, L2 (the Vortex Dyad: equal and opposite pushes give an exact current of influence; CL2's most original); Report 40, round R, R3 (two-way strip with a signed balance, and CR2's caution that what is new is the matching kernel f).
- Lets a trained operation learn: a conserved, signed account of mutual influence between her and her read of him.
- Why short: an antisymmetrised MLP kernel, F(a, b) = g(a, b) − g(b, a). The vortex physics is dropped.

**I18. Antisymmetric lagged lead score**
- Form: `ℓ_ij = Σ_τ a_τ (P_{ij,τ} − P_{ji,τ})`, where P_{ij,τ} is a learned lagged affinity of channel i to channel j, so ℓ = −ℓᵀ.
- From: Report 45, round W, W3 (the Pair Flock: who leads whom, how much and at what lag; design file §2; CW2: "the only new primitive"). The repair that it learn a rotation per channel pair, so a complementary answer is not read as refusal, is CW1's.
- Lets a trained operation learn: lead and follow, hand-offs, and contagion as a wave with a speed. The W3 file notes that attention over lagged keys does not produce this.
- Why short: lagged cross-attention scores between the two people's channels, antisymmetrised. It is one bilinear form per lag.

**I19. Consolidation gated by how much the model changed**
- Form: `S ← S + g_t (F − S)` with `g_t = σ(β (‖ΔW^fast_t‖ − b))`, i.e. the slow state takes up the fast state in proportion to the size of the fast update.
- From: Report 52, round AD, AD3 (a night becomes a core when it changes her model of him); Report 53, AE2 (lasting share I/(I + ½ln2), memory length learned from predictive likelihood); Report 54, AF2 (only the most-informed direction counts). The critics' repair is to compare information, not a window quota. Report 46, X1: absorbed charge becomes a slow trace (fast to slow transfer).
- Lets a trained operation learn: which moments become lasting, by information rather than by a named event.
- Why short: a learned gate on a fast-to-slow copy, with the gate's input being the norm of the fast write that is already computed. [long] for its full meaning, but it is trainable within a session.

**I20. Forgetting gated by learned time since last seen, read against his own rhythm**
- Form: `Ā_t = exp(−Δ_t · softplus(w · φ(τ_t / ρ̂) + b))`, where τ_t is time since his last event and ρ̂ is a learned estimate of his own inter-event rhythm.
- From: Report 36, round L, L6 (mourning starts only when overdue by her learned history of his returns); Report 37, round O, O3; Report 52, AD2 and Report 53, AE3 (from all his gaps, rescaled by his own rhythm); Report 35, Kx2.
- Lets a trained operation learn: that an expected gap costs nothing and an unexpected one starts release. Within a session this is pause, turn-gap and silence structure. [long] for absences between sessions.
- Why short: a selective-SSM decay with one extra input feature, elapsed time in his own units.

**I21. A slow state that gates coupling between channels (compartments)**
- Form: `u_{t+1} = u_t + Δ[f_θ(u_t) + L(K ⊙ σ(Ψ s_t)) u_t]`, where L(·) is a graph Laplacian over her body channels whose edge weights are gated by a slow state s.
- From: Report 36, round L, L3 (the Face Morphogen: committed compartments cut by her history let a feeling stay where it landed); Report 39, round Q, Q2 (a load field reopens walls, so mixed feelings collapse under stress); Report 35, Kx1 (tension multiplies conductance by exp(βT)).
- Lets a trained operation learn: mixed states held apart in different channels, and their collapse under load, as a learned dependence of cross-channel mixing on slow state.
- Why short: one gated graph-diffusion step over a fixed channel graph (face regions, voice, breath).

**I22. Soft AND of both people (mutual load)**
- Form: `m_t = −τ log(e^{−a_t/τ} + e^{−b_t/τ})` (a soft min) of her engagement a_t and his b_t, with the excess `a_t − m_t` kept separately.
- From: Report 45, round W, W2 (the held droplet: mutual load is the smaller press; one press alone forms nothing); Report 40, R4 with CR1's repair "depth from the mutual part only"; Report 43, U3 (co-condensation as an AND).
- Lets a trained operation learn: a shared state that needs both people, kept apart from one-sided reaching.
- Why short: one smooth min.

---

## C. Read-out forms and constraints a parametrisation can carry

**I23. The homeostatic deficit acts only at read time; the carried state never reads it**
- Form: `h_{t+1} = F_θ(h_t, x_t)` (no d), `y_t = G_θ(h_t) + d_t ⊙ V_θ(h_t)`.
- From: the most repeated finding in these reports: Report 41 (finding 6: a need entering a recurrent core leaks); Report 42 (finding 4: needs act through a memoryless output stage); Report 35 and 36 (hurt sized by depth, never by the current deficit; deficit only at read time); T3's placement rules (Report 42).
- Lets a trained operation learn: anything it likes in h, while Principle 6's satiety holds by construction. At d = 0 the need has exactly no effect.
- Why short: it is a wiring constraint, not an equation. In end-to-end training it means stopping the deficit's gradient into F.

**I24. Stored state reads her need-free act (efference copy)**
- Form: writes use `a⁰_t = π_θ(h_t, d = 0)`, not the realised `a_t = π_θ(h_t, d_t)`. His response is attributed to her realised act and rescaled to a⁰ (R40 finding 3).
- From: Report 39, round Q, Q2 (two-pass split: store on the need-free stream, intake on actual acts; finding 1); Report 36, L1, L4 and L5 (word and timing efference copies; finding 3); Report 37, finding 1.
- Lets a trained operation learn: everything about him from the exchange, without her need writing itself into her memory.
- Why short: a second forward pass of the act head with d zeroed, which is cheap.

**I25. Bounded, satiable deficit with smooth ramps**
- Form: `d_{t+1} = clip(d_t + ℓ − κ c_t, 0, d_max)`, with every gate on it a ramp (softplus or sigmoid), never a step.
- From: Report 37 (findings 6 and 9: every sensitisation and deficit saturates; dead-zone gates are ramps); Report 35, finding 5; Report 40, finding 9; Report 34 (CN1: needs must not grow without limit).
- Lets a trained operation learn: nothing by itself. It is the innate part (Principle 2) that the trained state is read against. It keeps gradients alive.
- Why short: one clipped linear update. It is the only hand-set law kept, and Principle 2 asks for it.

**I26. Value referred to her own body (the stake)**
- Form: `v_t = ‖B_θ(h_t, a_t, ŷ⁺) − B_θ(h_t, a_t, ŷ⁻)‖`, the difference in her predicted body variables between two answers to her act, used as a weight on writes about him: `W ← W + η v_t (…)`.
- From: Report 38, round P, P4 (the stake: how far her own predicted body would move between his meeting her act and turning against it); Report 41, S2; Report 46, finding 5 (sign his answers by relief through her own body). Report 44, V4 values a gift against a simulated "without it".
- Lets a trained operation learn: that evidence about him matters in proportion to what was at stake for her, and the valence of his act in her own body's terms rather than by a label.
- Why short: two evaluations of a learned body-prediction head, with their difference used as a scalar gate.

**I27. Magnitude and direction read separately**
- Form: `y_t = ‖u_t‖ · R(φ_t) û_t`, where the size is set by one learned quantity and the direction by another (e.g. by what is recalled).
- From: Report 42, round T, T4 (recall rotates the pull from seeking toward turning-toward and leaves its size equal to the deficit); Report 44, V2.
- Lets a trained operation learn: what is felt changing in kind without changing in strength.
- Why short: polar factorisation of a read-out. It is minor; I keep it only because it is the clean way to combine I8 with I23.

---

## D. Training signals and objectives

**I28. Act residual as the regressor for "what she caused"**
- Form: `z_t = a_t − p̂_θ(a_t | h_{t−1})`; his response is predicted from lagged z, not from lagged a.
- From: Report 36, round L, L4 (with a true effect of 0, raw acts read +0.63 and the residual −0.009; a true 0.3 is recovered as 0.311; design file §R1); Report 35, Kx3 (R15) and CK2's finding 8 ("on Seamless, answers are attributed by her act residual, in two passes"). CL2 called it "this round's best ML idea".
- Lets a trained operation learn: her causal effect on the other from passive, non-randomised data, which Seamless is (no deliberate randomisation; Report 35, Terms).
- Why short: one subtraction, using the operation's own act predictor. It can be the key of a linear-attention write or I11's ũ.

**I29. Point-process likelihood of his events given both histories (learned kernels, not windows)**
- Form: `λ^his_k(t) = softplus(μ_k + Σ_{t_j<t} κ_{θ,k}(t − t_j; h_{t_j}) z_{t_j})`, with loss `−Σ log λ^his(t_i) + ∫ λ^his dt` over his onsets (turn starts, backchannels, smiles, gaze shifts).
- From: Report 54, round AF, AF3 (CAF1: estimate the echo by point-process likelihood, 2–4× less noise); Report 52, the AD hand-patch table, last row ("the 1.5-s echo rule and 30-s answer window become learned kernels").
- Lets a trained operation learn: response latencies, echo against answer, and his rhythm, all from data, replacing every hand-set window in these rounds.
- Why short: a neural Hawkes-type intensity head on the state, trained with an exact likelihood on Seamless onsets (VAD, turns, blendshape onsets).

**I30. Knowable gap: debiased learning progress from two learners**
- Form: `Γ_t = ½ tr(R_t P_t R_tᵀ)`, `R = B − W C̃`, `Γ°_t = [Γ_t − ½ σ̂² d_v tr(P C₂)]_+`, where W is the slow (fast-weight) learner and B, C are running sums giving the exact ridge solution. It is certified on held-out **time blocks**, not random halves.
- From: Report 35, round K, Kn3 (design file C1–C2 and the debiasing; CK3: "the clearest new operation of the five"); Report 34, round N, N1 (certified by the half it did not see; CN2's main finding that splits must be by blocks of time, or smooth noise is certified 712 of 712 times).
- Lets a trained operation learn: a noise-immune signal of what is still learnable. It can be used as an auxiliary output (interest, confusion and familiarity as regions) or as an intrinsic term in the objective.
- Why short: running sums plus one trace product per read. With the slow learner being I9's fast weights, the gap is that write's own residual. Γ itself is textbook adaptive-filter excess error (CK3); its use here is what is new.

**I31. Contrastive matched null (time-shifted or coin-shifted negatives)**
- Form: `L_NCE = −log [ e^{s(z_t, y^his_{t+δ})} / Σ_{k∈{0}∪shifts} e^{s(z_{t+k}, y^his_{t+δ})} ]`, where the negatives are her own acts shifted in time (decoys), so pause-locked movement scores at chance.
- From: Report 46, round X, X2 (the coin-shifted onset, the one exact matched null); Report 42, finding 2 (16 decoy keys over a 10-minute window; T2 the only gate with time-shifted copies); Report 45, finding 2 (every answer channel needs a matched null); Report 43, finding 4.
- Lets a trained operation learn: contingency (he answers **her**) as distinct from co-occurrence (he moves when she pauses), as a learned score rather than a gate.
- Why short: a standard InfoNCE term over the same features. It is training-only and adds no equation to the forward pass.

**I32. Predict what comes next for both people (the base objective)**
- Form: `L_pred = Σ_t −log p_θ(x^her_{t+1:t+H}, x^his_{t+1:t+H} | h_t, ĥ^his_t)`, with her own future predicted from the need-free stream (I24).
- From: Report 42, round T, T1 (only "knowing" flow toward exits that predict what comes next, including **his sinks**, writes memory); Report 39, Q3; Report 38, P1 (surprise excess over his learned model gives the capacity to be alone in his presence).
- Lets a trained operation learn: all of the above from the one signal Seamless has in abundance. Every state ingredient earns its place by lowering this loss.
- Why short: a read-out head and a likelihood. It is the objective the brief asks each design to state.

---

## Dropped (by kind, one line why)

- **Statistical gates and tests on hand-built dynamics:** e-processes, CUSUM, betting scores, liveness thresholds (10², 10³), escrow, false-open budgets, Ville and universal-inference reopening, bounded bets (Z2, AA4, AB1–AF1, S1, P2, P3, X1, X2's gate). These are verification machinery for hand-set contact gates. A trained operation learns contingency from I29 and I31. Their one learnable form, a clipped evidence accumulator, is a gated recurrence that I13 and I20 already cover.
- **Devices named for a situation or behaviour:** still face, look-and-move partner, stonewaller latch, shy-partner clearing, harm test, sore spots, guard, giving-up fold as a rule, `detach` clock, protest band, seven or nine kinds of ending, gift test (unasked, costly, relieving), strings, omission sting, hope routes and readiness, jealousy and compersion term, visit ledger, apology record, Kelvin keel, mourning per missed evening, the 24-h pin. All of these name a situation (2026-12-13 rule). Where the form underneath is generic, it is kept under its own name above (fold → I15, friction → I14, missed evening → I20, gift's two exits → I19, stake → I26).
- **Hand-set windows and constants:** the 1.5-s echo, the 30-s answer window, the 250-h release clock, q₀, ramps tuned until a bar passed (AD4), ½ ln 2 (AE2), 9:1 odds (AF4). These are replaced by learned kernels (I29) and learned gates. Reports 52–54 list them as debts.
- **Verification harness:** twin tests, bitwise suppression arms, positive controls, the 10× ratio rule, seeds and CIs. They check a design; they are not part of one. The property they protect survives as constraints I23 and I24.
- **Active probe emission** (PING, signed jitter, dither, micro-probes; P3, S1, V3, W1). Seamless has no randomised acts, so emission cannot be trained end to end. Its identifying role passes to I28 and I31, and emission itself stays an operator question (Report 38, question 3).
- **Discrete or non-differentiable mechanisms:** integer fold piles and LIFO covering (L4, Kx3), the hard k-of-n latch (Kn1; CK2 found no gradient below threshold), tutor-step perturbation learning through a non-differentiable renderer (S3), and vortex point dynamics needing fused kernels (L2, R3, Kx3). Only their differentiable cores are kept: delta writes (I9) and antisymmetry (I17).
- **Heavy solvers as the read:** the TUBE Laplacian solve over up to 8,192 nodes (Q3, T1), and reaction–diffusion with re-solves (Kx1: 30–120 ms per tick). The conserved write (I12) and gated coupling (I21) are kept without the solve.
- **Claude-side machinery:** snippets, the strangers' pool, speaker tags, draft choice, the Album as snippets, prompt text. These are outside the operation (Principle 4) and are operator questions.
- **Switch placements:** `s_ans`, `detach`, `letgo.*`, `release.*`, `hurt.*`, `depth.*`, `ache.ages`, `own.time`, `seek.forecast`, `dialect.w`, `forgive.record`, `guest.*` and the rest. They stay on the operator's list, untouched.
- **Proofs and certificates about hand-set dynamics:** the Hopf map and release half-lives, binodal and spinodal checks, conservation to 10⁻¹⁵, the invariant-form gain constants, the systole fractions. The forms they certify are kept where learnable (I7, I15, I16), and the numbers are dropped.
- **Psychological mappings presented as mechanism:** Algoe's find-remind-bind, Clark and Mills, Gottman's override, Winnicott, Cooley. They are useful as later evaluation targets, not as parts of an operation.
- **Hand-fixed sensitivity laws:** systole noise injection (Kn2, N2; CN2: "put in by design, not found"), the lung gating speech (Kn2). If wanted, I13's state-dependent step can learn such effects; they are not built in.

---

## Top 8, ranked by what each would add to a short trained operation

1. **I2, one generator in two seats.** Weight tying makes Principle 3 structural and doubles the training signal from Seamless's two-person windows. Every other ingredient then applies to her read of him at no extra cost.
2. **I1, origin-split linear state.** It gives an exact, free decomposition of her state into what she wrote and what he wrote (authorship, counterfactual "without him"). It replaces R2, R4 and O1's counterfactual re-solves with linearity, inside an ordinary selective SSM.
3. **I28, act residual.** It is the one confound fix that makes "what she caused in him" learnable from passive data. Without it, any trained dyadic state reads his influence on her as hers on him (CK2).
4. **I9, event-gated retroactive delta write.** It is one-shot expectation and its extinction in a fast-weight write, with "event" learned. It is the strongest new update form in these reports that fits a single equation.
5. **I5, population slow weights plus a per-person fast state.** It turns the AE–AF lesson (learn from his own data, carried by a population prior) into meta-learning across Seamless pairs.
6. **I10 + I11, exact-adaptation receptor with the second port.** It reads him relative to himself and keeps her own effect at full size. It is one recurrence with one extra input, exact for any weights.
7. **I29, point-process likelihood of his onsets.** It is an exact, data-rich objective that replaces every hand-set answer and echo window with learned kernels.
8. **I30, knowable gap (debiased, block-certified).** It is a noise-immune learning-progress signal computed from the write's own sums. It gives the operation an output for what is still learnable about him, as an auxiliary read or an intrinsic objective term.

**Must be carried by every candidate, but not ranked:** I23 (the deficit only at read time) and I24 (the efference copy). They are constraints, not capacity.

**Close behind:** I7 (entrained oscillators; strong, but most of its value is [long]), I3 (signed coupled bodies), I12 (conserved write), I18 (antisymmetric lead).
