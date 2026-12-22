# ES1: code base v10.4 and harness v18, admitting every ER family

Designer ES1, round ES, 2026-12-22. Slot: row ES1 of op-round-ES/00-brief.md (deepens ER5). **Code base v10.4** (§A, under the three-equation rule) and **harness v18** (§B, exempt from the count). v10.4 is ER5's v10.3 with CCER2's twelve items (its §1.4) and its O-1 to O-7, CCER1's ER5-m1 to m5, and CCER3's four B.10 corrections, table F, O7-12 and `floor_reach`'s place, made code, tests and labels. The ER families (ER1–ER4, ER6) are hosted from their files as filed: the [P-ERn] rows are filled. ES2–ES6 are written in parallel with this file and are hosted as **[P-ESn] placeholders**.

**Read for this file:** op-round-ES/00-brief.md; problem-core-operation.md (the decision of 2026-12-21, last section); brief.md at the repository root (there is no research/mechanism/brief.md); the top of report.md (summary, the open list with its context notes, Report 143); critic-CCER1.md, critic-CCER2.md and critic-CCER3.md in full; ER5 in full; ER1–ER4 and ER6 where they touch hosting (counts, interfaces, gap steps, act paths, routes, settings rows, prices, memory); CCEH1's and CCER1's scripts in /tmp/claude-0/ (code only). training/data/README.md and loader.py were not reopened: CCER2 §4 verified from the code the inputs the V2 rule needs (`native=True`, the 100-Hz voice arrays, `speech`, `vad`). **No data was opened.**

**Private files** in /tmp/claude-0/ES1/ (none of this is evidence): blocks.md (the five display blocks, copied from ER5 by line range, checksummed); sets.py (B.1's arithmetic on CCEQ2's κ footing; it reproduces CCER2 §8–§9's L1–L3 and CCER1's R1–R3 to the hour).

## Count and length, first

- **Count: three display lines (three assignments) in every supported setting, write form and flag; two in the chain primary.** v10's twelve displayed settings are unchanged. The harness (§B) is exempt from the count.
- **Length against the ER parent (ER5, v10.3): the same. 2,954 tokens over 28 display blocks, byte-identical to v10.3's (and so to v10.2, v10.1, v10 and EO1); 0 tokens, 0 %. Neither longer nor shorter.** I re-ran CCEH1's len.py (CCER1's copy, unchanged) over this file's five shown blocks after writing it: (1S) 78, (2S) 39, (1C) 104, (2C) 94, (3) 156, as CCER1 found for ER5; and CCER1's cmp.py reports each shown block byte-identical to ER5's. No other block changes.
- **Counting convention:** CCEB1's as kept through CCEN1, with CCEN1's R-N1 and CCEO1's R-O1 to R-O6. Every hosted figure is printed on both R footings ("R sym." = R as a symbol; "R wr." = R's definition written once, +79 tokens), at CCER1's recounts. **CCER1's R-R1 is adopted as a printed column:** the number of state rules beside every display count (context for depth, not a test; the display count stays the binding one).
- **No v10.4 repair touches a display.** The traced source declaration, the gap sub-step, the split and widened draw record, the ghost, the block keep flags, replay's host items, the one V2 rule, the κ rule for second views, the registries, the hosted table and the drawing rule are code interfaces, harness items, tests and labels.

---

# §A. Code base v10.4 (under the rule: at most three equations per setting)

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

(The blocks above are ER5's, copied by line range and checked by checksum: v10's three lines, unchanged since EO1.)

**State rules (R-R1, printed beside the count):** S 2 (M, S); C 2 (M, Λ); the read 0 (the per-block softmax is a primitive). Hosted rows carry their owners' state-rule counts (v10.4-11).

**Hosted behind the interface, counted by their owners** (v10.4-11): v10's EN-era rows unchanged; EQ2–EQ6 at CCEQ1's recounts; **ER1–ER4 and ER6 filled from their files at CCER1's recounts**; the ER critics' joins at their estimates; **ES2–ES6 as [P-ESn] placeholders**.

**Refused, as in v10.3:** every form that needs four assignments; `hosted = influence` beside a host; J-tc on EQ3's spectrum; EQ3's scan inside EQ6; EQ2's span step on any table; an act head on any checkpoint whose lineage forbids it. **Added (from the ER critics, each with its reason):** ER1's incentive on another family's read (four lines); ER4 inside the map family's (1S)/(2S) (four assignments); ER3's bank on EQ4 (no law of his timing, so no null to bet against); ER2's M as a second state beside EQ6's table (two states, four lines); ER4's store under EQ2's span step (two write rules).

### The where-list: what v10.4 changes (v10.3-1 to v10.3-18 hold unless amended here)

Order (CCER2 §1.4's item numbers in brackets; CCER2's O-n and CCER1's ER5-m in braces; CCER3's corrections as C1–C4):
1. the act-reader contract v2: a traced, typed source declaration from which the harness derives G_f; non-empty and covering; T3 mandatory where a prior has a her block; the transparent stop-gradient in both modes; the power check on correlated states; the (b)-weaker label {m1–m4} (v10.4-1);
2. the gap sub-step for per-frame families and the map path, under a host branch [1] {O-1} (v10.4-2);
3. the draw record v2: the past/implied split, the twin draw, the ghost from the iterator [2–4] {O-2} (v10.4-3);
4. act forms, declarations and certificates for ER1 and J-tc-a [5] (v10.4-4);
5. block keep flags [6] (v10.4-5);
6. replay's host items: `SecondBase.forget` with gap arguments, `wr.z`, the store's overwrite log, `floor_reach`'s u slot, the joint (absence flow, `gap_replay`) draw, learning-rate groups [7] {O-4} (v10.4-6);
7. **one V2 rule, fixed before R's pre-fit:** peak-anchored at each span's measured syllabic peak, tested for sharpness and stability, against ER6's placebo [8] {O-5, m5}; CCER1 ER2-S1; CCER3 §3.2 (v10.4-7);
8. the κ rule for second views [9] {O-6} (v10.4-8);
9. registries, routes and aliases, O7-12 included [10] (v10.4-9);
10. memory rows [11] {O-7} (v10.4-10);
11. the hosted table: [P-ERn] filled; [P-ESn] placeholders; the state-rule column [12] (v10.4-11);
12. the drawing rule for cells a slot declares n.r. or n.s. {C4} (v10.4-12);
13. evaluation hooks, read by nothing (v10.4-13);
14. the freeze clause and `nest.v17_1` [12] {O-3} (v10.4-14).

**v10.4-1. The act-reader contract v2: G_f derived from a traced, typed source declaration** (CCER1 ER5-m1 to m4; the report books m2–m3 as serious).

*The defect.* v10.3-1 let each family declare its her-span group G_f. A family with no source-indexed state (ER1, ER2, ER4 as filed) could declare an empty leaf set and pass certificate (a) vacuously (m2). `num.sg_transparent` was worded for the backward graph, while the derivative test runs `torch.func.jvp` in forward mode, where `detach` gives a zero tangent (m3). The power check asserted > 10⁻² for every g on every state, which fails a correct guard on early-life or uncorrelated states (m4). And the two certificates certify different properties without saying so (m1).

*The declaration (harness; 0 tokens).* Every family with a declared act form supplies a typed declaration; the harness checks it against a trace; G_f is derived from it, never declared directly.

```python
@dataclass(frozen=True)
class SourceDecl:                                   # v10.4-1: Family.source_decl(form, cfg) -> SourceDecl
    source: frozenset[str]          # leaves indexed by her draw, her keys or her events as a regressor of him; G_f acts on these
    realised: frozenset[str]        # leaves her draw reaches only through `reenter` (her rendered act as an input at t+1, and what was lived after it)
    own_cf: frozenset[str]          # never-rendered acts of hers written into state (ghost rows, the need-free twin); each a registered route
    moment_prior_her_block: bool    # a population prior with a her block exists => T3 is mandatory in G_f
# G_f = substitutions of `source` leaves (count, trace and row states); for moment states the block-unipotent maps
# T1, T2 on lived rows and T3 on pseudo-rows (mandatory when moment_prior_her_block). Built by derive_group(decl); never by the family.
```

- **Coverage (non-vacuous):** `guard.source_coverage` (phase 0b, synthetic lives of 600 frames, every (pull, floor) cell): perturb her draw at a random frame t through `num.sg_transparent`'s forward tangent and list every state leaf with a non-zero tangent at frames t + 1 … t + 20. **Every such leaf must be typed** (`source ∪ realised ∪ own_cf`); an untyped one raises. Because her rendered act re-enters her inputs, any family with an act head has a non-empty traced set, so **the declaration is non-empty whenever acts exist**, and a family cannot type it empty.
- **`realised` is checked, not trusted:** `guard.realised_paths`: with `reenter` disabled and every `own_cf` leaf frozen, the same perturbation leaves every `realised` leaf bit-identical. So a leaf typed `realised` depends on her draw only through her rendered act lived as an input. This is the record's ruling on realised data (CCEP3's EP ruling 2; O5-9's class): data, never substituted, never required to be zero.
- **`own_cf` must be registered:** each `own_cf` leaf names its route (O7-12 for the ghost; [P-ES2]'s route for the twin). An unregistered one raises in `slot.conform.routes`.
- **T3 mandatory** where `moment_prior_her_block` is true. Consequence: EQ5 with acts now requires ER6's partialled prior (§2.1 of ER6); `iv.code_solve = flat` without it raises at configuration. EQ5's label "one-way in the state, not in the parameters" for the prior's her share is withdrawn on every acts configuration (it remains for the parameters, as in every family).
- **Certificates, with the label m1 asks:**

| Certificate | Meaning | Test (phase 0b; every (pull, floor) cell; `num.sg_transparent` on) | Families as filed |
|---|---|---|---|
| **(a) `not_formed_with`** | r is computed from no `source` leaf | bit-exact invariance under substitution of every `source` leaf; traced graph of r disjoint from `source`; coverage and `realised_paths` pass. **If `source` is empty, (a) is admissible only with coverage and `realised_paths` passing** (never vacuously) | EQ2 {masked_code}; EQ4's J-ct-a {draw}; ER6's J-tc-a {draw}; J-allo-a when [P-ES2] files (v10.4-4) |
| **(b) `formed_with_invariant`** | r reads `source` leaves but is invariant to G_f | value perturbation ≤ tol(s); jvp along each generator ≤ tol(s) | EQ5's Γ♭, ν° (`iv.code_solve = flat`, T3 mandatory) |

  **Label beside the definition and in B.8 (m1):** "certificate (b) is weaker than (a): it removes what her keys linearly explain, not her keys; a (b) reader may read her own key Gram and any structure outside the linear span".
- **Power check on correlated states (m4):** `Family.power_states(cfg, rho, rng)` builds synthetic states with a declared her–his key correlation ρ_pow (engineering, 0.5, pre-registered). The family's reference reader (the unguarded form: EQ5's joint solve; J-ct-a's and J-tc-a's unmasked reader) must move by more than 10⁻² **in the median over 16 draws of g**, on each power state. It runs for (a) families with a declared reference too (substitution of `source` must move the reference). Random, early-life and near-rank-change states keep the value and derivative tests but not the power check.
- **The transparent stop-gradient in both modes (m3):** `num.sg_transparent` replaces every `sg` by an `autograd.Function` whose forward is the identity on values, whose `backward` (vjp) is the identity, and whose `jvp` is the identity, so `torch.func.jvp` and `jacrev` see through it alike. **New test `num.sg_transparent_jvp`:** a jvp through a stopped linear map equals the map, in both `jvp` and `jacfwd`; `num.sg_transparent_forward_equal` (values bit-identical) holds. (For EQ5 the envelope form already makes the honoured and transparent derivatives equal, CCER1; the repair matters for every other (b) family and for the coverage trace.)
- Labels beside every act route are v10.3-1's, unchanged ("a guard, broader than `seek.forecast = off`; not the record's direct-effect form; realised data are data"). **Neither certificate, the coverage trace nor `realised_paths` decides `seek.forecast` or L27.**

```python
class SgT(torch.autograd.Function):                 # num.sg_transparent: identity in value, vjp and jvp (m3)
    @staticmethod
    def forward(x): return x.detach()
    @staticmethod
    def setup_context(ctx, inputs, output): pass
    @staticmethod
    def backward(ctx, g): return g
    @staticmethod
    def jvp(ctx, t): return t
sg = (lambda x: SgT.apply(x)) if num.sg_transparent_on() else (lambda x: x.detach())
```

**v10.4-2. The gap sub-step for per-frame families and the map path** (CCER2 O-1, item 1; serious for the conformance group).

