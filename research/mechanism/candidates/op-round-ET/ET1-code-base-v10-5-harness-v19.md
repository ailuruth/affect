# ET1: code base v10.5 and harness v19, admitting every ES family

Designer ET1, round ET, 2026-12-22. Slot: row ET1 of op-round-ET/00-brief.md (deepens ES1). **Code base v10.5** (§A, under the three-equation rule) and **harness v19** (§B, exempt from the count). v10.5 is ES1's v10.4 with, in this order: CCES1's ES1-S1 (value coverage beside derivative coverage) and ES1-m1 to m5; CCES2's twelve items (its §1.4) with its O-1 to O-11; CCES3's three objections, table G as the [P-ESn] fill, `requires_cells` and the [P-ES4] label split; `nest.es_on_er`. The ES families (ES2–ES6) are hosted from their files as filed, with the critics' repairs placed where each belongs (the host's here; the owners' as [P-ETn] requirements). ET2–ET6 are written in parallel with this file and are hosted as **[P-ETn] placeholders**. The ES critics' sets are re-summed on CCEQ2's κ footing, none ranked, with the cut-order label.

**Read for this file:** op-round-ET/00-brief.md; problem-core-operation.md (the decision of 2026-12-21, last section); brief.md at the repository root (there is no research/mechanism/brief.md); the top of report.md (summary, the open list with its context notes through round ES, Report 144); critic-CCES1.md, critic-CCES2.md and critic-CCES3.md in full; ES1 in full; ES2–ES6 where they touch hosting (counts, interface lists, gap steps, act paths, ghost, routes, settings rows, prices, memory). training/data was not reopened: CCER2 §4 verified from loader.py's code the inputs the leak rule reads (`native=True`, the 100-Hz voice arrays, `speech`, `vad`), and CCES2 used the same shapes. **No data was opened.**

**Private files** in /tmp/claude-0/ET1/ (none of this is evidence): displays.md (the five display blocks, copied from ES1 by line range; checksum recorded); sets.py (B.1's arithmetic on CCEQ2's κ footing with CCES2 §3's per-block κ̂; it reproduces CCES1's Q1–Q3, CCES2's M1–M3 and CCES3's set rows to the hundredth).

## Count and length, first

- **Count: three display lines (three assignments) in every supported setting, write form and flag; two in the chain primary.** v10's twelve displayed settings are unchanged. The harness (§B) is exempt from the count.
- **Length against the ES parent (ES1, v10.4): the same. 2,954 tokens over 28 display blocks, byte-identical to v10.4's (and so to v10.3, v10.2, v10.1, v10 and EO1); 0 tokens, 0 %. Neither longer nor shorter.** I ran CCEH1's len.py (CCES1's copy, unchanged) over the five shown blocks: (1S) 78, (2S) 39, (1C) 104, (2C) 94, (3) 156, as CCES1 found for ES1. The blocks are copied from ES1 by line range. No other block changes.
- **Counting convention:** CCEB1's as kept through CCEN1, with CCEN1's R-N1 and CCEO1's R-O1 to R-O6. Every hosted figure is printed on both R footings ("R sym." = R as a symbol; "R wr." = R's definition written once), at CCES1's recounts. CCER1's R-R1 (state rules beside every display count; context, not a test) is kept, and **CCES1's R-S1 flag "independent components"** is printed beside any tuple line whose components read none of each other's state (J-vp-tc).
- **No v10.5 repair touches a display.** Value coverage, the vmap-safe stop-gradient, the ghost tensor and its law, the reference gap sub-step with the draw re-formed, the widened source classes and closure rule, the acts plumbing, optimiser groups, the leak rule, the `tc` family form, the replay protocol, the set validator, the registries, the memory reading and the hosted table are code interfaces, harness items, tests and labels.

---

# §A. Code base v10.5 (under the rule: at most three equations per setting)

## The three equations

v10's, verbatim (EP1 §A; unchanged through ES1). The two primary settings and the shared read are reprinted; the other 23 blocks are EO1 §A's, byte for byte.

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

(The blocks above are ES1's, copied by line range: v10's three lines, unchanged since EO1.)

**State rules (R-R1, printed beside the count):** S 2 (M, S); C 2 (M, Λ); the read 0 (the per-block softmax is a primitive). Hosted rows carry their owners' state-rule counts and, where it applies, R-S1's flag (v10.5-16).

**Hosted behind the interface, counted by their owners** (v10.5-16): v10's EN-era rows unchanged; EQ2–EQ6 at CCEQ1's recounts; ER1–ER4 and ER6 at CCER1's recounts (kept for the first home run and for nesting); **ES2–ES6 filled from their files at CCES1's recounts**; the ES critics' joins at their estimates, each routed to the ET slot that owns it; **ET2–ET6 as [P-ETn] placeholders**.

**Refused, as in v10.4:** every form that needs four assignments; `hosted = influence` beside a host; J-tc on EQ3's spectrum; EQ3's scan inside EQ6; EQ2's span step on any table; an act head on any checkpoint whose lineage forbids it; ER1's incentive on another family's read; ER4 inside (1S)/(2S); ER3's bank on EQ4; ER2's M as a second state beside EQ6's table except as the tuple J-vp-tc (R-S1); ER4's store under EQ2's span step. **Added (from the ES critics, each with its reason):** ES2's full-step incentive inside replay's selection χ (the deficit would select what is written; CCES1, CCES3 ruling 5); ES2's incentive on ES3's read (a second state with its own read beside a two-state family: four lines; CCES1, CCES2); ES4's bank on ES3's projection (no law of his change times to bet against; a his-only projection would be a fourth state rule; CCES1, CCES2, CCES3); J-tc-a with ES2's body (ϑ_N's site is a ring record J-tc-a lacks; four state families; CCES3); any value read from the bank, the draw-minus-ghost contrast, the projection's his bins or `allo.his_share` by an act or a row (`seek.forecast`'s ground; CCES3).

### The where-list: what v10.5 changes (v10.3-1 to v10.3-18 and v10.4-1 to v10.4-14 hold unless amended here)

Order (the brief's ET1 row; CCES2 §1.4's item numbers in brackets; CCES2's O-n and CCES1's ES1-m/S in braces; CCES3's objections as G1–G3):
1. **value coverage beside tangent coverage**, with every hard operation registered and exercised {S1} (v10.5-1);
2. the transparent stop-gradient made vmap-safe and view-safe [11] {m1, O-10} (v10.5-2);
3. [P-ER1]'s gap row stated as it is {m2} (v10.5-3);
4. count priors in G_f: `prior_her_rows` {m3} (v10.5-4);
5. **the ghost tensor [B, L, K_g, d_z] with the law per regime** [2] {m4, O-2} (v10.5-5);
6. **act families after a gap: ES6's absence-row sub-step as the reference, the draw re-formed, the tracker advanced, pair rows broadcast; `gap_fold` on `run_chunk` too** [1] {O-1, O-4} (v10.5-6);
7. **source classes widened, a closure rule for derived leaves, one class per stored leaf** [3] {O-3} (v10.5-7);
8. acts plumbing: `W.proj_R1`, `W.acts.draw_batch`, the two-pass equality [4] (v10.5-8);
9. per-group optimiser constants (`GroupSpec`) and the pre-registered re-run rules [5] {O-7} (v10.5-9);
10. **one leak rule with drift-allowed stability: V2.pk-d**, with V2″ laid beside it and the choice closed once as engineering [6] {m5, O-5; G2} (v10.5-10);
11. **family `tc` with `tc.bank`**; aliases; n_v·B stacking; routes O10-4 … O10-6 [7] {O-8; G1} (v10.5-11);
12. **ES5's protocol**: one `forget` signature, two-output `mread`, writer fields, `drain`, the keep-flag test hook, RP6; the iterator margin under `fair.same_inputs`; **`rp.ctx_read_free` as a narrowed host certificate** [8] {O-9; CCES1 ES5-m1} (v10.5-12);
13. **`sets.requires_cells`** (J-vp-tc's V-T and V-J; L-bχ beside J-rp-hq) and ES3's engineering entries [9] {G3's slot items} (v10.5-13);
14. `tc.c0_tie`, the `ghost_k` rule, `nest.er6_tca`, EQ5's fallback step 1 by default [10] {O-11} (v10.5-14);
15. memory read at device level; ES memory rows [11] {O-11} (v10.5-15);
16. **the hosted table: [P-ESn] filled; [P-ETn] placeholders; `nest.es_on_er`; R-S1's flag** [12] (v10.5-16);
17. the drawing rule extended to the ES cells (v10.5-17);
18. evaluation hooks, read by nothing (v10.5-18);
19. the freeze clause and `nest.v18_1` (v10.5-19).

**v10.5-1. Value coverage beside tangent coverage; every hard operation registered and exercised** (CCES1 ES1-S1, booked serious in Report 144).

*The defect.* v10.4's `guard.source_coverage` perturbs her draw by a forward tangent and lists the state leaves with a non-zero tangent at frames t + 1 … t + 20. A tangent through a hard threshold (EQ6's and J-tc-a's change indicator 𝟙[‖u‖² ≥ 1], ES3's majority bits, the keep flag's threshold), a discrete selection (ES5's top-R and top-N membership) or any comparison is zero almost everywhere. A leaf that depends on her draw only through such a step is never listed, so it is never required to be typed. In J-tc-a her re-entered act moves her change indicator, her age s° and her marks only through the threshold; ES6 typed them `realised`, so the family passes, but the trace would not have caught an untyped one, which is what coverage exists to do.

*Value coverage (harness; 0 tokens).* On each synthetic life (600 frames; every (pull, floor) cell; v10.4's lives), at a random frame t, **re-draw her draw**: a fresh ε from the same counter key with a different sub-key (16 resamples per t, four of them at the corners ±ε_max of a random coordinate block, so that a threshold near the draw's tail is crossed), and recompute the life from t. **Every state leaf whose value at frames t + 1 … t + 20 differs from the base run in any bit must be typed** (`source ∪ realised ∪ own_cf`, after v10.5-7's closure). The covered set is the **union** of the tangent set (which localises smooth paths per coordinate) and the value set (which sees through every hard step). The value form also re-runs `guard.realised_paths` (re-entry off, `own_cf` frozen: every `realised` leaf bit-identical under the resample), as CCES1 noted it already was in substance.

*Every hard operation registered (harness; 0 tokens).* A value test can miss a leaf whose threshold no resample crosses. So:
- **`num.hard`** is the one module through which a family may threshold, compare, select or round: `hard.step`, `hard.topk`, `hard.argmax`, `hard.onehot`, `hard.majority`, `hard.cmp`. Each call carries a site name.
- **`num.hard_registered`** (phase 0b, a dispatch-mode scan of `Family.step`, `run_chunk` and `SecondBase` members on synthetic tensors): every ATen operation with a zero derivative almost everywhere (comparisons, `topk`/`sort` indices, `argmax`/`argmin`, `round`/`floor`/`ceil`/`sign`, a `where` whose condition is formed in the step) must be issued from `num.hard`; an unregistered one raises.
- **`guard.hard_exercised`**: during the jvp run, each site records whether its **input** carries a non-zero tangent from her draw (it is then downstream of the draw); during the value run, whether its **output** flipped under some resample. A site downstream of the draw that no resample flipped on any life raises "unexercised hard site", and the harness then lengthens the lives (×4) and widens the corner share once before failing. The flip share per site is logged (B.11).
- Sites whose input carries no tangent and whose output never moves are not downstream of the draw through a smooth path; if they are downstream through another hard site, the value run sees it, because values propagate through every step.

*What this certifies, and what it does not.* With both runs passing, every leaf that the draw moves on the synthetic lives, through any path, is typed; every hard site downstream of the draw has been crossed at least once. It remains a test on synthetic lives, not a proof over all states (label in B.8: "coverage is exercised on synthetic lives through every registered hard site; it is not a proof for unvisited states"). **Neither coverage form decides `seek.forecast` or L27.**

*Cost.* 16 re-runs of 20 frames per life per form, on synthetic lives at B = 8: inside H10's allowance (≈ 0.1 data-centre-equivalent GPU-h over every family with an act form; arithmetic, not measured).

**v10.5-2. The transparent stop-gradient, vmap-safe and view-safe** (CCES1 ES1-m1; CCES2 O-10, item 11).

```python
class SgT(torch.autograd.Function):                 # num.sg_transparent: identity in value, vjp and jvp; guard runs only
    generate_vmap_rule = True                        # jacfwd / jacrev are built on vmap (m1, O-10)
    @staticmethod
    def forward(x): return x.clone()                 # not a view of the input (m1); values bit-identical
    @staticmethod
    def setup_context(ctx, inputs, output): pass
    @staticmethod
    def backward(ctx, g): return g
    @staticmethod
    def jvp(ctx, t): return t
sg = (lambda x: SgT.apply(x)) if num.sg_transparent_on() else (lambda x: x.detach())
```

The clone costs memory only in guard runs (synthetic, B = 8); normal training uses `detach`. **`num.sg_transparent_jvp`** now runs `jvp`, `jacfwd`, `jacrev` and `vmap(jvp)` through a stopped linear map and asserts each equals the map; `num.sg_transparent_forward_equal` keeps the bit-identity of values. (From memory of torch.func's documentation; the test is what confirms it in phase 0b.)

**v10.5-3. [P-ER1]'s gap row stated as it is** (CCES1 ES1-m2). v10.4-2's table read "EQ3 (`koop`), ER1 (`allo`): `fold`". ER1 as filed folds a gap into one affine step that reads the first real frame with γ = 1: exact as an affine composition, but of the wrong two steps, so `slot.conform.gap_fold` fails on gap frames. **The row now reads:** "`fold` by composition of two steps (absence at x = ∅, γ = 1, duration κ_u(Δ)(1 − 𝟙^held); then the frame at γ = 0). **[P-ER1] as filed fails `gap_fold` on gap frames; it is configurable only at `fold_gaps = off` (the iterator's absence rows) and is superseded by [P-ES2] §3.4**, which composes the correct two steps." EQ3 keeps `fold`.

**v10.5-4. Count priors in G_f** (CCES1 ES1-m3; ES6 I-5; CCES2 item 3). `SourceDecl.moment_prior_her_block` is renamed **`prior_her_rows`** and applies to every population prior that holds rows indexed by her draw: moment priors (T3 mandatory, as v10.4-1) **and count priors** (J-tc-a's and J-tc-a-e's C̄₀: its draw and ghost rows join `source`, and `derive_group` adds the substitution of C̄₀'s 𝓗 entries to G_f). With `tc.c0_tie = on` (v10.5-14) the substitution leaves the tied rows equal, which is the test's expected outcome; ES6's "passes by construction" (entrywise decay) becomes a checked statement. `guard.gf_nonempty` asserts G_f is non-empty for every family with an act form.

**v10.5-5. The ghost tensor and its law per regime** (CCES1 ES1-m4; CCES2 O-2, item 2; ES6 §3.1, I-1; ES4 §10).

```python
# inp.ghost: [B, L, K_g, d_z], K_g = max(ghost_k, 2) + 1; counter-keyed (run seed, stream, interaction, frame, k); keys only on the host,
# expanded on device. Law per regime (one constant eps_max, registry entry acts.eps_max, EN3's):
#   training: clip(N(0, I), -eps_max, +eps_max)     (point masses at the bounds, as the implied draw)
#   live:     N(0, I) truncated at +-eps_max         (the live draw's law)
# zero on gap frames and where act_draw.valid = 0. Never rendered, never re-entered, never in ActDraw.
# slot map: k = 0 .. ghost_k-1 -> ghost rows (k = 0 is the one exchangeable copy: the bank's ghost, ES4 / CCES2 O-2);
#           k = ghost_k (or 1 when ghost_k = 1) -> the ghost bank's second ghost (O10-6, evaluation);
#           k = K_g - 1 -> the lesion key of tc.draw_as_ghost (evaluation).
```

- **Tests:** **`acts.ghost_law_matches_draw`** (per regime: in training, the share of coordinates at ±ε_max equals 2Φ̄(ε_max) within a binomial interval and the interior is normal; live, KS against the truncated law); `acts.ghost_iid` per k and across k (independent of the past, of ε, of every frame's features and of each other); `acts.ghost_replay_exact` (any batch order, chunk split, restart and prefetch depth); **`acts.eps_max_single`** (the head's clip, the live truncation and the ghost read one registry entry).
- **Which ghost a bank reads.** CCES1 (§4) shows Proposition G needs only equal conditional means of draw and ghost, so it holds with the K-ghost mean; ES6 and CCES2 reserve slot 0 as one exchangeable copy. The interface carries both: **`tc.bank_ghost ∈ {slot0, kmean}`**, engineering, the owner's ([P-ET4]), never Rule A; `slot0` is required wherever an owner claims a property that needs exchangeability rather than equal means.
- **Placebo label** (v10.4-3's, extended): "the ghost follows the draw's law in each regime; it is an exact placebo live, and in training only where the head is calibrated in law (`acts.implied_pit`)".
- **Memory:** keys only, ≈ 0.4 MB per chunk at K_g = 5; expanded on device per frame.

**v10.5-6. Act families after a gap: the reference sub-step, with the draw re-formed** (CCES2 O-1, O-4, item 1; ES6 §7.1, I-2, I-3; serious for the conformance group of every act family).

*The defect.* In v10.4's `family_loop`, the draw's past part for frame t is formed at the end of t − 1, before the absence. After `slot.gap_substep` the loop reused it, and never advanced the keep tracker on the sub-step's aux. In the unfolded sequence (the reference of `nest.v17_1` (2)) the draw for the first real frame is formed after the absence row, from the post-absence code, and the tracker advanced on the absence row. So EQ2 with acts, J-ct-a, J-tc-a, J-tc-a-e and J-allo-a failed `slot.conform.gap_fold` on gap streams.

*v10.5.* **The per-frame default `gap_substep` is the family's own `step` on an absence row** (presence 0, validity 0, `act_draw.valid = 0`, the ghost unused, Δt = Δ, gap 1; `reenter` runs on it as on any row, with validity 0):
- the state is merged per stream with `tree_where`, **each stream's bit broadcast to its 7 pair rows**;
- the keep tracker advances with **`W.keep.advance_where(gap, trk, aux_sub)`**;
- **the draw's past part (and the twin's) is re-formed from the sub-step's typed reader** on gap streams; in training ε still reads frame t's own reading (`acts.implied_eps_scope`); nothing rendered at t − 1 re-enters on the first real frame (the absence row renders no act).
- A family that filed a cheaper absence step (v10.4-2's table) keeps it **only if `slot.conform.gap_fold` passes against this reference** on every `own.time` sub-row cell.
- **Block scans:** a family whose `run_chunk` is a block scan (ES3: 21 frames) splits a block at each gap frame and runs the same reference there. **`slot.conform.gap_fold` runs on `run_chunk` as well as on `step`**, and **`slot.conform.chunk_vs_step`** covers a chunk with at least two folded gaps (O-4).
- **The map path:** `W.map_gap_substep` is `map_step` on the absence row with the same merge and tracker advance (`nest.v10_0a`).
- **Test (amended):** `slot.conform.gap_fold` compares the folded loop with the unfolded sequence: bit for bit on streams without a gap; **bit for bit on gap streams wherever the op order is the reference's** (the contract stays fp32 tolerance 1e-5 relative for a family's cheaper form); now including the draw's past part, the twin, the tracker and the served keep flag at t + 1.
- **Price:** unchanged from v10.4 (≈ +2 % launches on per-frame blocks; the act head runs once more on ≈ 2 % of frames).

**v10.5-7. Source classes widened; a closure rule; one class per stored leaf** (CCES2 O-3, item 3; ES2 I-4).

- **Classes, re-worded (the names ES2 proposed become aliases):**

| Class | Meaning | ES2's name | G_f acts on it | Must be |
|---|---|---|---|---|
| `source` | a leaf indexed by her draw, her keys or her events **as a regressor of him** (draw and ghost rows, lifts, influence moments, the bank on her draw) | `draw_to_his` | yes | read only under certificate (a) or (b) |
| `realised` | a leaf her draw reaches **only through `reenter`** (her rendered act lived as an input, and what was lived after it, his realised responses included) | — | no | checked by `guard.realised_paths` (value and jvp) |
| `own_cf` (widened) | **her draw written into her own memory, rendered or not, never paired with his outcome** (the ghost rows' content written into 𝓗 as hers, the need-free twin, ES2's ϑ_N share) | `draw_to_her_own` | no | a registered route |

- **Closure rule in `derive_group`:** a leaf computed only from typed leaves (K and V caches, rate caches, a bank's read) takes the **union** of its parents' types; it is declared in **`Family.derived_leaves(cfg) -> {leaf: recompute_fn}`**, and **`guard.derived_recompute_equal`** asserts that recomputing it from its parents equals the stored value bit for bit. Freezing a class freezes its stored leaves; derived leaves follow by recompute.
- **One class per stored leaf:** **`guard.leaf_pure`**: a stored leaf whose value-coverage or tangent trace shows parts of two classes (for example a ring record holding lived ĝ and the ϑ_N share in one tensor) raises. So ES2's share must be **its own ring field**, gᵢ = ĝᵢ − (1 − ϑ)·shareᵢ formed at the write (CCES2 O-3 repair 3; the brief's ET2 row). **[P-ES2] as filed stores the share inside the record's her half: its lean is admitted; J-allo-a raises at configuration until [P-ET2] files the share as its own field.** `allo.theta_site_only` then runs under v10.5-1's trace.
- **J-allo-a's declaration accepted** (CCES3's slot item): `source` = ∅ (no entry of `allo` regresses him on her draw), `own_cf` = {the share field} (route O8-4), `realised` = {ring records born at frames ≥ t + 1, her body h°}; certificate (a) admissible **only through value and tangent coverage and `realised_paths`**, never by an empty `source` (v10.4-1).
- **J-tc-a-e's declaration** (CCES2 item 3, ES4 §10): `source` gains the bank's leaves (𝓜, θ, g, its read) and C̄₀'s draw and ghost rows; `es4.read_bank_his_only` and `guard.tcae_one_way` join the O7 group.

**v10.5-8. Acts plumbing for J-allo-a** (CCES2 item 4; ES2 I-2, I-12).
- **`W.proj_R1(a)`**: R†∘R on her seat's mask, R frozen and detached, two calls per frame on acts-on runs only; `allo.share_coords` (owner's) uses it.
- **`W.acts.draw_batch(readers, eps)`**: EN3's head over a chunk of typed readers at given ε, for a family whose `run_chunk` forms draws in a first no-grad pass and trains in a second chunk-batched pass. **`acts.draw_batch_equal`** (harness): `draw_batch` equals per-frame `W.acts.draw` bit for bit on synthetic readers; **`allo.two_pass_equal`** (owner's) asserts the two-pass gradient equals the per-frame loop's, which holds because every act-derived quantity is stop-gradient (CCES2 §2.1). The two-pass form is a timing-chosen variant (phase 0a, never by loss).

**v10.5-9. Per-group optimiser constants and pre-registered re-run rules** (CCES2 O-7, item 5; ES2-T2; ES4-T1; ES5-T1).
- `Family.lr_groups(cfg) -> dict[str, GroupSpec(lr_mult, eps, wd)]`; engineering, pre-registered, never Rule A, never chosen by loss. **`opt.groups_applied`** checks the optimiser's `param_groups` against the declaration. Hosted as filed: ES2's `allo.body` (Adam ε = 10⁻¹²), ES5's host context ×0.1 and the join's body ×10.
- **Re-run rules in the engineering registry, each chosen by a measured quantity, never by loss, each priced as a sensitivity beside its block (B.2):** ES2's λ_b rule (median body update ratio below 0.1 of the read's at the 20 % gate ⇒ one more gate cell at λ_b = 10; +0.98; CCES3's label "λ_b changes how fast the body learns, not whether a variable is satiable"); ES4's 𝓜̄ rule (`es4.read_sat` > 0.5 ⇒ one more gate at 𝓜̄ = 30, both printed; +0.97).
- **Initialisation entries** (`Family.inits(cfg)`, registry): ES5's join W_d (CCES2 ES5-T1: zero gives the body no gradient). **`rp.body_grad_init_nonzero`** (phase 0b, synthetic batch): the gradient to the join's body parameters at initialisation is non-zero. ES5's join as filed (W_d's initialisation unstated) fails it until [P-ET3] registers one.

**v10.5-10. One leak rule with drift-allowed stability: V2.pk-d; V2″ laid beside it; the choice closed once** (CCES1 ES1-m5; CCES2 O-5, item 6; CCES3 objection 2 and §3.5 ruling 3).

*Why a change, and why this form.* v10.4 fixed V2.pk; ES3 filed V2″ in parallel. CCES3 asks both side by side and the choice closed once by named engineering criteria, never by loss. The criteria, and how each rule meets them:

| Criterion (engineering) | V2.pk (v18) | V2″ (ES3) | V2.pk-d (v19) |
|---|---|---|---|
| reads no shared clock | yes | yes | yes |
| a recorder drift does not keep a leak (CCES1 m5 (i)) | **no**: anchor MAD ≤ 20 ms about a constant | yes: Theil–Sen line per interaction | **yes: V2.pk's stability on Theil–Sen residuals** |
| the pitch test reads one lag per interaction, not one noisy argmax per span (m5 (ii)) | no (each span's anchor) | yes (fitted lag) | **yes (V2″'s L2 at the fitted lag)** |
| no criterion confounded by the leak's SNR tilt across the band (CCES1 ES3-m1) | yes | **no** (coherence ratio ≥ 0.8) | **yes (no coherence-ratio criterion)** |
| placebo through the same search | yes | yes | yes |
| suppression gate needs no anchor | yes (lag-free level shift) | no (needs a path) | yes (V2.pk's L3-lvl; V2″'s L3″ printed) |

**V2.pk-d is therefore V2.pk with three changes, decided once here, before R's pre-fit, for every set and family:**
1. **stability** is the share of interactions whose spans' anchors have **Theil–Sen residual spread** s_I = 1.4826·MAD ≤ 20 ms (ES3's P2; one line in `v2_pk`), against the placebo's share;
2. **L2 (f0)** is read only in interactions where sharpness and stability hold, **at the interaction's fitted lag** ℓ̂_I(t) = o_I + d_I·t;
3. ES3's phase statistics (κ_I and the residual phase SD from linear phase) are **printed in B.12 `phase_lock`, read by nothing**: ET5 owns the phase-only criterion (CCES1 ES3-m1), and adding a conjunct would only keep more leaks.

