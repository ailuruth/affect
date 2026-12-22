# ER5: code base v10.3 and harness v17, frozen for the first home run

Designer ER5, round ER, 2026-12-22. Slot: row ER5 of op-round-ER/00-brief.md (deepens EQ1). **Code base v10.3** (§A, under the three-equation rule) and **harness v17** (§B, exempt from the count). v10.3 is EQ1's v10.2 with CCEQ2's nineteen items (its §1.4) and CCEQ1's EQ1-m1 to m7 made code and tests, CCEQ3's six table items and its [P-EQn] fill made, and ER1–ER4 and ER6 hosted as [P-ERn] placeholders (they are written in parallel with this file). **v17 is frozen for the first home run:** after this file, the harness changes only by a [P-ERn] fill or by phase 0a's measurements, never by a new protocol member.

**Read for this file:** op-round-ER/00-brief.md; problem-core-operation.md (the decision of 2026-12-21, last section); brief.md at the repository root (there is no research/mechanism/brief.md); the top of report.md (summary, the open list with its context notes, Report 142); critic-CCEQ1.md, critic-CCEQ2.md and critic-CCEQ3.md; EQ1 in full; EQ2–EQ6 where they touch the code base (interface lists, forward passes, prices, memory, settings rows, routes). training/data/qc.py, README.md and loader.py were read for code and shapes only (the QC field question; `VOICE_COLS`). **No data was opened.**

**Private files** in /tmp/claude-0/ER5/ (none of this is evidence): sets.py (B.1's arithmetic on CCEQ2's κ footing, reproducing CCEQ2 §9's figures); the checksum of the copied display blocks.

## Count and length, first

- **Count: three display lines (three assignments) in every supported setting, write form and flag; two in the chain primary.** v10's twelve displayed settings are unchanged. The harness (§B) is exempt from the count.
- **Length against the EQ parent (EQ1, v10.2): the same. 2,954 tokens over 28 display blocks, byte-identical to v10.2's (and so to v10.1, v10 and EO1); 0 tokens, 0 %. Neither longer nor shorter.** CCEQ1 re-ran CCEH1's script over EQ1's blocks (78 + 39 + 104 + 94 + 156 for the five shown) and confirmed 2,954; the blocks below are copied from EQ1 byte for byte (a byte copy, checked by checksum in /tmp/claude-0/ER5/), and no other block changes, so I did not re-run the script.
- **Counting convention:** CCEB1's as kept through CCEN1, with CCEN1's R-N1 and CCEO1's rulings R-O1 to R-O6. Every hosted figure is printed on both R footings ("R sym." = R as a symbol; "R wr." = R's definition written once, +79 tokens), at CCEQ1's recounts.
- **No v10.3 repair touches a display.** The guard contract, typed act readers, the act-draw record, the offline input stage, gap folding, the schedule slice, lineage, the hooks and the registries are code interfaces, harness items, tests and labels. One footing question closes rather than opens: with debleed moved off the step (v10.3-4), no live or training step subtracts anything from a channel a state reads, so EQ4's "+44 tokens if debleed is displayed" footing does not arise (labelled, CCEQ1 EQ4-m3).

---

# §A. Code base v10.3 (under the rule: at most three equations per setting)

## The three equations

v10's, verbatim (EP1 §A). The two primary settings and the shared read are reprinted; the other 23 blocks are EO1 §A's, byte for byte.

### Setting S: size decides (EF1's lines, unchanged)

$$
\textbf{(1S) map}\qquad M_t \;=\; \underbrace{W_0+\gamma_t\odot(M_{t-1}-W_0-S_{t-1})+\alpha_t\odot S_{t-1}}_{\bar M_t}\;+\;\underbrace{\sum_{i}\operatorname{diag}\!\Big(\beta^i_t\odot m^i_t\odot\big[\,y^i_t-(\bar M_t\odot A^i_t)\,\mathbf 1_K\big]\Big)\,\hat A^i_t}_{U_t}
$$

$$
\textbf{(2S) elastic part}\qquad S_t \;=\; \operatorname{clip}\!\big(\sigma_t\odot S_{t-1}+U_t,\;-\tau,\;\tau\big)
$$

### Setting C: certainty decides (EG1's lines, unchanged)

$$
\textbf{(1C) map}\qquad M_t \;=\; \underbrace{W_0+\frac{\rho_t\odot\Lambda_{t-1}}{\underbrace{\rho_t\odot\Lambda_{t-1}+(1-\rho_t)\odot\Lambda_0}_{\bar\Lambda_t}}\odot(M_{t-1}-W_0)}_{\bar M_t}\;+\;\bar\Sigma_t\odot\Big[\mathbf A_t^{\top}\,\underbrace{\big(I_J+\Pi_t\,\mathbf A_t\,\mathrm{diag}(\bar\Sigma_t)\,\mathbf A_t^{\top}\big)^{-1}\Pi_t}_{G_t}\,\big(\mathbf y_t-\mathbf A_t\bar M_t\big)\Big]_{\text{row by row}}
$$

$$
\textbf{(2C) certainty}\qquad \Lambda_{t,j} \;=\; \bar\Lambda_{t,j}\;+\;\check{\mathbf a}_{t,j}^{\top}\,\big(I_J+\Pi_t\,\mathbf A_t\,\mathrm{diag}(\bar\Sigma^{(-j)}_t)\,\mathbf A_t^{\top}\big)^{-1}\Pi_t\,\check{\mathbf a}_{t,j}\qquad\text{(row by row; } \bar\Sigma^{(-j)}=\bar\Sigma \text{ with entry } j \text{ set to } 0\text{)}
$$

With `write_form = slot`, EF1's per-slot forms: Λ_t = Λ̄_t + Σ_i diag(π^i) Ǎ^i; M_t = M̄_t + Λ_t^{⊙−1} ⊙ Σ_i (diag(π^i) Ǎ^i) ⊙ (y^i 𝟏ᵀ − M̄_t).

### Line (3), the read (shared by S, C, chain, both write forms, both store settings, and `events = channels`)

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big) \;=\; \big(L\,G_\tau\,o^r_t,\ (L\,G_\tau)^{\odot2}\,v^r_t\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \varrho^r_t;\ M_t q^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \underbrace{\big(o^r_t,\ v^r_t+o^{r\,\odot2}_t\big)=\textstyle\sum_{i\in\{0\}\cup\mathcal R^r_t}\operatorname{softmax}_i\big(s^r_{i,t}\big)\,\big(V^r_{i,t},\ V^{r\,\odot2}_{i,t}+\hat\Sigma^r_{i,t}\big)}_{\text{per block } b}
$$

On CCEH1's script (CCEP1's recount): S = 78 + 39 + 156 = 273; C = 104 + 94 + 156 = 354.

(The block above is EQ1's, byte for byte: v10's three lines, unchanged since EO1.)

**Hosted behind the interface, counted by their owners** (v10.3-17): v10's EN-era rows unchanged; **EQ2–EQ6 at CCEQ1's recounts (the [P-EQn] cells filled)**; the EQ critics' joins; **ER1–ER4 and ER6 as [P-ERn] placeholders**.

**Refused, as in v10.2:** every form that needs four assignments; `hosted = influence` beside a host (five lines; ≈ 5.6 GiB over the memory rule); J-tc on EQ3's spectrum (two states); EQ3's scan inside EQ6 (two states); EQ2's span step on any table (no regression to precondition); an act head on any checkpoint whose lineage forbids it (v10.3-2, -9).

### The where-list: what v10.3 changes (v10.2-1 to v10.2-10 hold unless amended here)

Order (CCEQ2 §1.4's numbers in brackets; CCEQ1's EQ1-m in braces):
1. the act-reader contract: one definition, two certificates, a typed door [1] {m1} (v10.3-1);
2. acts admission by declared typed readers and `acts_allowed` [3] {m2} (v10.3-2);
3. the act-draw record inside step t; `inp.eps` [9] {m3} (v10.3-3);
4. one offline input stage before R's pre-fit, decided once for every set, with the kept-column table [4] {m5} (v10.3-4);
5. `qc.dead_time` with the clock-lag field marked absent [5] {m4} (v10.3-5);
6. gap folding [6] (v10.3-6);
7. the schedule slice and family buffers [7] {m7} (v10.3-7);
8. pair rows, negatives and warm-up per family, static shapes [8] {m6} (v10.3-8);
9. lineage as a union record [2] {m7} (v10.3-9);
10. `Family.drain` [10] (v10.3-10);
11. EQ2's hooks: `mread_rest`, `wr.sing`, per-arm learning-rate cells, Rule A cell by cell [11–13] {m6} (v10.3-11);
12. the registries [14] (v10.3-12);
13. κ on one footing, the L-heavy column, size classes and timing-chosen variants [15] (v10.3-13);
14. aliases [16] {m6} (v10.3-14);
15. numerics hooks the EQ files and ER6 need (fp64 her block, per-state tolerance, `iv.flat_dof`, the sg-transparent mode) (v10.3-15);
16. memory rows [18] (v10.3-16);
17. the hosted table: [P-EQn] filled [17]; [P-ERn] placeholders (v10.3-17);
18. stale rows removed: the EP5 adapter; `ttt.span_cond` in phase 0b only [19] (v10.3-18).

**v10.3-1. The act-reader contract: one definition for every family, two admissible certificates, and a typed door** (CCEQ2 O-1 serious; CCEQ1 EQ1-m1; CCEQ3 §3.1 item 1 and ruling 3).

*The defect.* v10.2-7 worded item 9 as "zero Jacobian of every act-reader input with respect to every her-source-indexed moment entry". EQ5's flat solve Γ♭ partials her keys out exactly, so it reads S^{y∘}, S_{•∘} and S_{∘∘} by construction: the Jacobian is nonzero while the property the guard exists for (invariance to whatever her keys explain) holds. The rule could never be lifted for J-iv-a. And because X = A♭⁻¹B♭ is under stop-gradient, `jacrev` reports zero through X whether or not the dependence exists, so the test was also blind there.

*The definition (one, for every family; harness wording; 0 tokens).* Let G_f be the family's **her-span group**: the transformations of its stored state that change only what her own source explains. For a moment state these are the block-unipotent maps S ↦ USUᵀ, U = [[I, 0], [Δ̃, I]] on lived rows (T1: y ← y + Δk°; T2: k• ← k• + Δ′k°), and on pseudo-rows too where the family declares T3 (EQ5 with the partialled prior, ER6's fill). For a count or trace state they are substitutions of her source rows (her draw rows, her events). **An act-reader input r is admissible if r(g·s) = r(s) for every g in G_f and every reachable state s.** A family proves admissibility by one of two certificates and declares which:

| Certificate | Meaning | Test (phase 0b, synthetic states, every (pull, floor) cell) | Families as filed |
|---|---|---|---|
| **(a) `not_formed_with`** | r is computed from no her-source-indexed entry | bit-exact invariance under substitution of every her-source leaf, **and** the traced graph of r contains no her-source leaf (the Jacobian form survives here as the sufficient check) | EQ4's J-ct-a (`ctg.source = draw`; the one-way partition); EN3's masked code° on the map path; ER6's J-tc-a when filed |
| **(b) `formed_with_invariant`** | r reads her-source entries but is invariant to G_f | value perturbation: ‖r(g·s) − r(s)‖ ≤ tol(s)·‖r(s)‖ for 8 random g per state; derivative along each generator: ‖J_r·ġ(s)‖ ≤ tol(s)·‖r(s)‖ (`torch.func.jvp`); **power check:** the family's declared reference reader (the joint solve for EQ5, B4″'s form) must move by more than 10⁻² under the same g | EQ5's Γ♭, ν° (`iv.code_solve = flat`) |