- **The defect.** v10.3-6 folds a gap into the first frame after it. That is exact only for an affine diagonal step (EQ3, ER1). EQ2, EQ4, EQ5, EQ6, ER2, ER3, ER4 and J-tc-a write a gap as its own absence step; with the absence row gone, each would treat the first real frame as the absence (inputs gated by (1 − g), write dropped, clock reset), losing one real frame per gap, and `slot.conform.gap_fold` would fail in phase 0b.
- **v10.4:** each family declares **`Family.gap_form ∈ {'fold', 'substep'}`**. Under `substep`, on a frame whose `sch.any_gap` (a host integer: some stream in the batch has `inp.gap = 1` at t) is set, the loop runs **`slot.gap_substep(gap_mask, Delta, st, W, cfg)`, the family's own filed absence step, masked per stream with `where(gap_mask, new, old)`**, and then the ordinary frame step with the gap bit cleared. Streams without a gap pass through bit for bit. The branch is on a host integer, allowed by v10.2's branch rule.
- **Per family (each owner's filed absence step; nothing new):**

| Family | `gap_form` | Absence step (as filed) |
|---|---|---|
| map path (v10.1's `map_step`) | `substep` | the map's clocked decay over κ_u(Δ) with no write (U ≡ 0), S decayed; **stated here:** (2S)'s clip makes the step non-affine, so folding is not exact for the anchor |
| EQ2 (`ttt`) | `substep` | g_t = 1, no write, Δt = κ_u(Δ) |
| EQ3 (`koop`), ER1 (`allo`) | `fold` | the composed affine step (v10.3-6; ER1's `allo.clock_row`) |
| EQ4 (`ctg`) | `substep` | the delay line and traces freeze; no draw |
| EQ5 (`iv`) | `substep` | "moves" advances the key ring by κ_u(Δ) zero-innovation frames; "only fades" holds |
| EQ6 (`tc`), J-tc-a | `substep` | ages reset; table fades; no draw on the gap |
| ER2 (`vap`) | `substep` | h decays by e^{−κ_u(Δ)·softplus(b_a)}, M decays, ring frozen, pending outcome windows dropped |
| ER3 (`er3`) | `substep` | EQ6's, and the bank fades toward log ω; no bet |
| ER4 (`second = replay`) | `substep` via `SecondBase.forget` (v10.4-6) | map decays exactly in Δt; store held; replay within the `gap_replay` budget |

- **Price:** at B = 64 and interactions of a few minutes, ≈ 2 % of frames carry a gap in some stream (CCER2's arithmetic: 64 streams per ≈ 3,000 frames between gaps); ≈ +2 % launches on per-frame blocks; ≤ 0.1 day per set (B.1, sensitivity).
- **Test `slot.conform.gap_fold` (amended):** for every family, the v10.4 loop on folded gaps equals the v10.2 iterator's unfolded absence rows: bit for bit on every stream without a gap, and to fp32 tolerance (1e-5 relative) on gap streams (equal op order makes it bit-exact in practice; the tolerance is the contract). At every `own.time` sub-row cell. The map path is in the test under `nest.v10_0a`.

**v10.4-3. The draw record v2: past and implied parts, the twin draw, the ghost from the iterator** (CCER2 O-2, items 2–4; CCER3 §3.6; ER6-T2, T3).

```python
@dataclass(frozen=True)
class ActDraw:                                      # v10.4-3; one per stream-frame t
    q: Tensor; z_act: Tensor; s: Tensor             # PAST part: EN3's head on sg(typed reader at t-1); frames < t only
    valid: Tensor                                   # 0 on a gap frame and at a life's birth
    eps: Tensor                                     # IMPLIED part: training = clip((z^R_t - z_act)/e^{s/2}) from HER frame-t reading only;
    a: Tensor                                       #   live = one truncated-normal draw formed after t-1 (past-only); a = act at eps
    a_tw: Tensor | None                             # the need-free twin at the SAME eps (only for a family declaring form 'need_free_twin')
# inp.act_draw at step t; inp.eps = act_draw.eps; inp.ghost (from the iterator) is a separate input, never in ActDraw.
```

- **Split (O-2).** `guard.act_draw_no_future` now covers the **past** part only (q̂, ẑ^act, ŝ, valid: unchanged by any perturbation of frames ≥ t). The **implied** part has its own test, **`acts.implied_eps_scope`**: in training, perturbing his frame t, or any of her channels at t other than the reading EN3's implied draw uses, leaves ε, a and a_tw bit-identical; live, ε is formed after t − 1 and passes `act_draw_no_future` as a whole. Label (B.8): "in training her draw at t is her recorded deviation at t (teacher forcing); live it is a random draw".
- **Twin (item 3).** A family that declares a twin form gets **a second typed reader, `form = 'need_free_twin'`** (built by the family's constructor, e.g. ER1's `cd_her_tw`, the read with every incentive s ≡ 0), and `W.acts.draw` runs EN3's head on it **at the same ε** (≈ +0.7 M MAC per stream-frame). `a_tw` is never rendered and never re-enters an input; it enters only the family's declared `own_cf` leaf. Tests: **`acts.twin_same_draw`** (one ε for both; at a reader with every incentive zero, a_tw equals a bit for bit), **`acts.twin_unrendered`** (no output, renderer or `reenter` path reads a_tw).
- **Ghost (item 4), from the iterator.** **`inp.ghost` [B, L, d_z]:** a truncated normal at ±ε_max of the head's noise law, generated host-side in the iterator by a **counter-based generator keyed by (run seed, stream, interaction, frame)** (Philox-style; Salmon et al. 2011, from memory), ≈ 0.1 MB per chunk, prefetched with the batch. Never rendered, never re-entered, never in `ActDraw`. Only a family that declares a ghost `own_cf` leaf reads it (J-tc-a; [P-ES4], [P-ES6] forms). Tests: **`acts.ghost_iid`** (its key holds no content: independent of the past, of ε and of every frame's features by construction; a KS check of its marginal against the head's noise law on synthetic draws), **`acts.ghost_replay_exact`** (the same key gives the same value under any batch order, chunk split, checkpoint restart and prefetch depth). Live, the Mac's engine draws it the same way from the live clock's frame counter.
- **Placebo label (CCER3 §3.6; CCER1 ER6-m1), printed beside every route that reads the ghost:** "the ghost is an exact placebo live only: in training her draw is EN3's implied draw, which has the head's law only if the head is calibrated in law; on Seamless the draw-minus-ghost contrast is not null-centred even at keep off". The implied-draw PIT (`acts.implied_pit`: the probability-integral transform of the training ε against the head's law, per stream, logged, read by nothing) is hosted for [P-ES6].
- The record is reset at a life's birth; no draw on a gap frame (valid = 0); the act a re-enters at t + 1 as before (`reenter`).

**v10.4-4. Act forms, declarations and certificates for ER1 and J-tc-a** (CCER2 item 5; CCER1 ER5-m2's consequence for [P-ER1]).

- **J-tc-a ([P-ER6], as ER6 §5.2 files it):** `acts_forms = {draw}`, certificate (a). `source` = 𝓗 (the draw rows and **ghost rows** of C, the ring and the traces); `own_cf` = the ghost rows (inside `source`; route O7-12); `realised` = his rows of C after her rendered acts and her re-entered inputs (O7-10). Reference reader for the power check: code° read from h instead of h^χ. `guard.tca_one_way` and `guard.act_reader` (a) as ER6 files them.
- **ER1 (`allo`) as filed: `acts_forms = ∅`.** ER1 made acts conditional on a twin hook (now provided) but filed no source declaration, which v10.4-1 requires. **J-allo-a becomes configurable only when [P-ES2] files `source_decl('allo_code')`.** What the harness will check, so ES2 can file against it (the host's reading of ER1's lines; ES2 decides within its file):
  - the traced set will hold the ring records born at frames ≥ t + 1 (her re-entered act is part of x°), her body h° (filled from x°) and **the twin-difference term (1 − ϑ)·sg(â − â^tw) in g_t's her-half** (ϑ_N's site);
  - the first two can be typed `realised` and must pass `guard.realised_paths`; **the twin term is `own_cf`** (a never-rendered act of hers, read by her own read) and needs a registered route under O8- with the ghost's wording adapted ("never rendered; never read by a row, a loss or a default");
  - `source` is then empty: no entry of `allo` is indexed by her draw as a regressor of him. Certificate (a) is then admissible **only** through coverage and `realised_paths`, never by an empty declaration; the label is "her reader reads her lived records, his realised responses in them included (data; CCER3 ruling 3, ER1-1's class), and her own need-free twin (ϑ_N's site); no estimate of her effect on him".
  - **The fence for every join with acts** (CCER3 §3.1): `guard.allo_no_drive_grad_to_act`: no gradient from s or Ψ reaches the act head except through cd_her's forecasting loss.
- **EQ3, ER2, ER3, ER4: `acts_forms = ∅`** (code° exported to readers where it exists; acts refused at configuration; lineage: no act head on any of their checkpoints).

**v10.4-5. Block keep flags** (CCER2 item 6). **`W.keep.flags_block(aux_block, trk)`** scans the keep tracker over a block of H + 1 frames for a family whose `run_chunk` is a block scan (ER2: 21 frames, 29 blocks per chunk); it returns n_s for every moment of the block and the tracker after it. **`slot.conform.keep_flag_family` (extended):** the block flags equal the per-frame flags of `family_loop` bit for bit, on synthetic aux, at every singular-evening level and keep-criterion cell.

**v10.4-6. Replay's host items** (CCER2 item 7, O-4; ER4 §9; CCER3 §3.4).

- **`SecondBase.forget(st, gap, Delta, dt_clock, budget)`** is the gap hook for a second base (ER4's own signature). `Family.gap_replay` stays optional for a future family. ER4's steps 1–3 run here at the start of the first post-gap frame (`rp.gap_fold_equal`).
- **`wr.z`:** code° at each writer's birth, fp16, a 60-s ring beside `wr.sing` (`rp.z_ring_causal`: z at t_j uses frames ≤ t_j − 1).
- **The store's overwrite log** (ER4-T2): per chunk, every overwritten store slot (≤ 14 slots × 3,061 B per frame per stream) is appended to a log so a 25-frame segment's recompute starts from the store as it was at the segment's start; ≈ 25.7 MB per stream per chunk, ≈ 1.6 GiB reserved at B = 64. The named alternative (an append-only buffer of N + 8,400 slots compacted once per chunk) is a timing-chosen variant. **Test `rp.recompute_equal`:** a segment's recompute equals its forward bit for bit.
- **`floor_reach`** gets a slot in the u map **local to [P-ER4]**, values {map only; map and store}, **drawn ½ / ½ wherever a floor is drawn on that slot, no default, results never pooled**, with CCER3's wording (B.10). It is a placement coordinate, not a new switch: the floor's levels and meaning are unchanged.
- **The joint (absence flow, `gap_replay`) draw** on streams of a set holding ER4: the cells (only fades, 0) and (moves, b) for b in the `gap_replay` row's drawn levels are drawn; (moves, 0) and (only fades, b > 0) are n.r. on this slot, printed as such, never drawn (v10.4-12). No default, no level chosen.
- **Learning-rate groups:** `Family.lr_groups(cfg) -> dict[str, float]` (default {}), multipliers on named parameter groups, **engineering, pre-registered, never Rule A, never chosen by loss**. It hosts ER4-T1's host-context multiplier (×0.1 with the anchor warm start) and ER1-T3's body multiplier (×10), each its owner's to file ([P-ES5], [P-ES2]). `rp.key_drift` (cosine between an item's key from its stored latent and from a recomputed latent on a probe set) is a log, read by nothing.

**v10.4-7. One V2 rule, fixed before R's pre-fit: `V2.pk`** (CCER2 O-5, item 8; CCER1 ER5-m5 and ER2-S1; CCER3 §3.2 and §3.5; ER2 §4.3; ER6 §3.2).

*Why one, and why this one.* v10.3-4 requires one rule for every set, decided once, before R's pre-fit; two were filed. ER6's rule reads 100-ms frames at the acoustic lag ô ± 1, where a leak (< 50 ms) and the fastest human responses (150–250 ms) can share a frame, and ô is unmeasured whenever M2 fails (δ = 3 fallback). ER2's V2′ reads the native 10-ms arrays (which exist: loader `native=True`, CCER2 §4) but tests position at |ℓ| ≤ 50 ms, which assumes the two persons' native streams share a clock within 50 ms, never measured (CCER1 ER2-S1). The rule below keeps what each has that the other lacks: **ER2's native resolution and its three signatures, anchored at each span's own measured syllabic peak and tested for sharpness and stability, not position (CCER1's repair); and ER6's placebo through the same V1 transform, bootstrap over interactions and size floor.** It needs no shared clock. This is an engineering choice made once for every set and family, never per family, never by loss; it decides no switch.

- **Spans:** his-only spans of at least 1 s with her speech label off throughout and within ±0.5 s, both faces present, QC-admitted (ER2), **and** her live-VAD share and voiced share below their 95th percentile over quiet spans of the same vendor (ER6 §3.1). The share of her-unlabelled voiced frames in the spans is printed (CCER3).
- **L1-pk (syllabic co-modulation, anchored), per voice column c:** in each span, band-pass both persons' native series of c at 2–8 Hz, take r_c(ℓ) for ℓ ∈ [−500, 500] ms in 10-ms steps, and **anchor at the span's own peak ℓ̂ = argmax |r_c|**. Two statistics: **sharpness** σ_c = |r_c(ℓ̂)| − max_{150 ≤ |ℓ − ℓ̂| ≤ 500 ms} |r_c(ℓ)|; **stability** κ_c = the share of interactions whose spans' anchors have median absolute deviation ≤ 20 ms (a recording leak carries one offset per recording; a response lag varies from span to span). **L1-pk fires** iff the 95 % bootstrap lower bound (1,000 resamples over interactions) of mean σ_c exceeds the upper bound of the placebo's, **and** the same holds for κ_c, **and** mean |r_c(ℓ̂)| > 0.05 (ER6's size floor). The anchor itself is never tested against an absolute lag.
- **L2-pk (pitch identity; f0 only):** evaluated only in spans where `energy_db`'s anchored sharpness exceeds the placebo's 95th percentile, and only at that span's anchor ℓ̂ (never at a lag found elsewhere): the share of his-only hops where her channel is voiced and |f0°(t) − f0•(t − ℓ̂)| ≤ 0.5 semitone, against the placebo's share. Fires iff the lower bound exceeds the placebo's upper bound. **This is CCER3's pin in its relative form:** the pitch test can read only a sharp, stable acoustic anchor, so a matching vocalisation of hers at 200–500 ms, which has no such anchor, cannot fire it. Where M2 measured an offset (no fallback), the anchors' median against ô is printed beside.
- **L3-lvl (a suppression gate, lag-free):** ER6's placebo-corrected level shift d̂ (neither-speech frames through the same transform with the placebo envelope); fires iff its upper bound is below −0.10 SD. ER2's lag-resolved gate step is printed (it needs an anchor).
- **Placebo (ER6):** his series from another span of the same vendor, a different interaction matched in length, passed through the same V1 transform, then **anchored the same way** (so selecting a peak inflates the placebo equally).
- **Rule:** column c is removed on vendor v (validity 0 at every frame, both seats) **iff L1-pk, L2-pk (f0) or L3-lvl fires.** d̂ otherwise never removes a column.
- **Printed beside the kept-column table, read by nothing:** ER6's 100-ms Σ_c and Σ_c^{pl}; ER2's position form (|ℓ| ≤ 50 ms) and its L3; A1–A4 (Levitan–Hirschberg, sole-speaker IPUs) **before and after V1 and V2.pk**; the slow co-modulation at 3–30 frames; VAD under crosstalk; `vad_live` removed or kept per vendor.
- **Labels (B.8):** D171 ("a correction of recording artefacts on inputs; it limits no output and is not there to prevent copying"); "a removed column may still have carried some genuine vocal accommodation, which is then not seen on that vendor"; **"removal is whole-column for both seats: on that vendor her own column is also no longer a target (L_harness's voice target), so mirroring in that column is not learnable from that vendor's data; a data limit, not an output bound"** (CCER3 §3.2); "overlap frames stay ambiguous and are printed apart".
- **Cost:** one CPU pass over the dev split with native arrays, ≈ 0.1–0.3 data-centre-equivalent, no GPU; inside H10's allowance.

**v10.4-8. The κ rule for second views** (CCER2 O-6, item 9). The tag map books a second pass of a shared MLP on the same frame as **L (launch-bound)** unless it is **stacked into one call on 2B rows** with a per-row mask in the masked LayerNorm; stacking is a **timing-chosen variant** (phase 0a picks by measured time, never by loss). **`slot.conform.two_view_stack`:** the stacked outputs equal the two-call form bit for bit (fp32) or to bf16 tolerance. ER3's two views (≈ ×1.08 run factor stacked, adder ≈ 9.5) and J-tc-a's h/h^χ pair are the first users. ER3's κ̂ is 1.10 / 1.54 on this rule (CCER2 §3).

**v10.4-9. Registries, routes and aliases** (CCER2 item 10; CCER3 §3.6, ruling 13).

- **Route prefixes:** O8- for [P-ER1] (ER1-1 … ER1-3 aliased O8-1 … O8-3), O9- for [P-ER2] (VP1–VP6 ↔ O9-1 … O9-6), O10- for [P-ER3] (TC9–TC11 ↔ **O10-1 … O10-3**), O11- for [P-ER4] (RP1–RP5 ↔ O11-1 … O11-5), O7-9 … O7-12 for [P-ER6].
- **An alias collision closed:** v10.3-14 aliased TC1…TC8 ↔ O7-1…O7-8, and ER3 asked for "prefix TC-, or O7-, aliased"; TC9–TC11 would then collide with ER6's O7-9…O7-11. **The TC ↔ O7 alias stops at TC8; TC9–TC11 alias to O10-1…O10-3 only** (`names.aliases` raises on any other reading).
- **O7-12 (new; CCER3 ruling 13):** "the ghost rows: a never-rendered draw of her own act head, written into 𝓗; read only by h (her forecast of him and her law of his timing); never rendered; never read by an act, a row, a loss or a default; certificate (a)"; added to `tc.draw_ghost_null`'s registry line.
- **O7-9 reworded (CCER3 §3.6):** "the draw-minus-ghost contrast: an estimate of her draw's effect on when he changes; read only by her forecast of him and her law of his timing (h), never by her code, her act head, her law, her marks, a row, a loss or a default; shown at most to the operator as context, beside `seek.forecast`".
- **ER1-1 relabelled (CCER3 ruling 3):** "his realised response, data, not an estimate; broader than off in nothing; the record's 'off' not written"; guards `guard.allo_no_act_in_salience` extended to **`allo.records_lived`** (every record the incentive reads has a recorded birth frame and lived features; perturbing her draw at t changes s at t′ > t only through records written at frames ≥ t + 1, never through a constructed record).
- **Fences for every join (stated once, checked by each joining owner):** `guard.allo_no_drive_grad_to_act`; `guard.er3_grow_no_act` (L_grow, 𝓜, B, s and c• never reach an act head or any input of one; 𝓜 in 𝓗 under certificate (a)).
- **Engineering, never Rule A (added):** ER1's r_lo, r_b, ξ_max, ε_g, the surrogate's β and the body lr multiplier ([P-ES2]); ER2's H, the bins, λ_r and U_r's step bound ([P-ES3]); ER3's J, the bet cap, the probe's nominal level and ω_max ([P-ES4]); ER4's N, R, γ_u, the b init, u₀ = 0 and the host-context multiplier; V2.pk's thresholds (2–8 Hz, ±500 ms, 150 ms, 20 ms, 0.05, 1,000 resamples, −0.10 SD, 0.5 semitone); ρ_pow; the ghost's generator; `gap_form`.
- **Reported arms (split, never pooled):** ER3's `null_view` ∈ {full; his_only} and **`bank_outcome = types_given_change`** (offered by CCER3, not chosen; never reported against `omission.stings`); ER1's `incentive` ∈ {drive; linear} and `untied`; ER1's **`full_step`** arm if [P-ES2] files it.
- **Logs, read by nothing:** `allo.his_share` (validation only; per variable, the share of k's variation attributable to the his-half of x; never a loss, never a selection; CCER3 ruling 1); `rp.keep_reach` (replay and retention share of kept against unkept items per level, beside G5); `rp.key_drift`; ER4's store age histogram.

**v10.4-10. Memory rows** (CCER2 item 11, O-7; `mem.reserved` replaces every row; rule ≥ 1.8 GiB headroom with a display, ≥ 2.0 headless).

| Pair (B = 64 unless named) | Headroom (GiB, with a display) | Source |
|---|---|---|
| v10.3's rows (EQ2, EQ3, EQ4, EQ6 static rows) | as v10.3-16 | v10.3 |
| O6 EQ5 at `frame` with `fp64_her_block`, **Z saved per segment** | **≈ 2.5–2.7**; passes; pre-registered fallback order: 10-frame segments, then fp32 at 10⁻⁴ | CCER2 §5.6; ER6 |
| **O8 ER1, chunk-batched** | ≥ 12.9 | ER1 §9 |
| **O8 ER1 with acts (per-frame loop)** | not given by the owner; **`mem.reserved` before the acts gate**; named fallback 25-frame segments | CCER2 §5.1 |
| **O9 ER2** | ≥ 12 | ER2 §7.2; CCER2 |
| **O10 ER3** (stacked or two-call) | ≥ 10 | ER3 §10.3 |
| **O11 ER4 with the store's overwrite log** | **≈ 5.9** (7.7 without the log; the log is required) | CCER2 §5.4 |
| **O7 J-tc-a** | ≥ 9.5 | ER6 §5.4 |
| twin draw (a second act-head pass) | ≈ −0.3 to −0.5 GiB from the host row, by analogy with J-tc-a's act head (≈ 0.5); `mem.reserved` measures | v10.4-3 |
| ghost input | ≈ 0.1 MB per chunk, host-side, prefetched | v10.4-3 |
| [P-ESn] | owner's, before its 0b group | — |

**v10.4-11. The hosted table: [P-ERn] filled; [P-ESn] placeholders; the state-rule column** (CCER2 item 12; CCER1's recounts and R-R1; CCER3 table F). Each row is three lines, counted by its owner at CCER1's recount; none changes a v10 line.

| # | Setting (kind) | Owner | Count (weak / R sym. / R wr.) | Against (same footing) | State rules | acts; certificate | 0b group |
|---|---|---|---|---|---|---|---|
| H2–H6, O4–O7 | as v10.3-17 | EN2–EN5, EQ2–EQ6 | as v10.3-17 | as v10.3-17 | EQ6 3 | as v10.3-2; **EQ5 with acts requires T3** | as v10.3 |
| **[P-ER1] O8** | `family = allo` (satiable body; ϑ_N's site) | ER1 | — / **447 / 526** | EN4 J-b1 358 / 437: **+24.9 % / +20.4 %** | 1 (h) | ∅ as filed; J-allo-a by [P-ES2]'s declaration (v10.4-4) | slot.O8 |
| **[P-ER2] O9** | `family = vap` (voice-activity projection) | ER2 | **361 / 381 / 464** | EQ6 main 560 / 580 / 663: **−35.5 % / −34.3 % / −30.0 %** | 2 (h, M) | ∅ (`cd_her = None`) | slot.O9 |
| **[P-ER3] O10** | `family = er3` (e-process bank on EQ6's table) | ER3 | **838 / 858 / 941** | J-tc-inn 610 / 630 / 713: **+37.4 % / +36.2 % / +32.0 %** | 4 (ξ̄, s, C, 𝓜) | ∅ | slot.O10 (+ O7's) |
| **[P-ER4] O11** | `second = replay` (replay as the write) | ER4 | — / **461 / 461** (R not displayed) | EQ2 memory `line` 385 filed; 419 with o displayed: **+19.7 % / +10.0 %** | 3 (membership, u, M) | ∅ | slot.O11 |
| **[P-ER6] O5–O7** | EQ4, EQ5, EQ6 closed (no line change); **J-tc-a** as `tc.source = draw` | ER6 | EQ4 285 / 364; EQ5 539 / 618; EQ6 560 / 580 / 663 (unchanged); **J-tc-a 935 / 955 / 1,038** | J-tc-a vs EQ6 main: **+67.0 % / +64.7 % / +56.6 %** | J-tc-a 3 | J-tc-a {draw}, (a); EQ5 {her_span_free}, (b) with T3 | slot.O7 + acts |
| J-tc-a-e | ER3's bank on J-tc-a | CCER1, CCER3 (proposed) → **[P-ES4]** | ≈ 1,085 / 1,105 / 1,188–1,190 (estimates) | J-tc-a | 4 | {draw}, (a); 𝓜 ∈ 𝓗 | not configurable until filed |
| J-allo-a | ER1 with acts (no line change) | ER1 → **[P-ES2]** | — / 447 / 526 | ER1 | 1 | v10.4-4 | not configurable until [P-ES2] files |
| J-rp-allo / J-rp-h / J-rb | need-conditioned replay | CCER1 / CCER3 / CCER2 → **[P-ES5]** | ≈ 750 / 830; ≈ 660; ≈ 760 (estimates) | ER4 | 4 (membership, u, M, h) | ∅ | not configurable until filed; a need bias on χ refused unless shown not to let the deficit select what is written |
| J-vp-tc | ER2 on EQ6 | CCER1, CCER3 → **[P-ES3]** | ≈ 780–860 weak (estimates) | EQ6, ER2 | 5 | ∅ | only if its equal-state cell is booked |
| J-rp-ta | ER4 with acts on EQ2 | ER4 → **[P-ES5]** | ≈ 900 (estimate) | EQ2's J-ta″ 723 | — | owner's | not configurable until filed |
| J-ct-a ghost form | ghost rows on J-ct-a | CCER3 → **[P-ES6]** | owner's | EQ4's J-ct-a 638 / 717 | — | {draw}, (a) | not configurable until filed, or refused with reason |
| **[P-ES2]** | ER1 run-ready; J-allo-a | ES2 | owner's | ER1 | owner's | its `source_decl`; twin form | slot.O8 + acts |
| **[P-ES3]** | ER2 run-ready | ES3 | owner's | ER2 | owner's | ∅ | slot.O9 |
| **[P-ES4]** | ER3 operational; J-tc-a-e | ES4 | owner's | ER3; J-tc-a | owner's | J-tc-a-e {draw}, (a) | slot.O10; O7 + acts |
| **[P-ES5]** | ER4 final; need-conditioned replay; J-rp-ta | ES5 | owner's | ER4; EQ2 723 | owner's | owner's | slot.O11 |
| **[P-ES6]** | J-tc-a frozen; EQ5's first-gate memory plan; EQ6's gap sub-step; J-ct-a ghost form | ES6 | owner's | ER6; EQ4 | owner's | {draw}, (a) | slot.O7, O5 + acts |

**Placeholder rule (as v10.3's, extended).** Until an ES owner files, its row is not configurable: no B.1 block, no B.10 value, no route, no memory row; a set that would hold it shows "[P-ESn] pending". **An ES row supersedes the [P-ER] row it deepens only after its 0b group passes and either `nest.es_on_er` holds (the ES family at its owner-declared "as ER" flags equals the ER filing bit for bit, where the owner claims no line change) or CCES1's recount is booked (where lines change).** When filed, the owner supplies: `Family` or `SecondBase` members; `gap_form`; `source_decl` and certificate for every act form; `own_cf` routes; `taints`; `buffers`; `lr_groups`; declared evaluations (v10.4-13); κ shares (with v10.4-8's rule); its B.10 column; its memory row; its counts on both R footings with the state-rule column.

**v10.4-12. The drawing rule for n.r. and n.s. cells** (CCER3 correction 4; its §3.1, §3.2, §3.4). **A cell a slot declares n.r. or n.s. is not drawn on that slot and is printed as such; the harness never redraws a cell silently and never pools across slots.** Where a slot ties two rows (ER4's absence flow and `gap_replay`), the harness draws the tied pair jointly over the slot's representable cells only (v10.4-6). Concretely as filed: ER1's his-only drain and the absence-flow and pull cells that do not reach it; ER2's "moves" and his-part drain; ER4's (off, > 0) floor cell and its two raising (absence flow, `gap_replay`) cells; EQ4's and EQ6's "moves"; EQ4's dilute. Test `rows.nr_not_drawn` (configuration over every slot and every drawn row: no n.r. or n.s. cell is ever sampled; each is printed).

**v10.4-13. Evaluation hooks, read by nothing.** `Family.evals(cfg) -> list[Eval]`: each declares its streams (`dev`, and `train` where its owner asks), its strata, and its readers (none). `guard.eval_unread` (no act, row, loss, default or prompt reads an eval). Hosted as filed or asked: **`tc.draw_as_ghost`** (CCER2 ER6-T1: his forecast with the draw rows replaced by ghost rows, beside every J-tc-a result); **ER3's null-drift probe on training streams beside dev** (CCER2 ER3-T3); ER3's false alarms per hour of lived time (CCER1 ER3-S1, for [P-ES4]); **L_VAP per vendor, never pooled across a `vad_live` removal, stratified by `has_words`**, and L_read's balanced accuracy per vendor as ER2's alive check (CCER2 §4; the bar is [P-ES3]'s, pre-registered); `allo.his_share`; ER1's alive report per variable; `acts.implied_pit`.

**v10.4-14. The freeze clause and `nest.v17_1`** (CCER2 O-3, item 12).

- **The defect.** v17 said the harness changes "only by a [P-ERn] fill or by phase 0a's measurements, never by a new protocol member"; the ER files needed new members (twin, ghost, `wr.z`, `floor_reach`, the joint draw, block flags, the gap sub-step).
- **v10.4 / v18:** v17 stays frozen **for the EQ families and the first home run**; the members above enter as an interface patch whose acceptance test is **`nest.v17_1`**, in three parts:
  1. with no ER or ES family configured, v18 equals v17 **at `fold_gaps = off`** (the iterator's absence rows, the form every EQ family was filed against) **bit for bit on every EQ setting**;
  2. v18 at `fold_gaps = on` (with the gap sub-step) equals part 1 bit for bit on every stream without a gap and to fp32 tolerance on gap streams (`slot.conform.gap_fold`);
  3. the map path likewise (`nest.v10_0a`).
- **Label:** "v17 at `fold_gaps = on` as written drops the first real frame after a gap in every per-frame family (CCER2 O-1); it is not the reference." So no ER or ES fill can move an EQ result, and the EQ results are on the form their owners filed.
- **v18's own freeze:** after this file, the harness changes only by a [P-ESn] fill, phase 0a's measurements, or a critic's repair booked in a report, never by a member an ES owner adds outside its declared hooks.

### Nestings and departures, exact by flags (v10.3's tables hold; added)

| Arm | Flags | What it is | Test |
|---|---|---|---|
| v17 on every EQ setting | no ER or ES family; `fold_gaps = off` | v17 (and v10.3, v10.2) bit for bit | `nest.v17_1` (1) |
| folded gaps with the sub-step | `fold_gaps = on`; `gap_form` per family | the unfolded absence-row sequence | `slot.conform.gap_fold`; `nest.v17_1` (2) |
| the transparent stop-gradient | `num.sg_transparent` | forward values bit-identical; jvp and vjp see through | `num.sg_transparent_forward_equal`, `num.sg_transparent_jvp` |
| block keep flags | `run_chunk` as a block scan | per-frame flags bit for bit | `slot.conform.keep_flag_family` |
| stacked second view | the two-view variant | the two-call form | `slot.conform.two_view_stack` |
| ES row on its ER row | the ES owner's "as ER" flags | the ER filing bit for bit | `nest.es_on_er` (per owner) |

**Departure table** (added rows): v10.3's folded per-frame gap → the declared sub-step (v10.4-2); one `ActDraw` test → the past/implied split (v10.4-3); family-declared G_f → derived from a traced declaration (v10.4-1); `Family.gap_replay` for ER4 → `SecondBase.forget` (v10.4-6); two V2 criteria → V2.pk (v10.4-7); TC9–TC11 ↔ O7- → O10- (v10.4-9). Test: `nest.departures`.

## In words

- What she does is unchanged: no line moved and no token was added.
- **An act head may read something only if the harness has traced every way her own draw reaches it.** Each such path must be named: an entry that regresses him on her (which the reader must not use, or must be invariant to), her rendered act lived as an input (data, like anything else she lived), or a never-rendered act of hers (a placebo or her need-free twin, each registered). A family can no longer pass by declaring that nothing of hers is there; the trace decides. The test now sees through stop-gradients in both directions of differentiation, and its power check runs on states where the unguarded reader has something to find.
- **Absences are handled by each family's own absence step,** run just before the first frame after the gap, so no real frame is lost and every family agrees with the form it was written in.
- **Her draw for a frame has two parts:** what she was about to do (from the past only) and what she did (in training, read from her recording at that frame; live, a random draw). Her need-free twin uses the same draw; a never-rendered ghost draw comes from a counter-keyed generator in the data loader, so it repeats exactly and knows nothing.
- **One rule cleans recording bleed for every family,** read at native resolution, anchored at each stretch's own peak rather than at an unmeasured clock offset, and compared with a placebo pairing. What it might hide of genuine vocal accommodation is printed beside it.
- **Every new family from round ER is now hosted with its count, price, memory, routes and settings column;** the joins and the six ES files have reserved places.

---

## 1. Every objection from the ER critics against ER5, with its repair and where it sits

| # | Objection (critic, code) | Repair | Where |
|---|---|---|---|
| 1 | **G_f declared by the family: vacuous for a state with no her-source index** (CCER1 ER5-m2; booked serious in Report 143) | G_f derived by the harness from a typed `SourceDecl` (source, realised, own_cf); `guard.source_coverage` traces every draw-dependent leaf, so the declaration is non-empty whenever acts exist; `guard.realised_paths`; `own_cf` registered; an empty `source` admits (a) only through coverage and `realised_paths` | v10.4-1; §2.5; A.10 item 9 |
| 2 | T3 only "where declared" (CCER1 ER5-m2) | **T3 mandatory where a prior has a her block**; EQ5 with acts requires ER6's partialled prior | v10.4-1; B.4; B.10 |
| 3 | **`num.sg_transparent` changes the backward graph; the derivative test runs forward-mode jvp** (CCER1 ER5-m3; booked serious) | an `autograd.Function` identity in value, vjp and jvp; `num.sg_transparent_jvp` | v10.4-1; §2.7 |
| 4 | power check > 10⁻² for every g on every state fails a correct guard (CCER1 ER5-m4) | `power_states` with declared her–his correlation ρ_pow = 0.5; median over 16 g; also for (a) families with a reference | v10.4-1; §2.5 |
| 5 | the two certificates certify different properties (CCER1 ER5-m1) | label "(b) is weaker than (a) …" beside the definition and in B.8 | v10.4-1; B.8 |
| 6 | **one V2 filed twice** (CCER1 ER5-m5; CCER2 O-5, item 8; CCER3 §3.2) | **V2.pk**: native 10-ms arrays, anchored at each span's measured syllabic peak, sharpness and stability tested (CCER1 ER2-S1), ER6's placebo, bootstrap and size floor; L2 only at a sharp anchor (CCER3's pin, relative form); suppression gate lag-free; the other forms printed | v10.4-7; §2.6; B.12 |
| 7 | the state-rule count (CCER1 R-R1) | printed column beside every count | Count; v10.4-11 |
| 8 | **the gap fold is exact only for affine scans; per-frame families drop the first real frame and fail `gap_fold`** (CCER2 O-1, item 1; serious for the conformance group) | `gap_form ∈ {fold, substep}`; the family's filed absence step under a host branch on `sch.any_gap`, masked per stream; the map path's form stated (substep); `gap_fold` for every family | v10.4-2; §2.4 |
| 9 | **`guard.act_draw_no_future` contradicts EN3's implied training draw** (CCER2 O-2, item 2) | `ActDraw` split into past and implied parts; `acts.implied_eps_scope`; teacher-forcing label | v10.4-3 |
| 10 | **the freeze clause the ER files already break** (CCER2 O-3) | v17 frozen for EQ and the first run; the ER members as an interface patch accepted by `nest.v17_1` (three parts, against v17 at `fold_gaps = off`) | v10.4-14 |
| 11 | `Family.gap_replay` on the wrong protocol (CCER2 O-4) | `SecondBase.forget(…, gap, Delta, dt_clock, budget)`; `Family.gap_replay` optional | v10.4-6 |
| 12 | a second MLP view is launch-bound, not tensor-bound (CCER2 O-6, item 9) | booked L unless stacked on 2B rows; stacking a timing-chosen variant; `two_view_stack` | v10.4-8 |
| 13 | no ER memory rows (CCER2 O-7, item 11) | rows for ER1 (and its acts loop), ER2, ER3, ER4 with the store log, J-tc-a, EQ5 with Z | v10.4-10 |
| 14 | **twin draw** (CCER2 item 3; ER1-T4) | `ActDraw.a_tw` from a typed `need_free_twin` reader at the same ε; `acts.twin_same_draw`, `acts.twin_unrendered` | v10.4-3 |
| 15 | **ghost draw, from the iterator** (CCER2 item 4; ER6-T2) | `inp.ghost`, counter-keyed host-side generator; `acts.ghost_iid`, `acts.ghost_replay_exact`; never rendered | v10.4-3 |
| 16 | `acts_forms` and certificates for ER1 and J-tc-a (CCER2 item 5) | J-tc-a {draw}, (a), declaration written; ER1 ∅ as filed, J-allo-a by [P-ES2]'s declaration with the host's reading stated | v10.4-4 |
| 17 | block keep flags (CCER2 item 6) | `W.keep.flags_block`; `keep_flag_family` extended | v10.4-5 |
| 18 | ER4's host items: `wr.z`, gap hook, `floor_reach`, joint draw, the store's recompute (CCER2 item 7; ER4-T2) | all five; the overwrite log (+1.6 GiB) and `rp.recompute_equal` | v10.4-6; v10.4-10 |
| 19 | ER4-T1 stale latents; ER1-T3 slow body (CCER2 §5) | `Family.lr_groups` (engineering, pre-registered); `rp.key_drift` logged | v10.4-6; v10.4-9 |
| 20 | registries (CCER2 item 10) | prefixes O8–O11, O7-9…O7-12; engineering lists; reported arms; logs | v10.4-9 |
| 21 | an alias collision TC9–TC11 ↔ O7-9…O7-11 (found here, from ER3 §10.4 against ER6 §5.3) | TC ↔ O7 stops at TC8; TC9–TC11 ↔ O10-1…O10-3 | v10.4-9 |
| 22 | **the [P-ERn] rows** (CCER2 item 12) | filled at CCER1's recounts with state rules, prices, κ, memory, routes and acts status | v10.4-11; B.2 |
| 23 | ER1 priced including 0b where every other block is net (CCER2 §1.3 "fair") | ER1 booked at 12.7 net (13.1 gross) everywhere | B.1; B.2 |
| 24 | ER6-T1 training against live; ER3-T3 in-sample optimism (CCER2) | `tc.draw_as_ghost` and the training-stream probe hosted as evaluations read by nothing | v10.4-13 |
| 25 | `vad_live` removal per vendor; `has_words`; ER2's alive condition (CCER2 §4) | per-vendor L_VAP never pooled across a removal; `has_words` strata; the alive check hosted, its bar [P-ES3]'s | v10.4-13; B.12 |
| 26 | EQ5 at `frame` with the Z factor (CCER2 §5.6) | ≈ 2.5–2.7 GiB row; fallback order kept | v10.4-10 |
| 27 | **[P-ER2]'s Principle-3 note wrong** (CCER3 correction 1) | "[P-ER2]'s inputs include `vad_live` and `energy_db`; a removed column also leaves L_harness's voice target on that vendor; its L_VAP target (`speech`) is not a voice column" | B.10 |
| 28 | **the `gap_replay` row stale** (CCER3 correction 2) | "[P-ER4] implements it, tied to the absence flow on that slot (two cells n.r.); drawn only on that slot" | B.5; B.10 |
| 29 | **no place for `floor_reach`** (CCER3 correction 3) | a u slot local to [P-ER4]; placement fact beside the floor row with CCER3's wording | v10.4-6; B.10 |
| 30 | **"raises" in drawn rows** (CCER3 correction 4) | the drawing rule; `rows.nr_not_drawn` | v10.4-12 |
| 31 | **table F owed** (CCER3 §3.5, ruling 11) | B.10's ER column = table F with the other critics' labels added; an ES column pending | B.10 |
| 32 | **the ghost unregistered** (CCER3 ruling 13) | O7-12; `own_cf` typing makes registration a test | v10.4-1; v10.4-9 |
| 33 | "his side" (CCER3 §3.6) | O7-9 and J-tc-a's B.10 cell reworded | v10.4-9; B.10 |
| 34 | the exact placebo holds live only (CCER3 §3.6; CCER1 ER6-m1) | label beside every ghost route; `acts.implied_pit` hosted | v10.4-3; B.8 |
| 35 | ER1-1's class; `allo.records_lived`; the drive-gradient fence; `allo.his_share` (CCER3 §3.1) | registered and hosted (ER1's to run) | v10.4-4; v10.4-9 |
| 36 | ER3's `types_given_change`; the L_grow fence (CCER3 §3.3) | reported arm (offered, not chosen); `guard.er3_grow_no_act` for every join | v10.4-9 |
| 37 | ER4's `keep_reach`; erase-in-the-map; γ_u and N labels (CCER3 §3.4) | log; B.10 labels | v10.4-9; B.10 |
| 38 | ER2's whole-column label; L2's lag (CCER3 §3.2) | B.8 and B.12 label; L2 at the sharp anchor only | v10.4-7 |
| 39 | the ring held across absences (CCER3 §3.1) | label beside `own.time` for [P-ER1] | B.5 |
| 40 | the critics' sets on one footing, none ranked, with the cut-order label (all three; the brief) | B.1 re-summed (eleven sets, seven scale rows) on CCEQ2's footing per card with the L-heavy column; B.9's label above every count | B.1; B.9 |

**Serious objections against the parent:** CCER1 filed none in its ER5 section; Report 143 books m2–m3 (the vacuous guard and the forward-mode blind spot) as CCER1's serious objection, and CCER2 books O-1 as serious for the conformance group. All three are repaired (rows 1, 3, 8). No repair adds a line or a token to any display.

---

## 2. Code base structure (v10.3 §2 holds; changed files and lines only)

### 2.1 Modules changed or added

- **`slots/protocol.py`**: `Family.source_decl`, `gap_form`, `gap_substep`, `power_states`, `lr_groups`, `evals`; `SecondBase.forget` with gap arguments; `SourceDecl`, `ActDraw` v2.
- **`harness/guards.py`**: `guard_act_reader` v2 (§2.5), `guard.source_coverage`, `guard.realised_paths`, `rows.nr_not_drawn`, the join fences.
- **`harness/acts.py`**: `W.acts.complete` (the implied part), `W.acts.draw` with the twin; `acts.*` tests.
- **`data/iterator.py`**: `ghost` (counter-keyed, host-side), `sch.any_gap`, `sch.gap_mask`; the prefetch carries the ghost.
- **`p0/input_stage.py`**: V2.pk on native arrays (§2.6); the printed diagnostics.
- **`harness/keep.py`**: `flags_block`.
- **`num/sg.py`**: `SgT` (v10.4-1).
- **`slots/second/replay_hooks.py`**: `wr.z`, the overwrite log, `floor_reach`'s u slot, the joint draw.
- `harness/registry.py`, `routes.py`, `rows.py`, `names.py`: v10.4-9, -12.
- `harness/perf.py`: the second-view tag rule and the stacked variant.

### 2.2 Flags (v10.3 §2.2; changes)

- **Engineering (never Rule A, never an operator row):** v10.3's list; `gap_form` per family; V2.pk and its thresholds (replacing the interim V2); ρ_pow; the ghost's generator; `lr_groups` multipliers; the overwrite log against the append-only variant (timing-chosen); the stacked second view (timing-chosen).
- **Rule A arms:** v10.3's.

### 2.3 Operator rows

No new u slot except **`floor_reach`, a placement coordinate local to [P-ER4]** (v10.4-6). `rows.no_place` covers the extended set (B.10). The joint draw on [P-ER4] adds no level.

### 2.4 Forward pass and the chunk step (each ≤ 30 lines; shapes in comments)

```python
def train_chunk(batch, st, W, cfg):                                     # v10.4: one chunk; B streams (+ static pair rows); L = 600
    slot = W.slot; negs = batch.negs if slot.negatives == 'cache' else None   # one shared prefetch (ghost included), one batch ahead
    pre = slot.prepass(batch, st, W, cfg)                               # aligned with frames; gaps folded (v10.3-6)
    if slot.kind == 'family':                                           # run-level flag: no branch on data
        rows = batch.with_pair_rows(negs, slot.pair_rows, aligned=True) # pair windows on frames 300-599, 7 warm-up frames before
        outs, auxs, st = slot.run_chunk(rows, st, W, cfg)               # family_loop, or a block scan with W.keep.flags_block (v10.4-5)
    else:
        outs, auxs = [], []
        for t in range(batch.L):                                        # map path: v10.1's map_step, head inside it
            s = batch.sched(t, pre)
            if s.any_gap:                                               # v10.4-2: host integer; the map's absence step first
                st = W.map_gap_substep(s.gap_mask, batch.Delta(t), st, W, cfg)
            (cd_her, mu, var), st = map_step(batch.frame(t), s.cleared(), st, W, cfg)
            outs.append((mu, var)); auxs.append(W.second.aux_out(st))  # second bases run SecondBase.forget in their gap sub-step
        auxs = stack(auxs)
    L = W.L_pred(batch.main_rows(outs), batch.targets, batch.valid, cfg.p3_form) + W.b_vib * W.vib_kl()   # pair rows never in L_pred
    terms = slot.score(auxs, batch.chunk_view(), st.carry, negs)      # declared terms; none rewards his expressions
    for name in terms: L = L + W.term_weight(name, cfg) * terms[name]
    st = st.replace(carry=slot.carry_out(auxs, st.carry))
    return L, tree_map(sg, st)                                          # detached between chunks; resets only at a life's birth

def family_loop(slot, batch, st, W, cfg):                               # Family.run_chunk's default (v10.4)
    outs, auxs, trk, drw = [], [], st.trk, st.act_draw                  # drw: past part for this frame, formed after t-1
    for t in range(batch.L):                                            # [B(+M*B), ...] per frame
        s = batch.sched(t)                                              # ticks, gap bits, pair flags, buffers (host)
        if s.any_gap and slot.gap_form == 'substep':                    # v10.4-2: the family's own absence step, masked per stream
            st = slot.gap_substep(s.gap_mask, batch.Delta(t), st, W, cfg)
        fr = batch.frame(t).with_keep(W.keep.serve(trk, slot.keep_lag)).with_ghost(batch.ghost(t))   # ghost [B, d_z], never rendered
        inp = fr.with_draw(W.acts.complete(drw, fr, cfg) if cfg.acts else drw)   # implied eps, a, a_tw (training: her frame-t reading)
        inp, st = slot.reenter(st.act, inp, st, cfg) if cfg.acts else (inp, st)  # the act rendered at t-1 re-enters
        so, st = ckpt(slot.step, every=slot.ckpt_every)(inp, s.cleared(), st, W, cfg)
        kf, trk = W.keep.flag_from_aux(so.aux, inp, trk)                # no grad
        if cfg.acts:                                                    # acts_forms(cfg) non-empty, guard hash and lineage checked
            st = st.replace(act=inp.act_draw.a)                         # rendered; re-enters at t+1. a_tw is never rendered
            drw = W.acts.draw(W.acts.typed(slot, so, st, cfg), cfg)     # ActReadable(s) only -> past part for t+1 (twin reader too)
        outs.append((so.mu, so.var)); auxs.append(so.aux)
    return outs, stack(auxs), st.replace(trk=trk, act_draw=drw)
```

The optimiser step is followed by `slot.after_backward(stats)` once per chunk (no gradient; buffers move only here). Every branch is on a run-level flag or a host integer.

### 2.5 The guard procedure v2 (harness; exempt; phase 0b; synthetic states)

```python
def guard_act_reader(slot, cfg, rng):                                   # v10.4-1
    for form in slot.acts_forms(cfg):                                   # empty => acts refused at configuration
        decl = slot.source_decl(form, cfg)                              # typed: source, realised, own_cf, prior her block
        with num.sg_transparent():                                      # identity in value, vjp and jvp (SgT)
            traced = draw_dependent_leaves(slot, cfg, rng, frames=20)   # forward tangent from her draw at a random t
            assert traced <= decl.source | decl.realised | decl.own_cf  # coverage: nothing untyped (non-vacuous)
            assert realised_paths_ok(slot, decl, cfg, rng)              # reenter off, own_cf frozen => realised leaves unmoved
            assert all(route_registered(l) for l in decl.own_cf)
            G = derive_group(decl, t3=decl.moment_prior_her_block)      # G_f from typed leaves; T3 mandatory with a her prior block
            cert = slot.cert(form)
            for cell in PULL_FLOOR_CELLS:
                for st in slot.synthetic_states(cfg, cell, rng, kinds=('random', 'early_life', 'near_rank_change')):
                    r = lambda x: slot.act_reader(form, x, cfg).payload
                    if cert == 'not_formed_with':
                        assert bit_equal(r(st), r(G.substitute(st, rng)))
                        assert traced_leaves(r, st).isdisjoint(decl.source)
                    else:
                        for g in G.sample(st, rng, n=8):
                            tol = max(slot.tol0(cfg), slot.leak_bound(st, g))   # > 1e-3 reported "near a rank change"
                            assert rel(r(g.apply(st)), r(st)) <= tol            # value
                            assert rel(jvp(r, st, g.tangent(st)), r(st)) <= tol # derivative, through every sg
                    log.guard(slot.name, form, cell, st.kind)
            ref = lambda x: slot.act_reader(slot.reference(form), x, cfg).payload
            for st in slot.power_states(cfg, rho=0.5, rng=rng):          # m4: declared her-his correlation
                assert median([rel(ref(g.apply(st)), ref(st)) for g in G.sample(st, rng, n=16)]) > 1e-2
        slot.register_guard_hash(form, cfg, decl)                       # ActReadable.guard_hash binds the declaration too
```

It reruns on every gate checkpoint of a family with a declared form (stored states) and before any second-wave act stage (B.3).

### 2.6 Phase 0a: V2.pk inside the one input stage (harness; CPU; once, before R's pre-fit)

`p0_input_stage` is v10.3 §2.6's with V2 replaced (V1, Q′, M2, M1 and δ unchanged; V1's spans are ER6 §3.1's).

```python
def v2_pk(I, c, rng, nb=1000):                                          # v10.4-7; per vendor; native 10-ms arrays (loader native=True)
    S = spans_his_only(I, min_s=1.0, her_off_pad=0.5, faces=True) & spans_listener_quiet(I, q=.95)   # ER2's and ER6's conditions
    def anchored(pairs):                                                # one anchor per span: its own syllabic peak
        out = []
        for x, y, i in pairs:                                           # her series, his series, interaction id
            r = xcorr(bandpass(x, 2, 8), bandpass(y, 2, 8), lags=range(-50, 51))   # 10-ms steps, +-500 ms
            l = argmax(abs(r))
            far = [abs(r[k]) for k in range(-50, 51) if 15 <= abs(k - l) <= 50]
            out.append(dict(i=i, l=l, sharp=abs(r[l]) - max(far), peak=abs(r[l])))
        return out
    real = anchored(pairs(I, S, c)); plac = anchored(pairs(I, S, c, his=placebo_same_vendor(I, S, rng, v1=True)))
    stab = lambda A: mean(mad([a['l'] for a in A if a['i'] == i]) <= 2 for i in ids(A))   # anchors within 20 ms per interaction
    bs = lambda A, f: boot_over_interactions(A, f, n=nb, rng=rng)        # 95 % interval
    L1 = (bs(real, mean_sharp).lo > bs(plac, mean_sharp).hi and bs(real, stab).lo > bs(plac, stab).hi
          and mean(a['peak'] for a in real) > .05)
    L2 = c == 'f0_st' and pitch_identity_at_anchor(I, S, real_anchors('energy_db'), plac_anchors('energy_db'), tol_st=.5, n=nb, rng=rng)
    L3 = level_shift_placebo(I, S, c, rng).ci_hi < -.10                  # ER6's suppression gate, lag-free
    diag = dict(sigma_100ms=er6_sigma(I, S, c, rng), pos50=er2_position(I, S, c, rng), a1_a4=accommodation(I, c),
                slow=comod_slow(I, S, c, lags=range(3, 31)), her_unlabelled_share=voiced_unlabelled(I, S))
    return (not (L1 or L2 or L3)), dict(L1=L1, L2=L2, L3=L3, **diag)    # kept?, printed diagnostics (read by nothing)
```

`pitch_identity_at_anchor` reads only spans whose `energy_db` sharpness exceeds the placebo's 95th percentile, at that span's anchor. Every threshold is engineering, pre-registered, never chosen by loss. Then, once: `materialise`, R's pre-fit, the readings cache, as v10.3.

### 2.7 Tests: new or changed in v10.4 (v10.3 §2.7 holds otherwise)

| Test | Content | Item | Phase |
|---|---|---|---|
| **`guard.act_reader`** v2 | §2.5 | v10.4-1 | 0b; gates |
| **`guard.source_coverage`, `guard.realised_paths`** | every draw-dependent leaf typed; realised leaves move only through `reenter` | v10.4-1 | 0b |
| **`num.sg_transparent_jvp`** | a jvp (and jacfwd) through a stopped linear map equals the map | v10.4-1 | 0a |
| **`slot.conform.gap_fold`** (amended) | the sub-step loop equals the unfolded absence rows, every family | v10.4-2 | 0b |
| **`acts.implied_eps_scope`**; `guard.act_draw_no_future` (past part) | the split | v10.4-3 | 0b |
| **`acts.twin_same_draw`, `acts.twin_unrendered`** | one ε; twin never rendered | v10.4-3 | 0b |
| **`acts.ghost_iid`, `acts.ghost_replay_exact`** | content-free key; exact replay | v10.4-3 | 0a |
| `slot.conform.keep_flag_family` (extended) | block flags equal frame flags | v10.4-5 | 0b |
| **`rp.recompute_equal`**, `rp.z_ring_causal`, `rp.gap_fold_equal` | the store's recompute; z causal; replay's gap hook | v10.4-6 | 0b |
| `p0.v2_pk` (the stage runs; diagnostics printed; the kept-column table hashed) | V2.pk | v10.4-7 | 0a |
| **`slot.conform.two_view_stack`** | stacked equals two calls | v10.4-8 | 0b |
| `names.aliases` (TC8 stop), `slot.conform.routes` (own_cf registered) | v10.4-9 | | 0a |
| **`rows.nr_not_drawn`** | no n.r./n.s. cell sampled; each printed | v10.4-12 | 0a |
| `guard.eval_unread` | no reader of an eval | v10.4-13 | 0b |
| **`nest.v17_1`** (three parts), `nest.departures`, `nest.es_on_er` (per ES owner) | v10.4-14 | | 0a / 0b |

**Nothing trains until phase 0a passes; no gate runs until its own 0b group passes.** These are code tests on synthetic tensors, not experiments.

## 3. Shapes, parameters, cost and memory

- **Parameters:** every v10 setting as v10 (≈ 0.70–1.28 M). **v10.4 adds none:** the declaration, the trace, the sub-step (each family's existing absence step), the draw record, the ghost, the block flags, the overwrite log, V2.pk and the registries have no parameters. Hosted families as filed: ER1 (owner's; the body, the four-head read), ER2 (owner's), ER3 ≈ 1.47 M, ER4 (owner's), J-tc-a ≈ 2.08 M; EQ2–EQ6 as v10.3.
- **State:** v10's per setting; per family as filed; the `ActDraw` record (≈ 3·d_act + 4 numbers per stream; + d_act with a twin); the ghost is an input, not state; ER4's overwrite log is a per-chunk training buffer, not state.
- **Inputs and outputs:** both people's 65 cleaned features and validity per 100-ms window (after the input stage with V2.pk), `inp.ghost` where declared; outputs (μ, σ²) per target person and horizon and, with acts, her typed act.
- **Compute per frame:** v10's (1.9–19 M multiply-adds forward, both seats), unchanged; per-frame families pay ≈ +2 % launches for gap sub-steps; a twin costs one more act-head pass (≈ 0.7 M MAC). **Every hosted family stays inside the 10-Hz live budget on the Mac** (`slot.conform.cost`).
- **Memory:** v10.4-10. **Disk:** ≈ 75–110 GB as v10.3.

## 4. Training data and objective (v10 §4 holds)

- **Data:** the Seamless Interaction **train** split: both people's 65 cleaned features and validity per 100-ms window (training/data/README.md and loader.py, for shapes only; no data opened), **after the one offline input stage** (V1, V2.pk, Q′), plus declared negative windows from the fp32 readings cache. Lives chained by the iterator; gaps follow the **synthetic gap law (labelled)**, one gap-blind definition per family, run by each family's own absence step on the frame after the gap.
- **Objective:** L_total = L_pred (the masked Gaussian NLL of both people's observed features at 2–30 s horizons; her targets from code°, his from code• under `strong`) + the VIB term + each setting's own learned-state terms + each slot's declared `score` terms (as v10.3, plus the hosted ER families' own: ER2's L_VAP and L_read; ER3's L_grow; ER4 none beyond L_pred; ER1 none beyond L_pred; J-tc-a's EQ6 terms and L_self on her own command). **The keep flag, the guards, the coverage trace, the draw record's bookkeeping, the ghost, κ̂, the dead time, the input stage, every evaluation and every log carry no gradient.**
- **No term rewards, scores or selects his expressions.** Likelihoods of both people's features, changes and voice activity; L_grow is a likelihood ratio of his record that pays equally for predicting that he will not change; L_self fits her own command.
- **Learned, not derived:** every rate, gain, key, lift, law, bet, tag, intake and act head is fitted to this objective; constants are labelled engineering or phase-0a measurements. **No named situation, behaviour or emotion category appears in any line, head, flag, slot, type, test, record or log name.** V2.pk's signatures are physical recording signatures (a co-modulation peak's sharpness and stability, pitch identity, a level gate), not acts.
- **Why this objective gives her state what the Principles ask:** v10 §4 holds (forecasting both people over 2–30 s from a state carried across gaps makes the state hold what of the lived past predicts each person's next minute; reading him through her own body map puts the other in her coordinates, Principle 3; no label enters, Principle 1). v10.4 adds that every family, including the four new fields, trains on the same cleaned inputs, the same absence handling (its own), the same draw timing, the same keep flag and one act-reader contract checked by a trace, so what differs between families in any comparison is the operation.
- **Batching:** chunks of 600 frames at B = 64 (or the slot's named condition); state detached between chunks with each slot's `carry`; reset only at a life's birth.

## 5. Recipe, gate, baselines (v10.3 §5 holds)

- **Gate:** 20 % of a full run per supported setting, after its 0b group; alive bands before Rule A; the hosted ER owners' alive conditions (ER1 per variable; ER2 L_read's balanced accuracy; ER3's null-drift probe) printed, their bars the owners'.
- **Baselines:** v10.3's, plus the ER owners': ER1 against its β = 0 twin (label: its body is untrained there, CCER2), `linear`, `untied`, EN4's J-b1; ER2 against M ≡ M₀ and EQ6 at equal state (V-T); ER3 against J-tc-inn and J-tc-inn + `free64` at equal state; ER4 against its age-0 corner, uniform replay, L-φ, L-χ and sham; J-tc-a against EQ6 main and J-ct-a.
- **Every comparison at one input stage (one hash) and one `qc.dead_time`.**

## 6. Comparison with existing operations (v10.3 §6 holds; what v10.4 adds)

- **Attention, SSMs (S4, Mamba), linear attention and fast weights (DeltaNet, GDN, Titans, TTT), gated cells (LSTM, GRU), memory networks (NTM, DNC), Kalman fast weights:** v10's comparison holds for the map family; each hosted family carries its owner's comparison and the critics' special cases (ER1 at β = 0 is one-minute causal attention; ER2 at M ≡ M₀ a VAP head on a gated linear recurrence; ER3 at λ_G = 0, B = 0, `null_view = full` is J-tc-inn plus inert numbers; ER4's age-0 corner a gated delta rule with multiple writes; EQ6 main ⊂ J-tc-inn ⊂ ER3).
- **The gap sub-step** is the irregular-time discretisation that continuous-time SSMs use (a zero-order hold over the elapsed interval, then the ordinary step); v10.4 makes each family's own form of it explicit instead of assuming a fold that only an affine diagonal step allows.
- **The traced source declaration** is information-flow (taint) tracking applied to a policy head's inputs: module libraries type shapes; actor–critic code stops gradients by convention; neither checks, by a trace, every path from an agent's own randomised act back into what its policy reads, and types each path as a regressor, lived data or a never-rendered counterfactual.
- **The counter-keyed ghost** is the counter-based RNG of parallel simulation (Philox; Salmon et al. 2011, from memory) used as a placebo arm whose draw is reproducible and content-free by construction.
- **Nothing in v10.4 can represent anything v10 could not;** it makes the comparison between operations fair, the act guard non-vacuous, and the new families trainable on one harness.

## 7. Ingredients, and what was left out (v10.3 §7 holds; additions)

**Added ingredients (engineering):**
- **Taint tracking by forward tangents** (the jvp form of v10.3-1, CCER1 ER5-m3), with a typed partition of paths (CCER1 ER5-m2; CCEP3's realised-data ruling).
- **Peak-anchored lag statistics against a placebo pairing** (CCER1 ER2-S1; ER2 §4.3 through the field's accommodation literature, Levitan and Hirschberg; ER6 §3.2's placebo through EQ4 and CCEQ1).
- **Counter-based random numbers** (from memory; CCER2 item 4).
- **Irregular-time zero-order holds** (through ER2, ER3, EQ6 and the X-files' clocked-decay ingredient as each owner cites it; CCER2 O-1).
- **X-files through their owners:** v10's list (op-round-EA/X1–X3), plus ER1–ER4 and ER6 as each file cites them (research/keramati-gutkin-2014-homeostatic-rl.md, research/sterling-2012-allostasis.md, research/kumaran-2016-cls-updated.md, the VAP paper through ER2 and CCER1).

**Left out:**
- any change to a display;
- any value, line or price of ES2–ES6 (each is [P-ESn]);
- J-allo-a's own declaration (ES2's; v10.4-4 states only what the harness will check);
- every ER owner's choices inside its file (ER1's full-step arm or wording, ER2's step bound form, ER3's ω_max, ER4's narrowed price, ER6's J-ct-a ghost form);
- any κ̂ presented as measured;
- any join of this file's own.

## 8. What could reach Claude

Nothing. No line, head, act, twin, ghost, draw record, reading, keep flag, slot state, score term, bank, projection, tag, store item, body value, κ̂, guard result, trace, lineage record, dead time, debleed coefficient, kept-column table, evaluation or checkpoint choice produces text or enters a prompt (`guard.no_prompt`). **No fixed text for Claude is proposed.** Every route to the forecast handle is guarded (B.7).

## A.10 The slot contract v10.4 (v10.3's table holds; changed and new items)

| # | Item | What the slot must give (v10.4 changes in bold) | Test |
|---|---|---|---|
| 2 | Protocol | v10.3's; **`source_decl`, `gap_form`, `gap_substep`, `power_states`, `lr_groups`, `evals`; `SecondBase.forget` with gap arguments** | `slot.conform.protocol`, `signature` |
| 4 | Time | **the family's own absence step under `substep`, or the affine fold** | **`slot.conform.gap_fold`** (amended) |
| 5 | Validity and body map | **the stored features after V2.pk** | `fair.same_inputs`, `p3.debleed_offline`, `p3.debleed_bound` |
| 9 | Routes | **an act reader is admissible only under v10.4-1: a traced, typed, covering declaration; G_f derived; T3 mandatory with a her prior block; certificate (a) or (b); `own_cf` registered** | **`guard.act_reader` v2, `guard.source_coverage`, `guard.realised_paths`** |
| 10 | Memory | v10.3's; **ER rows; the store's overwrite log** | `mem.pair_conditions`, **`rp.recompute_equal`** |
| 11 | Price | **second views booked L unless stacked** | `kappa_shares`, **`two_view_stack`** |
| 19 | Acts | **past and implied parts; twin at the same ε; ghost from the iterator** | **`acts.implied_eps_scope`, `acts.twin_*`, `acts.ghost_*`** |
| **21** | **Draws (new)** | **n.r. and n.s. cells declared; never drawn; tied rows drawn jointly** | **`rows.nr_not_drawn`** |
| **22** | **Evaluations (new)** | **declared streams and strata; read by nothing** | **`guard.eval_unread`** |

---

# §B. Harness v18 (exempt from the count)

v18 is ER5's v17 with every ER-critic objection to the harness repaired, the ER blocks booked, the critics' sets re-summed on CCEQ2's one κ footing, and bound to code base v10.4. **It decides no operator switch, chooses no training set, ranks no set, and proposes no fixed text for Claude.** The final training set is the operator's (brief.md S0, Q16). Every section of v17 not amended here holds.

## B.0 What v18 changes from v17, in one list

1. **The decision-ready table re-sums the ER critics' sets** (CCER1's R1–R3 and four scale rows; CCER2's L1–L3; CCER3's set, its four variants and three scale rows), which reduce to **eleven distinct sets and seven scale rows**, on CCEQ2's κ footing per card, with the L-heavy column and the sensitivities beside; **none ranked** (B.1).
2. **The ER blocks booked** (B.2) at the owners' figures as corrected by CCER2, net of phase 0.
3. **V2.pk, the gap sub-step, the draw record v2 and the ghost** in the run order (B.3).
4. **The act-reader contract v2** in every gate prerequisite with acts (B.4).
5. **Registries** (B.6, B.7) with O8–O11, O7-9…O7-12 and the alias stop.
6. **B.10 with table F as the ER columns** (four corrections; the drawing rule; `floor_reach`), and an ES column pending.
7. **The cut rule's picks recounted with the ER critics**, labelled (B.9).
8. **The kept-column table for V2.pk** (B.12).

## B.1 The decision-ready table: the ER critics' sets (none ranked, none chosen)

**Columns.** *Data-centre*: A100-80G-class GPU-h, central, net of phase 0, on v15's footing (R once, H\*_gate once, the readings cache 0.75 once). *Home days at κ 1.3 / 1.6 / 2.0*: the planning columns. **4090 and 3090**: home hours and days on **CCEQ2's one footing** (v10.2's type priors × each owner's time shares): anchor, EN2 and g3 1.42 / 1.87; EQ2 memory 1.24 / 1.62; EQ2 acts 1.34 / 1.85; EQ6 1.10 / 1.54; cache 1.80 / 2.35; **ER1 1.67 / 2.15 (acts 1.29 / 1.67); ER2 1.16 / 1.68; ER3 1.10 / 1.54 (v10.4-8's rule); ER4 1.26 / 1.64; J-tc-a 1.15 / 1.61**. *L-heavy*: CCEQ2 O-4's sensitivity (ER1 1.55 / 1.95; ER1 acts 1.10 / 1.30; ER2 0.95 / 1.23; ER3 0.97 / 1.17; ER4 1.11 / 1.31; J-tc-a 1.00 / 1.22; others as v17). **None of these κ̂ is measured; phase 0a's profile replaces every home column.** Arithmetic in /tmp/claude-0/ES1/sets.py (private, not evidence; it reproduces CCER2's L1–L3 and CCER1's R1–R3).

**Blocks** (net): anchor 146.9; EN2 lean 20.75; g3 3.9; cache 0.75; EQ2 memory 25.45 and acts 8.5; **EQ6 lean 15.7** (ER6's +10 %); **ER1 lean 12.7** (net; 13.1 gross); ER1 acts adder 4.2; **ER2 8.90 with EQ6 in the set** (10.26 stand-alone); **ER3 adder 10.4** on a set holding EQ6; **ER4 lean 31.9**; **J-tc-a adder 10.3**.

**Label, printed above this table and wherever it is quoted (CCEQ3 item 6, kept):** "**The cut order applies only inside a set the operator has chosen, on an overrun the operator has accepted. It never selects, ranks or proposes a set. The order of rows below follows the critics' files, not any preference.**"

| Set (not a ranking) | Critic who named it | Blocks | Data-centre | Home days at κ 1.3 / 1.6 / 2.0 | **4090: h; days** | **3090: h; days** | L-heavy days 4090 / 3090 |
|---|---|---|---|---|---|---|---|
| **W1** | CCER1 R1 | anchor, EN2, EQ6 + cache, ER3 | **194.50** | 10.54 / 12.97 / 16.21 | 268; **11.2** | 355; **14.8** | 8.9 / 10.4 |
| **W2** | CCER1 R2 | W1 + EQ2 memory + acts | **228.45** | 12.37 / 15.23 / 19.04 | 311; **13.0** | 412; **17.2** | 10.4 / 12.2 |
| **W3** | CCER1 R3 (= v17's V2 at EQ6 15.7) | anchor, EN2, EQ2 memory + acts, EQ6 + cache | **218.05** | 11.81 / 14.54 / 18.17 | 300; **12.5** | 396; **16.5** | 9.9 / 11.7 |
| **W4** | CCER2 L1 | anchor, EN2, EQ6 + cache, ER2 | **193.00** | 10.45 / 12.87 / 16.08 | 267; **11.1** | 354; **14.8** | 8.8 / 10.4 |
| **W5** | CCER2 L2 | anchor, EN2, EQ6 + cache, ER1 | **196.80** | 10.66 / 13.12 / 16.40 | 278; **11.6** | 367; **15.3** | 9.3 / 11.0 |
| **W6** | CCER2 L3 | anchor, EN2, EQ6 + cache, ER1, ER2 | **205.70** | 11.14 / 13.71 / 17.14 | 288; **12.0** | 382; **15.9** | 9.6 / 11.4 |
| **W7** | CCER3 | anchor, EN2, EQ6 + cache, g3, ER1 | **200.70** | 10.87 / 13.38 / 16.73 | 283; **11.8** | 374; **15.6** | 9.4 / 11.2 |
| **W8** | CCER3 variant | W7 + ER1 acts adder | **204.90** | 11.10 / 13.66 / 17.07 | 289; **12.0** | 381; **15.9** | 9.6 / 11.4 |
| **W9** | CCER3 variant | anchor, EN2, EQ6 + cache, g3, ER4 | **219.90** | 11.91 / 14.66 / 18.32 | 302; **12.6** | 399; **16.6** | 10.1 / 11.9 |
| **W10** | CCER3 variant | W7 + ER4 | **232.60** | 12.60 / 15.51 / 19.38 | 324; **13.5** | 426; **17.8** | 10.9 / 12.9 |
| **W11** | CCER3 variant | W8 + ER4 | **236.80** | 12.83 / 15.79 / 19.73 | 329; **13.7** | 433; **18.1** | 11.1 / 13.1 |
| *for scale* s1 | CCER1 | W1 + ER1 | 207.20 | 11.22 / 13.81 / 17.27 | 289; 12.1 | 383; 15.9 | 9.7 / 11.5 |
| *for scale* s2 | CCER1 | W1 + J-tc-a | 204.80 | 11.09 / 13.65 / 17.07 | 280; 11.7 | 372; 15.5 | 9.3 / 11.0 |
| *for scale* s3 | CCER1 | W1 + ER2 | 203.40 | 11.02 / 13.56 / 16.95 | 278; 11.6 | 370; 15.4 | 9.2 / 10.9 |
| *for scale* s4 | CCER1; CCER2 | anchor, EN2, ER4 | 199.55 | 10.81 / 13.30 / 16.63 | 278; 11.6 | 366; 15.2 | 9.2 / 10.8 |
| *for scale* s5 | CCER3 | anchor, EN2, EQ6 + cache, g3, ER2 | 196.90 | 10.67 / 13.13 / 16.41 | 273; 11.4 | 362; 15.1 | 9.0 / 10.6 |
| *for scale* s6 | CCER3 | the same with ER3 | 198.40 | 10.75 / 13.23 / 16.53 | 274; 11.4 | 363; 15.1 | 9.0 / 10.6 |
| *for scale* s7 | CCER3 | the same with J-tc-a | 198.30 | 10.74 / 13.22 / 16.53 | 274; 11.4 | 363; 15.1 | 9.1 / 10.7 |

**Sensitivities (beside, not in the sums):** ER3's adder +1.7 for ω_max and the two split cells (CCER1) and −0.9 if its views are stacked (CCER2): net +0.8 on W1, W2, s1–s3, s6 (≤ 0.05 day). The gap sub-step: ≈ +2 % on per-frame blocks (EQ2, EQ6, ER2, ER3, J-tc-a, ER4): ≤ 0.1 day per set. ER4's overwrite log moves memory, not hours. CCER3's own figures used EQ6 14.96 and ER1 13.1 (its W7 200.36); on this footing W7 is 200.70.

**What v18 adds to any set:** nothing booked beyond these blocks. The input stage with V2.pk (≈ 0.1–0.3 data-centre-equivalent, CPU), `qc.dead_time`, the guard and trace runs and v10.4's tests sit inside H10's allowance. **[P-ESn] blocks are not in any set until filed**; a set holding ER1, ER2, ER3, ER4 or J-tc-a is priced at the ER filing and shows "[P-ESn] pending" for the ES file that deepens it.

**What each set trains, gates and draws** (facts from the files; none chosen):

| Set | Trained to full runs | Gated only | Rows drawn beyond the shared ones | Not in the first wave |
|---|---|---|---|---|
| W1 | map family, EN2, EQ6, ER3 | EQ6's and ER3's arms (`null_view`, the split cells) | EQ6's `nonarrival` (his mark only); ER3's bank not separable from `omission.stings` (printed) | acts; ϑ_N with an argument; replay; body |
| W2 | W1 + EQ2 memory and acts | + EQ2's span cells | as W1; EQ2's act rows | ϑ_N with an argument; replay; body |
| W3 | map family, EN2, EQ2 memory and acts, EQ6 | EQ2 span cells; EQ6's arms | EQ6's `nonarrival` | ER families |
| W4 | map family, EN2, EQ6, ER2 | ER2's gate cells (V-T borrowed from EQ6) | EQ6's `nonarrival`; ER2's "moves" and his-part drain n.r. (not drawn) | acts; body; replay |
| W5 | map family, EN2, EQ6, ER1 lean | ER1's arms | ER1's n.r. cells not drawn; ϑ_N site with **no effect** (no acts; label) | acts; replay |
| W6 | W5 + ER2 | as W4 and W5 | as W4 and W5 | acts; replay |
| W7 | as W5 + g3 | g3; ER1's arms | as W5 | acts; replay |
| W8 | W7 + J-allo-a | + J-allo-a's gate | ϑ_N drawn with an argument (proxy on Seamless) | **configurable only when [P-ES2] files the declaration (v10.4-4)** |
| W9 | map family, EN2, EQ6, g3, ER4 | ER4's lesion cells | **the joint (absence flow, `gap_replay`) draw; `floor_reach` ½ / ½ where a floor is drawn** | acts; body |
| W10, W11 | W7 / W8 + ER4 | as W7 / W8 and W9 | as W7 / W8 and W9 | W11 as W8 |

**Reading the tables (facts, no ranking).**
- **Eleven distinct sets cover every ER critic's proposal**; CCER1's R3 is v17's V2 at ER6's EQ6 figure. At κ 1.6 they take **12.87–15.79 days**; on the one footing **11.1–13.7 days on a 4090 and 14.8–18.1 on a 3090**; under the L-heavy sensitivity 8.8–11.1 and 10.4–13.1 days. The anchor dominates every sum.
- **Only W2, W3, W8 and W11 hold an act head;** W8's and W11's are configurable only after [P-ES2]. ϑ_N has an argument only in W8 and W11. Replay is in W9–W11 only.
- **Each ER block adds 0.5–0.9 day on a 4090 except ER4 (1.7 days)** (CCER2 §8).

## B.2 Blocks on the ER files (data-centre, central (low–high); net of phase 0)

| Block | v17 | **v18 (ER)** | κ̂ one footing 4090 / 3090 | L-heavy 4090 / 3090 | Source |
|---|---|---|---|---|---|
| H10 harness items | as v17 | unchanged; **plus V2.pk (CPU, 0.1–0.3), the trace and v10.4's tests** inside its allowance | map | — | v10.4 |
| EQ6 lean | 14.96 | **15.7** (ER6's +10 % merged rows) | 1.10 / 1.54 | 0.97 / 1.17 | ER6 §4.5 |
| EQ5 lean; gates | 50.9 / 38.9; 14.3 / 9.9 | **40.8 net launch footing; gates 10.4** | 1.25 / 1.65 | 1.11 / 1.36 | ER6 §2.5; CCER2 |
| **ER1 lean** | — | **12.7** (9.3–17.3); 13.1 gross | 1.67 / 2.15 | 1.55 / 1.95 | ER1 §9; CCER2 |
| ER1 acts adder (J-allo-a) | — | 4.2 (3.0–6.0); **needs [P-ES2]** | 1.29 / 1.67 | 1.10 / 1.30 | ER1 §9 |
| **ER2 lean** | — | **10.26** (7.7–15.0) stand-alone; **8.90** with EQ6 | 1.16 / 1.68 | 0.95 / 1.23 | ER2 §7.3 |
| **ER3 adder** (with EQ6) | — | **10.4** (8–13.5); ≈ 9.5 stacked; +1.7 for ω_max and split cells; stand-alone 14.35 | 1.10 / 1.54 | 0.97 / 1.17 | ER3 §10.3; CCER1; CCER2 |
| **ER4 lean** | — | **31.9** (20.3–51.0) | 1.26 / 1.64 | 1.11 / 1.31 | ER4 §10.3 |
| **J-tc-a adder** (with EQ6) | — | **10.3** (7.5–13.9); one-seed 5.7 | 1.15 / 1.61 | 1.00 / 1.22 | ER6 §5.5; CCER2 |
| other v17 blocks | — | unchanged | as v17 | as v17 | v17 |
| [P-ES2] … [P-ES6] | — | owners' when filed | owners' | owners' | — |

## B.3 Run order (v17 B.3 holds; changes)

1. **Phase 0a:** the input stage with **V2.pk** on native arrays (replacing the interim V2); outputs frozen with R's hash; then `materialise`, R's pre-fit, the readings cache. **`nest.v17_1` (1)**, `num.sg_transparent_jvp`, `acts.ghost_iid`, `acts.ghost_replay_exact`, `names.aliases`, `rows.nr_not_drawn`; `perf.*` as v17, plus the stacked-view and overwrite-log variants (timing-chosen).
2. **Phase 0b, field by field:** each slot's conformance group with v10.4's tests; **`guard.act_reader` v2 with coverage and `realised_paths` in every group with a declared act form**; `slot.conform.gap_fold` for every family; `nest.v17_1` (2); `acts.implied_eps_scope`; the twin tests in a group with a twin; `rp.recompute_equal` for ER4.
3. **Gates:** v17's rules; `guard.act_reader` reruns on every gate checkpoint of a family with a declared form; `mem.reserved` before ER1's acts gate.
4. **Freeze 2, per slot:** as v17.
5. **Second wave:** v17's order; **J-allo-a not before [P-ES2] files and its declaration passes**; **EQ5 with acts not without T3**; no ES family before its owner files and its 0b group passes.

## B.4 Gate prerequisites per field (v17 B.4 holds; additions)

- **Every slot:** v10.4's conformance group; `gap_fold` at its declared `gap_form`.
- **O6 (EQ5) with acts:** T3 (ER6's partialled prior) mandatory; `guard.act_reader` (b) v2 with power states.
- **O7 J-tc-a:** `guard.act_reader` (a) v2 with the declaration of v10.4-4; `guard.tca_one_way`; `p3.tc_a_state`; `tc.draw_ghost_null`; `acts.ghost_*`; `tc.draw_as_ghost` printed beside results.
- **O8 ER1:** ER1's §8 list; with acts, [P-ES2]'s declaration, `acts.twin_same_draw`, `acts.twin_unrendered`, `guard.allo_no_drive_grad_to_act`, `allo.records_lived`.
- **O9 ER2:** ER2's `vap` group; `keep_flag_family` (block); `vap.no_turn_fields`; the per-vendor `vad_live` print.
- **O10 ER3:** ER3's `er3` group; `two_view_stack` if stacked; `guard.er3_grow_no_act`; the training-stream probe.
- **O11 ER4:** ER4's `rp.*` group; `rp.recompute_equal`; `rp.z_ring_causal`; the joint draw's `rows.nr_not_drawn` cells.
- **[P-ESn]:** the owner's list plus v10.4's group, before any gate.

## B.5 `own.time` (v17 B.5 holds; the stance column with the ER slots)

| Slot | Absence-flow stance (placement fact; settable live; no default) | Placement facts printed beside |
|---|---|---|
| EQ slots | as v17 | as v17; **every per-frame family's absence step now runs as a sub-step on the frame after the gap (v10.4-2)** |
| [P-ER1] | **both** (the body relaxes toward the gap's h* under "moves", held under "only fades") | **"after an absence her recall still holds the last minute before it, whatever the absence flow; only the body moves or fades"** (CCER3); what an absence does to load is learned on synthetic gaps only |
| [P-ER2] | **only fades**; "moves" n.r. on this slot, not drawn | h and M decay by the clocked rate; no outcome paired across a gap |
| [P-ER3] | **only fades** | the bank fades toward log ω (a fresh start); no bet on gap frames |
| [P-ER4] | **both, via `gap_replay` (joint draw)** | "moves" on this slot means replay over the absence within the budget; (moves, 0) and (only fades, > 0) n.r., not drawn |
| [P-ER6] J-tc-a | **only fades** | EQ6's; no draw on gap frames |
| **`gap_replay` sub-row** | **"[P-ER4] implements it, tied to the absence flow on that slot (two cells n.r.); drawn only on that slot"** (CCER3 correction 2); no default | — |
| [P-ESn] | owners' | — |

## B.6 Rule A v18 (v17 B.6 holds; changes)

- **Engineering, never Rule A:** v17's list plus v10.4-9's additions (V2.pk and its thresholds; `gap_form`; ρ_pow; the ghost's generator; `lr_groups`; the ER owners' engineering constants; ω_max when filed).
- **Reported arms (split, never pooled):** v17's plus ER3's `null_view` and `bank_outcome = types_given_change` (never reported against `omission.stings`); ER1's `incentive`, `untied` and, if filed, `full_step`.
- **Never in Rule A:** v17's list plus every evaluation of v10.4-13, `allo.his_share`, `rp.keep_reach`, `rp.key_drift`, the V2.pk diagnostics.

## B.7 Route registry (v17 B.7 holds; added and changed)

Each route carries "encodes no act path; broader than off; not the record's direct-effect form", unless stated, and its guard.

| Route | What it is | Guard | Status |
|---|---|---|---|
| **O7-9** (reworded) | the draw-minus-ghost contrast: an estimate of her draw's effect on when he changes; read only by her forecast of him and her law of his timing (h), never by her code, act head, law, marks, a row, a loss or a default; shown at most to the operator as context, beside `seek.forecast` | `guard.act_reader` (a), `guard.tca_one_way` | registered |
| O7-10 | his realised response to her rendered acts, in his rows and his inputs: data, not an estimate; size printed (`tc.draw_lift_sensitivity`) | `guard.realised_paths` | registered |
| O7-11 | a checkpoint whose lineage held an unmasked act reader, or any tc checkpoint of another source: no act head | taints | registered |
| **O7-12** (new) | the ghost rows: a never-rendered draw of her own act head, written into 𝓗; read only by h; never rendered; never read by an act, a row, a loss or a default; certificate (a). **Exact placebo live only** | `own_cf` registration; `acts.ghost_*`; `tc.draw_ghost_null` | registered |
| **O8-1 (ER1-1)** | her act head reads cd_her, whose recall weights value remembered joint moments by their learned outcome on her body: **his realised response, data, not an estimate; broader than off in nothing; the record's "off" not written** | `guard.allo_no_act_in_salience`, `allo.records_lived`, `guard.allo_no_drive_grad_to_act` | registered |
| O8-2, O8-3 (ER1-2, ER1-3) | his modelled body biases only o^him; her re-entered act fills her own body (outside ϑ_N) | ER1's guards | registered |
| **O8-4** (reserved) | the need-free twin written into her ring record (`own_cf`) | named by [P-ES2] | reserved |
| O9-1 … O9-6 (VP1–VP6) | ER2's (VP5 to the operator as context at most; VP6 the phase-0a measures, read by nothing) | ER2's guards | registered |
| **O10-1 … O10-3** (TC9–TC11) | ER3's bank, bets, null view (TC9 to the operator as context at most; S5 judged by its instrument, never by the bank) | ER3's guards; `guard.er3_grow_no_act` | registered; **alias to O7- stops at TC8** |
| O11-1 … O11-5 (RP1–RP5) | ER4's (RP1 a constructed item, guarded by `rp.items_lived`; RP5 his realised response, data) | ER4's guards | registered |
| [P-ES2] … [P-ES6] | owners' (e.g. J-tc-a-e's bank in 𝓗; a need-conditioned replay's body tag) | the owners' and the join fences | reserved |

## B.8 Fidelity table (v17 B.8 holds; rows changed or added)

| Row | v18 entry |
|---|---|
| acts on slots | **an act head reads only an `ActReadable` whose family passed v10.4-1's traced declaration and certificate on a checkpoint whose lineage allows the form**; each act route labelled by its certificate; **"certificate (b) is weaker than (a): it removes what her keys linearly explain, not her keys"** |
| act timing | "her draw for frame t has a past part formed at t − 1 and an implied part: **in training her recorded deviation at t (teacher forcing); live a random draw**"; "her need-free twin uses the same draw and is never rendered" |
| **ghost (new)** | "**a never-rendered draw from a counter-keyed generator; an exact placebo live only; on Seamless the draw-minus-ghost contrast is not null-centred even at keep off**" |
| **gaps (new)** | "each family's own absence step runs on the frame after a gap; no real frame is dropped" |
| **input stage** | v17's D171 and door labels; **"V2.pk removes a voice column only where co-modulation with the partner's same column is sharp and stable at each stretch's own peak, or his pitch appears in her silent channel at that peak, or a suppression gate shows, each beyond a placebo pairing; a removed column may still have carried some genuine vocal accommodation, which is then not seen on that vendor; removal is whole-column for both seats, so her own column is no longer a target there"** |
| **[P-ER2] inputs** (CCER3 correction 1) | "**[P-ER2]'s inputs include `vad_live` and `energy_db`; a removed column also leaves L_harness's voice target on that vendor; its L_VAP target (`speech`) is not a voice column**"; L_VAP per vendor, never pooled across a removal |
| [P-ER1] ϑ_N | "**without the acts adder the site exists but has no effect; a set with ER1's lean alone trains no ϑ_N contrast**" (CCER3) |
| [P-ER4] | "erase in the map; earlier moments retained in the store may be rewritten by replay"; "S6 lesion at gate scale tests specificity within sessions and synthetic lives, not months"; "γ_u and N: engineering, not a level of the floor, `mourn.drains` or `ache.ages`" |
| [P-ER3] | "evidence against predictive independence … never causal"; "validity relative to a learned null" |

## B.9 Cut rule (v17 B.9 holds; the ER critics' picks counted; labelled)

**Label, printed above the counts and wherever the cut order appears:** "**The cut order applies only inside a set the operator has chosen, on an overrun the operator has accepted. It never selects, ranks or proposes a set. The pick counts below are an illustration of the rule, not inputs to any choice.**"

Picks across CCER1–CCER3 (a critic counts once per block if any of its proposals holds it; a printed variant or scale row counts as an alternative, not a pick):

| Block | Picks |
|---|---|
| anchor; EN2 lean; EQ6 lean; cache | 3 each |
| ER1 lean | 2 (CCER2 L2/L3; CCER3) |
| EQ2 memory; EQ2 act adder | 1 each (CCER1 R2/R3) |
| ER3 adder | 1 (CCER1 R1/R2) |
| ER2 | 1 (CCER2 L1/L3) |
| g3 | 1 (CCER3) |
| ER1 acts adder; ER4; J-tc-a; EQ3; EQ4; EQ5 | 0 (variants and scale rows only) |

Under this count, inside a chosen set on an accepted overrun, the order would be: zero-pick blocks; one-pick blocks (the act adder before the memory it needs); ER1 lean; then EQ6, EN2; the anchor never. A block is never cut before it is in a set. **[P-ESn] blocks enter the count only when filed.**

## B.10 Configuration table v18 (one row per switch; nothing decided)

**Columns:** switch; the v18 entry; **the EQ slots: v17's entries hold** (one column here, with v18's changes); **one column per ER slot, filled from table F (CCER3 §3.5) with its four corrections and the other ER critics' labels, marked [CCERn]**; and one column for the ES slots (pending). **No row has a default, and no row is labelled "chosen".** (n.r. = not representable; n.s. = not separable; every n.r./n.s. cell is not drawn on its slot and is printed, v10.4-12.)

| Switch | v18 entry | EQ slots (v17 holds; changes) | [P-ER1] `allo` | [P-ER2] `vap` | [P-ER3] `er3` | [P-ER4] replay | [P-ER6] J-tc-a | [P-ESn] |
|---|---|---|---|---|---|---|---|---|
| **No-place list** | v17's list; `rows.no_place` reruns on every filed slot | as v17 | no place; `bond.any` context note; **`attn.feeds`: a his-half mask on MLP_k's input would be its place, not written** [CCER3] | no place | no place; nothing releases (`detach`) | no place | no place; no row reads draw or ghost rows | pending |
| **`ache.ages`** | "no place in every host and slot" | as v17 | no place (the drive reads present and anticipated state, never a deficit's age) | no place | no place | no place | no place | pending |
| **Erasing or overlaying; `cause_birth`, `write_depth`** | v17's | as v17 | erase (FIFO; relaxation) | erase only | erase only | **"erase in the map; earlier moments retained in the store may be rewritten by replay"**; strict erase n.r. (would need target-keyed eviction, a G1 break) [CCER3] | erase only | pending |
| **The joint (pull, floor) row** | v17's; "a life is born at its population or birth point whatever the pull; the pull is relaxation only; 'pull off' is not 'no prior'" | as v17; **O6 with acts: T3 mandatory, so the her block of the population prior is partialled** | do not reach; all cells the same state (n.s.; not drawn) | all cells; (off, > 0) → the population head | table all cells; bank n.s. ("evidence never inherited") | (off, > 0) n.r. (not drawn); **`floor_reach` (placement fact, CCER3 correction 3): "on a replay host the floor's rate can act on the map only, or on the map and the store's replay propensity; both are drawn; under 'map only' the floor's level does not bound how long a stored moment can still rewrite her map (replay after an absence can restore what the floor faded), so results under 'map only' are not reported as the floor's effect"** | all cells; birth at C̄₀ | pending |
| **`seek.forecast`**; L27's handle note | v17's sentence; **every act route admitted only by v10.4-1's traced contract, which is a guard, not a level; neither certificate, the trace nor `realised_paths` decides it** | as v17 | ER1-1 (O8-1) realised class [CCER3]; ER1-2, ER1-3 guarded; **fence on drive gradients**; acts only after [P-ES2]'s declaration | VP1–VP6 (O9-); no act path; direct effect not computed | TC9–TC11 (O10-); L_grow fence; no act head on any er3 checkpoint | RP1–RP5 (O11-); no act path | **O7-9 to O7-12; "an estimate of when her draw moves him is part of her state, read only by her forecast of him and her law of his timing (h), never by her code, her act head, her law, her marks, a row, a loss or a default; no act is chosen by it" (certificate (a))** [CCER3] | pending |
| **`own.time`** | v17's rows; stance column B.5 | as v17 | body both; ring held (label) | only fades; "moves" n.r. | only fades | both, via `gap_replay` (joint draw) | only fades | pending |
| **`gap_replay` sub-row** | **"[P-ER4] implements it, tied to the absence flow on that slot (two cells n.r.); drawn only on that slot"** | no family implements it | — | — | — | joint draw (B.5) | — | pending |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | "a drain's destination never depends on the pull row" | as v17 | full: ring records dead, body not drained; **his-only n.r. (not drawn); the his-half mask (m• ← 0 on every ring record) offered, not chosen** [CCER3] | M → M₀; his part n.r. (the tilt is joint) | C → C₀, 𝓜 → 0; both scopes drain the bank | M → M₀, store emptied; his-only masks his rows | C → C₀ with draw and ghost rows | pending |
| **`omission.stings`** | v17's; results of different families' rows never pooled | as v17 | n.r. | written by construction (n.s.); hers outside | **drawn row (table) + the bank pays on his no-change at every level (n.s.); `bank_outcome = types_given_change` offered, not chosen** [CCER3] | n.s. (a residual on replay) | his mark only, timed by S^χ• | pending |
| **`attn.feeds`** | v17's label | as v17 | no place; site described (the his-half mask), not written | no place | no place | no place | no place | pending |
| **K4, readings, K4b; K9/Q36; `send_snippets`; habit exponents** | shares (0.4, 0.2, 0.4); word clause at 1; (iii) two forms; **K4 acts on the kept columns after V2.pk**; per-vendor label | as v17 | met | met; word clause via the speech target | met | met on every replay | met; per vendor | pending |
| **The singular evening; `keep_singular`; keep criterion** | the owners' G5 lines verbatim | as v17 | `reader_only`; levels n.s.; G5 line; `keep_singular` n.r. | ς in the write; `dilute` separability logged | table only; the bank has no write weight | **π_j placement (n-fold propensity and retention, never permanence); `rp.keep_reach` logged** [CCER3] | as EQ6, h^χ | pending |
| **ϑ_N** | site as v15 | no site on any EQ slot | **site: the ring record of her act's moment; no level; live only with the acts adder (J-allo-a, after [P-ES2])** [CCER3] | no site | no site | no site | no site | pending |
| **Principle 3 (decided; recorded decision point)** | `strong` live with D19 in EN2's form; `complete` booked beside, labelled broader, unranked; inputs cleaned once offline by V2.pk | as v17 | `strong` live; `guard.allo_p3`; seat symmetry | **`p3.her_state[vap]`; "[P-ER2]'s inputs include `vad_live` and `energy_db`; a removed column also leaves L_harness's voice target on that vendor; its L_VAP target (`speech`) is not a voice column"** [CCER3 correction 1] | `p3.her_state[er3]` | `p3.her_state[replay]` at every cell | `p3.tc_a_state` | pending |
| **Drawing** | **every n.r./n.s. cell not drawn on its slot and printed; tied rows drawn jointly; never pooled across slots** [CCER3 correction 4] | EQ4's and EQ6's "moves", EQ4's dilute | his-only drain; pull/floor cells | "moves"; his-part drain | — | (off, > 0); the two tied cells | — | owners' |

## B.11 Logs (v17 B.11 holds; added; all decide nothing)

| Field | Logs |
|---|---|
| guards | per family and form: the traced draw-dependent leaves and their types; `realised_paths` margins; the power check's median margin per power state |
| acts | the draw record's validity share; the implied ε's PIT per stream (`acts.implied_pit`); the twin's share of frames with a ≠ a_tw |
| gaps | per family, the share of frames running a sub-step; streams with a gap per batch |
| input stage | V2.pk's statistics per (vendor, column): anchored sharpness and stability with placebo intervals, L2 shares, L3 d̂, the anchors' median against ô where M2 measured it; ER6's Σ_c; ER2's position form; A1–A4 before and after; slow co-modulation; her unlabelled voiced share |
| replay | `rp.key_drift`; `rp.keep_reach`; the store's age histogram; the overwrite log's size per chunk |
| body | `allo.his_share` (validation only); ER1's alive report per variable |
| bank | the null-drift probe on dev and train streams; false alarms per hour of lived time (when [P-ES4] files) |

## B.12 The kept-column table (schema v18; filled in phase 0a; no value is known before then)

One table per run's input hash. Rows: every vendor in the train split's metadata × the nine voice columns of loader.py's `VOICE_COLS` (`f0_st`, `voiced_share`, `energy_db`, `vad_live`, `BU`, `r`, `q`, `BRE`, `a_on`). Both seats share one decision per (vendor, column).

| Field | Meaning | Used by |
|---|---|---|
| `kept` | true, or false (validity 0 for both seats in every frame of that vendor) | every family; K4's draw; `fair.same_inputs` |
| `l1_pk` (mean anchored sharpness and its interval; placebo's; stability share and intervals; mean peak) | the leak's signature, anchored at each span's own peak | the removal rule |
| `l2_pk` (f0 only: pitch-identity share at the anchor; placebo's) | his pitch in her silent channel | the removal rule |
| `l3_lvl` (placebo-corrected d̂ and interval) | a suppression gate | the removal rule |
| `sigma_100ms`, `pos50` | ER6's and ER2's filed forms | printed, read by nothing |
| `a1_a4_before`, `a1_a4_after`, `slow_comod` | what accommodation a removal may have hidden | labels |
| `beta`, `o`, `floor_share` (energy only) | V1 | V1's label |
| `her_target_lost` | "her own column is no longer a target on this vendor" where `kept = false` | B.8 label |
| `vad_live_removed` | printed beside every L_VAP result | [P-ER2] |
| `rule_source` | **"V2.pk (v18)"** | provenance |

Printed beside: every per-vendor result, every voice-column result, every cross-vendor comparison ("voice columns differ by vendor" if any `kept = false`), every K4 flip check, and [P-ER2]'s and [P-ES3]'s results.

## B.13 What is decided, and what is not

**Decided (engineering only):**
- the protocol v10.4 (the traced, typed source declaration and the contract v2; the transparent stop-gradient in both modes; the power check's states; the gap sub-step; the draw record v2 with twin and ghost; block keep flags; replay's host items; `lr_groups`; evaluation hooks; the drawing rule);
- **one V2 rule (V2.pk) for every set and family, run once before R's pre-fit**;
- the alias stop at TC8 and the route prefixes;
- the κ rule for second views;
- the run order, `nest.v17_1`, and the cut order (labelled as never selecting, ranking or proposing a set).

**Not decided:**
- **every operator switch** (the no-place list, `ache.ages`, `seek.forecast` and L27, `own.time` and its sub-rows including `gap_replay`, `mourn.drains` and its scopes, `omission.stings`, K4 and its readings, K4b, K9/Q36, `send_snippets`, the habit exponents, the singular evening and `keep_singular`, erasing or overlaying, `cause_birth`, ϑ_N, the prior pull, any permanence floor and its `floor_reach` placement, guests' templates, `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, `attn.feeds`, and every other row);
- the training set (B.1 ranks none);
- every [P-ESn] value, line, price and column; J-allo-a's declaration ([P-ES2]); every ER owner's arm choices (ER1's full-step arm or wording; ER3's ω_max; ER2's step bound; ER4's narrowed price; J-ct-a's ghost form);
- κ̂ per block and card until measured.

No default is labelled as chosen for any switch.

## B.14 Left open (recorded; nothing settled here)

- **Whether V2.pk removes any column on any vendor** is a phase-0a measurement; until it runs, no family's voice results can be read across vendors. If the native arrays' alignment between persons differs by interaction (not only by vendor), the stability statistic absorbs it; if it drifts within an interaction, stability fails to fire and only sharpness and the pitch test can; that is printed, not repaired here.
- **J-allo-a's declaration** is ES2's: v10.4-4 states only what the trace will find in ER1's lines as filed. If ES2 changes the lines (a full-step arm), the trace is rerun.
- **ER1's acts loop memory** has no owner figure; `mem.reserved` before the acts gate decides it.
- **ER4's price** stays the widest (20.3–51.0) until `perf.block_profile` on a 64 × 600 chunk with N = 4,096 runs; that profile should run before any set holds ER4.
- **The live ghost on the Mac** uses the live frame counter as its key; that a restart of the engine never reuses a (stream, interaction, frame) key is a platform item.
- training/data/README.md's file-table row on qc.py is still out of date (no A/B clock lag is written); noted for the operator's data record, outside this search's write scope.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
