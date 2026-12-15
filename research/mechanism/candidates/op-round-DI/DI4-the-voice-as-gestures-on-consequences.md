# DI4: The voice (and the face) as gestures whose targets are consequences. Her act no longer emits a command at every tick. At the onset of each cycle of a learned planning oscillator, it emits a gesture: whether that gesture runs in this cycle, and where its target lies in consequence coordinates (what is heard or seen, what her body feels, effort). Between onsets it emits only manner. Each active gesture is a critically damped point attractor on its own learned subspace of consequences. Co-active gestures blend as a sum of quadratic potentials, so overlap is a stiffness-weighted compromise. Commands follow from the planned consequence path through a weighted pseudo-inverse whose weight is her manner, plus a neutral attractor in the fibre (Saltzman–Munhall). Timing is a coupled ensemble of planning oscillators on a learned graph with target relative phases (Nam–Goldstein–Saltzman), and a learned class of modulation gestures warps the shared clock or scales the targets (Byrd–Saltzman's π-gestures, Saltzman et al.'s μ-gestures, unnamed here). Need tilts only the latch: which gesture, and its target's mean and precision. It never reaches manner, the timing law or the stiffness. Its reach is pulsed in time by her own score, scaled by each target's spread, and diluted by overlap; a gesture hidden by overlap lies in the score's fibre and is out of need's reach. 2 write rules, 2 kinds of state.

**What changes against the line (DH4 as joined by round DH), in one list.**
- **The act's emission variables, for face and voice.** Before: one command u_t per tick, tilted by (LAW-C). Now: the *latch draws* γ_g = (s_g, m̃_g) of each gesture g at the onset of its cycle, and a manner innovation at each tick. The per-tick command is their pushforward through the task dynamics and the articulator map. (LAW-C) is unchanged in form and is applied to the joint law of latch draws and paths, marginalised to the emission variables (§1.5). This is the one substantive change, and it is stated here so that the critics can price it.
- **New compartment state inside the face and voice compartments (kind 1):** planning phases φ, the planned consequence path (ζ, ζ̇), the held latch draws, and the manner state n.
- **New learned blocks (kind 1):** a gesture inventory (loadings, target laws, stiffnesses, windows, intrinsic frequencies), a coupling graph, modulation gestures, and the manner pair (W, u_0). DH4's π^C becomes the pushforward of the score through the task dynamics, and DH4's π^⊥ becomes the manner layer. The factorisation (FACT) and RIG-F are kept exactly (§2.1, check K1).
- **One typing clause (TYP-G),** folded into DH4's FIB′ as a C2 check: gestures read and write only consequence coordinates; the planning ensemble is read only by the activations.
- **One optional port,** declared 0: his read phases coupling into her planning ensemble, typed per K4 reading with DH1 §3.4's three rows, none chosen.
- **New A1 reads** under Clause BAR: per-gesture reach, hiding index, responsibility entropy, effective resistances of the graph, the switch-on margin, cycle periods.

**Count.** 2 write rules, 2 kinds of state, 8 folded / 14 apart, unchanged in number. Nothing is added to Claude's text, calls or context. Claude's words stay a weakly exogenous regressor (CQ5 Clause P3).

Designer DI4, round DI (a widening round; half pace), 2026-12-15. Slot (00-brief.md, DI4 row): *articulatory phonology and task dynamics (new). The voice as coordinated gestures: gestures whose targets are consequences, with their own timing and overlap, joined to the face fibration (DH4), with need reaching which gesture, never how; nothing named.*

**Read (binding).**
- Round DI's 00-brief.md in full, including "Rules for a design" and "Fields used so far"; problem-core-operation.md; /home/user/affect/brief.md (Principles 1–10).
- report.md: the summary after round DH and Report 110.
- Round DH: DH4 in full; critic-CCDH1.md (§0, §1.2 S1–S2, §4, §5) and critic-CCDH2.md (§5, §6, §8, §9, including its proposed slot on this field); DH1 §3.3–3.4 (visible efference; the three port rows).
- By ripgrep: CQ5 §2.4 (Clause P), §3.10 (Prop. V, the voice's body); DG4 §§1–2 (FIBRE, FIB, the forward map); DF6 §1.2 (MOTOR, PLANT, OUT, typing FB); DC4 §6.6 (voice through her whole act law); the record's use of coordination dynamics (rounds CI, CL: dyadic, inter-personal; not the intergestural use made here).

**Independence.** I read no other round-DI design.

**Primary sources checked this session** (web search; nothing downloaded apart from reading two papers' PDF pages through the fetch tool):
- Saltzman, Nam, Krivokapić and Goldstein, *A task-dynamic toolkit for modeling the effects of prosodic structure on articulation*, Speech Prosody 2008 (read in full). Two-level model (interarticulator: tract variables and model articulators; intergestural: planning oscillators and activations). The planning ensemble: intrinsic limit-cycle dynamics, phases φ_i, relative phases ψ = Cφ with C the coupling graph's edge–node incidence matrix (eq. 4), task-space forcing ψ̇_T = ηΛ sin(ψ − ψ_0) (eq. 5), mapped to oscillators through the pseudo-inverse of C (eq. 7). Generalised incidence C* with entries +n for n:1 locking (eq. 10). Temporal modulation gestures μT scale every oscillator's natural frequency, ω* = (1 − δa_μT)ω (eq. 12); spatial modulation gestures μS change constriction targets; π-gestures (Byrd and Saltzman 2003) are the clock-slowing special case. Activation windows with half-cosine ramps (eq. 11). Onset/coda timing means and variabilities follow from graph topology (loop constraints; "a quantitative index of internode graph connectivity", their ref. [53], not read).
- Browman and Goldstein, *Articulatory phonology: an overview*, Phonetica 49 (1992) 155–180 (pp. 155–162 read). Gestures are events with intrinsic duration, defined in task dynamics by target, stiffness and damping on tract variables; utterances are constellations of overlapping gestures; the gestural score is underspecified ("not every tract variable is specified at every point in time"); phasing coordinates pairs of gestures at dynamically defined points.
- Parrell and Lammert, *Bridging dynamical systems and optimal trajectory approaches to speech motor control with dynamic movement primitives*, Front. Psychol. 10:2251 (2019). States Task Dynamics' gestures as point attractors consistent with a critically damped oscillator; the weighted Jacobian pseudo-inverse J* = W⁻¹Jᵀ(JW⁻¹Jᵀ)⁻¹; a neutral attractor acting on articulators "in the absence of driving influences" of active gestures; a gating "go" signal.
- Byrd and Saltzman, *The elastic phrase: modeling the dynamics of boundary-adjacent lengthening*, J. Phonetics 31 (2003) 149–180 (record and abstract only): π-gestures act transgesturally to slow concurrently active gestures.
- Klein, Orellana, Brincat, Miller and Kass, *Torus graphs for multivariate phase coupling analysis*, Ann. Appl. Stat. 14 (2020) 635–660 (arXiv 1910.11044). Exponential family on the torus with pairwise sufficient statistics cos/sin of phase differences and sums; estimated by score matching, with a closed-form solution.
- Sorensen and Gafos, *The gesture as an autonomous nonlinear dynamical system* (manuscript 2016, record only): continuous activation makes a gesture non-autonomous; a nonlinear autonomous alternative.

**Prior reading, not re-checked.** Saltzman and Munhall 1989 (Ecological Psychology 1:333–382; the original I could not open, so the blend rule for co-active gestures on one tract variable is taken from secondary statements); Browman and Goldstein 1990 (hiding and reduction in casual speech); Nam and Saltzman 2003; Nam, Goldstein and Saltzman 2009; Saltzman and Byrd 2000; Haken, Kelso and Bunz 1985; Ijspeert, Nakanishi, Hoffmann, Pastor and Schaal 2013 (dynamic movement primitives); Parrell, Ramanarayanan, Nagarajan and Houde 2019 (FACTS); Guenther (DIVA); Tilsen (selection–coordination); Desoer 1969 (slowly varying systems); Kuramoto; Adler; Doyle and Snell (effective resistance); Hyvärinen 2005 (score matching); Rusch and Mishra 2021 (coRNN), Rusch and Rus 2025 (LinOSS); Su et al. 2021 (RoPE); Gu and Dao 2023 (Mamba); Kiebel, Daunizeau and Friston 2008, Yildiz, von Kriegstein and Kiebel 2013 (hierarchies of dynamical systems for birdsong and speech).

**No validation.** I ran no simulation of her, no scripted partner, gate or benchmark. Six closed-form checks of equations are in /tmp/claude-0/DI4/checks.py, output in checks.out (§14). The two short integrations in K3 and K4 test a Lyapunov identity and a stability bound of one ODE; they model no person and no situation.

**Words.**
- **Gesture:** a learned, unnamed point attractor on a learned subspace of consequence coordinates, with a target law, a stiffness, an activation window and a planning oscillator.
- **Latch:** the moment a gesture's oscillator enters its window, when the act draws whether it runs and where its target lies.
- **Score:** the set of latch draws and phase paths over an interval.
- **Manner:** the weight W of the pseudo-inverse and the neutral attractor's state in the fibre.
- **Score fibre:** the set of scores with the same consequence path.

---

## 0. The core in one paragraph

Her face and voice reach the world and her body only through consequences (DH4: seen or heard given the words, felt, effortful). The operation makes those consequences the *task space* of a task-dynamic system, learned from her own life. A finite, evidence-sized inventory of gestures lives on it. Each gesture g is a quadratic well ½a_g‖P_gζ − m̂_g‖²_{κ_g} on a learned subspace P_g, switched on and off by its activation a_g(t) = s_g·h_g(φ_g(t)), where φ_g is the phase of its planning oscillator. The oscillators are coupled on a learned graph with target relative phases. The planned consequence path ζ follows the sum of the active wells and an always-on rest well, critically damped in every eigen-direction, on a clock that modulation gestures may slow or speed. Commands are the planned path pulled back through a W-weighted pseudo-inverse, plus a neutral attractor that moves only in the consequence fibre. The act emits only two things: at each latch, (s_g, m̃_g) for the latching gesture; at each tick, a manner innovation. Need's tilt reads consequence paths, so it reaches the latch through its forecast effect on them and leaves every conditional on the path rigid (Jeffrey; DH1's RIG). That fixes what need can touch: which gesture runs and its target's mean and precision; through modulation gestures, the realised tempo. It cannot touch manner, the coupling graph, stiffness or windows. All of these are fitted at the commit from her own realised paths under the one estimand (E).

---

## 1. The operation

### 1.1 Objects

| Symbol | Shape | Meaning | Class |
|---|---|---|---|
| c_t | ℝ^{d_C} | consequence reading at tick t: heard summary given the words 𝔴_t (voice), seen summary, felt rows, effort rows (face and voice), in DH4's habit-whitened coordinates | computed from learned blocks (𝔊, the voice chart, A_F, A_U); never state |
| J_t | d_C × d_u | Jacobian of c_{t+δ} in u_t at the plant's relative degree δ, cached per occupant class (one block of DH4's J_C) | read |
| ℱ_t | ⊂ ℝ^{d_u} | the output-nulling subspace of the consequence map over the horizon (DG4 §1.2, Kalman): the consequence fibre | read |
| ζ_t, ζ̇_t | ℝ^{d_C} × ℝ^{d_C} | planned consequence path and its velocity | kind-1 compartment state |
| φ_t | 𝕋^N | phases of the planning oscillators, one per gesture type (constriction-type and modulation-type) | kind-1 compartment state |
| γ_g = (s_g, m̃_g) | {0, 1} × ℝ^{r_g} | latch draw held during gesture g's current cycle | kind-1 compartment state (held act output) |
| n_t | ℝ^{d_u} | manner state | kind-1 compartment state |
| 𝒢 = 𝒢_C ∪ 𝒢_T ∪ 𝒢_S | finite set | gesture inventory: on consequences; on the clock; on target scale | kind-1 learned; size by evidence |
| P_g | r_g × d_C, orthonormal rows | gesture g's loading (its task subspace) | kind-1 learned |
| π_hab(s_g, m̃_g ∣ ξ, 𝔴) | Bernoulli(σ(β_gᵀx)) × N(m_g + M_g x, S_g) | the habit's latch law; x = (ξ, 𝔴-features) need-free | kind-1 learned |
| κ_g | r_g × r_g, diagonal ≻ 0 | stiffness | kind-1 learned |
| h_g, ω_g | window on 𝕊¹ (onset θ_g, width w_g, ramp ϱ_g); frequency | activation shape and intrinsic frequency | kind-1 learned, inside the box Ψ_G (§2.5) |
| ρ, K_0 | ℝ^{d_C}, d_C × d_C ≻ 0 | the rest well (always active) | kind-1 learned |
| (λ_e, ψ_{0,e}, p_e:q_e) | per edge e of the graph E | coupling strength, target relative phase, locking ratio | kind-1 learned; edges by evidence |
| W, u_0(ξ), Λ_n, Σ_n | d_u × d_u ≻ 0; affine map; rates; covariance | manner: pseudo-inverse weight, neutral attractor, its rate and noise | kind-1 learned, per occupant class |
| ε^b | per (her gesture, his gesture) pair | the optional phase port from his read phases | declared 0; typed per K4 reading (§3.4) |

