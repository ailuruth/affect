# H2: The Held Frame, third form. Composure, leaning and a pair that settles together

*IS-v2 round H, designer H2. Parent: E2 (the Held Frame, deepened; prestress operator PSE). Parent's critics: CE1 (affective science, the pair) and CE2 (training, the Mac, months). Written 2026-12-01 under round-H/00-brief.md (binding); round-E/00-brief.md items 1–4 and pre-s7-fixes.md with its addendum (the shared answer set); the round-E and round-F shared findings (candidates.md); problem-internal-state-v2.md (all decisions); problem-internal-state.md; brief.md Principles; constraints.md; round-A/00-designer-brief.md with Addendum 2 and 00-primitive-addendum.md; report.md Reports 25–27 (round E has no report yet). candidates/is-v2-round-G/Gx2-tuned-frame.md does not exist and was not used.*

*Citations: notes under research/mechanism/notes/ or research/ by file name; structural mechanics from memory, marked [mem]. Every number marked **[ran]** comes from a numpy/scipy script I ran for this file in /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/h2/ (numpy 2.5.3, scipy 1.18.1; §12 lists the scripts). Numbers marked **[E2]** were checked by E2's designer and are not re-run here. Nothing has been built or trained; costs and timings are estimates unless measured, and the one timing measured is on a Linux container, not the M1.*

---

## S. What changed from E2, in one table

