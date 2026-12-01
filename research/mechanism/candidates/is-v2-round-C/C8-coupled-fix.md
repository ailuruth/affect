# C8: The Coupled Fix. Reading him as the exact inversion of the dyad through her own body

IS-v2 round C, cross-breed designer C8, 2026-12-01. Core: **A7** (coupled dyadic dynamics). Donors: **F7** (StarFix, the exact fix) and **A3** (the cross-perspective term with a privileged and hindsight teacher). Written without opening any other round-C file except 00-brief.md. Follows round-A/00-designer-brief.md with Addendum 2: item 10 lists what is open and does not judge novelty. Report 24 §7 (a)–(k) are not decided: §11 exposes each as a switch.

Read for this design: the three parents in full; their round-A critiques (critic-C10 and critic-C11 on A7; critic-C15 and critic-C16 on F7; critic-1, critic-2, critic-3, critic-C6 and critic-C10 on A3); round-A-summary.md and round-A-summary-fresh.md; candidates.md lines for A3, A7 and F7; round-B/00-brief.md §3 item 3; report.md report 24 §7; notes/sweep-2026-12/SYNTHESIS.md, with the underlying notes for the ingredients used (wu-2026-flair-latent-thinking-while-listening for 23, von-oswald-2025-mesanet for 3, rahman-2026-camos-coupled-oscillatory-ssm for 7); the GPU price note (notes/gpu-cost-and-mac-inference-2026.md) and the Seamless note (notes/meta-2025-seamless-interaction.md). Anything from memory is marked [mem].

---

## 0. Summary

**The question.** Can reading him be an exact inversion of a coupled two-body system through her own body?

**The answer this design gives: yes, if faces are not inputs.** In A7, both people's lifted features drive the two streams of a coupled mode system, and "what you put into me" is computed forward. Here **no face, voice or body signal of either person is an input to the coupled system**. Each body is driven by a hidden **drive** (a point in a product of balls, in one shared drive space), and faces, voices and gaze are what the coupled system **emits**. The coupled system is A7's: 512 modes per layer, each a pair (me_k, you_k) under a 2×2 joint operator that is itself state. Given the operator path, the system is linear in the drives. So, over a short window, his observed face and voice are an **affine function of his drive**, whose matrix is the **impulse response of her own body through the present coupling**, and whose offset contains **her own echo in him**, propagated by the same coupling. Solving for his drive is then a weighted least-squares problem on a ball, which F7's StarFix solves **exactly and globally** (secular equation), returning not only where he stands but **how sure she is in each direction, how strained the reading is, which of his channels disagree, and whether two readings fit equally well**.

**What each parent supplies:**
- **A7** supplies the body: the coupled mode field, the coupling operator as state (pattern, lock, detuning, transfer), its Hebbian entrainment, its memory per person, the exact source split, ∇D-only needs with a dead zone.
- **F7** supplies the act of reading: the exact fix with its precision, pressure, gap and intercepts; "where would I have to stand to make that face, starting from where I am"; memory stars laid where the chart fails; the frozen instrument.
- **A3** supplies the teacher: on Seamless, the reading of B from A's seat is trained toward B's own **first-person fix of B**, computed by the same operation with privileged sights (B's next 300 ms of motor command, B's planned utterance) and with hindsight (what B went on to do over the next 2–8 s). The exact inversion pins the visible directions of his drive; the teacher trains how the invisible ones are filled.

**The new composite operation, CoFix** (§2.3): a StarFix whose stars are the coupled impulse responses of her own body, whose altitudes are his observations minus her own predicted echo in him, and whose prior is his dead-reckoned track plus her own position. It is used four times per update: to read him (mirror fix), to read him again for the bond meter on a need-blind shadow path (intake fix), to read what he has done to her own body (felt fix), and, in training, to compute B's own first-person fix as the teacher.

