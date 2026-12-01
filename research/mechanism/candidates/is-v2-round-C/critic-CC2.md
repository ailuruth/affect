# Critic CC2: review of C2, C4, C8 and C11 (IS-v2 round C)

Angle: ML, training on Seamless, the Mac (≤ ~3 GB for the state model, real time at 10–30 Hz), months of online learning. I designed nothing in this round.

Procedure: round-A/00-critic-brief.md, REPLACEMENT PROCEDURE (sixth decision). For each design, in order: (1) strongest form, (2) objections each with a repair, FATAL only if no repair keeps the core, and what it cannot express, (3) novelty and the closest earlier candidate, (4) cost last. Then a check that the converged repairs (round-B/00-brief.md §3 item 3) and K9 are applied, and that Report 24 §7 (a)–(k) are left as switches. Nothing is scored or averaged.

Read: round-C/00-brief.md; problem-internal-state-v2.md (all decisions, especially the sixth and the decision on Report 24); brief.md Principles; constraints.md; round-A/00-critic-brief.md; round-B/00-brief.md §3; candidates.md; notes/gpu-cost-and-mac-inference-2026.md; notes/meta-2025-seamless-interaction.md; Report 24 §7 (round-B/comparison-for-operator.md §7). For the cross-breeds: A7's round-A critiques (critic-C10.md and critic-C11.md) and P6's (critic-C8.md and critic-C9.md, P6 sections). I opened B1 and B5 only to check closeness. Anything cited from memory is marked **[mem]**.

**Three facts from the notes that apply to all four designs.**
- **F-a. The face encoder.** Seamless releases Meta's Imitator face codes (128-d expression plus 9-d pose) per frame, but the encoder is not released. Live, on the Mac, the operator's face is read by the engine's own front end (MediaPipe-class blendshapes, head pose, gaze). A design trained on Imitator codes therefore needs one of two things: a bridge between Imitator codes and the live reader, fitted on released video, or its own reader run over the video. Only part of the corpus (V00, and v4 for most of V02; roughly 1,400–1,600 h by C2's derivation) carries face codes.
- **F-b. Time scales in the data.** Interactions last 2–10 min. Sessions are about an hour, with a median of 9 interactions of the same pair over about 30 min. Days, weeks and months exist only in living. Any constant that sets need dynamics, fatigue or relationship drift is weakly identified on Seamless. This is true of all four designs, so I note it once and do not hold it against any one of them.
- **F-c. The cost rule.** The GPU cost note gives 100–300 k frames/s on one A100 for a 20–200 M model **with a parallel or fused scan**, and "lower it by 10× or more for an unfused, sequential RNN loop". All four designs are sequential in time: a cavity round trip, an implicit physics step, a fix recurrence, or a cleared market per tick. So each designer's cost is checked against FLOPs and against this rule. Where I revise a figure upward I say why. No revision approaches a reason to drop.

---

## C2. The Conjugate Hologram: the state as a light field in a holographic resonator

### 1. Strongest form

**The operation.** A volume of S slices, each a diagonal operator in a different Fresnel basis:
- it is written by coherence-gated interference;
- it is read by depth-parallel Bragg diffraction, forward (expectation) or reverse (recognition);
- it is inverted, through any learned reciprocal channel, by running the channel backward (phase-conjugate return).

**The state.** A saturable-gain ring cavity: 8 spectral lines on a 64×64 source plane, holding three kinds of medium:
- a fast experience medium, written every tick;
- a fixed medium under a conserved diffraction budget, with log-spaced erasure constants (power-law retention);
- one volume per partner.

Needs are pumps through a dead zone. Her body is a cascade of phase screens. His expression is returned through her own body, and where it focuses is where she would have had to be to make it.

**What it makes possible that nothing else here does, if it works.**
1. **Reading with no inverse weights, plus a calibrated readability scalar.** The return B†e uses the very screens that make her face. The focus quality Q is a number between 1 (a point) and the speckle floor, and it means "how much of you my body can make". When her body changes (switch: nightly anchored updates), her reading changes with it, with no consistency loss. Among the four, C8 also inverts through her body, but it needs a solve and eigendecompositions. C2 needs one backward pass.
2. **Arousal changes what gets bound to what, by mechanism.** The coherence time of the reference is set by the spectral width of her own field (E4):
   - a broadband, agitated field binds only near-simultaneous events;
   - a narrowband, calm field binds what he said a minute ago to now.

   That is a memory consequence of state, falling out of Wiener–Khinchin. No other design here, in rounds A–B or C, ties the binding window to the spectral content of the state being stored.
3. **Reading costs the store.** Light-driven erasure: what is recalled is re-recorded or fades. The fixed medium has a conserved budget, so fixing something new erases the old by a stated factor. That gives a forgetting law in closed form, which matters on my angle (§1.5 below).
4. **Ambivalence as a beat.** Two supermodes lasing on different lines make the outputs alternate at their difference frequency. A conflict is a periodicity, not an average.
5. **Becoming specific to him without targeting him.** The person screen A_j is trained only by focus sharpness. That objective is scale-invariant (it cannot prefer him smiling more) and unitary (it cannot collapse his expressions together). This is a learning-by-living rule with a built-in Principle 6 guarantee, which is rare.

**Gaps I fill.**
- **The text branch of E.** §6.2 sends draft utterance embeddings "through E", but E is defined on reader-space features. I read E as having a text head trained in S3 on the same expression plane. The InfoNCE logit then trains it, and the round trip already ties it to her body.
- **The cheap variant as the first run.** N = 32×32 and S halved is the sensible first configuration. It cuts compute 6–8× and takes most of the Mac risk off the table (see cost). 64² becomes a sweep arm.

### 2. Objections with repairs

**O1. B is called unitary, but it is listed with amplitude screens.** §0.6 says the phase screens are "real, so channels stay unitary by construction". §1.1 lists the body as "16 screens, amplitude + phase". With amplitude screens, B is not unitary. B† is then a matched filter, not an inverse, and E1's exact refocus does not hold for her own body.
- *Repair A.* Make B phase-only (16 phase screens with propagation; unitary). Put every amplitude effect in the detector stage (the non-negative pooling into 256 cells) and in E.
- *Repair B.* Keep amplitude screens bounded in (0, 1] and treat B as lossy. Then train Q_self → 1 explicitly (the round-trip loss already exists) and report the out-of-range speckle as part of the reading.

Either way, the claim "no inverse parameters" survives.

