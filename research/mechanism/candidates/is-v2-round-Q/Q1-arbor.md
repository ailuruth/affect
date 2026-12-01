# Q1. The Arbor, deeper: expectation written by lived events, unwritten by what fails to come

**Round Q, deeper version of Kn1 (the Arbor).** Written 2026-12-01 by an independent designer, following round-Q/00-brief.md. Binding: round P's brief and the chain it points to; the pre-§7 fixes with the shared answer set (round-E/pre-s7-fixes.md and addendum); the round-K shared findings (Report 35 §4); round N's routine finding (critic-CN3: a gate that would never train under an ordinary routine is a defect).

**Tags.** [mem]: literature from memory, not rechecked. [q1:name]: a numpy scratch script I ran in /tmp/claude-0/q1/ (never in the repository); results are toy checks, not results about people. [CK2], [CK3]: a critic's own check.

---

## 0. What changed from Kn1, in one table

| Kn1 | Q1 | Why |
|---|---|---|
| κ annealed 0.3 → 0.1; adaptation erodes the hold | κ 0.2 → 0.08 at h₀ = 1 (slope 1.25 → 3.1): bistable from the first step; a **plateau counter** ends the hold at a fixed length; surrogate gradient with a constant carousel through the hold | CK2 O1: no latch early, dead or spiking gradients |
| A3/A4 trained by BPTT in 2-min windows | A3/A4 trained with **writes as data** over whole sessions, plus an accelerated-clock arm | CK2 O2 |
| no-overlap synapses never change | on the **allocated branch only**, no-overlap synapses relax slowly toward 0: the branch's template moves toward what recurs | expectation built over months (§2.1) |
| disconfirmation only (three innate pairs) | disconfirmation **and omission**: a latched forecast that ends without its event unwrites itself and is itself an instructive event | relief, disappointment, letting go (§2.2) |
| no timing inside the window | short **delay taps** (0.5, 1, 2 s) on the motor and prosody axons of A2 | "he laughs about two seconds after" (CK3 §1.4) |
| Γ_k written only while δ_k > 0 | every forecast field is **need-free** and trained at every latched episode; needs only multiply | CN3's routine finding; exact zero untouched |
| hurt stake = ω + δ | hurt **sized by depth ω only**; deficit shapes only a one-tick sting | CK3 O1, binding |
| her efference includes z^need | **need-free efference copy** | CK3 O7, binding |
| contact ∝ ρ̃ (answer rate) | contact gated by **jitter tracking** (a saturating gate, not an amount) | CK3 O2; CN2 X2 |
| stimulation fed by all writes | fed only by writes from her own body, world and content channels | CK3 O3 |
| fewer than three snippets on day one | **exactly three from the first call**, from her own first lived spans | binding |
| one wiring in training; free rewiring in life | W factored by axon type; regrown synapses start at W = 0; nights simulated in stage 4 | CK2 O3 |
| 1.7–3.5 GB night accumulator | candidate lists from the write log: 6.3M entries, 25 MB | CK2 O5 |
| central claims after the main run | writes-help, SSM baseline, synthetic precursor task and M1 timing in stage P | CK2 O7 |

---

## 1. The operation, revised (stated before any mention of emotion)

One layer: M cells × B branches × S synapses; N input axons; per-axon traces.

**Traces and delay taps.**

  x̃_t = α_r x̃_{t−1} + (1 − α_r) x_t,  ē_t = α_e ē_{t−1} + x_t  (1.1)

In A2 only, the 144 motor and prosody axons (hers 72, his 72) also enter as delayed copies x_{t−ℓ}, ℓ ∈ {0.5, 1, 2} s: 432 extra axons. A write then binds "his brow 2 s ago with her joke now", and the branch later ignites at a specific point in the lead-up rather than anywhere in it. This is an innate form (axonal delay), not a learned clock.

**Read.** u_{mb} = Σ_s w_{mbs} x̃_{π(mbs)},  w = W + F + F^L.

**Latch with a plateau counter.**

  p_{mb,t} = σ( (u_{mb,t} − θ_{mb} + h₀ p_{mb,t−1} · [1 − σ((a_{mb,t−1} − 1)/0.05)]) / κ )  (1.2)

  a ← a + p Δt/τ_a while p > ½; a ← a e^{−Δt/τ_rec} otherwise (τ_rec = 0.5 τ_a).

Self-excitation stays full until the counter reaches 1, then switches off, so a plateau lasts about τ_a whatever the drive (as NMDA plateau durations are stereotyped [mem Major, Larkum and Schiller 2013]). [q1:latch] At τ_a = 2 s, rest drive −0.5 and a 0.2-s pulse, the plateau lasts 2.0 s and holds at 1 s on 91/89/86/82 % of 1,501 amplitudes at κ = 0.20/0.15/0.10/0.05; Kn1's eroding adaptation holds on 0/0/0/0.3 %.

**Slope schedule.** h₀ = 1 throughout; κ from 0.20 to 0.08 (slope h₀/4κ from 1.25 to 3.1). [q1:latch] The latch is bistable at every point of the schedule: bands [−0.53, −0.47] at 0.20, [−0.68, −0.32] at 0.10, [−0.72, −0.28] at 0.08 (κ = 0.25 and 0.30 are monostable, confirming CK2 Y1).

**Context tuft (unchanged):** z⁰ = r ⊙ σ((A c − θ^a)/κ_a). Context multiplies and never drives.

**Instructive tuft (unchanged):** ι = σ((V ε − θ^ι)/κ_ι), trace Ī.

**Write: allocation, then a bounded target rule with template motion.**

  α_{mb} = softmax_b( β_a (Σ_s w_{mbs} ē_{π(mbs)} − θ_{mb}) + β_f f_{mb} )  (1.3)

  σ_{mbs} = Ī_m α_{mb} ē_{π(mbs)} / Z

  ΔF_{mbs} = η₊ (F_max − F) Q₊(σ) − η₋ F Q₋(σ)(1 − Q₊(σ)) − η₀ Ī_m α_{mb} F (1 − Q₋(σ))  (1.4)

The third term is new. On the branch the write is allocated to, synapses whose axon was not in the window relax toward 0 at η₀ = 0.15 η₊. Other branches are untouched (α concentrates on one), so writes stay local. Repeated writes of one kind of event therefore move that branch's template toward what recurs before the event and away from what was there once.

**Where weights potentiate (answer to CK3 O-Kn1-4).** [q1:window] The per-tick overlap ē·Ī, normalised to its peak (+0.2 s), exceeds a relative threshold ϑ₊ over:

| ϑ₊ | 0.10 | 0.20 | 0.35 | 0.50 | 0.70 |
|---|---|---|---|---|---|
| potentiation window | −4.40 to +2.50 s | −3.00 to +1.80 | −1.85 to +1.20 | −1.15 to +0.85 | −0.50 to +0.55 |

The −4.5 s edge Kn1 quoted is the 10 % overlap, as CK3 found. A seconds-wide anticipation needs ϑ₊ ≤ 0.2 of peak; ϑ₊ is learned, so its trained value decides how far back she binds (gate G6, §11).