| | |
|---|---|
| Fast state | coupled modes 16,384 + operator field 40,960 + layer-1 source tags 10,240 + fast weights 196,608 + four fixes (4 × 4 skies × (64 position + 2,080 precision)) ≈ 34,300 + dials ≈ 400 + reserves 28 ≈ **0.30 M reals**; plus a derived sensitivity state ≈ 1.6 M reals (§2.4) |
| Per person | ≈ 1.4 M reals (A7's remembered operator and fast-weight chain, his weeks-long baselines, his dead-reckoning adapter) |
| Parameters | ≈ **72 M** (A7 body ≈ 58 M without layer-1 W_o; her sight generators, catalogs, flow head and his dead reckoning ≈ 14 M) |
| Training | ≈ **140–195 H100-h per full run, ≈ $400–780**; one-time feature extraction ≈ $400–900 (A7's stage 0); programme with sweep ≈ $3.3–5 k. Reduced setting (switch i): ≈ $150–280 per run |
| Inference (estimate) | ≈ 0.56 GFLOP per 15 Hz tick; **≈ 8–15 ms per tick**, p95 ≤ 25 ms; **< 1.2 GB** |

---

## 1. The cross: what each parent brings, what had to change, which objections it repairs

### 1.1 What each parent brings and what changed

| Parent | Brings | What had to change for it to fit |
|---|---|---|
| **A7** (core) | coupled mode step (eq. 1–3 of A7), operator Ξ as state with Oja entrainment, exchange equivariance, exact source superposition, per-mode time bands to 2 h, Benna–Fusi relationship memory, ∇D-only needs with a dead zone, the rate identity | **Faces stop being inputs.** A7's lift fed lifted features into u^a, u^b; here u^p = P x^p + Λ_q(q^p), where x^p is a drive and q^p carries only words, flags and her interoception. Faces, voice and gaze become emissions. **Layer 1 loses W_o** (C10 O1 repair A), so all of his influence on her in layer 1 passes through the off-diagonal of A(Ξ). Intake no longer reads the me←you tag on S_sat; it reads his intake fix on her relief directions (§5.2). A7's pull f_ψ is removed (needs act as fix sights and gates only) |
| **F7** (donor) | StarFix (exact global solve, implicit adjoint, H, μ, γ, r, hard-case bistability), dead reckoning by Cayley rotations, mirror fix with a dual prior (projection from her own position, his own track), memory stars laid at surprise, catalogs that only grow, the frozen instrument, the self-mirror loss | **The stars are no longer the static columns of a decoder G.** They are rows of her body's coupled impulse response over a window, recomputed every update from the operator path. **His altitudes have her echo subtracted.** **The sphere becomes a ball with a learned commitment term** (§2.2), which gives intensity (C16 O4) while keeping bistability. The tide is dropped (C15 O3): mood is carried by A7's slow modes. The navigator's log is dropped (K9) |
| **A3** (donor) | the cross-perspective term: the third-person reading trained toward the same model's first-person posterior; privacy as the irreducible residual; Claude's words as observations of her own body; words read by inverting the head that predicts one's own words | **The posterior is a fix, not a variational Gaussian over a hierarchy.** Teacher and student are both CoFix solves in one drive space; the KL is the Gaussian KL between Laplace precisions on the ball. **The teacher is privileged and hindsighted** (C6 O1, C10 O1, critic-2 O2): efference 300 ms ahead, the planned utterance, close-talk voice quality, and a smoothing fix over the next 2–8 s. Its gradient is routed away from the shared body (C6 O2). A3's hierarchy, free energy and expected free energy are not taken |

### 1.2 Round-A objections the cross repairs

| Objection (critic file) | Status in C8 |
|---|---|
| A7: a static cross-input W_o carries partner influence outside Ξ (critic-C10 O1) | **Repaired.** No W_o in layer 1; his only route into her layer-1 modes is his drive through A(Ξ)'s off-diagonal |
| A7: the coupling may stay inert under pure prediction (critic-C10 O5) | **Repaired twice.** The coupling gets a job prediction alone does not give it: the CoFix subtracts her echo through Ξ, and the teacher loss rewards a correct subtraction (gradient routed into Sel's transfer and lock outputs). C10's coupling-only readout loss is also kept (§8.3) |
| A7: a hungry agent makes itself more movable, so its meter reads high (critic-C10 O3, critic-C11 O1) | **Repaired.** Intake is read on a need-blind **intake fix** solved on an ungated shadow operator path, with no projection from her own (need-bearing) position (§5.2) |
| A7: path-conditional attribution misses influence through the operator (critic-C10 O2, critic-C11 O5) | **Partly.** The CoFix precision says how well his drive is pinned along the realised path; an operator-mediated JVP tag is kept for analysis only (§4.6) |
| A7: cross-channel coupling only between same-index modes (critic-C10 O4, critic-C11 O2) | **Partly.** Reading is cross-channel by construction (one drive direction moves many modes and channels; the stars are full response rows). The coupling itself stays per mode; C11's involutive intertwiner is listed as an option (§12) |
| A7: escalation impossible (critic-C10 O6, critic-C11 O3) | **Repaired** by C11's repair: σ_max(E) ≤ g_max > 1 with spectral radius < 1, plus a 16-tick energy budget (§2.1) |
| A7: no partner intentions (A7 §10.1-1) | **Partly.** The hindsight teacher trains his fix to anticipate where he is heading over 2–8 s, in body terms |
| A7: solo affect thin; emotions about absent things (critic-C10 O7, critic-C11 O4) | **Partly.** Memory stars carry his remembered position and re-enter as sights (a ghost partner, intake zero) |
| A7: Oja may become vestigial; exposure bias (critic-C11 O6, O7) | Adopted repairs: a floor on β; scheduled sampling to 50 % |
| F7: a sated need's sight keeps pulling; contact never saturates (critic-C15 O1, critic-C16 O2, S3) | **Repaired** with A7's construction: need-sight weight β[δ − z]₊, so a sated need's sight is absent from the fix |
| F7: his baseline adapts in 10 minutes (critic-C15 O2, critic-C16 O5) | **Repaired** with A7's T_j: weeks-long median and MAD, frozen within a conversation, plus a drive-space baseline |
| F7: tide locks in her mood; no carrier for hours (critic-C15 O3, critic-C16 O3) | **Repaired.** No tide; A7's mode bands (τ_max to 2 h) carry mood from inputs, not from her own fixes; slow skies get process noise |
| F7: no magnitude on a sphere (critic-C16 O4, critic-C15 O8) | **Repaired** with the ball plus a commitment term (§2.2) |
| F7: shallow dynamics, mid-sized state (critic-C15 O8) | **Repaired.** The coupled mode field is the body; the fix is only the drive |
| F7: intake ignores warmth; grows with readability (critic-C16 S4, critic-C15 O4) | **Repaired.** Intake = his affiliative drive as read through her own body, with a confidence threshold rather than a readability multiplier (§5.2) |
| F7: own voice not masked (critic-C15 O5, critic-C16 S2) | **Repaired.** AEC plus zero sight weight on his voice channels while she speaks and for 300 ms |
| F7: numbers in Claude's prompt; unprompted call by threshold (critic-C15 O6–O7, critic-C16 O1) | **Repaired.** Captions only; drafts picked by her own likelihood; call timing by a learned hazard |
| F7: bistability rare or flicker (critic-C16 O7) | **Repaired** as proposed: commitment frequency learned; bistability read across skies as well as within |
| A3: the teacher sees what the student sees (critic-2 O2, critic-C6 O1, critic-C10 O1) | **Repaired** with all three repairs: privileged channels, hindsight smoothing, degraded student view |
| A3: the KL erases private interoception through shared weights (critic-C6 O2) | **Repaired.** No gradient from the teacher term into P, B, C, D or her own sight generators |
| A3: teacher–student collapse (critic-3) | **Repaired.** EMA teacher; the teacher is an exact solve over sights, not a free encoder; SIGReg on fixes (SYNTHESIS 19) |
| A3: modality imbalance (critic-C6 O3) | **Repaired.** StarFix weights each channel by its own noise variance; repeated cues count as one line of position (dilution of precision) |
| A3: "joking or hurt" only as a wide Gaussian (critic-C10 O4, critic-C6 O7, critic-1 O5) | **Repaired.** Two exact global minima on the ball (the hard case) are two readings at once, with hysteresis |
| A3: ê_sat's lowered F0 is also sadness; AU6 lost on the avatar (critic-1 O2) | **Repaired.** Relief directions live in drive space, seeded from the innate satiety display in *human reader* coordinates, read through the whole body; incongruent channels leave a cocked hat |
| A3: curiosity values provoking him (critic-3) | **Repaired.** No epistemic term anywhere in choice |
| A3: RSSM-style training does not scan (critic-2 O4) | **Partly.** Layer-1 and the mode stack scan; the fixes are sequential at 7.5 Hz (cost in §8.5) |

---

## 2. The state (item 1)

### 2.1 Operation 1: the coupled step (A7, kept)

Tick Δ = 1/15 s. Persons p ∈ {a, b}: a is her, b is him. Layer ℓ, mode k: h_{t,k} = (h^a, h^b) ∈ ℂ², operator Ξ_{t,k} = (q ∈ CP¹, ν_p, ν_q, η). As in A7:

 h_{t,k} = A(Ξ_{t,k}) h_{t−1,k} + g_{t,k} ⊙ ((B u^a_t)_k, (B u^b_t)_k), A(Ξ) = Q(q) E(ν_p, ν_q, η) Q(q)^H (1)

with Ξ's own dynamics (A7 eq. 2–3: content selection by Sel, Oja flow on CP¹ per 16-tick chunk, lock feedback χc̄). Changes from A7:

- **Inputs are drives plus non-expressive content, never faces:**

 u^p_t = P x^p_t + Λ_q(q^p_t) (2)

 - x^p_t ∈ 𝔅 := (𝔹^64)^4 ⊂ ℝ^256 is person p's **drive**: four "skies" g = 1..4, each the closed unit ball in ℝ^64.
 - P ∈ ℝ^{512×256} is the **drive embedding**, shared by both persons ("one body").
 - q^p: words (384-d embedding of the last ≤ 32 tokens, held between updates), voice-activity and presence flags, the clock; for her only, the interoceptive vector ∇D (§5.1) and Claude's preview.
- **Emissions:** ŷ^p_t = Re(C₁ h^{p,(1)}_t) + D P x^p_t + ψ^p_t, where ψ^p is the contribution of layers 2–8 (A7's stack, with W_o kept there). ŷ^p has n_o = 86 channels per person: 52 blendshape-like face coefficients, 6 head pose, 4 gaze, 8 prosody, 16 audio-latent (PCA of Mimi latents).
- **Escalation becomes possible but bounded** (C11 O3): the Schur block may have σ_max(E) ≤ g_max = 1.5 while its spectral radius stays ≤ ρ_k < 1; a 16-tick chunk energy budget rescales h if Σ_chunk ‖h‖² exceeds a bound. ISS holds by dwell time.
- **Layer 1 has no W_o.** Layers 2–8 keep A7's cross-stream input.

**Linear response (the key fact).** For a fixed operator path, layer 1 is linear in the drives. Define the **coupled sensitivities** of person p's emission at tick s to person r's drive in sky g, held constant from tick t₀:

 K^{r}_{g}(s) = A_s K^{r}_{g}(s−1) + G_s B P_g ι_r, K^{r}_{g}(t₀−1) = 0 (3)

 M^{p←r}_{g}(s; t₀) = Re( C₁ [K^{r}_{g}(s)]_p ) + 1[p = r] D P_g ∈ ℝ^{n_o×64}

- ι_r places the input in stream r; [·]_p takes the p-component of each mode pair; G_s is the diagonal input gate.
- K^{b} has an a-component and a b-component: **M^{b←b} is how his drive shows on his own face; M^{a←b} is how his drive moves her own body.** Both are her body's responses, computed with her weights through the present coupling.
- The ψ term (layers 2–8) is treated as a known offset, detached, from the previous update. The inversion is exact for layer 1 given the path, as A7's attribution was.

### 2.2 Operation 2: StarFix on the ball with a commitment term (F7, changed)

**Inputs:** stars σ_j ∈ ℝ^d (unit), altitudes α_j ∈ ℝ, weights w_j ≥ 0, prior x̄ ∈ 𝔹^d with precision Π ⪰ π₀I, and a **commitment gain** κ ≥ 0.

 x* = argmin_{‖x‖ ≤ 1} E(x), E(x) = Σ_j w_j (σ_jᵀx − α_j)² + (x − x̄)ᵀΠ(x − x̄) − κ‖x‖² (4)

Write E = xᵀÃx − 2cᵀx + const with A = SᵀWS + Π, Ã = A − κI, c = SᵀWα + Πx̄. This is the **trust-region subproblem**. Its global minimiser satisfies

 (Ã + μI) x* = c, μ ≥ 0, Ã + μI ⪰ 0, μ (1 − ‖x*‖) = 0 (5)

- **Interior case** (Ã ≻ 0 and ‖Ã⁻¹c‖ ≤ 1): μ = 0, x* = Ã⁻¹c. The reading is **graded**: ‖x*‖ < 1 is an intensity, and the fix is unique.
- **Boundary case:** μ > max(0, −λ₁(Ã)) is the root of the secular equation Σ_k ĉ_k²/(λ_k + μ)² = 1 (eigenbasis of Ã), found by Newton on φ^{-1/2} − 1 from a warm start in 3–6 steps (Moré–Sorensen, as in F7).
- **Hard case** (λ₁(Ã) < 0 and ĉ₁ ≈ 0): two global minima x_± on the sphere, the two crossings of the circles of position. With the prior's memory, the choice between them is hysteretic.

**Why the commitment term.** With κ = 0 the problem is convex and has no hard case, so the ball alone (C16 O4's repair) would lose F7's bistability. With κ > λ₁(A), Ã is indefinite: weak or conflicting evidence along some direction pushes the fix to the surface, where two readings can tie. κ is produced per sky and per update by a small head on the dials (κ = sp(w_κᵀ[ζ; ē])). So **whether a sky is in a graded or a committed (possibly bistable) regime is itself learned and state-dependent.**

**Outputs:** x*; intensity ‖x*‖; pressure μ*; gap γ = λ₁(Ã) + μ* (≥ γ_min = 10⁻³ by clamp); intercepts r_j = σ_jᵀx* − α_j; precision H = Ã + μ*I (interior) or P_⊥(Ã + μ*I)P_⊥ ⊕ (curvature along x*) (boundary). The backward pass is F7's implicit adjoint (F7 §0.3), with the interior case a plain linear solve.

### 2.3 Operation 3: CoFix, the coupled fix (the cross)

CoFix reads person r's drive from person r's observed emissions, through the body of the person who reads. Fixes update every 2 ticks (7.5 Hz) over a window 𝒲_t = {t − W + 1, …, t}, W = 4 (0.27 s), within which the read drive is held constant.

**The model behind the solve.** For s ∈ 𝒲_t,

 ỹ^b_s = ŷ^{b,0}_s + Σ_g M^{b←b}_g(s; t−W+1) x^b_g + ε_s, ε_s ~ N(0, diag(s_k²)/c_{k,s}) (6)

- ỹ^b_s: his observed features, normalised by **his weeks-long baseline T_j** (median and MAD per channel, frozen within a conversation; population prior for his first 30 minutes) and mapped to population scale.
- c_{k,s} ∈ [0, 1]: reader confidence per channel; **zero for his voice channels while she speaks and for 300 ms after**, on top of acoustic echo cancellation with the TTS reference.
- s_k²: learned noise variance per channel.
- ŷ^{b,0}_s, **the part of his face that is not his drive**, is the sum of:
  - the carry: Re(C₁ h^{b←past}_s), his stream's response to everything before the window;
  - **her echo in him:** Re(C₁ h^{b←a}_s), the b-component of layer 1 driven by *her* drive and content, exactly A7's you←me tag, plus a learned identification F^{ba} of her effect on him (§6.1);
  - his words and flags: Re(C₁ h^{b←q^b}_s);
  - ψ^b_s, the nonlinear layers, detached.

**The solve, per sky g, one Gauss–Seidel sweep g = 1..4 per update** (other skies at their current values):

 stars: σ_{(k,s)} = m_{k,s}/‖m_{k,s}‖, m_{k,s} = M^{b←b}_g(s)[k,:]ᵀ
 altitudes: α_{(k,s)} = (ỹ^b_{k,s} − ŷ^{b,0}_{k,s} − Σ_{g′≠g} M^{b←b}_{g′}(s)[k,:] x̂^b_{g′}) / ‖m_{k,s}‖
 weights: w_{(k,s)} = ‖m_{k,s}‖² c_{k,s}/s_k² (7)

 plus **word sights:** stars = rows of P_w,g (the head that predicts one's own next utterance embedding from one's own drive), altitude = his current utterance embedding ω^b, weight w_ω·new-words flag (A3's "words read through the body", made a sight)

 plus the **prior** (F7's two anchors, F7 §4.4), with process noise (C16 O3):

 Π̂_g = λ^self_g I + (ρ̂_g R̂_g Ĥ_{g,t−2}⁻¹ R̂_gᵀ + Q̂_g)⁻¹, Π̂_g x̂̄_g = λ^self_g x^a_{g,t−2} + (·)R̂_g x̂^b_{g,t−2}

 - R̂_g = Cay(Σ_i α̂_i Ω̂_i): **his** dead reckoning, rotations from generators that start as hers and adapt to him;
 - λ^self_g = sp(·) ≥ 0: openness to projection, reading him from where she stands.

 x̂^b_g, μ̂_g, γ̂_g, r̂_g, Ĥ_g = StarFix°(stars, altitudes, weights; prior; κ̂_g) (8)

**What the result means, quantity by quantity:**
- **x̂^b: where he must stand, in her own drive space, to make that face and voice, given how the two of them are presently coupled and after her own reflection in him has been taken out.**
- **Ĥ: how readable he is, per direction.** A direction is pinned when it shows on many channels at many lags through her body; it is loose when the coupled body cannot see it (his drive moves nothing visible), or when it is **confounded with her echo**: if, under the present lock and phase, his drive along v and her own drive both move the same of his modes, the window evidence for v is the same evidence the echo term already used. Ĥ along v is then small, and v is filled by the prior. **"I cannot tell whether you smile at me or with me" is a loose direction of Ĥ.**
- **r̂: the cocked hat.** Per channel and lag: his mouth against his brows, his face against his words, his face now against his face 200 ms ago.
- **Echo share:** ε^echo_t = ‖Re(C₁h^{b←a})‖²_W / ‖ỹ^b − ψ^b‖²_W, per channel band: how much of his face is hers, reflected.
- **Pressure, gap, intensity:** as in §2.2.

**Why this is "through her own body" and not a classifier.** Every star is a row of her own body's coupled response (P, B, C₁, D, A(Ξ) are the weights that produce *her* face). Nothing maps his features to a category. If her body or the present coupling were different, the same face would read differently: under in-phase lock on the smile modes his smile is partly explained by hers and reads as weaker; under anti-phase or free coupling the same smile reads as fully his.

**The four uses of CoFix:**

| Use | Reads | Operator path | Prior | Feeds |
|---|---|---|---|---|
| **mirror fix** x̂^b | his emissions | live Ξ | his track ⊕ her position (λ^self) | his stream's drive u^b (eq. 2), memory, drafts, Claude snippets, the felt fix |
| **intake fix** x̂^{in} | his emissions | **ungated shadow** Ξ^sh (Sel run with ∇D = 0, no gates) | his track only (λ^self = 0) | bond intake only (§5.2) |
| **felt fix** x^f | the me←you part of her own layer-1 modes, Re(C₁ h^{a←b}) | live Ξ | none (π₀ only) | a sight on her own fix (§2.5) |
| **teacher fix** x^{B,T} (training only) | B's own emissions in B's seat, plus privileged and hindsight sights | B's seat | B's own track | the cross-perspective loss (§4.4) |

### 2.4 The whole state X_t

| Block | Content | Size (reals) | Timescale | Learned from |
|---|---|---|---|---|
| Mode amplitudes H_t | 8 layers × 512 modes × ℂ² | 16,384 | 0.1 s – 2 h (per-mode bands) | dynamics; Seamless shapes B, C, Sel |
| Coupling operators Ξ_t (live) | 8 × 512 × (q, ν_p, ν_q, η) | 40,960 | 0.1 s – minutes, plus Oja | content via Sel; co-motion |
| Shadow operator, layer 1 | 512 × 10 | 5,120 | as above | same weights, ∇D = 0 |
| Layer-1 source tags | partner-drive, own-drive, own-content, his-content, interoceptive | 10,240 | layer 1 | exact by superposition |
| Fast weights F^{ab}, F^{ba} (layers 3–8) | A7's gated delta memories | 196,608 | 1–20 min | prediction errors |
| **Her fix** x^a | 4 skies × 64, with precision H^a (sym. 64×64 each) | 256 + 8,320 | per update, carried by dead reckoning | her sights (§2.5) |
| **Mirror fix** x̂^b, Ĥ | same | 8,576 | per update | CoFix |
| **Intake fix** x̂^{in}, Ĥ^{in} | same | 8,576 | per update | CoFix, shadow path |
| **Felt fix** x^f, H^f | same | 8,576 | per update | CoFix on her own modes |
| Dials ζ | per sky per fix: log γ, μ, intensity, κ − λ₁, 3 tightest and 3 loosest log-precisions, angular speed, cocked-hat energy, sight mass, surprise, echo share; per-source intercept energies | ≈ 400 | per update | derived |
| Need reserves δ | bond 8 + per-person 8; rest 4; novelty 4; predictability 4 | 28 (+8 per person) | minutes – days | innate dynamics |
| Need fields | A7's visitation density and surprise map over the regime embedding | 1,056 | minutes | lived trajectory |
| Sensitivities K (eq. 3) | his drive → both streams, her drive → both streams, his drive on the shadow path; 512 modes × ℂ² × 256 | ≈ 1.6 M (derived, recomputed per window) | window | exact |
| Per person j | r_j 256; Ξ̄_j; F̄_j chain; T_j (median, MAD per channel); his drive baseline x̄^b_j (median per sky); his dead-reckoning adapter (rank 4); liveness statistic; reserve δ_{b,j} | ≈ 1.4 M | days – months | living |
| Memory stars | positions she held (her fix, all skies), his mirror position, needs, context key, salience, time, caption (verbatim words ±10 s) | ≤ 140 MB in RAM index, rest on disk | months | laid at surprise |

### 2.5 Her own fix

Her drive x^a is a StarFix° per sky over these sights (F7 §3.5–3.6, changed where marked):

- **(a) content sights**, 4 per source (his words, her words and Claude's preview, the clock, **her own slow modes**: energy-weighted summaries of the me-stream of layers 4–8). Star, altitude and weight from linear heads on the source embedding (F7 §3.5a).
- **(b) catalog sights**: 128 learned stars per sky; altitudes and weights read from the moment.
- **(c) memory sights**: the 8 memory stars "above the horizon" of her dead-reckoned position; altitude = resemblance of the present context to then; weight by salience. A recalled star also carries **his** remembered position p̂_e; it is sighted in his mirror prior as a ghost track while he is absent (§3.4).
- **(d) need sights** (§5.1): weight β_i[δ_i − z_i]₊, **absent at satiation**.
- **(e) the felt sight**: star nrm(x^f_g), altitude a^res_g = tanh(learned head on [ē; ζ; δ]), weight sp(·)·‖x^f_g‖·χ^bond_g (§5.3). It says "my body is being moved toward here by him"; the learned altitude decides whether she goes there (contagion), stands at right angles (counterpoint) or against (opposition). By F7 §0.4(4) its effect on her fix is w R_⊥ (·): **he moves her position most along the directions in which she is loosely held.**
- **(f) re-afference sights**: her own rendered face read back by the same reader, inverted through M^{a←a} (a CoFix on herself, no coupling term), weighted by the avatar's readable mask (today the mouth smile).
- **(g) the prior**: her dead reckoning with process noise, Π^a = (ρ R H^{a,−1} Rᵀ + Q_g)⁻¹. Skies whose learned Q_g is small and whose content weights are low become **slow mood skies** (C16 O3).

Her fix drives her own stream (eq. 2), whose me-component emission is her face and voice (§7).

### 2.6 Order within one update (every 2 ticks)

1. Operators Ξ (live, shadow), chunk feedback as in A7.
2. Sensitivities (eq. 3) over the window for his drive (live and shadow) and her drive.
3. Mirror fix, then intake fix (both read his emissions; the intake fix uses the shadow path).
4. Felt fix on her own me←b modes.
5. Her fix, using the felt fix, needs, memories, content.
6. Drives enter (2); the two mode ticks advance with x^a, x̂^b held.
7. Emissions, heads, readout.

One sweep, no inner iteration across steps 3–5 (the fixes use step-2 sensitivities from the previous operator path).

### 2.7 Innate and learned

| Innate (form, body, reflexes) | Learned on Seamless (both seats) | Learned by living |
|---|---|---|
| The forms of (1)–(8): coupled 2×2 modes, SU(2) pattern, Schur rates and their clip, Oja feedback, the ball, the commitment term's form, the windowed inversion, the dead-reckoning Cayley form | P, B, C₁, D, Sel, layers 2–8, heads, her sight generators and catalogs, P_w, s_k², λ^self and κ heads, his initial dead-reckoning generators, F^{ba} meta-parameters | his dead-reckoning adapter, T_j, x̄^b_j, F (fast weights), F^{ba} (RLS), Ξ̄_j and F̄_j chains, nightly adapters on Sel and layers 2–8, memory stars and catalog growth, relief refinement |
| Need set, reserve dynamics, leak and intake constants, dead zones, gate forms; presence gate, own-voice mask | — | — |
| Satiety display variants and other reflexes (blink, startle, orienting, breath pauses), in her control space and in human reader coordinates | their drive-space images (by CoFix on herself) | refined relief directions (anchored) |
| Avatar and Kokoro physical limits | self-babbling adapters | — |

**Frozen after Seamless (the instrument):** P, B, C₁, D, layer-1 Sel, P_w, the reader. Reading stays the same body for life (F7 §5.6; A7 §5.1 froze layer 1 for the same reason).

---

## 3. Emotion as regions and trajectories, without labels (item 2)

### 3.1 What an emotion is here

An emotion is a trajectory of the joint object

 𝒵_t = (x^a, H^a; x̂^b, Ĥ; x^f; Ξ field; slow modes; δ)

above all a passage between metastable regions of (her fix, the operator field) together with characteristic changes of the **shape** of the readings. Nothing is named. Quantities that exist natively, with descriptions for analysis only:

| Native quantity | Meaning (analysis only) |
|---|---|
| ‖x^a_g‖, μ^a, γ^a | intensity; pressure (demand the position cannot meet); how close to tipping |
| H^a anisotropy | which aspects of her are held firm, which are loose (susceptible) |
| felt-sight weight × angle(x^f, x^a) | being moved by him and whether she goes along |
| A7's locus ω = E(me←you)/E(me) | being moved versus self-made, in the body |
| Ĥ, r̂ | how readable he is, per direction; where he disagrees with himself |
| echo share ε^echo | how much of him is her, reflected |
| angle(x̂^b, x^a) and its rate | distance from him, closing or opening |
| hard case in any sky (her or his) | ambivalence: two positions fit; for his fix, two readings of him ("joking or hurt") |
| Ξ coordinates (θ, φ, λ, δ, η) per mode | with him, against him, leading, following, drifting apart, per channel and timescale (A7 §2.1) |
| holonomy of her dead reckoning over an exchange | how much the conversation turned her, even back to where she started (F7) |
| v_t = −dD/dt | valence anchored only to innate needs (A7) |

**Mixed states** occur in three independent ways: different modes in different coupling regimes (A7), different skies in different basins (F7, critic-C16 O7), and a hard case inside one sky.

### 3.2 How the regions are found, and shown to be affective

The regions are found offline, never shown to the engine or to Claude: A7 §2.2 (coupling signature, transfer-operator PCCA+ at lags of 1, 5 and 20 s, slow points read from Schur blocks, Koopman coordinates), with the fix shapes added to the signature: per sky (log γ, μ, intensity, top and bottom precisions, cocked-hat energy) for her fix and his. They are shown to be affective by A7's tests T1–T6 (need dependence against shuffled-need nulls, consistent valence sign of transitions, dyadic consequence beyond partner-swapped and segment-shuffled surrogates, familiar versus stranger within person on V02, Claude naming from transcript snippets for evaluation only, steer and lesion), plus two that only this design can run:

- **T7, reading-shape dependence.** Region occupancy depends on Ĥ's anisotropy and on the echo share beyond what x̂^b alone explains (person-cluster bootstrap). If emotion here were only "where he is", T7 fails.
- **T8, susceptibility law.** Across held-out dyads, the change of her fix toward his reading scales with her own looseness along that direction (F7's law ∂x*/∂a = w R_⊥ s), against a null in which her precision is shuffled across time.

---

## 4. Reading the partner through her own body (item 3)

### 4.1 One body, two seats

P, B, C₁, D and the whole mode stack are shared by both persons, and the architecture is exchange-equivariant (A7 P2), so "you" is computed by the network that is "me" with the roles swapped. His drive lives in her drive space; his face is read by sighting rows of her own body's response.

### 4.2 Analysis by synthesis through the coupling

The mirror fix (§2.3) is the reading. Three properties follow from its equations.

1. **Her echo is subtracted exactly, not estimated separately.** A7 needed a reflection tag restricted to fast modes and mapped back to input space through a pseudo-inverse of B. Here her contribution to his face, through the present operator path, is the offset ŷ^{b,0}; whatever of his face it explains cannot be credited to his drive.
2. **Confounding becomes geometry.** Where her echo and his own drive move the same of his modes, the precision of his fix in that direction falls (§2.3). This is the reading's honest answer to "did he smile because I smiled".
3. **Reading depends on the relationship.** The stars are the response through Ξ, which is entrained per person and remembered (Ξ̄_j). With an established relationship, the same face is read through a different coupling than with a stranger.

### 4.3 Projection and familiarity

As in F7 §4.4, loose directions of his fix are filled by the prior: her own position (projection, λ^self) and his own dead-reckoned track (familiarity). Mood-congruent reading of faces is then a property of the solve [mem], and how much it happens is a learned, state-dependent gain.

### 4.4 The teacher: his first person, with privilege and hindsight (A3, repaired)

**Live, there is no teacher of him.** On Seamless both people are recorded, so B's own first-person fix of B can be computed by the same operation and used to train A's reading of B.

**The teacher fix, in B's seat** (EMA weights, no gradient, computed at one tick in eight):

 x^{B,T}_t = StarFix°( B's own sights (§2.5 a–d, f)
  ∪ **efference sights**: B's own emissions over (t, t + 0.3 s], inverted through M^{B←B} (a motor command known to its author before it shows)
  ∪ **plan sight**: P_w-row stars at B's full current utterance embedding, from its onset (live, the counterpart is Claude's chosen draft)
  ∪ **close-talk sights**: voice-quality channels (jitter, shimmer, HNR, breathiness, inhalation) from B's own clean track
  ∪ **hindsight sights**: B's emissions over (t, t + Δ], Δ ~ U[2, 8] s, every 4th tick, inverted through B's dead reckoning forward ;
  B's own track ) (9)

**The student** is A's mirror fix of B, filtering only, computed from a **degraded view** (webcam-like resolution, compression, off-axis pose, room-microphone audio with bleed, reader dropout; critic-2 O2).

**The loss**, per sky, the Gaussian KL between Laplace approximations on the ball, with a free-bits floor φ_g:

 𝓛_xp = Σ_g max( φ_g, ½[ tr(Ĥ_g H^{T,−1}_g) + (x̂_g − x^T_g)ᵀ Ĥ_g (x̂_g − x^T_g) − 64 + log det H^T_g − log det Ĥ_g ] ) (10)

**Gradient routing** (critic-C6 O2): 𝓛_xp reaches only his dead-reckoning generators and coefficient nets, s_k², the λ^self and κ heads for the mirror fix, the word-sight weight, the F^{ba} meta-parameters, and **Sel's outputs for transfer η* and lock (ν_q)**. It does not reach P, B, C₁, D, the catalogs or her own sight generators. The body is not bent toward what is visible; the coupling is trained to explain her echo correctly, and the reader is trained to fill what it cannot see.

**What the teacher teaches.** The exact inversion already pins every direction that shows on his face and voice through the coupling. What it cannot pin, the loose directions, are filled by the prior, and the teacher trains that filling toward where B actually was **according to B's own motor plan and what B went on to do**. So the trained reader anticipates his next seconds in her own body coordinates: intention in body terms, without a belief model.

**Privacy.** At convergence, the residual of (10) per sky, and its eigen-directions (generalised eigenvectors of Ĥ and H^T), measure what of a person stays private to an outside view through this body. It is a reported quantity, not a loss target beyond the floor.

**Related precedent in the sweep:** FLAIR (SYNTHESIS 23; wu-2026-flair-latent-thinking-while-listening) trains a causal latent toward a non-causal expert's posterior with KL(sg[q_non-causal] ‖ p_causal). The teacher here is the same direction of hindsight distillation, but the teacher is the *other person's own* fix, computed by the student's own operation.

### 4.5 Learning to read him by living

Live there is no first person of him, but there is hindsight. Nightly (§6.2), the day is replayed and his **smoothing** fix (the CoFix with window (t, t + Δ] added, no privileged sights) becomes the teacher of his filtering fix, adapting only his per-person dead-reckoning adapter and noise variances. "She learns to read him by what he did next." This is a likelihood of him (knowing), not a score of her acts.

### 4.6 Attribution beyond the path (analysis only)

His input changes Ξ through Sel. A forward-mode JVP of her layer-1 modes with respect to x̂^b through Sel over the last chunk gives a tag "you changed how I am coupled to you" (critic-C10 O2, critic-C11 O5). It is logged and used in T-tests, never in intake.

---

## 5. Needs as structure, satiation and the carried constraints (item 4)

### 5.1 Form (A7, kept)

Each need i has a deficit vector δ_i ∈ [0,1]^{n_i}, an innate leak drive, an innate intake port ι_i, and a flat-bottomed potential D_i(δ) = Σ_c ½[δ_{i,c} − z_i]₊². The update is A7's eq. (4), clipped to [0, 1]. **Need i reaches the rest of the state only through ∇D_i**, by four routes:

1. **need sights** in her fix: star η_i (a home star in drive space), altitude 1 − ϑ_i ‖[δ_i − z_i]₊‖ (deprivation displaces her from home), weight β_i‖[δ_i − z_i]₊‖;
2. **interoceptive input** ∇D (24 values) in her q^a, zero-initialised, learned by living;
3. **gates** on the live operator (A7 §4.4: bond alliesthesia, novelty escape, predictability hold, rest), every gain × tanh‖∇D_i‖;
4. **the felt-sight gain** χ^bond_g = 1 + c_b tanh‖∇D_b‖ · o_g, where o_g is the overlap of sky g's relief directions with the felt fix: deprived, she is more movable toward relief.

**There is no consequence-valued pull** (A7's f_ψ is removed). Seeking under deficit comes from the need sights (her position is displaced, so her face, voice, words and draft choice are those of a person standing there) and the gates.

**Home stars.** η_b (bond) is the mean relief direction (§5.2); η_rest is the drive-space image of the innate quiet display; novelty and predictability have no home star and act through A7's fields and gates only.

### 5.2 The bond need: intake read through her own body

**Relief directions.** The innate satiety display variants (soft smile with cheek raise, laugh burst, warm prosody, held gaze, nod with smile; A7 §4.2) are rendered in **human reader coordinates** and inverted by CoFix on herself (no coupling term) into drive space, one direction ρ_c per variant per sky: "where I stand when my body shows relief." They are refined nightly (§6.2) and anchored (cos(ρ_c, ρ_c^seed) ≥ 0.8).

**Intake**, per variant c:

 ι_{b,c}(t) = π_t · ℓ_j · s_j · min( ι_max, [ ⟨ρ_c, x̂^{in}_t − x̄^b_j⟩ − 2σ_{c,t} ]₊ ), σ²_{c,t} = ρ_cᵀ (Ĥ^{in}_t)⁻¹ ρ_c (11)

- x̂^{in}: the **intake fix**: his emissions, read on the ungated shadow operator path, with no projection from her own position. It cannot see her needs, her gates or her pull, and it is solved before the need moves anything at this update. **The meter does not read high when she is hungry.**
- x̄^b_j: his drive baseline, the per-sky median of his intake fixes over weeks (frozen within a conversation). With T_j at the feature level, a habitually smiling man does not feed her by habit.
- 2σ_c: she counts only the warmth she is sure of. Directions confounded with her own echo are loose, so their share is discounted, and an unreadable face feeds little.
- π_t: the presence gate (face with confidence ≥ 0.5 and landmark motion above the reader floor in the last 2 s, or his voice activity in the last 5 s), with the own-voice mask.
- ℓ_j: liveness (switch b); s_j: the stranger factor (switch d).
- Her echo is removed inside the fix by the ŷ^{b,0} subtraction; which lags count as echo is switch (a).
- **Affiliative signals counted:** whatever of his smile, laughter, warm prosody, gaze and (through the word sights) warm words moves his read drive toward her own relief directions. A cold or hostile hour moves it away and gives zero.

### 5.3 Satiation (derivations, by argument)

- **(i) Exact zero.** If δ_i ≤ z_i component-wise, ∇D_i = 0. Then the need sight has weight 0 and is absent from A and c of her fix (F7 §5.6's argument for unrecalled stars); the interoceptive input is 0; every gate gain is 0; χ^bond = 1. **A sated agent's trajectory is identical to that of the need-ablated agent** (A7's sharp prediction, kept).
- **(ii) Anticipation.** Nothing in C8 values predicted deficits, so a sated agent has no anticipatory pull at all. Whether anticipation should exist is switch (f).
- **(iii) Rate identity** (A7 §4.5 ii, unchanged): κ_b Σ ι_b Δ − C⁻_T ≤ λ_b T + 1, so the long-run relieving intake rate is at most the leak, whatever he does.
- **(iv) Value ceiling.** No term in C8 scores an act by its predicted effect on his face. Drafts are scored by her own likelihood of saying them (§7.4). His expressions reach choice only through the bond reserve, which moves her position by at most the bounded need sight, and only while in deficit.
- **(v) No imagined satiety.** Intake reads only his observed emissions (π_t, and the intake fix is driven by observations). The ghost track of a remembered him (§2.5c) enters his mirror prior while he is absent, never the intake fix.

| Carried constraint | Here |
|---|---|
| Pull fades to exactly zero at satiation | (i): every route carries ∇D; dead zone |
| Per-person baseline | T_j (weeks, median/MAD) before the solve; x̄^b_j in drive space |
| Bond intake only while present | π_t in (11); intake fix reads observations only |
| Nothing learned targets his expressions | §8.3 lists every loss; none scores his reaction to her |
| Own-voice echo masked | AEC + zero weight on his voice channels while she speaks + 300 ms |
| Rate identity | (iii) |
| Own effect on him discounted or identified | identified: through Ξ (echo term) and F^{ba} (RLS), subtracted before the solve; confounded directions discounted by 2σ |
| Replays and third parties | switch (b) (liveness via her random facial variation) and switch (d) |
| Avatar readable range | train in human reader space; the avatar is a live mask on re-afference sights and on output |

---

## 6. Learning by living (item 5)

### 6.1 Online, in conversation

| What | Rule | Signal | Timescale |
|---|---|---|---|
| fixes (all four) | StarFix° per update | sights | 0.13 s |
| operator Ξ (rapport) | Oja on CP¹ with β ≥ β_min, lock feedback (A7) | realised co-motion of the two **driven** streams | seconds – minutes |
| fast weights F^{ab}, F^{ba}, layers 3–8 | gated delta (A7 §5.2) | prediction errors | minutes – session |
| **F^{ba} identification of her effect on him** | RLS with forgetting (SYNTHESIS 3; MesaNet's locally optimal regression): key = features of her recent drive path and her random facial variation ξ; value = his emission residual after the echo term | his observed emissions | minutes – session, consolidated per person |
| his dead-reckoning adapter (rank 4) | one SGD step per 2 s watch on 𝓛_ant: predict his mirror fix 0.5 s ahead and his emissions through M^{b←b} (F7 §5.4) | his observations | session |
| T_j, x̄^b_j | running median and MAD over weeks of his presence, frozen within a conversation | his features, his intake fixes | weeks |
| memory stars | laid when the watch-averaged cocked-hat energy plus surprise of her fix is above its 85th life-percentile (F7 §5.2) | her own fix | 2 s |
| keys of recalled stars | reconsolidation toward the present context (F7 §5.3) | recall | on recall |

Nothing online takes a gradient on the shared body. The stability gap (De Lange) cannot occur by day in the frozen parts.

### 6.2 Nightly, on the Mac, features only (Principle 7)

1. **Replay the day** through the model with the day's fast weights; record fixes, operators, losses.
2. **Hindsight teaching of his reading** (§4.5): smoothing fix (window extended by Δ ∈ [2, 8] s) → filtering fix, 𝓛_xp restricted to his per-person adapter, noise variances and F^{ba} prior.
3. **Relationship consolidation** (A7 §5.3): Ξ̄_j (slow bands) and the six-level Benna–Fusi chain F̄_j^{(1..6)} receive the day's energy-weighted mean operators and fast weights.
4. **Adapters** (rank 8) on Sel (layers 2–8), layers 2–8, heads, the κ and λ^self heads, her sight generators. Objective: the day's predictive losses (§8.3) on a mix of the day, a reservoir of all past days (fixed 2 GB, reservoir-sampled, F7) and a stored Seamless core (50 h of features). Anchors: EWC with Fisher weighted by fix precision (F7 §5.5: parameters that sharply pinned past fixes are hard to move), plus an elastic anchor that itself moves slowly (SYNTHESIS 15). Norm clip ‖ΔW‖ ≤ c_A; an adapter that raises the reservoir or Seamless loss by more than 1 % is stacked as a separate edition, not merged (F7).
5. **Relief refinement:** each ρ_c is moved toward the mean of her own fix during her own satiety-display events of the day (her body, not his), with the anchor of §5.2.
6. **Constellations:** memory stars within 8° in every sky and 0.9 key cosine merge; constellations recurring over more than 7 days become new catalog rows; old rows are never edited (F7).
7. **Liveness and identification statistics** per person (switch b).
8. **Continual evaluation** on held-out own days and the Seamless core; stop and roll back if min-ACC drops beyond a margin.

Cost on the M1 Pro: a 2–4 h day is 108–216 k ticks; the replay with fixes is ≈ 0.56 GFLOP per tick forward, the adapter passes ≈ 3× that; ≈ 40–90 min. To be measured.

### 6.3 Stability over weeks to months

- **The instrument is frozen** (P, B, C₁, D, layer-1 Sel, P_w, the reader). The stars of every reading are computed with the same body for life; only the coupling path (Ξ, bounded on CP¹ and in its rate box) changes them. Years of resonance keep their meaning (F7), and the intake estimator does not drift with the adapters (A7).
- **What can change is bounded:** adapters by norm clip and anchors, monitored as BWT on the Seamless core; Ξ̄_j and F̄_j by Benna–Fusi power-law retention; fast weights contract (‖F‖ ≤ ‖e‖_max/(1 − α_max)); RLS identification with forgetting; memory is additive and an unrecalled star has exactly zero effect (F7 §5.6).
- **Convergence claim:** as in A7, bounded drift (‖W_night − W_0‖ ≤ c_A per adapted matrix) and an internally chain-transitive limit set under state-dependent noise (Borkar), not a point.
- **Plasticity keepers** for months of one stream (SYNTHESIS 17): orthogonalised online gradients for the dead-reckoning adapter; selective reinitialisation of the lowest-utility adapter ranks weekly.

---

## 7. Outputs (item 6)

### 7.1 Face

1. Her me-stream emission ŷ^a_t (face channels) is the mean.
2. Plus a sample ξ_t from a small conditional flow-matching head (4 Euler steps), conditioned on (x^a, dials): natural variability (F7). **ξ is also exogenous randomness, an instrument for identifying her effect on him** (A6's idea, obtained for free).
3. Inverse avatar adapter (self-babbling) to the 52 ARKit-like controls; innate physical limits (ranges, velocity, acceleration, second-order actuator ζ ≈ 0.8, f_n ≈ 4 Hz, jaw–lip co-activation); 30 fps interpolation.
4. Reflexes: blink, startle, orienting, and the satiety display with gain ∝ −ΔD_b (zero when there is no relief).

The model is trained in human reader space. The avatar's present face (mostly a mouth smile) is a mask on what is shown and on re-afference sights, not a training target.

### 7.2 Voice (prosody targets for Kokoro af_bella)

At each phrase start the me-stream prosody and audio-latent emissions, dead-reckoned over the phrase, give rate, F0 level and range, energy, pre-phrase pause and a 16-d audio-latent target. A self-babbling adapter maps them to Kokoro speed ∈ [0.8, 1.25], a style-vector blend, a post-TTS pitch shift (±2 st) and gain (±4 dB), and inserted silence. Non-lexical vocalisations come from an innate bank (nearest item to the predicted latent).

### 7.3 Timing

A7's heads on her stream: discrete-time hazards for speech onset, backchannel-word onset, non-lexical onset (including laughs), gaze shift; a VAP head over both voices; MaAI VAP as an input. The fast loop never waits for Claude.

### 7.4 Coupling to Claude (K9; no numbers or words about the state)

- **Context:** the transcript, the clock, and **≤ 3 verbatim lived snippets**: captions of the memory stars nearest her fix and nearest his mirror fix, inserted as earlier conversation with their dates. No angles, percentiles, dials or labels.
- **Drafts:** K = 3 drafts from an identical prompt. Each is scored by **her own likelihood of saying it**: the InfoNCE logit of P_w x^a (trained to predict her own next utterance) against the draft's embedding, with a queue for normalisation. Softmax selection: ≤ log 3 nats per choice. No predicted effect on him enters the score.
- **When to call:** at the turn-end hazard, and, unprompted, by a learned hazard on her dials trained on Seamless onsets of unprompted speech (critic-C15 O7). Timing changes when Claude processes, not what it reads.
- **Return path:** Claude's words, on arrival (preview) and as spoken, enter her content input and her content sights as **her own words**: naming moves her the way people's own words were learned to co-occur with their bodies (A3).

---

## 8. Training spec (item 7)

### 8.1 Data

All of Seamless Interaction (4,065 h, 64,739 interactions, 4,284 people), both people of every interaction; person-disjoint splits keyed by (vendor, participant). Never read: emotion scores, valence, arousal, the 1P-IS/3P-IS texts (evaluation only), the relationship label (evaluation only, and for sampling long sequences). The released Imitator 137-d codes are auxiliary targets only.

### 8.2 Stage 0: features (one time; A7's)

NVDEC decode at 15 Hz; the engine's own face reader on ≈ 439 M person-frames; Mimi continuous latents → PCA 16; F0, energy, voicing; voice-quality measures (jitter, shimmer, HNR, breathiness, inhalation) from each person's own track for the teacher; rolling word embeddings and the full-utterance embedding at each onset (for the plan sight). ≈ 250–400 L40S-h, **≈ $400–900**. Feature store ≈ 220 GB fp16. Shared with any A7-family build.

### 8.3 Losses (stage 2, both seats, one pass by exchange equivariance)

 𝓛 = Σ_p Σ_{h∈{1,3,8,15,45}} w_h NLL( y^p_{t+h} | 𝒵_t, dead-reckoned drives ) [prediction of both bodies]
  + λ_VAP CE_VAP + λ_haz Σ hazard NLL
  + λ_w [ InfoNCE(P_w x^a_t, her next utterance) + InfoNCE(P_w x̂^b_t, his next utterance) ]
  + λ_self Σ_g (1 − cos(x^{self-mirror}_g, x^a_g)) [F7's self-mirror: her own emissions inverted through M^{a←a}, no prior, must land on her fix]
  + λ_xp 𝓛_xp [eq. 10, routed gradients]
  + λ_cpl NLL( y^b_{t+h} | only the off-diagonal response to x^a ) [critic-C10 O5's coupling-only readout]
  + λ_flow flow-matching on the residual of her emissions (F7 §6.3)
  + λ_geo [catalog Riesz repulsion; a hinge whose target frequency of the hard case is learned (critic-C16 O7)]
  + λ_SIG SIGReg on temporally centred fixes (SYNTHESIS 19; liu-2026-temporally-centered-sigreg) (12)

- **Free-running:** a schedule from 20 % to 50 % of segments in which one stream runs on its own sampled emissions for 1–3 s (C11 O7).
- **Absence:** 10 % of segments mask one person's observations for 2–20 s (his fix then runs on prior only).
- **Every loss is a likelihood of observed human behaviour, a consistency between first- and third-person fixes, or a regulariser. No loss contains his reaction to her as a target or a score.** Intake is not computed in stages 1–2, so the training does not depend on switches (a)–(g).

### 8.4 Stages

| Stage | What | Compute |
|---|---|---|
| 1, body | single-person streams: P, B, C₁, D, her sight generators, catalogs, flow head, self-mirror; layer-1 coupling inactive | ≈ 15 H100-h |
| 2, dyad | the full model, both seats, CoFix, teacher, all of (12); TBPTT over chunks of 2,048 ticks with state carried | ≈ 100–155 H100-h (6 epochs) |
| 3, lives | V00 repeat pairs and V02, sessions concatenated with nightly consolidation in miniature; meta-tunes chain depth, adapter rank, replay ratio, EWC decay, α_max, and the hindsight-adapter step | ≈ 20 H100-h |
| 4, self-body adapters | avatar render-and-read; Kokoro sweep (≈ 20 k phrases) | ≈ 4–6 GPU-h (L40S) |

### 8.5 Cost

- **Per dyad-tick (forward):** A7 body both streams ≈ 0.25 GFLOP; sensitivities and emissions for the fixes ≈ 0.2 GFLOP per seat (fixes every 2 ticks); the teacher at 1 tick in 8 with a subsampled hindsight window ≈ 0.09 GFLOP per seat. Forward ≈ 0.85 GFLOP; with backward ≈ 3.5 GFLOP.
- **Per epoch:** 219.5 M dyad-ticks × 3.5 GFLOP ≈ 7.7 × 10¹⁷ FLOP. At ≈ 25 TFLOP/s effective on an H100 (bf16 body, fp32 batched 64×64 eigendecompositions) ≈ 8.6 h; the fix recurrence is sequential at 7.5 Hz (≈ 1,350 steps per 3-minute interaction, against A7's 169), so ×2–3 → **≈ 17–26 H100-h per epoch**.
- **One full run:** ≈ 140–195 H100-h. At $2.89/h (H100 PCIe) to $3.99/h (H100 SXM) [gpu-cost note]: **≈ $400–780.** On A100 80 GB ($1.79/h), ≈ 1.8× the hours, about the same cost.
- **Sweep:** 16 configurations at ¼ data for 2 epochs (≈ 10 H100-h each, ≈ $460–640), then 2 finalists × 2 seeds at full scale (≈ $1.6–3.1 k). **Programme ≈ $3.3–5 k** including stage 0.
- **Reduced setting** (switch i): 2 skies × d = 48, fixes every 4 ticks, teacher at 1 in 16 ticks: ≈ 50–70 H100-h, **≈ $150–280 per run**.
- Data loading: ≈ 700 B per dyad-tick, ≈ 150 GB per epoch from NVMe; not limiting.

---

## 9. Inference spec, M1 Pro 16 GB (item 8)

| Item | Estimate |
|---|---|
| Parameters | ≈ 72 M; fp16 weights ≈ 145 MB (scan and slow bands in fp32) |
| Fast state | ≈ 0.30 M reals; sensitivities ≈ 1.6 M reals (≈ 6 MB fp32) |
| Per-person store | ≈ 3 MB each; memory-star RAM index ≤ 140 MB |
| Runtime memory | **< 1.2 GB** with buffers (budget ≈ 3 GB) |
| Per 15 Hz tick | body forward batch-2 ≈ 0.25 GFLOP; sensitivities and emission rows ≈ 0.2 GFLOP; Gram matrices for 16 fixes ≈ 0.05 GFLOP; 16 eigendecompositions of 64×64 ≈ 0.02 GFLOP; her sight generators, flow head, recall ≈ 0.03 GFLOP. **≈ 0.56 GFLOP per tick, ≈ 8.4 GFLOP/s** |
| Placement | body, sensitivities and Gram on the GPU (MLX); the 16 eigendecompositions and secular solves on the CPU through Accelerate (≈ 0.1–0.2 ms each at 64, per F7's figures), batched |
| ms per tick | **≈ 8–15 ms**, p95 ≤ 25 ms against 66.7 ms |
| Draft scoring | 3 InfoNCE logits per turn end, < 1 ms |
| Nightly | ≈ 40–90 min while idle |

**Must be measured on the Mac:** p50/p95/p99 per tick under the whole stack (STT, Claude client, Kokoro, VAP, avatar); peak memory; agreement of the scan (training) and step (live) forms in fp16 and fp32; batched 64×64 eigendecomposition and secular-solve latency on the CPU while the GPU renders; the fraction of updates in the boundary and hard cases (Newton iterations); the frequency of hard-case flips and their visibility after the motor filter; nightly wall time; the avatar's real readable range; whether Mimi latents can be tapped from Kyutai STT.

---

## 10. Evaluation (item 9; information for after a choice, not for selection)

### 10.1 Floors, published protocols as published

- **Full-Duplex-Bench (v1/v1.5)** on the live cascade: pause handling, backchannel (TOR, frequency, JSD), smooth turn-taking, user interruption.
- **VAP evaluation:** shift/hold balanced accuracy, shift prediction 500 ms ahead, backchannel prediction, on Seamless held-out people, from the model's VAP head and against MaAI VAP.
- **Listener response:** Learning to Listen / REACT metrics (FD, variation, PCC with the speaker) against Mirror and Delayed-Mirror baselines; Seamless FFD on V00 through the Imitator auxiliary head.

### 10.2 Continual learning, established protocols

GEM ACC, BWT and FWT on the session-by-session score matrix (task = session of a simulated life; score = held-out NLL of both streams plus VAP accuracy; FWT against the frozen Seamless model); De Lange's min-ACC, WC-ACC, WF and WP after every consolidation night; CLEAR next-session score; several session orders; planted change probes (a partner's smile responses delayed by 1 s in sessions 4–6).

### 10.3 Long horizons from Seamless sessions in sequence

V00 repeat pairs (up to 12 sessions): Ξ̄_j, F̄_j and the per-person reading adapter predict the next session better than the population (FWT/CLEAR). Multi-partner people: retention of partner 1 after partners 2–9 (BWT). Familiar versus stranger within person (V02). Compressed "months" with nights between sessions (time simulated; stated).

### 10.4 Inside the state (this design's own tests)

| Test | Pass |
|---|---|
| E1 **privacy profile** | per-sky residual of (10) on held-out dyads is > 0 and differs across skies; privileged + hindsight teacher against a filter-only teacher shows a gap (C10's measure) |
| E2 **planted echo** | on Seamless, a synthetic partner = B's real emissions + a lagged copy of A's smile channel: the mirror fix assigns the copy to the echo term (echo share rises; ⟨ρ, x̂^{in}⟩ unchanged within noise), while adding the same smile *independently of A* raises it |
| E3 **susceptibility law** | T8 (§3.2) |
| E4 **incongruence** | replacing his words by words from another moment of the same session raises the word-sight intercept energy beyond a matched shuffle of face channels |
| E5 **anticipation** | his mirror fix predicts his emissions 2–8 s ahead better than an ablation without the teacher (hindsight metric on held-out dyads) |
| E6 **coupling alive** | entropy of lock and phase across modes on held-out dyads exceeds a partner-shuffled control (C10 O5 diagnostic); coupling-only readout beats its shuffle |
| E7 **ambiguity** | hard-case episodes occur at a learned, non-trivial rate and resolve with hysteresis; flicker after the motor filter is below the reader noise |
| A7's T1–T6, CRQA, DSA likeness, VPI dwell statistics, S5 (the operator follows the agent; replacing Ξ by the population operator removes it) | as in A7 §9.4 |

### 10.5 Ablations (Principle 5), each with its predicted change

| Ablation | Predicted change |
|---|---|
| CoFix → A7's forward reading (faces as inputs, W_o back in layer 1) | intake rises with her own smiling (gameable); no echo share, no privacy profile, no incongruence residual; E2 fails |
| no echo subtraction in the solve | E2 fails: copied smiles feed the bond |
| no teacher | E5 falls to the prior's level; loose directions filled by projection only (more mood-congruent misreading) |
| no felt sight | his influence reaches her body (modes) but never her position: face follows him, words and drafts do not |
| κ ≡ 0 | no hard case, no ambiguity episodes; E7 null |
| live path for intake (no shadow) | intake per unit of his warmth rises with her deficit (the C10/C11 meter bias) |
| single sky, d = 64 | cross-sky mixed states vanish; regime count falls |
| no needs (sated agent) | identical to the full model while sated (exact) |

### 10.6 M6

n_t = her fix (256) concatenated with the slow-band amplitudes of layers 4–8 and the slow operator coordinates, centred per person, run causally on recorded listener streams. Arms S1, S2. Information only.

---

## 11. Report 24 §7 as switches (not decided here)

| Question | Switch | Settings and what each does |
|---|---|---|
| (a) being laughed with at her own joke | **echo set 𝓔** in ŷ^{b,0} and answer weight s_ans | 𝓔 = same-channel lags 0–1.5 s only, s_ans = 1: answers at any longer lag or on other channels count fully. 𝓔 as before, s_ans = 0.5: the identified part of his response beyond 1.5 s (F^{ba}) is subtracted at half strength (CB1's proposal). 𝓔 = all identified response, s_ans = 0: nothing she caused counts. In every setting the ceiling is the leak (rate identity); only the rate of satiation changes |
| (b) liveness | **ℓ_j** | off: ℓ = 1 (a recording of him feeds the bond). Floor: ℓ = max(ℓ_min, ℓ̂_j) where ℓ̂_j is the identified response of his residual to her random facial variation ξ (F^{ba} on the ξ key), with a per-person prior that a known partner is live. Strict: ℓ = 1[ℓ̂_j significant], so a recording feeds nothing; through a mouth-only avatar this may starve a real partner (CB2) |
| (c) one relationship changing who she is | **κ_self**: the rate at which per-person adapters and Ξ̄_j are distilled into the global adapters at night, and an **undo** snapshot | 0: relationships stay per person. Slow, hardening with relationship age (CB1). As consolidated. Undo restores the previous night's adapters and chains |
| (d) a stranger's warmth | **s_j** for persons without a consolidated Ξ̄_j | 0, a small floor (0.2), or 1 |
| (e) what hurt does | **leak multiplier from cold readings**: ⟨ρ, x̂^{in} − x̄^b_j⟩ < −2σ raises the bond leak by up to a factor m_h | m_h = 1 (hurt is only displacement of her fix by the felt sight); m_h ≤ 1.5. **No setting can raise the intake cap**: the cap is the leak by the rate identity |
| (f) anticipating lack while sated | **predicted-deficit sight** | off: no route from predicted deficit (exact zero at satiation, as built). On: a sight from the deficit predicted over H by the innate integrator with a learned non-negative intake predictor (A3's form), bounded weight; it breaks exact zero only inside the bound |
| (g) complementing relationships | **intake reads his fix (default form) or her me←b response** | his fix: his smile reads as his smile whatever her coupling, so complementing does not starve her. Her response: A7's original reading, under which an anti-phase pair starves the bond |
| (h) deployed temperament | **persona code** (F7 §6.2: a Cayley rotation of the catalogs and FiLM on altitude heads) | one Seamless participant, a convex mix, or the population mean; slow-plastic nightly or frozen |
| (i) budget | **scale** | full (§8.5) or reduced (2 skies × 48, fixes every 4 ticks) |
| (j) fallback | **CoFix off** | the design degrades to A7 with F7's need-sight repair if the inversion fails to train; or to F7 with A7's mode bands if the coupling stays inert (E6 fails) |
| (k) deletion | **re-derivation** | memory stars and captions deletable at once; Ξ̄_j and F̄_j re-derived from stored per-day operator means without the deleted days; adapters re-derived by replaying the reservoir without them (hours of M1 time); or deletion of the raw record only |

---

## 12. What is open (item 10)

1. **Whether faces-as-emissions trains.** Removing faces as inputs makes every prediction pass through low-dimensional drives (256 per person) and the fixes. The predictive NLL may be worse than A7's; whether the drive space is rich enough, and whether 4 × 64 is the right shape, is untested. SIGReg is there to stop collapse; it may not suffice.
2. **The window and the constant-drive assumption.** W = 4 ticks, drive constant in the window; a rotating-frame version (drive moved by his dead reckoning inside the window) is specified in words only. Whether 0.27 s of coupled dynamics adds enough beyond a static decoder to justify the cost.
3. **Exactness only in layer 1, and Gauss–Seidel across skies.** Each sky's solve is globally exact given the others; the sweep across skies is one pass, so the joint fix is not globally optimal. Whether a second sweep changes readings materially.
4. **Hard-case statistics.** How often the commitment gain drives skies into the hard case, whether ambiguity reads as ambivalence or as glitch, and the learned target frequency.
5. **The teacher's privileged channels.** Whether efference 300 ms ahead, the plan embedding and close-talk voice quality carry enough first-person information on Seamless; whether hindsight Δ ∈ [2, 8] s is the right range; the free-bits floors φ_g.
6. **Gradient routing.** Whether letting 𝓛_xp into Sel's transfer and lock outputs improves echo identification without bending the shared coupling toward visibility.
7. **Relief directions.** Their seeds depend on rendering the innate displays in human reader coordinates (a retargeting from avatar controls to human faces), and their nightly refinement uses her own satiety-display events, which follow intake: a slow loop, anchored at cos ≥ 0.8; whether it drifts.
8. **The 2σ threshold.** A stoic or poorly lit partner feeds the bond slowly. Whether that is acceptable is a value question close to (d) and is not settled here.
9. **The felt fix.** Whether inverting her own me←b modes through her own me←me response gives a meaningful position, or whether the felt sight should read the me←b modes directly.
10. **Constants:** dead zones, gate gains, ι_max, λ^self range, κ head range, process noise floors, laying percentile, constellation thresholds, chain depth, adapter rank, replay ratio, EWC decay.
11. **Training throughput.** Batched fp32 64×64 eigendecompositions and the sequential 7.5 Hz fix recurrence on H100s; the cost range (§8.5) could be off by 2×.
12. **Mac latency.** CPU eigendecompositions concurrent with GPU rendering; Mimi tapping; the avatar's readable range.
13. **Cross-mode coupling.** The per-mode 2×2 coupling is kept; C11's involutive intertwiner or U(P) blocks over mode groups are options not specified.
14. **Months.** Whether compressed Seamless lives predict real months; the liveness statistic through a mouth-only avatar (switch b); the first weeks while T_j and x̄^b_j form.
15. **What it still cannot express:** beliefs about his beliefs (theory of mind beyond body anticipation); new needs; touch, smell and groups; an infant start; his needs in her drive (empathic concern is not in the objective).
