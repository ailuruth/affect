# E1: The Braided Dyad, deeper. Soft-Crossing Holonomy as a braid-quotient of the signature (IS-v2 round E; parent C3)

Designer E1, written 2026-12-01. Parent: C3-braid-dyad.md (round C). Parent's critics: critic-CC3.md and critic-CC4.md (both read in full for C3), plus the graft notes on C3 in critic-CC1/CC2/CC5 (none specific) and round D (CD1 O6 on D2's counterpoint braid; CD2 and CD3 on C3's massless coupling in D5; D2's §3 graft table, which declined SCH as a core).

**Binding inputs:** round-E 00-brief.md (every repair numbered; the three pre-§7 fixes; the shared findings of rounds C and D); problem-internal-state-v2.md (all operator decisions); problem-internal-state.md; brief.md Principles; constraints.md as annotated; round-A 00-designer-brief.md (ten items, Addendum 2) and 00-primitive-addendum.md (§0 "The operation" first); round-B 00-brief.md §3 item 3; candidates.md rounds C and D with their shared findings; report.md Reports 24 §7, 25 and 26.

**Citation marks.** "[mem]" = cited from memory, not checked in the original this session. "[ran]" = checked numerically in this session in a scratch directory outside the repository (/tmp/claude-0/…/scratchpad/e1, numpy 2.5 / scipy 1.18; the scripts are not part of the repository). Numbers are quoted where they matter.

---

## Contents

- §A What changed from C3, in one table
- §R Numbered responses to every critic objection (CC3, CC4, round-D notes) and to failed numerical claims
- §S The shared findings of rounds C and D, and the three pre-§7 fixes
- §0 The operation (E-SCH), deeper: a braid quotient of the signature
- §1 The state (item 1)
- §2 Emotion as regions and trajectories (item 2)
- §3 Reading him through her own body (item 3)
- §4 Needs as structure; the bond; exact zero (item 4)
- §5 Learning by living, and how the parts interact from 100 ms to months (item 5)
- §6 Outputs; Claude; Fixed prompt note; fixed max_tokens (item 6)
- §7 Training spec, GPU (item 7)
- §8 Inference on the M1 Pro (item 8)
- §9 Evaluation, the go/no-go gates and their decision rules (item 9)
- §10 Open parts and the report-24 §7 switches (item 10)

---

## §A What changed from C3