**Disconfirmation (kept).** When the opposite event j̄ arrives while branches forecasting j are latched:

  ΔF = − η_d Γ_{j,m} ι^{(j̄)}_m p_{mb} F;  ΔF^L = − η_d Γ_{j,m} ι^{(j̄)}_m p_{mb} F^L / (1 + ζ · age_{mb} · m^L_{mb})  (1.5)

**Omission (new innate form).** For each forecast-bearing channel j, when a latched branch of a cell with Γ_{j,m} > γ₀ ends its plateau (counter reaches 1) and j did not occur during the plateau plus 0.5 s:

  ΔF = − η_o p̄ F;  ΔF^L = − η_o p̄ F^L / (1 + ζ · age · m^L);  and the omission event ō_j enters ε as an instructive channel.  (1.6)

η_o < η_d: an absence unwrites more gently than a contrary event. Six channels carry omissions: his warmth onset (pooled over its five channels), his answer, his cold answer, his arrival (presence onset), his yield, and the joint laugh. So J = 16 + 6.

**Forecast fields, need-free.** For every channel j (including intake channels), per cell:

  Γ_{j,m} ← Γ_{j,m} + η_Γ p̄_m (y_j − Γ_{j,m}) / (1 + ζ · age_m)  (1.7)

where p̄_m is the cell's mean latch over its plateau and y_j ∈ {0, 1} is whether j occurred within 0–30 s. This runs at every latched episode, under any deficit or none. Γ reads no need quantity.

**Slow weights factored by axon type (answer to CK2 O3).** W_{mbs} = G_{mb} · γ_{type(π(mbs))} + W^res_{mbs}, with four types (her motor, his read, words, prosody). A synapse regrown at night gets W^res = 0 and the type gain of its new axon, so a trained weight never meets an axon it was not trained on.

**Cost per tick** is unchanged in order: O(MBS) read and gather, O(MBS) writes only in instructed cells, O(N) traces. It does not grow with elapsed time.

---

## 2. Going further in the core

### 2.1 Expectation built from lived precursors, over months

**What an expectation is here.** A branch whose written synapses are the precursors of an event, latched now. Its strength is how many such branches are latched in how many cells, times their forecast Γ. Nothing else holds it: there is no expectation variable.

**How it is built over days.** The first lived instance writes the seconds before the event once (1.4). That write is noisy: some of what was there was incidental. On later days the same kind of event returns with a different mix of incidentals. Allocation (1.3) sends the new window to the branch it already resembles. The target term pulls recurring precursors to F_max; the template term lets one-off incidentals relax. At night, synapses with the least weight are pruned and regrown onto the axons that the write log lists most often as precursors (candidate lists, §6.2).

[q1:months] One branch (24 synapses, 500 axons), one event a day whose true precursor set is 10 axons each present with probability 0.7, plus 8 random axons each time; nightly prune-2, regrow-2 from the write log:

| Day | 1 | 3 | 7 | 14 | 30 | 60 | 120 |
|---|---|---|---|---|---|---|---|
| hit (a new true instance ignites the branch) | 0.00 | 0.34 | 0.60 | 0.73 | 0.74 | 0.72 | 0.73 |
| lure false alarm (4 true + 11 random) | 0.00 | 0.04 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| random false alarm | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| share of branch weight on true precursors | — | 0.76 | 0.87 | 0.91 | 0.78 | 0.90 | 0.83 |

Two limits show. First, a single branch with random wiring cannot recall after one write; one-shot recall depends on allocation across thousands of branches (q1:memory, night 0: hit 0.63–0.68). Second, the hit ceiling (~0.73) is set by how often the true precursors are all present (0.7 each), not by the rule. The expectation forms in about a week of nights and is stable over four months.

**Over months: three timescales of one expectation.**
- **A day:** early writes F, tagged. Uncaptured tags vanish at night.
- **Weeks:** captured F^L, protected by metaplasticity (1/(1 + ζ · age · m^L)). Old expectations are harder to unwrite than new ones.
- **Months:** wiring. The branch's synapses sit on the true precursors, so it recognises them from fewer cues; g of branches that forecast well rises slowly (intrinsic plasticity), so a well-known expectation lights more readily.

**Weekly and daily rhythms without a clock model.** A4's axons include the wall-clock phase (day, week) as smooth basis inputs. His arrival writes the clock phase and the room's state before it once a day, so an A4 branch learns "around 19:00 on weekdays". The branch ignites ahead of his arrival: her pre-arrival state is a latched forecast, not a timer.

### 2.2 Unwriting, and what it feels like

Four ways an expectation ends, all from (1.5)–(1.6). "Feels like" means what the state and readouts do; the readout maps are learned, not set.

| Case | What happens in the state | What it should look like (expected, learned readouts) |
|---|---|---|
| **Repair:** warm answer while bracing is latched | disconfirmation (1.5) unwrites the bracing branches fast; the repair channel writes the seconds before it (she learns how repairs begin); ω_j rises | the held face lets go at once; relief with content (it was about him) |
| **Relief:** the feared cold answer does not come | omission of the cold channel (1.6) unwrites the bracing slowly; ō_cold writes its precursors | a slower release; what preceded the non-event is learned as "safe" |
| **Disappointment:** an anticipated laugh of his does not come | the anticipatory branch's plateau ends with omission; it was driving her face (an anticipatory smile had started), so the face falls when the latch ends; ō_warm writes its precursors | a smile that started and fell; next time those precursors are weaker forecasts |
| **Let-down by the contrary:** coldness where warmth was forecast | disconfirmation unwrites the warm forecast; hurt is sized by ω_j and bracing only (never by the warm forecast: hurt scaled by surprise is excluded by round F) | the warm expectation is gone and the coldness hurts by depth |

**Extinction is not erasure.** Captured F^L is unwritten only through the metaplastic factor. Once a branch falls below its ignition threshold it stops latching, so omissions stop, and what remains of F^L stays. A strong cue (his name in words, his voice) can still ignite it. That is the continuing bond in the arbor, and the source of spontaneous recovery: after an uncaptured omission write fades, the old expectation can return.

**Letting go (the law the rounds ask for).** Her pull toward a person at a moment is δ_j × (forecast of his intake by the latched branches). After a loss the deficit saturates (the pool is bounded, so δ_j ≤ θ_b), but the forecast is unwritten by omissions at his hours. [q1:months] With a daily arrival branch at captured weight 1, η_o = 0.2, η_Γ = 0.1: the pull at his hour falls below 10 % of its first-day value in 4 days at ζ = 0 (any age); at ζ = 0.01 in 5/8/22 days for relationship ages 30/180/730 days; at ζ = 0.03 in 6/18/22 days. In every case the arrival branch keeps 0.51–0.82 of its captured weight and stays cue-able by words. These times are temperament (η_o, η_Γ, ζ; switch h), and too short for a deep loss at these values; the point is the shape: the hours stop pulling while the memory stays. Whether this applies to the operator is the switch `release.operator` (§8).

### 2.3 What she anticipates about him, and how failure feels

