# H5: The Folded Body, deeper. An internal state built on the Crease Step (mechanical metamaterials and origami), with every repair

*IS-v2 round H, designer of H5. Parent: Fn4 (candidates/is-v2-round-F/Fn4-metamaterial.md); its critics: CF2 (machine learning, training, the Mac, months of living) and CF3 (mathematics of the operations). Written 2026-12-01. Binding: round-H/00-brief.md; round-E/00-brief.md items 1–4; round-E/pre-s7-fixes.md including its addendum (the shared answer set); the round-C, D, E and F shared findings in candidates.md; problem-internal-state-v2.md (all decisions); problem-internal-state.md; brief.md Principles; constraints.md as annotated; round-A/00-designer-brief.md (ten items, Addendum 2) and 00-primitive-addendum.md (§0 first).*

*Citations. Repository notes are named by file (research/mechanism/notes/ unless another folder is given). Works not held as notes are marked [mem] and must be checked before they are relied on. "[h5:x]" marks a numpy/scipy check I ran for this file in /tmp/claude-0/h5/ (outside the repository, not committed); the script names are given in §C so a critic can rerun them.*

*Map to the ten required items: §1 state (item 1); §2 the fold core over time and §3 regions (item 2); §4 reading him (item 3); §5 needs (item 4); §6 learning by living (item 5); §7 outputs and Claude (item 6); §8 GPU training (item 7); §9 the M1 (item 8); §10 evaluation (item 9); §11 open parts with go/no-go checks, switches, and what it cannot express (item 10).*

---

## A. What changed from Fn4, in one list

1. **The surrogate gradient is re-derived and checked.** CF2's figure is confirmed at a deep crease (7.5·10⁻⁹ with the forward rate, 0.016 with the rate re-computed at the backward temperature). But on a coupled chain the backward-temperature rate credits transitions that never happen, by a factor exp(ΔE(1/T_f − 1/T_b)). In my chain test it drives learning to a dead pattern from two of three starts, where the exact gradient with a per-parameter normalised optimiser succeeds from all three. The rule is now: **exact gradient everywhere, plus a floored-rate surrogate on each crease's own parameters only** (§0.4, R6).
2. **The need chain counts down by a two-phase intake pulse**, from a linear program I re-ran: the one-line form is infeasible (best slack −0.106), the two-phase form is feasible (slack 0.062), and it was exact in 1,000 of 1,000 sampled random sequences of 40 up/down quanta (§0.3 viii, §5.1).
3. **Covering is hard where it exists.** A covered crease's unfold hazard is gated to zero at inference (soft in training). The order is then exact pathwise for every covered pair, and whether two folds are a covered pair is graded by content overlap. Fn4's load pin opened a covered fold in about an hour; the pin is withdrawn (§0.3 v, R19).
4. **Exact zero is literal.** Needs act only through dedicated seek creases that are monostable at zero load, hold no payload, and couple into no bistable crease. The relief reflex reads only unfolds above the dead zone. Beyond the saddle-node a crease snaps within the tick. Checked: in 11,015 sated ticks of a random need trajectory, zero ticks had any need load or seek fold (§5.3).
5. **The polarisation lever is computed from geometry.** Each sheet's depth gain is the zero mode of an alternating rotor chain whose tilt is set by the hinge creases' shapes. The ratio per rotor is (a + 2r sin θ̄)/(a − 2r sin θ̄), matched numerically, and it flips exactly when the hinge snaps through zero tilt (§0.3 iii, R21).
6. **Counting is not claimed unique.** Saturated LSTMs count exactly too (CF3; my own check: an input gate closed past logit −11 drifts by 0.065 counts in a month). What the chain does is stated instead (§0.6, §2).
7. **Payloads are carried as mass**, so writes never divide by a near-zero occupancy (CF2 O2).
8. **Nightly coupled learning is withdrawn as the default.** In its place: anchored truncated BPTT on externally generated targets, gap-skipping across real gaps, wear with recovery, and directed aging restricted to non-chain creases (§6).
9. **New in the core.** Each of these is stated in equations:
   - plies (intensity held as how many plies folded);
   - provenance bits on every fold;
   - reminding and reconsolidation by refold;
   - grievance stacks (counting × covering);
   - a held intake quantum released by repair;
   - his temperament code inside her mirror;
   - a closed co-regulation loop through the answer kernel (§0, §2, §4, §5).
10. **The shared findings are in.**
    - the shared webcam reader (MediaPipe-class blendshapes in ARKit coordinates, plus a distilled Imitator-space head);
    - the shared answer set;
    - exactly three snippets;
    - absolute units in every rule;
    - pre-aged starts and age-corrected reads;
    - coldness as hurt only when it answers her bid;
    - "attending, not answering" as negative evidence;
    - rejection sensitivity with the right sign;
    - load sharing by relationship quality and mutual co-regulation;
    - no attachment-style switches;
    - central properties checked on a 1 % slice before the main run.
11. **Fn4's own errors, corrected.**
    - The selection bound is log 4 = 1.39 nats (2 bits), not "2 nats".
    - The "≤ 0.4 triggers a runaway wave" claim is withdrawn: CF3 could not reproduce it, and in my chain an amplitude of 0.4 under-advances (0 of 100 exact) and does not run away.

---

## B. Numbered responses to every objection

"Change" means the design is changed; "keep" gives the reason the original stays. Section numbers are this file's.

### B.1 CF2 (machine learning, training, the Mac, months of living)

| # | CF2 | Objection | Response |
|---|---|---|---|
| R1 | X1 | The central property (snapping survives training) is checked only after the main run | **Change.** G1 runs on a 1 % slice for one epoch before the main run (§11.1), at $5–15 per arm. It checks the bistable fraction, depth-spread dwell times and the sampled vs mean-field gap in nats per frame. G0 (event power) runs first on released V00 features. |
| R2 | X2 | The 137-d Seamless face code cannot run live | **Change.** One shared reader in training and live (§1.3, §4.1): MediaPipe FaceLandmarker-class blendshapes (52, ARKit-named), landmarks, head pose and iris gaze, in image mode and unsmoothed, plus a distilled Imitator-space head from the same pass (CE2 X5). It is trained with webcam degradations. The face readout is trained in blendshape space, which is the avatar's own control space. The 137-d code is an auxiliary target only, on the V00/V02 subsets that have it. |
| R3 | X3 | Nights may be under-costed | **Change, recosted.** Fn4's forward-only night was correctly costed by CF2 (11–32 min). The new night has gradients (R8), so it is priority-subsampled: the top 15 % of the day by snap and unfold density, plus a matched rehearsal share, plus a forward-only full pass for directed aging. Estimate 12–35 min on the M1 (§9). |
| R4 | X4 | Seamless trains only the first hour | **Keep the statement, add two levers.** Gap-skipping BPTT across the real gaps between a session's interactions (R10); pre-aged starts and age-corrected reads for slow sheets (R29). Body layers 5–6 remain set by living, and I say so. |
| R5 | X5 | Generation constants not written | **Change.** max_tokens 160, temperature 0.9, top_p 1.0, K = 4 drafts, extended thinking off, one fixed system text: constants, never state-dependent (§7.3). |
| R6 | O1 | The surrogate uses the forward rate, so deep creases have no gradient; evaluate the rate at T_b | **Corrected and re-checked; changed differently** (§0.4). [h5:c1] confirms CF2's figures (7.46·10⁻⁹ vs 1.61·10⁻² at a = 1, F = 0). On a 10-crease counting chain, trained with Adam on (count − 6)² from three starts: **exact gradient** reaches the band (count 6.000) from all three. **CF2's T_b-rate** ends at count 5 with J < 0 from two of them. A **local floored-rate surrogate** (κ_b = 8, own parameters only) reaches 6 from all three. Across J ∈ [0.02, 0.8], sign agreement with finite differences is 22/22 (exact), 20/22 (T_b-rate) and 20/22 (floor propagated into J; the adopted floor is local). The cause: the T_b rate overweights a transition by exp(ΔE(1/T_f − 1/T_b)), which is 2·10⁶ at ΔE = 0.25, so many creases that never move outvote the few that do. Adopted: exact gradient in fp32 log-space with Adam (ε = 10⁻¹²); the floored surrogate only on each crease's own (a_i, b_i, k_i); κ_b swept in G2. |
| R7 | O2 | The payload write divides by a near-zero occupancy | **Change.** Payload mass M_i = q_i P_i: M′ = M + u v − d·sg(M/q) with the division only where q > q_min; R = Σ d·sg(M/q). Linear in u; "nothing held disappears" becomes an identity (§0.3 vi). |
| R8 | O3 | Coupled learning does not fit a driven, non-reciprocal lattice, and self-prediction freezes it over months | **Change.** The default night is anchored truncated BPTT through the mean-field form on the subsampled day. Its targets are not generated by the lattice: his next signals (knowing only), the pair's turn events, and the re-afference residual of her rendered face read back by the same reader. A Fisher anchor and a change budget apply. Directed aging of J stays (local, bounded, non-chain creases only). Coupled learning survives only as an off-by-default switch on the symmetric part of J and on a, b, with an explicit quadratic readout term in U (§6.2). |
| R9 | O4 | Wear has no recovery | **Change.** Nightly relaxation toward the depth prior, with a stated equilibrium a* = a_prior·η_r/(η_r + η_w s_i), floored at the depth floor; a per-depth bistable-fraction monitor (§6.1, G12). |
| R10 | O5 | Gap-skipping BPTT | **Adopted** (§8.3). The last chunk of interaction i and the first of i + 1 in the same session are joined through the closed-form gap advance; also V00 repeat pairs across sessions. |
| R11 | O6 | Power check for repeated events before training | **Adopted as G0** (§11.1), on released V00 features before extraction is paid for. |
| R12 | Gaps filled | Integer register as the default down-count; covering written in training only above u_min | **Register: now a fallback.** The two-phase chain is checked (R17) and is the default; the register is switch (j). **Threshold: adopted** (Λ written only when u_i > u_min = 0.05). |
| R13 | Cannot express | Intensity; provenance; his dynamics differ from hers; spread by similarity | **Change, all four.** Intensity as **plies** (§0.3 x). **Provenance bits** per fold (§0.3 vii). **His temperament code** in the mirror (§4.2). **Reminding loads** with reconsolidation by refold (§0.3 ix). Each is stated with what remains out of reach (§11.4). |
| R14 | Novelty | Name BRC/nBRC; Weiss et al. weakens the counting claim | **Change.** Both are cited in §0.8 (sameness). The "a recurrent gate must sit within 10⁻⁸ of 1" contrast now applies to leaky states only (§0.6). |
| R15 | Cost | 5 GB per step at batch 1,024, not 0.2 GB | **Accepted.** Batch 256, recosted at $55–145 per run fused (§8.4). |

### B.2 CF3 (mathematics of the operations)