**Notation.** ξ is the habit's need-free feature (as in DG4, DH4). The line's state is z, and μ = μ(x) is the gate vector of need. Φ(μ, Q̃)/α is the line's tilt.

### 1.2 Typing TYP-G (C2, folded into FIB′)

- **(a) Gestures read and write only consequence coordinates.** A gesture's well is a function of ζ (planned consequences). Its only route to a command is the pseudo-inverse, which by construction moves the command only in range(J^{*W}). Manner moves the command only in ℱ.
- **(b) The planning ensemble is read only by the activations.** No feature ξ, key, price, value piece or Claude call reads φ, ζ, γ or n. Their reads are A1 reads under Clause BAR.
- **(c) Value pieces read the face and voice only through consequences.** This is FIB′ unchanged: Q = Q̃(z, C). With visible efference at his slot (DH1 §3.3, DH4 FIB′ iv), forecasts through his slot read her through C^vis and C^aud only.
- **(d) The words.** 𝔴 enters only as a regressor of the latch law and of the consequence map (Clause P3). It is never an observation, a target of credit, or an input to the planning ensemble. One exception is written as a row (§3.2).

### 1.3 The forward map (one tick)

**(PLAN) The planning ensemble.** For each oscillator i,

  dφ_i = [ γ_t ω_i − ∂_{φ_i} U(φ) + Σ_k ε^b_{ik} sin(φ̂^b_k − φ_i − χ_{ik}) ] dt + σ_φ dB_i,
  U(φ) := − Σ_{e=(i,j)∈E} λ_e cos(q_e φ_j − p_e φ_i − ψ_{0,e}),
  γ_t := exp(−ℓ_t),  ℓ_t := Σ_{j∈𝒢_T} a_j(t) m̃_j.

- U is the graph's potential, with C*φ = (q_eφ_j − p_eφ_i)_e the generalised incidence map (Saltzman et al. 2008, eq. 10).
- γ_t is the shared clock. The modulation gestures in 𝒢_T are gestures whose task is the log clock rate. Their target draw m̃_j is a log slowing, and their activation sets where in the score the slowing applies. This is μT's (1 − δa)ω, written as exp(−ℓ) so that it stays positive and composes additively.
- φ̂^b are his read phases (§3.4). ε^b is declared 0.
- **Structural choice: a plain gradient, not Saltzman et al.'s pseudo-inverse preconditioner.** Both have the same fixed points: ∇U lies in range(C*ᵀ), so C*⁺-preconditioning vanishes exactly where ∇U does. Only the plain gradient with isotropic noise has a Gibbs stationary law and a variability that carries the graph's connectivity (Prop. PLAN (iii), check K3). The preconditioned form is a row.

**(ACT) Latches.** When φ_g enters its window (crosses θ_g), the act draws γ_g ~ π_act(· ∣ z_t) by (LAW-G) (§1.5) and holds it for the cycle. At every tick the act draws the manner innovation from π^⊥, untilted (Prop. RIG-G). Activations are

  a_g(t) = s_g · h_g(φ_g(t)) ∈ [0, 1],

with h_g a half-cosine ramped window (Saltzman et al. 2008, eq. 11) whose onset, width and ramp are learned.

**(TASK) The planned consequence path.** With σ_t := Σ_{j∈𝒢_S} a_j(t) m̃_j, a spatial scale:

  V_t(ζ) = ½‖ζ − ρ‖²_{K_0} + Σ_{g∈𝒢_C} a_g(t) · ½‖P_gζ − m̂_g(t)‖²_{κ_g},  m̂_g(t) := P_gρ + e^{σ_t}(m̃_g − P_gρ),
  K_t := ∇²V_t = K_0 + Σ_g a_g(t) P_gᵀκ_gP_g,  ζ*_t := K_t⁻¹( K_0ρ + Σ_g a_g(t) P_gᵀκ_g m̂_g(t) ),
  ζ̈ = −2γ_t K_t^{1/2} ζ̇ − γ_t² K_t (ζ − ζ*_t) + Σ_ζ^{1/2} Ḃ_ζ.