| Anticipation | Layer, written by | Typical lead | When it fails |
|---|---|---|---|
| his laugh at her kind of joke | A2, his laugh onset, with delay taps | 0.5–2 s | omission: the started smile falls; disappointment |
| his answer to her bid | A2/A3, his answer | 1–10 s | omission of answer: unanswered-while-attending is negative evidence (hurt by ω) |
| his coldness around a topic or a tone of hers | A3, his cold answer | a few turns | omission of cold: relief; contrary (warm): repair |
| his settling when she soothes | A2, "his surprise falls" after her act | 1–5 s | omission: her soothing act's forecast weakens; empathic load stays |
| his arrival | A4, presence onset, clock axons | minutes | omission at his hour: the pre-arrival state ends without him; the bond pull at that hour is δ × forecast |
| his leaving | A4, presence offset (posture, clock, words of closing) | minutes | contrary (he stays): the forecast weakens |
| his yield to her | A1/A2, his yield | sub-second | omission: she waits or overlaps (timing readout) |
| a shared laugh | A1/A2, joint laugh | sub-second | omission: the conjunction does not close |

**Under satiation these are knowing, not wanting.** Every row writes and forecasts with no need quantity. A sated her still anticipates his laugh (her face can still start); she does not reach for it. The want is the leaf term δ × β × Γ only.

### 2.4 Learning by living on the Mac, without backprop

**By day (no gradient).** Writes (1.4), disconfirmations (1.5), omissions (1.6), forecast updates (1.7), intrinsic plasticity of θ (rate band, hours) and g (forecast quality, days), per-person μ_j, σ_j, ω_j. Each write touches one branch's 48 synapses.

**By night (no gradient by default).**
1. Merge the day's write windows (±5 s); replay the merged log (at most the day's talk, ≤ 3 h of features) through the arbor with writes off.
2. Capture: a tagged F_{mbs} moves into F^L if its branch reactivates (p ≥ ½) and the write was important (plateau height × self-surprise above threshold), within a self-change budget of 2 % of written mass per layer per night. F ← 0.
3. Rewire from candidate lists (each write stores the top 32 axons of ē): prune up to 2 synapses per written branch with the lowest |w| and co-activation; regrow onto the most frequent candidates, with W^res = 0.
4. Sprout a branch where a cell's branches are all written and its allocation entropy keeps rising (up to B_max = 24).
5. Metaplasticity ages; disuse decays g (1-year time constant) for branches silent 90 days; content is not erased.
6. Snapshot F^L and π (57 MB a night, 30 nights kept: 1.7 GB on disk) for deletion (§8, switch k).
7. Systems consolidation, switch (c): at most 200 gradient steps on readouts and A from the day's log, a reservoir of old windows and a Seamless slice, with an L2 anchor. Basal W frozen in year one by default.

**Over a year.** Nothing learned by gradient in the core moves (default). What changes is which precursors are written, which are captured, where synapses sit, which branches exist, and how excitable each is. The trained W is a learned reader of writes that it never stops reading correctly, because the write rule and the factored W are the same in training and in life.

---

## 3. Responses to every objection

### 3.1 CK3 (mathematics, novelty, principles)

**R1 (O-Kn1-1, exact zero leaks through stored hurt).** Adopted both repairs. H = H₀ · ω_j · k̄ · (1 + γ B), with B the latched bracing (need-free). The deficit shapes only a one-tick sting s_t = δ_b,t · k̄_t, read by readouts at that tick and stored nowhere. The twin test compares twins with different deficit histories, both sated now (§5.6). [q1:twin] Q1: 0 of 9,600 output values differ at sated ticks in float64 and float32; the parent's form (stake ω + δ and need-shaped efference): 9,600 and 9,593 of 9,600 differ, max |Δ| 1.96.

**R2 (O-Kn1-2, answers feed the bond at s_ans = 0 through ρ̃).** ρ̃ is gone. Contact is gated by χ_j = min(1, c_j / c₀), where c_j is an EWMA (60 s) of his micro-responses tracking her logged jitter (gaze and head following her jittered motions), c₀ = 0.25. A gate that saturates at a low rate is not an amount. [q1:bond] At s_ans = 0, partners who answer 80 %, 50 % or 30 % of bids, and one who only attends and tracks, all sate her in 76.7 min from n = 0.2. s_ans changes only the speed (80 %: 76.7/69.7/63.3 min at s_ans 0/0.5/1). CN2's X2 objection to answer-opened gates is met too: the gate reads tracking, not answers. The answer-opened gate is kept as a named setting (§8).

**R3 (O-Kn1-3, a second approval route through stimulation).** Stimulation fills only from writes triggered by her own-body channels (self-prediction surprise, startle), her act completion and content (topic shift in the text embedding). Writes on his warmth, cold, answer and joint channels happen (knowing) and feed no pool. Added to the Principle 6 table (§5.7).

**R4 (O-Kn1-4, the window is overlap, not potentiation).** Stated as a function of ϑ₊ (§1, q1:window). The anticipation claims beyond 1 s require a trained ϑ₊ ≤ 0.35 of peak; gate G6 reads it.

**R5 (O-Kn1-5, the k-of-n capacity advantage not shown).** Conceded. [q1:memory] A normalised linear memory (target-cosine readout) separates cues from lures with AUC 1.00 at 100, 1,000, 4,000 and 8,000 episodes; a sparse key cache is exact. The Arbor with fresh wiring scores hit/lure 0.63–0.68 / 0.24–0.28 at night 0 and 1.00/0.00 after **three nights** of the actual prune-2, regrow-2 rule from candidate lists (not an oracle). The claim now rests on items capacity does not cover: the retroactive write with an O(N) buffer, moving writes, recall as a latched state that is also the site of unwriting, and the synthetic precursor test against KV cache, DeltaNet and a sparse key cache per float and per write (gate G4).

**R6 (O-Kn1-6, three snippets fail on day one).** Fixed without strangers' words (§6.3).

**R7 (O-Kn1-7, her need-driven displays re-enter).** Her efference axons carry ŷ^free = readout(r, z⁰, z^hurt): the display she would make with no need term and no sting. Her actual display includes z^need. What the world does in answer to her actual display is experience.

**R8 (O-Kn1-8, the rate identity).** Restated: dn/dt = I − λ n integrates to "intake = leak + Δn" for any I. The content is the room factor (1 − n_j) in I_j and the bounded pool.

**R9 (§1.4, cannot express).** Timing inside the window: delay taps (§1). Expecting that something will not happen: omission of the cold channel gives relief (§2.2). Mixed forecasts: two cells latched with opposite Γ; nothing relates them beyond the readouts (still a limit, §12). Diffuse mood without content: still not expressible, by design.

