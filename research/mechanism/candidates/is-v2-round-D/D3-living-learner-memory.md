# IS-v2 round D, D3: the Rheological Learner — mood as the momentum of her own changes, from a tenth of a second to years

**Erratum 2026-12-01 (round-E pre-§7 fix):** Claude's max_tokens is now one fixed constant for every draft, never a function of the state (§11.5, Selection). Before, draft length varied by a max_tokens set in the request from the state. Length variety now comes only from the K = 4 drafts Claude writes under the same fixed settings, and the core picks among them.

Designer D3, written 2026-12-01 under round-D/00-brief.md, which makes binding: problem-internal-state-v2.md (all decisions); problem-internal-state.md; brief.md Principles; constraints.md as annotated; round-A/00-designer-brief.md (ten items, Addendum 2); round-B/00-brief.md §3 item 3 (the converged repairs). No other round-D design file was opened.

**Parent:** B3, the Yielding Learner (round-B/B3-living-learner-memory.md), itself A4 × F5 × F3 × SYNTHESIS 1, 4, 13, 15–17. B3 stays as written.
**Its round-B critiques, answered in §1:** critic-CB1.md (B3 section, O1–O7) and critic-CB2.md (B3 section, O1–O9 and the cost notes); report 24 §3.4–§3.5 and §7 (a)–(k).
**Graft material read:** round-C critiques CC1–CC5 (graft tables and shared findings), C7 (event segmentation), C10 (recollective horizon), C11 (body economy), C5 (fault mechanics), C2 (holography); candidates.md "Shared findings (round C)"; B1 §3.4 (liveness); notes/sweep-2026-12/SYNTHESIS.md.

**What this file answers:** can the learner itself be the whole state, so that mood, being moved, being changed, guardedness, anticipation and the passage of a relationship into the self are one material law applied at every time scale, with the round-B objections closed?

---

## 0. The design in one page

### 0.1 The idea

The state is still a learner that never stops learning (A4, B3): four levels of fast-weight memory (the moment, the conversation, the relationship with this person, herself) keep predicting her own embodied future, his body as her body would make it, her needs and the words, on a two-sided logarithmic time axis from 0.1 s to about 3 years (F3).

**D3 treats that learner's weights as a material, and states one law for how the material moves.** At every level:
- **prediction error is a force** on the level's weights;
- **mood is the velocity that force builds** (the momentum S, a matrix whose singular pairs say about what, in which body direction, at which horizon);
- **being moved is elastic strain** Z that springs back on the level's own horizon;
- **being changed is plastic set** Π, the part of the strain that exceeded the level's guard;
- **guardedness is the guard** Γ, which hardens where it was exceeded and recovers while the set stays;
- **what a level cannot hold flows upward as force into the next slower level's momentum.**

The last line is the main change from B3, and it closes the loop between momentum and yield. A break in the moment becomes the conversation's mood; what the conversation could not hold becomes the relationship's mood overnight; what the relationship could not hold becomes, over a week of nights, a mood of the self. **Slow moods are made of fast changes.** The same step, with the same equations, runs at 0.2 s and at one night.

