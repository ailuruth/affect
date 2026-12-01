# Critic CE2, IS-v2 round E: E1, E2, E4 (ML, training on Seamless, the Mac, months of learning)

Critic CE2, written 2026-12-01. I designed nothing in this competition and critiqued nothing in it before this file. My angle: will each design train on Seamless, do gradients pass through its special operation, does it run live on the M1 Pro inside about 3 GB, do online learning and nightly consolidation hold over months, and are its go/no-go checks well posed and cheap. I follow round-A/00-critic-brief.md's REPLACEMENT PROCEDURE in the sixth decision's order (strongest form; objections, each with a repair; novelty; cost last), then answer the round-E questions: did every parent objection land, are the pre-§7 fixes exact, and does each E design beat its parent.

**Read:** round-E/00-brief.md and pre-s7-fixes.md; problem-internal-state-v2.md (every decision, including the last two sections); brief.md (Principles); constraints.md; round-A/00-critic-brief.md; candidates.md (rounds C and D); notes/gpu-cost-and-mac-inference-2026.md; notes/meta-2025-seamless-interaction.md. **In full:** E1-braid-dyad.md, E2-prestress.md, E4-resonant-core.md. **Parents and their critiques:** C3 through critic-CC3.md and critic-CC4.md (the C3 sections in full); C4 through critic-CC2.md (the C4 section in full) and CC5 through E2's numbered table; D5 through critic-CD2.md (shared findings and the D5 section in full) and critic-CD3.md (the check table, cross-cutting findings and the D5 section in full). I opened no other round-E critic file.

**Marks.** [ran] = a numpy/scipy check I ran for this file in /tmp/claude-0/…/scratchpad/ce2/ (numpy 2.5.3, scipy 1.18.1; scripts pcg.py, proj.py, g0.py, pf.py, deg.py, drop.py, drop2.py; nothing in the repository). [mem] = from memory, not checked in the repository. "Live" means the M1 Pro 16 GB, about 3 GB for the state model beside the 8.9 GB stack.

---

## 0. My checks, in one table

