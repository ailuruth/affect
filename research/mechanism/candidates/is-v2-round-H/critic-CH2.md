# Critic CH2, IS-v2 round H: H1, H2, H5 (ML, training on Seamless, the Mac, months of learning)

Critic CH2, written 2026-12-01. I designed nothing and critiqued nothing in this competition before this file.

**My angle:**
- Will each design train on Seamless?
- Do gradients pass through its special operation?
- Does it run live on the M1 Pro inside about 3 GB for the state model?
- Do online learning and nightly consolidation hold over months?
- Are its go/no-go checks well posed, cheap, in absolute units, and run before the main training?

I follow round-A/00-critic-brief.md's REPLACEMENT PROCEDURE in the sixth decision's order: strongest form; objections, each with a repair; novelty; cost last. Then I answer the round-H questions: did every parent objection land, and does H beat its parent?

**Read.**
- Rules: round-H/00-brief.md; round-E/00-brief.md; pre-s7-fixes.md with its addendum; problem-internal-state-v2.md (every decision); brief.md (Principles); constraints.md; round-A/00-critic-brief.md; candidates.md (rounds E–G and their shared findings); notes/gpu-cost-and-mac-inference-2026.md; notes/meta-2025-seamless-interaction.md.
- **In full:** H1-braid-dyad.md, H2-prestress.md, H5-folded-body.md.
- **Parents and their critiques:**
  - E1 through critic-CE2.md (its E1 section and shared findings in full) and critic-CE3.md (its E1 checks, objections and next steps);
  - E2 through critic-CE2.md (E2 section) and the CE1 objections as H2's numbered table lists them;
  - Fn4 through critic-CF2.md (shared findings, Fn4 section, next steps, in full) and critic-CF3.md (its Fn4 objection list).
- I opened no other round-H design or critic file.

**Marks.**
- [ran] = a check I ran for this file in /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/ch2/ (gcc -O3, numpy 2.5.3; scripts h1_pf.c, h1_np.py, h2_pcg.c, h2_parts.c, h2_proj.py, h5_checks.py, preage.py; nothing is in the repository).
- The timings are from a 4-core Intel Xeon (Sapphire Rapids, 2.1 GHz) Linux container, single thread, **not the M1**. An M1 Pro performance core should be about as fast or faster on this kind of scalar and gather code [mem]. I give container numbers as they are, and the M1 judgement as an estimate.
- "Live" means the M1 Pro 16 GB, with about 3 GB for the state model beside the 8.9 GB stack.

---

## 0. My checks, in one table

