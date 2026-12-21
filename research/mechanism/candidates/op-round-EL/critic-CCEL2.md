# Critique CCEL2: trainability and implementability on the home card (round EL)

Critic CCEL2, round EL, 2026-12-21. My angle (00-brief.md, Critique table): whether EL1 (code base v7) can be coded directly with every hosted setting and fits a 24 GB card with headroom; input validity; what each design learns across gaps; gradient flow and stability; GPU-hours in both hardware classes; whether EL1's harness part (v11) is sufficient, fair and consistent with the files **as written**.

**Read:** the EL brief; problem-core-operation.md (the decision of 2026-12-21 last); the repository brief.md (Goal, Principles); the top of report.md (summary, open list, Report 136); EL1–EL6 in full; EK1–EK6 where EL1 and EL2 cite them, in particular EK2's budget tables (§8.5) and EK3's frozen head H* (§5, §11); critic-CCEK1, critic-CCEK2 (in full) and critic-CCEK3 (rulings and serious items). No data was opened; the loader and README were not needed beyond what the files quote.

**Private checks** in /tmp/claude-0/CCEL2/ (numpy on made-up values; **not evidence**): `chk.py` computes EL6's inner-step size at a Xavier initialisation against its own normaliser and clip, and sums the training sets in §5.

Terms, as in CCEK2: **data-centre** = A100-80G-class GPU-hours; **home** = one 24 GB RTX 3090/4090-class card, data-centre × κ with κ = 1.3 / 1.6 / 2.0 (1.6 central) until phase 0 measures κ̂ per run type; **days** = home hours ÷ 24 at continuous running. Hardware facts I quote (fp64 at 1/64 of fp32 on GA102/AD102; TF32 on by default for cuDNN convolutions in PyTorch, and for matmuls whenever `set_float32_matmul_precision('high')` is set) are from memory; phase 0 replaces them.

---

## 0. Equation counts first, and longer or shorter than the parent or nearest entrant

| Design | Equations | Tokens (each file's run of CCEH1's script) | Against parent / nearest entrant |
|---|---|---|---|
| **EL1** code base v7 (+ harness v11, exempt) | 3 per setting, 12 settings | all display blocks 2,963 (28 blocks); own lines identical to v6 | **longer, +21 tokens (+0.7 %)** over EK1: coupling block form 373 (+1.9 %), chain with momentum 336 (+4.7 %), join −1 token |
| **EL2** Principle 3 complete | 3 | `complete` C 593 / S 512; `strong` 485; coupling complete 627; J-a strong 528 | **`complete` longer, +22.3 % (C) / +26.7 % (S) against EK4's join**; `strong` **identical** (485) |
| **EL3** efference copy (new) | 3 (two of operation, one evaluation-only) | 363 with R counted in (2); 272 without | nearest entrant writing her forward/inverse models (EK4, 401): **shorter, −9.5 %**. Hosted in v7 it is a sum (S + EL3 ≈ 550, C + EL3 ≈ 631), not a written display |
| **EL4** allostasis (new) | 3 | 286; J-b2 (inside the chain) 455 | chain primary (248): **longer, +15 %**; J-b2 +83 % |
| **EL5** time as a path (new) | 3 | 276; J-p1 431; J-p2 332 | chain primary (245): **longer, +12.7 %** |
| **EL6** test-time memory (new) | 3 | 306 | v7 S (273): **longer, +12.1 %** |

- **No design is out.** Every objection below has a repair that keeps the design at three lines, learned and unnamed. None of my repairs adds a displayed line; most are where-list or engineering items.
- **Two count rulings are CCEL1's, flagged here because they change what is coded:** EL3's hosted form (whether act and re-entry are a head on v7's read and a where-definition of her written frame, or two more lines); EL4's J-b3 (whether (1·b) is a primitive linear recurrence). From my angle both are codable either way.

---

## 1. Binding findings on EL1 (code base v7 and harness v11)

### 1.1 Does v7 unblock the first home run? Yes on paper; in practice after five small repairs

**The ten interface items, item by item** (CCEK2 M1, as v7-1 resolves them):

| # | Item | Reconciled? | Remaining issue and repair |
|---|---|---|---|
| 1 | `nonarrival` code position | **yes** | — |
| 2 | `zf` signature | **yes** | — |
| 3 | `za_floor` names | **yes** | — |
| 4 | event-row target and clamp | **in value, not against its owner.** v7 replaces EK3's leaky clamp with a hard value clamp and a straight-through gradient (CCEK1 EK3-m1). That is the right numerics, but `host.ek3` is declared "bit for bit against EK3's reference", and EK3's reference has the leaky clamp, so the test **fails by construction** on any out-of-band input | `host.ek3` bit for bit on in-band inputs only, plus `host.ev_score_finite` out of band; label "v7's clamp differs from EK3's as written (CCEK1 EK3-m1)" |
| 5 | `self_nonarrival` | **yes** | — |
| 6 | R | **yes** (one owner, d = 32, one pooled pairing term, pre-fit, hash) | R's pre-fit price and memory differ across files (1.5 central and < 2.6 GiB in EL1; 0.6 in EL2; 3–5 GB in EK2 §8.4). Phase 0 measures one figure, and every file quotes it |
| 7 | κ_t under `ctx_other = inverse` | **κ yes; the strong form no.** EL2 §4.2 finds the route CCEK3's repair missed: Π reads his stored raw rows (o, ϱ, M_t q), and its code feeds D_θ for **her** targets. v7-10 masks P_m and the summaries but not Π. As written, **v7's "strong" is EL2's "EK form"**, not EL2's `strong` | v7.1 adds `ctx_rows = hers` with Π's his blocks zeroed (a where-list item, no token change) and runs `p3.ctx_rows` with the map not held fixed. Also one rule for the summaries: v7 masks all 14, EL2 masks only the value-bearing ones (S's log mean \|S k\|). Take EL2's (C's are functions of keys and evidence only) or keep v7's; either way, one rule |
| 8 | e^him under `ctx_other = inverse` | **yes** | — |
| 9 | chain momentum weight | **yes** | — |
| 10 | coupling lines | **in value, not against its owner.** v7 adds the overlap correlation C (Π^{1/2}C⁻¹Π^{1/2}, CCEK1 EK2-m1), which EK2's reference does not have. `coupling.ek2` "bit for bit against EK2's reference" then **fails whenever J > 1 with overlapping windows** | a flag `overlap ∈ {identity, schedule}`; `coupling.ek2` at `identity`; `schedule` as v7's value, labelled "exact to the white-noise overlap model" |