| Design | What I checked | Result |
|---|---|---|
| E1 | G0's one-sided rule ("real winding rate exceeds the 60–120 s-shifted surrogate by ≥ 10 %") on simulated channel-plane pairs (2-D OU, τ = 1 s, 10 Hz, rest gap 0.1, tanh lift, 30 min × 8) | **The sign is not fixed by braid structure.** Independent: crossings 1.01× surrogate. Shared synchronous drive r = 0.3 / 0.6 / 0.9: 1.01× / 0.97× / **0.79×**. He follows her at lag 0.5 s / 1.5 s (r = 0.6): **1.20× / 1.07×**. A dyad that moves in step winds *less* than chance; only lead–lag winds more. See E1 O5 |
| E1 | Training transport (one n×n exponential per step) against inference transport (ordered rank-one pair factors), group head n = 14, three pairs crossing in the same step | Relative mismatch of the step's transport **1.4 % (no crossing), 3.1 % (crossing angle 0.3 rad), 8.1 % (1.0), 13.6 % (π/2)**. Small at 30-Hz sub-steps, not small for 10-Hz turn-band group heads. See E1 O4 |
| E2 | Block-Jacobi PCG iterations for the equilibrium solve on a random near-Maxwell frame (n = 200, d = 6, 1,119 members, 81 zero-stiffness mechanisms; positive geometric stiffness p; four weak sensor anchors), with and without M/h² = 1 on 20 % "body" nodes, and with deflation by the 16 lowest modes | **Dynamic call (massive body):** 16–27 iterations at tol 10⁻³, 35–54 at 10⁻⁶ (p from 0.4 to 0.02): at or near E2's cap of 40. **Static call (stage 1a, massless):** 37–129 at 10⁻³, 74–251 at 10⁻⁶ (p from 0.4 to 0.005): far over the cap. **Deflated by 16 modes:** 10–49 and 19–98, a 2–4× cut. See E2 O2 |
| E2 | The held-stress projection (A K̃ Aᵀ + εI) z = A t on the same frame, budgeted at ≈ 16 matvecs per tick (§0.6) | Smallest nonzero material eigenvalue 8 × 10⁻⁵ (near-mechanisms, as a near-Maxwell frame has by design). **101 / 355 iterations** (tol 10⁻³ / 10⁻⁶) at ε = 10⁻³; **168 / 1,917** at ε = 10⁻⁶. The budget is off by 6–100×. See E2 O1 |
| E4 | Mean active degree and colour count versus Q, on a course of 48 strings × 8 harmonic partials over two octaves (this setup reproduces E4's figures: mean 159 at c₀ = 0.05, 27 at c₀ = 0.3) | Active degree (c₀ = 0.3) / max degree of the colour set (c = 0.2): **Q 32: 28 / 67; Q 16: 54 / 126; Q 8: 105 / 215; Q 4: 193 / 327.** The juvenile instrument (Q_adult/4), stage 1 ("low Q") and the Q-scale augmentation [¼, 1] need 2–4× the layers and pair work of the adult figures. See E4 O1 |
| E4 | Share of the ring-time transfer Σ|c|²Re c that the taper c₀ = 0.3 discards (relative to c₀ = 0.05) | **1.1 % at Q = 32, 1.0 % at Q = 8: E4's claim holds** (while 35–48 % of the per-step angle mass is dropped, which does not matter over the ring time). Raising c₀ at Q = 8 to hold the degree down: c₀ = 0.5 → degree 59, 5.4 % dropped; 0.6 → 46, 9.9 %; 0.7 → 35, 17 % |
| E4 | P5's width-matching peak | r^{3/2}/(1 + r)⁴ is maximal where 1.5/r = 4/(1 + r), i.e. **r = 0.6 exactly. Holds** |
| all | Fraction of a slow state's steady-state magnitude reached inside the windows Seamless can train (1 − 2^{−T/h}) | E1 relationship band (half-life 2 d): **0.0072** after a 30-min session, 0.014 after an hour; at 6 weeks 0.0003–0.0007. E2 creep τ = 10⁵ s: **0.0006** in a 60-s window, 0.035 after an hour. E4 6-h drone: 0.056 / **0.11** after 30 min / 1 h. See X1 |

---

## Findings shared by the three (stated once)

**X1. Slow state is trained at a small fraction of the size it reaches live.**
- All three normalise slow writes as leaky averages or integrators, so the slow state's magnitude grows with lived time until it reaches its steady state. Seamless sessions are about 30 minutes to an hour (about 2.4 sessions per person; CD2 X1).
- In training, E1's relationship-band fibres reach 0.7 % of their live steady state ([ran]); E2's long creep members move 0.06 % of their range inside a 60-s window; E4's six-hour drones reach 6–11 %.
- The reads of that state (E1's learned queries Q_h on relationship heads; E2's readouts of X_B, which creep moves through rest lengths; E4's linear envelope transfers from drones and keys) are therefore fitted on inputs 10–3,000× smaller than they see after weeks live. All three designers say slow constants are priors set by living. None says that the *reads* of slow state will be off their training distribution, which is a different and larger problem than unidentified leak rates.
- *Repair (cheap, for all three):*
  1. **Age-corrected reads.** Read S/(1 − λ^{age}) (Adam's bias correction) or an RMS-normalised slow state with statistics frozen after training, so a read sees the same scale at hour 1 and week 6.
  2. **Burn-in augmentation.** Start a fraction of training windows from a slow state produced by a stop-gradient forward run over a long synthetic life (concatenated sessions of the same participant where they exist, otherwise of matched participants), long enough to reach steady state. At 0.1 Hz a six-week half-life needs about 3.6 × 10⁵ forward steps per synthetic life: seconds of GPU time, no extra data.
  3. Report, as a monitor live, the ratio of each band's state norm to its training-time distribution.

**X2. A go/no-go rule written in "% relative NLL" is not well posed for continuous targets.** E1's G1 (≥ 1.0 % relative NLL; ≥ 3 % on commutator windows) and G2 (≥ 0.5 %), and E2's G1 (no-held ablation loses ≥ 1 % relative), compare Gaussian-mixture NLLs. A continuous NLL can be negative and moves with standardisation, so a percentage of it means different things on different channels and can change sign. *Repair:* write each rule in nats per frame with a person-cluster bootstrap, or as a fraction of the gap between a persistence baseline and the best arm, as E4's test 1 already does (A − N* ≤ 0.1 G). Same decisions, well-posed numbers.

**X3. A state-dependent snippet count is a small state channel to Claude.** E1 (recall "above threshold", ≤ 3) and E4 ("≤ 3 … from the most strongly ringing bells") let the *number* of snippets vary with recall confidence: up to log₂ 4 = 2 bits per call that carry state rather than content. pre-s7-fixes.md (§3, A8 row) puts this under the K9 snippet rule. E2 already fixes it ("exactly three are chosen whenever three exist … shown in time order"). *Repair:* adopt E2's rule in E1 and E4.

**X4. Liveness within a minute is not reachable without a prior.** E4's open 8 asks live partners to reach ℓ ≥ 0.8 within 60 s in ≥ 90 % of sessions; E2's SPRT and E1's sequential test have the same shape. With a per-event effect of d standard deviations, a one-sided 95 % lower bound clears zero with 90 % probability after n ≈ ((1.645 + 1.28)/d)² events: **≈ 95 events at d = 0.3, ≈ 34 at d = 0.5**. With 10–15 instrument events per minute (jittered onsets, floor-yield probes, draft draws), that is 2.5–10 minutes. *Repair:* the known-partner prior (all three have it) carries the first minutes; write the gate for an unknown partner at 5–10 minutes, and state that a stranger is fed at the floor setting meanwhile.

**X5. Two different shared face extractions are proposed.** E1 distils a MobileNet into Imitator code space; E2 and E4 run FaceLandmarker-class blendshapes, landmarks, pose and gaze. Both are "the shared extraction" of CD2 X1 ($300–800, one to two weeks, dominated by decoding and moving ≈ 27 TB). Released face features cover only the V00 (and v4 V02) subsets (GPU note §3), so a reader run over all video is needed by every design, and the decode is the cost, not the tracker. *Repair:* one pass that writes both outputs per frame (blendshapes and landmarks in **image mode, unsmoothed**, plus the distilled Imitator-space code), so any design can be chosen without a second pass. Train both readers with webcam-like degradations (downscale, compression, sensor noise, lighting), because Seamless is 4K studio video and the operator's webcam is not. The marginal cost of the second head is small against the decode.

**X6. Gates that can run on released features first.** E1's G0 and E2's G0 are model-free. Both can run first on the released V00 Imitator and FAU features at a few dollars, before the shared extraction is paid for. A failure there is informative; a pass is then re-run on the shared features.

---

## E1, the Braided Dyad, deeper (parent C3; critics CC3, CC4)

### 1. Strongest form

If it works, E1 is a sequence layer whose value mixing depends **only on the braid** traced by moving strands, made exact at run time:
- the signature of the log-relative-position path, quotiented by the infinitesimal pure-braid relations, applied to a fibre of values;
- hard crossings at inference with a floored modulus, so wiggle invariance is exact outside a small zone and magnification is bounded by (2ρ/ε_r)^{μ_i+μ_j} ≤ 6.7;
- a **central co-location term** that commutes exactly with the braid transport, so being in step blends content without touching the order record;
- **twin transport**, so a sated need's pull, including everything its pole moved, is exactly zero;
- **mirror heads plus a Lévy ledger**, so who led is a topological and re-timing-invariant record.

For learning by living this gives what no other design here gives: a **relationship record that tracker jitter cannot write and re-timing cannot change**, and that only the opposite exchange can undo. That is the right invariance for a slow relational memory built from noisy webcam features. It also comes with an exact comparator (the abelian twin) and a written fallback ladder, so the core bet can be decided by two cheap gates.

From my angle, E1 is also the **cheapest of the three to train and run**: about 34 M trainable parameters, a body core that is an ordinary set transformer, an associative scan for the transport, ≈ 3 MFLOP per step of the special operation live, and ≲ 0.6 GB live.

**Gaps I fill.** E1's operation is a linear recurrence with an input-dependent dense transition. So it trains with the same associative-scan machinery as PaTH- or DeltaProduct-style layers [mem], and its live form is a recurrent step with carried state, which the GPU note's evidence says is the form that runs on the Mac.

### 2. Objections, each with a repair

**O1. The relationship band is trained at under 1.5 % of its live size (X1).**
- The bond heads and relationship heads are where E1's months live. On Seamless they reach 0.0072 of steady state in a 30-minute session ([ran]).
- The learned queries that read them (Q_h, 32 head tokens into the body core) are therefore fitted on near-zero inputs. After three weeks live, the same reads see inputs about 100× larger. That is a distribution shift inside the body core, not only an unfitted leak (E1 §10.1 item 4 states the latter).
- *Repair:* X1's age-corrected read on the relationship and episode bands, plus burn-in augmentation over synthetic lives. G2 is then run with burn-in on and off.

**O2. The auxiliary loss L_χ invites the collapse it was added to prevent.**
- L_χ asks the fibres at t to predict the next window's closure invariant χ_W. χ_W is computed from E1's own *learned* lifts and masses.
- The easiest way to make χ_W predictable is to make the braid trivial: lifts that rarely cross give χ_W ≈ constant and L_χ ≈ 0. The mass-entropy floor keeps masses up but does not keep crossings frequent; the barrier loss keeps strands apart, which also lowers crossing rates.
- *Repair:* compute L_χ's targets from the **frozen G0 lifts** (top-2 canonical directions per channel, fixed masses), under stop-gradient, so the target cannot be gamed; or add a floor on the per-channel crossing rate at the surrogate rate measured in G0. If neither, keep χ only as an evaluation probe.

**O3. Gradients to the lifts pass through crossings, which are discontinuous in the lift weights.**
- Whether two strands pass above or below each other is a discrete function of the lift directions p^h_{k,1}, p^h_{k,2}. The soft form (ε annealed 0.3 → 0.02) spreads the gradient only over near-misses within about ε of each other, so the lifts learn topology from rare frames.
- In the straight-through phase the backward pass at ε = 0.02 has per-pair sensitivity up to about 1/ε = 50 near a crossing, summed over n(n−1)/2 pairs and many steps: expect gradient spikes.
- *Repair:*
  - two backward paths: values, reads and masses at ε = 0.02, lift directions at ε ≥ 0.1;
  - per-pair gradient clipping;
  - **freeze the lifts** for stage 3 (straight-through trains only values, reads and masses);
  - add a fixed-lift arm (the G0 lifts) to G1. If fixed lifts pass G1, learned lifts are a bonus, not a dependency.

**O4. One discretisation in training and at inference.**
- E1 trains through "(a)–(h) in the soft form" with an associative scan over n×n G_t, and runs live with ordered rank-one pair factors. The two differ by 3–14 % of a step's transport when three pairs cross in one step of a 14-strand group head ([ran]).
- The 1 % NLL monitor in §7.5 measures soft against hard, not this.
- *Repair:* build G_t from the same ordered pair factors in training (canonical order, reversed on odd steps, as E4 does), and let the scan compose those G_t. Sub-step the 10-Hz turn-band group heads whenever a pair's angle exceeds 0.3 rad.

**O5. G0's rule has a sign that braid structure does not fix.**
- G0 says GO if the real winding rate exceeds the shifted surrogate by ≥ 10 % on ≥ 4 of 12 channels.
- [ran] In-step coupling *lowers* crossing rates (0.79× surrogate at r = 0.9), while lagged following raises them (1.07–1.20×). E1 now values in-step coupling through the central term. A dyad rich in exactly that would read NO-GO for the braid core.
- G0 also tests the rate of an abelian quantity, while G1 must justify the non-abelian quotient. A dyad can pass G0 and have nothing non-abelian.
- *Repair:*
  1. Make G0 two-sided: |real/surrogate − 1| ≥ 10 % with CI excluding 0, together with the mirror-asymmetry sign of prediction 2.
  2. Add **G0′ (no training, CPU, ≈ $10–30):** with the frozen G0 lifts and fixed equal masses, compute group-head holonomy features per 10-s window (‖G_W − I‖, χ_W at four roots of unity). Alongside them compute the abelian twin's features (pair windings, Lévy areas, together ledgers). Then fit a person-cluster ridge probe for her 10–60 s change. GO to G1 only if the non-abelian features add held-out ΔR² with CI > 0.
  3. Run both first on the released V00 face codes (X6).

**O6. G1 and G2 thresholds in "% relative NLL" (X2).** *Repair:* nats per frame, or the fraction of the gap between a persistence baseline and the abelian twin.

**O7. The snippet count varies with recall (X3).** *Repair:* always three when three exist, in time order.

**O8. The distilled Imitator-space reader cannot be checked on the webcam.**
- Distillation targets exist only where Imitator features were released (V00/V02). On the operator's webcam there is no Imitator ground truth, so the claim "training and deployment see the same sensor" holds for the algorithm, not for the input domain.
- *Repair:* X5's joint extraction, with degradation augmentation. Add a measured parity check: the agreement between the distilled code and MediaPipe blendshapes (a fixed linear map) on held-out Seamless versus on 10 minutes of the operator's webcam. If agreement drops by more than a set margin, switch to the MediaPipe fallback that E1 already lists.

**O9. Months: the stability story is good, with one gap.**
- Frozen base, LoRA adapters, elastic anchors, rollback guard, mass offsets applied nightly and bounded, and bond amounts that cannot drift (P4). This is coherent.
- The gap is O1: the *reads* of slow state drift in input scale for weeks even when nothing learns.
- "≈ 50k forward-backward steps, a few minutes" is plausible for adapters at ≈ 3 GFLOP per frame on the M1 GPU (≈ 150 TFLOP of work at 1–2 TFLOP/s effective: about 1.5–3 minutes of compute). Budget 10–20 minutes with data loading and the fp64 bond totals on the CPU.

**What E1 cannot express (from my angle, beyond §10.1).**
- Learned relationship dynamics: every behaviour of the relationship band over weeks comes from priors and the operation's form. Seamless trains none of it (O1).
- Content-addressed routing inside a fibre (stated).
- Graded closeness without relative motion, except through the central term's blend, which is symmetric and carries no direction.
- More than one partner at a time, except as more strands (cost n²).

### 3. Novelty

**Closest earlier candidate:** C3, then P1 (CovProp) as CC3 and CC4 note.

**What E1 adds over C3**, each a real change to the operation:
- the signature-quotient statement, which turns C3's operation into a family (any representation of t_n is a legal head);
- **the central co-location factor**, G = exp(−∫s L) G_braid: a commuting abelian channel inside a non-abelian transport;
- **twin transport**, which makes exact zero cover content moved while charged, and corrects CC3's Repair A ([ran] by E1; the argument is right, since Ω_ip scales the free rows by μ_p);
- mirror heads, which restore a topological lead sign that C3 claimed and did not have.

As a layer, "a homotopy-invariant, non-abelian, value-carrying recurrence with an exactly commuting synchrony channel" has no counterpart I know of [mem]. Borrowed parts (Kohno, Gassner, Chen's signature theory, Lévy area) are standard and named.

### 4. Cost (a note)

- **Training.** Per frame ≈ 3 GFLOP forward + backward, dominated by the body core (a set transformer over 58 tokens). That is 10× the GPU note's per-token planning figure for a 50 M model, because the body core attends over 58 tokens per frame.
- At 2.9 × 10⁸ frames per epoch: ≈ 9 × 10¹⁷ FLOP, or ≈ 1–2.5 h per epoch on one H100 at mixed precision for the transformer, plus the complex fp32 scan. E1's 3–6 H100-h per epoch is conservative.
- **Per run ≈ $70–190 nominal, $200–575 with CD2's ×3 kernel risk** (I agree). Burn-in and the fixed-lift arm add under 10 %. G0 and G0′ cost $10–30 on CPU. Programme **≈ $0.5–2.2 k**, unchanged.
- **Live.** ≈ 10 GFLOP/s core plus the face reader at 30 fps; 5–12 ms per step under MLX; ≲ 0.6 GB. **Runs on the M1: yes.** fp64 bond totals belong on the CPU (no fp64 on Apple GPUs), which E1 says.

### 5. Did every C3 objection land? Are the pre-§7 fixes exact? Does E1 beat C3?

| Parent objection | E1 | Verdict |
|---|---|---|
| CC3 O1 need content leaks past satiation | twin transport; CC3's own Repair A shown inexact | **landed, and improved on the critic** |
| CC3 O2 synchrony topologically empty | central co-location (exactly commuting) + together ledger | landed |
| CC3 O3 F_m two descriptions | L_self only, sentence deleted, ablation added | landed |
| CC3 O4 collapse to the untwisted SSM | G0/G1 against the abelian twin, L_χ, ladder | landed in form; L_χ needs O2's fix; G0 needs O5's |
| CC3 O5 changing masses | masses change only at logged events, slewed, read gate exact | landed |
| CC3 O6 lift aliasing | 30-Hz sub-steps, predictable directions, channel-plane lift | landed |
| CC3 O7 laugh detector | vocal-burst codebook | landed |
| CC3 §6 (g) decided | three-setting switch | landed |
| CC4 1 flatness at run-time ε | hard at inference, soft surrogate, straight-through; showed ε = 0 alone magnifies 2000× | **landed, with a correction CC4 missed** |
| CC4 2 non-unitary magnification | floored modulus (exact form, telescopes), bound 6.7, monitor | landed (CC4's Repair B in a better form) |
| CC4 3 unlike-channel crossings | like-channel mirror heads + group heads in one standardised unit | landed (CC4's block-diagonal repair declined, with a reason) |
| CC4 4 copying/stillness silent | central term and ledgers | landed |
| CC4 reduction ("RNN only approximately") | withdrawn | landed |
| C3's own false claims (phase-plane lift drifts; lead sign) | corrected with numbers; new lift | landed |

**Pre-§7 fixes.**
- **(a):** verbatim, with the subtraction form the pre-§7 file asked C3's descendant to use (−η̂^echo − (1 − s_ans)η̂^ans). Exact.
- **Prompt note:** one conditional line, exact text. Exact.
- **Generation:** max_tokens = 400, temperature 1.0, top_p 1.0, K = 4, all constants. Exact.
- **Residue:** the variable snippet count (X3).

**Does E1 beat C3? Yes, clearly.** It corrects two false claims of C3 (a monotone winding counter, and a lead sign that a single pair cannot carry). It makes flatness hold at run time, bounds magnification, and makes exact zero hold for moved content. What remains is the empirical bet, now behind two cheap gates, one of which needs O5's two-sided rule and the G0′ probe to test what it claims.

---

## E2, the Held Frame, deepened (parent C4; critics CC2, CC5)

### 1. Strongest form

If it works, E2's state is a physical frame whose **internal stress is exactly invisible in its shape under any load** (P1, now exact, not first-order), yet sets how the frame answers the next push, entirely in mechanism directions (P3). Every inner drive splits exactly into shown, held and contradicted (P2). Snaps come with a readable precursor. Needs are unilateral tendons, slack, and so exactly forceless, below their deficit.

The round-E changes make it trainable and honest:
- readouts see only the shape and velocity of the body nodes;
- his frame is a **support** (one-way), so intake is need-free by data flow;
- a hard strut floor makes the Laplacian collapse impossible;
- a massless keel restores per-tick reach ([ran] by E2, consistent with my PCG runs: inertia on the body regularises);
- the energy split uses the compliance metric and is exact.

It is the only design here where "holding it together", "composure with a price", "brittle" and "numb" are **mechanical quantities with exact accounting**. Its G0 is a model-free test on Seamless with a predicted sign derived from mechanics (stiffer face, smaller response).

**Gap I fill.** The soft-mode cache (16 eigenpairs tracked by LOBPCG) that E2 computes for the hazard and draft scoring is also the right coarse space for its own solver (O1, O2). The design already pays for the object that fixes its conditioning.

### 2. Objections, each with a repair

**O1. The held-stress projection is budgeted at 16 matvecs; it needs hundreds.**
- (A K̃ Aᵀ + εI) z = A t is a solve with the *material* stiffness only. A frame kept near Maxwell's count, as E2 deliberately keeps it, has many near-mechanisms with tiny nonzero material stiffness.
- [ran] On a random near-Maxwell frame: smallest nonzero eigenvalue 8 × 10⁻⁵; **101–355 PCG iterations at ε = 10⁻³, 168–1,917 at ε = 10⁻⁶**. E2's §0.6 budgets ≈ 16, and the projection feeds E_s per region into the timing hazard every tick, in training as well as live (with an adjoint in training).
- *Repair:*
  - compute the projection at 1 Hz, warm-started from the previous z (it changes slowly), not per tick; the hazard reads the last value;
  - deflate with the near-mechanism material modes, tracked nightly;
  - or keep a self-stress basis of null A (E2 already computes s nightly by rank-revealing QR) and update it by one subspace iteration per second, then project in it with a small dense solve.
  - State ε (absent in §0.3).

**O2. The equilibrium solve hits the cap of 40 in the regime the design is about.**
- [ran] With inertia on 20 % body nodes (the dynamic call), block-Jacobi PCG needs 16–27 iterations at tol 10⁻³ and 35–54 at 10⁻⁶ as prestress falls from 0.4 to 0.02: at the cap.
- In the static call of stage 1a (no inertia anywhere) it needs **37–129 at 10⁻³ and 74–251 at 10⁻⁶**, so the "exact implicit gradient at a converged equilibrium" that stage 1a relies on is usually not available within 40.
- Low prestress (numbness) and near-snap states (λ_min → 0, brittleness) are the worst conditioned, so the gradient there is the phantom one: biased exactly where held stress is supposed to be learned.
- *Repair:*
  - **deflated PCG** with the 16 tracked soft modes as a coarse space: [ran] 2–4× fewer iterations (154 → 52, 251 → 98);
  - stage 1a with a Levenberg μ and a cap of 150;
  - log the cap-hit share per region and require it below 5 % in G4 (cheap to add to G4's monitors).

**O3. Differentiating through unconverged PCG iterations does not fit in memory.**
- §0.7 says each Newton step "is differentiated through its PCG iterations when the residual tolerance was not met".
- Storing 40 iterations × 2 Newton steps × 80 ticks × about 4 vectors of 6,144 floats is ≈ 0.6 GB per sample, against the stated 16 MB per chunk and a batch of 1,024.
- *Repair:* never unroll. Always take the implicit adjoint with its own capped (deflated) solve, plus a truncated-Neumann correction when the forward residual is above tolerance. Checkpoint ticks, not iterations.

**O4. Stage 2's meta-gradients go through an adjoint inside the loop.**
- Creep's online step is itself an adjoint solve (∂ℰ_react/∂ℓ⁰). "Slow parameters trained through the online updates by truncated meta-gradients" is then a second derivative through an implicit solve per tick, and E2 prices it at 2.5× a stage-1 step.
- *Repair:* first-order meta-gradients (stop-gradient through creep's own adjoint), with evolution strategies for the few constants that need the full effect (E2 already uses ES for the nightly constants). Budget 3–5×, not 2.5×, until measured.

**O5. The snap hazard reads a discontinuous selection of λ_min, and the forward snap is a separate event.**
- "λ_min,g: the softest mode with most participation in g" jumps when modes cross. Two LOBPCG iterations every third tick give approximate eigenvectors, so the Hellmann–Feynman gradient is biased, and clustered soft modes are the norm near Maxwell's count.
- The hazard is trained on laugh onsets, but the *mechanical* branch jump of the solver is not trained by anything. A hazard head can fit laugh onsets while the frame never actually snaps.
- *Repair:*
  - a soft selection, λ_g = −λ_s log Σ_j P_jg e^{−λ_j/λ_s} (P_jg the participation of mode j in region g), which is smooth through mode crossings;
  - eigenpairs refreshed every tick in training, cheap once the solver is deflated with the same basis;
  - a G2 sub-test: after stage 1, the share of laugh onsets within 300 ms of an actual solver branch jump in face or breath, against matched windows. If near chance, report snaps as a hazard on λ_min only, not as mechanics.

**O6. The stage-0 reader must be unsmoothed, and the noise floor cannot come from a repeated frame.**
- E2's reading of his held stress and its G0 both rest on fluctuation frequency and variance. FaceLandmarker in video mode filters landmarks over time, which changes exactly those statistics.
- "Static-frame noise floors": a deterministic tracker run on a repeated still frame returns zero jitter, so the floor would be estimated as zero.
- *Repair:*
  - run image mode (per frame, no temporal filter) both in stage 0 and live, for sensor parity;
  - estimate tracker noise by re-running the tracker on augmented copies of one frame (sub-pixel shifts, re-encoding, injected sensor noise at the webcam's level), plus the operator's still-face seconds as an upper bound.
  - Replace the audio laughter detector with an unsupervised vocal-burst codebook, as E1 did on CC3 O7's precedent: the snap hazard is trained on its events.

**O7. Long creep is untrained (X1).** Stage-1 windows are 60 s with 8-s truncation. Members with τ above about 10 minutes move less than 10 % of their relaxation in a window (6 × 10⁻⁴ at τ = 10⁵ s). *Repair:* say that creep times above an hour are innate priors set by living, like E4's drones; apply X1's burn-in; stage 2's chained sessions then train the 10-minute-to-1-hour band.

**O8. The gates: well posed in kind, with three fixes.**
- **G0:** E2's best gate: a model-free test with a sign predicted by mechanics, a bar calibrated by simulation, and ≈ 10⁶ events. Three fixes:
  1. run it first on the released V00 features (X6), since G0 as placed needs stage 0 first ($300–800);
  2. add F × spline(shape) to M0, because a channel near its range limit both moves less and fluctuates faster (clipping), which would fake the negative coefficient;
  3. state that G0 tests gain-by-history in faces, not held stress itself; a pass licenses G1, not the claim.
- **G1:** "≥ 1 % relative" (X2).
- **G2:** rising variance and lag-1 autocorrelation before laugh onsets are trivially produced by the mean build-up of a smile. *Repair:* detrend (Gaussian-kernel residuals, as in the critical-slowing-down literature [mem]) and compare against matched windows before non-laugh smile increases of equal amplitude.
- **G3, G4:** well posed and cheap. Add the cap-hit share to G4 (O2).

**O9. "max_tokens (a single constant, for example 300)" does not state the constant.** *Repair:* state the value. The fixed rule "a draft that reaches max_tokens is discarded" is state-independent and fine.

**O10. Live: CPU contention, and a revised matvec count.**
- With the counts above (2 Newton steps × 16–54, the H fit forward and adjoint, the online adjoint, the projection at 1 Hz), I count **≈ 150–300 matvecs per tick**, not 100–150.
- At 0.05–0.15 ms per NEON matvec that is ≈ 15–40 ms per tick at 15 Hz, inside the 66.7-ms budget. But it runs on the performance cores beside the face tracker, VAP (9 ms per frame on CPU, measured) and Kokoro's bursts.
- *Repair:* measure p95 with the whole stack resident; fall back to 10 Hz for the keel (body nodes keep 15 Hz); consider a Metal kernel for the member gather/scatter.

**What E2 cannot express (from my angle, beyond §10.1).**
- What it learns from Seamless is mostly encoders: of ≈ 19 M trainable parameters, ≈ 14 M are reader encoders and readouts. The frame itself (form, prestress, materials) is ≈ 40 k numbers plus creep times. The state is rich (≈ 60 k live numbers); the *learned* structure inside it is small. That is a choice (physics as prior), but it means "emotion emerging from what was learned" rests on a few tens of thousands of learned numbers.
- Anything that must be retrieved by content within a tick: the frame redistributes load, it does not look things up.
- Months of held stress learned from data (O7).

### 3. Novelty

**Closest earlier candidate:** C4, then P1 (its cable-net limit) and B4/F4 in meaning (CC2).

**What E2 adds:**
- P1 made exact under any load (not first-order);
- the compliance-metric split, correcting C4's 1 % error;
- one-way coupling as a boundary condition (supports), which is a clean new answer to "need-free reading" (better than a shadow copy, and cheaper);
- member laws with a creep spectrum;
- the developmental clock as the share of soft-mode stiffness carried by her own members.

The operation (null-space projection of internal force as an output-silent, gain-setting state) stays new at the level of a layer, as CC2 judged.

### 4. Cost (a note)

- **Training.** E2 assumes 100–150 matvecs per tick; O1–O2 make it ≈ 150–300 with deflation and 1-Hz projection, more without. Member gather/scatter at d = 6 is memory-bound (≈ 1 FLOP/byte), so 2–4 TFLOP/s on an H100 is the realistic ceiling, as CC2 said.
- My figure: **≈ $400–1,500 per full run without deflation, ≈ $300–1,000 with it**; stage 2 at 3–5× per step instead of 2.5×. Programme **≈ $1.5–4 k**, against E2's $1.1–3.4 k. G0 on released features ≈ $5; on stage-0 features $20–50.
- **Live.** ≈ 15–40 ms per tick at 15 Hz on the CPU; < 0.6 GB by day, 1–1.5 GB at night. **Runs on the M1: yes,** with less margin than E2 states, to be measured under load.

### 5. Did every C4 objection land? Are the pre-§7 fixes exact? Does E2 beat C4?

| Parent objection | E2 | Verdict |
|---|---|---|
| CC2 O1 readout reads tensions | readouts take (X_B, V_B) only | landed |
| CC2 O2 her need pulls on the frame that reads him | H is a support (one-way); ∂a/∂(F state) = 0 by data flow | **landed, more strongly than the critic asked** |
| CC2 O3 snaps untrainable, collapse to P1 | hard strut floor (by construction), hazard, randomised smoothing, curriculum | landed; O5 above on the hazard |
| CC2 O4a 12 CG iterations | PCG, tolerance, cap 40, implicit or phantom | landed in form; **the cap is too low for the static stage and low prestress (O2)** |
| CC2 O4b inertia swamps | massless keel, massive body; checked | landed |
| CC2 O5 his self-stress from 4 s AR(2) | corrected by simulation; 16-s amortised reader, teacher, prior; G0b | **landed, with an honest withdrawal** |
| CC2 O6 Imitator codes live | own reader over all video | landed; O6 above on smoothing and noise |
| CC2 O7 ρ^aff in avatar space | six templates in reader coordinates | landed |
| CC2 O8 compliance energy favours small drafts | Rayleigh quotient | landed |
| CC2 O9 nightly growth | zero-stiffness births, 5-night ramp, quarantine, cap | landed |
| CC2 O10 L_partner | stated as knowing | landed |
| CC2 cost | accepted CC2's figure | landed |
| CC5 X1–X4, O1–O9 | baseline at his non-engaged rest, per-person bundles, set-point switch, juvenile frame with a measured clock, clock loads and expectation tendons, attachment template, located hurt, event-locked losses | landed (all items in A.2) |

**Pre-§7 fixes.**
- **(a):** verbatim, with echoes and (1 − s_ans) of answers subtracted. Exact.
- **Prompt note:** exact text of the snippet block. Exact.
- **Generation:** constants except that the max_tokens value is given only "for example" (O9).
- E2 alone also fixes the snippet count (X3).

**Does E2 beat C4? Yes.** Every CC2 objection that made C4's central claim untestable (O1, O2) or its training degenerate (O3, O4b) is answered by construction, and the core claim now has a model-free gate. What C4's critics did not see, and E2 still has, is the solver cost of the near-Maxwell regime (O1–O3). That is fixable with the soft-mode cache E2 already computes.

---

## E4, the Resonant Core, third form (parent D5; critics CD2, CD3)

### 1. Strongest form

If it works, E4 is a sequence layer stated the way attention is:
- **score** two modes by the overlap of their own futures (the normalised Gram matrix of impulse responses);
- **mix** their content by an exact unitary rotation at that score;
- **retune** the modes down a sum of functions of the same score matrix: ring-time transfer, roughness and a log-det repulsion.

Routing and the landscape that moves routing are one matrix. From that come:
- line-width selectivity that is steep over the ring time (|c|⁴; a 5 % miss exchanges 1/15 of a coincidence);
- mixing by similarity of persistence for slow modes;
- co-occurrence-driven retuning (a Hebbian law derived, not added);
- a width-matching law for entrainment (peak at r = 0.6, confirmed);
- exact invisibility of a sated need by coupling mass.

From my angle it has the **best stability story over months** of the three:
- the make is frozen, so coordinates cannot rotate;
- content is input-to-state stable;
- each slow level is a bounded lag of the one below;
- the plastic set is small and anchored.

It also has the **best-posed decisive test**: absolute nats, a gap fraction, matched state *and* matched parameters, the stronger arm deciding, and three seeds.

**Gap I fill.** The colouring schedule makes training a fixed-depth, data-dependent sparse layer. Padding every course to its colour bound with masks gives uniform kernels across a batch (O6), so the H100 estimate (5–10 TFLOP/s on fused per-course kernels) is reachable without per-sample control flow.

### 2. Objections, each with a repair

**O1. The juvenile and low-Q settings multiply the pair work 2–4×, and the M1 estimate is for the adult instrument.**
- [ran] On a course that reproduces E4's own degree figures: active degree / colour-set max degree is 28 / 67 at Q = 32, 54 / 126 at Q = 16, **105 / 215 at Q = 8**.
- The juvenile instrument (Q_adult/4, switch h3), stage 1 ("low Q") and stage 2b's Q-scale augmentation [¼, 1] all run there. Layers per course step rise from ≈ 60 to ≈ 200, and pair work by ≈ 4×.
- So the juvenile instrument's live latency is ≈ 20–60 ms per frame, which fails E4's own p95 ≤ 25 ms gate. Stage 1 and the augmented part of stage 2b cost 2–4× the adult per-frame figure, which §11.6 does not include.
- Per-step angles also grow with κ ≤ ½γ̄ (4× at Q/4), so the O(g³) recolouring jump grows ≈ 64×.
- *Repair:*
  - make the taper depend on Q. [ran] At Q = 8, c₀ = 0.5 halves the degree (59) and drops 5.4 % of ring-time transfer (0.3 drops 1.0 %, 0.7 drops 17 %);
  - run the juvenile instrument with R1 at 20 Hz only (E4's own fallback configuration);
  - add the juvenile setting to the pre-stage-1 microbenchmark with its own p95 gate;
  - price stage 1 and the augmentation at their real pair counts.

**O2. The liveness gate (open 8) is unreachable in 60 s for an unknown partner (X4).** *Repair:* as X4. The floor-yield probe is the strongest instrument here; count its expected events per minute in Seamless before fixing the gate.

**O3. Pre-check 0 must run with VAP off.** Switch v1 adds VAP's p_now to the floor's normal force. If v1 is on, the pre-check measures VAP, not resonance. *Repair:* state v1 = off in both arms of pre-check 0 and of test 1's m3, and keep "meets VAP's published floor" as the separate comparison it already is. Otherwise the pre-check is well posed and cheap ($25–60).

**O4. His held tension is still read from 4 s.**
- §6.3 keeps "θ̂_g … estimated over 4 s from the frequency and damping of his fluctuations". E2's simulation in this round shows tracker noise at 0.5–2× the natural fluctuation cuts the frequency read's correlation with true stiffness from 0.64–0.79 to 0.15–0.44, even with longer windows.
- Test 12's bar (ΔR² ≥ 0.01) sits at the bottom of E2's *oracle* range for single events (0.010–0.081).
- *Repair:* take E2's reader form (16 s, noise-floor-corrected frequency and amplitude, per-person drive prior). Pool test 12 over events per person rather than single events, and take O6 of E2 (unsmoothed tracker, augmentation-based noise floor), since E4's ear and face pipeline has the same problem.

**O5. Slow drones and keys are trained at ≤ 11 % of their live size (X1).**
- Drones are zero-order-hold integrators with gain ∝ 1/γ, so a six-hour drone's content keeps growing for hours after any Seamless window ends.
- Loudness ε = ‖a‖/(‖a‖ + a₀) saturates, so long drones read "always loud" live, and the co-occurrence matrix R that drives P7 saturates with them.
- *Repair:* X1's age-corrected read on drones and their envelope transfers; normalise ε per register by a running scale frozen after training; burn-in augmentation over synthetic lives in stage 3.

**O6. Training mechanics of the colouring.**
- Colourings are per sequence and per simulated second, on the CPU. At ≈ 1 ms per course, about 50 courses (her R1–R3, needs, shadow, cross-sympathy) and 60 recolourings per 60-s window, that is ≈ 3 CPU-s per window, or **≈ 400 CPU-hours per epoch** at 4.9 × 10⁵ windows.
- Per-sample colourings also give different layer counts across a batch.
- *Repair:* pad each course to a fixed colour bound plus a fixed number of overflow layers, with masks, so kernels are uniform across the batch. Run recolouring on a many-core host or as a GPU greedy colouring. Budget the CPU host (a 64–96-core node keeps up with 1–2 H100s).

**O7. The snippet count varies with ringing strength (X3).** *Repair:* always three when three exist, in time order.

**O8. Test 16 (width matching on human data) is biased by noisy widths.**
- Each person's beat-peak width is estimated from 8-s spectra. The ratio of two noisy widths regresses toward 1 and blurs an inverted U.
- The model's γ_a (her coupled partials' width) is not the listener's observed beat width.
- *Repair:* errors-in-variables (split-half reliability per person to disattenuate the ratio), a permutation null across dyads, and a statement that the test checks the human law, not E4's internal width.

**O9. Gradients: sound, with two guards to state.**
- The 2×2 closed forms, the closed-form score derivatives and the 48×48 log-det are fine.
- Gradients through the tuning flow involve the Hessian of −log det Ŝ, which grows as 1/u² when two strings approach unison during transients (at equilibrium the repulsion and consonance balance and the curvature is bounded).
- *Repair:* gradient clipping on the flow path and Ŝ + εI in the log-det for the backward pass only. The colouring carries no gradient, which is right, because it is piecewise constant and changes the product by O(g³).

**What E4 cannot express (from my angle, beyond §14.1, which is honest).**
- **Compositional features learned from data:** 2.3 M parameters, linear transducers, no MLP. Test 1 decides, and the j1/j2 fallbacks exist.
- Slow memory above about an hour learned from data (stated), and correctly scaled reads of it without X1's fix.
- A juvenile instrument inside the live budget without O1's repair.

### 3. Novelty

**Closest earlier candidate:** D5, then B5 (P7 × F6).

**What E4 adds:**
- the operation restated as score / mix / retune on one Gram matrix, with a label-free Hamiltonian (D5's generator changed sign under relabelling);
- **the closed-form ring-time transfer** used as the energy's kernel (CD3 O1), which turns D5's identity by definition into a result;
- log-det repulsion from loss of independence, replacing an ad-hoc bump;
- **co-occurrence-driven retuning** derived by averaging;
- the width-matching law;
- commuting layers instead of a 766-round chain;
- the cascade stated honestly.

Borrowed parts (Cayley rotations, edge colouring, averaging, coupled-mode transfer, GrFNN-style Hebbian coupling, adaptive-frequency oscillators [mem]) are named. As CD3 said of D5, no prior layer I know of combines a content mixer scored by the overlap of the mixers' own impulse responses, unitary mixing, and keys that descend the same scores.

### 4. Cost (a note)

- **Training.** E4's 0.6 GFLOP per frame forward and 2.4 with backward is credible for the adult instrument. Stage 1 at low Q and the Q-scale augmentation add ≈ 20–40 % (O1), and the CPU colouring host is extra (O6).
- My figure: **≈ $500–1,400 per full run, up to ≈ $2.5 k with slow kernels**; programme **≈ $2.5–5 k**, up to ≈ $7 k; test 1 $260–800 and pre-check 0 $25–60, as stated.
- **Live.** Adult 5–15 ms per frame (CD2's envelope; the threadgroup-memory concern is met by splitting each course by content channel, which E4 does); juvenile ≈ 20–60 ms unless O1's repair is taken; ≈ 0.37 GB. **Runs on the M1: yes for the adult instrument; the juvenile setting needs O1.**

### 5. Did every D5 objection land? Are the pre-§7 fixes exact? Does E4 beat D5?

| Parent objection | E4 | Verdict |
|---|---|---|
| CD2 O1 modest per-step selectivity | ring-time \|c\|⁴ law derived and checked; κ ≤ ½γ̄; stop rule with numbers | **landed, and turned into a result** |
| CD2 O2 766 sequential rounds | commuting layers (≈ 40–60), hysteresis, overflow, O(g³) checked | landed for the adult; O1 for the juvenile |
| CD2 O3 test 1 matching | matched state and parameters, FLOPs, stronger arm, seeds, VAP pre-check | landed (O3 above: VAP off) |
| CD2 O4 under-learning | pre-registered next-session gain with a number; rank-4 bridge adapter fallback | landed |
| CD2 O5 liveness and identity | IPW over every event, context strata, floor-yield probe, "unsure" identity | landed (X4 on speed) |
| CD2 O6 tag copy | on demand, R2/R3 only, stated truncation | landed |
| CD2 X1–X4 | shared extraction; priors on both graphs; IPW; fp64 and seeded order | landed |
| CD3 O1 long-run transfer | derived in closed form; energy kernel changed to it | **landed** |
| CD3 O2 superset colouring | declined with numbers (superset Δ 77–151); current-set colouring with overflow instead | landed, with a reason |
| CD3 O3 potential game | ownership plus cascade, with a rate bound | landed |
| CD3 O4 load sharing by a screen | gated by π ℓ f_j | landed |
| CD3 O5 K9 | aside text given, off by default; max_tokens fixed | landed |
| CD3 O6 VAP pre-check | pre-check 0 with a rule | landed |
| CD3 "cannot express" mixed keys | per-course keys with an inter-course term | landed |
| D5's failed figure (16 partners) | corrected to 157 at c₀ = 0.05; taper raised to 0.3, justified ([ran] 1 % of transfer dropped) | **corrected; I confirm** |

**Pre-§7 fixes.**
- **(a):** verbatim; echoes removed inside the Kalman reading, answers as F̂ − (1 − s_ans)F̂^ans. Exact.
- **Prompt note:** exact text for the aside (off until approved) and the snippet wrapper. Exact.
- **Generation:** max_tokens = 160, every sampling setting fixed, K = 4, a fixed state-independent trim rule. Exact.
- **Residue:** the variable snippet count (X3); call timing is state-driven, which pre-s7-fixes.md places outside the fix.

**Does E4 beat D5? Yes.** Both round-D critics' central objections (selectivity, sequential depth, test matching, "one energy") are answered, two by derivation. The one failed figure is corrected, and I confirm its replacement. What is new and unanswered is the juvenile and low-Q cost (O1). It comes from E4's own new numbers, not from D5.

---

## Single most original design among the three: **E1, the Braided Dyad**

1. **Its operation has the least precedent.** A homotopy-invariant, non-abelian, value-carrying recurrence: the signature of a log-relative path quotiented by the braid relations. E4's operation has relatives that score, mix or retune (unitary RNNs, Givens layers, adaptive-frequency oscillators, GrFNN Hebbian coupling); E1's has none that carry values under homotopy invariance, as both round-C critics found and as I find.
2. **Round E made it more original, not safer.** The central co-location factor is a commuting abelian channel inside a non-abelian transport, exact by centrality. Twin transport is an exact need split that the critic's own repair did not achieve. Both are new structural facts, used by the design.
3. **It is decidable cheaply.** With O5's two-sided G0 and the G0′ probe, whether human dyads carry braid structure worth the quotient can be known for tens of dollars on released features, before any GPU run.

**Close second: E4, the Resonant Core.** Its score / mix / retune statement is the most attention-like of the three, and round E turned D5's identity into a derived ring-time law with a confirmed width-matching prediction. It ranks second only because each of its three parts has a near relative, while E1's whole has none.

**E2** is the most physically grounded of the three and has the best single model-free gate (G0). Its operation is new as a layer (an output-silent, gain-setting null-space state), but most of what it learns from Seamless sits in encoders around a small frame.

## Fatal objections

**None.** Every objection above has a repair that keeps the core idea. The nearest to structural are empirical and each now has a cheap gate:
- E1: does the non-abelian quotient pay (G0′, G1);
- E2: does held stress learn anything (G0, G1), and can the near-Maxwell solver be made to converge in budget (O1–O2, fixable by deflation with its own soft-mode cache);
- E4: depth without networks (pre-check 0, test 1), and the juvenile instrument's cost (O1, fixable by a Q-dependent taper).

## The next deeper step, per design

- **E1:**
  - run the two-sided G0 and the G0′ non-abelian probe on the released V00 face codes with frozen lifts (≈ $10–30, CPU);
  - put L_χ on frozen-lift targets;
  - add the age-corrected relationship read and burn-in;
  - one discretisation (ordered pair factors) in training and live;
  - fix the snippet count.
- **E2:**
  - run G0 on released V00 features with the clipping-aware M0;
  - rebuild the solver as deflated PCG on the soft-mode cache with the projection at 1 Hz warm-started, and measure iterations on a form-found frame (open 6) before stage 1;
  - drop unrolled gradients;
  - stage 0 in image mode with an augmentation-based noise floor;
  - state max_tokens.
- **E4:**
  - add the juvenile and low-Q configurations to the M1 microbenchmark and the cost table, with a Q-dependent taper;
  - set v1 off in pre-check 0;
  - take E2's 16-s tension reader;
  - age-correct drone reads;
  - pad colourings for batched kernels;
  - fix the snippet count;
  - write the liveness gate for unknown partners at 5–10 minutes.

## Revised costs (information only; not averaged, not used to drop)

| | Designer, per run | Mine, per run | Designer, programme | Mine, programme | Live on the M1 |
|---|---|---|---|---|---|
| E1 | $70–190 (≤ $575) | $70–190 nominal, $200–575 with kernel risk | $0.5–1.3 k (≤ $2.2 k) | $0.5–2.2 k | 5–12 ms/step, ≲ 0.6 GB: yes |
| E2 | $250–700 (CC2 $300–1,000) | $300–1,000 with deflation; $400–1,500 without | $1.1–3.4 k | $1.5–4 k | 15–40 ms/tick at 15 Hz on CPU (designer 8–25), < 0.6 GB: yes, measure under load |
| E4 | $380–1,000 (≤ $2 k) | $500–1,400 (≤ $2.5 k) | $2–4 k (≤ $6 k) | $2.5–5 k (≤ $7 k) | adult 5–15 ms; juvenile 20–60 ms without O1; 0.37 GB: yes (adult) |

All three include the shared face extraction ($300–800, once, any design) in the programme. All three sit above "tens of dollars" per run, which the third decision allows for the main model if justified. None threatens the 3-GB live budget.