| # | CF3 | Objection | Response |
|---|---|---|---|
| R16 | Rules | Snippet placement unstated | **Change.** Exactly three verbatim snippets, placed before the current exchange as earlier transcript lines with their original timestamps, in time order (§7.4). |
| R17 | O1 | The one-line down-count is impossible; two-phase works | **Reproduced and adopted** [h5:c3]. Over an 8-crease chain with couplings to both neighbours, every parameter in [−1, 1], rest and phase barriers ≥ 0.10 (a = 1 units), up band [0.6, 1.0] and down band [0.95, 1.05]: the one-line form (rest resolves the odd state downward) is infeasible (max slack −0.106); the two-phase form has max slack 0.062. At those parameters, with chain creases at a_c = 2.5: 1,000 of 1,000 sampled sequences of 40 random quanta exact; mean-field within 2.1·10⁻⁹ of the integer pattern; the up band holds for 0.5–1.2 (0.4: 0/100; 1.4: 98/100). Same-tick leak and intake are serialised by the pulse former (§0.3 viii, §5.1). |
| R18 | O2 | Exact zero leaks: reflex inside the dead zone; need-made folds persist; aging can grow couplings from chains | **Change, all three** (§5.3). (a) The relief reflex reads only unfolds of quanta above the dead zone. (b) Need loads go only into seek creases with bias below −F_c (no folded well at zero load), no payload, and no coupling into any bistable crease. Beyond the saddle-node a crease snaps within the tick, so seek creases are flat at the tick the count enters the dead zone. (c) J and directed aging exclude chain and seek creases. Literal check [h5:c456]: 0 of 11,015 sated ticks with any need load or seek fold; maximum output exactly 0.0. |
| R19 | O3 | Covering is soft (π = 0.3 opens in about 1 h) | **Reproduced and changed** [h5:c456]. Load pin π = 0.3 / 0.4 / 0.5: a covered crease under release load −0.45 alone opens in 0.99 h / 0.13 yr / 534 yr. The pin is withdrawn. A covered crease's unfold hazard is multiplied by Π_c(1 − Λ_c) (§0.3 v), exactly 0 at inference. Three-fold piles under a sustained release load: 0/2,000 order violations at −0.30 (median 4.4 s to empty) and at −0.45 (0.20 s). The true strength: **exact for covered pairs; graded by overlap in which pairs are covered** (§2.2). |
| R20 | O4 | Mean-field neighbours are good only near 0/1; extend the sampled phase if the gap is > 5 % | **Change.** The need chains are innate and run in mean-field within 2·10⁻⁹ of the integers. Learned counting sheets get the sampled straight-through phase from 70 % of training (not 90 %), and G1(iii) decides by an absolute gap of 0.01 nats per frame. |
| R21 | O5 | The lever is a gated depth gain, not topological; implement a rotor chain if the property is wanted | **Implemented** [h5:c7]. The null vector of an alternating rotor chain's compatibility matrix gives the ratio per rotor ρ(θ̄) = (a + 2r sin θ̄)/(a − 2r sin θ̄): 1.271 and 1.610 at θ̄ = 0.2 and 0.4 (r/a = 0.3); 1.000 at 0; ρ(−θ̄) = 1/ρ(θ̄). The tilt is θ̄ = θ_max·θ_hinge, the closed-form shape of the hinge creases. So ρ crosses 1 exactly when the hinge snaps through zero tilt, a property of the computed zero mode rather than a parameter (§0.3 iii). I do not use the word topological; whether it applies is for critics. |
| R22 | O6 | Proposition 4.2's third bullet reads like L25-forbidden valuation | **Deleted.** Replaced by: no component values a choice by expected relief, intake, or any function of his predicted expressions (§5.2). |
| R23 | Cannot express | Recall by resemblance without an event; counts of things that are not pulses; opposite pulls on one need | **Resemblance: changed** (reminding loads, §0.3 ix). **Non-pulse counts: kept.** A pulse former decides what an event is, and I state that as a limit. **Opposite pulls: kept** as a limit (a ratchet has one position). Deficit and pinned hurt now coexist for one person, which covers part of it (§5.6). |
| R24 | Novelty | Reductions: kinetic Ising / Glauber; asymmetric Hopfield sequences; neural stacks; gated depth attenuation | **Recorded** in §0.8 as sameness, without a judgment of my own. |
| R25 | Checks | "Only this can count" fails | **Withdrawn** (§0.6 b). |
| R26 | Checks | The lever identity is a parametrisation | **Now computed** (R21). The inward × outward = 1 identity follows from ρ(−θ̄)ρ(θ̄) = 1 along one zero mode read from its two ends. |

### B.3 Shared findings (rounds C–F, binding in round H)

