# Critic CK2, round K: ML, training on Seamless, the Mac, months of learning

**Critic CK2.** Written 2026-12-01. I designed nothing and critiqued nothing in this competition before this file.

**Reviews:** Kn1 (the Arbor, dendritic computation), Kx1 (the Leaning Sheet, H4 × H2), Kx3 (Folded Vortices, H3 × H5).

**Procedure:** the sixth decision's replacement procedure (round-A/00-critic-brief.md). For each design, in this order:
1. strongest form;
2. objections, each with at least one concrete repair; FATAL only if no repair keeps the core idea;
3. what it cannot express;
4. novelty: the closest earlier candidate, and what this design adds;
5. for the crosses: does it beat its core parent?
6. cost last, as a note.

No scores are averaged and nothing is ranked by score.

**My angle.** Will it train on Seamless (4,065 h; most pairs about 30 min; the shared webcam/MediaPipe reader)? Do gradients flow through the special operation, and what breaks? Does it run live on an M1 Pro within about 3 GB in real time? Can it learn online and consolidate nightly for months? Are the go/no-go checks well posed, cheap, in absolute units, and run before the main training? Are the pre-§7 fixes kept (exactly three snippets from the first call, fixed generation settings, the shared answer set)?

**Building on CK3.** critic-CK3.md (already written) reviewed Kn1 and Kx3 for mathematics, novelty and principles. I do not repeat its objections; where one of mine touches one of its, I cite it (O-Kn1-1 … O-Kx3-6) and add only the ML consequence or a different repair.

**Binding read:** round-K, round-I, round-H and round-E briefs; pre-s7-fixes.md with its addendum (the shared answer set); problem-internal-state-v2.md (all decisions, the sixth, and the last two sections); brief.md Principles; constraints.md as annotated; round-A/00-critic-brief.md (replacement procedure); candidates.md rounds E–J with every "Shared findings" paragraph; notes/gpu-cost-and-mac-inference-2026.md; notes/meta-2025-seamless-interaction.md; the parents H2, H3, H4, H5 (training, inference and gate sections in full; the rest as needed); critic-CH2.md (H2, H5) in full; the round-H summary for CH1, CH3, CH4 on H2, H3, H4, H5.

**Tags.**
- **[ran]:** I ran it myself in /tmp/claude-0/ck2/ (numpy 2.5.3, scipy 1.18.1; never in the repository): kn1_latch.py, kx1_diff.py, kx1_band2.py.
- **[derived]:** my arithmetic from figures in the design, the GPU cost note or the Seamless note; the inputs are given each time.
- **[mem]:** from memory, not checked here.

---

## 0. Checks and arithmetic (summary)