Sharpness, the size floor (mean peak > 0.05), the placebo, the bootstrap and L3-lvl are V2.pk's. **ER6's Σ_c is printed re-anchored at each span's measured peak** (Σ_c = r̂_c(ℓ̂ ± 1) − max_{|ℓ − ℓ̂| ≥ 3} |r̂_c(ℓ)|, with its placebo; CCES2 item 6, ES6 I-11). **o_I and d_I are offered to `qc.dead_time` as an M1-type check that can only lengthen δ** (v10.3-5's rule; ES3). **What V2″ as filed would have removed is computed and printed by name wherever it differs** (CCES3's label: "the two rules differ in how they read a leak (V2.pk-d: peak minus side lobes and drift-allowed stability; V2″: stability and phase-locking); a column kept by one and removed by the other is printed by name"). Every threshold is engineering, pre-registered, never chosen by loss; the rule decides no switch. Cost: CPU only, 0.1–0.3 data-centre-equivalent, unchanged.

**v10.5-11. Family `tc` with `tc.bank`; aliases; stacking on n_v·B rows; routes** (CCES2 O-8, item 7; ES4 §10; CCES3 objection 1).
- **One family:** `family = tc` with `tc.source ∈ {changes, innovation, draw}`, **`tc.bank ∈ {off, on}`**, `tc.rate_view ∈ {her, his}`, `tc.bank_ghost` (v10.5-5), `tc.c0_tie` (v10.5-14). Aliases: **`er3` = (`innovation`, bank on)**, **`tcae` = (`draw`, bank on)**. [P-ER3] is retired into [P-ES4] (slot prefix O10 kept). `nest.tc_er3` (owner's): Setting I at `null_view = her_comp`, ω uncapped and an unbounded read equals ER3 bit for bit.
- **Stacked views** (v10.4-8 generalised): n_v views of one shared MLP run as one call on **n_v·B rows** with a per-row masked LayerNorm; booked L unless stacked; `slot.conform.view_stack` (n_v = 2, 3).
- **Routes (O-8):** TC9–TC11 ↔ O10-1 … O10-3 (v10.4's form, kept). ES4's filed names are renumbered: **O10-4** the bank on the draw-minus-ghost trace (ES4's O7-16), **O10-5** his own view and his own-view law (ES4's O7-17), **O10-6** the ghost bank (ES4's O7-18, evaluation). `names.aliases` maps ES4's names to these and raises on O7-13 … O7-18 as targets. O7-12 stays the ghost's route.
- **Engineering registry (added):** ω_max, 𝓜̄, the bet cap, J, `rate_view`, `null_view`, `ghost_k`, `bank_ghost`, `c0_tie`, the ½ weights, the probe's shift.
- **Labels (CCES3 objection 1; table G):** v18's B.8 label for [P-ER3] ("evidence against predictive independence … never causal") is **not inherited** by [P-ES4] Setting E. B.8 now splits it (§B.8).

**v10.5-12. ES5's protocol; the iterator margin; `rp.ctx_read_free` narrowed** (CCES2 O-9, item 8; CCES1 ES5-m1; ES5 §10).
- **One signature:** `SecondBase.forget(st, *, gap, Delta, dt_real, dt_clock, budget, rt, u, cfg) -> st` (v10.4's arguments and ES5's, keyword-only); `mread(st, q, cfg) -> (read, read_need_free)`; `SecondBase.drain(st, scope, d)` with `scope ∈ {full, rate, his_side}` (his rows of M and of every item masked under `his_side`); writer fields **`wr.b`** (body at birth, 8 fp32; join only) and a **per-item parameter-version stamp**; **`keep.inputs_hook`** (the flag's inputs exposed to the test harness, for `rp.chi_flag_inputs_blind`); route **RP6 ↔ O11-6**.
- **The iterator margin** (synthetic gaps ≥ 100 frames before a chunk's end): applied to **every family in a set that holds [P-ES5]**, off otherwise; `fair.same_inputs` hashes the iterator's gap placement; `nest.v17_1` (1) and `nest.v18_1` are defined at margin off. Label: "the gap placement differs between sets with and without replay; a family's results are comparable only within one placement".
- **`rp.ctx_read_free`, narrowed (a v10.5 host certificate, map-host group).** ES5's premise "contexts read no read output" is false as worded: v10's `build_x` takes the map read's `kb` and the key `kp` from t − 1 (CCES1 ES5-m1). What Proposition 2 needs, and what is certified: **with `acts_allowed = False`, no context c, no head (η, λ, q̂), no selection input and no write input reads the replay read `mread`, the need port (W_d, d̂) or anything formed from them; and no input at any later frame depends on them (the input-stream clause: no re-entry; acts off).** Test: perturb `mread`'s outputs, W_d, θ and T_a on a synthetic life; assert c, η, λ, q̂, χ, the store, u and M bit-identical at the frame and at every later frame (value form, as v10.5-1). The map read's own outputs (`kb`, `kp`) stay legal context inputs and are named in the certificate as such.

**v10.5-13. The set validator and ES3's engineering entries** (CCES2 item 9; CCES3's slot items; ES3 §8, item 11; CCES3 ruling 7).
- **`Family.requires_cells(cfg) -> list[CellSpec]`**; **`sets.requires_cells`** raises on any set that holds a family without its required cells booked. As filed: **J-vp-tc** requires ER2's V-T cell and the three-cell V-J block (ES3 §8), and a main run only under its pre-registered complementarity rule (read by nothing); **J-rp-hq** requires **the L-bχ cell** (the body zeroed in the selection, kept in the write key), printed beside every join result and beside `ache.ages`'s placement fact, **never adopted by Rule A** (CCES3 ruling 7).
- **Engineering entries (ES3):** ρ_M; the U_r normalisation (**exact σ_max** of the 50 × 256 matrix once per optimiser step, `torch.linalg.matrix_norm(ord=2)`, per CCES2 ES3-T1, with the power-iteration value printed beside); the 0.75 alive bar; `vap.clip_share` logged **per (pull, floor) cell and per ς level** (CCES3 §3.5).
- **ES3's fast path** (CCES2 ES3-T2) is a timing-chosen variant: the unclipped affine recursion by a parallel prefix within a block, exact iff ‖M‖_F ≤ ρ_M at every step, else the sequential loop for that block; **`vap.fast_path_equal`** asserts bit-equality with the sequential scan. The filed (launch-bound) footing is booked until phase 0a's profile times it.

**v10.5-14. ES6's items** (CCES2 item 10; ES6 §3.2–3.3, §8).
- **`tc.c0_tie ∈ {on, off}`**: C̄₀'s ghost rows equal its draw rows, entry for entry. A parametrisation, not a level (CCES3 ruling 11). **`off` is admissible only in nest arms** (`nest.er6_tca`); CCES3 asks it carried into Setting E, which is [P-ET4]'s to file. Label beside the joint (pull, floor) row (B.10).
- **The `ghost_k` rule** (engineering, before any run, never by loss): `ghost_k = 4` iff its measured step time is ≤ 1.02 × K = 1's and the synthetic null's log-lift bias at K = 4 is below 0.1 × the K = 1 standard deviation at every lag ≥ δ; else 1. CCES3's label: "the synthetic null is an acceptance test of the numerics, not evidence about any behaviour". A gate-scale cell, if the rule needs one, is a sensitivity (+0.88).
- **`nest.er6_tca`**: at `ghost_k = 1`, `c0_tie = off` and `acts.ghost_law = v18` (truncated in both regimes; nest only), J-tc-a frozen equals ER6's J-tc-a bit for bit.
- **EQ5's first gate:** fallback step 1 (Z recomputed in the backward from the saved Cholesky factor; values bit-equal; ≈ +0.5 % time) **by default**, since it changes no value (CCES2 O-11); steps 2–3 as ES6 §8 in order, per card, never by loss; step 3 reported per card, never pooled.
- `ctg.draw_form` (EQ4's slot) registered for [P-ET6].

**v10.5-15. Memory read at device level; ES rows** (CCES2 O-11, item 11, §2).
- **`mem.reserved`** reads device-level use (`torch.cuda.mem_get_info`, i.e. what `nvidia-smi` sees, CUDA context and library workspaces included), not the allocator's reserved figure, in phase 0a on both cards. The rule is unchanged: ≥ 1.8 GiB headroom with a display, ≥ 2.0 headless.

| Pair (B = 64 unless named) | Headroom (GiB, with a display; arithmetic, device level where shown) | Source |
|---|---|---|
| v10.4's rows (EQ, ER) | as v10.4-10 | v10.4 |
| O6 EQ5 at `frame`, `fp64_her_block`, Z recomputed (step 1) | **≈ 2.1–2.6** at device level; passes; steps 2–3 named | ES6 §8; CCES2 O-11 |
| **[P-ES2] chunk-batched** | **≈ 8–9.5** (CCES2's corrected arithmetic; the owner booked ≥ 12.7); fallback 50-frame segments | CCES2 §2.1 |
| [P-ES2] with acts, per-frame loop | ≥ 18 | ES2 §11 |
| [P-ES2] with acts, two-pass | ≈ 8 (pass 2 as chunk-batched) | CCES2 §2.1 |
| [P-ES3] | ≥ 12 | ES3 §7 |
| [P-ES4] E / I | ≥ 9.2 / ≥ 10 | ES4 §9.4 |
| [P-ES5] main / join | **≈ 5.9 / 5.8**, less 0.3–0.6 at device level | ES5 §9.5; CCES2 §2.4 |
| [P-ES6] J-tc-a | ≥ 9.5 | ES6 I-9 |
| ghost tensor | ≈ 0.4 MB per chunk (keys) | v10.5-5 |
| [P-ETn] | owner's, before its 0b group | — |

**v10.5-16. The hosted table: [P-ESn] filled; [P-ETn] placeholders; `nest.es_on_er`** (CCES2 item 12; CCES1's recounts and R-S1; the brief's ET1 row). Each row is three lines, counted by its owner at CCES1's recount; none changes a v10 line. (— = not given on that footing.)

| # | Setting (kind) | Owner | Count (weak / R sym. / R wr.) | Against (same footing) | State rules | acts; certificate | 0b group |
|---|---|---|---|---|---|---|---|
| H2–H6, O4–O7 | as v10.4-11 | EN2–EN5, EQ2–EQ6 | as v10.4-11 | as v10.4-11 | as filed | **EQ5 with acts requires T3; EQ2 acts, J-ct-a under v10.5-6's re-formed draw** | as v10.4 |
| [P-ER1]–[P-ER4], [P-ER6] | as v10.4-11 | ER1–ER4, ER6 | as v10.4-11 | as v10.4-11 | as filed | as v10.4-11 (**[P-ER1] at `fold_gaps = off` only**, v10.5-3) | as v10.4 |
| **[P-ES2] O8** | `family = allo`, full step (satiable body; ϑ_N's site) | ES2 | — / **468 / 547** | ER1 447 / 526: **+4.7 % / +4.0 %** | 1 (h) | lean admitted; **J-allo-a: (a) by coverage and `realised_paths`; `own_cf` = the share field (O8-4); raises until [P-ET2] files the share as its own field** (v10.5-7) | slot.O8 (+ acts) |
| J-allo-a, draws written (print) | — | ES2 | — / 525 / 604 | binding count is 468 / 547 | 1 | — | — |
| **[P-ES3] O9** | `family = vap` (joint voice-activity projection) | ES3 | **372 / 392 / 475**; arm `fresh` 402 / 422 / 505 | ER2 361 / 381 / 464: **+3.0 % / +2.9 % / +2.4 %**; EQ6 main −33.6 % weak | 2 (h, M) | ∅ | slot.O9 |
| J-vp-tc | ES3 on EQ6 (tuple) | ES3 | **869 / 889 / 972** | EQ6 main +55.2 % / +53.3 % / +46.6 % | 5, **"independent components"** (R-S1: a co-hosting, not a join) | ∅ | **`requires_cells`: V-T + V-J** |
| **[P-ES4] O10** | `family = tc`, `tc.bank = on`: **I** (`innovation`) / **E = J-tc-a-e** (`draw`) | ES4 | **I 889 / 909 / 992; E 1,122 / 1,142 / 1,225** (the longest setting in the record) | I vs ER3 838 / 858 / 941: **+6.1 % / +5.9 % / +5.4 %**; E vs J-tc-a 935 / 955 / 1,038: **+20.0 % / +19.6 % / +18.0 %** | 4 (ξ̄, s, C, 𝓜) | I ∅; **E {draw}, (a), bank leaves and C̄₀'s rows in `source`** | slot.O10; O7 + acts |
| arm `types_given_change` | — | ES4 | E 1,094 / 1,114 / 1,197; I 895 / 915 / 998 | the same setting at main | 4 | offered, not chosen | — |
| **[P-ES5] O11** | `second = replay`: main; **J-rp-hq** (need keys the read only) | ES5 | main — / **461 / 461** (R not displayed); **J-rp-hq — / 698 / 777**; J-rp-ta counted 839 / 918 | ER4 461: **0 %**; J-rp-hq +51.4 % / +68.5 % on 461; J-rp-ta vs EQ2 J-ta″ +30.3 % / +27.0 % | 3 (membership, u, M); join 4 (+ b) | ∅ | slot.O11; **join: `requires_cells` L-bχ; `rp.body_grad_init_nonzero`** |
| **[P-ES6] O7** | J-tc-a frozen (`tc.source = draw`); J-ct-ag; J-ct-a-c (EQ4's slot) | ES6 | **942 / 962 / 1,045**; J-ct-ag 626 / 705; J-ct-a-c 665 / 744 | J-tc-a 935 / 955 / 1,038: **+0.7 %**; J-ct-ag vs EQ4's J-ct-a 638 / 717: **−1.9 % / −1.7 %**; J-ct-a-c +4.2 % / +3.8 % | 3 | {draw}, (a), **C̄₀'s draw and ghost rows in `source`** | slot.O7, O5 + acts |
| J-tc-a-h | ES6's J-tc-a with ES4's own-view rate | CCES1 → **[P-ET4]** | ≈ 945–965 weak (estimate) | J-tc-a | 3 | {draw}, (a) | not configurable until filed |
| J-tc-a-e·t | E + `c0_tie` + the ghost law per regime | CCES3 → **[P-ET4]** | 1,122 / 1,142 / 1,225 (0 tokens) | J-tc-a | 4 | {draw}, (a) | not configurable until filed |
| J-tc-a-e with ES6's line (2) | the K-mean ghost row in E | CCES1 → **[P-ET4]** | ≈ 1,129 / 1,149 / 1,232 (estimate) | J-tc-a | 4 | {draw}, (a) | not configurable until filed |
| J-rp-hq·𝒮 | the join's body written as ES2's 𝒮 | CCES2, CCES3 → **[P-ET3]** | ≈ 718 / 797 (estimate) | ER4 | 4 | ∅ | not configurable until filed |
| J-vp-n | ES3 with the need port and ES2's body | CCES1 → **[P-ET5]** | ≈ 600 / 620 / 700 (estimate) | ES3 | 4 (h, M, b; ring primitive) | ∅ | not configurable until filed |
| J-vp-tc·c | J-vp-tc with the centred clip | CCES3 → **[P-ET5]** | ≈ 877 / 897 / 980 (estimate) | EQ6 | 5 (independent components) | ∅ | `requires_cells` as J-vp-tc |
| **[P-ET2]** | the satiable body final; J-allo-a frozen | ET2 | owner's | [P-ES2] | owner's | its `source_decl` with the share field | slot.O8 + acts |
| **[P-ET3]** | replay's need join on ES2's step operator | ET3 | owner's | [P-ES5] | owner's | ∅ | slot.O11 |
| **[P-ET4]** | J-tc-a-e frozen | ET4 | owner's | [P-ES4] E; [P-ES6] | owner's | {draw}, (a) | slot.O10, O7 + acts |
| **[P-ET5]** | the turn-taking projection final | ET5 | owner's | [P-ES3] | owner's | ∅ | slot.O9 |
| **[P-ET6]** | the act lines under one contract (EQ2, EQ4, EQ5 acts; J-tc-a closed) | ET6 | owner's | [P-ES6]; EQ2, EQ4, EQ5 act rows | owner's | owner's per line | slot.O7, O5, O3 + acts |

**Supersession (`nest.es_on_er` and its ET form).** An ES row supersedes the ER row it deepens **only after its 0b group passes and either `nest.es_on_er` holds (the owner's "as ER" flags give the ER filing bit for bit) or CCES1's recount is booked (where lines changed)**. As filed: [P-ES5] main claims ER4 to the token (`nest.es_on_er` = ER4 bit for bit); [P-ES6] at `ghost_k = 1`, tie off, v18 ghost law = ER6's J-tc-a (`nest.er6_tca`); [P-ES2] at `incentive = intake`, β init 0.1, surrogate off, leak on = ER1 except on gap frames (`nest.allo_er1`); [P-ES3] at ρ_M = ∞, U_r unnormalised and the mean rule = ER2 (`nest.vap_er2`); [P-ES4] I at `her_comp`, ω uncapped, unbounded read = ER3 (`nest.tc_er3`). CCES1 reproduced every ES count (Report 144), so every ES row's recount is booked. **An ET row supersedes the ES row it deepens under the same rule, with `nest.et_on_es` and CCET1's recount.** Until an ET owner files, its row is not configurable: no B.1 block, no B.10 value, no route, no memory row; a set that would hold it shows "[P-ETn] pending". When filed, the owner supplies: `Family` or `SecondBase` members; `gap_form` (and `gap_fold` against v10.5-6's reference); `source_decl` with v10.5-7's classes, `derived_leaves` and certificate for every act form; `own_cf` routes; `requires_cells`; `inits`; `lr_groups` as `GroupSpec`; `taints`; `buffers`; declared evaluations; κ shares; its B.10 column; its memory row; its counts on both R footings with the state-rule column and R-S1's flag where it applies.

**What each [P-ETn] will find here** (so ET2–ET6, written in parallel, can file against it; each decides within its own file): [P-ET2]: the share field (v10.5-7), `proj_R1` and `draw_batch` (v10.5-8), `GroupSpec` ε (v10.5-9), the drain scope `his_half_mask` in `Family.drain`, and a backward-only surrogate kept under `allo.surrogate_forward_equal` (whatever form ET2 files); [P-ET3]: the narrowed `rp.ctx_read_free`, `inits` for W_d with `rp.body_grad_init_nonzero`, L-bχ under `requires_cells`, **one body module shared with [P-ET2]** (`body.shared_code`: where both are in a set, their step operator is the same code object, hashed; trained once per family, labelled); [P-ET4]: `tc.bank_ghost`, `c0_tie`, `rate_view`, the ghost tensor, and for a newest-pair swap form, if filed, **`tc.swap_q_measurable`** (perturbing her frames ≥ t − δ leaves the swap predictor q bit-identical; CCES1 ES4-m3); [P-ET5]: the block-scan gap split, exact σ_max, the fast path, `vap.clip_share` per cell; [P-ET6]: `acts.eps_max`, `ctg.draw_form`, EQ5's memory plan, and, if a fresh-draw training arm is filed, **`acts.train_draw ∈ {implied, fresh}`** as a labelled arm (never Rule A on 𝓗), the iterator drawing ε from the head's law in training under it.

**v10.5-17. The drawing rule extended** (v10.4-12 holds). Cells the ES files declare n.r. or n.s. are not drawn on their slot and are printed as such: [P-ES2]'s his-only drain form (i) and the (pull, floor) cells (n.s.); [P-ES3]'s "moves" and his-part drain; [P-ES5]'s (off, > 0) floor cell, the two raising (absence flow, `gap_replay`) cells, and the join body's drain placement (a); [P-ES4] none beyond EQ6's. `rows.nr_not_drawn` reruns on every filed slot. A cell booked by `requires_cells` (L-bχ, V-J) is a gate cell, not a drawn row level.

**v10.5-18. Evaluation hooks, read by nothing** (v10.4-13 holds; added). `guard.eval_unread` covers: `tc.draw_as_ghost` on the lesion key (v10.5-5); `es4.bank_as_ghost` and the ghost bank (O10-6); the shifted-dyad false crossings **per lived hour**, on dev and train streams; `es4.read_sat`; `acts.implied_pit` per stream; per-vendor L_VAP, never pooled across a `vad_live` removal, stratified by `has_words`, with L_read's balanced accuracy as ES3's alive check (its bar pre-registered); `vap.clip_share` per cell; `allo.his_share` (validation only; label "a share is not a name", B.8); ES2's alive report per variable and `allo.surrogate_reach` (**as a magnitude**, CCES2 ES2-T1; its bar the owner's); `rp.body_grad_share` from step 0; `rp.key_drift`; `rp.keep_reach`; the replay store's age histogram; the flip share per hard site (v10.5-1).

**v10.5-19. The freeze clause and `nest.v18_1`** (v10.4-14 holds).
- v17 stays frozen for the EQ families and the first home run (`nest.v17_1`, three parts, unchanged). **v18 is frozen for the ER families** as filed.
- v19's members (value coverage, `num.hard`, the vmap-safe `SgT`, the ghost tensor and law, the re-formed draw after a gap, the widened classes and closure rule, `proj_R1`, `draw_batch`, `GroupSpec`, V2.pk-d, the `tc` family, ES5's protocol and margin, `requires_cells`, device-level memory) enter as an interface patch accepted by **`nest.v18_1`**, in three parts:
  1. with no ES or ET family configured and the margin off, v19 equals v18 at `fold_gaps = off` **bit for bit on every EQ and ER setting**, with `acts.ghost_law = v18` on [P-ER6] (the only value a v19 member changes in an ER family);
  2. v19 at `fold_gaps = on` equals part 1 bit for bit on streams without a gap and, on gap streams, **now also for every act family** (v10.5-6), where v18 failed;
  3. the input stage: V2.pk-d's kept-column table is hashed into `fair.same_inputs`; a set's every family reads one hash.
- **Label:** "v18 at `fold_gaps = on` reuses the pre-gap draw and never advances the tracker in act families (CCES2 O-1); it is not the reference for them."
- **v19's own freeze:** after this file the harness changes only by a [P-ETn] fill, phase 0a's measurements, or a critic's repair booked in a report, never by a member an ET owner adds outside its declared hooks.

### Nestings and departures, exact by flags (v10.4's tables hold; added)

| Arm | Flags | What it is | Test |
|---|---|---|---|
| v18 on every EQ and ER setting | no ES or ET family; `fold_gaps = off`; margin off; `acts.ghost_law = v18` | v18 (and v17 on EQ) bit for bit | `nest.v18_1` (1) |
| act families on folded gaps | `fold_gaps = on`; the reference sub-step | the unfolded absence-row sequence, draw and tracker included | `slot.conform.gap_fold`, `nest.v18_1` (2) |
| block scans on folded gaps | `run_chunk` split at gap frames | the per-frame `step` | `slot.conform.chunk_vs_step` (≥ 2 gaps) |
| ES rows on ER rows | the owners' "as ER" flags | the ER filing bit for bit | `nest.es_on_er` per owner (`nest.allo_er1`, `nest.vap_er2`, `nest.tc_er3`, ER4 identity, `nest.er6_tca`) |
| ET rows on ES rows | the owners' "as ES" flags | the ES filing bit for bit | `nest.et_on_es` per owner |
| two-pass acts | `allo.acts_two_pass` | the per-frame loop | `acts.draw_batch_equal`, `allo.two_pass_equal` |
| stacked n_v views | the stacked variant | n_v separate calls | `slot.conform.view_stack` |
| ES3's fast path | the prefix variant | the sequential block scan | `vap.fast_path_equal` |

**Departure table** (added rows): v10.4's pre-gap draw reused after a gap → re-formed after the reference sub-step (v10.5-6); one ghost, truncated in both regimes → [B, L, K_g, d_z] with the law per regime (v10.5-5); tangent-only coverage → tangent ∪ value with registered hard sites (v10.5-1); `moment_prior_her_block` → `prior_her_rows` (v10.5-4); `own_cf` = never rendered → her draw into her own memory, rendered or not (v10.5-7); V2.pk → V2.pk-d (v10.5-10); `er3` as its own family → an alias of `tc` (v10.5-11); ES4's O7-13…O7-18 → O10-1…O10-6 (v10.5-11); `lr_groups` multipliers → `GroupSpec` (v10.5-9); allocator-reserved memory → device-level (v10.5-15). Test: `nest.departures`.

## In words

- What she does is unchanged: no line moved and no token was added.
- **The guard on her act head now re-draws her own random act and compares every stored value afterwards,** beside the derivative trace, so a dependence that passes through a hard threshold or a discrete choice can no longer escape being typed; every such threshold must be declared, and must have been crossed at least once in the test.
- **After an absence, an act family's next draw is formed from her state after the absence,** as the unbroken sequence would form it, and the keep tracker steps on the absence too, so no act family loses or misplaces a frame at a gap.
- **The never-rendered placebo draws now follow her act's own law in each regime** (clipped in training, truncated live), several per frame, from one reproducible generator.
- **Her own draw written into her own memory is one class,** whether rendered or not, never paired with what he did; each stored leaf holds one class, and caches inherit their parents' classes.
- **One recording-bleed rule, tolerant of a slow drift between two recorders,** reads one lag per interaction for the pitch test; the second rule filed in parallel is printed beside it, column by column.
- **Every ES family is now hosted** with its count, price, memory, routes, settings column and supersession rule; the ES critics' joins are routed to the ET slots, and the six ET files have reserved places.

---

## 1. Every objection from the ES critics against ES1, with its repair and where it sits

| # | Objection (critic, code) | Repair | Where |
|---|---|---|---|
| 1 | **Coverage by forward tangents is blind to hard thresholds and discrete selections; "non-empty, covering" is no guarantee for half the families** (CCES1 ES1-S1; serious in Report 144) | **value coverage**: re-draw her draw (sub-key; corners included) and compare every leaf at t + 1 … t + 20; covered set = tangent ∪ value; **`num.hard` registry**, `num.hard_registered`, `guard.hard_exercised` (every downstream hard site flipped at least once); label "exercised on synthetic lives, not a proof" | v10.5-1; §2.5; B.8 |
| 2 | `SgT` needs a vmap rule for `jacfwd`/`jacrev`; `forward` returns a view of its input (CCES1 ES1-m1; CCES2 O-10) | `generate_vmap_rule = True`; `forward` returns a clone (guard runs only); the test runs `jvp`, `jacfwd`, `jacrev`, `vmap(jvp)` | v10.5-2; §2.7 |
| 3 | the ER1 row says `fold` is exact; ER1 as filed fails `gap_fold` (CCES1 ES1-m2) | row restated ("fold by composition of two steps; [P-ER1] as filed fails; configurable at `fold_gaps = off` only; superseded by [P-ES2] §3.4") | v10.5-3 |
| 4 | count priors (C̄₀'s 𝓗 rows) not in G_f (CCES1 ES1-m3) | `prior_her_rows` covers count priors; C̄₀'s draw and ghost rows in `source`; `guard.gf_nonempty` | v10.5-4 |
| 5 | one truncated ghost in both regimes (CCES1 ES1-m4; CCES2 O-2, item 2) | `inp.ghost` [B, L, K_g, d_z], clipped in training, truncated live, one ε_max; slot map (bank copy, ghost bank, lesion key); `acts.ghost_law_matches_draw`, `acts.eps_max_single`; `tc.bank_ghost ∈ {slot0, kmean}` (CCES1: G holds with the K-mean) | v10.5-5 |
| 6 | V2.pk's stability has no drift term; L2 at each span's noisy anchor (CCES1 ES1-m5; CCES2 O-5, item 6) | **V2.pk-d**: stability on Theil–Sen residuals; L2 at the interaction's fitted lag; ES3's phase statistics printed; ER6's Σ_c re-anchored; the coherence ratio left out (CCES1 ES3-m1) | v10.5-10; §2.6; B.12 |
| 7 | **act families after a gap reuse the pre-gap draw and never advance the keep tracker; `nest.v17_1` (2) fails** (CCES2 O-1, item 1; serious for the conformance group) | ES6 §7.1's absence-row sub-step as the per-frame default; tracker advanced on its aux; draw's past part and twin re-formed; pair rows broadcast; a cheaper filed form only if `gap_fold` passes against it | v10.5-6; §2.4 |
| 8 | block-scan families' gap step outside the conformance test (CCES2 O-4) | blocks split at gap frames; `gap_fold` on `run_chunk`; `chunk_vs_step` with ≥ 2 gaps | v10.5-6 |
| 9 | source classes and leaf granularity: ES2's share mixes rendered and twin acts inside the record (CCES2 O-3, item 3) | `own_cf` widened (her draw into her own memory, rendered or not, never paired with his outcome); closure rule with `derived_leaves` and `guard.derived_recompute_equal`; **`guard.leaf_pure`**; ES2's share as its own field ([P-ET2]) | v10.5-7 |
| 10 | J-allo-a's acts plumbing absent: `proj_R1`, `draw_batch`, two-pass equality (CCES2 item 4) | `W.proj_R1`; `W.acts.draw_batch`; `acts.draw_batch_equal`; `allo.two_pass_equal`; two-pass timing-chosen | v10.5-8 |
| 11 | `lr_groups` has no per-group ε or weight decay (CCES2 O-7, item 5) | `GroupSpec(lr_mult, eps, wd)`; `opt.groups_applied`; λ_b and 𝓜̄ re-run rules registered and priced as sensitivities; `Family.inits` | v10.5-9; B.2 |
| 12 | ES4 hosted as `er3` beside it; routes TC9–TC11 ↔ O7-13…O7-15 re-open the closed collision; O7-16…O7-18 in the wrong range (CCES2 O-8, item 7) | one family `tc` with `tc.bank`; aliases `er3`, `tcae`; [P-ER3] retired into [P-ES4]; TC9–TC11 ↔ O10-1…O10-3; **O10-4, O10-5, O10-6**; `names.aliases` raises on O7-13…O7-18; n_v·B stacking | v10.5-11; B.7 |
| 13 | ES5's iterator margin changes every family's stream; `rp.ctx_read_free` must be a host property; one `forget` signature (CCES2 O-9, item 8) | margin for every family in a set holding [P-ES5], hashed in `fair.same_inputs`, label; **`rp.ctx_read_free` narrowed** (CCES1 ES5-m1: the map read's `kb`, `kp` are legal; nothing reads `mread`, W_d, d̂ or anything formed from them; input-stream clause); one keyword signature; `mread` with two outputs; `wr.b`; version stamps; `drain`; `keep.inputs_hook`; RP6 ↔ O11-6 | v10.5-12 |
| 14 | `sets.requires_cells` absent; ES3's engineering entries (CCES2 item 9; CCES3's slot items) | `Family.requires_cells` and the set validator: J-vp-tc (V-T, V-J), **J-rp-hq (L-bχ, never Rule A)**; ρ_M, exact σ_max, the 0.75 bar, `vap.clip_share` per cell; the fast path with `vap.fast_path_equal` | v10.5-13 |
| 15 | `tc.c0_tie`, the `ghost_k` rule, `nest.er6_tca`, EQ5's fallback (CCES2 item 10, O-11) | registered; `off` for the tie only in nest arms; `ghost_k` by time and a synthetic null, never by loss; Z recomputed by default on EQ5's first gate | v10.5-14 |
| 16 | `mem.reserved` misses the CUDA context and solver workspaces (CCES2 O-11) | device-level reading (`mem_get_info`) on both cards; ES rows, CCES2's corrected [P-ES2] row | v10.5-15 |
| 17 | **the [P-ESn] rows** (CCES2 item 12) | filled at CCES1's recounts with state rules, R-S1's flag, acts status, 0b groups; the critics' joins routed to [P-ETn]; supersession rule | v10.5-16 |
| 18 | pricing footing in two ES files (CCES2 O-6) | ES blocks booked net of phase 0b with EQ6 at 15.7; ES3 on both footings | B.1; B.2 |
| 19 | ES6's draw re-formation, C̄₀ in the declaration, `nest.er6_tca` (CCES2 §1.2) | v10.5-6, v10.5-4, v10.5-14 | — |
| 20 | ES4's ghost bank needs one more ghost; `tc.draw_as_ghost` a third key (CCES2 §1.2) | the K_g slot map | v10.5-5 |
| 21 | ES2's drain scope `his_half_mask`; O8-4 named (CCES2 §1.2) | `Family.drain(scope)` with `his_half_mask`; O8-4 registered: "her need-free twin and the share written into her own ring field: never rendered; never paired with his outcome; read only by her own read" | B.7; v10.5-16 |
| 22 | ES3's B.12 fields (CCES2 §1.2; CCES3's slot item) | `peak_path`, `phase_lock`, `both_share`, `her_unlabelled_voiced_share`, `vad_live_removed`, `rule_source` | B.12 |
| 23 | ES4's views on 3B rows; its registry entries (CCES2 §1.2) | n_v·B; ω_max, 𝓜̄, `rate_view`, `null_view`, `ghost_k`, `bank_ghost` | v10.5-11 |
| 24 | ES4's bounded read saturates on training streams (CCES2 ES4-T1) | `es4.read_sat` logged; the 𝓜̄ re-run rule registered (+0.97 sensitivity); the owner's label | v10.5-9; v10.5-18 |
| 25 | ES5's W_d at zero gives the body no gradient (CCES2 ES5-T1) | `Family.inits`; `rp.body_grad_init_nonzero` in 0b; `rp.body_grad_share` from step 0 | v10.5-9 |
| 26 | ES5's slow host context is a different host schedule (CCES2 ES5-T2) | label beside [P-ES5] results: "the host context runs at ×0.1 from the anchor checkpoint; its anchor-relative results are against that host, not the anchor's own run"; the corner and uniform baselines on the same schedule | B.8 |
| 27 | ES3's normaliser underestimates early; the chunk-batched price assumes a fused scan (CCES2 ES3-T1, T2) | exact σ_max registered; the fast path a timing-chosen variant; the filed footing booked until profiled | v10.5-13; B.2 |
| 28 | ES2's surrogate reach is cubic-damped; `allo.surrogate_reach` tests only "nonzero" (CCES1 ES2-S1; CCES2 ES2-T1) | the hosted evaluation asserts **a magnitude** (its bar the owner's, [P-ET2]); `allo.surrogate_forward_equal` binds any backward-only form | v10.5-18; v10.5-16 |
| 29 | **B.8's [P-ER3] label must not be inherited by [P-ES4] Setting E** (CCES3 objection 1, ruling 9) | B.8 split: I and E on Seamless "predictive, not causal; validity relative to his own-view law"; E live "interventional evidence about her randomised draw only, at fixed times, needing no calibration; never about her act as a whole, never about him beyond this engine; read only by her forecast of him" | v10.5-11; B.8; B.10 |
| 30 | **V2.pk listed as decided before V2″ was filed** (CCES3 objection 2) | both side by side against named criteria (v10.5-10's table); closed once as engineering; V2″'s verdict printed by name where it differs; CCES3's label | v10.5-10; B.12 |
| 31 | **the ES column of B.10 owes a fill** (CCES3 objection 3; table G) | B.10's ES column = table G with every CCES3 label, plus the rows table G leaves out (K4, `attn.feeds`, `gap_replay`, `floor_reach`) from the ES files; an ET column pending | B.10 |
| 32 | `requires_cells` for J-vp-tc and L-bχ (CCES3's slot) | v10.5-13 | v10.5-13 |
| 33 | J-allo-a's leaf declaration (CCES3's slot) | accepted under the widened classes, with the share as its own field | v10.5-7 |
| 34 | `ache.ages` in the join: a placement fact, not "no place" (CCES3 ruling 7) | B.10's [P-ES5] cell in CCES3's wording; L-bχ booked by `requires_cells` | B.10; v10.5-13 |
| 35 | the G-5 label wherever the bank is shown (CCES3 ruling 8) | beside O10-4 and in B.8: "a bank read when it looks large is not evidence under Proposition G; only values at times fixed in advance carry its meaning" | B.7; B.8 |
| 36 | "never pooled" for his mark under J-tc-a-e (CCES3 ruling 10) | B.10's `omission.stings` cell | B.10 |
| 37 | CCES3's labels on ES2 (a share is not a name; her body keeps what his frames filled; ϑ_N reaches recall and pull; λ_b) | printed in B.8 and B.10 | B.8; B.10 |
| 38 | the tie label; the residual at keep or ς above off and at pull on; the synthetic null's status (CCES3 rulings 11, 12; §3.4) | B.10's joint-row and singular-evening cells; v10.5-14 | B.10 |
| 39 | the untied-tilt label and the one ablation prediction for J-rp-hq (CCES3 §3.2 ruling 2) | label printed beside [P-ES5]'s join results (B.8); the prediction is [P-ET3]'s to write | B.8 |
| 40 | J-vp-tc is two states read together (CCES1 R-S1) | "independent components" printed beside its state-rule count | v10.5-16 |
| 41 | **the critics' sets on one footing, none ranked, with the cut-order label** (the brief) | B.1: eleven distinct sets and ten scale rows on CCEQ2's κ footing per card with the L-heavy column; B.9's picks recounted with the ES critics; the label above every count | B.1; B.9 |
| 42 | **`nest.es_on_er`** (the brief) | the supersession rule with each owner's nest test; recounts booked; `nest.et_on_es` for the ET rows | v10.5-16 |

**Serious objections against the parent:** CCES1's ES1-S1 (row 1), and CCES2's O-1 booked serious for the conformance group of every act family (row 7). Both are repaired. CCES3 raised none. No repair adds a line or a token to any display.

---

## 2. Code base structure (v10.4 §2 holds; changed files and lines only)

### 2.1 Modules changed or added

- **`num/hard.py`** (new): `hard.step`, `hard.topk`, `hard.argmax`, `hard.onehot`, `hard.majority`, `hard.cmp`, each with a site name; the dispatch-mode scan for `num.hard_registered`.
- **`num/sg.py`**: `SgT` with the vmap rule and a cloning forward.
- **`harness/guards.py`**: `guard_act_reader` v3 (§2.5): value coverage, `hard_exercised`, `leaf_pure`, `derived_recompute_equal`, `gf_nonempty`; `rp.ctx_read_free` (narrowed) in the map-host group.
- **`slots/protocol.py`**: `SourceDecl` v3 (`prior_her_rows`; the widened `own_cf`); `Family.derived_leaves`, `requires_cells`, `inits`, `drain(scope)`; `lr_groups -> GroupSpec`; `SecondBase.forget` (one keyword signature), `mread` (two outputs), `drain`; `keep.inputs_hook`.
- **`harness/loop.py`**: `family_loop` v10.5 (§2.4) with the reference sub-step; `W.keep.advance_where`; the block-scan split helper.
- **`harness/acts.py`**: `W.acts.draw_batch`, `W.proj_R1`; `acts.eps_max` entry.
- **`data/iterator.py`**: the ghost tensor (keys with k; law per regime); the margin (set-level flag); the absence row builder.
- **`p0/input_stage.py`**: V2.pk-d (§2.6); V2″ computed and printed; Σ_c re-anchored.
- **`slots/families/tc.py`**: the `tc` family form with `tc.bank`, aliases.
- **`harness/sets.py`**: `sets.requires_cells`.
- **`harness/mem.py`**: device-level `mem.reserved`.
- `harness/registry.py`, `routes.py`, `rows.py`, `names.py`, `opt.py`: v10.5-9, -11, -12, -14, -17.

### 2.2 Flags (v10.4 §2.2; changes)

- **Engineering (never Rule A, never an operator row):** v10.4's list; V2.pk-d and its thresholds (replacing V2.pk); the ghost slot map and its law per regime; `acts.eps_max`; `tc.bank_ghost`; `tc.c0_tie` (off only in nest arms); `ghost_k` and its rule; `rate_view`; `GroupSpec` constants; the re-run rules (λ_b, 𝓜̄); `inits` (W_d); exact σ_max; the corner share and life length of value coverage; the iterator margin (set-level); EQ5's fallback order.
- **Timing-chosen variants (phase 0a, never by loss):** v10.4's; the two-pass acts form; ES3's fast path; n_v·B stacking.
- **Rule A arms:** v10.4's; the ES owners' reported arms (B.6).

### 2.3 Operator rows

No new u slot. `floor_reach` stays a placement coordinate local to the replay slot (now [P-ES5]). `rows.no_place` covers the extended set (B.10). Cells booked by `requires_cells` are gate cells, not row levels.

### 2.4 Forward pass and the chunk step (each ≤ 30 lines; shapes in comments)

`train_chunk` is v10.4 §2.4's, with `W.map_gap_substep` now `map_step` on the absence row with the same merge and `W.keep.advance_where` (v10.5-6). The per-frame loop:

```python
def family_loop(slot, batch, st, W, cfg):                               # Family.run_chunk's default (v10.5)
    outs, auxs, trk, drw = [], [], st.trk, st.act_draw                  # drw: past part for frame t, formed after t-1
    for t in range(batch.L):                                            # [B(+M*B), ...] per frame
        s = batch.sched(t)                                              # ticks, gap bits, pair flags, buffers (host)
        if s.any_gap:                                                   # v10.5-6: the reference sub-step (ES6 §7.1); host integer
            ab = batch.absence_row(t)                                   # pres 0, validity 0, act_draw.valid 0, dt = Delta, gap 1, ghost 0
            ab, sa = slot.reenter(st.act, ab, st, cfg) if cfg.acts else (ab, st)   # as the unfolded sequence runs it
            so_g, sub = slot.gap_substep(ab, s.sub(), sa, W, cfg)       # default slot.step; a filed cheaper form only if gap_fold passes
            g = s.gap_mask_pairs()                                      # [B(+M*B)]: each stream's bit broadcast to its 7 pair rows
            st, trk = tree_where(g, sub.replace(act=NULL_ACT), st), W.keep.advance_where(g, trk, so_g.aux)
            if cfg.acts:                                                # past part (and twin) re-formed after the absence
                drw = tree_where(g, W.acts.draw(W.acts.typed(slot, so_g, sub, cfg), cfg), drw)
        fr = batch.frame(t).with_keep(W.keep.serve(trk, slot.keep_lag)).with_ghost(batch.ghost(t))   # [B, K_g, d_z]
        inp = fr.with_draw(W.acts.complete(drw, fr, cfg) if cfg.acts else drw)   # implied eps (training: her frame-t reading)
        inp, st = slot.reenter(st.act, inp, st, cfg) if cfg.acts else (inp, st)  # the act rendered at t-1 (none after a gap)
        so, st = ckpt(slot.step, every=slot.ckpt_every)(inp, s.cleared(), st, W, cfg)
        kf, trk = W.keep.flag_from_aux(so.aux, inp, trk)                # no grad
        if cfg.acts:                                                    # acts_forms(cfg) non-empty; guard hash and lineage checked
            st = st.replace(act=inp.act_draw.a)                         # rendered; re-enters at t+1; a_tw never rendered
            drw = W.acts.draw(W.acts.typed(slot, so, st, cfg), cfg)     # past part for t+1 (twin reader too)
        outs.append((so.mu, so.var)); auxs.append(so.aux)
    return outs, stack(auxs), st.replace(trk=trk, act_draw=drw)
```

Every branch is on a run-level flag or a host integer. The optimiser step is followed by `slot.after_backward(stats)` once per chunk (no gradient; buffers move only there).

### 2.5 The guard procedure v3 (harness; exempt; phase 0b; synthetic states)

```python
def guard_act_reader(slot, cfg, rng):                                   # v10.5-1, -4, -7
    for form in slot.acts_forms(cfg):                                   # empty => acts refused at configuration
        decl = slot.source_decl(form, cfg)                              # source, realised, own_cf (widened), prior_her_rows
        with num.sg_transparent(), num.hard.recording() as H:           # SgT (vmap rule); every hard site logged
            lives = slot.synthetic_lives(cfg, rng, frames=600, cells=PULL_FLOOR_CELLS)
            tan = leaves_moved_jvp(slot, lives, rng, frames=20)         # smooth paths, per coordinate; H marks sites with input tangent
            val = leaves_moved_value(slot, lives, rng, frames=20, n=16, corners=4)   # re-drawn eps (sub-key); H marks flipped sites
            if H.unexercised(): lives = lives.longer(4).more_corners(); val |= leaves_moved_value(slot, lives, rng, 20, 16, 8)
            assert not H.unexercised()                                  # every hard site downstream of the draw crossed at least once
            traced = closure(tan | val, slot.derived_leaves(cfg))       # caches take the union of their parents' classes
            assert traced <= decl.source | decl.realised | decl.own_cf  # coverage: nothing untyped
            assert all(leaf_pure(l, tan, val, decl) for l in traced)    # one class per stored leaf
            assert derived_recompute_equal(slot, lives, cfg)            # derived leaves recompute bit for bit
            assert realised_paths_ok(slot, decl, lives, rng, modes=('value', 'jvp'))
            assert all(route_registered(l) for l in decl.own_cf)
            G = derive_group(decl, prior_rows=decl.prior_her_rows)      # T3 for moment priors; C0's H rows for count priors
            assert G.nonempty()
            for cell in PULL_FLOOR_CELLS:                               # certificates (a) / (b): v10.4 §2.5 unchanged
                check_certificate(slot, form, G, decl, cell, rng)
            check_power(slot, form, G, rho=0.5, n=16, rng=rng)          # v10.4's power states, median over 16 g
        log.guard(slot.name, form, traced, H.flip_share())              # B.11
        slot.register_guard_hash(form, cfg, decl)                       # ActReadable.guard_hash binds the declaration
```

It reruns on every gate checkpoint of a family with a declared form (stored states) and before any second-wave act stage (B.3).

### 2.6 Phase 0a: V2.pk-d inside the one input stage (harness; CPU; once, before R's pre-fit)

`p0_input_stage` is v10.4 §2.6's with `v2_pk` replaced; V1, Q′, M2, M1 and δ unchanged.

```python
def v2_pk_d(I, c, rng, nb=1000):                                        # v10.5-10; per vendor; native 10-ms arrays (loader native=True)
    S = spans_his_only(I, min_s=1.0, her_off_pad=0.5, faces=True) & spans_listener_quiet(I, q=.95)
    def anchored(pairs):                                                # one anchor per span: its own syllabic peak
        out = []
        for x, y, i, tj in pairs:                                       # her series, his series, interaction id, span time
            r = xcorr(bandpass(x, 2, 8), bandpass(y, 2, 8), lags=range(-50, 51))   # 10-ms steps, +-500 ms
            l = argmax(abs(r)); far = [abs(r[k]) for k in range(-50, 51) if 15 <= abs(k - l) <= 50]
            out.append(dict(i=i, t=tj, l=l, sharp=abs(r[l]) - max(far), peak=abs(r[l])))
        return out
    real = anchored(pairs(I, S, c)); plac = anchored(pairs(I, S, c, his=placebo_same_vendor(I, S, rng, v1=True)))
    fit = lambda A: {i: theil_sen([a['t'] for a in A if a['i'] == i], [a['l'] for a in A if a['i'] == i]) for i in ids(A)}
    stab = lambda A: mean(1.4826 * mad(resid(A, fit(A), i)) <= 2 for i in ids(A))   # drift allowed (m5 (i), O-5)
    bs = lambda A, f: boot_over_interactions(A, f, n=nb, rng=rng)        # 95 % interval
    L1 = (bs(real, mean_sharp).lo > bs(plac, mean_sharp).hi and bs(real, stab).lo > bs(plac, stab).hi
          and mean(a['peak'] for a in real) > .05)
    keep_i = interactions_where_sharp_and_stable(real, plac, fit(real))  # L2 only there, at the fitted lag (m5 (ii))
    L2 = c == 'f0_st' and pitch_identity_at_fit(I, S, keep_i, fit(real), plac_fit=fit(plac), tol_st=.5, n=nb, rng=rng)
    L3 = level_shift_placebo(I, S, c, rng).ci_hi < -.10                  # ER6's suppression gate, lag-free
    diag = dict(sigma_100ms_reanch=er6_sigma_at_peak(I, S, c, real, rng), pos50=er2_position(I, S, c, rng),
                peak_path=fit(real), phase_lock=phase_stats(I, S, c, fit(real)), a1_a4=accommodation(I, c),
                slow=comod_slow(I, S, c, lags=range(3, 31)), her_unlabelled_share=voiced_unlabelled(I, S),
                v2pp=v2_double_prime(I, c, rng, nb))                    # ES3's rule as filed: printed by name where it differs
    return (not (L1 or L2 or L3)), dict(L1=L1, L2=L2, L3=L3, **diag)    # kept?, printed diagnostics (read by nothing)
```

Every threshold is engineering, pre-registered, never chosen by loss. Then, once: `materialise`, R's pre-fit, the readings cache, as v10.4.

### 2.7 Tests: new or changed in v10.5 (v10.4 §2.7 holds otherwise)

| Test | Content | Item | Phase |
|---|---|---|---|
| **`guard.act_reader`** v3, **`guard.source_coverage`** (tangent ∪ value) | §2.5 | v10.5-1 | 0b; gates |
| **`num.hard_registered`, `guard.hard_exercised`** | every zero-derivative op through `num.hard`; every downstream hard site flipped | v10.5-1 | 0b |
| **`num.sg_transparent_jvp`** (extended) | `jvp`, `jacfwd`, `jacrev`, `vmap(jvp)` through a stopped linear map | v10.5-2 | 0a |
| **`guard.gf_nonempty`** | G_f non-empty, C̄₀'s rows in it | v10.5-4 | 0b |
| **`acts.ghost_law_matches_draw`, `acts.eps_max_single`**; `acts.ghost_iid` per k and across k; `acts.ghost_replay_exact` | v10.5-5 | | 0a |
| **`slot.conform.gap_fold`** (amended: draw's past part, twin, tracker, served flag; `run_chunk` too); **`slot.conform.chunk_vs_step`** (≥ 2 gaps) | v10.5-6 | | 0b |
| **`guard.leaf_pure`, `guard.derived_recompute_equal`** | v10.5-7 | | 0b |
| **`acts.draw_batch_equal`**; `allo.two_pass_equal` (owner's) | v10.5-8 | | 0b |
| **`opt.groups_applied`**; **`rp.body_grad_init_nonzero`** | v10.5-9 | | 0b |
| `p0.v2_pk_d` (the stage runs; V2″ printed by name; the kept-column table hashed) | v10.5-10 | | 0a |
| **`slot.conform.view_stack`** (n_v = 2, 3); `names.aliases` (O7-13…O7-18 refused); `nest.tc_er3` (owner's) | v10.5-11 | | 0a / 0b |
| **`rp.ctx_read_free`** (narrowed; value form over later frames) | v10.5-12 | | 0b (map-host group) |
| `iter.gap_margin`; `fair.same_inputs` (gap placement hashed) | v10.5-12 | | 0a |
| **`sets.requires_cells`**; **`vap.fast_path_equal`** | v10.5-13 | | 0a / 0b |
| `nest.er6_tca` (with `acts.ghost_law = v18`) | v10.5-14 | | 0b |
| `mem.reserved` (device level, both cards) | v10.5-15 | | 0a |
| `rows.nr_not_drawn` (ES cells) | v10.5-17 | | 0a |
| `guard.eval_unread` (added hooks) | v10.5-18 | | 0b |
| **`nest.v18_1`** (three parts), `nest.es_on_er` and `nest.et_on_es` (per owner), `nest.departures` | v10.5-16, -19 | | 0a / 0b |

**Nothing trains until phase 0a passes; no gate runs until its own 0b group passes.** These are code tests on synthetic tensors, not experiments.

## 3. Shapes, parameters, cost and memory

- **Parameters:** every v10 setting as v10 (≈ 0.70–1.28 M). **v10.5 adds none:** value coverage, `num.hard`, `SgT`, the ghost tensor, the reference sub-step, the source classes, `proj_R1` (frozen R), `draw_batch` (EN3's head), `GroupSpec`, V2.pk-d, the `tc` form, the replay protocol, the set validator and device-level memory have no parameters. Hosted families as filed: ES2 (owner's; ER1's body and four-head read with the step operator), ES3 ≈ 0.83 M, ES4 E ≈ 2.11 M and I ≈ 1.47 M, ES5 (owner's; ER4's plus the join's body), ES6 J-tc-a ≈ 2.08 M.
- **State:** v10's per setting; per family as filed; the `ActDraw` record (≈ 3·d_act + 4 numbers per stream; + d_act with a twin); the ghost is an input, not state; the replay store's overwrite log is a per-chunk training buffer, not state.
- **Inputs and outputs:** both people's 65 cleaned features and validity per 100-ms window (after the input stage with V2.pk-d), `inp.ghost` [B, L, K_g, d_z] where declared; outputs (μ, σ²) per target person and horizon and, with acts, her typed act.
- **Compute per frame:** v10's (1.9–19 M multiply-adds forward, both seats), unchanged; per-frame families pay ≈ +2 % launches for gap sub-steps, and act families one more act-head pass on gap frames; a twin one more act-head pass (≈ 0.7 M MAC); K ghosts +0.17 M MAC at K = 4 (ES6). **Every hosted family stays inside the 10-Hz live budget on the Mac** (`slot.conform.cost`).
- **Harness cost:** value coverage and `hard_exercised` ≈ 0.1 data-centre-equivalent GPU-h over every act family (arithmetic); V2.pk-d and V2″ 0.1–0.3 CPU; all inside H10's allowance.
- **Memory:** v10.5-15. **Disk:** ≈ 75–110 GB as v10.4.

## 4. Training data and objective (v10 §4 holds)

- **Data:** the Seamless Interaction **train** split: both people's 65 cleaned features and validity per 100-ms window (training/data/README.md and loader.py, for shapes only; no data opened), **after the one offline input stage** (V1, V2.pk-d, Q′), plus declared negative windows from the fp32 readings cache. Lives chained by the iterator; gaps follow the **synthetic gap law (labelled)**, one gap-blind definition per family, run by the reference absence-row sub-step on the frame after the gap; with [P-ES5] in a set, every family's gaps sit ≥ 100 frames before a chunk's end.
- **Objective:** L_total = L_pred (the masked Gaussian NLL of both people's observed features at 2–30 s horizons; her targets from code°, his from code• under `strong`) + the VIB term + each setting's own learned-state terms + each slot's declared `score` terms (v10.4's, plus the hosted ES families' own: ES3's L_VAP and L_read; ES4's L_grow (I and E) and E's L_self on her own command; ES2 and ES5 none beyond L_pred; ES6's EQ6 terms and L_self). **The keep flag, the guards, both coverage runs, the hard-site record, the draw record's bookkeeping, the ghost, κ̂, the dead time, the input stage, every evaluation and every log carry no gradient.**
- **No term rewards, scores or selects his expressions.** Likelihoods of both people's features, changes and voice activity; L_grow is a likelihood ratio of bets that pays equally for predicting that he will not change; L_self fits her own command.
- **Learned, not derived:** every rate, gain, key, lift, law, bet, tag, intake, projection, act head and need port is fitted to this objective; constants are labelled engineering or phase-0a measurements. **No named situation, behaviour or emotion category appears in any line, head, flag, slot, type, test, record or log name.** V2.pk-d's signatures are physical recording signatures (a co-modulation peak's sharpness and drift-allowed stability, pitch identity at one lag, a level gate), not acts.
- **Why this objective gives her state what the Principles ask:** v10 §4 holds (forecasting both people over 2–30 s from a state carried across gaps makes the state hold what of the lived past predicts each person's next minute; reading him through her own body map puts the other in her coordinates, Principle 3; no label enters, Principle 1). v10.5 adds that the ES families (the satiable body of Principles 2 and 6, the joint voice-activity projection, the evidence bank and the timed acts line, replay as the write of Principle 10) train on the same cleaned inputs, the same absence handling, the same draw timing after a gap, the same placebo law and one act-reader contract checked by values as well as derivatives, so what differs between families in any comparison is the operation.
- **Batching:** chunks of 600 frames at B = 64 (or the slot's named condition); state detached between chunks with each slot's `carry`; reset only at a life's birth.

## 5. Recipe, gate, baselines (v10.4 §5 holds)

- **Gate:** 20 % of a full run per supported setting, after its 0b group; alive bands before Rule A; the hosted ES owners' alive conditions printed (ES2 per variable, with the surrogate's reach as a magnitude; ES3 L_read's balanced accuracy at its 0.75 bar; ES4's null-drift probe on dev and train; ES5's `rp.body_grad_share`), their bars the owners'.
- **Baselines:** v10.4's, plus the ES owners': ES2 against its β = 0 twin (its body untrained there), `intake`, `linear`, `untied`, EN4's J-b1; ES3 against M ≡ M₀ and EQ6 at equal state (V-T), and the V-J block where J-vp-tc is in a set; ES4 I against J-tc-inn and J-tc-inn + `free64` at equal state, E against J-tc-a and E-ES1′; ES5 against its age-0 corner, uniform replay, L-φ, L-χ, sham, and (join) the need-free twin, ER4 at equal state and L-bχ; ES6 against EQ6 main and J-ct-a, `tc.draw_as_ghost` beside every result.
- **Every comparison at one input stage (one hash), one gap placement and one `qc.dead_time`.**

## 6. Comparison with existing operations (v10.4 §6 holds; what v10.5 adds)

- **Attention, SSMs (S4, Mamba), linear attention and fast weights (DeltaNet, GDN, Titans, TTT), gated cells (LSTM, GRU), memory networks (NTM, DNC), Kalman fast weights:** v10's comparison holds for the map family; each hosted family carries its owner's comparison and the critics' special cases (ES2 at β = 0 is one-minute causal attention plus a decoder, with the body untrained; ES3 at M ≡ M₀ a VAP head on a gated linear recurrence; ES4 I at λ_G = 0, B = 0 collapses toward J-tc-inn; ES5's age-0 corner a gated delta rule with multiple writes; EQ6 main ⊂ J-tc-inn ⊂ ES4 I).
- **Value coverage** is differential re-execution (a dynamic information-flow check that re-runs a program under a changed secret and compares every output; from memory of the security-testing literature) added beside derivative-based taint: the second sees smooth paths per coordinate, the first sees every path, including through comparisons and selections where derivatives vanish. Neither actor–critic code nor module libraries check this for a policy's own randomised act.
- **The ghost tensor** is common random numbers per regime (several counterfactual draws per frame from one counter-based key; Philox, Salmon et al. 2011, from memory), with each draw in the exact law of the act it stands beside.
- **The reference gap sub-step** is the irregular-time discretisation of continuous-time SSMs (a zero-order hold over the elapsed interval, then the ordinary step), now with the policy's next draw formed after the hold, as an event-driven controller would form it.
- **Nothing in v10.5 can represent anything v10 could not;** it makes the act guard see through hard steps, makes the placebo law exact per regime, and lets every ES family train on one harness.

## 7. Ingredients, and what was left out (v10.4 §7 holds; additions)

**Added ingredients (engineering):**
- **Value-based taint by re-execution** (CCES1 ES1-S1), with a registry of zero-derivative operations and an exercised-site check.
- **Robust line fits for drifting clocks** (Theil–Sen; Theil 1950, Sen 1968, from memory), through ES3 §1.1 and CCES1 ES1-m5.
- **Counter-based random numbers with a law per regime** (ES6 §3.1; CCES1 ES1-m4; CCES2 O-2).
- **The irregular-time hold with the policy draw re-formed** (ES6 §7.1; CCES2 O-1).
- **X-files through their owners:** v10's list (op-round-EA/X1–X3), plus ES2–ES6 as each file cites them (research/keramati-gutkin-2014-homeostatic-rl.md, research/sterling-2012-allostasis.md, research/kumaran-2016-cls-updated.md, research/levinson-torreira-2015-turn-taking-timing.md, research/nolte-2008-phase-slope-index.md, the VAP sources through ES3).

**Left out:**
- any change to a display;
- any value, line, price or column of ET2–ET6 (each is [P-ETn]);
- the ES owners' choices inside their files that their ET successors own: ES2's surrogate form, the share field's layout; ES3's centred clip and the phase-only criterion; ES4's swap form, `bank_ghost`'s value, the tie in E; ES5's W_d initialisation, the per-window need port, the level-not-lack probe; ES6's fresh-draw arm, ε_max's value;
- any κ̂ presented as measured;
- any join of this file's own.

## 8. What could reach Claude

Nothing. No line, head, act, twin, ghost, draw record, reading, keep flag, slot state, score term, bank, projection, tag, store item, body value, share, κ̂, guard result, trace, hard-site record, lineage record, dead time, debleed coefficient, kept-column table, evaluation or checkpoint choice produces text or enters a prompt (`guard.no_prompt`). **No fixed text for Claude is proposed.** Every route to the forecast handle is guarded (B.7).

## A.10 The slot contract v10.5 (v10.4's table holds; changed and new items)

| # | Item | What the slot must give (v10.5 changes in bold) | Test |
|---|---|---|---|
| 2 | Protocol | v10.4's; **`derived_leaves`, `requires_cells`, `inits`, `drain(scope)`; `lr_groups -> GroupSpec`; `SecondBase.forget` (one keyword signature), `mread` (two outputs), `drain`** | `slot.conform.protocol`, `signature` |
| 4 | Time | **the reference absence-row sub-step, with the draw re-formed and the tracker advanced; a cheaper form only if it passes; block scans split at gap frames** | **`slot.conform.gap_fold`** (amended), **`chunk_vs_step`** |
| 5 | Validity and body map | **the stored features after V2.pk-d; one gap placement per set** | `fair.same_inputs` |
| 9 | Routes | **coverage by tangent and value; every hard op through `num.hard`; classes widened; one class per stored leaf; `prior_her_rows`** | **`guard.act_reader` v3, `hard_exercised`, `leaf_pure`** |
| 10 | Memory | **device level; ES rows** | `mem.reserved` |
| 11 | Price | **n_v·B stacking** | `view_stack` |
| 19 | Acts | **ghost [B, L, K_g, d_z], law per regime; `draw_batch`; `proj_R1`** | **`acts.ghost_law_matches_draw`, `draw_batch_equal`** |
| **23** | **Required cells (new)** | **cells a family needs booked beside it in any set** | **`sets.requires_cells`** |
| **24** | **Host certificate (new)** | **for a second base reading a need: `rp.ctx_read_free` (narrowed)** | **`rp.ctx_read_free`** |

---

# §B. Harness v19 (exempt from the count)

v19 is ES1's v18 with every ES-critic objection to the harness repaired, the ES blocks booked, the ES critics' sets re-summed on CCEQ2's one κ footing, table G as the ES column, and bound to code base v10.5. **It decides no operator switch, chooses no training set, ranks no set, and proposes no fixed text for Claude.** The final training set is the operator's (brief.md S0, Q16). Every section of v18 not amended here holds.

## B.0 What v19 changes from v18, in one list

1. **The decision-ready table re-sums the ES critics' sets** (CCES1's Q1–Q3 and its scale rows; CCES2's M1–M3 and its re-summed ER sets; CCES3's set, its five variants and its scale rows), which reduce to **eleven distinct sets and ten scale rows**, on CCEQ2's κ footing per card with CCES2 §3's per-block κ̂, the L-heavy column and the sensitivities beside; **none ranked** (B.1).
2. **The ES blocks booked** (B.2), net of phase 0b, with EQ6 at 15.7 (CCES2 O-6).
3. **Value coverage, `num.hard`, the ghost tensor, the reference sub-step, V2.pk-d** in the run order (B.3).
4. **The act-reader contract v3** in every gate prerequisite with acts; `requires_cells` and `rp.ctx_read_free` where they apply (B.4).
5. **Registries** (B.6, B.7): O10-4…O10-6, O8-4 named, O11-6; ES4's O7-13…O7-18 refused as targets.
6. **B.8's [P-ES4] label split** and every CCES3 label.
7. **B.10's ES column = table G**, completed from the ES files; an ET column pending.
8. **The cut rule's picks recounted with the ES critics**, labelled (B.9).
9. **The kept-column table v19** for V2.pk-d with V2″ beside it (B.12).

## B.1 The decision-ready table: the ES critics' sets (none ranked, none chosen)

**Columns.** *Data-centre*: A100-80G-class GPU-h, central, net of phase 0, on v15's footing (R once, H\*_gate once, the readings cache 0.75 once). *Home days at κ 1.3 / 1.6 / 2.0*: the planning columns. **4090 and 3090**: home hours and days on **CCEQ2's one footing** (EQ1's type priors × each owner's time shares): anchor, EN2 and g3 1.42 / 1.87; cache 1.80 / 2.35; EQ2 memory 1.24 / 1.62; EQ2 acts 1.34 / 1.85; EQ6 1.10 / 1.54; **ES2 1.67 / 2.15 (acts 1.29 / 1.67); ES3 filed 1.16 / 1.68 (chunk-batched 1.52 / 2.18); ES4 I 1.10 / 1.54; ES4 E 1.18 / 1.66; ES5 main 1.30 / 1.67; J-rp-hq 1.30 / 1.68; ES6 1.15 / 1.61** (CCES2 §3). *L-heavy*: CCEQ2 O-4's sensitivity (anchor, EN2, g3 1.11 / 1.30; EQ6 0.97 / 1.17; ES2 1.55 / 1.95; ES2 acts 1.10 / 1.30; ES3 filed 0.95 / 1.23, chunk-batched unchanged (no launch share); ES4 I 0.97 / 1.17; ES4 E 1.02 / 1.25; ES5 and the join 1.14 / 1.34; ES6 1.00 / 1.22; cache unchanged). **None of these κ̂ is measured; phase 0a's profile replaces every home column.** Arithmetic in /tmp/claude-0/ET1/sets.py (private, not evidence; it reproduces CCES1's Q1–Q3, CCES2's M1–M3 and CCES3's rows).

**Blocks** (net): anchor 146.9; EN2 lean 20.75; g3 3.9; cache 0.75; EQ6 lean 15.7; EQ2 memory 25.45 and acts 8.5; **ES2 lean 13.7; ES2 acts adder 4.5; ES3 9.67 with EQ6 on the filed footing (6.24 chunk-batched); ES4 I adder 13.0; ES4 E adder 14.85; ES5 main 33.1; J-rp-hq 38.4; ES6 J-tc-a adder 10.86.** Base (CCES1, CCES2) = anchor + EN2 + EQ6 + cache = 184.10; CCES3's base adds g3 = 188.00.

**Label, printed above this table and wherever it is quoted (CCEQ3 item 6, kept):** "**The cut order applies only inside a set the operator has chosen, on an overrun the operator has accepted. It never selects, ranks or proposes a set. The order of rows below follows the critics' files, not any preference.**"

| Set (not a ranking) | Critic who named it | Blocks | Data-centre | Home days at κ 1.3 / 1.6 / 2.0 | **4090: h; days** | **3090: h; days** | L-heavy days 4090 / 3090 |
|---|---|---|---|---|---|---|---|
| **X1** | CCES1 Q1 | base + ES2 + ES2 acts + ES4 I | **215.30** | 11.66 / 14.35 / 17.94 | 300; **12.5** | 396; **16.5** | 10.1 / 11.9 |
| **X2** | CCES1 Q2 = CCES2 M2 | base + ES2 + ES3 (filed) | **207.47** | 11.24 / 13.83 / 17.29 | 291; **12.1** | 385; **16.0** | 9.7 / 11.5 |
| **X3** | CCES1 Q3 | base + J-rp-hq | **222.50** | 12.05 / 14.83 / 18.54 | 307; **12.8** | 404; **16.8** | 10.3 / 12.1 |
| **X4** | CCES2 M1 | base + ES3 (filed) | **193.77** | 10.50 / 12.92 / 16.15 | 268; **11.2** | 356; **14.8** | 8.8 / 10.4 |
| **X5** | CCES2 M3 | base + ES2 + ES2 acts + ES3 (filed) | **211.97** | 11.48 / 14.13 / 17.66 | 297; **12.4** | 393; **16.4** | 9.9 / 11.8 |
| **X6** | CCES3 | base + g3 + ES2 | **201.70** | 10.93 / 13.45 / 16.81 | 285; **11.9** | 376; **15.7** | 9.5 / 11.2 |
| **X7** | CCES3 variant | X6 + ES2 acts | **206.20** | 11.17 / 13.75 / 17.18 | 291; **12.1** | 384; **16.0** | 9.7 / 11.5 |
| **X8** | CCES3 variant | X6 + ES5 main | **234.80** | 12.72 / 15.65 / 19.57 | 328; **13.7** | 431; **18.0** | 11.1 / 13.1 |
| **X9** | CCES3 variant | X7 + ES5 main | **239.30** | 12.96 / 15.95 / 19.94 | 334; **13.9** | 439; **18.3** | 11.3 / 13.3 |
| **X10** | CCES3 variant | base + g3 + J-rp-hq | **226.40** | 12.26 / 15.09 / 18.87 | 312; **13.0** | 411; **17.1** | 10.4 / 12.3 |
| **X11** | CCES3 variant | X7 + ES6 J-tc-a | **217.06** | 11.76 / 14.47 / 18.09 | 303; **12.6** | 401; **16.7** | 10.2 / 12.0 |
| *for scale* t1 | CCES3 | base + g3 | 188.00 | 10.18 / 12.53 / 15.67 | 262; 10.9 | 347; 14.4 | 8.6 / 10.1 |
| *for scale* t2 | CCES1 | X2 with ES3 chunk-batched | 204.04 | 11.05 / 13.60 / 17.00 | 289; 12.0 | 383; 15.9 | 9.7 / 11.6 |
| *for scale* t3 | CCES2 | X4 with ES3 chunk-batched | 190.34 | 10.31 / 12.69 / 15.86 | 266; 11.1 | 353; 14.7 | 8.8 / 10.5 |
| *for scale* t4 | CCES1; CCES2 | base + ES4 E | 198.95 | 10.78 / 13.26 / 16.58 | 274; 11.4 | 364; 15.2 | 9.1 / 10.7 |
| *for scale* t5 | CCES1; CCES2 | base + ES6 | 194.96 | 10.56 / 13.00 / 16.25 | 269; 11.2 | 357; 14.9 | 8.9 / 10.5 |
| *for scale* t6 | CCES2 | anchor + EN2 + J-rp-hq | 206.05 | 11.16 / 13.74 / 17.17 | 288; 12.0 | 378; 15.8 | 9.6 / 11.2 |
| *for scale* t7 | CCES3 | base + g3 + ES4 E | 202.85 | 10.99 / 13.52 / 16.90 | 280; 11.7 | 371; 15.5 | 9.3 / 10.9 |
| *for scale* t8 | CCES3 | base + g3 + ES4 I | 201.00 | 10.89 / 13.40 / 16.75 | 277; 11.5 | 367; 15.3 | 9.2 / 10.8 |
| *for scale* t9 | CCES3 | base + g3 + ES6 | 198.86 | 10.77 / 13.26 / 16.57 | 275; 11.4 | 364; 15.2 | 9.1 / 10.7 |
| *for scale* t10 | CCES3 | base + g3 + ES3 (filed) | 197.67 | 10.71 / 13.18 / 16.47 | 273; 11.4 | 363; 15.1 | 9.0 / 10.6 |

**Sensitivities (beside, not in the sums; CCES2 §4):** ES2's λ_b re-run +0.98 (X1, X2, X5–X9, X11); ES4's 𝓜̄ re-run ≈ +0.97 if its rule fires (X1); ES6's `ghost_k = 4` gate cell +0.88 only if its rule needs one (X11); the V2.pk-d native-array pass (CPU, 0.1–0.3). The reference sub-step: ≈ +2 % on per-frame blocks, inside each owner's run factor. **CCES2's re-summed ER sets** (W1′–W11′, 190.34–239.30) are the same blocks re-grouped: W1′ = base + ES4 I (197.10); W3 = base + EQ2 memory and acts (218.05); W2′ = W1′ + EQ2 memory and acts (231.05); the others coincide with X2, X4, X6–X9 or the scale rows; they are printed in CCES2 §4 and not repeated here.

**What v19 adds to any set:** nothing booked beyond these blocks. The input stage with V2.pk-d (CPU), `qc.dead_time`, value and tangent coverage, the hard-site check and v10.5's tests sit inside H10's allowance. **[P-ETn] blocks are not in any set until filed**; a set holding an ES block is priced at the ES filing and shows "[P-ETn] pending" for the ET file that deepens it.

**What each set trains, gates and draws** (facts from the files; none chosen):

| Set | Trained to full runs | Gated only / booked cells | Rows drawn beyond the shared ones | Not in the first wave |
|---|---|---|---|---|
| X1 | map family, EN2, EQ6, ES2, J-allo-a, ES4 I | ES2's arms; ES4 I's arms (`null_view`, split cells, `types_given_change`) | ES2's n.r. cells not drawn; **ϑ_N drawn with an argument (proxy on Seamless)**; ES4 I's bank n.s. against `omission.stings` (printed) | replay; turn-taking projection; **J-allo-a configurable only after [P-ET2] files the share field** |
| X2 | map family, EN2, EQ6, ES2, ES3 | ES2's and ES3's arms; V-T | ES3's "moves" and his-part drain n.r.; ϑ_N site with **no effect** (no acts; label) | acts; replay |
| X3 | map family, EN2, EQ6, J-rp-hq | the five equal-state cells, the need-free twin, ER4 at equal state, **L-bχ (`requires_cells`)** | the joint (absence flow, `gap_replay`) draw; `floor_reach` ½ / ½ where a floor is drawn; the iterator margin for every family | acts; ϑ_N; turn-taking projection |
| X4 | map family, EN2, EQ6, ES3 | ES3's arms; V-T | as X2 for ES3 | acts; body; replay |
| X5 | X2 + J-allo-a | + J-allo-a's gate | ϑ_N with an argument | replay; as X1 for J-allo-a |
| X6 | map family, EN2, EQ6, g3, ES2 | g3; ES2's arms | ϑ_N site with no effect | acts; replay |
| X7 | X6 + J-allo-a | + J-allo-a's gate | ϑ_N with an argument | replay; as X1 for J-allo-a |
| X8, X9 | X6 / X7 + ES5 main | + replay's lesion cells | as X3 (main: no L-bχ) | X9 as X7 for J-allo-a |
| X10 | map family, EN2, EQ6, g3, J-rp-hq | as X3 | as X3 | acts; ϑ_N |
| X11 | X7 + ES6 J-tc-a | + J-tc-a's gate; `tc.draw_as_ghost` printed | ϑ_N with an argument; EQ6's `nonarrival` and J-tc-a's mark | replay |

**Reading the tables (facts, no ranking).**
- **Eleven distinct sets cover every ES critic's proposal**; CCES1's Q2 and CCES2's M2 are the same set. At κ 1.6 they take **12.92–15.95 days**; on the one footing **11.2–13.9 days on a 4090 and 14.8–18.3 on a 3090**; under the L-heavy sensitivity 8.8–11.3 and 10.4–13.3. The anchor dominates every sum.
- **Five sets hold an act head** (X1, X5, X7, X9, X11), each through J-allo-a, configurable only after [P-ET2]; X11 also holds J-tc-a. ϑ_N has an argument only in those five. Replay is in X3 and X8–X10; the need-conditioned join in X3 and X10.
- **Each ES block adds 0.4–1.0 day on a 4090 except replay** (main 1.8, join 2.1 days) (CCES2 §4).

## B.2 Blocks on the ES files (data-centre, central (low–high); net of phase 0b)

| Block | v18 (ER) | **v19 (ES)** | κ̂ one footing 4090 / 3090 | L-heavy 4090 / 3090 | Home h 4090 / 3090 | Source |
|---|---|---|---|---|---|---|
| H10 harness items | as v18 | unchanged; **plus V2.pk-d and V2″ (CPU, 0.1–0.3), value coverage (≈ 0.1) and v10.5's tests** inside its allowance | map | — | — | v10.5 |
| **ES2 lean** (body, chunk-batched) | ER1 12.7 | **13.7** (10.6–19.1 gross; 14.2 gross) | 1.67 / 2.15 | 1.55 / 1.95 | 22.9 / 29.5 | ES2 §11; CCES2 |
| ES2 acts adder (J-allo-a, per-frame loop) | 4.2 | **4.5** (3.2–6.4); two-pass variant timed in 0a; **needs [P-ET2]'s share field** | 1.29 / 1.67 | 1.10 / 1.30 | 5.8 / 7.5 | ES2 §11 |
| **ES3** (J-vp) | ER2 8.90 with EQ6 | **9.67 with EQ6, filed footing** (11.03 alone); **6.24 chunk-batched** (7.60 alone), booked only after `perf.block_profile` times the fast path | 1.16 / 1.68; 1.52 / 2.18 | 0.95 / 1.23 | 11.2 / 16.2; 9.5 / 13.6 | ES3 §7; CCES2 |
| J-vp-tc's V-J block | — | **2.12** (three gate cells); a main run 3.53 only under the complementarity rule | as EQ6 | — | — | ES3 §8 |
| **ES4 I adder** (with EQ6) | ER3 10.4 | **13.0** (10–17) | 1.10 / 1.54 | 0.97 / 1.17 | 14.3 / 20.0 | ES4 §9.4 |
| **ES4 E adder** (J-tc-a-e, with EQ6) | — | **14.85** (10.5–19.5); 13.9 beside J-tc-a; one-seed 10.0 | 1.18 / 1.66 (owner 1.15 / 1.61) | ≈ 1.02 / 1.25 | 17.5 / 24.7 | ES4; CCES2 |
| **ES5 main** | ER4 31.9 | **33.1** (21.9–49.4) | 1.30 / 1.67 | 1.14 / 1.34 | 43.0 / 55.3 | ES5 §9.7 |
| **J-rp-hq** | — | **38.4** (26.2–55.6) | 1.30 / 1.68 | ≈ 1.14 / 1.34 | 49.9 / 64.5 | ES5 §9.7 |
| **ES6 J-tc-a adder** (with EQ6) | 10.3 | **10.86**; one-seed 6.46 | 1.15 / 1.61 | 1.00 / 1.22 | 12.5 / 17.5 | ES6 §11 |
| EQ5 gates | 10.4 | 10.4; +0.6–1.5 home h on a 3090 (fp64 Cholesky) | 1.25 / 1.65 | 1.11 / 1.36 | 13.0 / 17.2 | ES6 §8 |
| EQ6 lean | 15.7 | 15.7 | 1.10 / 1.54 | 0.97 / 1.17 | 17.3 / 24.2 | — |
| [P-ET2] … [P-ET6] | — | owners' when filed | owners' | owners' | — | — |

**Sensitivities beside the blocks:** ES2 +0.98 (λ_b rule); ES4 +0.97 (𝓜̄ rule); ES6 +0.88 (`ghost_k` gate cell); ES3 ≈ 15 % home-hour spread between its two footings.

## B.3 Run order (v18 B.3 holds; changes)

1. **Phase 0a:** the input stage with **V2.pk-d** on native arrays (V2″ computed and printed; Σ_c re-anchored); outputs frozen with R's hash; then `materialise`, R's pre-fit, the readings cache. **`nest.v18_1` (1)**, `nest.v17_1` (1), `num.sg_transparent_jvp` (extended), `acts.ghost_law_matches_draw`, `acts.eps_max_single`, `acts.ghost_*`, `names.aliases`, `rows.nr_not_drawn`, `sets.requires_cells`, `iter.gap_margin`, `mem.reserved` at device level on both cards; `perf.*` as v18, plus the two-pass, fast-path and n_v·B variants (timing-chosen).
2. **Phase 0b, field by field:** each slot's conformance group with v10.5's tests; **`guard.act_reader` v3 (tangent and value coverage, `hard_exercised`, `leaf_pure`, `derived_recompute_equal`, `gf_nonempty`) in every group with a declared act form**; `num.hard_registered` in every group; `slot.conform.gap_fold` on `step` and `run_chunk` against the reference sub-step; `chunk_vs_step`; `nest.v18_1` (2); **`rp.ctx_read_free` in the map-host group before any second base that reads a need**; `rp.body_grad_init_nonzero`; `opt.groups_applied`; `acts.draw_batch_equal` where a two-pass form is declared.
3. **Gates:** v18's rules; `guard.act_reader` reruns on every gate checkpoint of a family with a declared form; `mem.reserved` before every acts gate; the re-run rules (λ_b, 𝓜̄) fire only on their measured quantities.
4. **Freeze 2, per slot:** as v18.
5. **Second wave:** v18's order; **J-allo-a not before [P-ET2] files the share field and its declaration passes v3**; EQ5 with acts not without T3; **no ET family before its owner files and its 0b group passes**; an ES row superseded only under v10.5-16's rule.

## B.4 Gate prerequisites per field (v18 B.4 holds; additions)

- **Every slot:** v10.5's conformance group; `gap_fold` at the reference; `num.hard_registered`.
- **O7 J-tc-a ([P-ES6]):** `guard.act_reader` (a) v3 with C̄₀'s rows; `guard.tca_one_way`; `acts.ghost_law_matches_draw`; `tc.draw_ghost_null`; the `ghost_k` rule's two measurements; `nest.er6_tca`; `tc.draw_as_ghost` printed.
- **O8 ([P-ES2]):** ES2's §10 group (`allo.satiation_exact`, `allo.incentive_bounds`, `allo.surrogate_forward_equal`, `allo.surrogate_reach` as a magnitude, `allo.gap_substep`, `allo.records_lived`, `guard.allo_no_drive_grad_to_act`, `nest.allo_er1`, …); `opt.groups_applied`; with acts: `guard.leaf_pure` on the share field, `allo.theta_site_only` under v3, `acts.twin_same_draw`, `acts.twin_unrendered`, `acts.draw_batch_equal`, `allo.two_pass_equal`.
- **O9 ([P-ES3]):** ES3's `vap` group; `gap_fold` on `run_chunk`; `chunk_vs_step`; `vap.fast_path_equal` if the variant is taken; exact σ_max; `sets.requires_cells` where J-vp-tc is in a set.
- **O10 ([P-ES4]):** ES4's group; `view_stack` (n_v = 2, 3); `guard.er3_grow_no_act`; `es4.read_bank_his_only`; `guard.tcae_one_way` and `guard.act_reader` (a) v3 for E with the bank leaves in `source`; the training-stream probe; `es4.read_sat`.
- **O11 ([P-ES5]):** ES5's `rp.*` group; **`rp.ctx_read_free` (narrowed)**; `rp.recompute_equal`; `rp.z_ring_causal`; `rp.chi_flag_inputs_blind` through `keep.inputs_hook`; `iter.gap_margin`; join: `rp.write_need_blind`, `rp.satiated_read_twin`, **`rp.body_grad_init_nonzero`**, L-bχ booked.
- **[P-ETn]:** the owner's list plus v10.5's group, before any gate.

## B.5 `own.time` (v18 B.5 holds; the stance column with the ES slots)

| Slot | Absence-flow stance (placement fact; settable live; no default) | Placement facts printed beside |
|---|---|---|
| EQ and ER slots | as v18 | **every act family's next draw after a gap is formed after its absence step (v10.5-6)**; [P-ER1] at `fold_gaps = off` only |
| [P-ES2] | **both** (the body relaxes toward the gap's balance under "moves", held under "only fades") | "after an absence her recall still holds the last minute before it, whatever the absence flow; only the body moves or fades"; stopped with "moves" equals "only fades" for the body; what an absence does to load is learned on synthetic gaps only |
| [P-ES3] | **only fades**; "moves" n.r. on this slot, not drawn | h and M decay by the clocked rate; no outcome paired across a gap; both rates learned on synthetic gaps only |
| [P-ES4] | **only fades** (the table toward C̄₀, the bank toward log ω, a fresh start) | "an absence of any length costs one step of a life in the bank's run-length bound" (ES4's lived-hour label) |
| [P-ES5] | **both, via `gap_replay` (joint draw)**; the join's body follows the same draw | "moves" on this slot means replay over the absence within the budget; (moves, 0) and (only fades, > 0) n.r., not drawn |
| [P-ES6] | **only fades** | EQ6's; no draw on gap frames |
| `gap_replay` sub-row | "[P-ES5] implements it, tied to the absence flow on that slot (two cells n.r.); drawn only on that slot"; no default | — |
| [P-ETn] | owners' | — |

## B.6 Rule A v19 (v18 B.6 holds; changes)

- **Engineering, never Rule A:** v18's list plus v10.5's additions (V2.pk-d and its thresholds; the ghost slot map and law; `acts.eps_max`; `tc.bank_ghost`; `tc.c0_tie`; `ghost_k` and its rule; `rate_view`; `GroupSpec`; the λ_b and 𝓜̄ rules; `inits`; exact σ_max; ρ_M; the 0.75 bar; value coverage's constants; the iterator margin; EQ5's fallback order; the ES owners' engineering lists: ES2's r_lo, r_b, ξ_max, β_s, alive thresholds, segment sizes, the two-pass choice; ES3's H, bins, λ_r; ES4's ω_max, 𝓜̄, the bet cap, J, ½ weights, `null_view`; ES5's N, R, γ_u, u₀, the α init, β, the multipliers, the probe size, the drift threshold).
- **Reported arms (split, never pooled):** v18's plus ES2's `incentive` ∈ {`full_step`, `intake`, `linear`, `untied`}; ES3's `vap.write_at`, `head`, `vap.skip_dead`, d_c; ES4's `null_view` and `bank_outcome = types_given_change` (offered, not chosen; never reported against `omission.stings`); `acts.train_draw` if [P-ET6] files it (labelled for what it teaches his law).
- **Never in Rule A:** v18's list plus every evaluation of v10.5-18; **L-bχ** (a lesion cell booked beside the join, never adopted; a loss-chosen removal or retention of the body in the selection would be a loss-chosen answer at an operator switch's place); **`tc.c0_tie`** (O6-5); **`ghost_k`** (its rule reads time and a synthetic null only; held-out L_pred includes his targets, which h forms from 𝓗); the V2.pk-d and V2″ diagnostics; `allo.his_share`; `vap.clip_share`; the hard-site flip shares.

## B.7 Route registry (v18 B.7 holds; added and changed)

Each route carries "encodes no act path; broader than off; not the record's direct-effect form", unless stated, and its guard.

| Route | What it is | Guard | Status |
|---|---|---|---|
| O7-9 … O7-12 | as v18 (draw-minus-ghost contrast; his realised response; tainted lineage; the ghost rows, **now in the regime's law**) | `guard.act_reader` (a) v3, `guard.tca_one_way`, `acts.ghost_law_matches_draw` | registered ([P-ES6]) |
| **O7-13 … O7-18** | **not targets**: ES4's filed names, aliased to O10-1…O10-6 | `names.aliases` raises | refused as targets |
| O8-1 … O8-3 | as v18 ([P-ES2]) | ES2's guards; `allo.records_lived`; the drive-gradient fence | registered |
| **O8-4** (named) | **her need-free twin and the ϑ_N share written into her own ring field: her draw into her own memory (`own_cf`), never rendered as the twin, never paired with his outcome; read only by her own read and the twin draw; never by a row, a loss or a default** | `guard.leaf_pure`; `allo.theta_site_only`; `acts.twin_unrendered` | registered; live with acts only after [P-ET2] |
| O9-1 … O9-6 | ES3's VP1–VP6 (VP5 to the operator as context at most; VP6 the phase-0a measures, read by nothing) | ES3's guards | registered ([P-ES3]) |
| O10-1 … O10-3 | TC9–TC11 (ER3's bank, bets, null view), in [P-ES4] I | `guard.er3_grow_no_act` | registered |
| **O10-4** | **the bank on the draw-minus-ghost trace** (E): live, evidence in nats that her randomised act predicts his next change beyond his own record (intention to treat); read only by her forecast of him; may be shown to the operator beside `seek.forecast` as context, **with the G-5 label: "a bank read when it looks large is not evidence under Proposition G; only values at times fixed in advance carry its meaning"**; never to Claude, an act head, a row, a loss other than the decoder's, or a default | `guard.act_reader` (a) v3 with bank leaves in `source`; `guard.tcae_one_way`; `es4.read_bank_his_only` | registered |
| **O10-5** | his own view h^{χ•} and his own-view law (E, I): her forecast of him from his own record only; read by the bank, his mark's timing and the table's rate; the difference between his read law and his own-view law is a predictive proxy of her effect on him, read by nothing | ES4's guards | registered |
| **O10-6** | the ghost bank (evaluation, read by nothing; logged) | `guard.eval_unread` | registered |
| O11-1 … O11-5 | ES5's RP1–RP5 (RP1 a constructed item, guarded by `rp.items_lived`; RP5 his realised response, data) | ES5's guards | registered ([P-ES5]) |
| **O11-6** | RP6: the need-keyed read at a counterfactual d̂ (evaluation only, read by nothing) | `guard.rp_eval_unread`; `guard.rp_need_no_act` | registered |
| [P-ET2] … [P-ET6] | owners' (a newest-pair swap form's bank, if filed; a need port per read window, if filed) | the owners' and the join fences | reserved |

**Label beside O10-4, O10-1 and S5:** "the bank is the engine's own estimate of whether his changes follow hers, close to what S5 measures on the human; S5 is judged by the accepted instrument, never by this estimate."

## B.8 Fidelity table (v18 B.8 holds; rows changed or added)

| Row | v19 entry |
|---|---|
| acts on slots | "an act head reads only an `ActReadable` whose family passed v10.5's contract v3 (tangent and value coverage through every registered hard site; one class per stored leaf) and its certificate, on a checkpoint whose lineage allows the form"; **"coverage is exercised on synthetic lives through every registered hard site; it is not a proof for unvisited states"**; "certificate (b) is weaker than (a)" (v18) |
| act timing | v18's, plus **"after an absence her next draw is formed from her state after the absence"** |
| ghost | **"never-rendered draws from a counter-keyed generator, in the draw's own law per regime (clipped in training, truncated live); an exact placebo live, and in training only where the head is calibrated in law"** |
| gaps | "each family's own absence row runs on the frame after a gap, act families' draws and keep tracker included; no real frame is dropped" |
| input stage | v18's labels with V2.pk-d: **"a voice column is removed only where co-modulation with the partner's same column is sharp and stable about a fitted line at each stretch's own peak, or his pitch appears in her silent channel at the interaction's fitted lag, or a suppression gate shows, each beyond a placebo pairing"**; "a removed column may still have carried some genuine vocal accommodation, which is then not seen on that vendor"; "removal is whole-column for both seats, so her own column is no longer a target there"; **"the two rules differ in how they read a leak (V2.pk-d: peak minus side lobes and drift-allowed stability; V2″: stability and phase-locking); a column kept by one and removed by the other is printed by name"** |
| **[P-ES4] (split; CCES3 ruling 9)** | **Setting I, and Setting E on Seamless: "predictive, not causal; validity relative to his own-view law". Setting E live: "interventional evidence about her randomised draw only, at fixed times, needing no calibration; never about her act as a whole, never about him beyond this engine; read only by her forecast of him".** v18's [P-ER3] label is not inherited by E. Proposition G's six-row scope printed beside every E result; the G-5 label wherever O10-4 is shown |
| [P-ES2] | **"a share is not a name; a variable fed mainly through his half is not thereby the social need of Principle 6: it may be her mirroring, a load-linked quantity, or a channel both people share; no variable is reported as any need"** (beside every `allo.his_share` table); **"her own body keeps whatever his frames filled in it; a his-only drain removes his frames from her recall and resets her model of his body, not what living with him did to hers"** (beside `drain_scope`, form (ii)); **"at ϑ_N below 1, both what she recalls of a moment she produced and how much her need draws her back to it exclude the part her need put into the act"**; "without the acts adder the site exists but has no effect"; λ_b's label |
| [P-ES3] | as filed, the clip is centred at 0: **"when the ball binds at pull on, her memory is shrunk toward the population head's projection without the population tilt"** (CCES3's 0-token label for the filed form; the centred clip is [P-ET5]'s); "the ball projection bounds the tilt's size and is not an erasing setting"; per-vendor L_VAP never pooled across a removal |
| [P-ES5] | "erase in the map; earlier moments retained in the store may be rewritten by replay"; **join: "need tilts the read key in a learned direction; nothing ties that direction to what fills her; ER1's drive-reduction valuation is not used"**; **"the host context runs at ×0.1 from the anchor checkpoint; its anchor-relative results are against that host, not the anchor's own run"**; the S6 lesion's scope (sessions and synthetic lives, not months); γ_u and N not levels of the floor, `mourn.drains` or `ache.ages`; L-bχ printed beside every join result |
| [P-ES6] | **"under the tie, at pull on her draw-against-ghost contrast relaxes toward none, not toward the population's; the population's her → him contingency is held in both rows equally, so her forecast of him at birth keeps it"**; **"the synthetic null is an acceptance test of the numerics, not evidence about any behaviour"**; "at keep or ς levels above off, and at pull on, the draw and ghost rows also differ by her draw's effect on her own later weights; printed, not removed" |
| replay margin | "the gap placement differs between sets with and without replay; a family's results are comparable only within one placement" |

## B.9 Cut rule (v18 B.9 holds; the ES critics' picks counted; labelled)

**Label, printed above the counts and wherever the cut order appears:** "**The cut order applies only inside a set the operator has chosen, on an overrun the operator has accepted. It never selects, ranks or proposes a set. The pick counts below are an illustration of the rule, not inputs to any choice.**"

Picks across CCES1–CCES3 (a critic counts once per block if any of its proposals holds it; a printed variant or scale row counts as an alternative, not a pick; CCES1's Q1–Q3 and CCES2's M1–M3 are proposals; CCES3's proposal is base + g3 + ES2):

| Block | Picks |
|---|---|
| anchor; EN2 lean; EQ6 lean; cache | 3 each |
| ES2 lean | 3 (CCES1 Q1/Q2; CCES2 M2/M3; CCES3) |
| ES2 acts adder | 2 (CCES1 Q1; CCES2 M3) |
| ES3 | 2 (CCES1 Q2; CCES2 M1–M3) |
| ES4 I | 1 (CCES1 Q1) |
| J-rp-hq | 1 (CCES1 Q3) |
| g3 | 1 (CCES3) |
| ES5 main; ES4 E; ES6 J-tc-a; EQ2; EQ3; EQ5 | 0 (variants and scale rows only) |

Under this count, inside a chosen set on an accepted overrun, the order would be: zero-pick blocks; one-pick blocks; the two-pick blocks (the act adder before the body it needs); ES2 lean; then EQ6, EN2; the anchor never. A block is never cut before it is in a set. **[P-ETn] blocks enter the count only when filed.**

## B.10 Configuration table v19 (one row per switch; nothing decided)

**Columns:** switch; the v19 entry; **the EQ and ER slots: v18's entries hold** (one column, with v19's changes); **one column per ES slot, filled from table G (CCES3 §3.6) with its labels, completed from the ES files where table G has no row (marked [file])**; one column for the ET slots (pending). **No row has a default, and no row is labelled "chosen".** (n.r. = not representable; n.s. = not separable; every n.r./n.s. cell is not drawn on its slot and is printed, v10.4-12 and v10.5-17.)

| Switch | v19 entry | EQ, ER slots (v18 holds) | [P-ES2] `allo` full step; J-allo-a | [P-ES3] `vap` | [P-ES4] E / I (`tc`, bank on) | [P-ES5] replay; J-rp-hq | [P-ES6] J-tc-a frozen | [P-ETn] |
|---|---|---|---|---|---|---|---|---|
| **No-place list** | v18's list; `rows.no_place` reruns on every filed slot | as v18 | no place; `bond.any` context; **`allo.his_share`: "a share is not a name"** | no place | no place; nothing releases (`detach`) | no place | no place; no row reads draw or ghost rows | pending |
| **`ache.ages`** | "no place in every host and slot, **except a placement fact in the replay join**" | as v18 | no place (the drive reads present and anticipated state; records carry no age) | no place (no deficit) | no place | main: no place. **Join: "placement fact: in the join, how long her body has stayed at a level (not its lack, which reads θ) changes which moments are replayed and so her map; this is where such a structure would be learned; it is not a row, and no level of `ache.ages` is set; L-bχ (the body zeroed in the selection, kept in the write key) removes it"; L-bχ booked, never Rule A** | no place | pending |
| **Erasing or overlaying; `cause_birth`, `write_depth`** | v18's | as v18 | erase (FIFO; relaxation); overlay n.r. | erase only; **the ball is not erasing**; centred clip offered ([P-ET5]) | erase only, by decay | **"erase in the map; earlier moments retained in the store may be rewritten by replay"**; strict erase n.r.; `cause_birth`, `write_depth` n.r. | erase only | pending |
| **The joint (pull, floor) row** | v18's; "a life is born at its population or birth point whatever the pull; the pull is relaxation only; 'pull off' is not 'no prior'" | as v18 | do not reach; all cells the same state (n.s.; not drawn) | every cell definable; **filed clip: the B.8 label (shrinks toward the head's projection without the population tilt when it binds at pull on)** | table all cells; **G at every cell with `rate_view = his`; at `her`, pull off only**; the bank has no population point ("evidence is never inherited") | **`floor_reach` placement fact** (v18's wording); (off, > 0) n.s. (not drawn); the body not reached | every cell; birth at C̄₀; **the tie: a parametrisation, not a level (B.8 label)** | pending |
| **`seek.forecast`**; L27's handle note | v18's sentence; **every act route admitted only by the contract v3 (tangent and value coverage), which is a guard, not a level; no certificate, trace, coverage or hard-site record decides it** | as v18 | O8-1 to O8-4; the drive-gradient fence; acts only after [P-ET2]'s share field | O9-1 to O9-6; no act path; direct effect not computed | **O10-1 to O10-6, O7-12; E live: "interventional evidence about her draw only, at fixed times"; I and Seamless: "predictive, not causal"; the G-5 label; "on" n.r.; the record's "off" held in no state** | RP1 to RP6 (O11-); no act path | O7-9 to O7-12; "an estimate of when her draw moves him is part of her state, read only by her forecast of him and her law of his timing (h) … no act is chosen by it" (v18); **no arm selected by a metric formed with 𝓗** | pending |
| **`own.time`** | v18's rows; stance column B.5 | as v18 | body both; ring held (label) | only fades; "moves" n.r. | only fades | both, via `gap_replay` (joint draw); the join's body follows it | only fades | pending |
| **`gap_replay` sub-row** | "[P-ES5] implements it, tied to the absence flow on that slot (two cells n.r.); drawn only on that slot" | no family implements it | — | — | — | joint draw (B.5) | — | pending |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | "a drain's destination never depends on the pull row" | as v18 | full: ring records dead, body not drained; **his-only: (i) n.r. (not drawn) or (ii) `his_half_mask`, both offered, none chosen; label "her own body keeps whatever his frames filled"** | M → M₀; his part n.r. (the tilt is joint) | C → C₀ (draw and ghost rows included), 𝓜 → 0; both scopes drain the bank | M → M₀, store emptied; his rows masked; **join body: (a) n.r. or (b) a his-half mask on its intake, none chosen** | C → C̄₀ with draw and ghost rows; **under the tie a drain zeroes the contrast** | pending |
| **`omission.stings`** | v18's; results of different families' rows never pooled | as v18 | n.r. | written by construction (n.s.); hers outside | **E: his mark timed by his own-view law, never pooled with J-tc-a's mark**; I: EQ6's drawn row; the bank pays on his no-change at every level (n.s.); `types_given_change` offered, not chosen | n.s. (a residual on replay) | his mark only, timed by S^χ• | pending |
| **`attn.feeds`** | v18's label | as v18 | no place; **site described (a his-half mask on MLP_k's input), not written** | no place | no place | no place; **join: a mask on the partner's half of the body's intake would be its place, not written** [file] | no place | pending |
| **K4, readings, K4b; K9/Q36; `send_snippets`; habit exponents** | shares (0.4, 0.2, 0.4); word clause at 1; (iii) two forms; **K4 acts on the kept columns after V2.pk-d**; per-vendor label | as v18 | met; `k4mask` before R; m from `k4_write` on both seats [file] | met; word clause only via his speech target, factor 1 [file] | met; ν carries his whole-seat `k4_write` [file] | met on every replay; join body reads masks at `k4_write` [file] | met; per vendor | pending |
| **The singular evening; `keep_singular`; keep criterion** | the owners' G5 lines verbatim | as v18 | `reader_only`; levels n.s.; `keep_singular` n.r.; G5 line | ς in the write; `dilute` separability logged; `keep_singular` n.r. | table only; **G only at keep and ς off; residual printed** | π_j: n-fold propensity and retention, never permanence; `rp.keep_reach` logged | **the scope label (keep off, ς off, pull off); "at keep or ς levels above off, and at pull on, the draw and ghost rows also differ by her draw's effect on her own later weights; printed, not removed"** | pending |
| **The permanence floor** | v18's | as v18 | does not reach (labelled) | r_min clamps M's rate; the ball is not a floor [file] | r_min clamps the table's rate and ã; any ã ≤ 1 keeps P1′ and G [file] | r_min in M̄; `floor_reach` (above) | as EQ6 | pending |
| **ϑ_N** | site as v15 | no site on any EQ slot; [P-ER1] as v18 | **site live with the acts adder (twin draw); no level; "reaches what she recalls and how much need draws her back"; "no effect" without acts; configurable with acts only after [P-ET2]'s share field** | no site | no site | **no site in either setting (warning: its setting has no effect here)** | no site | pending |
| **Principle 3 (decided; recorded decision point)** | `strong` live with D19 in EN2's form; `complete` booked beside, labelled broader, unranked; inputs cleaned once offline by V2.pk-d | as v18 | `strong` live; `guard.allo_p3`; seat symmetry priced apart | `strong`; **"[P-ES3]'s inputs include `vad_live` and `energy_db`; a removed column also leaves L_harness's voice target on that vendor; its L_VAP target (`speech`) is not a voice column"** | `strong`; door pinned | `strong`; door extended to b and d̂ | `strong`; `p3.tc_a_state` | pending |
| **Drawing** | every n.r./n.s. cell not drawn on its slot and printed; tied rows drawn jointly; never pooled across slots; **`requires_cells` cells are gate cells, not row levels** | as v18 | his-only drain (i); the (pull, floor) cells | "moves"; his-part drain | — | (off, > 0); the two raising (flow, `gap_replay`) cells; join body drain (a); **L-bχ booked (gate cell)** | — | owners' |

## B.11 Logs (v18 B.11 holds; added; all decide nothing)

| Field | Logs |
|---|---|
| guards | per family and form: the tangent set, the value set and their union, with classes; **per hard site: whether its input carries a draw tangent, its flip share over resamples, and whether lives were lengthened**; `leaf_pure` and `derived_recompute_equal` margins |
| acts | the share of gap frames whose draw was re-formed; the ghost's mass at ±ε_max per regime (training) against 2Φ̄(ε_max); `acts.implied_pit` per stream; the twin's share of frames with a ≠ a_tw |
| gaps | per family, the share of frames running a sub-step; streams with a gap per batch; blocks split per chunk (block scans) |
| input stage | V2.pk-d's statistics per (vendor, column): anchored sharpness and drift-allowed stability with placebo intervals; o_I, d_I, s_I per interaction; L2 at the fitted lag; L3 d̂; κ_I and residual phase SD (printed); **V2″'s verdict by name where it differs**; Σ_c re-anchored; ER2's position form; A1–A4 before and after; slow co-modulation; her unlabelled voiced share |
| body | `allo.his_share` (validation only); ES2's alive report per variable; `allo.surrogate_reach` (magnitude) |
| projection | `vap.clip_share` per (pull, floor) cell and ς level; exact σ_max and the power-iteration value per checkpoint |
| bank | the null-drift probe on dev and train; false alarms per lived hour; `es4.read_sat` |
| replay | `rp.key_drift`; `rp.keep_reach`; the store's age histogram; the overwrite log's size per chunk; `rp.body_grad_share` from step 0 |
| memory | device-level free memory per stage and card |

## B.12 The kept-column table (schema v19; filled in phase 0a; no value is known before then)

One table per run's input hash. Rows: every vendor in the train split's metadata × the nine voice columns of loader.py's `VOICE_COLS` (`f0_st`, `voiced_share`, `energy_db`, `vad_live`, `BU`, `r`, `q`, `BRE`, `a_on`). Both seats share one decision per (vendor, column).

| Field | Meaning | Used by |
|---|---|---|
| `kept` | true, or false (validity 0 for both seats in every frame of that vendor) | every family; K4's draw; `fair.same_inputs` |
| `l1_pk` | mean anchored sharpness and its interval; placebo's; mean peak | the removal rule |
| **`l1_stab_ts`** | the share of interactions with Theil–Sen residual spread ≤ 20 ms and its interval; placebo's | the removal rule |
| **`l2_fit`** (f0 only) | pitch-identity share at each interaction's fitted lag; placebo's | the removal rule |
| `l3_lvl` | placebo-corrected d̂ and interval | the removal rule |
| **`peak_path`** | o_I, d_I, s_I per interaction (the record's first A/B offset measurement; offered to `qc.dead_time`, which can only lengthen δ) | `qc.dead_time` (lengthen only); printed |
| **`phase_lock`** | κ_I and the residual phase SD from linear phase | printed, read by nothing |
| **`both_share`** | the share of both-voiced frames in the spans, before and after V1 | printed |
| **`her_unlabelled_voiced_share`** | her unlabelled voiced share in the spans | printed |
| **`v2pp_kept`** | what V2″ as filed would decide; printed by name where it differs | label |
| `sigma_100ms_reanch`, `pos50` | ER6's Σ_c re-anchored at each span's peak; ER2's position form | printed, read by nothing |
| `a1_a4_before`, `a1_a4_after`, `slow_comod` | what accommodation a removal may have hidden | labels |
| `beta`, `o`, `floor_share` (energy only) | V1 | V1's label |
| `her_target_lost` | "her own column is no longer a target on this vendor" where `kept = false` | B.8 label |
| `vad_live_removed` | printed beside every L_VAP result | [P-ES3] |
| `rule_source` | **"V2.pk-d (v19)"** | provenance |

Printed beside: every per-vendor result, every voice-column result, every cross-vendor comparison ("voice columns differ by vendor" if any `kept = false`), every K4 flip check, and [P-ES3]'s and [P-ET5]'s results.

## B.13 What is decided, and what is not

**Decided (engineering only):**
- the protocol v10.5 (value coverage beside tangent coverage; `num.hard`; the vmap-safe stop-gradient; `prior_her_rows`; the ghost tensor and its law per regime; the reference gap sub-step with the draw re-formed; the widened classes, closure rule and one class per stored leaf; `proj_R1`; `draw_batch`; `GroupSpec`, `inits` and the re-run rules; the `tc` family form and its aliases; ES5's protocol and the iterator margin; `rp.ctx_read_free` (narrowed); `requires_cells`; device-level memory; the drawing rule's extension; evaluation hooks);
- **one leak rule (V2.pk-d) for every set and family, run once before R's pre-fit**, with V2″ printed beside it;
- the route renumbering (O10-4…O10-6, O8-4, O11-6) and the refusal of O7-13…O7-18 as targets;
- the run order, `nest.v18_1`, the supersession rule, and the cut order (labelled as never selecting, ranking or proposing a set).

**Not decided:**
- **every operator switch** (the no-place list, `ache.ages` and its placement fact in the join, `seek.forecast` and L27, `own.time` and its sub-rows including `gap_replay`, `mourn.drains` and its scopes and the two offered drain forms, `omission.stings` and `types_given_change`, K4 and its readings, K4b, K9/Q36, `send_snippets`, the habit exponents, the singular evening and `keep_singular`, erasing or overlaying, `cause_birth`, ϑ_N, the prior pull, any permanence floor and its `floor_reach` placement, guests' templates, `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, `attn.feeds`, and every other row);
- the training set (B.1 ranks none);
- every [P-ETn] value, line, price and column; the ES owners' choices their ET successors own (v10.5 §7's left-out list), including `tc.bank_ghost`'s value, the tie in Setting E, W_d's initialisation, the surrogate's form and the centred clip;
- κ̂ per block and card until measured.

No default is labelled as chosen for any switch.

## B.14 Left open (recorded; nothing settled here)

- **Value coverage is a test on synthetic lives.** It sees every path through every registered hard site that its resamples cross; a hard site reachable only from states the synthetic lives never visit is not certified. `hard_exercised` makes an unexercised downstream site fail loudly, but a site whose input carries no draw tangent on the lives and is downstream only through an unvisited branch remains possible. Printed, not repaired here.
- **Whether V2.pk-d removes any column on any vendor** is a phase-0a measurement. A leak through a path that varies within an interaction (an adaptive gain or echo canceller) can fail the drift-allowed stability and be kept; s_I is printed per vendor so this is visible.
- **[P-ES2]'s memory:** the owner books ≥ 12.7 GiB headroom chunk-batched, CCES2 ≈ 8–9.5; both pass; `mem.reserved` decides the row.
- **ES5's price** stays the widest (21.9–49.4; join 26.2–55.6) until `perf.block_profile` on a 64 × 600 chunk with N = 4,096 runs; that profile should run before any set holds the slot.
- **ES3's two footings** differ by ≈ 15 % in home hours until the fast path is timed.
- **`tc.bank_ghost`** (slot 0 or the K-mean) is [P-ET4]'s; CCES1 shows Proposition G holds with either; an owner claiming exchangeability needs slot 0.
- **The live ghost on the Mac** uses the live frame counter and k as its key; that a restart of the engine never reuses a (stream, interaction, frame, k) key is a platform item.
- **The iterator margin** makes sets with and without replay train every family on a different gap placement; results are compared only within one placement (label), so the price of that separation is comparability across such sets, not hours.
- training/data/README.md's file-table row on qc.py is still out of date (no A/B clock lag is written); noted for the operator's data record, outside this search's write scope.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
