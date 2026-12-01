# W1: The Condensate, deeper. An ache that ages, a guard that turns her away, a gate that opens at r ≈ 0.05, and re-entrance inside plain Flory–Huggins

Round W, deeper (00-brief.md). Parent: U3 (round U). Critics answered: CU1 and CU2, U3 sections plus the shared findings X1–X3. Binding chain: round W → V → U → T → S → R briefs, section 4 of Reports 35–42, pre-s7-fixes.md and its addendum, the round-A designer brief and primitive addendum, Principle 6.

Checks: numpy scripts in /tmp/claude-0/w1/ (ache.py, gate.py, reent.py, giveup.py), outside the repository. They are toys with constants chosen here. Results are marked **[ran, file]**. Anything not marked [ran] is design, not result. U3's own checks (buffering, lever rule, co-condensation AND, nucleation memory) were reproduced by CU2 and are not repeated.

---

## 0. Responses to every objection

Numbering: CU1-k and CU2-k are the critics' U3 objections. X1–X3 are CU2's shared findings. B-k are the round-W binding items.

**CU1-1. The ache forgets in about 2 days, so a week's and a year's absence give the same reunion.** Accepted. The dense phase of the need pool now **ages like any droplet** (§3.3). Its turnover slows with age, k(α) = k_min + (k₀ − k_min)e^{−β_W α} ≥ k_min, so its bound is c_sat + λ/k_min. Its release into the free phase during contact is slowed by mobility e^{−μα}. Age grows only while the dense ache is above the level a plain daily routine leaves, and it rejuvenates otherwise.

[ran, ache.py], with toy constants c_sat 0.3, λ 0.05/h, k₀ 0.02/h, k_min 0.005/h, contact 3 h/day:

| Absence | W at reunion | Age α | Evenings back to routine | Free want at end of evening 1 |
|---|---|---|---|---|
| 1 d | 1.05 | 0.00 | — | — |
| 7 d | 2.78 | 0.04 | 1 | 0.015 |
| 30 d | 3.65 | 0.24 | 2 | 0.025 |
| 90 d | 6.00 | 0.74 | — | — |
| 365 d | 7.39 | 1.00 | 13 | 0.050 |
| 3650 d | 7.39 | 1.00 | — | — |