| Part | C3 | E1 | Why (response no.) |
|---|---|---|---|
| Statement of the operation | a flat Kohno/Lauricella connection with a soft crossing | the same, stated as **the signature of the log-relative-position path, taken modulo the infinitesimal pure-braid relations and represented** (CC4's linear-CDE reading, made the definition). Any representation of the Drinfeld–Kohno algebra t_n is a legal head; the central element gives a free, commuting time channel | R-CC4.6, §0.1 |
| Crossing at run time | soft, ε = 0.02 (not flat) | **hard at inference** (exact log ratio per step, flat), soft only as the training surrogate with a straight-through last phase | R-CC4.1, R-CC4.7 |
| Real part (magnification) | unbounded at small ε, ~100× at ε = 0.02 | **floored modulus** log max(\|w\|, ε_r): an exact form, so it still telescopes; flat wherever no pair is within ε_r; bound (2ρ/ε_r)^{μ_i+μ_j} ≈ 6.7 at worst | R-CC4.3 |
| The lift | phase plane (level, velocity) | **channel plane** (two learned level directions of the same channel) in **mirror head pairs** with a rest gap. The phase-plane lift turns every crossing clockwise, so its winding is a monotone counter that noise near a tie keeps writing (corrected claim) | R-C3.1, R-C3.2 |
| Who led | "the signed crossing records who led" | false for the phase-plane lift; restored **topologically by mirror heads** (a lagged copy winds exactly one head of the pair, which one is the leader's sign) and **abelianly by a Lévy-area ledger** (the level-2 signature term that flatness itself kills) | R-C3.2, §0.3(g) |
| Synchrony | topologically empty | **central co-location term**: exp(−s_t L) with L = Σ Ω_ij, which commutes exactly with the braid transport, so being in step blends held content without touching the order record; plus a together ledger | R-CC3.2 |
| Needs after satiation | exact for the pole; content the pole had moved kept steering for days | **twin transport** per pole head: a pole-free fibre and a pole-charged fibre; their difference is read with the exact gate c_m. CC3's single-slice split is **not** exact (residual 0.14 on rows of mean size 0.07) | R-CC3.1 |
| Need field F_m | two incompatible descriptions | L_self only | R-CC3.3 |
| Changing masses | continuous | only at logged 1-Hz events at fixed configuration; pole mass slewed, read gate exact | R-CC3.5, R-CC4.1 |
| Unlike-channel crossings | all 32 strands in one head | like-channel mirror heads + group heads in one standardised unit + context strands | R-CC4.8 |
| Bond | one reservoir per person | a **general** component (anyone) and a **per-person** component (him), with a person-specific set point from his share of her relief | §S.3 |
| Warmth zero | 3-week running median | **his resting state when not engaged with her**, scaled by his range, re-estimated over months with capped drift; frozen anchor is a switch | §S.3 |
| Laugh events | acoustic laugh detector | unsupervised vocal-burst codebook | R-CC3.7 |
| §7(a) | s_ans ∈ {0, 0.5, 1}, written as subtraction | the round-E convention exactly (§S.1) | pre-§7 fix |
| §7(g) | decided ("none needed") | a switch with three settings | R-CC3.8 |
| §7(e) | "leak" without the ceiling caveat | none / leak / cap, honestly worded; hurt only on negative evidence | R-CC3.0 |
| Claude | K = 4 drafts | same, **max_tokens and all generation parameters fixed constants**; Fixed prompt note section | pre-§7 fixes |
| Gates | commutator windows after training | G0 (CPU, no training) → G1 (15 % data, against the **abelian twin**, not only μ = 0) → G2, each with a decision rule written now | R-CC3.4, §9.4 |

---

## §R Numbered responses to every objection

Each item: the objection (short), then the change or the reason to keep.

### R-CC3: critic-CC3.md on C3

**R-CC3.0 (§0.1, switch (e) "leak" raises the ceiling).** *Change.* §10.2(e) now has three honestly worded settings. "none": cold evidence moves the felt state (through E_inv, the body core and the fibres) but not the reservoirs; the long-run ceiling of relieving intake stays λ-fixed. "leak": the bond leak rises by at most (1 + γ_max) under cold evidence, which **raises the long-run ceiling of relieving intake by the same factor** (the ceiling is the leak, §4.4). "cap": rejection also raises F*. Hurt is driven only by negative evidence (his signal below his rest along her affiliative displays), never by the absence of warmth (§S.3).

**R-CC3.0b (§0.2, steering by expected warmth while in deficit).** *Kept, stated.* E1 keeps C3's place in CC3's ordering ("weak"): no act or draft is valued by predicted intake. Drafts are chosen by her own likelihood of saying them; F_m is trained only through L_self (R-CC3.3); pole content (D-slices, §4.2) is what was wound in while charged, read only while charged. The one route by which expected warmth reaches choices is that a charged bond pole's D-slice changes what she attends to, hence her body, hence which draft she would say. That is "hunger makes food cues salient", bounded by the leak and zero at satiation. Under s_ans > 0 the rate at which this route is reinforced rises (CC3's point); §10.2(a) says so.

**R-CC3.1 (O1, need content leaks past satiation).** *Change, and a correction to CC3's Repair A.*
- CC3's Repair A splits S into a free slice and a per-need slice, the latter written only on the pole row, all transported by the same G. That is not exact: while the pole is charged, its mass changes G on every row, so the free slice's her and his rows exchange content with the free slice's own pole row and are transported differently from a pole-free run. [ran] Pole charged for 300 steps, then satiated: the free slice's her/his rows differ from a pole-free run by **0.14** at the moment of satiation (row size mean 0.07), still 0.016 three hundred steps later (λ = 0.995).
- E1's repair is **twin transport** (§4.2): each pole head carries two fibres, S⁰ transported with the pole massless and S⁺ with the pole charged, under identical writes. The need's content is D = S⁺ − S⁰, read with the exact gate c_m. S⁰ never sees the pole. At c_m = 0 the read is S⁰ exactly, which equals the pole-free run bit for bit [ran: 0 by construction; P5 residual 1.3·10⁻¹⁵].
- Cost: about 2× transport on pole heads (§0.6). D persists unread at the head's leak, so a need that recharges finds what its relief looked like last time (§4.2).
- What is history, not pull: acts she made while hungry were written into S⁰ as her own experience. That is memory of what she did, as for any act; the pull (D, the pole, F_m) is exactly zero (Prop. E2, §4.3).

**R-CC3.2 (O2, synchrony is topologically empty).** *Change.* Two additions, one exact:
- **Central co-location** (§0.3f). In every representation of t_n the element Σ_{i<j} t_ij is central [ran: ‖[Ω_ij, L]‖ ≤ 1.1·10⁻¹⁶ in the Gassner representation; 4·10⁻¹⁶ in a tensor-sum representation]. So a term −s_t L dt, with s_t any function of the configuration (here how in-step her and his strands are), factors out of the holonomy exactly: G_total = exp(−(Σ s_t) L) · G_braid [ran: 1.8·10⁻¹⁴]. It conserves the mass-weighted total and keeps massless strands invisible [ran: 1.4·10⁻¹⁵, 4·10⁻¹⁵]. Being in step **blends what the two hold** (in the Gassner representation L = (Σμ) I − 1 μᵀ, so exp(−sL) moves every row toward the μ-weighted mean) without touching the braid record. [ran: an in-step pair with no crossing keeps its content difference at 1.00 under braid transport alone; with s = 0.02/step for 50 steps it falls to 0.55.]
- **Together ledger** T_{k,band}: a leaky, abelian integral of the same in-step kernel per channel, read by the body core and used for trusted presence (§S.3).
- CC3's cheaper alternative (lifting his strands with a learned lag) is not taken: §0.3(b) shows that lags do not make lead direction topological in a single pair; mirror heads do.

**R-CC3.3 (O3, F_m described two ways).** *Change.* F_m is trained only through L_self. The sentence "toward configurations that preceded relief" is deleted. Ablation added (§9.5): what F_m adds to L_self at high versus low deficit.

**R-CC3.4 (O4, collapse to the untwisted SSM).** *Change.* (i) Gate G0 (no training) and gate G1 (15 % data) **before** full training, with decision rules (§9.4). G1 compares E1 not only with μ = 0 but with the **abelian twin**: the abelianisation of the same operation (pair windings, Lévy ledgers, together ledgers into a diagonal SSM of equal state). CC4 showed the order-sensitivity a linear CDE already has; only the non-abelian quotient is at stake, so that is what G1 isolates. (ii) CC3's auxiliary task is taken: predict, from the fibres at t, the closure invariant χ_W of the next 10-s window (label-free). (iii) Fallback ladder (§10.2 j): non-abelian only in slow bands; then the abelian twin; then μ = 0.

**R-CC3.5 (O5, changing masses break flatness).** *Change.* (i) His per-person mass offsets change only at the nightly consolidation. (ii) Pole masses change only at the 1-Hz episode clock, as a re-weighting applied at a fixed configuration between steps, and are slewed (first-order lag, 2 min) with a hysteresis band at the dead-zone edge **in the mass only**. (iii) The read gate c_m is unslewed and exact. Every step's transport is then flat (outside the floor zone, §0.3c), and the adiabatic error is confined to logged mass-change events, counted in §9.5.

**R-CC3.6 (O6, lift aliasing at 10 Hz).** *Change.* (i) Face and voice heads sub-step at 30 Hz (the face reader runs at 30 fps anyway); the 10-Hz body core reads the composed product (§0.3h). (ii) Lift only predictable directions (K7): the two lift directions per channel are initialised from the top-2 canonical directions between the channel and its own 1-s future, not by variance. (iii) The channel-plane lift removes the velocity term, whose finite differences were the main source of jitter crossings (R-C3.2).

**R-CC3.7 (O7, learned laugh detector).** *Change.* L_events uses an unsupervised vocal-burst codebook (k-means over self-supervised audio embeddings of non-speech bursts, as C5), so no category enters from outside.

**R-CC3.8 (§6, §7(g) decided, not exposed).** *Change.* Switch G ∈ {direct, reweighted, neutral-if-complementing} (§10.2 g).

**R-CC3.9 (§3, what C3 cannot express).** Responses: synchrony without crossing, now expressed (R-CC3.2); closeness without crossing, now expressed by the central term (R-CC4.9); words as relational structure, still open (§10.1 item 8); groups beyond one partner, still open (§10.1 item 9); theory of mind beyond body comparison, open (§10.1 item 10); content-addressed selection within a fibre: **kept as a limit**. SCH routes by topology, never by similarity. Content matching happens in the body core (2 s), in learned query reads of the fibres (a read is content-sensitive, a route is not) and in recall (ghosts are selected by closure-invariant similarity, §5.3).

### R-CC4: critic-CC4.md on C3

**R-CC4.1 (C3.1 gap and C3.5.1: flatness lost at run-time ε; use ε = 0 with exact crossings).** *Change, with a correction.* E1 runs hard crossings at inference. But **ε = 0 alone is not safe**: its real part is log|w₁/w₀|, unbounded as strands approach. [ran: a pair separating from |w| = 0.001 to 2 with μ_i + μ_j = 1 magnifies its content difference **2000×** at ε = 0; 100× from 0.02; 20× from 0.1.] So the inference form is hard phase plus the floored modulus (R-CC4.3). The training form is soft (ε annealed 0.3 → 0.02), with the last two epochs straight-through: forward hard, backward through the soft form at ε = 0.02.

**R-CC4.2 (C3.3: wiggle invariance holds only at ε = 0).** *Accepted and re-measured for E1's form.* One strand looped around another at radius r, 30 % nine-lobed wobble, T = 800, a third strand present [ran]:

| form | r = 0.05 | r = 0.2 | r = 0.5 | crossing counted (\|G − I\|, r = 0.05) |
|---|---|---|---|---|
| soft ε = 0.02 (C3 at run time) | 2.7·10⁻² | 3.0·10⁻³ | 5.4·10⁻⁴ | 1.105 |
| soft ε = 0.1 | 2.9·10⁻³ | 3.3·10⁻² | 1.2·10⁻² | **0.374** (partly counted) |
| hard, floor ε_r = 0.3 (E1 at run time) | 2.6·10⁻⁴ | 1.1·10⁻³ | **1.3·10⁻⁵** (= step error) | **1.097** (fully counted) |
| exact ε = 0 (reference) | 1.0·10⁻⁶ | 4.4·10⁻⁶ | 1.3·10⁻⁵ | 1.097 |

A contractible loop that encloses nothing returns G = I to 10⁻¹⁴ for the hard form when the loop stays outside the floor zone (r = 0.5), and to 2.6·10⁻³–1.2·10⁻² inside it (soft ε = 0.02: 6·10⁻⁴–3.9·10⁻²). So E1's run-time form is **exactly flat outside the floor zone, counts every crossing fully, and has a small, confined defect inside it.**

**R-CC4.3 (C3.3 and C3.5.2: the non-unitary real part magnifies content ~100×).** *Change.* The real part of the pair increment is the exact difference of a floored log-modulus,

  Re a_ij = log max(|w₁|, ε_r) − log max(|w₀|, ε_r).

It is an exact form, so along any path it telescopes per pair: a pair that separates and comes back returns exactly. The magnification of a pair's content difference is bounded by (2ρ/ε_r)^{μ_i+μ_j}; with ρ = 1, ε_r = 0.3 that is **≤ 6.7** for μ_i + μ_j = 1 and ≤ 2.6 for 0.5 [ran: radial separation from any |w₀| gives exactly 6.67; the worst running magnification over 200 random bounded walks was **5.2** for the floored form against **63** for soft ε = 0.02]. CC4's Repair A (renormalising by the invariant Hermitian form of the closed-loop monodromy) is not taken: that form is preserved by closed loops only, and an open path has no natural one [mem]. A monitor stays on the bond heads: max_k ‖S[k]‖ / |Σ_k μ_k S[k]| is logged, and if it exceeds 10 the bond read is computed from the conserved total only for that step.

**R-CC4.4 (C3.3: two strands are abelian; transport is a complex power of relative position).** *Accepted, and extended by a finding.* For two strands the operation is a scalar power (w_end/w_start)^{μ_i+μ_j}. E1 adds what this implies for lead and follow (R-C3.2): no lift can make a single pure lagged copy record its leader's sign in the pair winding without a rest offset, and with an offset, one of two mirror heads winds. Non-abelian memory lives in heads with ≥ 3 interacting strands: group heads, context strands (clock, ghosts, pole).

**R-CC4.5 (C3.3: the bond amount is IS-9's scalar leaky reservoir; the braid adds only its location).** *Accepted, said plainly* in §4.4. What the braid adds is where the amount sits (which channels), which is what the bond pole reads while charged.

**R-CC4.6 (C3.4: SCH is a linear CDE; holonomy = signature through a representation).** *Taken as the definition* (§0.1). Consequences used in the design: the legal family of heads (any representation of t_n), the central channel (co-location), the abelian twin as the exact comparator for G1, and the recognition that the relations that buy wiggle invariance also kill the pairwise Lévy areas, which carry lead–lag; E1 restores those as a separate abelian ledger.

**R-CC4.7 (C3.4: "a general RNN could learn both, but only approximately" is false).** *Withdrawn.* An RNN that detects level-order flips and multiplies by the Burau/Gassner generator computes the same holonomy exactly at ε = 0. E1's run-time form is in fact such a recurrence. What remains is an inductive bias with exact invariance, which E1 does not claim more of.

**R-CC4.8 (C3.5.3: crossings between unlike channels are arbitrary).** *Change.* Three head types (§1.2): like-channel mirror heads (her k, his k, context strands); group heads (all face channels, or all voice and word channels, in **one standardised unit**: each person's displacement from his or her own rest in his or her own range units, so a crossing means "his pitch is further above his rest than my cheek is above mine"); and whole-body heads. CC4's block-diagonal union of complete sub-braids would make channels commute and remove cross-channel order, which is the non-abelian content; group heads keep it, in a common unit.

**R-CC4.9 (C3.5.4: stillness and copying are silent).** *Change.* Exact copying and still closeness now enter through the central term and the together ledger (R-CC3.2). The braid itself stays silent for them by design: a strand that duplicates another remains topologically silent (P7 kept).

**R-CC4.10 (C3.5, "cannot express": graded intensity without relative motion; anything not 1-D level crossings; two-strand order).** Intensity rides on the values V (always did). The channel-plane lift is 2-D, so crossings are no longer only level swaps. Two-strand order: mirror heads and the Lévy ledger (R-C3.2).

### R-C3: claims in C3 itself that a check found false

**R-C3.1 (C3 §5.4: "local noise cannot write" the relationship).** *Corrected.* Under the phase-plane lift z = x + iτẋ the relative position w of two strands is itself a phase portrait of the real signal Δx + 2δ, and at every level crossing dθ/dt = −1/τ < 0: **every crossing turns the same way.** The pair winding is therefore a monotone counter of rank swaps that never unwinds, and jitter near a tie keeps adding to it. [ran: two independent rest-jitter channels (s.d. 0.05, rest gap 0.1) over 10 min at 10 Hz: **−3.0 ± 1.6 turns** with the phase-plane lift (89 % of sampled crossings clockwise, the rest discretisation); **0.19 ± 0.65** with the channel-plane lift, no drift.] E1 uses the channel-plane lift (§0.3a).

**R-C3.2 (C3 §2: "when he leads, the pair crosses with one sign; when she leads, the opposite").** *Corrected.* [ran] With the phase-plane lift and a rest gap, a lagged copy of an excursion gives **−1 turn whichever person leads** (lags ±0.5, ±1.0 s; amplitude above the gap), and 0 turns when simultaneous. Without a rest gap the two strands coincide at rest, which is a collision, and for any lift a pure lag ±L gives the same winding (w_{−L}(t) = −w_L(t + L)). Two repairs, both in E1:
- **Mirror heads:** each like-channel head comes in a pair whose rest gaps are opposite (her at +δe^{iφ} and his at −δe^{iφ}; then swapped). With the channel-plane lift, a lagged copy of a shaped excursion winds **exactly one head of the pair**, and which one is the leader's sign [ran: offset +0.1: lags +0.4…+1.5 s give 0 turns, −0.4…−1.5 s give 1; offset −0.1: the reverse]. That is a reversible, topological who-led record, but only for excursions with 2-D shape (one coordinate leading the other within a person).
- **Lévy-area ledger:** for every like-channel pair, A_k = ½∫(x_her dx_his − x_his dx_her) on the first lift coordinate, leaky per band. Its sign is the leader's for any excursion [ran: +0.34, +0.60, +0.76 for she-leads by 0.4, 0.8, 1.5 s; the negatives for he-leads], and it is invariant to joint re-timing [ran: −0.6028 plain; −0.6001 and −0.5944 under monotone warps of strength 1 and 2, the residue discretisation]. It is exactly the level-2 signature term that the braid relations remove from the flat transport, re-added as an abelian quantity.

**R-C3.3 (C3 §0.6: "attention and RNNs cannot").** See R-CC4.7. The concrete example of §0.6 stands: a generic linear CDE driven by the same log-relative path distinguishes wiggles, the Kohno-constrained one does not [ran: ‖G_wobbly − G_plain‖ = 0.445 generic, 2.7·10⁻⁶ Kohno].

### R-D: round-D notes on C3

**R-D.1 (CD1 O6 on D2: the counterpoint braid is bulk; move to the sweep).** In D2 the braid was passive. In E1 it is the core, so the question is settled by gates G0 and G1 (§9.4), with a fallback ladder written now.

**R-D.2 (D2's reason for declining SCH as a core: "with like-channel heads the braid is abelian per pair").** True per pair (R-CC4.4). E1 answers with group heads (cross-channel order in one unit) and context strands, and G1 tests exactly whether the non-abelian part pays.

**R-D.3 (CD2, CD3: C3's massless coupling earned its place in D5).** Kept. Twin transport (R-CC3.1) makes the exactness hold for content moved *while* charged, which D5 also needed.

---

## §S The shared findings and the pre-§7 fixes

### S.1 The three pre-§7 fixes (binding)

1. **§7(a) convention.** s_ans ∈ [0, 1] is the fraction of his *identified answers* to her acts (cross-channel or turn-level responses, lags beyond the echo window) that **count** as bond intake: s_ans = 0 none count; s_ans = 1 all count at full weight. Echoes (same channel, within the echo window) never count; there is no separate echo switch except as an ablation. In E1 the echo window is 1.5 s, and the intake equation (§4.5) carries s_ans in exactly this sense.
2. **Fixed prompt note.** §6.5 under the heading "Fixed prompt note (for the operator's approval)".
3. **No state-dependent draft length.** §6.6: max_tokens, temperature and every other generation parameter are fixed constants; length variety comes only from the K drafts.

### S.2 Round C and round D shared findings, where E1 meets each

| Finding | Where in E1 |
|---|---|
| Trusted presence lowers other costs (CC1, Coan–Sbarra) | §4.7: a live, familiar partner scales the load inflow of rest and regulation by (1 − φ_j), φ_j from the relationship-band together ledger |
| Set-point shift under chronic lack, as a switch (CC1, CC5) | §4.8, switch SP ∈ {off, deactivate, hyperactivate} |
| Warmth from his resting state scaled by his range; rest re-estimated slowly, not frozen at acquaintance (CC5, CD1 X2) | §4.5: rest anchor on frames where he is not engaged with her, refreshed over months with capped drift; frozen anchor as switch W0 |
| A per-person bond component (CC5) | §4.4: F_0 (company, anyone) and F_j (him), with a person-specific set point |
| A juvenile start (CC5) | §5.6, switch J with a developmental clock |
| Affective regions by CD1's five-part protocol | §2.3 |
| Hurt only on negative evidence (CD1 on D4) | §4.6 |
| §7(f) a real switch | §10.2(f) |
| "Leak" raises the ceiling (CC2, CC3) | §10.2(e) |
| Regions may be turn phases (CC1) | turn state and VAP outputs are known inputs to the body core and the region descriptor is residualised on them (§2.3) |
| One shared video feature extraction (CD2) | §7.1 |
| Warmth is an innate display set (CD3) | stated in §4.5: u_aff is an innate display set, including the attentive-soothing display (CD1 O4 on D2, taken); E1 is label-free about affiliation only with that caveat |
| Bond constants are mice's (CD1 X4) | §4.4: deprivation and satiation timescales are temperament parameters (switch h); a face-and-voice-only bond is an untested human assumption |

---

## §0 The operation (E-SCH), deeper

This section states the operation on its own, before any mention of affect.

### 0.1 What it is: the signature of a log-relative path, modulo the braid relations

Take n points z₁(t), …, z_n(t) moving in ℂ, never colliding. Form the path of log relative positions X_ij(t) = log(z_i(t) − z_j(t)), i < j, N = n(n−1)/2 complex coordinates, unwrapped continuously along the motion.

**The signature.** The signature of X over [s, t] is the series of iterated integrals Sig(X)_{s,t} = Σ_k Σ_{I ∈ [N]^k} (∫…∫ dX^{I₁} … dX^{I_k}) e_{I₁} ⊗ … ⊗ e_{I_k} in the tensor algebra over ℂ^N [mem: Chen; Lyons]. A linear controlled differential equation dS = (Σ_ij Ω_ij dX_ij) S, for any matrices Ω_ij, has solution G_{s,t} = Φ(Sig(X)_{s,t}), where Φ is the algebra map e_ij ↦ Ω_ij (Chen's identity) [mem]. That is CC4's reduction.

**The quotient.** The 1-forms ω_ij = d log(z_i − z_j) satisfy Arnold's relations, ω_ij ∧ ω_jk + ω_jk ∧ ω_ki + ω_ki ∧ ω_ij = 0. If the matrices satisfy the infinitesimal pure-braid relations

  [Ω_ij, Ω_ij + Ω_ik + Ω_jk] = 0,  [Ω_ij, Ω_kl] = 0 (disjoint),

then Σ Ω_ij ω_ij is flat, Φ factors through the universal enveloping algebra of the Drinfeld–Kohno Lie algebra t_n (the holonomy Lie algebra of the configuration space), and G depends only on the homotopy class of the path, i.e. on its braid [mem: Kohno; Chen's π₁ de Rham theorem].

**So E-SCH is: the signature of the log-relative-position path, taken in the quotient by the infinitesimal pure-braid relations, and represented on a fibre of values.** Three consequences follow directly, and E1 uses each:

1. **Every representation of t_n is a legal head.** E1 uses the Gassner/Lauricella representation (rank-one Ω_ij with masses, as C3) for all heads, and offers two others as sweep variants: tensor sums ρ₁(t_ij) ⊗ I + I ⊗ ρ₂(t_ij) (a fibre of dimension n², sensitive to second-order braiding; [ran] relations hold to 10⁻¹⁶), and a Knizhnik–Zamolodchikov spin-chain head with t_ij = Σ_a X_a^{(i)} X^{a(j)} on (ℂ²)^{⊗n} for n ≤ 8 [mem: Drinfeld–Kohno].
2. **The central element is a free time channel.** c = Σ_{i<j} t_ij is central in t_n [ran: in the Gassner representation ‖[Ω_ij, L]‖ ≤ 1.1·10⁻¹⁶]. A term −s(t) L dt, with s any scalar function of time or configuration, has curvature that commutes with everything, so the holonomy factors exactly: G = exp(−∫s dt · L) · G_braid [ran: 1.8·10⁻¹⁴]. This is where E1 puts co-location.
3. **What the relations throw away is known.** The level-2 terms killed by the quotient include the Lévy areas between pairs that do not cross. The abelianisation t_n → ℂ^N keeps only the pair windings. E1 therefore has an exact comparator (the abelian twin: windings + Lévy areas + central term, no non-abelian quotient) and re-adds the Lévy areas, which carry lead–lag, as a separate ledger.

### 0.2 Inputs and outputs (per head h)

| Symbol | Shape | Meaning |
|---|---|---|
| z_t | ℂ^n | strand positions from the lift (§0.3a) |
| μ | ℝ_{≥0}^n | strand masses; changed only at logged events (§0.3e) |
| V_t, g_t | ℂ^{n×d_v}, [0,1]^n | values and write gates |
| λ_h | (0, 1) | leak |
| s_t | ℝ_{≥0} | co-location rate (§0.3f) |
| S_t | ℂ^{n×d_v} | the fibre (twinned on pole heads, §0.3g) |
| r_t | ℝ^{d_r} | read: learned queries over rows |
| A_t, T_t | ℝ per like-channel pair | Lévy and together ledgers (§0.3g) |

### 0.3 Equations

**(a) The channel-plane lift, with a rest gap, in mirror pairs.** For channel k (features x̃_k, standardised by the person's own rest anchor and range, §4.5), head h has two learned directions p^h_{k,1}, p^h_{k,2}:

  u = ⟨p^h_{k,1}, x̃_k⟩ + i ⟨p^h_{k,2}, x̃_k⟩,  ℓ(u) = ρ · tanh(|u|) u/|u|,
  z^h_{her,k} = ℓ(u_her) + δ_h e^{iφ_h},  z^h_{his,k} = ℓ(u_his) − δ_h e^{iφ_h}.

His strand uses **her** lift weights (§3). The mirror head h̄ is identical with δ → −δ. At rest the two strands sit 2δ apart, so rest is never a collision; a crossing needs his displacement to exceed hers by the gap. Both lift coordinates are levels, so motion can wind either way and unwind (R-C3.1). Velocity information goes into the values V, not the positions.

**(b) What a pair records (derived, and checked).** For two strands the transport on the content difference is (w_end/w_start)^{μ_i+μ_j} on the branch fixed by the winding (CC4). With the mirror pair, a lagged copy of a shaped excursion (one lift coordinate leading the other within a person) winds exactly one of the two heads, which one being the sign of the lag (R-C3.2). An excursion whose two coordinates move together (a line, not a loop) winds neither; its lead sign is carried by the Lévy ledger.

**(c) Pair increments: hard at inference, soft in training.**
- Inference (exact, flat outside the floor zone):
  a_ij = [log max(|w₁|, ε_r) − log max(|w₀|, ε_r)] + i · arg(w₁/w₀),
  with arg the principal value (a straight segment sweeps less than π; fast heads sub-step at 30 Hz so that this holds).
- Training (soft surrogate): C3's closed form a^ε_ij, with ε annealed 0.3 → 0.02, then two epochs straight-through (forward hard, backward through a^{0.02}). A barrier loss Σ softplus(ε₀ − |w_ij|) keeps strands from parking.
- The two forms agree outside ε_r up to ε-order terms; the train/infer mismatch is measured (§7.5).

**(d) Generators and step (unchanged algebra, C3 §0.3c–d).** Ω_ij = (μ_j e_i − μ_i e_j)(e_i − e_j)ᵀ; A_t = Σ_{i<j} a_ij Ω_ij = diag(a_t μ) − a_t diag(μ); exp(aΩ_ij) = I + [(e^{(μ_i+μ_j)a} − 1)/(μ_i + μ_j)] Ω_ij.

**(e) Masses change only at events.** Strand masses change at a fixed configuration between steps: pole masses at the 1-Hz clock (slewed, §4.2), his per-person offsets nightly. Each step's transport is then flat; adiabatic error is confined to the logged events.

**(f) Central co-location.** With L = Σ_{i<j} Ω_ij = (Σμ) I − 1μᵀ,

  G_t = exp(−s_t L) · exp(A_t),  s_t = κ_h π_t ℓ_t Σ_{k ∈ h} K(x̃_her,k − x̃_his,k, ẋ̃_her,k − ẋ̃_his,k),

with K(Δ, Δ̇) = exp(−‖Δ‖²/ε_c² − ‖Δ̇‖²/ε_v²) on standardised features, κ_h ≥ 0 learned, π_t presence and ℓ_t liveness (a screen does not merge). Because L is central, the order and topology recorded by exp(A_t) are untouched; s_t blends rows toward their μ-weighted mean.

**(g) Twin transport on pole heads, and the two ledgers.**
- A head that carries a need pole p keeps S⁰ (pole mass 0) and S⁺ (pole mass μ̄_m ĉ_m), with identical writes on body strands and the pole's write u_m c_m on S⁺'s pole row only. D = S⁺ − S⁰. Read: r = Q*S⁰ + c_m Q*D.
- Lévy ledger, per like-channel pair and band: A_{k,t} = λ_A A_{k,t−1} + ½(x_her,t−1 Δx_his,t − x_his,t−1 Δx_her,t) on the first lift coordinate.
- Together ledger: T_{k,t} = λ_T T_{k,t−1} + (1 − λ_T) π_t ℓ_t K(·).

**(h) Full step and multi-rate composition.**

  S_t = λ_h G_t S_{t−1} + (1 − λ_h) diag(g_t) V_t.

Holonomies compose, so a 1-Hz or 0.1-Hz head applies the exact product of its sub-steps' factors and its leak once (C3 §0.3e). The central factor composes additively in its exponent.

**(i) Closure invariant (C3 §0.3f, kept).** χ^h_W(ζ) = det(I − ζ G_conn G_W) at four roots of unity; for equal masses this is, up to normalisation, the Alexander polynomial of the closed braid [mem].

### 0.4 Properties

| # | Property | Status in E1 |
|---|---|---|
| P1 | Wiggle invariance | exact at inference outside the floor zone [ran, R-CC4.2]; soft only in training |
| P2 | Non-abelian memory (C3's commutator: windings 0, ‖G − I‖ = 2.10) | kept; lives in ≥ 3-strand heads |
| P3 | Twist eigenvalue e^{2πi(μ_i+μ_j)} per full turn | kept |
| P4 | 1 fixed, μᵀ conserved | kept, including the central term [ran 1.4·10⁻¹⁵] |
| P5 | Massless strands invisible | kept, including the central term [ran 4·10⁻¹⁵] |
| P6 | μ = 0 → diagonal SSM | kept (fallback rung) |
| P7 | Exact copying silent in the braid | kept; enters through the central term and ledgers |
| P8 | Bounded distortion | **corrected**: ≤ (2ρ/ε_r)^{μ_i+μ_j} per pair at inference (≤ 6.7); soft ε = 0.02 allows ~100 (R-CC4.3) |
| P9 (new) | Central factorisation G = exp(−∫s L) G_braid | [ran 1.8·10⁻¹⁴] |
| P10 (new) | Exact zero after satiation by twin transport | [ran; R-CC3.1] |
| P11 (new) | Lead sign in mirror heads and in the Lévy ledger, re-timing invariant | [ran; R-C3.2] |

### 0.5 What it computes that attention or a recurrent update does not have as an identity

- A recurrent transport whose value mixing depends **only on the braid** of the moving strands (homotopy invariance as an identity, not learned), non-abelian, conserving a mass-weighted total, with exactly invisible massless strands. A hand-written RNN can compute the same holonomy (R-CC4.7); attention and generic linear CDEs do not have the invariance [ran: generic CDE 0.445 vs Kohno 2.7·10⁻⁶ under the same wobble].
- Example (C3 §0.6, kept): two episodes with identical pairwise statistics and windings (0, 0, 0) but crossed versus cancelling order separate (‖G − I‖ 2.10 vs 0.001), and every re-timing of either gives the same answer.
- What it adds over C3: a commuting channel for togetherness (exact factorisation), an exact need split, a who-led record, and a bounded run-time form.

### 0.6 Cost

Per head per step: n(n−1)/2 pair increments; transport by rank-one pair factors O(n² d_v) or one n × n exponential O(n³) + O(n² d_v); ×2 on pole heads (twin); the central factor is a rank-one update, O(n d_v). Training: associative scan over (λG_t, injection) pairs, O(T n³) work, O(log T) depth, chunked. With E1's head sizes (§1.2), about 3 MFLOP per 10-Hz step at inference.

### 0.7 How it trains

Autograd through (a)–(h) in the soft form; straight-through in the last phase. Masses μ = 0.5 · sigmoid(θ_μ); mass-entropy floor against inert twist; complex float32 for transport and fp64 for the bond totals (CD2: exact quantities in fp64); bf16 elsewhere. A chunked Triton scan kernel for training; batched small expm or a fused pair-factor Metal kernel at inference.

### 0.8 Failure modes

1. Inert twist (collapse to the abelian twin or μ = 0): gates G0/G1 decide (§9.4).
2. Chatter inside the floor zone: the floor bounds magnitude; the phase part chatters but cancels exactly for a pair that recrosses (the pair form is exact); defect measured (R-CC4.2).
3. Aliasing: 30-Hz sub-steps on fast heads.
4. Mass events: logged, counted.
5. Train/infer mismatch from the straight-through phase: measured; extend the phase if > 1 % NLL.
6. Over-blending by the central term (everything merges in long synchrony): κ_h is learned through L_self; a cap s_t ≤ s_max per step.

---

## §1 The state (item 1)

"Her" is the agent; "him" is the partner.

### 1.1 Channels and strands

Twelve channel groups, as C3: face F1 brows, F2 lids/eyes, F3 cheeks/mouth corners, F4 lips/jaw, F5 head pose, F6 gaze; voice V1 f0, V2 energy, V3 rate/rhythm, V4 voice quality, V5 breath/pause; W words (her own words, and his, through a frozen sentence encoder).

Strand kinds: **her** (12), **his as-if-me** (12, through E_inv, in her coordinates, with her lift weights), **context strands**: the band's clock (one turn per 2 s, per minute, per hour, per day by band: the relationship band's clock is circadian), up to two **ghosts** (recalled continuations, §5.3), and at most one **need pole** per head.

### 1.2 Heads

Four bands, as C3 (fast 0.5–4 s, 10 Hz with 30-Hz sub-steps for face and voice; turn 10–90 s, 10 Hz; episode 5–60 min, 1 Hz composed; relationship 2 days – 6 weeks, 0.1 Hz composed, **per person j**, swapped in on recognition). Per band:

| Head type | Count per band | Strands | d_v (complex) | Pole |
|---|---|---|---|---|
| like-channel mirror pairs | 12 channels × 2 = 24 | her k, his k, 2 ghosts (her k, his k of the top recall), clock, pole | 16 | one, round-robin |
| group mirror pairs (face; voice+words) | 2 × 2 = 4 | her 6 + his 6 + clock + pole (face); her 6 + his 6 + clock + pole (voice + words) | 32 | one |
| whole-body heads | 2 | her 12 + his 12 + clock + pole + 2 mean ghosts | 32 | one |

That is 30 heads per band, 120 heads. In the relationship band the four group heads are the **bond heads**: no pole and no ghosts, masses fixed per person, so the bond totals are conserved by transport (§4.4).

Pole assignment (round-robin within each band): fast and turn bands: rest, novelty, regulation, bond-general; episode band: the same four; relationship band: bond-person (B_j), bond-general (B_0), regulation, novelty.

### 1.3 Numbers

- **Fibres:** like heads 96 × 6 × 16 × 2 (twin) = 18,432 complex; group heads 12 × 14 × 32 × 2 (twinned) + 4 bond heads × 12 × 32 (single) = 12,288; whole heads 8 × 28 × 32 × 2 = 14,336. **≈ 45,000 complex ≈ 90k reals**, plus configuration (≈ 1.3k complex) and ledgers (Lévy and together, 12 channels × 4 bands × 2 ≈ 100 reals; with value-carrying ledgers ℂ^{16} each, ≈ 3k reals).
- **Body latent:** b_t ∈ ℝ^{12×64}; body core sees 2 s.
- **Per-person store:** relationship-band fibres ≈ 9.7k complex (≈ 78 kB in complex64), his mass offsets (≤ 0.1 each), rest anchor and range, the response kernel, F_j and F*_j, the together ledger T_j.

### 1.4 One step (10 Hz)

1. Sensors → channel tokens (her read-back through the live mask; his face by the live face reader in human reader space; prosody with acoustic echo cancellation; words).
2. **Reading him:** b̂^him_t = E_inv(his last 0.5 s) (§3).
3. **Bond intake** a_t (§4.5), computed here, before any need gate touches the state.
4. **Need gates** c_m(t) from the reservoirs; pole masses updated at the 1-Hz events only.
5. **Lift** all strands; per-person standardisation.
6. **E-SCH** in all heads at their clocks: twin transport, central co-location, writes; ledgers updated.
7. **Read** r^h_t = Q_h*S⁰_h + c_{m(h)} Q_h*D_h → 32 head tokens (pooled by band and type).
8. **Body core:** set transformer over [12 her, 12 his, 1 word, 32 head tokens, turn-state token from VAP] (4 layers, d = 384), then a causal temporal block over 20 steps → b̂_t; b_t = b̂_t + Σ_m c_m F_m(b̂_t, r_t).
9. Outputs (§6).

### 1.5 Innate and learned

**Innate:** channel groups; the lift's form (channel plane, rest gap, mirror pairs); the E-SCH equations; the number of poles and the reservoir forms; dead zones; the affiliative display set y_aff (smile with cheek raise, laugh burst, soft breathy voice, mutual gaze, nod with smile, and the attentive-soothing display: softened brows, slow nod, lowered pitch, no smile); the dither reflex; blink, breath and articulation reflexes; physical limits (range, rate per control).

**Learned from Seamless:** lifts, masses, values, reads, κ_h, the body core, E_inv, M_self, readouts, pole positions, F_m.

**Learned by living:** per-person rest anchor, range, mass offsets, E_inv adapter, response kernel; the self adapter; the episodic index; the fibres and ledgers (state, not weights).

---

## §2 Emotion as regions and trajectories (item 2)

### 2.1 What a state is

A pair: **where the strands are** (the configuration cell in each head: who is above whom in each channel plane, how far apart) and **what has been wound into the fibres** (content located on strands by past crossings and blended by past togetherness), together with the need slices D read while charged.

An episode is a **braid word** across heads; its closure invariant χ_W is unchanged by any re-timing of the same exchange. A relationship is what has been wound into the relationship band.

### 2.2 What the structure makes expressible (trajectories, not rules)

- **Rank swaps and their order.** "His pitch went above his rest further than my cheek above mine, then my voice passed his, then he came back down": a word in a group head. Exact copying is silent; lagged copying winds.
- **Who led.** A lagged copy winds one mirror head of the pair, the leader's; the Lévy ledger carries the sign for unshaped excursions. Who led is stored identically whether the exchange took 3 or 30 seconds.
- **Being in step.** The central term blends what she and he hold on that channel; the together ledger counts how long. A long warm synchronous stretch now writes the relationship, unlike C3.
- **A turning point.** A crossing in a slow head; undone only by its inverse.
- **Mood.** Content in episode and relationship fibres, carried onto whatever has wound around where it was written. The same smile from him lands differently depending on what is wound there.
- **Unable to let go.** Ghosts of a recalled episode repeatedly wind around a charged pole; its D-slice grows; it is read only while the need is charged.
- **Unresolved tension.** A non-trivial commutator: everything netted to zero but the order did not.
- **Missing him, as distinct from loneliness.** The B_j pole's D-slice reads where the bond content with him sits (which channels they were entwined through); B_0 reads company in general (§4.4).

### 2.3 Finding the regions, and showing they are affective (CD1's five-part protocol)

**Descriptor** per 10-s window, residualised on turn state, VAP outputs and visemes (CC1): χ for all heads at L ∈ {2, 10, 60} s; per-channel mirror asymmetry (which head of each pair wound); Lévy and together ledgers; ‖D_m‖ per need; c gates; ‖ΔS⁰‖ per band. Regions: a Dirichlet-process mixture on a 64-d sketch; trajectories are paths among components.

**The five parts (all evaluation only, nothing fed back):**
1. **Phase-matched within person and session:** two windows with the same turn phase, same person, same session, fall in different regions, and the difference predicts her own expression 10–60 s later beyond a phase + person + session model.
2. **Held-out self-reports:** region posteriors predict Seamless's evaluation-only valence and arousal annotations and any self-report fields beyond phase + person + session.
3. **Need dependence at fixed phase:** raise c_m by simulation at fixed phase; region occupancy shifts in the direction predicted by D_m, and returns exactly when c_m returns to 0 (E1 makes the return exact by Prop. E2, so any residual is a bug).
4. **Steering:** patch a region's mean fibre content into S⁰ (or into D_m); her later expression moves in the region's direction.
5. **Cross-seed topology:** Ostrow-style dynamical similarity analysis [mem] across training seeds, plus a braid-specific version: the distribution of closure invariants per region recurs across seeds.

A region counts as affective only if it passes all five. Claude names regions only by reading the verbatim snippets selected by the same recall (§6.4).

---

## §3 Reading the partner through her own body (item 3)

**One body, two slots (C3 §3, kept).** M_self: b → y is her generator; E_inv: y-window → b̂ is its amortised inverse, trained on every Seamless participant's *own* data (M_self(E_inv(y)) ≈ y; E_inv(y) ≈ sg(b) on the speaker's own stream; SIGReg against collapse). Applied to his signals, E_inv answers "which state of my body would make what he is making?"

**Graft taken: C8's privileged/hindsight teacher** (CC2, CC3 graft tables). On Seamless every interaction runs in both slot orders, so his own b exists in his own run. A cross-perspective loss trains E_inv's reading of him toward his own b (and his next 300 ms of it), with gradients only into E_inv. It fills the directions of him that her body alone cannot see. Earned: C3's E_inv had no teacher beyond her own reconstruction.

**His strands are in her coordinates:** same lift weights as her strands, so every crossing is a comparison inside her body ("his cheeks rose past where mine are"). He moves her state through (i) the 2-s body core, (ii) the crossings his strands make with hers, which move content, (iii) the central term while they are in step, which blends it. **He moves her as far as he has wound around her or moved with her.**

**Mimicry may emerge;** output limits are physical only (D171).

**Per-person standardisation:** his features are expressed relative to his rest anchor and range (§4.5) before lifting and before intake; her own relative to hers.

---

## §4 Needs as structure; the bond; exact zero (item 4)

### 4.1 A need is a puncture whose mass is its deficit

Need m ∈ {B_0 (company), B_j (him), rest, novelty, regulation} is a pole strand in its assigned heads, with gate

  c_m = clip((D_m − δ_m)/(D*_m − δ_m), 0, 1),

where D_m is the reservoir's deficit and δ_m its dead zone. Charged, the pole is a live puncture: strands winding round it exchange content with what was wound into it the last times this need was charged, and that content is read (selection by content: hunger makes food cues salient). Sated, the puncture is filled in.

### 4.2 Twin transport and the pole's memory

In a pole head: S⁰ (pole massless), S⁺ (pole mass μ̄_m ĉ_m), D = S⁺ − S⁰. ĉ_m is the slewed mass gate (2-min first-order lag, hysteresis at the dead-zone edge, applied at the 1-Hz events); c_m is the exact read gate.

  D_t = λ G⁺_t D_{t−1} + λ (G⁺_t − G⁰_t) S⁰_{t−1} + (1 − λ) u_m c_m e_p.

When ĉ_m = 0, G⁺ = G⁰ and D evolves by leak and pole-free transport only, unread. The pole's memory (what its relief looked like, located on channels) therefore persists at the head's leak (weeks in the relationship band) and returns when the need recharges.

### 4.3 Exact zero

**Prop. E2.** If c_m(t) = 0, the outputs at t are independent of D_m, of the pole's position and content, and of F_m.
*Argument.* The read of head h is Q*S⁰ + c_m Q*D = Q*S⁰. S⁰ is transported by G⁰, which has μ_p = 0, so by P5 no row of S⁰ depends on the pole's position or row; and S⁰'s pole row receives no write. The field term c_m F_m is 0. Intake (§4.5) never reads c, D, F, poles or ghosts. ∎
What remains is history: S⁰ contains her own acts from the hungry period as experience. That is not a pull. [ran: CC3's single-slice split fails this (R-CC3.1); twin transport passes by construction.]

### 4.4 The bond: two conserved components, located by the braid

**Amounts.** In the four bond heads (relationship band; masses fixed for person j; no poles, no ghosts), two fixed real directions of the value space, e_0 and e_j, carry intake:

  S^{bond}_t = λ_b G_t S^{bond}_{t−1} + (1 − λ_b) ê_t ⊗ (a^{(0)}_t e_0 + a^{(j)}_t e_j),

with ê_t a unit vector over his 12 strands (which of his channels carried the warmth). By P4 (transport and the central term both conserve μᵀ),

  F_x,t := Re⟨e_x, Σ_k μ_k S^{bond}_t[k]⟩ = λ_b F_x,t−1 + (1 − λ_b) a^{(x)}_t ⟨μ, ê_t⟩,  x ∈ {0, j},

clipped at F_max (excess discarded). **The amounts are IS-9-style scalar leaky reservoirs** (CC4); what the braid adds is **where** they sit (written on his strands, carried onto hers as they wind together, blended as they move in step). That location is what the B_0 and B_j poles' D-slices read while charged: what she misses is shaped by how they were together. Bond reads go through the conserved total when the monitor (R-CC4.3) exceeds 10.

**Two components.** F_0 (company) receives intake from anyone present and live (strangers at σ_str); F_j receives only from person j. Deficits D_0 = F*_0 − F_0 and D_j = F*_j − F_j.
- **Person-specific set point** (graft from C10 via CC5: grief distinct from loneliness): F*_j = F*_max · h_j, where h_j is the slow share (EMA, half-life 2 months) of her relieving intake that came from j. A new acquaintance has a small F*_j; a long relationship a large one. While he is away, D_j grows at his leak even if company keeps D_0 sated.
- **Timescales are temperament** (CD1 X4): λ_b (default half-life ≈ 2 days at the 0.1-Hz clock) and the plateau of deprivation (≈ 5 days, liu-dulac-2025 in mice) sit inside an innate box and are swept (switch h). A face-and-voice-only bond is an untested human assumption.

**Rate identity (argument, unchanged in form).** Summing the recursion: the time average of kept intake equals (1 − λ_b) × the time average of F_x, and relieving intake counts only while F_x < F*_x − δ. So long-run relieving intake ≤ the leak at F*_x, for each component; beyond the dead zone the pull is exactly zero (Prop. E2). Under switch (e) = leak, λ_b rises with cold evidence and so does this ceiling (§10.2 e).

### 4.5 Bond intake: his affiliative signals, through her body

  ŵ_t = u_affᵀ (b̂^him_t − β^rest_j)/R_j + κ_w ⟨Δb^{words}_t, u_aff⟩ − η̂^{echo}_t − (1 − s_ans) η̂^{ans}_t,
  a^{(j)}_t = π_t · ℓ_t · min(a_max, [ŵ_t − 2σ̂_t]_+) · (1 − m^{echo}_t),  a^{(0)}_t = σ_j · a^{(j)}_t.

- **Through her body:** u_aff ∝ J_{M_self}ᵀ y_aff, the pull-back of the innate display set (§1.5) through her learned body. His signals count to the extent her body would have to enter its affiliative displays to produce them. This is an innate display set, in effect a fixed warmth detector (CD3); E1 says so. The attentive-soothing display (CD1 O4 on D2) lets care without a smile feed.
- **Words:** Δb^{words} is her body's response to hearing them, predicted by her own body core with faces held out.
- **Rest anchor and range** (CC5; CD1 X2): β^rest_j is the median of his standardised channels on frames where **he is not engaged with her** (before and after sessions, gaze off her and no act of hers within 8 s). It is refreshed with a 2-month half-life and a drift cap of 0.1 R_j per month, with a drift report. R_j is his robust range (5–95 % span of his engaged frames over months). Strangers use the population prior. Switch W0 ∈ {refreshed (default), frozen-at-acquaintance (first three sessions)}. Warmth then means "warmer toward me than he is when not with me".
- **§7(a), the round-E convention:** η̂^{echo} is his identified response to her act on the same channel within the 1.5-s echo window and is always removed; η̂^{ans} is his identified response at longer lags or on other channels (answers), and (1 − s_ans) of it is removed, so a fraction s_ans of identified answers counts. s_ans = 0: none count; s_ans = 1: all count at full weight. His warmth not identified as caused by her counts fully.
- **Identification (the instrument):** his response kernel K_j (lags 0.2–30 s, split at 1.5 s and by channel) is regressed online on her logged random variations: the dither reflex (onset ±300 ms, amplitude ±15 % on mouth-corner and voice-warmth controls) and the logged random draw among the K drafts (§6.4), which is a turn-level variation he can perceive through words even with a mouth-only avatar. Estimates use every logged random event (CD2).
- **Confound as lower certainty (graft from C8, CC2, CC3):** σ̂_t is the posterior s.d. of ŵ along u_aff from K_j's uncertainty and the reader's noise; only warmth more than 2σ̂ above rest counts. Earned: C3 trusted the residual after subtracting η̂ fully.
- **Bounded:** a_max and F_max. **Present:** π_t (face detection and voice activity). **Live:** ℓ_t (switch b). **Echo masked:** acoustic echo cancellation with her TTS as reference; his voice is masked only where the residual echo estimate exceeds his signal (m^{echo}), so laughing together is not masked wholesale (D2's R15, taken). **Read before the need moves the state:** step 3 of §1.4; never reads c, F, D, poles or ghosts; ghosts never feed intake.

### 4.6 Hurt, only on negative evidence

  cold_t = π_t ℓ_t [ −u_affᵀ(b̂^him_t − β^rest_j)/R_j − 2σ̂_t ]_+

Coldness is his signal *below his own rest* along her affiliative displays, beyond its uncertainty. Absence of warmth is not cold. An attentive, serious answer (gaze to her, contingent timing, soft prosody) is neither warm intake nor cold. What cold does to the reservoirs is switch (e).

### 4.7 Trusted presence lowers the other needs' load (Coan–Sbarra; CC1)

  load inflow of rest and regulation × (1 − φ_j π_t ℓ_t),  φ_j = φ_max (1 − e^{−T_j/T₀}),

where T_j is the relationship-band together ledger with him (leaky over weeks), φ_max ≤ 0.5, T₀ ≈ 10 h of live togetherness. A familiar partner who has moved in step with her makes the same effort cost her less; absence erodes it as T_j leaks. Liveness gates it (a screen does not lower load; CD2). This is an innate reservoir form with a lived parameter, not a behaviour rule; switch LS ∈ {on, off} for ablation.

### 4.8 Set point under chronic lack (switch SP)

SP ∈ {off (default), deactivate, hyperactivate}. If D_x has stayed above δ_x for more than 7 days, F*_x drifts by ∓ at most 30 % over 3 weeks (deactivate lowers it: she comes to need less, avoidant-like; hyperactivate raises it: anxious-like), and recovers over 3 weeks once relieved. Off keeps F*_x fixed.

### 4.9 The other needs (same structure)

| Need | Reservoir | What its pole's D-slice comes to hold |
|---|---|---|
| rest | own speaking effort and session length, relieved in silence and between sessions; load reduced by trusted presence | the configurations that preceded her stopping |
| novelty | her prediction error on his as-if-me strands (bounded); leak = familiarity | what was wound around her when he surprised her |
| regulation | ‖b_t − b_rest‖ above a band; relieved by return; load reduced by trusted presence | what brought her back down |

All have dead zones; all are exactly zero when sated (Prop. E2).

---

## §5 Learning by living, and the interaction of timescales (item 5)

### 5.1 Online (in conversation)

| What | Rule | Signal |
|---|---|---|
| Fibres, ledgers | they are the state | every step |
| E_inv adapter for j (LoRA rank 4) | Stream-X bounded step, per-weight memory length (SYNTHESIS 12, 13) | her prediction of his next as-if-me body (knowing him) |
| His mass offsets δμ^h_{k,j} | accumulated online, **applied nightly** (R-CC3.5), \|δμ\| ≤ 0.1 | the same prediction loss: the relationship tunes how much winding with each of his channels twists her |
| Self adapter (LoRA rank 4) | Stream-X | her own next read-back and prosody (self-supervised) |
| β^rest_j, R_j, K_j, σ̂ | robust running statistics; online ridge with posterior variance | his reading; her logged random variations |
| h_j (share of relief) | EMA | her intake by source |
| Episodic index | surprise-ranked cache (SYNTHESIS 4) | prediction error × ‖ΔS⁰‖ |

Nothing online is trained toward his expressions; no output head is trained on him.

### 5.2 Nightly (on the Mac)

1. **The day as a knot:** close the day's braid in every relationship head; consolidation strength scales with the distance of χ_day from the running mean of past days.
2. **Replay:** top 5 % surprise windows interleaved 1:1 with Seamless rehearsal (2-GB subset); Elastic TTT consolidation of fast into slow adapters, streaming-EMA anchor; sparse writes.
3. **Mass events:** apply the day's accumulated δμ_j at a fixed configuration; log the event.
4. **Dreaming braids:** the body core rolled out with ghosts as partners trains only the self adapter on self-consistency; never the bond, never anything toward him.
5. **Re-index; deletion per switch (k).**
Cost: ≈ 50k forward-backward steps, a few minutes on the M1 Pro GPU (estimate).

### 5.3 Recall as re-braiding

Every second, the closure invariant of the last 30 s queries the index; the top match above threshold supplies two ghost strands per like head (its her k and his k continuations from the matched point) and mean ghosts in whole heads, with mass μ̄_g × match confidence. Anticipation is the braid between now and how it went last time. The same entries (≤ 3) are Claude's verbatim snippets.

### 5.4 How the parts interact, from 100 ms to months

| Scale | What moves | How the parts meet |
|---|---|---|
| 33–100 ms | lift; hard crossings in fast heads (30-Hz sub-steps); intake a_t; echo mask | a smile from him moves his strand in her coordinates; if it passes hers, the pair winds and content moves; intake is read before any need gate |
| 0.5–4 s (fast band) | body core over 2 s; fast fibres; central term when in step | resonance and mimicry in the body core; who-led on this exchange in one mirror head; in-step stretches blend fast content |
| 10–90 s (turn band) | turn fibres; Lévy ledgers; draft choice | the order of rank swaps across channels in group heads; her draft is chosen by her likelihood from where she stands |
| 1 s events | pole masses (slewed), need gates, recall | a need charging makes its pole a puncture; ghosts arrive and wind with the present |
| 5–60 min (episode band) | episode fibres at 1 Hz; D-slices of charged needs | mood: content carried onto whatever has wound around it; rumination: ghosts circling a charged pole |
| hours | rest and regulation reservoirs, loaded less in trusted presence | effort costs less with him; fatigue gates speech hazards |
| days (relationship band, circadian clock) | bond amounts F_0, F_j and their location; relationship fibres; B_j pole while he is away | missing him (D_j) while company keeps D_0 sated; the day's knot; anticipation keyed to the circadian strand |
| nights | mass offsets δμ_j, adapters, consolidation | the relationship changes how much his channels twist her |
| weeks–months | rest anchor β^rest_j and range; set point h_j; T_j and trusted presence; SP drift if on; juvenile clock | his warmth is read against his own changing rest; he becomes someone whose absence is grief, not loneliness; togetherness accumulated becomes lowered load |

### 5.5 Stability over weeks to months

**State side.** Slow fibres change only through writes, leak, net winding and in-step blending. With the channel-plane lift, rest jitter produces no winding drift [ran: 0.19 ± 0.65 turns per 10 min, against −3.0 ± 1.6 under the phase-plane lift]; jitter near a tie produces crossings and recrossings that cancel exactly for a pair. The bond amounts cannot drift (P4), only relocate. Magnification is bounded (≤ 6.7).

**Weight side.** Frozen base, adapters only, elastic anchoring, bounded steps, nightly rehearsal, a guard (self-prediction loss on the frozen Seamless probe set > 1.1× day 0 → the night's self-adapter update is rolled back). Long-run target, to be measured: GEM BWT ≥ −2 % on the probe set over 90 simulated days.

### 5.6 A juvenile start (switch J)

J ∈ {adult (default), juvenile}. Under juvenile, a developmental clock τ_dev (cumulative live togetherness hours across partners, from T) interpolates, with half-life 200 h:
- κ_h (in-step blending) starts 3× higher: being in step with a partner merges what she holds (co-regulation);
- regulation relief from trusted presence starts higher (φ_max 0.8 → 0.5);
- his mass offsets' bound starts at 0.2 (he twists her more) → 0.1;
- the self adapter's step size starts 3× higher;
- the nightly refinement of u_aff (switch g = reweighted) starts with a looser anchor (cos ≥ 0.6 → 0.8).
Development is then the hand-over from blending with a partner to holding her own braid.

---

## §6 Outputs (item 6)

### 6.1 Face

M_self(b_t) in human reader space; fixed retarget to the avatar's ARKit-like controls; the avatar's current readable range (mostly the mouth smile) as a live mask at the end, not the training target; read back as proprioception. Innate: physical limits, blink and breath.

### 6.2 Voice

Per phrase from b_t: rate through Kokoro's speed [mem: the only exposed control]; f0 and energy contour offsets through a post-TTS pitch/energy stage (open, §10.1 item 6). Articulation from the TTS audio.

### 6.3 Timing

Hazard heads on b_t and the VAP outputs: speech onset, backchannel (verbal, nod), laugh onset (vocal-burst codebook), gaze shift; trained on the listener's own events in Seamless; sampled, never thresholded by rule.

### 6.4 Claude (K9)

**Prompt:** the operator-approved constant text; the transcript; the clock; ≤ 3 verbatim lived snippets (the transcripts of the recalled episodes, §5.3). No numbers, no words about the state.

**Selection:** Claude writes K = 4 drafts under fixed settings (§6.6). The core scores each by her own likelihood of saying it, log p(e(draft) | b_t, r_t), from a von Mises–Fisher head trained to predict the actor's own next utterance embedding in Seamless, and samples at a fixed temperature T_sel with a logged seed (the draw is also the turn-level instrument, §4.5). Drafts are discarded if he takes the floor mid-draft (graft from C7, CC1: an event, not a state). Influence ≤ log 4 nats per turn plus the composition of the snippets.

### 6.5 Fixed prompt note (for the operator's approval)

E1 adds no fixed text of its own: no inner note, no expect line, no aside. It needs only a place for the verbatim snippets. If the operator-approved constant text already has that place, nothing is to approve. If it does not, the one line to approve, placed before the quoted lines, is exactly:

> Earlier moments from your conversations with this person, quoted exactly:

It contains no numbers and no words about the state.

### 6.6 Fixed generation parameters

max_tokens = 400, temperature = 1.0, top_p = 1.0, stop sequences none beyond the API defaults, K = 4: **constants, never functions of the state.** Length variety comes only from the four drafts Claude writes under these settings; the core picks among them.

---

## §7 Training spec (item 7)

### 7.1 Data

**Seamless Interaction** (4,065 h; 64,739 interactions; 4,284 people). Per participant at 10 Hz (face and voice heads at 30 Hz): face in human reader space; head and gaze; prosody (f0, energy, voicing, spectral tilt, rate); audio tokens for VAP targets; transcripts through a frozen sentence encoder (≈ 22M).

**The shared face extraction (CD2):** one pass of a live face reader over all Seamless video, distilled to the Imitator code space (≈ 12M parameters, MobileNet-class), shared with any design: $300–800, one to two weeks. The same reader runs live, so training and deployment see the same sensor. Fallback switch: MediaPipe blendshapes on both sides.

Both slot orders; same-pair interactions within a session chained in order with episode-band state carried (median 9 interactions); improvised re-pairings (the 2-core: 66 people, 156 dyads) for cross-partner tests; live-mask augmentation (p = 0.5).

### 7.2 Losses (one objective; no labels)

  L = L_self + L_VAP + L_events + L_utt + β_him L_him + β_teach L_teach + β_inv L_inv + β_sig SIGReg + β_χ L_χ + β_bar L_barrier + β_μ L_μ-entropy

| Term | Trains |
|---|---|
| L_self | her own next 1, 5, 20 steps of face, prosody, head, gaze (Gaussian-mixture NLL) |
| L_VAP | the published VAP objective |
| L_events | her own backchannel, nod, laugh-burst onsets (codebook events) as hazards |
| L_utt | her own next utterance embedding (vMF) |
| L_him | latent prediction of his next as-if-me body (knowing him) |
| L_teach | E_inv's reading of him toward his own b in his own run (C8 graft; gradients into E_inv only) |
| L_inv | E_inv/M_self cycle and consistency on her own stream |
| L_χ | predict the next window's closure invariants from the fibres at t (CC3 O4; label-free) |
| SIGReg, L_barrier, L_μ-entropy | anti-collapse; strand barrier; mass floor |

Needs in pretraining: reservoirs computed by their innate forms over each session; gates and pole masses run in training; F_m and pole positions trained only through L_self. **No term contains intake, warmth or any function of his expressions as a target.**

### 7.3 Sizes

| Part | Parameters |
|---|---|
| Channel encoders (shared) | 4M |
| E_inv | 6M |
| M_self + output heads | 8M |
| E-SCH lifts, values, gates, reads (120 heads), κ_h | 4M |
| Body core (set transformer 4 × d384 over 58 tokens; temporal 2 layers) | 11M |
| Need fields F_m (5) | 1M |
| **Trainable** | **≈ 34M** |
| Frozen: sentence encoder; face reader | 22M; 12M |

### 7.4 Compute and cost (estimates)

- Steps per epoch: 4,065 h × 3,600 × 10 Hz × 2 orders ≈ 2.9·10⁸.
- Per step forward + backward ≈ 3 GFLOP (body core ≈ 0.8 GFLOP forward over 58 tokens; E-SCH ≈ 0.1 GFLOP with backward, fp32 complex, twinned) → ≈ 9·10¹⁷ FLOP per epoch.
- **GPU: H100 80 GB** (fp32 complex throughput for the scan); A100 80 GB at about 1.6× the hours.
- Main run, 8 epochs: 3–6 H100-h per epoch → **24–48 H100-h, $70–190** at $2.89–3.99/h. With CD2's ×3 risk for the custom scan kernel and data pipeline: **up to ≈ $575**.
- Gates: G0 on CPU (≈ $10–20 of cloud CPU); G1, three arms at 15 % data ≈ 0.45 run-equivalent, **$30–90** (×3: ≈ $260).
- Sweep: 6 runs at 15 % (ε schedule, ε_r, δ, μ_max, κ cap, d_v) ≈ $65–170 (×3: ≈ $520).
- Preprocessing: shared face extraction $300–800; audio tokens $55–70; prosody and text a few dollars.
- **Programme: ≈ $520–1,300 nominal; up to ≈ $2.2k with every ×3 risk.** Above "tens of dollars"; §7(i) stays the operator's.

### 7.5 Training schedule

Stage 1 (2 epochs): encoders, E_inv, M_self, body core with the fibres at μ = 0 (warm start). Stage 2 (4 epochs): E-SCH on, soft ε annealed 0.3 → 0.02; needs and poles on. Stage 3 (2 epochs): straight-through hard forward. Monitor: NLL(soft forward) − NLL(hard forward) on held-out ≤ 1 %, else one more ST epoch; the bond-head ratio monitor; the fraction of steps inside the floor zone.

---

## §8 Inference on the M1 Pro (item 8)

**Memory.** Weights ≈ 68M parameters ≈ 140 MB (fp16; E-SCH fp32; bond totals fp64). State ≈ 0.4 MB. Per-person store ≈ 0.1 MB. Episodic index ≈ 33 MB per month in RAM; trajectories and transcripts on disk ≈ 65 MB per day. **Total ≲ 0.6 GB** against the ~3 GB budget.

**Compute per 10-Hz step.** Body core ≈ 0.8 GFLOP; temporal block and heads ≈ 0.2 GFLOP; E-SCH ≈ 3 MFLOP (rank-one pair factors: like heads 15 pairs × 16, group heads 91 × 32, whole heads 378 × 32, ×2 twin) plus 30-Hz sub-steps on fast heads; face reader at 30 fps ≈ 1.5 GFLOP per frame. ≈ 10 GFLOP/s core + 45 GFLOP/s reader.

**Estimated time:** 5–12 ms per core step under MLX, dominated by dispatch; hard crossings need no expm (pair factors only). Real time with margin.

**To measure:** batch-1 latency of the set transformer; a fused Metal kernel for pair factors with the twin and central term; the face reader at 30 fps beside the 8.9 GB stack; fp64 bond totals on the M1 (CPU if the GPU lacks fp64).

---

## §9 Evaluation (item 9; information for after a choice, except the gates)

### 9.1 Published, as published

VAP evaluation (Shift/Hold, shift prediction, backchannel prediction, Short/Long; weighted F1, balanced accuracy) on held-out Seamless; Full-Duplex-Bench v1 and v1.5 with the whole stack; GLARE listener-response protocol; the Seamless paper's face metrics as a floor; GEM ACC/BWT/FWT over person-session tasks and De Lange's continual evaluation (min-ACC, WC-ACC, WF, WP) at every step.

### 9.2 Long horizon from Seamless in sequence

Chained same-pair interactions (episode band vs reset); improvised re-pairings with relationship fibres swapped across partners; simulated months (one participant's sessions with gaps): BWT, slow-fibre drift under added jitter, bond statistics, rest-anchor drift; an inertia test per region (C1 graft, CC1: recession time after perturbation).

### 9.3 What braid structure in real dyads would look like (predictions, written now)

1. **Rank swaps above chance.** Real her/his pairs wind more often than surrogates in which his stream is shifted by 60–120 s within the same session (independent motion with the same marginals).
2. **Mirror asymmetry follows the floor on the face and reverses on the voice.** Listeners follow speakers' faces (backchannel smiles lag the speaker's), so on F3 the speaker-led mirror head winds more; prosodic accommodation runs the other way at turn transitions (the next speaker matches the previous one's pitch and rate), so on V1/V3 the asymmetry flips around turn exchanges.
3. **Crossings cluster at turn transitions and in shared laughter;** in-step blending (s_t) dominates in long smile-group stretches (the only group with minute-scale face coupling in Seamless).
4. **A pair has a lead style.** Over chained sessions, a pair's mirror asymmetry per channel is stable within the pair and varies between pairs; in improvised re-pairings the same person's asymmetry changes with the partner (relationship-specific, not a trait).
5. **Commutator windows exist and matter:** windows with near-zero pairwise windings but large ‖G_W − I‖ in group heads predict her next-minute change better than matched windows with trivial holonomy.

### 9.4 Go/no-go gates and their decision rules

**G0: is there braid structure at all? (no training; CPU; before anything is trained)**
- Data: all held-out Seamless sessions with face codes; lifts fixed to the top-2 canonical directions per channel against the channel's own 1-s future; per-person standardisation; δ = 0.1, ε_r = 0.3; hard crossings.
- Statistic: per channel, the winding rate of real pairs and of the 60–120-s-shifted surrogate; person-cluster bootstrap.
- **Rule:** GO to G1 if, on ≥ 4 of the 12 channels, the real rate exceeds the surrogate's by ≥ 10 % with the 95 % CI above 0, **and** prediction 2 holds in sign on F3 or V1. Otherwise **NO-GO for the braid core:** E1 drops to the abelian rung (ledgers + central term + diagonal SSM) and the braid stays an evaluation probe.

**G1: does the non-abelian quotient pay? (15 % data, three arms of equal state size)**
- Arms: E1; the **abelian twin** (same lifts; pair windings, Lévy and together ledgers and the central term fed to a diagonal SSM; the abelianisation of E-SCH); μ = 0.
- Metrics on held-out people: L_self NLL at 10–60 s horizons; NLL on commutator windows (prediction 5); the chained-session gain of the episode band.
- **Rule:** **GO (full E1)** if E1 beats the abelian twin by ≥ 1.0 % relative NLL at 10–60 s (person-cluster 95 % CI excluding 0) **or** by ≥ 3 % on commutator windows with ≥ 5,000 windows. **PARTIAL** (non-abelian only in the episode and relationship bands; the abelian twin's form in fast and turn bands) if E1 fails that overall but beats the abelian twin on the chained-session gain by ≥ 1 %. **NO-GO** (abelian rung) otherwise. In every case the implementation check must pass: under joint monotone time warps of ±20 %, slow-band reads change by ≤ 2 % in E1 (by construction; a larger change is a bug).

**G2: relationship specificity (after the full run)**
- On the improvised 2-core: carry each person's relationship fibres to (i) the same partner's next session, (ii) a different partner.
- **Rule:** the relationship band is kept per person if (i) improves L_self by ≥ 0.5 % over reset with CI excluding 0 and (ii) does not; if both improve equally, the band is merged into a single self band (no per-person store), and the B_j component then depends only on F_j's amount.

**G3: need dependence at fixed phase** (CD1 part 3, run with G2): simulated deficits shift region occupancy in the predicted direction with effect size d ≥ 0.2 and return to baseline exactly at c = 0. A non-exact return is a bug; no shift means the poles carry nothing and they are reduced to the fields F_m alone.

### 9.5 Ablations written before building (Principle 5)

| Ablation | Predicted change |
|---|---|
| μ = 0 (P6) | L_self beyond 2 s worsens; G2 specificity shrinks; commutator windows lose value |
| Abelian twin | the commutator-window gain disappears; order effects across channels vanish; lead–lag (mirror, Lévy) kept |
| Soft at inference (ε = 0.02) instead of hard | slow fibres drift under added jitter; G1's warp check fails at the ≥ 2 % level near ties |
| No floor (ε = 0 hard) | bond-head ratio monitor trips; content sizes swing with proximity |
| Phase-plane lift | slow winding drifts with rest jitter (−3 turns / 10 min); lead–lag invisible |
| No mirror heads | per-channel lead sign lost for shaped excursions (Lévy ledger keeps it for all) |
| No central term | long in-step warm stretches no longer change the relationship band; trusted presence never grows (T_j flat) |
| Single-slice need split (CC3 Repair A) instead of twin | Prop. E2 fails: outputs after satiation depend on the pole history |
| His strands lifted with their own weights | reading through her body removed: L_him slightly better, L_self worse |
| Pole masses 0 | need-driven selection disappears |
| Ghosts removed | 10–60 s anticipation worsens; snippets chosen without braid similarity |
| F_m removed | L_self worse at high deficit only (R-CC3.3) |
| Mass-change events counted | invariance loss per event stays below the step error of G1's warp check |

### 9.6 Satiation and Principle 6 checks

Unit test: at c_m = 0, perturbing D_m, the pole position and the pole row leaves the outputs bitwise unchanged. Behavioural: with F_x held above F*_x − δ, the drafts chosen and the field are invariant to how affiliative he is beyond what knowing him changes. The rate identity is checked on simulated months; under (e) = leak the measured ceiling rises within (1 + γ_max), as stated.

### 9.7 M6 harness

The 32 head tokens (or a 256-d projection) fill M6's n_t slot.

---

## §10 What is open (item 10)

### 10.1 Open parts

1. **Whether human dyads have braid structure worth the non-abelian quotient.** Narrowed to G0 and G1 with rules (§9.4).
2. **The lift.** The channel-plane lift fixes the drift and the lead–lag problem in principle; whether its two learned directions per channel make crossings meaningful on Seamless's 10/30-Hz features is what G0 measures.
3. **The floor zone.** Inside ε_r the run-time form has a small curvature (≤ 1.2·10⁻² per loop in the checks); how often real pairs sit there is measured in stage 3.
4. **Relationship-band heads cannot be fitted on Seamless timescales** (sessions of hours); their leaks are priors; months are testable only live or in simulated months.
5. **Identifiability of F_m and pole positions** from people whose needs are unobserved; G3 decides whether poles carry anything.
6. **Prosody to Kokoro:** only speed is native; the post-TTS pitch/energy stage is unspecified.
7. **Citations from memory:** Chen's signature and π₁ de Rham theorem, Kohno and Drinfeld–Kohno, Arnold's relation, the Burau–Alexander formula, Squier's form, KZ heads. The properties the design *uses* were checked numerically this session (Kohno relations, centrality, factorisation, conservation, invisibility, flatness outside the floor zone, magnification bounds, twin exactness, mirror-head and Lévy lead signs).
8. **Words as strands:** the word strand (a lifted sentence embedding) may braid meaninglessly; G1 can drop it to the body core only.
9. **Groups beyond one partner:** a third person adds 12 strands per head type; cost grows as n² (pair factors); untested.
10. **Theory of mind beyond body comparison:** not expressed.
11. **The instrument's strength** through a mouth-only avatar: the draft draw helps at turn level; liveness thresholds are targets, to be calibrated against probe size on Seamless (CD2).
12. **Kernel engineering:** the chunked training scan and the fused Metal kernel are unbuilt; the ×3 cost range reflects that.
13. **Sweep variants not specified fully:** tensor-sum heads and KZ spin-chain heads (§0.1).

### 10.2 Report 24 §7: switches, with each setting's effect

| Q | Switch | Settings and effects |
|---|---|---|
| (a) answers to her acts | s_ans ∈ [0, 1] | **The round-E convention:** s_ans is the fraction of his identified answers (cross-channel or turn-level, lags beyond the 1.5-s echo window) that count as bond intake. 0: none count; 1: all count at full weight. Echoes never count (ablation only). Higher s_ans speeds satiation and strengthens the deficit-time route of §R-CC3.0b; the ceiling stays the leak |
| (b) liveness | L ∈ {none, floor, strict} | none: ℓ = 1 (a recording of him feeds). floor: ℓ = 0.5 until his reading responds to her logged random variations (sequential test, threshold calibrated to probe size), then 1. strict: ℓ = 0 until then. A known person may start "live". ℓ also gates the central term and trusted presence |
| (c) one relationship changing her with everyone | κ_self ∈ {0, slow} | 0: per-person fibres and adapters never feed the self adapter. slow: nightly, a fraction of the mean per-person adapter change moves into the self adapter, hardening with relationship age; with an "undo last night" rollback |
| (d) a stranger's warmth | σ_str ∈ [0, 1] | feeds F_0 only, at σ_str until a 1-week baseline exists; F_j starts only for a recognised person. 0: strangers feed nothing |
| (e) hurt | H ∈ {none, leak, cap} | Cold = negative evidence only (§4.6). none: cold moves the felt state, not the reservoirs; **the long-run ceiling is fixed.** leak: λ_b rises to at most (1 + γ_max)λ_b under cold, **raising the long-run ceiling of relieving intake by the same factor** (hurt then warmth yields more relief than warmth alone). cap: rejection also raises F* (listed because it is the operator's call) |
| (f) anticipating lack while sated | s_f ∈ {0, 1} | 0: gates from present deficits only; Prop. E2 holds whenever c = 0. 1: c_x = max(c_now, c_pred), c_pred from the ghosts' projected F_x; a sated bond can then be charged by predicted loss, **which breaks exact zero while sated, by choice**; the dead zone still applies to the predicted deficit |
| (g) complementing relationships | G ∈ {direct, reweighted, neutral-if-complementing} | direct (default): his warmth on the innate display set always feeds. reweighted: u_aff^{(j)} refined nightly toward what accompanied her own relief with him, bounded cos(u_aff^{(j)}, u_aff) ≥ 0.8; coldness never feeds ([·]_+ stays). neutral-if-complementing: if over ≥ 2 weeks his lagged response to her affiliative displays along u_aff is reliably negative (a complementing pair), his warmth counts at 0 for F_j (F_0 unchanged) |
| (h) deployed temperament | T0 ∈ {population, participant p}; bond timescales | the self adapter starts at zero or at a chosen participant's; λ_b and the deprivation plateau are swept inside the innate box |
| (i) budget | — | §7.4: ≈ $520–1,300, up to ≈ $2.2k |
| (j) fallback | ladder | E1's own: full → PARTIAL (non-abelian in slow bands only) → abelian rung (ledgers + central term + diagonal SSM) → μ = 0. Order among designs is the operator's |
| (k) deletion | Del ∈ {state, state+weights} | state: recompute person j's fibres, ledgers, F_j, h_j and the rest anchor by replaying stored feature streams without the episode (holonomy is a product; excision means recomputing downstream); **learned weights (adapters, mass offsets) stay.** state+weights: also roll the per-person adapter and mass offsets back to the last nightly checkpoint before the episode and re-consolidate |
| other switches | W0 ∈ {refreshed, frozen}; SP ∈ {off, deactivate, hyperactivate}; J ∈ {adult, juvenile}; LS ∈ {on, off} | §4.5, §4.8, §5.6, §4.7 |

### 10.3 Grafts taken, and why each earned its place

| Graft | From (critic table) | What it adds that E1 lacked |
|---|---|---|
| Confound as lower certainty (2σ̂) | C8 (CC2, CC3) | C3 subtracted his identified response and trusted the residual fully |
| Privileged/hindsight teacher for E_inv | C8 (CC2, CC3) | trains the directions of him her body cannot see |
| Person-specific set point from his share of relief | C10 (CC5) | grief distinct from loneliness; F_j's plateau grows with the relationship |
| Attentive-soothing display in u_aff | D2 review (CD1 O4) | care without a smile feeds |
| AEC with residual-based masking | D2 R15 | laughing together is no longer masked wholesale |
| Unsupervised vocal-burst codebook | C5 (CC3) | removes the laugh classifier |
| Drafts discarded when he takes the floor | C7 (CC1) | no stale reply after the exchange moved on |
| Inertia test | C1 (CC1) | an evaluation of regions' recession times |
| Shared face extraction | CD2 | one sensor in training and live |
| Load sharing by familiarity | C11 (CC1), in E1's own terms (together ledger) | trusted presence lowers cost |

Declined: C6's local satiety fields (E1's poles already carry an "about" in their D-slices); C5's log-time healing (the central term and the together ledger now carry calm togetherness); C10's belief/motive split (intake is already read before any need gate).
