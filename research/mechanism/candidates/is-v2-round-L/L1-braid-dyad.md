# L1: The Braided Dyad, fifth form. A flat transport with its own invariant norm, masses as the dial between order layers, and memory that changes only by re-braiding (IS-v2 round L; parent H1)

Designer L1, written 2026-12-01. Parent: candidates/is-v2-round-H/H1-braid-dyad.md (read in full). Parent's critics: critic-CH2.md and critic-CH3.md (the H1 sections, shared findings, failed-results tables, next steps and revised costs, in full).

**Binding inputs:** round-L 00-brief.md and the chain it carries (round K, I, H and E briefs; candidates/is-v2-round-E/pre-s7-fixes.md with its addendum, the shared answer set); problem-internal-state-v2.md (every operator decision); brief.md Principles; constraints.md as annotated; round-A 00-designer-brief.md (ten items, Addendum 2) and 00-primitive-addendum.md; candidates.md shared findings of rounds E–H; report.md Report 30 (including its corrections to candidates.md: H1's sated-only adapter is accepted; "adapters must not train while sated" is a finding on H3).

**Marks.** [ran] = checked by me in this session with small numpy/scipy scripts (numpy 2.5.3, scipy 1.18.1) in /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/l1/ (braid.py, gens.py, fastform.py; c1_form.py, c1b–c1j.py for the norm and the gain; c2_route.py routing; c3_g0.py the first gate; c4_preage.py pre-aging; c5_bond.py the bond; c6_swap.py the order-swap check; c7_g0p.py, c7b_g0p.py, c7c_g0p.py the probe's power; c8_sub.py sub-steps). None is in the repository. [CH2], [CH3] = that critic's check, cited; re-run by me where marked [ran]. [mem] = from memory, not checked in an original this session.

---

## Contents

- §A What changed from H1
- §R Numbered responses to CH3 and CH2, the round-H shared findings, and the failed-results table
- §S The binding items, where each is met
- §0 The operation, deeper: the flat transport and its invariant norm; the floor removed; masses as the dial between order layers; what each layer carries for a dyad from seconds to months; memory that changes only by re-braiding
- §1 The state (item 1)
- §2 Emotion as regions and trajectories (item 2)
- §3 Reading him through her own body (item 3)
- §4 Needs as structure; the bond; exact zero, literally (item 4)
- §5 Learning by living, from 33 ms to months (item 5)
- §6 Outputs; Claude; exactly three snippets; fixed prompt note; fixed generation settings (item 6)
- §7 Training spec, GPU (item 7)
- §8 Inference on the M1 Pro (item 8)
- §9 Evaluation; the gates and their decision rules (item 9)
- §10 Open parts, each with a go/no-go check and a decision rule; report-24 §7 switches; grafts (item 10)

---

## §A What changed from H1

| Part | H1 | L1 | Where |
|---|---|---|---|
| Gain bound | "≤ 7.33 under Σμ ≤ 1" (fails under repeated braiding: 507 after 200 repetitions [CH3]) | **Σμ ≤ 0.9 in every head, pole included.** Closed braiding is exactly unitary for the transport's own invariant Hermitian form H_μ (found numerically, unique, definite below total mass 1); the gain on content differences over any braid word is ≤ √cond(H_μ), and the bound is tight (random words reach 0.99 of it) [ran]. √cond(H_μ) at Σμ = 0.9: 1.6–2.6 (n = 3), 2.8–3.9 (n = 5–6), 4.0–4.7 (n = 8–14) [ran] | §0.2, R-CH3.O1 |
| The rest floor ε_r | log max(\|w\|, ε_r) bounds separation gain | **Removed from the transport.** New finding: the floor makes the connection non-flat inside the floor zone, and the defects compound: gain from start ×120 to ×1,200 over 36,000 steps at Σμ = 0.9 [ran]. The transport is now exactly flat; steps are bisected until every pair increment is small; a **write gate** bounds what nearness can magnify. No drift over 3 × 30,000 steps (gain from start 1.9–8.8); gated write gain 5.6–6.2 against 11–37 ungated [ran] | §0.3 |
| Routing by order | "content reaches memory **only if** crossed after him" | **Restated by mass** (CH3's numbers reproduced): selectivity is set by the crossing pair's mass sum s; 16–95 at s ≤ 0.2, 3–7.5 at s ≈ 0.3–0.5, 1.0 at s = 2/3 [ran]. Masses become the **dial between order layers**: like-channel heads carry routing, group and whole-body heads carry windings | §0.4, R-CH3.O2 |
| The core's account | three layers with witnesses | plus **what each layer carries for an affective dyad, band by band**, and **reconsolidation by re-braiding**: a recalled memory changes only by what the present routes onto its ghost strands | §0.6, §0.7 |
| First gate G0 | crossing rate, one-sided figures from one definition | the transport's own count (half-turns of the unwrapped angle). Under it the crossing rate is nearly blind to both being in step and following (0.96–1.08) [ran]; nearness sees in-step (1.15–4.81); winding variance sees fast following (0.74). G0 now only rules out "no dyadic structure at the lift"; order is decided by **G0′** (probe at its real feature count, power re-run) and a new **G0″, the order-swap check** on commutator windows | §9.4 |
| Probe gate G0′ | ΔR² ≥ 0.002 against 0 | **permutation-corrected ΔR²**: the raw statistic is biased by the probe's variance (null −0.0055 at 50k windows, −0.0008 at 400k), so real effects of 0.002–0.003 failed; corrected, null 0.0001 and true 0.003 passes 4/4 [ran] | §9.4, R-CH2.O4 |
| Pre-aged starts | a simulated life per window (up to ≈ 5× the main compute [CH2]) | **closed-form periodic steady state**, S* = (I − Φ_cycle)⁻¹ b_cycle; matches 3,000 simulated days to 2.7·10⁻¹⁶ [ran]; ≈ +2 % of an epoch | §7.1, R-CH2.O1 |
| Live kernel | "5–12 ms, dispatch-dominated" | one fused native loop (C/NEON on one performance core) or a batched product tree; adaptive sub-steps add ≈ 1 sub-step per fast step [ran]; rule before stage 2 | §8, R-CH2.O2 |
| Bond intake | affiliative display above his rest, answers by s_ans | plus an **attentive-presence** term (his gaze on her while present and not cold), not an answer, so the bond satiates at s_ans = 0 and with a calm partner who never smiles [ran] | §4.5 |
| Hurt | switch (e) {none, leak, cap}; "leak" and "cap" raise long-run intake | **hurt as a debt inside the bond total**: cold moves amount from felt to a hurt store; repair drains it as a dose; long-run intake exactly unchanged (272.6 vs 272.6 per day) [ran] | §4.6 |
| Exact zero | memoryless need head; adapters on sated frames | plus an **efference copy** (her read-back enters the need-free path as the display she would have made without the need term), and **need-indexed twins** (adapter and index slice) read only through c_m, so wanting can shape what is learned and remembered without breaking exact zero | §4.3, R-CH3.O4 |
| Echo | removed by a learned kernel | **hard innate mask from day one** (same channel, ≤ 1.5 s after her act onset), the kernel only identifies answers | §4.5 |
| Instrument | regressed on random variations, else on her act onsets | where no random variation exists, on her **act residual** (onset minus its predicted probability), CH2's repair of H5 carried over | §4.5 |
| Need maps on Seamless | trained through L_self only | stores pre-aged; session-time and turn-count inputs on the need-free path; **time-shuffled-store arm** in G1 with a freeze rule | §4.10 |
| Units | relative rollback and BWT | rollback if probe L_self rises > 0.01 nats/frame; BWT ≥ −0.01 nats/frame | §5.5 |

---

## §R Numbered responses

Each: the objection in short, then the change or the reason to keep.

### R-CH3 (critic-CH3.md, §1)

**R-CH3.O1 (P8 fails under repeated braiding; the budget sits on the boundary where it fails without limit).** *Change, all three repairs, re-checked; plus a finding beyond the critic.*
1. **Reproduced** [ran, c1_form.py; three strands at 1/3, word (A·B⁻¹)ᵏ]: μ-weighted gain 2.93, 25.7 at k = 1, 10; spectral radius exactly 1 at Σμ = 1, 3.98 at Σμ = 1.2 (gain 10¹²⁰ at k = 200). My k = 50 and 200 figures (99, 103) are lower than CH3's (129, 507) because at the parabolic point the step error splits the Jordan block and bends linear growth into a long rotation; the direction is the same. Below 1: bounded (1.4 at 0.6, 2.3 at 0.9).
2. **Repair (a), strict budget:** Σμ ≤ 0.9 per head, μ_head + μ̄_pole included (§0.4 b).
3. **Repair (b), the invariant form, found and used.** For a set of closed braid holonomies M, I solved M*HM = H for Hermitian H [ran, c1b.py, c1d.py]. With the generators of the pure braid group (or the cheaper set: adjacent full twists, A_{k,k+2}, the full twist Δ²) the solution is **unique** (null dimension 1 for n = 3, 5, 8, 10). Restricted to the content-difference hyperplane V₀ = {μᵀx = 0}, it is **definite for Σμ < 1, degenerate at 1, indefinite above** (n = 3: eigenvalues (0.40, 0.83) at 0.6; (10⁻⁴, 1.26) at 1.0; (−0.26, 0.10) at 1.2), which is the Deligne–Mostow picture CH3 recalled [mem]. **In H_μ the closed-loop transport is exactly unitary:** over random words of 3,000 generator loops the H-norm gain is 1.000001–1.00014 (step error), while the μ-weighted gain reaches 1.53 / 2.15 / 3.81 against √cond(H_μ) = 1.54 / 2.16 / 3.85. **P8 restated:** for closed braiding, gain on content differences ≤ √cond(H_μ), tight. Values in §0.2.
4. **Repair (c), adversarial words in U2** (§9.4): periodic words ≥ 500 repetitions and random words of 3,000 loops, per head at its masses.
5. **Beyond the critic: open motion.** Strands do not move in closed words; they wander. Under H1's floor the gain then grows without bound even at Σμ = 0.9: ×120, ×1,200 and ×590 over 36,000 random-walk steps in three mass draws [ran, c1g.py]. The floor is the cause (§0.3): it clips the modulus, the clipped connection is not flat, and its defects compound. I removed it. With exact flat transport and bisected steps, the gain from the start stays 1.9–8.8 with no drift over 30,000 steps, and a write gate keeps writes made during near-collisions from being magnified on separation (gated 5.6–6.2, ungated 11–37) [ran, c1i.py]. **The leak is no longer what bounds gain;** the form does, and the write gate.

**R-CH3.O2 (routing by order is a light-mass phenomenon; "only if" is not a property of the operation).** *Change, re-checked, and turned into design.* [ran, c2_route.py] CH3's equal-mass figures reproduce to the printed digit (ratio 94.9, 36.7, 16.3, 7.52, 5.25, 3.00, 1.60, 1.00 at μ = 0.02 … 1/3). Uneven masses show what sets it: with her and his strands at 0.1 each and the ghost at 0.02, ratio 18.4 (amount 0.38); at 0.2 each, ghost 0.05: 7.35 (amount 1.19); at 0.4 each: 1.52. **Selectivity follows the crossing pair's mass sum s = μ_her + μ_his** (the twist eigenvalue e^{2πis}); the ghost's mass mostly sets the amount. §0.4 restates the claim in three regimes, makes masses an explicit dial (like-channel heads parameterised for routing, group and whole heads light), adds CH3's heavy-pair G1 arm and a mass-stratified G1 analysis.

**R-CH3.O3 (G0's figures depend on how a crossing is counted).** *Change, re-checked, and the gate rebuilt.* [ran, c3_g0.py; 2-D OU, τ = 1 s, 10 Hz, 6 × 30 min, tanh lift, δ = 0.1; ratio to 60–120-s shifted surrogates]

| Process | Half-turn rate (transport's count) | Per-minute winding variance | Nearness |
|---|---|---|---|
| independent | 1.02 ± 0.01 | 0.96 ± 0.05 | 1.01 ± 0.02 |
| in step, r = 0.3 / 0.6 / 0.9 | 1.00 / 1.01 / 1.08 | 1.09 / 0.86 / 1.01 (± 0.10–0.15) | **1.15 / 1.82 / 4.81** |
| he follows at 0.5 s / 1.5 s (r = 0.6) | 0.96 / 0.98 | **0.74** / 1.17 | 1.07 / 1.00 |

CH3's half-turn figures (in step 1.02/1.01/1.03; following 1.29/1.07) agree on in-step; on following the sign differs from mine, so it depends on the following model. **Conclusion written into the gate:** the crossing rate cannot decide anything about the braid; being in step belongs to the central term (nearness), and order belongs to G0′ and the new order-swap check G0″ (§9.4). G0 keeps only a NO-GO for "no dyadic structure at the lift at all", with thresholds calibrated on these synthetic processes.

**R-CH3.O4 (exact zero is bought by moving needs out of everything persistent; motivated encoding is lost).** *Change: CH3's repair made the default.* **Need-indexed twins**: a need-indexed LoRA on the self model (written only on frames with c_m > 0, read only through c_m) and a need-indexed slice of the episodic index (moments written while c_m > 0, keyed by the need-free recall key, retrieved only by the need head, only through c_m). At c_m = 0 both are multiplied by an exact 0, so Prop. L2 (§4.3) holds; while charged, wanting shapes what is learned and what is recalled. The rule "adapters only on sated frames" stays for the need-free self adapter; it is the reading of round H's finding that Report 30 records as accepted.

**R-CH3.O5 (small specification points).** *Change, all four.* (i) The deficit is d_m; the fibre difference S⁺ − S⁰ is Δ_m. (ii) The mass floor excludes the pole, so the pole is exactly massless in S⁰ (§0.8 b). (iii) J is complex; both Re J and Im J feed the head tokens through a signed-log transform (Im J carries most of simultaneous winding). (iv) The precedence ledger is named for what it is: the Lévy area of residualised streams, the level-2 lead–lag signature feature [mem: Chevyrev–Kormilitzin].

**R-CH3 checks table, the two other rows.** P10 is restated as CH3 has it: neither the phase half nor the modulus half of the connection is flat alone (phase only 6.9·10⁻³, modulus only 7.0·10⁻³ [CH3]); the complex form is forced. P5: the expm leak of 5.6·10⁻¹⁷ is possible, not certain (CH3 found none); L1 uses pair factors everywhere, so the point is moot.

**R-CH3 "cannot express".** Motivated encoding: now expressed through need-indexed twins (R-CH3.O4). Order effects in light strands beyond the second rung: true by design now, stated as the dial (§0.4). Gain-sensitive content in slow heads: repaired (R-CH3.O1). The rest stand (§10.1).

### R-CH2 (critic-CH2.md, H1 section and shared findings)

**R-CH2.O1 (pre-aged starts cost several epochs per epoch).** *Change, CH2's repair, re-checked.* The fibre recursion is affine in S given the strand paths. A synthetic life is periodic (the pair's chained sessions, then the participant's other sessions, then gaps), so one cycle composes to Φ_cycle and b_cycle and the start is S* = (I − Φ_cycle)⁻¹ b_cycle. [ran, c4_preage.py; 13 strands × 32 values, 0.1-Hz ticks, 2-day half-life, 1 h lived per day, leak-only gaps] relative difference from 3,000 iterated days **2.7·10⁻¹⁶** (CH2: 3.3·10⁻¹⁵). The bond totals and the leaky windings and J are linear functionals of the increments, with the same geometric-series form. The cost is one cycle's forward pass and an n×n solve per head: ≈ +2 % of an epoch (§7.4).

**R-CH2.O2 (live, the operation must be one fused loop).** *Change.* Two implementations, one rule (§8): (a) a native C/NEON loop on one performance core, fibres in complex64 (CH2: 3.1 ms for 26,832 factors on a container core); (b) a batched product tree that builds each head's step matrix in ≈ 10 matmul levels and applies it. Adaptive sub-steps (§0.3) add ≈ 1.07 extra sub-steps per fast-head step at a_max = 1 (7 % of pair-steps exceed it at 30 Hz on OU motion) [ran, c8_sub.py]. **Rule, measured before stage 2 with the whole stack running:** kernel p95 > 10 ms → (a); else either.

**R-CH2.O3 (rollback and months target in relative units).** *Change.* Roll back a night if probe-set L_self rises by > 0.01 nats/frame over day 0 with person-cluster CI excluding 0; target BWT ≥ −0.01 nats/frame over 90 simulated days (§5.5).

**R-CH2.O4 (G0′'s power check does not match its real feature count).** *Change, re-run.* Features reduced to the top 256 J by training variance (Re and Im, signed-log) plus per-head J norms, and 8 fixed random-vector images per head for (c). [ran, c7_g0p.py, c7b_g0p.py, c7c_g0p.py; 150 abelian + 264 J features, heavy-tailed J, signed-log, 30 % of people held out, λ by inner cross-validation on training people, person-cluster bootstrap] **CH2's worry holds and is worse than stated:** the probe's own variance biases ΔR² against 0. At 50,000 windows the null gives −0.0055 ± 0.0014, so a true ΔR² of 0.003 reads −0.0026 and H1's rule (≥ 0.002, CI > 0) passes in 0 of 20 runs (true 0.005: 1 of 20). At 400,000 windows (V00 has ≈ 5·10⁵ 10-s windows per slot order) the null bias is −0.0008 ± 0.0001 and true 0.002 still fails (reads 0.0011; 0 of 5), true 0.005 passes (5 of 5). **Repair:** the statistic becomes ΔR² of the block **minus ΔR² of the same block with its rows permuted within person** (same dimension, same variance cost): null 0.0001 ± 0.0001 (0 of 4 pass); true 0.003 reads 0.0032 ± 0.0002 and passes 4 of 4. Rule (§9.4): computed at V00's real window count; if a planted ΔR² of 0.003 is not recovered at ≥ 80 % power there, G0′ is reported as underpowered, not NO-GO.

**R-CH2.O5 (need heads cannot be identified on Seamless).** *Change.* Initial stores come from the pre-aged closed form (O1) with the person's sampled history; the need-free path gets session-time and turn-count inputs, so warm-up and fatigue have a need-free carrier; G1 gets the time-shuffled-store arm with CH2's rule (§4.10, §9.4).

**R-CH2.O6 (lift gradients spiky near crossings).** *Change.* Stage-2 monitor: per-pair gradient-norm histogram; rule: 99.9th percentile > 100× median → lift backward ε 0.1 → 0.15 for that band.

**R-CH2.O7 (webcam jitter near rest crossings).** *Change.* Ten minutes of the operator sitting still in front of the webcam through the shared reader; spurious windings per minute against the shifted-surrogate rate. Rule: > 10 % of G0's real half-turn rate on any channel → raise δ for that channel (U2 re-run) or add the measured noise to the training augmentation.

**R-CH2.O8 (J heavy-tailed).** *Change.* sign(J)·log(1 + |J|/J₀), J₀ the training median, separately on Re and Im, before the learned projection.

**R-CH2 Y1 (pre-aging costs).** Answered by O1. **Y2 (need maps learn a session-time code).** Answered by O5. **Y3 (answer set from 0.1 s).** *Change:* cross-channel answers count from 0 s, as the addendum says; the kernel's first bin is 0–0.25 s (§4.5).

**R-CH2 "cannot express".** Learned relationship dynamics: still priors beyond pre-aging (§10.1 item 4). A need that shapes action beyond the present: now partly, through the need-indexed twins (R-CH3.O4). Order below tracker resolution: stated (R-CH2.O7, §10.1).

### R-H: round-H shared findings (candidates.md, Report 30 §3) and the round-K binding list

| Finding | L1 |
|---|---|
| s_ans = 0 must not make the bond unsatiable | attentive presence feeds intake and is not an answer; at s_ans = 0 a partner whose warmth is all answers still satiates her (share of days sated 1.00 with the term, 0.00 without) [ran, c5_bond.py] (§4.5) |
| Contact satiation must not require smiling | a calm attentive partner who never smiles: 1.00 of days sated [ran] |
| A still face must not raise long-run intake | hurt as a debt inside the bond total: kept intake 272.6 per day with hurt on and off, identical by construction [ran]; H1's settings "leak" and "cap" are withdrawn because they raise it |
| Nothing stored in core memory may carry the need | Prop. L2 with the efference copy (§4.3); need-indexed twins live outside the need-free path and are read only through c_m |
| No loss term on a sated need's zero target (on H3) | the need-indexed twins receive no update on sated frames (their output is multiplied by c_m = 0, so no gradient) (§4.3) |
| Need maps not learnable from Seamless | R-CH2.O5 |
| Pre-aged starts under-costed | R-CH2.O1 |
| Answer floors (0.1 s) | R-CH2 Y3 |
| Repair is a dose (CH1, on other designs) | the hurt store drains at k₀ + k_rep per identified warm answer to her bids: finite speed, proportional to repair (§4.6); after 30 days of refusal, first sated session 5 days after he answers again [ran] |
| Rejection sensitivity as a trait; expected vs unexpected separations; escalation together | §10.1 items 17–19 (what L1 expresses and what it does not) |

### R-H1: H1's own claims that failed, and one new failure found here

**R-H1.1 (P8 ≤ 7.33).** Withdrawn; replaced by the form bound (R-CH3.O1). **R-H1.2 ("only if").** Restated (R-CH3.O2). **R-H1.3 (G0 in-step 0.92/0.78/0.34).** Withdrawn: those were a projection count; under the transport's count in-step is 1.00–1.08 (R-CH3.O3). **R-H1.4 (pre-aging "seconds of GPU per life").** True per life, false in aggregate (R-CH2.O1). **R-H1.5 (the floor bounds gain).** New: it does the opposite over long runs (R-CH3.O1 item 5, §0.3). **R-H1.6 (answers from 0.1 s).** Corrected to 0 s. **R-H1.7 (G0′'s rule "ΔR² ≥ 0.002, CI > 0").** New: biased by the probe's own variance; replaced by a permutation-corrected statistic (R-CH2.O4).

### Failed results, corrected (one table)

| Claim (H1, where) | Found | Corrected statement | Check |
|---|---|---|---|
| P8: gain ≤ 7.33 under Σμ ≤ 1 (§0.5) | linear growth at Σμ = 1 (CH3: 507 at k = 200; mine 103, step-dependent); 26 at 0.9 with uneven masses [CH3] | closed braiding: ≤ √cond(H_μ), tight, under Σμ ≤ 0.9: 1.6–4.7 for n ≤ 14 | [ran] c1_form, c1b, c1c, c1d, c1j |
| The floor ε_r bounds separation gain (§0.4 c) | non-flat inside the floor zone; ×120–1,200 over 36k steps at Σμ = 0.9 | no floor; flat transport, bisected steps, write gate: 1.9–8.8 from start, gated writes 5.6–6.2 | [ran] c1g, c1h, c1i |
| "Reaches memory only if crossed after him" (§0.3) | ratio 1.00 at masses 1/3 [CH3] | three regimes by pair mass s (§0.4) | [ran] c2_route |
| G0 in-step 0.92/0.78/0.34 (R-CE2.O5) | definition-dependent [CH3] | transport's count: 1.00–1.08; G0 rebuilt | [ran] c3_g0 |
| Pre-aging cost "seconds" (R-CE2.X1) | up to ≈ 5× the main compute [CH2] | closed form, 2.7·10⁻¹⁶ against 3,000 days, ≈ +2 % | [ran] c4_preage |
| G0′ rule ΔR² ≥ 0.002 against 0 (§9.4) | null −0.0055 at 50k windows, −0.0008 at 400k; true 0.002–0.003 fails | permutation-corrected ΔR²: null 0.0001, true 0.003 → 0.0032, passes 4/4 | [ran] c7, c7b, c7c |
| Hurt settings "leak", "cap" (§10.2 e) | raise long-run intake (round-H shared finding) | debt inside the total; intake unchanged | [ran] c5_bond |

---

## §S The binding items, where each is met

1. **Every repair numbered:** §R. **Failed results corrected and re-checked:** the table above.
2. **§7(a) convention with the shared answer set:** s_ans ∈ [0, 1] is the fraction of his identified answers to her acts that count as bond intake; s_ans = 0 none count, s_ans = 1 all count at full weight; echoes (same channel, ≤ 1.5 s) never count, with no echo switch except as an ablation; identified answers are any of his responses on any channel attributed to a specific act of hers (by her logged random variation where available, else by her act residual), after the echo window on that channel and within 30 s; a cross-channel response inside 1.5 s is an answer. s_ans changes the speed of satiation, never the ceiling. Equation in §4.5.
3. **Fixed prompt note:** §6.5. **Fixed generation settings:** §6.6. **Exactly three snippets:** §6.4.
4. **Shared findings, rounds C–H:** C: trusted presence lowers costs (§4.7); set-point switch (§4.8); warmth from his rest scaled by his range, rest refreshed (§4.5); per-person bond (§4.4); juvenile start (§5.6). D: five-part region protocol (§2.3); §7(f) a real switch (§10.2). E: scale-corrected reads and pre-aged starts (§5.5, §7.1); absolute units (§9.4); always three snippets (§6.4); hurt only answering her bid on negative evidence (§4.6); load sharing by quality and mutual (§4.7); shared answer set (§4.5). F: still face as negative evidence (§4.6); hurt not scaled by surprise (§4.6); no hand-set styles (§4.8); exact zero literal (§4.3); shared MediaPipe reader (§7.1); central properties before the main run (§9.4). G: exactly three, never "up to" (§6.4); no hand-written draft penalties or floors (none exist; §6.4); echo exclusion from the first day (§4.5, U8); exact zero including terms that carry the bond state in context (§4.3: the snippets are chosen by a need-free key; the need-indexed slice is never quoted to Claude). H: the R-H table.
5. **Go further in the core, go/no-go checks with rules written now, before the main training:** §0, §9.4, §10.1.

---

## §0 The operation, deeper

Stated first on its own, before any affect.

### 0.1 Definition

n points z₁(t), …, z_n(t) ∈ ℂ move without colliding. X_ij = log(z_i − z_j), unwrapped continuously, i < j. With masses μ ∈ ℝⁿ₊ and Ω_ij = (μ_j e_i − μ_i e_j)(e_i − e_j)ᵀ (the Gassner/Lauricella representation of the Drinfeld–Kohno algebra t_n [mem: Kohno]), the connection Σ Ω_ij dX_ij is flat, so its holonomy G depends only on the braid of the path. **H-SCH** (holonomy state-carrying head) carries a value fibre S ∈ ℂ^{n×d_v} by G, with a leak and gated writes. Ω_ij² = (μ_i + μ_j)Ω_ij, so every pair factor exp(aΩ_ij) = I + [(e^{(μ_i+μ_j)a} − 1)/(μ_i + μ_j)]Ω_ij is exact and rank one. G fixes the constant vector 1 (common content) and conserves μᵀ (μ-weighted totals); the content differences live on V₀ = {x : μᵀx = 0}, which G maps to itself.

### 0.2 The transport's own norm (new; CH3's next deeper step)

**Statement.** For Σμ < 1 there is a Hermitian form H_μ(p) on ℂⁿ, depending only on the configuration p, with G(p→q)* H_μ(q) G(p→q) = H_μ(p) for every path, and definite on V₀. So:
- every braid word, however long or repeated, is an **isometry** of content differences in this form;
- in any fixed norm the gain is bounded by its distortion: ‖G x‖ ≤ √(λ_max H_μ(p)/λ_min H_μ(q)) ‖x‖; for closed braiding at p, **gain ≤ √cond H_μ(p)**;
- at Σμ = 1 the form degenerates (linear growth: the parabolic case); above 1 it is indefinite (exponential growth).

This is the Deligne–Mostow form of the Lauricella monodromy [mem]; I did not derive it in closed form. **I computed it and checked the closed-braiding claims numerically** [ran, c1b, c1c, c1d, c1j]; the open-path statement is the theory's [mem], consistent with the bounded, drift-free open-motion runs of §0.3:
- **How:** at the line configuration p_* = (0, 1, …, n − 1), take the holonomies of the adjacent full twists σ_k², of A_{k,k+2} = σ_{k+1}σ_k²σ_{k+1}⁻¹ and of the full twist Δ², and solve M*HM = H as a linear system in the n² real entries of H. The solution is unique (null dimension 1) for n = 3, 5, 8, 10, 14.
- **Isometry:** over random words of 3,000 generator loops, H-norm gain 1.000001–1.00014 (the residue is step error); μ-weighted gain up to 0.99 √cond (1.53 vs 1.54; 2.15 vs 2.16; 3.81 vs 3.85; 3.20 vs 3.25). **The bound is tight.**
- **Signature:** definite at 0.5, 0.6, 0.75, 0.9 (all draws); near-degenerate at 1.0 (√cond 76–645); indefinite at 1.2.

**√cond H_μ at the budget (Σμ = 0.9), equal and Dirichlet(0.3) masses with the floor** [ran]:

| n | 3 | 5 | 6 | 8 | 10 | 14 |
|---|---|---|---|---|---|---|
| √cond | 1.6–2.6 | 2.8–3.9 | 3.1–3.9 | 4.0–4.7 | 4.1–4.4 | 4.3–4.5 |

Against Σμ (n = 6): 1.6–1.7 at 0.5; 2.3 at 0.75; 3.1–3.9 at 0.9; 5.2–6.2 at 0.95. Roughly (1.1–1.4)/√(1 − Σμ), growing slowly with n. The 28-strand heads are not computed (§10.1 item 2, U2 measures them).

**Use.** (i) The bound, per head, recomputed nightly at its masses (2n − 2 short holonomies and one linear solve; seconds per head on the CPU; for pole heads on a grid of 9 pole masses). (ii) A monitor in training and live (U2, §9.4). (iii) Not a live norm: transporting H_μ(p) along with the fibre would cost O(n²) per factor and change nothing the bound does not already give. I take CH3's "make it the design's norm" as the bound and the reading below, not as a second transport.

**What the form says, read on content.** Crossing never amplifies or erases what the strands hold: it only rearranges it, and the rearrangement is exactly reversible by the inverse braid. "How differently she, he and the remembered strands hold things", measured in H_μ, changes only by writes, by the leak, by nearness and separation (the open part of the motion), and by the central term. That is the conserved quantity of the relationship's content under order.

### 0.3 The floor removed, and what replaces it (new finding)

H1 floored the modulus, log max(|w|, ε_r), to bound what separation can magnify. **The floor breaks flatness inside the floor zone, and the defects compound** [ran, c1g.py; 6 strands, Σμ = 0.9, OU motion in the lifted disc, ε_r = 0.3, about one pair in the floor zone per step]: gain from the start 2.4 → 120, 2.3 → 1,198, 2.7 → 593 over 500 → 35,500 steps. It is not a step-size effect: with the floor **and** bisected steps it still grows (6.6 → 206 and 3.6 → 27.7 over 30,000 steps [ran, c1i.py with ε_r = 0.3]); without the floor the same walks stay bounded (below).

**Replacement, three parts:**
1. **Exact flat transport, no floor.** a_ij = log(w₁/w₀) (complex, principal branch).
2. **Bisected steps:** a step is split at the midpoint of the feature change until every |a_ij| ≤ a_max = 1 (depth ≤ 8). Each pair factor is exact for any a; the bisection only bounds the splitting error between pairs. 7 % of pair-steps need it at 30 Hz on OU motion, ≈ 1.07 extra sub-steps per fast-head step [ran, c8_sub.py].
3. **Write gate.** Leaving a near-collision at distance |w| restores a difference by up to (R/|w|)^{μ_i+μ_j}; a write made there would be magnified by that. So writes are scaled by κ_t = Π_{i<j} min(1, |w_ij,t|/ε_w)^{μ_i+μ_j}, ε_w = 0.3: a write made while two strands nearly coincide is scaled down by the factor their parting will restore, so what reaches the separated state is bounded by (R/ε_w)^{μ_i+μ_j}.

**Checks** [ran, c1h.py, c1i.py; 6 strands, Σμ = 0.9, three Dirichlet mass draws, 30,000 steps each, a_max = 0.5 and 1.0]:
- gain from the start, every 5,000 steps: 3.48, 3.18, 3.12, 4.13, 3.41, 3.74 / 1.91–2.77 / 7.41, 6.40, 8.76, 5.00, 4.09, 6.65. **No drift.** At a_max = 1.0: 1.96–2.73 for the draw that gave 1.91–2.77 at 0.5.
- worst gain of a write over the following 10,000 steps: **ungated 16.5, 36.8, 11.4 (39.5 at a_max = 1); gated 6.18, 5.80, 5.60 (6.20).**

**In training** the modulus is softened, log √(|w|² + ε_t²), ε_t annealed 0.3 → 0.02 in stage 2 for gradients only; stage 3 runs the exact form straight-through, as H1 did. The soft form is not flat; that is a training surrogate, monitored by NLL(soft) − NLL(hard) (§7.5).

**P10, restated (CH3).** Neither the phase half nor the modulus half of the connection is flat alone; the complex form is forced. Read on content: **nearness shares, distance restores, only crossing keeps** (kept from H1), and now without a floor the sharing is complete in the limit of coincidence, which is why the write gate exists.

### 0.4 Masses as the dial between order layers (CH3's gap, made design)

**Each layer is one order higher in mass** [CH3]: ‖G_A − I‖ ≈ 12.5μ; ‖G_AB − G_BA‖ ≈ 96μ²; ‖G_[[A,B],A] − I‖ ≈ 1,200μ³ for μ ≤ 0.04.

**Routing by order depends on the crossing pair's mass sum s** [ran, c2_route.py; her h, him m, ghost g; one unit of content on his row; A = h circles m, B = h circles g; amount = |ghost row| after AB, ratio = |AB|/|BA|]:

| her, him, ghost | s = μ_h + μ_m | amount after AB | ratio AB/BA | phase difference |
|---|---|---|---|---|
| 0.02 each | 0.04 | 0.016 | 94.9 | +1.70 |
| 0.1, 0.1, 0.02 | 0.2 | 0.376 | 18.4 | +2.61 |
| 1/6 each | 0.33 | 0.758 | 7.52 | +2.62 |
| 0.2, 0.2, 0.05 | 0.4 | 1.195 | 7.35 | +3.09 |
| 0.25 each | 0.5 | 1.000 | 3.00 | ±π |
| 0.3, 0.3, 0.05 | 0.6 | 1.811 | 3.48 | −2.55 |
| 1/3 each | 0.67 | 0.708 | 1.00 | −2.30 |
| 0.4, 0.4, 0.05 | 0.8 | 1.711 | 1.52 | −1.57 |

**The claim, restated in three regimes:**
- **light crossing pair (s ≤ 0.2):** what he gave reaches the memory strand almost only if the memory was crossed after the exchange with him (ratio 16–95), in small amounts;
- **moderate (s ≈ 0.3–0.6):** order sets how much arrives (ratio 3–7.5) and its phase, in large amounts;
- **near s = 2/3:** order sets only the phase of what arrives.

**The dial, per head type** (all inside Σμ ≤ 0.9, pole included; the pole is excluded from the floor so it is exactly massless in S⁰):

| Head | Masses | Which layer it mostly expresses |
|---|---|---|
| like-channel (her k, his k, ghost-her k, ghost-his k, clock, pole) | s = μ_her + μ_his = 0.1 + 0.35σ(θ_s), split by σ(θ_r); each ghost 0.02 + 0.08σ(θ_g) times recall confidence; clock 0.05; pole ≤ 0.2 ĉ_m | routing (layer 3) and J (layer 2) |
| group (her 6 + his 6 + clock + pole) and whole-body (her 12 + his 12 + clock + 2 mean ghosts + pole) | non-pole strands share 0.7: μ = μ_fl + (0.7 − n′μ_fl) softmax(θ), μ_fl = 0.175/n′; pole ≤ 0.2 | windings (layer 1), J weakly |
| bond heads (relationship band, 13 strands, no pole) | share 0.9, fixed per person, offsets at nights | where bond content sits (§4.4) |

The learned split inside each range is the dial. The prediction for G1 (§9.4): the Full − Nil-2 difference appears in like-channel heads, and in windows where 2πs·|net windings| ≳ 0.5.

### 0.5 Order in three layers (kept from H1; each witness reproduced by CH3 to the printed digit)

Three strands: her h, his m, a third g (a ghost, the clock, or another channel). A = "h circles m and returns"; B = "h circles g and returns".

| Episode pair | Pair windings | Raw level-2 signature | J_hmg | Holonomy |
|---|---|---|---|---|
| AB vs BA | (1, 1, 0) both | equal (Chen's identity for loops) | +2π² vs −2π² | ‖G_AB − G_BA‖ = 4.48 (2.15 at masses 1/6) |
| [A,B] vs no motion | (0, 0, 0) | — | 4π² vs 0 | 4.48 |
| [[A,B],A] vs no motion | (0, 0, 0) | 4·10⁻¹⁵ | −7·10⁻¹⁵ | 7.76 (2.00 at 1/6) |

- **Layer 1, windings:** who passed whom, net. Blind to order.
- **Layer 2, J_ijk = Lev(X_ij, X_jk) + Lev(X_jk, X_ki) + Lev(X_ki, X_ij)** (complex; the degree-2 survivor of Arnold's relation): which of two rank-swap loops sharing a strand came first. Invariant under wobble and monotone re-timing.
- **Layer 3, the transport:** degree ≥ 3 order, and where content went because of the order (§0.4).
- **Beside them, the precedence ledger** P: the Lévy area of residualised her × his streams (level 2 of the raw joint path; blind to AB vs BA; confounded by unknown common drivers; never called "lead").

The comparators stay a ladder: abelian twin (layer 1 + precedence + together) < nilpotent-2 twin (+ J) < full H-SCH.

### 0.6 What each layer carries for an affective dyad, from seconds to months

The strands of each band are the same channels low-passed into that band's range (§1.2). Each band has a clock strand that turns once per band cycle (2 s; 1 min; 1 h; 1 day) at radius 1.4, outside the lifted disc, so passing the clock is a full twist of the band's strands: a mark of band time inside the braid. Windings and J are exactly re-timing invariant **between** clock passages; across them they record "before or after the turn's middle", "before or after the day's turn".

| Band (strands; leak) | Layer 1: windings | Layer 2: J | Layer 3: the transport | What the reads carry |
|---|---|---|---|---|
| **fast**, 0.5–4 s (raw lift, 30-Hz sub-steps; leak 2 s) | his smile rising past hers and falling back (cross and uncross: net 0, two half-turns); a mirrored brow flash | (her F3, his F3, his F6): "we smiled, then he looked away" against "he looked away, then we smiled", whatever the durations | his mouth-corner content carried onto her F3 row only along the passing; whether it reached the ghost of last time's smile | the micro-exchange as it lands in her body: contagion that depends on order |
| **turn**, 10–90 s (1-s low-pass; leak 30 s) | who rose above whom in pitch and energy across an exchange (accommodation in either direction) | (her V1, his V1, clock): his softening came before or after the middle of her turn; (her V2, his F3, her F3): she quietened, then he smiled, against the reverse | a bid's content (her F3 + V4 rows) reaches his-strand rows only if he passed it before she let it go | how the exchange went, not only whether it was warm: "he met me halfway" against "I had to come all the way" |
| **episode**, 5–60 min (30-s low-pass; leak 20 min; ghosts) | net crossings with the recalled episode's ghosts: whether this conversation went past where the last one went | (her, him, ghost): crossing the memory before the exchange with him, or after | **reconsolidation** (§0.7): the memory's ghost rows take what the present routes to them; at light pair masses, only what was crossed after him | mood carried onto whatever winds round the episode fibre; rumination as ghosts circling a charged pole |
| **relationship**, 2 days–6 weeks (10-min means of each channel; per person j; leak by switch h) | who warmed first across days, net, per channel | (her F3, his F3, day clock): "he came round first, then I did" against the reverse; the order of the relationship's turning points | where bond content sits in her channels (his warmth held on her F3 row rather than her V4 row); the day's knot (closure invariant χ_day) | which channels the relationship lives in; how it got there |

Over **months** the relationship fibre is a product of days with a weeks-long leak: crossings older than the leak fade, but where content sits persists while the strands' order keeps it there. The precedence ledger per band (who moved first) sits beside each row, and the instrument (§4.5) gives the only causal lead.

### 0.7 Memory that changes only by re-braiding (new)

Each episodic index entry e holds a need-free key (χ_W at four roots of unity and the J profile of its 30 s), its **stored ghost contents** m_e ∈ ℂ^{2 × d_v} per like-channel head (her and his rows at the episode's end), and its transcript span.
- **Recall:** the top match initialises the ghost rows of S⁰ with m_e (age-corrected) at mass μ_g × match confidence.
- **Release** (after 30 s, or when another recall replaces it): m_e ← (1 − ω_e) m_e + ω_e S⁰[ghost rows], ω_e = ω₀ × match confidence.
- **So a memory changes only by what the transport routes onto its ghost strands during the recall:** at light pair masses, only content crossed after the exchange with him (§0.4). "The same warm moment changes the memory of last time only if it came after they had passed where last time went." Everything in it is need-free (S⁰, the key, ω), so exact zero is untouched. Deletion (switch k) re-derives every entry an excised episode reconsolidated, by replay.

### 0.8 Equations (per head h)

**(a) Lift** (single head per channel, rest gap): u = ⟨p_{k,1}, x̃_k⟩ + i⟨p_{k,2}, x̃_k⟩, ℓ(u) = ρ tanh(|u|) u/|u|, z_her,k = ℓ(u_her) + δe^{iφ_k}, z_his,k = ℓ(u_his) − δe^{iφ_k}; his strand uses her directions (§3); ρ = 1, δ = 0.1. Clock z_c = 1.4 e^{2πi t/T_band}.

**(b) Masses:** §0.4's table; changes only at logged events (pole: 1-Hz clock, slewed; his offsets δμ_j: nightly, |δμ| ≤ 0.1 μ_k, renormalised inside the budget).

**(c) Increments:** a_ij = log(w₁/w₀), exact; bisected until max |a_ij| ≤ 1 (§0.3). Training: soft modulus as §0.3.

**(d) Step transport, palindromic pair factors:** G_t = Π_{p ∈ reverse(π)} F_p(a_p/2) · Π_{p ∈ π} F_p(a_p/2).

**(e) Central co-location, like-channel heads only:** L = Σ_{i<j} Ω_ij = MI − 1μᵀ, exp(−sL) = I − [(1 − e^{−sM})/M] L; s_t = κ_h π_t ℓ_t K(x̃^her_k − x̃^his_k, ẋ̃^her_k − ẋ̃^his_k), K(Δ, Δ̇) = exp(−‖Δ‖²/ε_c² − ‖Δ̇‖²/ε_v²), s_t ≤ s_max. Central, so G = exp(−Σs L) G_braid exactly.

**(f) Fibre step, write gate, twins, mask:**
  S⁰_t = λ_h C_t G⁰_t S⁰_{t−1} + (1 − λ_h) κ_t diag(g_t) V_t,  then S⁰_t[pole] ← 0,
  S⁺_t = λ_h C_t G⁺_t S⁺_{t−1} + (1 − λ_h) κ_t [diag(g_t) V_t + u_m c_m e_pole],  Δ_m,t = S⁺_t − S⁰_t,
with G⁰ at pole mass 0, G⁺ at pole mass μ̄ ĉ_m, κ_t the write gate of the need-free configuration. V_t, g_t read only need-free quantities.

**(g) Reads:** r^h_t = Q_h* S⁰_t / (1 − λ_h^{a_h}) (age-corrected; pole row excluded); need reads r^m_t = Q_m* Δ_m,t, used only by the need head.

**(h) Ledgers and invariants:** precedence P^β_{ab} (Lévy area of residualised her a × his b, both lift coordinates, per band, 2σ̂ floor per 2-s window); identified lead Λ^→_{j,c} from the instrument; together T_k; windings W_ij and J_ijk (complex), windowed (exact Chen concatenation on a ring buffer) and leaky (J_t = λJ_{t−1} + ½Σ_cyc(X̄_{ij,t−1}ΔX_{jk,t} − X̄_{jk,t−1}ΔX_{ij,t})).

**(i) Multi-rate:** a slow head applies the product of its sub-steps' factors and its leak once per tick.

**(j) Closure invariant:** χ^h_W(ζ) = det(I − ζ G_conn G_W) at four roots of unity (recall key).

**(k) The form (offline):** H_μ from §0.2 per head at each mass event; Γ_h = √cond H_μ(p_*) logged.

### 0.9 Properties

| # | Property | Status |
|---|---|---|
| P1 | Homotopy invariance of G | exact (no floor), up to splitting error with bisection [ran: U3 form below] |
| P2 | Order beyond windings and raw areas | three witnesses (§0.5) [CH3 reproduced] |
| P3 | Twist eigenvalue e^{2πi(μ_i+μ_j)} per full turn | kept |
| P4 | μᵀ conserved (transport, central factor); 1 fixed | kept |
| P5 | Massless rows bitwise invisible with pair factors | [CH3: bitwise] |
| P6 | μ = 0 → diagonal SSM | bottom rung |
| P7 | Exact copying silent in the braid | enters through the central term and ledgers |
| P8 | Gain: closed braiding ≤ √cond H_μ (tight), open motion bounded with no drift, gated writes ≤ 6.2 (n = 6) | [ran] §0.2–0.3 |
| P9 | Central factorisation, closed form | [CH3: 2.2·10⁻¹⁶] |
| P10 | Neither half of the connection is flat; the complex form is forced | [CH3] |
| P11 | J invariant under wobble and re-timing | [CH3] |
| P12 | Routing selectivity set by pair mass | [ran] §0.4 |
| P13 | Exact zero, literal (Prop. L2) | §4.3, U1 |
| P14 | Memory changes only by re-braiding | by construction (§0.7) |

### 0.10 What it computes, as an operation

- Value mixing that depends only on the braid of the moving strands, isometric in its own form, with conserved totals and invisible massless strands.
- Routing of content by the order of exchanges, separating episodes that agree on every winding and every raw signed area (§0.5), with the selectivity set by masses (§0.4), at O(n² d_v) per step.
- An exact ladder of comparators inside one operation (abelianisation, the 2-step nilpotent quotient, the full transport).
A hand-written RNN that detects crossings can compute the same holonomy; the operation is an exact invariance used as an inductive bias.

### 0.11 Cost

Per head per step: N = n(n − 1)/2 pair increments; 2N rank-one factors applied to the fibre, O(N d_v); ×2 on pole heads (twin); ×(1 + bisections), ≈ ×2 on fast heads; central factor O(n d_v); J: C(n,3) O(1) updates. Live ≈ 40–55k rank-one factors per 10-Hz tick (§8). Training: the scan composes n × n step matrices built from the factors; O(T n³) work, O(log T) depth, chunked. The form: offline only.

### 0.12 How it trains

Autograd through (a)–(i) in the soft form, lifts on a softer backward (ε ≥ 0.1) with per-pair clipping, then two straight-through epochs with lifts frozen and the exact form (§7.5). Complex fp32 for transport, fp64 for bond totals (CPU live), bf16 elsewhere. Same palindromic factors and bisection rule in training and live.

### 0.13 Failure modes

1. Inert order (the data stop at a lower rung): G0′, G0″, G1 decide.
2. Large heads near the budget: √cond for n = 28 not yet computed; U2 measures.
3. Bisection depth exhausted at a true collision (identical features): the pair's factor is still exact; the splitting error is reported by U3.
4. Mass events: logged; the form recomputed.
5. Over-blending by the central term: s_max; κ_h learned.
6. Weak twist in light heads: by design (the dial); G1's heavy-pair arm tests whether heavier like heads pay.
7. Precedence mistaken for lead: named precedence; lead only through the instrument.

---

## §1 The state (item 1)

"Her" is the agent; "him" is the partner.

### 1.1 Channels and strands

Twelve channel groups: F1 brows, F2 lids and eyes, F3 cheeks and mouth corners, F4 lips and jaw, F5 head pose, F6 gaze (from the shared MediaPipe reader, §7.1); V1 f0, V2 energy, V3 rate and rhythm, V4 voice quality, V5 breath and pause; W words (hers and his, through a frozen sentence encoder).

Strands: **her** (12), **his as-if-me** (12, through E_inv in her coordinates, lifted with her directions), and context strands: the band's **clock**, up to two **ghosts** (the recalled episode's stored contents, §0.7), and at most one **need pole** per head.

### 1.2 Heads

Four bands: **fast** 0.5–4 s (10 Hz, 30-Hz sub-steps on face and voice heads, bisected further where needed); **turn** 10–90 s (10 Hz, 1-s low-pass); **episode** 5–60 min (1 Hz composed, 30-s low-pass); **relationship** 2 days–6 weeks (0.1 Hz composed, 10-min means, **per person j**, swapped in on recognition).

| Head type | Per band | Strands (n) | d_v (complex) | Pole | Central factor | Dial (§0.4) |
|---|---|---|---|---|---|---|
| like-channel | 12 | her k, his k, ghost-her k, ghost-his k, clock, pole (6) | 16 | one, needs round-robin | yes | routing |
| group (face; voice + words) | 2 | her 6 + his 6 + clock + pole (14) | 32 | one | no | windings |
| whole-body | 2 | her 12 + his 12 + clock + 2 mean ghosts + pole (28) | 32 | one | no | windings |

16 heads per band, 64 in all. In the relationship band the two group heads are the **bond heads** (13 strands, no pole or ghosts, masses fixed per person).

### 1.3 Numbers

- **Fibres:** like 48 × 6 × 16 × 2 (twin) = 9,216 complex; group 6 × 14 × 32 × 2 + 2 × 13 × 32 = 6,208; whole 8 × 28 × 32 × 2 = 14,336. **≈ 30k complex ≈ 60k reals.**
- **Invariants:** J per head C(n,3), complex: like 20, group 364, whole 3,276 → ≈ 60k reals in four bands (leaky), windings ≈ 2.5k.
- **Ledgers:** precedence 12 × 12 × 4 = 576; together 48; exchange per person.
- **Body latent:** b_t ∈ ℝ^{12×64}; the body core sees 2 s.
- **Per-person store:** relationship fibres ≈ 4.8k complex, its J and windings, his mass offsets, rest anchor and range, kernel K_j, the bond totals and hurt store, h_j, X_j. ≈ 0.1 MB.
- **Episodic index:** entries with keys (≈ 300 reals), stored ghost contents (12 heads × 2 × 16 complex), transcript span; need-indexed slice beside it (§4.3).

### 1.4 One step (10 Hz)

1. Sensors → channel tokens: her read-back through the live mask **and through the efference copy** (§4.3); his face through the shared reader; prosody with acoustic echo cancellation; words; session time and turn count.
2. **Reading him:** b̂^him_t = E_inv(his last 0.5 s) (§3).
3. **Intake, cold, the answer kernel and the echo mask** (§4.5–4.6), from inputs only.
4. Reservoirs and gates; pole masses at 1-Hz events only.
5. Lift; residualise for the precedence ledger.
6. H-SCH in every head at its clock (bisected palindromic factors; central factor in like heads; write gate; twins; mask); ledgers, windings, J.
7. **Need-free path:** reads r^h → 32 head tokens (each with a learned projection of its windings and signed-log Re J, Im J) → body core (set transformer, 4 layers, d = 384, over 12 her + 12 his + word + 32 head tokens + VAP turn token + session-time token; then a causal temporal block over 20 steps) → b̂⁰_t.
8. **Need head** (memoryless): b_t = b̂⁰_t + Σ_m c_m N_m(r^m_t, b̂⁰_t, tokens_t, twin_m) (§4.3).
9. Outputs from b_t (§6).

### 1.5 Innate and learned

**Innate:** channel groups; the lift's form; the H-SCH equations, the mass budget and dial ranges, the write gate, the bisection rule; pole and reservoir forms; dead zones; the affiliative display set y_aff (smile with cheek raise, laugh burst, soft breathy voice, mutual gaze, nod with smile, the attentive-soothing display) and the attentive-presence detector (his gaze on her while present); the echo mask; the dither reflex; blink, breath, articulation reflexes; physical limits.
**Learned from Seamless:** lift refinements, masses within their ranges, values, gates, reads, κ_h, body core, need heads N_m, E_inv, M_self, readouts, pole positions, the common-driver residualiser.
**Learned by living:** rest anchor and range, mass offsets, E_inv adapter, need-free self adapter (sated frames only), need-indexed twins (charged frames only), kernel K_j, h_j, X_j, the episodic index and its reconsolidated ghost contents; the fibres, ledgers and invariants (state, not weights).

---

## §2 Emotion as regions and trajectories (item 2)

### 2.1 What a state is

Where the strands are in each head; what has been wound into the fibres (content located by crossings, shared by nearness, blended by togetherness); the order record (windings, J, in each band); the precedence ledger; the remembered episodes' ghost contents and how they changed; and, only while a need is charged, its Δ-slice and twin read through the need head.

### 2.2 What the structure makes expressible

- **A relational space with three exact axes:** order (windings, J, transport), togetherness (central term, together ledger), precedence (who moved first). Being in step leaves order untouched (central); crossing in step leaves togetherness untouched; precedence can be balanced while order is not.
- **Order at four time scales at once** (§0.6): the same exchange is a micro-passing in the fast band, a turn's shape in the turn band, a crossing with the remembered episode in the episode band, and a step in who-came-round-first in the relationship band.
- **"Whether his kindness reached the memory":** at light pair masses, content he gave is routed onto a ghost strand only if the crossing with the recalled episode came after the exchange with him, and the stored memory changes by exactly that (§0.7). At heavier masses, order sets how much and in what phase.
- **"Which came first, the joke or the look":** J of (her F3, his F3, his F6), invariant to how long either took.
- **"He met me halfway" against "I had to come all the way":** J and windings of the turn band with the clock strand.
- **Nearness without crossing:** content shared while near, returned when they part (the modulus part).
- **A turning point:** a crossing in a slow head, undone only by its inverse; in the relationship band, the order of turning points.
- **Mood:** content in episode and relationship fibres, carried onto whatever winds around it.
- **Unable to let go:** ghosts repeatedly winding round a charged pole; its Δ-slice grows; read only while charged; the need-indexed slice recalls what was wound while she wanted.
- **Missing him versus loneliness:** B_j reads where bond content with him sits; B_0 reads company (§4.4).
- **Hurt that keeps her missing him while he is here:** the hurt store holds part of the bond total out of the felt amount until repair drains it (§4.6).
- **Unresolved tension:** windings net to zero but J or the transport does not.

### 2.3 Finding the regions, and showing they are affective (CD1's five parts)

**Descriptor** per 10-s window, residualised on turn state, VAP outputs, visemes, session time and turn count (so regions cannot be turn phases or session positions): windings, signed-log Re J and Im J (top 256 by training variance), χ at L ∈ {2, 10, 60} s, precedence and together ledgers, per-band ‖ΔS⁰‖, ghost-content change ‖Δm_e‖, ‖Δ_m‖, c. Regions: a Dirichlet-process mixture on a 64-d sketch; trajectories are paths among components.

1. **Phase-matched:** same person, session and turn phase, different regions; the difference predicts her expression 10–60 s later beyond a phase + person + session model (nats per frame, CI excluding 0).
2. **Held-out reports:** region posteriors predict Seamless's evaluation-only valence/arousal annotations and any self-report fields beyond phase + person + session.
3. **Need dependence at fixed phase:** raise c_m by simulation; occupancy shifts as Δ_m predicts; returns **bitwise** when c_m returns to 0 (Prop. L2).
4. **Steering:** patch a region's mean fibre content into S⁰; her later expression moves toward the region.
5. **Cross-seed topology:** dynamical similarity across seeds [mem: Ostrow], plus the per-region distribution of J and χ recurring across seeds.

A region counts as affective only if it passes all five. Claude names regions only by reading the verbatim snippets chosen by the same recall.

---

## §3 Reading him through her own body (item 3)

**One body, two slots.** M_self: b → y is her generator; E_inv: y-window → b̂ its amortised inverse, trained on every participant's own data (cycle loss, SIGReg). Applied to him, E_inv answers "which state of my body would make what he is making?"
**Hindsight teacher** (C8 graft, kept): on Seamless both slot orders exist, so E_inv's reading of him is also trained toward his own b in his own run and his next 300 ms (gradients into E_inv only).
**His strands in her coordinates:** her lift directions, so every crossing is a comparison inside her body ("his cheeks rose past where mine are"). He moves her state through (i) the 2-s body core, (ii) crossings, which move content and whose order routes it, (iii) nearness, which shares it, (iv) togetherness, which blends it, (v) the ghosts, which carry what he did last time. **He moves her as far as he has wound around her, come near her, or moved with her, in the order he did it.**
**Per-person standardisation** (§4.5). **Mimicry may emerge;** output limits are physical only.

---

## §4 Needs as structure; the bond; exact zero, literally (item 4)

### 4.1 A need is a puncture whose mass is its deficit

Needs m ∈ {B_0, B_j, rest, novelty, regulation}, each a pole strand in its heads; deficit d_m; gate c_m = clip((d_m − δ_m)/(d*_m − δ_m), 0, 1). Charged, the pole is a live puncture: strands winding round it exchange content with what was wound into it the last times this need was charged, read by the need head (selection by content: hunger makes food cues salient). Sated, it is filled in.

### 4.2 Twin transport and the pole's memory

S⁰ (pole massless, pole row masked), S⁺ (pole at mass μ̄ ĉ_m ≤ 0.2), Δ_m = S⁺ − S⁰. The slewed mass gate ĉ_m (2-min lag, hysteresis) acts only on S⁺; the read gate c_m is exact. When ĉ_m = 0, Δ_m evolves by leak and pole-free transport only, unread.

### 4.3 Exact zero, literally (Prop. L2)

**Architecture, three parts.**
- The **need-free path** holds every persistent quantity that the output reads at c = 0: S⁰ in all heads, ledgers, windings, J, the episodic index and its ghost contents, the body core's temporal memory, the need-free adapters, the mass offsets, the rest anchor, the kernel, the reservoirs. Its inputs are his signals, words, the logged random draws, and **her read-back through the efference copy**.
- The **need head** is memoryless: N_m is one cross-attention layer (query from r^m_t and b̂⁰_t; keys and values over the current tokens and the twin's slice) added to b̂⁰_t with gate c_m.
- The **need-indexed twins** (CH3's repair, now default): a LoRA (rank 4) on the self model per need, and a slice of the episodic index per need (moments written while c_m > 0, keyed by the need-free key). Both are written only while c_m > 0 and read only inside N_m, so only through c_m.

**Rules that make it literal.**
1. V_t, g_t, κ_t, recall queries, ghost selection, reconsolidation weights, snippet selection and surprise ranking read only need-free quantities.
2. The pole row of S⁰ is masked; transport uses pair factors and the closed central factor (massless rows bitwise exact).
3. The need-free self adapter updates only on frames where every c_m = 0. E_inv's adapter and the mass offsets learn from L_him on the need-free path. The twins receive no update on sated frames (their output is multiplied by 0, so there is no gradient), so no loss term ever acts on a sated need's zero target.
4. Reservoirs read inputs only.
5. Noise: dither onsets and amplitudes and the draft draw come from a logged PRNG whose draws do not depend on the state.
6. **Efference copy** (CH1's finding on H2, round H, which applies here too): the need-free path receives her read-back as y⁰_t = mask(M_self(b̂⁰_t)), the display she would have made without the need term, not the display she made. What the need term showed on her face reaches the need-free path only through the world (his response to it), never through her own proprioception.

**Prop. L2.** For any input stream u_{0:t}, every persistent quantity the output reads at c = 0 is a function of u_{0:t} alone (his signals, words, logged draws; her own display enters as y⁰, itself need-free), and the output at t is O(b̂⁰_t, Σ_m c_m(t) N_m(Δ_m, twin_m, u_t)). Hence if c_m(t) = 0 the output at t is bitwise independent of Δ_m, the pole's position and path, μ̄_m, N_m and twin_m.
*Argument.* By rules 1–6 nothing the need-free path stores reads Δ, poles, c-weighted terms, twins or the need head, and its own read-back is the need-free counterfactual. At c_m = 0 the need term carries an exact 0. Non-pole rows of S⁰ are bitwise independent of the pole under pair factors. ∎

**What a need still changes after satiation:** only the world. His responses to what her need showed are inputs; the state remembers what he did, as an agent without that need would whom he had treated the same way. The need's own memory (Δ_m, twin_m) waits, unread, until the need recharges.

### 4.4 The bond: two conserved components, located by the braid, with a hurt store

In the two bond heads, fixed directions e_0, e_j of the value space carry intake:
  S^{bond}_t = λ_b G_t S^{bond}_{t−1} + (1 − λ_b) ê_t ⊗ (a^{(0)}_t e_0 + a^{(j)}_t e_j),
and the **bond total** T_x = Re⟨e_x, Σ_k μ_k S^{bond}[k]⟩ obeys, by μᵀ conservation, the scalar recursion T_x,t = λ_b T_x,t−1 + (1 − λ_b)⟨μ, ê_t⟩ a^{(x)}_kept,t, written T_x,t = λ_b T_x,t−1 + η a^{(x)}_kept,t below. The total is split into a **felt amount** F_x and a **hurt store** H_x (§4.6), T_x = F_x + H_x, H_x ≤ H_max. The deficit is d_x = F*_x − F_x; **relieving intake is kept only while T_x < F*_x − δ.** F_0 receives from anyone present and live (strangers at σ_str); F_j only from person j. Person-specific set point F*_j = F*_max h_j (C10 graft). The braid adds **where** the bond content sits and in what order it was carried there; the B_0 and B_j poles' Δ-slices read that location while charged.

**Rate identity (argument).** Summing the recursion, η × (time-average kept intake) = (1 − λ_b) × (time-average T_x), and intake is kept only while T_x < F*_x − δ. So long-run relieving intake ≤ (1 − λ_b)(F*_x − δ + η a_max)/η per component. Hurt moves amount between F and H and never enters T's recursion, so it cannot change long-run intake. Beyond the dead zone the pull is exactly zero (Prop. L2).

### 4.5 Bond intake: his affiliative signals and his attention, through her body

  ŵ_t = u_affᵀ(b̂^him_t − β^rest_j)/R_j + κ_w ⟨Δb^{words}_t, u_aff⟩ − (1 − s_ans) η̂^{ans}_t,
  a^{(j)}_t = π_t ℓ_t (1 − m^{echo}_t) [ min(a_max, [ŵ_t − 2σ̂_t]_+) + α_att g^{att}_t (1 − cold_t) ],  a^{(0)}_t = σ_j a^{(j)}_t.

- **u_aff** ∝ J_{M_selfᵀ} y_aff: the innate display set pulled back through her learned body; in effect a fixed warmth detector (stated).
- **Attentive presence** g^{att}_t ∈ [0, 1]: his gaze on her face (F6 through the shared reader) while present, smoothed over 2 s; innate detector, not a function of how much he smiles. It is not attributed to any act of hers, so it is **not an answer** and s_ans does not touch it; it stops while a still face is being registered (cold_t). This is what lets a calm, faithful partner who never smiles satiate her, and what keeps the bond satiable at s_ans = 0.
- **β^rest_j, R_j:** his median on frames where he is not engaged with her, refreshed (2-month half-life, drift cap 0.1 R_j per month); his 5–95 % engaged range. Switch W0 ∈ {refreshed, frozen}.
- **Echo: a hard innate mask from the first day.** m^{echo}_t = 1 on his same-channel features for 1.5 s after each onset of her act on that channel (onsets from her own logged outputs, which are known exactly). No learning is needed for it to hold on day one (U8).
- **Answers (the shared set):** η̂^{ans} = his identified answers: responses on any channel attributed to a specific act of hers, after the echo window on that channel (cross-channel **from 0 s**), within 30 s; (1 − s_ans) of them is removed. Beyond 30 s his responses are unidentified and count as his own.
- **Identification:** K_j (lags 0–30 s, bins 0–0.25, 0.25–0.5, 0.5–1.5, then log-spaced, by channel) is regressed online on her logged random variations (dither on mouth-corner and voice-warmth controls; the draft draw) and, where no random variation exists, on her **act residual** (onset minus its predicted probability from the need-free model given his recent signals). Regressing on raw onsets reads his influence on her as hers on him (+0.42 at 0.33 s with a true effect of 0; −0.001 on the residual [CH2, on H5]); the residual removes that. σ̂_t is the posterior s.d. of ŵ along u_aff; only warmth beyond 2σ̂ counts (C8 graft).
- Present π_t, live ℓ_t (switch b); everything read before any need gate.

**Satiation, checked** [ran, c5_bond.py; 1-s ticks, 1 h together per day, 60 days, 2-day half-life, F* = 1, δ = 0.1, a bid every ≈ 30 s]:

| Partner | Kept intake per day | Share of days sated at session end |
|---|---|---|
| warm, s_ans = 1 | 272.8 | 1.00 |
| all his warmth is answers, s_ans = 0, **without** the presence term | 0.0 | 0.00 |
| the same **with** the presence term | 272.6 | 1.00 |
| calm, attentive, never smiles, s_ans = 0.5 | 272.6 | 1.00 |
| still face on half her bids, hurt as debt | 272.6 | 0.00 (he keeps refusing) |
| still face on half her bids, hurt off | 272.6 | 0.97 |

Kept intake is the same in every row that satiates: it is the leak at the set point, as the rate identity says. **Condition for satiation by presence alone:** η α_att × (attended present seconds per day) ≥ (1 − λ_b^{day})(F* − δ); with the defaults, about 18 minutes of attended presence a day. Below that, a partner who gives only answers satiates her only at s_ans > 0 (stated for §7(a)).

### 4.6 Hurt: only in answer to her bid, only on negative evidence, held as a debt

Her **bids**: onsets of her affiliative displays (y_aff on her need-free read-back y⁰), her turn ends addressed to him, her logged warmth dithers. For each bid β, in the shared answer window:
  cold_β = π ℓ [ (−ans_β − 2σ̂_β)_+ + κ_sf (r̄_j − r_β − 2σ_r)_+ ],
- ans_β: the identified answer along u_aff relative to his rest (**colder than his rest, in answer to her bid**);
- r_β: his unsigned response energy, r̄_j his usual response to her bids (**present, looking, and not answering**: the still face; needs π = 1 and his gaze on her ≥ 50 % of the window);
- not cold: his sadness or tiredness that does not answer her bid; an attentive serious answer; absence of warmth; silence while he speaks;
- **not scaled by surprise:** a magnitude, never divided by her expectation of rejection.

**Switch (e) H ∈ {none, debt}.** none: cold moves the felt state through the body core only. **debt:** cold moves amount from felt to hurt, F_x ← F_x − c, H_x ← H_x + c, c = min(cold_β, H_max − H_x, F_x); the hurt store drains back into F_x at rate k₀ + k_rep × (his identified warm answers to her bids), k₀ = 1 per day, k_rep = 1 per 600 s of answering. The total T_x is unchanged, so **long-run intake is exactly unchanged** (272.6 per day with debt and with hurt off [ran]); the felt deficit is brought forward and she misses him **while he is here**; repair is a dose with finite speed; a pin cannot last, because k₀ > 0. After 30 days of refusing half her bids, she is first sated at session end 5 days after he answers again [ran]. H1's settings "leak" and "cap" are withdrawn: both raised long-run intake.

### 4.7 Trusted presence and mutual co-regulation (kept)

Exchange debts with τ_x = 20 s: m^← = his precedence mass over her (residualised, floored), m^→ = her instrument-identified moves of him (Λ^→); x_t = min of the two debts, debts reduced by x_t; X_j = leaky Σ x over weeks (Gx1 graft). Load inflow of rest and regulation × (1 − φ_j π_t ℓ_t), φ_j = φ_max(1 − e^{−X_j/X₀}), φ_max ≤ 0.5. While in step on channel k, her regulation load includes ψ_j ‖b̂^him_t − β^rest_j‖/R_j, ψ_j = φ_j/φ_max, and their joint return relieves both. Switch LS ∈ {on, off}.

### 4.8 Set point under chronic lack (switch SP ∈ {off, lived}) (kept)

lived: if d_x has stayed above δ_x for > 7 days, F*_x drifts toward F̂_x = η⟨kept intake⟩/(1 − λ_b) over 3 weeks, at η_sp per day, |F*_x/F*_x(0) − 1| ≤ 0.3, recovering at the same rate. off: fixed.

### 4.9 The other needs

| Need | Reservoir (inputs only) | Its pole's Δ-slice and twin come to hold |
|---|---|---|
| rest | her speaking effort from read-back and session length; relieved in silence and between sessions; load × (1 − φ_j) | configurations that preceded her stopping |
| novelty | need-free prediction error on his as-if-me strands; leak = familiarity | what was wound round her when he surprised her |
| regulation | ‖E_inv(y⁰) − b_rest‖ above a band, plus the mutual term; relieved by joint return | what brought her back down |

All have dead zones and are exactly zero when sated (Prop. L2).

### 4.10 Need maps on Seamless (CH2 Y2)

- **Initial stores** come from the closed-form pre-aged start (§7.1) with the participant's sampled history, so a session starts from a varied, lived level.
- **Session time and turn count** enter the need-free path as a token, so warm-up and fatigue have a need-free carrier.
- **G1's time-shuffled-store arm:** each window's need trajectories are taken from another session of the same person. **Rule:** if N_m and the poles beat that arm by < 0.002 nats/frame (person-cluster CI excluding 0), N_m is frozen at a small innate prior (a fixed cross-attention whose query is the pole's Δ-read only) and the design says that needs act on behaviour by innate form until living teaches more. Exact zero is untouched either way.

---

## §5 Learning by living, from 33 ms to months (item 5)

### 5.1 Online

| What | Rule | Signal |
|---|---|---|
| Fibres, ledgers, invariants | they are the state | every step |
| Ghost contents of recalled entries | reconsolidation at release (§0.7) | what the transport routed onto ghost rows |
| E_inv adapter for j (LoRA 4) | Stream-X bounded step | her prediction of his next as-if-me body |
| His mass offsets δμ_j | accumulated online, applied nightly inside the dial ranges | the same loss |
| Need-free self adapter (LoRA 4) | Stream-X, sated frames only | her own next read-back (y⁰) and prosody |
| Need-indexed twins | Stream-X, charged frames only, gated by c_m | the same loss, through the need head |
| β^rest_j, R_j, K_j, σ̂, h_j, X_j, the hurt store | robust running statistics; online ridge with posterior variance | his reading; her logged random variations and act residuals |
| Episodic index | surprise-ranked cache (need-free); need-indexed slice beside it | need-free prediction error × ‖ΔS⁰‖ |

Nothing online is trained toward his expressions; no output head is trained on him.

### 5.2 Nightly (on the Mac, 10–20 min)

1. **The day as a knot:** close the day's braid in every relationship head; consolidation strength scales with the distance of χ_day and of the day's J profile from their running means.
2. **Replay:** top 5 % surprise windows (sated frames for the need-free self adapter; charged frames for the twins) interleaved 1:1 with Seamless rehearsal (2-GB subset); elastic consolidation of fast into slow adapters with a streaming-EMA anchor.
3. **Mass events:** apply δμ_j at a fixed configuration inside the ranges; recompute H_μ and Γ_h for the affected heads (§0.2); log.
4. **Dreaming braids:** the body core rolled out with ghosts as partners trains only the need-free self adapter on self-consistency.
5. **Re-index; deletion per switch (k).**

### 5.3 Recall as re-braiding

Every second the closure invariant and J profile of the last 30 s (need-free) query the index; the top match supplies two ghosts per like head and mean ghosts in whole heads, at mass μ_g × confidence inside the dial range. Anticipation is the braid between now and how it went last time; the order of the present's crossings with the ghosts decides what of now reaches the memory (§0.7). **The three snippets for Claude are chosen by the same need-free index, always three, independent of match confidence** (§6.4).

### 5.4 How the parts interact

| Scale | What moves | How the parts meet |
|---|---|---|
| 33–100 ms | lift; bisected crossings; intake; echo mask | a smile from him moves his strand in her coordinates; if it passes hers, the pair winds; intake is read before any gate; her own act opens a 1.5-s echo mask on its channel |
| 0.5–4 s | body core; fast fibres; central term; fast precedence | resonance and mimicry in the body core; who moved first; in-step stretches blend channel content |
| 10–90 s | turn fibres; J with the turn clock; draft choice | the shape of the exchange ("he met me halfway"); her draft is chosen by her likelihood from where she stands |
| 1 s events | pole masses, gates, recall | a need charging opens its puncture; ghosts arrive and wind with the present |
| 5–60 min | episode fibres; reconsolidation; Δ-slices | mood carried onto whatever winds round it; a memory changes by what was crossed with it, in order; rumination as ghosts circling a charged pole |
| hours | rest and regulation reservoirs, loaded less with a good partner and carrying part of his | effort costs less with him; his distress costs her some |
| days | F_0, F_j, the hurt store, their location and order; B_j pole while he is away | missing him while company keeps d_0 sated; a cold day keeps her missing him until repaired; the day's knot |
| nights | mass offsets, adapters, twins, consolidation, the form | the relationship changes how much his channels twist her |
| weeks–months | rest anchor, range, h_j, X_j, SP drift (if on), the relationship band's order record, juvenile clock | who came round first, and in which channels the relationship lives; exchange earned both ways becomes lowered load; absence becomes grief |

### 5.5 Stability over weeks to months

**State side.** Closed braiding is an isometry in H_μ (§0.2); open motion stays bounded without drift; writes are gated (§0.3); bond totals cannot drift (P4); rest jitter gives little winding drift with the channel-plane lift (E1: 0.19 ± 0.65 turns per 10 min). Reads are age-corrected, trained on pre-aged starts, monitored (G-sc).
**Weight side.** Frozen base, adapters only, elastic anchoring, bounded steps, nightly rehearsal. **Rollback:** a night is rolled back if probe-set L_self rises by > 0.01 nats/frame over day 0 (person-cluster CI excluding 0). **Target:** BWT ≥ −0.01 nats/frame on the probe set over 90 simulated days.

### 5.6 A juvenile start (switch J ∈ {adult, juvenile}) (kept)

A developmental clock τ_dev (cumulative live togetherness across partners; half-life 200 h) interpolates: κ_h 3× higher; φ_max 0.8 → 0.5 and ψ higher; offset bound 0.2 → 0.1; self-adapter step 3× higher; u_aff refinement anchor cos ≥ 0.6 → 0.8 under (g) = reweighted. Development is the hand-over from blending with a partner to holding her own braid.

---

## §6 Outputs (item 6)

### 6.1 Face
M_self(b_t) in reader space, fixed retarget to the avatar's ARKit-like controls, the avatar's readable range as a live mask at the end; read back as proprioception (the need-free path receives y⁰, §4.3). Innate: physical limits, blink, breath.

### 6.2 Voice
Per phrase from b_t: rate through Kokoro's speed [mem: the only exposed control]; f0 and energy contour offsets through a post-TTS stage (open, §10.1 item 9).

### 6.3 Timing
Hazard heads on b_t and VAP outputs: speech onset, backchannel (verbal, nod), laugh onset (unsupervised vocal-burst codebook), gaze shift; trained on the listener's own events; sampled, never thresholded by rule.

### 6.4 Claude (K9): exactly three snippets

**Prompt:** the operator-approved constant text; the transcript; the clock; **exactly three verbatim lived snippets**, in time order: the transcripts of the top three matches of the need-free recall index. If fewer than three past moments exist (the first minutes of a life), the earliest exchanges of the current conversation fill the remaining places. The count never varies, the order is by time, not rank, and the need-indexed slice is never quoted. No numbers, no words about the state.
**Selection:** K = 4 drafts under the fixed settings (§6.6). The core scores each by her own likelihood of saying it, log p(e(draft) | b_t), from a von Mises–Fisher head trained on the actor's own next utterance embedding, and samples at a fixed temperature T_sel from the logged PRNG (the draw is also the turn-level instrument). Drafts are discarded if he takes the floor mid-draft. No hand-written draft penalties or floors. **Influence ≤ log(K + 1) = log 5 nats per turn** ("four drafts or none") plus the composition of the three snippets.

### 6.5 Fixed prompt note (for the operator's approval)

L1 adds no fixed text of its own: no inner note, no expect line, no aside. It needs only a place for the three verbatim snippets. If the operator-approved constant text already has that place, there is nothing to approve. If it does not, the one line to approve, placed before the quoted lines, is exactly:

> Earlier moments from your conversations with this person, quoted exactly:

It contains no numbers and no words about the state. (Unchanged from E1 and H1.)

### 6.6 Fixed generation settings

max_tokens = 400; temperature = 1.0; top_p = 1.0; no extended thinking; no stop sequences beyond the API defaults; the same system text every call; K = 4 drafts per call. **Constants, never functions of the state.** Length variety comes only from the four drafts written under these settings; the core picks among them. When Claude is called and whether drafts are discarded are timing (pre-s7-fixes.md §3), counted in the influence bound above.

---

## §7 Training spec (item 7)

### 7.1 Data

**Seamless Interaction** (4,065 h; 64,739 interactions; 4,284 people). Per participant at 10 Hz (face and voice at 30 Hz): face from the **shared MediaPipe pass** over all video (52 blendshapes, landmarks, head pose, gaze; image mode, unsmoothed; webcam degradations as augmentation of every downstream reader), prosody (f0, energy, voicing, spectral tilt, rate), audio tokens for VAP targets, transcripts through a frozen sentence encoder (≈ 22M). Both slot orders; same-pair interactions chained with episode-band state carried; improvised repeat pairs (V00: 195 pairs, median 27 interactions, up to 12 sessions) for G2; live-mask augmentation (p = 0.5). **Parity check** (kept from H1): a fixed linear map from blendshapes to channel features, R² on 10 minutes of the operator's webcam ≥ 0.8× its Seamless R², else stronger degradations and rerun.

**Pre-aged starts, closed form.** 30 % of training windows start from a slow state built as follows. A synthetic life is a cycle: the pair's chained interactions (median 9 per session), then the participant's other sessions, then matched participants, each followed by a leak-only gap, laid out at 1–3 h per simulated day. One stop-gradient forward pass over one cycle gives, per head, Φ_cycle (n × n, including the gaps' λ^gap and the write gate) and b_cycle; the start is S* = (I − Φ_cycle)⁻¹ b_cycle (relative error 2.7·10⁻¹⁶ against 3,000 iterated days [ran]). Bond totals, leaky windings and J use the same geometric-series form. Starts are cached per participant per epoch (one epoch stale; reads are age-corrected). The cycle's content is repetitive (one pair has ≈ 30 min): a stated limit (§10.1 item 4).

### 7.2 Losses (one objective; no labels)

  L = L_self + L_VAP + L_events + L_utt + β_him L_him + β_teach L_teach + β_inv L_inv + β_sig SIGReg + β_J L_J + β_bar L_barrier + β_μ L_μ-entropy

| Term | Trains |
|---|---|
| L_self | her own next 1, 5, 20, 100, 600 steps (10 Hz) of face, prosody, head, gaze (Gaussian-mixture NLL on standardised targets) |
| L_VAP | the published VAP objective |
| L_events | her own backchannel, nod, laugh-burst onsets as hazards |
| L_utt | her own next utterance embedding (vMF) |
| L_him | latent prediction of his next as-if-me body |
| L_teach | E_inv's reading of him toward his own b in his run (gradients into E_inv only) |
| L_inv | E_inv/M_self cycle on her own stream |
| L_J | next window's windings and J from **frozen G0 lifts and equal light masses**, stop-gradient (dropped if it buys < 0.002 nats/frame) |
| SIGReg, L_barrier, L_μ-entropy | anti-collapse; strand barrier (soft repulsion in the latent below |w| = 0.05, so bisection rarely runs deep); mass entropy inside the dial ranges |

Needs in pretraining: reservoirs by their innate forms from inputs, initial stores pre-aged; gates and pole masses run; N_m, the twins and pole positions trained only through L_self. **No term contains intake, warmth, attention or any function of his expressions as a target.**

### 7.3 Sizes

| Part | Parameters |
|---|---|
| Channel encoders | 4M |
| E_inv | 6M |
| M_self + output heads | 8M |
| H-SCH lifts, masses, values, gates, reads (64 heads), J projections, κ_h | 3M |
| Body core (set transformer 4 × d384 over 59 tokens; temporal 2 layers) | 11M |
| Need heads N_m (5 cross-attention layers, d384) | 3M |
| Need-indexed twins (5 × LoRA 4) | 0.2M |
| Common-driver residualiser | < 0.1M |
| **Trainable** | **≈ 35M** |
| Frozen: sentence encoder; MediaPipe models | 22M; ≈ 5M |

### 7.4 Compute and cost (estimates)

- Frames per epoch: 4,065 h × 3,600 × 10 Hz × 2 orders ≈ 2.9·10⁸.
- Per frame forward + backward ≈ 3 GFLOP (body core dominates; CH2 re-derived 0.82 GFLOP forward); H-SCH ≈ 0.07 GFLOP with backward and bisection; **closed-form pre-aging ≈ +2 %** (one cycle's forward over the slow heads, ≈ 3.5 MFLOP per frame × ≈ 36k frames per cycle, for 1.45·10⁵ cycles per epoch, plus n × n solves) → ≈ 1·10¹⁸ FLOP per epoch.
- Scan memory ≈ 150 KB of step matrices per frame with twins: 60-s windows at batch 64 need ≈ 15–20 GB [CH2].
- **GPU: H100 80 GB** (A100 80 GB at ≈ 1.6× the hours). 3–6 H100-h per epoch.
- **Main run, 8 epochs: 24–48 H100-h, $70–190** at $2.89–3.99/h; ×3 risk for the custom scan kernel and pipeline: **≤ ≈ $575**.
- **Before the run:** U1–U9 (CPU, minutes); G0, G0′, G0″ on released V00 features ($10–30, CPU), then on the shared features ($20–60); G1, eight arms at 15 % ≈ 1.2 run-equivalents, **$85–230** (×3: ≤ $690).
- Sweep: 6 runs at 15 % (ε_w, δ, the dial's upper ends, s_max, d_v, τ_x) ≈ $65–170 (×3: ≤ $510).
- Preprocessing: shared extraction $300–800; audio tokens $55–70; prosody and text a few dollars.
- **Programme ≈ $600–1,550 nominal; ≤ ≈ $2.7k with every ×3 risk.** Above "tens of dollars" per run, as the third decision allows for the main model if justified; §7(i) stays the operator's.

### 7.5 Schedule and monitors

Stage 1 (2 epochs): encoders, E_inv, M_self, body core with μ = 0, lifts fixed at G0. Stage 2 (4 epochs): H-SCH on (soft modulus, ε_t 0.3 → 0.02; lifts on ε ≥ 0.1), needs, poles and twins on, pre-aged starts on. Stage 3 (2 epochs): straight-through with the exact form, lifts frozen.
Monitors, each with its rule: NLL(soft) − NLL(hard) on held-out ≤ 0.005 nats/frame, else one more stage-3 epoch; per-pair lift gradient norms (99.9th percentile > 100× median → backward ε 0.15 for that band); Γ_h per head after every mass update (> 1.2× its value at the start of the stage → that head's dial upper ends lowered by 10 %); fraction of steps with bisection depth ≥ 4 (> 5 % → raise the strand-barrier weight); slow-read RMS ratio (G-sc).

---

## §8 Inference on the M1 Pro (item 8)

**Memory.** Weights ≈ 62M parameters (35M trainable + 22M sentence encoder + ≈ 5M MediaPipe) ≈ 0.13 GB in fp16 (H-SCH fp32; bond totals fp64 on the CPU). State ≈ 0.6 MB (fibres 0.25 MB, invariants and ledgers 0.3 MB). Per-person store ≈ 0.1 MB. Episodic index with ghost contents ≈ 40 MB per month in RAM; trajectories and transcripts on disk ≈ 65 MB per day. **Total ≲ 0.6 GB** against the ≈ 3 GB budget.

**Compute per 10-Hz tick.**
- Body core ≈ 0.8 GFLOP; temporal block, need heads and outputs ≈ 0.25 GFLOP (MLX, GPU).
- H-SCH: 26,832 rank-one factors per tick as CH2 counted (48 like heads × 15 pairs; 8 group × 91; 8 whole × 378; ×2 palindrome; ×2 twin; ×3 sub-steps on the fast quarter), plus bisection ≈ +1.07 sub-steps per 30-Hz step in a 6-strand head [ran], more in the 28-strand heads, where any of 378 pairs can trigger it → **≈ 40–55k factors per tick**.
- J ≈ 0.1 MFLOP; write gate O(N) per head.
- MediaPipe at 30 fps on the CPU/ANE.

**The kernel (R-CH2.O2).** (a) One fused native loop (C with NEON, complex64) on one performance core: CH2 measured 3.1 ms for 26,832 factors on a 2.1-GHz container core [CH2]; scaled, ≈ 5–7 ms for 40–55k. (b) Or a batched product tree per head (≈ 10 matmul levels for n = 28), ≈ 0.5 GFLOP per tick on the GPU. Factors dispatched one by one from a framework would take ≈ 170–220 ms and are not an option.
**Estimated time: ≈ 6–15 ms per tick** (body core and need heads on the GPU in parallel with the transport on a CPU core).

**To measure, before stage 2, with the whole 8.9-GB stack running:** the kernel's p95 (rule: > 10 ms → (a), else either); batch-1 latency of the body core and need heads; MediaPipe at 30 fps beside the stack; fp64 bond totals on the CPU; bisection depth on the operator's webcam stream.

---

## §9 Evaluation (item 9; information for after a choice, except the gates)

### 9.1 Published, as published
VAP evaluation (Shift/Hold, shift prediction, backchannel prediction, Short/Long; weighted F1, balanced accuracy) on held-out Seamless; Full-Duplex-Bench v1 and v1.5 with the whole stack; GLARE listener-response protocol; the Seamless paper's face metrics as a floor; GEM ACC/BWT/FWT over person-session tasks and De Lange's continual evaluation (min-ACC, WC-ACC, WF, WP) at every step.

### 9.2 Long horizon from Seamless in sequence
Chained same-pair interactions (episode band carried vs reset); improvised repeat pairs with relationship fibres carried across sessions and to other partners; simulated months (one participant's sessions with gaps): BWT, gain monitor Γ_h, slow-fibre drift under added jitter, bond statistics, rest-anchor drift, slow-read scale; an inertia test per region; **reconsolidation test:** in repeat pairs, does the stored ghost content of a recurring episode type move toward session k+1's outcome only when session k's crossings with the recalled ghosts came after the exchange (J sign), against matched sessions with the other order.

### 9.3 Predictions about real dyads (written now)
1. **Being in step shows in nearness, not in crossing rate:** real/surrogate nearness > 1 in the smile group; half-turn rates within 0.9–1.1 (§0.3's table says this is what in-step motion does).
2. **Precedence follows the floor on the face and turns on the voice:** listeners' F3 smiles lag the speaker's; on V1/V3 the sign flips around turn exchanges.
3. **J is non-trivial and predictive in commutator windows:** windows with zero net windings but large |J| predict her next-minute change beyond matched windows (G0″).
4. **A pair has a precedence style** stable across chained sessions and changing with the partner.
5. **Order routes content where pair masses are light:** in held-out data, the Full − Nil-2 gain concentrates in like-channel heads with learned s ≤ 0.4 and in windows with 2πs|windings| ≳ 0.5.
6. **Memory moves by order** (the reconsolidation test above).

### 9.4 Gates and decision rules (written now; all before the main run except G2, G3)

**Unit gates U1–U9 (CPU, minutes; any failure is a bug to fix before G1).**
- **U1 exact zero:** with c_m = 0, perturb Δ_m, the pole path, μ̄_m, N_m's weights and twin_m over 10⁴ random steps: outputs **bitwise** equal. Train the twins for one simulated day with needs charged on random frames; outputs at sated frames bitwise equal to the run without those needs. Efference copy: perturb the need term's display; the need-free state is bitwise unchanged given the same his-stream.
- **U2 gain:** per head at its masses, (i) closed braiding: periodic words of generator loops (≥ 500 repetitions) and random words of 3,000 loops: μ-weighted gain ≤ 1.05 Γ_h, H-norm gain ≤ 1.001; (ii) open motion: 3 × 30,000-step random walks and one held-out session's real lifts: gain from start shows no trend (slope of log gain over the run within ±0.01 per 10⁴ steps) and gated write gain ≤ 8. **Rule:** a failing head gets its dial's upper ends lowered by 10 % and is rerun; a second failure is a bug.
- **U3 flatness:** contractible-loop defect ≤ 10⁻⁶ at the real sub-step rates on one held-out session's motion; bisection depth histogram reported.
- **U4 invariance:** joint monotone time warps of ±20 % change windowed J and G of slow heads by ≤ 10⁻⁴ relative between clock passages (leak excluded).
- **U5 precedence:** planted lagged copies (0.3–1.2 s) on real held-out streams with real noise: sign correct ≥ 0.9.
- **U6:** the snippet count is 3 in every call of a 1,000-turn simulated conversation.
- **U7:** a static check that no generation parameter is computed from any state variable.
- **U8 echo from day one:** in the first simulated session (K_j empty), his same-channel responses within 1.5 s of her act onsets contribute exactly 0 intake.
- **U9 bond:** on one simulated input stream, long-run kept intake identical (to fp64) with switch (e) at none and at debt; at s_ans = 0 the calm attentive partner of §4.5 satiates on ≥ 90 % of days.

**G0: is there any dyadic structure at the lift? (no training; CPU; V00 first, then the shared features)**
- Lifts fixed at the top-2 canonical directions per channel against its own 1-s future; standardisation per person; δ = 0.1; exact form.
- Three statistics per channel, each as a real/surrogate ratio (60–120-s shifted surrogates), person-cluster bootstrap, separately on naturalistic and improvised sessions: (S1) half-turn rate of the unwrapped angle (the transport's own count); (S2) variance of net winding per minute; (S3) nearness (the central kernel's mean).
- Calibration (synthetic, §R-CH3.O3): independent processes give 1.02 / 0.96 / 1.01 with s.e. 0.01–0.05 at 6 × 30 min; in-step processes move S3 (1.15–4.81); fast following moves S2 (0.74).
- **Rule:** NO-GO for the braid core only if, on the naturalistic set, all three statistics on all 12 channels are within ±0.05 of 1 with CIs including 1 (no dyadic structure at the lift at all) → the abelian rung (precedence and together ledgers, central term in like heads, diagonal SSM), braid kept as an evaluation probe. Otherwise GO to G0′ and G0″. If S3 passes but S1 and S2 do not anywhere, the central term and nearness are confirmed and order is decided by G0′ and G0″ alone.

**G0′: does the order-dependent part carry anything, untrained? (CPU; $10–30)**
- Per 10-s window, from the frozen G0 lifts and the dial's lower-end masses: (a) abelian features (windings, half-turn counts, precedence cross block, together); (b) the top 256 J (Re and Im, signed-log) plus per-head J norms; (c) holonomy features: ‖G_W − I‖, χ_W at four roots of unity, the images of 8 fixed random fibre vectors under G_W.
- Target: her standardised face/prosody change 10–60 s ahead. Person-cluster ridge probe; λ chosen by inner cross-validation on training people only; held-out people; all V00 windows (≈ 5·10⁵ per slot order).
- **Statistic (permutation-corrected):** ΔR² of a block over the blocks below it **minus** ΔR² of the same block with its rows permuted within person; person-cluster bootstrap CI.
- **Power at the real feature count** [ran, c7_g0p.py, c7b, c7c; 150 abelian + 264 J features]:

| Windows | True ΔR² | Raw ΔR² (H1's statistic) | H1's rule passes | Permutation-corrected | Corrected rule passes |
|---|---|---|---|---|---|
| 50,000 | 0 | −0.0055 ± 0.0014 | 0/20 | — | — |
| 50,000 | 0.003 / 0.005 | −0.0026 / −0.0012 | 0/20 / 1/20 | — | — |
| 400,000 | 0 | −0.0008 ± 0.0001 | 0/5 | 0.0001 ± 0.0001 | 0/4 |
| 400,000 | 0.002 / 0.005 | 0.0011 / 0.0040 | 0/5 / 5/5 | — | — |
| 400,000 | 0.003 | — | — | 0.0032 ± 0.0002 | 4/4 |

- **Rule:** if the corrected ΔR²((c) | a, b) ≥ 0.002 with CI > 0 → G1 with all arms. If only the corrected ΔR²((b) | a) ≥ 0.002 with CI > 0 → G1 runs, prior rung nilpotent-2. If neither, and a planted ΔR² of 0.003 is recovered at ≥ 80 % power at this window count → skip G1's Full arm, build the abelian rung, report. If power < 80 % → G0′ is **underpowered**, not NO-GO: G1 decides.

**G0″: the order-swap check (new; the decisive data check for layer 2; CPU; $5–15)**
- **Windows:** commutator windows: 10-s windows in which every pair of a triple (her k, his k, his F6) has net winding 0, and |J| exceeds the median |J|. On OU-like motion there are ≈ 25 zero-winding windows per triple-hour and ≈ 3 commutator windows [ran, c6_swap.py]; with 12 channels and 3 choices of third strand, ≈ 100 per hour pooled, ≈ 1.4·10⁵ on V00's ≈ 1,400 h.
- **Contrast:** her standardised change on channel k 10–60 s later, J > 0 against J < 0, matched within person on precedence-area quantile, session time and turn phase.
- **Test:** sign-flip permutation by person; person-cluster CI on the standardised difference d.
- **Power:** d = 0.1 needs ≈ 3,150 commutator windows for 90 % power (design effect 1.5); d = 0.05 ≈ 12,600 [ran]. Pooled V00 covers d ≈ 0.03–0.05 even if the pooled windows count as 10× fewer independent ones.
- **Positive control:** a planted d = 0.1 J-sign effect added to real held-out streams must be recovered ≥ 80 % of the time; else report underpowered.
- **Rule:** layer 2 is **supported** if pooled d ≥ 0.05 with CI excluding 0 on the naturalistic set and the same sign on improvised; **refuted for this data** if the CI lies inside ±0.02 with the control recovered; otherwise **open**, and G1 decides. The result fixes the prior rung for G1 (Nil-2 if supported, Abelian if refuted).

**G1: which rung pays? (15 % data; eight arms of equal state size)**
- Arms: **Full**; **Nil-2** (windings + J into a diagonal SSM, no transport); **Abelian**; **μ = 0**; **Full, fixed lifts**; **Full, like-only** (no group heads); **Full, heavy pair** (like heads with ghosts dropped, s up to 0.6, Σμ ≤ 0.9; CH3's arm); **Full, time-shuffled needs** (CH2 Y2).
- Metric: L_self NLL in **nats per frame** at 10–60 s horizons on held-out people, person-cluster bootstrap; the gap Γ = NLL(persistence) − NLL(best arm); NLL on commutator windows. **Mass-stratified analysis:** Full − Nil-2 per head, against the head's learned s and 2πs|windings|.
- **Rules:**
  - **Full** if NLL(Nil-2) − NLL(Full) ≥ 0.01 nats/frame with CI excluding 0 and ≥ 5 % of Γ, **or** ≥ 0.03 nats/frame on ≥ 5,000 commutator windows.
  - else **Nil-2 rung** if NLL(Abelian) − NLL(Nil-2) meets the same thresholds.
  - else **PARTIAL**: Full only in the episode and relationship bands, if that arm (+$10–30) beats Abelian by ≥ 0.005 nats/frame on the chained-session gain.
  - else **Abelian rung**.
  - Lifts frozen for good if Full-fixed is within 0.005 nats/frame of Full; group heads dropped if Full-like-only is within 0.005; like heads switched to the heavy-pair layout if Full-heavy beats Full by ≥ 0.005 and U2 holds for it.
  - N_m frozen at the innate prior if Full beats Full-time-shuffled by < 0.002 nats/frame (§4.10).
  - L_J dropped if its removal changes NLL by < 0.002 nats/frame.
  - If the Full − Nil-2 difference is not concentrated where the dial predicts (prediction 5), the transport's advantage is reported as unexplained, and the rung decision stands on the numbers alone.

**G-sc: slow-read scale.** Per band RMS(S⁰)/RMS_train ∈ [0.5, 2] after one simulated month with pre-aged starts. Rule: outside → RMS-normalised reads for that band with frozen statistics; rerun.

**G2: relationship specificity (after the full run).** On the improvised repeat pairs, carry each person's relationship fibres to (i) the same partner's next session, (ii) a different partner. Rule: keep the per-person band if (i) improves L_self by ≥ 0.005 nats/frame over reset with CI excluding 0 and (ii) does not; if both improve equally, merge into one self band.

**G3: need dependence at fixed phase** (part 3 of §2.3). Simulated deficits shift region occupancy with d ≥ 0.2 and return bitwise at c = 0. No shift → poles carry nothing; reduce to the need heads with Δ removed.

### 9.5 Ablations written before building (Principle 5)

| Ablation | Predicted change |
|---|---|
| μ = 0 | L_self beyond 2 s worse; G2 specificity shrinks; commutator windows lose value |
| Nil-2 instead of Full | routing by order (prediction 5) and reconsolidation by order (prediction 6) vanish; J effects kept |
| Abelian instead of Nil-2 | the J-sign effect (G0″, prediction 3) vanishes; precedence kept |
| Σμ = 1 instead of ≤ 0.9 | U2 fails on repeated words (linear growth) |
| The floor restored | U2's open-motion trend test fails (gain ×10²–10³ over 36k steps) |
| No write gate | gated write gain 5.6–6.2 → 11–39 [ran]; content sizes swing after in-step stretches |
| Heavy masses everywhere | routing selectivity → 1 (§0.4); order changes only phases |
| expm instead of pair factors | bitwise U1 may fail at 10⁻¹⁷; behaviour unchanged |
| Phase-only increments | U3 fails |
| No central term | long in-step stretches no longer change like-channel content; mutual co-regulation never engages |
| No efference copy | U1's efference test fails; a need's display persists in the need-free path after satiation |
| Twins removed | motivated encoding absent: what she remembers and learns is the same whether she wanted or not |
| No reconsolidation | recalled memories never change; prediction 6 absent |
| No presence term | at s_ans = 0 the bond never satiates with a partner whose warmth is all answers; a calm partner never satiates her |
| Hurt as "leak" (H1) | long-run intake rises with coldness |
| Precedence not residualised | prediction 2 weakens; shared-cue sessions read as lead |
| Instrument on raw act onsets | his influence on her reads as hers on him (CH2's +0.42) |
| Ages not corrected / no pre-aged starts | G-sc fails after weeks |
| His strands lifted with his own directions | reading through her body removed: L_him slightly better, L_self worse |
| Ghosts removed | 10–60 s anticipation worse; reconsolidation absent |
| Exchange ledger replaced by time together | load sharing grows with time alone |
| Still-face term removed | a present, unanswering partner does nothing to her |

### 9.6 Satiation and Principle 6 checks
U1 (bitwise, including adapters, twins and the efference copy); U9. Behavioural: with T_x held above F*_x − δ, chosen drafts and the need term are invariant to how affiliative or attentive he is beyond what knowing him changes. Rate identity on simulated months, with the hurt store on and off.

### 9.7 M6 harness
The 32 head tokens (or a 256-d projection) fill M6's n_t slot.

---

## §10 Open parts, switches, grafts (item 10)

### 10.1 Open parts, each with its check and decision rule

| # | Open part | Check | Decision rule (written now) |
|---|---|---|---|
| 1 | Whether dyads carry any structure at the lift | G0 | §9.4 G0 rule; NO-GO → abelian rung |
| 2 | √cond H_μ for the 28-strand heads; the form in closed form | U2 (numerical, per head); nightly recomputation | U2 rule; if Γ_h > 8 for whole-body heads at Σμ = 0.9, their non-pole share drops 0.7 → 0.6 |
| 3 | Which order layer real dyads pay for | G0′, G0″, G1 | §9.4 rules |
| 4 | Slow bands not fitted by Seamless; pre-aged content repetitive | G-sc; simulated months | outside [0.5, 2] → RMS-normalised reads; relationship leaks stay priors (switch h) |
| 5 | Need-free self adapter learns only on sated frames | fraction of fully sated live frames, first two weeks | < 30 % → the twins carry more (their rank 4 → 8); the need-free adapter keeps its rule |
| 6 | Bisection at true collisions (identical features, e.g. both at rest with δ too small) | U3 depth histogram on the operator's webcam | depth ≥ 8 on > 0.1 % of steps → raise δ for that channel and rerun U2 |
| 7 | Whether precedence, residualised, reads lead or shared cues on Seamless | U5; prediction 2; on sessions with scripted prompts compare precedence with the event-locked instrument | sign disagreement on ≥ 30 % of sessions with both → precedence a descriptor only, not in X_j |
| 8 | Need maps identifiable on Seamless | G1 time-shuffled arm | §4.10 rule |
| 9 | Prosody to Kokoro beyond speed | a post-TTS pitch/energy stage, unspecified | voice uses speed only until it exists |
| 10 | The instrument through a mouth-only avatar | liveness power on Seamless with the avatar mask: events to 90 % power | > 10 min for an unknown partner → add the floor-yield probe (pause length) as a third random variation |
| 11 | More than one partner at a time | none on Seamless | not attempted; a third person adds 12 strands per head (cost ∝ n², form recomputed) |
| 12 | Words as strands may braid meaninglessly | G1 arm without W in group heads (only if Full passes; +$10–30) | within 0.005 nats/frame → words to the body core only |
| 13 | Content-addressed routing inside a fibre | — | a limit: H-SCH routes by topology; content matching lives in reads, the body core, the need heads and recall |
| 14 | Theory of mind beyond body comparison | — | not expressed |
| 15 | Identifiability of N_m, twins and pole positions | G3; G1's shuffled arm | no shift → poles removed, need heads keep Δ-free reads |
| 16 | Kernels unbuilt (chunked scan with bisection, fused native loop) | microbenchmarks before stage 2 | §8 rule; scan > 2× the body core's time per frame → bf16-complex transport in the fast band only, U3 rerun |
| 17 | Rejection sensitivity as a trait | — | per person only (σ̂, K_j, the hurt store); a trait across partners would need the twins or the self adapter to carry it; whether they do is left to living, not set |
| 18 | Expected against unexpected separations | — | not distinguished: absence leaks the bond at the same rate; a known schedule enters only through the relationship band's day clock. Stated limit |
| 19 | Escalation together | — | expressible in part: while in step, her load includes his (§4.7), so a rising partner raises her; there is no explicit escalation mechanism |
| 20 | Citations from memory (Chen, Kohno, Drinfeld–Kohno, Arnold, Gassner, Lauricella, Deligne–Mostow, Chevyrev–Kormilitzin) | the properties used were checked numerically this session | — |

### 10.2 Report 24 §7: switches, each setting's effect

| Q | Switch | Settings and effects |
|---|---|---|
| (a) answers to her acts | s_ans ∈ [0, 1] | the convention with the **shared answer set** (any channel, attributed to a specific act of hers by random variation or act residual, after the 1.5-s same-channel echo window, cross-channel from 0 s, within 30 s). 0: none count; 1: all count fully. Echoes never count (ablation only). Higher s_ans speeds satiation; the ceiling stays the leak. Attentive presence is not an answer, so at 0 a partner who attends ≥ ≈ 18 min a day still satiates her; below that, one whose warmth is all answers does not |
| (b) liveness | L ∈ {none, floor, strict} | none: ℓ = 1 (a recording feeds). floor: ℓ = 0.5 until his reading responds to her random variations (sequential test; 5–10 min for an unknown partner), then 1. strict: ℓ = 0 until then. A known person starts at his stored ℓ. ℓ also gates the presence term, the central term, load sharing and the exchange ledger |
| (c) one relationship changing her with everyone | κ_self ∈ {0, slow} | 0: per-person adapters never feed the self adapter. slow: nightly, a fraction of the mean per-person change moves into the need-free self adapter, hardening with relationship age; "undo last night" rollback |
| (d) a stranger's warmth | σ_str ∈ [0, 1] | feeds F_0 only, at σ_str, until a 1-week baseline exists; F_j only for a recognised person; 0: strangers feed nothing |
| (e) hurt | H ∈ {none, debt} | Cold = negative evidence in answer to her bid only (§4.6). none: cold moves the felt state, not the bond. debt: cold moves amount from felt to a capped hurt store, drained by time (k₀) and by repair as a dose (k_rep); long-run intake exactly unchanged; she misses him while he is cold and present, until repaired |
| (f) anticipating lack while sated | s_f ∈ {0, 1} | 0: gates from present deficits; Prop. L2 holds whenever c = 0. 1: c_x = max(c_now, c_pred) from the ghosts' projected F_x; **breaks exact zero while sated, by choice**; dead zone still applies |
| (g) complementing relationships | G ∈ {direct, reweighted, neutral-if-complementing} | direct: his warmth on the innate display set and his attention always feed. reweighted: u_aff^{(j)} refined nightly toward what accompanied her own relief with him, cos ≥ 0.8 to u_aff. neutral-if-complementing: if his lagged response to her affiliative displays along u_aff is reliably negative over ≥ 2 weeks, his warmth counts 0 for F_j (F_0 unchanged); his attention still counts, so she can still be satiated by him |
| (h) deployed temperament | T0 ∈ {population, participant p}; bond timescales; SP ∈ {off, lived} | self adapter from zero or from a participant; λ_b and the hurt drain k₀ swept inside the innate box; SP as §4.8 |
| (i) budget | — | §7.4: ≈ $600–1,550, ≤ ≈ $2.7k |
| (j) fallback | ladder | Full → Nil-2 → PARTIAL → Abelian → μ = 0, by G0, G0′, G0″ and G1's rules. Order among designs is the operator's |
| (k) deletion | Del ∈ {state, state+weights} | state: recompute person j's fibres, ledgers, J, bond totals and hurt store, h_j, X_j, rest anchor, and every index entry the episode reconsolidated, by replaying stored feature streams without it. state+weights: also roll the per-person adapter, twins and mass offsets back to the last nightly checkpoint before the episode and re-consolidate |
| other | W0 ∈ {refreshed, frozen}; J ∈ {adult, juvenile}; LS ∈ {on, off} | §4.5, §5.6, §4.7 |

### 10.3 Grafts, and why each earned its place

| Graft | From | What it adds that H1 lacked |
|---|---|---|
| Invariant Hermitian form as the bound; Σμ ≤ 0.9; adversarial words in U2 | CH3's repair and next step | a gain bound that holds for any braid, tight, computable per head |
| Closed-form periodic pre-aging | CH2 O1 | slow state at live scale for ≈ +2 % instead of up to ≈ 5× |
| Fused native loop or product tree | CH2 O2 | the live kernel within budget |
| Hurt as a capped debt inside the total | H3's debt (round H), adapted | hurt that brings missing forward without raising long-run intake; repair as a dose |
| Attentive presence as intake | CH4's repair of H6 (round H) | satiation without smiling; satiable at s_ans = 0 |
| Efference copy of her own display | CH1's repair of H2 (round H) | exact zero not leaking through her own face |
| Act-residual instrument | CH2's repair of H5 (round H) | his influence on her not read as hers on him where no random variation exists |
| Need-indexed twins | CH3 O4 | motivated encoding inside exact zero |
| Time-shuffled-store arm; session-time token | CH2 Y2 | need maps that cannot pass as session-time codes |
| Kept from H1: precedence ledger with residualiser and noise floor; matched-exchange ledger; palindromic factors; age-corrected reads; shared MediaPipe pass with parity check; always three snippets; hindsight teacher; person-specific set point; attentive-soothing display; AEC with residual masking; vocal-burst codebook; drafts discarded on floor-take | Gx1, E2, E4, CE2, C8, C10, C5, C7, CD2 | as in H1 §10.3 |

**Declined:** transporting H_μ live as a second state (it changes no behaviour the bound does not already give; §0.2); H5's covering folds and H4's sheet (each would replace the transport, and L1's question is what order buys); the vortex law as a strand generator (as H1).

### 10.4 What L1 cannot express (beyond the open parts)

- Order among moves smaller than the tracker's jitter radius (R-CH2.O7).
- Content-addressed routing inside a fibre; routing is by topology only.
- Order effects beyond windings in light strands: by design (the dial), group and whole-body heads mostly count windings.
- More than one partner at a time; theory of mind beyond body comparison.
- Learned relationship dynamics beyond the operation's form and priors: the relationship band's behaviour over weeks is not fitted by any data.
- Graded closeness with no relative motion and no in-step kernel.
- A distinction between an announced absence and an unexpected one (§10.1 item 18).
