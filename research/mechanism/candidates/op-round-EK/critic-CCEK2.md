# Critique CCEK2: trainability and implementability on the home card (round EK)

Critic CCEK2, round EK. My angle (00-brief.md, Critique table): whether EK1 can be coded directly with every hosted setting and fits a 24 GB card with headroom; input validity; what each design learns across gaps; gradient flow and stability; GPU-hours in both hardware classes; and whether EK6 is sufficient, fair and consistent with EK1–EK5 **as actually written**.

**Read:**
- the EK brief; the last section of `problem-core-operation.md` (the decision of 2026-12-21); the repository `brief.md`; the summary of `report.md`, its open list and Report 135;
- EK1–EK6 in full where they bear on code, memory, numerics, budgets and the harness, and their count sections;
- the EJ parents through the EK files' objection tables and count tables; `critic-CCEJ2.md` in full; `critic-CCEJ1.md` (counts, joins, picks, slots) and `critic-CCEJ3.md` (outline, rulings as the EK files quote them);
- `training/data/README.md` and `loader.py`, for shapes only. **No data was opened.**

**Private checks** in /tmp/claude-0/CCEK2/ (numpy; arithmetic on made-up values; **not evidence**):
- `mem.py`: packed and unpacked fp64 Σ sizes, saved bytes under two-level checkpointing, and a traffic estimate per optimiser step for the ten-group coupling;
- `carry.py`: the compensated per-frame decay over 36,000 fp32 frames, with the carry stored in bf16 (EK1's choice) and in fp32;
- a set-summing script for §5.

Terms:
- **Data-centre** means A100-80G-class GPU-hours.
- **Home** means one 24 GB RTX 3090/4090-class card: data-centre × κ, with κ = 1.3 / 1.6 / 2.0 (1.6 central) until phase 0 measures κ̂ per run type.
- **Days** are home hours ÷ 24 at continuous running.
- Hardware figures I quote (fp64 at 1/64 of fp32 on GA102/AD102; ≈ 0.56 / 1.3 / 9.7 TFLOP/s fp64 for 3090 / 4090 / A100; ≈ 0.94 / 1.0 / 2.0 TB/s; ≈ 99 KB shared memory per block on GA102/AD102) are from memory, as published by the vendor; phase 0 replaces every one of them.

---

## 0. Equation counts first, and longer or shorter than the EJ parent

| Design | Equations | Tokens (CCEH1's script, as each file reports it) | Against its EJ parent |
|---|---|---|---|
| **EK1** code base v6 | 3 per setting, 12 settings | own lines identical (S 273, C 354, cause, vol, td-spread, td-C, vol × td 297, cause × td 315); hosted coupling 366 raw (EJ2's lines as written); chain with momentum 321; **new `key = inverse` 500 (C) / 419 (S)** | **own lines =; longer where it hosts** (coupling +6.7 %, momentum +0.9 %); all blocks +12.5 % with the new setting, +1.0 % on EJ1's blocks |
| **EK2** coupling, exact | 3 | 367; inverse arm 514; J-a 422 | **longer, +1.9 %** (the block write); inverse +6.6 %; J-a new, no line added |
| **EK3** events, scoped | 3 | 268; hosted 354 / 273; join 491 / 410 | **identical (0.0 %)** |
| **EK4** second order | 3 | 401; join 485 (C) / 404 (S) | **standalone identical; join shorter, −1.2 % / −1.5 %** |
| **EK5** chain | 2 (3 with momentum) | primary 245; with momentum 330; chain × td 296 | **primary and chain × td identical; momentum +4.8 %, longer** (w written into the line) |
| **EK6** harness v10 | exempt | — | — |

- Every design stays at three equations, learned and unnamed. **No design is out.** Every objection below has a repair that keeps it short, learned and unnamed.
- **One count needs fixing across files:** the same join (`key = inverse` on C) is printed as 500 (EK1), 491 (EK3) and 485 (EK4). The difference is how R is displayed (EK1 carries v and the normalised precision; EK4 dropped ρ_ℓ). *Repair:* v6.1 displays R once, in EK4's form, and every file quotes that one figure. This is bookkeeping; it is CCEK1's to re-derive.

---

## 1. Binding findings for the code base and every hosted file (M1–M9)

### M1. EK1 is not yet codable "as written" with every hosted setting: the six files disagree on ten interface items

EK1 freezes v6 and declares "the owner's file governs" (§9). The owners (EK2–EK5) and the harness (EK6) were written in parallel. Laid side by side, they disagree on the following, each of which a bit-for-bit test would catch at phase 0:

| # | Item | EK1 (host) | Owner / harness | Repair (one value in v6.1; never a switch) |
|---|---|---|---|---|
| 1 | **`nonarrival` code position** | one three-valued code {⅓, ⅔, 1} in **sub-row 2** for the map family (C's sub-row 1 is `hold_stat`) | EK3 and EK6: nested sub-rows, **sub-row 1 = mark, sub-row 2 = clock**; EK6's table puts the hosted J2 mark in sub-row 1 | **EK6's hosted row collides with `hold_stat` on C.** v6.1 keeps EK1's three-valued code in sub-row 2 for the map family, the nested form for the standalone event model, `rows.u` mapping both; EK6 corrects its §3.3 sub-row table |
| 2 | **`zf` signature** | four positional + **two** keywords (`m`, `scale`); `w_alea` computed outside | EK6: four positional + **three** keywords (`nrm`, `m`, `scale`) | EK6's own rule ("the harness follows the code base"): take EK1's; `zf.signature` tests EK1's form |
| 3 | **`za_floor` values** | {row, model} | EK6 Rule A: {predictive, model}, tie "predictive" | rename in EK6 to {row, model}, tie `row` |
| 4 | **Event-row target and clamp** | share n/N; evidence × N/N_h; hard clamp, ε = 10⁻⁴ | EK3 (owner): **share ratio (n/N)/p̄_m**, evidence × n_eff = Np̄/(1 − p̄), **leaky clamp**, ε = 10⁻⁵; EK2's J-a uses EK1's raw share | adopt EK3's in v6.1 and in J-a. Trainability reason: a hard clamp gives **zero gradient** wherever μ^ev leaves [ε, 1 − ε], which is likely at initialisation on rare marks (p̄ ≈ 0.002 in the one-frame bin); the ratio target has mean 1 and the leaky clamp never stalls |
| 5 | **`self_nonarrival`** | drawn ½ / ½ **per stream** | EK3: a **run-level gate arm** (hosted starting value "written") | one form: EK3's (run-level, reported); v6.1 drops the per-stream draw, so the cells are not split twice |
| 6 | **The shared reading R** | d = 32; W_q 128 × 96; ring 96 fp16 per seat; "16 → 128 → 65 per module" in one sentence and 202 k parameters (a 32-input G) in another | EK2: d = 32, L_pair with σ²_k, `reading_grad = pair_only`, `body_map = frozen` pre-fit; **EK4: d_R = 16**, L_pair in ϖ form, `inverse_grad = self`, `R_train = pre` | **one d, one L_pair, one rule.** EK4's case for d = 16 (Σ memory) is void once EK2's P_R ∈ ℝ^{16×32} sits between R and the regressor (x stays 129 wide either way). EK4 itself says the host's contract wins. So: **d = 32, EK4's ϖ-form L_pair (no extra σ²_k), pair-only gradient, pre-fit and frozen**; one module path (`harness/reading.py`); `reading.shared` ≡ `R.shared_identity` |
| 7 | **κ_t under `ctx_other = inverse`** | his components zeroed, hers kept | EK4 (owner of the rule), EK3: his VAD and turn one-hots zeroed, her VAD and both presences kept; **EK2: κ_t zeroed entirely** | EK2 follows EK4's mask; one function, `p3.kappa_inverse` |
| 8 | **His embedding e^him under `ctx_other = inverse`** | not mentioned | EK4: recomputed by E_in with his face, head, voice and Mimi inputs absent, his words kept | v6.1 must host it, or `p3.ctx_inverse_eh1` fails on the Mimi route; add to `build_x`'s inverse branch (+1 E_in pass for his seat, small) |
| 9 | **`mom_scale = share`** | m̄ ⊘ ⟨m̄⟩_g, the whole mask, no floor | EK5 (owner): **w = η̄ ⊙ v̄ ⊘ ⟨v̄⟩_G**, validity only normalised, K4 and `self_write` pass through, floor ¼ | v6.1 hosts EK5's w; test `chain.ek5` (EK5 asks for it by name) |
| 10 | **Coupling lines hosted** | EJ2's pooled lines (366) | EK2: block form, `writers = each` as main (367) | v6.1 hosts EK2's `CouplingStep` with `pooled` as its J = 1 corner (`coupling.ej2_pooled`); EK2 already offers the fallback if v6 freezes first |

Also smaller: **r_max moves** (EK1: a log only, "no longer moves r_max"; EK5: "if > 1 % above 0.9 r_max, r_max moves for every setting") — one rule, EK1's (a fixed constant; the share is an alive check); **five definitions of `gap_carry = blind`** (EK1 a learned scalar Δt per setting; EK2 σ(b_gap) per bin; EK3 τ_g scalar; EK4 per-dimension retentions; EK5 T_blind per row group) — see M7; **route and test names** (R7-ε in EK6 = R7-e in EK2; R8-k = R8-hi; `guard.R_doors` = `guard.reading_callers` = `guard.reading_shared`) — one alias table in EK6, as v10 already does for v9's names; **K4 schedule** (EK2 §7.2 cites a ruling against confining strict readings to the last 20 %, while v10 and every other file keep the K4 phase) — EK2 follows v10's phase, or the coupling is not comparable to its comparators.

**Verdict on "frozen and codable directly":** v6's own lines, primitives and tests are codable; the hosted settings are not yet, because ten interface items differ from their owners. None needs a new line. *Repair:* a short **v6.1 reconciliation** (one page of where-list values plus `coupling.ek2`, `chain.ek5`, `host.ek3` bit-for-bit tests against the owners' reference forwards) before phase 0. Until then, phase 0 will report those settings "not the owner's setting" under EK6's own rule.

### M2. The coupling's fp64 step: three implementation traps in the packed backward

The packed-Σ idea is right (CCEJ2 K3), and EK1's identity 30 is correct (I re-derived the adjoints: ū = g_u − 2φGu, λ̄ = g_lev + φ²uᵀGu, π̄̄ = −s²uᵀGu, Σ̄̄ = G + ½(ūxᵀ + xūᵀ) + λ̄xxᵀ, x̄ = Σ̄ū + 2λ̄u). As written, three things would break it:

1. **EK1's `CovStep` takes π̄ as an input, but π̄ depends on the leverage it computes.** The evidence π̄ includes ς (the learned or dilute singular-evening weight), and EJ2/EK2 form ς and the cap H_ℓ against (Γ̄, Σ̄), i.e. from lev = x̃ᵀΣ̄x̃. So either lev is computed a second time outside the Function (on unpacked, autograd-tracked Σ̄) or the Function cannot be called. *Repair:* split it into two Functions that each save only packed Σ_{t−1}: `CovPrep(Σ_{t−1}, Σ₀, x̃, a) → (u, lev)` and `CovDown(Σ_{t−1}, Σ₀, x̃, a, π̄) → Σ_t`, the second recomputing Σ̄ and u. Cost: one more recomputed matvec (≈ +4 % on the step). Identity 30 splits cleanly at lev.
2. **EK2's forward as written saves the unpacked Σ̄ anyway.** `Sb = W.pull_cov(unpack(Sp), …)` and `SX = einsum(…, Sb, X.double())` run **outside** `CouplingStep`, under autograd, because lev feeds the evidence and the cap. Autograd then saves Σ̄ (and possibly unpack(Sp)) at full size every step: 0.45 GB per tensor at B = 48 (0.60 at 64). Inside a 10-step inner segment that is **+4.2 GiB (Σ̄ only) to +8.3 GiB (both)** at B = 48 (`mem.py`), which pushes the "B = 48 expected" row (13–16 GiB) to 17–24 GiB: no headroom, possibly OOM. *Repair:* as 1: the pull, SX and lev move into `CovPrep`; `coupling.saved_bytes` must be run on the **whole step** (every saved tensor of the coupling module), not on the Function alone.
3. **Packed-storage adjoints carry a factor 2 on off-diagonals.** Gradients with respect to a packed upper triangle are G_ij + G_ji = 2G_ij off the diagonal; converting an incoming packed gradient to a symmetric G halves them. A mismatch is silent in a test that compares against "autograd through the unpacked forward" if the reference does not pack too. *Repair:* `coupling.cov_backward` runs `gradcheck` on the Function **with packed inputs and packed outputs**, end to end, in fp64.

**Also the step is bandwidth-bound, and a fused kernel would halve the home price of the main arm.** A naive PyTorch implementation materialises 4–6 full-size fp64 Σ tensors per frame (unpack, pull, outer product, downdate, pack). My estimate (`mem.py`, B = 48, forward + two recomputes + backward): ≈ 10 s per optimiser step of Σ traffic on a 3090/4090 against ≈ 5 s on an A100 (κ ≈ 2.0 from bandwidth alone), plus ≈ 1–2.4 s of fp64 arithmetic at home (≈ 0.14 s on an A100). That matches EK2's κ 1.7–2.9 (central 2.3). **A fused kernel that holds one packed Σ (8,385 × 8 B ≈ 67 KB) in shared memory per (stream, bin, group) and does pull, matvec, leverage and rank-1 downdate in place** reads and writes each Σ once per frame: ≈ 1.5 s per step of traffic at home. *Repair:* EK1's stage-C plan for the chain (EK5 §8.2) applied to the coupling: the PyTorch `CovPrep`/`CovDown` as the reference, a Triton kernel built only if phase 0's κ̂_coupling > 2.0, `cov.fused_parity` as its test. No budget should assume it.

### M3. Compensated slow decays: the bf16 carry fails the file's own test at year-scale rates

EK1's `comp_add` (Fast2Sum, the carry stored in **bf16**) is the right idea, and EK1 says "a rate of a month or a year decays the same whether it is applied frame by frame or in one step". My check (`carry.py`, 36,000 fp32 frames against the exact decay, value read as x + c):

| Rate | bf16 carry, relative error on the decayed amount | fp32 carry |
|---|---|---|
| 1 / 3 days | 1·10⁻⁷ | 8·10⁻¹⁰ |
| 1 / week | 1·10⁻⁶ | 2·10⁻⁸ |
| 1 / 40 days | 2.8·10⁻⁴ | 5·10⁻⁹ |
| **1 / year** | **5.4·10⁻³** | 2·10⁻⁸ |
| 1 / 10 years | 2.7·10⁻² | 2·10⁻⁸ |

Why: the carry accumulates the sub-ulp decrements; in bf16 it stalls once each decrement falls below half an ulp of the carry itself (≈ 2⁻⁹ of it), before it reaches the half-ulp of x that would flush it. Two further points:
- **Fast2Sum needs |x| ≥ |inc|.** For a pure decay it holds; for the chain's ΔU = FU (mass moving into a near-empty deeper level) and for M (increment of M − W₀ added to M, with |M − W₀| possibly > |M|) it does not, and the error term is then inexact.
- **EK5 chose differently:** an fp32 residue on the deep levels only, stored at outer boundaries (+0.72 GB at m = 6), which my check supports, and which costs less than EK1's bf16 carry on every level (1.7–2.2 GiB).

*Repair (numerics, never loss):*
1. `comp_add` uses **TwoSum** (Knuth; six flops, no ordering condition) instead of Fast2Sum;
2. the carry is **fp32**, and kept only on tensors or levels whose rate head can reach below ≈ 1/30 days (that is, under the floor level "none", or at initialisations ≥ 1 h as EK5 states); elsewhere it is dropped if `num.slow_decay_semigroup` passes without it (EK1's own objection 2);
3. **the test runs at the rate head's lowest representable rate**, not only at the floor's three levels, since under "floor = none" the learned rates can go slower than any floor level. This is exactly the case the permanence row's one-year column describes.

Memory: on the chain, EK5's figure (+0.72 GB at m = 6, +1.43 at m = 8) replaces EK1's; on the map pair the carries are < 0.1 GB either way.

### M4. Two transients and one bound around `expm_fixed`'s gap path

- **The fp64 gap path runs on the whole batch.** EK1's `expm_fixed(L, dt, s, gap)` switches the whole [B, 14, 128, m, m] stack to fp64 degree 12 with 25 masked doublings whenever *any* stream in the batch has a gap (≈ 3 % of steps, EK5). Under autograd inside the recompute window that saves ≈ 36–60 fp64 tensors of 33 MB (m = 6, B = 64): **≈ 1.2–2.0 GB transient, 2.1–3.5 GB at m = 8.** Chain m = 8 already reaches 20.7–21.8 GiB reserved (EK1, EK5). *Repair:* the gap path runs on a **fixed bucket of the gapped streams** (padded to 8, the fp64-bucket mechanism v6 already has for C), or under its own checkpoint with EK5's stage-C adjoint; `mem.reserved` forces one gap step inside the measured segment (EK6 forces one for timing, not yet for memory).
- **`gap_carry = blind` needs a bound.** EK1 sets Δt_blind = exp(θ_blind) and fixes s = 25 on the gap path; s = 25 keeps ‖X‖₁ ≤ ½ only for Δt ≤ 2²⁵/(10 r_max) ≈ 1.9 days. Nothing stops θ_blind from drifting beyond that (its gradient comes from ≈ 1 chunk in 4). *Repair:* Δt_blind = 86,400 s · σ(θ), bounded by the gap law's maximum; `gap.blind_constant` checks it at the bound.

### M5. Memory on 24 GB: peaks and headroom, reconciled

Allocated / reserved estimates are the files'; reserved = allocated × 1.05–1.15 (an assumption, replaced by `mem.reserved`). Usable ≈ 22.5 GiB with a display, 23.5 headless.

| Run | Files' figure (GiB) | My reading | Headroom (display) after repair |
|---|---|---|---|
| A0 (64, 600; two-level 100/25) | 16.3–18.6 alloc; 17.1–21.4 res (EK1) | correct; with a display the 21.0 trigger moves it to B = 48 at the upper estimate | ≥ 1.1 at 64 headless-only; ≥ 1.9 at 48 |
| C with `key = inverse` (join) | 11.7–12.7 (EK4) / 12.5–13.8 (EK1) | +0.1 for e^him's recompute (M1 #8) | ≥ 3.5 |
| S or C with `events = channels`; join with key | 12.0–14.6; 13.4–15.0 (EK1, EK3) | correct; H* frozen removes the second backward | ≥ 5 |
| Coupling lean (person) | 9.5–14.4 | correct | ≥ 5.9 |
| **Coupling ten groups, B = 48** | 12.6–14.7 (EK1); ≈ 13–16 (EK2) | **as EK2's forward is written: 17–24** (M2.2); after `CovPrep`/`CovDown`: as filed, plus the unpacked working set of the backward (4–6 × 0.45 GB) which should appear as its own line | ≥ 3–5 after repair; none before |
| `writers = each` (J ≤ 4) | +0.1 (EK2) | correct **only if** the J rank-1 steps live inside one Function that saves Σ̄ once (EK2's `CouplingStep` does; four calls of EK1's `CovStep` would save four packed Σ: +6.3 GiB at B = 48) | — |
| Chain m = 6 (two-level 50/7) | 12.9–15.2 alloc; ≤ 17.8 res | + gap-path transient 1.2–2.0 (M4) unless bucketed | ≥ 4.7 bucketed; ≥ 2.7 not |
| Chain m = 8 | 15.9–18.9; 17.6–21.8 res → B = 48 | + 2.1–3.5 at a gap step unless bucketed | ≥ 1.8 bucketed at 48; **negative at 64 without it** |
| EK4 standalone; R pre-fit | 3.7–8.6; < 2.3 | correct | ≥ 13 |
| Events standalone (128) | 6.7–10.7 | correct | ≥ 11 |

**The two runs that bind are A0 and the ten-group coupling; with M2 and M4 repaired every run keeps ≥ 1.8 GiB reserved headroom with a display and ≥ 2.8 headless.** Without M2's repair the ten-group coupling does not fit at B = 48 either, and the κ̂_coupling swap would be forced by memory, not by time.

### M6. Gradient flow and stability, across frames and across gaps

- **Within a chunk:** every recurrence is a contraction or a bounded update (S's clip; C's precision downdate; Σ's Schur complement with a² < 1 under sf; EK4's box b = 4 with A^{Δt} ≤ 1; the chain's sub-stochastic I + F; EK3's flow). The double `where` (EK1 v6-2) makes the gradient at a = d exact. I find no unbounded gradient path, with two exceptions that are already labelled: rw's windup in the coupling (Σ unbounded in unexcited directions; EK2 logs its trace) and chain × td under `sum`/`learned` (EK5's passivity log).
- **Hard clamps that stop gradients:** EK1's event-row clamp (M1 #4); EK4's box (gradient 0 when clipped; its bite is logged). EK3's leaky clamp is the right pattern; the box's bite share should stay under the alive condition's 1 % (EK6 §8 rule 2 already checks it).
- **Across gaps (CCEJ2 K1, binding):** state is carried and detached every 60 s; a gap is one step inside a chunk in ≈ 1 chunk in 4; the slow heads receive gradient only from ≤ 60–120 s of pre-gap writes. Every file now labels the Δt-shape "set by construction; only the carry is scored" and books a blind baseline. What each learns across a gap: **EK1** whether its maps' and certainties' retention helps the next interaction; **EK2** the slopes' and certainties' carry (F_α's α^Δt and sf's a(Δt) by construction); **EK3** the flow's carry (∅ never runs over a gap; return intensity left out); **EK4** A^Δt and (1 − r)^Δt as carry only; **EK5** the chain's consolidation during an absence (`gap_rates` reported, `leak_only` beside it). None claims more than carry. Good.

### M7. One gap-blind baseline, not five

The five definitions (M1) differ in capacity: a learned scalar Δt keeps retention context-dependent through the rates (EK1, EK3, EK5's per-group variant); EK2's and EK4's are context-free constant retentions per bin or per dimension. The label the comparison sets ("Δt-shape not identified") is then not the same claim in each family, and EK6's `gap.blind_limit` cannot test all five as "the clocked factor replaced by the learned constant". *Repair:* v6.1 defines one: **Δt on gap steps replaced by one bounded learned scalar per family** (EK1's, with M4's bound), which is literally the constant-Δt limit of every clocked form (identity 31). EK2's and EK4's context-free retentions may run as a second, labelled baseline at gate scale. Price: unchanged (one cell per family).

### M8. EK6's K4 flip check cannot be read at gate scale

The check (EK6 §10.4) is sound at full scale: the same dev chains, only the K4 row changes, the targets identical across readings, symmetric outcomes, no reading named as reference. But it applies "at full or gate scale", and **most arm choices are made at gate scale (20 % of a full run), while strict readings are trained only on streams born in the K4 phase, the last 20 %.** A gate-scale model has never written under a strict reading; re-scoring it under (i)–(iii) measures two equally untrained behaviours, and a "flip" there is noise or an artefact.

*Repairs:*
1. at gate scale the check runs **only where the gate runs drew K4 from step 0** (as the bias run does; EK3 already books one K4-phase gate run), and is otherwise printed **"not checkable at gate scale"**;
2. **"reading-dependent: both kept" needs a carry rule for downstream runs** (joins, the second wave, the cross-family slice): they use the arm the labelled tie-break names, labelled "reading-dependent upstream", so no reading is preferred by position;
3. when the operator's reading is one where the comparison is underpowered, the live arm is Rule A's winner, labelled "unchecked at this reading".

### M9. The two items EK6 flagged as owed by no brief

- **ψ's ceiling frozen late (CCEJ2 on EJ4, objection 2): covered by EK4.** Where-list 4′: at 80 %, ψ̄_s ← the no-gradient P99 of ψ over the last 1,000 steps, held; N_eff logged every 1,000 steps; tests `psi.cap`, `psi.freeze`. Under `R_train = pre` the freeze happens inside R's pre-fit, which is where EK2 and EK4 both put R's training. *Repair to EK6:* mark it "done (EK4 §3)", add `psi.freeze` to the gate prerequisites of every Principle-3 arm, and note that EK1's text ("ψ starts at 1") must also carry EK4's ceiling schedule and freeze, since v6.1 hosts R.
- **S's `floor_scope` (CCEJ2 on EJ5, objection 3): not covered.** EK1 does not mention it; EK5 defers it to v6 and is ready for either outcome (TE1b → TE1). This is a mismatch between v6's own row text and its code: EK1 §8.1 says the floor is "r_min on every rate", while S's elastic rate a = r_l + r_ζ is unfloored. *Repair (implementation, not a level):* v6.1 applies the drawn r_min to S's elastic rate as well (`floor_scope = uniform` in S; `plastic` a test path for `nest.ej1`), so the code does what the row already says; `floor.levels` checks every rate of every setting, S's a included; EK5's TE1 then nests S exactly at every floor level. No floor level is added, chosen or moved. *If CCEK3 judges that "does the floor reach the elastic part" is itself a scope reading of the permanence row,* it becomes a labelled scope sub-row with both values drawn, like `drain_depth`, and this critique withdraws the repair's single value.

---

## 2. Design by design

### EK1: the map code base v6, frozen for coding

**Strongest form.**
- Every EJ critic's objection against EJ1 answered with a place in the file (§13), and v6's own lines unchanged for the fourth round.
- The per-row floor at ν = ½ (identity 23′) is the right repair: a calibrated row never meets it, an over-confident row is corrected in the right direction.
- One `expm_fixed` in increment form returning F (never forming I + F), one r_max, one s rule, fp64 degree 12 on gaps, with the deep-leak test.
- A compensated per-frame decay that makes frame steps and gap steps one semigroup.
- A packed-Σ custom backward with closed-form adjoints (identity 30, correct).
- A gap-blind baseline as a hosted arm, the display guard, `perf.card_timing` on the real iterator, the inputs rule (face zeros are values, `face_present` is validity, `where` before any cast).
- A memory table that, once M2 and M4 are in, keeps ≥ 1.8 GiB reserved headroom on every run.

**Objections and repairs.**
1. *Not yet codable with every hosted setting as its owner wrote it* (M1, ten items). → v6.1 reconciliation, with `coupling.ek2`, `chain.ek5`, `host.ek3` bit-for-bit tests.
2. *`CovStep`'s signature cannot take an evidence that depends on its own leverage* (M2.1). → `CovPrep` + `CovDown`, each saving packed Σ only; gradcheck on packed I/O (M2.3).
3. *The bf16 carry fails at year-scale rates; Fast2Sum's precondition fails on the chain's transfers* (M3). → TwoSum, fp32 carry where rates can be slow, test at the head's lowest rate. Memory falls (EK5's figure).
4. *The fp64 gap path's transient on the whole batch; Δt_blind unbounded* (M4). → bucket the gapped streams; bound Δt_blind at one day.
5. *Budget:* P1 v6 is 62 central (EK1), not EK6's 58.7: EK1 prices `comp_add` on every forget (+1.5–4.5). With M3's narrower carry, the +4–8 % step cost falls toward EK5's +1–2 %. → re-price at phase 0; carry 62 until then.
6. *S's floor does not reach the elastic part* (M9). → v6.1, as stated there.

**What it learns across gaps:** whether each setting's carried map, certainty and changeability help the next interaction; nothing about the Δt-shape (labelled; blind cell per family).

**Verdict:** in. The base for every hosted family; **codable directly after a one-page v6.1 reconciliation**, which needs no new line.

### EK2: coupling, exact and comparable

**Strongest form.**
- The block write on pseudo-targets: exact Bayesian for J writers, **order-free at every singular-evening level** by construction (identity 4′), and run as J rank-1 steps inside one Function, so there is no J × J solve and no leave-one-out guard.
- A rule that decides `writers` by a measured approximation error (the pooled-spread ratio), not by loss, with `pooled` = v6's hosted lines exactly.
- One frozen BodyMap, pre-fit on her-seat frames under `pair_only`, shared by every Principle-3 arm, which makes the strong-form comparisons exact and cheap.
- J-a (who sets whose tempo, exactly Bayesian per group, with Hawkes cross-excitation as its static corner) for 3.5 data-centre hours per run, at n = 65.
- A per-group, per-K4-reading calibration rule for the lean arm, fixed before any run, and a fidelity rule with no loss demotion.

**Objections and repairs.**
1. *Its forward saves the unpacked Σ̄ under autograd* (M2.2): the memory row "B = 48, 13–16 GiB" does not hold as written. → move pull, SX and lev into the Function (`CovPrep`); `coupling.saved_bytes` over the whole step.
2. *The main arm's κ is bandwidth-bound at ≈ 2.0–2.5* (M2). → the fused packed kernel as an optional stage, timed in phase 0; until measured, the full set's home figure (EK2's ≈ 136 h central) stands.
3. *Interface items out of line with the others* (M1 #4, #6, #7, the K4 schedule): the event target, R's pairing form, κ_t zeroed entirely, the cited ruling against the K4 phase. → follow EK3 (target), EK4 (κ mask, ϖ-form L_pair), v10 (K4 phase).
4. *The cut rule's swap needs the lean arm eligible.* EK2 states it (§5.4); EK6's cut step 1 does not. → add "and the lean arm passed EK2's calibration rule" to EK6 §12.2 step 1; if it failed, the ten-group arm stays at B = 48 and the block is reached only by steps 9–10.
5. *J-a depends on a frozen event head* (EK3's H*), which must exist before J-a's gate. → run-order item for EK6 (§2, EK6 below).

**What it learns across gaps:** whether the slopes and their certainty are worth carrying; sf's a(Δt), rw's windup and F_α's α^Δt are shapes by construction (labelled); blind baseline booked.

**Budget (EK2's own, data-centre / home at 1.6):** full set ≈ 74 / ≈ 136 h (main arm at κ 2.3); lean ≈ 31 / ≈ 50 h; contingency if the lean arm is ineligible +0–6 / +4–18 h. EK6 still carries 56 and 23.

**Verdict:** in. **The boldest design this round from my angle** (§3), and in its lean form one of my three picks.

### EK3: events, exact with non-arrival on, and scoped

**Strongest form.**
- An exact discrete-time sequence likelihood with every non-arrival frame as a censored boundary (a stopping time of the observed filtration), neutral dropout frames, and the masked sum computed by a reverse linear recurrence in the objective only.
- One frozen head H* for the standalone, hosted and GRU-hazard timing scores, so the timing comparison is one exact quantity (NLL_seq).
- The hosted arm without a second backward (×1.0 instead of ×1.2–1.7), and a share-ratio target that is unbiased, of order 1 and needs no clip.
- The `nonarrival` row scoped to his mark; hers an engineering arm outside every switch.

**Objections and repairs.**
1. *H\* imposes a run-order dependency that EK6 contradicts.* EK3: the standalone main run finishes before the hosted main starts (or, in the lean set, the hosted `learned` run finishes and its head is frozen). EK6 §13 step 9 runs "events hosted → events stand-alone". → EK6 adopts EK3's order; in a set without the standalone, the hosted `learned` run precedes the frozen-head runs, and J-a's gate waits for H*.
2. *The stored per-step flow state for the score* ([B, L, 768] fp32, 0.24 GB at B = 128) is fine at L = 600; at L = 1,200 two-level it is 0.47 GB held across the segment. → list it in `mem.reserved`'s long-run row (≈ 12.5 GB, still wide).
3. *Its target and clamp differ from the host's* (M1 #4). → v6.1 takes EK3's.

**What it learns across gaps:** the flow's carry; ∅ and the return intensity never run over a gap (labelled "not representable": his non-arrival between sessions is the switch's main live case and is synthetic in training).

**Budget (EK3's own):** both ≈ 44 / ≈ 70 h; hosted lean ≈ 11.6 / ≈ 19 h; the join with `key = inverse` +16.6 / +27 h. Memory wide.

**Verdict:** in. The cheapest new field to host; a second-wave item, first in line if the operator wants timing.

### EK4: second order attributable; Principle 3's strong form at EH1's price

**Strongest form.**
- `order = 1+` at equal parameters and state, with a slot bit so the third slot is not a copy, and a pre-registered chain 1 → 1+ → 2+ that separates capacity from perspective.
- ψ capped at the present-channel count (never colder than Bayes) and frozen late.
- The strong form at EH1's price written down to its routes, including the one raw route left (the value route), measured as s_val rather than hidden.
- No fp64, no ring of its own, standalone peak ≤ 8.6 GiB reserved; the join adds ≈ 0.35 GiB to EH1-C; R trained once (`pre`, ≈ 0.3–0.8 data-centre hours) and loaded frozen.

**Objections and repairs.**
1. *d_R = 16 against the host's and EK2's 32* (M1 #6). Its memory argument does not apply once P_R sits between R and the coupling. → d = 32 (EK4's own order of preference puts "one d_R" first and accepts the host's contract).
2. *The lean join has one seed per row,* while Rule A's `key` choice (encoder against inverse at χ = 1) is "never cut" at three seeds in v10. → in the lean set the choice is labelled "gate/one-seed scale", or two weak-row seeds are added (+6.4 data-centre, +10 h).
3. *R's pre-fit must exist before any Principle-3 run.* → EK6's run order (below).

**What it learns across gaps:** carry of z and β only; A^Δt and (1 − r)^Δt are shapes by construction (labelled); blind arm booked.

**Budget (EK4's own):** all ≈ 87 / ≈ 139 h; lean ≈ 36 / ≈ 58 h; **join lean ≈ 13 / ≈ 21 h** (plus R's pre-fit, booked once).

**Verdict:** in. The join is the cheapest way to put Principle 3's strong form into the first wave; one of my three picks.

### EK5: the chain, ready for its lean run

**Strongest form.**
- One shared `expm_fixed` with a tridiagonal Horner (−31 % multiply-adds) and a three-stage plan (reference, compiled, fused Triton) chosen by timing, with a correct adjoint for F′ = 2F + F² and no E or F written to global memory at stage C.
- The fp32 Kahan residue on deep levels only, the cheaper and more accurate choice (M3).
- Share-normalised momentum with validity alone normalised and a floor of ¼; `gap_rates` with `leak_only`; `write_depth` scored per `readout`; chain × td's passivity log.
- A lean set ready to run once v6.1 exists: 27.4 central (35 as a harness block), ≈ 1.8–2.3 days at home.

**Objections and repairs.**
1. *The gap path's fp64 transient at m = 8* (M4). → bucket the gapped streams.
2. *"r_max moves for every setting"* conflicts with EK1's fixed constant (M1). → a fixed constant; the share above 0.9 r_max is an alive check that, if it fails, stops the run for a v7, never moves r_max mid-programme.
3. *Hosted share form must be EK5's w* (M1 #9). → `chain.ek5` in v6.1.

**What it learns across gaps:** whether consolidation during an absence helps; its Δt-shape by construction; the gap-chunk gradient log is read against the label.

**Verdict:** in. Second wave; its stage C is the template for the coupling's fused kernel (M2).

### EK6: harness v10 and a decision-ready table

**Strongest form.**
- A complete harness: the one-owner rule, the fidelity rule for Principle-3 arms, the reworded normaliser rule, every new route a registry row, κ̂ on the real iterator with the stall share fixed before the freeze, the display guard, and a cut trigger that cannot fire before the first full run.
- The three EJ critics' sets priced side by side in both columns and in days, with the arithmetic reconciled (it found a double-counted g3 in CCEJ2's sum and a swap error in CCEJ3's).
- A K4 flip check that names no reading as reference.

**Objections and repairs.**
1. *The decision-ready table is priced on the EJ files plus pending deltas, and the EK files now exist.* Against EK1–EK5 as written: P1 62 (not 58.7); coupling full 74 and lean 31 (not 56 and 23); model of the other 87, join 34, join lean 13 (not 70, 28, 17); events ≈ 44, hosted lean 11.6 (new); chain 84 (≈ 82). **Re-summed (data-centre central; home at 1.6; days):** CCEJ1's set ≈ 175 / 280 h / 11.7 days (v10: 163.7 / 10.9); CCEJ2's ≈ 233 / 372 h / 15.5 days (v10: 222.1 / 14.8); CCEJ3's ≈ 217 / 347 h / 14.5 days (v10: 207.8 / 13.9). → v11 re-prices on the EK files; the order of the sets by cost does not change.
2. *Encodings and names out of line with the code base* (M1 #1–#3, aliases). → as M1; the hosted J2 sub-row collision with `hold_stat` is the one that would break `rows.u`.
3. *Run order* misses three dependencies. → insert, in this order, after phase 0: **R's pre-fit** (once per programme; before any Principle-3 run); **H\*** (the events standalone main run, or in a lean set the hosted `learned` run) before any frozen-head run, J-a included; and the hosted events runs **after** the standalone, not before.
4. *The K4 flip check at gate scale* (M8). → "not checkable at gate scale" unless the gate drew K4 from step 0; a carry rule for "both kept".
5. *Cut step 1* needs EK2's eligibility condition (EK2 objection 4).
6. *Memory rows:* A0's reserved upper is 21.4 (EK1), so with a display A0 runs at B = 48 at the upper estimate; the coupling row should cite M2's repaired figure; the chain rows should carry the gap-path transient or the bucket (M4).
7. *The two owed items* (M9): ψ's freeze is done by EK4; `floor_scope` is still owed by v6.1.
8. *Fairness:* the run order places hosted fields after the runs they nest in, and the cut order reaches new-field blocks first "among equals". That is fair only because step 10 counts critics' picks; with the EK critics' picks it should be recomputed at the freeze, as v10 says. I find no position that favours a design otherwise.

**Verdict:** in, as the harness, with a v11 re-pricing and the run-order dependencies.

---

## 3. Most promising and boldest

- **Most promising: EK1** (code base v6). It is the only design that is a trainable whole: every hosted setting behind one interface, one primitive per operation, tests that would catch every inconsistency I list, and a memory table that fits once M2 and M4 are in. Its remaining work (v6.1) is a page of where-list values, not a line.
- **Boldest: EK2.** It turns "who moves whom" into an exact, order-free Bayesian state under real masks, adds the coupling of change timing for the price of one run, and is the first file to make one body map literally one frozen object shared by every Principle-3 arm, which is what makes the strong form comparable across hosts. EK4's `order = 1+` is the boldest *test* this round; EK2 is the boldest *operation*.

---

## 4. Joins and special cases (each at most three equations)

1. **EK2 ⊃ v6's hosted coupling ⊃ EH1-C/slot.** `writers = pooled` is EJ2's lines bit for bit (identity 5); J = 1 with flags is EH1-C/slot. Special cases, one code path.
2. **One frozen BodyMap R for every Principle-3 arm** (EK2's `regressor = inverse`, EK4's `key = inverse`, `ctx_other = inverse` in both, EK3's join): R is a where-function counted inside each reading line; three lines each. Needs M1 #6 (one d, one L_pair, pair-only, pre-fit). Trainability gain: R's pre-fit is paid once (≈ 0.3–2 data-centre hours) and every arm reads identical numbers.
3. **`events = channels` + `key = inverse`** (EK3 §6): EH1's (1C), (2C) and (3·i), three lines, ≈ 13.4–15.0 GiB, +16.6 data-centre hours marginal.
4. **J-a = EK2's lines with EK3's frozen marks as regressor and EK3's share-ratio target** (422 tokens): three lines; n = 65 and 12 groups, Σ ≈ 1.44 MB per stream (lean in memory, 8–11 GB). It is a join of EK2 and EK3 that costs one run once H* exists.
5. **Chain × td** (EK5): three lines, 296 tokens, unchanged.
6. **`gap_carry = blind`** is the constant-Δt special case of every clocked form (identity 31), once one definition is used (M7).
7. **EH1-S ⊂ chain** at every floor level once v6.1 floors S's elastic rate (M9); EK5's TE1b becomes TE1.

**Refused or priced, not joined:** coupling × chain (four assignments; on the card also two large fp32/fp64 state blocks, ten-group Σ ≈ 13 GiB at B = 48 plus U ≈ 3 GiB of carried chain state); a strong-form J-a (a second event head over R: a new primitive, EK2 §15).

---

## 5. Training picks for the home desktop (proposed, not decided; the final set is the operator's)

From all rounds since EA, I propose three designs, each a three-line setting on one code base, so every comparison is paired by stream and seed:

1. **The map family on code base v6.1 (EF1 → EJ1 → EK1), with EH2 inside** (P1 v6 + P2). The base; every other pick nests in or shares its runs.
2. **EK4's `key = inverse` join, lean, both rows** (χ = 1 weak; χ = 0 with `ctx_other = inverse` strong), on the frozen BodyMap. No fp64, ≈ +0.35 GiB on EH1-C, the cheapest first-wave route to Principle 3's strong form.
3. **EK2's coupling, lean set, hosted** (`cov_per = person`, strong form on the same frozen BodyMap, the weak form's price, static and blind cells, J-a at the gate). Small (9.5–14.4 GiB), the lean Σ ≈ 1 M fp64 MACs per frame; the second host of the same body map, so the strong form is compared across two hosts.

Events (EK3) and the chain (EK5) run their gates in every set (EK6 §13 step 7) and head the second wave.

| Block | Data-centre GPU-h, low–high (central) | Source |
|---|---|---|
| H10 harness items; E₃′ evaluation | 10.9–21.5 (16.2); 10.4–20.5 (15.5) | EK6 |
| P1 v6 (store gated, gap-blind cell) | 43.6–80.5 (62.0) | EK1 §5.4 |
| P2 EH2 inside the map | 30.6–54.8 (42.7) | EK6 |
| EK4 join lean (+ R pre-fit counted in EK2's phase 0) | 10–17 (13) | EK4 §10.4 |
| EK2 lean set (phase 0 with the BodyMap pre-fit, 8 gate runs, lean strong ×3, projection, static, blind) | 22–44 (31) | EK2 §8.5 |
| Events gates g4 (standalone and hosted) | 5.3–9.4 (7.35) | EK6 |
| K4 flip passes on the two new blocks | 0.2–0.6 (0.4) | EK6 |
| **Set total** | **133.0–248.3 (188.2)** | private sum (not evidence) |
| **Home, central at κ = 1.3 / 1.6 / 2.0** | **245 / 301 / 376 GPU-h** | |
| **Days on the home card** | **10.2 / 12.5 / 15.7**; full span 173–497 h (7.2–20.7 days) | |

Priced alternatives (none chosen):
- **Without the coupling** (its gate g3 instead): 113.8–209.3 (161.1); home 209 / 258 / 322 h; **8.7 / 10.7 / 13.4 days.**
- **Events hosted lean in place of the coupling lean** (plus the standalone gate): ≈ 166 central; ≈ 265 h; ≈ 11.1 days.
- **If EK2's lean arm fails its calibration rule:** the ten-group arm runs at B = 48, κ ≈ 2.3: +0–6 data-centre, +4–18 home hours (and M2's repair is then mandatory).
- **Adders:** two more weak-row join seeds for a three-seed `key` choice +6.4 / +10 h; the store tier +31.8 / +51 h; EH4-C pair +22.9 / +37 h; EK5's chain lean +35 / +56–61 h.

**Run order on the card** (engineering; inside EK6 §13):
1. Phase 0 (≈ 6 home hours): every v6.1 test, with the owners' bit-for-bit tests (M1); `mem.reserved` with a forced gap step (M4) and the coupling's whole-step saved bytes (M2); `num.slow_decay_semigroup` at the rate heads' lowest rate (M3); `perf.card_timing` on the real iterator with both fp64 paths live; `iter.partner_changes`.
2. **R's pre-fit** (once), then its alive check (N_eff ≥ 2, `psi.freeze`).
3. Gates: GRU; the map's gate and hosted smokes; EK4 join gate; EK2 lean gate (calibration rule decides eligibility); events gates.
4. Freeze; then full runs: C/slot first (arms the trigger), the map family, the blind cell, EH2; the join; the coupling lean; evaluation; the K4 flip check on every full-scale choice (M8 at gate scale).

**Why these three, from my angle:** all three fit 24 GB with ≥ 3.5 GiB reserved headroom (A0 aside, which the memory rule already handles); only one contains fp64 state, and in its lean form; none needs a second backward or a fused kernel to be priced as stated; and two of them share one pre-fit object whose identity is testable. The two new fields not picked are priced and gated, not dropped.

---

## 6. Slots for round EL (a widening round: at least half the designers start from new fields or viewpoints)

### 6-designer version (3 critics)

| Slot | Start | Field | Task |
|---|---|---|---|
| **EL1** | EK1 | deepening | **Code base v6.1, codable:** the ten interface items of M1 to their owners' values with bit-for-bit tests; `CovPrep`/`CovDown` and the whole-step saved-bytes test (M2); TwoSum with fp32 carries where rates can be slow, tested at the head's lowest rate (M3); the gap-path bucket and Δt_blind's bound (M4); one blind definition (M7); S's elastic rate under the drawn floor (M9); R hosted at d = 32 with EK4's freeze; peaks in both columns. |
| **EL2** | EK6 | deepening (specification) | **Harness v11:** the decision-ready table re-priced on EK1–EK5 as written; the run order with R's pre-fit, H* and J-a's head; the K4 flip check's gate-scale rule and carry rule (M8); cut step 1 with the eligibility condition; one alias table for routes and tests; the critics' EK sets side by side in days. |
| **EL3** | new field: **test-time training / learned online optimisers** (TTT layers, Sun et al. 2024; Titans' neural memory, Behrouz et al. 2024; from memory) | new | Her state is the weights of a small MLP updated each frame by one gradient step of a self-supervised forecast loss, with learned step size, momentum and decay: three lines (the inner update, the momentum, the read), hosted behind `Second`; GDN and the delta rule as its linear corner; memory and κ on the card stated (the inner gradient is per stream and small). |
| **EL4** | new field: **hardware-aware parallel recurrences** (chunkwise gated delta rule with a WY/UT form, Yang et al. 2024; parallel scans as in S5; from memory) | new | Rewrite one map setting (S or C/slot) so its recurrence trains chunkwise-parallel over L = 600 without changing what it computes (or with a stated, tested approximation), in three lines; the goal is a home-card κ below 1.3 and longer chunks (more pre-gap credit for slow heads), priced in both columns. |
| **EL5** | new field: **coupling functions from nonlinear dynamics** (dynamical Bayesian inference of phase-coupling functions, Stankovski et al. 2015–2017; from memory) | new | Both people's learned phases (from a learned projection, never a named rhythm) with a lived, exactly Bayesian coupling function in a small Fourier basis, three lines; compared with EK2's slopes and J-a; no attractor or synchrony law written in. |
| **EL6** | new viewpoint: **online changepoint inference** (Bayesian online changepoint detection with a learned hazard, Adams and MacKay 2007; from memory) | new | A run-length posterior over "how long the present regime of this pair has lasted" as the state, with learned hazards and a learned per-regime predictive, in three lines; compared with EK3's flow and EK1's changeability; its gap behaviour labelled under the synthetic gap law. |

Four of six slots start from new fields or viewpoints. Critics: **CCEL1** mathematics and depth (each new field's literature); **CCEL2** trainability on the home card, carrying M1–M9 as checks; **CCEL3** goal and principles. Every new-field slot is hosted on v6.1's interface, so its comparisons are paired.

### 2-designer version (1 critic; applies if EL starts after 2026-12-23 03:00 KST)

| Slot | Start | Field | Task |
|---|---|---|---|
| **EL-a** | EK1 + EK6 | deepening | **Code base v6.1 and harness v11 merged:** M1–M9; the table re-priced on the EK files in both columns and days; the run order with R's pre-fit and H*; this makes the three picks of §5 codable and booked. |
| **EL-b** | **new field: test-time training** (TTT layers; Titans' neural memory; from memory) | new | As EL3 above: a small MLP's weights as her state, updated by one learned gradient step per frame, three lines, hosted on v6.1, compared with the map family and GDN at equal parameters, priced on the card. |

**One critic:** trainability and equations together, with the principles checklist; counts first; M1–M9 as standing checks.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
