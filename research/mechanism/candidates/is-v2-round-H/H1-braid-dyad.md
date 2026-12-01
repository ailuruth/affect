# H1: The Braided Dyad, fourth form. Order in three layers, a precedence ledger beside it, and a need that can only act now (IS-v2 round H; parent E1)

Designer H1, written 2026-12-01. Parent: candidates/is-v2-round-E/E1-braid-dyad.md (read in full). Parent's critics: critic-CE2.md and critic-CE3.md (the E1 sections, shared findings, failed-results tables and "next deeper step", in full). Also candidates/is-v2-round-G/Gx1-braided-openness.md §1.2 and Appendix A.1, A.4 (the finding that E1's mirror heads do not carry who led; the signed area does; a shared outside cue makes the faster responder look like the leader).

**Binding inputs:** round-H 00-brief.md; round-E 00-brief.md items 1–4; round-E pre-s7-fixes.md including the addendum (one shared answer set); problem-internal-state-v2.md (every operator decision); problem-internal-state.md; brief.md Principles; constraints.md as annotated; round-A 00-designer-brief.md (ten items, Addendum 2) and 00-primitive-addendum.md; candidates.md shared findings of rounds C, D, E and F; report.md Reports 25–27.

**Marks.** [ran] = checked by me in this session with small numpy/scipy scripts in /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/h1/ (numpy 2.5.3, scipy 1.18.1; scripts c2_mag.py, c2b.py, c3_pole.py, c4_levy.py, c5_mirror.py, c6_g0.py, c7_order.py, c8_deep.py, c9_disc.py, c10_probe.py, c11_route.py; none is in the repository). [mem] = from memory, not checked in an original this session. [CE2], [CE3], [Gx1] = that author's check, cited, and re-run by me where marked [ran].

---

## Contents

- §A What changed from E1
- §R Numbered responses: CE2, CE3, Gx1, and E1's own claims that failed; the failed-results table
- §S Shared findings (rounds C–F), the three pre-§7 fixes and the shared answer set
- §0 The operation, deeper: order in three layers (windings, triple orders, holonomy), the precedence ledger beside it, and why the modulus is forced
- §1 The state (item 1)
- §2 Emotion as regions and trajectories (item 2)
- §3 Reading him through her own body (item 3)
- §4 Needs as structure; the bond; exact zero, literally (item 4)
- §5 Learning by living, and the parts from 33 ms to months (item 5)
- §6 Outputs; Claude; Fixed prompt note; fixed generation settings (item 6)
- §7 Training spec, GPU (item 7)
- §8 Inference on the M1 Pro (item 8)
- §9 Evaluation; the gates and their decision rules (item 9)
- §10 Open parts with checks and rules; report-24 §7 switches; grafts (item 10)

---

## §A What changed from E1

