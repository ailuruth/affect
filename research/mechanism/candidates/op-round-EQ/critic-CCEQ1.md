# Critic CCEQ1, round EQ: mathematics and depth

Critic CCEQ1, 2026-12-22. Reviews EQ1–EQ6 against op-round-EQ/00-brief.md (Critique section, every bullet). The count comes first.

## Equation count first, and longer or shorter than the EP parent

The counts are CCEH1's script, copied unchanged from /tmp/claude-0/CCEP1/, run once by me over every display block of the six EQ files and their EP parents. The script includes labels, as on every earlier footing. The convention is CCEB1's as kept through CCEN1: R-N1, CCEO1's R-O1 to R-O6, and both R footings ("R sym." = R as a symbol or R(y, v); "R wr." = R's definition written once, +79). A byte comparison of each EQ block against its EP parent's blocks is in cmpq.py.

| Design | Lines | This review: R sym. / R wr. | EP parent (same footing) | Byte-identical to parent? | **Longer or shorter** | Serious | Minor | Out? |
|---|---|---|---|---|---|---|---|---|
| **EQ1** v10.2 + harness v16 | **3 per setting** (chain primary 2) | **2,954** (78 + 39 + 104 + 94 + 156 shown) | EP1 2,954 | yes, all five shown blocks | **same (0 %)** | 0 | 7 | no |
| **EQ2** J-ta″, `w2_step = line` | **3** | **644 / 723** (161 + 163 + 399) | EP2 644 / 723 | yes | **same (0 %)** | 0 | 4 | no |
| EQ2, `w2_step = span` | 3 | **726 / 805** ((2s·span) 245) | EP2 713 / 792 | (2s·span) changed: damping × max(1, ‖ς‖∞) | **longer, +13** (+1.8 % / +1.6 %) | | | |
| **EQ3** Koopman frozen | **3** | **285 / 364** (100 + 76 + 109) | EP3 285 / 364 | (1) yes; (2), (3) and (1·k) not: g* → g₀, token for token | **same (0 %)** | 0 | 4 | no |
| EQ3's J-k1 | 3 | 375 / 454 | EP3's J-k1 375 / 454 | (1·k) g* → g₀ only | same | | | |
| **EQ4** contingency frozen | **3** | **285 / 364** (159 + 76 + 50) | EP4 285 / 364 | yes | **same (0 %)** | 0 | 5 | no |
| EQ4's J-ct-inn | 3 | 372 / 451 | EP4's 372 / 451 | yes | same | | | |
| EQ4's **J-ct-a** (first filed) | 3 | **638 / 717** (271 + 133 + 234) | EP2's priced sketch 555 / 634 | new | +83 over the sketch (+15.0 % / +13.1 %) | | | |
| **EQ5** influence frozen | **3** | **539 / 618** (243 + 91 + 284) | EP5 488 / 567 | (2·iv) yes; (1·iv) +1, (3·iv) +50 | **longer, +51** (+10.5 % / +9.0 %) | 0 | 6 | no |
| EQ5's J-iv-a | 3 | 713 / 792 (266 + 91 + 435) | EP5's 661 / 740 | — | longer, +52 (+7.9 % / +7.0 %) | | | |
| EQ5's J-ci′ | 3 | 399 / 478 (208 + 148 + 122) | CCEO1's J-ci 356 / 435 | new | +43 over J-ci | | | |
| **EQ6** timed contingency final | **3** | **weak 560; strong 580 / 663** (177 + 153 + 230; (1s) 103) | EP6 560 / 580 / 663 | yes, all four | **same (0 %)** | 0 | 5 | no |
| EQ6's **J-tc-inn** (compensator form) | 3 | **610 / 630 / 713** ((2·inn) 203) | CCEP1's positive-part form 638 / 658 / 741; on one footing 609 | new | +50 over EQ6 main; one token over CCEP1's form on one footing | | | |
| EQ6's arm (1·A), compensator clock | 3 | 585 / 605 / 688 ((1·A) 202) | CCEP1's estimate ≈ +12 | new | +25 over main | | | |

**Verdicts on the count.**
- **None is out.** Every setting keeps three display lines, each a single assignment. No repair in this review adds a line, and the largest token change I propose is 0.
- **None got shorter.** Five are the same to the token in their main setting (EQ1, EQ2 `line`, EQ3, EQ4, EQ6; EQ3's change is g* → g₀, two tokens for two). Two grew by a displayed state-dependent term:
  - EQ2 `span`, +13: the damping scale max(1, ‖ς‖∞);
  - EQ5, +51: Γ♭, P♭ and S♭, the her-span-free solve, plus the per-target superscripts.
- **Every designer's own figure agrees with my run**, including EQ6's recount (560 / 580 / 663, as CCEP1 found) and EQ5's subscript note: writing the three new terms with their (b, s, t) subscripts gives 667 R wr. (EQ5's third row; same lines).
- **The EP footing note for EQ5:** CCEP1's option (a) was estimated at +3 to +8 tokens. EQ5 chose a different repair (its option (d), below), so +51 is not an overrun of that estimate. It is the price of a repair that passes a test option (a) fails.

---

**Read:**
- the EQ brief, problem-core-operation.md (the 2026-12-21 decision last) and brief.md (repository root; there is no research/mechanism/brief.md);
- the top of report.md: the summary, the open list with its context notes, the "What the next round does" block and Report 141;
- CCEP1 in full, CCEP2 and CCEP3 where they bear on the EQ slots;
- all six EQ files in full where they touch mathematics, interfaces and prices;
- EP1, EP4, EP5 and EP6 where an EQ file amends them;
- research/data-prep/README.md and training/data/README.md, for the QC field question only (shapes and documentation; no data).

**Private files** in /tmp/claude-0/CCEQ1/ (none of this is evidence):
- len.py, cnt.py, blk.py: CCEH1's script and CCEN1's wrappers, unchanged;
- cmpq.py, diffb.py: byte comparison and diffs of each EQ block against its EP parent;
- inn.py: the two-state confounded null for J-tc-inn's forms (algebra);
- flat.py: EQ5's T1 leak on random keys with a near-singular her block (random numbers, not Seamless);
- sets_eq.py, card.py: the arithmetic of the home-desktop table.

Nothing was trained or simulated on data, and no data was opened.

---

## The checks the brief names, in one place