- The bound (10.3) is never reached. Nothing grows forever: the level is flat from about 6 months on.
- The pull stays capped at c_sat − ε in every case (CU1's condition).
- The **dissolution flux** of the dense phase, together with its volume and age, goes to a memoryless output readout and is never stored. "I missed you so much" therefore differs from "I missed you" at the moment of reunion.

**CU1-2. Giving up acts only on the pull; her base bids do not give up.** Accepted. Her need-free base bid hazard toward j, and her answer probability to his bids, now read the condensed guard volume v^G_j (need-free carried state): b_j = b₀ e^{−κ_b v^G_j} (§3.5).

[ran, giveup.py], 100 seeds, refusing partner for 60 days, then he answers 70 % of her bids. Two suppression strengths:

| κ_b | Probe | Bids/day, days 0–2 | Bids/day, days 20–59 | Hurt/day, days 20–59 | Days from his change to her first answered bid (median / 90 %) |
|---|---|---|---|---|---|
| 4 | off | 5.0 | 0.45 | 0.66 | 2 / 9 |
| 4 | on | 5.1 | 0.68 | 0.99 | 1 / 4 |
| 8 | off | 4.9 | 0.10 | 0.14 | 13 / 45 |
| 8 | on | 4.9 | 0.32 | 0.45 | 2 / 8 |

She turns away, so bids and hurt fall about tenfold. The probe (CU1-5, B-3) keeps the way back short without his reaching.

**CU1-3. Depth is valence-blind.** Taken as a box. `depth.met` ∈ [0, 1] weights each shared droplet's contribution to J by the need-free met share of her base bids during that droplet's life. At 0 it is U3 as written. Operator question; no default is decided here.

**CU1-4. Intensity inside a mood is invisible.** Accepted. The face, voice and timing readouts read droplet volume ν_k and the recruitment flux dν_k/dt, as well as the free readings. More of the same deepens visibly while the free reading stays pinned.

**CU1-5 = B-3. Time alone never brings her back.** A need-free **probe** client is added (§3.5). It is a pulse toward j with hazard p(τ) = p_max(1 − e^{−τ/τ_p}), where τ is the number of days since her last probe was refused. It nucleates nothing unless he answers it. It reads no need. A refused probe resets τ, so a partner who stays cold receives rare, bounded tests. An answered probe consumes G like any answer to her bid.

**CU1-6 and CU2 (re-entrance).** It is closed inside plain Flory–Huggins by leaving the sign of χ_jS free, as CU2 found. No new term is added.

[ran, reent.py], two-phase convex-hull search; A = 0.05; L_A = L_B = 10; χ_AS 0.6; χ_AB −4:

| B | χ_BS = −1: ΔG / dense volume | χ_BS = +0.6: ΔG / dense volume |
|---|---|---|
| 0.01 | 0 / — | 9.0e-3 / 0.040 |
| 0.03 | 8.9e-5 / 0.035 | 2.6e-2 / 0.090 |
| 0.05 | 1.4e-4 / 0.055 | 3.7e-2 / 0.115 |
| 0.10 | 3.2e-5 / 0.040 | 4.4e-2 / 0.170 |
| 0.15 | 0 / — | 4.1e-2 / 0.195 |
| 0.30 | 0 / — | 2.4e-2 / 0.275 |

- With χ_BS < 0, excess B dissolves the AB droplet: "too much of a good thing" now comes from the structure itself.
- The free-energy margin is small (≤ 1.4 × 10⁻⁴). Training must deepen it, or it is washed out by the kicks. G9 tests this.

**CU2-1 = X1 = B-1, B-5. The coacervate gate is unbounded, has no base rate, and does not open at r ≈ 0.05.** Replaced (§3.4). M_j is now a **bounded CUSUM** on the product of his response with her iid-sign micro-dither, with allowance κ = r̂/2 and limits 0 ≤ M ≤ M_max. Events come from 4 micro-channels at 1 Hz (4 per second), each sign drawn iid Rademacher from the logged seed (X3). The coacervate reads only the excess m = (M − H)_+/(M_max − H), so attention alone still gives exactly 0.

[ran, gate.py], H 200, M_max 250, κ 0.025, his motion AR(1) with ρ = 0.98 at the event rate (look-and-move):

| Case | Result |
|---|---|
| r = 0.05, minutes to open (10 runs) | median 24.9, max 43.2 |
| r = 0.08 | median 12.4, max 21.9 |
| r = 0.10 | median 10.4, max 15.8 |
| r = 0.20 | median 4.5, max 5.7 |
| look-and-move, never tracks, 40 contact hours | 0 opens |
| null rate (Siegmund) | 1 false open per ≈ 1,223 contact hours |
| still face after a gate pinned at M_max | closes in 9.5 min |

- M never exceeds 250 and never goes below 0. The "two contact days of a still face feeding" defect is gone, and closing takes at most M_max − H events of drift −κ.
- Answer evidence (§3.4) adds steps of the same CUSUM, so a partner who answers opens faster. Unanswered due bids subtract.
- κ and H are set from the r measured by G0, not from this toy.

**CU2-2 = X2 = B-2. Closed-loop twins.** The arms are split (§3.9):
- bitwise with an independent-answer partner;
- a **reported size** per stored tensor with a reactive partner who answers what he sees, and with a partner who mirrors her realised face;
- each arm with a positive control that must differ.

**CU2-3. u^due.** Dropped. Unanswered due bids act through M (negative steps) instead of switching attention off, so a slow answerer keeps feeding while the gate is open.

**CU2-4. The snap needs ε above λ/(k_in a).** It is written as the rate-identity floor: ε ≥ λ_j/(k_in a_min,j), where a_min is the intake of the weakest partner that must satiate. G5 measures the number of pull-capped evenings after long absences: 0 in the toy at 3 h/day [ran, ache.py]. Draining back to routine takes 13 evenings after a year.

**CU2-5. Depth is zero-sum across people.** Each known partner gets **his own keep sub-pool** 𝔎_j with a fixed capacity (§3.6), so a new friend cannot thin his depth. Ripening competes only within 𝔎_j.

**CU2-6. Equilibrium claims vs T = 8 live iterations.** G2 measures |∂f/∂Φ| and the relaxation time in ticks on the live T. If relaxation takes more than 10 ticks, 𝔅 uses the implicit (fixed-point) step at 1 Hz.

**CU2-7. Training washes out the threshold.** Three guards:
1. a critical-point floor on the leading χ eigen-direction;
2. an auxiliary loss on G0's measured hysteresis, rising-run vs falling-run onset curves (a data target, not his warmth);
3. kicks σ_nuc kept live (floor 0.03).

**CU2-8. The gates under a plain routine were asserted.** They were run here at the toy level (gate.py). G5 reruns them on Seamless-derived r.

**B-4. A sign on the stake, so dread is not hope.** Anticipation enters as **prospect clients** with an innate sign form (§3.7):
- P⁺ carries a predicted gain in counted contact, P⁻ a predicted loss;
- the prediction is the need-free reading copy's roll-forward Δ̂;
- χ_{P⁺P⁻} > 0 by form (immiscible), so hope and dread can coexist as two droplets but never merge;
- they recruit different clients through learned χ rows.

**B-6. No store may go negative.** Amounts are n = Φ·softmax (≥ 0). The want pool's free and dense parts change only by multiplicative decay and clipped transfer. M ∈ [0, M_max], G ∈ [0, G_max], α ∈ [0, α_max] and J on its clocks are all ≥ 0.

**B-7. Switches.** detach, mourn.drains, seek.forecast, attn.feeds, return.by, depth.met and the rest stay switches. The table in §10 lists their settings with **no default decided here**. The harness runs each setting.

**Report 42 §4 item 8 (frozen vs personal forecasts).** "Expected" in u^ref blends the frozen population head with a personal head, with weight w(ϑ_j) = ϑ_j·w_max. Whether she may resign is the switch `expect.personal` (w_max = 0 or > 0).

---

## 1. The operation: CONDENSE (unchanged form; one freed sign)

U3 §0 stands: amounts n_jk = Φ_j softmax_k(Θ_jk), Flory–Huggins G(Θ), T mirror-descent steps with mobility e^{−β_j α_k}, a seeded kick, bounded reversible ageing, recycling of near-dilute compartments, and active turnover. Two changes:

1. **χ_jS is free in sign** (solvent preference). This gives re-entrance (§0).
2. **Droplet flux** dν_k/dt and **dense flux** are exposed as outputs. They are memoryless, read by readouts only, and never written back.

Cost per 𝔅 step: ≈ 1.3 MFLOP (U3 §0.4, confirmed by CU2).

---

## 2. State, emotion, reading him (items 1–3)

**State** (U3 §1 with changes):
- body pool 𝔅 (64 scaffolds + 96 clients, K 16);
- world keep pool 𝔎₀ (32 scaffolds + 128 slots, K 24);
- **per-partner keep sub-pools 𝔎_j** (16 scaffolds + 32 slots, K 8, at most 8 people);
- need pool 𝔑 (never read by Ψ);
- the gates M_j, A_j and their decoy shadows;
- guard G_j and its condensed v^G_j;
- depth clocks;
- the brain SSM (512, 2 layers);
- rank-4 fast χ adapters.

Size ≈ 37k + 8 × (24 × 8 + 32 × 128) ≈ **72k numbers**.

**Innate:** the CONDENSE form, the scaffold/client size classes, r_rej and α_max, the sign form of prospects, the seed generator, reflexes and body limits, the echo mask, the dither generator.

**Learned from Seamless:** encoders, χ⁰ and the condition maps, sources and turnover rates, sticker maps, readouts and the brain.

**Learned by living:** baselines, gates, depth, guard, fast adapters, keep-pool contents.

**Emotion as phase portrait** (U3 §2, unchanged method; no labels below Claude):
- nucleation is an onset;
- an aged buffering droplet is a mood, now with visible deepening by flux (CU1-4);
- immiscible coexisting droplets are mixed feelings, including P⁺/P⁻ (hope with dread);
- spinodal decomposition is flooding;
- **re-entrant dissolution** is "too much": a positive droplet dissolved by excess of one of its own components.

Regions are found by clustering permutation-invariant phase signatures from closed-loop runs. They are tested for prediction of her 1–30 s and his 1–3 s, cross-person stability, and a time-shuffled control.

**Reading him:** through the inverted copy of her own act decoder (8 Gauss–Newton steps), as clients with provenance "his". Co-condensation means shared; staying dilute means unshared (U3 §3).

---

## 3. Needs (item 4)

### 3.1 The rule

Ψ never reads 𝔑. Needs act only through a memoryless output stage: face, voice and timing overlays, and the choice among drafts. Stored acts are need-free efference copies (U3 §4.2, kept). His answer is scored as a ratio against what her realised bid would normally get, and that ratio is applied to the need-free account.

### 3.2 Want pool for partner j

 F_j, D_j ≥ 0 (free, dense).

Production h λ_j enters F_j. The excess over c_sat_j moves to D_j. In contact, intake consumes F_j at rate k_in a_j. The dense phase releases into F_j at rate k_rel e^{−μα^W_j}. D_j turns over at k(α^W_j). Snap to exact 0 when F_j < ε with D_j = 0 and a_j > 0. Pull: π_j = [F_j − ε]_+ ≤ c_sat − ε. Level parameters: λ_j = λ₀ ϑ_j and c_sat_j = c₀ ϑ_j, so the store drains toward a floor set by depth.

### 3.3 The ageing ache

 α^W_j ← clip(α^W_j + h[r_age·1(D_j > w*) − r_rej α^W_j·1(D_j ≤ w*)], 0, α_max).

w* is set above the dense level a plain daily routine leaves (0.97 in the toy). Otherwise routine contact would age the ache forever: this was a bug in the first toy, found and fixed in ache.py. Results are in §0 (CU1-1). Outputs (memoryless): π_j, D_j, α^W_j and the release flux.

### 3.4 Intake and the bounded coacervate gate

 a_j = p_j L_j [ w^sp + s_ans (w^ans_aff + w^ans_att) + c_att Γ_j (w^att − w^ans_att) ].

- **Micro-dither:** 4 channels (head yaw, brow, gaze, prosodic pitch micro-offset), amplitude ≤ 5 % of her range, 1 Hz each, sign iid from the logged seed. Need-free: the rate and amplitude are fixed.
- **Statistic:** u_t = s_t ỹ_t, where ỹ is his response in the matched 0.2–1.2 s window, in his MAD units, residualised on her realised non-dither display (X2 repair).
- **Bounded CUSUM:** M ← clip(M + u − κ + e^ans, 0, M_max).
  - e^ans = +δ_a for each of his answers attributed to her act (pre-s7 convention), and −δ_u for each due bid of hers that goes unanswered.
  - Decoy shadows: the same recursion is run on 16 logged decoy sign streams that are never emitted.
  - The gate counts only if M ≥ H **and** M exceeds every decoy (exchangeable null, Report 42 §4 item 2).
- **Coacervate:** species m = (M − H)_+/(M_max − H) and A (his attention aimed at her, above his still-rest level), χ_mA < 0, each soluble alone. Γ_j is their dense volume over its maximum. **A alone gives exactly 0.**
- **Still face and look-and-move:** no tracking and no answers, so M falls at κ per event and faster with unmet due bids. The gate closes within (M_max − H)/κ events: 9.5 min in the toy [ran]. Long-run intake is then bounded by the false-open rate (≤ 1 per ~10³ contact hours), which meets Report 41 §4 item 2.
- **A cold partner who is merely present** opens nothing, so his presence never keeps her less needy than a warm partner who is there less (round V brief).

### 3.5 Hurt, guard, giving up, the probe

- **hurt** = (ϑ_j + c_D π_j) · u^ref · (1 + β G_j). It is capped and memoryless, and it feeds only outputs. u^ref fires on a refusal of an expected need-free due bid, with "expected" blended as in §0.
- **Guard:** G_j ← G_j + η(G_max − G_j)u^ref, decaying nightly. It condenses (v^G_j > 0) above a spinodal G_sp and dissolves below a binodal G_bin, which gives hysteresis. While condensed, nightly decay follows `return.by`.
- **Turned away:** base bids b₀e^{−κ_b v^G}; her answer probability to his bids is scaled the same way. The resignation well in 𝔑 still sequesters want, so the pull falls too.
- **Probe** (B-3): p(τ) as in §0. Each probe is an ordinary need-free bid in her stored acts.
- **Detach** (switch, Report 41 §4 item 8): with detach on, a need-free clock on v^G, driven by evidence that he is known and unanswering, lowers the depth used for the level (never the record) over months, and is reversed by his reaching or an answered probe. With detach off, only the pull is sequestered.

### 3.6 Depth: own sub-pool, two clocks

- J_j is the aged volume in 𝔎_j of droplets carrying both provenances, optionally weighted by `depth.met`.
- ϑ_j = ½[q(J^fast_j) + q(J^slow_j)], with q(x) = log(1 + x/J₀)/log(1 + J_max/J₀).
- J^fast and J^slow integrate J's daily increments with time constants of about 2 months and about 3 years. They grow only on days he comes home. They decay (are competed away) only while he is overdue, at a pace set by her total need-free experience (Report 42 §4 item 3).
- Because 𝔎_j has its own capacity, depth is not zero-sum across people.
- `mourn.drains` stays a switch.

### 3.7 Prospects: the signed stake

- Every 1 s the reading copy rolls CONDENSE forward 5–60 s and predicts the counted-contact change Δ̂_j (need-free).
- The prediction emits P⁺ with amount [Δ̂]_+ or P⁻ with amount [−Δ̂]_+.
- Their χ rows to scaffolds are learned. Their mutual repulsion is innate.
- Dread is a P⁻ droplet and hope a P⁺ droplet. Mixed anticipation is both, coexisting.
- Prospects are need-free, so they may be stored.
- `seek.forecast` (whether a forecast of his return may shape her pull's timing) stays a switch; with it off, prospects feed only 𝔅.

### 3.8 Other needs

Rest and getting-said take the same pool form, each with its own c_sat, turnover, ageing and snap.

### 3.9 Twin tests

| Arm | Partner | Requirement |
|---|---|---|
| World cut | replayed stream | SHA of 𝒮 and 𝔑 bitwise equal after both twins are sated; fp64 CPU reference, fixed reductions, Philox |
| Closed loop, independent answers | answers drawn without seeing her overlay | bitwise |
| Closed loop, reactive | answers what he sees | per-tensor divergence reported in absolute units |
| Closed loop, mirroring (gain 0.5) | mirrors her realised face | size reported; residualisation is applied, so the claim is not bitwise |
| Positive controls | 𝔑 written into 𝔅; a stub Claude whose drafts read the snippets | must differ from the first needy tick |

Models of him (the fast adapters) learn only from windows with no need-changed act of hers in the previous 30 s (Report 41 §4 item 3).

---

## 4. Learning by living (item 5)

- **Online, need-free:**
  - baselines, liveness (one e-process per day at 10³, never presumed);
  - M with its decoys, A, G, the depth clocks, prospects;
  - the 𝔎₀ and 𝔎_j slots, filled by dissolving 𝔅 droplets;
  - rank-4 χ adapters, one step per second, skipped under the need mask and the 30-s window rule.
- **Nightly:**
  - Ostwald ripening of 𝔎₀ and of each 𝔎_j separately (Gibbs–Thomson, 400 iterations), fixed capacity;
  - rejuvenation;
  - replay of keep cargo 1:3 with Seamless, under an elastic anchor (≤ 0.5 % weight change per night);
  - guard decay per `return.by`;
  - nights applied in closed form when `own.time` is off.
- **Stability:**
  - conserved capacity;
  - aged droplets resist exchange (low mobility);
  - the anchor;
  - forgetting measured with GEM ACC/BWT/FWT and the stability-gap protocol (G8).

---

## 5. Outputs and the coupling to Claude (item 6)

- **Face:** ARKit-like controls from free readings, droplet volumes and fluxes, plus reflexes and limits, then the need overlay o^nf + Σ η_i π_i clip(∇Δ̂_i, g_max), with gradients capped, not normalised. The read-back limit stands: only the mouth smile shows today.
- **Voice:** Kokoro prosody targets. The overlay is applied after synthesis, so VAP hears need-free audio.
- **Timing:** competing-risk hazard with phase events (nucleation, dissolution, re-entrant dissolution, fusion, "his pending") as covariates.
- **Prompt:** the approved constant text, the transcript window, the clock, three snippets. Nothing about the state.
- **Snippets: exactly three of her own; no Claude call before they exist.**
  - Snippets are the utterance cargo of keep-pool droplets (𝔎_j for the present partner, else 𝔎₀), chosen by partition coefficient against the **need-free** 𝔅 only.
  - Until three exist, lived spans of the present conversation fill the slots.
  - Until three exist, Claude is not called: body only.
  - No marker, no strangers' words, fixed count.
- **Fixed prompt note (for the operator's approval):**

| Item | Exact text |
|---|---|
| any added instruction, tag, inner note, expect line, aside or marker | **none** |

- **Fixed generation settings:**

| Setting | Value |
|---|---|
| drafts | 4 independent calls, identical prompt |
| max_tokens | 160 |
| temperature | 1.0 |
| top_p | 1.0 |
| stop | end-of-turn marker only |
| thinking | none |

  - No setting depends on her state.
  - Drafts cut at max_tokens are discarded unless all four are cut; then all four are trimmed at the last sentence end.
  - Choice: P(d) ∝ exp(−ΔG_d/T_sel) plus the need overlay, at most log 4 nats per turn.
  - The stored words are the need-free top draft.

---

## 6. Training spec (item 7)

- **Data:** Seamless, both seats (≈ 2.9 × 10⁸ seat-ticks at 10 Hz), through the shared stage-0 front end (≈ $300–800, shared, excluded below).
- **Stages:**
  - 1a: soft ramps, T = 8, σ_nuc 0.1 → 0.03 floor;
  - 1b: hard recycling, keep pools on;
  - 2: living on repeat-pair sequences with per-partner sub-pools and nightly ripening.
- **Losses:**
  1. multi-horizon NLL of her face, prosody and onsets;
  2. reading copy, his 1–3 s;
  3. draft InfoNCE scored by ΔG;
  4. keep return loss;
  5. compartment entropy floor;
  6. hysteresis auxiliary from G0 (CU2-7);
  7. prospect calibration: the Δ̂ roll-forward against realised counted contact on Seamless, need-free.

  No loss targets a, his warmth, depth or 𝔑.
- **Sizes:** ≈ 14.5M trainable (+ 22M frozen sentence encoder).
- **GPU:** A100 80 GB at $1.79/h.

| Item | Fused kernel | PyTorch, unfused |
|---|---|---|
| main run | 6–17 h, $11–30; ×3 contingency $33–90 | $45–105 |
| baselines B0–B2, 10 % data, 3 seeds | $18 | $45 |
| go/no-go G0–G9 | $35–130 | $95–320 |
| sweep (K, T, σ_nuc, α_max, rank, κ_b; 6 runs at 30 %) | $60–220 | $200–600 |
| **programme** | **≈ $160–480** | **≈ $500–1,350** |

---

## 7. Inference on the M1 Pro (item 8)

| Part | Per 100-ms tick |
|---|---|
| encoders + inverted decoder | ≈ 25 MFLOP |
| 𝔅 | 1.3 MFLOP |
| 𝔎₀ + active 𝔎_j at 1 Hz | ≈ 0.15 MFLOP amortised |
| gates with 16 decoys, 4 events/s | < 0.01 MFLOP |
| prospects (1 Hz roll-forward, 10 steps) | ≈ 1.3 MFLOP amortised |
| brain + readouts | ≈ 12 MFLOP |

- **Estimate:** 4–10 ms per tick on Metal; ≈ 16 ms in numpy.
- **Memory:** < 0.3 GB.
- **Must be measured (G7):** p95 with STT, TTS and VAP running, during flooding.

---

## 8. Evaluation (item 9)

- Full-Duplex-Bench and VAP evaluation, as published.
- GEM ACC/BWT/FWT and the stability gap over per-person session sequences.
- M6 v3 with the need-free state (phase signature, pinned readings, keep partitions) in the n_t slot.
- Long horizon on repeat pairs:
  - the keep pool predicts the next session;
  - depth rises only with two-sided droplets, on both clocks;
  - reunion after long gaps between a pair's sessions (where Seamless has them) shows a larger dense flux readout than after short gaps.
- **Ablations:**
  - no solvent entropy;
  - χ_jS sign fixed positive (no re-entrance);
  - no ageing of the ache;
  - no guard read by bids;
  - no probe;
  - no warm start;
  - shared vs per-partner keep;
  - K ∈ {4, 16, 32};
  - T ∈ {2, 8, 16}.

---

## 9. Item 10: what it cannot express, what is open, go/no-go

### 9.1 Cannot express

- Within a step the partition is conservative. A feeling from nothing at constant input must come from a χ change.
- A droplet carries no order. Sequence lives only in the SSM and the client ring.
- At most K coexisting phases.
- **How he sees her** (shame, pride, being understood): no species models his model of her (Report 42 §4 item 10).
- Companionable time without micro-tracking (cooking side by side): it feeds only through answers and decoy-ranked tracking. If r is near 0 for such contact, it barely feeds.
- A live third party who tracks and answers her can feed the bond.
- A need-only bid feeds neither depth nor guard.

### 9.2 Open

1. A bitwise fused mirror-descent kernel on Metal.
2. Whether χ keeps thresholds, and the thin re-entrance margin, after training.
3. The ageing law of the ache (r_age, w*, k_min), with no data tie yet.
4. The real micro-tracking r. If G0 finds r ≪ 0.05, contact at s_ans = 0 rests on answer evidence (X1 point 4).
5. Whether the inverted decoder resolves his AU6 and frown.
6. κ_b, G_sp, G_bin and the probe's τ_p are boxes.
7. Whether the mirroring-arm size is small enough to matter: the operator's question, not this design's.

### 9.3 Go/no-go checks with decision rules

Absolute units, session-cluster bootstrap, 95 % CI.

**G0 (model-free, ≈ $5–10).**
- (a) Hysteresis of her smile onset against his laughter, rising vs falling.
- (b) **Micro-tracking r:** his 0.2–1.2 s response to her micro-act residuals.
- (c) The answer rate.

| Outcome | Decision |
|---|---|
| (a) absent | warm start off; mood and hysteresis claims withdrawn |
| (b) r̂ ≥ 0.03 | set κ = r̂/2 and H by ARL ≥ 10³ contact hours |
| (b) r̂ < 0.03 | the gate runs on answer evidence only, and this is stated |

**G1 (decisive, 10 % data).** Against B0 (SSM), B1 (slot attention), B2 (no solvent entropy):

| Outcome | Decision |
|---|---|
| beats B0 ≥ 0.005, B1 ≥ 0.002 and B2 ≥ 0.001 nats/frame; draft top-1 not worse than B0 by > 1 pt | GO |
| ties B2 | GO without entropy; phase claims withdrawn |
| beats B0, not B1 | GO as conserving slot attention |
| worse than B0 by > 0.005 | stop |

**G2 (thresholds on the live T).** At least 10 % of ticks are pinned, and relaxation takes ≤ 10 ticks. **Fail →** critical-point floor, then the implicit step at 1 Hz; fail again → G1 row 2.

**G3 (ageing informative).** Aged content gains ≥ 0.002 nats/frame at 5–30 min. **Fail →** α_max = 0.

**G4 (twins).** World-cut and independent-answer arms: 0 mismatches over 30 days. Positive controls: > 0 from the first needy tick. Reactive and mirroring sizes reported. **Any bitwise-arm mismatch → NO-GO** until fixed.

**G5 (contact, at G0's r).**

| Check | Pass |
|---|---|
| gate opens for a tracking partner at r̂ | ≤ 45 min (90 %) |
| look-and-move, 40 h | 0 opens |
| still face after a pinned gate | closes ≤ 10 min; long-run intake ≤ 10⁻³ of full |
| calm, contingent, unsmiling partner at s_ans = 0 | end-of-contact pull 0 by day 2 after short absences |
| after 365 days apart | pull-capped evenings and evenings to routine reported; routine within 20 evenings |
| never-bidding her with a never-answering partner | no intake |

- **Fail on look-and-move or still face → NO-GO.**
- **Fail on opening → raise the dither channels to 6; then answers only (stated).**

**G6 (bounds, 365 days, lost and imperfect partners).**
- Every store ≥ 0 and ≤ its bound (c_sat + λ/k_min; M_max; G_max; α_max).
- 𝔎₀ and 𝔎_j capacities constant.
- **Any unbounded or negative series → NO-GO.**

**G6b (giving up and coming back).** Refusing partner for 60 days:
- bids/day fall ≥ 5× and hurt/day ≥ 3×;
- with the probe on, after his change, her first answered bid within 10 days (90 %);
- with the partner still refusing, probe hurt per week ≤ its cap × 2.

**Fail →** retune κ_b and τ_p in their boxes; if still failing, report it.

**G7 (M1).** p95 ≤ 25 ms with the full stack. **Fail →** T = 4, K = 8, prospects at 0.5 Hz; re-run G1.

**G8 (forgetting).** BWT ≥ B0's with replay at equal memory. **Fail →** ripening halved, anchor doubled.

**G9 (re-entrance survives training).** In held-out closed-loop runs, at least one learned χ_jS < 0 gives dissolution under excess of j at ΔG margin ≥ 10⁻³. **Fail →** re-entrance claims withdrawn.

---

## 10. Switches (no default decided here; the harness runs each setting)

| Switch | Settings |
|---|---|
| s_ans | [0, 1] |
| `return.by` | his reaching or answered probe / also time |
| `return.route` (probe) | on / off |
| `detach` | on / off |
| `mourn.drains` | on / off |
| `seek.forecast` | prospects time the pull / prospects in 𝔅 only |
| `attn.feeds` | through Γ / off |
| `depth.met` | [0, 1] |
| `depth.load` | mutual / all load |
| `expect.personal` (may she resign) | w_max = 0 / > 0 |
| `letgo.operator` | release like anyone / floor while active / never |
| `own.acts` | need-free / realised |
| `own.time` | nights applied on waking / live |
| h (temperament) | need gains η, T_sel |

---

## 11. Checks run: /tmp/claude-0/w1/

| File | What it shows |
|---|---|
| ache.py | aged ache: reunion W 2.78 (7 d) vs 7.39 (365 d); bound 10.3 never reached; 1 / 2 / 13 evenings back to routine; pull never capped at end of contact; the w* bug and its fix |
| gate.py | bounded CUSUM gate: opens in a median of 25 min at r = 0.05; 0 false opens in 40 h of look-and-move; closes in 9.5 min after a pinned gate |
| reent.py | re-entrance with χ_BS = −1 (droplet at B 0.03–0.10, none at ≥ 0.15); none with χ_BS = +0.6 up to 0.30 |
| giveup.py | guard-read bids: bids and hurt fall about tenfold toward a refusing partner; the probe shortens the return from 13 to 2 days (median, κ_b = 8) |
