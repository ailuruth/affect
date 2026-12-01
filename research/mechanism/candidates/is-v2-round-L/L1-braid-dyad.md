# L1: The Braided Dyad, fifth form. A flat transport with its own invariant norm, masses as the dial between order layers, and memory that changes only by re-braiding (IS-v2 round L; parent H1)

Designer L1, written 2026-12-01. Parent: candidates/is-v2-round-H/H1-braid-dyad.md (read in full). Parent's critics: critic-CH2.md and critic-CH3.md (the H1 sections, shared findings, failed-results tables, next steps and revised costs, in full).

**Binding inputs:** round-L 00-brief.md and the chain it carries (round K, I, H and E briefs; candidates/is-v2-round-E/pre-s7-fixes.md with its addendum, the shared answer set); problem-internal-state-v2.md (every operator decision); brief.md Principles; constraints.md as annotated; round-A 00-designer-brief.md (ten items, Addendum 2) and 00-primitive-addendum.md; candidates.md shared findings of rounds E–H; report.md Report 30 (including its corrections to candidates.md: H1's sated-only adapter is accepted; "adapters must not train while sated" is a finding on H3).

**Marks.** [ran] = checked by me in this session with small numpy/scipy scripts (numpy 2.5.3, scipy 1.18.1) in /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/l1/ (braid.py, gens.py, fastform.py; c1_form.py, c1b–c1j.py for the norm and the gain; c2_route.py routing; c3_g0.py the first gate; c4_preage.py pre-aging; c5_bond.py the bond; c6_swap.py the order-swap check; c7_g0p.py the probe's power; c8_sub.py sub-steps). None is in the repository. [CH2], [CH3] = that critic's check, cited; re-run by me where marked [ran]. [mem] = from memory, not checked in an original this session.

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
| Gain bound | "≤ 7.33 under Σμ ≤ 1" (fails under repeated braiding: 507 after 200 repetitions [CH3]) | **Σμ ≤ 0.9 in every head, pole included.** Closed braiding is exactly unitary for the transport's own invariant Hermitian form H_μ (found numerically, unique, definite below total mass 1); the gain on content differences over any braid word is ≤ √cond(H_μ), and the bound is tight (random words reach 0.99 of it) [ran]. √cond(H_μ) at Σμ = 0.9: 2.0–2.6 (n = 3), 2.8–3.9 (n = 5–6), 4.0–4.7 (n = 8–10) [ran] | §0.2, R-CH3.O1 |
| The rest floor ε_r | log max(\|w\|, ε_r) bounds separation gain | **Removed from the transport.** New finding: the floor makes the connection non-flat inside the floor zone, and the defects compound: gain from start ×120 to ×1,200 over 36,000 steps at Σμ = 0.9 [ran]. The transport is now exactly flat; steps are bisected until every pair increment is small; a **write gate** bounds what nearness can magnify. No drift over 3 × 30,000 steps (gain from start 1.9–8.8); gated write gain 5.6–6.2 against 11–37 ungated [ran] | §0.3 |
| Routing by order | "content reaches memory **only if** crossed after him" | **Restated by mass** (CH3's numbers reproduced): selectivity is set by the crossing pair's mass sum s; 16–95 at s ≤ 0.2, 3–7.5 at s ≈ 0.3–0.5, 1.0 at s = 2/3 [ran]. Masses become the **dial between order layers**: like-channel heads carry routing, group and whole-body heads carry windings | §0.4, R-CH3.O2 |
| The core's account | three layers with witnesses | plus **what each layer carries for an affective dyad, band by band**, and **reconsolidation by re-braiding**: a recalled memory changes only by what the present routes onto its ghost strands | §0.6, §0.7 |
| First gate G0 | crossing rate, one-sided figures from one definition | the transport's own count (half-turns of the unwrapped angle). Under it the crossing rate is nearly blind to both being in step and following (0.96–1.08) [ran]; nearness sees in-step (1.15–4.81); winding variance sees fast following (0.74). G0 now only rules out "no dyadic structure at the lift"; order is decided by **G0′** (probe at its real feature count, power re-run) and a new **G0″, the order-swap check** on commutator windows | §9.4 |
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

**R-CH2.O4 (G0′'s power check does not match its real feature count).** *Change, re-run.* Features reduced to the top 256 J by training variance (Re and Im, signed-log) plus per-head J norms, and 8 fixed random-vector images per head for (c). [ran, c7_g0p.py; 50,000 windows, 600 people, 30 % held out by person, 150 abelian + 264 J features, heavy-tailed J, ridge with CV, person-cluster bootstrap] [G0P]. Rule (§9.4): if a planted effect of the size the rule needs is not recovered at ≥ 80 % power at the real window count, G0′ is reported as underpowered, not NO-GO.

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

**R-H1.1 (P8 ≤ 7.33).** Withdrawn; replaced by the form bound (R-CH3.O1). **R-H1.2 ("only if").** Restated (R-CH3.O2). **R-H1.3 (G0 in-step 0.92/0.78/0.34).** Withdrawn: those were a projection count; under the transport's count in-step is 1.00–1.08 (R-CH3.O3). **R-H1.4 (pre-aging "seconds of GPU per life").** True per life, false in aggregate (R-CH2.O1). **R-H1.5 (the floor bounds gain).** New: it does the opposite over long runs (R-CH3.O1 item 5, §0.3). **R-H1.6 (answers from 0.1 s).** Corrected to 0 s.

### Failed results, corrected (one table)

| Claim (H1, where) | Found | Corrected statement | Check |
|---|---|---|---|
| P8: gain ≤ 7.33 under Σμ ≤ 1 (§0.5) | linear growth at Σμ = 1 (CH3: 507 at k = 200; mine 103, step-dependent); 26 at 0.9 with uneven masses [CH3] | closed braiding: ≤ √cond(H_μ), tight, under Σμ ≤ 0.9: 2.0–4.7 for n ≤ 10 | [ran] c1_form, c1b, c1c, c1d, c1j |
| The floor ε_r bounds separation gain (§0.4 c) | non-flat inside the floor zone; ×120–1,200 over 36k steps at Σμ = 0.9 | no floor; flat transport, bisected steps, write gate: 1.9–8.8 from start, gated writes 5.6–6.2 | [ran] c1g, c1h, c1i |
| "Reaches memory only if crossed after him" (§0.3) | ratio 1.00 at masses 1/3 [CH3] | three regimes by pair mass s (§0.4) | [ran] c2_route |
| G0 in-step 0.92/0.78/0.34 (R-CE2.O5) | definition-dependent [CH3] | transport's count: 1.00–1.08; G0 rebuilt | [ran] c3_g0 |
| Pre-aging cost "seconds" (R-CE2.X1) | up to ≈ 5× the main compute [CH2] | closed form, 2.7·10⁻¹⁶ against 3,000 days, ≈ +2 % | [ran] c4_preage |
| Hurt settings "leak", "cap" (§10.2 e) | raise long-run intake (round-H shared finding) | debt inside the total; intake unchanged | [ran] c5_bond |

---

## §S The binding items, where each is met

1. **Every repair numbered:** §R. **Failed results corrected and re-checked:** the table above.
2. **§7(a) convention with the shared answer set:** s_ans ∈ [0, 1] is the fraction of his identified answers to her acts that count as bond intake; s_ans = 0 none count, s_ans = 1 all count at full weight; echoes (same channel, ≤ 1.5 s) never count, with no echo switch except as an ablation; identified answers are any of his responses on any channel attributed to a specific act of hers (by her logged random variation where available, else by her act residual), after the echo window on that channel and within 30 s; a cross-channel response inside 1.5 s is an answer. s_ans changes the speed of satiation, never the ceiling. Equation in §4.5.
3. **Fixed prompt note:** §6.5. **Fixed generation settings:** §6.6. **Exactly three snippets:** §6.4.
4. **Shared findings, rounds C–H:** C: trusted presence lowers costs (§4.7); set-point switch (§4.8); warmth from his rest scaled by his range, rest refreshed (§4.5); per-person bond (§4.4); juvenile start (§5.6). D: five-part region protocol (§2.3); §7(f) a real switch (§10.2). E: scale-corrected reads and pre-aged starts (§5.5, §7.1); absolute units (§9.4); always three snippets (§6.4); hurt only answering her bid on negative evidence (§4.6); load sharing by quality and mutual (§4.7); shared answer set (§4.5). F: still face as negative evidence (§4.6); hurt not scaled by surprise (§4.6); no hand-set styles (§4.8); exact zero literal (§4.3); shared MediaPipe reader (§7.1); central properties before the main run (§9.4). G: exactly three, never "up to" (§6.4); no hand-written draft penalties or floors (none exist; §6.4); echo exclusion from the first day (§4.5, U8); exact zero including terms that carry the bond state in context (§4.3: the snippets are chosen by a need-free key; the need-indexed slice is never quoted to Claude). H: the R-H table.
5. **Go further in the core, go/no-go checks with rules written now, before the main training:** §0, §9.4, §10.1.