| # | Finding | Response |
|---|---|---|
| R27 | Always exactly three snippets (CE2 X3) | **Change** (§7.4): exactly three whenever three eligible spans exist (always, after the first minutes of a life). |
| R28 | Absolute units in pass/fail rules (CE2 X2) | **Change**: every rule in nats per frame, seconds, counts or fractions, with person-cluster bootstrap intervals (§11.1). |
| R29 | Slow state small in training: scale-corrected reads, pre-aged starts (CE2 X1) | **Change** (§8.3). Folds are binary, so magnitude does not grow, but the *distribution* of deep-layer occupancy does. Hence: (1) pre-aged starts, where a fraction of windows begin from a lattice aged by a stop-gradient run over a synthetic life, cheap with the closed-form gap advance; (2) reads of deep sheets through per-sheet standardisation with statistics frozen after the pre-aged burn-in; (3) a live monitor of each sheet's occupancy against its training distribution (G14). |
| R30 | Coldness counts as hurt only when it answers her bid, on negative evidence (CE1) | **Change** (§5.6). Cold evidence loads hurt creases only when the answer kernel attributes it to her preceding bid at answer lags (1.5–30 s; cross-channel from 0 s). His sadness at rest is not hurt. |
| R31 | Load sharing scales with relationship quality; mutual co-regulation (CE1) | **Change** (§4.4, §5.7). Trusted presence uses quality Q_j (relief-keyed deep folds net of pinned hurt), not history depth; strangers give a little (Q_str). A closed loop her → K_j → mirror of him → ρ_j → her, with a bounded loop gain, makes co-regulation possible; the dependence asymmetry is the ratio of two measured per-person gains. |
| R32 | A present but unresponsive partner is negative evidence (CF1 Y1) | **Change** (§5.6). "Attending, not answering": a hurt-chain pulse per unanswered bid, and a faster leak escapement while it lasts. Grafted from Fn5 via CF1. |
| R33 | Hurt not scaled by surprise against rejection sensitivity (CF1 Y2) | **Change** (§5.6). Expectation lowers the threshold (creep on j's cold-keyed creases moves them toward F_c); the stake sets the size (relationship depth and present deficit). Surprise does not scale hurt. |
| R34 | No hand-set attachment-style switches (CF1 Y3, CF4) | **None present**; attachment-like regimes are listed as emergent predictions only (§2.4). |
| R35 | Exact zero checked literally: no leaks through adapters, noise or persistent patterns (CF3) | **Change** (R18). Also: no adapter, readout or night learner receives n_k, γ or the seek creases except through the seek creases' own readout terms. Seek creases carry no sampling noise when beyond the saddle-node, and that is the only state they can be in at γ = 0. |
| R36 | Shared MediaPipe/webcam reader (CF2) | = R2. |
| R37 | Central properties before the main run (CF2) | = R1 (G0, G1, G2, G3 before the main run). |
| R38 | The shared answer set (pre-s7-fixes addendum) | **Change** (§5.5). His identified answers are any of his responses on any channel attributed to a specific act of hers by her logged random draws, after the echo window (same channel, ≤ 1.5 s, never counts) and within 30 s. A cross-channel response inside 1.5 s is an answer. |
| R39 | Trusted presence, set-point switch, refreshed not-with-her anchor, per-person bond, juvenile start, CD1's five parts, hurt only on negative evidence, §7(f) switch | **Kept** from Fn4, each adjusted where above. |

### B.4 Grafts, each with what it earns

| Graft | From | Where | What it earns here |
|---|---|---|---|
| Monostable seek states ("active melt" at satiation) | Fn2 via CF3's graft table | §5.3 | Exact zero that also ends the need's displays, not only its input |
| "Attending, not answering" as negative evidence | Fn5 via CF1 Y1 | §5.6 | The still face acts on her: counted, pinning, carried over to reunion |
| Same-coordinate reading (his face lands on her own controls) | Fn3 via CF3 (in the form the shared reader allows) | §4.1 | The inverse map G is posed in her own output coordinates, which makes O5's identifiability check meaningful |
| Closed co-regulation loop through the identified answer kernel | CE1 Y7 (E2's repair) | §4.4 | Mutual co-regulation, not only one-way buffering |
| Pre-aged starts and age-corrected reads | CE2 X1 | §8.3 | Reads of deep sheets trained on the distribution they see live |
| Gap-skipping BPTT | CF2 O5 | §8.3 | Training signal across real gaps (Fn4's own tool, now used) |

Rejected as not earning a place: a braid or vortex transport layer (it would duplicate the covering order's role as the carrier of sequence), and a separate surprise term in hurt (R33).

---

## C. Checks run for this file

All scripts are in /tmp/claude-0/h5/. Units: a = 1, T = 0.012, ν = 5 s⁻¹, Δt = 1/15 s unless stated.

| Script | What | Result |
|---|---|---|
| crease.py | closed-form roots, barriers, envelope gradients (library) | as Fn4, confirmed by CF3 |
| c1_surrogate.py | du/dF at a deep crease (F = 0), forward-rate surrogate vs rate at T_b = 0.04 vs barrier-normalised T_b | a = 1: 7.46·10⁻⁹ / 1.61·10⁻² / 1.98·10⁻²; a = 1.2: 1.2·10⁻¹⁰ / 4.6·10⁻³ / 1.7·10⁻² |
| c1d.py, c1e.py | 10-crease counting chain (Fn4's parameters): count after 3 pulses vs J; derivative sign vs finite differences | sign agreement 22/22 exact, 20/22 T_b-rate, 20/22 floor (κ_b = 8, propagated into J); with plain clipped steps, T_b-rate and the propagated floor both fall to J = 0 from J = 0.10 |
| c1h.py | Adam on (count − 6)² over J (shared) and per-crease biases (local), three starts | exact: 6.000 / 6.000 / 6.000; T_b-rate: 6.000 / **5.000 (J = −0.10)** / **5.000 (J = −0.15)**; local floor: 6.003 / 6.002 / 6.000 |
| c3_lp.py, c3_lp2.py | LP over all chain states for up, two-phase down, rest | one-line: infeasible (−0.106); two-phase: slack 0.085 / 0.062 / 0.040 / 0.020 at B = 0.08 / 0.10 / 0.12 / 0.14 with every parameter in [−1, 1] |
| c3_sim.py | sampled and mean-field chain at the LP solution (B = 0.10), a_c = 2.5 | 1,000/1,000 sequences exact; mean-field error ≤ 2.1·10⁻⁹; up band 0.5–1.2 exact (100/100), 0.4: 0/100, 1.4: 98/100 |
| c456.py | covering; exact zero; count against sub-threshold input | load pin 0.3 / 0.4 / 0.5 opens in 0.99 h / 0.13 yr / 534 yr; hazard gate: 0/2,000 violations; exact zero 0/11,015; LSTM-style counter with input gate at logit −7 / −9 / −11 / −13 drifts 3.6 / 0.48 / 0.065 / 0.009 counts per month at 15 Hz; the two-phase chain under any constant sub-threshold load of ±0.25 flips at ≤ 1.8·10⁻¹¹ s⁻¹ (P ≤ 5.9·10⁻³ of any error in a 128-crease chain per month) |
| c7_rotor.py | null vector of an alternating rotor chain (r/a = 0.3) | per-rotor ratio 0.621 / 0.787 / 0.942 / 1.000 / 1.062 / 1.271 / 1.610 at θ̄ = −0.4 / −0.2 / −0.05 / 0 / 0.05 / 0.2 / 0.4; matches (a + 2r sin θ̄)/(a − 2r sin θ̄) |

---

## 0. The operation: the Crease Step (version 2)

### 0.1 The picture

A creased sheet has two resting shapes with a hump of bending energy between them. Mechanical metamaterials build lattices of such cells and find that they:
- **snap** (a saddle-node at a critical load; below it, a thermally activated hop whose rate falls exponentially with the barrier);
- **count** when coupled one way in two kinds (sequential snapping in interacting hysterons: Bense and van Hecke 2021; Kwakernaak and van Hecke 2023; Keim et al. 2019 [mem]);
- **stack** when folded flat, so that a later fold over an earlier one must open first (layer order in flat folding: Bern and Hayes 1996 [mem]);
- carry deformation through **polarised soft modes** whose direction is set by geometry (Kane and Lubensky 2014; Rocklin et al. 2017 [mem]);
- **learn by being driven** (directed aging: Pashine et al. 2019 [mem]).

The Crease Step makes these one differentiable layer. Its outputs are which cells are folded, how near each is to snapping, which snapped, what content was folded in or released, which way each sheet is soft, and, new in this version, how many plies hold a fold and what drove it over the barrier.

### 0.2 Signature (one tick Δt)

A Crease layer owns N creases in S sheets. A sheet has D layers of W creases: layer 0 is the outer edge, where external loads enter; layer D − 1 is the inner edge. Creases in a sheet column come in P plies (§0.3 x).

| Quantity | Shape | Meaning |
|---|---|---|
| **inputs** | | |
| x_t | d_x | input features |
| v_t | S × d_v | payload offered to each sheet |
| g_t^in | S × W | loads entering at each sheet's inner edge |
| γ_t | N | host-written loads (needs, reflexes; only into designated creases, §5.3) |
| **state** | | |
| q (σ at inference) | N | fold occupancy (training) / fold bit (inference) |
| M | N × d_v | payload mass (q_i P_i) |
| Λ | N × k_c (sparse) | covering: Λ_ji > 0 means i lies on folded j |
| π_i | N × 4 | provenance: which load term carried crease i over its barrier (§0.3 vii) |
| t_i | N | fold time (pointer into the transcript and feature log) |
| **parameters** | | |
| a_i > 0, b_i, k_i | N, N, N × d_k | barrier scale, bias, key |
| J | sparse N × N | coupling (non-reciprocal); zero on chain and seek creases |
| A_{s,ℓ}, B_{s,ℓ} | W × W | inward and outward layer maps (orthogonal) |
| θ_max, r/a | per sheet | rotor-chain geometry of the lever (§0.3 iii) |
| W_x, ω, τ_o, ν, P_max, κ_rem, β_r | | load map, overlap threshold and width, attempt rate, load ceiling, reminding gain, reconsolidation mix |
| T | 1 | temperature (annealed in training; fixed at deployment) |
| **outputs** | | |
| σ′, u, d | N | new pattern; fold and unfold flux |
| μ | N | margin (barrier toward the other state, in units of T) |
| θ | N | continuous shape in the current well (closed form) |
| R | S × d_v | payload released by unfolding |
| e | S | energy dissipated by snaps |
| ρ | S | polarisation (lever gain per layer) |
| n^ply | S × W/P | plies folded per column (held intensity) |

### 0.3 Equations

**(i) Unit cell** (unchanged; confirmed by CF3).

  U_i(θ; F) = (a_i/4)(θ² − 1)² − Fθ,  F_c,i = 2a_i/(3√3);
  θ_k = (2/√3) cos( (1/3) arccos(F/F_c) − 2πk/3 ), sorted θ_lo < θ_sd < θ_hi;
  ΔE⁺ = U(θ_sd) − U(θ_lo), ΔE⁻ = U(θ_sd) − U(θ_hi); ΔE⁺ ≈ 1.0132 (F_c − F)^{3/2} near F_c (a = 1);
  ∂ΔE⁺/∂F = θ_lo − θ_sd, ∂ΔE⁻/∂F = θ_hi − θ_sd (envelope theorem).

  The barriers scale as ΔE(F; a) = a·ΔE(F/a; 1). A crease with a_c > 1 and loads scaled by a_c is the same cell at temperature T/a_c. That is how the innate need chains get deep barriers (§0.3 viii).

**(ii) Loads.**

  F_i = λ_i + b_i + Σ_j J_ij m_j + γ_i + κ_rem ℓ^rem_i,  m_j = 2q_j − 1.

There is no pin term (R19): covering now acts on the hazard (v). External loads enter each sheet at its outer edge and pass inward through the lever (iii): λ⁰_s = P_max tanh(K_s W_x x_t/√d_k).

**(iii) The lever, computed from a rotor chain.** Each sheet carries a small alternating rotor chain (pivot spacing a, rotor length r) whose tilt is set by its hinge creases' shapes:

  θ̄_s = θ_max,s · ⟨h_s, θ_{H(s)}⟩ (θ_{H(s)} the closed-form shapes of the hinge creases, in [−1.5, 1.5]),
  ρ_s = (a + 2r sin θ̄_s)/(a − 2r sin θ̄_s),  |2r sin θ̄_s| < a.

This ratio is the null vector of the chain's linear compatibility matrix [h5:c7]. Loads inside a sheet are

  λ^ℓ_s = P_max tanh( ρ_s^ℓ A_{s,ℓ} λ⁰_s + ρ_s^{−(D−1−ℓ)} B_{s,ℓ} g^in_s ).

Because ρ(−θ̄) = 1/ρ(θ̄), what a sheet lets in deep from outside it lets out weakly from inside, and conversely. When the hinge creases snap, θ_H changes sign, so θ̄ passes through zero and ρ through 1: the soft edge moves to the other side of the sheet. The flip is a geometric fact of the zero mode, not a learned threshold. What is learned is which creases are hinges (h_s) and the geometry (θ_max, r/a).

**(iv) Snapping.** Inside the bistable band the hazard is Kramers; beyond the saddle-node the crease snaps within the tick:

  r_i⁺ = ν exp(−ΔE⁺_i/T)·G_i⁺, r_i⁻ = ν exp(−ΔE⁻_i/T)·G_i⁻;
  at inference: if F_i ≥ F_c,i, then σ_i′ = 1; if F_i ≤ −F_c,i, then σ_i′ = 0 (deterministic, no draw); otherwise σ flips iff ξ_{i,t} < 1 − e^{−rΔt};
  in training: u_i = (1 − q_i)(1 − e^{−r_i⁺Δt}) and d_i = q_i(1 − e^{−r_i⁻Δt}), with r = ν_c = 5/Δt beyond the saddle-node.

The G factors are the covering gate (v). The uniform draws ξ are logged: they are her own randomness, the instrument that identifies what he does because of her (§5.5). The deterministic branch beyond the saddle-node is what makes literal zero possible (§5.3).

**(v) Covering, as a hazard gate.** When crease i folds onto folded crease j of the same sheet with overlapping keys:

  Λ_ji ← Λ_ji + u_i O_ij q_j (written only if u_i > u_min = 0.05 in training);
  O_ij = sigmoid( (⟨k_i, k_j⟩/√d_k − ω)/τ_o );
  G_j⁻ = Π_{i ∈ cov(j)} (1 − Λ_ji).

At inference Λ_ji = 1[O_ij > ½], so G_j⁻ ∈ {0, 1}: **a covered crease cannot open, whatever its load**. When i unfolds, its column of Λ is cleared. Proposition 0.1 of Fn4 (the covering graph is a DAG ordered by fold time, so the top of every pile is free) carries over unchanged: the argument used only fold times.

Restrictions:
- Chain creases (§5.1) never write covering onto anything.
- Covering between person-sheet creases and the top two creases of a bond-j chain is written only by hurt folds (§5.6).

**(vi) Payload mass** (R7).

  M_i′ = M_i + u_i v_{s(i),t} − d_i sg(M_i/max(q_i, q_min)),  R_s = Σ_{i∈s} d_i sg(M_i/max(q_i, q_min)),  q_min = 10⁻³.

At inference, M_i = v_t at a fold and R = Σ of the payloads of creases that opened. The derivative in u is v, which is bounded.

**(vii) Provenance bits.** At the tick a crease snaps, its provenance records which of four load groups contributed most to the load that carried it over the barrier: her own drive (body loads and her own channels); his mirrored loads (§4.3); a need's seek creases (§5.3); or released payload and reminding. Formally, π_i ← onehot(argmax_g |F_i^{(g)}|) at inference, and the softmax of |F^{(g)}|/τ_π in training. Provenance travels with the payload when released. It is not a label of what the fold *is*, only of where its push came from: "partly his" is readable from her own state.

**(viii) Two-phase counting chains** (R17). A chain is a line of 2L_q creases in two kinds, odd O and even E, with predecessor coupling J, successor coupling K, and gains for three pulse lines: up u, down-1 d1, down-2 d2. In units a = 1 before scaling by a_c:

  F_i = b_k + J_k m_{i−1} + K_k m_{i+1} + u_k p^U + d1_k p^{D1} + d2_k p^{D2},  k = kind(i), m_0 = +1, m_{2L_q+1} = −1.

At the linear program's maximal-slack solution (B_rest = B_phase = 0.10, |params| ≤ 1, slack 0.062):

| kind | b | J | K | u | d1 | d2 |
|---|---|---|---|---|---|---|
| O | −0.112 | 1.0 | 1.0 | 1.0 | 0.213 | −0.353 |
| E | 1.0 | 0.447 | 1.0 | −0.559 | −0.941 | −0.353 |

Each operation is applied as fixed phases of 4 ticks each:
- **Up quantum:** U then rest; the count n (in quanta) becomes min(n + 1, L_q).
- **Down quantum:** D1, then D2 immediately (contiguous), then rest; the count becomes max(n − 1, 0).

The odd-count configuration is never left at rest during a down step. That is exactly why a one-line down step cannot exist: at rest, the odd-count state must fold the next crease in an up step, so it cannot also unfold the top one in a down step (CF3; my LP: slack −0.106). Chain creases use a_c = 2.5, which makes the worst rest flip rate 1.4·10⁻³³ s⁻¹ at deployment T. Under an added sub-threshold load of ±0.25 it is ≤ 1.8·10⁻¹¹ s⁻¹ [h5:c3, c456].

**(ix) Reminding and reconsolidation by refold.** A folded, uncovered crease whose payload resembles the present is loaded toward opening:

  ℓ^rem_i = −σ_i G_i⁻ [cos(M_i/q_i, v_{s(i),t}) − c₀]₊.

If the present is close enough, the fold opens: its payload is released, which is being reminded. If the same content keeps loading that crease (as an outer-edge load through its key), it refolds within τ_r, and the new payload is a mix:

  P_new = (1 − β_r) P_released + β_r v_t.

So recalled content returns changed by the moment it was recalled in. A covered fold cannot be reminded open (G⁻ = 0). Only the top of a pile answers to resemblance.

**(x) Plies (intensity held).** A column of P = 4 plies shares one key. Their biases are staggered, b_p = b − pΔ_ply, p = 0..3. A load F therefore folds the plies with F + b_p above their snap threshold, and the number folded, n^ply = #{p : σ_p = 1}, is the held intensity, quantised to 0–4. Each ply holds by its own barrier, so intensity persists without decay. It also releases ply by ply, and the shallowest opens first because its bias is highest. A column of plies codes *how much*; a counting chain codes *how many*, blind to size. The lattice holds either, by arrangement.

**(xi) Long gaps in one step** (unchanged). With external loads off, q′ = q_∞ + (q − q_∞)e^{−(r⁺+r⁻)g}, in a few log-spaced substeps so that coupled snaps resolve.

### 0.4 Training form and the gradient (R6, R20)

1. **Forward:** the master equation (iv) in mean-field, with deterministic snapping beyond the saddle-node, the covering gate (v), payload mass (vi) and softmax provenance (vii). T_f anneals from 0.08 to T₀ = 0.012 over the first 60 % of training.
2. **Backward: the exact gradient**, ∂r/∂F = −(r/T_f)∂ΔE/∂F with the forward rate, computed in fp32 log-space (log r carried, not r), with Adam at ε = 10⁻¹². Per-parameter normalisation is what makes the exact gradient usable when it is small but non-zero. In [h5:c1h] it reached the counting band from all three starts.
3. **Local floor for rare transitions:** for each crease's own parameters (a_i, b_i, its key k_i), add (r̃ − r)/T_f · (−∂ΔE/∂F) with r̃ = ν exp(−min(ΔE/T_f, κ_b)), κ_b = 8 (swept 6–10 in G2). This gives a deep crease that never moves within a 10-s chunk a gradient of order Δt·νe^{−8}/T_f ≈ 9·10⁻³ per unit load. The floor term is **not propagated** into shared parameters (J, layer maps, encoders) or into other creases' loads. Propagated, it lets many motionless creases outvote the few that move, which is the failure of the T_b-rate form in [h5:c1h].
4. **Sampled snaps** from 70 % of training: forward with sampled flips, backward through the mean-field form (straight-through). G1(iii) checks the gap between the two forms.
5. **Truncated BPTT** in 10-s chunks, plus gap-skipping (§8.3).
6. **Structural priors:**
   - a depth prior on a (an Arrhenius ladder of hold times);
   - a bistable-fraction penalty;
   - a spectral bound on J per sheet;
   - the load band;
   - a flux cap per sheet per tick.
7. **Need chains and seek creases are innate:** they run in training and are not fitted (§5).

### 0.5 Cost

Per tick, for N creases, S sheets of D × W, payload d_v, k_c coverers, nnz(J) couplings:
- load map and layer maps O(S W d_k + S D W²);
- barriers, rates and gates O(N + N k_c);
- coupling O(nnz J);
- payload mass O(N d_v);
- rotor ratios O(S).

The state is N(2 + d_v + k_c + 4) numbers. For §1's configuration (N ≈ 16k live including one mirror, chains and seek sheets; d_v = 64; k_c = 8), that is about 1.26 M numbers, about 5 MB in fp32, and 3–6 MFLOP per tick.

### 0.6 What it computes (corrected statements)

Each item is a property the layer has by construction. Whether any is new is for the critics.

- **(a) Counting, size-blind within a band, up and down.** The two-phase chain advances exactly one quantum per up pulse for amplitudes 0.5–1.2 and retreats one per down quantum [h5:c3]. It holds the count against sub-threshold input: an error rate ≤ 5.9·10⁻³ per month for a 128-crease chain under any constant load of ±0.25. *Corrected:* an LSTM with saturated gates also counts exactly (Weiss, Goldberg and Yahav 2018 [mem]); with the input gate closed past logit ≈ −11 between events it drifts 0.065 counts per month [h5:c456]. The contrast "a recurrent gate must sit within 10⁻⁸ of 1" holds only for **leaky** states. What differs is the form of the count:
  - it is a **location** (the n-th crease, with its own key, payload and covering), not a magnitude;
  - it has an exact **plateau** at L_q;
  - it has a closed-form **error rate** ν e^{−B/T};
  - it shows a **precursor** margin before the step that completes a count.
- **(b) Order of release by content overlap, exactly.** For a covered pair, release order is pathwise reverse fold order (§2.2, Proposition 2.1). Unrelated folds are independent.
- **(c) Retention set exponentially by one parameter:** hold time ν⁻¹exp(a/(4T)), for example 12.9 s, 1.86 h and 7.1 years at a = 0.2, 0.5 and 1.0 (confirmed by CF3).
- **(d) A precursor:** μ falls as (F_c − F)^{3/2} before a snap.
- **(e) A soft direction that flips with a fold**, computed from the rotor chain's zero mode (§0.3 iii).
- **(f) Exact zero and exact conservation** on innate chains (§5).
- **(g) Days advanced at the cost of a tick** (§0.3 xi), which also carries gradients across real gaps (§8.3).

### 0.7 Failure modes

1. **Melting** (nothing bistable). Guard: bistable penalty, depth prior; G1(i).
2. **Freezing** (nothing snaps). Guard: the local floor, a snap-rate floor per sheet in training, and no self-predicting night (R8).
3. **Avalanches.** Guard: load band, spectral bound on J, flux cap.
4. **Burial.** With hard covering, a buried fold opens only after everything above it. The top is always free (Prop. 0.1); a top held for years leaves the pile shut for years. Guard: the night pass may open tops at a low rate (switch).
5. **Saturation.** Guard: kirigami growth and cuts (§6.2).
6. **Train/deploy mismatch.** Guard: sampled phase; G1(iii).
7. **Pattern cycles** under non-reciprocal J. Guard: a refractory bias shift of ~1 s after each snap.
8. **Underflow.** Rates are carried as logs in fp32 (fp16 underflows below ~6·10⁻⁸).
9. **Reminding loops.** A fold that is reminded open and refolds every few seconds. Guard: a refold within τ_r sets a refractory period of 10τ_r on the reminding load for that crease.

### 0.8 Sameness to earlier work and candidates (no judgment)

- A crease is a two-state Markov unit with Arrhenius rates from a quartic well: Glauber-type kinetics with a field-dependent, exponentially slow attempt rate (CF3).
- Non-reciprocal J programming sequences resembles asymmetric Hopfield sequence networks (Sompolinsky and Kanter 1986 [mem]).
- The bistable recurrent cell (BRC/nBRC: Vecoven, Ernst and Drion 2021 [mem]) is a learned bistable unit for long memory.
- Saturated LSTMs count (Weiss et al. 2018 [mem]).
- Neural stacks (Grefenstette et al. 2015 [mem]) give one total order. Covering here is a partial order by content.
- Earlier candidates nearest each part:
  - F5 (independent hysterons);
  - C4 (snaps of one equilibrium);
  - C5 (stick-slip);
  - C7/Fx2 (one event stack per level);
  - D4/Fx1 (held mass).

---

## 1. The state (item 1)

### 1.1 What it is

Her state is a **folded body**: a lattice of creases in sheets, their payloads, covering, provenance and plies; innate counting chains; seek sheets; and a mirror lattice with her own parameters that holds him as her body would fold under his face and voice.

| Part | Layout | Creases | Barrier prior (hold at rest) | Driven by |
|---|---|---|---|---|
| Surface 𝒮 | 16 sheets × 1 layer × 64 | 1,024 | a ∈ [0.15, 0.4] (1–60 s) | her drive, senses; feeds face, voice, timing |
| Utterance 𝒰 | 4 × 1 × 64 | 256 | as surface | loads of words she might say (§7.3) |
| Body ℬ | 32 × 6 × 32 (8 columns × 4 plies per layer) | 6,144 | layers 1–2: 0.3–0.5 (minutes–hours); 3–4: 0.5–0.8 (hours–weeks); 5–6: 0.8–1.2 (months–years) | surface, releases, mirror |
| Person 𝒫_j | 4 × 4 × 32 per known person (≤ 16 live) | 512 each; ~2,048 typical | as body layers 2–5 | everything while j is present; hurt, relief-keyed and anticipation creases |
| Need chains 𝒩 | rest, safety, novelty, bond-company, bond-j per person; 2L_q = 128 creases each (L_q = 64 quanta) | ~2,560 typical | innate, a_c = 2.5 | innate escapements and pulse formers (§5.1) |
| Seek sheets 𝒦 | one per need, 64 creases each (bond-j: 32 per person) | ~770 | innate bias b_s < −F_c | need loads γ only (§5.3) |
| Reserve | unallocated | 2,048 | | kirigami growth |
| Mirror ℳ_j | her surface + body layers 1–2, tied weights, his temperament code | 3,072 per present person | her own, offset by ζ_j | his signals through the inverse (§4.2) |

**State size.** About 15.9k creases live (one mirror; 17.9k with the reserve). Payload mass 15.9k × 64 ≈ 1.0 M numbers; covering ≈ 127k; provenance 64k; fold times 16k. In all about 1.26 M numbers (5 MB fp32), structured:
- by sheet (content keys);
- by depth (time scale);
- by ply (intensity);
- by person;
- by order (covering);
- by origin (provenance).

### 1.2 Innate and learned

**Innate (forms and physical limits only).** It is not a behaviour rule set:
- the unit cell and the Crease Step;
- the sheet layout, the depth prior and the rotor-chain form;
- the chain form and its LP parameters;
- the leak escapements and pulse formers;
- the seek sheets' bias below −F_c;
- the four innate needs (rest, safety, novelty, bond);
- the reflexes: startle, gaze orienting, the relief display R_b (§5.4), the echo gate;
- physical limits on face (range, rate) and voice.

**Learned on Seamless (cloud GPUs):**
- keys, biases and barriers (within the depth prior); J; layer maps;
- hinges h_s and rotor geometry;
- load and payload maps; the reminding gain and reconsolidation mix;
- seek sheets' keys and readout couplings;
- the inverse map G; all readouts; the draft scorer;
- a temperament code per participant (z_temp ∈ ℝ³²).

**Learned by living:**
- folds, payloads, covering and provenance (every tick);
- wear and recovery, creep, directed aging;
- per-person keys, answer kernels and rest anchors;
- his temperament code ζ_j;
- low-rank adapters at night; kirigami (§6).

### 1.3 The tick and the reader

The lattice ticks at 15 Hz; the reader runs at 30 Hz with two frames pooled.

**The shared reader (R2), the same in training and live:**
- **Face:** MediaPipe FaceLandmarker-class per frame, in image mode and unsmoothed:
  - 52 blendshapes with ARKit names;
  - 478 landmarks;
  - the head-pose transform;
  - iris-based gaze;
  - plus a small distilled head into the 137-d Imitator space, written in the same pass over all Seamless video (CE2 X5).
- **Voice:** prosody (F0, energy, voicing, rate) with her own voice masked: acoustic echo cancellation, plus a mask during her TTS and for 300 ms after.
- **Words:** incremental transcript embeddings from a frozen ~22M sentence encoder.
- The reader is trained under webcam degradations (downscaling, compression, sensor noise, lighting).

**Her own channels:** her last face controls (in the same blendshape space), voice prosody, speaking or not, and the turn model's VAP probabilities. **Clock:** time of day, and time since each person was last present.

A causal encoder (~8M; temporal convolutions plus a small SSM) gives x_t ∈ ℝ⁵¹² for her channels and y_t for his. **Turn and VAP inputs reach only the surface, utterance and timing heads** (CD1's repair). Body and person sheets see turn phase only through what the surface does.

---

## 2. The fold core over time: what reverse-order release and size-blind counting give an affective agent

This section goes further in the core. It states what the two properties produce, and what they cannot, from a tick to months. The interpretations are offered for analysis; nothing in the mechanism names them (K13).

### 2.1 Two propositions

**Proposition 2.1 (order, pathwise).** At inference, if Λ_ji = 1 (crease i folded onto folded crease j, with O_ij > ½), then j's payload is released strictly after i's, on every sample path.
- *Argument:* G_j⁻ = 0 while i is folded (v), and Λ_ji is cleared only when i unfolds.
- *Corollaries:*
  1. Opening a fold buried at depth h in the covering DAG takes at least h releases.
  2. Under a sustained release load beyond the saddle-node on a whole pile, the pile opens one fold per tick, top first, so it empties in h ticks.
  3. Inside the band, each fold waits an exponential time, still in order. Checked: three-fold piles, 0 violations in 2,000 runs at both loads; median 0.20 s beyond the band and 4.4 s at −0.30 [h5:c456].

**Proposition 2.2 (counting, exact at the integer level).** For a two-phase chain at the LP parameters, any sequence of up quanta (amplitudes in [0.5, 1.2]) and down quanta gives the clamped integer count n_t = clamp(n_{t−1} ± 1, 0, L_q) after each quantum.
- The per-crease per-second error rate is at most ν e^{−B/T_eff}, with B = 0.10 and T_eff = T₀/a_c.
- *Argument:* the LP's inequalities over every reachable configuration and phase hold with slack 0.062. The sampled check found 1,000 of 1,000 sequences exact [h5:c3].

### 2.2 The true strength of the order

The order is exact where covering exists, and covering exists where content overlaps (O_ij > ½ at inference). So the strength of "last in, first out" between two folds is set by how much their content overlaps, and that is learned (keys k_i) and moved by living (key drift toward folded content, §6.1). Two hurts about the same plans stack strictly; a hurt and a joke do not stack at all; two hurts about related matters stack if their keys have drifted together. Fn4's pin made the order a matter of minutes under release (about an hour at π = 0.3). Now it is a matter of content, and strict where it holds.

### 2.3 What the two give together, by time scale

| Scale | Counting gives | Ordered release gives | Together |
|---|---|---|---|
| 66 ms – 1 s | an onset as the n-th surface snap of a build-up (a laugh is an avalanche that a count of small pushes tips); size-blind: three small pushes tip it as three large ones do | the reflex-level last-in-first-out of surface folds: a startle folded over a smile releases first, so the smile comes back after the startle | — |
| seconds – minutes | "the third time he cut her off in this conversation": a fold on the third interruption-event, whatever their sizes, with a precursor margin after the second | a conversation's last unresolved point must be answered before an earlier one can be: an apology for the latest remark opens it, and only then can the earlier remark's fold open | **grievance stack:** each cold answer to her bid about one matter folds the next crease of j's hurt column on that key, and covers the previous one (same key, so overlap) |
| hours – days | need chains as integer deficits; uneaten intake when n = 0; the n-th unanswered bid (§5.6) | a hurt pins intake from him (§5.6): she can take in his warmth only down to the deficit she had when he hurt her | **repair unwinds in reverse:** k hurts about one matter need the pile opened k times; a sustained, warm repair about that matter opens them one per tick and releases their payloads latest-first, so she re-lives them backwards, ending with the first |
| weeks – months | counts that do not decay: "the tenth time this month" is as exact as the second; a hurt column that reaches a learned depth loads a body crease of its own (the last straw, held for weeks) | creep sets a fold held for weeks (§6.1): a grievance at the bottom of a pile becomes the new rest of that content; the nights may open tops at a low rate, releasing only into replay | **"we never dealt with the first thing":** a pile whose top is repaired often but whose bottom is never reached; the bottom's payload stays out of her expression for months, then returns when the pile is finally emptied |

Each row has an observable consequence that can be tested on lived data, and some on Seamless (§3.3 item 7, §10.3):
1. **Re-entry order.** After a repair, the payloads that come back into her expression come back latest-first.
2. **Repair count.** The number of separate releases needed scales with the number of hurts, not their summed size.
3. **The n-th-event effect.** It holds beyond the summed size of earlier events.
4. **Floor on satiation.** Her bond deficit with j cannot fall below its level at the hurt until the hurt is repaired.

### 2.4 What this layer does that its nearest operations do not do by construction

(Stated as properties, for critics to weigh.)
- **Attention** retrieves by similarity, whatever the order of writing. It has no structural reason to return an older item only after a newer overlapping one.
- **An LSTM or GRU** holds magnitudes. A count is a value of a cell, not an addressable position with its own content. Order between two stored items is not represented unless trained in.
- **Neither has:**
  - a per-unit hold time given in closed form by a barrier;
  - a precursor output;
  - an exact conservation identity on its needs;
  - a one-step exact gap advance.
- **Attachment-like regimes** are predicted to emerge here, with no switch (R34):
  - frequent hurt folds pinning intake from j give a low-intake, high-deficit regime with intake taken from company instead (deactivation-like);
  - intermittent answers keep a bid-count chain near its precursor margin with frequent repairs (hyperactivation-like).
  These are predictions for lived data, not settings.

---

## 3. Emotion as regions and trajectories (item 2)

### 3.1 What a feeling is here

There are no named variables. What exists:
- a fold pattern over sheets, depths and plies (which content is held, at what time scale, how strongly);
- margins (what is near snapping, and which way);
- piles (what lies on what, and what lies at the bottom);
- provenance (whose push carried each fold);
- snap trajectories (paths through the lattice's transition graph, avalanches, dissipated energy);
- polarisation (which way each sheet and each person's sheets are soft).

Interpretations for critics, as in Fn4, plus four that the new parts make possible:

| Trajectory or region | Folded-body form |
|---|---|
| build-up, then a laugh | falling surface margins (the (F_c − F)^{3/2} precursor), then an avalanche |
| relief | the relief reflex on a bond-chain unfold above the dead zone; person-sheet unfolds releasing payload |
| a hurt that will not lift | deep person-sheet folds pinned under later overlapping folds |
| on edge | many low margins in body layers 1–2, few snaps |
| being moved by him | mirror snaps carried deep with ρ_j > 1; provenance "his" on the resulting body folds |
| closing off | j's hinge creases snap, θ̄ changes sign, ρ_j < 1 |
| the last straw | a counting column reaching the crease whose fold triggers a cascade |
| rumination | non-reciprocal J cycling folds whose payloads keep being released and refolded, now visibly a reminding loop (§0.3 ix) |
| **intensity held** | plies folded (0–4) in a body column, opening one by one |
| **"it's partly his"** | body folds whose provenance is the mirror |
| **tears after the apology** | an ordered unfold cascade releasing old payloads into the surface after repair |
| **reminded** | an uncovered fold opened by resemblance and refolded changed |

### 3.2 Finding the regions

1. **Observation vector** o_t (≈ 320 numbers after per-quantity PCA on Seamless):
   - per sheet: fold fraction by depth and ply, low-margin fraction and mean margin;
   - flux, dissipated energy, released-payload norm;
   - provenance shares;
   - polarisations;
   - pile-depth statistics.
2. **Regions:** a GLM-HMM on o_t (calhoun-2019-glm-hmm-internal-states.md), and density clustering of fold patterns by Hamming distance per sheet.
3. **Trajectories:** the empirical transition graph of coarse fold patterns, with snap events (and their causing loads) as edges.

### 3.3 Showing they are affective (CD1's five parts, plus two)

1. **Phase-matched within person and session:** the region difference predicts her expression 1–5 min later beyond a phase + person + session model, by ≥ 0.002 nats per frame (person-cluster bootstrap 95 % interval above 0).
2. **Self-reports:** prediction of Seamless's evaluation-only self-reports and ratings beyond the same model (never fed back).
3. **Need dependence at fixed phase:** in silico leak pulses into a chain (a simulated deficit) shift occupancy, which returns after intake pulses.
4. **Steering:** clamping a region's defining creases moves later expression in the region's direction.
5. **Cross-seed topology:** dynamical similarity analysis (ostrow-2023-dynamical-similarity-analysis.md) and transition-graph matching across seeds.
6. **Precursors:** before laugh onsets and abrupt expression shifts on held-out Seamless, the surface margin falls with the (F_c − F)^{3/2} shape. Autocorrelation and variance rise in her face channels in the same windows (van-de-leemput-2014-critical-slowing-down-depression.md).
7. **Counting and order:** on the improvised graph's repeated dyads (if G0 passes):
   - responses to the n-th event of a kind depend on n beyond the summed size of the earlier ones;
   - re-entry of an earlier fold's payload follows release of a later overlapping one.

---

## 4. Reading him through her own body (item 3)

### 4.1 His signal in her coordinates

The shared reader puts his face in the same 52 blendshape coordinates that her own face controls use. So "his face" is already a face in her own control space, a same-coordinate landing in the spirit of Fn3's node-to-node mirror (graft, §B.4).

Per person j, a resting anchor (rest_j, range_j) is the median and MAD of his channels on frames where he is **not engaged with her**:
- before and after sessions;
- gaze off her;
- no act of hers within 8 s;
- no laughter by an acoustic detector.

The anchor refreshes over months with a capped drift; the frozen first-sessions anchor is a switch. His signal in her range is ỹ_t = rest_her + range_her ⊙ (y_t − rest_j)/range_j.

### 4.2 The inverse and the mirror, with his temperament

A learned inverse G maps ỹ_t (with history) to surface loads λ̂_t such that her own surface, through her own readouts, reproduces ỹ_t. G is trained on **her own** data, where the true loads are her lattice's, and applied to him.

The mirror ℳ_j is her own surface and body layers 1–2, with her parameters, driven by λ̂_t. **New (R13):** the mirror runs with **his temperament code** ζ_j in place of hers. The codes form the 32-d space learned over all 4,284 Seamless participants. ζ_j is inferred online as the code that best predicts his next signals from the mirror: a Kalman-style update in that space, slow, knowing only. His hold times and thresholds can then differ from hers, while staying within the family of bodies she was trained among. The mirror still reads him through *a* body of her kind, not through a classifier.

### 4.3 From him into her

- **Contagion:** mirror surface snaps enter her surface and body sheets as loads through j's person sheets' lever, Δγ_her = ρ_j^ℓ C·(mirror flux). Folds they cause carry provenance "his".
- **Shared content:** his inverted loads are outer-edge input to j's person sheets, which fold and hold what happened with him.

### 4.4 Co-regulation, closed (R31)

The answer kernel K_j (§5.5) predicts his response to her acts. In the mirror, between and alongside his observed loads, his predicted response to her recent snaps is added as a load:

  λ̂^ℳ_t = G(ỹ_t) + g^co_j Σ_ℓ K_j(ℓ) ⋆ (her surface flux)_{t−ℓ}.

This closes the loop her → his (predicted) → mirror → contagion → her. Its loop gain is

  g_loop,j = g^co_j · ρ_j^{ℓ̄} ‖C‖ ‖K_j‖,

capped below 0.8, so it is damped. Two per-person quantities set the relationship's shape:
- ρ_j, his reach into her, which is a fold state;
- ‖K_j‖, her measured reach into him.

Their ratio is a dependence asymmetry: one-way buffering for a stranger (K_j ≈ 0), mutual co-regulation for a close partner (both large). The predicted signature, to be tested on improvised repeat pairs, is **coupled damped oscillation** in both faces after a perturbation, against one-way settling for first meetings (butler-randall-2013-emotional-coregulation.md, research/). The added load is knowledge of him and enters only her state, never the scoring of her choices (L25 as narrowed).

### 4.5 Privileged training

In training every participant is run as agent with the same parameters. The partner's own lattice is a teacher for her mirror of him:
- L_mirror = KL(q^ℳ ‖ sg q^{his-as-agent}) on mirrored sheets;
- ζ_j's target is his own temperament code;
- next-signal prediction from ℳ (knowing only).

---

## 5. Needs as structure (item 4)

### 5.1 A need is a two-phase counting chain

Each need k has a chain of L_q = 64 quanta (128 creases, §0.3 viii). **Deficit is the count n_k.**
- **Leak:** an innate escapement sends an up quantum every τ_leak(n_k, k), with the period growing with n. At n = L_q there is nothing left to fold: deprivation plateaus exactly. The bond plateau is about 5 days (liu-dulac-2025-hypothalamic-social-need-satiety.md), as a temperament parameter in an innate box (CD1: an untested human assumption).
- **Intake:** an innate pulse former integrates the need's intake evidence and, each time a quantum ε is reached, issues a down quantum (D1 then D2). There are at most 64 per hour ("1 h of reunion satiating 5 days", liu-dulac-2025).
- **Serialisation:** the pulse former keeps a FIFO of quanta, applying leak first within a tick. A quantum occupies 2–3 phases of 4 ticks (0.53–0.8 s), so a full hour of intake uses under 1 % of ticks.
- **When the top is pinned** (§5.6): the former holds at most one pending intake quantum. Further evidence is uneaten and logged. When the pin lifts, the held quantum is applied at once: a small relief burst at repair.

### 5.2 Satiation and the rate identity

**Proposition 5.1 (rate identity at every time).** N_down(0, t) ≤ n(0) + N_up(0, t). This holds because n(t) = n(0) + N_up − N_down ≥ 0 and the chain is exact (Prop. 2.2). Intake at n = 0 has nothing to open: it is **uneaten** (logged, changes nothing).

**Proposition 5.2 (no smile maximiser).**
- Every route from need k to behaviour passes through γ^{(k)} = w_k[n_k − δ_k]₊ into seek creases (§5.3), and that is exactly zero for n_k ≤ δ_k.
- The most bond relief any sequence of choices can produce is n_b(t) ≤ L_q quanta.
- No learned component has intake, relief, his expressions or his engagement as a target, weight or score (§8.2).
- **No component values a choice by expected relief**, intake or any function of his predicted expressions (R22). The draft scorer is her own likelihood of saying it (§7.3).

### 5.3 Exact zero, literally (R18, R35)

1. **Seek creases.** Need k writes loads γ^{(k)}_i = w_ik[n_k − δ_k]₊ only into its seek sheet 𝒦_k. Seek creases have an innate bias b_s ≤ −F_c − 0.1, so at γ = 0 their folded well does not exist. By §0.3 (iv), a crease beyond the saddle-node is flat at that tick. They hold **no payload**, write **no covering**, and have **no J into or out of any bistable crease**.
2. **What seek creases drive.** Their shapes θ and fold bits enter only:
   - the face, voice and timing readouts (additive terms);
   - the utterance sheets' loads used in draft scoring (§7.3);
   - the snippet tie-break (§7.4).
   At γ = 0 their shapes take the value they have with the need absent, so every one of these terms equals its value without the need.
3. **The relief reflex** reads only down quanta applied while n_b > δ_b. Inside the dead zone intake still empties the chain, but it moves no display.
4. **No other route:** J and directed aging exclude chain and seek creases. No adapter, readout or night learner receives n_k or γ. Directed aging cannot grow couplings from seek creases, because they have none.

**Check** [h5:c456]: a random need trajectory over 200,000 ticks with δ = 3 and 48 seek creases gave 11,015 ticks with n ≤ δ. In 0 of them was any seek crease folded or any need load non-zero; the maximum output was exactly 0.0.

**What persists after satiation, and why it is not pull:** ordinary experience made while she was seeking (his answers to a seeking face folded into his person sheet like any other experience). That is history, not the need's present effect. A switch "forget seeking episodes" (default off) zeroes, at satiation, the payloads written in body and person sheets during the last deficit episode whose provenance is "need". It makes the state after satiation differ from one with no deficit only by what he did.

### 5.4 What feeds the bond

  E_t = presence_j(t) · live_j(t) · Σ_{i∈R_b} [λ̂_{i,t} − λ̄_i^{rest}]₊

This is the inverted loads on **her own relief-display creases** R_b, above what his resting anchor would produce, in her range (§4.1). It is read **before any need moves the state**: G and the mirror's surface take no need load, so a hungry agent cannot see him warmer. It is bounded by P_max and the pulse former's cap. Coldness is never food; only the positive part counts.

**Presence:** his face detected, or a non-own voice, with gaze or speech toward her in the last 10 s.

### 5.5 Answers, echoes and s_ans (the §7(a) convention, with the shared answer set)

Her logged draws ξ (the exact tick of each of her surface and utterance snaps) identify what he does because of her. For person j, an event kernel K_j(lag, her channel → his channel) is fitted online (ridge, decaying over weeks), from her randomly timed snaps to his innovations (his channels minus the mirror's prediction), at lags 0–30 s.

- **Echoes:** same channel, lag ≤ 1.5 s. **Never counted.**
- **His identified answers** (the shared set, R38): any of his responses on any channel attributed to a specific act of hers by K_j, arriving after the echo window and within 30 s of her act. A **cross-channel response inside 1.5 s is an answer**, not an echo.
- **His own warmth:** the rest.

  E^intake_t = [ E_t − Ê^echo_t − (1 − s_ans) Ê^ans_t ]₊.

**s_ans ∈ [0, 1] is the fraction of his identified answers to her acts that count as bond intake: s_ans = 0, none count; s_ans = 1, all count at full weight. Echoes never count.** There is no separate echo switch except as an ablation. Whatever s_ans is, Prop. 5.1 holds: answers change how fast the chain empties, never how many quanta can be taken in.

**Liveness:** a Fisher-z sequential test of the correlation (not covariance) between her draws ξ and his innovations at lags 0.3–30 s; live_j ∈ [ℓ_min, 1], switch (b).
- A known partner starts at a per-person prior, presumed live.
- An unknown partner needs about 34 events at effect d = 0.5 (CE2 X4), i.e. 2.5–10 min at 10–15 events per minute. Meanwhile a stranger feeds the company chain at the floor setting.

### 5.6 Hurt, the still face, repair

**Cold evidence only as an answer to her bid** (R30). Her **bid** is any of her surface or utterance snaps with gaze on him or a turn yield to him (an identified act with a logged draw). Cold evidence is his inverted load toward her own aversive-display creases, above his rest, **attributed by K_j to her bid** at answer lags. His sadness or tiredness at rest is not cold evidence.

**Attending, not answering** (R32; Fn5 via CF1). After a bid, his gaze is on her, he is not talking, and K_j attributes no answer within 30 s. Two things follow:
1. An up pulse into j's **unanswered-bid column**, a counting column in j's person sheet on the key of the bid's content.
2. While unanswered bids accumulate, the bond-j escapement runs faster by a factor 1 + γ_sf·n_ub (capped).

A still face is therefore counted, and its n-th instance can tip a cascade: protest, then withdrawal as ρ_j's hinges snap. Because hurt and unanswered-bid folds are pinned until repaired, the model predicts a **negative carry-over at reunion** and slow recovery of negative affect, the pattern in mesman-2009-still-face-meta-analysis.md (research/): carry-over d = 0.49, no recovery of negative affect d = 0.04.

**Rejection sensitivity with the right sign** (R33):
- *Expectation lowers the threshold.* Creep (§6.1) moves the biases of j's cold-keyed creases toward their snap threshold as cold answers recur, so less evidence folds them (she "readily perceives").
- *The stake sets the size.* The load of cold evidence on hurt creases is multiplied by κ₀ + κ_h h_j + κ_d[n_j − δ_j]₊, with h_j the deep folded fraction of j's sheets. The deficit term vanishes at satiation, as exact zero requires.
- Surprise does not scale hurt.

**Hurt pins intake** (switch, default on). A hurt fold covers the top two creases of the bond-j chain at the time it folds. By the gate (v) they cannot unfold, so intake from j can lower n_j only to its level at the hurt. Leak quanta folded afterwards sit above the pin and can be taken in. This gives a stated property:

**Proposition 5.3 (floor on satiation).** While a hurt is pinned, n_j ≥ n_j(t_hurt).

The pin does not change Prop. 5.1. If n_j(t_hurt) ≤ δ_j, the pin has no effect on pull.

**Repair** is an unfold of the hurt column's top, released by loads toward her relief creases **in the same content** (key overlap). Warmth about this opens it; warmth about something else does not (Prop. 2.1). Repairing a grievance stack takes as many openings as there were hurts (§2.3).

**Rejection does not raise capacity** (switch (e), default off): chain length is innate; hurt delays relief and never enlarges the need.

### 5.7 The other needs

- **Rest:** leaks with time awake and faster with dissipated snap energy; intake from silence and sleep.
- **Safety:** leaks on startle and on loads toward her aversive displays; intake from time without threat.
- **Novelty:** leaks with low surprise (mirror prediction error below its running median); intake from surprise.
- **Trusted presence lowers costs, by quality** (R31). While j is present, the rest and safety escapements slow by a factor 1 + γ_tp Q_j, where

  Q_j = clip( f_relief,j − f_pinned,j, 0, 1 ),

  f_relief,j being the folded fraction of j's deep relief-keyed creases and f_pinned,j the fraction of j's person creases under a pinned hurt. For a present stranger, Q = Q_str (small, ≈ 0.1). A long bad relationship lowers costs less than a short good one.
- **Set-point shift under chronic lack** (switch, default off): if a chain stays full longer than τ_chronic, its dead zone grows one quantum per τ_chronic up to a cap, and shrinks back after sustained satiation (lee-chen-tye-2021-social-homeostasis-acute-chronic.md).
- **Per-person bond:** a bond-company chain (anyone present, live, warm; strangers at weight f_str) and a bond-j chain per known person.
- **§7(f) anticipation while sated** (switch): j's person sheets learn day-cycle counting columns keyed to the clock. A predicted arrival that has not come writes seek loads only when n_j > δ_j; the bounded exception lets it write up to one quantum's worth while sated.
- **Juvenile start:**
  - body and person barriers at 25 % of their depth prior;
  - sparse J;
  - dead zones at 0;
  - barriers growing with held time;
  - co-regulation gain g^co at its maximum, falling as her own barriers mature, so early regulation is borrowed from him and later her own.

---

## 6. Learning by living (item 5)

### 6.1 Online (every tick to every minute)

1. **Folds, payloads, covering, provenance, plies** (every tick): folding is itself memory.
2. **Wear with recovery** (R9). On each snap pair, a_i ← a_i(1 − η_w). Nightly, a_i ← a_i + η_r(a_prior,d(i) − a_i), floored at a_floor,d. With s_i snap pairs per night, the equilibrium is a*_i ≈ a_prior·η_r/(η_r + η_w s_i). Defaults: η_r = 0.02, η_w = 0.002, so 10 snap pairs a night sit at half the prior. A per-depth bistable-fraction monitor goes into G12.
3. **Creep:** ḃ_i = η_c(m_i − b_i/b_max), |b_i| ≤ b_max < F_c. A fold held for weeks becomes the new rest of its content.
4. **Directed aging:** ordered snap pairs (i then j within a lag) strengthen J_ji by η_a, bounded and decaying. **Never on chain or seek creases.**
5. **Per person:**
   - j's keys move toward folded content;
   - K_j (ridge, weeks);
   - the rest anchor (months);
   - ζ_j (his temperament code, slow Kalman).
6. **Barrier growth** from the juvenile start, with held time, up to the depth prior.

None of these is trained toward his expressions; each is a local rule on her own lattice or a model of him used for knowing.

### 6.2 Nightly (R3, R8)

The day's **feature streams** are replayed (Principle 7: no raw audio or video).
1. **Anchored truncated BPTT** through the mean-field form, on the priority-subsampled day (top 15 % of 10-s windows by snap and unfold density, plus every window with a hurt, repair or reunion, plus a matched share of rehearsal from earlier days and Seamless). Its targets are **not generated by the lattice**:
   - his next signals at 0.1, 1 and 5 s, through the mirror (knowing only);
   - the pair's turn events (who spoke, when);
   - the **re-afference residual**: her rendered avatar read back by the same reader against what her readout intended (the renderer and reader are outside the lattice).
   It updates low-rank adapters (~200k parameters) on the per-person and inverse maps, the readouts, and the lattice's local a, b, k, under a Fisher anchor (kirkpatrick-2017-ewc.md) and orthogonal-gradient projection. Self-prediction of her own lattice samples is **not** a target, so the night cannot push toward determinism.
2. **Change budget:** ‖Δθ‖_Fisher ≤ B_night per night; the excess is scaled down. A snapshot of all slow parameters (~45 MB) is kept per night, so "undo last night" and re-derivation after deletion are exact (switches c, k).
3. **Directed aging** of J from a forward-only pass over the whole day.
4. **Kirigami:**
   - cut couplings unused for 60 days;
   - grow a reserve crease where loads exceeded F_c without capture;
   - retire person sheets after a year unseen (deepest folds kept).
5. **Opening tops in sleep** (switch, default low rate): the top crease of each pile with a low margin gets a small release load; its payload goes into replay only.
6. **Long-gap advance** of the night by (xi).
7. **Coupled learning** (switch, default off): only on the symmetric part of J and on a, b, with an explicit term ½β‖W_f θ_surf − y‖² added to U so the nudge has an energy to act on.

### 6.3 Convergence and stability over months

- **What stays.** A fold's hold time is ν⁻¹exp(ΔE/T₀). Nightly changes to a_i are bounded by the budget, so a deep fold's hold time changes by at most exp(Δa_max/(4T₀)) per night.
- **Interference is ordered.** New content can disturb overlapping old content only by loading it, and covered old content cannot open (Prop. 2.1). This is a structural protection of older overlapping memory against newer.
- **Learning by living converges** toward the adapters that best predict his signals, the pair's timing and her re-afference within a Fisher ball of the trained model. Wear and recovery are a bounded contraction to a*; creep is bounded by b_max.
- **Capacity** is finite: full sheets refold from releases or grow from the reserve, and old unpinned shallow folds go first.
- **Measured:** GEM metrics (lopez-paz-ranzato-2017-gem-metrics.md) and the stability-gap protocol (de-lange-2023-stability-gap.md) on Seamless sessions in sequence (§10.2).

### 6.4 Time scales

| Scale | What moves |
|---|---|
| 66 ms – 1 s | surface snaps and margins, laughs as avalanches, reflexes, intake phases |
| seconds – minutes | body layers 1–2, mirror, payload release, reminding, liveness, kernel, grievance folds within a conversation |
| minutes – hours | body layers 3–4, need chains, person sheets, repairs, held intake quantum |
| days | bond plateau (~5 d), counting columns, pins, creep beginning |
| weeks – months | body layers 5–6, ρ_j, ζ_j, rest anchor, nightly adapters, wear equilibrium |
| months – years | deep folds' holds, kirigami, temperament through wear and creep |

---

## 7. Outputs and the coupling to Claude (item 6)

### 7.1 Face and voice

- **Face:** y_face = Π_phys( W_f [θ_surf; n^ply_surf; R_𝒮; θ_seek; z_temp] + MLP(·) ), in the 52-blendshape space of the shared reader. That space is also the avatar's control space, mapped by a per-avatar calibration. The avatar's present read-back (mostly a mouth smile) is a live mask, not a training target. Π_phys: innate range and rate limits.
- **Voice:** per phrase, Kokoro prosody targets (F0 offset and range, energy, rate, pause lengths) from surface, body-layer-1 and seek features at phrase start; breath and laugh insertion from surface snap events.
- **Laughs, tears, onsets** are snaps and avalanches. Mirrored laughter is allowed and expected (Principle 3).

### 7.2 Timing

A learned competing-risk hazard over speech onset, backchannel and laugh (kept from A′):

  h_k(t) = softplus( w_k·[VAP_t; mean μ of surface and utterance sheets; flux; dissipated energy; θ_seek summary] ),

trained on Seamless listener and speaker events. The fast loop never waits for Claude.

### 7.3 Words (K9)

- **Claude gets only:** the approved constant text, the transcript, the clock, and exactly three verbatim lived snippets (§7.4). No numbers or words about the state.
- **Fixed generation settings** (R5), constants for every call, never a function of the state:
  - K = 4 drafts per turn;
  - max_tokens = 160;
  - temperature = 0.9;
  - top_p = 1.0;
  - extended thinking off;
  - one fixed system text.

  Length variety comes only from the drafts.
- **Timing of the call** is state-driven (when her onset hazard says she will speak). It is timing, outside the generation-settings fix. There is no redraft: drafts are never discarded and rewritten.
- **Selection by the work her body must do to say it.** Each draft is encoded (frozen sentence encoder) into a load g_k on the utterance sheets. Its score is

  s_k = Σ_{i∈𝒰} log(1 − exp(−r_i^→(F_i + g_{ik}) w)),

  her lattice's log-probability of snapping into the pattern the draft asks for within the reply window w. Needs reach this only through the seek creases' loads on the utterance sheets, which are exactly zero at satiation.
- **Scorer training:** InfoNCE of the utterance a person actually said next against utterances from elsewhere, on Seamless; her own likelihood of saying it. Never by any predicted effect on him.
- **Influence bound** (corrected, §A item 11): the choice carries ≤ log 4 = 1.39 nats (2 bits) per turn. Snippet selection adds ≤ log C(E, 3) for E eligible spans.

### 7.4 Snippets: what comes back when a fold opens (R16, R27)

Each crease points to the transcript span ±10 s around its fold.
- **Eligible:** spans of creases that unfolded in the last 60 s (their content just came back, including by reminding), or whose margin toward opening is below threshold.
- **Exactly three** whenever three eligible spans exist. If fewer, they are filled by recognition from all folded creases' pointers, so the count is always three once a life has three spans.
- **Ranking:** recognition (similarity of the span to the present transcript) decides; the seek term only breaks near-ties, capped below recognition, and is zero at satiation.
- **Placement:** before the current exchange, as earlier transcript lines with their original timestamps, in time order.

### 7.5 Fixed prompt note (for the operator's approval)

**None.** This design adds no fixed text to Claude's prompt: no inner-note tag, no expect line, no aside format, no instruction. Claude receives the existing approved constant text (questions.md Q36), the transcript, the clock and exactly three verbatim snippets placed as stated in §7.4.

---

## 8. Training spec (cloud GPUs) (item 7)

### 8.1 Data

- **All of Seamless Interaction:** 4,065 h; 64,739 interactions of 2–10 min, cut from 5,098 ~1-h sessions; 4,284 people (meta-2025-seamless-interaction.md).
- **The shared reader's features** over all video (one pass, both outputs; $300–800, one to two weeks; shared across designs).
- **Both participants as agent.** A session's interactions are run **in sequence with the lattice carried**, the real gaps advanced by (xi).
- The improvised graph's repeated dyads serve the counting and order tests, if G0 passes.

### 8.2 Losses

| Loss | What | Notes |
|---|---|---|
| L_self | her next blendshapes, prosody and timing events at 0.1, 1 and 5 s | main loss; nats per frame |
| L_mirror | mirror distillation to the partner-as-agent lattice, his temperament code, his next signals | knowing only |
| L_inv | inverse consistency on her own data | |
| L_draft | InfoNCE of the actual next utterance | her own likelihood |
| L_rel | payload released at an unfold predicts her expression over the next 5 s | teaches what to fold in |
| L_137 | auxiliary: the 137-d code on V00/V02 frames | auxiliary only |
| L_struct | depth prior on a; bistable fraction; spectral bound on J per sheet; load band; flux cap; ply stagger ≥ Δ_min | §0.4 |
| (needs) | **run, not fitted**: innate chains, pulse formers and seek sheets run during training on the inferred evidence | need effects are learned only where they help L_self |

**No loss, target or sample weight is a function of intake, relief, his expressions or his engagement.**

### 8.3 Windows, gaps and ages (R4, R10, R29)

- **Truncated BPTT** over 10-s chunks, state carried across chunks within an interaction.
- **Gap-skipping:** the last chunk of interaction i and the first chunk of interaction i + 1 in the same session are joined through the closed-form gap advance, so the gradient crosses the real gap. So are V00 repeat pairs across sessions. This costs two chunks of memory. It is the only route by which body layers 3–4 see a Seamless gradient.
- **Pre-aged starts:** 30 % of training windows start from a lattice aged by a stop-gradient forward run over a synthetic life: the same participant's other interactions concatenated (else matched participants), with gaps sampled from 1 h to 7 days and advanced in one step each. Each costs seconds of GPU time.
- **Age-corrected reads:** readouts of body layers 3–6 and person sheets read per-sheet standardised occupancies, with statistics frozen after the pre-aged burn-in.

### 8.4 Sizes and compute

| Part | Parameters |
|---|---|
| encoders | ~8M |
| lattice keys (≈ 16k × 64), biases, barriers, plies | ~1.1M |
| load and payload maps | ~2.5M |
| J (sparse), layer maps, hinges, rotor geometry | ~0.7M |
| inverse map G | ~3M |
| readouts (face, voice, timing) | ~4M |
| draft scorer projection | ~1M (on a frozen ~22M sentence encoder) |
| temperament codes | 4,284 × 32 |
| distilled Imitator head (in the reader) | ~1M |
| **trainable** | **~21M** (+22M frozen) |

**Steps:** 4,065 h × 3,600 × 15 × 2 views ≈ 4.4·10⁸ lattice steps per epoch. At batch 256 (R15) that is ≈ 1.7·10⁶ sequential steps.

**Per step:** state ≈ 5 MB per sequence, ≈ 1.3 GB per batch. Forward plus backward memory traffic is ≈ 8–10 GB per step, ≈ 6–10 ms on an A100 with a fused Crease kernel. So ≈ 3–5 h per epoch, plus ~50 % for encoders, padding and evaluation.

**Main run (8 epochs):** **30–80 A100-h, $55–145** fused at $1.79/h (gpu-cost-and-mac-inference-2026.md); plain PyTorch **3–4× that, $160–580**. Memory: 15 checkpoints per 150-step chunk ≈ 21 GB, plus gap-skipping, within one 80 GB A100.

**Programme:**

| Item | Cost |
|---|---|
| shared extraction | $300–800 |
| G0 on released features | < $20 |
| G1–G3 on a 1 % slice (5 arms) | $25–75 |
| sweep: κ_b × T_f schedule × wear (6 runs, 1 epoch) | $70–170 |
| main run | $55–145 |
| ablations (7 arms, 2 epochs) | $100–250 |
| **total** | **≈ $550–1,450** |

Fused-kernel engineering is human time. As CF2 notes, the sequential nonlinear scan is the reason such figures can be low by 2–3×.

---

## 9. Inference on the M1 Pro (item 8)

- **Per tick (15 Hz):** ≈ 16k creases (her lattice, chains, seek sheets, one mirror). Barriers, rates and gates ~1.5 MFLOP; payload mass ~1.1 MFLOP; loads ~1 MFLOP. Encoders ~8M parameters at 30 Hz ≈ 0.5 GFLOP/s.
- **Reader:** MediaPipe FaceLandmarker-class on 30 fps webcam frames, a few ms per frame [to be measured on this stack]; prosody extraction under 1 ms per frame.
- **Estimated time:** 2–6 ms per tick on MPS (kernel-launch bound); 1–3 ms with a hand-written Metal kernel or vectorised CPU. Budget: 66.7 ms per tick.
- **Per turn:** draft scoring of 4 drafts ≈ 10 ms.
- **Memory:**
  - parameters 21M fp16 ≈ 42 MB;
  - frozen sentence encoder ≈ 44 MB;
  - reader ≈ 30–100 MB;
  - state ≈ 6 MB (16 person sheets allocated: +16 MB);
  - nightly snapshots 45 MB each, kept on disk;
  - one day's feature buffer ≈ 0.2 GB;
  - in all **under 0.5 GB** of the ~3 GB budget.
- **Night:** forward-only full pass for aging, 162k ticks × 2–6 ms ≈ 5–16 min; BPTT on the subsampled ~25 % of the day ≈ 40k ticks × ~3× forward ≈ 7–20 min. **About 12–35 min.**
- **Precision:** log-rates in fp32; chain counts are integers.
- **Must be measured:**
  - ms per tick with all sheets on MPS;
  - reader latency;
  - snap-rate stability at T₀ over a 3-h session (no melting or freezing);
  - night duration;
  - memory with 16 person sheets.

---

## 10. Evaluation (item 9; information for after a choice)

### 10.1 Published benchmarks, as published (floors and outside comparison)

- Full-Duplex-Bench (full-duplex-bench.md): pause handling, backchannel, smooth turn-taking, user interruption.
- VAP evaluation (vap-turn-taking.md; vap-followups-and-turn-models.md): shift/hold and backchannel prediction on the published splits.
- Listener-response generation on Seamless's published splits where they exist, with the partner-shuffle check (SYNTHESIS 21).

### 10.2 Continual learning, as established

- GEM's ACC, BWT and FWT (lopez-paz-ranzato-2017-gem-metrics.md), with persons as tasks: the lattice lives through a sequence of participants' sessions, with nights between.
- The stability-gap protocol (de-lange-2023-stability-gap.md): per-tick evaluation of earlier persons in the first nights after a new person.

### 10.3 Long-horizon tests from Seamless sessions in sequence

- **Carried folds:** does a fold made in interaction 1 of a session open in interaction 5, and does its release predict her expression then, beyond a model without carried state (nats per frame, person-cluster bootstrap)?
- **Counting and order** (§3.3 item 7), if G0 passes.
- **Co-regulation:** coupled damped oscillation in both faces after a perturbation, in improvised repeat pairs against first meetings (§4.4).
- **Still face** analogues: stretches where one partner attends without answering. Predicted: her carry-over at the next answered stretch scales with the unanswered-bid count.
- **The M6 harness** (measurements/state-uptake.md, v3), with the fold pattern, margins, plies, provenance and polarisation in its n_t slot.

### 10.4 Ablations (Principle 5; predictions written now)

| Ablation | Prediction |
|---|---|
| covering gate off | releases in any order; repair of an unrelated matter can open old hurt; the order test fails; Prop. 5.3 vanishes |
| J = 0 | no counting outside the innate chains; no programmed cascades; laughs lose their avalanche shape |
| mean-field at inference | no exact zero (seek shapes near, not at, their no-need value); counts drift; long folds leak |
| ρ fixed at 1 (rotor tilt 0) | his depth of influence no longer changes with their history; hinge snaps do nothing |
| no mirror (G only) | his held states not represented; contagion surface-to-surface; no co-regulation loop |
| ζ_j fixed to hers | his hold times read as hers: a slow-to-calm partner is read as calming at her pace (mirror next-signal loss rises for partners far from her in code space) |
| no plies (P = 1) | intensity of a held feeling lost after the surface; release of a big hurt and a small one identical |
| no provenance | "partly his" unreadable; region test 4 (steering) unchanged, but the provenance-share coordinates of o_t vanish |
| no reminding | content returns only by repair, sleep or release cascades; recall by resemblance only through snippets |
| need chains → leaky scalars | the rate identity holds only on average; uneaten intake partly absorbed below zero unless clipped |
| no wear recovery | margins narrow by depth over months; bistable fraction falls (G12) |
| no gap-skipping | body layers 3–4 at their priors; carried-fold test (§10.3) weaker |

---

## 11. Open parts, switches, and what it cannot express (item 10)

### 11.1 Go/no-go checks, each with its decision rule (absolute units; person-cluster bootstrap 95 % intervals)

**Before any training.**

- **G0. Event power** (CF2 O6), on released V00 features, < $20.
  - *Check:* count recurring event kinds per repeat pair: overlap onsets (interruptions), laughs, his answer-lag gaze withdrawals after her turn yields.
  - *Rule:* if fewer than 20 dyads have ≥ 3 repeats of any kind, the counting and order tests (§3.3 item 7, G4, G5) run only on lived data, and learned counting columns start from their structural prior.
- **G3. Chain in the real kernel.**
  - *Check:* the implemented chain kernel, 10⁴ random sequences of 100 quanta at deployment T, sampled.
  - *Rule:* any error → use the integer-register fallback (switch j) for that need, and report it. Props. 5.1–5.3 hold either way.

**On a 1 % slice, one epoch, before the main run.**

- **G1. Snapping survives training** (R1).
  - *Checks:* (i) fraction of body creases bistable at their typical load (both barriers ≥ 5T₀); (ii) log₁₀ of (median fold dwell in layers 5–6) / (median dwell in layers 1–2); (iii) gap between sampled and mean-field forms on held-out L_self.
  - *Go:* (i) ≥ 0.30; (ii) ≥ 2.0 on the slice (Seamless windows cap observable dwell; the main run is then held to ≥ 3.0 with gap-skipping); (iii) ≤ 0.01 nats per frame.
  - *Rules:*
    - (i) < 0.30 → raise the depth floor and the bistable penalty, rerun once; still < 0.10 → fallback F1, the Kramers-gated recurrent state, and report that snapping did not appear at this scale;
    - (iii) > 0.01 → sampled phase from 50 % of training.
- **G2. Gradient form** (R6).
  - *Check:* arms exact-only, and κ_b ∈ {6, 8, 10} local floor.
  - *Rule:* choose the arm with the lowest held-out L_self among those passing G1. If the floor arms do not beat exact-only by ≥ 0.002 nats per frame, drop the floor.

**After the main run.**

- **G4. Is the covering order real in human data?**
  - *Check:* on repeat dyads (or lived data per G0), timing of earlier-fold re-entry, full model vs gate off.
  - *Go:* the full model better by ≥ 0.001 nats per frame on her expression in the 5 s after releases, interval above 0.
  - *Rule:* if not, keep covering only in person sheets (hurt and repair); if absent there too, the hurt-pins-intake switch defaults to off.
- **G5. Does counting appear?**
  - *Check:* n-th-event responses against a leaky-integrator arm of matched parameter count.
  - *Rule:* if the gain is < 0.001 nats per frame, set J's sequence priors to zero outside the chains. The chains keep counting: their exactness is a design property, not a fit.
- **G6. Is the inverse identifiable?**
  - *Check:* G's reconstruction of her own blendshapes from her own loads (R² on held-out self-data), and the mirror's next-face loss against a direct encoder of equal size.
  - *Go:* the mirror within 0.02 nats per frame of the direct encoder.
  - *Rule:* if worse, add a residual direct path to the mirror's surface, with its norm reported.
- **G7. Does polarisation move?**
  - *Check:* distribution of rotor tilt θ̄_j and hinge flips per session across a pair's sessions.
  - *Rule:* if ρ_j stays in (0.9, 1.1) for ≥ 95 % of ticks in ≥ 95 % of pairs, fix the tilt at 0 and report the lever as inert.
- **G8. The relief display R_b.**
  - *Check:* the fraction of laughter-aligned rises in E_t found by a learned-R_b arm that the innate R_b also finds.
  - *Rule:* if < 0.5, add the learned arm's creases as switch (g), default off.
- **G9. Liveness.**
  - *Check:* time to live ≥ 0.8.
  - *Go:* known partners via the prior within 60 s; unknown partners within 10 min in ≥ 80 % of sessions.
  - *Rule:* if not, add pause-length jitter as a second instrument channel.
- **G10. Cost.**
  - *Check:* measured ms per training step on an A100, fused and plain, before the main run.
  - *Rule:* plain > 25 ms → write the fused kernel first. Projected main run > $500 → tick 15 → 10 Hz and body width 32 → 24.
- **G11. Exact zero in the built system.**
  - *Check:* over 10⁶ live or replayed ticks, the count of ticks with n_k ≤ δ_k and any seek crease folded or any γ^{(k)} ≠ 0.
  - *Rule:* any non-zero is a bug; block deployment until it is 0.

**Over months.**

- **G12. Stability.**
  - *Check:* monthly, the bistable fraction per depth, and BWT on earlier persons.
  - *Go:* bistable fraction ≥ 0.8 × its trained value at every depth; BWT ≥ −0.01 nats per frame.
  - *Rule:* if the fraction falls below, raise η_r. If BWT falls below, halve B_night.
- **G13. Co-regulation.**
  - *Check:* fitted damping ratio and cross-coupling of the two faces after perturbations, repeat pairs vs first meetings.
  - *Rule:* if no difference (interval spans 0), set g^co = 0 for adults (keep it for the juvenile) and report one-way buffering only.
- **G14. Age of reads.**
  - *Check:* live occupancy of each deep sheet against its pre-aged training distribution.
  - *Rule:* if outside the 1–99 % range for > 7 days, re-standardise that sheet's reads from the nightly snapshot.

### 11.2 Parts still partly specified

- **Pulse formers:** what counts as one event for a learned counting column. They are innate integrate-and-fire forms; their thresholds are learned on Seamless, where G0 says events recur. A column cannot count what no former segments.
- **Person sheets for strangers:** allocated on first presence; reclaimed if unseen for a month.
- **Hand-set night-pass rates** (opening tops, kirigami thresholds, η_r, η_w): temperament parameters, not behaviour rules, but not learned.
- **Plies:** the ply stagger Δ_ply is regularised, not derived. Whether 4 plies suffice is unknown.
- **Reminding:** reminding and reconsolidation constants (c₀, τ_r, β_r) are learned only through L_rel within Seamless windows. Their months-scale effect is set by living.
- **Rotor tilt:** the map from hinge shapes to tilt is linear by choice. Only the flip at zero tilt is a computed property.

### 11.3 Report 24 §7 as switches

| Question | Switch | Settings and effect |
|---|---|---|
| (a) answers she provoked | s_ans ∈ [0, 1] (§5.5) | fraction of his identified answers (shared set: any channel, after the 1.5-s same-channel echo window, within 30 s) that counts; echoes never; changes emptying speed, never the number of quanta |
| (b) liveness | live ∈ {off, floor ℓ_min, strict}; per-person prior {on, off} | off: a screen of him feeds the bond; floor: replays feed at ℓ_min; strict: only correlated answering feeds |
| (c) one relationship changing her with everyone | cross-sheet covering and creep ∈ {0, slow-hardening, free} | 0: person-sheet folds never cover or set body creases; slow-hardening at a rate falling with relationship age; free. "Undo last night" = restore the snapshot |
| (d) a stranger's warmth | f_str ∈ {0, 0.25, 1} | weight on the company chain; bond-j chains only for known persons |
| (e) may rejection raise capacity | chain extension {off (default), on} | on: a hurt adds a quantum to the bond-j chain (capped; raises the long-run ceiling); off: hurt only pins (Prop. 5.3) |
| (f) anticipation while sated | {dead zone applies (default), bounded exception ≤ 1 quantum} | §5.7 |
| (g) complementing relationships | intake reference ∈ {her own relief display R_b (default), learned per-person relief creases} | default: a non-smile answer to her smile does not feed through the non-smile; learned: it can |
| (h) deployed temperament | z_temp ∈ {population mean, a chosen participant's code} | the operator's choice |
| (i) budget | tick rate, body width (G10) | |
| (j) fallback | per need: two-phase chain (default) or integer register; for the lattice: Kramers-gated recurrent state (G1); then any other design | |
| (k) deletion | re-derive {off, on} | on: restore the snapshot before the deleted episode and re-run the nights since; creases whose pointers fall in the span open with payload zeroed; learned adapter weights are re-derived, not kept |
| — | hurt pins intake {on (default), off} | §5.6 |
| — | trusted presence by quality {on (default), off} | §5.7 |
| — | set-point shift under chronic lack {off (default), on} | §5.7 |
| — | anchor {not-with-her, refreshed (default); frozen first sessions} | §4.1 |
| — | opening tops in sleep {low rate (default), off} | §6.2 |
| — | forget seeking episodes {off (default), on} | §5.3 |
| — | co-regulation loop g^co {on (default), off} | §4.4 |
| — | coupled learning at night {off (default), on} | §6.2 |

### 11.4 What it cannot express

- **Graded moods with no fold.** Below a snap there are shapes, margins, plies and creep. Smooth drift that never crosses a barrier lives only in creep and margins. G1 tests whether human dynamics give folds at all.
- **Eventless states.** Counting and ordering presuppose events, and a pulse former decides what an event is. Diffuse fatigue lives in the rest chain and creep.
- **Intensity beyond four plies,** and intensity of a fold outside a ply column.
- **Opposite pulls on one need at once:** a chain has one position. Deficit and pinned hurt toward one person coexist, but "I want you and I don't" is not a second position of the bond-j chain.
- **Ownership beyond provenance:** a fold knows which load group carried it over, not a story of whose it is.
- **His dynamics outside the family of bodies she was trained among** (ζ_j lives in the space of 4,284 Seamless temperaments).
- **Order between non-overlapping content:** by design, folds that do not overlap are unordered. "This happened before that" across unrelated matters is held only by fold times, which nothing reads except snippets and the night.
- **Triads, touch, interoception beyond the motor body** (CD1 X6).
- **Words' meaning beyond their load on the utterance sheets** and the spans the folds point to.
- **Unlimited history:** capacity is finite; old shallow unpinned folds go first.
- **Repair larger than the hurt:** a single strong repair opens a pile quickly but cannot open a fold buried under a pile about something else. Some people's sense that "a big gesture fixes everything" is not expressible here.