**Five repairs that the first run needs (none adds a line):**

1. **Stage phase 0 (the real first-run blocker).** B.3 step 1 and §2.5 say "nothing trains until every test passes … for every entrant in the set and for the gated fields." Read literally, the first full run (the map family's C/slot, which arms the cut trigger) waits until the coupling's two fp64 Functions, the chain's bucketed exponential, the event head, R, J-a and every guard are coded and passing. That is engineering time no budget counts, and it puts the hardest code on the critical path of the easiest run. *Repair:* **phase 0a** = harness core, `inputs.clean`, S, C, C/slot, the GRU, `num.*`, `mem.reserved`, `perf.card_timing` for those types; it unblocks the GRU gate and the first full run. **Phase 0b** = each field's tests, run before that field's gate (B.4 already lists them per field). The cut trigger and the table are unchanged; nothing about the comparison changes, because B.4 already makes each gate wait for its own tests.
2. **H\* and the run order contradict each other.** B.3 step 8 puts "H\*" before the gates; but H\* is, by EK3 §5 and B.3's own definition, the **final checkpoint of a full run** (the events standalone main run, or the hosted `learned` run), and step 12.10 schedules that full run after the coupling's full runs. In CCEK1's and CCEK2's sets events are gated only, so no full run ever produces H\*, and J-a's gate (step 9) and the events hosted gate (step 10) have no head. *Repair:* **H\*_gate**: EK3's standalone recipe at gate scale, which EK2 already prices for this case ("frozen event head for J-a, only if EK3's head is not in the programme", 0.5–1.0 data-centre), fitted at step 8 and labelled "gate-scale head"; every gate-scale reader uses it. Where a full events run is in the set, its H\* replaces H\*_gate for every **full** run that reads marks, and step 12.10 moves the events standalone main run before any full run that reads H\* (J-a full in EK2's full set). Price: +0.5–1.0 data-centre in sets without an events full run.
3. **The overlap correlation must enter the mean line too, and in whitened form.** v7-7 puts Π^{1/2}C⁻¹Π^{1/2} only into `CovDown` (certainty). With correlated pseudo-target noise the gain in (1·k) changes as well; using C in (2·k) only makes Σ inconsistent with Γ's update. Also, with a non-diagonal noise precision the block update is no longer "J rank-1 steps with scalar evidence" unless the J pseudo-targets and regressor rows are first whitened (L⁻¹ with LLᵀ = Π^{−1/2}CΠ^{−1/2}). *Repair:* whiten (ỹ, X̃) once per (stream, bin, group) from the schedule's C, then run (1·k) and (2·k) on the whitened rows as written; identity 30′'s adjoint then needs only x̄ passed back through the fixed whitening. `coupling.overlap_C` checks Γ and Σ against a dense J × J reference.
4. **The decision-ready table double-counts R in four of six sets** (B.1). EK2's lean set (31) already books "Phase 0, BodyMap pre-fit 1.6–3.0" (EK2 §8.5), and CCEK2's set states "R pre-fit counted in EK2's phase 0". B.1 nevertheless adds R (+1.5) to every set and says CCEK2's sum "omitted R". *Repair:* add R only to sets without K2-lean (CCEK3's = CCEJ3's), or strip R from K2-lean and book it once everywhere. Corrected central figures: CCEK1's and CCEK2's sets **189.3** (not 190.8; ≈ 12.6 days at κ 1.6), CCEJ1's **175.9**, CCEJ2's **233.8**; CCEK3's 218.8 stands. The sentence about CCEK2's sum is withdrawn. The order of the sets by cost does not change.
5. **Two numerics settings v7 does not state.** (a) **TF32 off** wherever fp32 carries a closed form: `expm_fixed`'s fp32 path, the compensated decays, C's and the coupling's small solves, EL5's development matrices. TF32 keeps 10 mantissa bits; with it on, the degree-8 Taylor path and TwoSum lose the accuracy their tests assume, silently on one card and not the other. A test `num.no_tf32` asserts `torch.get_float32_matmul_precision() == 'highest'` and `cudnn.allow_tf32 = False` outside the one autocast line (H\*'s convolution included, so marks are identical across hardware classes). (b) **The allocator setting** `expandable_segments` (PyTorch's CUDA allocator option, from memory) in phase 0's `mem.reserved`, because the binding rows (A0, coupling ten groups, chain m = 8) sit within 1.8–3.0 GiB of the trigger and fragmentation is exactly what the 1.05–1.15 reserved factor guesses at.

### 1.2 The split fp64 backward: correct, and it fits

- **`CovPrep`/`CovDown` is the right split** (it is CCEK2 M2's repair) and identity 30′ adds up: CovPrep's adjoint (g_u, g_lev) plus CovDown's (−2φGu, φ²uᵀGu, −s²uᵀGu) gives identity 30. I re-derived the sum on paper.
- **Two implementation notes, neither a defect:** CovPrep returns only the diagonal lev, while (1·k) with J > 1 needs the J × J cross-leverage X̃U. That is computable outside the Function from X̃ and U (both small, [B,7,G,129,J]), so no unpacked Σ escapes. And Sp is the same tensor object saved by both Functions, so it is stored once; `coupling.saved_bytes` over the whole step catches it if an implementation clones it.
- **Memory:** the coupling's ten-group row at B = 48 (15.1–19.5 GiB reserved, ≥ 3.0 GiB with a display, ≥ 4.0 headless) is CCEK2 M5's repaired figure; the backward's unpacked working set (1.8–2.7 GiB) is now its own line, as asked.

### 1.3 Memory headroom on 24 GB

EL1 §3.3 is consistent with CCEK2 M5 and with the files: **every run keeps ≥ 1.8 GiB reserved headroom with a display** (A0 and chain m = 8 through their B = 48 triggers) and **≥ 2.1 GiB headless**. Two additions from this round's files:
- **New-field adders on the binding rows.** EL3 adds +0.4–1.2 GiB and EL2's `complete` +0.25–0.55 GiB to whatever host they ride. On C store on (≤ 18.7 reserved) both still fit (≥ 2.4 and ≥ 3.2 GiB with a display). On A0 (21.4 upper at B = 64) either one crosses the 21.0 display trigger, so A0 + EL3 or A0 + `complete` runs at B = 48. *Repair:* one row each in v7.1's table; the B = 48 rule already handles it.
- The display guard remains a precondition; nothing else binds.

### 1.4 Harness v11: run order, cut trigger, table, fairness

- **Decision-ready table:** consistent with the EK files except the R double count (§1.1 item 4). Re-summing CCEK3's set block by block gives 218.75, matching. Not yet in it: EL2's join lean (19.3, replacing EK4's 13) and EL3–EL6's lean sets; v12 adds them.
- **Run order:** R's pre-fit after phase 0, H\* before its readers, hosted events after the standalone: **right in intent, contradictory in one place** (H\*'s source; item 2 above). EL2's own order (R → H\* → rows → J-a) agrees with v11 once H\*_gate exists.
- **Cut trigger and order:** consistent with EK2's eligibility rule (step 1) and with the EK critics' picks (step 10's illustration matches the three EK critiques). Never-cut list is fair. Nothing favours one design by position.
- **K4 flip check:** the "where it can be read" table answers CCEK2 M8 exactly.
- **Consistency with EL2:** besides the Π route (item 7), v11's registry leaves R8-k "not opened"; EL2 opens it with `marks.his_only` and adds D12–D15. v12 adds those rows.

**Verdict on EL1:** in. **Most promising again** (§3). It unblocks the first home run once v7.1 carries the five repairs of §1.1, all where-list, test or run-order items.

---

## 2. Design by design (EL2–EL6; EL1 is §1)

### EL2: Principle 3 complete at three lines

**Strongest form.** One body map R that is literally an autoencoder of her own frames (identity D1: the pairing term is the decode R† uses), read by every host; his rows stored as readings and decoded by her own generator, so under `complete` no raw feature of his reaches her state, context, key or decoder except through R; the route CCEK3's repair missed (Π into D_θ) found and closed at `strong`; his marks through her body without a new learned head (frozen H\* on R†∘R); three rows booked side by side, none chosen by loss; the strong row identical in tokens to EK4's join.

**Does `complete` fit v7's layout and memory?**
- **Layout:** v7's forward assumes rectangular rows `2 × 7 × (65 + C_ev)`; `complete` is ragged (her 65, his 48; P = 791 / 903). *Repair:* store his rows padded to 65 with 17 dead rows per bin (validity 0, never written, excluded from Π's input and from R†), so P stays 910 / 1,022 in memory and every v7 tensor keeps its shape; the dead rows' W₀ and biases (≈ 15 k) are frozen at zero and not counted. Memory cost against EL2's figure: the map state is unchanged from the raw layout (≈ 0.47 MB per stream), i.e. EL2's "−13 % map state" is not taken. `rows.layout` checks the live-row mask instead of P = 791.
- **Memory:** EL2's +0.25–0.55 GiB for R†'s activations is right in size (2 seats × 7 blocks × 16 modules × 193 values ≈ 43 k per stream-step in bf16, ≈ 0.14–0.3 GB over a 25-step recompute window at B = 64). Headroom ≥ 7.1 GiB with a display on C store off, ≥ 3.2 on C store on, B = 48 on A0 (§1.3).
- **Time:** R† adds ≈ 2.8 M multiply-adds per stream-step to EH1-C's 3.8–5.9 M, forward and backward (gradient flows through frozen G into his stored rows), so EL2's ×1.3–1.6 step time is plausible.

**Objections and repairs.**
1. **R†'s variance is a difference of moments in bf16** (`einsum(q, g*g) − m*m`): catastrophic cancellation, and `decode.var_nonneg` tested at v^z = 0 in fp64 would not catch it in bf16. *Repair:* the centred form Σ_k q̂_k (g_k − m)² in fp32 (G's matmuls may stay bf16); the test runs in the training precision.
2. **q̂ = [o^q]₊ / sum with a fallback to π below 10⁻⁴** gives zero gradient for negative stored responsibilities and a discontinuity at the fallback; Kalman reads of his q-rows are not constrained to the simplex. *Repair:* log the fallback share and the negative-mass share per row group at the gate; alive if both < 1 %; otherwise `q_norm = softplus` (a labelled engineering arm, chosen by the alive condition, never by loss).
3. **The live arm's rule** (inclusion order makes `complete` the live arm) is CCEL3's; from my angle all three rows are booked and priced, so nothing is lost either way.
4. **R pre-fit price** (0.6 here, 1.5 in EL1, 1.0–2.0 in EK2): one phase-0 figure (§1.1).

**What it learns across gaps:** nothing new; R, R† and H\*∘R†∘R are stateless; his reading rows relax with C's prior like every row. Carry only; blind cell booked once at `complete`.

**Budget (EL2's):** full ≈ 50 data-centre (65 / 80 / 100 home h; ≈ 3.3 days at κ 1.6); **lean ≈ 19.3** (25 / 31 / 39 h; ≈ 1.3 days), which replaces EK4's join lean (13) at +6.3 for the `complete` row.

**Verdict:** in. **My second training pick** (§5): it is the first-wave route to Principle 3 done right, at EH1-C's memory class.

### EL3: her own acts, through an efference copy

**Strongest form.** The first entrant that generates her acts: a self-prediction head that issues a command in her own body's coordinates and renders it through her frozen generator; the act returns as hers by von Holst's two paths (efference record, reafference residual); ϑ_N gets its first site on the write of her own rows, with the act itself blind to ϑ; the record's "off" form of `seek.forecast` becomes computable (D, both computation rows pass the no-effect test) and is wired to nothing; `self_nonarrival` gets a meaning; v6/v7 is reproduced bit for bit at ϑ = 1, x^cd = 0. Gradient-split by construction (r under sg; EL3 quantities enter v7 under sg), so it cannot destabilise v7's training.

**Can it be coded on v7's interfaces?** Yes, beside v7 (`act/` reading v7's r and writing y_own, x^cd): it needs only `map_step` to accept her written frame and 113 more `build_x` inputs, plus `read_at_prior` (line (3) at W₀, Λ₀). The hosted display is owed (CCEL1).

**Objections and repairs.**
1. **Exposure bias runs through v7, not only through the 0.8-s ring.** Objection 2's repair argues compounding is bounded because "v7's read does not read the ring". But live, v7's her block of x and her rows' writes take her own emitted frames, so a closed loop runs through v7's state over seconds to days; in training v7 never sees generated frames of hers (stage B is teacher-forced). And on Seamless his frames answer the recorded person, not her generated acts, so no recorded data can train the closed loop. *Repair:* (a) extend `el3.closed_loop` from her act statistics to v7's state drift and to v7's forecast of him over 60 s with her seat generated and his recorded, labelled "open-loop data, closed-loop use; his frames do not respond to her generated acts"; (b) a scheduled-sampling arm at stage B on her **context inputs** only (x's her block and x^cd from generated frames with ramped probability; targets stay recorded), chosen by Rule A on free-running self-likelihood like `ring_src`.
2. **The frozen-v7 path (stage A) needs trained v7 checkpoints** (C and C with `key = inverse`), so EL3 cannot run before P1's and the join's full runs. *Repair:* none needed; the budget and run order say "second wave, after the join's full runs", and the cut rule should list it there.
3. **Unfloored learned log-variances** (ŝ, ŝ^y) in a Gaussian self-likelihood: the standard collapse on near-deterministic channels (presence-gated face rows, word emissions). *Repair:* a softplus floor on each log-variance (an engineering constant, logged), as v7's heads have.
4. **Two passes of v7's read per step** (act and twin at the population map) plus four under strict K4 readings: the twin's read attends over the ring/store a second time. EL3's +15–30 % step time may be +25–45 % with the store on. *Repair:* phase 0's κ̂ with `acts = efference` and the store on.
5. **Memory on A0** crosses the display trigger (§1.3).
6. **ϑ draws bias her rows' writes** (y° = ỹ° − (1−ϑ)(…)) while her forecasts are scored on ỹ°; at ϑ < 1 D_θ must learn to undo a drawn offset. Labelled proxy; harmless to stability (no gradient through the offset). *Repair:* report L_pred per ϑ cell beside the nest.

**What it learns across gaps:** nothing (the ring is masked at a gap); after a gap her act reads v7's post-gap state. Under the synthetic gap law, EL3 is v7's cell with `acts = efference`.

**Budget (EL3's):** ≈ 36 data-centre (≈ 58 h, 2.4 days at κ 1.6); lean ≈ 10 (≈ 16 h). Right in size. Second wave only (needs trained hosts).

**Verdict:** in. **Boldest** (§3).

### EL4: body variables to regulate, learned by prediction

**Strongest form.** A bounded, two-rate body step whose balance point ι/(ι + ℓ) moves with context; a deficit that is exactly zero at satiation and reaches only a read query and a precision gate, never a write or the context (I23, D6); his body read through her law with her law never trained by his frames; an honest table of what Seamless can and cannot train; nothing named; ≈ 0.1 M parameters; cheapest new field to test (lean ≈ 9 data-centre).

**Can it be coded on v7?** Standalone (J-b1): yes, v7's reader without the map plus `body_step`. Inside the chain (J-b2): one addend to the read key's scores before the sparsemax, the precision gate on the variance, δ¹ into Π; v7's interface already has every hook. It should take v7's TwoSum with an fp32 carry, not v6's bf16 carry (§1.2 of EL4 still cites v6's).

**Objections and repairs.**
1. **Slow rates are frozen at initialisation by the sigmoid.** Rates are r_b σ(·) with r_b = 1 s⁻¹ and initial time constants 30 s – 1 h, so the pre-activations sit at about −3.4 to −8.2, where σ′ ≈ 3·10⁻² to 3·10⁻⁴. The gradient to a one-hour rate is about 10⁻³–10⁻⁴ of a fast one's; "slowness is learned, not imposed" fails in practice. *Repair:* parametrise the rate in log space, k = exp(log r_lo + (log r_b − log r_lo) σ(x)) with r_lo the slowest representable rate (an engineering constant, logged with its bite). Every timescale then gets the same relative gradient.
2. **Dead variables and the satiation trap.** ζ reaches the loss only through δ; a variable whose anticipated value stays ≥ ξ has no gradient at all (dead), and one that never reaches ξ is a generic latent (O4). EL4's repairs (the leaky ramp annealed by 15 %, the [1 %, 99 %] satiated-share alive check, the ξ_max = 0.5 arm) are the right ones. *Add:* initialise ζ at the rest balance MLP_b(0) (the file does not state ζ's initial value), and report dead variables by count, never re-drawn silently; n is re-chosen by Rule A only at gate scale.
3. **The precision gate is unbounded** (σ² ⊘ (1 + softplus(W_π) δ)): a large W_π collapses the variance on unsatiated frames, and the Gaussian NLL then spikes. O19's argument (NLL punishes over-confidence) holds at the optimum, not during training. *Repair:* apply v7's variance floor **after** the gate, and cap the gate factor (≤ 16, an engineering constant whose bite is logged).
4. **Gap steps and invalid frames share an input.** A gap step feeds m = 0 everywhere, which is also what a frame with nothing valid of either person feeds; MLP_b(0) is then both "absence" and "nothing seen". *Repair:* the gap flag as one more input bit to MLP_b (it is already in v7's inputs), so the rest rates are learned on gaps only.
5. **CCEL2's question (EL4 §14): does the ring attention over W = 600 need chunking?** No. ζ's step never reads the read, so ζ and δ for a whole chunk come from one cheap sequential scan; all 600 queries then attend to the ring in one banded batched product ([B, L, L + W] scores ≈ 92–184 MB per chunk in fp32, recomputed). The ring carries the previous chunk's 600 frames (≈ 20 MB).

**What it learns across gaps:** the rest balance and rest rates (from gap steps only, about one chunk in four), and how much of ζ survives short gaps. With slow-but-sub-day rates, most drawn gaps (geometric median 930 s; many hours long) relax ζ fully to rest, so the carry it learns is mostly "short gaps". The Δt-shape is exponential by construction; `body_gap` {rest, held} is drawn; the blind cell is booked.

**Budget (EL4's):** full ≈ 32 data-centre (≈ 53 h, 2.2 days); **lean ≈ 9** (≈ 14 h, 0.6 days). Right; memory wide (standalone ≥ 12.7 GiB headroom; J-b2 ≥ 5.0).

**Verdict:** in. The cheapest adder of any new field.

### EL5: time as a path

**Strongest form.** A linear CDE whose transition is driven by both people's increments, typed clocks (observed time, per-group validity time, lived change, boundary count) and the operator's absence clock as the only door for absence length; skew generators on signed channels and dissipation only on monotone ones, so the state is a contraction for every path (P2); order in one layer (P4); a gap as two rectilinear sub-steps, with a Δ-independent boundary transfer that is learnable under the synthetic gap law (E4); the clearest statement in the line of what elapsed time can and cannot teach (E1–E3); no stored signature; a chunkwise scan.

**Objections and repairs.**
1. **The per-frame exponential's accuracy is not bounded by "the caps".** The file says per-frame norms are ≤ ¼ after the caps, so fp32 degree 8 with s = 3 suffices. The caps bound generator **entries** (r_max = 20 per entry, so ‖A_k‖ can reach ≈ 20 · 32), and the signed increments u = η ν P Δȳ are unbounded at singular-evening "off" (P is learned). ‖G‖ can then exceed what s = 3 covers; the truncated Taylor product of a skew G is no longer orthogonal, P2's contraction is lost numerically, and the error compounds over a life. *Repair:* s from ‖G‖₁ per frame (as the gap path already does), bucketed into a few compiled values (s ∈ {3, 6, 10}), with the share per bucket logged; `path.contraction` run in training precision on paths with large signed jumps. This keeps "off" faithful (no cap on the moment).
2. **Under `gap_grad = through`, the absence step's gradient into the clock generator scales with κ** (up to 86,400 s at one raw day): the Fréchet derivative of e^{κÂ_c} carries a factor κ, and any skew part of Â_c turns into a rotation phase of thousands of radians. One gap sub-step can then dominate the global gradient-norm clip for a whole step. *Repair:* clip the gradient per absence sub-step (a backward hook on Â_c's contribution, scaled to the median frame-step norm), and log the gap sub-steps' share of the gradient norm per `gap_grad` cell. `stopped` needs nothing.
3. **TF32 must be off** for the 33 × 33 products (§1.1 item 5); bf16 never inside the exponentials (the file already keeps them fp32).
4. **The scan composes matrices where a loop would compose vectors.** Composing (E, w) pairs costs 33³ per compose per head; once the per-frame exponentials are batched, applying them sequentially within a 50-frame segment costs 33² per frame. *Repair:* apply sequentially inside segments (the scan only for latency, if ever); keep `path.scan_equals_loop` as the test.
5. **κ̂_path may be below 1.3.** Small fp32 dense products without TF32 run at full non-tensor-core fp32 rate on GA102/AD102, which matches or exceeds an A100's; the home card may be relatively cheap here. Phase 0 decides.

**What it learns across gaps:** E2 is right as a training argument: under the synthetic law the population optimum is Δ-flat, so carried content becomes clock-inert (`through`) or sits in the initialised slow spectrum (`stopped`); the boundary transfer e^{Â_b} is the one thing about gaps it can learn from data. Blind equals stopped (P5), so blind stays a baseline.

**Budget (EL5's):** lean ≈ 26.4 data-centre (≈ 42 h, 1.8 days); joins +15.6. Memory 8–13 GiB reserved, wide.

**Verdict:** in. A strong second-wave candidate; its J-p2 (the chain on lived time) is the cheapest way to give v7's chain a boundary transfer.

### EL6: a memory whose weights learn during the conversation

**Strongest form.** TTT made safe on the home card: one closed-form inner gradient through a two-layer tanh memory (no double backward), a normalised step, a box on W − W₀, exact per-unit decay toward the meta-learned W₀ over any Δt; the inner loss's per-channel weights learned, the inner loss never added to the objective; the linear corner is exactly S's GDN-λ corner, so the decisive test (`f = linear` at equal parameters) is booked; ≥ 7 GiB headroom at B = 64, no fp64.

**Objections and repairs.**
1. **The inner step is two to three orders of magnitude too small to learn anything during the conversation** (the central trainability finding of this round). At a Xavier initialisation with 14 live writers (`chk.py`, made-up values, not evidence):
   - the normaliser 1 + Σ_i(‖h^i‖² + 2‖W̄₂‖²_F) is ≈ 4,900, dominated by the 2‖W₂‖²_F term, which bounds the W₁ block's curvature through the **Frobenius** norm; the operator-to-Frobenius ratio of a random 130 × 256 W₂ is ≈ 0.02, so the bound is ≈ 50× loose there, and ≈ 1,400× the W₂ block's actual Gauss–Newton curvature;
   - the raw per-tensor gradient has Frobenius norm ≈ 24–27, so clip_ε = 1 **binds on every step**, not on < 1 % (the file's own alive condition fails at initialisation);
   - so each step moves each tensor by ≤ 2·10⁻⁴ in Frobenius norm, against ‖W₀‖ ≈ 17, and η̄ ∈ (0, 1) cannot compensate. The memory stays at W₀; objection 3's "reduces to its corner" becomes a property of the normaliser, not of the data.
   
   *Repair (all in line (2)'s where-list):* (a) **normalise per block**: the W₂ block by Σ_i‖h^i‖², the (W₁, b₁) block by Σ_i ρ̂² with ρ̂ an upper estimate of ‖W̄₂ diag(1 − h²)‖₂ (a carried, no-gradient power iteration on W̄₂ times a safety factor 1.25), with η̄ ∈ (0, 1/3) so the summed blockwise step still contracts the linearised innovation; (b) **clip the normalised step, not the raw gradient**, at ε_rel·‖W₀‖ per tensor (ε_rel a logged numerics constant), so the clip is a backstop; (c) log the effective step ‖ΔW‖/‖W − W₀‖ and the innovation reduction per step at the gate, with the alive condition "clip binds on < 1 % of steps" kept. `ttt.bounded` and the box are unchanged. The display gains no token beyond the where-list.
2. **The normaliser's display and code disagree:** the display sums over writers in 𝒲_t; the code sums ‖h‖² over every gathered writer (dead ones included) and multiplies the W₂ term by J_live. *Repair:* one rule (live writers only), tested.
3. **Outer gradient through 600 inner steps.** With the repaired, larger steps, ∂W_t/∂W_{t−1} = ρ(I − ηH) is a contraction on the Gauss–Newton part, but the residual-curvature term at singular-evening "off" is covered only by the clip. *Repair:* keep `ttt.jac_norm`, and add it to the gate's alive conditions (spectral norm ≤ 1.05 on the logged power iteration).
4. **Meta-credit ≤ 60–120 s** (objection 4): correctly labelled.

**What it stores across gaps:** the fast network's departure per hidden unit, decayed by per-unit rates; Δt-shape exponential by construction; function retention mixes first- and second-order terms in the shrink factor (labelled). Carry only.

**Budget (EL6's):** full ≈ 35 data-centre (≈ 56 h, 2.3 days); **lean ≈ 18** (≈ 29 h, 1.2 days). The repair adds one power-iteration matvec per step (negligible).

**Verdict:** in, conditional on repair 1 before any gate: as written it would be trained, cost 18–35 data-centre hours, and report "reduces to GDN-λ" for a numerical reason.

---

## 3. Most promising and boldest

- **Most promising: EL1 (code base v7).** It is still the only trainable whole: every hosted setting behind one interface, the split fp64 backward right, memory reconciled in both columns, and the ten items resolved in value. What remains (§1.1) is five where-list, test and run-order items. Among this round's other files, **EL2** is nearest to training: no fp64, EH1-C's memory class, a lean set of 19 hours, and it makes the strong form honest.
- **Boldest: EL3.** It is the first entrant with her own acts: it gives ϑ_N a site, makes the record's direct effect computable, and turns the face into something she produces. From my angle it is also the hardest to train faithfully, because its use is closed-loop and every recording is open-loop (objection 1). Runner-up: EL5 (typed time as a path, the only design that can learn anything about a boundary under the synthetic gap law).

---

## 4. Joins and special cases (each at most three equations)

1. **EK4's join ⊂ EL2 at `rows_other = raw`** ((3·p) ≡ (3·i), `rows.raw_is_ek4`); **EL2 `complete` on v7 with padded rows** (§2, EL2): three lines (593 / 512), no layout change in v7's tensors.
2. **EL6 × EL2 `complete`:** EL6's inner targets y^i take his reading rows (48 + 17 dead) instead of his raw rows; three lines, none changed. The output width per bin falls from 130 to 113, W₂ shrinks. Trainability gain: his half of the inner loss is in R's units (decode-floor-limited), so ω's channel weights are comparable across persons.
3. **v7 S at S ≡ 0 = EL6's linear corner** (GDN-λ; `nest.gdn_lambda`): a special case, one code path.
4. **J-p2 (EL5): v7's chain on lived time** (332 tokens primary; three lines with momentum): Metzler kept, v7's `expm_fixed` unchanged, its fp64 gap bucket reused, and a Δ-independent boundary factor the clocked chain lacks. v7's chain primary is its special case (only the clock channel moves). **The cheapest new-field join to train** (one gate and one full run, ≈ +8 data-centre).
5. **J-b2 (EL4): the body in the chain**; v7's chain primary at W_Q = W_π = w_δ¹ = 0.
6. **v7's gap-blind cell = EL5's κ ≡ 0** only at floor "none" with the floor on the real Δ (P5 and v7-9 agree); both are the constant-Δt limit of their clocked forms.
7. **EL3 beside the v7 join with EL2's `strong`:** not a join in the count (EL3's lines sit beside); his frames reach her act only through R. Trainability: stage A on the join's frozen checkpoint, one run.

**Refused:** EL4's deficit as EL6's read query (body step + inner loss + update + read: four lines); EL5's signed channels in the chain (positivity breaks; EL5 refuses it too); EL3 × EL4 with δ⁰ at ϑ_N's site written as one setting (act + re-entry + body step + read: four lines unless CCEL1 rules the act a read head; then three, and it belongs in EM).

---

## 5. Training picks for the home desktop (proposed, not decided; the final set is the operator's)

From all rounds since EA, three designs on one code base, so every comparison is paired by stream and seed:

1. **The map family on code base v7(.1) with EH2 inside** (EF1 → EK1 → EL1; P1 + P2). The base; every other pick nests in or shares its runs.
2. **EL2's Principle-3 join, lean, all three rows** (weak, `strong` with the Π mask, `complete` on padded rows), on one frozen R. It replaces EK4's join lean: same memory class, the strong form without the Π leak, and the first row in which nothing of him is stored raw.
3. **EK2's coupling, lean, hosted** (`cov_per = person`, strong form on the same R): the second host of R, so the strong form is compared across two hosts; small (≤ 16.6 GiB reserved), the lean Σ in fp64 only per person.

R is booked once (1.5 central); K2-lean is counted without its own pre-fit; EL2's lean without its R (0.6).

| Block | Data-centre, low–high (central) |
|---|---|
| H harness items; E₃′ evaluation | 10.9–21.5 (16.2); 10.4–20.5 (15.5) |
| P1 map family on v7 (store gated, blind cells) | 43.6–80.5 (62.0) |
| P2 EH2 | 30.6–54.8 (42.7) |
| R pre-fit, once | 1.0–2.0 (1.5) |
| EL2 join lean without R; e^him | 13.5–25.2 (18.7); 0.1–0.3 (0.2) |
| EK2 coupling lean without R, with `CovPrep`/`CovDown` | 21.5–43.5 (30.5) |
| Events gates g4; K4 flip passes | 5.3–9.4 (7.35); 0.2–0.6 (0.4) |
| **Set total** | **137.1–258.3 (195.1)** |
| **Home, central at κ = 1.3 / 1.6 / 2.0** | **254 / 312 / 390 GPU-h** |
| **Days on the home card** | **10.6 / 13.0 / 16.3**; full span 178–517 h (7.4–21.5 days) |

Priced alternatives (none chosen):
- **Without the coupling** (its gate g3 instead): 119.1–219.2 (168.5); **9.1 / 11.2 / 14.0 days.**
- **EL6 lean in place of the coupling lean** (after EL6's step repair; coupling gated): 131.6–244.2 (186.5); **10.1 / 12.4 / 15.5 days.**
- **Adders:** EL4 lean +9 (+14 h, 0.6 day); J-p2 (EL5's chain on lived time, gate + full) ≈ +8 (+13 h); EL5 lean +26.4 (+42 h, 1.8 days); EL3 lean +10 (+16 h; second wave only, after the join's full runs); H\*_gate +0.5–1.0 if J-a's gate runs.

**Run order on the card** (inside v11 B.3 with §1.1's repairs): phase 0a (≈ 3–4 home hours) → GRU gate → the map family's gate → **first full run (C/slot)** while phase 0b codes and tests R, the coupling Functions and the events head → R's pre-fit → H\*_gate → join and coupling gates → freeze → full runs → evaluation, the flip check on every full-scale choice.

**Why these three, from my angle:** all three fit 24 GB with ≥ 3 GiB reserved headroom with a display (A0 aside, handled by its trigger); only one holds fp64 state, in its lean form; none needs a fused kernel or a closed loop; two share one hash-checked R, so the strong form is the same object in both. The new fields not picked are priced; EL4 and J-p2 are the cheapest adders.

---

## 6. Slots for round EM (a deepening round)

### 6-designer version (3 critics)

| Slot | Deepens | Task |
|---|---|---|
| **EM1** | EL1 | **Code base v7.1 and harness v12, one file:** §1.1's five repairs (staged phase 0a/0b; H\*_gate and the run order; the overlap whitening in (1·k) and (2·k) with `overlap ∈ {identity, schedule}` and owner-reference flags for `host.ek3` and `coupling.ek2`; the table without R double-counted; `num.no_tf32` and the allocator setting); EL2's Π mask and one summaries rule in the strong form; `complete` hosted on padded rows; interface items for the new fields (EL5's `metzler = False` and gap sub-steps; EL6's `second = ttt`; EL4's key addend; EL3's `act/` beside); new-field memory rows on A0; the table re-summed with the EL critics' sets in both columns, none ranked. |
| **EM2** | EL2 | **Principle 3 complete, codable:** padded layout; R†'s variance centred in fp32; the q̂ alive rule; one R price from a phase-0 plan; the coupling's `complete` with J-a strong written as hosted; the decode floor computed before any host run; the fidelity ruling applied as CCEL3 gives it. |
| **EM3** | EL6 | **The inner step that can learn:** blockwise curvature normalisation with a carried power iteration, the clip on the normalised step, the normaliser's one rule, `ttt.jac_norm` as an alive check; EL6 × EL2 `complete`; `inner_batch` tolerance rule; the `f = linear` comparison kept decisive. |
| **EM4** | EL4 | **The body, trainable:** log-space rates, ζ's initial value, the gate cap and variance floor, the gap bit, dead-variable reporting; J-b2 written on v7 with TwoSum; `body_input = reading` on one R; the EL3 join's count stated (three or four lines). |
| **EM5** | EL3 | **Her acts on v7:** the hosted display and its count; the closed-loop drift through v7 (state and his forecast), the context-level scheduled-sampling arm; log-variance floors; stage A after the join; `twin = need_free` if EM4's body is available, wired to nothing. |
| **EM6** | EL5 | **Time as a path, numerically safe:** dynamic squaring per frame with compiled buckets; the per-sub-step gradient clip under `through`; J-p2 hosted in v7 with the passivity re-run; the sequential-apply segment; κ̂_path planned for phase 0. |

### 2-designer version (1 critic; applies if EM starts after 2026-12-23 03:00 KST)

| Slot | Deepens | Task |
|---|---|---|
| **EM-a** | EL1 + EL2 | **Code base v7.1 and harness v12 with Principle 3 complete inside:** §1.1's five repairs; EL2's Π mask, padded `complete` rows, centred decode variance; the table re-summed with the EL critics' picks in both columns and days; this makes the three picks of §5 codable and booked. |
| **EM-b** | EL6 | **The test-time memory with a step that can learn** (EM3's task), hosted as `second = ttt` on v7.1, priced on the card, with EL6 × EL2 `complete`. Chosen over EL3–EL5 because it is the cheapest new field that fits the card with ≥ 7 GiB headroom, needs no fp64, no closed loop and no second-wave checkpoint, and its decisive comparison (`f = linear`) is already booked. |

**One critic:** trainability and equations together, with the principles checklist; counts first; §1.1's items and CCEK2's M1–M9 as standing checks.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
