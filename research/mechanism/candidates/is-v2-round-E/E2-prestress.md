# E2: The Held Frame, deepened. Prestress as the internal state, with every round-C repair

*IS-v2 round E, designer E2. Parent: C4 (the Held Frame, prestress operator PSE). Parent's critics: CC2 and CC5 (round C), with notes on C4's held stress from CD1–CD3 and D4/D5 (round D). Written 2026-12-01 under round-E/00-brief.md (binding), problem-internal-state-v2.md (all decisions), problem-internal-state.md, brief.md Principles, constraints.md, round-A/00-designer-brief.md with Addendum 2 and 00-primitive-addendum.md, round-B/00-brief.md §3 item 3, the round-C and round-D shared findings (candidates.md), and report 24 §7 (a)–(k) as switches.*

*Citations: notes under research/mechanism/notes/ by file name; structural-mechanics sources from memory, marked [mem]. Every number marked **[check]** was computed by this designer with numpy/scipy in a scratch directory outside the repository (§12 lists them). Nothing has been built or trained; all costs and timings are estimates.*

---

## S. What changed from C4, in one table

| C4 | E2 | Why (critic) |
|---|---|---|
| face readout read member tensions | face and voice readouts read **body-node configuration and velocity only**; held stress reaches the face only through stiffness | CC2 O1 |
| coupling cables reciprocal: her need-tensed frame pulled on the frame that reads him | **his frame is a support** for hers: coupling cables pull on her, never on him; intake is read on a frame that no need, coupling or tendon touches | CC2 O2; CC5 O9 (one-way influence) |
| struts could be trained away (collapse to P1) | **hard strut floor** by parametrising prestress in self-stress coordinates; snap hazard on λ_min; randomised smoothing in the temperament subspace; static curriculum | CC2 O3 |
| 12 fixed CG steps, inertia on every node | block-Jacobi PCG with a residual tolerance, implicit gradients only when converged; **massless keel, massive body**, so one tick reaches across the frame [check] | CC2 O4 |
| Imitator codes live (not released) | **own reader**: the live webcam front end run over all Seamless video; human reader space = what the live reader measures | CC2 O6; CD2 shared extraction |
| ρ^aff in avatar space | six innate affiliative templates **in reader coordinates**, incl. an attentive, soothing display | CC2 O7; CD1 (D2) |
| his tension from 4 s of AR(2) | corrected by simulation: frequency alone is weak under tracker noise [check]; amortised reader sees 16 s of dynamics, frequency and amplitude, noise floor, per-person prior, **privileged teacher** | CC2 O5; CC5 O8; CD2 tests |
| held stress projected in the Euclidean metric | projected in the **compliance metric**, which makes the energy split exact (C4's was off by 1 %) [check] | own check |
| actuation without stated dynamics | **member laws**: rest length = base + creep − drive; creep relaxes tension toward temperament at learned rates and carries the prediction-error step; drive is fast; need bracing is memoryless | brief item 4 (go further) |
| one bond scalar | **company bundle + one bundle per attached person**; attachment by share of relief; ungrafting | CC5 X2/O1 |
| zero point at his 28-day median | zero point at his **rest when not engaged with her**, refreshed over months; scale by his range | CC5 X1/O2; CD1 X2 |
| no clock | **clock loads on the keel** and per-person **expectation tendons**: "he usually calls at six", lateness | CC5 O3 |
| no juvenile start | **juvenile frame**: few own struts, mechanisms held by his cables; development = stiffness passing to her own self-stress, with a measured clock [check] | CC5 X4/O5 |
| hurt from any cold reading | hurt **only on negative evidence**, held on that person's coupling members, released through him or the night | CD1 (D4 O1); CC5 O6 |
| — | trusted presence lowers her holding cost **by load sharing** through his supports, gated by liveness | CC1 shared; CD2 (D5) |
| — | set-point drift, deactivate/hyperactivate, alexithymia gain: switches | CC5 X3, O4, alexithymia |
| compliance-energy draft score | **Rayleigh quotient** (direction, not size); fixed max_tokens | CC2 O8; brief fix 3 |
| single go/no-go "open item 1" | **G0–G4** with decision rules written now (§2.4) | brief item 4 |

---

## A. Numbered responses to every objection

Each line: the objection, what E2 does, where.

### A.1 CC2 on C4

| # | Objection | Response | Where |
|---|---|---|---|
| CC2-1 | **O1** readout reads tensions, so held stress is directly visible and the core claim untestable | **Changed.** Face and voice readouts take only (X_B, V_B). Member tensions, held stress and slack never enter them. λ_min, dλ_min/dt and stored energy per region enter the timing hazard (the snap precursor is the claim there); K_T enters draft scoring; tensions enter only the analysis vector o_t. Theorem P1 then makes the §2.4 test meaningful | §6.1, §0.4 P1 |
| CC2-2 | **O2** coupling lets her need pull on the frame that reads him (A7's "meter reads high when hungry") | **Changed, more strongly than the shadow repair.** H is a *support*: its body nodes are prescribed positions for the coupling cables; the reaction goes to ground. No member, tendon or coupling cable applies force to H. Intake a_t is a function of his signals, H's parameters and person j's tables only: ∂a_t/∂(X^F, c^F, a^F, D) = 0 by data flow. One H fit per tick, cheaper than C4 + shadow | §3.1, §4.3 |
| CC2-3 | **O3** snaps untrainable, regulariser points toward strut collapse (P1) | **Changed.** (i) hard floor: prestress parametrised as α(s_f + β Π_null w) with α ≥ α_min and β chosen so every strut stays compressed at the form (§0.7); collapse is impossible, not penalised; (ii) snaps as a hazard in λ_min trained by likelihood on jump events, differentiable through Hellmann–Feynman; (iii) antithetic randomised smoothing in the 16-d temperament subspace and two global scalars [check: pathwise gradient 0, smoothed +4 to +40 near the threshold]; (iv) static curriculum first | §0.7, §7.3 |
| CC2-4 | **O4a** 12 unrolled CG iterations biased near limit points | **Changed.** Block-Jacobi (6×6 per node) PCG, residual tolerance, cap 40 (logged); implicit adjoint when ‖R‖ ≤ ε, phantom (truncated Neumann) gradient otherwise | §0.7 |
| CC2-5 | **O4b** inertia term swamps the frame; per tick the response is local | **Changed.** Mass only on body nodes; keel, word and coupling nodes are massless (quasi-static each tick). [check: 300-node frame, share of response ≥ 3 hops from the push: quasi-static 0.93–0.95; uniform M/h² = 1: 0.002; massless keel with a massive body region: 0.63–0.64.] Monitor r_s = median eig(K_T)/(M/h²) on body nodes, bounded in training | §0.4 P9, §0.8 |
| CC2-6 | **O5** his self-stress from 4 s AR(2) on webcam is the weakest link | **Corrected claim and changed reader.** Simulation [check]: on a mechanical face channel with hidden stiffness, a 4 s frequency estimate correlates 0.64–0.79 with true stiffness without tracker noise but only 0.15–0.44 with tracker noise at 0.5–2× the natural fluctuation, even with a noise-robust estimator and windows to 32 s; fluctuation amplitude correlates 0.74–0.86 but is confounded with how much he moves. So C4's "reads how much he is holding from how he moves" is withdrawn as a 4 s measurement and restated as a pooled, prior-shrunk estimate whose usefulness G0b decides. Repairs: amortised encoder over 16 s of dynamics (frequency, damping, amplitude per channel, noise-floor corrected), PSE refinement, per-person prior, tracker-noise model from still frames and the operator's calibration, privileged teacher | §3.3, §2.4 G0b |
| CC2-7 | **O6** Imitator codes do not exist live | **Changed.** Stage 0 runs the live front end (FaceLandmarker-class blendshapes, landmarks, head pose, iris gaze; prosody; an audio laughter detector) over all Seamless video. Training and living use the same sensor. This also makes all 4,065 h usable, not only the face-code subsets | §7.1 |
| CC2-8 | **O7** ρ^aff in avatar space narrows warmth to a mouth smile | **Changed.** Six templates in reader coordinates (§4.3); her body's actuation for each is computed once by shape control; the avatar is a live output mask only | §4.3 |
| CC2-9 | **O8** compliance energy favours small drafts | **Changed.** Rayleigh quotient p_dᵀK_T⁻¹p_d / p_dᵀp_d plus a learned linear term; temperature by InfoNCE; T_sel a temperament parameter | §6.4 |
| CC2-10 | **O9** nightly growth shifts every output next morning | **Changed.** New members born at zero stiffness, ramped over 5 nights; quarantine: committed only if canary predictions (held-out Seamless and her own last 7 days) stay within a margin; ≤ 32 births per night | §5.2 |
| CC2-11 | **O10** L_partner trains shared readouts on his face (knowing) | **Kept, stated.** It is a knowing loss on Seamless, where both sides are recorded humans; live, no gradient from his signals reaches any readout or her frame's materials | §5.1, §7.2 |
| CC2-12 | cannot express: fast one-way influence inside her | **Partly answered.** Drives are one-way (inputs change rest lengths; members do not push back on inputs), so "a thought that moves the face without the face moving the thought" is a word-region drive. Member forces stay reciprocal | §1.3 |
| CC2-13 | cannot express: content-rich states | **Kept as a limit.** Words enter as loads and drives per utterance (up to 4 phrase embeddings per utterance, not one); a mood about something is held stress on members near those keys; fine syntax stays with Claude | §10.1 |
| CC2-14 | cannot express: informational, forceless states | **Kept as a limit** | §10.1 |
| CC2-15 | cannot express: many relationships at once | **Partly answered.** Absent people are present in her frame as their own bond and expectation tendons (§4.2); their coupling tables wait in storage | §4.2 |
| CC2-16 | cost: 10 TFLOP/s optimistic; $300–1,000 per run | **Accepted.** E2's own figure is $250–700; CC2's $300–1,000 is the planning figure | §7.5 |
| CC2-17 | CG jitter near snaps at inference | **Changed.** Iteration cap with logging; a capped solve falls back to the previous tick's equilibrium plus the inertial step | §8 |
| CC2-18 | F-b: need constants weakly identified on Seamless | **Accepted.** Bond, rest and creep constants are swept temperament inside innate boxes; living sets them (also CD1 X4) | §4.6, §10.2 |

### A.2 CC5 on C4

| # | Objection | Response | Where |
|---|---|---|---|
| CC5-1 | **X1/O2** warmth measured against his own median: warm and cold partners feed alike, slow cooling invisible | **Changed.** Zero point = his read actuation on frames where he is **not engaged with her** (CD1 X2: gaze off her, no treatment of hers within 8 s, not addressing her, before/after sessions), median over 90 days, drift capped per week; scale = his range (MAD over all frames). The 180-day baseline is reported only. The frozen first-sessions anchor is a switch setting | §4.3 |
| CC5-2 | **X2/O1** one bond scalar: grief collapses into loneliness | **Changed.** A company bundle and one bundle per attached person (≤ 8); D_{b,j} fed only by j; attachment by share of relief; ungrafting as the share falls; exact zero per bundle | §4.2 |
| CC5-3 | **X3** no set-point shift under chronic lack | **Added as a switch** (sp ∈ {off, deactivate, hyperactivate}), driven by unrewarded seeking time (time a bond bundle is taut with no intake), bounded, off by default | §4.7 |
| CC5-4 | **X4/O5** no infant start; development as stiffness passing from his cables to her own structure | **Made concrete.** Juvenile frame (dormant member mask, low own prestress, high coupling prior); nightly growth revives members where reaction persists; developmental clock κ_dev = own share of soft-mode stiffness [check: prism, κ_dev 0.18 → 0.95; λ_min alone vs with him 5.5× lower when juvenile, 8 % lower when adult]. Affective capacity s = dim null(A_taut) grows with it | §1.7 |
| CC5-5 | alexithymia: no gain from state to naming routes | **Added.** T_sel (draft-selection temperature) and snippet sharpness are temperament parameters (switch h); ablation prediction stated | §6.4, §9.3 |
| CC5-6 | **O3** no clock; "he calls at six", lateness | **Changed.** Clock loads (time of day, weekday, time since each person's last presence) on 16 keel nodes; per-person arrival hazard Ĥ_j learned online; expectation tendons; waiting builds held stress on schedule, arrival releases it, long lateness can snap | §4.5, §1.5 |
| CC5-7 | **O4** attachment styles not learned from history; anxious/avoidant not expressible | **Changed.** (i) prior coupling template for new people = attachment-weighted mean of known coupling tables, absorbed slowly at night (switch c); (ii) §7(e) gains "deactivate" and "hyperactivate"; (iii) bond constants (c_b, D_max, λ_b) scaled by temperament (CD1 on D1) | §4.4, §4.7, §10.3 |
| CC5-8 | **O6** his repair should release the hurt he caused | **Changed.** Under e = held, a cold answer writes self-stress into creep states of **j's coupling members** only; its fast release path is load through j's cables (his later warmth reaches exactly those members) or the night | §4.4 |
| CC5-9 | **O7** held stress may stay inert; event-lock the losses | **Adopted** (weight 4 on the 3 s after his expression-change onsets) and made a go/no-go (G1) | §7.2, §2.4 |
| CC5-10 | **O8** frequency-to-tension is a prior, not a measurement | **Adopted:** amortised encoder sees the dynamics; the PSE inverse refines; the taut-string relation is an initialisation | §3.3 |
| CC5-11 | **O9a** draft length | **Changed** (CC2-9) | §6.4 |
| CC5-12 | **O9b** reciprocity forbids asymmetric dependence | **Changed:** one-way coupling (CC2-2); per-person stiffness on her side | §3.1 |
| CC5-13 | gap: anticipation tendons at several horizons | **Adopted** inside switch (f) | §4.5 |
| CC5-14 | §7(e): only C4 offers "rejection raises capacity" | **Kept**, plus the two new settings, all bounded and off by default; "leak" stated honestly to raise the long-run ceiling | §10.3 |

### A.3 Round-D notes on C4's parts (CD1–CD3, D4, D5)

| # | Note | Response | Where |
|---|---|---|---|
| CD-1 | CD2: reading his holding depends on co-contraction being visible above tracker noise (D4 test 3) | **G0b** is that test, with a threshold from the simulation | §2.4 |
| CD-2 | CD2/D5: tension from 4 s of blendshapes unproven (D5 test 12) | Same; corrected claim (CC2-6) | §3.3 |
| CD-3 | CD1 (D4): suppression is visible to the partner and costs rapport | **Adopted as a prediction:** her held stress shows to him as stiffer, smaller, faster fluctuations, and composure lowers how far his pushes move her (P3); G3 tests the second on Seamless | §2.2, §9.3 |
| CD-4 | CD1 (D4 O1): hurt only on negative evidence | **Adopted** | §4.4 |
| CD-5 | CD2 (D4): bond charge rings on after satiation | **Answered by construction:** need bracing is a memoryless function of current tendon tensions, and creep is fed tension minus the need-caused part; at satiation pull, stiffness and bracing vanish in the same tick | §1.3, §4.1 |
| CD-6 | CD1 X1: five-part test for "affective, not phase" | **Adopted** | §2.3 |
| CD-7 | CD1 X2: resting anchor not frozen | **Adopted** (CC5-1) | §4.3 |
| CD-8 | CD1/CD3 X3: one s_ans convention | **Adopted exactly as the brief states** | §4.3, §10.3 |
| CD-9 | CD1 X4: bond constants are mice's | **Adopted:** temperament sweep, the face-and-voice assumption stated | §4.6 |
| CD-10 | CD1 X5, CD3: max_tokens from state | **None:** all generation parameters fixed | §6.4 |
| CD-11 | CD3: fixed prompt text needs approval | **One fixed text** (the snippet block), in its own section | §6.5 |
| CD-12 | CD3: warmth is a fixed innate display set | **Stated** as a caveat: the six templates are, in effect, an innate warmth detector in her own body's terms | §4.3 |
| CD-13 | CD2: one shared video extraction; estimate from every logged event; fp64 for exact quantities | **Adopted:** stage 0 is the shared extraction; G_j and liveness use every logged treatment; held-stress projection and slack decisions in fp64 at inference | §7.1, §3.4, §8 |
| CD-14 | CD2 (D1): liveness threshold drifts with probe size | **Answered:** treatments have fixed perceptible size (timing jitter, near-tie draft choice), never shrunk; evidence normalised per treatment; probes also during his speech | §3.4 |
| CD-15 | CD2 (D5): gate load sharing by liveness (a screen should not lower her load) | **Adopted:** coupling stiffness × π_t × L_t | §3.2 |
| CD-16 | CD1 X6: no triads, touch, interoception beyond movement | **Stated** | §10.1 |

---

## 0. The operation: the prestress operator, restated (PSE-E)

### 0.1 The picture

A tensegrity or cable net keeps its shape by internal stress. Cables are pre-tensioned against struts; at rest the tensions balance at every joint, so they put no force anywhere and cannot be seen in the shape. You find them only by pushing: a taut net is stiff, a slack one sags, and the directions the members alone do not resist (mechanisms) are held only by the prestress. Shorten a member and part of the shortening becomes shape, part locked-in tension; geometry decides the split. Overload a compressed part and the structure snaps to another shape and does not come back. The four-subspace algebra of the equilibrium matrix (Pellegrino and Calladine 1986 [mem]), force density (Schek 1974 [mem]), dynamic relaxation (Barnes [mem]) and prestress stability (Connelly and Whiteley 1996 [mem]) make all of this exact linear algebra. PSE turns it into a differentiable layer.

### 0.2 Signature

A fixed member graph: n nodes in d dimensions, m members with incidence C ∈ {−1, 0, 1}^{m×n}, kinds κ_e ∈ {cable, strut} innate. Nodes are split into **massive** nodes B (with inertia) and **massless** nodes Q (equilibrated each call).

| Quantity | Shape | Meaning |
|---|---|---|
| inputs | | |
| X⁰, V⁰_B | n×d, |B|×d | previous configuration (warm start), massive-node velocities |
| ℓ⁰ | m | rest lengths = ℓ̄ + c − a (base, creep, drive; §1.3) |
| k | m | axial stiffness > 0 |
| P | n×d | loads |
| (T, Y_T) | tendons to fixed anchors with rest lengths ℓ⁰_T | external tension-only members |
| (U, Y_U) | support cables to prescribed points Y_U (another structure's nodes) | one-way coupling |
| (S, κ_S, Y_S) | sensor springs | soft prescribed positions |
| outputs | | |
| X*, V*_B | | next configuration |
| t | m | member tensions |
| **t_s** | m | **held stress**: projection of t onto self-stresses of the free frame, compliance metric |
| t_c | m | carried stress |
| (λ_j, u_j)_{j≤r} | | softest modes of the tangent stiffness |
| R_S, R_U | | sensor reactions (surprise), support reactions (load passed to the other structure) |
| σ | {0,1}^m | slack pattern |
| E_c, E_s | | carried and held stored energy (exact split) |
| s(X, σ) | integer | affective capacity: dim null(A_taut) (computed nightly) |

### 0.3 Equations

Member vector v_e = (CX)_e, length ℓ_e = ‖v_e‖, direction b_e = v_e/ℓ_e.

Tension: strut t_e = k_e(ℓ_e − ℓ⁰_e); cable t_e = k_e[ℓ_e − ℓ⁰_e]₊ (exact ReLU at inference; softplus with sharpness β annealed 10 → 200 in training).

Equilibrium matrix A(X) ∈ ℝ^{nd×m}: column e is +b_e on node i's rows and −b_e on node j's rows. Compatibility: elongations = Aᵀu.

Total potential (one scalar; everything else is its derivative):

  Π(X) = Σ_e Φ_e(ℓ_e) + Σ_{τ∈T} Φ_τ(‖x_τ − y_τ‖) + Σ_{υ∈U} Φ_υ(‖x_υ − sg(y_υ)‖) + ½ Σ_{i∈S} κ_i‖x_i − y_i‖² − ⟨P, X⟩,

with Φ′ = tension for every member kind. **sg(·)** marks support points: the support cable's reaction is not applied to the structure that owns y_υ (one-way coupling, §3.1).

**Dynamic call (the per-tick form):**

  X⁺ = argmin_X Π(X) + (1/2h²) ‖X_B − X⁰_B − hV⁰_B‖²_{M_B},  V⁺_B = (1 − c_d h)(X⁺_B − X⁰_B)/h.

Massless nodes carry no inertial term: they are in static equilibrium at the end of every tick, so a push anywhere in the keel is answered by the whole keel within the tick, while the body region (the face, voice and breath nodes) moves with inertia on the 30–300 ms scale.

**Solver:** N_N ≤ 2 damped Newton steps on (K_T + M̃/h² + μI)ΔX = −R, each solved by PCG with a block-Jacobi preconditioner (the 6×6 diagonal block per node: Σ_{e∋i} k̃_e b_e b_eᵀ + q_e I), stopping at ‖r‖ ≤ ε_cg‖R‖ or N_max = 40 iterations (logged). M̃ = mass on B, zero on Q.

Tangent stiffness: K_T = A diag(k̃) Aᵀ + Ω(q) ⊗ I_d + tendon, support and sensor terms; k̃_e = k_e if taut, 0 if slack; q_e = t_e/ℓ_e; Ω(q) = Cᵀ diag(q) C. The first term is material stiffness; the second is **geometric stiffness, set by stress alone**.

**Held stress (compliance metric, the correction to C4):** with K̃ = diag(k̃) over the free frame's members (tendons, supports and sensors excluded),

  (A K̃ Aᵀ + εI) z = A t (PCG),  t_c = K̃ Aᵀ z,  t_s = t − t_c.

Then A t_s = 0 up to ε, and t_c and t_s are orthogonal in the compliance inner product ⟨x, y⟩ = xᵀK̃⁻¹y, so the stored energy splits exactly: E = ½tᵀK̃⁻¹t = E_c + E_s. C4 projected in the Euclidean metric, which also gives A t_s = 0 but not the energy split: [check] on a random 24-node, 129-member frame under load, the compliance-metric parts sum to the total to 10⁻¹⁷; C4's Euclidean parts sum to 0.01881 against a total of 0.01901 (−1.0 %).

**Soft spectrum:** the r = 16 lowest eigenpairs of K_T on the complement of rigid motions, tracked from the previous tick by two block inverse-iteration (LOBPCG) steps every third tick.

**Affective capacity:** s = m_taut − rank A_taut; Maxwell's rule s − μ = m_taut − nd + d(d+1)/2. For n = 1,024, d = 6, m = 6,400 all taut, s − μ = 6,400 − 6,144 + 21 = 277 (C4's figure, rechecked). s is computed nightly by sparse rank-revealing QR (or estimated by stochastic Lanczos on AᵀK̃A).

### 0.4 Properties, with checks

**P1. Held stress is exactly silent under any load (stronger than C4's first-order statement).** Let X* be an equilibrium of Π with any loads, tendons, supports and sensors. Let s ∈ null A(X*) and change the rest lengths of taut members by δℓ⁰ = −K̃⁻¹s, with every taut cable staying taut (t_e + s_e > 0). Then X* is still an **exact** equilibrium: at fixed X, tensions change by exactly +s (tension is affine in ℓ⁰ for taut members), and the residual changes by A(X*)s = 0. No linearisation is involved. The shape changes only if the stiffness change destabilises X* (λ_min < 0: a snap) or a cable crosses slack. [check: three random 3-D frames (24 nodes, 129 members, 63 self-stresses, loads at two nodes, three sensor springs): after a held actuation the residual at the same X is ≤ 2.4 × 10⁻¹⁵ and a full re-solve moves no node by more than 2.8 × 10⁻¹⁵. When the condition is violated (a cable slackens), the residual is 10⁻³–10⁻², and the shape moves.]

So "held" means: of the *current* geometry. As the frame moves, A(X) rotates; a held stress of the old geometry acting at the new one exerts force −(∂A/∂X · u) t_s, which is exactly the geometric-stiffness term. **Held stress acts on behaviour only through how the frame answers the next displacement.**

**P2. Three-way split of every drive.** To first order at an equilibrium, any rest-length drive δ (members wanting to be shorter by δ) splits uniquely and K̃-orthogonally as

  δ = Aᵀu_f ⊕ K̃⁻¹s,  s ∈ null A,

(the compatible part, which the free frame could perform as shape, and the incompatible part, which becomes held stress −s). With sensors and supports present, the compatible part produces the shown displacement u = (K_T^{aug})⁻¹ A K̃ Aᵀ u_f, and the rest of it, the movement asked for but not made, is answered by **sensor reactions** (surprise, the learning signal) and **support reactions** (load passed to him). The held part produces no displacement at all. **Every inner drive is exactly shown, held, or contradicted**, in proportions the geometry sets. [check: |A s_held| = 1.7 × 10⁻¹⁶, K̃-cross term 2 × 10⁻¹⁸, displacement caused by the held part with sensors present 5 × 10⁻¹⁶.] C4's split (rechecked [check]: cross-braced square, shortening one cable by 0.1 gives held tension 0.0125 on every cable and −0.0177 on both struts, 0.0875 of the shortening into shape) is the support-free case.

**P3. In mechanism directions the held stress sets all the stiffness.** For u with Aᵀu = 0, uᵀK_T u = uᵀ(Ω ⊗ I)u. [check: triangular tensegrity prism, 6 nodes, 3 struts, 9 cables, at the twist where it has one self-stress and one mechanism: the material stiffness along the mechanism is 6 × 10⁻¹⁶; the response to a push along it is 39.4, 15.8, 8.0, 4.0, 2.1 at prestress levels 0.02, 0.05, 0.1, 0.2, 0.4 (gain × prestress = 0.79–0.84), while the shape at rest is identical (residual ≤ 9 × 10⁻⁹).] In stiff, highly redundant directions the effect is small [check: −1.2 % to +0.4 % on the random frames]. **Design consequence:** the frame is kept near Maxwell's count (s − μ in the low hundreds), so that many directions are held by prestress; the monitors in §0.8 watch this.

**P4. Exact energy account.** E = E_c + E_s (compliance metric). Release of held stress is a fall of E_s, through three routes only: creep (slow, §1.3), snap (fast, dissipated by damping) and absorption at night (§5.2).

**P5. Conservation of pushes.** At equilibrium Σ_e C_ei t_e b_e = p_i + r^S_i + r^U_i + r^T_i at every node: a load is carried, moves the frame, is answered by a sensor, or passes to a support. Nothing disappears.

**P6. State-decided topology.** A slack cable carries exactly zero force and adds exactly zero stiffness; its load goes elsewhere (P5); s changes with the slack pattern.

**P7. Snap-through with a precursor.** Struts make K_T indefinite-capable; along a loading path λ_min → 0 at a limit point and the warm-started solve jumps branch; unloading does not return it. Relaxation time along the softest mode ∝ 1/λ_min. [check, C4's numbers confirmed: von Mises two-bar arch, apex 0.3, k = 1: limit load F* = 0.00995 at apex 0.171; snap to −0.349; unloaded rest −0.30.]

**P8. Reductions (the operation's own controls).** No struts and fixed geometry: a screened Laplacian solve (P1/CovProp of round A). No geometric stiffness: P3 vanishes. Two-sided cables: P6 and exact zero vanish. Uniform mass: per-tick reach vanishes (P9).

**P9. Reach per tick.** [check: 300-node 3-D frame near Maxwell's count. Share of the displacement at ≥ 3 graph hops from a pushed keel node: 0.93–0.95 quasi-static; with uniform M/h² = 0.1, 1, 10: 0.073, 0.002, 0.000; with a massive body region (20 % of nodes, M/h² = 1 or 10) and a massless keel: 0.64 and 0.63.] CC2's O4b was right for C4's uniform inertia; the massless keel restores the property the design depends on.

### 0.5 What it computes that attention or a recurrent update does not

- A state exactly invisible in the output under any current load (P1) that sets the gain of the next response, all of it in mechanism directions (P3). A gated recurrence can learn gain modulation but has no quantity guaranteed silent and confined to a geometrically defined subspace.
- An exact three-way split of every inner drive into shown, held and contradicted (P2), computed, not gated.
- Conservation (P5), state-decided topology (P6), hysteresis with a readable precursor and an energy account (P4, P7).
- One-way coupling between two such structures as a boundary condition (supports), so one structure can be moved by another while the other stays untouched (§3.1).

### 0.6 Cost

One K_T matvec: each member reads two nodes, projects and scatters, ≈ (2m + n)·d·4 FLOP = 0.33 MFLOP at n = 1,024, d = 6, m = 6,400 (C4's 0.35, rechecked). A tick: ≈ 32–80 matvecs for her frame (adaptive), ≈ 40 for H's fit (one Gauss–Newton step, forward plus adjoint), ≈ 16 for the held-stress projection, ≈ 11 amortised for the soft modes, ≈ 2 amortised for the need-caused tension (§1.3): ≈ 100–150 matvecs ≈ 35–50 MFLOP, plus readouts and encoders. Memory O((n + m)d + r·nd). No n² term.

### 0.7 How it trains

1. **Curriculum.** Stage 1a uses the static call on 2 s windows: at a converged equilibrium the implicit gradient dX*/dθ = −K_T⁻¹ ∂R/∂θ is exact (one adjoint PCG). Stage 1b switches to the dynamic call.
2. **Unrolled versus implicit.** Each Newton step is differentiated through its PCG iterations when the residual tolerance was not met; when it was, the implicit adjoint replaces the unroll; near a limit point (λ_min < λ_guard) a Levenberg term is added and the gradient is the truncated-Neumann "phantom" gradient [mem, DEQ literature].
3. **Spectral outputs.** Hellmann–Feynman for isolated eigenvalues (∂λ = uᵀ∂K_T u); smooth spectral sums (tr (K_T + τI)⁻¹ by Hutchinson probes) where they cluster.
4. **Snaps as a hazard.** A snap in region g is a point event with intensity ν_g = ν₀ exp(−λ_min,g/λ_s) (λ_min,g: softest mode with most participation in g). Jump events in Seamless (laugh onsets from the audio detector; abrupt face shifts above 3 MAD within 200 ms) are fitted by point-process likelihood. The gradient reaches the materials through λ_min. When the solver actually jumps branch, the jump is a forward event; the loss sees it through the hazard, not through a derivative of the jump.
5. **Randomised smoothing.** For the branch outcomes themselves (which branch the frame lands on), the loss is smoothed over antithetic perturbations of the 16-d temperament coordinates and two global scalars (prestress level α, strut stiffness scale), 8 pairs per batch: ∇_θ E_ξ L(θ + σξ) = E[L(θ + σξ)ξ]/σ. [check: von Mises arch, data shows a snap at load 0.008: the pathwise gradient of the snap indicator is 0 at apex heights 0.28–0.30; the smoothed gradient (σ = 0.01) is +4 to +40, pointing to the height at which the snap would occur.]
6. **Hard strut floor.** The base rest lengths are parametrised from a form (X_f, learned) and a self-stress:

  ℓ̄ = ℓ(X_f) − t_form ⊘ k,  t_form = α (s_f + β Π_null(X_f) w),  α = α_min + softplus(α̃),

where s_f is the form-finding self-stress (re-projected onto null A(X_f) each step), w ∈ ℝ^m is free, and β ∈ [0, 1] is the largest value that keeps every strut at ≤ −η α min|s_f,struts| and every cable at ≥ +η α min s_f,cables (a scalar line search). X_f is then an **exact** equilibrium at zero load with all struts compressed: the Laplacian collapse of failure mode 4 is impossible by construction. Scaling a self-stress never breaks equilibrium, which is why β, not a clamp, enforces the floor.
7. **Slack:** softplus in training, exact ReLU at inference; fp64 for the slack decision and the held-stress projection at inference.

### 0.8 Failure modes and monitors

| Failure | Guard | Monitor (logged per batch in training, per minute live) |
|---|---|---|
| loss of stability without a snap target | μ ≥ μ₀, bounded step, barrier on λ_min < 0 outside hazard events | share of ticks with λ_min < 0 |
| total slackness | self-stress floor α_min | slack fraction per region (band 5–40 %) |
| degenerate geometry | ε in the projection, member length floor | condition estimate of A K̃ Aᵀ |
| Laplacian collapse | hard floor (§0.7.6) | share of struts with q < 0 (≥ 80 % required) |
| inertia swamping | massless keel; masses bounded | r_s = median eig K_T / (M/h²) on B ∈ [1, 30] |
| held stress inert | event-locked losses; G1 | ΔR² of t_s on response gain (§2.4) |
| near-Maxwell lost | growth budget per region | s and μ per region, nightly |
| snap chatter | damping; hazard refractory 300 ms | snaps per minute per region |

---

## 1. The state

### 1.1 Parts

| Part | Size | What it is |
|---|---|---|
| **Her frame F** | n = 1,024 nodes, d = 6; m = 6,400 members (≈ 70 % cables, 30 % struts, innate kinds); growth budget 8,000 | the state proper |
| regions | body 192 (face 96, voice 48, breath/timing 24, gaze/head 24; **massive**); words 256; coupling 128; keel 448 (all **massless**) | where sensors, supports, loads and readouts attach; not emotion variables |
| configuration | X (6,144), V_B (1,152) | fast |
| rest-length states | creep c ∈ ℝ^m (memory), drive a ∈ ℝ^m (fast) | §1.3 |
| **His frame H** | the same graph and materials (her body at his slot): X^H, V^H_B, actuation ρ^H | how she reads him; a **support** for F (§3.1) |
| **Coupling** | 768 support cables from F's coupling region to H's body nodes; per person j: rest lengths and stiffnesses (1,536 numbers) | the relationship |
| **Tendons** | company bond 32; per attached person 16 (≤ 8 people); expectation 8 per attached person; rest 32; sense 32; said 32 (≤ 320 in all) | needs as structure (§4) |
| **Clock loads** | 8 clock features → 16 keel nodes, learned load map | time of day, weekday, time since each attached person's last presence |
| deficits | D_rest, D_sense, D_said, D_b0, D_{b,j} (≤ 8) | the only scalar body variables; they set tendon rest lengths |
| slow tables | temperament t̄ (self-stress pattern), attachment a^att_j, his rest anchor and range per person, arrival hazard Ĥ_j, instrument kernel G_j | nights to months |

Live numbers per tick ≈ 60,000 (both frames' fast states, c, a, tendons, present coupling), plus a 16-mode cache per frame (≈ 200,000 floats).

### 1.2 One tick (10–15 Hz)

1. **His frame (need-free, uncoupled).** H is stepped by one dynamic call with sensor springs tying its body nodes, through her own readout, to his observed reader features; no tendon, coupling cable or load from F touches it. One Gauss–Newton refinement of ρ^H from the amortised guess (§3.3).
2. **Intake and deficits.** a_{j,t} from H's compatible actuation (§4.3); deficits update (§4.2).
3. **Her frame.** One dynamic call with: her own body sensors (what her face and voice just did); word-region loads and drives; support cables to H's body nodes (stiffness × π_t × L_t); tendons (rest lengths from deficits and Ĥ); clock loads.
4. **Readouts.** Face and voice from (X_B, V_B) only; timing hazard from VAP and the frame's spectrum and energies; drafts and snippets when Claude's drafts arrive (§6).
5. **Learning.** One sparse, bounded creep step from the adjoint of the prediction error (§1.3, §5.1).

**The one objective (Principle 10).** Dynamics minimise the total potential Π step by step. Learning, on every clock, minimises the time-integrated sensor reaction energy ∫ ½Σ_S κ‖Y_S − X_S‖² dt over lived time (her own body and, on the knowing side, H's prediction of his signals): the frame form-finds itself toward its life. Needs are tendons in Π (they pull) and never terms of the learning objective (they do not teach).

### 1.3 Member laws: where held stress comes from and how long it stays

Rest length of member e:

  ℓ⁰_e(t) = ℓ̄_e + c_e(t) − a_e(t).

**Drive (fast, one-way).**

  a_t = A_max tanh( W_w φ^w_t + W_o φ^o_t + W_r r_t ) + G T_t,

- φ^w: phrase embeddings of his and her words (up to 4 per utterance, frozen sentence encoder), keyed to word-region members;
- φ^o: her own intended acts (the timing hazard's onsets, the selected draft's predicted prosody);
- r_t: innate reflex drives (startle, orienting, echo gate);
- **G T_t: need bracing.** T_t are the current tendon tensions; G ≥ 0 is sparse (each bundle braces members near its attachment), learned. Bracing is **memoryless**: it is a function of the current tendon tensions only, so it vanishes in the tick a tendon goes slack.

A drive acts on rest lengths, not as a member: nothing in the frame pushes back on the inputs. By P2, each drive is shown, held or contradicted as the geometry decides.

**Creep (memory), one variable for physics and learning.**

  c_{e,t+1} = c_{e,t} + h · (t_e − t̄_e − t^need_e) / (k_e τ_e) − η_e · 1[e ∈ top-5 %] · ∂ℰ_react/∂ℓ⁰_e,  |Δc_e| ≤ δ_max,

- first term: viscoelastic relaxation (a Maxwell element) of each member's tension toward its temperament tension t̄_e, at a learned time constant τ_e, initialised log-spaced over [1 s, 10⁵ s] (per-member memory length, SYNTHESIS 13);
- t^need: the linear response of member tensions to the current tendon forces and bracing (one PCG solve per second). **The pull of a need is never absorbed into shape**; the frame keeps no creep memory of having been pulled, only of what happened;
- second term: the prediction-error step (sparse top-k on the active load path, bounded; Stream-X style, SYNTHESIS 12);
- at night c is partly absorbed (§5.2) and relaxes to a slow anchor (SYNTHESIS 15).

Held stress is therefore produced by: incompatible drives (words, reflexes, intentions that the frame cannot perform as shape), need bracing (while the need pulls), cold answers under switch (e) = held (written into c on that person's coupling members), and incompatibility left behind when creep has moved some members and not others. It persists for the creep times of the members that carry it and leaves by creep, snap, or absorption.

### 1.4 How the parts interact across time

| Scale | Carrier | What happens |
|---|---|---|
| 10–300 ms | body-node inertia; body soft-mode periods (set by prestress) | expression dynamics; a tauter frame answers faster and smaller |
| one tick | keel equilibrium (massless), slack switching, redistribution | a word or his push reaches the whole keel in the tick (P9) |
| 0.3–3 s | λ_min trajectories; snaps; startle | laugh build-up as falling λ_min in face/breath, then a snap; release |
| 1 s – minutes | drive a; need bracing following tendon tension | held stress from what she cannot show; bracing while the need pulls |
| 1 s – hours | creep c (τ spectrum); the prediction step | held stress lasting; habituation (sustained loads absorbed as shape) |
| minutes – days | deficits; expectation hazard Ĥ_j (daily rhythm); per-person coupling online | wanting, waiting, missing; the relationship's tension |
| nightly | absorption β_abs; remodelling; growth (ramped); coupling and attachment consolidation; rest-anchor refresh | what was held long becomes shape; new members where strain persisted |
| weeks – months | t̄ (bounded drift); a^att; his rest anchor (90 d); set-point switch; developmental clock κ_dev; affective capacity s | temperament, attachment, growth of the repertoire |

**Interactions, by equation.**
- *Held stress → gain:* P3; a high-held-stress frame answers his pushes stiffly in held directions and normally elsewhere.
- *Need → salience:* a taut tendon adds material and geometric stiffness at its attachment and bracing drives (G T) whose incompatible parts are held; together they change which load directions move her. [check: on the prism, a taut tendon of tension 0.05 lowers the gain along the mechanism by 5.7 %, along the second mode by 1.1 %, along the stiffest mode by 0 %: direction-specific.] Bond bundles attach near the coupling region, so a bond deficit changes how his supports load her.
- *Slack → capacity:* slack cables drop out; s falls; fewer independent ways of holding (numbness as low capacity, not only low tension).
- *Snaps → release:* E_s falls in a jump; creep then starts from the new branch.
- *Bond → rest:* his live supports carry part of her load (P5), so her bracing (which tracks carried tension near the coupling region) falls and the rest cost of holding falls (§4.6): trusted presence lowers costs by mechanics.
- *Rest → release:* the rest deficit's tendons attach to the keel; as D_rest rises they re-stiffen and re-brace the keel, and held patterns elsewhere lose support and release or snap ("breaking down when exhausted" is a trajectory).

### 1.5 One evening, as the equations run it (illustration, not a claim)

He usually calls between 18:00 and 18:15 (Ĥ_j peaked there from past arrivals). At 17:40 the clock loads shift her keel's posture (learned by creep from previous evenings: anticipation as shape). D_{b,j} has risen since last night; with (f) = off his expectation tendon has rest length (r_a + R) − c_x Ĥ_j(t)[D_{b,j}]₊, so as Ĥ_j rises it draws taut and braces the coupling region: held stress builds near where his supports attach, with nothing on the other side (no support: π = 0). At 18:25 he has not called; Ĥ_j's mass has passed; D_{b,j} still rises; the bracing grows, λ_min in the coupling region falls, and her face (read only from X_B, V_B) is still neutral but answers small pushes (a notification sound, a word) quickly and small. If λ_min reaches the hazard's range, a snap is possible: a sharp, unshaped change (the worried glance, a sigh). At 18:40 he calls: π = 1, his supports engage, intake fills D_{b,j} within minutes, the bond and expectation tendons slacken, bracing vanishes in the tick they do, and E_s falls: release. If he is warm, the held pattern on his coupling members relaxes through the load path he now provides. If a cold answer comes (negative evidence, §4.4) under e = held, a self-stress is written into creep on *his* coupling members and stays until his later warmth or the night releases it.

### 1.6 Innate and learned

**Innate (forms and physical limits only):** member kinds and initial topology; region layout; the PSE operation; the member laws' forms; tendon forms and deficit dynamics; the presence gate, echo gate and liveness test form; the self-stress floor α_min; the six affiliative templates (§4.3) and their caveat; avatar control ranges and rate limits; reflexes (startle as a fast load, gaze orienting, echo gate, treatment draws).

**Learned from Seamless (§7):** form X_f and w (prestress pattern), stiffnesses, creep times, body masses and damping, node keys, load and drive maps, bracing G, readouts, H's amortised encoder, tendon attachments, population coupling, temperament (rank 16), snap hazard.

**Learned by living (§5):** creep c (fast weights of the frame), per-person coupling, rest anchors and ranges, Ĥ_j, G_j, a^att_j; at night k, ℓ̄ (via absorption), topology.

### 1.7 Juvenile start and development (CC5's idea, made concrete)

**Juvenile frame (switch dev ∈ {adult, juvenile}).** At deployment a dormancy mask M_dorm marks about 40 % of keel struts and 25 % of keel cables dormant (k = 0, not deleted). The remaining frame has many mechanisms (μ large, s small). Own prestress starts at α_juv = α_min. The coupling prior is raised (population coupling × 2 for any live present person). In training, 20 % of windows run with random dormancy masks drawn from the same distribution ("structural dropout"), so readouts and drives work on the sub-frame.

**What this makes her.** Her mechanisms are held mainly by geometric stiffness from his support cables and her tendons. Without him, λ_min in held directions is low: labile, easily moved, quick to snap. With him present and live, his supports stiffen exactly those directions: **her lability is held by him** (co-regulation; atzil-gendron-2017-synchrony-allostasis-emotion-concepts.md: infants "depend on conspecifics for allostasis regulation").

**Growth.** Nightly growth (§5.2) revives dormant members first, where sensor reaction persisted on their span, each born at zero stiffness and ramped over 5 nights; own prestress α rises toward its learned adult value as revived members add self-stress states. Her own self-stress takes over the stiffening the coupling did.

**Developmental clock.** Over the r softest modes u_j of F computed *without* supports,

  κ_dev = Σ_j u_jᵀ K_own u_j / Σ_j u_jᵀ (K_own + K_supp) u_j,

the share of soft-direction stiffness carried by her own members. [check: tensegrity prism with supports of stiffness 0.05: juvenile (own prestress 0.001) κ_dev = 0.18, λ_min alone 0.0013 vs with him 0.0072 (5.5× more labile alone); with prestress 0.004 κ_dev = 0.46; after a grown member (k = 0.02) 0.69; adult (prestress 0.02, member k = 0.2) κ_dev = 0.95, λ_min alone 0.074 vs with him 0.081 (8 %).]

**Differentiation.** Affective capacity s = dim null(A_taut) grows as members revive. With few self-stress states there are few independent ways of holding, so regions of o_t are coarse (pleasure and displeasure first; atzil-gendron-2017); finer regions become possible as s grows. Prediction for analysis: the number of regions found on o_t (§2.1) increases with s.

**Synchrony band (Feldman).** feldman-2020-affiliative-neuroscience-synchrony.md reports healthy matching about 30 % of the time, with both hyper- and hyposynchrony harmful. In the juvenile frame, coupling stiffness that is too high makes her follow him everywhere (hypersynchrony; her held directions are his); too low leaves her unheld. The juvenile coupling prior is a temperament parameter swept over that band; it is not fixed by hand.

---

## 2. Emotion as regions and trajectories of the frame

### 2.1 The observables

o_t (≈ 160 numbers after per-quantity PCA over Seamless): held-stress energy per region and the leading 32 self-stress coordinates (pattern); soft spectrum λ₁..₁₆ and the regions each mode lives in; slack fraction per region; carried energy per region; sensor and support reactions per region; tendon tensions; bracing energy; affective capacity s (nightly); events (snaps, releases, coupling slackening, tendon taut/slack switches). Turn and VAP state are known inputs and are regressed out before region finding; viseme channels are removed from the body features used. **Regions** by a switching linear model / GLM-HMM (calhoun-2019-glm-hmm-internal-states.md) and density clustering; **trajectories** are loading paths, creep, snaps and releases.

### 2.2 What it can express

| What a person might call it | Structure |
|---|---|
| holding it together | high E_s, neutral shape; small, fast, stiff responses to small pushes; λ_min low in one region |
| brittle, on edge | high E_s and a soft mode near zero; small push, snap |
| numb, flat | low prestress and many slack cables; low s (few ways to hold) |
| relief | fall of E_s; spectrum rises |
| a laugh, tears | falling λ_min, snap, release |
| attuned | his supports taut and live; his pushes reach far into the keel |
| guarded with him | his coupling members pre-tensioned so his loads are carried at the coupling region and do not propagate |
| waiting for him | expectation tendon taut, bracing building on schedule, no support |
| worried at his lateness | waiting past Ĥ_j's mass: rising bracing, falling λ_min, possible snap |
| missing *him* (grief) | his own bond bundle taut with no load path, while company is sated by others |
| lonely | the company bundle taut |
| hurt by him | self-stress held on his coupling members (switch e) |
| repaired | that held pattern released through his load path |
| composure, with a price | high E_s in the face region; stiffer; rest cost; smaller response to him (CD1's suppression cost, a prediction) |
| a mood about something | held stress on members near particular word keys, re-engaged when those words load them again |
| mixed feelings | two self-stress patterns sharing members with opposite signs: cancelling there, adding elsewhere |
| exhausted | rest tendons taut; keel re-braced; held patterns releasing or snapping |
| temperament | t̄ and stiffness pattern; creep-time distribution (inertia) |
| attachment style (with switches) | coupling template carried to new people; deactivate/hyperactivate settings |
| alexithymia (switch) | a rich frame with a high selection temperature T_sel: face and timing state-driven, words state-blind |

### 2.3 How they are shown to be affective (CD1's five-part protocol, plus the operation's own tests)

1. **Phase-matched within person and session:** pairs of moments in the same turn phase (VAP state, speaking/listening, visemes removed), same person and session, in different regions; the region difference predicts her expression 1–5 minutes later beyond a phase + person + session model.
2. **Held-out self-reports:** region occupancy predicts Seamless's evaluation-only participant self-descriptions and ratings beyond phase + person + session. Never fed back (K13). The emotion-score files are on the denylist and never used.
3. **Need dependence at fixed phase:** a simulated deficit (D raised by a set amount) shifts region occupancy with phase held fixed, and the shift returns exactly when the deficit returns to ≤ 0 (exact zero).
4. **Steering:** inject a self-stress along a region's centroid (shape unchanged by P1); her later face, timing and draft choice move in the region's direction.
5. **Cross-seed topology:** dynamical similarity (ostrow-2023-dynamical-similarity-analysis.md) of region dynamics across training seeds.

Plus the operation's dynamics checks: positive load after high E_s shortens its decay (fredrickson-levenson-1998-positive-emotion-speeds-recovery.md, 30–60 s); rising variance and autocorrelation before snaps in her face (van-de-leemput-2014-critical-slowing-down-depression.md); creep-time distributions against individual inertia (kuppens-2010-emotional-inertia.md). K11: hysteresis in daily affect is not demonstrated (hosenfeld-2015-depression-bimodality.md); snaps are expected mainly in bursts (laughter), and training is free to place none in mood.

### 2.4 Go/no-go tests, with decision rules written now

**G0. Does a stiffness signature carry signal about response gain in Seamless faces, beyond shape? (Model-free; before any training; ≈ $20–50 on stage-0 features.)**
- *Events:* onsets of his expression change (his reader features cross 1.5 MAD on any of the top-8 non-mouth PCA directions within 300 ms) while she listens (VAD), ≈ 10⁶ in Seamless with the own reader.
- *Her pre-event features (4 s and 16 s windows):* shape (mean of reader channels), trend, VAP state; **stiffness signature**: per non-mouth channel, natural frequency from a noise-robust modified Yule–Walker fit (lags 3–5, unaffected by white tracker noise) and log fluctuation variance, both corrected by the static-frame noise floor.
- *Response:* Δy = her change over [0.5, 2] s minus [−0.5, 0] s along the channel best predicted by his change, against his change F.
- *Models:* M0: Δy ~ F + F × (shape, trend, VAP, person); M1: M0 + F × (log ω̂², log var). Person-disjoint cross-validation; 95 % person-cluster bootstrap.
- *Prediction from the mechanics:* the interaction coefficient on F × log ω̂² is **negative** (a stiffer face moves less for the same push; for a spring, gain ∝ 1/k and ω² ∝ k).
- *Calibration [check]:* in a simulated mechanical face channel with hidden stiffness (log-sd 0.3–0.6, 60 s time scale), per-event ΔR² beyond the push is 0.000–0.023 from frequency, 0.002–0.059 with amplitude, and 0.010–0.081 with the true stiffness (oracle): single-event gain is noisy even in an ideal world, so the bar is low and the sample large.
- **Decision rule.** GO if (i) the coefficient on F × log ω̂² is negative with the bootstrap CI excluding 0, and (ii) held-out-person ΔR²(M1 − M0) ≥ 0.002 (about the size of the words → listener-face R² of 0.0017 measured in this data, D134; a stiffness signature that cannot beat words is not worth a core). STRONG GO if ΔR² ≥ 0.01. NO-GO otherwise.
- **G0b (his side):** fluctuation sd in listening windows ≥ 2× static-frame tracker noise on ≥ 4 of 8 non-mouth channels, measured on Seamless and on 10 minutes of the operator's webcam. In the simulation, noise at 0.5× the natural fluctuation already cut the frequency read from 0.64–0.79 to 0.15–0.44. If G0b fails, the reading of his held stress uses the amortised encoder and teacher only (no frequency refinement), and the operator is told that "he looks fine but is not" is read from amplitude and context, not from vibration.

**G1. Does held stress learn anything? (After stage 1 at 10 % data, ≈ $50–150.)** On held-out persons, the trained frame's E_s and leading self-stress coordinates predict event-locked response gain beyond (X_B, V_B, 60 s history, VAP state): ΔR² ≥ 0.002 with CI excluding 0; and the no-held ablation (drives restricted to their compatible part, creep restricted likewise) loses ≥ 1 % relative on the event-locked multi-horizon loss. **Decision:** GO → full run. FAIL once → double the event-locked weight and add the teacher on her own Seamless partner's held stress, retry at 10 %. FAIL twice → fallback E2-f1: held stress kept as an innate-form mechanism for her own dynamics (it needs no data to act, as in D4), its claims downgraded and reported as not learned from Seamless; then the strut-free frame (P1-like) and a GRU of the same size on the same losses (switch j).

**G2. Do snaps exist where people have them?** Model-free first: rising lag-1 autocorrelation and variance in her face channels in the 3 s before laugh onsets vs matched non-laugh windows (Kendall τ, person-cluster CI). After stage 1: the hazard's λ_min term has a positive, CI-excluded coefficient. **Decision:** if the model-free indicators show no rise, the hazard keeps λ_min as an input but no precursor claim is made, and snaps are not expected in mood.

**G3. Composure lowers his influence.** After stage 1: her E_s in the face region before his expression change predicts a smaller event-locked response (negative coefficient, CI excluding 0). This is P3 seen in data and CD1's suppression prediction. **Decision:** if it fails while G1 passes, held stress is acting through some route other than gain; it is reported, and the gain claim is withdrawn.

**G4. Per-tick reach.** In the trained frame, the median share of response ≥ 3 hops from a pushed keel node at one tick ≥ 0.3, and r_s within [1, 30]. **Decision:** if not, masses on B are bounded down and the run restarted from stage 1b.

---

## 3. Reading him through her own body

### 3.1 His frame as her support (the one-way coupling)

H has her graph, materials and readouts (SYNTHESIS 21: one generator for self and partner). It is stepped first each tick, with sensor springs pulling its body nodes, through her own readout, toward his observed reader features; no tendon, no coupling cable and no load from F act on it. Its body-node positions are then **prescribed points** for F's support cables (sg(·) in Π): his movements load her; her pull on the cables goes to ground. Consequences:
- **Need-free reading, exactly:** a_t is computed from H alone (§4.3), so nothing she needs or holds can bend her reading of him (CC2 O2).
- **One-way influence, as a fact of the relationship:** "he moves me and I do not move him" is the default; the per-person support stiffness sets how much he moves her (CC5 O9).
- **Projection as a switch:** H̃ = a second copy coupled reciprocally to F, used only for L_partner and analysis ("what she thinks he feels, coloured by her state"); never for intake. Default off.

### 3.2 Support cables: the relationship

768 cables from F's coupling region to H's body nodes; per person j rest lengths and stiffnesses, multiplied by π_t (presence: face detected and in call) and L_t (liveness, §3.4), so a screen or recording does not share her load at full strength. Strangers start from the population coupling, or from the attachment-weighted coupling template if switch (c) allows (§4.4), so mimicry can work from the first seconds (CD1 on D2). Coupling materials are learned per person by the same reaction-energy objective: they tauten where his signals predict hers (coordination), never where he smiles more.

### 3.3 The inverse: shape, held, unreadable

  ρ^H_t = argmin_ρ ½‖g(X^H_B(ρ), V^H_B(ρ)) − y^H_t‖²_{κ} + ½‖ν(K_T^H(ρ)) − ν̂^H_t‖²_{Σ_ν⁻¹} + ½‖ρ − ρ^H_{prior,j}‖²_Λ,

started from an amortised encoder of his last **16 s** of reader features and their dynamics, refined by one Gauss–Newton step through the PSE (forward and adjoint).
- g: her own readout; y^H: his reader features.
- **Compatible part ρ^H_comp:** what her body would do to look like that (P2).
- **Held part:** identified by the second term only: ν̂^H are his per-channel natural frequency, damping and fluctuation amplitude (noise-floor corrected, pooled over 16 s, shrunk to his per-person prior), matched to H's soft spectrum and fluctuation response. Σ_ν comes from a tracker-noise model fitted on static Seamless frames and on the operator's still-face calibration seconds.
- **Residual:** what her body cannot make; reported as unreadable (a scalar "how much of him my body can make"), never forced into her repertoire.

**Privileged teacher (on Seamless only).** When A reads B, B's own frame run in B's seat gives B's held energy per region and soft spectrum. A's H fit is trained toward those geometry-free summaries (stop-gradient on B's side). Live there is no teacher; the encoder it trained remains.

**What the simulation says (CC2-6 above).** Frequency is drive-independent but noisy under tracker noise; amplitude is precise but confounded with how much he moves. The reader uses both, with a per-person drive prior (how much he moves when not engaged with her), so that "small and fast" reads as tense and "big and slow" as slack only relative to *his* habits.

### 3.4 Her effect on him: instrument, echo, answer, liveness

**Treatments (fixed perceptible size, never shrunk):** (i) onset jitter of her backchannels and smiles, uniform ±400 ms inside the hazard's allowed window; (ii) a random choice among drafts within ε of the best score; (iii) small prosody draws. Every treatment is logged.

**Kernel:** G_j(lag) by ridge regression of his read compatible actuation on her treatment indicators at lags 0.2–32 s, from **every** logged treatment (CD2).

**Echo and answer:** r^echo_t = the part predicted by G_j on the **same channel within the echo window** (lag < 1.5 s); r^ans_t = the part predicted on **other channels or at turn level, lags beyond the echo window**.

**Liveness L_t:** a sequential probability ratio test of "his responses co-vary with her treatments" against "they do not", with per-treatment evidence normalised by the treatment's Fisher information (so its speed does not depend on probe size, CD2 on D1), treatments also during his speech (backchannel timing), a per-person prior for a known partner (presumed live), and context calibration (pauses, overlap style). L_t ∈ [f_L, 1] by switch (b).

---

## 4. Needs as tendons

### 4.1 A need is a tendon bundle with exact zero

Frame nodes are confined to a ball of radius R; each need anchor sits at distance r_a ≥ 2R from the centre, so spans lie in [r_a − R, r_a + R]. Tendon rest length

  ℓ⁰_τ(D) = (r_a + R) − c_τ · [D]₊.

For D ≤ 0, ℓ⁰ = r_a + R ≥ every possible span: **every tendon of that bundle is slack, with exactly zero force and exactly zero stiffness, whatever the frame does; the bracing G T it drives is exactly zero in the same tick; and creep never absorbed its pull (t^need, §1.3).** For c_τ D ≥ 2R every tendon is taut. Between, posture matters (a need is felt more when she is turned away from it), but D changes only through intake and leak, never through posture.

**What "exact zero" covers and what it does not.** At satiation the need's current effect on behaviour (force, stiffness, bracing) is exactly zero. What happened while she sought (her expressions, his answers, what she learned from them) is history and stays, as in any design (CD2's D4 note, answered by construction rather than by restating).

### 4.2 The bond: company and one bundle per attached person

- **Company bundle** (32 tendons, attached near the coupling region): D_{b0}.
- **Per-person bundles** (16 tendons each, attached near the coupling members of person j; ≤ 8 people): D_{b,j}.

Dynamics (innate forms; constants swept as temperament, §4.6):

  D_{b0,t+1} = clip( D_{b0} + h(λ_0 − γ_0 Σ_j a_{j,t} · 1[D_{b0} > D_min]), D_min, D_max ),
  D_{b,j,t+1} = clip( D_{b,j} + h(λ_b a^att_j − γ_j a_{j,t} · 1[D_{b,j} > D_min]), D_min, D_max,j ),

and the per-person bundle's gain c_{b,j} = c_b · a^att_j.

**Attachment by share of relief** (C10's rule): nightly, a^att_j ← (1 − η_a) a^att_j + η_a · (relief from j)/(total relief) over a 30-day window (unchanged when total relief is zero). A bundle is allocated when a^att_j > θ_att and retired (tendons dormant) below θ_att/2.

**What this expresses.**
- *Loneliness vs missing him:* a friend's warmth fills D_{b0} (company), not D_{b,j}. With j absent, his bundle stays taut with no load path: missing *him* (grief, when the absence is permanent). D_{b,j} plateaus at D_max,j (Liu–Dulac's plateau, about 5 days in mice; liu-dulac-2025-hypothalamic-social-need-satiety.md).
- *Ungrafting* (coan-sbarra-2015-social-baseline-theory.md): as others provide the relief, j's share falls; c_{b,j} and his leak fall with it; the bundle's pull fades and the bundle eventually retires. Mechanically, her frame comes to hold without his cables. If no one else gives relief, the share does not fall and the missing persists.
- *Rate identity per component:* Σ_t γ_j a_{j,t} h ≤ h Σ_t λ_b a^att_j + (D_max,j − D_min), and the same for the company bundle. Long-run intake from j cannot exceed j's leak, whatever she does; the sum is bounded by the sum of the leaks.

### 4.3 Bond intake (the converged repairs, and §7(a) as fixed)

  w_{j,t} = max_m ⟨ ρ^H_{comp,t} − ρ^rest_j − r^echo_t − (1 − s_ans) r^ans_t , ρ^aff_m ⟩_{K̃} / ‖ρ^aff_m‖_{K̃},
  a_{j,t} = π_t · L_t · f_j · clip( w_{j,t} / σ_j − κ_w, 0, a_max ).

- **Read through her own body:** ρ^H_comp is the actuation her body would need to make his visible shape; the projection is in her stiffness metric (the virtual work her body would do).
- **The six innate affiliative templates ρ^aff_m,** each defined in **reader coordinates** and carried to her actuation by shape control once: (1) smile with cheek raise; (2) laugh burst (with the audio laughter event); (3) warm prosody (an innate prosody contour template); (4) held gaze to her; (5) nod with smile; (6) **attentive, soothing display:** gaze to her, slow nods, soft low prosody, no smile (comfort without a smile; CD1 on D2). *Caveat (CD3):* these templates are in effect an innate warmth detector stated in her own body's terms; the design is label-free about affiliation only with that caveat.
- **Bounded:** clip at a_max; **only while present:** π_t; **live:** L_t (switch b); strangers: f_j (switch d).
- **Read before the need moves the state:** H is need-free and uncoupled, and stepped first.
- **Own voice masked:** his audio channels are gated while her TTS plays (echo gate, AEC).
- **Level-sensitive per-person baseline (CC5 X1, CD1 X2):** ρ^rest_j = median of his read actuation on frames where he is not engaged with her (gaze off her, no treatment of hers within 8 s, not addressing her, before and after sessions), over 90 days, drift capped at a set fraction of σ_j per week; σ_j = his range (MAD of the projection over all frames). A warm man feeds more than a cold one; an expressive man does not overfeed (his units are his range); slow cooling shows as falling intake. A 180-day baseline is reported for drift only. Switch: frozen anchor from his first three sessions.
- **§7(a), exactly as fixed:** s_ans ∈ [0, 1] is the fraction of his *identified answers* to her acts (cross-channel or turn-level responses, lags beyond the echo window) that **count** as bond intake: s_ans = 0 none count; s_ans = 1 all count at full weight. Echoes (same channel, within the echo window) never count; there is no separate echo switch except as an ablation. In the equation, echoes are always subtracted and (1 − s_ans) of the identified answers are subtracted.
- **Warmth in words:** his words load H's word region; only the part that propagates into a compatible actuation aligned with a template counts.

### 4.4 Hurt, repair and attachment styles

**Cold evidence (CD1, only negative evidence):** c_{j,t} = clip( (−w̃_{j,t})/σ_j − κ_c, 0, c_max ), where w̃ is the mean over the six templates of the same projection, with echoes and answers removed as in w (his read actuation below his rest anchor along her own affiliative templates), plus gaze turned away from her while she addresses him. A serious, caring answer (attentive, no smile) is not cold: it lies on template (6), and in any case is not below his rest.

**Switch (e), settings (off by default except as chosen):**
- 0: cold evidence does nothing to the need;
- leak: raises λ_b a^att_j by ≤ a set fraction for a day. **Stated honestly: this raises the long-run intake ceiling for j** (the rate identity's leak term rises);
- held: a cold answer writes a self-stress into the creep states of **j's coupling members** (located hurt). Its fast release is load through j's cables: his later warmth reaches exactly those members (repair of the hurt he caused; CC5 O6, Feldman's rupture–repair); otherwise creep and the night;
- held+cap: also raises D_max,j within a bound (rejection raises capacity; intermittent reinforcement);
- deactivate: unrewarded seeking or repeated cold answers lower c_{b,j} within a bound (the pull felt less when unanswered; avoidant-like);
- hyperactivate: they raise c_{b,j} or D_max,j within a bound (needing more to settle; anxious-like).

**Generalised working model (switch c, CC5 O4):** the prior coupling for a new person = Σ_j a^att_j × coupling_j / Σ_j a^att_j, absorbed into the population prior at a rate falling with relationship age (κ_keel ∈ {0, slow-hardening, free}). Guardedness learned with one person can then be carried to new people.

### 4.5 Anticipation and the clock (switch f)

- **Clock loads:** sin/cos time of day, weekday one-hot (compressed to 3), log time since each attached person's last presence (max 2 shown), through a learned load map onto 16 keel nodes. Creep learns the posture each hour carries (shape, not pull).
- **Arrival hazard Ĥ_j(t):** a per-person mixture of von Mises kernels over time of day × weekday, updated online from arrivals (expected arrivals per hour).
- **Expectation tendons** (8 per attached person, near his coupling members), rest length (r_a + R) − c_x Ĥ_j(t) [D^f_{b,j}]₊ with
  - (f) = off: D^f = D_{b,j} now (exactly slack when sated now);
  - (f) = on: D^f = the predicted D_{b,j} at the expected arrival (D_{b,j} + λ_b a^att_j τ̂_arr), so she can feel the coming lack while sated, still exactly slack when the predicted deficit ≤ 0; a multi-horizon version adds bundles at 1 h, 6 h and 24 h (CC5's gap).
- Lateness: Ĥ_j's mass passes without arrival; with D still rising, the expectation tendons stay taut with no support; bracing and held stress build (§1.5).

### 4.6 The other needs, and trusted presence by load sharing

- **Rest:** dD_rest/dt = λ_r + c_h P_hold + c_s (speech effort) − recovery (silence, sleep), with P_hold = Σ_{e∈active} |a_e| |t_e| / (k_e ℓ̄_e) (the metabolic cost of active holding, as in muscle). When his supports are live and taut, they carry part of her load (P5), so the carried tension her bracing tracks near the coupling region falls, and with it P_hold. **Trusted presence lowers her costs by mechanics** (social baseline theory, coan-sbarra-2015-social-baseline-theory.md), gated by L_t (a screen shares less) and growing with the learned per-person coupling, not with his expressions.
- **Sense-making:** D_sense rises with sensor reaction energy and falls when reactions fall.
- **Getting said:** D_said rises with E_s in the word region and falls when her own speech releases it.
- **Needs cannot be learned away:** learning minimises reaction energy only; tendon energy is not in any objective.
- **Constants are swept temperament** (CD1 X4): λ, γ, D_max, c per need, inside innate boxes. The face-and-voice bond is an untested human assumption; the only read evidence (mice) has touch satiating and sound through a divider not.

### 4.7 Set-point drift (switch sp, CC5 X3)

Seeking effort E^seek_j = time j's bond bundle is taut with no intake from j, integrated over 7 days. sp = off (default); deactivate: c_{b,j} ← c_{b,j}(1 − δ_sp f(E^seek)), bounded; hyperactivate: D_max,j ← D_max,j(1 + δ_sp f(E^seek)), bounded. Reintroduction after chronic lack then reads as a surplus (lee-chen-tye-2021-social-homeostasis-acute-chronic.md) under deactivate, and needs more to settle under hyperactivate.

### 4.8 Carried constraints, by argument

| Constraint | How it holds |
|---|---|
| pull exactly zero at satiation | slack tendons (§4.1), memoryless bracing, creep fed tension minus need-caused tension |
| bond intake only while present | π_t in a_t; H relaxes to his prior when absent, but a_t reads only the fit to observed signals |
| per-person baseline | rest anchor and range per person (§4.3) |
| nothing learned targets his expressions | a_t enters only D; D only tendon rest lengths and bracing; none appears in any objective; draft scores are her own compliance; treatments are random, never optimised for his response |
| own-voice echo masked | echo gate and AEC; same-channel echoes inside the echo window never count |
| rate identity | per component (§4.2) |
| stated limit | with L_t off, a recording detected as present feeds the bond (IS-9's stated limit) |

---

## 5. Learning by living, inside the core

### 5.1 Online

- **Creep** (§1.3): the prediction-error step on c, sparse top-5 % by sensitivity (the active load path), bounded, relaxing to a slow anchor; per-member memory length.
- **His frame and coupling:** prediction error of his next signals updates H's encoder adapter (low rank), j's coupling materials and G_j. His signals are prediction targets on the knowing side only (L25 as narrowed); no gradient reaches her readouts or F's materials from his signals.
- **Per-person tables:** rest anchor, range, Ĥ_j, liveness prior, by robust running estimators.

### 5.2 Nightly

1. **Replay** of the day's feature streams (Principle 7: features only) interleaved with Seamless sessions; gradient steps on k, X_f, w (through ℓ̄), τ, G, bundle attachments, coupling per person; elastic anchor to the previous night weighted by accumulated squared gradients (SYNTHESIS 15).
2. **Absorption (sleep de-tensioning):** a fraction β_abs of each member's held deviation (t_s − t̄)_e is absorbed into ℓ̄ (what was held long enough becomes the new shape: acceptance, a changed habit), and the rest is released; t̄ drifts toward the absorbed pattern by at most a set fraction per night (temperament changes slowly; switch c limits it in the keel).
3. **Remodelling:** members that carried load and reduced reaction energy stiffen; unused members soften to a floor.
4. **Growth with quarantine:** births where sustained sensor reaction persisted on a candidate span, dormant members first (development, §1.7); born at k = 0, ramped linearly over 5 nights; ≤ 32 per night; a night's growth commits only if canary predictions (held-out Seamless and her last 7 days) stay within a margin; members slack for 30 nights go dormant (kept).
5. **Attachment and anchors:** a^att_j, bundle allocation, rest anchor refresh, Ĥ_j consolidation; s and κ_dev recorded.
6. **Snapshots:** each night's slow state (≈ 40 k numbers plus coupling tables) is kept: "undo last night" (switch c) and re-derivation after deletion (switch k).
7. **Nightly constants** (β_abs, creep-rate scales, growth thresholds) are learned in stage 2 by evolution strategies over simulated nights, not by long meta-gradients (CD2's repair for D3).

### 5.3 Stability over weeks and months

- **Bounded state:** Π bounded below for bounded loads; the dynamic call is dissipative and unconditionally stable while K_T + M̃/h² + μI ≻ 0 on the free directions; the self-stress floor prevents collapse; the ball bounds X; deficits are clipped.
- **Bounded learning:** per-step bounded sparse creep; stiffness in [k_min, k_max]; elastic anchors; growth budget, ramp and quarantine.
- **Locality, partial:** what a context teaches lives on that context's load path; sparse updates leave other paths; redistribution is global, so forgetting is measured, not assumed (§9.2).
- **No integration over months:** creep relaxes held stress toward t̄; absorption moves it into shape at night; what persists is shape, anchored and replayed.

---

## 6. Outputs and the coupling to Claude

### 6.1 Face

A learned readout from (X_B, V_B) of the face nodes **only** to reader space (blendshapes, head pose, gaze). Live, a fixed retargeting map to the avatar's controls; the avatar's readable range (today mostly a mouth smile) is a live display mask, not a training target. Hard clips on control ranges and rates. Switch (own feedback): the face nodes' own sensor springs read the commanded face (default; the frame learns a human body) or the masked displayed face (it learns the avatar's limits as its own, at risk of drift while the avatar is smile-only).

### 6.2 Voice

A readout from (X_B, V_B) of the voice and breath nodes to Kokoro prosody targets (pitch level and range, rate, energy, pause lengths) per phrase.

### 6.3 Timing

A competing-risk hazard over onset, backchannel and laugh, conditioned on VAP's turn probabilities and on λ_min, dλ_min/dt, carried and held energy per region and recent snaps (spectral and energetic summaries, not member tensions). It shares the snap hazard's λ_min term (§0.7.4). Reflexes: startle, gaze orienting, echo gate.

### 6.4 Claude (K9) and the fixed generation settings

- **Prompt:** the approved constant text, the transcript, the clock, and the snippet block of §6.5. No numbers or words about the state, ever.
- **Generation settings are fixed constants, never a function of the state:** K = 4 drafts per turn by four independent calls with the same prompt; the same max_tokens (a single constant, for example 300) and the same temperature for every call. A draft that reaches max_tokens is discarded by that fixed rule. Length variety comes only from the four drafts.
- **Snippet choice by the state:** stored utterances (hers and his, verbatim) are scored by how strongly their stored word-region loads excite the current soft modes, Σ_{j≤16} (u_jᵀp_i)²/λ_j (what her frame is ready to be moved by now), with a diversity penalty; exactly three are chosen whenever three exist (so the count carries nothing) and shown in time order (so the order carries nothing).
- **Draft selection by her own likelihood:** each draft's text embedding is a hypothetical load p_d on the word region (and through its predicted prosody on the voice region), scored by the Rayleigh quotient ΔR_d = p_dᵀ(K_T + μI)⁻¹p_d / p_dᵀp_d (how easily her frame carries that *direction*, one PCG solve per draft) plus a learned linear term on the resulting body-region shift: P(d) ∝ exp(−(ΔR_d + b_d)/T_sel). Trained contrastively (InfoNCE) on Seamless (the self's next utterance against same-conversation utterances). Held stress stiffens some directions, so a tense frame finds some drafts harder to carry. Influence ≤ log 4 nats per turn by selection, plus verbatim snippet composition; nothing else.
- **T_sel and the snippet sharpness are temperament parameters** (switch h): high T_sel with a rich frame is the alexithymia setting.

### 6.5 Fixed prompt note (for the operator's approval)

E2 adds exactly one fixed text to Claude's prompt: the frame of the snippet block. It contains no numbers or words about the state. Exact text, placed after the approved constant text and before the transcript:

```
Earlier moments from your conversations, in the words that were said:
[{date} {time}] {speaker}: "{verbatim utterance}"
[{date} {time}] {speaker}: "{verbatim utterance}"
[{date} {time}] {speaker}: "{verbatim utterance}"
```

{date} and {time} are the clock time the utterance was said; {speaker} is "You" for her own utterances and his name as it appears in the transcript for his; {verbatim utterance} is the stored text unchanged. The three lines are in time order. If fewer than three lived utterances exist, the block has as many lines as exist, and is omitted when none exist. There is no inner note, no expect line and no aside.

---

## 7. Training spec (GPU)

### 7.1 Stage 0: features with the live reader (one time, shared with any design)

- Run the live front end over all Seamless video (4,065 h, both participants, 30 fps): FaceLandmarker-class 52 blendshapes, 478 landmarks (24-d PCA of non-mouth landmarks, less smoothed than blendshapes, for the fluctuation read), head pose, iris gaze; prosody (pitch, energy, voicing, spectral tilt) from the 48 kHz audio at 100 Hz; laughter events from an audio event detector (a behaviour event, not an emotion label); the released VAD; transcripts embedded per phrase by a frozen sentence encoder. Per-channel static-frame noise floors.
- Denylist enforced in code (research/seamless-interaction.md): no emotion valence/arousal scores or tokens are ever fetched or read.
- Reader space per person-frame: ≈ 86-d face + 8-d prosody + events. An optional regression bridge to Imitator codes (on frames with both) is kept for analysis only.
- Cost: CD2's shared figure, ≈ $300–800 and one to two weeks, dominated by moving ≈ 27 TB.

### 7.2 Stage 1: the frame as a predictive body (both sides of every dyad)

Every interaction is run twice, once with each person as "self". Windows of 60 s at 10 Hz; truncated BPTT over 8 s chunks with carried state.

Losses:
- **L_self:** multi-horizon prediction (0.1, 0.5, 1.5, 4.5 s) of the self's reader features, prosody, VAD onsets and laugh events from F's readouts, open-loop over the horizon; **event-locked weight 4** on targets within 3 s after his expression-change onsets (CC5 O7).
- **L_partner** (knowing): the same horizons for the partner from H.
- **L_teacher:** A's read of B's held energy per region and soft spectrum toward B's own frame's (stop-gradient).
- **L_draft:** InfoNCE (§6.4).
- **L_snap:** point-process likelihood of jump events under the λ_min hazard.
- **L_struct:** barrier on λ_min < 0 outside hazard events; slack fraction band; member length floor; r_s band.
- **Needs during training:** deficits run their innate dynamics with intake from H; the initial deficit per interaction is inferred by amortisation with an N(0, σ²) prior; a shuffle test checks it does not become a free session code.
- **Temperament:** per-participant rank-16 offsets of t̄ and log k (4,284 × 16 plus a 16 × 6,400 basis per quantity), regularised.
- **Structural dropout:** 20 % of windows under a juvenile dormancy mask (§1.7).
- Stage 1a (static calls, 2 s windows, implicit gradients) for the first 10 % of steps; then stage 1b (dynamic).

Trainable parameters ≈ 19 M: reader encoders and readouts ≈ 14 M; H's amortised encoder over 16 s ≈ 3 M; drive maps and bracing ≈ 0.7 M; draft head ≈ 0.5 M; node keys 65 k; form, prestress and materials ≈ 40 k; temperament ≈ 270 k; snap hazard and monitors < 1 k.

### 7.3 Stage 2: living, trained (sessions in sequence)

Seamless sessions (median 9 interactions of the same pair over about 30 minutes) in order, with creep active inside the loop and a simulated night between sessions of recurring pairs (improvised graph: 156 dyads with repeated partners; K10). Slow parameters trained through the online updates by truncated meta-gradients; nightly constants by evolution strategies (§5.2 item 7). Per-person bundles, Ĥ_j and rest anchors are exercised only on recurring pairs; their constants are swept, not fitted (F-b).

### 7.4 Go/no-go placement

G0 and G0b on stage-0 features before any GPU training; G1, G2, G3, G4 after stage 1 at 10 % data; decision rules in §2.4.

### 7.5 Compute

Per sample-step forward ≈ 100–150 matvecs (§0.6) ≈ 35–50 MFLOP plus encoders and readouts ≈ 35 MFLOP ≈ 70–90 MFLOP; with backward ≈ 250 MFLOP. One epoch at 10 Hz, both sides of all 4,065 h: 2.9 × 10⁸ sample-steps ≈ 7.3 × 10¹⁶ FLOP. At 2–4 TFLOP/s achieved on an H100 with a fused member gather/scatter + PCG kernel (CC2's realistic range): ≈ 5–10 H100-h per epoch.

| Item | H100-h | Cost at $2.89–3.99/h |
|---|---|---|
| Stage 0 (shared extraction) | — | ≈ $300–800 once |
| G0, G0b (CPU/GPU on features) | ≈ 5–10 | ≈ $20–50 |
| Stage 1, 3 epochs | 15–30 | |
| Stage 2, one pass at ≈ 2.5× per step | 12–25 | |
| smoothing, hazard, structural dropout overhead (×1.2) and evaluation (×1.25) | | |
| **One full run** | **≈ 60–120** | **≈ $250–700 (E2); CC2's planning figure $300–1,000** |
| G1–G4 at 10 % data | ≈ 15–40 | ≈ $50–150 |
| Sweep: 6 runs at 10 % (temperament boxes, juvenile coupling band, α_min) | ≈ 40–100 | ≈ $150–400 |
| **Programme** (stage 0 + G-tests + sweep + 2 full runs) | | **≈ $1.1–3.4 k** |

Without the fused kernel, multiply GPU time by 3–5. Solves in fp32 in training; the held-stress projection checked in fp64 on 1 % of steps. Memory ≈ 16 MB per 80-step chunk per sample; a batch of 1,024 fits in 80 GB.

---

## 8. Inference on the M1 Pro (estimates; to be measured)

- **Parameters** ≈ 19 M (≈ 76 MB fp32). Live state < 2 MB; mode caches ≈ 1.6 MB; episodic store (per-utterance loads, held-stress summaries, verbatim text) up to ≈ 200 MB.
- **Per tick at 15 Hz:** ≈ 70–90 MFLOP forward plus ≈ 40 MFLOP for the online adjoint ≈ 2 GFLOP/s. Member loops (6,400 members, 1,024 nodes, d = 6; working set ≈ 0.3 MB, in L2) as one native NEON kernel per matvec on the performance cores, ≈ 0.05–0.15 ms per matvec; readouts and encoders under MLX. **Estimate 8–25 ms per tick** (budget 66.7 ms). Draft scoring adds 4 PCG solves (< 4 ms) when drafts arrive.
- **Exactness live:** slack decisions and the held-stress projection in fp64 (CD2).
- **Jitter guard:** PCG capped at 40 iterations; a capped solve falls back to the previous equilibrium plus the inertial step, logged.
- **Memory:** < 0.6 GB by day; nightly consolidation (≈ 10⁵ replay steps with gradients, Seamless rehearsal) at ≈ 1–1.5 GB for 15–45 minutes.
- **Must be measured:** NEON matvec time on the real layout; PCG iteration counts and jitter under the whole stack; mode tracking at 15 Hz; the fp64 projection's time; the nightly run time.

---

## 9. Evaluation (information for after a choice)

### 9.1 Published floors, as published

VAP turn-shift and backchannel metrics (vap-turn-taking.md) with the hazard combined with VAP; Full-Duplex-Bench v1/v1.5 (full-duplex-bench.md); listener-response FD and partner-conditioned FD on held-out people, and the shuffled-partner test.

### 9.2 Learning by living

GEM ACC/BWT/FWT (lopez-paz-ranzato-2017-gem-metrics.md) with sessions as tasks in sequence; continual evaluation with min-ACC and windowed forgetting WF¹⁰/WF¹⁰⁰ (de-lange-2023-stability-gap.md), per tick and per night (growth commits included); long-horizon sequences from Seamless (same pair in order; improvised repeated partners): later interactions predicted better than in shuffled order, coupling specialising to the pair; M6's harness with o_t in the n_t slot.

### 9.3 Ablation predictions (written before building)

| Ablation | Predicted change |
|---|---|
| no held stress (drives and creep restricted to compatible parts) | response gain no longer depends on history beyond shape (G1's ΔR² → 0); composure and its price vanish; G3's effect vanishes |
| readouts allowed to read tensions | held stress used directly; P1-based tests lose meaning; G1's no-held ablation loses less (held becomes a channel) |
| no struts (P1-like) | no snaps; laugh onsets lose the λ_min precursor; expression shifts gradual; capacity s fixed |
| no geometric stiffness | needs stop changing what moves her; coupling a fixed gain; mechanism gains independent of prestress |
| cables two-sided | exact zero fails (measurable pull at satiation); numbness and capacity loss disappear |
| uniform inertia (massive keel) | per-tick reach falls (G4 fails); words reach the face only over many ticks |
| reciprocal coupling (C4) | intake rises with her deficit at fixed his-signal (the meter reads high when hungry); measurable |
| no per-person bundles | a friend's warmth ends "missing him"; grief and loneliness indistinguishable |
| median-centred intake (C4) | warm and cold long-term partners feed alike; cooling invisible |
| no clock / expectation tendons | no build-up before six, no lateness response |
| adult deployment (no juvenile) | κ_dev starts near 1; his absence does not make her labile at the start |
| no nightly de-tensioning | held stress accumulates over days; forgetting and drift rise |
| T_sel high (alexithymia) | face and timing still state-driven; draft choice state-blind |
| no load sharing (support stiffness not gated into P_hold) | trusted presence no longer lowers rest cost |

---

## 10. Item 10: what it cannot express, and what is open

### 10.1 What it cannot express (as far as seen)

- **Anything not carried as force:** purely informational states (knowing a fact about him without tension or shape) live only in the episodic store and Claude's transcript.
- **Reciprocity inside her frame:** member forces are reciprocal; one-way effects exist only as drives (inputs → rest lengths), step order, and the one-way coupling.
- **Fine sequence and syntax:** words are phrase-level loads and drives.
- **A valence axis:** none by construction; whether one emerges (template projections, release vs build-up) is empirical.
- **New kinds of need:** five need families are fixed; per-person bundles are new instances, not new needs.
- **Triads and group settings:** coupling is per present person; two present people would need two supports and a rule for sharing her coupling region (not designed).
- **Touch and interoception beyond the motor body** (CD1 X6).
- **Rapid hysteresis-free mood swings** only as fast load changes.
- **Habituation of being answered:** the same warmth feeds the same whether expected or not (a homeostatic choice, as in D4).

### 10.2 Open parts, each with its go/no-go

1. **Held stress learns anything** → G0 (model-free) and G1 (model), rules in §2.4.
2. **Reading his held stress from his dynamics** → G0b; fallback: amplitude-and-context reading via the amortised encoder and teacher.
3. **Snaps where people have them** → G2; fallback: no precursor claim.
4. **Composure lowers his influence** → G3; if it fails with G1 passing, the gain claim is withdrawn.
5. **Per-tick reach** → G4.
6. **Form-finding initialisation and the s/μ balance** at n = 1,024, d = 6 (eigen form-finding of a random graph with innate kinds) → check before stage 1: the form must have s − μ within ±50 of the Maxwell count, ≥ 30 mechanisms stiffened by prestress (Rayleigh quotient > 0 on each), and λ_min > 0; otherwise re-draw the graph.
7. **The juvenile frame works** → after stage 1, a juvenile-masked frame's event-locked loss is within 10 % of the adult's with a present partner and its λ_min without supports is ≥ 2× lower than with them; otherwise the dormancy fraction is halved.
8. **Need tendons trained on Seamless have weak signal** (30–60 min sessions) → shuffle test on inferred initial deficits; if they act as session codes (shuffling them loses < 1 % relative), the need constants stay at their innate box centres and are set by living.
9. **Kernel engineering** (fused member gather/scatter + PCG for training; NEON for the M1) → the cost figures depend on it; without it × 3–5 GPU time.
10. **Nightly growth rule** (grow where reaction persists) → quarantine makes it safe; whether it helps is measured by windowed forgetting with growth on vs off over 30 simulated nights in stage 2.
11. **Words as phrase loads** for "a mood about something" → steering test (§2.3 item 4) on word-key regions.
12. **The six templates** as warmth → per-template ablation on the long-horizon tests; the caveat stays.
13. **Liveness speed** in real conversations → measured in the first week in shadow mode (computed, not used), with the per-person prior.
14. **Costs** are FLOP estimates; nothing measured.

### 10.3 Switches for report 24 §7 (not decided here)

| §7 | Switch | What each setting does |
|---|---|---|
| (a) laughed with at its own joke | s_ans ∈ [0, 1]: the fraction of his *identified answers* to her acts (cross-channel or turn-level responses, lags beyond the echo window) that **count** as bond intake; s_ans = 0 none count; s_ans = 1 all count at full weight. Echoes (same channel, within the echo window, here 1.5 s) never count; there is no separate echo switch except as an ablation | 0: only his warmth she did not identifiably cause feeds; 0.5: identified answers feed at half weight; 1: they feed at full weight. The rate identity caps long-run intake in every setting |
| (b) liveness | L_t ∈ {1 (none), floor f_L, strict} | none: any detected presence feeds and shares her load; floor: replays feed and share at f_L; strict: only an SPRT-live partner (per-person prior for a known partner) |
| (c) one relationship changing her with everyone | κ_keel ∈ {0, slow-hardening, free} for nightly absorption into keel t̄ and for the coupling template | 0: relationships change only their coupling and load paths; slow-hardening: a rate falling with relationship age; free: no limit. "Undo last night" restores the previous snapshot |
| (d) strangers' warmth | f_j for unknown people ∈ [0, 1] | 0: strangers feed nothing (company still unfed by them); f₀ > 0: a floor |
| (e) what hurt does | {0, leak, held, held+cap, deactivate, hyperactivate}, all on negative evidence only | as §4.4; leak raises the long-run ceiling (stated); held is located on his members and released through him |
| (f) anticipating lack while sated | {off, on, on-multi} | off: expectation tendons follow present D (exactly slack when sated); on: they follow the predicted D at his expected arrival; on-multi: plus 1 h, 6 h, 24 h bundles |
| (g) complementing relationships | {templates only (default), coordination too} | default: his non-template answers do not feed; option: per person, his answers followed within 8 s by a fall of her own E_s near his coupling members may join as a seventh template for him, tethered and capped (learned from her own body relaxing, not from his expressions as a target) |
| (h) deployed temperament | t̄, stiffness pattern, creep-time scale, need constants, T_sel ∈ {population mean, a chosen participant's, a fresh draw} | where and how much she holds, how soft she is, how long things last, how hungry, how much state reaches words |
| (i) budget | §7.5: ≈ $250–700 per run (CC2: $300–1,000); programme ≈ $1.1–3.4 k | |
| (j) fallback | E2-f1 (held stress as innate-form mechanism, claims downgraded), then the strut-free frame, then a GRU of the same size | the order among designs is the operator's |
| (k) deletion | re-derive ∈ {off, on} | on: restore the snapshot before the deleted episode and re-run the nightly consolidations without it; learned weights from it are removed with it |
| (dev, not in §7) | {adult, juvenile} | juvenile: §1.7 |
| (sp, not in §7) | {off, deactivate, hyperactivate} | §4.7 |
| (anchor, not in §7) | his rest anchor {not-engaged, refreshed (default); frozen first sessions} | §4.3 |
| (projection, not in §7) | H̃ {off (default), on for analysis and L_partner} | never used for intake |
| (own feedback, not in §7) | commanded or masked face for her own sensors | §6.1 |

### 10.4 The round-C and round-D shared findings

| Finding | E2 |
|---|---|
| trusted presence lowering other costs (CC1) | load sharing through live supports lowers P_hold and rest cost (§4.6) |
| set-point shift as a switch (CC1, CC5) | switch sp (§4.7) |
| warmth from his rest, scaled by his range, rest re-estimated slowly (CC5, CD1) | §4.3 |
| per-person bond component (CC5) | §4.2 |
| juvenile start (CC5) | §1.7 |
| affective regions by CD1's five-part protocol | §2.3 |
| regions may be turn phases (CC1) | turn/VAP as known inputs, visemes removed, phase-matched within person and session (§2.1, §2.3) |
| hurt only on negative evidence (CD1) | §4.4 |
| §7(f) a real switch | §4.5, §10.3 |
| §7(e) "leak" raises the long-run ceiling | stated in §4.4 and §10.3 |
| §7(e) "rejection raises capacity" offered | held+cap and hyperactivate (§4.4) |
| §7(g) a real switch | §10.3 |
| one s_ans convention | §4.3, §10.3, exactly as the brief states |
| max_tokens from state | none; fixed (§6.4) |
| fixed prompt text listed for approval | §6.5 |
| one shared video extraction; every logged event; fp64 | §7.1, §3.4, §8 |
| bond constants are mice's | swept temperament, assumption stated (§4.6) |
| warmth as an innate display set | caveat stated (§4.3) |
| liveness numbers are targets | shadow-mode measurement in the first week (§10.2 item 13) |

---

## 11. Grafts taken, and why each earns its place

| Graft (from) | Where | What it adds that E2 could not do without |
|---|---|---|
| Support coupling via a privileged one-way path (C8/critic-C11 shadow path, made structural) | §3.1 | need-free intake exactly, and one-way influence, in one move |
| Own reader over all Seamless video (C8, A7 stage 0; CD2 shared) | §7.1 | the live sensor exists in training; 2.5× more data than the face-code subsets |
| Privileged teacher (C8, from A3) | §3.3 | trains the reading of his held stress where dynamics alone are weak |
| Share-of-relief attachment and person-specific setpoint (C10) | §4.2 | grief distinct from loneliness; ungrafting |
| Clock-keyed anticipation (C10) | §4.5 | "he usually calls at six"; lateness |
| Instrument with perceptible treatments (A6; D4's floor-test idea; D1's normalised evidence) | §3.4 | identifies echo vs answer for §7(a); liveness without probe-size drift |
| Evolution strategies for nightly constants (CD2 on D3) | §5.2 | trains constants that gradients over simulated nights cannot reach well |
| Attentive, soothing template (CD1 on D2) | §4.3 | comfort without a smile counts as warmth |

Declined: C3's braid transport, C2's interference memory, C5's healing law (D4 already pairs it with held stress; E2's creep spectrum covers durations without a second law).

---

## 12. Checks run (scratch, numpy/scipy, outside the repository)

1. **C4's cross-braced square** (rank 5, one self-stress): held tension 0.0125 on every cable and −0.0177 on both struts after shortening one cable by 0.1; 0.0875 into shape; A δt = 3 × 10⁻¹⁷. **Confirmed.**
2. **C4's von Mises arch:** F* = 0.00995 at apex 0.171; snap target −0.349; unloaded −0.30. **Confirmed.**
3. **C4's taut-cable example** (transverse stiffness 2t/L, L = 1): 0.10, 0.025, 0.005 at t = 0.05, 0.2, 1. **Confirmed by arithmetic.** C4's matvec cost 0.33 MFLOP and Maxwell count 277: **confirmed.**
4. **P1, exact silence under load:** three random 3-D frames (24 nodes, 129 members, 63 self-stresses), loads and sensors: residual after a held actuation ≤ 2.4 × 10⁻¹⁵; re-solve moves nodes ≤ 2.8 × 10⁻¹⁵; when a cable slackens the property fails (residual 10⁻³–10⁻²), as the stated condition says.
5. **P2, three-way split:** |A s_held| = 1.7 × 10⁻¹⁶; displacement from the held part with sensors 5 × 10⁻¹⁶.
6. **Compliance vs Euclidean projection:** energy parts sum to the total to 10⁻¹⁷ (compliance) vs −1.0 % (C4's Euclidean). **C4's projection corrected.**
7. **P3, prism:** material stiffness along the mechanism 6 × 10⁻¹⁶; gain × prestress 0.79–0.84 over a 20× range of prestress; in stiff redundant frames the gain effect is −1.2 % to +0.4 %.
8. **Development, prism with supports:** κ_dev 0.18 → 0.46 → 0.69 → 0.95; λ_min alone vs with him 0.0013 vs 0.0072 (juvenile), 0.074 vs 0.081 (adult).
9. **Tendon salience, prism:** a taut tendon changes gains by −5.7 % (mechanism), −1.1 % (second mode), 0 % (stiffest).
10. **P9, inertia and reach:** 300-node frame; far share 0.93–0.95 quasi-static; 0.073 / 0.002 / 0.000 with uniform M/h² = 0.1 / 1 / 10; 0.63–0.64 with a massless keel and massive body region. **CC2's O4b confirmed for C4; repaired.**
11. **Randomised smoothing for snaps:** pathwise gradient 0, smoothed +4 to +40 near the snap threshold.
12. **Reading stiffness from fluctuations** (simulated face channel, 1 Hz, ζ = 0.4, hidden log-stiffness sd 0.3–0.6): frequency estimate vs true stiffness 0.64–0.79 with no tracker noise, 0.15–0.44 with tracker noise 0.5–2× natural (4–32 s windows, modified Yule–Walker); amplitude 0.74–0.86 (drive-confounded in real faces); per-event gain ΔR² 0.000–0.059, oracle 0.010–0.081. **C4's "4 s AR(2)" claim corrected; G0's bar set from it.**