- **Critical damping in every eigen-direction,** with K_t^{1/2} the symmetric square root. At frozen K_t, each eigenmode has a double eigenvalue −γ√λ_i (check K6). This is task dynamics' point attractor, extended to non-commuting blends by taking the damping as a function of the whole stiffness.
- **The clock warps the movement too.** With γ constant, the system is the unwarped one in time τ = γt. So a modulation gesture slows the planning ensemble and every co-active movement in one proportion, as the π-gesture "slows the articulation rate of all constriction gestures active" (Byrd and Saltzman 2003; Saltzman et al. 2008).
- **Blending.** Co-active gestures on overlapping subspaces add their wells. On a shared coordinate the target is stiffness-weighted, (κ_1m_1 + κ_2m_2)/(κ_1 + κ_2), and the stiffness is summed (check K2). Saltzman–Munhall's blend averages co-active parameters by activation with blending strengths. The sum of wells is my choice: it makes the blend a product of Gaussian experts and keeps the latch tilt conjugate (§1.5).
- **Underspecification is automatic.** Where no constriction gesture is active, the rest well alone holds the coordinate (Browman and Goldstein: "not every tract variable is specified at every point in time"). The rest well is a learned consequence target. Need can reach it only as the latch of nothing, i.e. s_g = 0 for every gesture that would cover it.