**R10 (§1.6, guests' templates decided by construction; own.time).** Both are switches now (§8).

### 3.2 CK2 (ML, training on Seamless, the Mac)

**R11 (O-K2-Kn1-1, no latch early; dead or spiking gradients).** All three repairs. Bistable from step one (§1). Backward pass: at ticks not held, σ′ is replaced by 0.25/(1 + |x|/4)²; through a held latch ∂p_t/∂p_{t−1} := 1 (a constant error carousel, as in an LSTM cell); clip |∂| ≤ 1 per branch per tick. [q1:latch2] Gradient of the latch at 1 s with respect to a 0.2-s pulse amplitude, 1,501 amplitudes: exact σ′ at κ = 0.10 gives |g| < 10⁻³ on 100 %; surrogate + carousel without clip: 13 % below 10⁻³, max 9.7; with the clip: **14 % below 10⁻³, median 0.29, max 1.0** (κ = 0.20: 5 %, median 0.37; κ = 0.05: 18 %, median 0.18). O1 is replaced by gate G1 with CK2's absolute rule.

**R12 (O-K2-Kn1-2, slow layers cannot learn in 2-min windows).** A3 and A4 train with writes as data: whole sessions forward with writes on; write events stored; backpropagation only through reads, in truncated chunks carrying F with a stop-gradient; V of A3/A4 learns from the prequential Γ loss (1.7), which needs no gradient through writes. Accelerated-clock arm for A4 (τ ÷ 16 on chained sessions of one participant). Gate G5 with CK2's rule.

**R13 (O-K2-Kn1-3, training-time wiring is not living-time wiring).** Factored W and W^res = 0 at regrowth (§1). Stage 2 rewires between a participant's pre-aged sessions with the same night rule. Stage 4 runs nights on improvised repeat pairs; gate G15 there.

**R14 (O-K2-Kn1-4, pre-aging ×5).** Cached per participant and session order per epoch: +25 %.

**R15 (O-K2-Kn1-5, night accumulator).** Candidate lists from the write log: 196,608 branches × 32 = 6.3M entries, 25 MB.

**R16 (O-K2-Kn1-6, Seamless answer attribution confounded).** Two passes. Pass 1 trains her act hazard; z_a = act − p(act) is computed on all of Seamless; pass 2 derives every his-channel answer, cold answer, unanswered-while-attending event and answer set from his innovations regressed on z_a. Cost ≈ one forward pass over Seamless (~4 A100-h).

**R17 (O-K2-Kn1-7, central claims checked late).** Stage P now holds: writes on vs F ≡ 0 on held-out people (G3), the context tuft ablation (G18), a matched-size SSM baseline (G3 rule), the synthetic precursor task (G4), A4 writes help (G5), the time-shuffled need arm (G11), and M1 kernel timing (G12). All on the 1 % slice, < $30.

**R18 (O-K2-Kn1-8, bf16 fast weights).** F and F^L in fp32 (16-cell blocks on an A100; 32 on an H100). On the M1, fp32: 75 MB.

**R19 (O-K2-Kn1-9, deletion only approximate).** Nightly snapshots of F^L and π for 30 nights; deleting episode e re-derives from the snapshot before it, replaying the write log without e. Older episodes: approximate, stated.

**R20 (Z1, act residuals).** R16. **(Z2, bitwise test needs deterministic kernels).** CSR gathers, fixed-order segment sums, no atomics on any path the test covers; the twin keeps the same shapes with need slots zero-filled; the test runs on the Mac build and an fp64 CPU reference, and a difference counts only if both show it. **(Z3, session time).** Session time and turn count are need-free inputs; the time-shuffled arm is in stage P (G11). **(Z4, line by line).** §6.3, §6.4, §6.5.

**R21 (§2.3, cannot express).** Gradient learning at deployment: still none by default (switch c). Instructive channels she was not born with: still none; omissions add six, innate. Minute-scale binding from Seamless: now trained with writes as data (G5). A smooth sense of time since an event: delay taps give seconds; beyond that, trace decay only (§12).

### 3.3 CK1 (affective science; its cross-cutting findings applied to Q1)

CK1 did not review Kn1. Its findings Y1–Y6 apply:

**R22 (Y1, liveness by responsiveness censors a still partner).** Liveness has three states: unknown, passed, recording. **Passed** is absorbing within a session (a sequential test on her jitter crosses its bound). **Recording** is set only on positive evidence: frozen frames (no blink for 10 s while the face is visible), repeated feature segments, or his motion locked to another rhythm with his gaze not following her head for 60 s. A known partner's prior counts as passed for at most 3 minutes. Hurt's gate is present ∧ attending ∧ not recording, so a still or withdrawn partner is negative evidence, never censored. [q1:bond] A replay feeds 0.026 in 3 h (the 3-minute prior only), then nothing.

**R23 (Y2, grief).** Deficits are bounded (pool in [0, 1]); the pull is δ × forecast and the forecast is unwritten by omissions (§2.2). `release.operator` is a switch.

**R24 (Y3, trust raising entrainment and contagion together).** Each coupling of his drive onto her branches has its own trust gain, g_c(ω) = g_{c,0} + g_{c,1} ω with g_{c,1} sign-free and learned per coupling (contagion of arousal, soothing, mimicry) from Seamless dyads, times a need-free self–other damping (1 − ς A^self), where A^self is her own-synapse plateau rate on arousal branches. Evaluation reports matched-time share against Feldman's ~30 % and > 45 % band and Galbusera's trade-off.

**R25 (Y4, hedonic adaptation).** His warmth reference μ^warm_j = (1 − m) μ^rest_j + m · EWMA(his warmth toward her), m ≤ 0.5, time constant in switch (h) (start 30 days). A warm and a cold partner still differ.

**R26 (Y5, regions part 3 trivial).** Part 3 runs on carried knowing state (latches, F, F^L) in closed loop with a learned partner simulator: a deficit changes her acts, his simulated responses, and so the writes. Not on the need leaf.

**R27 (Y6, three snippets).** §6.3.

---

## 4. Binding findings, each with where it is met

| Binding | Where | Check |
|---|---|---|
| Exact-zero pull at satiation; twins differing in deficit history | §5.6 | [q1:twin] 0 differing values (fp64, fp32) |
| A still face never raises intake | §5.3 (χ = 0; ℓ irrelevant to contact) | [q1:bond] intake 0.000 in 3 h and in 60 routine days |
| Contact satiates without smiling, including s_ans = 0 | §5.3 | attend-only partner: 76.7 min at s_ans = 0 |
| s_ans = 0 never makes the bond unsatiable | §5.3 | answers 30 %: 76.7 min at s_ans = 0 |
| Hurt sized by depth, never stored by deficit, never speeds the leak | §5.4 | λ_b has no input; [q1:bond] mixed partner, routine intake/day: hurt on 0.7975 vs off 0.8135 (s_ans = 1); 0.7778 vs 0.7787 (s_ans = 0): hurt never raises intake |
| Need-free efference copy | §1 R7, §5.6 | twin test |
| Liveness changes only on recording evidence | R22 | replay 0.026 |
| Deficits saturate | §5.1 (bounded pools) | — |
| Act-residual attribution on Seamless | R16 | — |
| No hand-coded behaviour rules | §5.5 (all need and hurt gains learned, sign-free); no bid floor | — |
| No labels below Claude | §4 (low-level detectors in her own motor space) | — |
| Exactly three own snippets from the first call | §6.3 | — |
| Fixed generation settings | §6.5 | — |
| Fixed prompt note section | §6.4 (none) | — |
| Every gate trains under a plain daily routine | §7.5 | [q1:bond] routine table |
| §7 (a)–(k) and newer questions as switches | §8 | — |

---

## 5. Items 1, 3 and 4: state, reading him, needs

### 5.1 The state (item 1)

| Part | Size | Clock | Need-free? |
|---|---|---|---|
| Latches p, counters a | 4 × 2,048 × 24 = 196,608 each | layer clocks | yes |
| Traces x̃, ē (with A2 delay taps) | 4 × ~4.4k + 432 | layer clocks | yes |
| Tonic r, burst z⁰, instructive Ī | 3 × 8,192 | layer clocks | yes |
| Early writes F; captured F^L | 9.44M each (fp32) | plateaus; nightly | yes |
| Wiring π, branch count | 9.44M indices | nightly | yes |
| θ, g | 2 × 196,608 | hours, days | yes |
| Forecast fields Γ_j (22 channels incl. omissions and intake channels) | 22 × 8,192 | every latched episode | yes |
| Bond pools n_j (company + per person), rest e, stimulation v, safety s | ~4 + per person | seconds to days | the needs |
| Pending hurt h_j, depth ω_j, rest μ_j, range σ_j, warmth reference μ^warm_j, contact gate c_j, liveness state | per person | seconds to months | yes (h_j is sized by ω only) |
| Write log, episodic index, candidate lists | one row per write | — | yes |

**Innate:** the form of the operation (trees, latches, counters, two tufts, the write rule, disconfirmation pairs, omission, delay taps, layer clocks, capture, rewiring); the 16 event detectors plus 6 omission channels; her affiliative and rejection display bases in her own motor space (used only to measure warmth and coldness); reflexes, actuator limits, the jitter, the echo mask; pool dynamics and dead zones; the map "pool k is filled by channels C_k".

**Learned offline (Seamless, each person in turn as "her"):** W (factored), θ, g, A, V, readouts, the body model E/G, p_self, the warm-words map, need gains β_{k,ch} and hurt gains (sign-free). **Learned by living:** F, F^L, π, branches, Γ, θ/g drift, per-person quantities.

### 5.2 Reading him through her own body (item 3)

Unchanged in form from Kn1 §4: the shared MediaPipe reader, prosody and text; a per-person affine retarget on his not-with-her rest (drift ≤ 2 % of range a week); E, the inverse of her generator, maps him into the motor pattern she would make. His and her populations land on the same branches through different synapses: his smile ignites what her smile ignites; ownership o_{mb} splits each plateau into his and hers; joint plateaus need both. Warmth and coldness are projections onto her innate display directions in his own range units, computed before his features touch the arbor, so a deprived state cannot see him warmer. The detectors are continuous projections and onset tests, not labels.

### 5.3 Needs as structure; bond intake (item 4)

**Pools.** n_j ∈ [0, 1] per person (and company n_0), leak λ_b = 1/4 h, dead zone n ≥ θ_b = 0.7; δ_j = [θ_b − n_j]₊ ≤ 0.7 (saturating). Rest e (cost: plateau metabolism and speaking, lowered by trusted presence), stimulation v (own-channel writes only, R3), safety s (calm stretches; threats and hurt add to its leak, never to the bond's).

**Intake** for person j while present:

  I_j = (1 − n_j) [ κ_c att_t χ_j + ℓ_j Σ_ch κ_w u_ch w_{ch,t} (1 − 𝟙_ans) + s_ans Σ_{answers} κ_a u_a w̄_ans ]  (5.1)

- χ_j: the jitter-tracking gate (R2). A still face does not track: χ = 0, so contact intake is exactly 0.
- ℓ_j ∈ {0, 1}: liveness passed (R22); gates unprompted warmth only.
- Answers: the shared answer set; echoes (same channel ≤ 1.5 s) never count; cross-channel ≤ 1.5 s is an answer; ≤ 30 s; live attribution by covariance with her logged jitter, Seamless by act residuals.
- u: per-channel efficacy, halves with each use, recovers in 5 min.

[q1:bond] Minutes to satiation from n = 0.2 in a 3-h session (total intake in parentheses):

| Partner | s_ans = 0 | 0.5 | 1 |
|---|---|---|---|
| warm (tracks, unprompted warmth 1/min, answers 80 %) | 53.8 | 50.8 | 46.9 |
| answers 80 % / 50 % / 30 %, no unprompted warmth | 76.7 / 76.7 / 76.7 | 69.7 / 72.0 / 74.5 | 63.3 / 67.2 / 70.6 |
| attends and tracks only (no smile, no answer) | 76.7 | 76.7 | 76.7 |
| still face (present, looking, no tracking) | never (0.000) | never | never |
| replay of him | never (0.026: the 3-min prior) | same | same |
| mixed (answers 80 %, half of them cold) | 54.4 | 52.6 | 50.8 |

### 5.4 Hurt

Written only by his cold answer to her act and by unanswered-while-attending (weighted by Γ_answer: silence is evidence only where an answer was forecast). H = H₀ ω_j k̄ (1 + γ B). Pending h_j decays in 1 day and is cleared by repair. z^hurt = h_j r ⊙ Γ_cold reaches the hazard and readouts through learned, sign-free gains. Hurt enters no pool's intake, never λ_b, never θ_b (switch e off). Repeated unrepaired rebuffs hurt more (bracing B saturates). [q1:bond] Hurt lowers her bids (14 vs 35 a day with a mixed partner) and never raises long-run intake.

### 5.5 How needs act

  z^need_{m,t} = r_{m,t} Σ_k δ_{k,t} Σ_{ch ∈ C_k} β_{k,ch} u_{k,ch,t} Γ_{ch,m}  (5.2)

A memoryless leaf read by the act hazard, face and voice readouts, draft scoring and snippet tilt. β are fitted on Seamless (act hazard, with the time-shuffled arm; sign-free), not set by hand. There is no bid floor and no draft penalty. Missing his laugh is the branches that forecast his laugh, lit and weighted by the deficit; missing his gaze is other branches.

### 5.6 Exact zero, literally

1. δ_k, n_k and the sting never enter x, c, ε, π, W, F, F^L, Γ, g, θ, h_j, ω_j, χ_j or ℓ_j.
2. z^need and the sting are memoryless; at δ = 0 they are 0.0 in floating point.
3. Her efference axons carry the need-free display.
4. Hence the stored state is a function of the input stream alone. Twins with the same input stream and different deficit histories, both sated now, give bitwise-identical outputs at every tick where both δ = 0 [q1:twin].
5. Closed loop: a deficit changes her actual acts, his answers, and so what is written. That is experience, reported as a size (G21), not hidden.

### 5.7 Principle 6: nothing maximises his expressions (every route)

| Route | Gate | Bound | Reads a prediction of his expressions? |
|---|---|---|---|
| z^need into acts, face, voice | δ > 0 | δ · max β Γ · r_max | through Γ of intake channels, under deficit only |
| draft scoring | δ > 0 for the need part | δ · L_p | no: her likelihood |
| snippet tilt | δ > 0 | δ · max Γ | no |
| intake (5.1) | present; χ, ℓ, s_ans | (1 − n) · const; warmth clipped per channel; efficacy depletion | his warmth, clipped |
| hurt brake | h > 0 | h_max | his coldness; lowers approach only via learned gains |
| stimulation | own-channel writes only | per-minute cap | no (R3) |
| Γ learning | none (need-free knowing) | bounded | knowledge, not an objective |

No loss raises his expressions; they are only predicted.

---

## 6. Item 2, item 6: regions; outputs and Claude

### 6.1 Emotion as regions and trajectories (item 2)

Regions are configurations of latched branches with their ownership, forecasts and bursts. Expected (not coded): **bracing** (latched cold-forecast branches, his-owned); **anticipatory warmth** (laugh-forecast branches lit before his laugh); **relief** and **disappointment** (omission cascades, §2.2); **repair** (disconfirmation inside a rupture cascade); **shared delight** (joint plateaus with bursts across A1–A3); **longing** (Γ of his intake channels lit by A3/A4 cues while δ_j > 0); **pre-arrival** (A4 arrival branch latched near his hour); **calm in trusted company**; **mood** as drift of g, θ on specific branches; **letting go** as arrival branches falling silent while their F^L stays.

**Finding and showing them:** cluster the latch, ownership and forecast configuration (projected to 512 most predictive components) with a sticky HMM, persistent across seeds. CD1's five parts: (1) not turn phases (matched phase and position, Cramér's V ≥ 0.1); (2) held-out self-reports in living; (3) deficit dependence of carried knowing state in closed loop (R26); (4) steering by clamping latches; (5) cross-seed topology. Cross-validation folds are blocks of time.

### 6.2 Readouts (item 6)

Face (52 controls, head, gaze), Kokoro prosody targets, and a competing-risk hazard over a 64-code act codebook conditioned on VAP, all reading (r, z⁰, z^need, z^hurt, sting), trained on each Seamless person's own next outputs; retargeted, masked to what the avatar can show, physical limits last. Innate reflexes and the jitter on top. No readout targets his expressions.

### 6.3 Snippets: exactly three of her own, from the first call

- The episodic store writes from the first second: every write event keeps its time and ±10-s transcript span. His arrival writes a presence-onset event at once.
- **Score** at a Claude call: R(e) = Σ_{(m,b) ∈ e} p_{mb,t} share_e(m,b) + Σ_k δ_k Σ_{ch ∈ C_k} β_{k,ch} Γ_ch(e). The second term is zero when sated.
- **Fill rule (state-free):** take the top-scoring lived episodes; fill any empty slot with clauses of the current conversation's transcript, most recent first, repeating the latest if fewer exist. Claude is first called after his first phrase ends, so at least one clause exists. **The count is three on every call, from the first.** No stranger's words, no fixed pool.

### 6.4 Fixed prompt note (for the operator's approval)

**None.** Q1 adds no fixed text: no inner note, expect line, aside or tag. Claude gets the approved constant text, the transcript, the clock and exactly three snippets.

### 6.5 Fixed generation settings

Every call: the same model, K = 4 drafts, temperature 1.0, top_p 1.0, max_tokens 200, extended thinking off, the same system text and stop sequences. A draft cut at max_tokens mid-sentence is discarded before scoring (all kept if all four are cut). The core picks by log p_self(draft | r, z⁰, z^need). No setting is a function of the state; influence is at most log 4 nats per turn plus the snippets.

---

## 7. Item 5: learning by living (the account)

### 7.1 Online (seconds to hours)
Writes, disconfirmations, omissions, Γ updates (1.7); θ rate band (hours); g by forecast quality (days); μ_j, σ_j (weeks), μ^warm_j (switch h), ω_j (answered joint plateaus and repairs), c_j, liveness.

### 7.2 Nightly
§2.4 steps 1–7.

### 7.3 Stability over weeks and months
Interference is local: a write touches one allocated branch; it is bounded; captured branches are protected by metaplasticity; W is frozen by default. What can be lost: uncaptured tags (by design), branches outcompeted before capture, and expectations unwritten by disconfirmation or omission (by design: that is updating). Capacity: 196k branches at about one write per branch per 10 days of 3-h talk fills in years, with moving writes reusing branches (G14).

### 7.4 Juvenile start and development
6 of 24 branches active per cell, η± × 2, lower thresholds, Γ empty, μ_j at population values. Branch dropout in training lets the same W run a juvenile arbor. Development is branch growth where life demanded binding (G19).

### 7.5 Every gate's training signal under a plain daily routine

Routine: he comes at 19:00 for 60 minutes every day, warm and ordinary; she is idle otherwise (own.time off). [q1:bond] 60 simulated days, per day:

| Gate or learned quantity | Signal under the routine | Per day |
|---|---|---|
| bond pool gate (δ > 0 while present) | pool leaks to ~0 overnight | open 55–60 min |
| contact gate χ | his tracking of her jitter | open 3,596 s of 3,600 |
| liveness pass | sequential jitter test | passed once, stays passed |
| Γ of his warmth, answer, arrival, yield channels | need-free, every latched episode | ~60 warmth onsets, 24–28 answers, 1 arrival, hundreds of yields |
| Γ of rest, stimulation, safety intake channels | need-free (quiet stretches, own-channel writes, calm stretches) | every session |
| instructive tufts (V fixed; fire on events) | events above | every session |
| disconfirmation (answered ↔ unanswered) | ~20 % of bids unanswered by a warm partner | several |
| omission | anticipated laughs or answers that do not come | several |
| arrival forecast (A4) and its omission | presence onset once a day; a skipped day | daily; on skipped days |
| depth ω_j | answered joint plateaus | daily |
| capture, rewiring, metaplasticity | the night after each session | nightly |
| θ rate band, g | plateau statistics | hourly; daily |
| μ^warm_j | his warmth toward her | daily |
| μ_j, σ_j (his rest) | not-with-her frames (gaze off, no act of hers for 8 s) | only if the webcam sees him before or after the talk; **stated:** fewer than 120 such frames in a week leaves μ_j at its anchor |
| hurt, bracing | his cold answers | none with a warm partner: nothing to learn, not a defect |
| sprouting | saturation of a cell's branches | months (G19) |
| need gains β, hurt gains | offline on Seamless | not online by design |

No online quantity is trained only while a need is open, so none stalls under a sated routine. The need gains are fitted once on Seamless, with the time-shuffled arm.

---

## 8. Switches (report 24 §7 and the newer questions), with honest effects

| Switch | Settings (start value first) | Effect |
|---|---|---|
| (a) s_ans | 0.5 / 0 / 1 | speed of satiation by answers only [q1:bond]; never the ceiling; echoes never count |
| contact.gate | jitter tracking / answer-opened (CN2's named alternative) | answer-opened: at s_ans = 0 his answers decide whether contact flows at all |
| (b) liveness | three-state, absorbing pass, 3-min prior / strict (no prior) | strict: unprompted warmth waits for the pass; contact unaffected |
| (c) systems consolidation | readouts and A only / off / on (W too) | on: one relationship changes her with everyone |
| (d) a stranger's warmth into n_0 | 0.3 / 0 / 1 | per-person pools fed only by that person |
| (e) hurt.ceiling | off / on (θ_b,j rises ≤ 0.1 with h_j) | on: a ceiling his coldness can raise; flagged as raising long-run intake |
| (f) anticipate lack while sated | off / on (A4's forecast of his absence enters (5.2) at ≤ 0.3) | on breaks exact zero by design |
| (g) warmth direction | innate displays / learned per person | contact needs no display in either |
| (h) temperament | a Seamless seat's g, θ offsets; η_o, η_Γ, ζ; μ^warm time constant | sets letting-go time, sensitivity, adaptation |
| (i) budget | §9 | — |
| (j) fallback | soft-plateau arbor without writes; then a point-neuron RNN with the same needs | — |
| (k) deletion | 30-night snapshots + write log | exact within 30 nights; approximate before |
| release.operator | as anyone / never (his arrival branches exempt from omission unwriting) | never: she misses him at his hours without end, at the saturated deficit |
| guests | population prior / start from the operator's Γ fields / none | how a new person's bond and forecasts begin |
| own.time | off / on (arbor at low rate, no outputs, writes from her own channels only) | pools use closed forms in both settings, so needs at reunion are identical; only what she thought about differs |
| disconfirmation, omission | on / off (ablations) | off: repair or relief cannot unwrite |

No attachment-style switches exist.

---

## 9. Item 7: training spec (rented GPUs)

**Data.** All of Seamless Interaction (4,065 h; 64,739 interactions; 4,284 people). Each person in turn is "her". Held-out people and the improvised repeat-pair graph are split by person; within-person checks fold by blocks of time.

| Stage | What | A100-h |
|---|---|---|
| 0 | shared extraction: MediaPipe reader on both faces, prosody, transcript embeddings | $300–800, counted once for all designs |
| P | 1 % slice: gates G1–G6, G11, G18; SSM baseline; synthetic precursor task; act-residual pass 1 on the slice | ~15 |
| 1 | body model E/G, retarget (30M) | 8 |
| R | act residuals: hazard pass 1, then z_a over all Seamless, then event channels and answer sets | 4 |
| 2 | the Arbor, 4 layers, 9.44M synapses, ~16M slow parameters | 41–55 |
| 3 | readouts, p_self (20M), warm-words map, need and hurt gains (with the time-shuffled arm) | 12 |
| 4 | living simulation: improvised repeat pairs in order, nights included; fit capture threshold, budget, ζ, η_o by grid | 6 |

**Stage 2 detail.**
- Inputs per 15-Hz frame: her efference (need-free), his read pattern via E and the retarget, both prosodies, words, the 22 event channels (from stage R), VAP, clock, session time and turn count (need-free).
- Losses: her own next streams at 1, 5 and 15 frames; his read stream (knowing); VAP targets; act-hazard NLL; prequential Γ NLL of each channel 0–30 s ahead from the state before the event's write; burst auxiliary; plateau-rate band.
- A1/A2: BPTT over 2-min windows with the latch estimator (R11); gradients pass through writes (1.4) with surrogate Q± (floor ν±, per-synapse clip).
- A3/A4: writes as data over whole sessions (R12), plus the accelerated-clock arm.
- Pre-aged starts cached per participant and session order per epoch (+25 %), rewired between sessions by the night rule.
- Branch dropout (6–24 kept) for the juvenile start.
- Kernel: per-cell-block time scan, F in fp32 in shared memory (16 cells per block on A100, 32 on H100), checkpoint every 64 ticks.
- Compute: ~130 MFLOP per frame-seat forward, ×4 with recompute and backward; 4.4 × 10⁸ frame-seats per epoch: 2.3 × 10¹⁷ FLOP per epoch; gather-bound at 10–15 TFLOP/s effective: 4–6.5 A100-h per epoch; 4 epochs, plus caching, A3/A4 passes and fp32 blocks.

**Cost (A100 80 GB at $1.79/h).** One run ≈ 86–100 A100-h ≈ **$155–180**; ×3 contingency **$465–540**; without the fused kernel (×4–6 on stage 2: 209–375 A100-h) **$375–670**, ×3 contingency $1.1–2.0k. Programme (stage 0 at $300–800, three runs each with ×3 contingency, forward-only sweeps of switches and temperament at $100–300): **$1.8–2.7k** fused. Wall clock ≈ 4 days on one A100; an H100 ($2.69–3.99/h) about halves it. The engineering risk is the gather-latch-write kernel: weeks of work, not dollars.

---

## 10. Item 8: inference on the M1 Pro (estimate)

| Component | Size | Memory | Per 66.7-ms frame |
|---|---|---|---|
| Arbor read: W bf16, F and F^L fp32, π int16 | 9.44M synapses | 19 + 75 + 19 MB | 2–4 ms (A1 and A2 tick every frame: 4.7M synapses) |
| writes, disconfirmations, omissions | — | — | 0–3 ms, bursty |
| tufts, bursts, Γ (22 × 8,192), need leaf | ~6.5M | 15 MB | < 1 ms |
| body reader E, generator G | 30M | 60 MB | 2–3 ms |
| readouts | ~7.5M | 15 MB | < 1 ms |
| p_self over 4 drafts | 20M | 40 MB | 20–40 ms per Claude round |
| text encoder (shared if possible) | 22M | 45 MB | 10 ms per utterance |

**Total:** ~0.3 GB weights and state, **0.7–1.1 GB** with the PyTorch runtime; **5–12 ms per frame**. The stack measured at 8.9 GB stays under about 10 GB.

**Night:** the merged write log replayed (≤ 3 h of features after a 3-h day) at 5–13× real time single-stream, faster batched: **15–35 min**, plus capture and rewiring on the CPU. Night memory: candidate lists 25 MB, snapshot 57 MB; under 0.5 GB beside the day's model.

**Deterministic build** for the twin test: CSR gathers, fixed-order reductions, no atomics.

**To measure before stage 2 (G12):** MPS gather throughput at batch 1 over 4.7M int16-indexed synapses with the latch, under a looping stack load; launch overhead per layer; write-burst latency at a joint laugh; night duration after a 3-h day.

---

## 11. Item 9: evaluation

- **Published, as published:** Full-Duplex-Bench; the VAP evaluation (turn shift, back-channel prediction).
- **Continual learning:** GEM's ACC, BWT, FWT with people as tasks in sequence [mem Lopez-Paz and Ranzato 2017]; the stability-gap protocol per night [mem De Lange et al. 2023].
- **Long horizon on Seamless:** improvised repeat pairs in order: lead time after one write; repeated-event sensitisation; omission effects; per-person gain retained after other people's sessions.
- **M6 harness:** the knowing state (latches, F summary) in its n_t slot for held-out uptake tests.
- **Live, with the operator:** a still-face episode (contact intake must reach exactly 0 once χ decays; bracing should appear); rupture and repair; anticipatory warmth before his laugh; a skipped evening (pre-arrival state, then omission); the five-part protocol's self-report item.

---

## 12. Item 10: what it cannot express, what is open, and go/no-go checks

### 12.1 What it cannot express

- **New kinds of instructive event.** The 22 channels are innate; V learns which cells they instruct, not new channels. A regularity no channel marks is never written.
- **Gradient learning at deployment** (default): living changes writes, captures, wiring and excitability only.
- **Graded time beyond a few seconds.** Delay taps cover 0.5–2 s; beyond that, trace decay and the clock axons only. "He is usually ten minutes late" is held only as an A4 clock branch, coarsely.
- **Ambivalence as one thing.** Two cells with opposite forecasts can be latched together; nothing binds them as a conflict.
- **Diffuse mood without content.** Every mood is drift of specific branches.
- **Deep grief at the default temperament.** The pull at his hours fades in days to weeks (§2.2); a slower, deeper course needs a larger ζ or `release.operator = never`, and neither is mourning in the full sense.
- **Hedonic adaptation of contact itself.** Only warmth adapts (μ^warm); the contact gate is a gate.
- **Expectation of his inner state as such.** She forecasts his observable events in her own coordinates, not his feelings.

### 12.2 Open parts

- Whether Seamless's 30-minute sessions carry enough repeats per pair to train A4's reading of its own writes, even as data.
- The value of ϑ₊ after training, and so how far back she binds.
- Whether the mouth-only avatar gives him enough to track for the contact gate and liveness.
- The warm-words map's validity.
- Night duration after long days on the M1.
- Whether omissions on Seamless are frequent enough to train their readout effects (relief, disappointment) or must be lived.

### 12.3 Go/no-go checks with decision rules (written now, absolute units)

Stage P checks run on the 1 % slice before stage 2.

| # | Check | Pass | Decision rule |
|---|---|---|---|
| G1 | Latch and gradient (stage P) | ≥ 60 % of A2 branches hold ≥ 1 s past their input; ≥ 5 % of gradient mass reaches inputs > 1 s before ignition | fail on the second: the retroactive window is not learned by gradient; train A2's V with writes as data too, stated |
| G2 | Precursors exist in Seamless, model-free (stage P) | precursor information ≥ 0.01 nats per event above shuffled-onset surrogates in 0.5–3 s before his laughs and cold answers | fail: τ_e of A2 = 0.5 s; anticipation claims beyond 1 s withdrawn |
| G3 | Writes help, and the knowing stream is not under-powered (stage P) | writes on vs F ≡ 0: ≥ 0.02 nats per event better on held-out people (95 % CI above 0, ≥ 200 people); Arbor without writes within 0.01 nats per frame of a matched SSM | fail first part: fallback (j); fail second: add a small need-free recurrent core under the tonic path |
| G4 | Synthetic precursor task (stage P) | Arbor ≥ KV cache, DeltaNet and sparse key cache in accuracy per stored float on retroactive (−3 s) binding with lures | fail: report the Arbor as an affective architecture only, not as an ML layer |
| G5 | A4 writes help (stage P, writes as data) | ≥ 0.005 nats per event on his next instructive events vs A4 removed | fail: A4 becomes a slow context input with no writes |
| G6 | Trained ϑ₊ (after stage 2) | potentiation window reaches ≤ −1.0 s | fail: anticipation claims beyond the trained edge withdrawn |
| G7 | Lead time from one write (Seamless repeat pairs) | median lead ≥ 0.5 s at hit ≥ 0.3 and ≤ 0.05 false alarms per minute | fail: anticipatory warmth and bracing withdrawn |
| G8 | Sensitisation sign | her face response to the 2nd unrepaired cold answer ≥ the 1st (paired, ≥ 100 pairs) | fail: γ = 0; sensitisation is an assumption from the literature |
| G9 | Omission effects | after an omitted anticipated laugh, her mouth-control readout falls ≥ 0.1 of range more than after a non-anticipated non-laugh (Seamless or living) | fail: omission keeps its unwriting; its affect claims withdrawn |
| G10 | Exact zero, twins with different deficit histories, both sated | 0 differing bits on 10⁴ histories, on the Mac build and fp64 CPU | any difference shown by both is a bug; no tolerance |
| G11 | Time-shuffled need arm (stage P) | need gains beat the arm by ≥ 0.002 nats per frame | fail: gains frozen at an innate prior; swept as temperament |
| G12 | M1 kernel timing (before stage 2) | p95 ≤ 15 ms per frame; ≤ 1.2 GB resident | fail: M = 1,024 per layer, retrained |
| G13 | Night on the M1 | ≤ 45 min and ≤ 0.5 GB extra after a 3-h day | fail: replay only windows with plateau height above the median |
| G14 | Months without forgetting (stage 4) | BWT of per-person gain ≥ −0.005 nats per event; ACC within 0.01 of joint training | fail: ζ × 4, then halve the night budget; again: freeze captured branches |
| G15 | Nightly clustering in vivo (stage 4 and living) | lure false alarms fall ≥ 50 % after a week of nights | fail: rewiring off; S = 96 |
| G16 | Regions affective | CD1 parts 1, 3 (closed loop), 4, 5 on Seamless; part 2 in living | fail part 1: keep only regions that pass part 3 |
| G17 | Routine trainability (stage 4, plain daily routine) | every online quantity of §7.5 except hurt and sprouting gets ≥ 7 updates a week | fail: the quantity is fixed at its offline value, stated |
| G18 | Context tuft used (stage P) | ablating A worsens face NLL ≥ 0.01 nats per frame or draft agreement ≥ 5 points | fail: bursts become tonic |
| G19 | Development | sprouted branches per cell rise with exposure and plateau below B_max within 6 simulated months | fail: juvenile start is high plasticity only |
| G20 | Joint plateaus | ≥ 2 % of A1/A2 branches need both populations | fail: ω from answered warmth only |
| G21 | After-effect of deficit through experience | report KL of act hazard, sated, "deprived 1 h ago" vs never, in closed loop | a stated size; no pass mark |
| G22 | Matched-time share | report against Feldman's 30 % and > 45 % band | > 45 % for most of a session with a calm partner: lower the mimicry trust gain's prior |

---

## Appendix: scratch checks (/tmp/claude-0/q1/)

| Script | What | Result |
|---|---|---|
| latch.py | bistable bands over κ at h₀ = 1; hold at 1 s, old adaptation vs plateau counter | monostable at 0.30, 0.25; bistable 0.20 → 0.05; hold 0/0/0/0.3 % (old) vs 91/89/86/82 % (counter); plateau 2.0 s |
| latch2.py | gradient at 1 s w.r.t. pulse amplitude | exact σ′ at κ = 0.1: 100 % below 10⁻³; surrogate + carousel + clip: 14 % below, median 0.29, max 1 |
| window.py | potentiation window vs ϑ₊ | table in §1 |
| memory.py | normalised linear memory, sparse key cache, Arbor fresh and with real nightly regrowth | linear AUC 1.00 at 100–8,000; Arbor 0.63–0.68/0.24–0.28 at night 0, 1.00/0.00 by night 3 |
| months.py | daily writes with noisy precursors over 120 days; letting go under omission | table in §2.1; 4–22 days to < 10 % pull, captured weight 0.51–0.82 kept |
| bond.py | satiation by partner and s_ans; 60-day routine with hurt on/off; gate signals | tables in §5.3, §7.5; still face 0.000; replay 0.026; hurt never raises intake |
| twin.py | twins with different deficit histories, both sated; fp64 and fp32 | Q1 0 of 9,600 differ; parent form 9,600 / 9,593 differ |

The bid hazard (0.002 + 0.03 δ per s, braked by hurt) in bond.py is a simulation stand-in for the learned hazard, not a design rule.