| Design | What I checked | Result |
|---|---|---|
| H1 | One 10-Hz tick of every palindromic pair factor in all 64 heads (48 like n = 6, d_v = 16; 8 group n = 14; 8 whole n = 28; twin ×2; fast quarter of heads sub-stepped ×3) as one native C loop, complex64 | **26,832 rank-one factors per tick; 3.1 ms single-thread [ran].** The same factors applied one at a time from numpy take **6.4 µs each, 171 ms per tick [ran]**. The operation is cheap, but only as one fused loop; one dispatch per factor is 2–17× over the 100-ms budget. See H1 O2 |
| H1 | Pre-aged starts as written: lived 10-Hz frames per synthetic life to reach 90 % of steady state in the relationship band | 2.4·10⁵ (2-day half-life, 1 h lived per day) to **1.5·10⁷** (6 weeks, 3 h/day) [ran]. At 30 % of 60-s windows that is 1.45·10⁵ lives per epoch, up to ~5,000× the epoch's own frame count. See H1 O1 |
| H1 | Repair: closed-form steady state of a periodic synthetic life, S* = (I − Φ_day)⁻¹ b_day, for the linear fibre recursion | Matches 3,000 simulated days to **3.3·10⁻¹⁵** relative [ran]. One simulated day plus an n×n solve per head replaces the whole life |
| H2 | Native fp64 member-loop tangent matvec (n = 1,024, d = 6, m = 6,400, random topology) and one deflated, block-Jacobi-preconditioned CG iteration | **Matvec 0.061 ms [ran]**, so H2's estimate of 0.05–0.15 ms holds. But one application of a 16-vector deflation costs **0.10 ms** (≈ 1.6 matvecs, not 0.6), and with 64 vectors 0.39 ms [ran]. A full iteration as I wrote it (deflation applied twice) is 0.29 ms; with one projection per iteration, ≈ 0.19 ms. See H2 O1 |
| H2 | Steepness of held-stress energy E_s = ‖P t‖² in the geometry near a near-mechanism (smallest eigenvalue of AAᵀ 8·10⁻⁵, CE2's figure) | Directional derivative **2.8·10³ at ε = 10⁻⁶**, 5.8·10² at 10⁻³, 1.5·10² at 10⁻² [ran]. The hazard's E_s input is a steep function of geometry exactly where the design lives. See H2 O4 |
| H2 | Cost of pre-aged starts as written (3 h of 1-Hz quasi-static calls per pre-aged window) | ≈ 5.4·10⁵ matvecs per life against ≈ 3.6·10⁵ for the 60-s window's forward and backward. At 30 % that is **≈ +45 % of training, not +5 %** (arithmetic) |
| H5 | fp32 evaluation of u = (1 − q)(1 − e^{−rΔt}) at a deep crease | rΔt = 3.0·10⁻¹⁰ (a = 1) and 4.6·10⁻¹² (a = 1.2). **In fp32, 1 − exp(−x) = 0 exactly**; −expm1(−x) gives the right value. In fp32, q = 1 − 10⁻⁹ is stored as exactly 1, so (1 − q) = 0 [ran]. See H5 O3 |
| H5 | Rate at the saddle-node: Kramers just below F_c against ν_c = 5/Δt just above | u jumps from **0.283 to 0.993** at F = F_c [ran]. The forward is discontinuous in load; the gradient does not see the jump. See H5 O3 |
| H5 | Answer kernel regressed on her snap events, as written, against regression on the snap residual (snap − hazard). Simulation: his signal AR(1), her snap hazard rises with his last signal, **true effect of her snaps on him = 0**, imperfect mirror innovations | Kernel on snaps: **+0.42 / +0.25 / +0.09** at lags 0.33 / 0.67 / 1.33 s. Kernel on snap − hazard: −0.001 / −0.004 / +0.001 (s.e. 0.006) [ran]. As written, the instrument reads his influence on her as hers on him. See H5 O1 |
| H5 | Logging every uniform draw ξ (16k creases, 15 Hz, fp32) | **0.96 MB/s, 3.5 GB per hour** (arithmetic). See H5 O2 |
| H5 | Pre-aged starts as written (a ~1-h life of forward ticks before 30 % of interactions) | ≈ **+1.6× training compute**, not "seconds" in aggregate (arithmetic). Cached per participant per epoch: ≈ +0.3× |

---

## Findings shared by the three (stated once)

**Y1. Every pre-aged start, as written, costs far more in aggregate than the designers state.**
- Each designer prices one synthetic life ("seconds of GPU"), but lives are paid per window, and the window count is large.
- The repair differs by design:
  - **H1:** its fibre recursion is linear in the state given the strand paths, so a periodic life has a closed-form steady state [ran].
  - **H2 and H5:** their state is nonlinear, so cache one aged state per participant (and per seat) once per epoch, and draw windows' starts from the cache. That costs about one forward-only pass over the participants' data per epoch (≈ +3 % for H2, ≈ +30 % for H5), at the price of starts that are one epoch stale. Staleness matters little, because the slow state is read through frozen standardisation.

**Y2. What the need structures do to behaviour is learned from sessions in which the need levels are either constant or invented.**
- All three run their needs' innate dynamics during pretraining and let the need-dependent maps learn only through L_self:
  - H1: the need heads N_m and the pole positions;
  - H2: the bracing map G T (and the tendon salience it rides on);
  - H5: the seek sheets' keys and readout couplings.
- In a 30-minute Seamless session a bond deficit with a days-long time scale barely moves. Its gate therefore follows one of three trajectories:
  - it is set by the initial store, which H1 does not state, H2 infers by amortisation and H5 infers from evidence;
  - or it falls smoothly as innate intake fills it.
- A need-dependent map then learns whatever covaries with that trajectory: warm-up with a stranger, fatigue, position in the session. That is a session-time code, not a need.
- H2 already names the risk (§10.2 item 14, a shuffle test). H1 only meets it at G3, after the full run. H5 does not name it.
- *Repair, for all three, cheap:*
  1. Give the need-free path explicit session-time and turn-count inputs, so warm-up and fatigue have a need-free carrier.
  2. In the pre-main-run gate (H1 G1 at 15 %, H2 G1 at 10 %, H5 G1 at 1 %), add one control arm in which each window's need trajectory is taken from another session of the same person (time-shuffled stores).
  3. **Rule:** if the need-dependent maps beat that arm by less than 0.002 nats per frame (person-cluster CI excluding 0), freeze them at a small innate prior and say that needs act on behaviour by innate form only until living teaches more. Exact zero is untouched either way.

**Y3. The pre-§7 fixes and the shared answer set (checked line by line).**

| | H1 | H2 | H5 |
|---|---|---|---|
| s_ans convention (count form; echoes never) | exact (§4.5: −η̂^echo − (1 − s_ans)η̂^ans) | exact (§4.3) | exact (§5.5) |
| Shared answer set | cross-channel answers counted **from 0.1 s** | kernel lags **0.2–30 s**, so cross-channel answers at 0–0.2 s are never identified and count as his own warmth | from 0 s, as the addendum says |
| Exactly three snippets | yes; the first minutes are filled with earliest exchanges | yes; the block is absent while the store holds fewer than three utterances (a function of store size, not state) | yes; filled by recognition |
| Fixed generation settings | max_tokens 400, T 1.0, top_p 1.0, K = 4, no thinking | max_tokens 160, T 1.0, K = 4, thinking fixed; top_p left at its default (not written) | max_tokens 160, T 0.9, top_p 1.0, K = 4, thinking off |
| Fixed prompt note | one conditional line, exact text | the snippet block header, exact text | none |

- The 0.1-s and 0.2-s floors are harmless in practice: a cross-modal human response faster than about 200 ms is rare [mem].
- Each design should still say in one line that it departs from the addendum there, and why.
- H2 should write top_p = 1.0 explicitly, so the operator approves a number rather than a default.

---

## H1, the Braided Dyad, fourth form (parent E1; critics CE2, CE3; graft finding Gx1)

### 1. Strongest form

**The operation.** H1 is a linear, input-driven recurrence whose transition is the holonomy of a flat connection on strand configurations: rank-one pair factors, applied palindromically.

**The structure.** Order is stated in three exact rungs, each a computable comparator:
1. pair windings (the abelian part);
2. one triple-order invariant J per triple of strands (the degree-2 survivor of Arnold's relation);
3. the full holonomy, which **routes content by the order of exchanges**. What he gave reaches the memory strand only if the crossing with the memory came after the crossing with him [H1's check].

**Beside the transport, outside it:**
- a residualised **precedence ledger** (raw level-2 signed area);
- a **lead** read only from her logged random dithers;
- a commuting central term in like-channel heads (being in step blends that channel's content and leaves the order record untouched);
- a **memoryless need head**. Every persistent quantity is a function of the input stream alone, so exact zero after satiation is literal, including for adapters, noise and memory.

**What it makes possible that nothing else here does:**
- a relational memory that tracker jitter cannot write and re-timing cannot change;
- a three-rung reduction of its own central bet, decided by an untrained probe (G0′) before any GPU money is spent on the main run.

**As an ML object** it is the cleanest of my three.
- It is linear in the state, so it trains with the associative-scan machinery of PaTH- or DeltaProduct-type layers [mem].
- It has one discretisation in training and live.
- The body core is an ordinary 11M set transformer.
- Live, it is a recurrent step: 3.1 ms per 10-Hz tick for every pair factor of every head in one native loop [ran].

**Gaps I fill.**
1. The training scan composes n×n complex step matrices. Live, the same matrices can be built by a log-depth product tree of the rank-one factors (about 10 batched matmul levels for n = 28) rather than 756 dependent updates. So the one-discretisation property also gives the live kernel for free (O2).
2. The linearity also gives an exact periodic steady state for pre-aging (O1).

### 2. Objections, each with a repair

**O1. Pre-aged starts, as written, cost several epochs per epoch.**
- To reach 90 % of steady state, a relationship band with half-life h needs 3.3 h of calendar time. With 1–3 lived hours a day, that is **2.4·10⁵ to 1.5·10⁷ lived 10-Hz frames per life** [ran].
- If windows are 60 s (E1's convention; H1 does not restate it), 30 % of windows means 1.45·10⁵ lives per epoch. Even running only the lift and the 16 relationship heads (≈ 3.5 MFLOP per frame), the six-week band costs ≈ 5·10¹⁸ FLOP per epoch, about five main epochs. Each life is also a sequence of up to 10⁷ dependent steps.
- *Repair (exact, cheap):* the synthetic life H1 describes is periodic (the same pair's content repeated, leak-only gaps). The fibre recursion S′ = λ C G S + (1 − λ) diag(g) V is affine in S given the strand paths. So:
  1. compose one simulated day once: Φ_day (n×n per head, including the gap's leak λ^gap) and b_day;
  2. start from S* = (I − Φ_day)⁻¹ b_day. This matches 3,000 simulated days to 3.3·10⁻¹⁵ [ran].
  - For a life cycling through several sessions, use the product over one cycle.
  - Bond totals F_x are scalar leaky reservoirs, with the same closed form.
  - The cost is one day's forward pass and a 28×28 solve per head.
  - J and the windings in leaky form are not linear in S, but they are linear functionals of the increments, so they have the same geometric-series closed form.

**O2. Live, the operation must be one fused loop. "5–12 ms under MLX, dominated by dispatch" holds only if dispatch is per head-batch, not per factor.**
- A 10-Hz tick has 26,832 rank-one factors [ran]:
  - 48 like heads × 15 pairs;
  - 8 group heads × 91 pairs;
  - 8 whole heads × 378 pairs;
  - each ×2 (palindrome) ×2 (twin), and ×3 for the sub-stepped fast heads.
- Applied as separate framework ops they take ~170 ms at numpy's 6.4 µs per op [ran].
- Batched across heads under MLX, the dependent chain is still ≈ 756 ops per sub-step (the whole-body head's palindrome), about 8–25 ms at 10–30 µs per dispatch [mem].
- *Repair, either of two:*
  - (a) **a native C/NEON loop on one performance core** (3.1 ms on the container [ran]), with fibres in fp32 complex. The bond totals already live on the CPU in fp64.
  - (b) **build G_t by a batched product tree** of the step's factors, then apply it: about 10 matmul dispatches, ≈ 0.5 GFLOP per tick, trivial for the M1 GPU.
- Add the kernel's p95 under the whole stack to §10.1 item 15's microbenchmark, run **before stage 2**, with the rule written now: > 10 ms → use (a).

**O3. The rollback guard and the months target are in relative units.**
- §5.5 rolls back a night if "self-prediction loss … > 1.1× day 0", and sets the target "GEM BWT ≥ −2 %".
- That is CE2's X2 again: a continuous Gaussian-mixture NLL can be negative and moves with standardisation, so 1.1× of it is not well posed.
- *Repair:* roll back if probe-set L_self rises by > 0.01 nats per frame over day 0 (person-cluster CI). Target BWT ≥ −0.01 nats per frame, which is what H5's G12 already does.

**O4. G0′'s power check does not match G0′'s real feature count.**
- G0′ fits a person-cluster ridge probe on:
  - (a) abelian features;
  - (b) **J for every triple of like and group heads**: 48 × C(6,3) + 8 × C(14,3) ≈ **3,900 features** per window;
  - (c) holonomy images.
- The synthetic power check used three strands and 1,500 windows. With about 4k features, the released V00 subset (a fraction of the corpus), and a 0.002 ΔR² bar, ridge shrinkage can bury a real J effect, which would push H1 down the ladder for want of power.
- *Repair:*
  - reduce (b) to the top 256 J by training-set variance (as §2.3 already does for regions), plus per-head J norms;
  - reduce (c) to its 8 fixed random-vector images;
  - re-run the power check at those counts and at the V00 window count, before G0′ is read. If the planted 0.3·J effect is not recovered at ≥ 80 % power, report G0′ as underpowered rather than NO-GO.

**O5. The need heads cannot be identified on Seamless (Y2).**
- N_m is trained only through L_self, with reservoirs "computed by their innate forms over each session". H1 does not state the initial reservoir levels.
- With a 2-day to 6-week bond time scale, c_B is near constant in a session, so N_B learns either nothing or a session code.
- G3, which would catch this, runs after the full run.
- *Repair:*
  - state the initial stores (pre-aged, O1);
  - add Y2's time-shuffled-store arm to G1 at 15 % (+$10–30);
  - rule as Y2: fail → N_m frozen at a small innate prior.

**O6. Lift gradients near crossings stay spiky even with H1's three-stage plan.**
- This is acceptable, but it needs one more monitor: the per-pair gradient-norm histogram in stage 2.
- *Rule:* if the 99.9th percentile exceeds 100× the median, raise the lift backward ε to 0.15 for that band.
- The fixed-lift arm in G1 already protects the design if lifts do not learn.

**O7. Webcam jitter near rest crossings.**
- E1's jitter check was on Seamless-like noise. The operator's webcam is noisier.
- Her and his same-channel strands sit 2δ = 0.2 apart at rest, so jitter of that size makes spurious windings.
- *Repair (minutes, no GPU):* 10 minutes of the operator sitting still in front of the webcam, through the shared reader. Count windings per minute against the shifted-surrogate rate.
- *Rule:* if spurious windings exceed 10 % of G0's real crossing rate on any channel, raise δ for that channel (U2 still bounds the gain) or add the measured noise to training augmentation.

**O8. J values are heavy-tailed inputs to the body core.**
- The leaky J of a whole-body head grows with the square of the windings (median |J| 9.7 on OU motion [H1's check]).
- *Repair:* a signed-log transform, sign(J)·log(1 + |J|/J₀), before the learned projection, with J₀ set to the training median. One line; it avoids a few heads dominating the 32 head tokens.

**What H1 cannot express (my angle, beyond its §10.1).**
- **Any learned relationship dynamics.** Every behaviour of the relationship band over weeks comes from the operation's form and priors. Pre-aging fixes the read scale, not the dynamics (H1 says so).
- **A need that shapes how she acts beyond the present moment** through learned weights. The need head is memoryless by design, and with O5's likely outcome its learned part may be empty. The pull is then the pole's D-slice read through an innate-prior head.
- **Content-addressed routing inside a fibre** (stated); more than one partner at a time; closeness with no relative motion and no in-step kernel.
- **Anything below the tracker's resolution:** order among moves smaller than the jitter radius is not recorded (O7).

### 3. Novelty

**Closest earlier candidates:** E1 (parent); Gx1 (the signed-area who-led ledger and matched exchange); C3; among sequence layers, PaTH- and DeltaProduct-type multiplicative transports and log-signature layers [mem].

**What H1 adds over E1:**
1. **The middle rung J**: the exact degree-2 order invariant that survives the pure-braid relations. It separates "A then B" from "B then A" when every winding and every raw signed area agree [H1's check]. It is computable in closed form and wobble-invariant, so the design's reduction becomes a three-rung exact ladder instead of a two-way bet.
2. **The finding that the modulus is forced** (the phase-only connection is not flat), which turns E1's "non-unitary" choice into a necessity with a reading: nearness shares, distance restores, only crossing keeps.
3. **Routing of content by order** (layer 3), shown on a concrete episode.
4. **A memoryless need head** that makes exact zero literal for adapters, memory and noise.
5. **The precedence ledger moved outside the transport**, with CE3's repair shown to kill the ledger identically (A(a − m, b − m) = 0 for the pair mean). That is a correction of the critic, with a number.

As a layer, "a homotopy-invariant value transport whose order content is decomposed into exact, separately testable rungs" is new to me [mem].

### 4. Cost (a note)

**Training.** Per frame ≈ 3 GFLOP forward and backward, dominated by the body core (I re-derive 0.82 GFLOP forward for 4 layers × 58 tokens × d = 384). The scan is ≈ 10 MFLOP per frame with twin, palindrome and backward. 3–6 H100-h per epoch is conservative.
- **With O1's closed-form pre-aging, the run is unchanged: $70–190 nominal, ≤ $575 at ×3.**
- **Without it, pre-aging alone is up to ≈ 5× the main compute.**
- Scan memory: ≈ 150 KB of step matrices per frame with twins, so 60-s windows at batch 64 need ≈ 15–20 GB. Fine on 80 GB.

**Programme:** ≈ $530–1,400 nominal, ≤ $2.4k at ×3, as H1 states, plus ≤ $30 for O4's re-check and O5's arm.

**Live:**
- ≈ 0.6 GB.
- H-SCH ≈ 3 ms per tick as a native loop [ran, container]. The body core and need heads ≈ 1 GFLOP per tick under MLX.
- **≈ 6–15 ms per 10-Hz tick with O2's kernel.**
- **Runs on the M1: yes, conditional on O2.**

**Nights:** 10–20 min is plausible (top 5 % replay, adapters only).

### 5. Did every parent objection land? Does H1 beat E1?

| Parent objection | H1 | Verdict |
|---|---|---|
| CE2 X1/O1 slow state at 0.7 % of live size | age-corrected reads, pre-aged starts, live monitor (G-sc) | **landed** in form; the cost needs O1's closed form |
| CE2 X2/O6 % NLL | nats per frame with person-cluster CIs | landed (except the rollback guard and BWT target, O3) |
| CE2 X3/O7 snippet count | always three, in time order | landed |
| CE2 X4 liveness speed | 5–10 min for strangers; floor feeding meanwhile | landed |
| CE2 X5/O8 two face extractions; webcam parity | shared MediaPipe pass, degradations, parity rule ≥ 0.8× R² | **landed**, with a measurable rule |
| CE2 X6 gates on released features | G0, G0′ on V00 first | landed |
| CE2 O2 L_χ invites collapse | L_J on frozen G0 lifts, stop-gradient, drop rule | landed |
| CE2 O3 lift gradients through crossings | softer backward for lifts, clipping, frozen in stage 3, fixed-lift arm | landed (O6 adds a monitor) |
| CE2 O4 one discretisation | palindromic factors in training and live; bitwise for massless rows | **landed, and improved**: second order and bitwise |
| CE2 O5 G0's sign; G0 tests only an abelian rate | two-sided G0; G0′ probe of order-dependent features | landed (O4: power at the real feature count) |
| CE2 O9 nights | 10–20 min | landed |
| CE3 O1 magnification per cluster | per-head mass budget with floor; ≤ 7.33 μ-weighted | landed, with a Euclidean-norm proof still open (U2 checks it) |
| CE3 O2 pole row mask | mask, pair factors (expm leaks 5.6·10⁻¹⁷) | **landed, beyond the critic** |
| CE3 O3 Lévy ledger confound | residualised precedence; lead only by instrument; CE3's pair-mean repair shown to give exactly 0 | **landed, and corrects the critic** |
| CE3 O4 central term blends all strands | like-channel heads only | landed |
| CE3 O5 improvised 2-core | G0 on both sets, separate rule | landed |
| CE3 O6 unlike-channel crossings | like-only G1 arm, drop rule | landed |
| Gx1: mirror heads do not carry lead | removed (0.26–0.53 correct) | landed |

**Does H1 beat E1? Yes, clearly.**
- Every objection is answered, several with a number, two with a correction of the critic's own repair.
- The order bet is now a ladder decided by a cheap untrained probe.
- What remains from my angle is engineering, each item repairable without touching the core: the pre-aging cost (O1), the live kernel (O2), two relative-unit rules (O3), G0′'s power (O4) and need-head identifiability (O5).

---

## H2, the Held Frame, third form (parent E2; critics CE1, CE2)

### 1. Strongest form

**The state.** Her state is a prestressed frame (n = 1,024 nodes in 6-d, m = 6,400 members, mostly cables) whose equilibrium is solved every tick.
- Readouts see node positions only.
- What the frame holds but does not show is **held stress**: self-stress that is exactly silent in shape and changes only stiffness (how he can move her).

**What H2 adds:**
1. **A three-way stress split** by augmented null spaces:
   - own held stress, "holding it together alone";
   - **leaning stress**, which exists only with his supports: exactly silent while he is there, an unbalanced load when he leaves [H2's check];
   - carried stress.
2. **Needs as a memoryless overlay** solved at the need-free posture. No carried state ever sees a need's force, so exact zero is bitwise, and salience is kept to first order.
3. **Composure as co-contraction** of learned counter-drives, with a cost, four release routes (including the audience leaving) and an exactly opposite rebound.
4. **The pair as a delayed loop.** His identified answer kernel shifts each of her soft modes' decay rate by Δα_j, so whether he soothes her depends on **his answer timing relative to her own prestress-set spectrum**.

**If it works, it makes possible what nothing else here does:**
- "she held it together until he left" and "what she leaned on she now pays for" as exact consequences of geometry;
- co-regulation that is a phase relation, measurable as which lags give Δα > 0.

**As an ML object.**
- It is an implicit layer (a differentiable equilibrium solve with implicit adjoints) with a physics prior of ≈ 40k numbers, steered by ≈ 1.1M learned drive and bracing maps.
- **H2's own solver work is the best answer in this round to a critic's numerical objection.** CE2's 101–1,917 iterations become 31–86 warm and deflated [H2's check]. My native matvec matches its 0.06 ms estimate [ran].

**Gaps I fill.** Two engineering moves the design implies:
- the 1-Hz projection belongs on its own core, asynchronously (O1);
- implicit adjoints become well conditioned exactly because the solver already deflates the soft modes (the coarse space solves them exactly). So the gradient's accuracy can be checked once, cheaply (O3).

### 2. Objections, each with a repair

**O1. M1 real time is plausible but tight at 15 Hz, and the check that decides it runs only at deployment.**
- **Native matvec:** 0.061 ms [ran]. H2's estimate holds.
- **Deflation is not cheap:** one 16-vector deflation is 0.10 ms naively (≈ 1.6 matvecs, not 0.6); 64 vectors take 0.39 ms [ran].
- **Per tick:** a deflated PCG iteration with one projection is ≈ 0.19 ms on the container. H2's 115–290 matvec-equivalents are ≈ 72–181 iterations, so **≈ 14–34 ms per tick, up to ≈ 50 ms with cap hits and two Newton steps**, against 66.7 ms at 15 Hz. That is before the face tracker, VAP (9 ms measured) and Kokoro contend for the cores. fp32 and a blocked GEMV for the deflation should cut it by 2–3× [mem], but that is unmeasured.
- **The 1-Hz projection is a spike:** 31–86 iterations with 64-vector deflation ≈ **14–39 ms in one tick** [ran-derived] unless it runs on a second core.
- **The placement is the problem.** G9 (native kernel ≤ 0.15 ms; whole-stack p95 ≤ 50 ms) is placed "at deployment" (§7.4), after the main run. Its last fallback, n = 512, requires re-running G1 at that size, i.e. retraining.
- *Repair:*
  1. **Move G9's kernel half before stage 1:** on the M1, with the form-found frame (G8's), measure the native fp32 member matvec, one deflated PCG iteration, and a full tick's solve sequence under a synthetic stack load (a looping VAP and face tracker).
  2. **Rule:** p95 > 40 ms at 15 Hz → **the design rate becomes 10 Hz** in training and live (O2), before any GPU money is spent.
  3. Put the 1-Hz projections and the creep adjoint on a second performance core, with results one tick stale. Nothing downstream needs them within the tick.

**O2. The design rate differs between training and live.**
- The dynamic call is written with h = 1/15 s (§0.1), and live ticks are 15 Hz (§8). Training runs "60-s windows at 10 Hz" (§7.2), inherited from E2.
- The inertial term M_B/h² changes by 2.25× between the two. So the trained frame's per-tick reach, soft-mode damping and snap hazards belong to a different discrete system from the one deployed. That is CE2's one-discretisation objection (O4 on E1), here for the frame.
- *Repair:* one rate everywhere. **10 Hz** is the cheaper choice: it matches training, gives a 100-ms budget (which also answers O1) and is G9's own first fallback. Or train at 15 Hz (×1.5 training compute). State h in §7.2 either way.

**O3. Implicit gradients at forward tolerance 10⁻³ are not checked.**
- The implicit adjoint assumes equilibrium. At a relative residual of 10⁻³ the solution error is bounded by the residual times the condition number of the part of K_T left after deflation.
- The deflation should make this small, but "should" is not a check, and the frame lives near mechanisms by design.
- *Repair (minutes, in G8):* on the form-found frame, compare implicit gradients with central finite differences, for ten random parameter directions, at forward tolerances 10⁻³ and 10⁻⁶.
- **Rule:** if the cosine at 10⁻³ is < 0.95 in any direction, train at 10⁻⁴ (cost ≈ +30 % iterations) or add the truncated-Neumann correction on every tick, not only above tolerance.

**O4. The hazard reads held energy through a near-singular projection, and its gradient spikes.**
- E_s and E_ℓ (from (AK̃Aᵀ + εI)z = At at ε = 10⁻⁶ k̄) feed the timing hazard and λ_g's selection in training.
- Near a near-mechanism (smallest eigenvalue 8·10⁻⁵), the derivative of E_s with respect to geometry is ≈ 2.8·10³ at ε = 10⁻⁶, against 1.5·10² at 10⁻² [ran]. Small changes in shape swing the held energy, and with it the hazard's gradient.
- *Repair:*
  - in training, compute the hazard's held-energy inputs at ε_train = 10⁻³ k̄ (bias reported against 10⁻⁶ on a held-out session), or stop the gradient through the projection's dependence on A and keep it through t;
  - live, use ε = 10⁻⁶ as written;
  - add the per-tick gradient-norm percentile of these inputs to G4's monitors.

**O5. Pre-aged starts cost ≈ +45 %, not +5 % (Y1).**
- To bring creep bands up to 1 h to steady state takes ≈ 3 h of 1-Hz quasi-static calls per pre-aged window. Static calls take 13–41 iterations (×1–2 Newton steps). That is ≈ 5.4·10⁵ matvecs per life against ≈ 3.6·10⁵ for the window's forward and backward.
- *Repair:* cache one aged frame per participant and seat per epoch (≈ 8.6k lives, ≈ +3 %).

**O6. Nights on the Mac are under-costed, and evolution strategies do not belong there.**
- §5.2 replays "the day's feature streams interleaved with Seamless sessions" with gradients, and step 8 runs "nightly constants by evolution strategies over simulated nights".
- At O1's 14–50 ms forward per tick, plus an adjoint of 1–1.5× that, a 3-h day (162k ticks at 15 Hz) costs **≈ 1.4–5.6 h**, and **2.7–11 h** with 1:1 rehearsal. ES over simulated nights multiplies that by its population.
- §8's "15–60 min" holds only after subsampling. CF2's X3 found the same for Fx3.
- *Repair:*
  - subsample the day (top 15 % of windows by sensor reaction energy and events, plus every window with a departure, refusal or reunion), with matched rehearsal: ≈ 25 min–1.7 h;
  - run ES for nightly constants **offline on cloud GPUs before deployment** (and again only when the operator uploads his own feature logs, Principle 7). The Mac keeps absorption, remodelling, growth and adapters.

**O7. Batched PCG in training runs to its stragglers.**
- At batch 1,024, every iteration waits for the slowest sample unless converged samples are masked out. So the effective count is about the p95, not the median.
- *Repair:* masked per-sample convergence with CUDA graphs, and budget ×1.3–1.5 GPU time for stragglers. (The cost note below includes it.)

**O8. The pair loop is fitted on confounded Seamless data, and H2 already says so.**
- §10.2 item 11 has the right rule. I add one thing: L_pair's Γ should be fitted per session on a **training half of the session** and applied to the other half. Otherwise L_pair rewards in-sample fit of the kernel.

**O9. The counter-drive has a weak gradient.**
- W_cd learns through L_self only. The shown part is the compatible projection of a + a^cd, so "small drive" and "drive plus counter-drive" differ in L_self only through stiffness (P3) and the event-locked gain.
- §10.2 item 12 has the drop rule.
- *Repair that might save it:* a model-free auxiliary on Seamless's natural experiments, the G6 moments (partner looks away > 3 s or the interaction ends). There, the change in her non-mouth expressivity at fixed words is the counter-drive's predicted fall. This adds no label and no target on his expressions; his gaze is an input.

**What H2 cannot express (my angle, beyond §10.1).**
- **Learning inside the physics.** About 40k numbers set form, prestress, materials and creep. Seamless can teach the 1.1M drive maps, but not most of what the frame is. That is a choice, stated.
- **Exact long-horizon credit:** creep above 1 h is a prior (stated).
- **A real-time frame much larger than n = 1,024:** the n = 2,048 sweep point probably fails O1's budget at 15 Hz.
- **His side as a frame** ("he leans on me"), stated by H2 as the next step at +60–150 matvecs per tick, which O1's budget cannot pay at 15 Hz.

### 3. Novelty

**Closest earlier candidates:** E2 (parent); Gx2 (held stress as tuning pegs); Fx1 (held mass and clamp); D2/E5 for the pair.

**What H2 adds over E2:**
1. **Leaning prestress:** the self-stress space that exists only with his supports. It is computed exactly as 𝒮_aug ⊖ 𝒮_own, silent while he is present and force when he leaves. I know of no counterpart in this competition or in the ML literature [mem]. It gives load sharing, its loss and "ungrafting" one geometric carrier.
2. **The need overlay:** exact zero by construction for a nonlinear implicit layer, keeping salience to first order. It is a general recipe, useful beyond this design.
3. **Composure as co-contraction**, with a computed cost and an exactly opposite rebound.
4. **Co-regulation as a phase relation** between an identified answer kernel and her spectrum (Δα_j). The sign of soothing depends on timing, not on warmth.

The operation (an equilibrium solve with an exact shown/held split) is E2's. The new parts are mechanisms stated in its geometry, which is how a primitive should grow.

### 4. Cost (a note)

**Training.** H2: $130–820 per run (planning $300–1,000); programme $1.0–3.6k (planning $1.5–4.5k). My revision:
- pre-aging cached (O5): +3 % instead of +45 %;
- stragglers ×1.3–1.5 (O7);
- 15 Hz in training if that rate is kept (×1.5; 0 if 10 Hz is chosen, O2);
- **one run ≈ $300–1,400; programme ≈ $1.5–5k.** Without a fused kernel, ×3–5 (stated by H2).

**Live:**
- memory < 0.6 GB;
- **≈ 14–50 ms per 15-Hz tick** single-core from my container measurements, before fp32 and GEMV tuning;
- a second core for projections.
- **Runs on the M1: probably yes at 15 Hz, comfortably at 10 Hz, but only with a native kernel**, and to be decided before stage 1 (O1).

**Nights:** 25 min–1.7 h after subsampling; ES offline.

### 5. Did every parent objection land? Does H2 beat E2?

| Parent objection | H2 | Verdict |
|---|---|---|
| CE2 O1 projection 101–1,917 iterations vs 16 | 1 Hz, warm, 64-mode deflation: 31–86 | **landed with numbers**; O1 adds that the spike needs its own core |
| CE2 O2 equilibrium hits the cap | deflated PCG with tracked soft modes; G8 before stage 1 | landed |
| CE2 O3 unrolling does not fit | implicit adjoints only, checkpointed ticks | landed (O3: accuracy unchecked) |
| CE2 O4 meta-gradients | first-order, ES for constants | landed (O6: ES off the Mac) |
| CE2 O5 discontinuous λ_min | soft-min selection, per-tick refresh, G2 on real branch jumps | landed |
| CE2 O6 reader, noise floor, laugh detector | image mode, augmentation-based noise floor, vocal-burst codebook | landed |
| CE2 O7/X1 slow reads | pre-aged starts, monitor; creep above 1 h a prior | landed in form; cost misstated (O5) |
| CE2 O8 G0 fixes | V00 first; spline control (null-world clipping confound shown: 0.0149 → 0.0000) | **landed, with a new finding** |
| CE2 O9 max_tokens | 160 fixed | landed |
| CE2 O10 matvec count, contention | 115–290 counted honestly; native kernel required; G9 | **partly**: G9 placed after training (O1); 10 vs 15 Hz unresolved (O2) |
| CE2 X2–X6 | nats per frame; three snippets; liveness 5–10 min; shared reader; gates on released features | landed |
| CE1 1–16 (H2's numbered table) | five-part protocol on o_t without need carriers; cold only as an answer to a bid; two-population bond; mutual loop; leaning; composure; ungraft; familiarity decay | landed in the design (CH1 judges the affective content) |

**Does H2 beat E2? Yes.**
- Every CE2 objection is met. The solver answer is numerical and reproduces the critic's figures before improving on them. Exact zero is now literal, and the pair is mutual.
- The cost of growth is real: H^obs, H⁺, the overlay and two projections make the M1 tick tighter than E2's. The deciding measurement (O1) should move before training.

---

## H5, the Folded Body, deeper (parent Fn4; critics CF2, CF3)

### 1. Strongest form

**The state.** A lattice of ≈ 16k bistable creases in sheets ordered by depth, each a tilted quartic double well with closed-form barriers and Kramers snapping.

**What makes it this design:**
- **Hard covering.** A crease folded onto an overlapping folded crease gates the lower one's unfold hazard to exactly zero. So release is **pathwise last-in-first-out among content-overlapping folds**, and independent elsewhere (Prop. 2.1).
- **Two-phase counting chains as needs.** Deficit is an integer count, exact under any sequence of quanta; the LP is feasible with slack 0.062 [H5's check]. The rate identity holds at every time, and exact zero follows from monostable seek creases.
- **New in this version:**
  - plies, which hold intensity;
  - provenance, recording whose push carried a fold;
  - reminding by resemblance, with reconsolidation by refold;
  - hurt that pins intake until a repair in the same content;
  - a lever computed from a rotor chain's zero mode that flips exactly when the hinge snaps.

**What it makes possible that nothing else here does:**
- "the third time he cut her off", exact and size-blind;
- "we never dealt with the first thing";
- "I can't take in your warmth until you address this";
- "repair unwinds in reverse";
- all of these as properties of one layer, not of a controller.

**As an ML object.**
- It is the cheapest live operation of my three: 3–6 MFLOP per tick, 2–6 ms, < 0.5 GB.
- Its training recipe is now backed by a check that beats the critic's own repair: exact gradient with Adam, plus a local floored-rate surrogate on each crease's own parameters only. It reached the counting band from 3 of 3 starts, where CF2's backward-temperature rate fails from 2 of 3 [H5's check].
- It has the only one-step exact gap advance in the round, which lets gradients cross real gaps.

**Gaps I fill.**
- The instrument should be the snap's random part, not the snap (O1).
- Counter-based random numbers make "logged draws" free (O2).
- Both keep H5's identification idea intact.

### 2. Objections, each with a repair

**O1. The answer kernel and the liveness test, as written, are confounded or nearly powerless.**
- §5.5 fits K_j "from her randomly timed snaps to his innovations". A snap's timing is random only in part: its hazard rises with the loads he put on her (contagion through the mirror).
- So his earlier signals cause her snaps. Where his innovations are imperfect, a regression on snap events reads his influence on her as hers on him.
- [ran] With a true effect of zero, the kernel on snaps is **+0.42, +0.25, +0.09** at 0.33, 0.67 and 1.33 s; on the residual it is −0.001, −0.004, +0.001 (s.e. 0.006).
- This contaminates s_ans's answer set, the cold-evidence attribution (§5.6), the still-face count and the co-regulation loop (§4.4).
- The liveness test has the opposite problem. It correlates **the raw draws ξ** with his innovations, but a draw matters only on the rare ticks when it decides a snap; at a deep crease it decides nothing. As an instrument ξ is valid but nearly powerless.
- *Repair:*
  - use the **snap residual** z_{i,t} = σ′_{i,t} − p_{i,t} (the realised flip minus its probability 1 − e^{−rΔt}, both known at the tick) as the regressor, for the kernel and for liveness. It is mean-zero and independent of every past signal by construction, and it carries all the randomness the draws put into her acts.
  - Snaps beyond the saddle-node are deterministic (p = 1) and drop out, correctly.
  - Re-run G9's power estimate with the residual instrument. If it is weak (most surface snaps are near-deterministic in conversation), add H1's fixed-amplitude dithers on two output controls as a second instrument channel, which G9's rule already allows.

**O2. Logging every draw costs 3.5 GB per hour.**
- 16k uniforms at 15 Hz in fp32 is 0.96 MB/s.
- *Repair:* use a counter-based generator (Philox or Threefry: draw = f(key, crease, tick)) and log only the key per session. Every draw is recomputed exactly, for the instrument, for deletion re-derivation and for nights. Zero storage, bitwise reproducible.

**O3. Precision and a discontinuity in the training form.**
- **(a)** At a deep crease rΔt ≈ 3·10⁻¹⁰ (a = 1) to 5·10⁻¹² (a = 1.2). In fp32, 1 − exp(−x) is exactly 0, and q within 6·10⁻⁸ of 1 is stored as 1 [ran]. "fp32 log-space" for r is not enough: u and d must be computed with −expm1, and occupancy carried as a logit (or as log q and log(1 − q)). Otherwise the forward silently freezes deep creases, and the "exact gradient" multiplies a factor (1 − q) that has underflowed to 0.
  - *Repair:* expm1/log1p throughout; logit occupancy in the state; a unit test of u at a = 1.2 against fp64.
- **(b)** The rate jumps at the saddle-node, from the Kramers value ν (u = 0.283 per tick) to ν_c = 5/Δt (u = 0.993) [ran]. The loss is discontinuous in every load that crosses F_c, and the gradient does not see the jump.
  - *Repair:* blend the two in training, r = ν e^{−ΔE/T} + ν_c σ((F − F_c)/w_c) with w_c ≈ 0.02 F_c. Keep the hard rule at inference, where exact zero needs it. G1(iii)'s sampled-vs-mean-field gap covers the mismatch.

**O4. The local floor does not reach the maps that feed the deep layers.**
- The floor term is added only to each crease's own (a_i, b_i, k_i), which is the right fix for the outvoting failure H5 found.
- But the per-layer load maps A_{s,ℓ} and the load map W_x then learn the deep layers' content from exact gradients alone. Those are ≈ 10⁻⁹ per unit load at a motionless deep crease, so in practice they learn it from nothing.
- *Repair:* extend the floor to each deep layer's own map A_{s,ℓ} (ℓ ≥ 3), scaled by 1/W, and only through creases whose margin is within κ_b·T of a transition. That is still local to the layer, so the outvoting H5 found across a shared J cannot arise.
- Sweep it in G2 against "own-only". **Rule:** keep it only if it lowers held-out L_self by ≥ 0.002 nats per frame.

**O5. Pre-aged starts cost ≈ +1.6× training (Y1).**
- A life of the same participant's other interactions (≈ 1 h ≈ 54k ticks forward) before 30 % of interactions (≈ 3.4k ticks each, forward and backward) is ≈ 1.6× the training compute. "Each costs seconds of GPU" is true per life, not in aggregate.
- *Repair:* cache per participant per epoch (≈ +0.3×). The closed-form gap advance already makes each life's gaps free.

**O6. G1(ii) measures a censored quantity.**
- "Median fold dwell in layers 5–6 / layers 1–2 ≥ 10²" on a 1 % slice: deep creases rarely change inside Seamless windows, so their observed dwell is censored at the window length, and the ratio measures the window.
- *Repair:* compute (ii) from the **closed-form hold times** ν⁻¹exp(ΔE/T₀) at each crease's median training load, which the layer gives exactly, with a Kaplan–Meier estimate on observed dwells as a cross-check. Same thresholds.

**O7. Gap-skipping gives the deep layers less than it seems.**
- Within a session, gaps between interactions are short (the median session is 9 interactions in about 30 minutes, K10). Folds held for hours to weeks always persist across them, so the gradient there says "keep it", not "how long".
- Only cross-session repeat pairs inform hold times of hours to days, and they are few in the released V00 subsets.
- *Repair:* add one count to G0: the number of cross-session repeat pairs with face features, and the gap distribution. **Rule:** if fewer than 100 pairs have a gap ≥ 1 day, treat layers 3–6's barrier priors as temperament swept in boxes (as layers 5–6 already are), and say that gap-skipping trains content carry-over, not hold time.

**O8. Two central claims are checked only after the main run.**
- G4 (is the covering order real in human data) and G5 (does counting appear) come after the main run. That is CF2's X1 again, for H5's most novel properties.
- The fallbacks are graceful: covering stays in person sheets for hurt and repair; the chains count by construction. So no money is wasted on a core that fails.
- *Repair (partial):* run G4's model-free half on the 1 % slice's held-out pairs: does re-entry of an earlier expression follow the release of a later overlapping one more often than in time-shuffled controls?
- I accept that G4's model half needs the trained lattice.

**O9. Need-dependent maps are not identifiable on Seamless (Y2).**
- The seek sheets' keys and readout couplings learn from need trajectories that are inferred in-session.
- *Repair:* as Y2, in G1 at 1 %.

**What H5 cannot express (my angle, beyond §11.4, which is honest).**
- **Learned hold times beyond the hour:** layers 3–6 and person-sheet depths are priors (O7).
- **Anything a pulse former does not segment:** the formers' thresholds are learned only where G0 finds recurring events.
- **Graded mood without folds**, except through creep and margins (stated).
- **Order across unrelated content** (by design).
- **Its own uncertainty about counts:** a chain holds an exact integer, so "I'm not sure whether that was the third time" has no carrier.

### 3. Novelty

**Closest earlier candidates:**
- Fn4 (parent);
- C7/Fx2 (one total-order event stack per level);
- F5 (independent hysterons);
- C4/E2 (snaps of one equilibrium);
- D4/Fx1 (held mass);
- outside: BRC/nBRC, saturated-LSTM counting, neural stacks, kinetic Ising sequences [all mem; H5 names them].

**What H5 adds over Fn4:**
1. **Hard covering as a hazard gate.** The LIFO order becomes pathwise exact for covered pairs and graded only by content overlap. Fn4's pin opened in about an hour; the gate never opens [H5's check].
2. **A counting chain that can count down**, with the LP made feasible by the two-phase pulse. Needs become exact integer ratchets with a rate identity at every time.
3. **Plies, provenance, and reminding with reconsolidation by refold:** recalled content returns changed by the moment of recall, and only the top of a pile answers to resemblance.
4. **The lever as a computed zero mode** that flips at the hinge snap.
5. **The training recipe:** exact gradient plus a local floor, which outperforms the critic's backward-temperature surrogate on H5's check.

**Useful on its own?** Yes. The covering partial order with payload release is a memory primitive I do not know elsewhere [mem]. It could be tested on synthetic nested-repair tasks without any affect.

### 4. Cost (a note)

**Training.** H5: main run $55–145 fused (plain $160–580); programme $550–1,450. I re-derive ≈ 1.7·10⁶ sequential batch-256 steps per epoch at 6–10 ms each, ≈ 3–5 h per epoch. That holds. My revision:
- pre-aging as written ×1.6, or cached ×1.3 (O5);
- **main run ≈ $70–190 fused with caching, $90–380 as written**; plain PyTorch ×3–4;
- **programme ≈ $650–1,800.**
- G10 (measured ms per step before the main run) is the right guard.

**Live.**
- 2–6 ms per 15-Hz tick (≈ 100–200 small kernels a tick at MPS dispatch cost, plausible);
- < 0.5 GB;
- nights 12–35 min (subsampled; plausible);
- logging costs nothing with O2.
- **Runs on the M1: yes, with the most headroom of my three.**

### 5. Did every parent objection land? Does H5 beat Fn4?

| Parent objection | H5 | Verdict |
|---|---|---|
| CF2 X1 / O1 central property after main run | G1–G3 on a 1 % slice; G0 on V00 | landed (O8: G4 and G5 still after) |
| CF2 O1 surrogate at the forward rate | confirmed; the critic's T_b repair shown to fail on a chain (2/3 starts); exact + local floor adopted | **landed, and corrects the critic** |
| CF2 O2 payload division | payload mass, stop-gradient division above q_min | landed |
| CF2 O3 coupled learning misfit; self-prediction freezes | anchored TBPTT on external targets; coupled learning off by default with an explicit energy term | landed |
| CF2 O4 wear without recovery | relaxation with a stated equilibrium; G12 monitor | landed |
| CF2 O5 gap-skipping BPTT | adopted | landed (O7: what it can teach) |
| CF2 O6 event power | G0 on V00 | landed |
| CF2 X2 137-d code live | shared MediaPipe reader; 137-d auxiliary only | landed |
| CF2 X3 nights | subsampled; 12–35 min | landed |
| CF2 X5 generation constants | written | landed |
| CF2 cost (5 GB per step at batch 1,024) | batch 256, recosted | landed |
| CF2 cannot-express (intensity, provenance, his dynamics, spread by similarity) | plies, provenance, his temperament code, reminding | landed |
| CF3 O1 down-count | two-phase chain, LP and 1,000/1,000 sampled | landed |
| CF3 O2 exact zero leaks | seek creases monostable, no payload, no J; 0/11,015 | landed |
| CF3 O3 soft covering | hazard gate; pin withdrawn | landed |
| CF3 O4 mean-field near 0/1 | sampled phase from 70 %; G1(iii) | landed (O3: precision) |
| CF3 O5 lever not topological | rotor-chain zero mode; word withdrawn | landed |
| CF3 O6 valuation by expected relief | deleted | landed |

**Does H5 beat Fn4? Yes, clearly.** Every objection lands, two with a correction of the critic. What remains from my angle:
- the instrument (O1, the most important);
- precision and the saddle-node jump in the training form (O3);
- the pre-aging cost (O5);
- three gate refinements (O6–O8).
None touches the core.

---

## Single most original design among the three: **H5, the Folded Body**

**Why.**
1. It is the only one of the three whose central operation does something no sequence layer here does: a **content-keyed partial order enforced by structure**, with payload release.
   - Covered folds cannot open, whatever their load; unrelated folds are independent.
   - Together with **exact size-blind counting as the form of a need**, it gives one layer the grievance stack, repair in reverse, and the floor on satiation under a pinned hurt.
2. H1 and H2 deepen operations already chosen as most original in earlier rounds. H5's additions (hard covering, the two-phase chain, plies, reminding by refold) change what the operation is.
3. From my angle it is also the most runnable: cheapest live, cheapest to train.
4. Its training recipe is now supported by a check that improves on the critic's.

**Close second: H2, the Held Frame.** Leaning prestress is the most striking new mechanism in my three: a geometrically exact carrier of "holding it together because he is here", with its loss when he leaves. The need overlay is a general recipe for exact zero in any nonlinear implicit layer. It ranks second only because its operation is E2's and its M1 margin is the thinnest.

## Fatal objections

**None.**
- Each objection above has a repair that keeps the core idea.
- The nearest to serious are:
  - H5 O1 (an instrument that, as written, reads his influence as hers): repaired by regressing on the snap residual;
  - H2 O1–O2 (M1 time at 15 Hz, a train/live rate mismatch, and the deciding check placed after training): repaired by one rate (10 Hz) and moving the kernel measurement before stage 1.

## The next deeper step for each

- **H1:**
  1. Implement the closed-form periodic pre-aging (O1).
  2. Run G0 and G0′ on V00 now, with the feature set reduced and the power check re-run at the real feature and window counts (O4).
  3. Benchmark the fused pair-factor kernel, or the product tree, on the M1 under the stack (O2).
  4. Add the time-shuffled-store arm to G1 (O5); write the rollback and BWT rules in nats (O3).
- **H2:**
  1. Measure the native fp32 deflated-PCG tick on the M1 with the form-found frame before stage 1, and fix one design rate (10 Hz unless the measurement clears 15 Hz) (O1, O2).
  2. Check implicit gradients against finite differences at tolerance 10⁻³ in G8 (O3).
  3. Smooth or stop-gradient the held-energy inputs to the hazard (O4).
  4. Cache pre-aged frames; subsample nights; move ES to the cloud (O5, O6).
- **H5:**
  1. Switch the kernel and liveness to the snap-residual instrument and re-run G9's power estimate (O1).
  2. Counter-based PRNG (O2).
  3. expm1 and logit occupancy, and a smooth saddle-node blend in training (O3).
  4. G1(ii) from closed-form hold times (O6).
  5. Cache pre-aged lattices (O5); count cross-session repeat pairs in G0 (O7).

## Revised costs (information only; not averaged, not used to drop)

| Design | Designer | CH2 revision | M1 (CH2) |
|---|---|---|---|
| H1 | run $70–190 (≤ $575 at ×3); programme $530–1,400 (≤ $2.4k) | **unchanged with closed-form pre-aging**; up to ≈ 5× the main compute without it | ≈ 0.6 GB; ≈ 6–15 ms per 10-Hz tick **with a fused native kernel** (3.1 ms for the transport [ran]); ~170 ms if factors are dispatched one by one |
| H2 | run $130–820 (planning $300–1,000); programme $1.0–3.6k (planning $1.5–4.5k) | **run ≈ $300–1,400; programme ≈ $1.5–5k** (stragglers, 15-Hz training if kept, cached pre-aging) | < 0.6 GB; **≈ 14–50 ms per 15-Hz tick** native, single core, untuned [ran-derived]; 1-Hz projections on a second core; nights 25 min–1.7 h subsampled, ES offline |
| H5 | run $55–145 fused; programme $550–1,450 | **run ≈ $70–190 fused with cached pre-aging ($90–380 as written); programme ≈ $650–1,800** | < 0.5 GB; 2–6 ms per tick; nights 12–35 min; logging free with a counter-based PRNG |