| Check | Verdict | Where |
|---|---|---|
| **v10.2's protocol against EQ2–EQ6 as filed**, by each designer's own interface list | **Fits in shape; eleven seams.** Three bear on a guard: (a) the structural guard, as v10.2 words it (a zero Jacobian with respect to her-source moment entries), **refuses EQ5's repaired solve forever**, because an exact partial regression must read those entries; (b) acts are admitted by "cd_her ≠ None", which EQ3 (now exporting code°) and EQ4 main (code° from the full lift) both defeat; (c) J-ct-a and J-iv-a need the act head's draw record inside step t, while v10.2 attaches acts after the step. The rest are naming, sizing and one wrong data fact | EQ1-m1 to m7 |
| **EQ2: μ scaled by max(1, ‖ς‖∞); condition bound; certificate** | ✓ cond ≤ 1 + 2,688·w_max/(μ_min·s) ≤ 26,881 at every level, because w_max ≤ ‖ς‖∞ ≤ s; ✓ inert at "off"; ✓ the exact decrease at damping μs; ✓ the midpoint sign rule closes CCEP1's edge (a = 0, and also a + Δa = 0). **One consequence to print:** with the scale, both arms are invariant to a common rescaling of ς above 1, and `line` is invariant to it at any level, so a frame-wide ς changes step length only under `span` and only downward | EQ2 |
| **EQ3: per-mode gauge, mask, scan, separable `learned`** | ✓ the gauge table is right: E's row by c_j; W_a, W_ν and Π columns by M(c_j)⁻¹; C's column by 1/c_j; g₀ by c_j; s̄, ŝ and \|ε\| by \|c_j\|. ✓ V^within/V^pooled is of degree 0 per mode. ✓ `cscan` pads time and keeps the update order. ✓ `learned` is separable by construction, since ∂a/∂ŝ = 0. **Two minors:** s̄ is set once on the first batch, so log(ŝ/s̄) drifts off its meaning as E trains; and the "balanced point" under weight decay is an SGD + L2 fact, not an AdamW proof | EQ3 |
| **EQ4: V1–V3 bleed repair** | ✓ the whole-column rule (V2) creates no time structure, a real find. ✓ debleed offline keeps the Principle 3 door pinned. **Two risks:** V1's through-origin fit attributes any listener sound during his speech to bleed; V2's level-shift test d̂ will likely fire on the energy column *because* V1 clipped it to the floor | EQ4 |
| **EQ4: J-ct-a's one-way claim** | ✓ **holds by construction.** I traced every write and read: 𝓗 is written from outside 𝓗 and read only by h, which serves his targets. Her target events e° in his rows are his → her, not her draw's effect. The three things EQ4 found were needed are all needed | EQ4 |
| **EQ5: the exact partialling solve Γ♭ (ε_A = 10⁻¹⁰)** | ✓ **T1 and T2 both pass in the limit ε_A → 0, and the proofs are right.** Better than "one repair that passes": Γ♭'s his columns and Q♭ are functions of the Schur complement S/S_∘∘, which is the maximal invariant of the block-unipotent group generated by T1 and T2. So (d) is the canonical form, not one choice among several. **Four minors:** a worst-case leak bound of order √ε_A/(2√ρ_b) that can exceed the test's 10⁻⁵ at ρ_min; stop-gradient on X makes the gradient biased (it drops half the B term), with an exact envelope form at the same cost; 48 unpenalised columns cost 48 effective lived rows per (b, s); the prior's his-side pseudo-rows carry the population's her effect in marginal form | EQ5 |
| **EQ5: O6-21, the prior's her block acting as a ridge** | ✓ **a real third channel, correctly found.** A Gaussian pseudo-data prior is a generalised ridge toward Γ₀. It leaks like any ridge, in proportion to the prior's share, and does not decay at pull on. CCEP1's option (a) kept it; my FWL check last round missed it. Removing the prior's her entries closes it for this life. A zero-token refinement closes the population's own share too (EQ5-m4) | EQ5 |
| **EQ5: CCEP1's option (a) fails T2 at first order** | ✓ **conceded.** D ← D + Δ′B + BᵀΔ′ᵀ + Δ′AΔ′ᵀ, so ν on D alone keeps her effect in his own Gram. My EP-round option (a) was wrong in that respect | EQ5 |
| **EQ6: J-tc-inn's compensator form; the 1.663 → 1.617 and 0.892 claims** | ✓ **the numbers reproduce** (inn.py at π = 0.3: plain 1.663, positive part 1.617, compensator 1.000; at λ ∈ {0.3, 0.8}: 1.467, 0.892, 1.000). ✓ The null identity E[e°m e•] = E[c°m e•] holds under calibration **when the write weight m is fixed given the past**. **Two corrections:** (i) CCEP1's filed form had a `both` arm, (1 − ε)λ beside ε(1 − λ), whose row contrast is exactly e − λ, the same signed innovation, so it also cancels in this null; EQ6's finding applies to the positive part alone. (ii) m reads the keep flag, which reads her own surprise one frame late. Wherever m varies, the identity picks up cov(e°_s, m_t) | EQ6 |
| **EQ6: per-chunk ρ, the band, fp64 order** | ✓ the band's constant (σ′ ≥ 0.1 ⇔ \|z\| ≤ 2.0634) is right, and T_e = Q₁₀%(\|log q\|)/2.06 populates it whatever the shape, until the cap binds (logged). ✓ ρ is held per chunk and moves only in `after_backward`. ✓ The cast comes before log S in both step and score; c° is built the same way | EQ6 |
| **Every join written this round** | J-ct-a ✓ (638 / 717); J-tc-inn ✓ (610 / 713); (1·A) ✓ (585 / 688); J-ci′ ✓ (399 / 478; CI-1 correctly stated: counts cannot partial); J-iv-a with Γ♭ ✓ (713 / 792); J-k1 ✓ (unchanged) | per design |

---

## EQ1: code base v10.2 and harness v16

### Strongest form
**v10 to the token, with one return type for every family, chunk and per-frame paths behind one protocol, the keep flag run on the family path, declared contrastive negatives served by index, pair rows inside the main loop, acts re-entry on families, κ̂ as a time-share sum per card, and one conformance group per family.** Checked:
- the five shown blocks are byte-identical to EP1's (cmpq.py), so 2,954 stands;
- the per-block κ̂ priors re-derive. Example: EQ6's 0.6·1.1 + 0.3·1.6 + 0.1·1.0 = 1.24 on a 4090; EQ3's 0.78·1.6 + 0.16·1.75 + 0.06·1.0 = 1.59. U1 at 371 h (3090) and 282 h (4090) matches card.py.

### Serious objection
None. Each seam below blocks acts or a run rather than opening a route, so every failure is conservative.