| Part | E1 | H1 | Response |
|---|---|---|---|
| What the non-abelian part is | "order-sensitive, non-abelian memory", asserted with one commutator example | **three layers, each with a witness** [ran]: (1) pair windings; (2) one triple-order invariant J_ijk per triple of strands (the degree-2 part of t_n that survives Arnold's relation), which separates "A then B" from "B then A" when every winding and every level-2 term of the raw path is equal (difference 8.9·10⁻¹⁶); (3) degree ≥ 3 and the transport of content: [[A,B],A] has windings 0, J = 0 and raw level-2 = 0, yet ‖G − I‖ = 2.0 | §0.3, R-CE2.O5, R-H.1 |
| Who led | mirror heads (topological) + Lévy ledger ("sign is the leader's for any excursion"; "the level-2 term the relations remove") | **mirror heads removed** (at chance: 0.26–0.53 correct [ran], Gx1 0.34). One **precedence ledger** (signed area over the her × his cross block, residualised on known common drivers, with a noise floor), named for what it measures. **Lead** (causal) only where the instrument identifies it. The ledger is level 2 of the raw joint path, not a term the braid relations remove | R-Gx1.1–3, R-CE3.O3 |
| Mass | free learned masses | **per-head budget** Σμ ≤ 1 with floor μ_k ≥ 0.25/n; worst μ-weighted gain on content differences 6.2 ≤ 2(ρ+δ)/ε_r = 7.33 [ran] (no budget: 180× and 5·10⁴× [ran]) | R-CE3.O1 |
| Step discretisation | n×n exponential in training, pair factors live (3–14 % apart [CE2]) | **palindromic pair-factor product in training and live** (one discretisation): closed-loop defect equal to the exponential's (7·10⁻⁵ at 8 steps per loop, 3·10⁻⁸ at 16) and **bitwise** exact for massless rows, where the exponential leaks 5.6·10⁻¹⁷ [ran] | R-CE2.O4, R-CE3.O2 |
| Exact zero | Prop. E2 (pole row not masked; field term inside the body core's memory) | **Prop. H2, literal:** every persistent quantity (fibres, ledgers, adapters, index, offsets) is a function of the input stream alone; a need acts only through a **memoryless gated need head** at output time; pole row masked; adapters learn on sated frames only; noise drawn from a logged PRNG independent of the state | R-CE3.O2, §S |
| Central co-location | in every head; blends all strands toward the head mean | **like-channel heads only** ("in step on channel k blends channel k and what it recalls"); closed rank-one form exp(−sL) = I − (1 − e^{−sM})L/M [ran 1.1·10⁻¹⁶] | R-CE3.O4 |
| Heads | 120 (mirror pairs) | **64** (16 per band), no mirrors | R-Gx1.1 |
| Slow reads | raw; trained at 0.7 % of live size | **age-corrected reads** + **pre-aged starts** (burn-in over synthetic lives) + a live scale monitor | R-CE2.X1 |
| L_χ | targets from learned lifts (gameable) | **L_J** on frozen G0 lifts (stop-gradient), dropped if it buys < 0.002 nats/frame | R-CE2.O2 |
| Lifts | learned throughout | learned in stage 2 with a softer backward, frozen in stage 3; **fixed-lift arm** in G1 | R-CE2.O3 |
| G0 | one-sided crossing excess | **two-sided** (in-step dyads cross 0.78× chance, lagged following 1.16× [ran]); run on naturalistic and improvised sessions; on released V00 features first; plus **G0′**, an untrained probe of the order-dependent part | R-CE2.O5, R-CE3.O5, R-CE2.X6 |
| G1 | E1 vs abelian twin vs μ = 0, in % NLL | six arms (adds the **nilpotent-2 twin**, a fixed-lift arm and a like-channel-only arm), in **nats per frame** with person-cluster CIs | R-CE2.O6, R-CE3.O6 |
| Hurt | his signal below his rest | **only in answer to her bid**, only on negative evidence: colder than his rest, or present and unresponsive (still face); never scaled by surprise | §S |
| Load sharing | from time together | from **relationship quality** (a matched-exchange ledger, graft from Gx1) and **mutual** (she takes on his load while in step, and is relieved by their joint return) | §S |
| Set point | switch {off, deactivate, hyperactivate} (hand-set styles) | switch {off, lived}: one allostatic law whose direction comes from lived intake | §S |
| Sensor | MobileNet distilled to Imitator code | **shared MediaPipe/webcam reader** over all Seamless video (image mode, unsmoothed, webcam degradations), parity-checked on the operator's webcam | R-CE2.X5, O8 |
| Snippets | ≤ 3 "above threshold" | **always exactly three**, in time order | R-CE2.X3 |
| §7(a) | answers: other channels, same channel 1.5–30 s | the **shared answer set** of the addendum, verbatim | §S |

---

## §R Numbered responses

Each: the objection in short, then the change or the reason to keep.

### R-CE2 (critic-CE2.md)

**R-CE2.X1 / O1 (slow state is trained at 0.7 % of its live size; the reads see 100× larger inputs live).** *Change, three parts.*
1. **Age-corrected read** on episode and relationship bands: r^h = Q_h* S⁰_h / (1 − λ_h^{a_h}), with a_h the band's ticks since the fibre was last reset (per person j for the relationship band). For a constant write this read has the same scale at hour 1 and week 6. The bond **amounts** F_x are not corrected: the rate identity needs the raw recursion (§4.4).
2. **Pre-aged starts.** 30 % of training windows start from a slow state produced by a stop-gradient forward pass over a synthetic life: the same pair's chained interactions (median 9 per session), then the same participant's other sessions, then matched participants, laid out at 1–3 h per simulated day with leak-only gaps, until the slowest band reaches 90 % of steady state (≈ 3.6·10⁵ relationship-band ticks; seconds of GPU per life [CE2]). The content is repetitive (one pair has ≈ 30 min); that is stated as a limit (§10.1 item 4).
3. **Live monitor:** per band, RMS(S⁰)/RMS_train ∈ [0.5, 2]. Rule: if outside for > 1 day, switch that band's read to RMS normalisation with statistics frozen after training (§9.4 G-sc).

**R-CE2.X2 / O6 (% relative NLL is ill-posed).** *Change.* Every rule is in nats per 10-Hz frame (summed over the target dimensions, Gaussian-mixture NLL on standardised targets), with person-cluster bootstrap CIs, and where useful as a fraction of the gap between a persistence baseline and the best arm (§9.4).

**R-CE2.X3 / O7 (snippet count leaks up to 2 bits).** *Change.* Always exactly three snippets, shown in time order (§6.4).

**R-CE2.X4 (liveness within a minute needs a prior).** *Change.* With 10–15 instrument events per minute and per-event effect d, a one-sided 95 % bound clears zero with 90 % power after ≈ ((1.645 + 1.28)/d)² events (95 at d = 0.3) [CE2]. H1 writes the liveness test for an unknown partner at 5–10 minutes; until then a stranger feeds F_0 at the floor setting (ℓ = 0.5 under switch (b) = floor); a recognised person starts at his stored ℓ.

**R-CE2.X5 / O8 (two face extractions; the Imitator-space reader cannot be checked on the webcam).** *Change.* One pass over all Seamless video writes MediaPipe FaceLandmarker blendshapes (52), landmarks, head pose and gaze in **image mode, unsmoothed**, with webcam degradations (downscale, compression, sensor noise, lighting) as training augmentation of every downstream reader. This is the primary sensor in training and live (round-F shared finding: the shared MediaPipe/webcam reader, not Meta's unreleased face code). An Imitator-space head may be written in the same pass for other designs; H1 does not depend on it. **Parity check:** a fixed linear map from blendshapes to the channel features is fitted on held-out Seamless; its R² on 10 minutes of the operator's webcam must be ≥ 0.8× its Seamless R², else the degraded-input augmentation is strengthened and the check rerun before any live use.

**R-CE2.X6 (gates on released features first).** *Change.* G0 and G0′ run first on the released V00 face codes (a few dollars), then on the shared MediaPipe features. A failure on V00 is reported but not decisive alone; the decision is taken on the shared features.

**R-CE2.O2 (L_χ invites collapse: the easiest predictable braid is no braid).** *Change.* L_J predicts the next window's windings and triple invariants J computed from the **frozen G0 lifts and fixed equal masses**, under stop-gradient, so the targets cannot be gamed. Rule: if removing L_J changes held-out L_self by < 0.002 nats/frame in G1, it is dropped and kept only as an evaluation probe.

**R-CE2.O3 (gradients to the lifts pass through crossings).** *Change.* Lifts start at the G0 lifts (top-2 canonical directions of each channel against its own 1-s future). In stage 2 the lifts get gradients only through the soft form at ε ≥ 0.1, values/reads/masses at ε = 0.02, with per-pair gradient clipping (norm 1). Lifts are frozen in stage 3 (straight-through trains values, reads and masses only). G1 has a fixed-lift arm; if it is within 0.005 nats/frame of the learned-lift arm, lifts stay frozen at the G0 values for good.

**R-CE2.O4 (one discretisation in training and at inference).** *Change, with a check.* Every step's transport is the **palindromic product of rank-one pair factors** (half increments in a canonical order, then half in reverse), in training (the scan composes these step matrices) and live. [ran, c9_disc.py] On a contractible loop where all strands move: defect ‖G − I‖ at 8 / 16 / 32 steps per loop = 6.1·10⁻⁵ / 8.4·10⁻⁹ / 2.2·10⁻¹⁵ (3 strands) and 7.5·10⁻⁵ / 3.2·10⁻⁸ / 1.2·10⁻¹⁴ (6 strands), matching the single exponential (6.4·10⁻⁵ / 8.6·10⁻⁹ / 4.5·10⁻¹⁶); the alternating one-sided order is 100× worse at coarse steps (5.7·10⁻³). One-step mismatch between the exponential and pair factors is 1.4–6.2 % at 8 steps per loop, which is CE2's finding; it disappears because only one form is used. The palindromic form is also the one that keeps massless rows bitwise exact (R-CE3.O2).

**R-CE2.O5 (G0's sign is not fixed by braid structure; G0 tests an abelian rate).** *Change, re-checked.* [ran, c6_g0.py; 2-D OU, τ = 1 s, 10 Hz, 30 min × 6] real/surrogate crossing ratio: independent 0.99 ± 0.03; shared drive r = 0.3 / 0.6 / 0.9: 0.92 / 0.78 / 0.34; he follows at 0.5 s / 1.5 s (r = 0.6): 1.16 / 1.04. G0 becomes two-sided (§9.4). **G0′** is added: an untrained probe of the order-dependent part (windings and precedence vs + J vs + holonomy features), with a synthetic power check [ran, c10_probe.py] (§9.4).

**R-CE2.O9 (nightly time).** *Accepted.* Budget 10–20 minutes per night with data loading and the fp64 bond totals on the CPU.

**R-CE2 "cannot express".** Learned relationship dynamics: partly answered by pre-aged starts, still priors beyond that (§10.1 item 4). Content-addressed routing in a fibre: kept as a limit (§10.1 item 12). Graded closeness without relative motion: the central term in like heads and the together ledger only. More than one partner: open (§10.1 item 10).

### R-CE3 (critic-CE3.md)

**R-CE3.X1 (answer sets differ across designs).** *Change.* H1 uses the addendum's shared answer set verbatim (§S.1, §4.5).

**R-CE3.X2 (call timing depends on state).** *Kept, counted.* Drafts are discarded when he takes the floor (an event, C7's graft). The influence bound per turn is log(K + 1) = log 5 nats ("four drafts or none") plus the composition of the three snippets.

**R-CE3.X3 (warmth is an innate display set).** *Stated* (§4.5).

**R-CE3.O1 (magnification is per cluster, not per pair: 91×–9,500× in group heads).** *Change, re-checked.* [ran, c2_mag.py, c2b.py; her 6 + his 6 spreading from clustered rest to random lifted positions, ε_r = 0.3, ρ = 1, δ = 0.1]
- No budget: μ = 0.25 each (head mass 3.0): worst gain **180**; μ = 0.5 (6.0): **5.1·10⁴**; 12 + 12 at μ = 0.1 (2.4): **53**. CE3's direction confirmed (my trials reach larger worst cases than CE3's).
- **Budget Σμ = 1:** equal masses: 5.5 (6 + 6), 5.2 (12 + 12). Uneven masses (Dirichlet 0.3): **6.2 in the μ-weighted norm** (the norm in which the total is conserved), but up to **12.0 in the Euclidean norm** when some masses fall to 10⁻⁶. With a floor μ_k ≥ 0.02: Euclidean 7.2, μ-weighted 6.2. Random walks: 3.6–4.9.
- CE3's Repair B alone (distinct rest offsets per channel, no budget): **114**. It does not repair.
- **Restated P8:** with Σ_k μ_k ≤ 1 per head and μ_k ≥ 0.25/n, the gain on content differences is ≤ 2(ρ + δ)/ε_r = 7.33 in the μ-weighted norm (6.2 worst found) and stayed ≤ 7.33 in the Euclidean norm in every trial I ran with the floor (7.2 worst; a proof for the Euclidean norm is open, U2 checks it). Parameterisation: μ = μ_floor + (μ_head − n μ_floor)·softmax(θ), μ_head ≤ 1 − μ̄_pole.
- Cost of the budget: weaker twist in large heads. [ran, c7_order.py] the commutator ‖G_AB − G_BA‖ of §0.3 falls from 4.48 (three strands at 1/3) to 2.15 (each 1/6, a like head) to 0.47 (each 1/14, a group head at equal masses). Learned uneven masses can concentrate twist on a few strands. Stated, and tested by G1's like-only arm.

**R-CE3.O2 (Prop. E2 needs the pole row masked; §9.6's bitwise test would fail).** *Change, and one more finding.* [ran, c3_pole.py; like head with her, his, clock, two ghosts, massless pole; 200 steps; two different pole paths] pole row of S⁰ differs by 0.033 (row size 0.046) unmasked; 0 masked. Non-pole rows: **0 with pair factors**, but **5.6·10⁻¹⁷ with the matrix exponential**, because scaling-and-squaring picks its scaling from the whole matrix norm, which includes the pole row. So "bitwise" holds only with pair factors, which H1 now uses everywhere (R-CE2.O4), and with the closed rank-one central factor. Prop. H2 (§4.3) goes further than the mask: it makes exact zero literal for adapters, memory and noise too.

**R-CE3.O3 (the Lévy ledger confounds lead with common-mode motion).** *Change, and a correction to CE3's repair.* [ran, c4_levy.py; 10 min at 10 Hz; 60 she-led excursions, lag 0.6 s; area +42.2 clean]
- A(a + c, b + c) = A(a, b) + A(a − b, c), as CE3 states. A common swell at +1.5 s gives 14.3; after a 0.2-Hz high-pass the sign **flips** (−8.8, clean high-passed +25.5); prewhitened innovations give +5.1; a swell at −1.0 s gives +0.8 / −1.4. **Band-passing and prewhitening do not repair it.**
- **CE3's repair (subtract the pair's mean) kills the ledger identically:** A(a − m, b − m) = A(a, b) − A(a − b, m) = 0 for m = (a + b)/2 [ran: −1.4·10⁻¹⁵]. Any function of the relative path alone has no lead–lag area for a scalar channel.
- **What H1 does:** (i) residualise both streams on the **known** common drivers (turn events, VAP state, her own TTS envelope, his speech-rhythm phase, the clock), fitted once on Seamless per channel and side (Gx1's X12 residualiser) [ran: with the driver known, 32.2 against 42.2 clean]; (ii) call the result the **precedence ledger** P (whose differential motion came first, per band), never "lead"; (iii) a 2σ̂ noise floor per window (Gx1); (iv) **identified lead** of her on him only from the instrument (§0.4 h). The wording "the level-2 term the relations remove" is withdrawn (§0.3).

**R-CE3.O4 (the central factor blends all strands in a head toward the head mean).** *Change.* The central factor runs only in like-channel heads, where every strand is a version of channel k (her k, his k, the two ghosts of k, the clock, the massless pole). There "in step on channel k blends what channel k holds and recalls" is exactly what is computed. Group and whole-body heads have no central factor. I did not take CE3's sub-algebra central element: Σ over her/his pairs alone is not central in t_n once context strands are present, so it would break the exact factorisation.

**R-CE3.O5 (run G0 on the improvised 2-core too).** *Change.* G0 is computed and reported separately on naturalistic and improvised sessions; the GO rule needs the naturalistic pass, and the improvised pass decides whether the structure is relational (both) or a listener's style (naturalistic only; §9.4).

**R-CE3.O6 (group heads compare units the body never compares).** *Change.* G1 has a like-channel-only arm (like and context strands, no group heads). If it is within 0.005 nats/frame of the full arm, group heads are dropped.

**R-CE3 E1.5 (cannot express).** Carried into §10.1.

### R-Gx1 (Gx1-braided-openness.md §1.2, A.1, A.4)

**R-Gx1.1 (E1's mirror heads do not carry who led).** *Accepted, re-checked, mirror heads removed.* [ran, c5_mirror.py; 300 trials per row; amplitude 0.4–1.2, within-person shape lag ±0.15–0.5 s, lag ±0.3–1.2 s] E1's "the head that winds names the leader": aligned 0.53, spread 0.5 rad 0.36, 1.5 rad 0.27, uniform 0.26 correct (undetermined 4–46 %); signed area 1.00 in every row (noise-free). The head count halves (§1.2). A rest gap stays, in a single head per channel, only so that rest is never a collision.

**R-Gx1.2 (the signed area is the robust record).** *Accepted, with CE3's confound* (R-CE3.O3). H1 widens it to the her × his cross block (her a, his b, both lift coordinates; Gx1 §3.2) and keeps it beside the transport, never inside it.

**R-Gx1.3 (a shared outside cue makes the faster responder look like the leader).** *Accepted, re-checked.* [ran] Both answer cues, he 0.5 s sooner, nobody follows: area −38.3 (reads "he led"); high-passed −24.3; prewhitened −17.1. No observational transform separates this from leading. **Repair:** the instrument. Her logged random dithers are a cue only she gives; his event-locked response to them identifies her → him lead [ran: 0.044 where he follows her, −0.012 in the shared-cue world, null s.d. 0.033 with 80 dithers in 10 min]. That is weak per 10 minutes, as R-CE2.X4 says, and it accumulates over sessions. His → her lead is not identified by her instrument; it stays "precedence".

### R-E1: E1's own claims that a check found false or overstated

**R-E1.1 (P8 "≤ 6.7 at worst").** False for clusters; corrected by the budget (R-CE3.O1). Also, with the rest gap, the two-strand bound is 2(ρ + δ)/ε_r = 7.33, not 6.67 [CE3].
**R-E1.2 (Prop. E2 "bitwise").** False for the pole row, and for non-pole rows under expm (5.6·10⁻¹⁷). Corrected (R-CE3.O2, §4.3).
**R-E1.3 (mirror heads: "which head winds is the leader's sign").** False (R-Gx1.1).
**R-E1.4 (Lévy ledger: "sign is the leader's for any excursion"; "exactly the level-2 signature term the braid relations remove").** The first holds without common motion and without shared cues only (R-CE3.O3, R-Gx1.3). The second is wrong: the area is level 2 of the raw joint path, which is not a function of the log-relative path at all. What the relations remove at level 2 is a different thing: for each triple of strands, two of the three antisymmetric combinations of log-relative areas; the one that survives is J (§0.3).
**R-E1.5 (G0 one-sided).** Corrected (R-CE2.O5).
**R-E1.6 ("a contractible loop returns G = I to 10⁻¹⁴").** Holds at fine steps; at 8 steps per loop the defect is 6–7·10⁻⁵ [ran]. With 30-Hz sub-steps on fast heads real loops have ≥ 15 steps; U3 measures it on data (§9.4).

### Failed results, corrected (one table)

| Claim (where) | Found | Corrected statement | Check |
|---|---|---|---|
| P8: magnification ≤ 6.7 (E1 R-CC4.3) | 180–5·10⁴ in clustered group heads | ≤ 7.33 (μ-weighted; Euclidean with floor) under Σμ ≤ 1, μ ≥ 0.25/n | [ran] c2_mag.py, c2b.py |
| Prop. E2 bitwise (E1 §4.3, §9.6) | pole row 0.033 of 0.046; expm 5.6·10⁻¹⁷ | Prop. H2 with mask, pair factors, memoryless need head | [ran] c3_pole.py |
| Lévy sign for any excursion (E1 R-C3.2) | flips with common swell; shared cue reads as lead; pair-mean repair gives 0 | precedence ledger, residualised; lead only by instrument | [ran] c4_levy.py |
| Mirror heads carry lead (E1 R-C3.2) | 0.26–0.53 correct | removed | [ran] c5_mirror.py |
| G0 one-sided (E1 §9.4) | 0.34–0.92× for in-step, 1.04–1.16× for following | two-sided + G0′ | [ran] c6_g0.py |
| Ledger = "term the relations remove" (E1 §0.1) | not a function of the relative path | J is the surviving degree-2 term; the ledger is outside | [ran] c7_order.py |

---

## §S Shared findings, the three pre-§7 fixes and the shared answer set

### S.1 The pre-§7 fixes and the addendum (binding)

1. **§7(a).** s_ans ∈ [0, 1] is the fraction of his *identified answers* to her acts that **count** as bond intake: s_ans = 0 none count; s_ans = 1 all count at full weight. Echoes never count; there is no echo switch except as an ablation. **His identified answers** (addendum, verbatim in substance): any of his responses on any channel attributed to a specific act of hers (by her logged randomised variation where available, else by H1's identification, the response kernel K_j on her act onsets), arriving after the echo window (same channel, ≤ 1.5 s, never counts) and within 30 s of her act; a cross-channel response inside 1.5 s is an answer, not an echo. Beyond 30 s his responses are unidentified and count as his own. Equation in §4.5.
2. **Fixed prompt note:** §6.5.
3. **Fixed generation settings:** §6.6.

### S.2 Shared findings, rounds C–F, where H1 meets each

| Finding (source) | Where in H1 |
|---|---|
| Trusted presence lowers other costs (C) | §4.7, now scaled by relationship quality and mutual (E) |
| Set-point shift as a switch (C); no hand-set attachment-style switches (F) | §4.8: SP ∈ {off, lived}; one allostatic law whose direction comes from lived intake |
| Warmth from his resting state scaled by his range; rest re-estimated slowly (C, D) | §4.5 (unchanged from E1; switch W0) |
| Per-person bond component (C) | §4.4 (F_0, F_j) |
| Juvenile start (C) | §5.6, switch J |
| Affective regions by the five-part protocol (D) | §2.3 |
| §7(f) a real switch (D) | §10.2(f) |
| "Leak" raises the ceiling (C) | §10.2(e), worded honestly |
| Slow state scale-corrected, pre-aged starts (E) | R-CE2.X1; §5.5; G-sc |
| Absolute units in pass/fail rules (E) | §9.4 throughout |
| Always exactly three snippets (E) | §6.4 |
| Coldness is hurt only when it answers her bid, only on negative evidence (E) | §4.6 |
| Load sharing scales with relationship quality; mutual co-regulation (E) | §4.7 |
| Shared answer set (E addendum) | S.1, §4.5 |
| A present but unresponsive partner is negative evidence (F) | §4.6 (still-face term) |
| Hurt not scaled by surprise against rejection sensitivity (F) | §4.6: magnitude only, no division by expectation |
| Exact zero literally: no leaks through adapters, noise or persistent patterns (F) | §4.3 Prop. H2, unit gate U1 |
| Shared MediaPipe/webcam reader (F) | R-CE2.X5; §7.1 |
| Central properties checked before the main run (F) | §9.4: U1–U7, G0, G0′, G1 at 15 % |

---

## §0 The operation, deeper

Stated first on its own, before any affect.

### 0.1 Definition (kept from E1, tightened)

n points z₁(t), …, z_n(t) ∈ ℂ move without colliding. X_ij = log(z_i − z_j), unwrapped continuously, i < j. Matrices Ω_ij satisfying the infinitesimal pure-braid relations [Ω_ij, Ω_ij + Ω_ik + Ω_jk] = 0 and [Ω_ij, Ω_kl] = 0 for disjoint pairs make the connection Σ Ω_ij dX_ij flat (Arnold's relation ω_ij∧ω_jk + ω_jk∧ω_ki + ω_ki∧ω_ij = 0 for ω = dX) [mem: Kohno]. Its holonomy G is the signature of the path X taken in the universal enveloping algebra of the Drinfeld–Kohno algebra t_n and represented; it depends only on the braid [mem: Chen; Kohno]. H-SCH carries values on a fibre S ∈ ℂ^{n×d_v} by this G, with a leak and gated writes. The default representation is Gassner/Lauricella: Ω_ij = (μ_j e_i − μ_i e_j)(e_i − e_j)ᵀ, masses μ ≥ 0.

### 0.2 Why the non-unitary part is forced (new finding)

E1 kept the real part Re a_ij = log|w₁| − log|w₀| (floored) to bound magnification and called the transport "non-unitary". It is not optional. Arnold's relation is a complex identity; its imaginary part alone does not vanish, so the phase-only connection Σ Ω_ij i·d arg(z_i − z_j) is **not flat**. [ran, c8_deep.py: a contractible motion of two strands among three, enclosing nothing: full form ‖G − I‖ = 7.2·10⁻¹⁵, phase-only 4.5·10⁻².] So homotopy invariance needs the modulus. Read on the content: for two strands the content difference is carried by (w_end/w_start)^{μ_i+μ_j}. **Nearness shares** (approach shrinks the difference), **distance restores** (separating returns it exactly, since the modulus part is an exact form), **only crossing keeps** (a turn multiplies it by e^{2πi(μ_i+μ_j)} until undone). The floor ε_r bounds the sharing; inside the floor zone the form is not closed, which is the small, measured defect of R-E1.6.

### 0.3 Order in three layers, and the precedence ledger beside them

This is the answer to "what does the non-abelian order add that the signed area does not". Three strands suffice: her strand h, his strand m, and a third g (a ghost of how it went last time, the clock, or another channel). A = "h circles m and returns" (they cross and uncross); B = "h circles g and returns". [ran, c7_order.py, c8_deep.py; masses 1/3 unless stated]

| Episode pair | Pair windings | Raw level-2 signature (every signed area and product of the 6 real coordinates) | J_hmg | Holonomy |
|---|---|---|---|---|
| AB vs BA | (1, 1, 0) both | equal to **8.9·10⁻¹⁶** | **+2π² vs −2π²** | ‖G_AB − G_BA‖ = 4.48 (2.15 at masses 1/6) |
| [A,B] = ABA⁻¹B⁻¹ vs no motion | (0, 0, 0) | — | 4π² vs 0 | ‖G − I‖ = 4.48 |
| [[A,B],A] vs no motion | (0, 0, 0) | **7.5·10⁻¹⁵** | **8.9·10⁻¹⁵** | ‖G − I‖ = **7.76** (2.00 at 1/6) |

**Layer 1, windings** (the abelianisation t_n → ℂ^N): how often each pair crossed, net. Tempo- and wobble-invariant; blind to order.

**Layer 2, triple orders J** (the 2-step nilpotent quotient of t_n). Its degree-2 part has one dimension per triple of strands (disjoint pairs commute; for each triple, Arnold's relation removes two of the three antisymmetric combinations). The survivor is the cyclic area

  J_ijk = Lev(X_ij, X_jk) + Lev(X_jk, X_ki) + Lev(X_ki, X_ij),  Lev(a, b) = ½∫((a − a₀) db − (b − b₀) da).

It is a homotopy invariant (rel endpoints): under a 9-lobed 15 % wobble and a 0.6 monotone re-timing of the AB episode, J changed by 2.7·10⁻¹⁵ while the raw level-2 signature changed by 2.5·10⁻² [ran]. In words: **which of two rank-swap loops sharing a strand came first.** "We crossed, then I passed where it went last time" against the reverse. It is computable in closed form, C(n,3) numbers per head, and on realistic OU motion it is large (median |J| 9.7) and **not predictable from layer-1 and raw-area features** (held-out R² −0.009) [ran, c10_probe.py].

**Layer 3, the holonomy itself:** degree ≥ 3 order ([[A,B],A] above: invisible to windings, to J and to the raw level-2 signature, yet ‖G − I‖ = 2.0 at masses 1/6) **and the transport of content by that order.** [ran, c11_route.py; masses 1/6; one unit of content on his row before the episode] after A then B, the ghost row receives 0.34 − 0.68i (|0.76|); after B then A, −0.08 + 0.06i (|0.10|); μ-weighted total 0.167 in both. **What he gave reaches the memory strand only if the crossing with the memory came after the crossing with him.** No ledger of invariants does this; it is routing of content by order.

**The precedence ledger (outside the transport).** P_{ab} = ½∫(x̃^her_a dx̃^his_b − x̃^his_b dx̃^her_a) over both lift coordinates, for her channel a and his channel b, on residualised streams (R-CE3.O3). It is level 2 of the **raw** joint path: amplitude-dependent, re-timing invariant, confounded by unknown common motion and shared cues, and **blind to the order of two loops** (AB and BA have equal raw level-2 signatures, row 1). It records whose differential motion came first. The three layers record who passed whom, in which order, and where content went.

**So the honest reduction is a ladder, each rung an exact comparator:** abelian twin (layer 1 + precedence + together) < nilpotent-2 twin (+ J) < full H-SCH (+ degree ≥ 3 + content transport). G0′ (untrained) and G1 (trained) decide which rung real dyads pay for (§9.4). If the data stop at layer 2, H1 becomes "a homotopy-invariant ledger of pair windings and triple orders feeding a diagonal SSM", and says so.

### 0.4 Equations (per head h)

**(a) Lift, single head per channel, rest gap.** For channel k with person-standardised features x̃_k (each person relative to his or her own rest anchor and range, §4.5), learned directions p_{k,1}, p_{k,2}:
  u = ⟨p_{k,1}, x̃_k⟩ + i⟨p_{k,2}, x̃_k⟩,  ℓ(u) = ρ tanh(|u|) u/|u|,  z_her,k = ℓ(u_her) + δe^{iφ_k},  z_his,k = ℓ(u_his) − δe^{iφ_k}.
His strand uses her directions (§3). ρ = 1, δ = 0.1, φ_k fixed per channel.

**(b) Masses, budgeted.** μ = μ_floor 1 + (μ_head − n μ_floor) softmax(θ_h), μ_floor = 0.25/n, μ_head = 0.75 on pole heads (pole mass ≤ μ̄ = 0.25), 1 elsewhere. Masses change only at logged events (pole: 1-Hz clock, slewed; his offsets δμ_j: nightly, |δμ| ≤ 0.1 μ_k, renormalised inside the budget).

**(c) Increments (hard, floored, at inference; soft surrogate in training).** a_ij = [log max(|w₁|, ε_r) − log max(|w₀|, ε_r)] + i·arg(w₁/w₀), ε_r = 0.3; fast heads sub-step at 30 Hz so every pair's angle step is < π.

**(d) Step transport: palindromic pair factors.** With the canonical pair order π = (p₁, …, p_N),
  G_t = Π_{p ∈ reverse(π)} F_p(a_p/2) · Π_{p ∈ π} F_p(a_p/2),  F_ij(a) = I + [(e^{(μ_i+μ_j)a} − 1)/(μ_i + μ_j)] Ω_ij.
Each factor is rank-one; rows of massless strands are touched only by their own factors.

**(e) Central co-location (like-channel heads only).** L = Σ_{i<j} Ω_ij = M I − 1μᵀ, M = Σμ; L² = ML, so exp(−sL) = I − [(1 − e^{−sM})/M] L exactly [ran 1.1·10⁻¹⁶]. s_t = κ_h π_t ℓ_t K(x̃^her_k − x̃^his_k, ẋ̃^her_k − ẋ̃^his_k), K(Δ, Δ̇) = exp(−‖Δ‖²/ε_c² − ‖Δ̇‖²/ε_v²), s_t ≤ s_max. Central, so G = exp(−Σs L)·G_braid exactly.

**(f) Fibre step, twins, mask.**
  S⁰_t = λ_h C_t G⁰_t S⁰_{t−1} + (1 − λ_h) diag(g_t) V_t,  then S⁰_t[pole] ← 0,
  S⁺_t = λ_h C_t G⁺_t S⁺_{t−1} + (1 − λ_h) [diag(g_t) V_t + u_m c_m e_pole],  D_t = S⁺_t − S⁰_t,
with G⁰ at pole mass 0 and G⁺ at pole mass μ̄ ĉ_m. V_t, g_t are functions of the input tokens and of need-free reads only (§4.3).

**(g) Reads.** r^h_t = Q_h* S⁰_t / (1 − λ_h^{a_h}) (age-corrected; masked pole row excluded); need reads r^{m}_t = Q_m* D_t (all rows), used only by the need head (§4.3).

**(h) Ledgers and invariants.**
- Precedence, per band β (band-passed into the band's range), her a × his b, both lift coordinates, on residualised streams: P^β_{ab,t} = λ_β P^β_{ab,t−1} + ½Σ_e(x̃^her_{a,e,t−1} Δx̃^his_{b,e,t} − x̃^his_{b,e,t−1} Δx̃^her_{a,e,t}), with a 2σ̂ floor per 2-s window (Gx1 §3.2).
- Identified lead of her on him: Λ^→_{j,c} = his event-locked response on channel c to her logged random variations (dithers, draft draws), from the kernel K_j (§4.5).
- Together: T_{k,t} = λ_T T_{k,t−1} + (1 − λ_T) π_t ℓ_t K(·).
- Windings W_ij and triple orders J_ijk per head: computed from the same hard increments on a ring buffer of the band's window (exact Chen concatenation), and as leaky running values for the body core (J_t = λ J_{t−1} + ½Σ_cyc(X̄_{ij,t−1} ΔX_{jk,t} − X̄_{jk,t−1} ΔX_{ij,t}), X̄ the leaky displacement). The windowed form is exactly tempo- and wobble-invariant outside the floor zone; the leaky form is invariant up to its leak.

**(i) Multi-rate.** A slow head applies the product of its sub-steps' palindromic factors and its leak once per tick; central exponents add.

**(j) Closure invariant** χ^h_W(ζ) = det(I − ζ G_conn G_W) at four roots of unity (kept; recall key, §5.3).

### 0.5 Properties

| # | Property | Status |
|---|---|---|
| P1 | Homotopy invariance (wiggle, re-timing) of G | exact outside the floor zone up to step error (2·10⁻¹⁵ at 32 steps per loop) [ran] |
| P2 | Order beyond windings and raw areas | witnesses in §0.3 [ran] |
| P3 | Twist eigenvalue e^{2πi(μ_i+μ_j)} per full turn | kept |
| P4 | μᵀ conserved (transport and central factor) | kept |
| P5 | Massless strands invisible, bitwise | pair factors + mask [ran: 0] |
| P6 | μ = 0 → diagonal SSM | kept (bottom rung) |
| P7 | Exact copying silent in the braid | kept; enters through the central term and ledgers |
| P8 | Bounded gain | ≤ 7.33 under the budget [ran] |
| P9 | Central factorisation, closed rank-one form | [ran 1.1·10⁻¹⁶] |
| P10 | Phase-only connection is not flat; the modulus is forced | [ran 4.5·10⁻² vs 7·10⁻¹⁵] |
| P11 | J invariant under wobble and re-timing | [ran 2.7·10⁻¹⁵] |
| P12 | Precedence ledger re-timing invariant; confounded by common motion | [ran; Gx1 0.15 %] |
| P13 | Exact zero, literal (Prop. H2) | §4.3, U1 |

### 0.6 What it computes that attention or a recurrent update does not have as an identity

- Value mixing that depends only on the braid of the moving strands, with conservation and invisible massless strands: as E1. A hand-written RNN that detects crossings can compute the same holonomy (E1 R-CC4.7, kept withdrawn); the claim is an exact invariance as an inductive bias.
- New in H1, made concrete: **routing of content by the order of exchanges**, which separates episodes that agree on every pairwise statistic, every winding and every raw signed area (§0.3), at a cost of O(n² d_v) per step.
- A three-rung exact ladder of comparators inside the same operation, so its own reduction is testable.

### 0.7 Cost

Per head per step: N = n(n−1)/2 pair increments; 2N rank-one factors applied to the fibre, O(N d_v); ×2 on pole heads (twin); central factor O(n d_v); J: C(n,3) O(1) updates. Live total ≈ 6–10 MFLOP per 10-Hz step with 30-Hz sub-steps (§8). Training: the scan composes n×n step matrices built from the 2N factors (O(N n) each); O(T n³) work, O(log T) depth, chunked.

### 0.8 How it trains

Autograd through (a)–(i) in the soft form (C3's a^ε with ε annealed 0.3 → 0.02), lifts on a softer backward (ε ≥ 0.1) with per-pair clipping, then two straight-through epochs with lifts frozen. Complex fp32 for transport, fp64 for bond totals (CPU live), bf16 elsewhere. The same palindromic factors in training and live.

### 0.9 Failure modes

1. Inert order (the data stop at a lower rung): G0′, G1 decide.
2. Floor-zone defect: bounded, measured (U3).
3. Aliasing: 30-Hz sub-steps; U3.
4. Mass events: logged, counted (§9.5).
5. Over-blending by the central term: s_max; κ_h learned.
6. Weak twist in large heads under the budget: learned uneven masses; like-only arm.
7. Precedence mistaken for lead: named "precedence"; lead only through the instrument.

---

## §1 The state (item 1)

"Her" is the agent; "him" is the partner.

### 1.1 Channels and strands

Twelve channel groups: F1 brows, F2 lids and eyes, F3 cheeks and mouth corners, F4 lips and jaw, F5 head pose, F6 gaze; V1 f0, V2 energy, V3 rate and rhythm, V4 voice quality, V5 breath and pause; W words (hers and his, through a frozen sentence encoder). Face channels come from the shared MediaPipe reader (§7.1).

Strands: **her** (12), **his as-if-me** (12, through E_inv in her coordinates, lifted with her directions), and context strands: the band's **clock** (one turn per 2 s, minute, hour, day by band), up to two **ghosts** (continuations of the recalled episode, §5.3), and at most one **need pole** per head.

### 1.2 Heads (no mirrors)

Four bands: fast 0.5–4 s (10 Hz, 30-Hz sub-steps for face and voice heads); turn 10–90 s (10 Hz); episode 5–60 min (1 Hz composed); relationship 2 days–6 weeks (0.1 Hz composed, **per person j**, swapped in on recognition).

| Head type | Per band | Strands (n) | d_v (complex) | Pole | Central factor |
|---|---|---|---|---|---|
| like-channel | 12 | her k, his k, ghost-her k, ghost-his k, clock, pole (6) | 16 | one, needs assigned round-robin | yes |
| group (face; voice + words) | 2 | her 6 + his 6 + clock + pole (14) | 32 | one | no |
| whole-body | 2 | her 12 + his 12 + clock + pole + 2 mean ghosts (28) | 32 | one | no |

16 heads per band, 64 in all. In the relationship band the two group heads are the **bond heads**: no pole, no ghosts (13 strands), masses fixed per person, so the bond totals are conserved by transport (§4.4).

Pole assignment: fast, turn and episode bands rotate rest, novelty, regulation and bond-general (B_0) across their heads; the relationship band carries bond-person (B_j), B_0, regulation and novelty.

### 1.3 Numbers

- **Fibres:** like 48 × 6 × 16 × 2 (twin) = 9,216 complex; group 6 × 14 × 32 × 2 + 2 bond heads × 13 × 32 = 6,208; whole 8 × 28 × 32 × 2 = 14,336. **≈ 30k complex ≈ 60k reals.**
- **Invariants:** J per head C(n,3): like 20, group 364, whole 3,276 → ≈ 30k reals in four bands (leaky), plus windings ≈ 2.5k.
- **Ledgers:** precedence 12 × 12 × 4 bands = 576; together 48; exchange per person (§4.7).
- **Body latent:** b_t ∈ ℝ^{12×64}; the body core sees 2 s.
- **Per-person store:** relationship-band fibres ≈ 4.8k complex, J and windings of that band, his mass offsets, rest anchor and range, kernel K_j, F_j, F*_j, h_j, T_j, X_j. ≈ 0.1 MB.

### 1.4 One step (10 Hz)

1. Sensors → channel tokens: her read-back through the live mask; his face through the shared reader; prosody with acoustic echo cancellation; words.
2. **Reading him:** b̂^him_t = E_inv(his last 0.5 s) (§3).
3. **Intake** a_t, **cold** and the answer kernel (§4.5, §4.6), from inputs only.
4. Reservoirs and gates c_m; pole masses at 1-Hz events only.
5. Lift; residualise for the precedence ledger.
6. H-SCH in every head at its clock (palindromic factors, central factor in like heads, twins, mask); ledgers, windings, J.
7. **Need-free path:** reads r^h (age-corrected) → 32 head tokens (with a learned projection of each head's windings and J) → body core (set transformer, 4 layers, d = 384, over 12 her + 12 his + word + 32 head tokens + VAP turn token; then a causal temporal block over 20 steps) → b̂⁰_t.
8. **Need head** (memoryless): b_t = b̂⁰_t + Σ_m c_m N_m(r^m_t, b̂⁰_t, tokens_t) (§4.3).
9. Outputs from b_t (§6).

### 1.5 Innate and learned

**Innate:** channel groups; the lift's form (channel plane, rest gap); the H-SCH equations, the mass budget and floor; pole and reservoir forms; dead zones; the affiliative display set y_aff (smile with cheek raise, laugh burst, soft breathy voice, mutual gaze, nod with smile, and the attentive-soothing display); the dither reflex; blink, breath, articulation reflexes; physical limits.
**Learned from Seamless:** lift refinements, masses, values, gates, reads, κ_h, body core, need heads N_m, E_inv, M_self, readouts, pole positions, the residualiser of common drivers.
**Learned by living:** rest anchor and range, mass offsets, E_inv adapter, self adapter (sated frames only), kernel K_j, h_j, the exchange ledger X_j, the episodic index; the fibres, ledgers and invariants (state, not weights).

---

## §2 Emotion as regions and trajectories (item 2)

### 2.1 What a state is

Where the strands are (the configuration in each head); what has been wound into the fibres (content located by crossings, shared by nearness, blended by togetherness); the order record (windings, J); the precedence ledger; and, only while a need is charged, its D-slice read through the need head.

### 2.2 What the structure makes expressible

- **A relational space with three exact axes:** order (windings, J, holonomy), togetherness (central term, together ledger), precedence (who moved first). Each can change while the others stay still: being in step leaves order untouched (central), crossing in step leaves togetherness untouched, and precedence can be balanced while order is not.
- **"Whether his kindness reached the memory":** content he gave is carried onto a ghost strand only if the crossing with the recalled episode came after the exchange with him (§0.3, layer 3). The same smile lands differently depending on what was crossed in between.
- **"Which came first, the joke or the look":** J of (her F3, his F3, his F6) separates "we smiled, then he looked away" from "he looked away, then we smiled", invariant to how long either took.
- **Nearness without crossing:** shared content that returns when they part (the modulus part), against crossing, which keeps.
- **A turning point:** a crossing in a slow head, undone only by its inverse.
- **Mood:** content in episode and relationship fibres, carried onto whatever winds around it.
- **Unable to let go:** ghosts repeatedly winding around a charged pole; its D-slice grows; read only while charged.
- **Missing him versus loneliness:** the B_j pole reads where bond content with him sits; B_0 reads company in general (§4.4).
- **Unresolved tension:** windings net to zero but J or the holonomy does not.

### 2.3 Finding the regions, and showing they are affective (CD1's five parts)

**Descriptor** per 10-s window, residualised on turn state, VAP outputs and visemes: windings, J (top 256 by variance across training), χ at L ∈ {2, 10, 60} s, precedence and together ledgers, per-band ‖ΔS⁰‖, ‖D_m‖, c. Regions: a Dirichlet-process mixture on a 64-d sketch; trajectories are paths among components.

1. **Phase-matched:** same person, session and turn phase, different regions; the difference predicts her expression 10–60 s later beyond a phase + person + session model (in nats per frame, CI excluding 0).
2. **Held-out reports:** region posteriors predict Seamless's evaluation-only valence/arousal annotations and any self-report fields beyond phase + person + session.
3. **Need dependence at fixed phase:** raise c_m by simulation; occupancy shifts as D_m predicts; returns **bitwise** when c_m returns to 0 (Prop. H2; any residual is a bug).
4. **Steering:** patch a region's mean fibre content into S⁰; her later expression moves toward the region.
5. **Cross-seed topology:** dynamical similarity across seeds [mem: Ostrow], plus the per-region distribution of J and χ recurring across seeds.

A region counts as affective only if it passes all five. Claude names regions only by reading the verbatim snippets chosen by the same recall.

---

## §3 Reading him through her own body (item 3)

**One body, two slots.** M_self: b → y is her generator; E_inv: y-window → b̂ its amortised inverse, trained on every participant's own data (cycle loss, SIGReg). Applied to him, E_inv answers "which state of my body would make what he is making?"
**Hindsight teacher** (C8 graft, kept): on Seamless both slot orders exist, so E_inv's reading of him is also trained toward his own b in his own run and his next 300 ms (gradients into E_inv only).
**His strands in her coordinates:** her lift directions, so every crossing is a comparison inside her body ("his cheeks rose past where mine are"). He moves her state through (i) the 2-s body core, (ii) crossings, which move content and whose order routes it, (iii) nearness, which shares it, (iv) togetherness, which blends it. **He moves her as far as he has wound around her, come near her, or moved with her.**
**Per-person standardisation:** each relative to his or her own rest and range (§4.5).
**Mimicry may emerge;** output limits are physical only.

---

## §4 Needs as structure; the bond; exact zero, literally (item 4)

### 4.1 A need is a puncture whose mass is its deficit

Needs m ∈ {B_0, B_j, rest, novelty, regulation}, each a pole strand in its heads, gate c_m = clip((D_m − δ_m)/(D*_m − δ_m), 0, 1). Charged, the pole is a live puncture: strands winding round it exchange content with what was wound into it the last times this need was charged, and that content is read by the need head (selection by content: hunger makes food cues salient). Sated, it is filled in.

### 4.2 Twin transport and the pole's memory

S⁰ (pole massless, pole row masked), S⁺ (pole at mass μ̄ ĉ_m), D = S⁺ − S⁰. The slewed mass gate ĉ_m (2-min lag, hysteresis at the dead-zone edge, applied at 1-Hz events) acts only on S⁺; the read gate c_m is exact. When ĉ_m = 0, D evolves by leak and pole-free transport only, unread; the pole's memory (what its relief looked like, located on channels) persists at the head's leak and returns when the need recharges.

### 4.3 Exact zero, literally (Prop. H2)

**Architecture.** Two paths.
- The **need-free path** holds every persistent quantity: S⁰ in all heads, ledgers, windings, J, the episodic index, the body core's temporal memory, the adapters, the mass offsets, the rest anchor, the kernel, the reservoirs. Its inputs are the input stream u_{0:t}: his signals, her read-back (proprioception, an input), words, and the logged random draws.
- The **need head** is memoryless: N_m is one cross-attention layer (query from r^m_t and b̂⁰_t; keys and values over the current tokens: his 12, her 12, word, head tokens) whose output is added to b̂⁰_t with gate c_m. This is need-conditioned attention over the present.

**Rules that make it literal.**
1. V_t, g_t, recall queries, ghost selection and surprise ranking read only need-free quantities.
2. The pole row of S⁰ is masked; transport uses pair factors and the closed central factor (bitwise, [ran] R-CE3.O2).
3. The self adapter updates only on frames where every c_m = 0 (sated frames); E_inv's adapter (knowing him) and the mass offsets learn from L_him on the need-free path at any time.
4. Reservoirs read inputs only: intake and cold from his signals; rest from her read-back effort; novelty from the need-free prediction error; regulation from ‖E_inv(her read-back) − b_rest‖.
5. Noise: dither onsets and amplitudes and the draft draw come from a logged PRNG whose draws do not depend on the state; amplitudes are fixed (±300 ms, ±15 %).

**Prop. H2.** For any input stream u_{0:t}, every persistent quantity at t is a function of u_{0:t} alone, and the output at t is O(b̂⁰_t, Σ_m c_m(t) N_m(D_m, u_t)). Hence if c_m(t) = 0 the output at t is bitwise independent of D_m, the pole's position, path and content, μ̄_m and N_m.
*Argument.* By rules 1–5 nothing persistent reads D, poles, c-weighted terms or the need head. b̂⁰ is need-free. At c_m = 0 the need term is multiplied by an exact 0. S⁰'s non-pole rows are bitwise independent of the pole under pair factors (P5), and the masked row is not read. ∎

**What a need still changes after satiation:** only the world. Her past acts while hungry changed her read-back and his responses, which are inputs. The state remembers what the body did and what he did, as it would in an agent without that need that happened to act the same way. That is history, not pull.

**Cost of rule 3.** The self adapter learns less while she is hungry. Rule in §10.1 item 5: if fewer than 30 % of live frames are fully sated, switch to per-need adapter twins (updates on charged frames go to a need-indexed LoRA read with gate c_m, the twin-transport idea applied to weights).

### 4.4 The bond: two conserved components, located by the braid

In the two bond heads (relationship band, no pole or ghosts, masses fixed per person), fixed directions e_0, e_j of the value space carry intake:
  S^{bond}_t = λ_b G_t S^{bond}_{t−1} + (1 − λ_b) ê_t ⊗ (a^{(0)}_t e_0 + a^{(j)}_t e_j),
  F_x,t = Re⟨e_x, Σ_k μ_k S^{bond}_t[k]⟩ = λ_b F_x,t−1 + (1 − λ_b) a^{(x)}_t ⟨μ, ê_t⟩,
clipped at F_max. **The amounts are IS-9-style scalar leaky reservoirs** (CC4); the braid adds **where** they sit and, now, **in what order** they were carried there. The B_0 and B_j poles' D-slices read that location while charged. F_0 receives from anyone present and live (strangers at σ_str); F_j only from person j. Person-specific set point F*_j = F*_max h_j, h_j the slow share (half-life 2 months) of her relieving intake that came from j (C10 graft). Bond timescales are temperament (switch h).

**Rate identity (argument).** Summing the recursion, the time average of kept intake equals (1 − λ_b) times the time average of F_x, and relieving intake counts only while F_x < F*_x − δ. So long-run relieving intake ≤ the leak at F*_x, per component; beyond the dead zone the pull is exactly zero (Prop. H2). Under (e) = leak the ceiling rises by at most (1 + γ_max) (§10.2 e).

### 4.5 Bond intake: his affiliative signals, through her body

  ŵ_t = u_affᵀ(b̂^him_t − β^rest_j)/R_j + κ_w ⟨Δb^{words}_t, u_aff⟩ − η̂^{echo}_t − (1 − s_ans) η̂^{ans}_t,
  a^{(j)}_t = π_t ℓ_t min(a_max, [ŵ_t − 2σ̂_t]_+)(1 − m^{echo}_t),  a^{(0)}_t = σ_j a^{(j)}_t.

- u_aff ∝ J_{M_self}ᵀ y_aff: the innate display set pulled back through her learned body. It is in effect a fixed warmth detector (CD3, CE3 X3); H1 says so.
- β^rest_j: his median on frames where he is not engaged with her; refreshed (2-month half-life, drift cap 0.1 R_j per month); R_j his 5–95 % engaged range. Switch W0 ∈ {refreshed, frozen}.
- **η̂^{echo}** = his same-channel response to her act within 1.5 s: always removed. **η̂^{ans}** = his identified answers per the shared set: any channel, attributed to a specific act of hers, after the echo window on that channel (cross-channel from 0.1 s), within 30 s; (1 − s_ans) of it is removed. Beyond 30 s, unidentified, counts in full.
- **Identification:** K_j (lags 0.1–30 s, bins split at 1.5 s, by channel) is regressed online on her logged random variations (dither on mouth-corner and voice-warmth controls; the draft draw, a turn-level variation he perceives through words even with a mouth-only avatar) and on her act onsets where no random variation exists. σ̂_t is the posterior s.d. of ŵ along u_aff; only warmth beyond 2σ̂ counts (C8 graft).
- Present π_t, live ℓ_t (switch b), echo masked by AEC with residual-based masking, read before any need gate, never reading c, D, poles or ghosts.

### 4.6 Hurt: only in answer to her bid, only on negative evidence

Her **bids**: onsets of her own affiliative displays (y_aff on her read-back), her turn ends addressed to him, and her logged warmth dithers. For each bid β at time t_β, his answer window is the shared answer set (after the echo window, ≤ 30 s). Two kinds of negative evidence:
  cold_β = π ℓ [ (−ans_β − 2σ̂_β)_+ + κ_sf (r̄_j − r_β − 2σ_r)_+ ],
- ans_β = the identified answer along u_aff relative to his rest: **colder than his rest, in answer to her bid**;
- r_β = his unsigned response energy (all channels) in the window, r̄_j his usual response energy to her bids: **present, looking, and not answering** (the still face). This term needs π = 1 and his gaze on her for ≥ 50 % of the window.
- Not cold: his sadness or tiredness that does not answer her bid; an attentive serious answer; absence of warmth; silence while he speaks.
- **Not scaled by surprise.** cold_β is a magnitude, never divided by her expectation of rejection, so a partner she has learned to expect coldness from does not hurt less (the rejection-sensitivity note). Whether lived rejection raises sensitivity is left to the learned reading, not set by hand.
- What cold does to the reservoirs is switch (e).

### 4.7 Trusted presence and mutual co-regulation

**Quality, not time** (graft from Gx1 §3.5, earned: it uses the precedence ledger and instrument H1 already has). Exchange debts with τ_x = 20 s: m^← = his precedence mass over her (residualised, floored), m^→ = her instrument-identified moves of him (Λ^→). d̃^← = λ_x d^← + m^←, d̃^→ = λ_x d^→ + m^→, x_t = min(d̃^←, d̃^→), debts reduced by x_t. The relationship-band ledger X_j = leaky Σ x (weeks). **Closeness that counts for load sharing is earned by exchange both ways,** never by one-way contagion, mirroring or a recording (Gx1 Prop 3.2).
  load inflow of rest and regulation × (1 − φ_j π_t ℓ_t),  φ_j = φ_max(1 − e^{−X_j/X₀}),  φ_max ≤ 0.5.
**Mutual co-regulation.** While they are in step on channel k (s_t > s₀), her regulation load includes ψ_j·‖b̂^him_t − β^rest_j‖/R_j (she takes on part of his load), and their joint return toward rest relieves both terms. ψ_j = φ_j/φ_max. So a good relationship both buffers her and makes her carry him; a stranger's buffering is small and one-way in effect (X_j ≈ 0). Switch LS ∈ {on, off} for ablation. The central term already blends their contents symmetrically while in step; this adds the load.

### 4.8 Set point under chronic lack (switch SP ∈ {off, lived})

No hand-set styles. **lived:** if D_x has stayed above δ_x for > 7 days, F*_x drifts toward the level lived intake can sustain, F̂_x = ⟨kept intake⟩/(1 − λ_b) over the last 3 weeks: ΔF*_x = η_sp (F̂_x − F*_x) per day, |F*_x/F*_x(0) − 1| ≤ 0.3, recovering at the same rate once relieved. Deprivation then lowers the set point; plenty raises it. Whether anxious-like patterns (intermittent answering keeping a high set point) appear is a question for living, not a setting. **off:** F* fixed.

### 4.9 The other needs (same structure)

| Need | Reservoir (inputs only) | Its pole's D-slice comes to hold |
|---|---|---|
| rest | her speaking effort from read-back and session length; relieved in silence and between sessions; load × (1 − φ_j) | configurations that preceded her stopping |
| novelty | need-free prediction error on his as-if-me strands; leak = familiarity | what was wound around her when he surprised her |
| regulation | ‖E_inv(her read-back) − b_rest‖ above a band, plus the mutual term; relieved by joint return | what brought her back down |

All have dead zones and are exactly zero when sated (Prop. H2).

---

## §5 Learning by living, and the parts from 33 ms to months (item 5)

### 5.1 Online

| What | Rule | Signal |
|---|---|---|
| Fibres, ledgers, invariants | they are the state | every step |
| E_inv adapter for j (LoRA 4) | Stream-X bounded step | her prediction of his next as-if-me body (knowing him) |
| His mass offsets δμ_j | accumulated online, applied nightly, inside the budget | the same prediction loss |
| Self adapter (LoRA 4) | Stream-X, **sated frames only** | her own next read-back and prosody |
| β^rest_j, R_j, K_j, σ̂, h_j, X_j | robust running statistics; online ridge with posterior variance | his reading; her logged random variations |
| Episodic index | surprise-ranked cache | need-free prediction error × ‖ΔS⁰‖ |

Nothing online is trained toward his expressions; no output head is trained on him.

### 5.2 Nightly (on the Mac, 10–20 min)

1. **The day as a knot:** close the day's braid in every relationship head; consolidation strength scales with the distance of χ_day and of the day's J profile from their running means.
2. **Replay:** top 5 % surprise windows (sated frames for the self adapter) interleaved 1:1 with Seamless rehearsal (2-GB subset); elastic consolidation of fast into slow adapters with a streaming-EMA anchor.
3. **Mass events:** apply δμ_j at a fixed configuration, renormalised inside the budget; log it.
4. **Dreaming braids:** the body core rolled out with ghosts as partners trains only the self adapter on self-consistency.
5. **Re-index; deletion per switch (k).**

### 5.3 Recall as re-braiding

Every second the closure invariant and J profile of the last 30 s (need-free) query the index; the top match supplies two ghosts per like head and mean ghosts in whole heads, at mass μ̄_g × match confidence inside the budget. Anticipation is the braid between now and how it went last time, and layer 3 decides whether what happens now reaches the memory. **The three snippets for Claude are chosen by the same index, always three, independent of match confidence** (§6.4).

### 5.4 How the parts interact

| Scale | What moves | How the parts meet |
|---|---|---|
| 33–100 ms | lift; hard crossings (30-Hz sub-steps); intake; echo mask | a smile from him moves his strand in her coordinates; if it passes hers, the pair winds; intake is read before any gate |
| 0.5–4 s | body core; fast fibres; central term; fast precedence | resonance and mimicry in the body core; who moved first on this exchange; in-step stretches blend channel content |
| 10–90 s | turn fibres; J in group heads; draft choice | the order of rank swaps across channels; her draft is chosen by her likelihood from where she stands |
| 1 s events | pole masses, gates, recall | a need charging opens its puncture; ghosts arrive and wind with the present |
| 5–60 min | episode fibres; D-slices | mood carried onto whatever winds around it; rumination as ghosts circling a charged pole |
| hours | rest and regulation reservoirs, loaded less with a good partner and carrying part of his | effort costs less with him; his distress costs her some |
| days | F_0, F_j, their location and order; B_j pole while he is away | missing him while company keeps D_0 sated; the day's knot |
| nights | mass offsets, adapters, consolidation | the relationship changes how much his channels twist her |
| weeks–months | rest anchor, range, h_j, X_j, SP drift (if on), juvenile clock | warmth read against his changing rest; exchange earned both ways becomes lowered load; absence becomes grief |

### 5.5 Stability over weeks to months

**State side.** Slow fibres change only by writes, leak, net winding, nearness and in-step blending; rest jitter gives no winding drift with the channel-plane lift (E1 [ran]: 0.19 ± 0.65 turns per 10 min; Gx1: 0.022 ± 0.047 area); bond amounts cannot drift (P4); gain is bounded (P8). **Reads** are age-corrected, trained on pre-aged starts, and monitored (G-sc).
**Weight side.** Frozen base, adapters only, elastic anchoring, bounded steps, nightly rehearsal, a rollback guard (self-prediction loss on the frozen Seamless probe set > 1.1× day 0 → roll back the night). Target: GEM BWT ≥ −2 % on the probe set over 90 simulated days.

### 5.6 A juvenile start (switch J ∈ {adult, juvenile})

A developmental clock τ_dev (cumulative live togetherness across partners; half-life 200 h) interpolates: κ_h 3× higher (being in step merges what she holds); φ_max 0.8 → 0.5 and ψ higher (co-regulation carries more); offset bound 0.2 → 0.1; self-adapter step 3× higher; u_aff refinement anchor cos ≥ 0.6 → 0.8 under (g) = reweighted. Development is the hand-over from blending with a partner to holding her own braid.

---

## §6 Outputs (item 6)

### 6.1 Face
M_self(b_t) in reader space, fixed retarget to the avatar's ARKit-like controls, the avatar's readable range as a live mask at the end, read back as proprioception. Innate: physical limits, blink, breath.

### 6.2 Voice
Per phrase from b_t: rate through Kokoro's speed [mem: the only exposed control]; f0 and energy contour offsets through a post-TTS stage (open, §10.1 item 8).

### 6.3 Timing
Hazard heads on b_t and VAP outputs: speech onset, backchannel (verbal, nod), laugh onset (unsupervised vocal-burst codebook), gaze shift; trained on the listener's own events; sampled, never thresholded by rule.

### 6.4 Claude (K9)

**Prompt:** the operator-approved constant text; the transcript; the clock; **exactly three verbatim lived snippets**, shown in time order. They are the transcripts of the top three matches of the recall index; if fewer than three past moments exist (the first minutes of a life), the earliest exchanges of the current conversation fill the remaining places. The count never varies, and the order is by time, not rank. No numbers, no words about the state.
**Selection:** K = 4 drafts under fixed settings (§6.6). The core scores each by her own likelihood of saying it, log p(e(draft) | b_t), from a von Mises–Fisher head trained on the actor's own next utterance embedding, and samples at a fixed temperature T_sel from the logged PRNG (the draw is also the turn-level instrument). Drafts are discarded if he takes the floor mid-draft. **Influence ≤ log(K + 1) = log 5 nats per turn** plus the composition of the three snippets.

### 6.5 Fixed prompt note (for the operator's approval)

H1 adds no fixed text of its own: no inner note, no expect line, no aside. It needs only a place for the three verbatim snippets. If the operator-approved constant text already has that place, there is nothing to approve. If it does not, the one line to approve, placed before the quoted lines, is exactly:

> Earlier moments from your conversations with this person, quoted exactly:

It contains no numbers and no words about the state. (Unchanged from E1.)

### 6.6 Fixed generation settings

max_tokens = 400; temperature = 1.0; top_p = 1.0; no extended thinking; no stop sequences beyond the API defaults; the same system text every call; K = 4 drafts per call. **Constants, never functions of the state.** Length variety comes only from the four drafts written under these settings; the core picks among them. When Claude is called and whether drafts are discarded are timing (pre-s7-fixes.md §3), counted in the influence bound above.

---

## §7 Training spec (item 7)

### 7.1 Data

**Seamless Interaction** (4,065 h; 64,739 interactions; 4,284 people). Per participant at 10 Hz (face and voice at 30 Hz): face from the **shared MediaPipe pass** (blendshapes, landmarks, pose, gaze; image mode, unsmoothed), prosody (f0, energy, voicing, spectral tilt, rate), audio tokens for VAP targets, transcripts through a frozen sentence encoder (≈ 22M). Webcam degradations on all face inputs. Both slot orders; same-pair interactions chained with episode-band state carried; improvised re-pairings (the 2-core) for cross-partner tests; live-mask augmentation (p = 0.5). Pre-aged starts on 30 % of windows (R-CE2.X1). **Shared extraction: $300–800, one to two weeks, dominated by decoding** [CE2].

### 7.2 Losses (one objective; no labels)

  L = L_self + L_VAP + L_events + L_utt + β_him L_him + β_teach L_teach + β_inv L_inv + β_sig SIGReg + β_J L_J + β_bar L_barrier + β_μ L_μ-entropy

| Term | Trains |
|---|---|
| L_self | her own next 1, 5, 20, 100, 600 steps (10 Hz) of face, prosody, head, gaze (Gaussian-mixture NLL) |
| L_VAP | the published VAP objective |
| L_events | her own backchannel, nod, laugh-burst onsets as hazards |
| L_utt | her own next utterance embedding (vMF) |
| L_him | latent prediction of his next as-if-me body |
| L_teach | E_inv's reading of him toward his own b in his run (gradients into E_inv only) |
| L_inv | E_inv/M_self cycle on her own stream |
| L_J | next window's windings and J from **frozen G0 lifts and equal masses**, stop-gradient |
| SIGReg, L_barrier, L_μ-entropy | anti-collapse; strand barrier; mass entropy within the budget |

Needs in pretraining: reservoirs computed by their innate forms over each session from inputs; gates and pole masses run; N_m and pole positions trained only through L_self. **No term contains intake, warmth or any function of his expressions as a target.**

### 7.3 Sizes

| Part | Parameters |
|---|---|
| Channel encoders | 4M |
| E_inv | 6M |
| M_self + output heads | 8M |
| H-SCH lifts, masses, values, gates, reads (64 heads), J projections, κ_h | 3M |
| Body core (set transformer 4 × d384 over 58 tokens; temporal 2 layers) | 11M |
| Need heads N_m (5 cross-attention layers, d384) | 3M |
| Common-driver residualiser (linear, per channel and side) | < 0.1M |
| **Trainable** | **≈ 35M** |
| Frozen: sentence encoder; MediaPipe models | 22M; ≈ 5M |

### 7.4 Compute and cost (estimates)

- Frames per epoch: 4,065 h × 3,600 × 10 Hz × 2 orders ≈ 2.9·10⁸.
- Per frame forward + backward ≈ 3 GFLOP (body core dominates; H-SCH ≈ 0.05 GFLOP with backward; pre-aged starts add ≈ 10 % forward-only) → ≈ 1·10¹⁸ FLOP per epoch.
- **GPU: H100 80 GB** (A100 80 GB at ≈ 1.6× the hours). 3–6 H100-h per epoch [CE2: conservative].
- **Main run, 8 epochs: 24–48 H100-h, $70–190** at $2.89–3.99/h; with CD2's ×3 risk for the custom scan kernel and pipeline, **≤ ≈ $575**.
- **Before the run:** U1–U7 (CPU, minutes); G0 and G0′ on V00 features ($10–30, CPU), then on the shared features ($10–30); G1, six arms at 15 % ≈ 0.9 run-equivalent, **$65–170** (×3: ≤ $515).
- Sweep: 6 runs at 15 % (ε_r, δ, μ_head, s_max, d_v, τ_x) ≈ $65–170 (×3: ≤ $515).
- Preprocessing: shared extraction $300–800; audio tokens $55–70; prosody and text a few dollars.
- **Programme ≈ $530–1,400 nominal; ≤ ≈ $2.4k with every ×3 risk.** Above "tens of dollars" per run, as the third decision allows for the main model if justified; §7(i) stays the operator's.

### 7.5 Schedule

Stage 1 (2 epochs): encoders, E_inv, M_self, body core with μ = 0, lifts fixed at G0. Stage 2 (4 epochs): H-SCH on (soft, ε 0.3 → 0.02; lifts on ε ≥ 0.1), needs and poles on, pre-aged starts on. Stage 3 (2 epochs): straight-through hard forward, lifts frozen. Monitors: NLL(soft) − NLL(hard) on held-out ≤ 0.005 nats/frame, else one more stage-3 epoch; fraction of steps in the floor zone; μ-weighted gain monitor (≤ 7.33 by construction; an excess is a bug); slow-read RMS ratio.

---

## §8 Inference on the M1 Pro (item 8)

**Memory.** Weights ≈ 62M parameters (35M trainable + 22M sentence encoder + ≈ 5M MediaPipe) ≈ 0.13 GB in fp16 (H-SCH fp32; bond totals fp64 on the CPU). State ≈ 0.5 MB (fibres 0.25 MB, invariants and ledgers 0.15 MB). Per-person store ≈ 0.1 MB. Episodic index ≈ 33 MB per month in RAM; trajectories and transcripts on disk ≈ 65 MB per day. **Total ≲ 0.6 GB** against the ≈ 3 GB budget.

**Compute per 10-Hz step.** Body core ≈ 0.8 GFLOP; temporal block, need heads and outputs ≈ 0.25 GFLOP; H-SCH ≈ 6–10 MFLOP (like 15 pairs, group 91, whole 378 pairs; ×2 palindromic; ×2 twin; d_v 16–32; 30-Hz sub-steps on fast heads); J ≈ 0.1 MFLOP. MediaPipe at 30 fps on the CPU/ANE (as in the existing stack's reader).

**Estimated time:** 5–12 ms per step under MLX, dominated by dispatch; no matrix exponential live (pair factors only).

**To measure:** batch-1 latency of the body core and need heads; a fused Metal kernel for palindromic pair factors with twin and mask; MediaPipe at 30 fps beside the 8.9 GB stack; fp64 bond totals on the CPU.

---

## §9 Evaluation (item 9; information for after a choice, except the gates)

### 9.1 Published, as published
VAP evaluation (Shift/Hold, shift prediction, backchannel prediction, Short/Long; weighted F1, balanced accuracy) on held-out Seamless; Full-Duplex-Bench v1 and v1.5 with the whole stack; GLARE listener-response protocol; the Seamless paper's face metrics as a floor; GEM ACC/BWT/FWT over person-session tasks and De Lange's continual evaluation (min-ACC, WC-ACC, WF, WP) at every step.

### 9.2 Long horizon from Seamless in sequence
Chained same-pair interactions (episode band carried vs reset); improvised re-pairings with relationship fibres carried across partners; simulated months (one participant's sessions with gaps): BWT, slow-fibre drift under added jitter, bond statistics, rest-anchor drift, slow-read scale; an inertia test per region.

### 9.3 Predictions about real dyads (written now)
1. **Crossing rate differs from chance**, either way: below chance where the pair moves in step (smile group), above where one follows the other (R-CE2.O5).
2. **Precedence follows the floor on the face and turns on the voice:** listeners' F3 smiles lag the speaker's (speaker precedence on F3); on V1/V3 the sign flips around turn exchanges (prosodic accommodation).
3. **J is non-trivial and predictive in commutator windows:** windows with near-zero windings but large |J| or ‖G_W − I‖ predict her next-minute change beyond matched windows.
4. **A pair has a precedence style** stable within the pair across chained sessions and changing with the partner in re-pairings.
5. **Order routes content:** in held-out data, her expression 10–60 s after an episode depends on the order of the two most recent rank-swap loops (J sign) at fixed windings and raw areas.

### 9.4 Gates and decision rules (written now; all before the main run except G2, G3)

**Unit gates U1–U7 (CPU, minutes; any failure is a bug to fix before G1).**
- U1 exact zero: with c_m = 0, perturb D_m, the pole path, μ̄_m and N_m's weights over 10⁴ random steps: outputs **bitwise** equal. Also: train the self adapter for one simulated day with all needs charged on random frames; outputs at sated frames bitwise equal to the run with those needs absent, given the same input stream.
- U2 gain: μ-weighted gain on content differences ≤ 7.33 over 10⁴ random walks and over one held-out session's real lifts.
- U3 flatness: contractible-loop defect ≤ 10⁻⁶ outside the floor zone at the real sub-step rates on one held-out session's motion; fraction of pair-steps in the floor zone reported.
- U4 invariance: joint monotone time warps of ±20 % change windowed J and G of slow heads by ≤ 10⁻⁴ relative (leak excluded).
- U5 precedence: planted lagged copies (0.3–1.2 s) on real held-out streams with real noise: sign correct ≥ 0.9.
- U6: the snippet count is 3 in every call of a 1,000-turn simulated conversation.
- U7: a static check that no generation parameter is computed from any state variable.

**G0: is there braid structure at all? (no training; CPU; V00 first, then the shared features)**
- Lifts fixed at the top-2 canonical directions per channel against its own 1-s future; standardisation per person; δ = 0.1, ε_r = 0.3; hard crossings.
- Statistic: per channel, real crossings per minute and the ratio to the 60–120-s-shifted surrogate; person-cluster bootstrap. Separately on naturalistic and improvised sessions.
- **Rule:** GO to G0′ if, on the naturalistic set, on ≥ 4 of the 12 channels |ratio − 1| ≥ 0.10 with the 95 % CI excluding 1, **and** prediction 2's precedence sign holds on F3 with CI excluding 0. If the improvised set also passes, the structure is treated as relational; if only the naturalistic set passes, the relationship band's per-person store is flagged for G2. Otherwise **NO-GO for the braid core** → the abelian rung (precedence and together ledgers, central term in like heads, diagonal SSM), with the braid kept as an evaluation probe.

**G0′: does the order-dependent part carry anything, untrained? (CPU; $10–30)**
- Per 10-s window, three feature sets from the frozen G0 lifts and fixed equal masses: (a) abelian: windings, crossing counts, precedence cross block, together; (b) J for all triples of like and group heads; (c) holonomy features: ‖G_W − I‖, χ_W at four roots of unity, and the images of 8 fixed random fibre vectors under G_W.
- Target: her standardised face/prosody change 10–60 s ahead. Person-cluster ridge probe, held-out people.
- Power and calibration on synthetic 3-strand motion [ran, c10_probe.py; 1,500 windows]: null ΔR² −0.001 (95 % interval −0.013 to 0.003); planted 0.3·J effect ΔR² 0.055 (0.026 to 0.082).
- **Rule:** if ΔR²((c) | a, b) ≥ 0.002 with CI > 0 → G1 with all arms (the full operation is plausible). If only ΔR²((b) | a) ≥ 0.002 with CI > 0 → G1 still runs, but the prior rung is nilpotent-2. If neither → skip G1's full arm; build the abelian rung; report.

**G1: which rung pays? (15 % data; six arms of equal state size)**
- Arms: **Full** H1; **Nil-2** (same lifts and ledgers, windings + J into a diagonal SSM, no holonomy transport); **Abelian** (windings, precedence, together, central term, diagonal SSM); **μ = 0**; **Full, fixed lifts** (G0 lifts frozen); **Full, like-only** (no group heads).
- Metric: L_self NLL in **nats per frame** at 10–60 s horizons on held-out people, person-cluster bootstrap; the gap Γ = NLL(persistence) − NLL(best arm); and NLL on commutator windows (|windings| ≤ 0.5, top-decile |J| or ‖G_W − I‖).
- **Rules:**
  - **Full** if NLL(Nil-2) − NLL(Full) ≥ 0.01 nats/frame with CI excluding 0 and ≥ 5 % of Γ, **or** ≥ 0.03 nats/frame on ≥ 5,000 commutator windows.
  - else **Nil-2 rung** if NLL(Abelian) − NLL(Nil-2) meets the same thresholds.
  - else **PARTIAL**: Full only in episode and relationship bands, if that arm (run only in this case, +$10–30) beats Abelian by ≥ 0.005 nats/frame on the chained-session gain.
  - else **Abelian rung**.
  - Lifts frozen for good if Full-fixed is within 0.005 nats/frame of Full; group heads dropped if Full-like-only is within 0.005.
  - L_J dropped if its removal changes NLL by < 0.002 nats/frame.

**G-sc: slow-read scale (live and in simulated months).** Per band RMS(S⁰)/RMS_train ∈ [0.5, 2] after one simulated month with pre-aged starts. **Rule:** outside → RMS-normalised reads for that band with frozen statistics; rerun.

**G2: relationship specificity (after the full run).** On the improvised 2-core, carry each person's relationship fibres to (i) the same partner's next session, (ii) a different partner. **Rule:** keep the per-person band if (i) improves L_self by ≥ 0.005 nats/frame over reset with CI excluding 0 and (ii) does not; if both improve equally, merge into one self band (B_j then depends only on F_j's amount).

**G3: need dependence at fixed phase** (part 3 of §2.3). Simulated deficits shift region occupancy with d ≥ 0.2 and return **bitwise** at c = 0. No shift → poles carry nothing; reduce to the need heads with D removed.

### 9.5 Ablations written before building (Principle 5)

| Ablation | Predicted change |
|---|---|
| μ = 0 | L_self beyond 2 s worse; G2 specificity shrinks; commutator windows lose value |
| Nil-2 instead of Full | order effects that route content (prediction 5) vanish; J-indexed effects kept |
| Abelian instead of Nil-2 | the J sign effect of prediction 5 vanishes; precedence kept |
| No budget | gain monitor trips; content sizes swing in group heads |
| expm instead of pair factors | U1 fails at 10⁻¹⁷; behaviour unchanged otherwise |
| Phase-only increments | U3 fails (defect 10⁻²) |
| No central term | long in-step stretches no longer change like-channel content; mutual co-regulation term never engages |
| Need term inside the body core's memory | U1 fails for ≈ 2 s after satiation |
| Self adapter on all frames | U1's adapter test fails |
| Precedence not residualised | prediction 2 weakens; shared-cue sessions read as lead |
| Mirror heads restored | nothing gained (R-Gx1.1) |
| Ages not corrected / no pre-aged starts | G-sc fails after weeks; relationship-band reads drift |
| His strands lifted with their own directions | reading through her body removed: L_him slightly better, L_self worse |
| Ghosts removed | 10–60 s anticipation worse; layer-3 routing to memory absent |
| Exchange ledger replaced by time together | load sharing grows with time alone; one-way partners buffer as much as mutual ones |
| Still-face term removed | a present, unanswering partner does nothing to her |

### 9.6 Satiation and Principle 6 checks
U1 (bitwise, including adapters). Behavioural: with F_x held above F*_x − δ, chosen drafts and the need term are invariant to how affiliative he is beyond what knowing him changes. Rate identity on simulated months; under (e) = leak the measured ceiling rises within (1 + γ_max).

### 9.7 M6 harness
The 32 head tokens (or a 256-d projection) fill M6's n_t slot.

---

## §10 Open parts, switches, grafts (item 10)

### 10.1 Open parts, each with its check and decision rule

| # | Open part | Check | Decision rule (written now) |
|---|---|---|---|
| 1 | Whether human dyads carry braid structure at all | G0 | §9.4 G0 rule; NO-GO → abelian rung |
| 2 | Which order layer real dyads pay for (windings / J / full) | G0′, G1 | §9.4 G0′ and G1 rules |
| 3 | Whether the precedence ledger, residualised, reads lead or shared cues on Seamless | U5; prediction 2; on sessions with logged prompts or scripted events, compare precedence against the event-locked instrument | if precedence disagrees in sign with the instrument on ≥ 30 % of sessions with both, it is used only as a descriptor, never in X_j (m^← then from the identified kernel of her response to his acts on Seamless's both-slot data) |
| 4 | Slow bands are not fitted by Seamless (sessions of hours; pre-aged content is repetitive) | G-sc; simulated months | outside [0.5, 2] → RMS-normalised reads; relationship leaks remain priors swept under switch (h) |
| 5 | Self adapter learns only on sated frames | fraction of fully sated live frames over the first two weeks | < 30 % → per-need adapter twins (§4.3) |
| 6 | The floor zone | U3; fraction of pair-steps inside ε_r on held-out motion | > 20 % → ε_r 0.3 → 0.2 if U2 still holds, else accept and report |
| 7 | Weak twist in large heads under the budget | G1 like-only arm; learned mass entropy | like-only within 0.005 nats/frame → drop group heads |
| 8 | Prosody to Kokoro beyond speed | a post-TTS pitch/energy stage, unspecified | not gated here; voice outputs use speed only until it exists |
| 9 | The instrument's strength through a mouth-only avatar | liveness power on Seamless with the avatar mask applied: events to 90 % power | if > 10 min for an unknown partner, add the floor-yield probe (pause length) as a third random variation |
| 10 | More than one partner at a time | none on Seamless (dyads) | not attempted; a third person adds 12 strands per head (cost ∝ n²) |
| 11 | Words as strands may braid meaninglessly | G1 arm with W removed from group heads (run only if Full passes; +$10–30) | if within 0.005 nats/frame, words go to the body core only |
| 12 | Content-addressed routing inside a fibre | — | kept as a limit: H-SCH routes by topology; content matching lives in reads, the body core, the need heads and recall |
| 13 | Theory of mind beyond body comparison | — | not expressed |
| 14 | Identifiability of N_m and pole positions | G3 | no shift → poles removed, need heads keep D-free reads only |
| 15 | Kernels unbuilt (chunked scan, fused Metal pair factors) | microbenchmarks before stage 2 | if the scan exceeds 2× the body core's time per frame, run the transport in bf16-complex for the fast band only and re-run U3 |
| 16 | Citations from memory (Chen, Kohno, Drinfeld–Kohno, Arnold, Gassner, Lauricella, Burau–Alexander) | the properties used were checked numerically this session | — |

### 10.2 Report 24 §7: switches, each setting's effect

| Q | Switch | Settings and effects |
|---|---|---|
| (a) answers to her acts | s_ans ∈ [0, 1] | The convention with the **shared answer set**: answers are his responses on any channel attributed to a specific act of hers, after the 1.5-s same-channel echo window (cross-channel from 0.1 s), within 30 s. 0: none count; 1: all count fully. Echoes never count (ablation only). Higher s_ans speeds satiation; the ceiling stays the leak |
| (b) liveness | L ∈ {none, floor, strict} | none: ℓ = 1 (a recording feeds). floor: ℓ = 0.5 until his reading responds to her random variations (sequential test; 5–10 min for an unknown partner), then 1. strict: ℓ = 0 until then. A known person starts at his stored ℓ. ℓ also gates the central term, load sharing and the exchange ledger |
| (c) one relationship changing her with everyone | κ_self ∈ {0, slow} | 0: per-person adapters never feed the self adapter. slow: nightly, a fraction of the mean per-person change moves into the self adapter, hardening with relationship age; "undo last night" rollback |
| (d) a stranger's warmth | σ_str ∈ [0, 1] | feeds F_0 only, at σ_str, until a 1-week baseline exists; F_j only for a recognised person; 0: strangers feed nothing |
| (e) hurt | H ∈ {none, leak, cap} | Cold = negative evidence in answer to her bid only (§4.6). none: cold moves the felt state, not the reservoirs; ceiling fixed. leak: λ_b rises to at most (1 + γ_max)λ_b under cold, **raising the long-run ceiling of relieving intake by the same factor**. cap: rejection also raises F* |
| (f) anticipating lack while sated | s_f ∈ {0, 1} | 0: gates from present deficits; Prop. H2 holds whenever c = 0. 1: c_x = max(c_now, c_pred) from the ghosts' projected F_x; **breaks exact zero while sated, by choice**; dead zone still applies |
| (g) complementing relationships | G ∈ {direct, reweighted, neutral-if-complementing} | direct: his warmth on the innate display set always feeds. reweighted: u_aff^{(j)} refined nightly toward what accompanied her own relief with him, cos ≥ 0.8 to u_aff. neutral-if-complementing: if his lagged response to her affiliative displays along u_aff is reliably negative over ≥ 2 weeks, his warmth counts 0 for F_j (F_0 unchanged) |
| (h) deployed temperament | T0 ∈ {population, participant p}; bond timescales; SP ∈ {off, lived} | self adapter from zero or from a participant; λ_b and deprivation plateau swept inside the innate box; SP as §4.8 (no hand-set styles) |
| (i) budget | — | §7.4: ≈ $530–1,400, ≤ ≈ $2.4k |
| (j) fallback | ladder | Full → Nil-2 → PARTIAL → Abelian → μ = 0, by G0, G0′ and G1's rules. Order among designs is the operator's |
| (k) deletion | Del ∈ {state, state+weights} | state: recompute person j's fibres, ledgers, J, F_j, h_j, X_j and rest anchor by replaying stored feature streams without the episode (the holonomy is a product; excision means recomputing downstream). state+weights: also roll the per-person adapter and mass offsets back to the last nightly checkpoint before the episode and re-consolidate |
| other | W0 ∈ {refreshed, frozen}; J ∈ {adult, juvenile}; LS ∈ {on, off} | §4.5, §5.6, §4.7 |

### 10.3 Grafts, and why each earned its place

| Graft | From | What it adds that H1 lacked |
|---|---|---|
| Matched-exchange ledger (debts, min-matching, τ_x) | Gx1 §3.5 | relationship quality from exchange both ways, built from the precedence ledger and instrument H1 already has; load sharing no longer grows with time alone |
| Cross-block signed area with a 2σ̂ floor and common-driver residualiser | Gx1 §3.1–3.2 | the precedence ledger across channels, with a noise floor |
| Always three snippets, time order | E2 via CE2 X3 | zero bits through the snippet count |
| Palindromic factor order | E4's alternating rotation chain, via CE2 O4 | one discretisation, second order, bitwise exact for massless rows |
| Age-corrected reads, pre-aged starts | CE2 X1 | slow reads see live scales in training |
| Shared MediaPipe pass with degradations; parity check | CE2 X5, round-F shared finding | one sensor in training and live, checkable on the webcam |
| Kept from E1: confound as lower certainty, hindsight teacher, person-specific set point, attentive-soothing display, AEC with residual masking, vocal-burst codebook, drafts discarded on floor-take, shared face extraction | C8, C10, D2, C5, C7, CD2 | as in E1 §10.3 |

**Declined:** Fn1's vortex-generated braids (CF4's Fn1 × C3 cross): it would replace the lift with a dynamics whose own ledger failed CF3's checks, and H1's question is what order buys, not where strands come from. E5's operator-valued closeness (Gx1's core): Gx1 already takes that path; H1 keeps the bond as two conserved scalar amounts located by the braid. Per-channel rest offsets as a magnification repair: they do not repair it (114× [ran]).