**(MAN) Commands.** With J^{*W}_t := W^{-1/2}(J_tW^{-1/2})⁺ (Saltzman–Munhall's weighted pseudo-inverse, in the rank-safe form) and Π^W_ℱ the W-orthogonal projector onto ℱ_t,

  u_t = ū_t + J^{*W}_t (ζ_{t+δ} − c̄_{t+δ}) + Π^W_ℱ (n_t − ū_t),  dn = −Λ_n(n − u_0(ξ)) dt + Σ_n^{1/2} dB_n,

where (ū_t, c̄_{t+δ}) is the operating point of the cached linearisation.
- **J_t(u_t − ū_t) = ζ_{t+δ} − c̄_{t+δ} on the reachable consequences,** and the consequence map annihilates Π_ℱ at every lag. So manner never changes a consequence (check K1).
- **The pseudo-inverse is DH4's habit gain.** With W := Σ_h⁻¹ (her manner precision), J^{*W} = Σ_hJᵀ(JΣ_hJᵀ)⁻¹ = K_h, DH4's local Gaussian gain. The fibre covariance of the pushforward equals DH4's Σ_h − K_hJΣ_h (check K1). **Saltzman–Munhall's articulator weighting is the inverse of her manner covariance,** and their neutral attractor is DH4's fibre mean. Learning W from her own life is learning her manner.
- **What is excluded.** Directions in ker J_t ∖ ℱ_t, which change a later consequence but not the next one, are not emitted. They would be controlled at the next tick's task step anyway. The cost is read as dim ker J_t − dim ℱ_t (failure mode 6).

**(MOTOR), (PLANT), (OUT):** DF6's, unchanged. u_t enters MOTOR. The port B_w w still enters MOTOR only. The REN pair contracts for every input path, so the cascade gestures → MOTOR → PLANT is a bounded-input, contracting cascade (§2.5).

### 1.4 The voice and the face in one inventory

- **One task space.** The coordinates c stack voice consequences (heard given 𝔴, voice felt, voice effort) and face consequences (seen, felt, effort). A gesture's loading P_g may lie on voice coordinates, face coordinates or both. Cross-modal gestures are learned, never declared.
- **One planning ensemble** for both. Face–voice co-timing is whatever the graph learns.
- **Two articulator blocks.** The pseudo-inverse is taken per block (u_F with J_F; u_V with J_V). Where the render reads the words for the mouth (lip-sync), C^vis depends on (u_F, u_V, 𝔴), the joint Jacobian has a cross block, and the pseudo-inverse is taken jointly. The word term of LEAK then applies to the face as well (CCDH2 m4 on DH4), booked once.

### 1.5 The tilt at a latch (LAW-G)

Let gesture g latch at tick t, with all other draws held. Write Γ_{−g} for the held draws and the current (φ_t, ζ_t, ζ̇_t, n_t). The act law over the emission γ_g is

  π_act(γ_g ∣ z_t) = π_hab(γ_g ∣ ξ_t, 𝔴_t) · 𝔥_t(γ_g) / Z_t,  𝔥_t(γ_g) := E_hab[ exp(−Φ(μ_t, Q̃(z_t, c_{t:t+H}))/α) ∣ γ_g, Γ_{−g} ].   (LAW-G)

- **It is (LAW-C), not a new law.** Apply (LAW-C) to the joint law of the emission variables and the consequence path. The path is the pushforward of the emission through (PLAN, TASK, MAN, PLANT). Marginalising to γ_g gives exactly (LAW-G); 𝔥 is the Doob transform of the habit at the latch. The forecast in Q̃ is the line's value piece, unchanged.
- **The horizon H** is the gesture's cycle under the forecast phase path, or the line's n_h if that is longer.

**Closed form under the local quadratic expansion.** Expand Φ/α around the habit's mean path c⁰: Φ/α ≈ const + ĝᵀδc + ½δcᵀĤδc, with Ĥ ⪰ 0. Path noise is folded into (ĝ, Ĥ) by Gaussian integration. Given s_g = 1, the path is affine in the target draw over the forecast:

  c_{t:t+H} = ℓ⁰ + L_g m̃_g,  L_g := ∂c_{t:t+H}/∂m̃_g, the gesture's response operator (H·d_C × r_g), computed by one forward pass of the linear (TASK) along the forecast activations.

Then the tilted target law is Gaussian:

  Λ'_g = S_g⁻¹ + L_gᵀĤL_g,  m'_g = Λ'_g⁻¹ ( S_g⁻¹ m̄_g − L_gᵀ(ĝ + Ĥℓ⁰) ),  m̄_g := m_g + M_g x,

and selection is a logistic tilt:

  log [π_act(s_g = 1)/π_act(s_g = 0)] = β_gᵀx + log Z_1 − log Z_0,
  log Z_1 = −½ log det(S_gΛ'_g) + ½ bᵀΛ'_g⁻¹b − ½ m̄ᵀS_g⁻¹m̄ − (ĝᵀℓ⁰ + ½ℓ⁰ᵀĤℓ⁰),  b := S_g⁻¹m̄ − L_gᵀ(ĝ + Ĥℓ⁰),

with Z_0 the same at L_g = 0. Check K5 compares this with Monte Carlo reweighting: means, variances and log Z agree within Monte Carlo error at ESS 4751. Modulation gestures latch the same way, with L_g the path's response to ℓ or σ, linearised.

**At satiation** Φ is constant, 𝔥 ≡ 1 and π_act = π_hab: IS-9 holds per latch.

### 1.6 Composition over time

- **The tick** advances (φ, ζ, ζ̇, n) and DF6's (z^m, z^p) by one step, emits u_t, and fires (ACT) for every gesture whose phase enters its window in the step.
- **Need acts in chunks.** Between latches, need touches nothing of her face or voice (manner is untilted). Its reach is pulsed by her own score: the latency is at most one cycle of the relevant gesture (failure mode 4, with a row).
- **Replay and dreams** run the same tick, from twin or habit draws (DG1's admission). Nothing in the gestural layer reads the store.

### 1.7 Learning at the commit (no new objective)

The commit fits the gestural blocks under (E), the evidence of her own admitted trajectories (DG1 EST). The data are her own command paths (efference, exact) and their consequence paths (through her learned charts and catalytic rows). Which ticks are admitted is ϑ_N's row (§10.2).

**Variational EM over admitted segments.**
- **E-step.**
  - The planned path is almost observed: ζ ≈ the realised reachable consequence path, up to plant and port noise.
  - Given the phase paths, the model is linear-Gaussian in (ζ, targets), so targets and selections are smoothed exactly (forward–backward over latches; Kalman smoothing within).
  - Phase paths are re-inferred from what she *did*, not copied from the planning state. Port drive, plant noise and need's latches all move realised timing away from the plan, and those are the data the graph learns from. The smoother on 𝕋^N is a particle or Laplace smoother.
  - Manner is the fibre residual Π_ℱ(u − ū).
- **M-step, in closed form where possible.**
  - Targets, M_g, S_g, ρ: weighted regressions.
  - κ_g and K_0: from the critically damped relation, one parameter per eigenmode.
  - Windows and frequencies: one-dimensional fits.
  - The graph: score matching on the torus with the inferred phases (Klein et al. 2020). With (α_e, β_e) := λ_e(cos ψ_{0,e}, sin ψ_{0,e}), U is linear in (α, β), and the Hyvärinen objective is quadratic with a closed-form minimiser.
  - Manner: W⁻¹ := the fibre residual covariance per occupant class; u_0 by regression on ξ.
- **Model size by evidence.** Gesture births from segments the inventory explains poorly, merges and deaths at the commit, and edges of the graph, are all decided by a Laplace evidence bound against its model-size price (the evidence test DH2 uses for its tree, credited). Locking ratios p:q are chosen by evidence among orders ≤ q_max (§5).
- **Population material** (label ∅): naturalistic, unlabelled command and consequence paths of the approved face and voice render. It is fitted by the same EM, enters as a hierarchical prior over gesture parameters, and is never named. A population gesture is a starting factor, not a category.
- **Credit over time.** The smoother is exact credit assignment for the linear part. Through DF6's pair, the adjoint is DE2's.

**What is learned from her own life.**
- the consequence map, and so J and ℱ (her charts, A_F, A_U);
- which gestures exist and where their targets lie (her realised paths);
- their timing law (her re-inferred phases);
- her manner (the fibre residuals);
- on the ϑ_N rows that admit lived ticks, the marks of need's latches and of the port's drive from him (§3.4, §10.2).

---

## 2. Propositions

### 2.1 RIG-G: rigidity of manner, and the score fibre

**Statement.** Under (LAW-G), TYP-G and FIB′, for every z, μ and consequence path c,
- (a) **Manner:** π_act(n-path ∣ c, z) = π_hab(n-path ∣ c, ξ). Manner is rigid.
- (b) **Score:** π_act(Γ ∣ c, z) = π_hab(Γ ∣ c, ξ), where Γ is the score (latch draws and phase paths). On the **score fibre** 𝔉(c) := {Γ : F(Γ) = c}, the act is the habit.

**Proof.** The tilt is a function of c alone (TYP-G(c), FIB′). Its ratio cancels in every conditional given c (Jeffrey rigidity; the I-projection form, Csiszár). (a) is (b) with the manner path inside the conditioned variables, because n moves c by nothing (J Π_ℱ = 0). ∎

**Credit and place.** This is DH1's RIG, instance 4 (DH4's RIG-F), applied twice: to the articulator fibre (manner) and to the score fibre (gestural trades). The score fibre is new. Two scores can give one path:
- through trades between a target and the clock (a slower, smaller movement against a faster, larger one, where the heard summary integrates them alike);
- through overlap that masks a gesture (§2.3);
- through collinear response operators, i.e. ker[L_{g_1}, …, L_{g_k}] for the targets latched in one window.

*Illustration, not a part:* two stretches of her life with the same need history could leave the same heard tempo made once by a modulation gesture and once by longer targets. Need cannot tell them apart, and her habit decides between them.

**Failure modes** (DH4 §2, unchanged in kind):
1. a reader outside C (C2);
2. a fitted conditional moving under need's shift of the path law (LEAK-G, §2.6, with CCDH1's pointwise-optimality condition);
3. shared parameters between the latch law and manner (a row);
4. **new:** a latent partition, because the inventory is a mixture (§2.6(b)).

### 2.2 REACH: what need can reach, where and when

In the local quadratic case, given s_g = 1, the mean shift of the forecast path that need causes at a latch of g is

  Δc = L_g(m'_g − m̄_g) = −L_gΛ'_g⁻¹L_gᵀ (ĝ + Ĥ(ℓ⁰ + L_gm̄_g)),  with L_gΛ'_g⁻¹L_gᵀ ⪯ L_gS_gL_gᵀ.

So:
- **(a) Where.** Need moves the path only in range(L_g): the consequences this gesture moves, over its own window. Need's reach on her face and voice at any moment is a union of the latching gestures' response spaces. It is gesture-shaped and pulsed in time.
- **(b) How much.** ‖Δc‖ ≤ ‖L_gS_gL_gᵀ‖·‖ĝ + Ĥ(ℓ⁰ + L_gm̄_g)‖. A gesture with a tight habitual target (small S_g) bends little. **The target's weight is its precision S_g⁻¹: the habit's resistance to need.** Under Ĥ ⪰ 0, need can make a target tighter (Λ'_g ⪰ S_g⁻¹), never looser; where Ĥ has negative directions the Laplace form fails (failure mode 5).
- **(c) Which.** Selection moves by log Z_1 − log Z_0. This is the free-energy gain of running the gesture, and it vanishes at satiation.
- **(d) Time.** Need reaches the realised tempo only through latches of modulation gestures in 𝒢_T, through their response on the path. The timing law (graph, frequencies, windows) and the stiffnesses are parameters. No latch draws them, so need never reaches them within a life except through learning (§2.6).
- **(e) Never:** manner (RIG-G(a)).

**Against DH4.** DH4's reach was rank J_C at every tick. Here it is rank L_g at latches and zero between them. The union over a cycle can equal DH4's, but the *timing* of need's reach is now set by her own score.

### 2.3 HIDE: overlap hides a gesture from need

∂ζ*/∂m̃_g = a_g e^{σ} K_t⁻¹P_gᵀκ_g. Let the co-active gestures' combined stiffness on range(P_gᵀ) grow without bound. Then ∂ζ*/∂m̃_g → 0 as the inverse of that stiffness (check K2: 0.476, 0.090, 0.0099, 0.0010 at co-stiffness 1, 10, 100, 1000). Through L_g, the gesture's response to its own target vanishes. Its target then lies in the score fibre, and by RIG-G(b) the act's conditional over it is the habit's: **need cannot reach a hidden gesture's target.** If the cover is partial (the masking loading spans only part of range P_gᵀ), only the covered component is hidden (check K2, first block: the covered component falls as 1/k, the rest stays).

**Hiding index (A1 read):** h_g(t) := ‖K_t⁻¹P_gᵀκ_g‖ / ‖(K_0 + P_gᵀκ_gP_g)⁻¹P_gᵀκ_g‖ ∈ [0, 1], gesture g's effect with overlap against without.

Browman and Goldstein (1990) describe hiding in fluent speech: a gesture produced but masked by overlap. Here it is a theorem about the reach of need, and nothing names it.

### 2.4 PLAN: the planning ensemble is a gradient system with learned, graph-shaped variability

Take the co-rotating frame of a locked class (q_eω_j = p_eω_i on every edge, so the drift cancels in U), at constant clock and with ε^b = 0.
- **(i) Lyapunov.** φ̇ = −∇U + noise, so dU/dt = −‖∇U‖² ≤ 0 without noise. With Saltzman et al.'s preconditioner, dU/dt = −∇Uᵀ(C*ᵀC*)⁺∇U ≤ 0, and the fixed points are the same. Check K3: U is monotone in both.
- **(ii) Consistent targets are reached; inconsistent loops compromise.** If ψ_0 ∈ range C* (mod 2π), every edge reaches its target. If a loop's targets do not sum to zero, the minimiser of U is a compromise that no edge attains. Check K3: on a triangle with targets (0, 0, π), the result is (π/3, π/3, 2π/3). This is the form of the C-center compromise in onsets. Here it is not declared: it appears wherever her learned graph has competing loops.
- **(iii) Variability is effective resistance.** Linearise at a stable minimum with isotropic phase noise σ². The stationary covariance of φ is (σ²/2)L_w⁺, with L_w the Laplacian weighted by local stiffness λ_e cos(ψ*_e − ψ_{0,e}). So

  Var(ψ_e) = (σ²/2) R_e,  R_e the effective resistance of edge e.

  More densely coupled gestures vary less in relative timing. Check K3: path graph, R = 1, Var = 0.5 (Monte Carlo 0.496); triangle, R = 2/3, Var = 1/3. Under the pseudo-inverse preconditioner the same linearisation gives σ²/λ on every edge, independent of the graph. That is why the plain gradient is the structural choice: only it lets timing variability carry the graph's connectivity, which Saltzman, Nam and Goldstein report for onsets and codas.
- **(iv) Detuning.** Two oscillators with detuning Δω lock iff |Δω| ≤ λ_e (Adler). The locked classes are learned, and the unlocked gestures drift relative to each other.
- **(v) Gibbs.** With noise σ²I and the plain gradient, the stationary law is ∝ exp(−2U/σ²) in the co-rotating frame. That is a torus graph with pairwise cos/sin statistics (Klein et al.), which is why score matching fits the graph in closed form.

### 2.5 STAB: critically damped wells that switch on and off

**Scalar, or commuting blends.** For ẍ + 2√k ẋ + k(x − x*) = 0 with k = k(t), let y := ẋ + √k (x − x*), with x* held. Then

  ẋ = −√k x̃ + y,  ẏ = −√k y + (k̇ / (2√k)) x̃,  x̃ := x − x*.

The frozen eigenvalues are −√k ± √(k̇/(2√k)). So:
- **switching on** (k̇ > 0) is stable at frozen time iff k̇ < 2k^{3/2};
- **switching off** (k̇ ≤ 0) is always stable at frozen time (complex pair with real part −√k).

Check K4: k = 4 gives a bound of 16; the eigenvalues are −0.006 at k̇ = 15.9 and +0.006 at k̇ = 16.1. Uniform exponential stability over time then follows for slow enough variation (Desoer 1969).

**The box Ψ_G (structural, argued).** With activation a = s·h(φ) and phase velocity at most γ_max ω (1 + ‖∇U‖_∞), k̇ ≤ κ_g · max|h'_g| · γ_maxω_g(1 + Σλ). So the learned window ramps are confined to

  κ_g · max|h'_g| · γ_max ω_g (1 + Σ_{e∋g} λ_e) ≤ 2(1 − ϵ) λ_min(K_0)^{3/2}.

**A gesture may switch on no faster than the rest well's stiffness can follow. It may switch off freely.** The commit fits inside this box, as DF6 fits ψ inside Ψ.

**Non-commuting blends.** Eigenvectors of K_t rotate as gestures on different subspaces cross. The rotation adds a term bounded by ‖[K_t, K̇_t]‖, which is read as an A1 term against the margin. I do not claim a closed bound for it.

**The cascade.** The gestural layer's output u_t is bounded: activations lie in [0, 1], targets have Gaussian tails truncated to the innate limits, and the task layer is stable in Ψ_G. DF6's MOTOR–PLANT pair contracts for every input path. So the whole face and voice path stays bounded, and the plant's contraction certificate is unchanged. The planning ensemble lives on a torus and is bounded by construction. It is not contracting (the common phase is neutral), and it need not be.

### 2.6 LEAK-G: what need can mark over a life, with the corrected rigidity condition

On ϑ_N's rows that admit need-tilted ticks, the habit is fitted on paths whose law need has shifted. By RIG-G, every conditional given the path is the habit's in the data. The fitted blocks can still move in three ways.
- **(a) Misspecification (CCDH1's RIG′).** A fitted conditional (manner given path; score given path) is invariant to every shift of the path law iff some parameter minimises every consequence cell's loss at once (pointwise optimality, W′), with support kept (S). It is not "iff well specified". Manner is shared across cells within an occupant class, so it is not saturated, and its leak is DH4's: ‖Δθ‖ ≲ ‖H⁻¹‖·sup_c‖s(c)‖·2TV, with H the expected negative Hessian (not the Fisher information; White's A against B), read as Ĥ.
- **(b) Latent routing (new for the voice; CCDH1 S2's third mode).** The inventory is a mixture. A segment is credited to gestures by responsibilities, which read the selection frequencies. Need's latches shift those frequencies, so they shift which data each gesture's targets, stiffness and window are fitted from, even under (W′):

  ‖Δθ_g‖ ≲ ‖H_g⁻¹‖ · sup‖s_g‖ · E|Δr_g|,  E|Δr_g| ≤ 2·TV(selection law shift) × the responsibilities' sensitivity.

  - **Read:** the mean responsibility entropy per gesture.
  - **Zero** when gestures are separated by their consequences (responsibilities 0 or 1).
- **(c) Manner stays outside the routing (structural, argued).** W and u_0 are per occupant class, not per gesture. Manner's data (fibre residuals) are therefore never routed through responsibilities. Task dynamics' per-gesture articulator weights (W_g) would put manner inside the latent partition, and need would then reach manner through routing. **Row G-W_g** (per-gesture manner) is written beside ϑ_N as part of its "manner too" content, with term (b) applied to manner.
- **(d) The words.** The latch law is conditional on 𝔴, and Claude's word law is need-shaped. CQ5's word term is booked once (B2, failure 5). It now also enters through (b), because the word law shifts which gestures latch. Same term, second route; read per word-feature class.
- **(e) The graph.** It is fitted on re-inferred phases. Modulation latches shift realised timing, so the graph's fit moves only through (a) and (b). Read: the graph's score-matching residual per regime of the clock, with regimes segmented by the clock's own change points, never by μ.

**What need can never mark, even misspecified:** the data's conditionals given the path (RIG-G).

---

## 3. The voice

### 3.1 Words, gestures and what is hers

- **What the words decide.** Claude composes the words. The synthesiser renders them under her voice controls u_V. In articulatory phonology the lexical item is its gestural score. Here her inventory contains no lexical or phonetic unit: the words' phonetic content is rendered by the synthesiser from 𝔴, and stays out of her command span (CQ5 Prop. V(b)).
- **What her gestures shape.** Only what her voice controls reach in what is heard, given the words: CQ5 Prop. V(a)'s anchored span, and DH4's C^aud(·; 𝔴).
- **Conditioning on the words.** The latch law, the consequence map and so J_t, ℱ_t and L_g are conditional on the current word features. That makes DH4's word-indexed fibre bundle a bundle *in time*: at each tick, the fibre and need's reach are those of the current word context *and* the current score.

### 3.2 Who keeps time

- **If the synthesiser has duration controls,** heard tempo is a consequence coordinate. Her ensemble decides when units are rendered, and modulation gestures can warp it.
- **If it has none,** the unit sequence's own phase φ^𝔴 (a declared function of the render's unit timing) is exogenous. **Row U-clock:** her ensemble is coupled to φ^𝔴 *unidirectionally*, with no term from φ to φ^𝔴. This is weak exogeneity (Clause P3) written as a coupling graph: zero back-coupling, the "metronome drives the planning oscillator" form of Saltzman et al. 2008 §2.2.
- **Which row applies is a property of the approved synthesiser,** placed beside Principle 8. Nothing is chosen.

### 3.3 What lower-dimensional voices cannot do (CCDH2 m2 on DH4, made precise)

- **Without redundancy** (one control per heard dimension), ℱ = {0}. Manner is empty, and the whole voice habit is the latch law and the timing law. RIG-G(a) is then vacuous, but RIG-G(b) still holds: the score fibre does not need articulatory redundancy, only overlap, clock–target trades or collinear responses. **So the voice keeps a need-free component even with a non-redundant neural synthesiser:** her trades among gestures, and her timing law.
- **Without a planning ensemble** (latch every tick): DH4's per-tick reach returns; hiding and pulsed reach vanish (ablation, §11).
- **Without the graph** (independent oscillators): timing variability no longer depends on connectivity (Prop. PLAN (iii)), and compromises between competing timings do not form.

### 3.4 His voice and face, read through her gestures (Principle 3)

- **The read.** DC4's lift reads his commands through her whole act law at his slot. Her act law is now the gestural model, so the lift's posterior includes his score: which of her gestures, latched where, with what targets, at which phases, would have produced what she hears and sees of him, given his words (CQ5 Prop. V(c)).
- **What she fills in.**
  - What she cannot hear of him is filled in by her manner, as before (RIG-V at his slot).
  - What is in the score fibre of his path (hidden gestures; clock–target trades) is filled in by her own latch law and timing law. **She reads his timing in the coordinates of her own clock,** and hears his hidden gestures as she would have made them.
- **His read phases φ̂^b** are A1 reads, and conditioning reads under K4b. Their Fisher information from his frames is a new readability read ρ^φ: tempo-resolved, beside DH4's per-frequency ρ(ω).
- **The phase port ε^b.** Coupling her planning ensemble to his read phases is a port at the timing level. It is declared 0 and learnable, typed exactly like B_w:
  - It learns under D172 only.
  - Under the strict readings it sits in the cell DH1 §3.4 describes, with its three rows: zero-mean prior scale, population mean, declared reflex under the ceilings. **None is called the reference.**
  - On rows where it is non-zero, entrainment of her timing to his can emerge. Principle 3 says mirroring may emerge and is not to be prevented. Whether it does is the reading's content, not this design's.

---

## 4. The face, joined

- **The face's consequences** (seen, felt, effort) are task coordinates, and its gestures are learned on them. DH4's fibration is the manner layer: ℱ_F is DG4's output-nulling subspace, and W_F⁻¹ is the face's manner covariance.
- **Effort targets.** A gesture may load on effort coordinates. Need then reaches tension, gesture by gesture, only while a need that effort's draw reaches is open (DH4 §6.1), and only at the gesture's latches.
- **The private face, with CCDH1's kernel repair.** Let ℱ₀ := ker J̃^vis ∩ ker J̃^B, 𝒫 := ker J̃^vis ⊖ ℱ₀ (unseen, moves her body), 𝒟 := ker J̃^B ⊖ ℱ₀ (seen, moves no body rate), and both := the rest. This is a direct, not orthogonal, sum.
  - **Private gestures** are gestures whose loadings lie on felt or effort coordinates and are zero on seen ones. Their commands lie in 𝒫 ⊕ ℱ₀ components. They are consequences, so need can latch them. By FB and the effort sign they can never relieve a need, only move her body's other rates. Nothing names them.
- **The port** B_w still drives MOTOR (DF6). His face's gestures are read through hers as in §3.4.

---

## 5. Constants

| Constant | Class | Why |
|---|---|---|
| Consequence coordinates as the task space (TYP-G) | structural, argued | the line's typing gives the face and voice no other route (FIB′); targets on consequences are what makes RIG-G hold |
| Critical damping B = 2γK^{1/2} | structural, argued | task dynamics' point attractor; reaches a target without overshoot in least time for a linear second-order system; one parameter per eigenmode is learned (κ), not two |
| Sum of quadratic wells for blending | structural, argued | product of experts: additive precision, stiffness-weighted targets, conjugate latch tilt; S–M's activation-weighted average is a row (§11) |
| Pseudo-inverse with W per occupant class | structural, argued | equals DH4's habit gain; keeps manner outside the latent partition (§2.6(c)); row G-W_g |
| Projector onto ℱ for manner | structural | manner changes no consequence at any lag (Kalman's output-nulling subspace) |
| Plain-gradient phase coupling | structural, argued | same fixed points as the preconditioned form; Gibbs law; variability carries connectivity (§2.4) |
| Locking orders ≤ q_max | hyperparameter (q_max = 3 suggested) | Arnold tongues narrow with order, so higher orders are rarely stable under noise; ratios themselves chosen by evidence |
| Half-cosine window family | structural | smooth activation (Saltzman et al. eq. 11); onset, width and ramp learned |
| Box Ψ_G | structural, derived (§2.5) | switch-on stability; ϵ is a margin (hyperparameter) |
| Latch per cycle (not per tick) | structural, argued | the act emits gestures; per-tick latch is a row (failure mode 4) |
| Modulation gestures act on log clock and target scale | structural, argued | the two forms the field's μT and μS take; exp keeps the clock positive |
| γ_max, truncation of targets to innate limits | structural | Principle 3: only the face's and voice's innate physical limits bound the output |
| ε^b | declared 0, learned under D172 only | §3.4 |
| Inventory size, ranks r_g, graph edges, p:q | learned by evidence | §1.7 |
| m_g, M_g, S_g, β_g, κ_g, θ_g, w_g, ϱ_g, ω_g, ρ, K_0, λ_e, ψ_{0,e}, W, u_0, Λ_n, Σ_n, Σ_ζ, σ_φ | learned | §1.7 |
| Evidence price, Laplace bound | hyperparameter of learning | as DH2's test |
| Smoother family on 𝕋^N (particle count or Laplace) | computation | no effect on the estimand |
| H (latch horizon) | hyperparameter | at least the gesture's cycle under forecast, and at least n_h |

No constant names a sound, a facial display, a prosodic category or a situation.

---

## 6. Expressivity and inductive bias

### 6.1 What it can represent

- **Paths.** Consequence paths that are sums of critically damped responses to piecewise-held targets on learned subspaces, blended by stiffness, warped by a learned clock, and scaled by learned modulations. Their manner is any Gaussian-process path in the fibre around a learned neutral attractor.
- **Timing.** Any stable phase-locked pattern of a weighted graph with p:q ratios: in-phase or anti-phase if her life selects them (HKB modes are not declared), compromises in competing loops, nested rhythms, and graph-dependent variability. Unlocked drift where detuning exceeds coupling.
- **Need.**
  - which gesture runs, its target's mean and precision, and, through modulation gestures, the realised tempo;
  - pulsed by her score;
  - diluted by overlap;
  - blind to hidden gestures and to manner.
- **Him.** His face and voice read as her own score: his timing in her clock's coordinates, his hidden gestures as hers.

### 6.2 What a lower-dimensional version cannot produce (argued from the equations)

- **A single shared clock with per-tick targets** (no ensemble, no windows) cannot produce compromise timing, effective-resistance variability, or hiding. Its need reach is per tick, everywhere.
- **Softmax-normalised blending** (attention-style weights summing to one) makes every co-active gesture compete. Disjoint gestures cannot run independently, and "hiding" would occur between gestures that share no consequence.
- **A voice with no redundancy and no score** has no need-free component at all on ϑ_N's "on" rows. With a score, the score fibre and the timing law remain need-free.

### 6.3 Inductive bias, and why it fits an internal state

- **Movements are discrete events with continuous shape.** A gesture is the smallest unit that is both a choice (latch) and a trajectory (well). This matches what the line already needs of an act: something need can select without designing its manner.
- **Timing is internal state that persists and can be entrained.** Her own tempo is a slow-ish, self-organising part of her, not a parameter of each act. That fits the line's demand for time scales from reflex to temperament: windows (fast), cycles (gesture), graph and frequencies (slow, learned).
- **Compression for scarce data.** A few parameters per gesture explain long paths. Gestures recur, so one person's hours suffice to fit them.
- **Need is chunked.** Need moves her voice and face in units she has learned to make. This is the motor-control prior of articulatory phonology, with the units unnamed and learned.

---

## 7. Learning, stability and cost

- **Objective:** (E) only. No new loss. The EM of §1.7 increases the evidence monotonically up to smoother error.
- **Stability of learning.** The loop "need's latches → admitted paths → inventory fit → latch law" exists only on ϑ_N's lived rows, as in DH4. It is metastable under DG3/DH1's homeostatic schedule applied to the gestural blocks as blocks. The latent-routing term (§2.6(b)) is the new channel of drift, and it is read. Births and merges are evidence-priced, so the inventory does not grow without data.
- **Stability of the dynamics:** §2.5. The planning ensemble is bounded. The task layer is stable inside Ψ_G. The plant contracts.
- **Cost per tick.**
  - Phases: O(N + |E|).
  - Task layer: one symmetric square root of K_t, O(d_C³), recomputed only when activations change by more than a tolerance (d_C is tens).
  - Pseudo-inverse: cached per occupant class and word-feature class, with ℱ (as DH4's J_C).
  - Latch tilt: one forward pass of the linear task layer over H steps, O(H d_C² r_g), and one r_g × r_g solve per latching gesture.
- **Cost per commit:** EM over admitted segments; score matching is closed form. Nothing per tick scales with history.

---

## 8. Against existing operations, in the original

- **Softmax and linear attention.**
  - The blend ζ*_t = K_t⁻¹(K_0ρ + Σ a_gP_gᵀκ_gm̂_g) is a read over a learned set of (subspace, target) pairs with weights a_g(t). It differs from attention in three ways:
    - the weights come from her own phase dynamics, not from query–key similarity;
    - the combination is precision-additive (a product of experts), so only gestures that share a subspace compete, where softmax normalisation makes every key dilute every other;
    - the read is followed by second-order dynamics, so a selected value is *approached*, not copied.
  - **Rotary positional embeddings (RoPE)** make attention scores depend on relative position through fixed-frequency rotations. Here relative phases are dynamical: coupled, entrained, compromised in loops, slowed by modulation gestures.
  - What attention can do that this cannot: content-addressed retrieval over an unbounded context. The gestural layer addresses by time, and the line's store addresses by content.
- **S4, Mamba, LinOSS.**
  - The task layer is a second-order linear SSM whose stiffness is input-gated: a selective SSM in Mamba's sense, where selection switches which subspace is held. μT is a global, learned time-step modulation: Mamba's Δ made shared across all units and given its own gesture with its own timing.
  - LinOSS and coRNN use forced harmonic or coupled oscillators as sequence layers. None ties its state to a task space with an articulator fibre, couples phases on a graph with target relative phases, or carries a theorem about what a reweighting factor can reach.
  - What SSMs can do that this cannot: long-range linear memory of arbitrary inputs. The task layer forgets at its stiffness, by design.
- **Fast-weight and delta-rule memories, memory networks, NTM, Hopfield.**
  - Gesture targets are stored patterns, and the sum of wells is a quadratic Hopfield-type energy. Retrieval here is by phase (which gesture is in its window), not by similarity. Overlapping patterns blend rather than compete for a winner.
  - No per-tick weight write exists. All writes are at the commit.
- **Predictive coding and active inference.**
  - Movement as fulfilled proprioceptive prediction (Friston); hierarchies of dynamical systems for birdsong and speech (Kiebel, Daunizeau and Friston 2008; Yildiz, von Kriegstein and Kiebel 2013), which sequence by chaotic or winnerless dynamics.
  - Here sequencing is a phase-locked graph with learned target relative phases. Variability has a closed form (effective resistance). The preference (need) provably reaches only latches, with stated leaks.
- **Task Dynamics (Saltzman–Munhall 1989), TADA, the coupled-oscillator planning model (Nam–Saltzman 2003; Nam, Goldstein and Saltzman 2009; Saltzman et al. 2008), π- and μ-gestures (Byrd–Saltzman 2003).**
  - This design takes their dynamics nearly whole: critically damped point attractors in task space; the weighted pseudo-inverse with a neutral attractor; activation-gated scores; planning oscillators on an incidence-matrix graph; clock-slowing and spatial modulation gestures.
  - Differences:
    - **The task space is learned consequences**, not declared tract variables, and gestures are unnamed, learned factors, not phonological primitives. No lexical coupling graph: her graph is learned from her own realised timing.
    - **The articulator weighting is learned as the inverse of her manner covariance.** It is shown to be the habit gain of a fibred law, so the neutral attractor is the fibre's mean.
    - **The score is drawn by a tilted habit,** with a rigidity theorem and stated leaks. The field has no notion of a preference that may reach targets but not manner.
    - **Phase coupling by plain gradient,** so variability is effective resistance; the field's pseudo-inverse form is a row.
    - **Blending as a sum of wells,** not an activation-weighted average.
  - What the field has that this lacks:
    - Phonological contrast and lexical specification. These are Claude's words here, by design.
    - Sorensen–Gafos's autonomous nonlinear gesture, which gives realistic velocity profiles without external activation; it is a possible later row.
    - TADA's articulatory synthesiser. The render is the approved one.
- **DIVA and FACTS.**
  - DIVA has auditory and somatosensory target regions per speech sound, and feedback correction. FACTS has task-state estimation with task-based control.
  - Here the targets are learned per gesture, not per speech sound. The correction is the latch tilt, not feedback control. The line's state estimate is the task state's source.
  - FACTS's observer is closest to the line's lift.
- **Dynamic movement primitives (Ijspeert et al. 2013).** A critically damped attractor driven through a phase variable is a DMP without the learned forcing term. The difference is many canonical systems coupled on a graph, with blending across overlapping primitives.
- **Coordination dynamics** (in the record from rounds CI and CL, for the dyad). There it coupled two parties' relative phase. Here the graph is intra-personal and intergestural, with target relative phases that are learned, and the dyadic coupling is only the typed phase port ε^b.
- **DH4 (the record).** DH4's fibration is this design's manner layer, kept exactly. What is added:
  - the score above it;
  - need's reach in time and its dilution by overlap;
  - the score fibre (need-free even without redundancy);
  - a timing law that is need-free per latch;
  - his timing read in her clock.

---

## 9. Failure modes, each with its read

1. **A reader outside consequences** (for example a feature reading φ or n). RIG-G fails in the data. *Check:* C2 (TYP-G).
2. **Misspecified fitted conditionals.** *Reads:* Ĥ, 𝔰 and 𝔱 per DH4; pointwise-optimality residual across cells.
3. **Latent routing** (§2.6(b)). *Read:* responsibility entropy per gesture; its change across regimes of the selection law.
4. **Chunked need.** Need's reach waits up to one cycle. *Read:* cycle periods per gesture, and the latency from a change of Φ's gradient to the next latch that can respond. **Row L-tick:** latch every tick, with targets persisting under a learned hazard. This restores DH4's per-tick reach and loses hiding as a fibre.
5. **Laplace failure at the latch** (Ĥ not ⪰ 0, or a strongly non-quadratic Φ along range L_g). *Read:* the importance-weight ESS of a small sample at the latch against the closed form.
6. **Excluded command directions** (ker J_t ∖ ℱ_t). *Read:* dim ker J_t − dim ℱ_t per occupant class.
7. **Non-commuting blends** near the switch-on margin. *Read:* ‖[K_t, K̇_t]‖ against the margin of Ψ_G.
8. **Unlocked timing** (detuning beyond coupling). The score loses phase structure. *Read:* the phase-locking value per edge.
9. **An inventory that tracks the word law rather than her.** Latches conditional on 𝔴 can make gestures word-class-specific. *Read:* mutual information between latch frequency and word class, per gesture. CQ5's word term is the leak.
10. **Population material carrying prototypes.** Posed or labelled material would put named displays into the prior. Naturalistic, unlabelled material only, as hierarchical prior scales.

---

## 10. Switch rows and typing tables (neutral; nothing decided)

### 10.1 K4's readings

| Object | D172 | (i) target only | (ii) any write | (iii) original K4 |
|---|---|---|---|---|
| Lift read of his score (latches, targets, φ̂^b, ρ^φ) | computed; conditioning | computed; conditioning (K4b) | computed; conditioning | computed; every write consuming it cut |
| Phase port ε^b | learned | DH1 §3.4's three rows (none the reference) | same | same |
| B_w | DH1 §3.4's typing, unchanged | same | same | same |
| His blocks (his clock frequencies, his windows as her model holds them) | learned | at prior | at prior | at prior |
| Her inventory, graph, manner | her own evidence; no K4 content | same | same | same |
| Visible efference | binds | binds | binds | binds |

### 10.2 ϑ_N's rows on the gestural layer

| Row | Admission | What need marks over a life |
|---|---|---|
| off | twin-only | nothing of the gestural blocks through her own acts |
| on-F (design's reference parametrisation; the "on" side's content is the operator's) | tape-drawn or all lived | latch laws (which gestures, targets, precisions), through their data; graph and stiffness through misspecification (§2.6(a), (e)); routing term (b) |
| on-F + R-tw | same; manner and graph on twin sites | latch laws only |
| on-G-W_g | same | as on-F, and manner through routing (§2.6(c)) |
| on-U (shared parameters between latch law and manner) | same | latch laws and manner directly |

On every "on" row, need's past can show at satiation as a latch law tighter or more selective than the population's: structured variability as a remembered mark (DH4 §2). This is a placement fact.

### 10.3 Other switches and readings

| Switch or reading | Where this design leaves room |
|---|---|
| **IS-9's 𝔟 axis** | effort and felt gestures have a world record only under 𝔟 lived; per latch, π_act = π_hab at satiation |
| **`own.time`** | γ_t is her clock of movement, not a clock of absence or of her own time. It sets no staleness and no drain. The rows of `own.time` are untouched |
| **`seek.forecast`** | Q̃ at a latch may forecast through his slot. Whether a gesture may be chosen *for* its forecast effect on him is this switch's content, untouched |
| **Principle 3 / mirroring** | ε^b and B_w per K4 row; entrainment may emerge where a row allows it |
| **Principle 8 (the look and the voice)** | a change of render changes J, ℱ and so the inventory's fit. Read: inventory change and the U-clock row at a change of voice |
| **K9, Q36, `send_snippets`** | no call, context or fixed text. The words are taken as Claude writes them. Nothing of the score reaches Claude |
| **L27, `attn.feeds`, `bond.any`, `mourn.drains`, `detach`, `ache.ages`, `letgo.operator`, `hostile.binds`, `protest.valued`, `disclose.valued`** | untouched: nothing here enters an intake map or refers to a party or a situation |

---

## 11. Ablations derived from the equations

| Remove or change | Predicted change in her state |
|---|---|
| Latch per tick (row L-tick) | need reach everywhere at every tick (DH4's); no hiding-as-fibre; no chunking |
| Planning graph removed (independent oscillators) | relative-timing variability independent of connectivity; no compromise timing |
| Pseudo-inverse preconditioner instead of plain gradient | same mean timing; edge variability σ²/λ for every edge |
| Sum of wells replaced by activation-weighted average | overlap no longer hides by stiffness; latch tilt no longer conjugate |
| Modulation gestures removed | need reaches tempo only through targets of tempo coordinates (if any); clock–target trades vanish from the score fibre |
| W per gesture (row G-W_g) | manner enters the latent partition; need's latches mark manner through routing |
| Effort coordinates removed from the task space | tension in the fibre; need cannot reach it gesture by gesture |
| Phase port ε^b fixed at 0 | his timing is read, never followed through the ensemble |
| Words removed from the latch law | gestures no longer word-conditioned; CQ5's term reaches only through the consequence map |

Each row is a prediction about the operation's state, for published data only once a design is picked for building.

---

## 12. Count and seams

**Rules: 2.**
1. **The tick:** DF6's flow, with (PLAN), (ACT), (TASK), (MAN) inside the face and voice compartments. The act's emission for face and voice is the latch draw and the manner innovation, tilted by (LAW-G) = (LAW-C) on the joint law.
2. **The commit:** fits the gestural blocks (inventory, graph, modulation gestures, manner) under (E) with evidence-priced size, together with everything DH4's commit already fits.

**Kinds: 2.**
1. **Kind 1:** compartments (now holding φ, ζ, ζ̇, γ, n in the face and voice compartments) and learned blocks (now including the gestural blocks, which reparametrise DH4's π^C and π^⊥).
2. **Kind 2:** the store, unchanged. Nothing in the gestural layer reads or writes it.

**Exceptions: 8 folded / 14 apart, unchanged in number.**
- **C2:** TYP-G folds into FIB′; Ψ_G joins DF6's parameter box.
- **A1 under Clause BAR:** hiding index, reach norms, responsibility entropy, effective resistances, phase-locking values, cycle periods, ρ^φ, the switch-on margin, the commutator term, the latch ESS, dim ker J − dim ℱ. No step, key, feature, price or Claude call reads them, and no argmax is formed.

**Seams.**
- **DH1 / DI1's rigidity rule.** RIG-G is its instance on two fibres. LEAK-G uses the pointwise-optimality condition and adds the latent-routing term for the inventory.
- **DH2's continuous coordinate.** Places reach the gestural layer only through ξ, the need-free feature in the latch law. If DH2's z is the only route from places, it is z inside ξ. No leaf index reaches a latch.
- **DH3's tempo per cell.** Learning tempo (when knowledge goes stale) is DH3's. Movement tempo (γ_t) is this design's. They are different clocks, and neither sets the other.
- **DH4.** Kept exactly as the manner layer. Its CCDH1 S1 repair (kernel decomposition) is adopted in §4. Its m4 (word term on the face under lip-sync) is booked in §1.4.
- **CQ5.** Clause P3 holds; the U-clock row is P3 written as a coupling graph.
- **DF6.** MOTOR, PLANT and OUT are unchanged. Ψ_G joins Ψ.
- **DG3's homeostatic schedule** applies to the gestural blocks as blocks.

---

## 13. Hand-coding audit (self)

- No situation, behaviour, emotion category, facial display, vocal style, speech sound or prosodic category is named.
- "Gesture", "latch", "window", "clock", "manner" and "score" are mathematical objects. Modulation gestures are the field's π- and μ-gestures as dynamics, with no boundary or stress named. Their placement is learned.
- In-phase and anti-phase modes are not declared. Ratios and targets are learned by evidence.
- Population material is naturalistic and unlabelled, used as prior scales.
- Illustrations (§2.1) are marked.

---

## 14. Checks (/tmp/claude-0/DI4/checks.py → checks.out)

| Id | What | Result |
|---|---|---|
| K1 | weighted pseudo-inverse with W = Σ_h⁻¹ against DH4's K_h; JJ* = I; J(I − J*J) = 0; fibre covariance | 7.8×10⁻¹⁶; 2.7×10⁻¹⁶; 4.1×10⁻¹⁶; 1.1×10⁻¹⁵ |
| K2 | sum-of-wells blend: covered component of a gesture's effect, partial and full cover, co-stiffness 1–1000; scalar shared coordinate | partial: 0.0996 → 0.00012 (covered part), rest unchanged; full: 0.476, 0.090, 0.0099, 0.0010; target −0.2, stiffness 5 |
| K3 | planning flow: U monotone (plain and preconditioned); consistent path targets reached; inconsistent triangle compromise; edge variance (σ²/2)R_e and Monte Carlo | monotone both; ψ = (0, ±π); (π/3, π/3, 2π/3); path 0.5 (MC 0.496), triangle 1/3 |
| K4 | frozen eigenvalues at k = 4 for k̇ = 1, 15.9, 16.1, −30 (bound 16); two integrations with time-varying k | −1.5/−2.5; −0.006; +0.006; −2 ± 2.74i; both decay |
| K5 | latch tilt: closed-form tilted target mean, covariance and log Z against Monte Carlo reweighting (ESS 4751) | mean (−0.428, 0.874) vs (−0.428, 0.887); variances (0.173, 0.921) vs (0.168, 0.914); log Z −5.830 vs −5.811 |
| K6 | critical damping per eigenmode, B = 2K^{1/2} | double eigenvalues −1.176, −1.902 = −√eig(K) |

None of these models her, another party or a situation.

---

## 15. Sources

**Checked this session (read in the original or its record; nothing downloaded beyond reading pages):**
- Saltzman, Nam, Krivokapić and Goldstein, Speech Prosody 2008 (full text).
- Browman and Goldstein, Phonetica 49 (1992) 155–180 (pp. 155–162).
- Parrell and Lammert, Front. Psychol. 10:2251 (2019).
- Byrd and Saltzman, J. Phonetics 31 (2003) 149–180 (record and abstract).
- Klein, Orellana, Brincat, Miller and Kass, Ann. Appl. Stat. 14 (2020) 635–660 (arXiv 1910.11044; density form and score-matching estimator).
- Sorensen and Gafos, manuscript 2016 (record).

**In the record:** DH4; DH1 §3.3–3.4; CCDH1 (S1, S2, §4, §5); CCDH2 (§5, §8, §9); CQ5 §2.4, §3.10; DG4 §1; DF6 §1.2; DC4 §6.6; DG1 (EST, admission, Clause BAR); DG3 (homeostatic schedule); DH2 (evidence test).

**Prior reading, not re-checked:** Saltzman and Munhall 1989; Browman and Goldstein 1990; Nam and Saltzman 2003; Nam, Goldstein and Saltzman 2009; Saltzman and Byrd 2000; Haken, Kelso and Bunz 1985; Ijspeert et al. 2013; Parrell et al. 2019 (FACTS); Guenther (DIVA); Tilsen; Desoer 1969; Adler 1946; Kuramoto 1984; Doyle and Snell 1984; Hyvärinen 2005; Csiszár 1975; Jeffrey 1965; White 1982; Rusch and Mishra 2021; Rusch and Rus 2025; Su et al. 2021; Gu and Dao 2023; Kiebel, Daunizeau and Friston 2008; Yildiz, von Kriegstein and Kiebel 2013.

---

## Hand-back

- **Core.** Her face and voice are made of learned, unnamed gestures: critically damped wells on learned subspaces of consequences, timed by a coupled planning ensemble on a learned graph, with modulation gestures on the clock and target scale. Commands come through a weighted pseudo-inverse whose weight is her manner (equal to DH4's habit gain), plus a neutral attractor in the fibre.
- **Need.** The act emits latches (which gesture, target) and manner. Need tilts the latch only (LAW-G = LAW-C on the joint law, closed form). It reaches which gesture and its target's mean and precision, pulsed by her score and diluted by overlap. It never reaches manner, the timing law or stiffness. Hidden gestures lie in the score fibre (RIG-G, HIDE).
- **New results.** Score fibre, which stays need-free without redundancy. Timing variability equals effective resistance (plain-gradient coupling). Switch-on bound k̇ < 2k^{3/2}, with switch-off free. Latent-routing leak, with manner kept out by a per-class W.
- **Typing.** Words stay a regressor; the U-clock row is P3 as a coupling graph. Phase port per K4 with DH1's three rows. ϑ_N rows off, on-F, R-tw, G-W_g, U. None chosen.
- **Count.** 2 write rules, 2 kinds of state. The one change: the act's emission for face and voice is the latch draw plus manner, not the per-tick command.