Four further properties follow from the law and are stated with derivations in §4 and §6:
1. **The return map is a Moreau decomposition.** Being moved is the projection of the trial strain onto the guard's spectral ball; being changed is the singular-value soft-threshold of the same strain. So the step is firmly nonexpansive (its Jacobian never amplifies), which is the answer to CB2's worry about meta-gradients through it, and a nightly budget on how far the self may change is exactly reverse water-filling on singular values (C11's plasticity market, already inside the operation).
2. **Duration counts through creep.** Strain held below the guard converts slowly into set, at a rate that rises steeply with how close to the guard it is held (Norton creep). A hard month made of ordinary days changes her; one ordinary day does not (CB1 O2; B3 §10.1 item 7).
3. **Forgetting is by size.** A set of whitened size m survives N later aligned drives with probability (1 − q(m))^N, where q(m) is the chance that one drive opposes it by more than m plus the guard. Time enters only through the count of aligned events, and through strain aging if switched on.
4. **Every fast level's deviation from the slower level is exactly bounded** by its transfer surface; only the self accumulates, under an innate cap.

### 0.2 What changed from B3

| # | Change | Why | § |
|---|---|---|---|
| 1 | One stated operation, the **Rheological Learning Step (RLS)**, run at every level; yields of level ℓ enter level ℓ+1's **momentum** with a conservation factor | unifies A4's momentum and F5's hysteron memory across time scales; makes slow moods out of fast changes | 4, 6 |
| 2 | Return map stated as a Moreau decomposition; low-rank closed-form guards; one-power-iteration yield test; consistent-tangent backward | CB2 O2 (gradients at initialisation), report §3.5 item 3 | 4.4 |
| 3 | **Creep** replaces sub-yield fatigue; plastic spin removed | CB1 O2 (slow accumulation), CB2 O7 (too many plasticities) | 4.1, 1 |
| 4 | **Ripening hindsight recall** (from C10) as a second, non-parametric source of protention; slow tiers trained on **censored hindsight targets** that bootstrap on measured retention, never on the model's own protention | CB2 O4 (slow tiers self-taught); CC4/CC5 graft table | 5.3, 10.3 |
| 5 | **Level-2 clock set by level-1 yields** (event boundaries, from C7); cascade depth as an intensity coordinate; nightly **retelling** of pending sets with hindsight before they commit | C7 graft; CB2 O6 (artifacts made permanent) | 5.5, 10.3 |
| 6 | **Liveness** from the instrument (B1 eq. 13) as a sequential state; report §7(b) as a switch | CB1 O1, report §3.4 | 8.4 |
| 7 | Bond need = a company component over situations plus **per-person, channel-faceted components**; every component acts through a **relay hysteron** (a need-event that opens and closes) | round-C shared findings X2 (CC5) and X4 (CC1); C7 and C11 grafts; CB1 O5 | 9 |
| 8 | Warmth measured from **his resting state, scaled by his own range**; months baseline for drift reports only | round-C shared finding X1 (CC5) | 8.1 |
| 9 | Trusted presence **lowers the leak of rest and safety** (load sharing); chronic lack may move the set point (switch) | round-C shared findings (CC1 X2, X3; CC5 X3) | 9.5 |
| 10 | Juvenile start and a developmental clock read from the learner itself (switch) | round-C shared finding X4 (CC5) | 10.5 |
| 11 | Turn phase given to every readout as a known input; a phase-matched region test | round-C shared finding X1 (CC1) | 7.3 |
| 12 | The other pass and the intake path are **need-free** (a partial belief/motive split, from C10) | needs cannot bend how he is read | 8.2 |
| 13 | Live mask applied in meta-training; switches randomised in meta-training | CB2 O1; report §7 kept open without retraining | 10.4 |
| 14 | Night: A-GEM instead of the 52-constraint QP; night gates by evolution strategies; per-person adapters not distilled into a shared layer; nightly snapshots (undo and deletion) | CB2 O3, O6, O7, cost note; report §7(c), (k) | 10.3 |

### 0.3 Sizes and cost (estimates; §12–13)

- About 59 M slow parameters (B3's 57 M plus recall and liveness heads).
- A live state of about 6.6 M floats plus activations, a 46 × 200 retention ribbon, per-person relationship banks (about 0.3 M each) and a size-ranked episodic store whose entries carry ripening hindsight ribbons.
- About 0.7–1.0 GB resident by day, 1.5–2.5 GB at night; 8–25 ms per 100-ms tick on the M1 Pro (CB2's range, which I adopt).
- **About 85–200 A100-hours per full run ($150–360 at $1.79/h; up to about $700 with a 2× throughput caution).** Programme with extraction, sweep and three seeds: about $1.3–2.6 k.

---

## 1. Responses to every round-B objection (CB1, CB2, report 24 §3.5)

Each objection gets a number, the change (or the reason to keep B3's form), and the section.

**R1 (CB1 O1; report §3.4, §3.5 item 1). Replays, televisions, video calls and third parties feed the bond.** *Changed.* B1's liveness moment (its eq. 13), computed from B3's own instrument and kernel, becomes a slow sequential state ℓ_t that multiplies bond intake (CB1's form: it holds through his warm monologue at low instrument power and falls only on significant non-answer at adequate power). Because report §7(b) is open, ℓ_t is a switch with three settings: b0, none (B3); b1, sequential with a floor; b2, strict with a per-person prior that a known partner is live until evidence says otherwise. What each does is in §8.4 and §15. No setting is called impossible.

**R2 (CB1 O2). Size-not-recency underweights the slow accumulation that builds attachment.** *Changed, by a material law rather than a new accumulator.* Creep (§4.1 step 5): strain held near the guard converts into set at rate ε̇ σ̃ⁿ. Sustained sub-yield warmth across many sessions loads the relationship level's elastic strain night after night (its springback is days), and creep turns it into a lasting set without any single large event. CB1's pre-registered test is adopted (§14.4, H5). Attachment ω_j also still integrates relieving intake (§9.3).

**R3 (CB1 O3). Contagion with strangers is zero.** *Changed.* g^c(ω_floor + ω_j) with a small learned ω_floor ≤ 0.1 (§8.3). The floor is part of switch (d)'s family.

**R4 (CB1 O4). The pull may go quiet because the reflection kernel removes what it predicts.** *Changed.* The kernel is split into an **echo** part (same channel, lag ≤ 1.5 s) and an **answer** part (cross-channel or turn-level). Echo is always removed; answers count at s_ans, report §7(a)'s switch. The pull reads the answered part at the same s_ans (§9.6). With s_ans = 0 the B3 behaviour and CB1's "quiet when lonely" risk return; that is stated as the setting's effect.

**R5 (CB1 O5). One broad smile can fill the bond.** *Changed.* Intake is saturated per channel before summing, and the per-person component has one facet per channel with its own satiety (§9.2–9.3). Many smiles fill only the smile facet.

**R6 (CB1 O6). A bistable mood is not expressible.** *Kept as a limit, narrowed.* Mood is still momentum. What changes: a slow mood is now fed by the yields of the faster level (§4.2), and the guards can soften (signed hardening), so a run of breaks can sustain the conversation's and the relationship's momentum as long as breaks keep coming. A self-sustaining switch of S with no further input is still not expressed (§16.1).

**R7 (CB1 O7; report §7(c), §3.5 item 7). One relationship changing who she is with everyone.** *Changed into a switch with a dial.* The transfer from relationship to self now runs through level 3's transfer surface, which starts high for a new relationship and relaxes over months (Y³_T(age_j)), and through a nightly budget R_self on how much the self may change (water-filling, §4.3). Settings: c0, no transfer (the self changes only from the night's own replay); c1, age-guarded and budgeted (the dial is R_self); c2, B3's transfer. Undo of last night is available in every setting (§10.3 step 13).

**R8 (CB2 O1). Train/live mismatch from the live mask.** *Changed.* The live mask is applied in meta-training: the own-efference mask in every life, the avatar row-space mask in a random half. Her own efference keeps a low live precision (π ≈ 0.05) with an entropy floor on the readouts rather than 0, so her own body is not wholly absent from live mood. The narrowing is stated: live, the a_r side of mood is mostly him, timing, intake, deficit and words (§5.2).

**R9 (CB2 O2; report §3.5 item 3). Infinite or undefined gradients at initialisation.** *Changed.* Guards are Γ = Y²(I + UDUᵀ) with orthonormal U of rank ≤ 32, so Γ^{±1/2} is closed form. One warm-started power iteration tests yield first; below the knee the step is the elastic trial exactly and needs no SVD. The yielding case uses the consistent tangent of the Moreau decomposition with gap-broadened singular-vector terms (§4.4). The 16-block Frobenius return is the phase-B default; the spectral return is promoted in phase B′ only if gradients stay finite. The yield-rate prior is never fully annealed off (weight floor 0.1), so the radii cannot drift to where nothing yields.

**R10 (CB2 O3; §3.5 item 4). The night is not differentiable.** *Changed.* Night gates (a_ann, ζ_end, ζ_night, β_night, R_self, quarantine length) are learned by evolution strategies over multi-session lives (§12.3). A short surrogate night (200 replay chunks, A-GEM's single averaged constraint, straight-through on the top-t slot mask) carries gradients to the inner-rule constants. The deployed night is the full, non-differentiated procedure.

**R11 (CB2 O4; §3.5 item 5). Most of the 46 scales cannot be trained from Seamless and bootstrap on themselves.** *Changed, at the root.* The slow tiers no longer bootstrap on the model's own protention at all. Their targets are **censored hindsight**: the measured part of the future up to now plus the measured retention at the censoring time (§5.3), so no fixed point of the model's own predictions can form. They get evidence from ripening hindsight recall (C10) and seeds. Slow-tier constants are fixed by hand and swept only on V00 repeat pairs. By day the slow tier's momentum accumulates only errors whose observation weight exceeds a floor, and seed withdrawals.

**R12 (CB2 O5; report §7(f); §3.5 item 6). "Exactly zero" is false for need history.** *Changed into a precise claim and a switch.* Exact zero is now stated for every route by which a present need acts (§9.7). Retained deficit history in the ribbon is knowledge, like the weights. Protended deficit (anticipating lack while sated) is switch (f): f0 removes the deficit channels of protention from every readout input and the pull; f1 lets them act through their own dead zone with a bounded gain. The unit test (§14.5 a) is written for each setting.

**R13 (CB2 O6; §3.5 item 7). Size-based permanence makes artifacts permanent.** *Changed.* (i) Chunks with tracker confidence, ASR confidence or echo-mask state below floor give elastic drive only, never plastic drive. (ii) A session's set commits only after **two nights of retelling**: its source chunks are replayed against hindsight targets, and the set is shrunk where hindsight disagrees (C7's retelling, §10.3). (iii) A nightly snapshot (about 15 MB) allows undo. (iv) A second person on camera is detected (two faces) and suspends plastic drive.

**R14 (CB2 O7; §3.5 item 8). Too many interacting plasticities, two unbounded.** *Changed.* Spin and sub-yield fatigue are removed; creep replaces fatigue. The FADE springback rate is clipped to [Λ_min, Λ_max]. The Kalman uncertainty is updated on new tokens only. Per-person adapters are **not** distilled into the shared relationship layer; the shared layer is trained only on cross-person replay with Fisher anchoring. Signed hardening and strain aging ship off and are switched on only when their monitors hold over stress lives. §6.4 lists every plasticity with its bound.

**R15 (CB2 O8; §3.5 item 9). The timing pull reads a correlation.** *Changed.* The pull's counterfactual head is fitted only on **near-threshold randomised events**: the timing hazard's logged uniform draw makes "acted" against "did not act" at nearly equal hazard a randomised comparison (a regression discontinuity in the sampler). On Seamless the same head is pretrained on the ARX-innovation pseudo-instrument and is down-weighted live until the person's own randomised events accumulate (§9.6).

**R16 (CB2 O9). Weak instrument live.** *Changed.* The instrument is weighted toward perceptible acts: onset and backchannel timing jitter (±150 ms) and the draft draw, not face micro-noise. First-stage strength is logged; below F = 10, K_j and the liveness test fall back to priors (§8.4).

**R17 (CB2 cost). $200–800 per run, not $90–170.** *Accepted and recomputed* at 2–5 % MFU for the meta-trained phases, with fused kernels named (§12.4).

**R18 (CB2 night). The night is under-costed under full GEM.** *Changed:* A-GEM (one averaged constraint) by default, full GEM optional; night 25–45 min (§13).

**R19 (CB1's answer to B1's question; report §7(a)).** *Exposed as a switch.* s_ans ∈ [0, 1]; echo always excluded (§9.2, §15).

**R20 (report §3.3, "cannot express": surplus, set point, words through the body, more than one other, recursion).** Set-point adaptation is now a switch (§9.5); surplus is expressed only as a rest cost, never as a negative bond term (switch sp1). Words through the body, more than one other and recursion stay as limits (§16.1).

**R21 (CB1 O2's L6-style test; CB2's "measure first").** Adopted as tests H5 and M-list (§13, §14).

**R22 (CB2: the yield-rate prior is load-bearing).** Kept with a floor (R9), and the radius gradients additionally get a soft-knee surrogate (τ annealed only to 0.05), so chunks near the guard carry gradient.

---

## 2. The round-C shared findings, and where each is met

| Finding (candidates.md, "Shared findings (round C)") | In D3 | § |
|---|---|---|
| Regions may be turn phases (CC1 X1) | turn and VAP state given to every readout and key as known inputs; region search on turn-phase residuals; phase-matched test A10. The set, guard and momentum coordinates are not moment-phase objects by construction | 7.3 |
| Trusted presence lowering other needs' costs (CC1 X2) | load sharing: a present, attached partner lowers the leak and threat gain of rest and safety by a bounded factor that grows with ω_j | 9.5 |
| Set-point shift under chronic lack (CC1 X3, CC5 X3) | switch sp: the dead-zone edge of each person facet is itself a slider moved by unrewarded seeking effort beyond a yield, and moved back by contact beyond a yield (the core's return map applied to the need) | 9.5 |
| Warmth against his recent median makes warm and cold partners feed alike (CC5 X1) | zero point = his resting state (frozen anchor); scale = his own display range; months baseline reports drift only | 8.1 |
| A per-person bond component (CC5 X2) | per-person, channel-faceted bond components with their own need-events; grief and loneliness separate; ungrafting through ω_j | 9.2–9.4 |
| Juvenile start (CC5 X4) | switch J: slow levels empty, small guards that harden with lived time, readouts weighted to reflexes early; developmental clock = share of protention carried by her own sets and own recall | 10.5 |
| Regions that are affective, and how shown | A1–A10 and the H tests; regions over (momentum, held energy, sets, guards, need-events), not over moment features alone | 7 |
| Switch (e)'s "leak" raises the long-run ceiling (CC2, CC3) | stated honestly: e0 none keeps the ceiling; e1 leak raises it within a bound; e2 cap raises it explicitly | 15 |

---

## 3. Grafts taken, what each adds that the core lacked, and grafts declined

| Graft (donor; pointer) | What it adds to B3's core | Changed to fit | § |
|---|---|---|---|
| **Liveness moment, sequential** (B1 §3.4 eq. 13; CB1 O1 and B1-O2) | the converged "only while he is present" made literal: a replay fails because it does not answer her instrument | uses B3's own K_j and instrument; slow state with SPRT power gate; switch (b) | 8.4 |
| **Ripening two-sided hindsight recall and the scale shift** (C10 §2.2–2.5; CC4 and CC5 graft tables: "into B3, as a second, non-parametric source beside its predicted bands") | expectation over hours to weeks that is *recalled* from her own lived futures, with provenance (which past moments), clock-keyed anticipation ("he usually comes at six") without Claude's seeds, and analogy across scales by exact dilation-as-shift | recall enters protention as an additive, precision-gated term; unfilled bands get weight 0 (CC4's φ₀ = 0); the learner fits the residual; not a settle | 5.3 |
| **Censored hindsight targets** (from C10's ripening, written for a learner) | the slow tiers stop bootstrapping on themselves (CB2 O4) | — | 5.3 |
| **Event structure** (C7 §1.3; CC1 and CC5 tables: "cascade depth into B3; nightly retelling into B3; need-events into B3") | (i) the conversation level steps at **event boundaries**, which are level-1 yields: C7's "an event holds until its strain exceeds a threshold" is B3's elastic strain and guard; (ii) cascade depth as an ordinal intensity; (iii) retelling decides what a session's set meant before it commits; (iv) needs act through need-events bound to a partner | event models are not separate objects; the boundary is the yield; retelling is replay with hindsight against the pending set | 5.5, 9.4, 10.3 |
| **Reverse water-filling budget** (C11 §7.2 item 2; CC2 table: "nightly plasticity market into B3") | an auditable bound, in released energy per night, on how far the self can change: report §7(c)'s dial | shown to be the same operation as the return map with a raised threshold (§4.3); no market | 4.3 |
| **Per-person bond facets** (C11; CC1 table: "per-person facets into B3") | "missing his laugh, not his gaze", per person; channel-specific satiation (Liu–Dulac, CC1 X4) | facets are the five intake channels, not learned by NMF | 9.3 |
| **Load sharing** (CC1 X2, from C11's repaired O1) | trusted presence lowers the cost of other needs | a leak factor, no economy | 9.5 |
| **Log-time healing as strain aging** (C5; CC3 table: "into B3's yield points") | undisturbed sets become harder to move with the log of their age (Ribot-like order of forgetting), a guard that grows in stillness | applied to guards around committed sets at levels 3–4; switch, ships off | 4.1 |
| **Flow-gated recall depth** (C1; CC1, CC4 tables: "only a big present reaches far back") | the depth of recall in log-age is set by how much the present is changing her | one term in the retrieval logit, read from released energy | 5.6 |
| **Need-free reading** (C10's belief/motive split, partial) | needs cannot bend how he is read or how much he feeds | the other pass and intake path carry no need terms; her own pass keeps them | 8.2 |
| **Germination on return** (C9; CC1 and CC5 tables) | taken as a **test** (positive backward transfer at reunion), not a mechanism: per-person banks already sleep and reload | — | 14.3 |

**Declined, with the reason.**
- **C2's coherence-gated binding window** (CC2, CC4 tables). It needs a spectral width of the state. B3's state has none natively (it would need an oscillator bank), and the write window's weights γ are already gated by the learned volatility. Adding a spectrum to hold one gate does not earn its place.
- **C3's braid transport as the relationship layer** (CC3 table). It would replace the relationship level's learner, not graft into it; the return map and the braid holonomy are two different answers to "noise cannot write the relationship".
- **C8's commitment term** (CC3 table). A bistable reading of "joking or hurt" would sit in the reader; D3 reads him with her own learner and keeps bistability out of perception on purpose (R6 states the limit).
- **C6's resolvent forecast** (CC3 table). The Laplace ribbon at rate s is already the resolvent with discount e^{−sΔ}; nothing to add.
- **C10's full settle.** D3 keeps a learner, not a settle point; only the ripening memory, the shift, the censoring and the need-free reading are taken.

---

## 4. The core operation, stated on its own: the Rheological Learning Step (RLS)

### 4.1 Inputs, outputs, equations

**What it is for.** RLS is an update rule for a matrix-valued learned map (here, the linear path P ∈ ℝ^{d_v × d_k} of a fast-weight memory) that sits on top of a slower map. It takes a gradient-like force and returns how much of the map was moved, how much was changed, and how much could not be held and must go to the slower map.

**Metric.** A fixed diagonal value metric Λ_V (channel scales from Seamless, so body, intake and word channels are commensurable) and, per element, an SPD key-space guard. Whitening of a matrix X under guard Γ:

$$
\tilde X=\Lambda_V^{1/2}\,X\,\Gamma^{-1/2}.
$$

**Guards are low-rank by construction** (R9):

$$
\Gamma=Y^2\big(I+U D U^\top\big),\qquad U\in\mathbb R^{d_k\times r_g},\ U^\top U=I,\ r_g\le 32,\ D=\mathrm{diag}(d_1..d_{r_g}),\ d_i\in[d_{\min},d_{\max}],\ d_{\min}>-1,
$$

$$
\Gamma^{\pm1/2}=Y^{\pm1}\Big(I+U\big((I+D)^{\pm1/2}-I\big)U^\top\Big)\quad\text{(closed form; no eigendecomposition anywhere).}
$$

**State of one level:** momentum S (mood), elements m = 1..M with weights c_m > 0, Σc_m = 1, each holding elastic strain Z_m, plastic set Π_m and guard Γ_m (radius Y_m, nested Y₁ < … < Y_M); an outer **transfer surface** Γ_T (radius Y_T > Y_M); per-weight springback rates Λ = e^γ (FADE, clipped to [Λ_min, Λ_max]). The level's deviation from the slower level is

$$
\Delta=\textstyle\sum_m c_m\big(\Pi_m+Z_m\big),\qquad P^\ell=P^{\ell+1}+\Delta^\ell .
$$

**Inputs per step:** a force F (the level's own surprise gradient, plus whatever flowed up from the faster level), step size η, momentum β, the step's duration Δt.

**The step.**

1. **Velocity (mood):**
$$
S\leftarrow\beta S+F .
$$
2. **Clipped step:**
$$
\boldsymbol\delta=\eta\,S\cdot\min\!\big(1,\ c_S/\sigma_{\max}(S)\big).
$$
3. **Elastic trial, per element:**
$$
Z^{\rm tr}_m=(1-\Lambda)\odot Z_m+\boldsymbol\delta .
$$
4. **Yield test and return (Moreau decomposition), per element.** Compute σ̃₁ of Z̃^tr_m by one warm-started power iteration. If σ̃₁ ≤ 1 − τ the element is elastic: Z_m = Z^tr_m, ΔΠ_m = 0. Otherwise take the top-r (r ≤ 8) singular triplets by warm-started subspace iteration and set

$$
\lambda_r=\kappa_\tau(\tilde\sigma_r-1),\qquad
\tilde Z^\ast_m=\tilde Z^{\rm tr}_m-\textstyle\sum_r\lambda_r\,\mathbf a_r\mathbf b_r^\top,\qquad
\Delta\tilde\Pi_m=\textstyle\sum_r\lambda_r\,\mathbf a_r\mathbf b_r^\top ,
$$

with κ_τ F5's C¹ knee (0 below 1 − τ, identity above 1 + τ). In the limit τ → 0 this is exactly

$$
\tilde Z^\ast=\mathrm{Proj}_{\{\|\cdot\|_2\le1\}}\big(\tilde Z^{\rm tr}\big),\qquad
\Delta\tilde\Pi=\mathrm{SVT}_1\big(\tilde Z^{\rm tr}\big)=\mathrm{prox}_{\|\cdot\|_*}\big(\tilde Z^{\rm tr}\big),\qquad
\tilde Z^{\rm tr}=\tilde Z^\ast+\Delta\tilde\Pi ,
$$

the Moreau decomposition of the trial strain with respect to the spectral-norm ball, whose support function is the nuclear norm. **Being moved is the projection onto the guard; being changed is the singular-value soft-threshold.**

5. **Creep, per element, along the top direction only** (rank 1, from the power iteration already done):

$$
\Delta\tilde\Pi^{\rm cr}_m=\dot\varepsilon_\ell\,\Delta t\ \min(\tilde\sigma_1,1)^{\,n}\ \mathbf a_1\mathbf b_1^\top,\qquad
\tilde Z^\ast_m\leftarrow\tilde Z^\ast_m-\Delta\tilde\Pi^{\rm cr}_m .
$$

Strain held below the guard converts into set; total strain is conserved. n is innate (swept in {4, 6, 8}); ε̇_ℓ is per level (innate scale, meta-learned within a factor of 3). At level 1, ε̇₁ = 0.

6. **Back to weight coordinates:**
$$
Z_m=\Lambda_V^{-1/2}\tilde Z^\ast_m\Gamma_m^{1/2},\qquad
\Pi_m\leftarrow\Pi_m+\Lambda_V^{-1/2}\big(\Delta\tilde\Pi_m+\Delta\tilde\Pi^{\rm cr}_m\big)\Gamma_m^{1/2}.
$$

7. **Transfer surface: what the level cannot hold flows up.** With Δ = Σ c_m(Π_m + Z_m) and Δ̃ its whitening under Γ_T, apply step 4's return to Δ̃ (power-iteration test first). The excess X̃ = Σ_r κ_τ(σ̃_r − 1) a_r b_rᵀ is mapped back, X = Λ_V^{−1/2} X̃ Γ_T^{1/2}, removed from every slider, Π_m ← Π_m − X (so Δ ← Δ − X because Σ c_m = 1), and emitted as the **upward flux** U = X. At a level with no sliders (level 1), the transfer surface is the single element's own guard, and U is that element's returned excess ΔΠ (nothing is kept there).

8. **Guards.** With b̂_r = Γ_m^{1/2} b_r for yielded directions, writing the change into (U, D) by a rank-one update and re-orthonormalisation (a few Householder steps):
   - **hardening (signed):** Γ_m += η_h Σ_r λ_r (1 − ‖Γ_m‖₂/Γ_max) b̂_r b̂_rᵀ, η_h ∈ [−η_max, η_max] (negative = sensitisation; ships with η_h ≥ 0, R14);
   - **recovery:** D ← e^{−Δt/T_rec} D (toward the virgin guard; the sliders are not touched);
   - **strain aging (switch; levels 3–4 only; C5):** along the top singular directions of the committed set Π, with θ the time since that direction last flowed, the guard grows as Y²(1 + b_age ln(1 + θ/θ₀)); flow in that direction resets θ.

**Outputs:** the new level state; the upward flux U; the held energy Ψ = ½Σ_m c_m‖Z̃_m‖²_F; the released energy

$$
\delta w=\tfrac12\textstyle\sum_m c_m\sum_r\big(\tilde\sigma_r^2-(\tilde\sigma_r-\lambda_r)^2\big)+\textstyle\sum_m c_m\,\tilde\sigma_1\,\|\Delta\tilde\Pi^{\rm cr}_m\|_F\ \ \ge0 ;
$$

and a yield indicator y ∈ {0, 1} (any λ_r > 0 at any element or at the transfer surface).

**Coupling between levels (the core change from B3).** The flux of level ℓ enters level ℓ+1's **force**, with a conservation factor:

$$
F^{\ell+1}\mathrel{+}=\frac{1-\beta^{\ell+1}}{\eta^{\ell+1}}\,U^\ell .
$$

With the clip inactive, a flux U delivered into level ℓ+1 produces a total trial displacement Σ_k η β^k (1 − β)/η U = U there, spread over that level's momentum time 1/(1 − β^{ℓ+1}). **A sharp break above becomes a slow push below.** What is delivered can still spring back, set, creep or flow further up, by level ℓ+1's own law. The clip can only slow delivery.

### 4.2 Properties (derivations at sketch level)

**P1. Exact bounds.** After every step:
- each element's elastic strain satisfies ‖Λ_V^{1/2} Z_m Γ_m^{−1/2}‖₂ ≤ 1 + τ (step 4);
- each level's whole deviation from the slower level satisfies ‖Λ_V^{1/2} Δ^ℓ Γ_T^{−1/2}‖₂ ≤ 1 + τ (step 7). **No fast level can be further from the slower one than its transfer surface, ever.** B3 bounded only the elastic part; the sliders could grow without bound inside a level.
- ‖S‖₂ ≤ F_max/(1 − β_max), with F_max set by the error cap δ₁, normalised keys and Kalman gains ≤ 1.
- At the top (self) level the transfer surface is the innate cap Π_max: excess is discarded and logged, never stored.

**P2. Firm nonexpansiveness.** Projection onto a closed convex set and the proximal map of a convex function are firmly nonexpansive. So, in whitened coordinates, ‖Z̃*(A) − Z̃*(B)‖_F ≤ ‖A − B‖_F and likewise for ΔΠ̃, and the Jacobian of the exact return has spectral norm ≤ 1. The C¹ knee preserves this up to O(τ). **Meta-gradients through any number of return maps cannot be amplified by the maps themselves**; what remains of CB2 O2 is computational (singular-vector derivatives at near-degenerate σ), handled in §4.4.

**P3. Forgetting by size.** Consider a committed rank-one set of whitened size m along (a, b) at a level with guard radius 1 (whitened). Under Preisach wiping-out, the set is undone only by a later drive whose projection on (a, b) opposes it by more than m + 1. Let later drives along that direction be independent with tail q(m) = P(x < −(m + 1)). Then

$$
P(\text{survives }N\text{ aligned drives})=(1-q(m))^N .
$$

For Gaussian projections of scale s (drives spread over d_eff key directions give s ≈ s₀/√d_eff), q(m) = Φ(−(m + 1)/s): **survival depends on size super-exponentially and on time not at all**, except through the count N of drives that touch that direction. Under strain aging the threshold grows by b_age ln(1 + θ/θ₀), so older undisturbed sets are harder to undo (an order of forgetting in which the recent goes first). Under level-3 recovery b₃ > 0 (switch), relationship sets also decay exponentially over months. A linear anchored learner (A4, the L-yield ablation) forgets every displacement as (1 − Λ)^t regardless of size.

**P4. Return-point memory.** With springback off, the nested elements form a matrix, learned-metric Iwan bank; returning to an earlier turning point restores that point's set (F5 P3, B3 §1.6). Springback makes this approximate; creep makes it slowly drift. Test H4.

**P5. Water-filling.** Raising the guard threshold from 1 to ϑ ≥ 1 gives ΔΠ̃ = Σ_r (σ̃_r − ϑ)₊ a_r b_rᵀ. Choosing ϑ as the smallest value for which the released energy is within a budget R,

$$
\vartheta^\star=\min\Big\{\vartheta\ge1:\ \tfrac12\textstyle\sum_r\big(\tilde\sigma_r^2-\min(\tilde\sigma_r,\vartheta)^2\big)\le R\Big\},
$$

is **reverse water-filling on singular values**, with ϑ* the water level (C11's "price of a nat"). It needs one sort of ≤ 8 numbers. D3 uses it at the self level each night (§10.3), which gives report §7(c) a dial.

**P6. Duration counts, steeply.** Under a sustained whitened load σ̃ < 1 held for time t, creep sets m_cr ≈ ε̇ σ̃ⁿ t. With n = 6: a load at 0.8 of the guard held for 30 nights sets 0.26 ε̇·30 nights; a load at 0.3 sets 0.0007 ε̇·30 nights, 360 times less. Ordinary days that lean hard in one direction change her; ordinary days that do not lean do not.

**P7. Noise rejection.** Below the knee, the element is linear and springs back: zero-mean noise below the guard leaves no set and, because σ̃ⁿ is small, almost no creep.

### 4.3 What RLS computes that an optimiser step, attention or a gated recurrence does not

Stated as capabilities, not as a novelty judgement:
- **A memory whose persistence depends on the size of what was written and not on its age** (P3), with an exact bound on everything not yet consolidated (P1). An exponential or power-law decay (EMA, Benna–Fusi, gated recurrences) makes persistence a function of age; attention keeps everything in its window equally.
- **Path dependence with exact restoration** (P4): the order of a fight and a reconciliation, and their relative sizes, decide what remains.
- **A split of every update into moved and changed** whose two parts are a Moreau pair, so "how much I was moved" and "how much I was changed" are exact, complementary quantities of the same update.
- **A content-specific threshold that learns** (hardening and recovery act on a direction in key space, not on a scalar).
- **A cascade across clocks with conservation**: what one clock cannot hold is delivered to the next clock's momentum and paced by it.

### 4.4 How it is trained (gradients)

- **Below the knee** (most chunks): the step is linear in Z, S and F, and gradients pass exactly.
- **At yield, the consistent tangent** (the computational-plasticity name for the exact derivative of the return algorithm). Writing dZ̃^tr for an incoming perturbation, with p_r = a_rᵀ dZ̃^tr b_r:

$$
d\tilde Z^\ast=d\tilde Z^{\rm tr}-\sum_r\kappa'_\tau(\tilde\sigma_r-1)\,p_r\,\mathbf a_r\mathbf b_r^\top-\sum_r\lambda_r\,d(\mathbf a_r\mathbf b_r^\top),
$$

  where d(a_r b_rᵀ) uses the standard SVD derivative with each 1/(σ̃_r² − σ̃_s²) replaced by the broadened (σ̃_r² − σ̃_s²)/((σ̃_r² − σ̃_s²)² + ε_g²). For a single yielding direction against a spectrum far below it this reduces to the classical radial-return tangent: tangential components are scaled by 1 − λ₁/σ̃₁.
- **The yield test** is computed without gradient (stop-gradient on the warm start); only σ̃ and the triplets of yielding chunks carry gradient.
- **Phase B default: the block return.** Keys are clustered into 16 situation blocks; each block's Frobenius norm is returned radially. It is the same Moreau decomposition for a block-diagonal ball and needs no SVD. The spectral return is promoted in phase B′ only if gradient norms stay finite over 1,000 steps.
- **Radii, hardening and recovery constants** get gradient from yielding chunks, from the soft knee near the guard (τ ≥ 0.05), and from the yield-rate prior (weight floor 0.1).
- **Fused kernels** (needed for cost, §12.4): the chunked Kalman write over new tokens; the power iteration plus rank-r guard algebra for a batch of elements; the transfer-surface test. All are small dense fp32 operations.

---

## 5. The state (item 1)

### 5.1 Clock, body coordinates, streams

As B3 §1.1, with the changes marked.
- **Clock:** 10 Hz state tick; 30 Hz face readout.
- **Human reader space** for every body: MediaPipe blendshapes, head pose and gaze; pyworld F0, energy, rate and spectral tilt. The same reader reads every Seamless person, the live partner and her own rendered face (re-afference). The avatar enters only at the output (forward and inverse models from babbling) and as a live precision mask.
- **Articulation removed** from face values by a fixed phoneme-timing regressor before any loss.
- **Streams:** own efference; own re-afference; his body through her reader, echo-masked; his and her words (MiniLM → PCA 16, leaky τ = 2 s); turn context (VAP `en_kyoto` features, p_now, p_future); seeds; deficits and intakes.
- **New: clock features** (time of day and day of week as sin/cos, log time since he was last present, log time since the last session with him) enter **keys only**, never values. Seamless has no dates; pseudo-lives get random start times, so these weights start uninformative and are filled by living (§10.4).
- **New: turn phase** (speaker role, gap, overlap, VAP state) is an explicit input to every readout and to the keys (§7.3).

**The moment vector** is B3's, d_p = 198:

$$
\mathbf p_t=\big[\,\mathbf y_t\,(72);\ \hat{\mathbf y}^{\rm p}_t\,(72);\ \boldsymbol\tau_t\,(6);\ \boldsymbol\iota_t\,(4);\ \tilde{\mathbf D}_t\,(4);\ \mathbf w^{\rm his}_t\,(16);\ \mathbf w^{\rm her}_t\,(16);\ \mathbf w^{\rm seed}_t\,(8)\,\big].
$$

The four deficit channels are summaries (§9.7): bond is the open-event-weighted sum over its components.

### 5.2 Precision and the live mask (R8)

$$
\Pi_t=\mathrm{diag}\Big(\boldsymbol\pi_0\odot\mathbf m^{\rm live}+\textstyle\sum_i\tilde D_i(\mathbf k_t)\,G_i\Big),
$$

with m^live = 1 on re-afference residuals, partner, partner timing, intake, deficit and his words; m^live = 0.05 on own efference (with C7's entropy floor on the readouts' predictive distribution); m^live = 0 on own-face directions outside the avatar's row space. **The same mask is used in meta-training** (own-efference always; the avatar mask in a random half of lives, with the row space of a randomly perturbed emulator), so the meta-learned rates and yield-rate targets match deployment.

What this means, stated plainly: live, the bodily side a_r of her mood is mostly him in her coordinates, timing, intake, deficit and words. Her own expression enters mood weakly and through re-afference residuals. That is the honest content of "my body fared worse" on today's avatar; it widens when the face work widens the row space.

### 5.3 The two-sided log-time axis, with ripening recall (F3 × C10)

**Scales and tiers** are B3's: 46 Laplace rates s_i = 10·10^{−0.2(i−1)} s⁻¹ (0.1 s to 3.2 years), tiers 1–11 (moment), 12–21 (conversation), 22–31 (relationship), 32–46 (self). **Retention** F̂ is updated exactly on each tier's clock; **gap jumps** make absence lived time (B3 §1.2).

**Protention**, now with five sources:

$$
\boldsymbol\mu^G_t(s_i)=\underbrace{\hat F_t(s_i)}_{\text{continuity}}+\underbrace{\mathcal M^{\ell(i)}(\mathbf k_{t,i})}_{\text{what living taught}}+\underbrace{\boldsymbol\Xi_t(s_i)}_{\text{expected events}}+\underbrace{\lambda^{\rm c}_t\,\mathbf o^{\rm cache}_{t,i}}_{\text{exact episodes}}+\underbrace{\mathbf g^{\rm rec}_{t,i}\odot\big(\mathbf R_t(s_i)-\hat F_t(s_i)\big)}_{\text{recalled futures (new)}} .
$$

**Ripening hindsight.** Every entry j of the episodic store 𝒳 (written at time t_j) carries the measured part of its future at every scale, filled as time passes. After elapsed time U_j = t − t_j:

$$
H_j(s_i)=s_i\!\int_0^{U_j}\!e^{-s_iu}\,\mathbf p_{t_j+u}\,du,\qquad
\phi_j(i)=1-e^{-s_iU_j}\ \ \text{(the share of the transform that has been lived)},
$$

kept compressed (C: ℝ^{5×198} → ℝ^{32} per decade band, shared across bands; 9 × 32 floats per entry) and updated from the 1 Hz p-log at night for bands whose horizon has newly elapsed. **An unlived band has weight exactly 0** (CC4's repair to C10: no self-referential placeholder).

**Recall with the scale shift.** The recalled future at scale i is a precision-weighted average over retrieved entries and over shifts σ ∈ {0, 1, 2, 3} decades (5σ scale indices), where an entry's band at a faster scale stands for the present's slower scale:

$$
\mathbf R_t(s_i)=\frac{\sum_{j,\sigma}\alpha_{t,j}\,\omega_\sigma\,\phi_j(i-5\sigma)\,\bar H_j(s_{i-5\sigma})}{\sum_{j,\sigma}\alpha_{t,j}\,\omega_\sigma\,\phi_j(i-5\sigma)+\epsilon},\qquad \bar H_j=H_j/\phi_j,\qquad \omega_\sigma=\mathrm{softmax}_\sigma(b_{\rm shift}(\sigma)),
$$

with α the retrieval weights of §5.6 and b_shift(0) = 0, learned. The shift is exact for time dilation: a signal dilated by 10^σ has retention F(10^σ s), a shift of 5σ indices (C10, checked by CC4). Human content is not scale-covariant, so b_shift learns how much a minute may stand for a day, and the share of recall carried by σ > 0 is a **developmental quantity** (it falls as her own slow bands ripen; §10.5).

**The recall gate.** g^rec_{t,i} = sigmoid(w_g · [log Σ α φ; band embedding; u-mean]) ∈ [0, 1]: recall counts in proportion to how much lived future backs it.

**What recall adds that the learner lacked** (the reason it is grafted):
- **provenance**: which remembered moments supply "he will be back soon"; those moments are the snippets Claude sees (§11.5);
- **clock-keyed anticipation without seeds**: moments keyed by "Tuesday, 18:00, after a gap" recall what followed such moments;
- **evidence for the slow scales that is lived, not bootstrapped** (R11).

**Targets.**
- **Fast and conversation tiers, by day:** B3's TD target, T_{t,i} = (1 − e^{−s_iΔ_ℓ}) p̄_{t+Δ_ℓ} + e^{−s_iΔ_ℓ} sg(μ^G_{t+Δ_ℓ}(s_i)). At these scales the observation weight per step is large (≥ 0.06), and the TD fixed point is well conditioned.
- **Relationship and self tiers: censored hindsight, at night, no bootstrap on the model (R11).** For a logged snapshot at t with elapsed U:

$$
T^{\rm cens}_{t,i}=s_i\!\int_0^{U}\!e^{-s_iu}\,\mathbf p_{t+u}\,du+e^{-s_iU}\,\hat F_{t+U}(s_i).
$$

  The tail beyond U is replaced by the **measured retention** at t + U at the same scale: "the unlived rest of this window resembles the lived recent window at that scale". It is biased toward continuity, it contains no prediction of the model, and its bias falls as U grows.
- **By day, the slow tiers write nothing.** S³ accumulates only (i) errors whose observation weight 1 − e^{−s_iΔ} exceeds w_min = 0.02 (scales up to about 50 min at Δ = 60 s), (ii) seed withdrawals and fulfilments, and (iii) the conversation level's upward flux.

**The error that teaches** is B3's: precision-weighted surprise ζ, then a dead zone δ₀ (a well-expected moment teaches nothing), then a cap δ₁:

$$
\tilde{\mathbf e}_{t,i}=\psi_{\delta_0,\delta_1}\big(\Pi_t^{1/2}\boldsymbol\zeta_{t,i}\big),\qquad
\boldsymbol\zeta_{t,i}=\big(T_{t,i}-\boldsymbol\mu^G_t(s_i)\big)\oslash\Big(\boldsymbol\sigma^G_t(s_i)\sqrt{1-e^{-2s_i\Delta_\ell}}+\epsilon_0\Big).
$$

**Seeds** (Claude's `<expect>` lines) are B3's survival-conditioned footprints Ξ with credence π_{k,t}. Two changes: the tag instruction is new fixed prompt text, so it is listed as an operator-approval item (K9, Q36; CC5 O7 on C10); and **the design runs without seeds**, because recall gives clock-keyed anticipation. Seeds are the optional half of anticipation.

### 5.4 The memory levels

Each level's map is M^ℓ(k) = P^ℓ k + Φ^ℓ(k): the linear path P^ℓ (where mood and the rheology live) plus a gated MLP Φ^ℓ (capacity). **Keys** are B3's shared, scale-relative projection over a window of the retention ribbon, the tier embedding, the trunk state, the seed footprint, the clock features and the need-conditioned bias:

$$
\mathbf k_{t,i}=\mathrm{norm}\Big(W_K\big[C\hat F_t(s_{i-5..i+5});\ W_x\mathbf h_t;\ W_\Xi\boldsymbol\Xi_t(s_i);\ W_c\,\mathbf c_t;\ \mathbf e_{\ell(i)}\big]+\textstyle\sum_i\tilde D_i\,U^K_i[\cdots]\Big)\in\mathbb R^{128}.
$$

**The cascade of levels** (each a RLS material on top of the next):

$$
P^1=P^2+\Delta^1,\qquad P^2=P^3_j+\Pi^{\rm pre}_j+\Delta^2,\qquad P^3_j=P^4+\Delta^3_j,\qquad P^4=P^4_0+\Delta^4 .
$$

| Level | Elements M | Transfer surface | Clock | Force F^ℓ | Upward flux goes to |
|---|---|---|---|---|---|
| 1, moment | 0 sliders, one elastic element (= transfer surface Y¹_T) | Y¹_T | every 2 ticks | level-1 surprise gradient + contagion | S² at once (an event boundary, §5.5) |
| 2, conversation | 4 (swept 1, 2, 4) | Y²_T > Y²_4 | each level-1 yield, each turn transition, and a 2-s heartbeat | level-2 surprise gradient + (1 − β²)/η² U¹ | S³ at once (a moment the conversation could not hold reaches the relationship's mood the same day) |
| 3, relationship (per person j) | 4 | Y³_T(age_j) = Y³_∞(1 + h₀e^{−age_j/τ_age}) | night steps (8 per night); S³ accumulates by day | censored-hindsight replay gradient + day-accumulated S³ + U² | S⁴ (switch c) |
| 4, self | 4 | innate cap Π_max (excess discarded) | night steps, under the water-filling budget R_self | U³ + censored-hindsight replay gradient (sparse) | — |

- **Π^pre_j, the day's preview** of person j's relationship: at session end, the conversation's set Σc_mΠ²_m plus ζ_end Σc_mZ²_m is moved into S³_j (with the conservation factor) **and** copied into Π^pre_j, a forward-only buffer that lets a later conversation with him the same day start from where this one left him. Π^pre_j is cleared at night after the relationship level has taken its own steps; it never commits anything itself.
- **Level 1 is purely elastic.** Its transfer surface is its guard, so everything that exceeds the moment's guard goes up at once: exactly B3's level 1, now with the conservation factor.
- **Level 3 is per person;** its bank, guards, adapter and session experts load when j is present and sleep otherwise.

**The update of the linear path at levels 1 and 2** (B3 §1.5, kept):
- **(a) Kalman write gain** over key channels (SYNTHESIS 1): p = α²⊙u + v, d = s + Σ_c p_c k_c², g = (p⊙k)/d, u ← p − (p⊙k)²/d, **applied once per new token** (R14). Volatility v ("he has changed") rises with presence onset, a person change, a seed collapse, startle and slow-tier tilt; stochasticity s ("this frame is noisy") with tracker, ASR and echo-mask confidence.
- **(b) Force:** G^ℓ_t = Σ_{new (t′,i)} γ_{t′,i} ẽ_{t′,i} g_{t′,i}ᵀ (+ contagion at level 1, §8.3; + upward flux).
- **(c) MLP part (capacity):** A4's anchored update; orthogonal gradient at level 1 (SYNTHESIS 17); Elastic-TTT toward a streaming anchor at level 2 (SYNTHESIS 15).
- **(d) RLS** (§4.1) on the linear path.

### 5.5 Events as yields (from C7)

C7 holds an event model until the evidence for a rival outweighs the hazard plus the bend it has absorbed. In D3 the moment level's elastic strain *is* that bend, and its guard *is* that threshold:
- **an event holds** while level 1 stays elastic;
- **an event breaks** when level 1 yields: the flux goes up and level 2 takes a step at once. So the conversation level's clock is set by the moments that broke, plus turn transitions and a heartbeat;
- **cascade depth** D_t ∈ {0, 1, 2, 3} is how far the flux of one level-1 yield travelled within the same chunk: 1 if it stayed in the conversation's elastic strain, 2 if it set the conversation (a level-2 slider moved), 3 if it crossed the conversation's transfer surface into the relationship's mood. Nights continue the count to 4 (a self-level yield on a night whose replay included that chunk). **D_t is an ordinal intensity coordinate with no magnitude variable** (C7's cascade depth, with B3's levels as the cascade). It enters the signature, the cache score and the snippet ranking;
- **suspended events and "where were we"** are the return-point property of level 2's Iwan bank (P4), not a stack. Unlike C7, nothing is held frozen: a dropped topic leaves a set and a hardened guard, and returning to it restores the set if the excursion was smaller.

### 5.6 Episodes kept by size

**Per-level exact caches** (64 entries; SYNTHESIS 4): scored by released energy δw where a yield occurred, else by the Kalman write magnitude, multiplied by (1 + D_t); read with a sharpened softmax into protention.

**The life store 𝒳** (≤ 200 k hot entries; cold storage beyond; nothing deleted except under switch k): written at the 98th percentile of the cache score, at every level-2 → 3 crossing, and once per 10 minutes of presence. Each entry: key, value, compressed retention and protention then, **the ripening hindsight ribbon H_j with fill weights**, size m_j, plastic direction (if any), cascade depth, need-event states, person, clock features, and a pointer to 20 s of verbatim transcript before and 2 min after. Demotion by wiping-out as B3 §1.7.

**Retrieval** (once per second; for recall, for snippets):

$$
\alpha_{t,j}=\mathrm{softmax}_j\Big(\mathbf q_t^\top\mathbf k_j/\sqrt{d_k}+\ln(1+m_j)+\big(1-\kappa_{\rm fl}\,\widehat{\delta w}_t\big)\,b_{\rm age}\big(\ln(t-t_j)\big)+\kappa_S\cos\big(\mathbf a_1(S^2_t),\mathbf a_1(S^2_{t_j})\big)\Big),
$$

$$
\mathbf q_t=\mathrm{norm}\Big(W_Q\mathbf x_t+W_c\mathbf c_t+\textstyle\sum_i\tilde D_i\,U_i\mathbf x_t\Big).
$$

- The new middle term is **flow-gated depth** (C1): b_age is a learned spline over log-age that may prefer the recent; δŵ_t ∈ [0, 1] is the present released energy normalised by its running 99th percentile. **When the present is changing her, the recency preference is lifted and older material competes on content and size alone**: "only a big present reaches far back".
- Need-biased query (route 2; zero at satiation); mood-congruent term; clock features in the query (clock-keyed recall).

### 5.7 The state Σ_t, as a table

| Part | What | Size (floats) | Timescale | Changes |
|---|---|---|---|---|
| h_t, hᵖ_t | level-0 trunk, self pass and other pass (4 Voltic-D layers d 512 + 2 sliding-window layers over 30 s) | 2 × 0.13 M + 0.6 M KV | 0.1–30 s | every tick |
| F̂_t | backward Laplace ribbon | 46 × 198 | 0.1 s – 3 years | tier clocks; gap jumps |
| M¹ | P¹ (198 × 128) + Φ¹ (hidden 512) | 25 k + 0.23 M | seconds | every 2 ticks |
| M² | P² + Φ² (hidden 1024) | 25 k + 0.46 M | minutes | per event/turn/heartbeat |
| M³_j | per-person P³_j, rank-16 adapter, rank-4 session experts, on a shared Φ³ | ≈ 0.3 M per person + 0.46 M shared | days to months | night |
| M⁴ | P⁴ + product-key slot memory (65,536 × 198) | 25 k + 13 M | months to years | night |
| S¹, S², S³_j, S⁴ | **momenta: moods at four clocks** (S³ by day; S⁴ across nights) | 4 × 25 k (+ 25 k per person for S³) | 1/(1 − β^ℓ) of the level's clock | each clock |
| S^{p,1}, S^{p,2} | the ghost's momenta: his mood as her body would have it | 2 × 25 k | as above | tick, chunk |
| {Z, Π, U_Γ, D_Γ}^ℓ_m; transfer surfaces | elastic strain, plastic set, low-rank guard per element and level | per level ≈ 4 × 50 k + 4 × 128 × 33 | §6 | RLS |
| Π^pre_j | day preview of the relationship | 25 k per person seen today | one day | session end; cleared at night |
| u^ℓ, γ^ℓ, H^ℓ (ℓ = 1, 2) | Kalman uncertainty; FADE springback (clipped) and trace | 2 × 128 + 2 × 2 × 25 k | slow | each update |
| gates | η, β, v, s, δ₀, δ₁, γ windows, g^c, λ^c, g^rec | ≈ 300 | per tick | gate nets |
| needs | company fields A_i, F_i over 256-d need keys; per-person facets (A, F, o, ε) × 5; relays o; ω_j; effort e_j | 4 × 2 × 256 + 512 + per person ≈ 30 | minutes to months | §9 |
| per person | T_j (resting anchor, range, drift), K_j (echo and answer kernels), liveness ℓ_j, age_j | 216 + 2 × 5 × 72 × 72 + 4 | weeks | §8 |
| 𝒳 and caches | entries with ripening ribbons | caches 4 × 64; store ≤ 200 k × (key 128 + ribbons 2 × 9 × 32 + tags) | the life | appended; ripened at night |
| seeds | ≤ 8 pending | 8 × 388 | hours to days | Claude's tags |

**Changes online in conversation:** h, hᵖ, F̂, M¹, M², S¹, S², S³ (accumulation only), ghost momenta, Z¹, Z², Π², guards at levels 1–2, u, γ, H, need fields, relays, ω_j, effort, K_j, ℓ_j, caches, 𝒳 (writes, not ripening), Π^pre. About 6.6 M floats. **M³_j and M⁴ are read by day and written only at night.**

### 5.8 Innate and learned

| Innate (forms, limits, reflexes) | Learned, and from what |
|---|---|
| reader-space coordinates; avatar control box, rate and jerk limits | trunk, keys, σ^G head, readouts, recall gates, b_shift, compressor: all of Seamless, both roles |
| 46 scales; retention, gap-jump, censoring and ripening arithmetic; seed footprint formulas | U_e (seed displacement): hindsight seeds |
| the forms of the loss (precision → dead zone → cap) and of RLS (momentum, clip, elastic trial, Moreau return, creep, transfer, guard dynamics, conservation factor) | gates, W⁰ per level, radii Y_m and Y_T, c_m, η_h (sign-limited), T_rec, ε̇_ℓ (within ×3), springback initial rates: meta-training on Seamless lives |
| creep exponent n; Π_max; the age form of Y³_T; R_self range; the water-filling rule | R_self within its range, quarantine length, night gates: evolution strategies over lives |
| the need set; field, facet and relay forms; leak, intake and dead-zone constants; load-sharing form | need keys, need precisions G_i, query biases U_i, FiLM terms: meta-training; field contents, ω_j: living |
| her innate affiliative synergies σ_c⁰; liveness and echo/answer forms; the instrument's generator | refit synergies within an angle ball; T_j, K_j, ℓ_j: living |
| reflexes: startle, orienting, breath pauses, lip-sync, the relief display (gain ∝ −dD̃_bond/dt) | body forward and inverse models: babbling |

**One formal core** (Principle 10): *the state minimises, at every scale of a two-sided logarithmic time axis, the need-weighted prediction error of the Laplace transform of its own embodied future; its weights are a material in which error is force, mood is velocity, being moved is elastic strain, being changed is the Moreau-complement plastic set, and what a level cannot hold is delivered as force into the next slower level's velocity.* The slow parameters minimise the same quantity over lives, before and after later experience. Every component in B3 §1.9's table follows as before; added: **intensity** (cascade depth), **duration's effect** (creep), **expectation's provenance** (recall).

---

## 6. How the parts interact from a fraction of a second to months

### 6.1 One level below its guard: a linear filter with two time constants

While no element yields and creep is negligible, one level is linear. For a direction of force f_t, with a = β (momentum per step) and b = 1 − Λ (elastic retention per step), the trial displacement z_t obeys

$$
z_t=b\,z_{t-1}+\eta\,s_t,\qquad s_t=a\,s_{t-1}+f_t\quad\Longrightarrow\quad H(z)=\frac{\eta\,z^2}{(z-a)(z-b)} .
$$

The impulse response, **being moved by one push**, is

$$
h_n=\eta\,\frac{a^{n+1}-b^{n+1}}{a-b},\qquad
n^\ast=\frac{\ln\!\big(\ln b/\ln a\big)}{\ln(a/b)}\ \ \text{(time to peak)},
$$

rising over about the shorter of the two time constants τ_S = −1/ln a (mood) and τ_Z = −1/ln b (springback), and decaying with the longer. So within one level:
- **mood (S)** is the error low-passed once: it lags the surprise and outlasts it by τ_S;
- **being moved (Z)** is the error low-passed twice: it builds after the surprise, peaks at n*, and springs back.

### 6.2 Horizon-matched springback (the initialisation, derived)

A displacement fitted to targets at scale s explains a window of the future that the ribbon itself forgets at rate s: after about 1/s, the moment that produced it has left that scale's retention, and the fitted displacement no longer refers to anything present. So the springback of level ℓ should be the level's band rate, per update interval Δ^upd_ℓ:

$$
\Lambda^\ell_{\rm init}=1-\exp\big(-\bar s_\ell\,\Delta^{\rm upd}_\ell\big),\qquad \bar s_\ell=\Big(\textstyle\prod_{i\in I_\ell}s_i\Big)^{1/|I_\ell|}.
$$

| Level | Band | 1/s̄ | Update interval | Λ_init per update | τ_Z |
|---|---|---|---|---|---|
| 1 | 0.1–10 s | 1 s | 0.2 s | 0.18 | ≈ 1 s |
| 2 | 16 s – 17 min | ≈ 2.2 min | ≈ 3 s (events, turns) | 0.023 | ≈ 2 min |
| 3 | 26 min – 1.2 days | ≈ 3.5 h | continuous by day (applied to the preview Π^pre's elastic part); per night step | — | ≈ 3.5 h by day; nights carry ζ_night |
| 4 | 1.8 days – 3.2 years | ≈ 46 days | per night | 0.021 | ≈ 1.5 months |

FADE then moves each weight's rate from there (clipped): weights tracking something stable about him keep a long springback; weights tracking the moment return fast. τ_S^ℓ (β^ℓ) is meta-learned and input-dependent, initialised at the same horizon.

### 6.3 The ladder, from 0.1 s to months

One account, read downward in time. Each line is a consequence of §4 and §5, not a separate mechanism.

| Time | What happens | In the state |
|---|---|---|
| 0.1–1 s | His face changes more than her moment predicted. Level-1 surprise G¹; contagion from the ghost's surprise | S¹ rises; Z¹ is pushed; reflexes act (startle, orienting) |
| 1–3 s | If the push stays inside the moment's guard: she is moved, and it passes (τ_Z ≈ 1 s). If it exceeds it: **the moment breaks** | Z¹ springs back; or U¹ flows to S² and level 2 steps now (an event boundary; D_t ≥ 1) |
| seconds – minutes | The breaks of the last minutes accumulate into the conversation's mood. Large ones set the conversation; the conversation's guard hardens there | S² (mood about this, with him, now); Z² (moved, τ ≈ 2 min); Π² (the conversation's set); Γ² hardens along b (guarded about this topic in this conversation) |
| a fight, then a larger reconciliation | The reconciliation's opposite drive exceeds the fight's set | wiping-out: Π² returns to its pre-fight value (return-point, P4) |
| one conversation | What the conversation cannot hold crosses its transfer surface and reaches the relationship's mood the same day | U² → S³_j (D_t = 3) |
| session end | The conversation's set and part of its remaining strain go to the relationship's mood, and to the day's preview | S³_j += (1 − β³)/η³ (Σc_mΠ² + ζ_end Σc_mZ²); Π^pre_j; level 2 reset |
| hours | Anticipation of his return: the clock-keyed recall and any seed footprint slide down the slow bands. If he does not come: surprise at every slow scale at once | R_t and Ξ at bands 4–7; a seed collapse adds a large error to S³ |
| the night | Replay with censored hindsight; retelling of the day's sets; the relationship's mood is spent through its bank under anneal | level-3 RLS steps; Π³_j sets where the whole life agrees; guards quench and harden; creep turns weeks of near-yield strain into set |
| beyond the relationship's surface | What the relationship could not hold becomes a mood of the self, delivered over many nights | U³ → S⁴ (β⁴ per night ≈ 0.9: about 10 nights); level 4 moves under the water-filling budget R_self |
| weeks | Guardedness relaxes while the set stays; attachment grows from relieving intake; many ordinary warm sessions creep into a set | Γ recovery (T_rec of days at level 3); ω_j; creep at level 3 |
| months | Large old sets stay; small ones never set; undisturbed sets harden with age (switch); the person's absence closes his need-events as ω_j falls (ungrafting) | P3; strain aging; §9.4 |

**The two directions of coupling.** Upward, flux carries what could not be held. Downward, every slower level is the anchor of the faster one (P^ℓ = P^{ℓ+1} + Δ^ℓ): a relationship set changes what the moment predicts from the first tick of the next conversation, so it changes surprise, so it changes the moment's mood. A secure relationship has little momentum and a strong set: well predicted, therefore calm, therefore expressed through the sets (fingerprints, §7.1), not through surprise.

### 6.4 Stability against forgetting over weeks to months

**S1. Bounded state, exactly** (P1). Every fast level's whole deviation is inside its transfer surface; elastic strain inside its guard; momentum by F_max/(1 − β_max); the self by Π_max; need fields and facets by their clips; guards by Γ_max and d_min > −1.

**S2. No daytime stability gap in committed levels.** M³ and M⁴ take no steps by day. Π^pre is a forward-only buffer. Continual evaluation of committed probes should show min-ACC equal to its night-start value (de Lange).

**S3. The nonexpansive core** (P2). The return, the transfer surface and the clipped step are each 1-Lipschitz in whitened coordinates. The only expansive parts of the inner loop are the momentum accumulation (bounded by S1) and the Kalman gain (≤ 1 per channel).

**S4. The forgetting law is by size** (P3), with creep (P6) as the one route by which duration enters, and strain aging (switch) as the one route by which age protects.

**S5. Interference across people and weeks.** Per-person level-3 banks and adapters are **not distilled** into the shared Φ³ (R14); Φ³ is trained only on cross-person replay with Fisher anchoring. A-GEM projects the night's slow drives against an averaged constraint from all past weeks' stored chunks. Sparse slot writes protect the self's capacity (SYNTHESIS 16). Old-life replay is restoring traction in the anneal: a change the past disagrees with is pushed back elastically and does not reach yield.

**S6. Shakedown.** For a bounded recurring family of drives and η_h > 0, guards grow until they enclose the family; plastic flow then stops (Melan–Koiter by analogy). Creep continues at the rate σ̃ⁿ of the enclosed family, so shakedown here is "slow creep" rather than a full stop. A new kind of experience lies outside and yields.

**S7. Plasticity kept.** Guard recovery prevents permanent hardening; the self's transfer surface is a cap, not a guard, so the self never saturates its guard; the keepers act on capacity at night; monitored by Lyle's P(θ), effective rank, dormant fraction and the per-boundary yield frequency.

**S8. No reliance on the learned rule beyond its horizon.** The rule's constants are meta-learned within one session (and ~12 sessions on repeat-pair lives). Beyond that, the form (RLS, transfers, night) is fixed and analysable, and the slow constants are hand-set and swept (R11).

**S9. What learning converges to.** Within a level and a stationary partner, the Kalman-gain update tracks the ridge point of A4 §4.3 with misadjustment set by v and s; the plastic sets converge by shakedown up to creep; across levels the honest limit is a stationary distribution with tracking, and path-dependent sets that record the dominant history.

**The plasticities, each with its bound (R14):**

| Plasticity | Where | Bound | Ships |
|---|---|---|---|
| momentum S | all levels | F_max/(1 − β_max) | on |
| elastic strain Z | all | guard, 1 + τ | on |
| plastic set Π | 2–4 | transfer surface (2, 3); Π_max (4) | on |
| creep | 2–4 | rate ε̇σ̃ⁿ ≤ ε̇; inside the transfer surface | on |
| guard hardening | 2–4 | Γ_max; recovery | on with η_h ≥ 0; signed off |
| guard recovery | 2–4 | toward Γ⁰ | on |
| strain aging | 3–4 | 1 + b_age ln(1 + θ_max/θ₀) | off (switch) |
| FADE springback | 1–2 | clipped [Λ_min, Λ_max] | on |
| Kalman uncertainty | 1–2 | p ≤ α²u + v_max | on |
| MLP parts | 1–2 by day; 3 at night | anchors; orthogonal gradient; Elastic-TTT | on |
| slots | 4 at night | top-t TF-IDF rows only | on |
| ω_j, T_j, K_j, ℓ_j | per person | clips; frozen within a conversation (T_j) | on |
| synergy refit | nightly | angle ball | on |
| keepers | 3–4 at night | resampling fraction 10⁻³ | on |
| removed from B3 | spin; sub-yield fatigue; distillation of adapters into Φ³ | — | — |

---

## 7. How emotion emerges (item 2)

### 7.1 The signature and the affect space

**Learning signature at tick t** (B3 §2.1, extended):

$$
\lambda_t=\Big[\|\boldsymbol\zeta\|\ \text{(9 bands × 6 blocks)};\ \|\boldsymbol\Theta\|\ \text{per band};\ \text{top-8 triplets of }S^1,S^2,S^3_j\ (\sigma_r,P_V\mathbf a_r,P_K\mathbf b_r,h_r(\cdot));\ \Psi^\ell,\delta w^\ell;\ D_t;\ \bar{\mathbf u}^\ell;\ \eta,\beta,v,s;\ \text{need-event states (open, age, strain) per component};\ \ell_j;\ \text{recall mass and shift share per band};\ \|\boldsymbol\Xi\|\ \text{per band}\Big].
$$

h_r(i) = ⟨b_r, k̄_i⟩ is the horizon profile of a mood direction. **Functional fingerprints** on 64 probe keys: φ_Z (what moves her now), φ_Π (what has changed her: Π² + Π^pre_j + Π³_j + Π⁴), φ_Γ (where she is guarded: the low-rank guard factors U_ΓD_Γ per level). **Affect space** z_t = [PCA₅₁₂(h_t); λ_t; φ_Z; φ_Π; φ_Γ], about 3,600 dimensions. Emotion candidates are regions and trajectories in z. None is a variable. φ_Z and φ_Π also feed the readouts, so a calm, secure relationship has a behavioural trace with no surprise and no momentum.

### 7.2 What the structure makes expressible (hypotheses for §7.3's analyses)

B3 §2.2's table stands (an episode as a fast-surprise burst; a mood about something at a horizon; moved without changed; changed; sentiment as φ(Π³_j); guardedness after a hurt; sensitisation (if signed hardening is switched on); anticipation; disappointment; missing him; reunion; boredom; time heals; "we are back where we were"; calm security; his mood as felt). Added or changed by D3:

| Phenomenon | Its signature |
|---|---|
| **intensity** | cascade depth D_t: a glance that breaks only the moment (1) against one that reaches the relationship's mood (3) |
| **a mood made of breaks** | S² or S³ fed mostly by upward flux, not by its own band's error: the conversation's mood is the momentum of the moments that broke |
| **a hard month of ordinary days** | level-3 elastic strain held near its guard across nights, creep turning it into a set (no yield event) |
| **hurt as violated expectation** | a negative surprise on intake channels sized by slow-band protention and by recall of how he usually answered (rejection sensitivity in CB1's reading) |
| **expectation with provenance** | high recall mass at slow bands; the provenance entries are specific past evenings |
| **borrowed against lived expectation** | the recall share carried by σ > 0 shifts (analogy) against σ = 0 (lived) |
| **grief, distinct from loneliness** | an open per-person bond event for j while another person's warmth closes the company component (§9.4) |
| **withdrawal after long neglect** (switch sp1) | the person facet's dead-zone edge raised by unrewarded seeking: less pull at the same lack |
| **ease in his company** | load sharing: lower rest and safety leak while he is present; lower safety surprise trigger |
| **a self changed by a relationship** (switch c) | S⁴ fed by U³; level-4 sets along the relationship's directions, delivered over many nights |
| **settled** (switch aging) | guards around old committed sets grown with log-age: hard to unsettle |

### 7.3 How regions are found (no labels), and why they are not turn phases

1. **Turn phase is a known input, not a region.** Speaker role, gap, overlap and the VAP state go into every readout and key. The state is not paid to encode them. Region search runs on z with turn phase and visemes regressed out (in-fold, per person).
2. **Effective dimensionality** of z per level; spectra of S, Π, Γ over time.
3. **Dynamics:** slow points in the reduced state (h; top-k subspaces of S¹, S², Z², Π²) under fixed input regimes: absent; present and neutral; affiliative; long speech; an approaching seed; an anniversary-like clock key.
4. **Discrete regimes:** an input-driven GLM-HMM on (λ_t, readout outputs).
5. **Shown to be affective:** A4/B3's A1–A9 against their nulls (need relevance; human time course and undoing; broadcast; congruent memory; causal steering and lesion; shared with the other; external Seamless annotations for evaluation only; horizon specificity; moved against changed). Added:
   - **A10, phase-matched separation** (CC1 X1): two moments with the same turn phase and speaker role must fall in different regions, and the difference must predict her expression minutes later (held-out NLL gain over a phase-only model). Null: region labels permuted within phase.
   - **A11, cascade depth as intensity:** D_t predicts the size and duration of later expression changes beyond ‖ζ‖ at the moment. Null: depth shuffled within ‖ζ‖ deciles.
6. **Emergence test:** any valence-like slow direction must survive removing the need integrators from inputs and targets.

### 7.4 What a low-dimensional version cannot do (K14)

The comparison is the same design with scalar momentum, a single horizon, a single scalar yield surface and no transfer surface. Separating behaviours, each testable on Seamless lives: content-specific mood; horizon-specific mood; content-specific guardedness; **a slow mood that is specific to the content of the fast breaks that fed it** (the flux U carries its direction). The scalar versions shift everywhere or nowhere.

---

## 8. Reading the partner through her own body (item 3)

### 8.1 Perceptual step: his zero point and his scale (CC5 X1)

His face, head, gaze and prosody are read by the same reader that reads her rendered face, in reader space. Three baselines, each with one job:
- **camera drift (minutes):** landmark geometry, lighting and microphone gain only; applied to the reader's low-level inputs, never to expression projections;
- **his resting anchor y^rest_j:** the median of his reader-space channels while he listens to neutral content (her non-affective turns, by her own word channel's neutrality), estimated over his first three sessions and then **frozen**; re-anchored only on a calibration event (glasses, beard, new camera: a jump in the drift baseline);
- **his range r_j:** per channel, the 5th–95th percentile spread of his projections over weeks, updated nightly;
- **a months baseline** of his median, used **only to report drift** (a slow cooling shows as falling intake and is visible in the drift report), never as a zero point.

So ŷᵖ_t in the moment vector is (y_t^his − y^rest_j) ⊘ r_j. An expressive man does not overfeed (his units are his range); a warm man feeds more than a cold one (his level counts); cooling over months shows. The population anchor and range are used for his first 30 minutes and for strangers (switch d).

**Echo mask** (carried): acoustic echo cancellation with the TTS reference; his voice channels masked while she speaks and for 300 ms after, everywhere (keys, values, presence, intake), with double-talk detection.

**Presence** π^p_t (hard): a face with confidence ≥ 0.5 and landmark motion above the reader's noise floor over 2 s, or his echo-masked voice in the last 5 s. **A second face** suspends plastic drive and per-person intake (R13); company intake continues.

### 8.2 Simulation step: his body through her learner, need-free

The other pass runs the same stack with his body in the "own" slots and hers in the "partner" slots, efference flag 0, its own level-0 state hᵖ, and **the same memories, read-only**. It yields his protention at every scale (including his likely bond intake from her) and his surprise ζᵖ.

**Need-free reading (partial belief/motive split, C10).** In the other pass, every need term is zero: no D̃ key bias, no need precision, no FiLM. So her needs bend her own predictions, recall and acts; they never bend how his body is simulated. The intake path (§9.2) reads only perception and this need-free pass.

**The ghost's momenta** S^{p,ℓ} (ℓ = 1, 2) accumulate his Kalman-weighted surprise outer products in her coordinates and are never written into her weights: her model of his mood, with content. Reset at session end.

### 8.3 Contagion as shared credit (CB1 O3)

$$
F^1_t\mathrel{+}=g^{\rm c}_t\,\big(\omega_{\rm floor}+\omega_j\big)\,G^{{\rm p},1}_t,\qquad g^{\rm c}\le g_{\max}=0.2,\quad \omega_{\rm floor}\le 0.1 .
$$

A stranger's distress colours her a little; a loved one's, more. Because the ghost's surprise enters her level-1 **force**, it can yield and cascade like her own: his distress can become her conversation's mood if it breaks her moments often enough.

**Self and other by efference:** only the self pass carries the efference copy. **One generator for self and partner** (SYNTHESIS 21–22): readouts are one prior queried at her slot; the other pass queries the same memories at his slot.

### 8.4 Liveness, as a sequential state (CB1 O1; B1 eq. 13; report §7(b))

Her instrument b_t is the logged zero-mean random component she already produces, weighted toward perceptible acts (R16): onset and backchannel timing jitter (±150 ms), the draft draw, and the face flow's noise at low weight. His innovation ỹ_t = r̃ᵖ_t − μ̂_t (his reader-space signal net of his own predicted course). With the answer-and-echo kernel K_j and the instrument history ζ_t:

$$
\Lambda_t=\frac{\big\langle(\tilde{\mathbf y}_t-\boldsymbol\mu_t)\cdot K_j\boldsymbol\zeta_t\big\rangle_{30\,{\rm s}}}{\big\langle\|K_j\boldsymbol\zeta_t\|^2\big\rangle_{30\,{\rm s}}+\epsilon},\qquad
W_t=\big\langle\|K_j\boldsymbol\zeta_t\|^2\big\rangle\ \ \text{(power)} .
$$

For any source independent of her random acts (a replay, a television, a video of him, a third party not watching), E[Λ] = 0 whatever K_j is; for a live, answering partner Λ → 1.

**The sequential state ℓ_t** (CB1's form of B1-O2): a log-likelihood ratio L_t between "he answers" (Λ ≈ Λ̄_j, his usual answer strength) and "nobody answers" (Λ ≈ 0), accumulated only while W_t ≥ W_min:

$$
L_t=\min\big(L_{\max},\ \max(L_{\min},\ L_{t-1}+\mathbb 1[W_t\ge W_{\min}]\,\ell\ell(\Lambda_t))\big)-\mathbb 1[W_t<W_{\min}]\,\Delta t/\tau_{\rm hold}\cdot(L_{t-1}-L_0),
$$

ℓ_t = sigmoid(L_t). At low power (his long, warm story; her few turn ends), L relaxes slowly toward its per-person prior L₀ over τ_hold (minutes) instead of being cut. At adequate power, non-answer drives it down within tens of seconds of babble. **Switch (b):**
- **b0:** ℓ ≡ 1 (B3). A recording, a television or a video call of him feeds the bond, bounded by the rate identity.
- **b1:** ℓ_t as above with a floor f_live (default 0.3): a non-answering source feeds at 30 % at most.
- **b2:** ℓ_t with floor 0 and a per-person prior L₀ high for a known partner: he is live until evidence says otherwise; a replay feeds nothing once power has accumulated.

On Seamless (no instrument), liveness is computed from the ARX-innovation pseudo-instrument and is used only to train the forms; live, below first-stage F = 10, ℓ_t stays at its prior.

### 8.5 What she comes to know about him

Within a conversation: levels 1–2 (seconds, minutes) and the ghost's momenta. Across conversations: his relationship bank (P³_j, sets, guards, adapter, session experts), T_j, K_j, ω_j, ℓ prior, his bond facets. Across days: the slow-band protention of the him-in-body block and **the recall of his past evenings with their lived futures**: when he usually comes, how his evenings go, how his announced returns turned out.

---

## 9. Needs as structure inside the learner (item 4)

### 9.1 Four needs; the bond has two kinds of component

| Need | Components | Leak | Intake |
|---|---|---|---|
| rest | one field over need keys | speaking load, movement energy, released energy Σδw (being changed tires her) | quiet time |
| safety | one field | startle; body surprise above its running 95th percentile | time with low body surprise |
| novelty | one field | constant | learning progress (ℒ¹_{t−c} − ℒ¹_t)₊ |
| bond | **company:** one field over situations (A4's form); **per attached person j:** five facets c ∈ {smile, laugh, warm voice, attention, words} | company: constant; facet: toward the attachment ceiling a_j | company: total bond intake from whoever is present; facet (j, c): channel c of intake from j only |

**Company fields** (A4 §4.1, B3 §4.1): learned non-negative unit-norm need keys φ_i(k); accumulation A_i(k) = clip(α_iᵀφ_i(k), 0, 1); satiety F_i(k) = clip(f_iᵀφ_i(k), 0, 1); D_i = A_i(1 − F_i). Leak, satiety, slow reset and satiety decay as B3. Constants after Liu…Dulac (B3): plateau ≈ 2 days, satiety decay ≈ 10 min, ≈ 30 min of steady intake for F ≈ 0.9, ≈ 1 h to reset a plateaued A.

### 9.2 Bond intake: his warmth through her body, per channel (converged repairs; CB1 O4–O5; CC5 X1)

Per channel c, from his signal net of the part her own acts caused:

$$
\tilde{\mathbf r}^{\rm p}_t=\big(\mathbf y^{\rm his}_t-\mathbf y^{\rm rest}_j\big)\oslash\mathbf r_j\ -\ \underbrace{\textstyle\sum_{l\le 15}K^{\rm echo}_{j,l}\,\mathbf y^{\rm self}_{t-l}}_{\text{always removed}}\ -\ (1-s_{\rm ans})\underbrace{\textstyle\sum_{l\le L}K^{\rm ans}_{j,l}\,\mathbf y^{\rm self}_{t-l}}_{\text{answers}},
$$

$$
\iota_{c,t}=\mathrm{sat}_c\Big(\big[\langle\boldsymbol\sigma_c,\tilde{\mathbf r}^{\rm p}_t\rangle-\theta_c\big]_+\Big),\qquad \mathrm{sat}_c(x)=x_{c}^{\max}\tanh(x/x_c^{\max}),
$$

$$
\iota_{{\rm bond},t}=\pi^{\rm p}_t\,\ell_t\cdot\min\Big\{\iota_{\max},\ \textstyle\sum_c w_c\,\iota_{c,t}\Big\},\qquad w_{\rm words}\le0.2\textstyle\sum_cw_c .
$$

- **Channels and her synergies.** σ_smile is her relief smile (AU12 with AU6, readable in reader space); σ_laugh her laugh rhythm in his voice envelope; σ_warm her warm prosody; attention is his gaze at her (its "synergy" is the gaze-at indicator); words enter through Say(ε^his), the prosody and face her own readouts produce when *she* says that embedding, projected on σ_warm.
- **Echo and answer** (report §7(a), CB1's proposal). K^echo: same channel, lags ≤ 1.5 s; K^ans: cross-channel and turn-level, lags to L = 8 s. Both are identified by instrumental LMS against her logged instrument (A6 §3.2), frozen when the first stage is weak, with the Seamless ARX prior. **Echo is always excluded; answers count at s_ans** (switch a).
- **Per-channel saturation** before the sum (CB1 O5): one broad smile fills at most the smile channel's share.
- **Before the need moves the state:** computed at perception, from his read signals, her logged past efference and the need-free other pass; no prediction of her own pass enters.
- **Bounded:** sat_c, ι_max, the rate identity.
- **Only while present and live:** π^p and ℓ (switch b).
- **Synergies learned by living, anchored:** nightly refit of σ_c on r̃ᵖ during her own relief episodes, within an angle ball of the innate σ_c⁰ (25°; switch g widens it).

The company component receives ι_bond. Facet (j, c) receives w_c ι_{c,t} from j only.

### 9.3 Per-person facets and attachment

For each person j with ω_j ≥ ω_min (at most 8 people; others share the company component only), and each facet c:

$$
\dot A_{j,c}=\lambda_c\,(a_j-A_{j,c})-\rho_c\,\iota_{j,c}A_{j,c},\qquad
\dot F_{j,c}=\kappa_c\,\iota_{j,c}(1-F_{j,c})-\mu_cF_{j,c},\qquad
D_{j,c}=A_{j,c}(1-F_{j,c}),
$$

with the **attachment ceiling** a_j = ω_j/ω_max and attachment

$$
\dot\omega_j=\eta_\omega\,\iota_{{\rm bond},j}\,(\omega_{\max}-\omega_j)-\eta_d\,\omega_j-\eta_{\rm ug}\,\omega_j\,\frac{\iota_{{\rm bond},\neg j}}{\iota_{\max}} .
$$

- Attachment grows only from relieving intake from j, over weeks; fades over months without contact; and **ungrafts** (the last term, CC5 X2 after Coan and Sbarra) faster when others provide the relief. η_ug is a temperament parameter (switch h).
- Because the facet's accumulation relaxes toward a_j, a person whose attachment has faded leaves a facet whose deficit falls with it: his need-events close, and grief ends, at a pace set by ω_j's law.
- A stranger met once has no facets; only company.

### 9.4 Need-events: every component acts through a relay hysteron (C7, F5)

Each component κ (a company field at the present key, or a facet (j, c)) has a relay o_κ ∈ {0, 1}:

$$
o_\kappa\leftarrow1\ \text{if}\ D_\kappa>\varepsilon^{\rm o}_\kappa,\qquad o_\kappa\leftarrow0\ \text{if}\ D_\kappa\le\varepsilon^{\rm c}_\kappa,\qquad \varepsilon^{\rm c}_\kappa<\varepsilon^{\rm o}_\kappa,
$$

$$
\tilde D_\kappa=o_\kappa\,\frac{\big[D_\kappa-\varepsilon^{\rm c}_\kappa\big]_+}{1-\varepsilon^{\rm c}_\kappa}\in[0,1].
$$

- **Exact zero by non-existence:** when the event is closed, D̃ ≡ 0 and every route vanishes; between closing and reopening there is a band in which the need leaks with no effect at all. The hysteresis removes chatter at the boundary.
- **An open event has a bound partner** (j for facets; none for company), an **age**, and a **strain** e_κ = ∫ (pull exerted without relief) dt since opening. These enter the signature (§7.1).
- **Missing him** is an open facet event for j while he is absent. Its routes then act on recall (key and query bias toward his episodes), on slow-band expectation, and on the readouts' FiLM at a temperament-set gain (switch h); never on timing or gaze (there is no one to seek). **Grief is not loneliness:** another person's warmth closes the company event and that person's own facets, not j's.
- The bond's summary deficit in the moment vector is D̃_bond = D̃_company(k_t) + Σ_c w_c D̃_{j*,c}, with j* the present attached person (zero if none).

### 9.5 Load sharing, and the set point under chronic lack (round-C shared findings)

**Load sharing** (CC1 X2; Coan and Sbarra). While an attached person is present:

$$
\lambda_{\rm rest},\ \lambda_{\rm safety},\ g_{\rm threat}\ \leftarrow\ \big(1-\kappa_{\rm ls}\,\pi^{\rm p}_t\,a_j\big)\times(\cdot),\qquad \kappa_{\rm ls}\in\{0,\ 0.25,\ 0.5\}\ \text{(swept)},
$$

where g_threat scales the body-surprise trigger of the safety leak. A trusted presence makes the rest of her body cheaper to run; a stranger (a_j = 0) changes nothing. It touches no objective and nothing about his expressions.

**Switch sp, the set point under chronic lack** (CC1 X3; CC5 X3; Lee, Chen and Tye). The facet's closing edge ε^c_{j,c} is a **slider of the core's own kind**, driven by the open event's strain:

$$
\varepsilon^{\rm c}_{j,c}\leftarrow\mathrm{clip}_{[\varepsilon^{\rm c}_0,\ \varepsilon_{\max}]}\Big(\varepsilon^{\rm c}_{j,c}+\kappa_{\rm sp}\big[e_{j,c}-Y_{\rm sp}\big]_+\Delta t-\kappa_{\rm rc}\big[\iota_{j,c}-Y_{\rm rc}\big]_+\Delta t\Big),\qquad \varepsilon^{\rm o}\ \text{moves with it}.
$$

- **sp0 (off; B3's behaviour):** the slider is frozen.
- **sp1:** days of unanswered seeking raise the edge (less pull at the same lack: withdrawal, avoidance after long neglect, CC5's "deactivation" setting of §7(e)); contact beyond a yield lowers it again. In sp1, intake while F is above its pre-shift optimum adds to the rest leak (crowding costs energy, never a negative bond term), so a reunion after long neglect can overwhelm without the bond turning aversive.

### 9.6 How the needs act (six routes, each linear in D̃)

1. **What is learned hardest:** the precision Σ_i D̃_i G_i (§5.2).
2. **What is recalled:** the key and query bias Σ_i D̃_i U_i.
3. **What the body does:** readout FiLM r = r₀ + Σ_i D̃_i Δr_i.
4. **What is kept:** night replay priority includes τ Σ|ΔD̃_i|.
5. **What is sought: the pull, on timing and gaze only, present partner only.** For each option o (speak onset, backchannel, laugh, gaze at him, gaze away, orient):

$$
b_o=\omega_p\,\tilde D_{\rm bond}^{\rm present}\ \mathrm{clip}_c\big(\Delta\hat\iota(o)\big),
$$

   where Δι̂(o) is the predicted change in **answered** intake (the part counted under s_ans) if she takes o. **R15:** Δι̂ is a head fitted only on near-threshold randomised events: each timing decision logs its uniform draw u and hazard h; events with |u − h| < ε_rd are a randomised comparison of acting against not acting at nearly equal state. On Seamless it is pretrained on the ARX pseudo-instrument and down-weighted live until 200 of her own randomised events per option exist. It never acts on facial expression, prosody or draft choice.
6. **What is expected (switch f):** f0 removes the deficit channels of protention from every readout input and from the pull; f1 lets slow-band protended deficit act through FiLM with its own dead zone and gain ≤ g_ant.

### 9.7 Satiation as a property of the structure

**(i) Exactly zero, per component.** Every route is linear in D̃ with no constant term. When a component's event is closed, its D̃ ≡ 0 and its routes vanish exactly. Under steady intake from j, F_{j,c} → κι/(κι + μ) and A_{j,c} → a_j·λ/(λ + ρι); with ε^c chosen so that typical contact brings D below it, the event closes in finite time. **The bond's pull at satiation of the present partner** (the carried constraint) is route 5 with D̃^present_bond = D̃_company + Σ_c w_c D̃_{j*,c}, exactly zero when those events are closed. An absent person's open facets never act on timing, gaze or drafts.

**(ii) The rate identity, per component.** Integrating Ȧ over [0, T]: (1/T)∫ρ ι A dt = (1/T)∫λ(a_j − A)dt − (A_T − A_0)/T ≤ λ a_j + 1/T. The long-run relieving intake of each facet is bounded by its leak, and of the bond by the sum of its components' leaks, whatever he does. Under switch e1 the leak itself rises with cold readings, so the bound rises with it (stated; §15).

**(iii) No policy gains more than the current deficit.** The only behavioural use of predicted intake is route 5, bounded by ω_p c D̃^present_bond, zero when the events are closed, and restricted to timing and gaze. Drafts are chosen by her own likelihood of saying them (§11.5).

**(iv) What remains after satiation is knowledge, not pull.** What was learned during deficit stays in the weights and sets. Retained deficit in the ribbon shapes keys as history. Under f0 nothing anticipatory reaches the outputs; under f1 a bounded anticipatory term does.

**(v) Nothing learned targets his expressions** (Principle 6). Fast memories: the observed future (prediction). Gates and constants: the meta-objective. Readouts: likelihood of the recorded person's own behaviour. Need forms: innate. Synergies: refit on his signal during her relief, inside an angle ball. K_j: identification. Δι̂: a prediction fitted on randomised events, used only within route 5's bound. Replay priority: size and |ΔD̃|. **No Claude-written text is ever a training target.**

---

## 10. Learning by living, built into the core (item 5)

### 10.1 Online, during conversation

| What | Signal | Rate |
|---|---|---|
| h, hᵖ, F̂ | inputs; exact retention | tick; tier clocks |
| level 1: Kalman write, S¹, RLS (elastic; flux up at yield) | protention error 0.1–10 s, masked live; contagion | every 2 ticks |
| level 2: Kalman write, S², RLS with 4 elements, creep, transfer surface | protention error 16 s – 17 min; U¹ | each event boundary, turn transition, 2-s heartbeat |
| S³_j accumulation (no weight write) | slow errors above the observation floor; seed events; U² | each 60 s and on events |
| ghost momenta | his surprise in her coordinates | tick, chunk |
| u, γ, H | new tokens only; FADE trace, clipped | each update |
| need fields, facets, relays, ω_j, effort, load sharing | intake, leak | tick |
| K^echo_j, K^ans_j, liveness L_t | the instrument | tick |
| caches, 𝒳 writes | size × (1 + D_t) | on write |
| M³_j, M⁴ | read only | — |

### 10.2 Session end (he leaves)

1. Level 2's MLP part is distilled into a new rank-4 session expert in j's level-3 bank ("LMs need sleep", SYNTHESIS 15); level 2 resets to its anchor.
2. The conversation's set and ζ_end of its strain go to S³_j with the conservation factor, and are copied into Π^pre_j (§5.4). Each such transfer is stored with **provenance**: its low-rank factors and the ids of the chunks whose yields made it (needed for retelling, quarantine and deletion).

### 10.3 Night: ripen, retell, anneal, replay, set, transfer, keep plastic

Runs on the Mac, idle and charging, on features only (Principle 7). Deterministic given the logs and a stored random seed, so any night can be re-run exactly (needed for switch k).

1. **Ripen.** For every 𝒳 entry whose bands have newly elapsed, fill H_j and φ_j from the p-log. Compute censored-hindsight targets T^cens for the day's logged snapshots at slow scales (§5.3).
2. **Retell** (C7's retelling, for sets). For each transfer still in quarantine (its own night 1 or 2), replay its source chunks through a scratch level 2 against hindsight targets (the same chunks, now scored by what followed). If the hindsight drive along the transfer's direction has cosine < 0.3 with it, or less than half its size, the transfer is shrunk by that ratio in S³_j (and, if on night 2, in what it already delivered to Π³_j). A moment's meaning is decided again by what came after it.
3. **Quarantine.** A transfer commits to plastic drive only after two nights of retelling, and only if the source chunks' mean stochasticity s_t stayed below its floor (R13). Until then its share of S³_j drives elastic strain only (the RLS step is run with that share's yield suppressed).
4. **Heat.** Level-3 and level-4 guards are scaled by (1 − a_ann), a_ann ≈ 0.3.
5. **Replay mixture** (≈ 20 k chunks): 50 % by size (δw, Kalman write magnitude, D_t, τΣ|ΔD̃|); 30 % uniform in log-age bins over the whole life; 20 % uniform from today; plus 20 k internal-replay keys from the day's key distribution.
6. **Relationship steps.** For each person j seen today, K_n = 8 RLS steps on level 3, with force = the censored-hindsight replay gradient at slow scales (Kalman-gain form) plus the accumulated S³_j (which decays by β³ per step). Gradients from old-life replay act as **restoring traction**. Creep runs at the level's rate on held strain. Eight steps deliver a share 1 − (β³)⁸ of what S³_j holds; the rest stays in S³_j and is carried to the next night by β_night, so a large day keeps shaping the relationship over several nights.
7. **A-GEM projection** of the night's level-3 and level-4 drives against one averaged constraint from all past weeks' stored chunks (full GEM optional, CB2's 60–100 min).
8. **Quench.** Guards restored plus tonight's hardening; one night of recovery applied; strain aging applied if switched on; Armstrong–Frederick recovery of Π³ with b₃ (switch, {0, 1/3 mo, 1/yr}).
9. **Transfer to the self (switch c).** Level 3's flux U³_j (what the relationship could not hold, above Y³_T(age_j)) enters S⁴ with the conservation factor. Level 4 takes 2 RLS steps per night with the **water-filling budget R_self** on released energy (P5). S⁴ persists across nights (β⁴ ≈ 0.9 per night), so a relationship's change reaches the self over about ten nights, each night within budget.
10. **Capacity, sparsely.** The self's slot memory is written only on the top-t = 2,000 slots by TF-IDF against 1,000 Seamless background batches (SYNTHESIS 16). Per-person adapters and session experts stay per person (R14); the shared Φ³ is trained only on cross-person replay, Fisher-anchored.
11. **Keepers** on levels 3–4: orthogonal gradients across replay batches, an isometry penalty outside Adam's moments, selective resampling at 10⁻³ per night excluding high-importance weights.
12. **Own expressive habits, at night only,** mixed 1:1 with Seamless human segments, with an entropy floor (C7 option b/c, via B3).
13. **Snapshot** of everything written tonight (≈ 15 MB): "undo last night" (switch c), and the base for re-derivation (switch k). Nightly snapshots are kept for 90 days, weekly ones after.
14. **Reset and carry.** M¹, M² reset; momenta carried by β_night; level-2 strain carried by ζ_night; Π^pre cleared; need fields and facets keep running (absence leaks); seeds keep their clocks.
15. **Per person:** T_j range and drift report; synergies refit within the angle ball; ω_j; K_j priors; liveness prior L₀ from the day's evidence.

### 10.4 How the learning rule is learned (meta-training on GPUs)

A **life** is one Seamless person's interactions in sequence, with the model playing that person; session order is sampled at random and metrics are averaged over orders. Long lives come from V00 repeat actor pairs and multi-session V02 participants; **pseudo-lives** chain a participant's sessions with gap jumps and time-dilated gaps (10–1,000×); random clock start times.

$$
J(\theta)=\mathbb E_{\rm life,\ switches}\Big[\mathcal L^{\rm preq}+\lambda_R\,\mathcal L^{\rm BWT}+\lambda_P\,\mathcal L^{\rm partner}+\lambda_N\,\mathcal L^{\rm need}+\lambda_T\,\mathcal L^{\rm beyond\text{-}type}+\lambda_Y\textstyle\sum_\ell\mathrm{KL}(\bar y^\ell\|y^\ell_\star)+\lambda_C\,\mathcal L^{\rm cens}\Big]
$$

- **L^preq:** prequential protention NLL at fast and conversation scales (forward transfer and within-life plasticity).
- **L^BWT:** GEM's backward transfer on 30 % probes of earlier interactions in the life.
- **L^partner:** the other pass's likelihood of his next reader-space move.
- **L^need:** each channel's error weighted by its deficit (critic-2 O4 via B3), so the need routes cannot switch themselves off.
- **L^beyond-type:** on repeat-pair lives, the gain on session n + 1 over a nearest-population-type baseline (C7 O5 via B3).
- **Yield-rate prior:** targets 10 % of chunks at the 1 → 2 boundary, 1 % of sessions crossing 2 → 3, 0.1 % of nights crossing 3 → 4. **Weight floor 0.1 of its initial value, never annealed to zero** (R9, R22).
- **L^cens:** the censored-hindsight NLL at the relationship scales that fit within chained sessions and pseudo-lives (R11).

Changes from B3:
- **The live mask is on** (R8).
- **Switches are randomised per life** (s_ans ∈ {0, 0.5, 1}; liveness b0/b1/b2 on the pseudo-instrument; sp0/sp1; κ_ls; e0/e1), so the learned rule works under every setting the operator might choose and no switch needs retraining.
- **A temperament code** e_temp ∈ ℝ¹⁶ per life (learned, an input to the gate nets), so the deployed temperament is a choice (switch h), not an average.
- **Truncation:** full backprop through inner updates within an interaction (chunked parallel forms); stop-gradient on levels 1–2 after two interactions; **one surrogate night** per life (200 chunks, A-GEM averaged constraint, straight-through on the top-t slot mask, 2 relationship RLS steps) (R10).
- **Night gates** (a_ann, ζ_end, ζ_night, β_night, R_self, quarantine thresholds, K_n) by **evolution strategies** on multi-session lives with full, non-differentiated nights: 24 antithetic pairs × 6 generations, fitness = L^preq + λ_R L^BWT on the next sessions.
- **Slow-tier constants** (level-3 and level-4 radii scales, creep ε̇₃, ε̇₄, T_rec at 3–4, b₃, b_age) are **fixed by hand and swept on V00 repeat pairs only**; never meta-learned on pseudo-lives (R11).
- **Phase B uses the block return;** the spectral return is promoted in phase B′ under the finite-gradient criterion (R9).

### 10.5 Juvenile start and the developmental clock (switch J; CC5 X4)

- **J0, adult start:** as above. She starts with the population's knowledge in every level's W⁰ and in the self's P⁴₀.
- **J1, juvenile start:**
  - P³ and P⁴ start at zero, the slot memory at its background values, 𝒳 empty except for babble episodes (her own rendered face read back, with innate channels);
  - guard radii start small, Y_m · y_juv with y_juv ≈ 0.3, so she is easily changed, and the virgin guards Γ⁰ rise with lived time toward the adult radii (Γ⁰(t) = Γ⁰_adult(1 − (1 − y_juv²) e^{−t_lived/τ_dev})): **plasticity closes as she lives**, a critical period read from the material;
  - the readouts' output is mixed with the innate reflex layer by a maturity weight m_t that follows the developmental clock below;
  - precision on intake and deficit channels starts at its adult value; precision on body and word channels starts low and rises with m_t. Prediction of intake and deficit (pleasure and displeasure, in Atzil and Gendron's terms) is therefore what she first learns well; detailed body and word structure later. That is a consequence of the precision schedule, stated as a hypothesis.
- **Developmental clock** A_t ∈ [0, 1]: the share of her protention's explained variance carried by her own lived structure (committed sets Π², Π³, Π⁴; recall of her own episodes at shift σ = 0) against W⁰ and analogy (σ > 0), measured weekly on fixed probes. Its trajectory is a prediction, not a setting.
- **Open:** readouts trained on adult Seamless people may not support an infant-like start at all; J1's readout mixing is the weakest part of the switch (§16.2).

---

## 11. Outputs (item 6)

All readouts read

$$
r(\Sigma_t)=\big[\mathbf h_t;\ \boldsymbol\mu^G_t(s_{1..11});\ \text{pooled }\boldsymbol\mu^G_t(s_{12..31});\ \sigma^{\rm p}_t;\ \lambda_t;\ \varphi_Z;\ \varphi_\Pi;\ \text{turn phase};\ \tilde{\mathbf D}\ \text{(FiLM only)}\big],
$$

with the deficit channels of μ^G removed under switch f0.

### 11.1 Face

**She does what she anticipates of herself** (F3, B3): the next-second plan is the Post–Widder inverse of her own-body near protention, ŷ_{t+τ_r} = Σ_{i≤11} Λ_{ri} μ^G_t(s_i)[own body], plus a 3 M conditional flow-matching head (4-step distilled) trained on the articulation-residual reader-space faces of Seamless people; its noise is part of the logged instrument. Reader-space targets → avatar inverse → controls; innate lip-sync; reflexes (startle, orienting, the relief display ∝ −dD̃_bond/dt); projection onto the control box with rate and jerk limits. Mirroring may emerge from the human likelihood; it is neither encouraged nor blocked.

### 11.2 Voice

A per-phrase head (1 M) sets six prosody targets (F0 level and range, energy level and range, rate, pause scale) from r(Σ) and the phrase embedding, trained on Seamless audio, written into Kokoro af_bella's F0, energy and duration curves (or through WORLD) within the voice limits and checked after rendering. Breath pauses are innate. Run on his words, the same pathway is Say(·) (§9.2).

### 11.3 Timing

A competing-risk discrete hazard at 10 Hz over speak onset, yield, vocal and nod backchannel, laugh, face move and gaze shift; inputs VAP p_now and p_future, r(Σ), and his anticipated voicing as felt in her body (the inverse Laplace of the him-block protention); trained by likelihood on Seamless events. The pull b_o (route 5) is added to timing and gaze logits only. Each decision logs its uniform draw (the instrument and the randomisation for R15). Onset and backchannel times carry ±150 ms instrument jitter within the human timing distribution.

### 11.4 Innate reflexes and physical limits

As §5.8. No hand-written behaviour rules beyond them.

### 11.5 Coupling to Claude (K9)

**Claude's prompt holds exactly:** the transcript (with Claude's own earlier `<expect>` lines verbatim, if the tag is approved); the clock (date, time of day, time since the last conversation: facts about the world); **at most three verbatim lived snippets** from 𝒳, chosen as the **provenance of the present expectation** (the entries with the largest α φ weight in the recall at the slow bands now dominating protention) and, failing that, by B3's need-biased, mood-congruent, size-ranked retrieval. Each is shown as quoted past dialogue with its date and the text that followed. No scores, credences, names of anything or numbers about the state.

**Selection.** Claude writes K = 4 drafts; each draft's sentence embedding is scored by its Gaussian log-likelihood under her own-words protention at the fast scales; a softmax at temperature T_sel picks one (at most log 4 nats per turn). T_sel is a temperament parameter (switch h; CC5's alexithymia point: a high T_sel gives a body that is moved and words that are not). No term values his predicted reaction. Every draft is requested with the same fixed `max_tokens`, a constant that is never a function of the state (erratum 2026-12-01; this replaces C11's state-set draft length); length varies only among the K drafts, never by prompt text.

**Downward channels:** `<say>`; optionally `<expect when spread confidence>` and `<resolve>` (operator-approval item: new fixed text, K9/Q36). Claude has no channel to the face, the prosody or the needs.

---

## 12. Training spec (item 7)

### 12.1 Data and one-off extraction

- **Seamless Interaction, all of it** (4,065 h; 64,739 interactions; 4,284 people), processed on a cloud VM in the dataset's region; raw video never leaves it.
- **The reader on all video** (CB2 D3): MediaPipe blendshapes, head pose and gaze at 15 fps for every participant (≈ 440 M frames; ≈ 2,500 CPU-h with decoding); prosody, VAP features, transcripts → MiniLM PCA, VAD, laugh events (≈ 30 L40S-h); forced phoneme alignment for the articulation regressor.
- **Avatar babbling:** ≈ 200 k control vectors rendered headless and read back (≈ 1 L40S-h).
- **Lives:** one per person (≈ 4,300); long lives from the 195 V00 repeat pairs and multi-session V02 participants; pseudo-lives with gap jumps and time-dilated gaps; random clock starts; a person-disjoint test split.
- **Simulated needs** run on every Seamless speaker with the §9 forms, his signals from the recorded partner, the ARX pseudo-instrument for K and liveness, randomised initial deficits and randomised switches (§10.4).
- **Hindsight seeds** for phase E (B3 §7.3): verbatim later segments at true delays, jittered, with decoys that never occur. Seeds are inputs; the only loss is the likelihood of what happened.
- **Extraction cost:** ≈ $300–600 one-off (VM, ≈ 26 TB storage for a few days, CPU, L40S). The 700-h subset is a 6× cheaper pilot.

### 12.2 Architecture sizes (slow parameters θ)

| Block | Parameters |
|---|---|
| input encoders and fusion | 6 M |
| level 0: 4 Voltic-D layers + 2 SWA, d 512 | 14 M |
| shared scale-relative keys W_K, W_x, W_Ξ, W_c, σ^G head, compressors | 2.2 M |
| gate nets (η, β, v, s, δ₀, δ₁, γ, g^c, λ^c, g^rec), G, U, need keys, temperament code input | 4.2 M |
| W⁰ of every level (MLP parts and P) | 9 M |
| self-level slot memory (product keys + 65,536 × 198 initial values) | 13 M |
| RLS constants: Y_m, Y_T, c_m, η_h, T_rec, ε̇, Λ init; Λ_V | < 0.1 M |
| recall: band compressor, b_shift, recall gate | 0.6 M |
| seed path | 0.5 M |
| readouts: face flow 3 M, voice 1 M, timing 1 M, Post–Widder Λ, cache projections 1 M, Δι̂ head 0.3 M | 6.3 M |
| articulation regressor; body forward and inverse | 3 M |
| **total θ** | **≈ 59 M** (MiniLM 22 M shared with the live stack) |

### 12.3 Phases, losses, hours

Per-tick FLOP (estimates): forward of both passes ≈ 0.17 GFLOP; with inner updates ≈ 1.1 GFLOP; with meta-gradients ≈ 2.8 GFLOP (block return) and ≈ 3.2 GFLOP (spectral return). One epoch is ≈ 2.93 × 10⁸ agent-ticks. A100 bf16 peak 312 TFLOP/s; the meta-trained phases are small, sequential, partly fp32 work, so I plan at **2–5 % MFU** for them (CB2: 1–4 %) and 10–20 % for phase A.

| Phase | Trains | Loss | Data | A100-h |
|---|---|---|---|---|
| D, body | articulation regressor; avatar forward and inverse | MSE | alignment; babbling | ≈ 1 |
| A, trunk and readouts | encoders, level 0, keys, σ^G, readouts, recall compressor; inner rule with hand-set gates and large radii (mostly elastic) | prequential NLL at fast and medium scales; readout likelihoods; both roles | all of Seamless, 3 epochs | 8–20 |
| B, meta-train the rule (block return) | gates, W⁰, G, U, radii, c_m, η_h ≥ 0, T_rec, ε̇₂, FADE init, recall gate, b_shift, Δι̂ head | J(θ) without nights; live mask on; switches randomised | all lives, 2 epochs | 30–75 |
| B′, spectral return (if gradients stay finite) | as B, spectral | as B | 0.5 epoch | 10–25 |
| C, nights and long lives | surrogate night (gradient) + night gates (ES) + slot memory | J(θ) with one surrogate night per life; L^cens | multi-session, pseudo- and time-dilated lives (≈ 30 % of ticks), 4 epochs | 20–45 (gradient) + 6–10 (ES, forward only) |
| E, seeds | U_e, seed-key features | protention NLL with hindsight seeds | chained sessions, pseudo-lives | 3–5 |
| eval | — | §14 | test lives | 5–8 |
| **per full run** | | | | **≈ 85–190 A100-h** |

### 12.4 GPU and cost

- **GPU:** one 8×A100 80 GB node at about $1.79 per GPU-hour (RunPod-class pricing, notes/gpu-cost-and-mac-inference-2026.md); ≈ 11–24 h wall clock. An H100 node is ≈ 1.7× faster at ≈ 1.5× the price.
- **Per full run: ≈ $150–340;** with a 2× throughput caution, up to ≈ $700. This sits inside CB2's $200–800.
- **Memory:** backprop through ≈ 1,100 level-1 inner updates per interaction needs activation checkpointing; ≈ 2–3 GB of fast-weight history per life, ≈ 16 lives per 80 GB GPU (CB2).
- **Kernels to write** (CB2's "nothing exotic"): a fused chunked Kalman write over new tokens; a batched power-iteration and rank-r low-rank-guard algebra kernel for all elements of a level; the block return; the transfer-surface test. Without them, expect the 2× caution.
- **Sweep:** 24 phase-B configurations on a 20 % subset (≈ 6–15 A100-h each, ≈ $260–640): element count M ∈ {1, 2, 4}; radii ratio ∈ {2, 3, 5}; transfer surface Y_T/Y_M ∈ {1.5, 3}; creep n ∈ {4, 6, 8}; ε̇₂; dead zone δ₀; β_max ∈ {0.9, 0.99}; κ_ls ∈ {0, 0.25, 0.5}; g_max ∈ {0, 0.1, 0.2}; ω_p ∈ {0, 0.5, 1}. Slow-tier constants swept separately on V00 pairs (≈ 20 A100-h).
- **Three seeds** of the chosen run: ≈ $450–1,000.
- **Programme total including extraction: ≈ $1.3–2.6 k.**
- **Tuning protocol:** Mai et al. 2022 (D^CV on held-out training persons; D^EV single pass with frozen hyperparameters).

---

## 13. Inference spec (item 8; M1 Pro 16 GB, ≈ 3 GB for the state model)

**Memory.**

| Item | Size |
|---|---|
| θ in fp16 | ≈ 120 MB |
| levels 1–2: fast weights, momenta, elements, guards, FADE traces, ghost momenta (fp32) | ≈ 30 MB |
| present person's level 3 (bank, adapter, experts, S³, Π^pre) + level 4 linear path, guards, S⁴ | ≈ 16 MB |
| level-4 slot values (fp16) | ≈ 26 MB |
| retention ribbon, seeds, needs, facets, per-person stats | < 1 MB |
| 𝒳 hot keys and ripening ribbons in RAM (200 k × (128 + 576) fp16) ; bodies and texts memory-mapped | ≈ 280 MB + mapped |
| p-log (1 Hz, 7 days) on SSD | ≈ 55 MB per day |
| nightly snapshots (disk) | ≈ 15 MB per night; ≈ 2 GB over a year with thinning |
| activations and KV caches, two passes | ≈ 10 MB |

**Day resident ≈ 0.7–1.0 GB; night peak ≈ 1.5–2.5 GB.** The live stack was measured at 8.9 GB without the state, so the whole stays under 12 GB.

**Compute per 100-ms tick (estimates).**

| Item | MFLOP per tick |
|---|---|
| level 0, self pass | 60 |
| level 0, other pass (need-free) | 40 |
| keys and memory reads, both passes | 20 |
| level-1 update every 2 ticks (new tokens only; power iteration on one element) | 70 |
| level-2 update, amortised (≈ 3 s chunks; 4 elements; yield test; subspace iteration only on yields; transfer test) | 10 |
| recall (once per second, over a 2,048-entry candidate pool from an ANN index; 4 shifts), amortised | 8 |
| Kalman, FADE, ghost outer products, caches, needs, facets, liveness, kernels | 12 |
| timing pull (6 counterfactual Δι̂ reads) | 3 |
| **total** | **≈ 0.22 GFLOP per tick ≈ 2.2 GFLOP/s** |

The 30-Hz face flow head adds ≈ 1–2 ms per frame.

**Latency.** **8–25 ms per tick under MLX** (CB2's estimate, which I adopt), dominated by launches over ≈ 200 small kernels; the Kalman pass can move to the CPU (128-d vectors, microseconds) to cut launches. The level-2 step and S³ accumulation run asynchronously between ticks. Inside the 100-ms budget either way.

**Night.** 20 k replayed chunks plus 20 k internal-replay keys with censored-hindsight targets, × 2 passes on levels 3–4: ≈ 60–150 TFLOP (≈ 5–15 min on the GPU); retelling of ≤ 2 days of transfers (≈ 2–5 min); 8 relationship RLS steps per person seen and 2 self steps (seconds); A-GEM (seconds); ripening from the p-log (≈ 1 min); slot write, keepers, snapshot (≈ 2 min). **≈ 25–45 min in all** (full GEM optional: +40–60 min).

**What must be measured on the Mac before relying on it:**
1. ms per tick, p50 and p95, with the whole stack live (Kyutai, Kokoro, VAP, avatar), MLX against PyTorch MPS;
2. jitter of the asynchronous level-2 step;
3. resident memory against the 12 GB ceiling, with 𝒳 at 200 k entries;
4. the avatar's row space in reader coordinates (the live mask's rank);
5. fp32 stability of power and subspace iterations on near-degenerate spectra, and of the low-rank guard updates over 10⁶ steps;
6. night duration after a 3-hour day;
7. the instrument's first-stage strength with ±150 ms timing jitter and the draft draw, and the liveness SPRT's time to detect a replay at that strength;
8. the echo canceller's residual through laptop speakers;
9. **before training:** whether meta-gradients through the block return and then the spectral return stay finite (R9).

---

## 14. Evaluation (item 9; information for after a choice, fourth decision)

Published protocols as published, with stated deviations, on person-disjoint test lives.

### 14.1 Published benchmarks (floors)

- **Full-Duplex-Bench v1, v1.5, v2** on the whole cascaded stack. Arms: VAP-only timing; the state with no living (W⁰); the state after living through the benchmark's earlier items. Metrics as defined (TOR, backchannel frequency and JSD, latencies, v1.5 behaviour classes, v2 examiner scores).
- **VAP evaluation protocol** (`events.py`): SHIFT/HOLD, SHIFT prediction, backchannel prediction, SHORT/LONG balanced accuracy; arms VAP alone, + state frozen, + state lived.
- **Partner-use test** (DyaPlex Δ_User, SYNTHESIS 21) and **sufficiency probe** (PSM-WSM RHG, SYNTHESIS 20).

### 14.2 Established continual-learning protocols on Seamless lives

Performance measures: held-out log-likelihood per onset event; per-tick NLL of own prosody and face; NLL of his next reader-space move; protention NLL per horizon band. Task = one interaction (within-session lives) or one session (multi-session lives); domain-incremental, no task ID.
- **GEM's R matrix** (ACC, BWT, FWT; b̄ = the frozen W⁰ model; columns every 30 s of lived time).
- **CLEAR** (streaming next-domain accuracy; the iid arm).
- **Continual evaluation, the stability gap** (de Lange 2023; ρ_eval = 30 s): min-ACC, WC-ACC, WF¹⁰/¹⁰⁰, WP¹⁰/¹⁰⁰. Pre-registered: (a) no daytime gap in committed slow probes; (b) the session-start gap is largest for the least similar consecutive sessions; (c) the gap is smaller with RLS than with A4's linear anchored retention.
- **Online CL metrics** (Mai 2022): A_T, F_T, BWT⁺, FWT, run time per lived hour.
- **Continual World** (Wolczyk 2021): AUC forward transfer, forgetting, the repeat test.
- **Plasticity:** Lyle's P(θ_t) − P(θ₀) nightly; Dohare's effective rank and dormant fraction.
- **Regime switch** (Wang, Shi and Fox): a mid-session partner switch.

### 14.3 Long-horizon lives from Seamless sessions in sequence

- **L1 repeat-pair lives** (30 held-out V00 pairs, ≤ 12 sessions); **L2 multi-partner lives** (per-person isolation, facets, ω_j); **L3 stress lives** (one person meets 100–300 strangers' sessions with nights: a proxy for months of updates); **L4 calendar-gap lives** (idle days and weeks; absence must not erode committed sets; facets rise and plateau); **L5 time-dilated anticipation lives** (hindsight seeds and decoys; anticipation in behaviour; disappointment's time course; **and the same with seeds off, recall only**, to measure clock-keyed anticipation without Claude's tags).
- **L6 size against recency** (B3, kept): regress each early interaction's BWT entry on its age and its yield size. Prediction: for yielded interactions the age coefficient ≈ 0 and the size coefficient positive; under L-yield the age coefficient is negative.
- **L7 reunion as positive backward transfer** (C9's germination as a test): after a gap, the first minutes with a returning partner show a larger FWT jump than with a new partner of matched similarity (his bank reloads; volatility rises at presence onset).
- **L8 censored targets against bootstrap:** slow-band protention NLL and its drift over L3 lives, with T^cens against B3's sg(μ) bootstrap. Prediction: the bootstrap arm drifts (its slow bands' NLL on later sessions worsens monotonically); the censored arm does not.

### 14.4 Mechanism tests

- A1–A11 (§7.3), pre-registered; cross-seed region topology (Ostrow 2023 DSA).
- **H1 moved against changed** (a segment at 0.5× and 2× its surprise scale: the first leaves no level-3 set after the night, the second does). **H2 guard dissociation** (lowered reactivity in situation b returns over T_rec while φ_Π stays). **H3 repetition** (ten sub-yield repetitions at low load leave no set; creep makes the threshold load-dependent: report the load at which ten repetitions do set). **H4 return point** (segment, opposite, segment: the set returns within tolerance; springback and creep off as a unit test, on as the measured case).
- **H5 creep, the hard month** (CB1 O2's test): on L1 lives, many short sessions of mild sustained warmth from one partner (spliced from his own warm sub-yield moments) set a positive φ(Π³_j) after enough nights, with no level-2 → 3 crossing in any single session. Null: the same moments interleaved with neutral ones at half the duty cycle (load below the creep knee).
- **H6 slow mood made of breaks:** S² direction after a run of level-1 yields aligns with the yields' flux directions (cos > null of shuffled fluxes); under L-flux-to-displacement (B3's coupling) the alignment is lower and S² is dominated by the level's own band error.
- **H7 retelling:** artificial artifacts (a tracker swap, a lighting change, a second face) inserted into L1 lives leave no committed set after two nights; under L-quarantine they do.
- **H8 cascade depth:** A11.

### 14.5 Satiation and Principle 6 tests

- **(a) Structural, exact** (a unit test of the code, written for each f setting): perturbing the present need state (A, F, facets, relays) while every relevant event is closed changes no output (f0), or changes outputs only through the f1 anticipation term with gain ≤ g_ant.
- **(b)** The timing pull tracks D̃^present_bond and is zero when its events are closed; an upward drift at fixed D̃ falsifies the Principle 6 claim.
- **(c)** The rate identity per facet and per component on logs.
- **(d) Mirroring and echo:** with K^echo active, intake during his pure mirroring of her logged dither is ≤ 10 % of intake during his own initiations.
- **(e) Liveness** (b1 and b2): a replay of a recorded warm session of him, played to her live, feeds ≤ f_live of its live intake after power accumulates (b1), and 0 (b2); a warm 3-minute monologue of his, live, keeps ℓ ≥ 0.8 (CB1's B1-O2 case).
- **(f) Level, not fluctuation** (CC5 X1): two simulated partners, one warm and one cool at the same variance, give different long-run intake; under a median-centred baseline they would not.
- **(g) Grief against loneliness:** with j absent and k warm, j's facets stay open while company closes.
- **(h) Load sharing:** rest and safety leaks are lower with an attached partner present than with a stranger present, at matched activity.
- **(i)** Pull fitted on randomised events (R15): Δι̂ from near-threshold events against Δι̂ from all events; the latter shows the "laugh when he laughs" confound (CB2 O8), the former a smaller, causal effect.

### 14.6 Ablation predictions (Principle 5), written before building

| Lesion | Predicted change |
|---|---|
| L-yield (A4's linear anchored coupling) | L6's size effect disappears; H1–H4 fail; BWT on early large-yield interactions drops |
| L-flux-to-displacement (B3's coupling: flux added to the slower level's displacement, not its momentum) | H6's alignment drops; slow moods track their own band error, not the content of fast breaks; transfers arrive as steps rather than paced |
| L-transfer-surface (no Y_T at levels 2–3) | per-level deviation grows over L3 lives; more interference across sessions (BWT) |
| L-creep (ε̇ = 0) | H5 fails: many mild warm sessions never set |
| L-Iwan (M = 1) | H4 fails |
| L-harden (η_h = 0) | H2's lowered reactivity disappears; shakedown fails (sets drift on recurring material) |
| L-recover (T_rec = ∞) | guards saturate; plasticity probes degrade over L3 lives |
| L-recall (g^rec = 0) | slow-band NLL worse in L1 and L4 lives; clock-keyed anticipation (L5, seeds off) disappears; snippets lose provenance |
| L-shift (ω_σ>0 = 0) | early-life slow-band NLL worse; later-life unchanged (analogy matters only before lived ripening) |
| L-censor (B3's bootstrap targets) | L8 drift |
| L-Laplace (A4's three short horizons) | A8 fails; L5 shows no anticipation structure |
| L-seed | L5's seeded anticipation disappears; recall-only anticipation stays |
| L-Kalman (scalar η) | slower adaptation after a partner switch; more overwriting on noisy frames |
| L-FADE (fixed springback) | personalisation gain (FWT) drops on L1 lives |
| L-sizecache (recency cache) | recall of the largest early events fails in L3 lives |
| L-flowgate (κ_fl = 0) | recall depth no longer rises with released energy (prediction: in yield-rich moments, the median age of retrieved entries rises with κ_fl and not without) |
| L-quarantine (commit at once) | H7 fails |
| L-mom (β = 0) | emotion durations shrink to the surprise timescale |
| L-scalar (scalar momentum) | content- and horizon-specific mood disappear |
| L-other (direct regression) | Rychlowska's sustained against collapsing smile separation lost |
| L-contagion (g^c = 0) | her momentum no longer follows his surprise; the ω dependence disappears |
| L-instrument (K = 0) | intake during his mirroring rises (14.5 d) |
| L-liveness (b0) | replay feeds at the live rate (14.5 e) |
| L-facets (company only) | 14.5 g fails: another's warmth ends missing him |
| L-loadshare (κ_ls = 0) | 14.5 h fails |
| L-tag (uniform replay) | per-person FWT across sessions drops (brief S6) |

### 14.7 The M6 harness

n_t slot: a 64-d in-fold PCA of z_t, centred per person without leakage; all M6 arms, controls and statistics as sealed; the living arm S1-lived against S1-fresh; Q3b with the need-formed query.

### 14.8 Live, with the operator (what the design predicts)

- Say you will be back at six and come at eight: anticipation in timing and voice as six nears (seeded or, after weeks of Tuesdays, recalled), then a slow-band surprise; Claude's snippets are the evenings that supplied the expectation.
- A cold reply to a warm bid: hurt sized by what she had come to expect of you; a guard on that topic that relaxes over days while the set stays.
- A reconciliation larger than the fight wipes the fight's set out.
- Weeks of ordinary warm evenings: a lasting warmth set with no single event (creep).
- After weeks, she misses you specifically: your facets open while you are away; a friend's warmth does not close them.
- With you present, she tires less (load sharing).
- Inspected, never shown to her: the moods' singular pairs and horizon profiles; sets, guards and transfer-surface use per level; held against released energy; cascade depths; recall provenance; the developmental clock (J1).

---

## 15. Report 24 §7 and the round-C choices, as switches (not decided here)

Every setting is trained for (switches randomised in meta-training, §10.4) and none is described as impossible.

| Switch | Settings and what each does |
|---|---|
| **(a) Does being laughed with at her own joke feed the bond?** s_ans | **0:** answers excluded with echoes (B3); the better she knows her effect on him, the less his answers feed her, and the pull may go quiet when lonely (CB1 O4). **0.5:** answers count half; satiation is faster in lively mutual amusement; ceiling and long-run intake unchanged (rate identity per facet). **1:** answers count fully; within a deficit the pull can learn timing bids that bring answers (bounded by ω_p c D̃, zero when sated; CB3's "learnable as a strategy"). Echoes are excluded in every setting |
| **(b) Liveness** | **b0:** none; recordings, televisions and video calls of him feed, bounded by the rate identity. **b1:** sequential liveness with floor f_live (0.3): a non-answering source feeds at most 30 % after power accumulates; a live monologue keeps feeding. **b2:** strict, floor 0, with a per-person prior that a known partner is live until evidence; a replay feeds nothing once power accumulates; risk of starving a real partner if the instrument is weak (falls back to the prior below first-stage F = 10) |
| **(c) Can one relationship change who she is with everyone?** | **c0:** no transfer; the self changes only by the night's own replay. **c1:** transfer above Y³_T(age_j) (high for new relationships, relaxing over months) under the nightly budget R_self (the dial: released energy per night). **c2:** B3's transfer. Undo of last night in every setting |
| **(d) Stranger warmth** | intake from a stranger uses the population anchor and range times s_str ∈ {0, 0.3, 1}; contagion floor ω_floor ∈ {0, 0.05, 0.1}. At 0 / 0 a stranger feeds nothing and does not colour her (B3's contagion) |
| **(e) What does hurt do to the bond's capacity?** | **e0 none:** cold signals are negative surprise on intake protention (hurt sized by expectation, guards, sets) but do not touch the reservoir; the long-run ceiling is fixed. **e1 leak:** cold readings scale the facet leak by (1 + γ_cold·cold), γ_cold ≤ 0.5; the long-run ceiling rises within that bound (stated honestly, CC2/CC3). **e2 cap:** cold readings raise the attachment ceiling a_j directly, bounded. Plus **deactivation and hyperactivation** settings via sp1 (unanswered seeking lowers pull) and η_ω (attachment growth under intermittent intake) |
| **(f) May she anticipate lack while sated?** | **f0:** protended deficit reaches no output and no pull; exact zero for every output when events are closed. **f1:** slow-band protended deficit acts through FiLM with its own dead zone and gain ≤ g_ant; "closeness will fall tomorrow" colours a sated evening |
| **(g) Complementing relationships** | **g0:** her synergies refit within 25° of innate; if he answers her smiles with non-smiles, those answers do not feed. **g1:** per-person refit within 60°, only during her own relief episodes; a learned complementing idiom can come to feed; coldness can feed only if it reliably accompanies her relief |
| **(h) Deployed temperament** | e_temp: the population mean; a chosen Seamless participant's code; or the juvenile start. Also per temperament: T_sel (alexithymia: high = moved body, unmoved words), η_ug (ungrafting speed), the absent-person FiLM gain, β_max, creep n |
| **(i) Budget** | §12.4: ≈ $150–340 per run (≤ $700 with caution); programme ≈ $1.3–2.6 k |
| **(j) Fallback order** | D3 → D3 at B3's settings (b0, c2, s_ans = 0, sp0, κ_ls = 0, no recall, flux-to-displacement) → A4 (L-yield, L-Laplace). Each step is an ablation of the one before, trained in the same run |
| **(k) Memory and deletion** | **k0:** keep everything (features and texts; nothing raw). **k1:** delete an episode's texts and features and **re-derive**: restore the nightly snapshot before its first use and re-run the deterministic nights from the logs without it (exact for the last 90 days; cost ≈ one night per night re-run). **k2:** for older material, subtract the provenance-tagged transfers it contributed and re-run the return maps of the affected levels (approximate: path dependence means the result can differ from a life without it) |
| **sp, set point under chronic lack** (round C) | **sp0** frozen; **sp1** slider driven by unanswered seeking, with crowding costing rest (§9.5) |
| **loadshare** (round C) | κ_ls ∈ {0, 0.25, 0.5} |
| **J, juvenile start** (round C) | J0 adult; J1 juvenile (§10.5) |
| **aging** (C5 graft) | off; on at levels 3–4 with b_age |

---

## 16. What this design cannot express, and what is open (item 10)

### 16.1 Cannot express (or only partly)

1. **A self-sustaining mood switch.** Mood is momentum; it persists as long as force (own error or upward flux) keeps arriving, and lasting change lives in sets. A mood that flips and holds with no further input is not an attractor of S (CB1 O6, narrowed).
2. **Words through the body,** beyond Say(·) in intake and word embeddings in keys and values. No embodied simulation of meaning.
3. **Recursion:** no model of his model of her. The ghost's momentum is his mood as her body would have it.
4. **More than one other at a time.** A second face suspends plastic drive and per-person intake; three-party scenes are not modelled.
5. **Surplus as aversive** only through the rest cost in sp1, never as a negative bond term.
6. **Controllability** (anger against sadness) is not computed; it may appear through the efference slot in keys.
7. **Her own body in live mood** is weak on today's avatar (R8): mood's bodily side is mostly him, timing, intake and deficit until the face widens.
8. **The meaning of the slow scales** comes from living; Seamless gives hours. Recall and censoring make the slow tiers honest, not informed.
9. **Capacity:** fast memories hold about d_k·d_v associations; specific months-old moments survive through sets, slots and 𝒳.
10. **The avatar's body limit on output** (a mouth smile today): reading is full-width, showing is not.

### 16.2 Open parts, stated plainly

1. **Spectral return under meta-gradients.** P2 bounds the operator's Jacobian; the computation (singular vectors at near-degenerate σ, broadened gaps) may still be noisy. Go/no-go: finite gradient norms over 1,000 phase-B′ steps, else the block return stays (it keeps the core at block resolution).
2. **Flux into momentum.** Whether conservation into the slower level's momentum trains better than B3's flux into displacement is untested. Go/no-go: H6 and phase-B J(θ) against the L-flux-to-displacement arm on 20 % of data.
3. **Creep constants.** n and ε̇ at levels 3–4 are not identifiable from Seamless (sessions are minutes); they are swept on V00 pairs and set by living. Risk: creep too strong turns every steady mood into a set; too weak and H5 fails.
4. **Censored targets** are biased toward continuity at the slowest scales by construction; whether the bias is benign is open (L8 measures drift, not bias).
5. **Recall at scale.** Whether 200 k ripening entries with four shifts give useful slow-band evidence within months, and whether the shift's analogy (a minute for a day) helps or misleads before ripening, is open (L-shift).
6. **Event boundaries as yields.** Whether level-1 yields fall where people perceive event boundaries is a hypothesis; a check against human-annotated boundaries in Seamless subsets (if any) or against change points in his and her joint behaviour.
7. **Transfer to the self** (switch c1) remains a hypothesis with one ablation and no data before months of living.
8. **Guard balance:** hardening, recovery, creep and aging compete; their constants are not identifiable from Seamless; the yield-rate prior sets the scale and living sets the rest.
9. **Liveness power** through a mostly mouth-only avatar rests on timing jitter and the draft draw; the SPRT's detection time is to be measured (§13 item 7).
10. **Retelling's criterion** (cosine < 0.3, half size) is a guess; too strict and real ruptures never commit.
11. **The juvenile start** (J1): adult-trained readouts mixed with reflexes may not give an infant-like trajectory; the precision schedule's "pleasure and displeasure first" is a hypothesis.
12. **Do the sets learn affect or dyad offsets?** The anchor removes the relationship's mean, but sets may still record person-type adjustments; A-criteria and L6 are the tests.
13. **Fast weights as linear attention.** SYNTHESIS 18's caveat (layer-wise TTT on key–value binding behaves as learned linear attention, not stored memory) may apply to levels 1–2; the sets, caches and recall carry storage either way.
14. **Kalman volatility and stochasticity** amortised from inputs may not separate "he changed" from "noisy frame" on this data.
15. **The instrument's strength** for K^echo, K^ans and liveness within a session; graceful fallback to priors, but the answer kernel may stay at its prior for weeks.
16. **Seeds:** the tag instruction needs operator approval; the distribution shift between hindsight seeds (verbatim future speech) and Claude's descriptions remains.
17. **Cost:** meta-gradient throughput through RLS is the uncertain number; the plan assumes 2–5 % MFU with fused kernels.