### Minor objections (the protocol against EQ2–EQ6 as filed)
- **EQ1-m1. The structural guard tests the wrong property for a partialling solve.**
  - v10.2-7 words it as: zero Jacobian of every act-reader input with respect to every moment entry indexed by a her-source key (S^{y∘}, S_{•∘}, S_{∘∘}). That is CCEP1's EP1-m2 wording, mine to own.
  - EQ5's Γ♭_• = (S♭^{y•} − S♭^{y∘}X)(Q♭)⁻¹, with X = A♭⁻¹B♭, reads exactly those entries. That is how an exact partial regression removes her span. So the Jacobian is nonzero by design, and v10.2's rule ("acts refused until [P-EQ5] passes") can never be lifted.
  - EQ5 §2.2 explains why decoupling-type tests check the wrong property; the full-Jacobian test is the same mistake in derivative form.
  - *Repair (harness wording; 0 tokens):* `guard.act_reader_formed_with` becomes **zero directional derivative along the generators of the her-span group**. For each act-reader input r, the Jacobian–vector products J_r·vec(ΔS_lived^{∘k}) (T1 tangent) and J_r·vec(T′S + STᵀ) with T′ = [[0, 0], [Δ′, 0]] (T2 tangent) vanish for random Δ, Δ′, on synthetic states (`torch.func.jvp`). The mask-Jacobian form stays as a sufficient test for count states (EQ4's J-ct-a, where every row is formed alone), and a family declares which form it meets.
- **EQ1-m2. Acts are admitted by `cd_her ≠ None`, which no longer means "safe to read".**
  - EQ3 now exports code° (EQ3 §8) but refuses acts at configuration.
  - EQ4's main code° is formed from the full lift h, which reads her source rows. Only J-ct-a's h^χ is her-source-free.
  - So the admission rule needs the structural guard to catch every case, and (m1) shows the guard as worded misfires.
  - *Repair (protocol):* each family declares `acts_forms(cfg) → set` (koop ∅; tc ∅; ctg {draw} only at `ctg.source = draw`; iv {her_span_free}). `W.acts.attach` accepts only a typed reader built by the family's declared constructor. This is EQ5's `HerSpanFree`, generalised as `ActReadable[family, form]`. `slot.conform.reenter` tests the declaration, not the None.
- **EQ1-m3. The act head's draw must reach step t; v10.2 attaches acts after the step.**
  - J-iv-a's line (1·iv-a) reads ε_t at step t (u° = clip(W_ε ε_t)).
  - J-ct-a's (1·ct-a) reads c^z_t and ẑ^act_t at step t, and EQ4's order runs the head first.
  - v10.2's loop calls `W.acts.attach(so.cd_her, …)` after `step`, and `reenter` only puts the act back into inputs at t + 1. EQ5 asks for `inp.eps`; EQ4 runs the head inside its step.
  - *Repair (protocol; 0 tokens):* `attach` after step t − 1 returns the draw record **`inp.act_draw = (q̂, ẑ^act, ŝ, ε, c)` for frame t**, formed from cd_her_{t−1} (the one-frame lag every J-*-a line already has). `step` at t reads it; `reenter` still feeds the rendered act at t + 1. Test `slot.conform.act_draw_lag`: the record at t is bit-identical whether the head runs inside the family (EQ4's filed order) or in `attach`.
- **EQ1-m4. The QC clock-lag field does not exist.**
  - v10.2-7 lists "qc.py's per-interaction A/B clock-lag field" as an input to `qc.dead_time`.
  - EQ4 and EQ6 independently report that qc.py writes none (its docstring: tried and dropped).
  - research/data-prep/README.md says the same: "the A/B clock offset could not be measured reliably … r < 0.4 with lags at the window edges".
  - training/data/README.md's file table still lists "A/B clock lag" for qc.py.
  - *Repair:* the input reads "absent" and is printed so; the README row is corrected by the operator's data pass (no data code here). M2 leads and δ = 3 is the fallback, as EQ4 §3.3 writes.
- **EQ1-m5. One `inputs.debleed`, two definitions.**
  - EQ4: V1 is its own through-origin regression over speech spans, plus V2's whole-column removal, materialised offline.
  - EQ6: b̂ and ô_v are taken "from M1", with no column rule; its voice rule masks L_pair's window inputs instead.
  - v10.2 asks every family in a comparison to run "at the same value". With two definitions that rule is not yet well posed.
  - *Repair (harness):* `inputs.debleed` is EQ4's V1 and V2, materialised once. V3 is a per-family scorer rule (`ctg`: voice-masked readings; `tc`: voice-masked window inputs), each declared by its owner. `fair.same_inputs` hashes the cleaned features.
- **EQ1-m6. Names and sizes the owners filed differently.**
  - keep-flag inputs: `inp.keep_n` (v10.2) against `inp.flag_ring` (EQ4); aux key `mu01_her` (v10.2) against `f01` (EQ3);
  - negatives: `neg_plan` (v10.2) against `neg_index` and `chunk.neg [B, 8, 300, 2, 32]` (EQ4);
  - EQ6 needs 7 warm-up frames before each window's w₀ (E's receptive field); v10.2's plan has no warm-up field;
  - prefetch sized at 3–7 windows (v10.2) against 8 (EQ4) and M = 7 (EQ6);
  - `pair_rows = 4` (v10.2) against M = 7 (EQ6);
  - EQ2 needs `SecondBase.mread_rest` (default: refuse).
  - *Repair (names.aliases, protocol):* `neg_plan` returns (interaction, start, length, warmup); size the prefetch at 8 windows of 307 frames (≈ 40 MB per step at B = 64, fp32 32-wide); fill `pair_rows = 7`; add `mread_rest`; register the aliases.
- **EQ1-m7. `slot.conform.chunk_constants` lists ŝ for O4.**
  - ŝ is a per-frame running RMS in EQ3's carried state, not a chunk constant. The test would fail EQ3 as filed.
  - The quantities that are chunk-constant are EQ6's ρ_{ι,k} and T_e. EQ3's frozen buffer s̄ is constant too (but see EQ3-m1).
  - Also, EQ5's lineage needs fields v10.2 does not carry: `iv.code_solve ∈ {flat, joint}` and `chi`, inherited as a union.
  - *Repair:* list ŝ under `koop.chunk_split`, not chunk constants. `ckpt.lineage` becomes a union record whose taint predicates each family declares.

### Expressivity
Unchanged from v10. What v10.2 adds is the hosting contract. After m1–m3, it can host an exact partialling guard and a typed act reader.

---

## EQ2: test-time memory with her acts, frozen

### Strongest form
**EP2 to the token in its run setting (`line`), frozen for the first home run. The certificate is now sound at every pre-activation, including exact zeros. The span arm's damping is measured against the frame's largest bounded-influence weight, so its condition bound holds at every level.** Re-derived:
- **Sign rule.** If a(a + Δa) ≥ 0, the open interval between a and a + Δa holds no zero, so ξ has the sign of 2a + Δa. That covers a = 0 (sign of Δa) and a + Δa = 0 (sign of a) ✓.
- **Condition.** Per channel, λ_max ≤ Σ_i w_{i,c}‖h′_i‖² ≤ 14·192·w_max. With s = max(1, ‖ς‖∞) ≥ w_max (ω, m ≤ 1), cond ≤ 1 + 2,688/μ_min = 26,881 ✓.
- **Decrease.** ‖r″‖² = ‖r′‖² − (2η − η²)‖JΔ*‖² − 2ημs‖Δ*‖² ✓ (the normal equations at damping μs).
- **Invariance.** (Σ w hhᵀ + μsI)⁻¹Σ w h e = (Σ (w/s) hhᵀ + μI)⁻¹Σ (w/s) h e ✓.

### Serious objection
None.

### Minor objections
- **EQ2-m1. What the scale does to the singular-evening level's meaning, per arm.**
  - The `line` step is invariant to a common rescaling of every weight (exact at ε₀ = 0). So a frame whose writers all carry the same ς moves the same distance at any ς.
  - With the new scale, `span` becomes invariant to that rescaling whenever ‖ς‖∞ ≥ 1. It is not invariant below 1, where s = 1 and smaller weights mean relatively more damping.
  - So a frame-wide ς < 1 shortens the step under `span` only. A frame-wide ς > 1 lengthens it under neither arm. A level's ς sets relative weight within a frame in both arms, and frame-wide dilution in `span` alone.
  - That is not wrong, but it is a difference between the arms that bears on the singular-evening rows, and Rule A cell by cell would read it as a `w2_step` effect.
  - *Repair (label, G5 per arm; 0 tokens):* "`line`: a common ς scales no step (ε₀ aside); `span`: a common ς < 1 shortens the step, a common ς > 1 does not lengthen it". `ttt.span_mu_scale_inert` gains the ς < 1 cell. If exact symmetry between the arms is wanted, s = ‖ς‖∞ (no max with 1) keeps the same bound (w_max/s ≤ 1 still) and makes `span` fully scale-invariant like `line`. That is an engineering choice, written for Rule A's table, never by loss.
- **EQ2-m2. The invariance statement needs "both before and after".** "A common rescaling of ς changes s by the same factor" holds only while ‖ς‖∞ stays ≥ 1 on both sides. *Repair (wording).*
- **EQ2-m3. `ttt.span_scale_slack` is the ratio ‖ς‖∞ / w_max, and it is unbounded** where the writer carrying the largest ς has ω m → 0. *Repair:* log it with a cap and print the share above 10 (it reads by nothing).
- **EQ2-m4. The J-tp-seq figure (595) in the H6 cell** is not on EQ2's display. *Repair:* cite its owner's file in the cell, or drop it from the EQ2 row.

### Expressivity, special cases, literature
- **At f = linear:** `line` is NLMS; `span` is regularised APA with CCEP1's four qualifications, now five, since the damping is relative to the frame's largest weight. That makes `span` a scaled Levenberg–Marquardt step in Marquardt's sense: damping relative to the problem's scale (Marquardt 1963; Moré 1978, from memory).
- **The ladder NLMS ⊂ APA ⊂ RLS** still runs through EQ2 `line`, EQ2 `span` and EQ5's solve (below).
- **Against attention, SSMs, linear attention, gated cells and memory networks:** as CCEP1 wrote for EP2. It is the only entrant that learns new hidden features of this partner within a conversation, under an exact and logged decrease.
- **Not a Kalman fast weight:** no covariance is carried. The one-step posterior is an evaluation.

---

## EQ3: Koopman, frozen

### Strongest form
**A diagonal complex operator on clocked time over a learned lift, now with its symmetry stated exactly and every scale-sensitive device made scale-free per mode. It has a singular-evening level that reads what the gain cannot (lagged jumpiness), one population point for birth, drain and rest, and a time-axis scan that a batch-axis bug cannot pass.** Checked:
- **The gauge.** Multiplying m_j by c_j ∈ ℂ* is carried by row j of E alone, because W_s and MLP_ψ sit inside E(·). The gain's and ν's column pairs counter-rotate by M(c_j)⁻¹ = M(1/c_j); C's column by 1/c_j; Π's ĝ columns by M(c_j)⁻¹; g₀ by c_j; λ is diagonal and commutes ✓. ε_j → c_jε_j, so dilute's ratio, log(ŝ/s̄) and |ε|/ŝ are of degree 0 ✓.
- **The mask.** V_j^within/V_j^pooled is of degree 0 in c_j and in every other mode ✓. It is ≤ 1 by the law of total variance with consistent frame weights.
- **The scan.** `cscan` concatenates along dim 1, uses A before its update, and folds h₀ into row 0 ✓. The two-level variant pads with identity rows (exact) ✓; 600 frames pad to 608 = 19 × 32 ✓.
- **P1′** with the tie: at π = 1 the first term vanishes, so |g − g₀| ≤ the largest written lift's distance from g₀ ✓.
- **Separability.** ∂a/∂ŝ = ∂a/∂|ε_{t−1}| = 0 structurally, so `learned` ≠ `off` for any setting of the gain's parameters ✓.

### Serious objection
None.

### Minor objections
- **EQ3-m1. s̄ is set once on the first batch, but the lift's scale moves during training.**
  - Along the gauge s̄ is transformed with its mode, but training moves E off the gauge too (every step changes the lift's population scale per mode).
  - So log(ŝ/s̄) drifts from "jumpiness against the population's" toward "against the population's at step 0". b_ν can absorb a constant offset but not one that drifts during training.
  - *Repair (primitive, 0 tokens):* s̄ becomes a no-gradient running population RMS of |ε| per mode over training batches (EMA, half-life 200 steps; moved only in `after_backward`, so constant within a chunk), frozen at the end of training. It is then a chunk constant in v10.2's sense (EQ1-m7).
- **EQ3-m2. "AdamW's weight decay has one balanced, finite point on each orbit" is an SGD-with-L2 statement.**
  - With coupled L2, the penalty |c|²‖E_j‖² + ‖cols‖²/|c|² has one minimum on the orbit.
  - AdamW's decoupled decay shrinks all parameters multiplicatively while the preconditioned loss step restores the product. That reaches an equilibrium of norms in practice, but the file's sentence is not a proof of it.
  - *Repair (wording):* "under coupled L2 the orbit has one minimum; under AdamW, `koop.lift_rms` per mode is logged to show the norms settle; nothing is re-drawn".
- **EQ3-m3. The two variances in L_lin use different weightings.** V_j in the denominator is "the mean over streams of the within-stream variance" (equal stream weights). The mask's law-of-total-variance bound needs frame weights. *Repair (no token):* compute V^within for the mask with frame weights, which keeps the ratio ≤ 1, and keep the stream-mean form in L_lin's denominator, labelled.
- **EQ3-m4. The running scale is a second scan.** ŝ is an EMA of |ε|², frozen on absence and invalid rows, so it is itself a linear recurrence with input-determined coefficients. The forward pass calls `W.runscale` without saying how a chunk computes it. *Repair (wording):* "ŝ by one real no-gradient scan (`cscan` on real tensors) before ν"; `koop.chunk_split` already covers it.

### Expressivity, special cases, literature
- **At β_lin = 0** it is HGRN's gated complex recurrence on clocked time; at constant gain, the LRU; its absence step is EN5's commuting-normal corner (as CCEP1).
- **New this round:** the `learned` level is an **innovation-based adaptive gain**: a gain lowered by the recent innovation scale, the idea behind adaptive Kalman filtering (Mehra 1972; Sage and Husa 1969, from memory). Here it is restricted to lagged, scale-free statistics so that the scan holds.
- **The per-mode gauge** is the diagonal-similarity symmetry that every diagonal SSM has (B and C rescale against each other in S4D and the LRU). EQ3 is the first entrant to state it for a learned lift and to make its linearity term invariant to it.
- **Originality:** a known recurrence. What is new is the assembly and its invariances.

---

## EQ4: contingency, frozen

### Strongest form
**EP4's three lines to the token, with sustained bleed removed in three layers, each fixed before the term it protects is trained:**
- V1, a per-vendor subtraction in linear power at 100 Hz;
- V2, a whole-column removal that creates no time structure;
- V3, a scorer mask at the gate.

**Also: a dead time led by co-movement per modality pair, with the absent clock field said plainly, and J-ct-a filed with a one-way partition that holds by construction.**

Checked:
- **V2's argument.** A per-frame mask inside his speech would put his speech timing into her exposure x°, and T and E would count it as contingency. A whole-column removal is constant in time. ✓ (a real find, beyond CCEP1's text).
- **J-ct-a, one-way.** I traced it line by line:
  - h^χ masks her rows of log C, and her source traces before Λ's sum;
  - mLN's statistics run over kept entries only;
  - a^C and ς read h^χ_{t−1};
  - code°, her forecast and the keep flag read h^χ;
  - the rows outside 𝓗 are written from his events, both exposures and both target event vectors.

  Her target events e° appear in his rows as his → her co-occurrence, which is not her draw's effect on him. So 𝓗 is written from outside and read only by h, which serves his targets ✓. The three needed changes (rate and gain from h^χ, her code from h^χ, the mask before the sum) are each necessary: remove any one and a perturbation of 𝓗 reaches n, a^C or code° within one frame.
- **O6-19 and O6-20 closed by construction** ✓ (no leverage, no partialling).

### Serious objection
None. EP4-S1 is answered.

### Minor objections
- **EQ4-m1. V1's through-origin fit attributes a listener's genuine sound during his speech to bleed.**
  - β(o) = Σ(p_L − φ_L)p_S/Σp_S² treats any listener power above her quiet floor, at frames where he speaks, as leak. "No timed word within ±0.5 s" excludes words but not laughter, breaths or untranscribed backchannels.
  - So β̂ is biased upward by her genuine overlapping vocalisation, and max(p_L − β̂p_S, φ_L) then removes part of that sound: a genuine contingency signal.
  - *Repair (phase 0a, 0 tokens):* fit β only on spans where the listener's live VAD share and voiced share are both below their quiet-span 95th percentile. Print "share of the listener's voiced frames inside his speech that debleed takes to the floor" per vendor beside β̂.
- **EQ4-m2. V2's level test will likely fire on the energy column because V1 clipped it.**
  - After V1, the listener's energy inside his speech is max(residual, φ_L), with φ_L her 5th percentile in quiet spans; in S₀ her energy keeps its whole distribution.
  - So the dB means differ by construction (the clip piles mass at the floor, and the residual of an imperfect subtraction is wider), and d̂ can fall below −0.1 SD exactly where V1 worked.
  - *Repair (phase 0a):* compute d̂ for `energy_db` against S₀ frames passed through the same transform with a placebo speaker envelope from another span of the same vendor, so the clip enters both sides. Or decide energy by r̂ (co-modulation) alone once V1 is measured. Pre-register which.
- **EQ4-m3. The alternative footing for debleed** (+44 tokens if displayed) is right to print. The "offline" argument holds only while no live step debleeds. EQ4 §2.5 says live echo handling is a platform item. *Repair (label):* "debleed is a recording-cleaning stage on Seamless only; if any live stage ever subtracts on a channel the state reads, the +44-token footing applies".
- **EQ4-m4. J-ct-a's u° is the difference of two sigmoid event maps,** σ(W_e[c^z; ·]) − σ(W_e[ẑ^act; ·]). It is the draw's share in event space only to first order in the draw; for large ŝ it is a finite difference of a saturating map. *Repair (label):* "the draw's share by finite difference through the event map; not linear in ε".
- **EQ4-m5. v10.2 interface** (EQ1-m2, m3, m5, m6): code° of main is not an act reader, the head runs inside step, debleed has one definition, and the names are aliased.

### Expressivity, special cases, literature
- As CCEP1 wrote for EP4: decayed linear attention with Katharopoulos's denominator at four rates, read through logs; a PMI table at the lift corner; a strict sub-statistic of J-a.
- **Debleed** is power-spectral subtraction (Boll 1979, from memory) on envelopes with one tap per vendor; V2 is a channel-selection rule.
- **J-ct-a** is an intention-to-treat contingency table whose instrument is the engine's own randomised draw. Among the entrants it is the one where "her influence is out of what she reads" is a structural fact rather than a solved one.

---

## EQ5: influence, frozen

### Strongest form
**A slot-gated, decayed second-moment memory written late, read by two solves of the same moments.**
- **The joint ridge solve** for his code and the forecast.
- **An exact partial regression for her code.** Her keys enter unpenalised on lived rows only, and the prior's her entries are removed. So whatever her keys explain linearly, in his outcomes or in his own unpredicted acts, is assigned to her columns and never read.

The test is stated as invariance under two group actions on the lived moments (T1: y ← y + Δk∘; T2: k• ← k• + Δ′k∘), with a power check against EP5's solve. Re-derived:
- **T1.** The pseudo-rows of S♭ have k∘ = 0, so S♭^{∘k} = S_lived^{∘k}. Then ΔS♭^{∘k}(M♭)⁻¹ = ΔE∘ᵀ − ρnε_AΔ[(M♭)⁻¹]_{∘,:}, so his columns move by ρnε_AΔA♭⁻¹B♭(Q♭)⁻¹ → 0 ✓. Q♭ has no y ✓.
- **T2.** On lived rows k′ = Tk; pseudo-rows are fixed by T. With G′ = GT⁻¹: G′_• = G_•, G′_∘ = G_∘ − G_•Δ′. At ε_A = 0 only G_• is penalised, so the two problems coincide ✓. Q♭ is the his-key Gram projected off her keys, plus ρnI, and invariant ✓.
- **Why this is canonical, not one choice.** T1 and T2 generate the group of block-unipotent maps S ↦ USUᵀ with U = [[I, 0], [Δ̃, I]] (her block first, [y; •] second). For invertible A = S_∘∘, the maximal invariant of that action is (A, S/A), with S/A the Schur complement of the her block. Γ♭_• and Q♭ are functions of S/A (plus the his-block ridge and the his-side pseudo-rows), so they are invariant. Any map her code could read that passes T1 and T2 is a function of (A, S/A), and A holds her own key Gram, not her effect. So option (d) reads **all** of the lived his-side information compatible with the guard.
- **Singular directions.** For a PSD block matrix, range(B) ⊆ range(A), so the leak along an exactly singular her direction is zero ✓.
- **O6-21.** Pseudo-row priors are generalised ridges; a ridge toward Γ₀∘ leaks into his columns like a ridge toward 0 ✓. At pull on the prior's share does not decay ✓.

### Serious objection
None. EP5-S1 is closed by the stated test, in the limit and within the logged bound.

### Minor objections
- **EQ5-m1. The leak bound at ε_A > 0 can exceed the test's tolerance at ρ_min.**
  - Along an eigendirection of A♭ with eigenvalue λ, the his-column change per unit Δ is at most (ρnε_A/(λ + ρnε_A))·√λ·‖D♭^{1/2}‖·‖(Q♭)⁻¹‖. Maximised over λ this is √(ρnε_A)/2 · ‖D♭^{1/2}‖ · ‖(Q♭)⁻¹‖.
  - With D♭ ~ nσ_k² and only Q♭ ⪰ ρnI guaranteed, that is ≤ σ_k√ε_A/(2√ρ_b) per unit of ‖Δ‖. At ε_A = 10⁻¹⁰ and ρ_b = ρ_min = 10⁻³ this is ≈ 1.6·10⁻⁴, above the 10⁻⁵ relative tolerance, at states with a her-block eigenvalue near ρnε_A (a rank change early in a life).
  - My random-key check stays far below it (worst 3·10⁻⁶ at ρ = 0.3; flat.py; not evidence), so the test will usually pass. "Pass" then means "pass at random states", not "pass by proof".
  - *Repair (test wording, 0 tokens):* the tolerance per state is max(10⁻⁵, the computed bound σ̂_k√ε_A/(2√ρ_b)·‖Δ‖/‖Γ♭_•‖), printed with `iv.her_block_min_eig`. A state whose bound exceeds 10⁻³ is reported as "near a rank change".
- **EQ5-m2. Stop-gradient on X biases the flat path's gradient; an envelope form is exact at the same cost.**
  - With X = A♭⁻¹B♭ stopped, Q♭ = D♭ + ρnI − B♭ᵀX passes gradient −dB♭ᵀX to B♭. The true derivative is −(dB♭ᵀX + XᵀdB♭) + XᵀdA♭X, so half the B term and the whole A term are dropped. The numerator has the same defect.
  - *Repair (code, 0 tokens):*
    - write Q♭ = D♭ + ρnI − B♭ᵀX − XᵀB♭ + XᵀA♭X;
    - write the numerator S♭^{y•} − S♭^{y∘}X − ZB♭ + ZA♭X, with Z = S♭^{y∘}A♭⁻¹ (one more fp64 solve of 48 × 96 per tick), and X and Z stopped;
    - the forward values are unchanged at X = A♭⁻¹B♭ and Z = S♭^{y∘}A♭⁻¹;
    - the gradients with respect to S♭ are exact (envelope: each form is stationary in its stopped factor), and no 1/λ² term is backpropagated through a factorisation.
  - Near rank changes the exact gradient is large because the map is: keep `num.finite_grads` and clip at the harness's global norm, as now.
- **EQ5-m3. Exact partialling costs 48 effective lived rows per (b, s), and decay limits the rows.**
  - If a (b, s) has lived her keys of full row rank with m ≤ 48 rows, the projection off her span annihilates every lived row. Γ♭_• is then the prior's his-side alone, whatever the rows' weights.
  - More generally, Γ♭_• learns from roughly n_eff − rank(A♭) lived rows, where n_eff = (Σw)²/Σw² under the learned decay. A slot with a short memory or sparse sparsemax mass may never move her code off the prior. That is a statistical price of the guard, not an error.
  - *Repair (log and label, 0 tokens):* log `iv.flat_dof` = n_eff − rank(A♭) per (b, s) and the share of (b, s) with flat_dof ≤ 0. Label beside ι^∘ and ν^∘: "her code's maps learn from this life only beyond her 48 key dimensions' worth of lived rows in each slot and bin". B4″ prices it.
- **EQ5-m4. The prior's his-side pseudo-rows carry the population's her effect in marginal form.**
  - S₀ − S₀^{[∘]} zeroes her entries in the pseudo-rows, so the prior part of Γ♭_• is the population's **marginal** regression on his keys: S₀^{y•}(S₀^{••} + …)⁻¹. That equals the population's partial coefficient plus Γ₀∘ times the population's regression of her keys on his. It is a parameter, not this life's estimate, so T1 and T2 rightly pass. But the label "born at the population's his-side moments" hides an omitted-variable term.
  - *Repair (0 tokens; the where-list's definition of S₀^{[∘]}):* take S₀^{[∘]} as S₀'s **her-span part**, [[A₀, B̃₀], [B̃₀ᵀ, B̃₀ᵀA₀⁻¹B̃₀]] (B̃₀ over his keys and y), so that S₀ − S₀^{[∘]} is the population's Schur complement on her block: parameter-only, PSD, computed once per parameter update. The displayed S♭ = S − ζS₀^{[∘]} is unchanged. T1 and T2 still pass (pseudo-rows still have zero her keys), and Γ♭'s prior is then the population's partial his-side, invariant to the population's her effect by the same argument. Otherwise label "her code's prior is the population's marginal his-side regression, which includes the population's her effect through her keys' correlation with his; one-way in the state, not in the parameters" (EQ4's wording).
- **EQ5-m5. ζ is a schedule fact, not a moment of a flag.** The flag is not in line (2)'s write vector [ȳ; k]kᵀ. ζ = 1 at pull on and the product of retentions since birth (times drains) at pull off: a function of λ_b and elapsed time only. *Repair (wording):* "ζ, a schedule fact (R-N3), carried as one scalar per (b, s)". The count is unchanged.
- **EQ5-m6. v10.2's guard** (EQ1-m1) refuses Γ♭ as worded; lineage fields (EQ1-m7); `inp.eps` (EQ1-m3).

### Expressivity, special cases, literature
- **The flat solve** is the Frisch–Waugh–Lovell partial regression with an unpenalised nuisance block, the partialling-out estimator of the partially linear model (Robinson 1988; Chernozhukov et al. 2018, from memory), written as a decayed, slot-gated, online solve. On the NLMS ⊂ APA ⊂ RLS ladder it is **RLS with a profiled nuisance block**. The record had no such rung.
- **At one slot and one bin, with no her keys,** Γ♭ = Γ on his block without the prior's her entries: EP5's joint solve restricted.
- **J-ci′ against EQ5:** counts cannot partial, so his-source counts stay marginal (CI-1, correctly labelled). Only a solve partials within three lines, as EQ5 says. J-ci′ is the decoupling-form guard; EQ5 is the her-span form.
- **Originality:** using the maximal invariant of a nuisance group as the only input a policy head may read, with an exact numerical construction and a group-action test, is new in the record. As far as I can place it, it is new as a guard in sequence models too.

---

## EQ6: timed contingency, final, with J-tc-inn

### Strongest form
**EP6's three lines to the token, every EP objection answered behind them, and a new setting that writes her actual typed changes beside her compensator (the change mass her own calibrated law expected). So the table holds the cross-moment of her signed point-process innovation with his later changes, and its log-ratio is an observed-over-expected lift. In a confounded null it cancels exactly at any hazard, given calibration.** Re-derived:
- **The positive-part defect.** E[ε(1 − λ) | H] = λ(1 − λ), which is not monotone in λ, so the positive part alone over-corrects at large hazards and barely moves the lift at small ones. inn.py reproduces EQ6's table to the third decimal at π = 0.3 (1.663 / 1.617 / 1.000; 1.467 / 0.892 / 1.000) ✓.
- **The compensator identity.** If E[e°_{s,k} | F_{s−1}] = c°_{s,k} and, under the null, e•_t ⊥ e°_s | F_{s−1} for t ≥ s + δ, then E[(e°_s − c°_s)w e•_t] = 0 for any F_{s−1}-measurable weight w ✓.
- **The band.** σ(z)(1 − σ(z)) = 0.1 at |z| = 2.0634 ✓; T_e from the 10 % quantile of |log q| keeps ≥ 10 % of frames at ≥ 40 % of peak slope until the cap binds ✓.
- **Sizes.** [b; χ] = 26 + 2 rows by [e; x] = 18 + 2 columns: 560 per lag ✓. Equal state against EP4: ∅ off, 18 × 18 × 4 = 1,296 = 324 × 4 ✓.

### Serious objection
None.

### Minor objections
- **EQ6-m1. "Found here … removes almost nothing" is a finding about the positive part, not about CCEP1's J-tc-inn as filed.**
  - CCEP1's text gives the `both` arm, (1 − ε°)λ° beside ε°(1 − λ°). Their row contrast is e(1 − λ) − (1 − e)λ = e − λ, exactly EQ6's signed innovation. In the two-state null their expected counts are equal, λ(1 − λ) times the same factor (inn.py: ratio 1.000).
  - So the two forms carry the same signed contrast in two parametrisations: (e, λ) against (e − eλ, λ − eλ). EQ6's has the better nesting: its actual row is EP6's raw row, so **main ⊂ J-tc-inn** (zero read weight on c° rows), and its rows are not reweighted by λ.
  - *Repair (wording, §5.2 and the objection table row 11):* "the positive part alone removes almost nothing; CCEP1's `both` arm carries the same signed innovation; the compensator form is preferred for its nesting and unweighted actual row".
- **EQ6-m2. The null identity needs the write weight to be fixed given the past; m reads her own surprise.**
  - m_{t−1} = ς · n · (1 − g), with n the keep flag's count of moment t − 0.1 under `hers_reading`, which reads her reading against her forecast.
  - Her change at s raises her own surprise over the next few frames (the detector's window is 8 frames), so cov(e°_s, m_t) ≠ 0 for t ∈ [s + δ, s + 7]. Then E[(e° − c°)m e•] = E[cov(e°_s, m_t e•_t | F_{s−1})] ≠ 0 under the null, even with a calibrated law.
  - The lift's normaliser B carries the same m, which removes the first-order part, but not the interaction between m's dependence on her surprise and on his (the flag combines both).
  - *Repair (label and test, 0 tokens):*
    - label: "the compensator contrast is exactly null-centred where the write weight is fixed given the past (keep rows off, singular-evening level off); elsewhere it also carries the covariance of her change with the write weight, at lags within the detector's window";
    - test `tc.inn_null` on a synthetic confounded generator at keep on and off, printing the residual contrast;
    - optionally count the c° and e° rows with the weight evaluated at the moment the source was written (m_s, which is F_s-measurable and identical for both rows), an engineering arm (no token, since m is in the where-list).
- **EQ6-m3. Calibration is relative to her state h_{t−1}, not F_{s−1}.** The file says so ("sequential ignorability given her state"). The KS statistic on rescaled times printed beside every J-tc-inn result is the right check (time rescaling). *Repair:* print it per seat and per type, because the type law's calibration enters c° too.
- **EQ6-m4. The compensator row's own Λᵀb read** uses traces of c°, so his law is addressed by her expected change mass as well as by her actual changes. That is a feature, but it makes the law depend on her forecast of herself (TC7). *Repair (label beside TC7):* "her compensator enters his law's address; it is her forecast of her own changes, read by no act".
- **EQ6-m5. Interface:** `pair_rows = 7`, the warm-up field and debleed's one definition (EQ1-m5, m6); `sch` must carry ρ_{ι,k} and T_e, which v10.2 should name as family buffers moved in `after_backward`.

### Expressivity, special cases, literature
- **The compensator form** is the Doob–Meyer innovation dN − dΛ used as a source. The table's e°/c° log-ratio is an observed-over-expected ratio, the standardised incidence ratio of epidemiology. The null identity is the martingale property behind martingale residuals (Therneau, Grambsch and Fleming 1990) and behind point-process Granger tests by conditional intensity (Kim, Putrino, Ghosh and Brown 2011), all from memory. Inside a learned three-line state, it is new in the record.
- **Special cases:** main ⊂ J-tc-inn; `clock = shared` is EO3's clock on EO5's table (as CCEP1); the arm (1·A) is the time-rescaling clock.
- **Against attention, SSMs, linear attention and gated cells:** as CCEP1 wrote for EP6, plus a calibrated observed-over-expected contrast of her changes on his.

---

## Most promising and boldest

- **Most promising: EQ6.**
  - Its three lines are EP6's to the token, and every EP objection is answered behind them.
  - Its likelihood is exact on the grid.
  - Its new setting turns the record's long-running "remove what her own past predicts" into an exact, testable null identity at the price of one source block.
  - It carries its own equal-state comparison with EP4 and is the cheapest family in the record (≈ 15 data-centre GPU-h lean, with J-tc-inn's gate cell and EP4 at equal state inside it).
  - Its objections here are labels and a test.
  - EQ2 remains the most rigorously certified entrant, and I propose it for the desktop below.
- **Boldest: EQ5.** It makes the guard a group invariance and reads the maximal invariant by an exact solve. It found the prior's own leak (O6-21) that last round's mathematics review missed. It pays for this honestly: +51 tokens, +16 GPU-h, and 48 lived rows of each slot's evidence.

---

## Joins and special cases (each at most three equations)

**Special cases, in one list:**
- NLMS (EQ2 `line`) ⊂ APA (EQ2 `span`, now with relative damping) ⊂ RLS (EQ5's joint solve), and **profiled RLS** (EQ5's flat solve) as a new rung beside RLS;
- EQ3 at β_lin = 0 is HGRN on clocked time; at constant gain, the LRU; at `learned`, an innovation-adaptive gain;
- EQ4 at J-a's corner is a strict sub-statistic of J-a;
- **EQ6 main ⊂ J-tc-inn;** CCEP1's `both` arm carries the same signed contrast in another parametrisation (EQ6-m1);
- J-ci′ passes the decoupling form of EQ5's guard and not the her-span form; EQ5's solve passes both.

**Joins written this round, checked:**
- **J-ct-a** (EQ4): 638 / 717; one-way by construction ✓.
- **J-tc-inn** (EQ6): 610 / 630 / 713 ✓, with EQ6-m2's scope.
- **J-iv-a with Γ♭** (EQ5): 713 / 792 ✓.
- **J-ci′** (EQ5): 399 / 478 ✓.

**Joins proposed for ER (not written here; counts are estimates from the filed lines):**
- **J-tc-a, timed contingency of her draw.** EQ6's lines (1) and (3), with EQ4's J-ct-a source in line (2): her draw's share in change-type space, split into [u°]₊ and [u°]₋, at t − δ. Her code and the act head go in line (3), from a masked lift h^χ as in (2·ct-a) and (3·ct-a).
  - Estimate: ≈ 560 + (638 − 285) ≈ 910 weak.
  - Three lines. One-way by the same construction as J-ct-a.
  - It is the only form that would give the timed state an act head without a solve.
- **J-tc-inn², the compensator on both seats.** Source [e°; c°; e•; c•], ≈ +8 tokens over J-tc-inn (≈ 618 weak).
  - It writes a forecast of him as a source in her state. That is admissible for the state under `strong` (a function of R), but it is a new route beside `seek.forecast`, to be registered and guarded (CCEQ3's domain). EQ6 left it out for that reason.
  - Its use is symmetry: the him → her innovation contrast, net of his persistence.
- **J-iv♭-ct, EQ5's partial solve on EQ4's event codes** (keys = [1; event innovations]). This is J-ci′ with partialled rather than marginal his rows. It needs EQ5's three lines with EQ4's event map inside line (1) (≈ 560–600). It is the only way to close CI-1 inside three lines.

**Refused:** EQ3's scan inside EQ6 (two carried states); EQ2's span step on any table (no regression to precondition); EQ5 hosted beside a map host (memory, CCEP2's finding).

---

## For the home desktop (proposed, not decided; the final set is the operator's)

Three designs from rounds EA–EQ: **EQ2 (memory with her acts), EQ6 (timed contingency, with J-tc-inn's gate cell) and EQ3 (Koopman).** Each is on v16's footing: R once, H\*_gate once, each owner's phase 0 net, the readings cache once. They share the anchor every earlier proposal shares: v10.2's map family with EH2 and EN2 lean (146.9 + 20.75).

Blocks are the owners' EQ figures, net of phase 0:
- EQ2 memory 25.45 and acts 8.5;
- EQ6 lean 14.96 (+0.75 cache);
- EQ3 lean 19.3;
- EQ5 lean 50.9 (for scale).

Data-centre = A100-80G-class GPU-h. Home = one 24-GB card at κ 1.3 / 1.6 / 2.0 on the central figure. Span = data-centre low × 1.3 to high × 2.0. The per-card columns use v10.2's per-block κ̂ priors (not measured).

| Proposal (not a ranking) | Blocks (central, net) | Data-centre low–high (central) | Home GPU-h at κ 1.3 / 1.6 / 2.0 | **Home days at κ 1.3 / 1.6 / 2.0** | Span (days) | 3090 / 4090 (priors) |
|---|---|---|---|---|---|---|
| **P1: anchor + EN2 + EQ2** (memory, span gate cells, act adder) | 146.9 + 20.75 + 25.45 + 8.5 | **140.4–265.8 (201.6)** | 262 / 323 / 403 | **10.9 / 13.4 / 16.8** | 7.6–22.2 | 372 h, 15.5 d / 284 h, 11.8 d |
| **P2: P1 + EQ6 lean + cache** | + 14.96 + 0.75 | **152.2–287.4 (217.3)** | 283 / 348 / 435 | **11.8 / 14.5 / 18.1** | 8.2–24.0 | 398 h, 16.6 d / 303 h, 12.6 d |
| **P3: P1 + EQ3 lean** | + 19.3 | **153.4–292.9 (220.9)** | 287 / 353 / 442 | **12.0 / 14.7 / 18.4** | 8.3–24.4 | 415 h, 17.3 d / 314 h, 13.1 d |
| for scale: P1 + EQ6 + EQ3 + cache | + 35.0 | 165.2–314.6 (236.6) | 308 / 379 / 473 | 12.8 / 15.8 / 19.7 | 8.9–26.2 | 441 h, 18.4 d / 334 h, 13.9 d |
| for scale: anchor + EN2 + EQ6 + cache | 167.65 + 15.71 | 128.8–240.5 (183.4) | 238 / 293 / 367 | 9.9 / 12.2 / 15.3 | 7.0–20.0 | 339 h, 14.1 d / 258 h, 10.7 d |
| for scale: P1 + EQ5 lean | + 50.9 | 176.7–344.7 (252.5) | 328 / 404 / 505 | 13.7 / 16.8 / 21.0 | 9.6–28.7 | 459 h, 19.1 d / 349 h, 14.5 d |

- **What each adds:**
  - P2 adds a calibrated "when" per person on their own clock and, through J-tc-inn's gate cell, an observed-over-expected contrast of her changes on his. It also holds EP4's table at equal state.
  - P3 adds an observable spectrum and its decisive baseline (β_lin = 0 at equal state).
- **Caveats on the figures:**
  - EQ3's block is priced at its own κ_block (2.25 on a 3090; 1.59 on a 4090), since the bf16 read sets it, not the scan.
  - EQ5's lean rises to ≈ 112 if its tick check fails.
  - EQ6's two-seed footing adds 3.7 (P2 at 221.0).
- **Prices only. Which set is trained is the operator's.**

---

## Slots for round ER (a widening round: at least half the designers from new fields or viewpoints)

If ER starts after 2026-12-23 03:00 KST it has 2 designers and 1 critic, and rounds then run once a day at 14:00 KST. Both versions follow.

**Six designers (three deepening, three from new fields):**

| Slot | Starts from | Field or viewpoint | What it does |
|---|---|---|---|
| ER1 | EQ1 | (deepening) | **Code base v10.3 and harness v17:**<br>• the guard as zero derivative along the her-span group's generators (EQ1-m1);<br>• acts admitted by declared typed readers (m2);<br>• the act-draw record at step t (m3);<br>• the absent clock field (m4);<br>• one debleed (m5);<br>• names and sizes (m6);<br>• lineage as a union record (m7);<br>• the EQ critics' sets re-summed, none ranked. |
| ER2 | EQ6 + EQ4 | (deepening) | **J-tc-inn, final, and J-tc-a written:**<br>• the null identity's scope under the keep weight (EQ6-m2, with `tc.inn_null`);<br>• the `both`-arm wording;<br>• J-tc-a in three lines with J-ct-a's one-way partition, counted and priced;<br>• EQ4-m1 and m2 (V1's fit spans, V2's placebo). |
| ER3 | EQ5 | (deepening) | **Influence, closed:**<br>• envelope gradients (EQ5-m2);<br>• the population's partial prior (m4);<br>• per-state tolerance and `iv.flat_dof` (m1, m3);<br>• J-iv♭-ct (EQ5's solve on EQ4's event codes) written and priced beside J-ci′. |
| ER4 | new | **Sequential testing: e-processes and test martingales** (anytime-valid inference) | Her state as a learned, three-line e-process of contingency. The compensated increments that EQ6 writes are exactly the building blocks of a test martingale. What would a state whose read is "evidence so far that he follows her", valid at any stopping time, learn from Seamless? |
| ER5 | new | **Synaptic plasticity: three-factor rules** (eligibility traces × a neuromodulatory third factor) | The contingency families' traces are STDP-like eligibility traces. A short operation whose write is trace × a learned, satiable third factor, trained end to end, compared with EQ4 and EQ6 at equal state. |
| ER6 | new | **Closed-loop system identification** (direct, indirect and joint input–output methods; dual control) | The dyad as a closed loop with her draw as the excitation. A short operation whose state identifies the loop's two transfer maps separately, against EQ5's partial regression and J-ct-a's ITT table. |

**Two designers (if ER starts after the pace change; at least one from a new field):**

| Slot | Starts from | What it does |
|---|---|---|
| ER1 | new field (sequential testing: e-processes) + EQ6 | **A test-martingale contingency state:** her signed compensated innovations (EQ6's c° rows) as the increments of a learned e-process, in three lines, trained on Seamless with EQ6's exact likelihood; compared with J-tc-inn at equal state; the keep-weight scope (EQ6-m2) closed by construction or labelled |
| ER2 | EQ1 + EQ5 | **v10.3 and harness v17 with EQ5 hosted whole:** the her-span guard (EQ1-m1), typed act readers (m2), the act-draw record (m3), the clock-field and debleed repairs (m4, m5); EQ5-m1 to m5; the EQ critics' sets re-summed, none ranked |

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