- **Blind spot closed:** both tests run with **`num.sg_transparent` on**, a guard-only mode in which every `sg` is the identity in the backward graph while forward values are bit-identical (`num.sg_transparent_forward_equal`). The derivative is then taken through X, Z and every stopped factor. A dependence hidden behind a stop-gradient is seen.
- **Per-state tolerance** (CCEQ1 EQ5-m1): tol(s) = max(tol₀, the family's declared leak bound at s); for EQ5 the bound is σ̂_k √ε_A /(2√ρ_b) · ‖Δ‖/‖Γ♭_•‖, printed with `iv.her_block_min_eig`; a state whose bound exceeds 10⁻³ is reported "near a rank change", not passed silently. tol₀ is the family's declared engineering constant, fixed before any run: 10⁻⁵ with an fp64 her block, 10⁻⁴ with fp32 moments (CCEQ2 EQ5-T1; which one EQ5 runs is [P-ER6]'s, v10.3-15 supports both).
- **Synthetic states include rank-change states** (her block's smallest eigenvalue near ρnε_A) and early-life states (fewer lived rows than her key width), so the test is not "pass at random states" only.
- **Label beside every act route, from the record:** "a guard, broader than `seek.forecast = off`; not the record's direct-effect form; his realised data, including his realised response to her, are data, not an estimate (CCEP3 EP ruling 2)". Neither certificate decides `seek.forecast` or L27.

*The typed door* (CCEQ2 O-1; EQ5's `HerSpanFree` generalised, CCEQ1 EQ1-m2):

```python
@dataclass(frozen=True)
class ActReadable:                                  # v10.3-1: the only type W.acts.draw / attach accepts
    payload: Tensor                                 # [B, d_code] the act-reader input (code°, or the family's declared reader)
    family: str; form: str                          # form ∈ Family.acts_forms(cfg); e.g. 'masked_code', 'draw', 'her_span_free'
    cert: Literal['not_formed_with', 'formed_with_invariant']
    guard_hash: str                                 # hash of the passing guard_act_reader run for (family, form, cfg); else None
    lineage: 'Lineage'                              # v10.3-9; checked against the family's taint predicates
# constructed only inside Family.act_reader(form, so, st, cfg); W.acts.draw raises on any other tensor, on guard_hash None,
# on a form not in acts_forms(cfg), and on a tainted lineage. A reader built from the joint solve by any other code path
# is an untyped tensor and raises (EQ5's O6-22).
```

- **The full-Jacobian form of v10.2-7 is retired as the contract**; it survives only as certificate (a)'s traced-graph check.
- The guard procedure is in §2.5; its cost is inside phase 0b (< 0.05 data-centre GPU-h for all families).
- **ER6 is checked by this definition** (its brief row): every guard in EQ5, EQ4 and EQ6 as ER6 files them, and J-tc-a, declares one certificate per act reader and passes `guard.act_reader` as written here.

**v10.3-2. Acts admitted by declared typed readers, not by a code being present** (CCEQ2 O-6, item 3; CCEQ1 EQ1-m2).

- `Family.acts_forms(cfg) -> frozenset[str]` (default ∅) and **`Family.acts_allowed = bool(acts_forms(cfg))`**. Exporting a code (`cd_her`, read by decoders and readers) and permitting acts are now two separate facts.
- As filed: **H6 (EQ2)** {masked_code} on the map path (EN3's head on item 9's masked code°); **O4 (EQ3)** ∅ (code° exported to readers; acts refused at configuration: `slot.conform.acts_refused`); **O5 (EQ4)** {draw} only at `ctg.source = draw` (J-ct-a), ∅ at main and J-ct-inn (code° from the full lift reads her source rows); **O6 (EQ5)** {her_span_free} at `iv.code_solve = flat`, ∅ at `joint` (B4″); **O7 (EQ6)** ∅ at every `tc.source` as filed; J-tc-a's form is [P-ER6]'s.
- `slot.conform.reenter` now tests the declaration: with `acts` configured and `acts_forms(cfg) = ∅`, configuration raises; with a form declared, the family's inputs at t + 1 equal `map_step`'s re-entered inputs for the same act.

**v10.3-3. The act-draw record inside step t** (CCEQ1 EQ1-m3; CCEQ2 item 9).

- J-iv-a's line reads ε_t at step t; J-ct-a's line reads c^z_t and ẑ^act_t at step t; v10.2 attached acts after the step and re-entered them at t + 1, so neither could be written as filed.
- **v10.3:** after step t − 1, `W.acts.draw(rdr_{t−1}, inp, cfg)` runs EN3's head on sg(the typed reader at t − 1) and returns **`ActDraw(q̂, ẑ_act, ŝ, ε, c_z, a, valid)` for frame t**. Step t reads it as `inp.act_draw`; **`inp.eps = inp.act_draw.ε`** (the one source CCEQ2 asked for: EN3's implied clamped draw in training, one truncated-normal draw per frame live). The act a rendered at t re-enters her inputs at t + 1 exactly as before (`reenter`). No draw is made on a gap frame (`valid = 0`); the record is reset at a life's birth.
- **This is the one-frame lag every J-*-a line already has** (the head reads code°_{t−1}); nothing moves in time. On the map path the head stays inside `map_step` (v10.1's code, so `nest.v10_0a` holds bit for bit).
- **Test `slot.conform.act_draw_lag`:** the record at t is bit-identical whether the head runs inside the family (EQ4's filed order) or in `W.acts.draw`; and `guard.act_draw_no_future`: the record at t is unchanged by any perturbation of frames ≥ t.

**v10.3-4. One offline input stage before R's pre-fit, decided once for every set** (CCEQ2 O-2, item 4; CCEQ1 EQ1-m5; CCEQ3 §3.1 item 4, ruling 12).

- **The decision (engineering, not an operator row, never chosen by loss):** `inputs.debleed = phase0` for **every set, every family and the anchor**. It is one phase-0a stage, `p0.input_stage` (§2.6), run once on the dev split before R's pre-fit; its outputs are frozen with R's hash; the stored features are re-materialised once with it; R is pre-fit on them; the fp32 readings cache is built from them. Adding or removing any family from a set never rebuilds R or the cache (otherwise R 1.5 + cache 0.75 data-centre GPU-h plus every reading-based block again, CCEQ2 O-2).
- **What the stage is:** V1 (energy subtraction per vendor in linear power at 100 Hz, fit only on listener-quiet spans, CCEQ1 EQ4-m1), V2 (whole-column removal per vendor for both seats, validity 0, no time structure) and Q′ (admission filters on QC fields that exist). **The exact V1 span rule and V2 criterion are [P-ER6]'s** (ER6 writes EQ4's V1 fit spans and V2's lag-signature criterion with a placebo). Until ER6 files, the stage runs EQ4 §11.1 with CCEQ1's span restriction, CCEQ3's lag-signature criterion and CCEQ1's placebo for the level shift (§2.6). Whatever form is filed, it runs **once, for every set**.
- **The step-time hook is gone.** No function reachable from `Family.step`, `map_step` or `SecondBase` reads native voice arrays or the coefficients (`p3.debleed_offline`, in every family's 0b group). That is what keeps the Principle-3 door pinned (EQ4 §2.5).
- **One V1 for every family:** EQ6's b̂ "from M1" is retired (CCEQ2 EQ6-T5). V3 (EQ4's scorer rule) and EQ6's pair-row voice rule are per-family scorer rules reading the same cleaned inputs, declared by their owners. Both read **one shared voice-masked readings cache**, built only if either rule fires (+0.75 data-centre GPU-h, ≈ 36 GB). Disk with the main cache and the re-materialised features: ≈ 75–110 GB, stated for the home NVMe drive.
- **The kept-column table** (B.12): per vendor and per voice column (the nine of loader.py's `VOICE_COLS`), kept or removed, with the criterion values; printed beside every per-vendor and voice result; hashed into `fair.same_inputs` with β̂, ô and δ.
- **Tests and labels:** `p3.debleed_offline`; **`p3.debleed_bound`** (CCEQ3 §3.4: perturb his *native* energy before the stage; her materialised `energy_db` moves by at most β̂ × the perturbation and no other column of hers moves); `data.vendor_from_validity` (a linear probe on validity bits, logged, read by nothing; CCEQ2 EQ4-T2); `fair.same_inputs`. Labels in B.8: D171 ("a correction of recording artefacts on inputs; it limits no output and is not there to prevent copying"); the door label (offline subtraction during training only; live nothing of his is subtracted from hers); "voice columns differ by vendor" in every cross-vendor cell where V2 removed a column; K4 per vendor; "**the anchor's v17 numbers are on cleaned voice inputs and are not comparable with earlier runs on raw voice**".

**v10.3-5. `qc.dead_time`: the QC clock-lag field marked absent** (CCEQ1 EQ1-m4; CCEQ2 §4, item 5; CCEQ3 item 3).

- **Verified here from training/data/qc.py (code only, no data):** its docstring says the A/B clock lag from the cross-correlation of the two energy envelopes was tried and dropped (r < 0.4, lags at the window edges; the released audio is bleed-suppressed). `sample()` writes only `audio_s_diff_AB` and `video_s_diff_AB` (duration differences); `participant()` writes `own_speech_jaw_contrast` and `ref_*_jaw_lag_s` / `ref_*_jaw_r` (our video against the released Imitator stream, not an A/B lag). `best_lag()` is called only for that reference. **No A/B clock-lag field exists.** training/data/README.md's file-table row ("A/V lag, A/B clock lag") is out of date; correcting it is outside this search's write scope and is noted for the operator's data record.
- **v10.3:** the input `qc_clock_lag` is a typed constant **`absent`** in R's bundle, printed in every run log; it is read by nothing. M2 (the co-movement lift centre per modality pair and vendor, on cleaned features) leads; M1 is a check that can only lengthen δ; **δ = 3 is the fallback** ("offset unmeasured"); δ = 2 + ⌈(|ô| + 2ŝ)/0.1 s⌉ when measured. The three fields that exist are Q′ admission filters only (|`audio_s_diff_AB`| ≤ 0.05 s, |`video_s_diff_AB`| ≤ 0.05 s, `own_speech_jaw_contrast` > 0). Label (EQ6): "duration differences bound an offset only if the two recordings start together, which nothing in the extraction checks".
- **Read by:** EQ4's δ, EQ5's τ_off = max(1, δ) and `cross_min_lag`, EQ6's trace floor and δ_pair = δ + 7. GPU-h: none (CPU, inside phase 0a).

**v10.3-6. Gaps folded into the first frame after the gap** (CCEQ2 O-3, item 6).

- The iterator no longer inserts absence rows. **Each absence is folded into the coefficients of the first frame after it**, which carries `inp.gap = 1`, `inp.Delta` (the synthetic gap's length, under the labelled gap law) and `inp.back` (frames since the last valid frame). L stays 600 for every stream; scans, prepasses and per-frame loops align with frames; static shapes hold.
- For a diagonal-scan family (EQ3) the two applications of its line compose into one affine step: **A_t = (1 − a_tν_t)·e^{δλ}·e^{κ_u(Δ)λ_gap}** on that row, ϖ = 0 on the gap part under "only fades", b_t unchanged (a = 0 on the absence step); `gap_grad` acts on the gap factor alone. Per-frame families (EQ4, EQ5, EQ6, EQ2) already read gaps this way.
- **Test `slot.conform.gap_fold`:** on synthetic tensors, the folded step equals the unfolded two-step sequence to fp32 tolerance (1e-5 relative), for every family that declares a gap step, at every `own.time` sub-row cell.
- **A replay hook at the folded frame** (for [P-ER4]): `Family.gap_replay(st, buffer, Delta, cfg)` is an optional member (default None). **Whether it runs live is the operator's `gap_replay` sub-row of `own.time`; v17 sets no default and draws it only if ER4's owner files a drawn form.**

**v10.3-7. The schedule slice and family buffers** (CCEQ2 item 7; CCEQ1 EQ1-m7, EQ6-m5).

- `sch` (host data, no gradient, no data branch) carries: `chunk_start`, `solve_tick` (both; EQ5 reads either), the gap bits of v10.3-6, the pair-window flags of v10.3-8, and **per-row chunk constants** served from the family's buffers (EQ6's ρ_{ι,k} and T_e{ι,k}, 2 input types × 3 levels).
- `Family.buffers() -> dict[str, shape]` declares every no-gradient quantity a step reads. Buffers move only in `after_backward` (once per chunk), are saved in `ckpt`, and are **frozen at freeze 2** (printed with the run).
- **`slot.conform.chunk_constants` lists only true chunk constants:** EQ6's ρ_{ι,k} and T_e; EQ3's s̄ (a running per-mode population RMS when [P-EQ3] takes CCEQ1 EQ3-m1's repair; the frozen first-batch value otherwise). **EQ3's ŝ is not a chunk constant** (a per-frame running RMS in the carried state); it is checked by `koop.chunk_split` (CCEQ1 EQ1-m7).

**v10.3-8. Pair rows, negatives and warm-up per family, with static shapes** (CCEQ2 item 8, EQ6-T1, EQ6-T2; CCEQ1 EQ1-m6).

- `Family.pair_rows = M` (EQ6: **7**); `Family.negatives_count` (EQ4: **8** windows of 300 frames); `neg_plan(meta, rng)` returns **(interaction, start, length, warmup)** (EQ6's warm-up: 7 frames before w₀, E's receptive field).
- **Chunk-aligned windows** (CCEQ2 EQ6-T2 (a)): every stream's pair window occupies the same chunk frames (frames 300–599, with 7 warm-up frames before); a stream with a gap inside the window contributes no term in that chunk (masked; the share logged). The loop is then static in two phases, with EQ6's half-chunk cost. The fallback (b), rows always allocated and masked, is named (+0.35 GiB, pair-row work doubled).
- **One shared prefetch per batch**, sized for the largest declared plan: 8 windows × 307 frames ≈ 40 MB per step at B = 64 (fp32, 32-wide); EQ6 ≈ 27 MB. Small random reads for NVMe.
- **EQ6's shape error (CCEQ2 EQ6-T1) is closed in the harness contract:** a family with pair rows computes law, mark and clock lines on the main rows `[:B]` only; pair rows carry s ≡ 0 and na ≡ 0. `tc.pair_rows_equal` (EQ6's) is extended: pair rows never touch `lawp`; `slot.conform.pair_rows_isolated` holds as in v10.2.

**v10.3-9. Lineage as a union record** (CCEQ2 item 2; CCEQ1 EQ1-m7; EQ5 §3).

```python
@dataclass(frozen=True)
class LineageRecord:                                # one per ancestor run
    family: str; settings: frozendict               # e.g. iv.key, iv.code_solve, chi, acts, ctg.source, tc.source, p3_form
    input_hash: str                                 # R's bundle hash: debleed, kept columns, delta (v10.3-4, -5)
Lineage = frozenset[LineageRecord]                  # a child inherits the UNION of its parents' lineages (fine-tune, warm start, merge)
# Family.taints(rec) -> set[str] declares which records forbid which act forms; W.acts.draw and every run loader check it.
```

- **Declared taints as filed:** EQ5: any record with `iv.key = full` (B4′), `chi = none` (B4) or `iv.code_solve = joint` (B4″) forbids {her_span_free} for the child and every descendant. EQ4: any record whose act reader was unmasked forbids {draw} (`guard.ctga_lineage_no_unmasked`). EQ6: any record with `tc.source ∈ {changes, innovation}` forbids every act form (no act head on a tc checkpoint); J-tc-a's own declaration is [P-ER6]'s. A record with a different `input_hash` from the run's forbids loading at all (`fair.same_inputs`).
- Tests: `guard.lineage_union` (a child of a clean and a tainted parent is tainted), `guard.lineage_loader` (every run loader checks before the first step).

**v10.3-10. `Family.drain(st, scope, d)`** (CCEQ2 item 10). The drain event calls the family's own hook (default: v10.2's `rows.drain_normalised`, which replaces the scoped Ŝ by Ŝ₀ and keeps n). EQ5 drains (σ, Ŝ_L, ζ̂, ζ_{y•}). Test `rows.drain_target_pull_free` per family. Live only; never in training; levels are the operator's.

**v10.3-11. EQ2's hooks** (CCEQ2 items 11–13, EQ2-T2; CCEQ1 EQ1-m6, EQ2-m1, m3).

- **`SecondBase.mread_rest(q)`** (default: refuses), callable only from `head_step` and the rolled-out twin: `guard.ta_twin_caller`, `ta.causal_order`.
- **`wr.sing`**: ς per writer, written by `sing.apply` into the writer record; `ttt.span_scale_order` (phase 0b): the span scale equals max ς over the writers this frame's sweep fits.
- **`gate.lr_per_arm`**: the gate learning-rate grid applied per `w2_step` arm (two span cells, each at its own best lr). **`ruleA.cellwise[w2_step]`** and **`ruleA.k4_flip`** as harness tests (B.6).
- `ttt.span_mu_scale_inert` gains the ς < 1 cell (CCEQ1 EQ2-m1); `ttt.span_scale_slack` logged with a cap and the share above 10 printed (EQ2-m3); `ttt.level_reach_lone` logged (CCEQ3 §3.2).

**v10.3-12. Registries** (CCEQ2 item 14; CCEQ3 item 6 and §3.1 fill). Full lists in B.6 and B.7. In short: *engineering, never Rule A* gains EQ2's condition threshold 10⁴ and the μ scale, EQ5's ε_A, tol₀ and `iv.flat_dtype`, EQ6's β̄ and T_e's floor and cap, the V1–V3 thresholds, ŝ's half-life, the g* ≡ g₀ tie, the act-draw lag (one frame); *reported arms*: `inn_form`, `nonarrival_ref`, `pair_ref`, `inn_sign`, `self_nonarrival`; *family settings*: `ctg.source`, `tc.source`, `iv.code_solve`; *routes*: O5-7 to O5-9, O6-19 to O6-22, CI-1 to CI-3, TC7, TC8; *gate*: B4″ (lineage-tainted; a price, not a level).

**v10.3-13. κ on one footing, with an L-heavy column, size classes and timing-chosen variants** (CCEQ2 O-4, §3, item 15).

- **Owner tags mapped to v10.2's types** (`kappa_types` is an alias of `kappa_shares`): `bf16_mlp` → T; `cscan` → W; `fp32_elem` → D; `graph_loop` → L; EQ5's fp64 small solves → F at its **time** share; "batched small SPD solve (n ≤ 16)" → L.
- **One footing for priors:** v10.2's type priors × each owner's own time shares (the owner knows its composition), with EQ5's fp64 block at a time share ≈ 0.02 (not its FLOP share). Printed beside: **an L-heavy sensitivity column** (per-frame MLPs at B = 64 launch-bound). Both are replaced by phase 0a's measurement.
- **`perf.block_profile` tags kernels by measured bound** (achieved FLOP/s and bytes/s against the card's peak), not by op type.
- **Size classes timed apart:** `perf.chol16` (EQ2's span), `perf.flat48d` (EQ5's fp64 potrf at n = 48 with 49 columns, and the fp32 Schur steps at 49), `perf.chol97` (EQ5's joint solve), at B = 64 and B = 1, forward and backward, on both card classes.
- **Timing-chosen variants** (a registry; phase 0a chooses by measured time, never by loss): EQ3's doubling scan / two-level scan / F1 graph loop; EQ3-T4's `torch.compile` against one fused carry loop; EQ6's CUDA graph or `torch.compile` on its per-frame loop.
- **TF32 block names reconciled:** `ttt.step`, `ttt.K`, `ttt.solve` (EQ2); `koop.scan` (EQ3); `ctg.decode` (EQ4); `iv.solve`, `iv.flat` (EQ5); `tc.decode` (EQ6). `num.tf32_scope` checks them.

**v10.3-14. Aliases** (`names.aliases`; CCEQ2 item 16; CCEQ1 EQ1-m6): `f01`, `mu01` → `mu01_her`; `negatives_source` → `negatives`; `neg_index` → `neg_plan`; `inp.flag_ring` → `inp.keep_n`; `kappa_types` → `kappa_shares`; O4-a…e ↔ O4-1…5 ↔ K-a…e; TC1…TC8 ↔ O7-1…O7-8; `'1, late'`, `'1, buffered'`, `1` → `buffer`; `'1, next_write'` → `shift`; `chunk.neg` → `negs.windows`.

**v10.3-15. Numerics hooks for the EQ files and ER6** (supports only; each owner chooses within its file).

- **`iv.flat_dtype ∈ {fp32, fp64_her_block}`**: with `fp64_her_block` the her-indexed moment entries (S^{kk}_{∘·}, S^{y∘}; ≈ 259 k numbers per stream) are stored in fp64 (≈ +1.2 GiB checkpointed at B = 64). The guard's tol₀ follows it (10⁻⁵ / 10⁻⁴). Engineering, set before any run.
- **`iv.flat_dof`** = n_eff − rank(A♭) per (bin, slot), and the share with flat_dof ≤ 0; **`iv.lived_share`** per cell (1 − ζ̂/(ζ̂ + Ŝ_L[0,0])); both logged, read by nothing (CCEQ1 EQ5-m3; CCEQ2 EQ5-T2).
- **`num.sg_transparent`** (v10.3-1) and **`num.envelope_grad`**: a family may write a stopped factor in the envelope form (CCEQ1 EQ5-m2: Q♭ = D♭ + ρnI − B♭ᵀX − XᵀB♭ + XᵀA♭X, with X and Z stopped); `num.envelope_forward_equal` checks forward values unchanged.
- **`tc.inn_null`** (CCEQ1 EQ6-m2): a synthetic confounded generator at keep on and off; the residual contrast printed. Hosted for EQ6, ER3 and ER6.

**v10.3-16. Memory rows** (CCEQ2 item 18; `mem.reserved` replaces every row; rule ≥ 1.8 GiB headroom with a display, ≥ 2.0 headless; reserved = allocated × 1.15 until measured).

| Pair (B = 64 unless named) | Headroom (GiB, with a display) | Source |
|---|---|---|
| H6 EQ2 memory, `line` (the first run) | ≥ 8.4 | EQ2 §10.1 |
| H6 EQ2 stage B; stage B on a span checkpoint | ≥ 6.8; ≥ 6.4 | EQ2 §10.1 |
| O4 EQ3 stand-alone (scan saved; recompute) | ≥ 11.0; ≥ 13.5 | EQ3 §13 |
| O5 EQ4 stand-alone; J-ct-a | ≥ 13; ≥ 12 | EQ4 §10 |
| O6 EQ5 at the 1-s tick | ≥ 6.9 (EP5's 8.5 less the flat factors) | EQ5 §9 |
| **O6 EQ5 at `tick = frame` (the first gate)** | **≈ 4** (flat factors every frame, ≈ 2.9 GiB; CCEQ2 EQ5-T3); named fallback 10-frame segments | CCEQ2 |
| **O6 EQ5 at `frame` with `fp64_her_block`** | **≈ 2.8**; passes the rule | v10.3-15 |
| O7 EQ6 with chunk-aligned static pair rows | ≥ 11 (+0.35 under fallback (b): ≥ 10.6) | EQ6 §11.2; CCEQ2 |
| the shared prefetch (8 × 307 frames) | ≈ 40 MB pinned host memory per batch ahead | v10.3-8 |
| [P-ERn] | owner's, before its 0b group | — |

**v10.3-17. The hosted table: [P-EQn] filled; [P-ERn] placeholders** (CCEQ2 item 17; CCEQ3 §3.1 fill; CCEQ1's recounts). Each row is three lines, counted by its owner; none changes a v10 line.

| # | Setting (kind) | Owner | Count (R sym. / R wr.) | Against (same footing) | 0b group |
|---|---|---|---|---|---|
| H2 | `p3_form` | EN2 | strong 476, complete 586 (S 395 / 505) | — | R; P3 |
| H3–H5 | H′; J-ae′; body; path, J-p1, J-p2, J-ae-p | EN3–EN5 | as v10.1 | as v10 | as v10 |
| **H6** | `second = ttt`, `w2_step` ∈ {line, span}; with `acts = efference`: J-ta″ | **EQ2** | **`line` 644 / 723; `span` 726 / 805; memory alone 385 (`line`) / 467 (`span`, R sym.)**. First home run frozen at `line` | EP2: same / +13 | ttt; acts |
| **O4** | `family = koop`; J-k1 `second = koop` | **EQ3** | **285 / 364; J-k1 375 / 454**; J-k-a not written (acts refused) | EP3: same | slot.O4 |
| **O5** | `family = ctg`; J-ct-inn; **J-ct-a as `ctg.source = draw`** (moved from H6′) | **EQ4** | **285 / 364; J-ct-inn 372 / 451; J-ct-a 638 / 717** | EP4: same; J-ct-a +83 over EP2's sketch | slot.O5; acts |
| **O6** | `family = iv`, `iv.code_solve = flat`; J-iv-a; J-ci′ | **EQ5** | **539 / 618 (+10.5 % / +9.0 %); J-iv-a 713 / 792; J-ci′ 399 / 478** | EP5 488 / 567 | slot.O6 (+ O5 for J-ci′) |
| **O7** | `family = tc`; J-tc-inn (`tc.source = innovation`); arm (1·A) | **EQ6** | **weak 560; strong 580 / 663; J-tc-inn 610; 630 / 713; (1·A) 585; 605 / 688** | EP6: same | slot.O7 |
| J-tc-inn-v | J-tc-inn on the shared input stage | CCEQ2 | 713 (no line change) | — | **under v17 every J-tc-inn run is J-tc-inn-v**, because the input stage is shared (v10.3-4) |
| J-iv♭-ct | EQ5's flat solve on EQ4's event codes | CCEQ1 (proposed) | ≈ 560–600 (estimate) | J-ci′ | not configurable until filed |
| J-tc-inn² | compensator on both seats | CCEQ1 (proposed) | ≈ 618 weak (estimate) | J-tc-inn | not configurable until filed; a new route beside `seek.forecast` if filed |
| **[P-ER1]** | `family = ?` (satiable body variables; ϑ_N's site by construction) | ER1 | owner's | owner's nearest earlier line | slot.O8 |
| **[P-ER2]** | `family = ?` or `second = ?` (voice-activity projection, the timing component) | ER2 | owner's | EQ6 at equal state | slot.O9 |
| **[P-ER3]** | `family = ?` (a learned e-process of contingency) | ER3 | owner's | J-tc-inn at equal state | slot.O10 |
| **[P-ER4]** | `family = ?` or `second = ?` (replay as the write rule; `gap_replay` hook) | ER4 | owner's | EQ2, the map family | slot.O11 |
| **[P-ER6]** | EQ5, EQ4, EQ6 repairs (no line change claimed); **J-tc-a** as `tc.source = draw` with `acts_forms = {draw}` | ER6 | J-tc-a owner's (CCEQ3's estimate ≈ 1,000 R wr.; CCEQ1's ≈ 910 weak) | J-ct-a, EQ6 | slot.O7 + acts |

**Until an ER owner files,** its row is not configurable: no B.1 block, no B.10 column value, no route, no memory row. A set that would hold it shows "[P-ERn] pending". When filed, the owner supplies its `Family` (or `SecondBase`) members, its `acts_forms` and certificate (if any), its `taints`, its `buffers`, its κ shares, its B.10 column and its routes under the reserved prefix; the conformance group of v10.2-2 plus v10.3's tests reruns on it.

**v10.3-18. Stale rows removed** (CCEQ2 O-6, O-7, item 19).
- **EQ5 is native** (`iv_step(inp, sch, st, W, cfg)`); EQ1's EP5 adapter is removed. `sch.chunk_start` and `sch.solve_tick` both exist.
- EQ6's `pair_rows` is 7, not 4; EQ3's `cd_her` is code° with `acts_forms = ∅`; J-ct-a is O5's setting with its own `read`.
- **`ttt.span_cond`** (the assert at 26,881) runs in phase 0b on synthetic tensors only. During training the condition is logged on logged steps only, the 65 × B small eigensolves are skipped on unlogged steps, and EQ2's pre-registered μ_min doubling is the only action. No raise inside a multi-day run.

### Nestings and departures, exact by flags (v10.2's tables hold; added)

| Arm | Flags | What it is | Test |
|---|---|---|---|
| v10.2 on every setting | no family; **`inputs.debleed = off` on a diagnostic cache** | v10.2 (and v10.1, v10) bit for bit | `nest.v10_0a` (0a) |
| folded gaps | `fold_gaps` on | the unfolded two-step sequence, to fp32 tolerance | `slot.conform.gap_fold` (0b) |
| act draw in the harness | `W.acts.draw` | the family's in-step head, bit for bit | `slot.conform.act_draw_lag` (0b) |
| guard in sg-transparent mode | `num.sg_transparent` | forward values bit-identical | `num.sg_transparent_forward_equal` (0a) |

**Departure table** (added rows): EQ4's in-step head → `W.acts.draw` (v10.3-3); EQ6's step-time b̂ from M1 → the shared V1 (v10.3-4); EQ3's absence rows → folded coefficients (v10.3-6); EQ6's per-stream w₀ → chunk-aligned windows (v10.3-8); EQ1's step-time `inputs.debleed` → the offline stage (v10.3-4); EQ1's Jacobian guard → the contract of v10.3-1. Test: `nest.departures`.

## In words

- What she does is unchanged: no line moved and no token was added.
- **One rule now decides whether an act head may read something**, and it is the property the record wanted all along: whatever the reader is, it must not change when only what her own acts explain changes. A family proves it either by never touching her source (a table that keeps her draw rows apart) or by touching it and showing invariance (a solve that partials her keys out). The test now sees through stop-gradients, scales its tolerance to the state, and must fail on the unguarded reference, so it cannot pass by being weak.
- **An act head can only read a typed object** that the family's own constructor built after that test passed, on a checkpoint whose whole ancestry allows it.
- **Her draw for frame t is formed at the end of frame t − 1 and handed to step t**, which is when the act lines that need it read it.
- **Recording bleed is cleaned once, offline, before her body map is fitted, for every set.** No step ever sees his raw voice. Which voice columns were removed on which vendor is printed beside every result that could depend on it.
- **The clock-lag field the earlier version relied on does not exist;** it is now marked absent and read by nothing.
- Absences are folded into the next frame, so every stream has 600 frames and every family's scan, prepass and loop line up.
- **Five new designs (ER1–ER4, ER6) have reserved places** and become configurable only when filed and tested.

---

## 1. Every objection from the EQ critics against EQ1, with its repair and where it sits

| # | Objection (critic, code) | Repair | Where |
|---|---|---|---|
| 1 | **The zero-Jacobian guard refuses EQ5's exact partialling forever; a Jacobian test is blind behind a stop-gradient** (CCEQ2 O-1, serious for implementability; CCEQ1 EQ1-m1; CCEQ3 §3.1 item 1, ruling 3) | one contract (invariance under the family's her-span group) with two certificates: (a) not formed with (bit-exact substitution and traced graph), (b) formed with but invariant (value perturbation **and** derivative along T1/T2 generators, per-state tolerance, power check against the reference reader); both under `num.sg_transparent`; the full-Jacobian form retired as the contract | v10.3-1; §2.5; A.10 item 9; B.4 |
| 2 | typed door on act-head inputs (CCEQ2 O-1, item 1) | `ActReadable` built only by `Family.act_reader`; `W.acts.draw` refuses any other tensor, a missing guard hash, an undeclared form, a tainted lineage; O6-22 closed | v10.3-1, -2; B.7 |
| 3 | **acts admitted by `cd_her ≠ None`**, which EQ3 (code° exported) and EQ4 main (code° from the full lift) defeat (CCEQ1 EQ1-m2; CCEQ2 O-6, item 3) | `acts_forms(cfg)` and `acts_allowed`; per-family declarations; `slot.conform.reenter` tests the declaration | v10.3-2 |
| 4 | **the act draw must reach step t; v10.2 attached acts after the step** (CCEQ1 EQ1-m3) | `ActDraw` formed after t − 1, read by step t; `reenter` unchanged; `slot.conform.act_draw_lag`, `guard.act_draw_no_future` | v10.3-3; §2.4 |
| 5 | `inp.eps` filled by the harness, one source (CCEQ2 item 9; §1.2) | `inp.eps = inp.act_draw.ε` | v10.3-3 |
| 6 | **debleed placed at step time fails the Principle-3 door** (CCEQ2 O-2, item 4; CCEQ1 EQ1-m5; CCEQ3 §3.1 item 4) | one offline phase-0a stage before R's pre-fit, decided once for every set; no step reads native voice (`p3.debleed_offline`) | v10.3-4; §2.6; B.3 |
| 7 | three debleed definitions across EQ1, EQ4, EQ6 (CCEQ1 EQ1-m5; CCEQ3 item 4; CCEQ2 EQ6-T5) | one V1 and one V2 for every family ([P-ER6]'s form when filed; until then EQ4's with CCEQ1's and CCEQ3's repairs); V3 and EQ6's pair-row rule are family scorer rules on one shared voice-masked cache | v10.3-4 |
| 8 | the kept-column table to be printed and hashed (CCEQ3 §3.1 item 4, §3.4; CCEQ2 EQ4-T2) | B.12's table, beside every per-vendor and voice result; in `fair.same_inputs`; `data.vendor_from_validity`; "voice columns differ by vendor" | v10.3-4; B.8; B.12 |
| 9 | the door cannot see the offline subtraction (CCEQ3 §3.4) | `p3.debleed_bound` and the door label | v10.3-4; B.8 |
| 10 | anchor numbers on cleaned voice (CCEQ3 item 4) | label beside the anchor | v10.3-4; B.8 |
| 11 | disk and cache for the voice-masked readings (CCEQ2 O-2) | one shared voice-masked cache, on demand, +0.75, ≈ 36 GB; total ≈ 75–110 GB stated | v10.3-4; B.2 |
| 12 | **the QC clock-lag field does not exist** (CCEQ1 EQ1-m4; CCEQ2 §4, item 5; CCEQ3 item 3) | verified from qc.py; `qc_clock_lag = absent`, read by nothing; M2 leads; M1 a check; δ = 3 fallback; Q′ filters; README row noted for the operator | v10.3-5; B.3; B.11 |
| 13 | **no gap representation for chunk scans; absence rows break L** (CCEQ2 O-3, item 6) | gaps folded into the first frame after; `inp.gap`, `inp.Delta`, `inp.back`; `slot.conform.gap_fold` | v10.3-6 |
| 14 | `sch` to carry `chunk_start`, `solve_tick`, gap bits, pair flags and per-row chunk constants; buffers saved and frozen (CCEQ2 item 7; CCEQ1 EQ6-m5) | `sch` slice and `Family.buffers()`; moved only in `after_backward`; saved in ckpt; frozen at freeze 2 | v10.3-7 |
| 15 | `slot.conform.chunk_constants` lists ŝ for O4 (CCEQ1 EQ1-m7) | ŝ moved to `koop.chunk_split`; the test lists ρ, T_e, s̄ | v10.3-7 |
| 16 | pair rows (7), negatives (8), warm-up frames, prefetch sizing (CCEQ2 item 8; CCEQ1 EQ1-m6) | declared per family; `neg_plan` with warm-up; one shared prefetch ≈ 40 MB | v10.3-8 |
| 17 | static-shape rows; EQ6's shape error (CCEQ2 EQ6-T1, T2) | chunk-aligned windows; law, mark and clock on `[:B]`; pair rows s ≡ 0, na ≡ 0; fallback (b) named | v10.3-8 |
| 18 | **lineage as a union record**, with `iv.code_solve` and `chi`; B4, B4′, B4″ tainted (CCEQ2 item 2; CCEQ1 EQ1-m7) | `LineageRecord`, `Lineage` as a union; `Family.taints`; checked by `W.acts.draw` and every loader | v10.3-9 |
| 19 | `Family.drain(st, scope, d)` (CCEQ2 item 10) | hook with v10.2's normalised drain as default | v10.3-10 |
| 20 | **EQ2's hooks missing: `mread_rest`, `wr.sing`, per-arm lr cells, Rule A tests** (CCEQ2 items 11–13, EQ2-T1, T2; CCEQ1 EQ1-m6) | all four; `ttt.span_scale_order` | v10.3-11; B.6 |
| 21 | `ttt.span_cond` as an assert in a multi-day run (CCEQ2 O-7) | phase 0b only; logged at run time; μ_min doubling the only action | v10.3-18 |
| 22 | registries (CCEQ2 item 14; CCEQ3 item 6 and the fill) | engineering list, reported arms, family settings, routes, B4″ | v10.3-12; B.6; B.7 |
| 23 | **κ priors overstate the tensor-core share of per-frame loops** (CCEQ2 O-4) | L-heavy column beside; `perf.block_profile` by measured bound; phase 0a decides | v10.3-13; B.1 |
| 24 | κ owner tags, size classes, timing-chosen variants, TF32 names (CCEQ2 item 15, §3) | tag map; `perf.chol16`, `perf.flat48d`, `perf.chol97`; variant registry; names reconciled | v10.3-13 |
| 25 | aliases (CCEQ2 item 16; CCEQ1 EQ1-m6) | `names.aliases` | v10.3-14 |
| 26 | **the [P-EQn] cells** (CCEQ2 item 17; CCEQ1 EQ1-m6; CCEQ3 §3.1 fill; all three) | hosted table at CCEQ1's recounts; J-ct-a to O5; B.10 columns filled with the critics' corrections marked | v10.3-17; B.10 |
| 27 | memory rows (CCEQ2 item 18) | EQ5 at `frame` ≈ 4 GiB; fp64 her block ≈ 2.8; EQ6 static rows | v10.3-16 |
| 28 | **B.1 and B.2 carry the EP blocks** (CCEQ2 O-5, item 19) | B.1 and B.2 at the EQ blocks, with EQ5's two footings and EQ6's merged-row sensitivity | B.1; B.2 |
| 29 | stale adapter rows: EP5's adapter; EP6's pair rows; J-ct-a as H6′; EQ3's code (CCEQ2 O-6) | removed or corrected | v10.3-18; v10.3-17 |
| 30 | κ footing not fair across owners (CCEQ2 §1.5 "fair", §3) | one-footing column (v10.2's priors × owners' shares) and L-heavy column for every block | B.1; B.2 |
| 31 | B.7 and the O6 cells are EP5's (CCEQ3 item 2) | EQ5 §13 and §17 verbatim; `guard.o6_key_her_source_free` retired; "every O6 configuration with acts raises until `guard.act_reader` has run on the first gate checkpoint" | B.7; B.10 |
| 32 | the `seek.forecast` v16 wording (CCEQ3 item 5) | "held in no state; computed only as an evaluation (D, B5), read by nothing" | B.10 |
| 33 | **the cut order could rank sets** (CCEQ3 item 6) | label: the cut order applies only inside a set the operator has chosen, on an overrun the operator has accepted; it never selects, ranks or proposes a set; the pick counts are an illustration | B.9 |
| 34 | numerics the EQ critics asked of EQ5 that need harness support (CCEQ1 EQ5-m1, m2, m3; CCEQ2 EQ5-T1, T2) | `iv.flat_dtype`, per-state tolerance, `num.envelope_grad`, `iv.flat_dof`, `iv.lived_share` (choices are [P-ER6]'s) | v10.3-15 |
| 35 | EQ6's keep-weight scope needs a test (CCEQ1 EQ6-m2) | `tc.inn_null` hosted | v10.3-15 |

**Serious objections against the parent: one (row 1, CCEQ2), repaired.** No repair adds a line or a token to any display.

---

## 2. Code base structure (v10.2 §2 holds; changed files and lines only)

### 2.1 Modules changed or added

- **`slots/protocol.py`**: `Family.acts_forms`, `acts_allowed`, `act_reader`, `taints`, `buffers`, `drain`, `gap_replay` (optional), `negatives_count`; `SecondBase.mread_rest`; `ActReadable`, `ActDraw`, `Lineage`.
- **`harness/guards.py`**: `guard_act_reader` (§2.5), `guard.lineage_*`, `guard.act_draw_no_future`; the Jacobian form kept only as certificate (a)'s traced-graph check.
- **`harness/acts.py`**: `W.acts.typed`, `W.acts.draw` (the record for t + 1); `reenter` unchanged.
- **`p0/input_stage.py`** (new; replaces `inputs/debleed.py`): V1, V2, Q′, M2, M1, δ (§2.6); `materialise`; the voice-masked cache on demand.
- **`harness/qc.py`**: `qc.dead_time` with `qc_clock_lag = absent`.
- **`data/iterator.py`**: gap folding; chunk-aligned pair windows; one shared prefetch; `neg_plan` with warm-up.
- **`harness/train.py`**: `train_chunk` and `family_loop` v10.3 (§2.4).
- `harness/perf.py`: bound tags, size classes, variant registry, the L-heavy column.
- `num/`: `sg_transparent`, `envelope_grad`, `tf32_scope` names.
- `harness/ckpt.py`: lineage records; buffers saved and frozen.
- `harness/rows.py`, `harness/routes.py`, `harness/registry.py`: B.6, B.7, B.10.
- `slots/On/adapter.py`: the EP5 adapter removed; O5's J-ct-a `read`; O7's static pair rows.

### 2.2 Flags (v10.2 §2.2; changes)

- **Engineering (never Rule A, never an operator row):** v10.2's list; `inputs.debleed = phase0` fixed for every set (`off` only on the diagnostic cache of `nest.v10_0a` and EQ4's diagnostic cell, labelled "R fit on cleaned features applied to raw ones; a diagnostic"); `fold_gaps`; `num.sg_transparent` (guard only); `iv.flat_dtype`; tol₀; the act-draw lag (one frame); the pair-window alignment; B.6's list.
- **Fidelity items (never loss):** v10.2's.
- **Rule A arms:** v10.2's, with `w2_step` under the cell rule and per-arm lr cells (B.6).

### 2.3 Operator rows

No new u slot. `rows.no_place` covers the extended set (B.10). `gap_replay` keeps its place in `own.time`; v17 adds a hook, not a level.

### 2.4 Forward pass (every setting and flag) and the chunk step

`map_step` is v10.1's, unchanged (30 lines, EP1 §2.4); its act head stays inside it. The chunk step and the default family loop (each ≤ 30 lines; shapes in comments):

```python
def train_chunk(batch, st, W, cfg):                                     # v10.3: one chunk; B streams (+ static pair rows); L = 600
    slot = W.slot; negs = batch.negs if slot.negatives == 'cache' else None   # one shared prefetch, one batch ahead (v10.3-8)
    pre = slot.prepass(batch, st, W, cfg)                               # J-k1's scan; aligned with frames (gaps folded, v10.3-6)
    if slot.kind == 'family':                                           # run-level flag: no branch on data
        rows = batch.with_pair_rows(negs, slot.pair_rows, aligned=True) # pair windows on frames 300-599, 7 warm-up frames before
        outs, auxs, st = slot.run_chunk(rows, st, W, cfg)               # default family_loop
        st = st.replace(trk=W.keep.flags_post(auxs, st.trk)) if slot.keep_lag == 'reader_only' else st
    else:
        outs, auxs = [], []
        for t in range(batch.L):                                        # map path: v10.1's map_step, head inside it
            (cd_her, mu, var), st = map_step(batch.frame(t), batch.sched(t, pre), st, W, cfg)
            outs.append((mu, var)); auxs.append(W.second.aux_out(st))   # aux_out carries wr.sing for the span scale (EQ2)
        auxs = stack(auxs)
    L = W.L_pred(batch.main_rows(outs), batch.targets, batch.valid, cfg.p3_form) + W.b_vib * W.vib_kl()   # pair rows never in L_pred
    terms = slot.score(auxs, batch.chunk_view(), st.carry, negs)      # declared terms; negatives only through negs
    for name in terms: L = L + W.term_weight(name, cfg) * terms[name]  # none rewards his expressions
    st = st.replace(carry=slot.carry_out(auxs, st.carry))
    return L, tree_map(sg, st)                                          # detached between chunks; resets only at a life's birth

def family_loop(slot, batch, st, W, cfg):                               # Family.run_chunk's default
    outs, auxs, trk, drw = [], [], st.trk, st.act_draw                  # drw: ActDraw for this frame, formed after the last one
    for t in range(batch.L):                                            # [B(+M*B), ...] per frame; folded gap on the frame after it
        inp = batch.frame(t).with_keep(W.keep.serve(trk, slot.keep_lag)).with_draw(drw)   # inp.act_draw; inp.eps = drw.eps
        inp, st = slot.reenter(st.act, inp, st, cfg) if cfg.acts else (inp, st)          # the act rendered at t-1 re-enters
        so, st = ckpt(slot.step, every=slot.ckpt_every)(inp, batch.sched(t), st, W, cfg)  # sched: ticks, gap bits, pair flags, buffers
        kf, trk = W.keep.flag_from_aux(so.aux, inp, trk)                # v10's keep_flag on rd, mu01_her; no grad
        if cfg.acts:                                                    # run-level flag; acts_forms(cfg) non-empty or config raised
            st = st.replace(act=drw.a)                                  # the act of frame t, re-entering at t+1
            drw = W.acts.draw(W.acts.typed(slot, so, st, cfg), inp, cfg)   # ActReadable only; EN3's head on sg(reader_t) -> record for t+1
        outs.append((so.mu, so.var)); auxs.append(so.aux)
    return outs, stack(auxs), st.replace(trk=trk, act_draw=drw)
```

The optimiser step is followed by `slot.after_backward(stats)` once per chunk (no gradient; buffers move only here). Every branch is on a run-level flag or a host integer.

### 2.5 The guard procedure (harness; exempt; phase 0b; synthetic states)

```python
def guard_act_reader(slot, cfg, rng):                                   # v10.3-1: one definition, two certificates
    for form in slot.acts_forms(cfg):                                   # empty => acts refused at configuration
        cert = slot.cert(form)                                          # 'not_formed_with' | 'formed_with_invariant'
        for cell in PULL_FLOOR_CELLS:                                   # every (pull, floor) cell
            for st in slot.synthetic_states(cfg, cell, rng, kinds=('random', 'early_life', 'near_rank_change')):
                r = lambda s: slot.act_reader(form, s, cfg).payload     # evaluated with num.sg_transparent on
                if cert == 'not_formed_with':
                    assert bit_equal(r(st), r(slot.substitute_her_source(st, rng)))
                    assert traced_leaves(r, st).isdisjoint(slot.her_source_leaves(st))
                    continue
                for g in slot.her_span_group(st, rng, n=8):             # T1, T2 on lived rows; T3 on pseudo-rows where declared
                    tol = max(slot.tol0(cfg), slot.leak_bound(st, g))   # per-state tolerance; > 1e-3 reported "near a rank change"
                    assert rel(r(g.apply(st)), r(st)) <= tol            # value perturbation
                    assert rel(jvp(r, st, g.tangent(st)), r(st)) <= tol # derivative along the generator, through every sg
                    ref = lambda s: slot.act_reader(slot.reference(form), s, cfg).payload
                    assert rel(ref(g.apply(st)), ref(st)) > 1e-2        # power: the unguarded reference must move
                log.guard(slot.name, form, cell, st.kind, tol)
        slot.register_guard_hash(form, cfg)                             # ActReadable.guard_hash; checked by W.acts.draw
```

It reruns on every gate checkpoint of a family with a declared form (on stored, not synthetic, states) and before any second-wave act stage (B.3).

### 2.6 Phase 0a: the input stage and the dead time (harness; CPU; once, before R's pre-fit; frozen with R's hash)

```python
def p0_input_stage(dev, qc, rng):                                       # v10.3-4, -5; [P-ER6]'s V1/V2 form replaces fit_v1/flag_v2 when filed
    adm = [i for i in dev if abs(qc[i].audio_s_diff_AB) <= .05 and abs(qc[i].video_s_diff_AB) <= .05
           and min(qc[i].own_speech_jaw_contrast) > 0]                  # Q': the QC fields that exist
    out = {}
    for v in VENDORS:                                                   # stratified by vendor
        I = [i for i in adm if i.vendor == v]
        S = spans_listener_quiet(I, min_s=1.0, word_pad=0.5, vad_q=.95, voiced_q=.95)   # CCEQ1 EQ4-m1: her VAD, voiced share below quiet p95
        S0 = spans_neither(I)
        (beta, o), ci = fit_v1(I, S), boot(I, lambda J: fit_v1(J, S), n=1000, rng=rng)
        if ci.beta_lo <= 0 or abs(o) == 30: beta, o = 0.0, 0            # "bleed below detection"
        Ic = [debleed_energy(i, beta, o) for i in I]                    # V1 at 100 Hz, before the bin mean
        kept, diag = {}, {}
        for c in VOICE_COLS:                                            # loader.VOICE_COLS: the nine voice columns
            sig = lag_signature(Ic, S, c, o, near=1, far=range(3, 11), rng=rng)   # CCEQ3: co-modulation peaked at the acoustic lag
            dd = level_shift_placebo(Ic, S, S0, c, rng)                 # CCEQ1 EQ4-m2: placebo speaker envelope, same transform
            kept[c] = not (sig.flag or dd.ci_hi < -.10)                 # remove on the leak's signature or a suppression gate only
            diag[c] = (sig, dd, comod_slow(Ic, S, c, lags=range(3, 31)))   # slow co-modulation printed, read by nothing
        m2 = [p for p in lift_profiles(Ic, ('ff', 'vv', 'fv', 'vf'), lags=range(-5, 6), q=.90) if p.measured]
        m1 = m1_check(Ic, S)                                            # a check: can only lengthen delta
        terms = [(abs(p.centre), p.spread) for p in m2] + ([m1.term] if m1 and m1.longer else [])
        out[v] = dict(beta=beta, o=o, kept=kept, diag=diag,
                      delta=2 + ceil((max(a for a, _ in terms) + 2 * max(s for _, s in terms)) / .1) if terms else 3)
    return R_bundle_add(delta=max(out[v]['delta'] for v in VENDORS), qc_clock_lag='absent',
                        debleed={v: (out[v]['beta'], out[v]['o']) for v in VENDORS},
                        kept={v: out[v]['kept'] for v in VENDORS}, diag={v: out[v]['diag'] for v in VENDORS})
```

Then, once: `materialise(shards, bundle)` (V1 applied, V2's removed columns at validity 0, both seats), R's pre-fit on the materialised features, the fp32 readings cache; the voice-masked cache only if V3 or EQ6's pair-row rule fires. Every threshold (1 s, ±0.5 s, the 95th percentiles, ±30 ms steps, 0.05 s, −0.10 SD, ±1 and 3–10 frames, the 90th percentile, ±5 frames) is engineering, pre-registered, never chosen by loss.

### 2.7 Tests: new or changed in v10.3 (v10.2 §2.5 holds otherwise)

| Test | Content | Item | Phase |
|---|---|---|---|
| **`guard.act_reader`** (replaces the Jacobian form) | §2.5 per family and form; reruns on every gate checkpoint with a declared form | v10.3-1 | 0b; gates |
| `num.sg_transparent_forward_equal`, `num.envelope_forward_equal` | forward values unchanged | v10.3-1, -15 | 0a |
| `slot.conform.acts_typed`, `slot.conform.acts_refused`, `slot.conform.reenter` (amended) | untyped tensors, undeclared forms, missing hashes raise | v10.3-1, -2 | 0b |
| `slot.conform.act_draw_lag`, `guard.act_draw_no_future` | the record at t bit-identical in both orders; no frame ≥ t moves it | v10.3-3 | 0b |
| `p3.debleed_offline`, **`p3.debleed_bound`**, `fair.same_inputs` (with the kept-column table), `data.vendor_from_validity` (log) | v10.3-4 | | 0a / 0b |
| `qc.dead_time` (Q absent, M2, M1, fallback, freeze) | v10.3-5 | | 0a |
| `slot.conform.gap_fold` | folded equals unfolded | v10.3-6 | 0b |
| `slot.conform.chunk_constants` (amended list), `slot.conform.buffers_frozen` | v10.3-7 | | 0b |
| `slot.conform.pair_rows_static`, `tc.pair_rows_equal` (extended), `cache.prefetch_bit_equal` (8 × 307) | v10.3-8 | | 0a / 0b |
| `guard.lineage_union`, `guard.lineage_loader` | v10.3-9 | | 0a |
| `rows.drain_target_pull_free` per family | v10.3-10 | | 0b |
| `guard.ta_twin_caller`, `ta.causal_order`, `ttt.span_scale_order`, `ttt.span_mu_scale_inert` (ς < 1 cell), `gate.lr_per_arm`, `ruleA.cellwise[w2_step]`, `ruleA.k4_flip` | v10.3-11 | | 0b / Rule A |
| `perf.block_profile` (bound tags), `perf.chol16`, `perf.flat48d`, `perf.chol97`, `perf.variant_choice`, `num.tf32_scope` (names) | v10.3-13 | | 0a |
| `names.aliases` (extended), `rows.no_place`, `slot.conform.routes` | v10.3-12, -14 | | 0a |
| `tc.inn_null` (hosted) | v10.3-15 | | 0b |
| `ttt.span_cond` | phase 0b only | v10.3-18 | 0b |

**Nothing trains until phase 0a passes; no gate runs until its own 0b group passes.** These are code tests on synthetic tensors, not experiments.

## 3. Shapes, parameters, cost and memory

- **Parameters:** every v10 setting as v10 (≈ 0.70–1.28 M). **v10.3 adds none:** the contract, the typed door, the draw record, lineage, folding, the schedule slice and the registries have no parameters; β̂ and ô per vendor, the kept-column table and δ are phase-0a measurements (frozen with R's hash), not learned. The hosted families as filed: EQ2 memory + acts as EN6 + ≈ 0.32 M + EN3's head; EQ3 ≈ 1.2–1.35 M; EQ4 ≈ 1.1 M; EQ5 ≈ 0.59 M beside v10's read side; EQ6 ≈ 1.27 M. [P-ERn]: owners'.
- **State:** v10's per setting; per family as filed; plus the `ActDraw` record (≈ 2·d_act + 4 numbers per stream) and the lineage record (host-side).
- **Inputs and outputs:** both people's 65 cleaned features and validity per 100-ms window (the stored features after the input stage); outputs (μ, σ²) per target person and horizon, and, with acts, her typed act.
- **Compute per frame:** v10's (1.9–19 M multiply-adds forward, both seats), unchanged. The draw record moves where EN3's head runs, not how much it computes. The input stage adds nothing live (offline only). **Every hosted family stays inside the 10-Hz live budget on the Mac** (`slot.conform.cost`).
- **Memory:** v10.3-16. **Disk:** ≈ 75–110 GB (re-materialised features, the main cache, and the voice-masked cache if it fires).

## 4. Training data and objective (v10 §4 holds)

- **Data:** the Seamless Interaction **train** split: both people's 65 cleaned features and validity per 100-ms window (training/data/README.md and loader.py, read for shapes only; no data opened), **after the one offline input stage** (V1, V2, Q′), plus declared negative windows from the fp32 readings cache. Lives chained by the iterator; gaps follow the **synthetic gap law (labelled)**, one gap-blind definition per family, folded into the next frame.
- **Objective:** L_total = L_pred (the masked Gaussian NLL of both people's observed features at 2–30 s horizons; her targets from code°, his from code• under `strong`) + the VIB term + each setting's own learned-state terms + each slot's declared `score` terms (EQ3's L_lin; EQ4's L_pair and, with J-ct-a, L_self on her own command; EQ6's L_time, L_type, L_dist, L_pair; EQ2 and EQ5 none beyond their own). **The keep flag, the guards, the draw record's bookkeeping, κ̂, the dead time, the input stage and every log carry no gradient.** Pair rows enter no L_pred term.
- **No term rewards, scores or selects his expressions.** L_pair tells an aligned recording from a shifted one; L_time and L_type are likelihoods of both people's changes; L_self fits her own command.
- **Learned, not derived:** every rate, gain, key, lift, contrast, law, influence key and act head is fitted to this objective; the constants are labelled engineering or phase-0a measurements. **No named situation, behaviour or emotion category appears in any line, head, flag, slot, type, test, record or log name.**
- **Why this objective gives her state what the Principles ask:** v10 §4 holds (forecasting both people over 2–30 s from a state carried across gaps makes the state hold what of the lived past predicts each person's next minute; reading him through her own body map in every reader puts the other in her coordinates, Principle 3; no label enters, Principle 1). v10.3 adds that every family trains on the same cleaned inputs, the same dead time, the same flag, the same act-draw timing and one act-reader contract, so what differs between families in any comparison is the operation.
- **Batching:** chunks of 600 frames at B = 64 (or the slot's named condition); state detached between chunks with each slot's `carry`; reset only at a life's birth.

## 5. Recipe, gate, baselines (v10.2 §5 holds)

- **Gate:** 20 % of a full run per supported setting, after its 0b group; alive bands before Rule A.
- **Baselines:** v10's (GRU, Mamba-2, GDN, TXL, WST, EB1, ν = ∞, GDN-κ; the gap-blind 2 × 2 per family) and the hosted owners' (EQ2 `line` against `span` and acts against the memory-ablated head; EQ3 against `nest.lru` and β_lin = 0 at equal state; EQ4 against J-a-eq and EK2-eq; EQ5 against B1, B4, B4′, B4″ and D (B5); EQ6 against EO3 repaired and EP4 at equal state, 1,296 entries each).
- **Every comparison at one input stage (one hash) and one `qc.dead_time`.**

## 6. Comparison with existing operations (v10.2 §6 holds; what v10.3 adds)

- **Attention, SSMs (S4, Mamba), linear attention and fast weights (DeltaNet, GDN, Titans, TTT), gated cells (LSTM, GRU), memory networks (NTM, DNC), Kalman fast weights:** v10's comparison holds for the map family and the hosted EN settings; each hosted family carries its owner's comparison and the EQ critics' special cases (NLMS ⊂ APA ⊂ RLS with profiled RLS beside it; EQ3 at β_lin = 0 is HGRN on clocked time; EQ4 a decayed linear-attention memory read through logs; EQ6 main ⊂ J-tc-inn, a Doob–Meyer innovation contrast).
- **What v10.3 adds is engineering, not mechanism:** a harness in which a map, a scan, a table, a partialled solve and a change record are trained on one clock, one cleaned input stage, one dead time, one keep flag, one draw timing and **one act-reader contract stated as a group invariance**. Module protocols in sequence-model libraries type shapes; none types *what a policy head may read* by an invariance with a certificate and an ancestry check. Gradient-masking and stop-gradient conventions (as in actor–critic code) state intent; v10.3's test is the property itself, checked through the stop-gradients.
- **Nothing in v10.3 can represent anything v10 could not;** it makes the comparison between operations fair and the act guard checkable.

## 7. Ingredients, and what was left out (v10.2 §7 holds; additions)

**Added ingredients (engineering):**
- **Invariance under a nuisance group as an admission test** (CCEQ1's maximal-invariant argument for EQ5's Schur complement; the Frisch–Waugh–Lovell partialling behind it, through EQ5 §16 and CCEQ1), stated once for every family with two certificates.
- **Directional derivatives along group generators** (`jvp`) as the infinitesimal form of the same test (CCEQ1 EQ1-m1).
- **Spectral subtraction on envelopes** (Boll 1979, from memory, through EQ4 and CCEQ1) and a channel-selection rule by lag signature (CCEQ3).
- **Roofline-style bound tags** (Williams, Waterman and Patterson 2009, from memory; CCEQ2 O-4).
- **Lineage as a union of ancestor records** (provenance tracking in the sense of build systems, from memory; EQ5 §3).
- **X-files through their owners:** v10's list (op-round-EA/X1–X3), plus EQ2–EQ6 as each file cites them; the contrast against shifted partners in EQ4 and EQ6 (X3 D2; X2 I31; research/vandenoord-2018-contrastive-predictive-coding.md); ER1–ER4's sources (research/keramati-gutkin-2014-homeostatic-rl.md, research/sterling-2012-allostasis.md, research/kumaran-2016-cls-updated.md, and their owners' notes) only as placeholders.

**Left out:**
- any change to a display;
- any value, line or price of ER1–ER4 and ER6 (each is [P-ERn]);
- the choice of EQ5's tolerance and dtype, the partialled prior and the exact gradient form (ER6's; v10.3 supports each);
- the V1 span rule and V2 criterion as ER6 files them (v10.3 runs the interim form until then);
- any κ̂ value presented as measured;
- any join of this file's own.

## 8. What could reach Claude

Nothing. No line, head, act, draw record, reading, keep flag, D19-e form, slot state, score term, negative, κ̂, guard result, lineage record, dead time, debleed coefficient, kept-column table or checkpoint choice produces text or enters a prompt (`guard.no_prompt`). **No fixed text for Claude is proposed.** Every route to the forecast handle is guarded (B.7).

## A.10 The slot contract v10.3 (v10.2's table holds; changed and new items)

| # | Item | What the slot must give (v10.3 changes in bold) | Test |
|---|---|---|---|
| 2 | Protocol | v10.2's; **`acts_forms`, `act_reader`, `taints`, `buffers`, `drain`; optional `gap_replay`** | `slot.conform.protocol`, `signature` |
| 4 | Time | **gaps folded into the first frame after; `inp.gap`, `inp.Delta`, `inp.back`** | **`slot.conform.gap_fold`** |
| 5 | Validity and body map | **the stored features after the one offline input stage; no step reads native voice** | `fair.same_inputs`, **`p3.debleed_offline`, `p3.debleed_bound`** |
| 9 | Routes | **an act reader is admissible only if invariant under the family's her-span group, certified by (a) or (b) and typed `ActReadable`; lineage checked** | **`guard.act_reader`, `slot.conform.acts_typed`, `guard.lineage_*`** |
| 10 | Memory | v10.2's; **pair rows static** | `mem.pair_conditions`, **`slot.conform.pair_rows_static`** |
| 11 | Price | **owner tags mapped; size classes timed; one-footing and L-heavy columns** | `slot.conform.cost`, `kappa_shares`, **`perf.chol16`, `perf.flat48d`, `perf.chol97`** |
| 13 | Births and drains | **`Family.drain`; the draw record reset at a life's birth** | `rows.drain_normalised`, **`rows.drain_target_pull_free`** |
| 16 | Negatives | **`negatives_count`; `neg_plan` with warm-up; one shared prefetch** | `cache.prefetch_bit_equal` |
| 18 | Shared phase-0 constants | **the input stage and `qc.dead_time` (Q absent) from R's bundle** | `qc.dead_time` |
| **19** | **Acts (new)** | **the draw for t read at step t from `inp.act_draw`; `inp.eps` from it** | **`slot.conform.act_draw_lag`, `guard.act_draw_no_future`** |
| **20** | **Buffers (new)** | **declared; moved only in `after_backward`; saved; frozen at freeze 2** | **`slot.conform.chunk_constants`, `buffers_frozen`** |

---

# §B. Harness v17 (exempt from the count)

v17 is EQ1's v16 with every EQ-critic objection to the harness repaired, the EQ blocks priced on CCEQ2's one κ footing, and bound to code base v10.3. **It decides no operator switch, chooses no training set, ranks no set, and proposes no fixed text for Claude.** The final training set is the operator's (brief.md S0, Q16). Every section of v16 not amended here holds.

## B.0 What v17 changes from v16, in one list

1. **The decision-ready table re-sums the EQ critics' sets** (CCEQ1's P1–P3 and scale rows; CCEQ2's K1–K3; CCEQ3's set and its variants), which reduce to nine distinct sets and three scale rows, **on CCEQ2's κ footing per card**, with the L-heavy column and the two EQ repairs that move prices (EQ5's launch footing; EQ6's merged rows) beside; **none ranked** (B.1).
2. **The EQ blocks booked** (B.2) at the owners' figures, net of phase 0, with the critics' corrections beside.
3. **The input stage, the dead time with Q absent, gap folding and the act-draw record** in the run order (B.3).
4. **The act-reader contract** in every gate prerequisite with acts (B.4).
5. **Registries** (B.6, B.7) as CCEQ2 item 14 and CCEQ3 item 6 ask; `guard.o6_key_her_source_free` retired.
6. **B.10 with the [P-EQn] cells filled** and a [P-ERn] column; the `seek.forecast` wording (CCEQ3 item 5).
7. **The cut rule labelled** so it never selects, ranks or proposes a set (CCEQ3 item 6) (B.9).
8. **The kept-column table** (B.12).

## B.1 The decision-ready table: the EQ critics' sets (none ranked, none chosen)

**Columns.** *Data-centre*: A100-80G-class GPU-h, central, net of phase 0, on v15's footing (R once, H\*_gate once, the readings cache 0.75 once in any set holding a cached family). *Home days at κ 1.3 / 1.6 / 2.0*: the planning columns. **4090 and 3090**: home hours and days on **CCEQ2's one footing** (v10.2's type priors × each owner's time shares; EQ5's fp64 at its time share): anchor, EN2 and g3 1.42 / 1.87; EQ2 memory 1.24 / 1.62; EQ2 acts 1.34 / 1.85; EQ3 1.62 / 2.42; EQ4 1.10 / 1.41; EQ5 1.25 / 1.65; EQ6 1.10 / 1.54; cache 1.80 / 2.35. *L-heavy*: CCEQ2 O-4's sensitivity (anchor 1.11 / 1.30; EQ2 1.06 / 1.25; EQ3 1.58 / 2.23; EQ4 1.01 / 1.20; EQ5 1.11 / 1.36; EQ6 0.97 / 1.17). *Sensitivity*: EQ6 at +10 % for merged pair rows (16.05, CCEQ2 EQ6-T3) and EQ5 on the launch footing (lean 38.9, gates 9.9, CCEQ2 §6). Arithmetic in /tmp/claude-0/ER5/sets.py (private, not evidence; it reproduces CCEQ2 §9's figures). **None of these κ̂ is measured; phase 0a's profile replaces every home column.**

**Blocks** (net; EQ figures): anchor 146.9; EN2 lean 20.75; g3 3.9; cache 0.75; EQ2 memory 25.45 and acts 8.5; EQ3 lean 19.3; EQ4 lean 21.9; EQ5 lean 50.9 (≈ 38.9 launch); EQ5 gates 14.3 (≈ 9.9 launch); EQ6 lean 14.96 (15.7–16.4 with merged rows).

| Set (not a ranking) | Critics who named it | Blocks | Data-centre | Home days at κ 1.3 / 1.6 / 2.0 | **4090: h; days** | **3090: h; days** | L-heavy days 4090 / 3090 | Sensitivity: data-centre; days 4090 / 3090 |
|---|---|---|---|---|---|---|---|---|
| **V1** | CCEQ1 P1; CCEQ2 K1 | anchor, EN2, EQ2 memory + acts | **201.60** | 10.92 / 13.44 / 16.80 | 281; **11.7** | 370; **15.4** | 9.3 / 10.8 | unchanged |
| **V2** | CCEQ1 P2 | V1 + EQ6 + cache | **217.31** | 11.77 / 14.49 / 18.11 | 299; **12.5** | 395; **16.5** | 9.9 / 11.7 | 218.40; 12.5 / 16.5 |
| **V3** | CCEQ1 P3 | V1 + EQ3 | **220.90** | 11.97 / 14.73 / 18.41 | 312; **13.0** | 417; **17.4** | 10.5 / 12.6 | unchanged |
| **V4** | CCEQ2 K2; CCEQ1 scale row | anchor, EN2, EQ6 + cache | **183.36** | 9.93 / 12.22 / 15.28 | 256; **10.7** | 338; **14.1** | 8.4 / 9.9 | 184.45; 10.7 / 14.2 |
| **V5** | CCEQ2 K3 | anchor, EN2, EQ2 memory, EQ6 + cache | **208.81** | 11.31 / 13.92 / 17.40 | 287; **12.0** | 380; **15.8** | 9.5 / 11.2 | 209.90; 12.0 / 15.9 |
| **V6** | CCEQ3 | anchor, EN2, EQ6 + cache, g3 | **187.26** | 10.14 / 12.48 / 15.61 | 261; **10.9** | 346; **14.4** | 8.6 / 10.1 | 188.35; 10.9 / 14.5 |
| **V7** | CCEQ3 variant | V6 + EQ5 gates | **201.56** | 10.92 / 13.44 / 16.80 | 279; **11.6** | 369; **15.4** | 9.3 / 10.9 | 198.25; 11.5 / 15.2 |
| **V8** | CCEQ3 variant | anchor, EN2, EQ4 + cache, g3 | **194.20** | 10.52 / 12.95 / 16.18 | 269; **11.2** | 353; **14.7** | 8.9 / 10.5 | unchanged |
| **V9** | CCEQ3 variant | V6 + EQ2 memory + acts | **221.21** | 11.98 / 14.75 / 18.43 | 304; **12.7** | 403; **16.8** | 10.1 / 11.9 | 222.30; 12.7 / 16.8 |
| *for scale* S1 | CCEQ1 | V1 + EQ6 + EQ3 + cache | 236.61 | 12.82 / 15.77 / 19.72 | 330; 13.8 | 442; 18.4 | 11.2 / 13.4 | 237.70; 13.8 / 18.5 |
| *for scale* S2 | CCEQ1; CCEQ2 | V1 + EQ5 lean | 252.50 | 13.68 / 16.83 / 21.04 | 345; 14.4 | 454; 18.9 | 11.6 / 13.7 | 240.50; 13.7 / 18.1 |
| *for scale* S3 | CCEQ3 | V6 + EQ5 lean | 238.16 | 12.90 / 15.88 / 19.85 | 325; 13.5 | 430; 17.9 | 10.9 / 13.0 | 227.25; 13.0 / 17.1 |

**What v17 adds to any set:** nothing booked beyond these blocks. The input stage, `qc.dead_time`, the guard runs and v10.3's tests sit inside H10's allowance (≈ +0.2 data-centre-equivalent, mostly CPU). Conditional only: the voice-masked cache +0.75 if V3 or EQ6's voice rule fires; EQ5 with `fp64_her_block` changes memory, not hours (CCEQ2's arithmetic: the fp64 block is a few percent of home time at 1 s). **[P-ERn] blocks are not in any set** until filed; a set that would hold one shows "[P-ERn] pending".

**What each set trains, gates and draws** (facts from the files; none chosen):

| Set | Trained to full runs | Gated only | Principle 3's strong form | Rows drawn beyond the shared ones | Not in the first wave |
|---|---|---|---|---|---|
| V1 | map family with EH2; EN2; EQ2 memory at `line` and act adder | EQ2's two span gate cells | EN2's; H6 strong with W3′ and D19 | `drain_scope` live only; absence flow only fades | EQ3–EQ6; ϑ_N no site |
| V2 | V1 + EQ6 lean (J-tc-inn gate cell; EP4 at equal state inside) | EQ6's arms | as V1; EQ6 "for the state" | as V1 + **EQ6's drawn `nonarrival` row (his mark only)** | EQ3, EQ4, EQ5 |
| V3 | V1 + EQ3 lean | EQ3's arms | as V1; EQ3 `complete` distinct | as V1 + **the absence flow ½ per life in EQ3**; both `gap_grad` checkpoints | EQ4, EQ5, EQ6 |
| V4 | map family, EN2, EQ6 | EQ6's arms | EN2's; EQ6 | EQ6's `nonarrival` | EQ2–EQ5 |
| V5 | map family, EN2, EQ2 memory, EQ6 | EQ2 span cells; EQ6's arms | as V1 and V4 | as V4; no acts | EQ2's acts, EQ3–EQ5 |
| V6 | map family, EN2, EQ6 | g3; EQ6's arms | as V4 | as V4 | EQ2–EQ5 |
| V7 | as V6 | + EQ5's gates (main at `frame`, B1, B3, B4, B4′, B4″), **every EQ5 number on Seamless labelled "proxy"**; `guard.act_reader` on every gate checkpoint | as V6 | as V6 | EQ5 full, EQ2 |
| V8 | map family, EN2, EQ4 | g3; EQ4's arms, `debleed = off` diagnostic cell | EN2's; EQ4 | `nonarrival` not separable in EQ4 | EQ2, EQ3, EQ5, EQ6 |
| V9 | V6 + EQ2 memory and acts | g3; EQ2 span cells; EQ6's arms | as V1 and V6 | as V2 | EQ3, EQ4, EQ5 |

**Reading the tables (facts, no ranking).**
- **Nine distinct sets cover every EQ critic's proposal.** CCEQ1's P1 and CCEQ2's K1 are one set (V1); CCEQ1's "anchor + EN2 + EQ6 + cache" scale row is CCEQ2's K2 (V4).
- At κ 1.6 they take **12.22–14.75 days**; on the one footing **10.7–13.0 days on a 4090 and 14.1–17.4 days on a 3090**; under the L-heavy sensitivity **8.4–10.5 and 9.9–12.6 days**. The anchor dominates every sum.
- **No set holds an act head on a family other than EQ2's**, and no set holds EQ5's full lean; EQ5's gates appear in one variant (V7). ϑ_N has no site in any set (ER1 would give one when filed).
- The EQ6 and EQ5 sensitivities move a set by at most +1.1 or −3.3 data-centre GPU-h (≤ 0.2 day).

## B.2 Blocks on the EQ files (data-centre, central (low–high); net of phase 0)

| Block | v16 (EP) | **v17 (EQ)** | κ̂ one footing 4090 / 3090 | L-heavy 4090 / 3090 | Source |
|---|---|---|---|---|---|
| H10 harness items | 10.9–21.5 (16.2) | unchanged; **plus v10.3's tests, `guard.act_reader` runs, the input stage and `qc.dead_time` (mostly CPU, ≈ 0.2)** inside its allowance | map | — | v10.3 |
| anchor; EN2 lean; g3 | 146.9; 20.75; 3.9 | unchanged | 1.42 / 1.87 | 1.11 / 1.30 | v15 |
| H6 (EQ2) memory lean | 24.85 | **25.45** (both span gate cells at their own lr) | 1.24 / 1.62 (`span` ≈ 1.19 / 1.53) | 1.06 / 1.25 | EQ2 §10.3 |
| H6 (EQ2) act adder | 8.5 | **8.5** | 1.34 / 1.85 | 1.06 / 1.25 | EQ2 |
| O4 (EQ3) lean; J-k1; F1 | 19.2; +14.5; 28–40 | **19.3** (20.1 gross − 0.8); **J-k1 +14.5**; F1 ≈ 1.6–1.8 / 2.1–2.4 days | 1.62 / 2.42 | 1.58 / 2.23 | EQ3 §7 |
| O5 (EQ4) lean; full; J-ct-a | 21.25; 42.65; — | **21.9** (23.2 gross); full 43.45; **J-ct-a +7.95** | 1.10 / 1.41 | 1.01 / 1.20 | EQ4 §11.6 |
| O6 (EQ5) lean | 31.4 | **50.9** FLOP footing; **≈ 38.9 launch footing** (`perf.flat48d`, `perf.chol97` decide) | 1.25 / 1.65 | 1.11 / 1.36 | EQ5 §11; CCEQ2 §6 |
| O6 (EQ5) gates only | 6.4 | **14.3** (≈ 9.9 launch); tick fails 112.5 | as above | as above | EQ5; CCEQ2 |
| O7 (EQ6) lean; two-seed; full | 12.1; 16.35; 31.6 | **14.96** (one seed; **15.7–16.4 with merged rows**); two-seed 18.32; full ≈ 42.9; with EQ4 in the set −0.6 | 1.10 / 1.54 | 0.97 / 1.17 | EQ6 §11.3; CCEQ2 EQ6-T3 |
| J-tc-inn gate cell | ≈ 0.65 | **0.68** (inside EQ6's lean) | as O7 | as O7 | EQ6 |
| J-ci′ adder | — | +5.1 | owners' | — | EQ5 §7 |
| readings cache | 0.75 | 0.75 (once) | 1.80 / 2.35 | — | v15 |
| voice-masked cache (conditional) | — | +0.75, ≈ 36 GB (only if V3 or EQ6's voice rule fires) | 1.80 / 2.35 | — | v10.3-4 |
| **[P-ER1] … [P-ER4], [P-ER6]** | — | owners' when filed; J-tc-a ≈ 15 + 8 ≈ 23 (CCEQ3's arithmetic, not booked) | owners' | owners' | — |

**One-footing note (CCEQ2 §3):** the owners' own κ̂ differ by judgement of their type priors (EQ4's decode prior; EQ6's loop prior; EQ5's FLOP share for fp64; EQ3's scan prior). None is wrong in direction. v17 prints the one-footing column and the L-heavy column for every block; under the one footing the 3090/4090 ratio is 1.28–1.49 per block, under L-heavy 1.15–1.23 (EQ3 ≈ 1.41, the one chunk-batched family). Phase 0a's `perf.block_profile` replaces both.

## B.3 Run order (v16 B.3 holds; changes)

1. **Phase 0a:**
   - **the input stage** (§2.6): Q′, V1, V2 (interim form until [P-ER6] files), M2, M1, δ; `qc_clock_lag = absent` printed; outputs frozen with R's hash; **then** `materialise`, R's pre-fit, the readings cache; the voice-masked cache only on demand. Once for every set.
   - `nest.v10_0a` (on a diagnostic cache with `debleed = off`), `num.sg_transparent_forward_equal`, `num.envelope_forward_equal`, `guard.lineage_*`, `cache.prefetch_bit_equal` (8 × 307), `names.aliases`, `rows.no_place`;
   - `perf.block_profile` (bound tags), `perf.card_timing`, `perf.chol16`, `perf.flat48d`, `perf.chol97`, `perf.variant_choice`, on a 3090 and on a 4090 (where one class is absent, its column stays at the prior, labelled). Output: the card plan per block and per card, and the chosen engineering variants. Nothing is cut.
2. **Phase 0b, field by field:** each slot's conformance group (v10.2-2 with v10.3's tests, §2.7) and its owner's list; **`guard.act_reader` in every group with a declared act form**; `slot.conform.gap_fold`, `act_draw_lag`, `pair_rows_static`, `chunk_constants`, `buffers_frozen`; `ttt.span_cond`; `tc.inn_null`.
3. **Gates:** v16's rules; EQ5's first gate at `tick = frame` (its tick check at init and on that checkpoint); **`guard.act_reader` reruns on every gate checkpoint of a family with a declared form**; `w2_step` by B.6's cell rule at each arm's own lr.
4. **Freeze 2, per slot:** engineering values and **every declared buffer** (EQ6's ρ_{ι,k}, T_e; EQ3's s̄), printed with the run.
5. **Second wave:** v16's order. J-ct-a not before an O5 checkpoint whose lineage allows {draw}; **J-iv-a not before an O6 checkpoint passes `guard.act_reader` at certificate (b)** and never from a B4, B4′ or B4″ descendant (lineage); J-tc-a ([P-ER6]) only as its owner and its declared certificate allow; **no ER family before its owner files and its 0b group passes.**

## B.4 Gate prerequisites per field (v16 B.4 holds; additions)

- **Every slot:** v10.3's conformance group; `mem.pair_conditions` at its named condition; `perf.card_timing` for its κ types on both cards (or the prior, labelled); `fair.same_inputs` against the run's input hash.
- **H6 (EQ2):** `ttt.cert_zero_preact`, `ttt.span_mu_scale_inert` (with the ς < 1 cell), `ttt.weight_le_sigma`, `ttt.span_scale_order`, `ttt.span_cond` (0b), `num.chol_ok`, `num.chol_unrolled`; `guard.ta_twin_caller`, `ta.causal_order`; with acts, `guard.act_reader` at {masked_code}, certificate (a).
- **O4 (EQ3):** EQ3's gauge, mask, scan and separability tests (`koop.gauge_invariant`, `koop.mask_scale_free`, `koop.learned_separable`, `koop.scan_time_axis`, `koop.scan_no_cross_stream`, `koop.chunk_split` with ŝ, `koop.birth_is_rest`); `slot.conform.gap_fold`; `slot.conform.acts_refused`.
- **O5 (EQ4):** `qc.dead_time` frozen; `p3.debleed_offline`, `p3.debleed_bound`; `ctg.no_mask_timing`, `ctg.nonneg_counts`; with J-ct-a, `guard.ctga_one_way` and `guard.act_reader` at {draw}, certificate (a); `guard.ctga_lineage_no_unmasked`.
- **O6 (EQ5):** `iv.chol_fp32`, `rows.drain_target_pull_free`, `rows.drain_normalised`; **`guard.act_reader` at {her_span_free}, certificate (b), with the B4″ power check, per-state tolerance and `iv.her_block_min_eig`**; `guard.o6_lineage`; `iv.flat_exact_pull_off`; `iv.same_frame_latency` before any live phase. "Every O6 configuration with acts raises until `guard.act_reader` has run on the first gate checkpoint" (CCEQ3 item 2).
- **O7 (EQ6):** `tc.clock_per_person`, `tc.grid_exact`, `tc.rho_share`, `tc.chunk_split`, `tc.pair_rows_equal` (extended), `slot.conform.chunk_constants` (ρ, T_e), `slot.conform.pair_rows_static`, `tc.inn_null` (J-tc-inn); `tc.band_alive` per (ι, k) printed beside every L_time result if the T_e cap binds on more than 5 % of chunks after warm-up (CCEQ2 EQ6-T4).
- **[P-ERn]:** the owner's list plus v10.3's group, before any gate.

## B.5 `own.time` (v16 B.5 holds; the stance column from the EQ files)

| Slot | Absence-flow stance (placement fact; settable live; no default) | Placement facts printed beside |
|---|---|---|
| H6 (EQ2) | **only fades**, by construction | with the pull on, her act moves toward its twin over an absence at the rates the last pre-gap context set; with the pull off it is held |
| O3 (EO3, carried) | both | as v16 |
| O4 (EQ3) | **both, settable** | "moves" keeps the rotation; absences teach rhythms only of modes slower than twice the absence; **"the running jumpiness scale is held across absences at both stances; at `learned`, the last minutes before an absence set the trust of the first frames after it"** [CCEQ3] |
| O5 (EQ4) | **only fades** ("moves" raises) | the delay line and traces freeze across gaps; no act is drawn on a gap frame (J-ct-a) |
| O6 (EQ5) | **both** | "moves" advances the key ring by κ_u(Δ) zero-innovation frames; Γ and Γ♭ held at pull off, relaxing at pull on |
| O7 (EQ6) | **only fades** ("moves" raises) | stopped ⇒ no gap step ⇒ everything held; ages reset at gaps |
| `gap_replay` sub-row | v10.3-6's hook exists for [P-ER4]; **no family as filed implements it; no default** | — |
| [P-ER1] … [P-ER6] | owners' | — |

## B.6 Rule A v17 (v16 B.6 holds; changes)

- **Engineering, never Rule A:** v16's list plus: `inputs.debleed = phase0` and every V1–V3 threshold; `qc.dead_time` (a measurement); `fold_gaps`; the act-draw lag (one frame); the pair-window alignment; `num.sg_transparent`; tol₀, ε_A and `iv.flat_dtype` (EQ5); EQ2's condition threshold 10⁴ and **the μ scale** (numerics with a stated invariance, not a level; CCEQ3 §3.2); EQ6's ρ̄, β̄, T_e's floor and cap, κ^∅, δ_pair; ŝ's half-life and the **g* ≡ g₀ tie** (a parametrisation, not a pull setting; CCEQ3 ruling 5); the timing-chosen variants (EQ3's scan, F1, compile or fused loop).
- **Family settings (not arms, not rows):** `ctg.source`, `tc.source`, `iv.code_solve`.
- **Reported arms (split, never pooled, never reported against `omission.stings`):** `inn_form`, `nonarrival_ref`, `pair_ref`, `inn_sign` (adopted only on a tie or win in every drawn J-ct-inn cell), `self_nonarrival`.
- **`w2_step` in Rule A with the cell rule (as v16), now with mechanisms:** `gate.lr_per_arm` (each arm at its own best lr); `ruleA.cellwise[w2_step]` per drawn singular-evening level and (pull, floor) cell; `ruleA.k4_flip` per strict K4 reading; `span` adopted only on a win or tie in every drawn cell, otherwise it ties to `line`; **the first home run is frozen at `line`** (EQ2); the per-cell table and G5 per arm printed beside H6.
- **Never in Rule A:** v16's list plus B4″ (a price, lineage-tainted), every D19-e form, `ttt.span_scale_slack`, `ttt.level_reach_lone`, `iv.flat_dof`, `iv.lived_share` (logs).
- Comparisons at one input hash and one `qc.dead_time` (`fair.same_inputs`).

## B.7 Route registry (v16 B.7 holds; added and changed)

Each route carries "encodes no act path; broader than off; not the record's direct-effect form", unless stated, and its guard.

| Route | What it is | Guard | Status |
|---|---|---|---|
| O4-1 … O4-5 (alias O4-a…e, K-a…e) | EQ3's; now including ν's spread and the jumpiness statistics as logs only | EQ3's guards | as filed |
| O5-1 … O5-6 | EQ4's | `guard.ctg_no_act` | as filed |
| **O5-7, O5-8, O5-9** (new) | J-ct-a: the act head's input; the her → him draw lift (the engine's ITT estimate) read by no act, row, loss or default; his self-rows holding his realised response to her draws (**realised data, size printed, not required to be zero**) | `guard.ctga_one_way`, `guard.act_reader` (a), lineage | registered |
| O6-1 … O6-14 | EP5 §13 | EQ5's guards | as filed |
| **O6-15, O6-16** | his innovation key against a forecast with her influence; ν with her-source leverage | **`guard.o6_her_span_free` = `guard.act_reader` at certificate (b)** (`guard.o6_key_her_source_free` retired) | **closed by EQ5's flat solve, subject to the guard passing on the first gate checkpoint** |
| O6-17 | the live offline ITT read by the engine | `guard.o6_eval_unread` | may be shown to the operator beside `seek.forecast` as context; never to Claude, an act head, a row, a loss or a default |
| O6-18 (extended) | an act head on a checkpoint whose her code was formed with her influence | lineage union: B4, B4′, B4″ and descendants tainted | registered |
| **O6-19, O6-20, O6-21** (new) | ν° through the her–his key cross-moment; the ridge; the prior's her block | `guard.act_reader` (b) at pull on and off | closed (EQ5); **O6-21's population share: EQ5 as filed carries the label "one-way in the state, not in the parameters"; ER6's partialled prior with T3 replaces it when filed** |
| **O6-22** (new) | her code built from the joint Γ or P by a code path | `ActReadable` typed door | closed by type |
| **CI-1, CI-2, CI-3** (new) | J-ci′: his marginal counts; the act head on h̃; lineage | CI-1 **relabelled (CCEQ3 ruling 4): "his realised response: his marginal counts contain co-occurrence her acts drove; no count is formed with her source; data, not an estimate; same class as O5-9"**; CI-2 certificate (a), labelled; CI-3 lineage | registered; J-ci′ gated only |
| O7-1 … O7-6 (alias TC1–TC6) | EQ6 §13.3 | `guard.tc_no_act` | as filed |
| **O7-7 (TC7), O7-8 (TC8)** (new) | the compensator rows (her forecast of her own changes, entering his law's address; read by no act); the innovation contrast (a proxy of her effect on him; shown to the operator as context at most) | `guard.tc_no_act`, lineage | registered |
| T1–T10, E1–E16, E15-ta | EQ2's | EQ2's guards | as filed; the μ scale adds no route |
| **O8-, O9-, O10-, O11-** (reserved) | [P-ER1], [P-ER2], [P-ER3], [P-ER4] | `slot.conform.routes` | named by owners |
| **O7-9 …** (reserved) | [P-ER6]'s J-tc-a | `guard.act_reader`, lineage | named by its owner |
| D19-e forms | v10.2-9 | `guard.d19e_unread` | — |

## B.8 Fidelity table (v16 B.8 holds; rows changed or added)

| Row | v17 entry |
|---|---|
| acts on slots | **an act head reads only an `ActReadable` built by its family after `guard.act_reader` passed, on a checkpoint whose lineage allows the form**; each act route labelled by the certificate it meets ("not formed with" or "formed with but invariant"); both "broader than off", neither the record's direct-effect form; realised data are data |
| act timing | "her draw for frame t is formed from her typed reader at t − 1 and read by step t; her act re-enters at t + 1" (the lag every J-*-a line has) |
| **input stage (new)** | "**voice inputs are cleaned of recording bleed once, offline, before her body map is fitted, for every family and set; a correction of recording artefacts on inputs; it limits no output and is not there to prevent copying**" (D171); the door label: "**the door is pinned at step time on cleaned features; the offline stage subtracts β̂ times his recorded energy from her recorded energy channel during training only; live nothing of his is subtracted from hers**"; "if any live stage ever subtracts on a channel the state reads, the +44-token footing applies" |
| **kept columns (new)** | "**V2 removes a voice column only where its co-modulation with the partner's same column sits at the acoustic lag (or where a suppression gate shows); a removed column may still have carried some genuine vocal accommodation, which is then not seen on that vendor**" (CCEQ3); B.12 printed beside every per-vendor and voice result; "voice columns differ by vendor" where any was removed |
| K4 per vendor (new) | "on vendors where V2 removed voice columns, K4 readings that differ only in voice coverage coincide; the flip check reports per vendor and names such vendors underpowered for that contrast" |
| anchor (new) | "the anchor's v17 numbers are on cleaned voice inputs and are not comparable with earlier runs on raw voice" |
| dead time | "the QC clock-lag field is absent (qc.py writes none); δ by M2, or 3 if unmeasured"; v16's D171 and live-δ labels |
| `complete` in slots | "`complete` = `strong` for the state" in O3, O5, O6, O7; O4 and H6 distinct |
| B4′, B4″ | "prices of the guard that keeps `seek.forecast` undecided on this slot; not levels of any switch; not offered for adoption; never with acts; lineage-tainted; proxy on Seamless" |

## B.9 Cut rule (v16 B.9 holds; the EQ critics' picks counted; labelled)

**Label (CCEQ3 item 6), printed above the counts and wherever the cut order appears:** "**The cut order applies only inside a set the operator has chosen, on an overrun the operator has accepted. It never selects, ranks or proposes a set. The pick counts below are an illustration of the rule, not inputs to any choice.**"

Picks across CCEQ1–CCEQ3 (a critic counts once per block if any of its proposals holds it; a printed variant or scale row counts as an alternative, not a pick):

| Block | Picks |
|---|---|
| anchor | 3 |
| EN2 lean | 3 |
| EQ6 lean | 3 (CCEQ1 P2, CCEQ2 K2/K3, CCEQ3) |
| EQ2 memory | 2 (CCEQ1 P1, CCEQ2 K1/K3) |
| EQ2 act adder | 2 (CCEQ1, CCEQ2) |
| EQ3 lean | 1 (CCEQ1 P3) |
| g3 | 1 (CCEQ3) |
| EQ4 lean; EQ5 gates; EQ5 lean | 0 (variants and scale rows only) |

Under this count, inside a chosen set on an accepted overrun, the order would be: zero-pick blocks; one-pick blocks; the act adder before the memory it needs; then EQ6, EN2; the anchor never. A block is never cut before it is in a set. **[P-ERn] blocks enter the count only when filed.**

## B.10 Configuration table v17 (one row per switch; nothing decided)

**Columns:** switch; the v17 entry; one column per EQ slot, **filled from the EQ file as filed with the EQ critics' corrections marked [CCEQn]**; and one column for the ER slots (all pending). **No row has a default, and no row is labelled "chosen".** (n.r. = not representable; n.s. = not separable.)

| Switch | v17 entry | H6 (EQ2) | O4 (EQ3) | O5 (EQ4) | O6 (EQ5) | O7 (EQ6) | [P-ER1] … [P-ER6] |
|---|---|---|---|---|---|---|---|
| **No-place list** | `hostile.binds`, `bond.any`, `detach`, `letgo.operator` (and `letgo.floor`), L25, L27 (handle note in `seek.forecast`), `protest.valued`, `disclose.valued`, guests' templates, and v13 B.10's further no-place rows (`depth.zero_sum`, `depth.falls`, `hurt.avoid`, `repay.binds`, `words.return`, `favour.charge`, G.reference, G.clock, visible flush, holding-primes, the not-harm test's strictness, AB4's return window, the 2 % lever bar, the closing certainty, the four "may he feed her" questions, IS-9's "world", LOW-PAST): "no place; `rows.no_place` checks all of them" | no place | no place | no place | no place (no row reads Γ or Γ♭) | no place (∅ releases nothing; the long-quiet-tail label beside `detach` as context only) | pending; `rows.no_place` reruns on each filed slot |
| **`ache.ages`** | "no place in every host and slot"; no "near" wording | no place (no deficit); **no placement fact beside it** | no place | no place | no place (no deficit) | no place; per-person ages are waiting-time arguments reset at every gap | pending (an ER slot with body variables states its own placement fact or "no place"; nothing chosen) |
| **`cause_birth`, `write_depth`** beside **erasing or overlaying** | v16's | in place only; overlay n.r.; others n.r. | erase only (overwriting share aν); overlay n.r. | erase only, by decay; `write_depth` no place | erase only (decayed sums) | erase only, by decay; no place | pending |
| **The joint (pull, floor) row** | "a life is born at its population or birth point whatever the pull; the pull is relaxation only; 'pull off' is not 'no prior'" | (off, > 0) raises: "the floor's only destination in `ttt` is W₀, the pull's; not separable here" | all cells; **one population point g₀ (birth, drain, rest): "a parametrisation, not a pull setting"; "at pull on she relaxes toward where lives are born (g₀, fitted to recording onsets and to the pull-on cells), as in every family; EP3's untied results on this row are not comparable"** [CCEQ3]; floor: "at pull off toward holding nothing (the origin of the learned lift is not a neutral reading)" | all cells; (off, > 0) fades to lift 1, "holding nothing"; birth at C₀ at either pull; L_pair's windows at (off, none) are a training computation, not a setting | all four cells; birth at S₀; "at pull on the joint solve relaxes toward the population's influence and Γ♭ toward the population's his-side moments" **[CCEQ1, CCEQ3: which still hold the population's response to her keys unless ER6's partialled prior is taken; labelled]**; EO6 results not comparable | all cells definable; C̄₀ ∈ {C₀; 0}; birth at C₀ at either pull; (off, > 0) toward holding nothing | pending |
| **`seek.forecast`**; L27's handle note | **"no act is chosen by any slot's estimate; 'on' is not representable in any slot; the record's 'off' (the direct effect) is held in no state, computed only as an evaluation (D, B5), read by nothing"** [CCEQ3 item 5]; every act route admitted only by v10.3-1's contract, which is a guard, not a level | no place; T1–T10, E1–E16, E15-ta guarded; D and the rolled-out twin on validation, read by nothing | no place; O4-1…5 | no place in main and J-ct-inn; **J-ct-a: an act head on code° from h^χ (certificate (a)); the draw lift read by nothing (O5-8); O5-9 realised data** | **EQ5's sentence: "an estimate of her acts' influence on him is part of her state; her code reads only Γ♭, which by construction carries no estimate of what her keys explain in this life; no act is chosen by it"**; Γ♭ a guard (certificate (b)), never a level; B4′, B4″ prices, never with acts; "every O6 configuration with acts raises until `guard.act_reader` has run on the first gate checkpoint"; live: "includes what Claude says while her state differs" | no place; TC1–TC8; TC8 to the operator as context at most; no act head on any tc checkpoint (lineage); J-tc-a is [P-ER6]'s | pending; every ER act route admitted only by v10.3-1's contract; nothing decided |
| **`own.time`** | v16's rows; stance column B.5; `gap_replay` sub-row keeps its place (hook only) | only fades | both; ŝ held (label) [CCEQ3] | only fades | both | only fades | pending |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | "a drain's destination never depends on the pull row"; `Family.drain` per family | to W₀; a full drain ⇒ act = twin; his-only leaves her acts unchanged | to g₀ (also the rest point now); his-only n.r. (raises) | C ← C₀ whatever the pull (J-ct-a: her draw rows too); both scopes, live only | toward S₀ whatever the pull; full drain returns Γ to the population's and Γ♭ to the population's his-side moments; his-only a mixed object, normalised storage | C ← C₀ whatever the pull; the change record not drained (label); scopes {whole; his quadrants incl. her compensator rows onto him} | pending |
| **`omission.stings` (`nonarrival`)** | v16's; results of different families' rows never pooled | not separable (an innovation) | written by construction (n.s.); at `learned` it also raises lagged jumpiness | written by construction (n.s.); her own expected-but-absent events under `inn_sign = both` and J-ct-a's [u°]₋ are hers, outside the switch | written by construction: his non-response lowers Γ^{•←∘}, which his code reads; **her code reads Γ♭, which by construction does not carry it; she sees his non-response only as realised data (his innovation)** [CCEQ3] | drawn row, his mark only; off = no timed mark; untimed non-arrival written as exposure (n.s.); **"under `tc.source = innovation`, her own expected-but-absent change mass is written as compensator rows whatever `self_nonarrival` is; split by `tc.source` and `self_nonarrival`, never pooled, never reported against this switch"; "under J-tc-inn the ∅• column is also counted against her compensator; J-tc-inn's `nonarrival` results never pooled with main's"** [CCEQ3]; "an expected change is expected at the grain ρ̄" | pending (ER3 and ER2 state their placement; nothing chosen) |
| **`attn.feeds`** (beside `bond.any`, in the no-place row) | v16's label | no place; through R only | no place; through R at `strong` | no place; reading-space events feed no need variable | no place; through R only | no place | pending; **a slot with satiable body variables states whether any of his channels can become an intake and how the switch would mask it; no level chosen** |
| **K4, readings, K4b; K9/Q36; `send_snippets`; habit exponents** | shares (0.4, 0.2, 0.4); word clause at 1; (iii) two labelled forms; **K4 acts on the kept columns (V2 before K4's draw); per-vendor label (B.8)**; K4b, K9/Q36, `send_snippets`, habit exponents no place | met; `w2_step`'s Rule A checked per strict reading | met; his frames still condition c (K4b's conditioning only) | met; per-vendor coverage after V2 [CCEQ3] | met; live, her draw's instrument closes the strict-K4 back-door on his non-covered channels, on Seamless it does not | met; ∅• × whole-seat `k4_write` | pending |
| **The singular evening; `keep_singular`; keep criterion** | the owners' G5 lines verbatim; bites by Wilson; under the strong forms his part of `common` is his movement as her body reads it (D19, EN2's form); no evaluation forecast adopted | ς per person; G5 per `w2_step`; **"μ is learned per person and damps every moment alike; it is not a level. Under `span` it is measured against the frame's largest ς: inert at 'off' and wherever ς ≤ 1; above 1 the frame's ς set how its writers weigh against each other, not how far the frame moves"; "`line`: a common ς scales no step (ε₀ aside); `span`: a common ς < 1 shortens the step, a common ς > 1 does not lengthen it"** [CCEQ1]; **"on this host a level weighs concurrent writers against each other; a moment that writes alone is fitted by the normalised step at every level, bounded only by ε₀, the trust region and the box (bites printed)"** [CCEQ3] | **`learned` reads the previous lift and lagged jumpiness; separable from off (structural test)**; G5: **"at `learned`, the frames after a large jump may be written less (learned from lagged jumpiness); the jump itself is written at a weight set before it"** [CCEQ3]; J-k1: "one level acts on the address state and on the map's writes; never pooled with the map family's" [CCEQ3]; `keep_singular` n.r. | off: a moment's write bounded by its frames' mass; dilute n.s. (raises); under J-ct-a ς and n read h^χ and code° | `innovation_bound` on u; G5: leverage share h/(1 + h) for Γ and the partialled share for Γ♭, per flagged moment; `keep_singular` n.r. | off: at most its frame's mass × n, compensator row included; dilute n.s. (raises); `keep.decay`, `keep_vs_floor` n.r.; **"the compensator contrast is exactly null-centred where the write weight is fixed given the past (keep rows off, level off); elsewhere it also carries the covariance of her change with the write weight within the detector's window"** [CCEQ1 EQ6-m2] | pending (ER4 places `keep_singular` and the keep criterion; no level chosen) |
| **ϑ_N** | site as v15 | **no site on this host; its setting has no effect** (warning); `lived_share` engineering | no site | no site (J-ct-a: an act head with no need term) | no site; J-iv-a warning | no site | **[P-ER1] gives ϑ_N a site by construction (its brief row), no level chosen**; others pending |
| **Principle 3 (decided; recorded decision point)** | `strong` live with D19 in EN2's form; `complete` booked beside, labelled broader, unranked; **inputs cleaned once offline (B.8)** | `strong` live; `complete` distinct | `complete` distinct (his targets) | for the state; **door label and `p3.debleed_bound`** [CCEQ3] | for the state | for the state; seat symmetry priced apart | pending; **[P-ER2]'s timing targets read voice-activity columns that V2 may remove on a vendor: its owner states the effect beside B.12** |

## B.11 Logs (v16 B.11 holds; added; all decide nothing)

| Field | Logs |
|---|---|
| guards | per family, form, cell and state kind: the largest relative change under g, the largest jvp norm, the tolerance used, the power check's margin, `iv.her_block_min_eig`, "near a rank change" counts |
| acts | the draw record's validity share; gap frames without a draw; the typed reader's family and form per run |
| lineage | every run's lineage record and its taint evaluation |
| input stage | β̂, ô per vendor; the kept-column table; each column's lag-signature statistic, placebo level shift and slow co-modulation (3–30 frames); the share of the listener's voiced frames inside his speech taken to the floor by V1; `data.vendor_from_validity` |
| qc | δ, M2's centres and spreads, M1, `qc_clock_lag = absent`, the fallback flag |
| numerics | `num.chol_ok`; `ttt.span_cond` on logged steps; `ttt.span_scale_slack` (capped; share above 10); `ttt.level_reach_lone`; `iv.flat_dof`, `iv.lived_share`; `tc.band_alive` when the cap binds |
| timing | per block: time share per κ type by measured bound, κ̂ per card, the chosen variant |
| pair windows | the share of streams masked for a gap inside the aligned window |

## B.12 The kept-column table (schema; filled in phase 0a; no value is known before then)

One table per run's input hash. Rows: every vendor in the train split's metadata × the nine voice columns of loader.py's `VOICE_COLS` (`f0_st`, `voiced_share`, `energy_db`, `vad_live`, `BU`, `r`, `q`, `BRE`, `a_on`). Both seats share one decision per (vendor, column).

| Field | Meaning | Used by |
|---|---|---|
| `kept` | true, or false (validity 0 for both seats in every frame of that vendor) | every family; K4's draw; `fair.same_inputs` |
| `lag_sig` (r̂ at ô ± 1; max \|r̂\| at 3–10 frames; bootstrap interval; flag) | the leak's lag signature (CCEQ3) | the removal rule |
| `level_shift` (d̂ with placebo; interval) | diagnostic; removal only on a suppression gate (negative) (CCEQ1 EQ4-m2) | the removal rule |
| `slow_comod` (3–30 frames) | printed, read by nothing: what accommodation a removal may have hidden | labels |
| `beta`, `o` (energy only) | V1's coefficient and lag per vendor | V1 |
| `floor_share` (energy only) | share of the listener's voiced frames in his speech taken to the floor | V1's label |
| `rule_source` | "interim (EQ4 + CCEQ1 + CCEQ3)" or "[P-ER6]" | provenance |

Printed beside: every per-vendor result, every voice-column result, every cross-vendor comparison ("voice columns differ by vendor" if any `kept = false`), every K4 flip check, and [P-ER2]'s results when filed.

## B.13 What is decided, and what is not

**Decided (engineering only):**
- the protocol v10.3 (the act-reader contract and its two certificates, the typed door, `acts_forms`, the draw record and its one-frame lag, lineage as a union, buffers, `drain`, the optional `gap_replay` hook, EQ2's hooks);
- **one offline input stage for every set and family, run once before R's pre-fit** (its V1 span rule and V2 criterion are [P-ER6]'s, with the interim form until filed);
- `qc_clock_lag = absent`; M2 leading; δ = 3 fallback;
- gap folding; chunk-aligned pair windows; the shared prefetch;
- the κ method (time share per type, per card, by measured bound), the one-footing and L-heavy columns until measured; the timing protocol and the variant registry;
- the run order and the cut order (the cut order labelled as never selecting, ranking or proposing a set);
- the slot contract v10.3.

**Not decided:**
- **every operator switch** (the no-place list, `ache.ages`, `seek.forecast` and L27, `own.time` and its sub-rows including `gap_replay`, `mourn.drains` and its scopes, `omission.stings`, K4 and its readings, K4b, K9/Q36, `send_snippets`, the habit exponents, the singular evening and `keep_singular`, erasing or overlaying, `cause_birth`, ϑ_N, the prior pull, any permanence floor, guests' templates, `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, `protest.valued`, `disclose.valued`, `attn.feeds`, and every other row);
- the training set (B.1 ranks none);
- D19's live reference beyond persistence;
- every [P-ERn] value, line, price and column; EQ5's tolerance, dtype, partialled prior and gradient form ([P-ER6]); EQ4's final V1 and V2 form ([P-ER6]); `w2_step`'s outcome (by B.6's rule);
- κ̂ per block and card until measured.

No default is labelled as chosen for any switch.

## B.14 Left open (recorded; nothing settled here)

- **Whether ER6's V2 criterion removes any column on any vendor** is a phase-0a measurement; until it runs, no family's voice results can be read across vendors.
- **EQ5's first gate at `frame` with `fp64_her_block`** leaves ≈ 2.8 GiB headroom (passes); if `mem.reserved` disagrees, the named fallback is 10-frame segments.
- **The live echo path on the Mac** is a platform item: if a live stage ever subtracts on a channel a state reads, the +44-token footing and a step-time door test return.
- **[P-ER1] … [P-ER6]:** each needs its own conformance group; ER4's `gap_replay` is the one hosted member that sits at an operator sub-row, so it is drawn only if its owner files a drawn form, never by default.
- training/data/README.md's file-table row on qc.py is out of date (no A/B clock lag is written); noted for the operator's data record, outside this search's write scope.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