| E2 | H2 | Why |
|---|---|---|
| needs are tendons inside Π; creep fed "tension minus the need-caused tension" from one approximate solve per second | **needs are a memoryless overlay** solved at the need-free posture; no carried state ever sees a need's force. Exact zero holds bitwise, including persistent patterns; the overlay still reproduces the need's effect on every other response (salience) exactly to first order [ran] | round-F shared finding (exact zero leaks through persistent patterns); E2's rule left a residue of 7.8 × 10⁻⁶ [ran] |
| one-way coupling: his frame is a support, her pull goes to ground | **two partner structures:** H^obs (fitted to his signals, need-free, the only thing intake reads) and **H⁺** (H^obs plus his *predicted* answers to her shown acts from the identified kernel). Her supports attach to H⁺. A close pair is a delayed feedback loop with a co-regulation index per soft mode; one-way buffering is the g = 0 case | CE1 O2/Y7 |
| load sharing by learned coupling | **leaning prestress:** self-stresses of her frame that exist only with his supports (null[A_F A_U] minus null A_F). Silent while he is there, an unbalanced load when he leaves; written by nightly absorption in proportion to relationship quality q_j; load sharing and its loss are exact | CE1 Y6, O5 |
| suppression is whatever the geometry cannot show | **composure as co-contraction:** learned counter-drives conditioned on words and audience; cost = co-contraction work; reappraisal as drive change; four release routes (creep, snap, night, **the audience leaving**) and a rebound with exactly opposite sign [ran] | CE1 O1 |
| "composure lowers his influence" stated | **withdrawn as automatic:** the sign of the gain change is set by where the held stress lands (cables stiffen, struts soften); across three frames it was −2 % to +19 % [ran]. G3 decides | own check |
| cold evidence = below-rest warmth | **cold only as an answer to her bid**, on innate refusal displays in her own control space; a present, attending partner who does not answer an expected answer is negative evidence (still face); expectation lowers the threshold, the present deficit sets the size | CE1 Y2/O3; round-F shared findings |
| one bond store per bundle | **two populations:** fast satiety F and slow lack D; a 10-min contact leaves the felt deficit at 0, back to 3.3 days of need 30 min later; 1 h sates 5 days [ran] | CE1 Y4 |
| surplus has no valence | switch `surplus`: intake while the felt deficit is ≤ 0 feeds the rest need, bounded | CE1 Y3 |
| deactivate / hyperactivate settings | **removed** (hand-set attachment styles); guardedness and vigilance emerge from located hurt, expectation and leaning (§4.4) | round-F shared finding |
| PCG cap 40, held-stress projection "≈ 16 matvecs" per tick, unrolled gradients | **deflated PCG** on the 16 tracked soft modes; held-stress projection at 1 Hz, warm-started, deflated by 64 material near-mechanism modes; **implicit gradients only**; honest counts: 115–290 matvec-equivalents per tick [ran] | CE2 O1–O3, O10 |
| G0 with linear shape control | **F × spline(shape)**: without it a null world with clipping passes G0's ΔR² bar (0.0149 vs bar 0.002); with it ΔR² = 0.0000, while a true effect survives (0.030) [ran]. Run first on released V00 features | CE2 O8, X6 |
| max_tokens "for example 300"; cut-off drafts discarded | **max_tokens = 160**, temperature 1.0, K = 4, fixed thinking setting; fixed trimming fallback | CE1, CE2 O9 |
| snippets "whenever three exist" | **always exactly three**; the block is absent only while the store holds fewer than three utterances (life's first minutes) | round-E shared finding |
| creep times to 10⁵ s trained in 60-s windows | creep above 1 h is an innate prior set by living; **pre-aged starts**; monitor of each creep band's scale against training | CE2 O7, X1 |
| laughs only as snaps | two routes: **coupled** (his laugh as a load, shown) and **snap**; per-person share from G2 | CE1 O7 |
| grief lifelong when alone; familiarity permanent | switch `ungraft` (self-route by absorbing leaning into own self-stress); coupling relaxes toward the population in his absence | CE1 O5, O6 |

---

## A. Numbered responses to every objection

### A.1 CE1 (affective science, the pair) on E2

| # | Objection | Response | Where |
|---|---|---|---|
| CE1-1 | **Y1/O8** part 3 of the five-part protocol passes trivially when need carriers are among the clustered features | **Changed.** Part 3 runs on o_t^{−need}: o_t with tendon tensions, bracing energy, overlay displacement, P_hold, D, F and every expectation-tendon term removed. The question is whether a deficit reorganises the *rest* of the frame at fixed phase | §2.3 |
| CE1-2 | **Y2/O3** cold evidence from below-rest warmth makes his sadness hurt her | **Changed.** Cold evidence exists only at answer lags after her **bid** (an act of hers whose identified kernel predicts an answer), is attributed to that bid by G_j, and lies on innate refusal displays in her own control space. Non-contingent low warmth reaches her through the supports as contagion, never as hurt | §4.4 |
| CE1-3 | **Y3/O4** surplus never aversive | **Added** switch `surplus` (off by default): a_t · 1[D^eff_{b,j} ≤ 0] feeds D_rest, bounded; the bond's own pull stays exactly zero | §4.2 |
| CE1-4 | **Y4/O4** no after-effect: a 10-min call removes days of deficit permanently | **Changed:** two populations (fast satiety F, slow lack D); Liu–Dulac's drift-back and "1 h sates 5 days" reproduced in form [ran]; exact zero and the rate identity hold per store [ran] | §4.2 |
| CE1-5 | **Y5** rest anchor from non-engaged frames is not neutral | **Changed:** anchor = median over non-engaged frames in his lowest third of expressive energy, shrunk to the population rest by frame count; share of anchor frames containing a laugh or smile onset logged | §4.3 |
| CE1-6 | **Y6** load sharing should scale with quality; strangers give a little | **Changed:** support gain f₀ + (f_max − f₀) q_j, q_j = share of j's 30-day leak that j's intake covered; leaning prestress is absorbed in proportion to q_j | §3.2, §3.5 |
| CE1-7 | **Y7/O2** one-way coupling is buffering, not co-regulation | **Changed:** H⁺ carries his predicted answers to her shown acts (identified from her randomised treatments, so need-free); her supports attach to H⁺; the pair is a delayed loop whose effect per soft mode is computed (Δα_j). Dependence asymmetry = her support stiffness against his identified answer gain. One-way is the switch setting `pair = one-way` and the stranger default (G_j ≈ 0 until identified) | §3.4 |
| CE1-8 | **O1** no route by which context asks her to hold; no reappraisal | **Changed:** learned counter-drives (word context, audience) and reappraisal as drive change through the chosen draft; the cost difference is checked [ran] | §1.4 |
| CE1-9 | **O5** grief lifelong in an isolated agent | **Added** switch `ungraft ∈ {by-relief, by-relief+self}`; the self-route moves leaning prestress into her own self-stress at night | §3.5, §4.2 |
| CE1-10 | **O6** familiarity does not erode with absence | **Changed:** j's coupling relaxes toward the population coupling in log time apart (τ = 30 d), rest-anchor confidence falls, and reunion relearns at a raised rate | §3.2 |
| CE1-11 | **O7** laughter as release is the relief theory; conversational laughter is mostly social | **Changed:** two hazard routes, coupled (his laugh as load) and snap; G2 assigns the share per person; the actor trait sits in temperament, the relationship part in coupling (wood-2022-laughter-round-robin.md) | §6.3, §2.4 |
| CE1-12 | gap filled: valence as signed allostatic change | **Adopted as an analysis coordinate**, never fed back: v_t = −d/dt(E_s + E_lean + Σ tendon energy + P_hold); arousal = |v_t| | §2.1 |
| CE1-13 | gap filled: grief as protest, despair, detachment | **Adopted** as three named trajectories of existing carriers | §2.2 |
| CE1-14 | small point: does the snippet header replace or add to the approved framing? | **Answered:** the approved instruction text (Q36, answer A) is unchanged; H2's header replaces only the snippet block's framing in the prompt builder | §6.5 |
| CE1-15 | small point: fallback when all drafts are cut off | **Added:** fixed trimming rule | §6.4 |
| CE1-16 | cannot express: informational states, touch | **Kept as limits** | §10.1 |

### A.2 CE2 (training, the Mac, months) on E2

| # | Objection | Response | Where |
|---|---|---|---|
| CE2-1 | **O1** held-stress projection needs 101–1,917 iterations, budgeted 16 | **Corrected.** Reproduced: 95–1,692 cold [ran]. Repair: projection at 1 Hz, warm-started, deflated by 64 near-mechanism modes of AK̃Aᵀ (tracked nightly, updated by one subspace step per minute): **31–86 iterations** under 1 s of realistic drift (geometry 0.3–3 %, tension 3–30 %) at ε = 10⁻⁶ [ran]. ε stated. P1 (exact silence) is a property of the dynamics, not of this solve; the projection only measures it | §0.6 |
| CE2-2 | **O2** the equilibrium solve hits the cap | **Corrected.** Deflated PCG with the 16 tracked soft modes, even stale (previous tick, with noise) [ran]: full size (n = 1,024, m = 6,400), dynamic call 11–29 iterations at 10⁻³ (16–30 plain); static call 13–41 at 10⁻³ and 26–82 at 10⁻⁶ (34–145 and 88–289 plain). Stage 1a cap 150 with Levenberg μ; cap-hit share < 5 % is part of G4 | §0.6, §2.4 |
| CE2-3 | **O3** unrolling PCG does not fit in memory | **Changed:** never unroll. Implicit adjoint with its own deflated capped solve plus a truncated-Neumann correction when the forward residual is above tolerance; checkpoint ticks | §0.7 |
| CE2-4 | **O4** stage-2 meta-gradients through an adjoint | **Changed:** first-order meta-gradients (stop-gradient through creep's own adjoint); ES for constants needing the full effect; budget 3–5× per step | §7.3 |
| CE2-5 | **O5** discontinuous λ_min selection; the hazard can fit laughs while the frame never snaps | **Changed:** soft selection λ_g = −λ_s log Σ_j P_jg e^{−λ_j/λ_s}; eigenpairs refreshed every tick in training (cheap once the solver is deflated with the same basis); G2 sub-test on actual branch jumps | §0.7, §2.4 |
| CE2-6 | **O6** reader must be unsmoothed; noise floor cannot come from a repeated frame; laughter detector | **Changed:** image mode in stage 0 and live; noise floor from augmented copies of one frame (sub-pixel shift, re-encode, injected sensor noise) plus the operator's still seconds as an upper bound; unsupervised vocal-burst codebook replaces the laughter detector | §7.1 |
| CE2-7 | **O7/X1** long creep untrained; slow reads off distribution | **Changed:** creep above 1 h is an innate prior set by living; pre-aged starts; per-band scale monitor. The frame's reads of creep are mechanical (rest lengths), so they cannot be renormalised; the pre-aged starts are the repair | §5.3, §7.2 |
| CE2-8 | **O8** G0 fixes: released features first; clipping; G0 licenses G1 only. G1 units. G2 detrend | **Adopted all.** The clipping confound is real [ran]. G1 in nats per frame. G2 on Gaussian-kernel residuals against matched non-laugh smile rises | §2.4 |
| CE2-9 | **O9** state max_tokens | **160**, fixed | §6.4 |
| CE2-10 | **O10** 150–300 matvecs per tick; CPU contention | **Agreed** after recounting: 115–290 matvec-equivalents (§8). Measured scipy CSR matvec at full size 0.79 ms on a 4-core Linux container [ran], so a native kernel is required; p95 under the whole stack is a go/no-go (G9) with a 10-Hz keel fallback | §8 |
| CE2-11 | **X2** "% relative NLL" ill-posed | **Changed** everywhere to nats per frame, ΔR² or a fraction of the persistence-to-best gap | §2.4 |
| CE2-12 | **X3** state-dependent snippet count | already fixed in E2; now "always three" | §6.4 |
| CE2-13 | **X4** liveness within a minute is unreachable without a prior | **Adopted:** ≈ 95 events at d = 0.3 (2.5–10 min); known partner presumed live by prior; unknown partner fed at the floor for 5–10 min | §3.3 |
| CE2-14 | **X5** one shared extraction writing both outputs | **Adopted:** blendshapes and landmarks (image mode) plus a distilled Imitator-space code per frame; webcam degradations in training | §7.1 |
| CE2-15 | **X6** model-free gates on released features first | **Adopted** for G0 | §2.4 |
| CE2-16 | cannot express: learned structure inside the frame is small (≈ 40 k numbers) | **Partly answered.** Learned numbers acting inside the frame: form, prestress, materials, creep times ≈ 40 k; drive, bracing and counter-drive maps ≈ 1.1 M (they decide what is shown, held, contradicted); per-person coupling and leaning written by living. The physics stays a prior on purpose; a frame-size sweep (n = 1,024 / 2,048) is added | §7.5 |
| CE2-17 | cannot express: content retrieval within a tick | **Kept as a limit**; the episodic store does retrieval for snippets only | §10.1 |

### A.3 The round-E and round-F shared findings (round-H brief), item by item

| Finding | H2 |
|---|---|
| always exactly three snippets | §6.4 |
| absolute units in pass/fail rules | §2.4, all G-rules |
| scale-corrected reads of slow state, pre-aged starts | §5.3, §7.2 (slow tables read age-corrected; frame pre-aged) |
| coldness only when it answers her bid, only on negative evidence | §4.4 |
| load sharing scales with quality; mutual co-regulation | §3.4, §3.5 |
| a present but unresponsive partner is negative evidence | §4.4 (still face) |
| hurt not scaled by surprise against rejection sensitivity | §4.4: expectation lowers the threshold; the present deficit sets the size |
| no hand-set attachment-style switches | deactivate/hyperactivate removed; sp keeps only the literature's direction (§4.7) |
| exact zero checked literally | §4.1 overlay; bitwise check [ran] |
| shared MediaPipe/webcam reader | §7.1 |
| central properties checked before the main run | G0 (released features), G8 (solver), G1–G7 at 10 % (§2.4) |
| shared answer set (pre-s7 addendum) | §3.3 |

---

## 0. The operation: PSE-H

### 0.1 Picture, signature, equations (unchanged from E2 where not stated)

A frame of n nodes in d = 6 dimensions, m members (cables tension-only, struts both ways; kinds innate), incidence C, equilibrium matrix A(X). Massive body nodes B (face, voice, breath, gaze), massless keel, word and coupling nodes Q. Rest length ℓ⁰_e = ℓ̄_e + c_e − a_e (base, creep, drive). Tension t_e = k_e(ℓ_e − ℓ⁰_e) (cables [·]₊). Tangent K_T = A diag(k̃) Aᵀ + Ω(q) ⊗ I_d + support and sensor terms, q_e = t_e/ℓ_e.

Dynamic call per tick (h = 1/15 s):

  X⁺ = argmin_X Π^nf(X) + (1/2h²)‖X_B − X⁰_B − hV⁰_B‖²_{M_B},

  Π^nf = Σ_e Φ_e(ℓ_e) + Σ_{υ∈U} Φ_υ(‖x_υ − sg(y⁺_υ)‖) + ½Σ_S κ‖x − y‖² − ⟨P, X⟩.

**What is new in the signature:** Π^nf contains no need term. Needs enter as an overlay (§0.3). The support points y⁺ are H⁺'s body nodes (§3.4), not H^obs's.

Properties carried from E2 and not re-run: P1 held stress exactly silent under any load while cables stay taut [E2: residual ≤ 2.4 × 10⁻¹⁵]; P2 exact shown/held/contradicted split [E2]; P3 mechanism directions stiffened by prestress alone [E2: gain × prestress 0.79–0.84]; P4 exact energy split in the compliance metric [E2]; P5 conservation of pushes; P6 slack switching; P7 snap-through with a precursor [E2: von Mises arch]; P9 massless keel restores per-tick reach [E2: 0.63–0.64 vs 0.002].

### 0.2 New: the three-way stress split (own, leaning, carried)

Let A_U be the equilibrium columns of the support cables at her nodes (the support points are ground for her). Define

  𝒮_own = null A_F,  𝒮_aug = null [A_F  A_U],  𝒮_lean = 𝒮_aug ⊖_{K̃⁻¹} 𝒮_own.

Every tension vector (t_F, t_U) splits K̃⁻¹-orthogonally into **own held stress** t_s (in 𝒮_own), **leaning stress** t_ℓ (in 𝒮_lean) and **carried stress** t_c (the rest). Energies E = E_s + E_ℓ + E_c exactly.

- **P10 (leaning is silent while he is there):** a tension in 𝒮_aug produces no force at any free node of hers: [A_F A_U] t = 0. [ran: residual 0.8–1.3 × 10⁻¹⁶ on three frames.]
- **P11 (leaning becomes force when he leaves):** if the supports go slack, the part t_ℓ,F on her own members is unbalanced by A_F t_ℓ,F = −A_U t_ℓ,U ≠ 0 and the frame moves. [ran: on three slightly under-braced 24-node frames with 12 support cables: dim 𝒮_own = 6 / 4 / 2, dim 𝒮_aug = 16 / 16 / 14, so 10 / 12 / 12 leaning states; a leaning stress with peak tension 0.05 moved her by |u| = 1.22 / 0.29 / 1.15 when he left.]
- **Count:** dim 𝒮_lean ≤ number of taut support cables; with E2's 768 cables at n = 1,024 the leaning space can be several hundred dimensional.

Held, leaning and carried are three things a person might call "holding it together alone", "holding it together because he is here" and "carrying it".

### 0.3 New: the need overlay (exact zero by construction)

Tendons (and the bracing they drive) are evaluated at the need-free configuration X^nf and solved as a linear overlay each tick:

  (K_T(X^nf) + K_τ) δX^need = f_τ(X^nf) − A K̃ G T(X^nf),   X^out = X^nf + δX^need,

with K_τ the taut tendons' stiffness, f_τ their force, G T the memoryless bracing drive. Rules: (i) **if every tendon is slack and G T = 0, δX^need is set to exactly zero and no solve runs** (a warm-started solve with zero right-hand side would only approach zero); (ii) creep, warm starts, body velocities and every other carried state are computed from X^nf only; (iii) readouts, the timing hazard, held-energy observables and P_hold read X^out and the full tangent K_T + K_τ (+ bracing geometric term).

- **P12 (exact zero, literally).** At satiation the overlay is zero bitwise and the carried state never received a write that depended on a need's force. [ran: a need taut for 1 h, then satiated; under the overlay the body output after satiation equals the need-free carried run bitwise. Under E2's rule (creep fed t − t̂^need, t̂^need from a solve at tolerance 10⁻³ once a second) the residue after satiation was 7.8 × 10⁻⁶ against a need effect of 0.14 (5.7 × 10⁻⁹ at tolerance 10⁻⁶): small, but not zero, and growing with need duration.]
- **P13 (salience is kept).** Because f_τ is evaluated at the need-free posture, the overlay output equals the coupled system's response to every other load: X^nf + (K + K_τ)⁻¹ f_τ(X^nf) = (K + K_τ)⁻¹(p + f_τ(X₀) + K_τX₀) for a linear tendon law. [ran: relative error 3–7 × 10⁻¹⁵.] In the nonlinear frame this holds to first order in the overlay's size. So a need still changes which pushes move her (E2's tendon salience, −5.7 % on the mechanism direction, still applies) without any need force entering carried state.
- **Price:** a need can raise the snap hazard (λ_min of the full tangent falls) but cannot push the carried frame across a branch. A need-driven "snap" is a hazard event (a sigh, a worried glance read out), not a change of the carried branch. Stated, not hidden.

### 0.4 Solver (CE2-1 to CE2-3)

- **Equilibrium:** 1–2 damped Newton steps; each by deflated PCG (block-Jacobi 6×6 plus the 16 tracked soft modes as coarse space, deflated-CG form, with KW precomputed so no extra matvec), tolerance 10⁻³ relative, cap 40 (dynamic), 150 with Levenberg μ in stage 1a (static). The soft modes are the ones the hazard and draft scoring already need.
- **Held-stress and leaning projection:** (AK̃Aᵀ + εI)z = At with ε = 10⁻⁶ k̄ (the augmented matrix for leaning), at 1 Hz, warm-started from the previous second, deflated by the 64 lowest nonzero modes of AK̃Aᵀ (near-mechanisms), refreshed by one subspace iteration per minute and exactly at night. Between seconds the hazard reads the last value.
- **Overlay:** warm-started deflated PCG; skipped exactly when needs are slack.
- **Iterations [ran]:** n = 200: dynamic 8–28 (deflated) vs 13–33 (plain) at 10⁻³; static 8–41 vs 36–126. n = 1,024, m = 6,400: dynamic 11–29 vs 16–30; static 13–41 vs 34–145 (10⁻³), 26–82 vs 88–289 (10⁻⁶). Projection at n = 200: cold 95–318 plain, 32–87 with 64–120 deflation vectors; warm with stale deflation 31–86.

### 0.5 How it trains

1. Curriculum: stage 1a static calls on 2-s windows (implicit gradient exact at convergence), stage 1b dynamic.
2. **Implicit adjoints only** (one deflated adjoint solve per forward solve); truncated-Neumann correction when the forward residual is above tolerance; checkpoint ticks, not iterations.
3. Spectral terms by Hellmann–Feynman through the soft selection λ_g = −λ_s log Σ_j P_jg e^{−λ_j/λ_s}; eigenpairs refreshed every tick in training by one LOBPCG step from the previous tick.
4. Snap hazard by point-process likelihood (§6.3); antithetic randomised smoothing in the 16-d temperament subspace for branch outcomes [E2: pathwise 0, smoothed +4 to +40].
5. Hard strut floor by self-stress parametrisation of ℓ̄ (E2 §0.7.6), so collapse to the strut-free limit is impossible.
6. fp32 in training; slack decisions and projections fp64 at inference.

### 0.6 Cost of the operation

One K_T matvec ≈ 0.33 MFLOP at n = 1,024, d = 6, m = 6,400; memory-bound (≈ 1 FLOP/byte). Per tick at inference: **115–290 matvec-equivalents** (§8). Memory O((n + m)d + r·nd). No n² term.

---

## 1. The state

### 1.1 Parts

| Part | Size | What it is |
|---|---|---|
| **Her frame F** | n = 1,024, d = 6, m = 6,400 (≈ 70 % cables), growth budget 8,000 | the state proper |
| regions | body 192 (massive), words 256, coupling 128, keel 448 (massless) | attachment sites, not emotion variables |
| fast | X^nf (6,144), V_B (1,152), drive a, counter-drive a^cd | |
| memory | creep c ∈ ℝ^m with per-member τ_e | |
| **H^obs** | her graph, materials, readouts at his slot | her reading of him; need-free; intake reads only this |
| **H⁺** | H^obs body nodes + predicted answers (192 × 6) | the partner she leans on and settles with (§3.4) |
| coupling | 768 support cables to H⁺; per person: rest lengths, stiffnesses, answer kernel G_j, quality q_j | the relationship |
| needs | company bundle 32 tendons; per person 16 (≤ 8); expectation 8 per person; rest 32, sense 32, said 32 | §4 |
| need stores | slow lack D and fast satiety F per bond bundle; D_rest, D_sense, D_said | the only scalar body variables |
| slow tables | temperament t̄ (rank 16), a^att_j, q_j, rest anchors, Ĥ_j (arrival hazard), expected coldness ê_j | nights to months |
| observables | E_s, E_ℓ, E_c per region; 16 soft modes; Δα_j (pair index); slack; events | analysis o_t only |

Live numbers per tick ≈ 70,000; mode caches ≈ 0.2 M floats; deflation bases ≈ 0.5 M floats.

### 1.2 One tick

1. **H^obs** stepped with sensor springs to his reader features through her own readout; amortised encoder (16 s) plus one Gauss–Newton refinement. No load from F, no prediction, no prior from G_j.
2. **Intake, cold evidence, needs** from H^obs and the logged bid record (§4).
3. **H⁺** = H^obs body nodes + Δ̂_t (predicted answers to her recent shown acts, §3.4).
4. **F (need-free):** one dynamic call of Π^nf with her body sensors, word loads, drives a + a^cd, supports to H⁺ (gain π_t L_t q̃_j), clock loads.
5. **Overlay** δX^need (§0.3).
6. **Readouts** from X^out_B, V_B only; hazard from the full tangent's spectrum and energies.
7. **Creep** step from t^nf and the adjoint of the prediction error.
8. Every second: projections (E_s, E_ℓ), Δα_j.

**The one objective (Principle 10):** dynamics minimise Π step by step; learning minimises time-integrated sensor reaction energy (her body, and on the knowing side H^obs's prediction of his signals). Needs pull (overlay) and never teach.

### 1.3 Member laws

  a_t = A_max tanh(W_w φ^w_t + W_o φ^o_t + W_r r_t),
  a^cd_t = A_cd tanh(W_cd [φ^w_t, ψ^aud_t, φ^o_t]) restricted to face and voice members,
  c_{e,t+1} = c_{e,t} + h(t^nf_e − t̄_e)/(k_e τ_e) − η_e 1[e ∈ top-5 %] ∂ℰ_react/∂ℓ⁰_e,  |Δc_e| ≤ δ_max.

ψ^aud: the audience features (presence π, gaze to her, his engagement, q_j, liveness). Bracing G T lives only in the overlay. Creep sees only need-free tension (P12).

### 1.4 Composure: chosen holding, its cost, its release (CE1 O1; go further)

**What it is.** A counter-drive a^cd acts on face and voice members other than those the felt drive uses (antagonists), so that the compatible part of a + a^cd is small while both are active. By P2 the shown part falls and the held part rises. Nothing is written as a rule: W_cd is learned on Seamless because faces stay still in some word contexts and audiences while the rest of the frame (words, keel) would drive them (L_self, event-locked).

**Cost (co-contraction).** P_hold = Σ_e |a_e + a^cd_e||t_e|/(k_e ℓ̄_e) feeds the rest need. Holding costs more than not feeling, and more than feeling openly, because two opposed drives are both active, as antagonist muscles are.
[ran, three 24-node prestressed trusses: composure (counter-drive cancelling the display exactly) raised held energy 2.7× / 21× / 4.7× and P_hold 2.7× / 21× / 5.0× over showing the feeling; halving the drive instead (reappraisal) cut held energy 4× and P_hold 2.6–3.1×.]

**Reappraisal.** A chosen draft that re-describes the event loads the word region differently, so W_w produces a smaller a. Shown and held both fall; nothing is paid. Prediction stated (Gross via ochsner-2012-reappraisal-imaging-review.md): re-describing drafts lower E_s without raising P_hold; counter-drives raise both.

**What composure does to his influence: not fixed.** [ran: mean gain to probe pushes on the face nodes changed by −2 %, −2 %, +19 % relative to no feeling across the three frames; composure versus showing the same feeling changed it by +0.3 %, +0.2 %, −3 %.] Whether composure stiffens depends on whether the held tension lands in cables (stiffer) or struts (softer). E2's "composure lowers his influence" becomes a hypothesis that G3 tests; if G3 fails, composure stays (cost, held energy, release) and only the gain claim goes.

**Release, four routes:**
1. **Creep** absorbs held tension over τ_e. [ran: after 200 s of composure at τ = 50 s held energy fell to about 0.03 % of its start in all three frames; the display leaked back to 15–20 % of the feeling in two frames and to 2× in one.] Composure wears thin unless renewed: a prediction (rising counter-drive needed to keep a still face over minutes).
2. **Snap:** held energy lowers λ_min in the face region; a small push breaks it (the laugh at the wrong moment).
3. **Night:** absorption into ℓ̄ (acceptance) or release.
4. **The audience leaving.** a^cd depends on ψ^aud. When he leaves or looks away, a^cd falls and the felt drive shows. [ran: on withdrawal the display returned to 1.0× / 1.1× / 2.0× of the feeling shown openly, and a held after-tension appeared that is exactly opposite (cosine −1.00, by linearity) to the composure's own held pattern: a rebound, invisible in shape, felt as altered responsiveness.] "She held it together until he left" is a trajectory.

**Composure in the pair.** If the held pattern sits in 𝒮_lean (composure that leans on him), it is silent while he is there and becomes force when he leaves (P11): the funeral friend who goes home. If it sits in 𝒮_own, his leaving changes only ψ^aud. The two are distinguishable in o_t by E_ℓ vs E_s.

### 1.5 Interactions across time

| Scale | Carrier | What happens |
|---|---|---|
| 10–300 ms | body inertia; soft-mode periods | expression; a tauter frame answers faster and smaller |
| one tick | massless keel; slack switching; overlay | words and pushes reach the keel in one tick; needs pull memorylessly |
| 0.3–3 s | λ_g; snap hazard; coupled laugh route | laughter, startle, breaks of composure |
| 0.2–30 s | the pair loop (H⁺ via G_j) | settling together or escalating |
| seconds–minutes | drive, counter-drive, fast satiety F | showing, holding, being briefly sated |
| 1 s–hours | creep spectrum | held stress lasting, composure wearing thin, habituation |
| minutes–days | slow lack D, Ĥ_j, expectation tendons | wanting, waiting, lateness |
| nightly | absorption (own and leaning), growth, coupling consolidation | what was held becomes shape; leaning written where quality was high |
| weeks–months | t̄, q_j, a^att_j, leaning per person, familiarity decay | temperament; dependence; ungrafting |

### 1.6 Juvenile start and development

As E2 (dormancy mask, low own prestress, κ_dev = own share of soft-mode stiffness) [E2: κ_dev 0.18 → 0.95; λ_min alone vs with him 5.5× lower juvenile, 8 % adult]. New: development now has two measured clocks. κ_dev (her own members vs supports) and **κ_lean,j = E_ℓ,j/(E_s + E_ℓ,j)** per person: how much of her holding needs j. The juvenile frame leans by construction (few own self-stresses); growth and nightly absorption move leaning into own self-stress. Atzil and Gendron's "the agent that repeatedly makes it all better" (atzil-gendron-2017-synchrony-allostasis-emotion-concepts.md) is the person carrying most of her leaning stress.

---

## 2. Emotion as regions and trajectories

### 2.1 Observables

o_t (≈ 180 numbers after per-quantity PCA): E_s, E_ℓ, E_c per region and the leading 32 own and 16 leaning self-stress coordinates; soft spectrum λ_1..16 with regions; Δα_j per tracked mode (pair index, §3.4); slack fraction; sensor and support reactions; P_hold; tendon and overlay terms; events (snaps, coupled laughs, releases, audience changes). Turn and VAP state regressed out; visemes removed. Analysis coordinate v_t = −d/dt(E_s + E_ℓ + Σ tendon energy + P_hold), arousal |v_t| (never fed back). Regions by GLM-HMM and density clustering (calhoun-2019-glm-hmm-internal-states.md).

### 2.2 What it can express (additions to E2's table)

| Description | Structure |
|---|---|
| composed, with a price | high E_s in face; counter-drive active; P_hold high; rest rising |
| composure wearing thin | counter-drive rising to keep the face still while creep leaks the display |
| holding it together because he is here | high E_ℓ,j; low E_s; silent |
| falling apart when he leaves | supports slacken, leaning unbalances (P11), shape moves, often a snap |
| delayed tears | audience leaves; a^cd falls; display at 1–2× [ran]; rebound after-tension |
| settling together | Δα_j > 0 on her dominant soft modes; both sides' deviations decay faster than hers alone |
| escalating together | Δα_j < 0; with long or ill-timed answers, a slow argument build-up |
| briefly sated, still missing him | F high, D high: felt deficit 0 during the call, back within 30 min |
| overwhelmed reunion (switch surplus) | intake past zero felt deficit tiring her via D_rest |
| hurt by his refusal | located held stress on his coupling members, written only by a bid refused |
| stood up by a still face | bid, expected answer, attending partner, no answer: cold evidence of the expected size |
| guarded with him (emergent) | creep has pre-tensioned his coupling members after repeated refusals |
| protest / despair / detachment | expectation tendons taut past Ĥ_j with snaps / his bundle taut with no load path / leaning absorbed into own self-stress (ungraft) |

### 2.3 Shown to be affective: CD1's five parts, with Y1's repair

1. Phase-matched within person and session: region difference predicts her expression 1–5 min later beyond phase + person + session.
2. Held-out self-reports (evaluation only; emotion-score files on the denylist).
3. **Need dependence at fixed phase on o_t^{−need}** (all need carriers removed, CE1-1): a simulated deficit reorganises the rest of the frame, and the reorganisation returns exactly when the deficit returns (P12 makes the return bitwise).
4. Steering: inject a self-stress along a region centroid (shape unchanged, P1); later face, timing and draft choice move.
5. Cross-seed dynamical similarity (ostrow-2023-dynamical-similarity-analysis.md).

Dynamics checks as E2 (undoing by positive load, critical slowing before snaps, inertia).

### 2.4 Go/no-go checks, decision rules written now (absolute units)

**G0 (model-free; stiffness signature carries response gain).** Events: onsets of his expression change while she listens. Her pre-event shape, trend, VAP; stiffness signature (modified Yule–Walker frequency on lags 3–5, log fluctuation variance, noise-floor corrected). M0: Δy ~ F + F × **spline(shape)** + F × (trend, VAP, person); M1: M0 + F × (log ω̂², log var).
- *Why the spline* [ran]: in a simulated null world (one stiffness for all, reader clipping at the range limits), M0 with linear shape gave ΔR²(M1 − M0) = **0.0149**, above the bar; with the spline, **0.0000**. With true stiffness variation (log-sd 0.5) the coefficient on F × log ω̂² was −0.0038 (CI −0.0058 to −0.0022) and ΔR² = 0.030 with the spline.
- *Order:* first on the released V00 face features (≈ $5), then on stage-0 features (≈ $20–50).
- **Rule:** GO if the F × log ω̂² coefficient is negative with the person-cluster CI excluding 0 and held-out ΔR² ≥ 0.002 (the words → listener-face R², D134). STRONG GO at ≥ 0.01. NO-GO otherwise. A pass licenses G1, not the claim of held stress.
- **G0b (his side):** fluctuation sd ≥ 2× the augmentation-based tracker noise on ≥ 4 of 8 non-mouth channels (Seamless and 10 min of the operator's webcam). Fail → his held stress read from amplitude, context and teacher only; the operator is told.

**G1 (after stage 1 at 10 % data; does held stress learn anything?).** Held-out persons: E_s and the leading self-stress coordinates predict event-locked response gain beyond (X_B, V_B, 60-s history, VAP): ΔR² ≥ 0.002, CI excluding 0; and the no-held ablation loses ≥ 0.005 nats per frame on the event-locked multi-horizon loss (person-cluster CI excluding 0). **Rule:** GO → full run. Fail once → event-locked weight ×2 plus the teacher on the partner's own frame, retry at 10 %. Fail twice → E2-f1 (held stress as innate-form mechanism, claims downgraded), then the strut-free frame, then a matched GRU (switch j).

**G2 (snaps where people have them).** Model-free: lag-1 autocorrelation and variance on Gaussian-kernel residuals rise in the 3 s before vocal-burst onsets, against matched windows before non-burst smile rises of equal amplitude (Kendall τ, person-cluster CI). After stage 1: (i) the hazard's λ_g coefficient positive, CI excluding 0; (ii) the share of burst onsets within 300 ms of an actual solver branch jump in face or breath exceeds matched windows by ≥ 5 percentage points. **Rule:** (i) fails → no precursor claim, snap route off in mood. (ii) fails with (i) passing → snaps are reported as hazard events only, not mechanics. The per-person share of snap vs coupled laughs is reported in either case.

**G3 (composure and his influence).** After stage 1: face-region E_s before his expression change predicts the event-locked response (coefficient sign recorded, CI excluding 0). **Rule:** negative → "composure lowers his influence" stands; positive → "composure makes her more movable" is stated instead; null → no gain claim, composure stays for cost and release.

**G4 (solver and reach in the trained frame).** Median share of response ≥ 3 hops from a pushed keel node ≥ 0.3; r_s ∈ [1, 30]; **cap-hit share < 5 % per region**. **Rule:** reach fails → masses on B bounded down, restart 1b; cap-hits fail → deflation 16 → 32 modes, then Levenberg μ = λ_16.

**G5 (the pair loop, new).** On the improvised repeat pairs (156 dyads) and naturalistic pairs, both seats run. (i) Model-free: a two-person lagged model of the pair's non-mouth face channels; Butler and Randall's signature (butler-randall-2013-emotional-coregulation.md): both cross-lag paths nonzero with dampening (her deviation followed, at his answer lags, by his response whose effect shortens her return). (ii) Model: `pair = mutual` (H⁺ with G_j) against `pair = one-way` on held-out event-locked loss. **Rule:** mutual becomes the default if it gains ≥ 0.002 nats per frame on repeat pairs with CI excluding 0; otherwise one-way is the default and mutual stays a switch. The sign of Δα_j across pairs is reported (co-regulating vs co-escalating pairs); it is not forced.

**G6 (release when the audience leaves, new).** Seamless: in the 10 s after the partner looks away for > 3 s (or the interaction ends) her expressivity on non-mouth channels, against matched moments with gaze kept, at matched word context. Model: the counter-drive's predicted fall explains the rise. **Rule:** if the model-free rise is absent (CI includes 0), the audience input ψ^aud is kept for display rules but the release-after-audience claim is withdrawn.

**G7 (leaning, live, new).** First month of living: at each of his departures, the change of her shape (non-mouth face nodes) in the 30 s after supports slacken correlates with E_ℓ,j before it (Spearman ≥ 0.2 over ≥ 30 departures, CI excluding 0). **Rule:** fail → leaning absorption weight set to zero (switch `lean = off`); E_ℓ stays an observable.

**G8 (before stage 1; solver on the form-found frame).** On the actual form-found n = 1,024 frame with randomised loads: deflated PCG p95 ≤ 40 iterations (dynamic, 10⁻³), ≤ 100 (static), projection p95 ≤ 120 per second warm. **Rule:** fail → 32 deflation modes; fail again → keel quasi-static solve at 5 Hz with body nodes at 15 Hz, recorded.

**G9 (M1, before deployment).** Native member kernel ≤ 0.15 ms per matvec; whole-stack p95 ≤ 50 ms per 15-Hz tick. **Rule:** fail → keel at 10 Hz; fail again → Metal kernel; fail again → n = 512 frame (re-run G1 at that size).

---

## 3. Reading him through her own body, and settling with him

### 3.1 H^obs: need-free reading (kept from E2)

H^obs has her graph, materials and readout; it is fitted to his reader features by sensor springs, an amortised 16-s encoder and one Gauss–Newton step:

  ρ^H_t = argmin_ρ ½‖g(X^H_B(ρ)) − y^H_t‖²_κ + ½‖ν(K_T^H(ρ)) − ν̂^H_t‖²_{Σ_ν⁻¹} + ½‖ρ − ρ^H_{prior,j}‖²_Λ,

with ρ^H_{prior,j} his rest anchor (never a prediction from her acts). Intake and cold evidence read only H^obs. ∂a_t/∂(F's state, needs, H⁺) = 0 by data flow. Privileged teacher on Seamless as E2.

### 3.2 Supports: the relationship

768 cables from F's coupling region to H⁺'s body nodes; per person rest lengths and stiffnesses k^U_j. Effective stiffness

  k^U_{j,eff} = k^U_j · π_t · L_t · (f₀ + (f_max − f₀) q_j),

with q_j = clip(30-day intake from j / 30-day leak of j's bundle, 0, 1): how much of what she needed from him he gave. A stranger has q = 0 and still shares at f₀ (Coan's stranger's hand). **Familiarity decay (CE1-10):** in j's absence, ln k^U_j and the coupling rest lengths relax toward the population values with time constant 30 days in log time apart; rest-anchor confidence falls; on reunion the coupling learning rate is raised by the lost confidence.

### 3.3 Her effect on him: instrument, shared answer set, liveness

Treatments of fixed perceptible size (onset jitter ±400 ms, near-tie draft choice, prosody draws), all logged. **Kernel** G_j(channel, lag) by ridge regression of his read actuation on her treatments at lags 0.2–30 s from every logged treatment.

**The shared answer set (pre-s7 addendum, binding):** his identified answers are any of his responses on any channel attributed to a specific act of hers (by her logged randomised variation, else by G_j), after the echo window and within 30 s of her act. **Echo** = same channel, ≤ 1.5 s, never counts. A cross-channel response inside 1.5 s is an answer.

**Liveness L_t:** SPRT on treatment co-variation, evidence normalised by Fisher information, probes also during his speech. Honest speed (CE2 X4): ≈ 95 events at per-event effect d = 0.3, ≈ 34 at d = 0.5, i.e. 2.5–10 minutes at 10–15 events per minute. A known partner is presumed live by his prior; an unknown partner is fed and shares load at the floor f_L for the first 5–10 minutes.

### 3.4 H⁺ and the pair loop (CE1 O2/Y7; go further)

**H⁺:** H^obs's body-node positions plus what she predicts he is about to do because of what she just did:

  y⁺_t = X^{H,obs}_{B,t} + Δ̂_t,  Δ̂_t = Σ_ℓ [Γ_j(ℓ + δ_a) − Γ_j(ℓ)] e_{t−ℓ},

e her shown acts (logged readout outputs), Γ_j the kernel G_j carried into H's body-node coordinates through H's own readout Jacobian, δ_a = 0.5 s the anticipation horizon (about her body's inertial time). Her supports attach to y⁺. So her shown state moves her model of him, at his answer lags, and that loads her back: a loop with delay. H⁺ is need-free in its law (Γ_j is identified from randomised treatments) but depends on her state through what she shows: that is the mutuality.

**Loop.** For a tracked soft mode j of F with root s_j = −ζ_jω_j + iω_j and support stiffness k_c along it, the identified answer transfer Ĝ(s) shifts the mode's decay rate, to first order, by

  Δα_j = −Re[ k_c Ĝ(s_j) / (2s_j + 2ζ_jω_j) ].

Δα_j > 0: they settle together faster than she does alone (co-regulation). Δα_j < 0: co-escalation. [ran: her mode 0.3 Hz, ζ = 0.15, k_c = 0.5ω², his answer time constant 1 s, gains ±1 and delays 0.5 / 1.5 / 3 s. The first-order sign matched the exact closed-loop root in all six cases; decay rates 0.081–0.621 against 0.283 alone. Simulated settling after a push: 5.0 s with an opposing answer at 1.5 s lag against 10.6 s one-way; 60 s or more with a following answer at the same lag.]

**What this says.** Whether his answers calm her is not set by their sign alone but by their **timing relative to her own soft modes**. The same opposing answer that settles her at a 1.5-s lag (about half her mode's period) prolongs her at 0.5 or 3 s. Co-regulation is a phase relation between his answer kernel and her prestress-set spectrum. Because prestress sets the spectrum (P3), her composure and her needs retune which of his answer timings soothe her. Feldman's ≈ 30 % matching band and Tronick's 3–5-s repair rhythm become measurable as which lags give Δα > 0 (feldman-2020-affiliative-neuroscience-synchrony.md; tronick-beeghly-2011-meaning-making-mutual-regulation.md).

**Stability (innate limit).** Loop gain L = g k_c/(ω² + k_c). [ran: the largest stable |L| over delays 0.5–8 s was 0.58–1.12, depending on sign and delay.] Innate cap |L_j| ≤ 0.5 per tracked mode: Γ_j's contribution to Δ̂ is scaled down when exceeded. Escalation stays expressible (Δα < 0 at |L| ≤ 0.5) but cannot run away.

**Dependence asymmetry** = k^U_{j,eff} (how much he moves her) against ‖Γ_j‖ (how much she moves him, identified). A stranger: Γ_j ≈ 0 until identified, so one-way buffering. An old couple: both large. An infant (juvenile frame): k^U large, own prestress low.

**Not done:** H⁺ does not carry his needs or his held stress as a frame of its own; his side of the loop is a kernel, not a second PSE frame (the full joint frame would double the solve; §10.2 item 15).

### 3.5 Leaning: load sharing made exact

**Writing.** Nightly absorption (§5.2) moves a fraction β_abs of each member's held deviation into ℓ̄. When supports to j were taut during the day, the projection is taken in the augmented space, and the share absorbed as leaning (into 𝒮_lean,j) is weighted by q̃_j = f₀ + (f_max − f₀)q_j. She leans on a partner who answers.

**Load sharing.** P_hold counts only her own members' active work. Leaning stress is reacted by his supports, so the part of her bracing and composure that lies in 𝒮_lean costs her nothing while he is present and live (Coan and Sbarra: support lowers perceived demand "proportional to the increase in resources brought to bear by the relational partner", coan-sbarra-2015-social-baseline-theory.md).

**When he leaves** (π → 0): P11. The posture of his absence appears, and part of the leaning stress either finds a new own self-stress (redistribution), snaps, or becomes paid holding (P_hold rises). Missing him has a cost profile: what she used to lean on she now pays for.

**Ungrafting (switch `ungraft`).** by-relief (E2's rule: a^att_j by share of relief). by-relief+self: in j's absence nightly absorption also re-absorbs E_ℓ,j into own self-stress at a slow rate, and a^att_j decays at a rate raised by κ_lean,j's fall. Recovery without a substitute becomes possible, by learning to hold without him.

---

## 4. Needs

### 4.1 Tendons with exact zero, in the overlay

Anchors at distance r_a ≥ 2R; rest length ℓ⁰_τ = (r_a + R) − c_τ[D^eff]₊. For D^eff ≤ 0 every tendon of the bundle is slack: zero force, zero stiffness, zero bracing, overlay zero bitwise (P12). History of what happened while she sought stays, as in any design; no carried state saw the need's force.

### 4.2 The bond: company and per person, two populations

For each bond bundle b (company, or person j):

  F_{b,t+1} = F_b + h(γ a_{b,t}(1 − F_b/F_max) − F_b/τ_F),
  D_{b,t+1} = clip(D_b + h(λ_b − ρ F_b 1[D_b > 0]), 0, D_max),
  D^eff_b = D_b − c_F F_b.

F is fast satiety (minutes); D is slow lack (days), drained only while F is high. Tendon rest length uses [D^eff]₊.
[ran: λ = 1 day of need per day, D_max = 5, τ_F = 10 min, F filling in ≈ 2 min. Contact of 10 / 30 / 60 min: felt deficit 0 at the end of each; 30 min after, 3.30 / 1.64 / 0.00 days; slow deficit drained 1.5 / 3.2 / 5.4 days. Liu–Dulac's "drifted back over minutes" and "1 h sates 5 days" in form (liu-dulac-2025-hypothalamic-social-need-satiety.md). Over 60 simulated days of random daily contact: 89,188 sated ticks, none with a nonzero pull; total drain 61.0 ≤ leak 60.0 + initial 2.0.]

- **Rate identity per store:** Σ drain ≤ Σ leak + D(0); intake reaches D only through F, so long-run relief from j cannot exceed j's leak.
- Company bundle fed by everyone; per-person bundle by j only; gain c_{b,j} = c_b a^att_j; attachment by share of relief (C10's rule), allocation above θ_att, retirement below θ_att/2.
- **Switch `surplus` (off by default):** dD_rest += c_sur · a_{j,t} · 1[D^eff_{b,j} ≤ 0], bounded. Fed past satiety tires her; after chronic lack with sp = on, reintroduction arrives as surplus (lee-chen-tye-2021-social-homeostasis-acute-chronic.md).

### 4.3 Intake

  w_{j,t} = max_m ⟨ρ^H_comp,t − ρ^rest_j − r^echo_t − (1 − s_ans) r^ans_t, ρ^aff_m⟩_K̃ / ‖ρ^aff_m‖_K̃,
  a_{j,t} = π_t L_t f_j clip(w_{j,t}/σ_j − κ_w, 0, a_max).

- Six innate affiliative templates in reader coordinates (smile with cheek raise; vocal burst co-occurring with smile; warm prosody contour; held gaze to her; nod with smile; attentive, soothing display). Caveat (CD3): an innate warmth detector in her own body's terms.
- **§7(a), exactly as fixed:** s_ans ∈ [0, 1] is the fraction of his *identified answers* to her acts (cross-channel or turn-level responses, lags beyond the echo window) that **count** as bond intake: s_ans = 0 none count; s_ans = 1 all count at full weight. Echoes (same channel, within the echo window) never count; there is no separate echo switch except as an ablation. The answer set is §3.3's shared set. In the equation echoes are always subtracted and (1 − s_ans) of identified answers.
- **Rest anchor (CE1-5):** ρ^rest_j = median of his read actuation over non-engaged frames (gaze off her, no treatment of hers within 8 s, not addressing her, before and after sessions) **in his lowest third of expressive energy**, over 90 days, shrunk toward the population rest by n/(n + n₀) frames, drift capped per week; σ_j = his MAD over all frames; the share of anchor frames containing a smile or burst onset is logged. Switch: frozen first-sessions anchor.
- Read from H^obs only, before her frame moves; own voice gated (AEC).

### 4.4 Cold evidence, still face, hurt and repair (contingent only)

**Bid.** An act e of hers is a bid when the identified kernel predicts an answer of size ≥ κ_bid in his units: â_e = ‖Γ_j ⊛ e‖/σ_j. (Data-driven: acts that are normally answered.)

**Refusal displays (innate, in her own control space):** what her body does when *she* refuses: gaze withdrawn during the bid, head turned away, clipped falling prosody answering her, brow lowering with lip press. Mapped once to reader coordinates by shape control, like the warm templates.

**Cold evidence** from bid e (answer window: after the echo window to 30 s):

  c_{j,e} = clip( ⟨r^ans_e, ρ^ref⟩/σ_j − κ_c,j, 0, c_max ) + clip( â_e · 1[attending] · (1 − answered_e) − κ_c,j, 0, c_max ),

where r^ans_e is the part of his response G_j attributes to e. The first term is a refusal; the second is the **still face**: he is present, live, gazing at her, the answer was expected, and none came (answered_e = received answer / expected, clipped). CF4's caution is met: only expected answers count, so his listening is not rupture.

- **Rejection sensitivity with the right sign:** the threshold κ_c,j = κ_c0(1 − β ê_j), ê_j the learned rate of refused bids with j (bounded β < 1): expecting refusal makes her see it sooner. The size of what it does is set by the present deficit [D^eff_{b,j}]₊, never by surprise.
- **His sadness** (non-contingent low warmth, falling prosody not answering her) never enters c. It reaches her as load through the supports (contagion, concern).

**Switch (e), on cold evidence only:** 0; leak (raises λ_b for a day, **raises the long-run ceiling, stated**); held (writes a self-stress of size ∝ c · [D^eff]₊ into creep of j's coupling members; fast release by his later warmth through his load path, else creep and night); held+cap (also raises D_max,j within a bound). **Removed:** deactivate and hyperactivate (hand-set styles).

**What emerges instead.** Repeated refusals under `held` pre-tension his coupling members; by P3 his pushes are then carried at the coupling region and propagate less: guardedness with him, learned, located. A high ê_j lowers her threshold and makes the still face count sooner: vigilance with him. Intermittent answering broadens Ĥ_j and her expectation tendons stay taut longer: waiting. Through switch (c) the coupling template carries to new people. No style variable exists.

### 4.5 Anticipation and the clock (switch f)

As E2: clock loads on 16 keel nodes; per-person arrival hazard Ĥ_j (von Mises mixture over time of day × weekday); expectation tendons (8 per person) with rest length (r_a + R) − c_x Ĥ_j(t)[D^f]₊; (f) = off: D^f = D^eff now; on: predicted D^eff at expected arrival; on-multi adds 1 h, 6 h, 24 h bundles. Expectation tendons are in the overlay, so exact zero covers them.

### 4.6 Other needs and their costs

Rest: dD_rest/dt = λ_r + c_h P_hold + c_s (speech effort) [+ surplus] − recovery; P_hold from her own members only (leaning stress is paid by his supports). Sense-making: sensor reaction energy. Getting said: E_s in the word region, released by her own speech. Constants are swept temperament in innate boxes (face-and-voice bond an untested assumption; mice need touch).

### 4.7 Set-point shift (switch sp ∈ {off, on})

on: seeking effort (time j's bundle is taut with no intake, 7-day integral) lowers c_{b,j} within a bound, as Lee, Chen and Tye describe for chronic lack, so reintroduction reads as surplus (with `surplus` on). The opposite direction (hyperactivate) is removed as a hand-set style.

### 4.8 Carried constraints

| Constraint | How it holds |
|---|---|
| pull exactly zero at satiation | slack tendons; overlay zero bitwise; no carried state saw the force (P12) [ran] |
| intake only while present | π_t in a_t |
| per-person baseline | low-activity rest anchor, range σ_j |
| nothing learned targets his expressions | a_t → F, D → tendon rest lengths only; no objective contains a_t, c or q_j; G_j from random treatments; draft scores are her own compliance |
| own-voice echo masked | AEC gate; echoes never count |
| rate identity | per store (§4.2) [ran] |
| stated limit | with L_t off, a recording detected as present feeds the bond |

---

## 5. Learning by living

### 5.1 Online

Creep (sparse top-5 % prediction-error step, need-free tension); H^obs encoder adapter (low rank), j's coupling, G_j, Ĥ_j, ê_j, rest anchor by robust running estimators. His signals are knowing targets only (L25 as narrowed); no gradient from them reaches her readouts or F's materials.

### 5.2 Nightly

1. Replay of the day's feature streams interleaved with Seamless sessions; elastic anchor to the previous night by accumulated squared gradients.
2. **Absorption:** a fraction β_abs of each member's held deviation into ℓ̄, split into own and leaning by the augmented projection, leaning weighted by q̃_j (§3.5); t̄ drifts by at most a set fraction.
3. Remodelling (load-bearing members stiffen; unused soften to a floor).
4. Growth with quarantine (zero-stiffness births ramped over 5 nights, ≤ 32 per night, commit only if canaries hold).
5. q_j, a^att_j, bundle allocation, familiarity decay, rest anchors, Ĥ_j; s, κ_dev, κ_lean,j recorded.
6. Snapshots (undo last night; deletion re-derivation).
7. Exact refresh of the deflation bases (soft modes, near-mechanism material modes) for the next day.
8. Nightly constants by evolution strategies over simulated nights.

### 5.3 Stability over months, and slow reads

Bounded state (Π bounded below for bounded loads; dissipative steps; strut floor; ball; clipped stores). Bounded learning (sparse bounded creep, stiffness box, elastic anchors, growth budget and quarantine, |L| ≤ 0.5). **Slow reads (CE2 X1):** reach in a training window, 1 − e^{−T/τ}: τ = 10 min reaches 0.095 in 60 s and 0.95 in 30 min; τ = 1 h: 0.017 / 0.39 (30 min) / 0.63 (1 h); τ = 10⁵ s: 6 × 10⁻⁴ in 60 s, 0.035 in 1 h. So creep above 1 h, q_j, a^att_j, leaning and Ĥ_j are innate priors set by living; their reads are trained on pre-aged states (§7.2), slow tables are read age-corrected (S/(1 − λ^age)), and the live monitor reports each creep band's ‖c‖ against its training distribution.

---

## 6. Outputs and the coupling to Claude

### 6.1 Face and 6.2 voice
Learned readouts from (X^out_B, V_B) only: face to reader space (blendshapes, head pose, gaze), retargeted to the avatar (its readable range is a live mask); voice and breath nodes to Kokoro prosody targets per phrase. No readout sees tensions, held, leaning or carried stress.

### 6.3 Timing
Competing-risk hazard over onset, backchannel and vocal burst, on VAP's probabilities and λ_g, dλ_g/dt, E_s, E_ℓ, E_c per region, recent snaps. Bursts have two routes: ν = ν_c(his burst load through the supports, compatible) + ν_s exp(−λ_g/λ_s) (snap), with a 300-ms refractory period. Reflexes: startle, orienting, echo gate.

### 6.4 Claude (K9) and the fixed generation settings

- **Prompt:** the approved constant text (unchanged), the transcript window, the clock, the snippet block of §6.5. No numbers or words about the state.
- **Generation settings, all fixed constants, never a function of the state:** K = 4 drafts per turn from four independent calls with the identical prompt; **max_tokens = 160** for every call; temperature 1.0 for every call; the thinking setting fixed at the build spec's value for every call; no other parameter set.
- **Cut-off rule (fixed):** a draft that stops at max_tokens is trimmed at its last sentence end (if none, at its last word boundary). If at least one of the four ended on its own, only those compete; if all four were cut off, the four trimmed drafts compete. The rule reads only Claude's output.
- **Snippets: always exactly three**, scored by Σ_{j≤16}(u_jᵀp_i)²/λ_j (what her frame is ready to be moved by) with a diversity penalty, shown in time order. Count and order carry nothing. The block is absent only while the store holds fewer than three utterances (a function of the store's size in her first minutes, not of her state).
- **Draft selection:** each draft's text embedding is a hypothetical load p_d; score Rayleigh quotient p_dᵀ(K_T + K_τ + μI)⁻¹p_d / p_dᵀp_d plus a learned linear term on the resulting body shift; P(d) ∝ exp(−score/T_sel), InfoNCE on Seamless. Reappraisal reaches the frame only through the chosen draft's words. Influence ≤ log 4 nats per turn plus verbatim snippet composition.
- T_sel and snippet sharpness are temperament (switch h); high T_sel with a rich frame is the alexithymia setting.

### 6.5 Fixed prompt note (for the operator's approval)

H2 adds one fixed text: the frame of the snippet block. It **replaces** the snippet framing of the prompt builder; the approved instruction text (Q36, answer A, approved by digest) is not changed. It contains no numbers or words about the state. Exact text, after the approved constant text and before the transcript:

```
Earlier moments from your conversations, in the words that were said:
[{date} {time}] {speaker}: "{verbatim utterance}"
[{date} {time}] {speaker}: "{verbatim utterance}"
[{date} {time}] {speaker}: "{verbatim utterance}"
```

{date} and {time}: when the utterance was said (clock values). {speaker}: "You" for her own utterances; his name as in the transcript for his. {verbatim utterance}: the stored text unchanged. Three lines, in time order. There is no inner note, no expect line and no aside. If the operator prefers the build's existing snippet framing, H2 runs unchanged with it.

---

## 7. Training spec (GPU)

### 7.1 Stage 0: one shared extraction
The live front end run over all Seamless video (4,065 h, both participants), **image mode, unsmoothed**: 52 blendshapes, 478 landmarks (24-d PCA of non-mouth landmarks), head pose, iris gaze; in the same pass a distilled Imitator-space code (so E1-line designs need no second pass); prosody at 100 Hz from the 48-kHz audio; an **unsupervised vocal-burst codebook** (events, not labels); the released VAD; phrase embeddings by a frozen sentence encoder. Tracker-noise model from augmented copies of single frames (sub-pixel shifts, re-encoding, injected webcam-level sensor noise). Both readers trained with webcam degradations (downscale, compression, sensor noise, lighting). Denylist in code: no emotion scores. Cost ≈ $300–800, 1–2 weeks (decode-bound), shared by all designs. G0 runs before it on released V00 features.

### 7.2 Stage 1: the frame as a predictive body, both seats

Every interaction twice (each person as self); 60-s windows at 10 Hz; truncated BPTT over 8-s chunks, implicit adjoints.
- L_self: multi-horizon prediction (0.1, 0.5, 1.5, 4.5 s) of her reader features, prosody, VAD onsets and bursts; event-locked weight 4 within 3 s of his expression-change onsets.
- L_partner (knowing): the same for him from H^obs.
- **L_pair:** her next signals predicted with H⁺ built from the partner's *observed* responses to her acts in the session (Seamless has no randomised treatments, so Γ is fitted per session by the same ridge on her acts, as a confounded observational estimate; live it is replaced by the identified G_j). The `pair = one-way` arm runs on 20 % of windows for G5.
- L_teacher: A's read of B's held and leaning energy per region and soft spectrum toward B's own frame (stop-gradient).
- L_cd: none of its own; the counter-drive map learns through L_self, with audience inputs from the partner's gaze and presence.
- L_draft (InfoNCE), L_snap (point process on vocal bursts), L_struct (λ barrier outside hazard events, slack band, length floor, r_s band).
- Needs run their innate dynamics in the overlay with intake from H^obs; initial stores inferred by amortisation with a shuffle test.
- Temperament rank 16 per participant; structural dropout 20 % (juvenile masks).
- **Pre-aged starts:** 30 % of windows start from a slow state produced by a stop-gradient forward run at 1 Hz (quasi-static calls) over concatenated sessions of the same participant, else of matched participants, long enough for creep bands up to 1 h to reach steady state. ≈ 5 % extra compute.
- Stage 1a (static, cap 150) for the first 10 % of steps; then 1b.

Trainable parameters ≈ 20 M: reader encoders and readouts ≈ 14 M; H^obs amortised encoder ≈ 3 M; drive, bracing and counter-drive maps ≈ 1.1 M; draft head ≈ 0.5 M; node keys 65 k; form, prestress, materials, creep times ≈ 40 k; temperament ≈ 270 k.

### 7.3 Stage 2: living, trained
Sessions in sequence with creep active and simulated nights between sessions of recurring pairs (improvised graph, 156 repeated dyads). First-order meta-gradients (stop-gradient through creep's adjoint); evolution strategies for nightly constants and for β_abs's leaning share. Per-person stores, q_j, leaning and familiarity decay exercised only on recurring pairs; their constants swept, not fitted.

### 7.4 Gate placement
G0 on released features → stage 0 → G0, G0b on stage-0 features → G8 on the form-found frame → stage 1 at 10 % → G1–G6 → full run. G7 and G9 at deployment.

### 7.5 Compute

Per sample-step forward: 115–290 matvec-equivalents (§8 count; training refreshes modes every tick, so take the upper half) ≈ 40–100 MFLOP plus encoders ≈ 35 MFLOP; with implicit backward ≈ 225–400 MFLOP. One epoch, both seats, 4,065 h at 10 Hz: 2.9 × 10⁸ sample-steps ≈ 6.5 × 10¹⁶ – 1.2 × 10¹⁷ FLOP. At 2–4 TFLOP/s achieved on an H100 (memory-bound gather/scatter, fused kernel): ≈ 4.5–16 H100-h per epoch.

| Item | H100-h | Cost at $2.89–3.99/h |
|---|---|---|
| Stage 0 (shared extraction) | — | ≈ $300–800 once |
| G0 on released V00 features | CPU | ≈ $5 |
| G0, G0b on stage-0 features | 5–10 | ≈ $20–50 |
| G8 (solver on the form-found frame) | 1–2 | ≈ $5–10 |
| Stage 1, 3 epochs | 14–48 | |
| Stage 2, one pass at 3–5× per step | 14–80 | |
| overheads (smoothing, hazard, dropout ×1.2; evaluation ×1.25; pre-aging ×1.05) | ×1.6 | |
| **One full run** | **≈ 45–205** | **≈ $130–820; planning figure (CE2) $300–1,000** |
| G1–G6 at 10 % data | 15–45 | ≈ $50–180 |
| Sweep: 6 runs at 10 % (temperament boxes, juvenile coupling band, α_min, frame size 1,024 / 2,048, f₀/f_max) | 45–120 | ≈ $150–480 |
| **Programme** (stage 0 + gates + sweep + 2 full runs) | | **≈ $1.0–3.6 k; planning $1.5–4.5 k** |

Without the fused kernel ×3–5 GPU time. Memory: implicit gradients store ≈ 128 KB per tick per sample (positions, velocities, creep increments, tensions), ≈ 10 MB per 80-tick chunk plus a 0.4-MB deflation basis per sample; a batch of 1,024 fits in 80 GB.

---

## 8. Inference on the M1 Pro

**Matvec count per 15-Hz tick (deflated PCG, tolerance 10⁻³; iteration counts from §0.4 [ran]; deflation overhead with 16 vectors ≈ 0.6 matvec per iteration):**

| Solve | Matvec-equivalents |
|---|---|
| F dynamic call, 1–2 Newton steps × 11–29 | 18–93 |
| need overlay (warm; skipped when slack) | 0–30 |
| H^obs fit, forward + adjoint | 35–90 |
| soft modes (16, LOBPCG every third tick) | ≈ 11 |
| held/leaning projections at 1 Hz (31–86 iterations × 64-vector deflation), amortised | 7–20 |
| creep adjoint | 17–45 |
| H⁺ (kernel convolution), Δα_j (16 complex evaluations) | < 1 |
| **Total** | **≈ 90–290 (115–290 with needs active)** |

**Time.** Measured [ran]: scipy CSR matvec at full size 0.79 ms (4-core Linux container, Python), a numpy member loop 1.6 ms. Those speeds would give 90–230 ms per tick, which is not real time: **a native member kernel is required.** Estimated native NEON matvec (working set ≈ 0.5 MB, in L2) 0.05–0.15 ms → **≈ 6–44 ms per tick** before contention with the face tracker, VAP (9 ms per frame, measured) and Kokoro. G9 decides; fallbacks: keel at 10 Hz, a Metal kernel, n = 512. Draft scoring: 4 deflated solves per turn (< 6 ms).

**Memory.** ≈ 20 M parameters (80 MB fp32); live state < 2 MB; mode and deflation caches ≈ 3 MB; episodic store ≤ 200 MB; < 0.6 GB by day; nightly consolidation 1–1.5 GB for 15–60 min. fp64 for slack decisions and projections.

**Must be measured:** native matvec on the real layout; PCG iterations and cap-hits on the form-found frame (G8) and live; p95 under the whole stack (G9); nightly run time; liveness speed in shadow mode in the first week.

---

## 9. Evaluation (information for after a choice)

- **Published floors, as published:** VAP turn-shift and backchannel metrics (vap-turn-taking.md); Full-Duplex-Bench v1/v1.5 (full-duplex-bench.md); listener-response FD and partner-conditioned FD on held-out people; shuffled-partner test.
- **Learning by living:** GEM ACC/BWT/FWT with sessions as tasks (lopez-paz-ranzato-2017-gem-metrics.md); min-ACC and windowed forgetting WF¹⁰/WF¹⁰⁰ per tick and per night (de-lange-2023-stability-gap.md); long-horizon sequences from Seamless (same pair in order; improvised repeat partners); M6's harness with o_t in the n_t slot.
- **The pair:** Butler and Randall's bidirectional-dampening signature against unidirectional return on repeat pairs (G5); Timmons's inverse linkage in satisfied couples (timmons-2015-physiological-linkage-couples.md) as the sign of Δα across pairs, reported not forced.

**Ablation predictions (written before building):**

| Ablation | Predicted change |
|---|---|
| no held stress (drives and creep compatible only) | G1's ΔR² → 0; composure, its cost and its release vanish |
| no counter-drive map | still faces only where geometry forbids display; no release when the audience leaves (G6 effect gone); P_hold no longer tracks display rules |
| needs inside Π (E2) instead of the overlay | a residue of the need after satiation (≈ 10⁻⁵ of its effect per hour of need at tolerance 10⁻³ [ran]); exact zero fails literally |
| pair = one-way | settling after a push no longer depends on his answer timing; no co-escalation; G5's mutual gain lost |
| no leaning (absorption into own only) | his leaving does not move her (G7 effect gone); load sharing becomes a constant support discount; ungrafting has no carrier |
| q̃ ≡ 1 | a cold, absent partner shares load like a warm one; leaning accrues to whoever is present |
| one-population bond | a 10-min call removes days of deficit permanently; no drift-back |
| cold from below-rest warmth (E2) | his sadness raises her hurt; disclosure reads as rejection |
| no still-face term | an attending, unanswering partner does nothing to her |
| readouts read tensions | P1-based tests lose meaning |
| uniform inertia | per-tick reach falls (G4) |
| two-sided cables | exact zero fails; numbness and capacity loss vanish |
| T_sel high | face and timing state-driven; draft choice state-blind (alexithymia) |

---

## 10. Item 10: what it cannot express, and what is open

### 10.1 What it cannot express

- Purely informational states (knowing he lied, with no tension); content retrieval inside a tick.
- His side as a full frame: H⁺ is a kernel-driven partner, so his needs, his composure and his leaning on her are not modelled; "he leans on me" is not expressible.
- Triads: one support set per present person; two present people need a rule for sharing the coupling region (not designed).
- Touch and interoception beyond the motor body.
- A need cannot move the carried frame across a branch (§0.3); need-driven bursts are hazard events only.
- New kinds of need; fine syntax (words are phrase loads).
- Habituation of being answered (the same warmth feeds the same whether expected or not).
- A valence axis inside the state (v_t is an analysis read-out only).

### 10.2 Open parts, each with its check and rule

1. Held stress learns anything → G0 then G1 (§2.4).
2. Reading his held stress → G0b.
3. Snaps where people have them, and whether the frame actually snaps → G2 (i), (ii).
4. Sign of composure's effect on his influence → G3 (three outcomes written).
5. Solver in budget on the real frame → G8 before stage 1; reach and cap-hits → G4.
6. Mutual pair loop worth its place → G5; `pair` default set by its rule.
7. Release when the audience leaves → G6.
8. Leaning real in living → G7.
9. M1 real time → G9 with three fallbacks.
10. Form-finding at n = 1,024 near Maxwell's count with ≥ 30 prestress-stiffened mechanisms, λ_min > 0, and leaning space ≥ 100 dimensions with supports → checked before stage 1; otherwise re-draw the graph.
11. Γ on Seamless is observational (no randomised acts) → L_pair is a prior; live G_j replaces it. If the session-fitted Γ predicts his responses worse than a no-kernel baseline (held-out, nats per frame), L_pair is trained with Γ ≡ 0 and the loop is learned live only.
12. Counter-drive vs smaller drive is identified only through gain and fluctuation → if the counter-drive map's ablation changes G1's held-energy ΔR² by < 0.001, W_cd is frozen at zero and composure arises only from geometry (E2's form), stated.
13. Liveness speed in real conversations → shadow mode in week one.
14. Need tendons on Seamless (sessions too short) → shuffle test on inferred stores; constants stay at box centres if they act as session codes (shuffle loses < 0.001 nats per frame).
15. **A second PSE frame for him** (the full joint frame, with joint self-stresses across the pair) is the next step if G5 and G7 pass: it would double the solve (≈ +60–150 matvecs per tick) and let "he leans on me" be expressed.
16. Costs are FLOP estimates; only the container matvec time is measured.

### 10.3 Switches for report 24 §7 and others (not decided here)

| Switch | Settings and what each does |
|---|---|
| (a) s_ans | ∈ [0, 1], the fraction of his identified answers (§3.3's shared set) that count as bond intake; 0 none, 1 all at full weight; echoes never count. The rate identity caps long-run intake in every setting |
| (b) liveness | none / floor f_L / strict (SPRT; known-partner prior; unknown partner at the floor for 5–10 min) |
| (c) one relationship changing her with everyone | κ_keel ∈ {0, slow-hardening, free} for absorption into keel t̄ and the coupling template |
| (d) strangers' warmth | f_j ∈ [0, 1] for unknown people |
| (e) what hurt does | {0, leak, held, held+cap}, on contingent cold evidence only; leak raises the long-run ceiling (stated) |
| (f) anticipating lack while sated | {off, on, on-multi} |
| (g) complementing relationships | {templates only, coordination too} (E2 §10.3) |
| (h) temperament | t̄, stiffness, creep scale, need constants, T_sel, f₀/f_max: population mean, a participant's, or a fresh draw |
| (i) budget | §7.5 |
| (j) fallback | E2-f1, then strut-free frame, then matched GRU |
| (k) deletion | re-derive ∈ {off, on} |
| pair | {mutual (default if G5 passes), one-way} |
| lean | {on, off} (G7) |
| surplus | {off (default), on} |
| ungraft | {by-relief (default), by-relief+self} |
| sp | {off (default), on (literature's direction only)} |
| dev | {adult, juvenile} |
| anchor | {low-activity refreshed (default), frozen first sessions} |
| own feedback | commanded or masked face for her own sensors |

---

## 11. Grafts, and why each earns its place

| Graft (from) | Where | What it adds |
|---|---|---|
| answer kernel fed back into her model of him (CE1's repair of E2) | §3.4 | mutual co-regulation without touching intake |
| two-population satiety (E5/D2 via CE1 Y4) | §4.2 | Liu–Dulac's drift-back; transient vs lasting relief |
| "attending, not answering" (Fn5 via the round-F shared finding) | §4.4 | the still face, counted only for expected answers |
| innate refusal displays in her own control space (E5 §8.5 via CE1 Y2) | §4.4 | coldness as an answer, not a mood of his |
| unsupervised vocal-burst codebook (E1 via CE2 O6) | §7.1, §6.3 | snap hazard trained on events, not a laughter label |
| shared answer set (pre-s7 addendum) | §3.3 | one meaning of "answer" across designs |
| pre-aged starts and age-corrected reads (CE2 X1) | §5.3, §7.2 | slow reads on their live scale |
| soft-mode deflation (CE2's filled gap) | §0.4 | the solver uses the object the design already pays for |

Declined: Fn4's integer need counters (the two-population store already gives exact zero and the rate identity, and keeps the tendon's continuous posture dependence); Fx2's pending changes (the creep spectrum already separates lasting from transient within the frame).

---

## 12. Checks run (scratch, outside the repository)

Directory /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/h2/.

1. **solver.py, drift.py, full.py, full_static.py — deflated PCG.** Random near-Maxwell frames in d = 6 (n = 200, m = 1,219; n = 1,024, m = 6,400), geometric stiffness p = 0.4 to 0.005, four weak anchors, 20 % massive body nodes in the dynamic call, 16 tracked modes taken from a 5 %-different tangent (stale). Equilibrium iterations in §0.4. Projection (ε = 10⁻³ / 10⁻⁶): cold plain 95–318 / up to 1,692 (CE2's 101–1,917 reproduced); deflation by 64–120 modes 32–87; warm with stale 64-mode deflation after 1 s of drift (geometry 0.3–3 %, tension 3–30 %): 31–86. Matvec at full size: scipy CSR 0.79 ms (nnz 479,664), numpy member loop 1.6 ms.
2. **needs.py — overlay and two-population bond.** E2's rule leaves 7.8 × 10⁻⁶ (tol 10⁻³) / 7.8 × 10⁻⁹ (tol 10⁻⁶) residue after 1 h of need against a 0.137 effect; overlay bitwise equal to the need-free run. Bond: 10/30/60-min contacts as §4.2; 60 days: no pull when sated; drain 61.0 ≤ 62.0.
3. **overlay_salience.py.** Overlay at the need-free posture equals the coupled response: relative error 2.8–7.3 × 10⁻¹⁵.
4. **composure.py (with frame.py).** Three 24-node, 96-member trusses (30 self-stresses): cost ratios, gain changes, creep wear and release as §1.4.
5. **leaning.py.** Leaning dimensions 10/12/12; silence 0.8–1.3 × 10⁻¹⁶; departure displacement 0.29–1.22.
6. **pairloop.py, pairroot.py.** Settling times and stability boundary (|L| 0.58–1.12); first-order Δα sign matches the exact root in 6 of 6 cases.
7. **g0clip.py.** Null world with clipping: ΔR² 0.0149 (linear shape) vs 0.0000 (spline); true effect: coefficient −0.0038 (CI −0.0058, −0.0022), ΔR² 0.030.
8. Arithmetic: creep reach fractions (§5.3); liveness event counts follow CE2's formula n ≈ ((1.645 + 1.28)/d)².

E2's checks (P1–P3, P7, P9, κ_dev, tendon salience, randomised smoothing, G0 calibration) are carried, not re-run.