| # | Design | What | Result | Bears on |
|---|---|---|---|---|
| Y1 | Kn1 | Is the latch (0.3) bistable over the κ annealing schedule (0.3 → 0.05–0.1)? Fixed points of p = σ((d + h₀p)/κ), h₀ = 1 | **Monostable at κ = 0.30 and 0.25** (slope h₀/4κ = 0.83, 1.00). Bistable for d ∈ [−0.53, −0.47] at κ 0.20, [−0.59, −0.41] at 0.15, [−0.68, −0.32] at 0.10, [−0.80, −0.20] at 0.05 [ran] | the early part of training has no latch at all (O-K2-Kn1-1) |
| Y2 | Kn1 | Gradient of the latched output 1 s after a 0.2-s input pulse, w.r.t. the pulse amplitude, over 1,501 amplitudes (A2 clock 15 Hz, τ_a = 2 s, rest drive −0.5) | κ 0.30: never held; max \|g\| 0.10. κ 0.20: never held at 1 s; \|g\| < 10⁻³ on 49 %. **κ 0.10: held on 0.1 % of amplitudes; \|g\| < 10⁻³ on 75 %; max \|g\| 179.** κ 0.05: held on 22 %; \|g\| < 10⁻³ on 60 %; \|g\| > 1 on 16 %, max 19 [ran] | gradients through the latch are zero or spikes; and with A2's own τ_a = 2 s a plateau rarely survives 1 s at κ = 0.1 (O-K2-Kn1-1) |
| Y3 | Kx1 | An implicit diffusion step whose conductances are multiplied by exp(βt̃) each tick, preconditioned by the untensioned (nightly) factor; 42 × 44 grid stand-in, smooth random t̃ | PCG iterations to 10⁻⁶ at stiffness s = τDλ_max = 1 / 10 / 100: factor range ×0.63–1.6: **6 / 7 / 8**; ×0.37–2.7: **8 / 14 / 16**; ×0.14–7.4: **13 / 27 / 36**; ×0.018–55 (β_max · clip, the design's bound): **13 / 37 / 75**. Jacobi: 8–73. Explicit Euler sub-steps at s = 100: 50 untensioned → 57 / 94 / 182 / 187 [ran] | the prefactored solve of H4 no longer applies on the face patch; every stiff tensioned species needs a solve every sub-step (O-K2-Kx1-1) |
| Y4 | Kx1 | The live band Λ_t uses Prop. G's first-order form on the untensioned modes. Compare with the exact rightmost eigenvalue of the linearised two-species operator with tension-gated conductance (30 × 32 grid; J = [[0.5, −1], [1, −1.2]]; D_h/D_a = 12.4) | Untensioned control: identical (λ_max +0.0313 both). Tensioned, 4 settings × 3 random smooth fields: **first-order λ_max is low in 12 of 12** (e.g. +0.0164 vs +0.0582 at ×1.6; +0.0996 vs +0.1843 at \|βt̃\| ≤ 1), and **reads the band closed or nearly closed where it is open in 3 of 12** (−0.0110 vs +0.2475; −0.0013 vs +0.2222; +0.0035 vs +0.0878) [ran, kx1_band2.py] | Λ_t, Λ^alone and Δ_j feed the hazard and the draft score (O-K2-Kx1-2) |
| A1 | Kn1 | Pre-aged starts as written: "each window starts from F, F^L, g and θ obtained by replaying that person's earlier sessions" | 2.38 sessions per participant (5,098 × 2 / 4,284), 48 min each (4,065 h / 5,098): a window replays on average ≈ 33 min ≈ 16.5 windows forward-only, against a training cost of ×4 per window. **Stage 2 ≈ ×5 as written; ≈ +25 % if cached per participant and session per epoch** [derived] | CH2's Y1 again (O-K2-Kn1-4) |
| A2 | Kn1 | Nightly structural rewiring: "regrow onto axons whose day activity correlated with those plateaus" | A branch × axon co-activation accumulator is 2,048 × 24 × 4,400 = 2.2·10⁸ entries per layer, **8.7·10⁸ for four layers: 1.7 GB in fp16, 3.5 GB in fp32** [derived] | night memory on the Mac (O-K2-Kn1-5) |
| A3 | Kn1 | What a 2-min BPTT window (1,800 frames at 15 Hz) can teach each layer | A3: ≈ 40 turn ticks, ≤ 0.1 writes per cell per window. **A4: 4 block ticks against τ_e = 10 blocks (5 min) and τ_a = 20 blocks (10 min)**: its traces never fill inside a window [derived] | the slow layers get no write-then-read gradient (O-K2-Kn1-2) |
| A4 | Kx3 | Gradient horizon from a fold to its return | ≤ 8-s windows, pile state stop-gradient after 2 windows: **≤ 16 s**. Pile hold times: 12.9 s (a = 0.2) to 1.86 h (a = 0.5) and years [derived from Kx3 §0.8, §0.10] | what to fold is learned only from returns within 16 s (O-K2-Kx3-2) |
| A5 | Kx3 | Pre-aged 6-week lives at 25 H100-h | Per participant ≈ 30 interactions × 3.8 min ≈ 1.9 h ≈ 1.7·10⁵ frames × 1.46 GFLOP: 1.1·10¹⁸ FLOP per epoch, **12–30 H100-h** at 25–10 TFLOP/s, matching the designer **only if** the 6 weeks are gap-advanced over the participant's own ≈ 2 h. Integrated in real time (3 h/day), **≈ 790 H100-h** [derived] | cheap, but the aged piles then hold ≈ 2 h of folding, not 6 weeks (O-K2-Kx3-4) |
| A6 | Kx3 | M1 frame without a fused kernel | 4.06·10⁶ pair terms × 3 evaluations × ~25 elementwise passes × 12 B ≈ **3.7 GB per frame, ≈ 90 GB/s at 25 Hz** (≈ 45 % of the M1 Pro's 200 GB/s) before dispatch overhead [derived] | the 6–14 ms estimate holds only fused; no gate checks it before training (O-K2-Kx3-5) |

---

## 1. Findings that bear on all three (stated once)

**Z1. Seamless has no randomised variation, so "identified answers" in training need the act residual.**
- All three identify answers live from her logged jitter. On Seamless there is none.
- **Kn1** attributes by "onset-timing residuals of his causal ARX innovation". That residualises his stream, not her act. **Kx1** says "else by K_j", fitted by regression on her acts.
- Her acts are partly caused by his earlier signals. So a regression on her raw acts reads his influence on her as hers on him: CH2 found +0.42/+0.25/+0.09 with a true effect of zero (H5), and Kx3's own k7 gives 0.15/0.11/0.08.
- In Kn1 this feeds the instructive channels (his "cold answer" writes), hurt, ρ and Γ_answer. In Kx1 it feeds the bids head p̂_j, the cold-answer class, availability u_j and the support targets y⁺.
- **Kx3 already has the repair** (R15): regress his innovations on her act residual z_a = act − p(act), with p from the model's own hazard.
- *Repair for Kn1 and Kx1:* two passes. Train the hazard first; compute z_a on all of Seamless; then derive the event channels and answer sets from z_a. Cost ≈ one forward pass.

**Z2. Bitwise exact zero on the Mac's GPU needs deterministic kernels and a same-shape twin.**
- All three claim bitwise equality between a sated life and a need-free twin, and all three test it on the Mac build (Kn1 O6, Kx1 K3, Kx3 G3).
- A GPU reduction that uses atomics (scatter-add, the usual way to build an edge-sum Laplacian or a segment sum) has no fixed summation order. Two identical runs can then differ in the last bit, and the test fails for a reason that is not a leak [mem: atomic float adds on CUDA and Metal are order-dependent].
- A twin with the need **removed** (Kx3: one disc fewer; Kn1: the need module removed) changes tensor shapes, and with them the tiling and order of any reduction that spans the removed part.
- *Repair:*
  1. deterministic kernels on the Mac build (CSR gathers, fixed-order segment sums; no atomics in any path the test covers);
  2. define the twin as the same shapes with the need's slots zero-filled and its gates fixed at 0;
  3. run the bitwise test on the Mac build **and** on an fp64 CPU reference, and count a difference only when both show it.

**Z3. Need-dependent maps learned on 30-minute sessions can learn session time (CH2's Y2).**
- Kx1 has the control (K13, the time-shuffled-store arm). **Kn1 and Kx3 do not.**
- Kn1 fits its gate gains on the act hazard from in-session pool trajectories (O8 checks identifiability, not this confound). Kx3's need sources, need sites, need dyes and L_int all learn from in-session counters.
- *Repair:* session time and turn count as need-free inputs, and CH2's time-shuffled arm in Kn1's stage P and Kx3's Gf1, with CH2's rule (freeze at an innate prior if the need maps beat the arm by < 0.002 nats per frame).

**Z4. The pre-§7 fixes and the shared answer set, line by line.**

| | Kn1 | Kx1 | Kx3 |
|---|---|---|---|
| Exactly three snippets from the first call | no: "before three writes exist, the count depends on life age" (CK3 O-Kn1-6) | **no:** "fewer only in her first minutes, as a function of store size alone" (§7.4) | no: "once a life has three spans" (CK3 O-Kx3-5) |
| Fixed generation settings | K = 4, T 1.0, top_p 1.0, max_tokens 200, thinking off; drafts cut at max_tokens discarded (all kept if all cut) | K = 4, T 1.0, top_p 1.0, max_tokens 200, no thinking; cut drafts trimmed; only self-ended drafts compete if any exist | K = 4, T 1.0, top_p 1.0, max_tokens 200, no thinking; cut drafts trimmed |
| Fixed prompt note | none | none | none |
| Shared answer set (any channel, after the 1.5-s same-channel echo window, ≤ 30 s, cross-channel ≤ 1.5 s counts) | stated; bent by ρ̃ (CK3 O-Kn1-2); Seamless attribution confounded (Z1) | stated; kernel lags from 0 s (R34); Seamless attribution confounded (Z1) | stated, with act residuals; s_ans in [0.1, 1] with 0 an ablation |

- The draft-discard rules are state-independent text rules and keep the influence bound at log 4.
- *Repair for the snippet count, all three:* the fixed pool of Seamless transcript spans (Kx2's, from In3), retrieved by the same key until the life has three of its own.

---

## 2. Kn1: the Arbor

### 2.1 Strongest form

CK3 gave the affective strongest form. Here is the ML one.

**If it works, the Arbor is a sequence layer whose memory is written by events, not by time, and whose writes reach back.**
- An instructive event writes the seconds **before** it into one branch, once, with a bounded target-setting rule. No cache of past frames is kept: the per-axon eligibility trace is O(N).
- The read is a k-of-n latch. Recognising a written precursor set **is** an expectation that holds for τ_a, multiplies the next event's effect and can be unwritten by its opposite.
- **Cost is flat in elapsed time.** It is the only design in this round whose live cost and memory do not grow with what has happened and do not need a learned recurrence to carry a precursor across seconds.
- **It is the cheapest of my three on the Mac:** per frame only A1 and A2 tick, 4.7M synapses. Reading W, F, F^L and π is ≈ 38 MB per frame, ≈ 0.6 GB/s at 15 Hz against 200 GB/s [derived]. So 2–4 ms per frame is launch-bound, not bandwidth-bound, and 5–12 ms for the whole core is plausible.
- **"The model that runs is the model that was trained"** (§0.5): no hard step at inference that training never saw. Kx3 cannot say that.
- **Learning by living is local.** One write touches one branch's 48 synapses, bounded, so months of living interfere only by allocation. Consolidation is capture by replay, not gradient. That is the most continual-learning-friendly form in this round: the slow weights W can stay frozen for a year (the default).

**Gap I fill.** Pretrain it as a meta-learned one-shot memory: the slow weights learn what to make instructive (V) and how to read writes (W, θ, g). The writes themselves at deployment need no gradient at all. That makes Kn1 a candidate for **learning by living without backprop on the Mac**, which none of the gradient-adapter designs is.

### 2.2 Objections, each with a repair

**O-K2-Kn1-1. The latch does not exist during the first part of training, and through it gradients are zero or spikes.**
- Bistability needs h₀/(4κ) > 1, so κ < 0.25 at h₀ = 1. **Kn1 anneals κ from 0.3** (§0.5), so early training has monostable branches: no hold, no hysteresis [ran Y1].
- Once bistable, ∂p/∂(input) is ≈ 0 while a plateau is held or never ignited, and large at the ignition edge [ran Y2]: at κ = 0.1, 75 % of pulse amplitudes give \|g\| < 10⁻³ and the maximum is 179. Credit for "which precursor lit the branch" passes only through the ignition tick.
- With A2's τ_a = 2 s and rest drive in the bistable band, a 0.2-s pulse holds 1 s later in only 0.1 % of amplitudes at κ = 0.1 (22 % at 0.05) [ran Y2]: adaptation erodes the hold faster than the window the anticipation claims need.
- So the trained model's latching is decided late in training, and O1's "nonzero gradient" can pass while the latch carries almost no gradient.
- *Repair:*
  1. Anneal h₀/(4κ) rather than κ: keep slope ≥ 1.2 throughout (κ ≤ 0.2 at h₀ = 1, or h₀ scaled with κ), so the latch is bistable from the first step and only its sharpness changes.
  2. Pass the gradient through the latch with a straight-through or a surrogate derivative at the ignition edge (the standard spiking-network surrogate [mem: Neftci, Mostafa and Zenke 2019]), clipped per branch, instead of σ′ of a sharp sigmoid.
  3. Make O1 absolute and specific: report the fraction of A2 branches whose plateau outlives the input by ≥ 1 s, and the fraction of gradient mass that reaches inputs more than 1 s before ignition. **Rule:** if the second is < 5 %, the retroactive window is not being learned by gradient; fall back to writes as data (repair to O-K2-Kn1-2) and say so.

**O-K2-Kn1-2. The slow layers cannot learn "how to read my own writes" inside 2-minute windows.**
- Gradients pass through the writes (0.9) only when the write and its later read fall in one BPTT window [derived A3].
- A2 (≤ 1 write per cell per 5 min) gets some. A3 gets ≤ 0.1 writes per cell per window. **A4's traces (τ_e = 5 min, τ_a = 10 min) never fill in a 2-min window of 4 ticks.**
- Kn1 lists A4 as open ("whether Seamless's short sessions can train A4's minute-scale writes"). It also applies to A3.
- *Repair:* train A3 and A4 first-order, with writes as data. Run whole sessions (median 30 min) forward with writes on, store the write events, and backpropagate only through reads, within truncated chunks that carry F with a stop-gradient. The instructive weights V of A3/A4 then learn from the prequential Γ loss (which needs no gradient through writes), and W learns to read whatever writes occur. Add an accelerated-clock arm (H4's device: τ divided by 8–32 on chained sessions) for A4.
- **Rule** (add to stage P): A4 must improve prequential NLL of his next instructive events by ≥ 0.005 nats per event against A4 removed; else A4 becomes a slow context input with no writes, stated.

**O-K2-Kn1-3. Training-time wiring is not living-time wiring.**
- The k-of-n advantage over a linear memory rests on nightly clustering (k3; CK3 found that column an oracle).
- π is not trained by gradient, and stage 2 does not say that the pre-aged sessions are rewired between them, so in effect one wiring serves 4,284 people. Living then rewires: a slot's W was trained for the axon it listened to, and keeps that weight when regrown onto another axon.
- *Repair:*
  1. a regrown synapse starts at W = 0 and gets its weight only from F (the write), so the trained W never meets an axon it was not trained on;
  2. or factor W into a branch gain × an axon-type gain (her motor, his read, words, prosody), so a rewired synapse inherits the right type's gain;
  3. run the night procedure inside stage 4's living simulation on improvised repeat pairs, and report O11 there before deployment.

**O-K2-Kn1-4. Pre-aged starts as written cost ≈ ×5 stage 2 [derived A1].** CH2's Y1 for round H.
- *Repair:* cache one aged state (F^L, g, θ, and the last F) per participant and per session order per epoch, forward-only: ≈ +25 %.

**O-K2-Kn1-5. The night's rewiring needs a 1.7–3.5 GB accumulator [derived A2].**
- That is the whole Mac budget for the state, at night, beside replay.
- *Repair:* candidates only from the write log. At each write store the top 32 axons of ē (the precursors that were there); at night, a branch regrows only onto its stored candidates: 49,152 × 32 per layer ≈ 6.3M entries for all four layers. The clustering claim is about precursors of writes, so nothing is lost.

**O-K2-Kn1-6. Seamless answer attribution is confounded (Z1).**
- In Kn1 it matters more than elsewhere, because "his cold answer to an act of hers" is an **instructive channel**: a misattributed reactive face of his writes the seconds before it into her branches as if he had answered her.
- *Repair:* Z1's act residual from Kn1's own competing-risk hazard.

**O-K2-Kn1-7. The central claim (writes help) is checked after the main run.**
- Stage P runs O1, O2a, O3a and O6 (≈ $11). O2b ("writes on vs F ≡ 0 on held-out people") and O10 (context tuft used) are not in it. O9 (M1 timing) is "measured", with no stage.
- On a 1 % slice an epoch costs ≈ 0.05 A100-h [derived from §10], so these checks cost almost nothing.
- *Repair:*
  1. Move O2b and O10 into stage P on the 1 % slice.
  2. Add one baseline there: a matched-size SSM or GRU on the same losses. **Rule:** if the Arbor without writes is worse than it by > 0.01 nats per frame, the knowing stream is under-powered (it has no cross-cell recurrence: only traces, latches and writes), and Kn1 adds a small need-free recurrent core under the tonic path.
  3. Run O9's kernel half on the M1 before stage 2: MPS gather over 4.7M int16-indexed synapses per frame plus the latch, at batch 1, under a looping stack load. **Rule:** p95 ≤ 15 ms → go; else M = 1024.

**O-K2-Kn1-8 (minor). Precision of fast weights.**
- F is kept in bf16 (§10). With F_max = 1, bf16 spacing near 0.9 is ≈ 0.004, so small depressions from (0.9) and from disconfirmation (0.10) round away.
- *Repair:* F in fp32 in the kernel (147 KB per 32-cell block: fits an H100's 228 KB of shared memory, not an A100's 164 KB with F^L beside it, so 16-cell blocks on A100), or stochastic rounding.

**O-K2-Kn1-9 (minor). Deletion is only approximately re-derivable.** Capture into F^L depended on nightly reactivation, which depended on the episode being deleted. Replaying the write log without it does not reproduce the other captures exactly.
- *Repair:* nightly snapshots of F^L and π for a fixed window (as Kx1 and Kx3 keep), and re-derive from the snapshot before the episode.

### 2.3 What it cannot express (my angle)

Beyond CK3's list:
- **anything learned by gradient at deployment**: by default W is frozen for a year; living changes only writes, captures, wiring and intrinsic excitability. A new kind of regularity that no instructive channel marks is never learned;
- **instructive events it was not born with**: the 16 channels are innate; V learns which cells each channel instructs, not new channels;
- **minute-scale learned binding from Seamless** (A4): until living sets it (O-K2-Kn1-2);
- **a smooth sense of time since an event**: only trace decay and latch adaptation carry it.

### 2.4 Novelty

**Closest earlier candidates:** A4 and D3 (fast weights as learning by living), H5 (bistable units with hold), A8 (associative memory).

**Closest ML prior work:** three-factor rules with eligibility traces (e-prop) [mem]; differentiable plasticity (Miconi 2018) [mem]; active dendrites with multiplicative context (Iyer et al. 2022) [mem]; fast-weight programmers and DeltaNet [mem]. None of these writes a **target** retroactively on an event and reads it back through a self-holding k-of-n unit.

**What it adds:**
- a meta-learned, event-triggered, **retroactive** one-shot write with an O(N) buffer;
- a reader that is also the expectation and the site of unwriting.

**Useful on its own?** Yes, as an ML layer, testable without affect: a synthetic "precursor set → event recurrence" task, against a KV cache, DeltaNet and a sparse key cache with matched floats, reported as accuracy per stored float and per write. I would add that test to stage P.

### 2.5 Cost (note)

**Designer:** about 60–70 A100-h, $110–125 per run; $330–375 with ×3 contingency; $450–700 without the fused kernel; programme $1.4–2.8k; M1 0.6–1.0 GB, 5–12 ms per frame.

**My revision:**
- pre-aging cached: +25 % on stage 2;
- A3/A4 first-order passes: about +10 %;
- the stage-P baselines: < $20.
- **One run ≈ $140–170 fused ($420–500 with ×3); $550–900 without the kernel. Programme ≈ $1.6–3.2k.**
- The engineering risk is the custom gather-latch-write kernel with F in shared memory. Plan weeks for it, not dollars.

**M1:**
- the day as the designer says (0.6–1.0 GB, 5–12 ms per frame), to be measured before stage 2 (O-K2-Kn1-7);
- **the night needs the candidate-list rewiring** (O-K2-Kn1-5) to stay under ≈ 1.5 GB;
- **runs on the M1: yes, with the most headroom of my three at inference.**

---

## 3. Kx1: the Leaning Sheet (H4 × H2)

### 3.1 Strongest form

**If it works, her face is a physical medium whose held tension decides which feelings can form there, and part of that tension exists only because he is there.**
- Composure is not a mask over a feeling. It changes the face's own growth rates: a still face held from inside closes the face's band, so nothing can form there.
- A seam of held tension contains a feeling where it landed (it repairs CH3's narrow localized window).
- Leaning stress makes **"with him I can feel what I cannot alone"** a computed quantity. By Prop. L her band without him, Λ^alone, can be computed **while he is still present**: the hidden regulator becomes readable before the separation.

**As an ML object.** It is a graph reaction–diffusion layer (H4) whose edge weights are gated by a stress field from an implicit equilibrium layer (H2). The coupling is chosen so that it is silent at rest by construction (Prop. S: a uniform field has no gradient to gate).
- **The face output is physical**: an innate linear map from skin positions to FLAME, so every expression she shows is one her skin could make under her held tension.
- **The checks are among the best placed in the round:** K0 (model-free footprint, ≈ $5), K11 (M1 timing before stage 1, with a three-step fallback ladder), K12 (implicit gradients against finite differences), K7 (does tension gating earn ≥ 0.005 nats per frame against β ≡ 0) and K13 (the time-shuffled need arm) all run before the main run, in absolute units.
- **CH2's round-H repairs to H2 all landed:** one rate of 10 Hz in training and live, cached pre-aging, subsampled nights, ES offline, masked PCG stragglers, ε_train, split-half Γ.

**Gap I fill.** The ~100 β_c are the only parameters that couple the two parents, and they sit behind a near-bifurcation medium and an implicit solve. They can be fitted by a zeroth-order estimator (antithetic perturbations over a batch) as well as by backprop; with ~100 parameters that is cheap and immune to the gradient spikes near onset. I would run both and keep whichever passes K7 more robustly.

### 3.2 Objections, each with a repair

**O-K2-Kx1-1. Tension-gated conductance makes H4's prefactored diffusion solve stale on the face patch, every tick.**
- H4 runs stiff species implicitly with a pre-factored sparse Cholesky, refactored on growth; long-range species in the lowest K_e eigenmodes. Kx1 keeps "factors, Φ_g and deflation bases refreshed exactly" **nightly** (§5.2 item 4). But in Kx1 the face patch's conductances change every tick with t̃, per species (β_c differs by species). Neither the factor nor the modal basis is the operator that runs.
- **What a re-solve costs** [ran Y3]: with the nightly factor as preconditioner, PCG needs 6–8 iterations at conductance factors within ×0.6–1.6, 8–16 within ×0.4–2.7, **13–36 within ×0.14–7.4, and 13–75 at the design's own bound ×0.018–55** (β_max = 2, t̃ clipped at ±2). Jacobi needs 8–73. Explicit stepping needs 1.1–3.7× the untensioned sub-steps.
- **Why it matters on the M1.** Each PCG iteration is ~5 dispatches (matvec, two dot products, updates, preconditioner). Twenty stiff tensioned species-solves per S sub-step × 4 sub-steps × 15 iterations is ≈ 6,000 dispatches per tick. At 5–20 µs each [mem; the cost note found no measured MPS dispatch figure] that is 30–120 ms per 100-ms tick, on top of the 15–40 ms estimated. Triangular solves for the factor preconditioner are also slow on GPUs [mem].
- **In training**, the adjoint needs the same solves, memory-bound, outside the "25 % of bf16 peak" the chemistry line assumes.
- **Not fatal. Repairs, in order of preference:**
  1. **Gate only the non-stiff species.** Prop. G changes the local activator/inhibitor ratio by exp((β_h − β_a)t̃), so tension on the activator alone (β_h = 0) spans the same ratio change. Keep the stiff inhibitors on the nightly factor (or modes), and run the tension-gated activators explicitly. Bound the activator factor to [e⁻⁴, e¹]: lowering conductance is free for explicit stepping, and raising it costs ≤ 2.7× sub-steps. Prop. S holds unchanged (a uniform field still has zero edge differences). **Check before stage 1:** re-run disp.py, orient2.py and pin.py with activator-only gating; seams that need both species low are carried by fate boundaries (permanent, in the nightly factor), which Kx1 already calls the natural carrier of strong seams.
  2. If both species must be gated: **one batched block-PCG for all species**, with a **fixed** iteration count (e.g. 8, preconditioned by the nightly factor's modal part) in training and live alike, so the truncated solve is part of the model, and cap \|βt̃\| ≤ 1 (×2.7), where 8–16 iterations suffice [ran Y3].
  3. Add the measured re-solve to K11's synthetic-load tick. **Rule:** the same p95 ≤ 60 ms; if it fails, repair 1 becomes mandatory before the existing fallbacks.

**O-K2-Kx1-2. The live band is first order, and the first order is far off where tension is local.**
- Λ_t, Λ^alone and Δ_j are computed "from the mode-projected Jacobian ... and the tension-corrected μ_k^c (Prop. G's first-order form)" on the untensioned grown-sheet modes. They feed the break-through hazard and the draft score (§0.5, §7.4).
- [ran Y4] On a grid stand-in with smooth random tension, the first-order rightmost growth rate agrees with the exact operator at zero tension. Under tension it is too low in every one of 12 cases (by 35–100 %), and in 3 of 12 it reads the band as closed (or as 7 marginal modes) where the exact operator has a clearly open band (λ_max +0.09 to +0.25).
- The reason is structural, not numerical: tension is local, and local tension makes **localised** unstable modes that the untensioned global modes average away. Local tension is exactly the case Kx1 cares about: composure on the lips, a seam, a held hurt at a bid site.
- For training this is a consistent feature (the same approximation in both), so the model will learn to use it. But the **claims** (a closed face band, Λ^alone < 0, the sign of Δ_j) are about the true operator. K16 checks Prop. L's mechanics with slack, not this.
- *Repair:*
  1. compute the rightmost few eigenvalues of the actual tensioned operator once a second by shift-and-invert Arnoldi, warm-started from the last second's vectors (a few dozen sparse solves on ≈ 2,432 × C unknowns on the second core);
  2. or keep the first-order band as the feature and add a K16(ii): first-order vs exact λ_max on 200 trained states. **Rule:** sign agreement ≥ 95 % and error < 10 % of the band's spread across states, else the exact Arnoldi band replaces it in the hazard and draft score.

**O-K2-Kx1-3. No check that the skin can make the faces it is trained to predict.**
- The face output is now Π_FLAME(X^nf + δX^need − X^tmpl): a fixed projection of a membrane's equilibrium, driven by ≈ 1,200 muscle cables along innate masks. H4's learned face readout is removed (§8.4).
- So every face target in Seamless (FLAME expression from the shared reader) must be **reachable** by her skin. Jaw rotation, eyelid closure, lip roll and asymmetric expressions are not obviously spanned by planar cable contractions on a FLAME mesh. If they are not, the next-frame face loss has an irreducible floor that no learning removes, and K7 and K5 are measured against it.
- *Repair, before stage 1 (CPU-hours):* **K-reach.** On 10k frames of the shared reader's FLAME fits, solve the static inverse problem min over a ∈ [0, A_max] of ‖Π_FLAME(X(a)) − target‖ on the form-found skin. **Rule:** if the skin explains < 90 % of the non-mouth expression variance (or < 80 % with the mouth), add the minimum learned residual readout §0.7's ablation already allows, or add jaw and eyelid as rigid innate joints before training.

**O-K2-Kx1-4. Seamless answer attribution is confounded (Z1).**
- In Kx1 it reaches the support targets y⁺ (his predicted answers Δ̂ from Γ_j) and so the leaning stress itself, plus p̂_j, u_j and the cold class.
- *Repair:* Z1's act residual from Kx1's own hazard (§2.3).

**O-K2-Kx1-5. The headline mechanism (leaning) has no check before living.**
- K9 is "live: first month". On Seamless, leaning absorption and per-person stiffness are "exercised only on recurring pairs (156 dyads); their constants swept, not fitted". So the cross's central addition over H4 is first tested on the operator.
- *Repair, after stage 1:* **K9-pre on Seamless natural experiments** (CH2's device for H2's counter-drive): at partner gaze-away > 3 s and at session ends, does her non-mouth spread change (K0's outcome) correlate with the model's Λ − Λ^alone just before? **Rule:** Spearman ≥ 0.1 over ≥ 300 events with the person-cluster CI excluding 0 → leaning stays on by default; else `lean = off` until K9 passes live.

**O-K2-Kx1-6. 10 Hz loses the fast face.**
- One design rate of 10 Hz (CH2's repair) resolves his and her face at 100 ms, with a fixed 30-Hz interpolation for rendering. Blinks (≈ 100–150 ms), fast smiles and the sub-second onset structure that the event-locked loss weights lie partly below it.
- Kx1 lists "fine timing below 25 ms" as inexpressible; at the face output the limit is 100 ms.
- *Repair:* keep 10 Hz for the mechanics, and let S's 4 chemical sub-steps (25 ms) drive a fast reflex face channel (blink, startle, onset) through the innate projection without a new equilibrium solve. Or state the limit.

**O-K2-Kx1-7 (minor). Exactly three snippets from the first call** (Z4). Repair as Z4.

### 3.3 What it cannot express (my angle)

Beyond Kx1's §13.1:
- **a face the skin cannot reach** (O-K2-Kx1-3) until K-reach passes;
- **anything faster than 100 ms at the face**, without the repair to O-K2-Kx1-6;
- **learned leaning from data**: until living, the leaning constants are a sweep (O-K2-Kx1-5);
- **a learned mechanics**: about 40k numbers set the frame; Seamless teaches the 1.1M drive maps and ≈ 100 β, not the frame (CH2's point on H2, still true).

### 3.4 Novelty

**Closest earlier candidates:**
- Gx2 (E2 × E4: held stress as tuning pegs; how much of him rings depends on how she holds herself) is the nearest: held stress tunes which modes respond.
- Ix2 (Gn3 × H4: the reading budget over her face sheet's modes).
- The parents H4 and H2.

**Prior work:** mechanochemical pattern formation, in which tissue tension and Turing chemistry shape each other (Murray and Oster's mechanochemical models; Howard, Grill and Bois 2011) [mem]; anisotropic graph diffusion (GRAND-type layers; Perona–Malik) [mem].

**What is new:**
- **the exact own/leaning split** (H2's) controlling the chemistry's band, so the band without him is computable while he is present (Prop. L);
- conductance gating that is **exactly silent at rest** (Prop. S);
- seams as containment.

The mechanochemical coupling itself is borrowed from biology; the leaning-controlled band is new.

### 3.5 Does Kx1 beat its core parent H4?

**Expressively, yes.** It answers CH3's narrow localized window (seams), CH1's hurt-only-at-the-motor-site, diffusive-only contact, no repair dose and no maturation floor, and CH3's block mask. It adds composure and leaning, which H4 cannot express.

**As a trainable, runnable model, not yet.** It moves H4 from 5–12 ms per 40-ms frame at 25 Hz to 15–40 ms per 100-ms tick at 10 Hz, before my re-solve finding (O-K2-Kx1-1). It adds an implicit solver with its own gradient risks, and makes the face output a physical inverse problem (O-K2-Kx1-3).

**My verdict: it beats H4 if K7 and K-reach pass.** If K7 fails, Kx1's own fallback (j1) is H4 with a stiffness-only skin at higher cost, which does not beat H4.

### 3.6 Cost (note)

**Designer:** one run ≈ 75–195 H100-h, $220–780 (planning $350–1,200); programme $1.0–3.8k; M1 15–40 ms per 100-ms tick, ≤ 0.7 GB by day, 1.5–2.5 GB at night.

**My revision:**
- with repair 1 to O-K2-Kx1-1 (activator-only gating, explicit), the chemistry line changes little (≤ 2.7× sub-steps on the gated species only);
- without it, add the memory-bound re-solves and their adjoints: plausibly **+1–3× the chemistry line** (the count of stiff gated species is not stated, so this is a range, not a figure);
- K-reach and K9-pre: < $20.
- **One run ≈ $300–1,100 with repair 1; $450–1,600 without it. Programme ≈ $1.2–4.5k.**

**M1:**
- 15–40 ms per tick holds only with repair 1, or with the batched fixed-iteration solve;
- otherwise the dispatch count alone can exceed the budget;
- K11 decides before stage 1, which is the right place;
- **runs on the M1: yes at 10 Hz, with repair 1.**

---

## 4. Kx3: Folded Vortices (H3 × H5)

### 4.1 Strongest form

CK3 gave the strongest form (a conserved store, size-blind count, reverse order, drag-free holding, meeting on return). The ML form:

**If it works, Kx3 is a memory with a guaranteed lifetime and a guaranteed order, attached to a fast flow that forgets in seconds.**
- A one-second structure can be held for weeks at zero drift and zero compute. A folded item costs ≈ 60 numbers and no per-frame arithmetic, so long-term memory is **free at inference**: the frame cost is the flow (1.46 GFLOP) plus < 0.01 GFLOP for folds.
- **Pile state is tiny** (≈ 1.2 MB per field), so months of living do not grow the Mac footprint beyond the pile capacities.
- The ledger audit (fp64, nightly) is a built-in **health monitor for a learned dynamical system** that no other design has: drift is detectable as a number.

**It is also the cross that repaired its parents' ML objections best:**
- the wall fold removes the 10-ms step CH3 found H3 needed (0 clamps at 40 ms), which brings H3's cost back down;
- CH2's H5 instrument, logging, fp32 underflow and saddle-node discontinuity are all repaired (act residual, Philox, log-odds with expm1, blended rates);
- G-syn and G0f put the order claims before the main run.

### 4.2 Objections, each with a repair

**O-K2-Kx3-1. The soft covering gate teaches the release maps from releases that cannot happen at run time.**
CK3 found the soft form releases 18–29 % of a covered item before its coverer is half open (O-Kx3-2) and proposed sharpening the gate. The gradient side:
- In the soft form, ∂(release)/∂F^rel_g for a covered g is scaled by (1 − Λ^soft q_f), so g's release MLP g′_θ receives gradient as if it could leak.
- Under the hard gate the true derivative is exactly 0 while f is folded. So g′_θ is biased toward loads that would release covered items early, which at run time do nothing until the gate opens, and then release in a burst.
- *Repair (different from CK3's, and exact):* in the soft phase use a **hard mask on the coverer's soft occupancy**, G_g = Π_f (1 − 𝟙[q_f > ε]) with ε = 10⁻³.
  - Covered items then release exactly nothing in training too, so order is exact in every phase.
  - Every item still gets the full gradient for its own release load whenever it is uncovered, which is the only time that load matters.
  - What is lost is a gradient from "g's later release" back to "f's release", which the hard gate never had either.
- *Rule:* report out-of-order mass per covered pair (CK3's metric); it must be 0 by construction.

**O-K2-Kx3-2. What to fold is trained only from returns within ≈ 16 s [derived A4].**
- L_rel ("what returns predicts her expression over the next 5 s") is the gradient that teaches the fold load g_θ. It reaches a fold only if fold and return fall within one 8-s window, or within two with the carried pile state.
- Fold-to-return gaps in the design run from 12.9 s (a fast pile at a = 0.2) to hours and years. So for every pile except the fastest, the fold MLP learns from no signal about whether the held item was worth holding. Gap-skipping carries pile state across interactions with a stop-gradient, so it trains carry-over, not the fold decision (CH2's O7 on H5, here for folds).
- *Repair:* **credit at return by likelihood ratio.**
  - Store in each item the fold-time inputs of g_θ (dwell, key overlap, strain, distance, tempo: ≈ 12 numbers).
  - When the item returns, its L_rel gain over a no-return baseline is a reward for ∇log P(fold) at the stored inputs: a score-function gradient across any gap, unbiased for hard folds.
  - Variance is reduced with the soft path's baseline. Cost: ≈ 12 numbers per item plus one MLP backward per return.
- *Check:* extend G-syn with nesting gaps of 30 s, 5 min and 1 h (beyond the BPTT horizon). **Rule:** FOLD with the return credit must reach ≥ 95 % exact order at 5-min gaps; without it, report the gap at which fold decisions stop being learned.

**O-K2-Kx3-3. Need maps can learn session time (Z3).** Kx3 has no time-shuffled arm.
- *Repair:* Z3, inside Gf1.

**O-K2-Kx3-4. Pile depth in training is shallow, and depth is the readout's integer.**
- Pre-aged lives at the stated 25 H100-h are consistent only with gap-advancing a participant's own ≈ 2 h of data [derived A5]. Since folded items do not decay, the aged piles hold ≈ 2 h of folds, not 6 weeks'.
- Live piles after months approach capacity (12; 32 in Kelvin piles). Kx3 reads depth as an integer and states regimes on it ("the last straw: a column at the depth at which the learned readouts tip").
- Readouts trained on shallow piles **extrapolate** on live depths. G5 checks norm ratios of reads, which standardisation can fix for continuous reads but not for an integer whose meaning is its value.
- *Repair:*
  1. report the pile-depth histogram on Seamless windows (with pre-aging) and in a 90-day simulated life;
  2. feed the readouts min(n, n_train,99%) plus a separate "beyond training depth" bit;
  3. train the pile reader on G-syn's synthetic deep piles as an auxiliary task, so depths to capacity are seen.
  - **Rule:** if the 90-day 95th-percentile depth exceeds the training 99th percentile in > 20 % of columns, the auxiliary is mandatory.

**O-K2-Kx3-5. The M1 timing depends on a fused kernel, and no gate checks it before training.**
- 6–14 ms per 40-ms frame is plausible fused. Unfused (MLX elementwise ops), the pair terms move ≈ 3.7 GB per frame, ≈ 90 GB/s at 25 Hz, before dispatch overhead [derived A6]: the frame budget is gone.
- §8 lists it as "must be measured"; §10.1 has no M1 gate.
- *Repair:* **G-M1 before stage 2.** A Metal kernel for the mirrored pair law with 4 fast sub-steps, under a looping stack load. **Rule:** p95 ≤ 25 ms per 40-ms frame → go; else N = 192 slots (0.56× pairs); else 20-Hz frames trained at 20 Hz. The same kernel on CUDA settles the training throughput (25 vs 10 TFLOP/s achieved), which moves the run cost by 2.5×.

**O-K2-Kx3-6. Straight-through on 70 % hard training through a chaotic flow.**
- In the sampled-hard phase a fold removes a vortex outright and the backward uses the soft fractional transfer's derivative. A vortex present or absent changes every other trajectory, and the flow has positive FTLE by design (H3's penalty bounds it, not removes it). The straight-through gradient is the derivative of a different forward.
- Gf2 measures the soft–hard gap in loss (≤ 0.01 nats per frame), not in gradient.
- *Repair:* add to Gf2 a **gradient-agreement check**: on 200 windows, the cosine between the straight-through gradient of the fold and release MLPs and a score-function estimate (many hard samples). **Rule:** cosine < 0.5 → use the score-function estimator with the soft path as control variate for those 0.4M parameters (cheap: they are few, and folds are sparse); keep pathwise gradients for the flow.

**O-K2-Kx3-7 (minor). Exactly three snippets from the first call** (Z4). Repair as Z4.

### 4.3 What it cannot express (my angle)

Beyond CK3's list and Kx3's §10.3:
- **a learned reason to hold something for hours**, until return-credit is added (O-K2-Kx3-2): long holds come from barrier priors, not from learning;
- **a depth of grievance beyond what training saw** (O-K2-Kx3-4), until the auxiliary;
- **anything between frames**: at 25 Hz the flow resolves 40 ms, the best of my three.

### 4.4 Novelty

**Closest earlier candidates:** the parents H3 and H5; Fn1 and Fn4 before them; C7/Fx2 (event stacks).

**Prior work:** neural stacks and stack-augmented RNNs [mem; CK3 O-Kx3-6]; point-vortex Hamiltonian dynamics [mem].

**What is new, from my angle:** a memory whose **cost is zero while it holds and whose conservation is auditable**. That pairing is unusual in ML, where long-term memory usually costs attention or decays. The order gate is H5's; the flow is H3's. The new operation is the exact exchange between them, with free return placement by the rotation symmetry (CK3's reading, which I share).

### 4.5 Does Kx3 beat its core parent H3?

**Yes, on my angle too.**
- The wall fold removes H3's 10-ms step (CH3), so its M1 and training cost return to H3's level instead of rising 4×.
- Exact zero against the need-removed twin is now literal.
- The CH2 repairs from H5 are all in.
- The costs added are ×1.39 on the field, an untested fused kernel (shared with H3), and two training gaps (O-K2-Kx3-1, O-K2-Kx3-2) that have cheap repairs.

### 4.6 Cost (note)

**Designer:** one run ≈ 188 H100-h, $505–750; $650–1,050 with restarts; $900–1,300 at 10 TFLOP/s achieved; sweep $2.6–4.2k; M1 6–14 ms per 40-ms frame, 0.45–0.75 GB; nights 20–45 min.

**My revision:**
- the return-credit and gradient-agreement repairs cost < 5 %;
- pre-aging as the designer prices it is right **if** gap-advanced (A5);
- training throughput is the open number: 10–25 TFLOP/s achieved.
- **One run ≈ $650–1,300. Programme ≈ $3.5–6k** (four-run sweep plus extraction).

**M1:**
- 6–14 ms fused; unfused it does not fit (A6);
- G-M1 should decide before stage 2;
- **runs on the M1: yes, with a fused Metal kernel**;
- nights as stated.

---

## 5. Most original, and close second

**Single most original among my three: Kn1, the Arbor.**
- It is the only one of the three whose special operation is a **learning** operation rather than a dynamics. When to write, what to write (the seconds before the event, not the moment of it) and how to read a write back are one meta-learned element, with flat cost in elapsed time.
- "An expectation disconfirmed in the moment unwrites itself" (CK3's pick within Kn1) has no counterpart in the competition. Neither does a k-of-n latch that is at once retrieval, expectation and the site of repair.
- On my angle it is also the most promising answer to **learning by living on the Mac without backprop**: writes, capture and rewiring are local, bounded and cheap. Every other design here adapts by gradient steps on the Mac or by nightly ES.
- Its risks are trainability (O-K2-Kn1-1, O-K2-Kn1-2), not concept, and each has a repair that keeps the idea.

**Close second: Kx3, Folded Vortices.**
- A memory that costs nothing while it holds, conserves what it holds exactly, and releases in a guaranteed order is a real ML object, not only an affective metaphor.
- It loses to Kn1 on originality only because its order is H5's gate and its flow is H3's. Its new piece, exact exchange between a conserved flow and a store with free return, is smaller than Kn1's new learning rule.

**Kx1** is the most physically grounded of the three, and its Prop. L is new. But its coupling (tension-gated morphogen transport) is borrowed from mechanochemical biology, and it is the costliest to make run.

---

## 6. Fatal objections

**None.** Every objection above has a repair that keeps the core idea:
- Kn1's latch and slow-layer gradients: bistable-from-start annealing, surrogate gradients, first-order writes for A3/A4.
- Kx1's per-tick re-solves: gate only the non-stiff species.
- Kx3's training gaps: a hard mask on soft occupancy, and return credit by likelihood ratio.

---

## 7. The next deeper step for each

| Design | Next step |
|---|---|
| **Kn1** | Anneal slope, not κ (bistable from the first step), with a surrogate derivative at ignition. Train A3/A4 with writes as data. Cache pre-aged starts. Use act-residual attribution on Seamless and candidate-list rewiring at night. Then stage P on the 1 % slice: O2a, O2b (writes help, ≥ 0.02 nats per event), an SSM baseline, the synthetic precursor task, and the M1 gather timing. If O2a and O2b pass, the Arbor is a trained one-shot memory worth building around |
| **Kx1** | Activator-only tension gating (explicit) with disp/orient/pin re-run; K-reach (can the skin make Seamless's faces); exact or checked band (Arnoldi once a second). Then K0, K11 (with the re-solve in the load), K7, and K9-pre on Seamless natural experiments. If K7 and K-reach pass, Kx1 beats H4; if K7 fails, H4 is the cheaper choice |
| **Kx3** | Hard mask on soft occupancy; return credit by likelihood ratio; G-syn with gaps beyond the BPTT horizon and a content-keyed stack baseline (CK3); depth-histogram check with a deep-pile auxiliary; time-shuffled need arm; G-M1 with the fused Metal kernel. Then Gf1: if piles-off loses < 0.002 nats per frame, folds live only in Ω_j evidence piles |

---

## 8. Revised costs (information only; not averaged, not used to drop)

| Design | Designer | CK2 revision | M1 (CK2) |
|---|---|---|---|
| Kn1 | run $110–125 ($330–375 ×3; $450–700 unfused); programme $1.4–2.8k | **run ≈ $140–170 fused ($420–500 ×3; $550–900 unfused); programme ≈ $1.6–3.2k** (cached pre-aging +25 %, not ×5 as written; A3/A4 first-order passes) | 0.6–1.0 GB, 5–12 ms per 66.7-ms frame (to measure before stage 2); **night needs candidate-list rewiring** (else a 1.7–3.5 GB accumulator) |
| Kx1 | run $220–780 (planning $350–1,200); programme $1.0–3.8k | **run ≈ $300–1,100 with activator-only gating; $450–1,600 without; programme ≈ $1.2–4.5k** | ≤ 0.7 GB day, 1.5–2.5 GB night; **15–40 ms per 100-ms tick only with activator-only gating or a fixed-iteration batched solve**; per-tick re-solves otherwise add 6–75 PCG iterations per stiff species-solve |
| Kx3 | run $505–750 ($650–1,050 with restarts; $900–1,300 at 10 TFLOP/s); sweep $2.6–4.2k | **run ≈ $650–1,300; programme ≈ $3.5–6k** (throughput the open number; repairs < 5 %) | 0.45–0.75 GB; **6–14 ms per 40-ms frame fused; unfused does not fit** (≈ 90 GB/s of traffic); G-M1 before stage 2 |

Shared extraction ($300–800, once) is not included in the runs.