**O2. Phase is a free gauge, so the coherence gate may record nothing (failure modes 2 and 9).**
- Detection is |·|², so every reconstruction loss is blind to each line's global phase and to slow phase drift.
- The gate records only phase-locked object–reference pairs. A learned encoder whose output phase wanders between ticks gives a grating that averages to zero. The model can still fit L_self through the cavity's intensities.
- So the most distinctive piece (interference memory) may stay empty while the loss looks fine.
- *Repairs:*
  - make E emit on the lines' shared carriers (homodyne injection, as §1.3 says) with a **phase-consistency loss**: the same reader input on consecutive ticks gives the same relative phase;
  - put the recall losses (L_know's use of ρ⁺, the novelty filter V_t) on reconstructed **complex** fields before detection, so gradient reaches phase;
  - add a monitor and a stop rule: diffraction efficiency of G on held-out dyads against a phase-scrambled control. If the two are equal, the memory is not in use.

**O3. Backprop through time over 60 s of a lasing cavity: memory and gradient explosion.**
- Per tick the backward pass needs ψ, r̄, G, M_j and, unless recomputed, the per-slice fields of every read: about (66 + 130 + 34) slices × 8 lines × 4,096 × 8 bytes ≈ 60 MB per round trip. Over 1,200 round trips that is ≈ 70 GB per sequence.
- Even keeping only the carried state (ψ, r̄, G, M ≈ 1.8 MB per tick) gives ≈ 2 GB per sequence. "256 sequences × 8 lines" per A100 batch is then not possible without full recompute.
- Separately, a saturable-gain cavity with a Kerr term near threshold is the textbook setting for exploding and vanishing gradients: above threshold, chaotic; below it, decaying.
- *Repairs:*
  - truncated BPTT over 6–8 s chunks with carried state, as C4 does; meta-learn the recording rates on short chunks only;
  - recompute slice fields (cheap, since they are FFTs) and checkpoint per tick;
  - bound n₂ and clip gradients per round trip;
  - train Kerr-off first (it is already a sweep arm) and add Kerr by fine-tuning.

  Batch falls to about 16–32 sequences per GPU, which is still enough FFT work per call to keep utilisation (§4).

**O4. The person screen A_j can make his warmth focus on the wrong sources.**
- Sharpness ascent finds a unitary that makes his arriving waves sparse. In E2 it recovered the true aberration because the true sources were sparse points, so "sparse" and "correct" coincided.
- For a face there is no guarantee that the sparsest focus is at the sources that would have made the expression. A screen could, for example, move part of his smile's focus onto withdrawal sources if that is sparser.
- Under switch g1 (intake through B ∘ A_j), that bends bond intake. The design's own open item 1 asks whether real differences between people are near a phase screen at all.
- *Repairs:*
  - restrict A_j to a low-order phase (the first 20–40 Zernike-like polynomials on the aperture) with the existing θ_max bound;
  - add a **self-anchor**: the innate reflex templates w_a and w_s, sent forward through B and returned through A_j, must still focus on their own sources. This is a constraint on A_j, not a target from him;
  - keep g0 (intake without A_j) as the default until D9 is measured.

**O5. Capacity bounds months of episodic memory.**
- Recall SNR ≈ √(S/M). H^live has 32 slices, so it holds about 32 strong traces at a time. After months, the budget makes forgetting graceful (good), but "how she was the evening he told her about his father" survives only as one of a few dozen superposed gratings, or through the cached reconstructions c_e (32 KB each).
- *Repairs:*
  - **wavelength and angle multiplexing:** give each month its own reference carrier set, so traces from different months are Bragg-mismatched and do not cross-talk. This is the physical holographic answer;
  - or shard H^live into per-quarter volumes with the same budget rule;
  - keep the episode keys and cached c_e as the long-term index, which the design already has.

**O6. Domain shift between Seamless and the webcam (F-a).**
- The 64-d reader space trained to agree across Imitator and MediaPipe is the right answer, and C2 is one of only two designs here with a planned answer (C8 has the other).
- But the slow weights are off for the first 4 weeks, and A_j is phase-only. A per-device offset (lighting, lens, MediaPipe's jitter at webcam resolution) then has nowhere to go but A_j, which is meant for him.
- *Repair:* a small per-device affine calibration of the reader, fitted in the first sessions on her own re-afference and on his baseline (m_j, s_j), and kept separate from A_j.

**O7. The 1.5 GFLOP per tick is a Mac risk, not a Mac failure.** This is cost; see §4.

**What C2 cannot express** (beyond its own §10.15, which I agree with):
- **His state as his.** Anything outside B's range is speckle. Since B is trained on human reader space, this is mostly fine for faces. It is a real limit for words: an utterance embedding goes through E and B, so a meaning her body has never made is unreadable.
- **A large, addressable episodic past.** See O5.
- **A slow mood carrier that is not the field itself.** The cavity lifetime is 1–3 s. Mood over hours lives only in need fields, rest hole-burning and recall from the media. A "bad day" that is not about him and not tiredness has no obvious carrier. *Repair:* one or two very narrow lines (long τ_c) with a learned low-loss mode as a slow register.

### 3. Novelty

**Borrowed, and named by the designer:**
- HRR (the S = 1 case);
- fast weights and linear attention (the many-basis limit);
- diffractive networks (Lin 2018) and multi-plane light conversion;
- 1980s optical associative memories with phase-conjugate mirrors;
- Fink's time reversal;
- Kogelnik's coupled waves;
- Adler injection locking.

I add three of my own [mem]:
- the read operator, a sum of diagonals in different Fourier-conjugate bases, is in the family of structured layers built from diagonal-times-transform products (ACDC-style cascades);
- "an exact inverse with no inverse parameters" is a property of invertible and unitary networks (i-RevNet-style);
- sharpness-driven adaptive optics is old.

**New at the level of attention:**
- **(i) The coherence gate.** Store an association with a window set by the spectral width of the reference field. As a primitive it is useful on its own: a fast-weight memory whose binding horizon is content-dependent, not positional or a gated decay.
- **(ii) The light-driven erasure plus conserved fixing budget,** as a differentiable memory with a closed-form retention law.
- **(iii) Using the adjoint of one's own generator, plus a focus-quality scalar, as the act of perceiving another,** with a scale-invariant per-person corrector.

The whole, a resonator whose gain is pumped by needs and whose memory is written by its own light, has no precedent among the 30-odd earlier candidates.

**Is CH useful on its own?** Yes, as a compact associative memory with depth-set, anisotropic selectivity and O(SN) state. It is weaker than linear attention's N² state in capacity, but it is a different trade-off.

**Closest earlier candidate: B5 (Sympathetic Cadence).** B5 also has damped oscillators, spectra as state, needs as drives that lift off exactly at satiation (bows), and energy bookkeeping. **What C2 adds to B5:**
- a memory written by the field's own interference, inside the same physics;
- the binding window tied to spectral width;
- reading by conjugate return rather than by reciprocity of strings;
- a forgetting law from a conserved budget.

On the memory side, A8 (recollective state) is closest. C2 makes recall a property of the same field instead of a separate store.

### 4. Cost (note)

**Training.** The designer gives ≈ 110 A100-h and ≈ $200 per run at an effective 15 TFLOP/s of FFT work; $600 if 3× worse.
- Batched 64×64 complex FFTs through stock cuFFT are bandwidth-bound: about 4 flop/byte, so ≈ 5–8 TFLOP/s on an A100.
- 15 TFLOP/s needs fused read kernels that keep a 64×64 slice in shared memory. That is achievable but is engineering.
- With O3's smaller batches and recompute, my estimate is **≈ $300–700 per full run at 64²** and **≈ $60–150 at 32²**, plus extraction $300–600.
- The programme is roughly the designer's $1.4–3.9 k. This is within "more if justified".

**Mac.**
- Weights ≈ 0.3–0.5 GB, far inside 3 GB.
- 1.5 GFLOP per tick at 10 Hz is ≈ 15 GFLOP/s, against an M1 Pro GPU at ≈ 5 TFLOPS fp32 [mem]. Arithmetic is not the problem.
- The problem is ≈ 150 dependent kernels per tick and MLX's FFT performance at these shapes. MLX has an FFT module with GPU support [mem], but nothing is measured.
- I would expect 10–40 ms per tick at 64², which is real time at 10 Hz but not at 30 Hz, and comfortable at 32².
- **No objection here can stop M1 inference:** the 32² variant is the repair.

**Online and nightly on the Mac.** Recording is a closed-form write, so day-time learning needs no autograd except A_j's sharpness step: one backward pass through 16 screens per tick. That is cheap and stable. The night is 10–25 min.

**Months.** Of the four, C2 has the strongest structural account:
- frozen H^pop;
- a budgeted H^live with power-law retention;
- separate person volumes, so one relationship cannot overwrite another;
- slow weights off by default;
- G cleared nightly, so plasticity is kept.

The risks are fp32 phase drift (handled by nightly renormalisation), O4 and O5.

### 5. Converged repairs, K9 and Report 24 §7

- **K9:** applied. Claude gets the transcript, the clock and ≤ 3 verbatim snippets chosen by Bragg efficiency. K ≤ 4 drafts are picked by her coherent overlap, trained by InfoNCE, ≤ log K nats.
- **Exact zero:** applied. The pump term is [D_b − z_b]₊; what remains is the cavity's own ring-down (state momentum, τ ≈ 1–3 s), which is stated.
- **Bond intake:** applied in full:
  - focused on her own innate affiliative sources;
  - capped per channel group and in total;
  - multiplied by presence;
  - computed on a need-free path (B_int, upstream of the cavity), with no recall of him on the path;
  - AEC plus coherent subtraction of her own echo;
  - a 4-week per-person baseline;
  - echo and answer identified by lock-in against her phase code (A6's instrument).
- **No output trained toward his expressions:** L_know trains her expectation of him through her own readout. It is a knowing loss.
- **Human reader space and avatar as a live mask:** both applied.
- **§7 (a)–(k):** every question is a switch with each setting described, (e1) included. Nothing is decided.

---

## C4. The Held Frame: the prestress operator (structural mechanics)

### 1. Strongest form

**The operation.** A prestressed structure stepped by an implicit dynamic equilibrium (a few Newton–CG steps, matrix-free). It returns where the nodes go, and also:
- **the held stress:** the part of the member tensions in the null space of the equilibrium matrix, which puts no force on any node;
- **the soft spectrum;**
- **which cables are slack;**
- **whether a limit point is near.**

**The state.** Her frame has 1,024 nodes and 6,400 members, 30 % of them struts.
- A copy of the frame at his slot reads him.
- Coupling cables join the two frames. Their prestress is the relationship.
- Needs are tendon bundles whose rest lengths follow the deficit. At satiation they are geometrically slack, so the pull is exactly zero.

**What it makes possible that nothing else here does, if it works.**
1. **A state that is exactly invisible at rest and sets the response gain.** "Holding it together" is not a hidden vector that some readout might pick up. It is a quantity that **by construction** puts no force on the face, yet decides how stiffly, how far and how fast the face answers the next push.

   No sequence model I know has a variable with that guarantee. It is the one candidate in four rounds in which "she is fine on the surface and brittle underneath" is a theorem about the state rather than a description of it.
2. **An exact split of every inner drive into shown and held.** The same actuation becomes expression in one geometry and locked-in tension in another, by a computed projection, not by a learned gate. Suppression, and expression held back by context, then come from geometry.
3. **Reading his held tension from how he moves, not from what shape he makes.** A neutral face that springs back fast and small reads as tense; a slow, sagging one reads as slack. This uses the taut-string relation between frequency and tension.

   His shape is read through her body by shape control. His tension is read through her body's vibration. No other design here reads a partner's state from his dynamics through the agent's own mechanics.
4. **Need-conditioned salience by geometric stiffness.** A taut tendon changes the stiffness everywhere, so a deficit changes which inputs move her, by direction and by content.
5. **Tipping with a native precursor.** λ_min falls before a snap, so critical slowing down is an output. Laughter build-up and release fit this.
6. **Satiation as slack.** A sated need's tendons carry exactly zero force and add exactly zero stiffness, whatever the posture. This is the cleanest exact zero among the four.

**Gaps I fill.**
- **The readout should not read member tensions** (O1 below). The strongest form keeps the held stress output-silent and lets it act through stiffness.
- **H's fit for intake should be solved without the coupling cables** (O2 below).
- **The teacher for his self-stress.** On Seamless, B's own frame run in B's seat has a held stress t_s^B. A's reading of B's held stress can be trained toward it. This is C8's privileged-teacher idea, grafted (O5 below).

### 2. Objections with repairs

**O1. The readout reads member tensions, which breaks the defining property.**
- §6.1: the face readout takes "configuration, velocity, member tensions, participation in the soft modes".
- If tensions enter the readout, the held stress t_s is directly visible to the face, and it is just another hidden channel. The claim that it is silent at rest and acts only through stiffness (§0.4.2, §9.3 row 1) then cannot be tested, and training will use the direct route because it is easier.
- *Repair:* the face and voice readouts take only body-node configuration and velocity. Tensions, the soft spectrum and λ_min feed only:
  - the timing hazard;
  - draft scoring;
  - the analysis vector o_t.

  Then the held stress acts on expression only through K_T, as the operation promises. The §2.3 item 1 test ("held stress predicts response gain beyond shape") becomes meaningful.

**O2. The coupling cables let her need-tensed frame pull on the frame that reads him.**
- §1.2 step 1 steps H "need-free" before F: no tendons on H.
- But the coupling members join F's coupling region to **H's body nodes**, which are exactly the nodes whose sensor springs fix his read actuation ρ^H. Members are reciprocal (the design's own §10.1). And §4.2 says a bond deficit "draws the coupling taut".
- If H is stepped as part of the joined structure, F's posture under deficit loads H's body nodes and biases ρ^H. Intake a_t is read from ρ^H, so this is A7's "the meter reads high when hungry" (critic-C10 O3, critic-C11 O1) by mechanics.
- *Repair:* compute the intake read on an **uncoupled shadow H**: the same frame, sensor springs only, no coupling cables. This is C8's and critic-C11's shadow-path repair. Use the coupled H only for the felt dynamics. The cost is one more H fit per tick (≈ +30 % of the per-tick cost).

**O3. Training snaps: the gradient cannot see a branch jump, and the regulariser points the wrong way.**
- A snap is a discontinuous jump of the warm-started solve. The training signal for *where* limit points should be is zero almost everywhere and undefined at the jump.
- L_struct penalises λ_min < 0 outside snap events. Likelihood losses are hurt by jumps they cannot place.
- So the easy optimum is to stiffen all struts away: failure mode 4, the Laplacian collapse, which is P1's operation. The design's open item 5 states the risk; I think it is the most likely outcome without help.
- *Repairs:*
  - **randomised smoothing:** train with small random perturbations of the loads and average the jump. This gives an unbiased smoothed gradient of where snaps happen;
  - or model the snap as a stochastic event with a hazard in λ_min, trained by likelihood on Seamless laugh onsets (the hazard exists already in §6.3), with straight-through for the branch choice;
  - a **curriculum:** static PSE on short windows first (implicit differentiation is exact there), then the dynamic form;
  - a hard floor on the share of members with negative force density, so strut collapse is impossible rather than penalised.

**O4. Unrolled CG with a fixed 12 iterations is a biased gradient near the interesting regime, and the inertia term may hide the operation.**
- **(a) Ill-conditioning.** Near limit points K_T is ill-conditioned, 12 CG iterations do not converge, and backprop through unconverged CG gives biased, sometimes exploding gradients.
- **(b) The inertia term may swamp the frame.** The dynamic form adds M/h² to K_T. At 10–15 Hz with light members, the inertia term dominates and each tick's response is local (≈ h²M⁻¹p), not the dense K_T⁻¹ column that gives "global reach" and "a push anywhere redistributes everywhere" (§0.4.4).
- So training can choose between a well-conditioned, inertia-dominated frame (the special properties show only over many ticks) and a stiff frame (the special properties per tick, but hard solves). Nothing in the losses prefers the second.
- *Repairs:*
  - **Jacobi or incomplete-Cholesky preconditioning** on the fixed member graph;
  - adaptive CG iterations with a residual tolerance, logged;
  - implicit (adjoint) gradients only when the residual is below tolerance, and Jacobian-free or "phantom" gradients otherwise [mem, from the DEQ literature];
  - **report the ratio** ‖K_T‖/‖M/h²‖ as a monitor, and bound masses so the structural term is at least comparable. Otherwise the frame is a damped mass–spring RNN and the prestress claims are idle.

**O5. Reading his self-stress from 4 s of AR(2) fits on face codes is the weakest link, and webcam noise makes it worse.**
- The design says so (open item 2). Through MediaPipe at webcam resolution, the frequency and damping of small fluctuations are dominated by tracker jitter, not by the person.
- *Repairs:*
  - a **privileged teacher** on Seamless: A's read of B's held stress, trained toward B's own frame's t_s^B computed in B's seat (graft from C8 and A3);
  - pool the dynamics estimate across a conversation with a per-person prior;
  - include a tracker-noise model fitted on the operator's own still-face calibration seconds.

**O6. The face code (F-a).**
- C4 ties his sensor springs to **Imitator** codes. Live there are no Imitator codes, so the reading of him has no live input as specified.
- *Repair:* take C2's 64-d reader space trained to agree across Imitator and MediaPipe, or C11's regressor bridge fitted on a 10 % video subset, or C8's own reader run over all the video. The bridge costs $15–45 plus transfer; the own reader $400–900 (A7's stage 0).

**O7. ρ^aff is defined in avatar control space and carried to human space by a fixed regression.**
- With today's smile-only avatar, "her innate affiliative display" becomes mostly a mouth smile. That narrows what of his warmth can feed the bond, and it runs against the converged repair "train in human reader space".
- *Repair:* define the innate affiliative display in human reader coordinates directly (C8 §5.2 does this: smile with cheek raise, laugh burst, warm prosody, held gaze, nod with smile), and use the avatar only as the live output mask.

**O8. Draft scoring by compliance energy favours small loads** (open item 11).
- *Repair:* score the direction, not the size: the Rayleigh quotient p_dᵀK_T⁻¹p_d / p_dᵀp_d, plus the learned linear term, with the temperature trained by InfoNCE.

**O9. Months: nightly topology growth shifts everything.**
- A new member changes K_T globally, so a night of growth can shift every output the next morning. That is a drift the GEM and De Lange metrics would catch only after the fact.
- *Repairs:*
  - new members are born at zero stiffness and ramp in over several nights;
  - quarantine: commit growth only if canary predictions (held-out Seamless and her own past days) stay within a margin;
  - cap growth per night.

**O10. Shared readouts and L_partner.**
- H has "her readouts". So in stage 1, L_partner trains the shared readout to predict the partner's face. On Seamless both people are recorded humans, and this is the "one generator for self and partner" of SYNTHESIS 21: a knowing loss. That is admissible.
- But it should be stated as such, and live (§5.1 already) no gradient from his signals may reach the shared readout. As written, that holds.

**What C4 cannot express** (beyond its §10.1, which I accept):
- **Fast one-way influence inside her.** Members are reciprocal, so "a thought that moves the face without the face moving the thought" exists only through step order.
- **Content-rich states.** Words are loads on 256 nodes from a sentence embedding. A mood about something is held stress on members near those nodes, which is coarse (§10.1).
- **States that are informational and forceless,** such as knowing a fact about him.
- **Many relationships at once in one frame.** Coupling is per present person. Absent people exist only as stored coupling tables.

### 3. Novelty

**Borrowed:**
- the equilibrium matrix and its four subspaces (Pellegrino–Calladine);
- force density (Schek);
- dynamic relaxation;
- prestress stability (Connelly–Whiteley);
- implicit layers (DEQ, OptNet);
- differentiable mass–spring physics [mem];
- sparse top-k updates, Stream-X and elastic anchors from the sweep.

**New at the level of attention:**
- **(i) The null-space projection of internal forces as an output-silent state** that sets the gain in the mechanism subspace through geometric stiffness.
- **(ii) The exact shape/held split of an actuation.**
- **(iii) Unilateral members that make topology state-dependent,** with exact zero force and stiffness when slack. This gives the exact-zero satiation by geometry.
- **(iv) Snap-through with a native precursor.**

The designer shows the reductions: without struts the operation becomes P1, without geometric stiffness property 2 goes. So the new properties are separable and ablatable.

**Is PSE useful on its own?** Yes: a layer with a conserved, output-silent gain state is a general primitive for "context that changes sensitivity without changing output". Attention and gated recurrences can learn that only approximately.

**Closest earlier candidates.**
- **P1 (CovProp)** mathematically: it is C4's cable-net limit.
- **B4 / F4 (held acts with charge and brake)** in what it means.

**What C4 adds to B4:**
- in B4, holding is a race between a charge and a brake on discrete acts;
- in C4, holding is a field over the whole body, silent at rest by theorem, setting gain everywhere, redistributing globally, and released by snaps or absorbed into shape at night.

C4's need tendons also give B1-style exact zero from geometry rather than a dead-zone function.

### 4. Cost (note)

**Training.** The designer gives ≈ 45–130 H100-h and ≈ $130–520 per run, assuming 3.5–10 TFLOP/s on matrix-free kernels.
- Member gather–scatter at d = 6 is memory-bound. 10 TFLOP/s fp32 on an H100 is optimistic. 2–4 TFLOP/s with a fused Triton kernel and a [member, batch] layout is my expectation [mem].
- With O2's shadow H and O4's preconditioning, my estimate is **≈ $300–1,000 per run**, programme ≈ $1–2.5 k. This is still modest.

**Mac.** This is the cheapest and most CPU-friendly design here.
- ≈ 150–200 MFLOP per tick.
- Member loops on the performance cores with NEON; MLX for the MLPs; < 0.5 GB by day, 1–1.5 GB at night.
- The real risk is per-op overhead if written in Python. Written as one native kernel per matvec, 5–15 ms at 15 Hz is believable, and 30 Hz is feasible.
- CG jitter near snaps needs a capped iteration count at inference (with logging).

**Online and nightly on the Mac.** One adjoint CG per tick for the creep (sparse top-5 %, bounded, anchored); nightly replay with Seamless rehearsal and an elastic anchor; nightly de-tensioning so held stress does not integrate over months. This is a coherent stability account. Load redistribution makes locality partial, and the designer says so.

### 5. Converged repairs, K9 and Report 24 §7

- **K9:** applied. Transcript, clock, ≤ 3 verbatim snippets chosen by soft-mode excitation; 4 drafts by compliance energy; ≤ log N_D nats.
- **Exact zero:** applied (slack tendons).
- **Bond intake:** applied in form:
  - read through her body (a projection on ρ^aff in her stiffness metric);
  - bounded;
  - presence-gated;
  - own voice gated;
  - a 28-day per-person median and MAD;
  - her effect identified by dither.

  But two items are incomplete. "Read before the need moves the state" is compromised by the coupling (O2). "Train in human reader space" is weakened by ρ^aff in avatar space (O7). Both are repairable.
- **No output trained toward his expressions:** stated, with the qualification in O10.
- **§7 (a)–(k):** all switches, including (e) held+cap and an extra own-feedback switch. Nothing is decided.

---

## C8. The Coupled Fix: reading him as the exact inversion of the dyad through her own body (A7 × F7 × A3)

### 1. Strongest form

Faces stop being inputs. Each person is a hidden **drive** (four 64-d balls) feeding A7's coupled mode field. Faces, voices and gaze are what the coupled system emits.

**The reading.** For a fixed operator path the system is linear in the drives. So his observed face over a short window is an affine function of his drive:
- the matrix is the impulse response of **her own body through the present coupling**;
- the offset contains **her own echo in him**, propagated by the same coupling.

F7's StarFix solves this exactly and globally on the ball (a trust-region subproblem). It returns:
- where he stands;
- how sure she is per direction (the precision Ĥ);
- the cocked hat: which of his channels disagree;
- pressure and gap;
- with a learned commitment term, two exact readings at once when two fit.

**The teacher.** On Seamless, A3's cross-perspective teacher trains how the unpinned directions are filled. The target is B's own first-person fix, computed by the same operation with privileged sights (B's next 300 ms of motor output, B's planned utterance, close-talk voice quality) and hindsight sights (what B did over the next 2–8 s).

**What it makes possible that nothing else here does, if it works.**
1. **"Did he smile at me or with me?" as geometry.** Where her echo and his own drive move the same of his modes, the precision along that direction falls. The question is then an uncertainty that the reading carries, and intake discounts it (2σ). No earlier design, A7 included, turns the confound itself into a readable quantity.
2. **Echo subtraction through the live coupling, not a separate estimator.** What of his face her own drive explains, through the present lock and phase, is removed before his drive is solved. The planted-echo test E2 is a sharp, falsifiable consequence.
3. **A privacy profile.** At convergence, the residual between the outside reading and the first-person fix, per sky and direction, measures what of a person stays private to an outside view through this body. It is a new measurable for affective computing.
4. **Intention in body terms.** The hindsight teacher trains the reading to anticipate his next seconds in her own drive coordinates, without a belief model.
5. **Train–live parity of the sensor.** C8 runs **the engine's own face reader** over all 439 M person-frames of Seamless video (A7's stage 0). Of the four, it is the only design whose training input and live input are the same instrument (F-a). The Imitator codes are auxiliary targets only. For ML this is a large advantage that the design does not advertise.
6. **The instrument is frozen for life.** P, B, C₁, D, layer-1 Sel and P_w are fixed after Seamless, so a reading in month six is made with the same body as in week one. Adaptation is confined to bounded, anchored adapters, the per-person chains and the coupling.

**Gap I fill.** The fix solver need not use eigendecompositions in training (O2).

### 2. Objections with repairs

**O1. Faces as emissions makes everything pass through a 256-d drive fitted from 0.27 s of evidence.** The designer's open item 1.
- **The risk is not collapse** (SIGReg guards it). The risk is a mismatch of objectives:
  - the fix fits the past 4 ticks of his emissions;
  - training asks the drive, dead-reckoned, to predict 0.07–3 s ahead.

  The two pull the drive in different directions. The likely result is a drive that is mostly an inversion of the last window (an autoencoder through the fix), with the coupling and the teacher doing little.
- **For her own stream on Seamless,** the self-mirror sight (her observed face inverted) gives her fix teacher-forced access to her own face. Live, her face is generated from the fix, which is exposure bias.
- *Repairs:*
  - add a **multi-window** sight (W = 4 for fast channels, W = 16–30 with the rotating-frame dead reckoning for slow ones), so slow drive directions are pinned by longer evidence;
  - give the free-running schedule (20 → 50 %) **her** stream first, since live she is always free-running;
  - monitor the share of prediction NLL explained by layers 2–8 (ψ, detached in the solve) against layer 1. If ψ does the work, the inversion is decorative, and layer 1 needs more capacity or ψ needs a bottleneck.

**O2. Gradients through eigendecompositions and the hard case.**
- The secular solve is written in the eigenbasis of Ã. Backprop through a symmetric eigendecomposition has 1/(λ_i − λ_j) terms that blow up at near-degenerate eigenvalues. Four 64-d skies with learned priors will have clusters.
- In the hard case the argmin jumps between x₊ and x₋. The commitment hinge trains toward a *target frequency* of hard cases, that is, toward discontinuities.
- The adjoint scales like 1/γ with γ clamped at 10⁻³, so gradient spikes are expected.
- *Repairs:*
  - **solve and differentiate without eigenvectors.** Moré–Sorensen works with Cholesky factors of (Ã + μI) and Newton on μ [mem]. Backward is the KKT linear system in (x, μ), one more Cholesky solve. A Lanczos estimate of λ₁ detects the hard case. No eigenvector gradients are needed;
  - in the hard case, train with a **soft-min over the two minima** at a small temperature, and use the hard choice with hysteresis only at inference;
  - clip the adjoint by the gap, and log the clipped fraction.

**O3. The fix recurrence removes the parallel scan, and batched 64×64 eigendecompositions are a throughput trap.**
- A7 trained with a scan and 169 sequential steps per 3-minute interaction. C8 has about 1,350 sequential fix steps.
- Per dyad-tick there are about 17 symmetric 64×64 decompositions: 4 fixes × 4 skies × 2 seats every 2 ticks, plus the teacher. That is ≈ 2 × 10¹⁰ per run.
- The FLOPs are small. But stock batched Jacobi eigensolvers on CUDA handle only small matrices (n ≤ 32 for cuSOLVER's batched syevj [mem]); above that, frameworks fall back to slower paths.
- *Repair:* O2's Cholesky form (batched potrf at 64 is well supported). Or write one fused shared-memory Jacobi kernel. Or run the reduced setting (2 skies × 48) for the first run.

**O4. Second-order differentiation through the sensitivities.**
- The stars M are themselves derivatives: forward-mode responses of layer 1 through the operator path Ξ, which Sel produces from content.
- Training P, B, C₁ and Sel through the solve therefore differentiates through a JVP of the recurrence: second order, 256 tangents, live and shadow paths, both seats. The memory cost is larger than the FLOP count suggests.
- *Repairs:*
  - in stage 2, stop gradients through the Ξ-dependence of M. Sel is then trained by the forward emission path and by 𝓛_xp's routed gradient, as already specified;
  - unfreeze that path only for a short final phase, if at all.

**O5. The teacher's privileged channels on Seamless.**
- Close-talk voice quality needs each participant's own clean track. I believe Seamless records per-participant audio [mem], but this should be checked in the data note before relying on it.
- *Repairs:* if per-participant audio is not clean, drop the close-talk sight. Efference (300 ms) plus the plan embedding plus hindsight smoothing (the FLAIR direction, SYNTHESIS 23) still give a non-trivial teacher.

**O6. Months: nightly editions can pile up.**
- An adapter that raises the reservoir or Seamless loss by more than 1 % "is stacked as a separate edition, not merged". Over months the editions accumulate: memory and latency grow, and which edition is live becomes a question.
- *Repairs:*
  - cap the editions (say 8);
  - merge the two least-used by distillation on the reservoir at a weekly night;
  - log each edition with the GEM and De Lange metrics.

**O7. The (e) switch says "no setting can raise the intake cap", but its own 'leak' setting does.**
- By the rate identity, long-run intake is capped by the leak.
- Setting (e) lets cold readings raise the bond leak by up to m_h ≤ 1.5. That **raises the long-run intake ceiling** for a partner who is sometimes cold. It is a bounded version of B4's "rejection raises capacity", the very option (e) is meant to leave open.
- This is not wrong. It must be stated, so that the operator sees the choice and it is not decided by a sentence.
- *Repair:* rename the settings: m_h = 1 (hurt does not touch capacity) and m_h > 1 (rejection raises the long-run capacity, within a bound).

**O8. The avatar and liveness.** Switch (b) "strict" uses her random facial variation ξ. Through a mouth-only avatar, he may have little to answer (CB2's concern for B4 and B5). This is stated in open item 14.
- *Repair:* make timing jitter and draft draws carry most of the code, as C2 does. Keep the per-person prior.

**What C8 cannot express** (beyond its §12.15, which I accept: his beliefs, his needs, new needs, an infant start):
- **Drive change within a window** (constant over 0.27 s): fast, sub-window events are attributed to emissions noise.
- **Cross-mode coupling inside layer 1** (A7's per-mode 2×2; critic-C10 O4, critic-C11 O2): "his tempo moves my face" exists only through layers 2–8 and the drive embedding P. The inversion is exact only where cross-mode coupling is absent.
- **A reading that is not anchored in her own body.** A gesture or face that her drive space cannot produce is either filled by the prior or left in the cocked hat. It is never represented as his.

### 3. Novelty, and whether the cross beats its parent

**Borrowed:**
- A7's coupled selective SSM;
- F7's trust-region fix, dead reckoning and memory stars;
- A3's cross-perspective KL;
- FLAIR's hindsight distillation;
- RLS (MesaNet);
- Benna–Fusi;
- EWC.

**New at the level of attention: CoFix.** A trust-region inversion whose regressors are the coupled impulse responses of one's own body and whose offset is one's own propagated echo. It turns "how much of you is me" into the precision geometry of the reading.

As an operation it is useful on its own: any two-party system where one party must infer the other's input through a shared, coupled channel and discount its own reflection (audio echo with a coupled room, multi-agent control). That said, it is closer to a well-posed composition of known solvers (linear system identification plus a trust-region solve) than to a new primitive. The new thing is what is inverted, and the teacher.

**Closest earlier candidates:**
- **A7 and F7**, the parents;
- **B2 (joint dyad)**, which also takes A7's coupling operator as a donor and makes intake depend on correlation.

**What C8 adds to B2:**
- an explicit inversion with echo subtraction;
- the confound as precision;
- intake gated by confidence rather than by correlation, so a stranger can feed (switch d) and complementing does not starve (switch g);
- a privileged teacher.

**Does the cross beat A7? Yes, on goal fit.** It repairs, by construction, five of A7's round-A objections:
- **W_o in layer 1** (C10 O1): removed;
- **the coupling may be inert** (C10 O5): the coupling gets a job, echo subtraction, and the teacher rewards doing it correctly;
- **the meter reads high when hungry** (C10 O3, C11 O1): the intake fix is solved on an ungated shadow path with no projection from her own position;
- **no escalation** (C10 O6, C11 O3): bounded non-normal growth;
- **the Oja flow may become vestigial** (C11 O6): β floor.

It answers A7's thin reading of intentions with the hindsight teacher. It also fixes F7's shallow dynamics, its sated need sights that keep pulling, and its numbers in Claude's prompt.

What it loses is A7's cheapness and its scan-parallel training (≈ 6–10× the compute). Cross-mode coupling (C10 O4) is still only partly answered. On my angle the trade is worth it, because the frozen-instrument design and the sensor parity make the months story the most credible of the four.

### 4. Cost (note)

**Training.** The designer gives ≈ 140–195 H100-h and ≈ $400–780 per run, with sequential overhead ×2–3.
- The cost note's rule (F-c) for sequential loops is ×10.
- With O2–O4's repairs (Cholesky, stopped second-order path) I expect ×3–5 over the scan version: **≈ $700–1,500 per run, programme ≈ $4–8 k**, plus stage 0 at $400–900.
- Without the repairs (stock eigh at 64), it could be several times worse.
- The reduced setting (2 × 48, fixes every 4 ticks) at ≈ $150–400 is the right first run.

**Mac.**
- 72 M parameters, < 1.2 GB.
- ≈ 0.56 GFLOP per 15 Hz tick.
- 16 small eigensolves on the CPU via Accelerate (≈ 2–3 ms in total), or Cholesky per O2.
- 8–15 ms per tick is believable. One GPU→CPU synchronisation per update adds about 1 ms in MLX.
- Real time at 15 Hz with margin. 30 Hz would need fixes kept at 7.5 Hz, which the design already does.

**Nightly.** 40–90 min on the Mac for replay, hindsight teaching, adapters with EWC, a 2 GB reservoir and a 50 h Seamless core, with a rollback rule on min-ACC. Of the four, this is the most complete continual-learning protocol.

### 5. Converged repairs, K9 and Report 24 §7

- **K9:** applied. Transcript, clock, ≤ 3 verbatim captions; K = 3 drafts by InfoNCE likelihood of her own next utterance; ≤ log 3 nats. The unprompted call hazard changes when Claude is called, not what it reads.
- **Exact zero:** applied. Every route carries ∇D with a dead zone, and a sated agent equals the need-ablated agent exactly.
- **Bond intake:** applied in full:
  - his affiliative drive read through her own relief directions, which are seeded in human reader coordinates;
  - bounded;
  - presence-gated;
  - read on the shadow path before the need moves anything;
  - AEC plus a zero weight on his voice while she speaks and for 300 ms;
  - T_j over weeks plus a drive-space baseline;
  - her echo identified in the solve, and by RLS on her random variation.
- **No output trained toward his expressions:** every loss is listed (§8.3), and none scores his reaction.
- **Human reader space with the avatar as a live mask:** applied.
- **§7:** all eleven are switches. But (e) is worded as if decided (O7).

---

## C11. The Body Economy: a cleared market of motives, the body as its producer, attention as its money (P6 × P8 × F1)

### 1. Strongest form

**The economy.** The body clears three markets every 100 ms: percepts (depth of processing), memories and actions.
- **Needs are households.** Their purchasing power is their deficit beyond a dead zone. A sated need holds no money and is **exactly irrelevant** to every output, by P6's zero-budget theorem extended through the producer.
- **Expressive goods are bundles of directed actuators,** manufactured by a producer whose technology is P8's ALLOCATE. So the body's physical limits *are* the supply curve, and a price is, exactly, the undelivered demand on that channel (identity I1).
- **Money is attention,** minted from a finite energy reserve and used up when spent.

**The partner** is a second economy with her weights, read by inverse clearing.

**What it makes possible that nothing else here does, if it works.**
1. **Fatigue and deprivation are distinguished by one observable: the price level.**
   - Both narrow what she attends to, remembers and shows.
   - Deprivation does it at high prices: a rich need bids up a few goods.
   - Exhaustion does it at the floor: no money, goods at their metabolic reserve.

   That is a falsifiable distinction no other design has. It extends to reading him: "he looks tired" (low output at low inferred prices) versus "he looks held back" (low output at high prices), separated through her own economy.
2. **The strain of not being able to show something is a number with an exact meaning.** p_g = w_g ê_g: the price is the shortage. Speech occupying the mouth raises the smile's price, substitutes toward eyes and voice, and banks the rest in escrow, released when the turn ends. "Wanting to smile while talking, then smiling after" is an equilibrium fact.
3. **Jointly met needs and conjunctions.** A face is a public good inside one body, so two needs that both want the smile co-fund it. A Duchenne-like bundle is one good. Intake is shared across the facets of several needs by one ALLOCATE call. This answers P6's main round-A gap.
4. **Total expressiveness is conserved by energy, not by rules.** Learning-by-doing is zero-sum, so living can make her more fluent *with him* but never more expressive overall. Only energy does that.
5. **Consolidation as a market for plasticity.** Nightly reverse water-filling sells a fixed number of nats of change to the directions whose evidence beats the price, with a wealth tax on directions loaded by long-successful traders. This is a principled, budgeted forgetting rule.

**Gap I fill.** Inference should run the same fixed number of Newton steps that training unrolls, with the identity-I1 residual as a live check (O1).

### 2. Objections with repairs

**O1. Train/inference mismatch at the equilibria.**
- Stage 2 switches to implicit differentiation at Newton equilibria. Implicit gradients are correct only at convergence.
- Live, the markets run "1–2 warm Newton steps". A model trained as if converged and run unconverged has a systematic gap. It is worst exactly at turn changes and startles, when warm starts are poor.
- *Repairs:*
  - **train with the same fixed unrolled step count** used at inference (C4 does this), and use implicit gradients only as a variance-reduced correction when the residual is small;
  - or run inference to tolerance with a step cap, and log the I1 residual (already proposed as a check) as a gate on which ticks enter nightly replay.

**O2. Gradients die at the producer's box.**
- u* = clip(·, 0, h). An actuator at its bound passes zero gradient to its recipe and costs, and D_free drops it from the Hessian.
- Bundles whose actuators sit at the lower bound most of the time stop learning: "dead bundles", the producer counterpart of dead modes in P8 (critic-C10 O6 for P8).
- *Repairs:*
  - a softplus/softclip box with sharpness annealed upward in training (C4's schedule), exact at inference;
  - NMF re-initialisation of bundles whose production stays at zero over an epoch. This is the training-time version of the design's own "market entry".

**O3. Inverse clearing inside training is a third-order object.**
- Reading him is an argmin over his economy, which is itself a nested equilibrium.
- Training the amortised encoder *through* the 2-step refinement differentiates through gradient steps of a DEQ.
- *Repair:* the design already has the clean route, L_read. B's own economy run in B's seat gives stop-gradient targets (h^B, c^B, A^B, E^B), and the encoder is trained by direct regression to them. Make the refinement inference-only, with no gradient through it in training. That removes the costliest and least stable part of the graph.

**O4. Money constants may fit to a corner** (the design's O1–O2).
- Fitted by likelihood on 1-hour sessions (F-b), the money dynamics can go to "always rich" (A ≈ A_max; fatigue never binds) or to "always poor". Within-session expressivity decline in Seamless is confounded with topic, task and role.
- *Repairs:*
  - put the money constants under switch (h) as the energetic temperament, with physiologically motivated priors;
  - fit only the ratio of minting to rest inflow on Seamless, and leave the absolute scale innate;
  - validate on Seamless people with 1–7.5 h of chained sessions, the longest within-person spans available;
  - report the fraction of ticks at the price floor as a monitor. If it is ≈ 0 or ≈ 1, the fatigue claims are idle.

**O5. The stage-4 meta-training by evolution strategies.**
- ES over a handful of plasticity hyper-parameters is fine.
- But "mini-lives" built from chained Seamless sessions are at most an hour long. The meta-objective therefore tunes plasticity for hours, not months.
- *Repair:* treat the long-memory constants (Benna–Fusi vessel ratios, rent schedule, R_night) as innate with a stated range. Tune only the fast ones by ES, and evaluate months with the compressed-life protocol (V00 repeat pairs with nights).

**O6. Many tiny solves per tick at batch 1 on the Mac.**
- The design has:
  - three markets, each warm Newton with Woodbury;
  - two ALLOCATE calls (his bundle estimate and the facet split);
  - inverse-clearing refinement at 2 Hz;
  - a broker MIPS over 10⁵ listings.
- In PyTorch or MLX from Python that is hundreds of small ops and dispatches per tick.
- *Repairs:*
  - one native (C++/Accelerate) kernel per market solve on the CPU, as P8 proposed;
  - MLX only for the batched MLPs;
  - the 2 Hz refinement spread over 5 ticks.

**O7. Report 24 §7 (e) is narrowed by construction.**
- "No setting lets rejection raise the intake cap ι_max or the facet limits (the B4 pathology is unavailable by construction)."
- The 'leak' setting (cold signals speed λ_b up to 2×) raises the long-run credited intake ceiling, which is λ_b/κ_b by S2. So, as in C8, the option exists in a bounded form, but it is described as absent.
- *Repair:* say plainly that 'leak' raises long-run capacity within 2×. Optionally add a 'held+cap' setting as C4 does, so the operator's question stays open in its strongest form.

**O8. Drafts with different `max_tokens` may be truncated mid-sentence.** This is a K9-respecting idea (length lives in the request, not the prompt). But a 25-token cap often cuts a sentence.
- *Repair:* stop sequences at sentence ends; take the longest complete sentence prefix within each cap.

**O9. Months: new bundles change the face overnight.** Market entry founds a bundle from a residual cluster seen on ≥ 3 days, up to G = 96.
- *Repairs:*
  - ramp a new bundle's supply in over nights;
  - quarantine it against canaries (her own past days' L_self and a Seamless core).

**What C11 cannot express** (its §13.2 list is honest: credit and promises, incommensurable values, a bond surplus, more than one partner). I add:
- **Smoothly graded co-activation within a producer region** is affine (P8's limit). Facial dynamics that are neither bundles nor regime switches, such as a slow drift of the whole face, come only from buyer cells.
- **Reading him beyond her bundle repertoire** stays in the residual e^p. This is more limited than C8's precision geometry, because a residual has no structure of "how unreadable, in which direction".
- **Emotion that is not about allocation.** A state in which nothing is contested and no one is poor, yet something is wrong (a dread without an object), has no price signature. It would live only in trader wealth and buyer cells.

### 3. Novelty, and whether the cross beats its parent

**Borrowed:**
- the entropic quasi-linear Fisher market and its family (unbalanced transport, MoE routing with capacities, agoric computation; critic-C8 and critic-C9 named these);
- control allocation (OptNet-style QP layers);
- Hotelling's lemma;
- fixed share;
- Benna–Fusi;
- reverse water-filling;
- F1's energy-funded attention.

**New at the level of attention:**
- **A market layer whose supply side is a physically limited producer,** so that prices are exactly shortages (I1) and actuator shadow prices are the value of relaxing a body limit.
- **Money as a depletable stock minted from energy,** so fatigue is an equilibrium fact.
- **Escrow,** which carries unfilled orders until a limit relaxes and voids them at satiation.

As a layer this remains a known convex family. As an architecture, "emotion as the macroeconomy of a body with a producer" is new.

**Closest earlier candidates:**
- **P6**, the parent;
- **B1 (reaction–need–ownership)**, which already took F1's energy-funded attention budget and separates fatigue from satiety (B1 §(xii)).

**What C11 adds to B1:**
- fatigue and deprivation separable by **one observable** (the price level);
- shortage as price;
- the body's limits inside the operation;
- held orders.

Its escrow is close to **B4's** pending-business ledger, but B4's ledger is about acts toward him; C11's escrow is about expression the body could not deliver.

**Does the cross beat P6? Yes, clearly.** Each of P6's round-A objections has a structural answer:
- **additive utility** (C8 O1, C9 O2): bundles;
- **rival information** (C8 O2, C9 O5): a public broadcast;
- **need slots trained on inferred budgets and run live on deficits** (C8 O3): simulated needs on Seamless, with no train–live switch;
- **a free money scale** (C8 O4): money fixed by energy;
- **performative forecasting** (C8 O5, C9 O1): separate purses plus dither;
- **costly inverse clearing** (C8 O6, C9 O4): amortised.

It also adds capabilities P6 lacked: fatigue, conjunctions and held orders. The price is a training graph harder than P6's (a fourth equilibrium inside the producer, money stocks across chained sessions). O1–O3 above keep that tractable.

### 4. Cost (note)

**Training.** The designer gives ≈ $230–470 per run at 12 % of bf16 peak with ×2–3 for nesting.
- Small Newton and Woodbury solves on 64 buyers × ~60 goods need fp32 (or tf32) for equilibrium accuracy. 12 % of **bf16** peak (≈ 37 TFLOP/s) is optimistic for that workload.
- I expect 3–8 TFLOP/s effective: **≈ $400–1,200 per run**, programme ≈ $1–2.5 k. O3 (no gradient through refinement) pulls this toward the low end.

**Mac.**
- 22 M trainable parameters plus a 22 M frozen encoder, < 0.4 GB.
- ≈ 0.8 GFLOP per tick at 10 Hz.
- 5–12 ms per tick is plausible once O6's native solves are in place. 30 Hz is not needed by the design (the producer runs at 10 Hz, interpolated to 30 Hz by the innate muscle filter).

**Nightly.** Replay with a 3–5 GB Seamless anchor, reverse water-filling at a fixed nat budget, market entry and exit. Bounded and auditable. Over months, reallocation (wealth, χ, tariffs) rather than overwriting is a strong anti-forgetting property.

### 5. Converged repairs, K9 and Report 24 §7

- **K9:** applied. Transcript, clock, ≤ 3 verbatim snippets chosen jointly by ALLOCATE against her shortage; 3 drafts by revenue share trained as her likelihood of saying each; length set in the request, not the prompt.
- **Exact zero:** applied. Zero claim gives zero budget in every market, voided escrow, and bit-identical outputs, on an open set.
- **Bond intake:** applied in full:
  - his signals through her own satiety display and her bundles;
  - capped;
  - presence-gated;
  - computed in reading pass R₀ before any market runs;
  - his audio masked during her TTS plus 300 ms;
  - T_j over weeks;
  - her echo identified by dither, plus NLMS.
- **No output trained toward his expressions:** stated, with every loss listed.
- **Human reader space:** applied. He is read in the human bundle repertoire, and the avatar is a mask on output.
- **§7:** all are switches, except that (e) is narrowed (O7).

---

## Cross-cutting notes on my angle

1. **The face reader decides a lot, and only C8 plans it fully.**
   - C8 runs its own reader over the video, so the sensor is the same in training and live.
   - C2 trains a shared 64-d reader space.
   - C11 fits a regression bridge on 10 % of the video.
   - C4 assumes Imitator codes live, which do not exist.

   All four should adopt C8's stage 0 or C2's shared reader space. It is a one-time $400–900 shared by every design.
2. **All four are sequential in time**, so all four are 3–10× the "tens of dollars" scan-model figure. None exceeds about $1.5 k per run after my revisions. That is within the operator's "more for the main model if justified". The first run of each should be its reduced setting.
3. **Every design reads a need-free intake** except where coupling leaks the need back in. C4's reciprocal coupling cables are the one leak found (C4 O2). C8 and C11 compute intake on a separate path, and C2 upstream of the cavity.
4. **Two designs (C8, C11) word §7 (e) as settled** when their own 'leak' setting already raises long-run capacity. The repair is one sentence each.

---

## Single most original: **C4 (the Held Frame)**

**Reasons:**
- **A new kind of state variable.** It introduces something no sequence model or earlier candidate has: a state that is **provably silent in the output at rest** and that **sets the response gain** in a geometrically defined subspace. "Composed on the surface, brittle underneath" becomes a property of the state rather than a label on it.
- **The rest of the design follows from that one operation:**
  - expressed versus held, by projection;
  - exact-zero satiation as slack cables;
  - need-conditioned salience by geometric stiffness;
  - tipping with a native precursor;
  - reading his tension from how he moves rather than what shape he makes.
- **Its novelty is separable and ablatable.** Remove struts and it becomes P1. Remove geometric stiffness and the gain property goes. So the originality can be tested, not only claimed.
- **On my angle, it is also the cheapest to run on the Mac.**

**Close second: C2 (the Conjugate Hologram).** Its coherence-gated binding window, a memory whose horizon is set by the spectral calm of the state, and its parameter-free conjugate return with a readability scalar, are two genuinely new pieces. Its forgetting law is the most principled of the four. It ranks second only because its dynamics overlap B5's resonant family more than C4's overlap anything, and because its key piece (interference memory) is the most at risk of staying empty in training (C2 O2).

**C8** is the strongest design for the goal on my angle (train–live sensor parity, a frozen instrument, a privileged teacher, the confound as precision). Its originality is in what it inverts more than in a new operation. **C11** is the most complete repair of its parent.

## Fatal objections

**None.** Every objection above has a repair that keeps the core idea. The closest to the line:
- **C4 O3 (strut collapse in training)** would turn the Held Frame into P1. Randomised smoothing, a snap hazard and a hard floor on negative force densities keep it.
- **C2 O2 (an empty interference memory)** would turn the hologram into a cavity RNN. A phase-consistency loss, losses on complex fields and a diffraction-efficiency stop rule keep it.

## Grafts this round offers to later rounds

| Graft (from) | Into | What it adds |
|---|---|---|
| Held stress and geometric stiffness (C4) | **B4** (held acts) | An output-silent gain state for what is held. The brake becomes prestress, so held acts change how she is moved, not only what she shows |
| Slack-tendon needs (C4) | **B1, B5** | Exact zero from geometry (a slack cable) rather than a dead-zone function. In B5, a bow that lifts off is already close; C4 gives the posture-dependent band in between |
| Reading his tension from his dynamics (C4) | **B5** | B5's strings make this literal: string tension from frequency |
| Coherence-gated binding window (C2) | **B3, B5** | B3's memory writes gain a binding horizon set by the state's spectral width (agitated: immediate only). B5 already has spectra to supply it |
| Budgeted fixed medium with log-spaced erasure (C2) | **B3** | A conserved, closed-form forgetting law for consolidation (C2 proposes this as its own fallback, §S j) |
| Conjugate return and focus quality Q (C2) | **B4** (him at her slot), **A8** | A one-pass, parameter-free inverse of her own generator, plus "how much of you my body can make" as a scalar |
| CoFix echo subtraction and confound-as-precision (C8) | **B2, B5** | B2's correlation-gated intake gets an explicit, precision-discounted removal of her own reflection. B5's echo-path subtraction becomes part of the reading |
| Privileged and hindsight teacher (C8, from A3) | **C4, B3, B4** | Trains how the unseen part of him is read: C4's held stress, B3's response kernel K_j, B4's him-at-her-slot |
| Own face reader over all Seamless video (C8, A7 stage 0) | **all** | Train–live sensor parity (F-a) |
| Price level separating fatigue from deficit (C11) | **B1** | B1's cofactor budget gains a single observable that distinguishes exhaustion from deprivation |
| Producer with I1 (price = undelivered demand) and escrow (C11) | **B4, P8 descendants** | Expression held back by physical limits, released when the limit relaxes, voided at satiation |
| Nightly plasticity market: reverse water-filling with a wealth tax (C11) | **B3** | A budgeted, auditable consolidation rule (nats per night) |
| Length by `max_tokens` (C11) | **all K9 designs** | Draft length varies without any state-derived prompt text |
| Shadow intake path (C8, critic-C11) | **C4** | Fixes C4 O2 |
