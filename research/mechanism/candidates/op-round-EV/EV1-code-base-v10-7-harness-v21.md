# EV1: code base v10.7 and harness v21, with one body law as one code object, a class lattice for every state kind, and round EV hosted

## Count and length, first

- **Count: three display lines (three assignments) in every supported setting, write form and flag; two in the chain primary.** v10's twelve displayed settings are unchanged. Only the harness (§B) is exempt from the count.
- **Length against the EU parent (EU1, v10.6): the same. 2,954 tokens over 28 display blocks, byte-identical to v10.6 (and so to v10.5 … v10 and EO1); 0 tokens, 0 %. Neither longer nor shorter.** On CCEH1's script, copied unchanged from CCEU1's private copy: (1S) 78, (2S) 39, (1C) 104, (2C) 94, (3) 156; S = 273, C = 354. These are the figures CCEU1 reproduced for EU1.
- **The corrected figure, printed beside the binding one (CCEU1 §0).** The script strips `\,` before it tokenises, so it glues a macro to the next letter after a thin space. Line (3) holds two such places (`\tau\,o`, `\oplus\;D`). De-glued, line (3) is 158, S is 275, C is 356, and the 28 blocks total **2,956**. **The binding figure stays the script's on the display as filed (2,954)**, so that every comparison across the record keeps one footing. The de-glued figure is printed beside it wherever the two differ (v10.7-16's table does this for every hosted row).
- **Counting convention:** CCEB1's, as kept through CCEN1, with CCEN1's R-N1 and CCEO1's R-O1 to R-O6. Hosted figures are printed on both R footings ("R sym."; "R wr."). For EU rows these are **CCEU1's recounts**; every EU count reproduced to the token. CCER1's R-R1 (state rules beside every count; context, not a test) and CCES1's R-S1 flag "independent components" are kept.
- **No v10.7 repair touches a display.** Every item below is a code interface, a harness test, a registry entry or a label. The one 7-token display arm in reach of this round (EU4's hard-tanh arm) and the one optional 8-token arm (EU6's `sg`) are owners' displays, counted by their owners ([P-EV2], [P-EV4]); v10.7 only registers their flags.

Designer EV1, round EV, 2026-12-22. Slot: row EV1 of op-round-EV/00-brief.md (deepens EU1). **Code base v10.7** (§A, under the three-equation rule) and **harness v21** (§B, exempt from the count). v10.7 is EU1's v10.6 with these changes, in this order:
1. CCEU1's serious objection first: **one body law and one need port as one code object each.** EU2's module is the code of record, with CCEU1's three amendments, checked by object identity (`body.module_of_record`). Its bit test runs against a separate sequential runner (`run_ref`), never against itself.
2. CCEU2's sixteen items (its §1.4).
3. CCEU1's EU1-m1 to m4.
4. CCEU3's four objections against EU1, its table J as the EU columns of B.10, and the `cause_birth` / `write_depth` row.
5. The corrected token counts printed beside the binding ones.

EV2–EV6 are written in parallel and are hosted as **[P-EVn] placeholders**. The EU critics' sets are re-summed on CCEQ2's κ footing, none ranked, with the cut-order label.

**Read for this file:**
- op-round-EV/00-brief.md;
- problem-core-operation.md (the operator decision of 2026-12-21, last section);
- brief.md at the repository root (there is no research/mechanism/brief.md);
- the top of report.md: the summary, the open list with its context notes through round EU, Report 146;
- critic-CCEU1.md, critic-CCEU2.md and critic-CCEU3.md in full;
- EU1 in full;
- EU2–EU6 where they touch hosting: counts, interface lists, `BodyLaw`, `need.port`, gap steps, routes, settings rows, prices, memory.

training/data was not reopened (CCER2 §4 and CCES2 verified the loader shapes the harness reads). **No data was opened.**

**Private files** in /tmp/claude-0/EV1/. None of this is evidence.
- displays.md: the five display blocks, copied from EU1 by line range (md5 3d238633…, identical to EU1's private copy).
- sets.py: B.1's arithmetic on CCEQ2's κ footing with CCEU2 §3's per-block κ̂. It reproduces CCEU2's Z1–Z16 and scale rows to the hundredth, and CCEU1's and CCEU3's rows.
- The token check: CCEU1's len.py and art.py, run unchanged over this file's display blocks.

---

# §A. Code base v10.7 (under the rule: at most three equations per setting)

## The three equations

v10's, verbatim (EP1 §A; unchanged through EU1). The two primary settings and the shared read are reprinted. The other 23 blocks are EO1 §A's, byte for byte.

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

On CCEH1's script: S = 78 + 39 + 156 = 273; C = 104 + 94 + 156 = 354 (binding). De-glued, beside: line (3) 158; S 275; C 356 (CCEU1 §0). Copied from EU1 by line range; v10's three lines, unchanged since EO1.

**State rules (R-R1):** S 2 (M, S); C 2 (M, Λ); the read 0. Hosted rows carry their owners' state-rule counts and R-S1's flag where it applies (v10.7-16).

**Hosted behind the interface, counted by their owners:**
- every earlier row as v10.6-15;
- **EU2–EU6 filled from their files at CCEU1's recounts**, de-glued figures beside (v10.7-16);
- the EU critics' joins routed to the EV slot that owns each (J-sm·𝒮 and J-sm·ht to [P-EV2]; J-ps·sm to [P-EV3]; J-cat-b to [P-EV4]);
- **EV2–EV6 as [P-EVn] placeholders**.

**Refused, as in v10.6, plus (from the EU critics, each with its reason):**
- a second `BodyLaw` or `NeedPort` class anywhere, including a host copy (two code objects under one name; CCEU1 EU1-S1);
- a need port into EU6's placement or into EU4's population input (the need would write the carried state; X2 I23; CCEU3 §4);
- an act head on EU5's cloud scored by O13-1 (that is "on"; CCEU3);
- Sinkhorn placement in EU6 (a hand-set usage prior; EU6, CCEU3);
- any probe of EU6's slots trained against labels (Principle 1; CCEU3);
- EU5 with EQ6 in one state (four state rules; EU5, CCEU1);
- EU5's particles over EU6's categories (ancestor draws over assignments, a fourth rule; CCEU1);
- EU4's z read by J-vp's projection (a second recurrence beside J-vp's two; CCEU1);
- EU6 reading EU2's body in a four-line form (CCEU2; J-cat-b's three-line tuple form is [P-EV4]'s);
- a `param` tag in the `num.hard` scan (CCEU2 offered it as one of two forms; v10.7 takes the other, schedule-only counts; v10.7-6);
- every refusal of v10.6 (J-rp-hq·𝒮 with J-vp-n in one state; one body read by two families; any value, crossing or threshold read from a bank, the perm bank, the contrast, the joint Γ's her columns, the projection's his bins, O9-7 or `allo.his_share` by an act, a row, a log alarm or an arm-selection rule).

### The where-list: what v10.7 changes (v10.3-1 … v10.6-19 hold unless amended here)

Order (the brief's EV1 row). CCEU2 §1.4's item numbers are in brackets, CCEU1's codes in braces, and CCEU3's objections as T1–T4:
1. **One body law and one need port, each one code object: EU2's module of record, identity-checked; the bit test against `run_ref`** {EU1-S1} [4, 5] (v10.7-1);
2. **shared primitives by registry: one owner, one class, an identity test** {EU1-S1} (v10.7-2);
3. **three durations** [1] (v10.7-3);
4. **the class lattice for every state kind; `cleared_at_gap`; `DrainSpec`** [2, 12] {EU1-m3} (v10.7-4);
5. **route prefixes renumbered** [3] T2 (v10.7-5);
6. **`num.hard` kinds: `hard.path`, `hard.categorical`, `round` on the grid; schedule-only counts; the bank blacklist** [6] {EU1-m2} (v10.7-6);
7. **one `max_delay` per family and form; coverage on all eight lives; forcing at first-taint frames** [7] {EU1-m1, m2} (v10.7-7);
8. **draws keyed by real frame** [8] (v10.7-8);
9. a mixture read [9] (v10.7-9);
10. per-stream schedule bits; log(1 + D) on the absence row [10] (v10.7-10);
11. `scan_kind`; the `own_line(n)` gap form; gap-row compaction; `num.sigma_exact` [11] T-other (v10.7-11);
12. a shared evaluation slice; no ghost for acts-refused families [12] (v10.7-12);
13. **one definition of equal state** [13] (v10.7-13);
14. EU3's items; one guard name; the crossing-guard wording and the two scale statistics [14] {EU1-m4} T4 (v10.7-14);
15. EU2's items: R-N, the ladder base, `hard.path` for J-vp's check, supersession by recount [15] (v10.7-15);
16. **the hosted table: [P-EUn] at CCEU1's recounts with the de-glued figures beside; [P-EVn] placeholders; `nest.ev_on_eu`** [16] (v10.7-16);
17. memory and κ rows for the EU blocks [16] (v10.7-17);
18. A.11 v10.7 (v10.7-18);
19. evaluation hooks, read by nothing (v10.7-19);
20. the freeze clause and `nest.v20_1` (v10.7-20).

CCEU3's T1 (the `cause_birth` / `write_depth` row), T3 (the never-list) and table J are harness items (B.6, B.10). Its own_line(n) note is v10.7-11.

**v10.7-1. One body law and one need port, each one code object** (CCEU1 EU1-S1, serious; CCEU2 O-4 and items 4, 5; 0 tokens).

*What was wrong.* EU1 §2.3 and EU2 §2.5 were written in parallel and filed two classes under the names `BodyLaw` and `NeedPort`. They differ in six ways:
- the signature and who forms the absence's flow duration (EU1's host; EU2's law, through `rows.body_held`);
- the dead-zone backward (EU1's `DeadZone` autograd function against EU2's `ramp_st`; forwards bit-equal, backwards rounding differently);
- the runner (EU2's `run` returns `run_fused`, so `body.run_fused_bit` compared the kernel with itself);
- parameter names (`MLPk`, `tau_a` against `MLPi`, `T_a`), which give two state-dict layouts;
- the ladder's base for replay (×10 against ×1);
- the port's signature and return (one window and (key, twin) against all windows and one key, with `perm`), and its normaliser (`nrm` against `F.normalize`).

`body.law_shared` compared families, not EU1's class with EU2's, so both would have passed their own tests.

*v10.7.*
- **One file, `body/law.py`, holds the only `BodyLaw` and the only `DeadZone`; one file, `need/port.py`, holds the only `NeedPort`.** Their text is **EU2 §2.5, the module of record**, with the amendments below. §2.3 prints it as the record's text, as amended here. **v10.7 holds no second class; §2.3 is not a host copy.** The owner of record is EU2's successor, **[P-EV5]**. If [P-EV5] files a text that differs, its text becomes the record provided it meets interface requirements BL-1 to BL-8 below. Whichever text is the record, there is one file.
- **The amendments** (CCEU1's three, CCEU2's four):
  - **BL-1. The host forms the flow.** `step(x, gap, D_flow, dt)`. The host's `own.time` hook forms D_flow = D_clock·(1 − 𝟙^held) (v10.7-3) and passes it in; no family and no body forms it. `rows.body_held(u)` stays the one accessor, but **the hook reads it, not the law**. `composed` (v10.6's name) is an alias of `step`.
  - **BL-2. One dead-zone backward:** `DeadZone` (a custom autograd function: forward `clamp_min(0)` exactly; backward g·σ(β_r z)). `ramp_st` is retired; ET2's and A's Ψ-tail call the same function at `BodyLaw.beta_r`. A's outer incentive ramp keeps β_s = 20 as A's record pricing, outside the law; it is a separate call, not a second dead-zone implementation of the lack.
  - **BL-3. One runner pair.** `run_ref` is the unfused Python loop of `apply` (two eager fp32 ops per step, each rounded separately). `run` = `run_fused` is one sequential kernel per chunk doing the same two ops in the same order with round-to-nearest intrinsics (`__fmul_rn`, `__fadd_rn` in CUDA; Triton's `fp_fusion=False` with explicit rounding calls), so no FMA contraction occurs (CCEU1 EU2-m1). **`body.run_fused_bit` compares `run_fused` with `run_ref`: bit for bit on the forward, and to v10.6-4's tolerance (|Δ| ≤ 10⁻⁶ + 10⁻⁶|ref|) on the backward**, whose accumulation order into b_t (from the next step and from the read) differs from autograd's (CCEU2 §1.2). A parallel scan (`lin_scan`) stays permitted as engineering and is held to the tolerance (`body.scan_vs_run`); it is never the runner in `body.law_shared`.
  - **BL-4. One parameter layout:** EU2's letters, which are the display's (`MLPi`, `MLPl`, `th`, `ta`; `T_a` and `theta` as properties). `names.aliases` maps EU1's `MLPk` and `tau_a` for checkpoint reuse; a state dict under the losing names raises at load.
  - **BL-5. One port class:** `NeedPort(d_q, H_d)`; `forward(base, dn, perm=None) → (key, twin)` over all H_d windows in one call. `base` has shape [B, H_d, d_q] and is formed without d̂. The tilt `einsum('hqv,bv->bhq', W_d, dn)` is its own kernel call. `perm` is the sham derangement (no fixed points; drawn per chunk from the keyed stream, v10.7-8).
  - **BL-6. One normaliser:** `num.nrm(x) = F.normalize(x, dim=-1, eps=1e-12)`. It is the port's, and the map family's `nrm` is the same function object from now on. At any norm above 10⁻¹² it divides by the norm; the clamp is stated, not hidden.
  - **BL-7. The ladder base is the owner's:** ×1 in every [P-EU2] setting, A, B and C (EU2 §2.2). The rule moves ×1 → ×10 when the measured body-to-read update ratio is below 0.1. The downward clause (above 10 → ×1) applies only from ×10. ET3's ×10 is printed as "ET3's base" beside [P-ET3]'s superseded row and is never the base of [P-EU2] C.
  - **BL-8. Initialisation as EU2:** T_a ≈ 10 s (`logit(10/60)`); θ 0.45; W_d entries 𝒩(0, 1/(8·d_q)).
- **`body.module_of_record`** (new, phase 0a, a test of identity, not of value):
  - for every configured slot holding a body or a need key, `type(slot.body) is body.law.BodyLaw` and `type(slot.port) is need.port.NeedPort`;
  - the defining source file of each is the one registered file, and its hash is the one in the run registry;
  - **`lint.one_body_law`** (an AST scan over the repository) finds no other class defining `coef`, `step` with a duration argument, `lack` or `anticipated`, and no import of a body or port from anywhere but those two modules.

  Any [P-*] family that builds its own body or port fails here before its 0b group runs. `body.law_shared` then compares instances of the one class across families (forward and backward, ≥ 2 folded gaps, a birth, `held` ∈ {0, 1}, both clock rows).
- **Tests renamed into one namespace:** EU1's `need.port_twin_equal`, `_split_product`, `_write_blind`, `_inert_empty`, `_init_scale` and EU2's `port.surrogate_reach`, `port.sham_derangement` (no fixed points) all live under `need.port_*`; `port.*` names alias them. EU2's `port.twin_bit` = `need.port_twin_equal`.
- **What changes in any filed number:** nothing in EU2's, which is the record. EU1's §2.3 text is withdrawn. Its forward agreed with EU2's apart from a possible −0.0 against +0.0 in the dead zone, which no stored leaf reads.

**v10.7-2. Shared primitives by registry** (generalising v10.7-1; CCEU2 item 11; the EU critics' joins).

| Primitive | Module (one file) | Owner of record | Users (as filed or proposed) | Identity test |
|---|---|---|---|---|
| `body.BodyLaw`, `body.DeadZone` | body/law.py | [P-EV5] (EU2's text, amended) | [P-EU2] A, B, C; [P-EV5]; J-sm·𝒮 ([P-EV2]); J-cat-b ([P-EV4]) | `body.module_of_record` |
| `need.NeedPort`, `num.nrm` | need/port.py; num/nrm.py | [P-EV5] | [P-EU2] B, C; J-sm·𝒮 if its port is filed ([P-EV2]) | `body.module_of_record` (port part) |
| `sm.Step` (J-sm's lines (1)–(2) as one step) | sm/step.py | [P-EV2] (EU4's successor) | J-ps·sm ([P-EV3]), if filed | `sm.module_of_record` |
| `num.sigma_exact` | num/sigma.py | host (v10.7-11) | J-vp (form `svd`, as filed), J-sm, J-sm·𝒮, J-ps·sm (form `gram`) | `num.sigma_exact_forms` |

- **Rule:** a primitive that two families use has one file and one owner. A second family imports it and never copies it, and the registry's identity test runs before either family's 0b group.
- **Label, wherever two families share a primitive in one set** (v10.6-6's, extended): "one law, separate parameter copies: each family trains its own copy on its own signal; no copy is hers in preference to another".
- J-ps·sm's per-particle use of `sm.Step` is a call with a particle axis, not a subclass. If [P-EV3] files J-ps·sm and [P-EV2] files no step module, the join is pending and configurable only after it is filed.

**v10.7-3. Three durations on every absence row** (CCEU2 O-1 and item 1; CCEU1 EU5-m3).
- `W.own_time(Δ, cfg) → (Δ_raw, D_clock, D_flow)`:
  - **Δ_raw**, the recorded gap: every age, time stamp, lifetime and ring eviction counted in time;
  - **D_clock = κ_u(Δ)**, the absence clock row (raw, warped or stopped): every decay a family declares "fades", the floor's added fade included by default;
  - **D_flow = D_clock·(1 − 𝟙^held)**: every dynamic a family declares "moves", with `held` per variable from the `own.time` hook (under "only fades" every "moves" variable is held, so D_flow = 0).

  v10.6-8's "clock Δ for fades" is amended: a fade reads D_clock, not Δ_raw. Under the raw clock row the two coincide.
- **Per decay, the owner declares which clock a fade reads:** `fades_clock ∈ {clock, raw}`, default `clock`. ET3's filed floor "on the real Δt" is declared `raw` by its owner's text. This is a placement fact printed in B.5's stance column, never chosen by loss and never an operator level. Which clock the floor reads matters only under a warped or stopped clock row, and that row is the operator's.
- **Tests:**
  - `slot.conform.gap_fold` gains the stopped clock: at D_clock = 0 every "fades" decay of a `clock` family is the identity, while ages advance by Δ_raw;
  - **`own_time.three`**: on a synthetic schedule under each clock row, every family's reads of Δ_raw, D_clock and D_flow are traced to the duration it declares, and an undeclared read raises.
- EU5's clocks (CCEU1 EU5-m3): the weights' fade reads D_clock; the relaxation γ and the GRU's log(1 + ·) read D_flow; under "only fades" the OU reads D_clock. These are [P-EV3]'s to file; the host supplies the three.

**v10.7-4. The class lattice for every state kind; `cleared_at_gap`; `DrainSpec`** (CCEU2 O-2, serious for hosting any new field; CCEU1 EU1-m3; CCEU2 item 12).

*What was wrong.* v10.6-3's lattice {source}, {own_cf}, {realised}, {source, own_cf}, with any set holding `realised` and another class forbidden, was written for act families. Read literally on an acts-refused family whose state is moved by her recorded frames and by his, every joint element would be {source, realised} and raise. EU4's z, EU5's Z and ℓ, and EU6's Ξ would each fail the first value-form check. `realised` means "lived after her act"; with no act, nothing is realised.

*v10.7: one rule per state kind.*

| State kind (examples) | Classes on a stored element | What reads it, and under what | Test |
|---|---|---|---|
| **Act family, stored state** (J-tc-a's C, the record line, E's banks, J-allo-a's ring, J-ct-ag, J-iv-a, J-ta″) | v10.6-3's lattice: {source}, {own_cf}, {realised}, {source, own_cf}; `realised` with any other class forbidden | `source` only under certificate (a) or (b); `own_cf` only by a registered route; {realised} by `realised_paths` | `guard.leaf_pure` (J-tc-a's C passes; ES2's record raises) |
| **Acts-refused family** (`acts_forms = ∅`: the map family, EQ6, J-vp, J-vp-n, replay, EU2 B and C, **J-sm, the particle cloud and its weights, the categories and their mask**) | **{source} on every stored element**, for the value-form check | read only by the family's own lines and registered evaluations; never by an act head (lineage forbids one on its checkpoints) | **`guard.leaf_pure_acts_refused`**: J-sm's z, EU5's (Z, ℓ), EU6's Ξ and validity mask pass; a synthetic {source, realised} element in an act family still raises |
| **A family's descriptive tags** (EU6's `joint (via R)`, `his via R`, `own`, `own output`; EU4's `joint`) | none: labels, not classes | read by `DrainSpec` scopes and route labels only | `lint.tags_not_classes` (a tag in a `LeafSpec` class field raises) |
| **Set-valued state with a capacity** (EU5's N particles, EU6's K slots; A.11 N5) | as its family's kind, per element; the validity mask is itself a stored element of that class | births and deaths are masked writes; no shape depends on data | `slot.conform.capacity` |
| **Population parameters and buffers** (Ξ₀, z̄₀, the population cloud, M₀, W₀) | not stored state: parameters (or buffers set from them); no class | read by the family's own lines; a drain destination | `rows.drain_target_pull_free` |
| **Derived leaves** (caches, a bank's read, a mixture's moments) | the union of the parents' sets; not checked for purity | read by the most restrictive member, as v10.6-3 | `guard.derived_recompute_equal` |
| **Input windows and own-output rings declared `cleared_at_gap`** (J-vp's 8-frame code window, EU4's E window, EU6's placement ring and convolution buffer) | as the family's kind | zeroed, never pushed, on the absence row | `slot.conform.absence_freezes_rings` (amended, below) |

- **A family that later declares an act form re-declares every stored element under the act lattice.** The acts-refused rule is not inherited, and `guard.act_reader` v4 runs before its first act gate.
- **`cleared_at_gap`** (CCEU1 EU1-m3): a declared attribute of an input window or an own-output ring, which may be zeroed (never pushed) on the absence row. `slot.conform.absence_freezes_rings` now asserts "every ring, FIFO and store bit-identical across the absence row except its age stamps, **or zero where declared `cleared_at_gap`**". A store, a memory or a record may never be declared cleared; only input windows and rings of the family's own outputs may be. `cleared_only_where_declared` runs inside the guard (§2.2).
- **`DrainSpec`** (CCEU2 item 12): `DrainSpec(scope → slices)`, declared apart from `LeafSpec`. Each scope (`full`, `his_only` forms (i) and (ii) where a file offers them) names the slices it resets and their destinations. `rows.drain_target_pull_free` reads the destinations; `rows.drain_nr_printed` prints every n.r. scope. EU6's form (ii) (Y's his columns → Y₀'s his columns; n and U kept) is a `DrainSpec` entry, not a class.

**v10.7-5. Route prefixes renumbered** (CCEU2 O-3 and item 3; CCEU3 T2; 0 tokens).
- **O12- is the slow-manifold line's** ([P-EU4], then [P-EV2]): EU4's S-1 … S-3 become **O12-1 … O12-3**.
- **O13- is the particle line's** ([P-EU5], then [P-EV3]): EU5's PS1 … PS5 become **O13-1 … O13-5**.
- **O14- is the category line's** ([P-EU6], then [P-EV4]): EU6's O12-1 … O12-4 become **O14-1 … O14-4**.
- **O15- is reserved for the next new field.** A join takes its owner's prefix: J-sm·𝒮 O12-, J-ps·sm O13-, J-cat-b O14-.
- `names.aliases` maps each filed name and raises on any new use of it. **`slot.conform.routes`** asserts that each family registers only under its own prefix and that each route carries the standard label ("encodes no act path; broader than off; not the record's direct-effect form") and its guard.
- **O13-1 and O13-3 are registered with status "never computed"** (CCEU3 §3.5). Their functions are not constructible in any run, training, validation or live. **`guard.never_computed`** raises on any call path that would form a substituted frame of hers into lines (1)–(2) of the particle state. B.7 carries the label for any later booked report.

**v10.7-6. `num.hard` kinds; schedule-only counts; the bank blacklist** (CCEU2 item 6; CCEU1 EU1-m2's second part).
- **`hard.path`** (a value-neutral path choice; J-vp's fast-path norm check, any fast-path-or-fallback branch whose two paths agree to rounding): its forced flip runs the other path and **compares stored values at v10.6-4's tolerance, not bit for bit**, so forced coverage does not mark every leaf as moved by rounding. A site registered as `hard.path` must pass `num.path_equal` (both paths within the tolerance on synthetic states); otherwise it is a `hard.cmp`.
- **`hard.categorical`** (EU5's ancestor draw `ps.anc`): an inverse-CDF draw on keyed uniforms (v10.7-8), with `cumsum` and `searchsorted` registered at the site. **Its flip for `hard.force` is the adjacent bin in CDF order at the drawn u** (the upper neighbour; the lower one at the last bin).
- **`round` on the grid** (CCEU1 EU1-m2): where the input lies on the grid, the flip is +1 grid step.
- **Counts from the schedule only.** No `param` tag is added. An iteration count, a substep count or a loop bound may be computed only from schedule-tagged tensors and constants, on the CPU per batch, before the chunk runs. That is graph-capturable and needs no host sync. EU4's n = min(⌈D_f/τ_∅⌉, 256) reads a parameter and raises as filed. [P-EV2]'s schedule-only form (CCEU2 EU4-T1) is admissible; so is CCEU1 EU4-m1's h ≤ 0.1, provided the τ it divides by is a constant (for example the learned rate's lower bound), never the parameter itself.
- **The bank blacklist** (EU3 I-5; CCEU2 item 6): **no `num.hard` site may be registered on 𝓜, 𝓜 − 𝓜⁰, θ, g or E_{t,i}**, on either bank form. `num.hard_blacklist` is read by the dispatch scan, and a registration on a listed tensor raises.

**v10.7-7. One `max_delay` per family and form; coverage on all eight lives; forcing at first-taint frames** (CCEU2 item 7; CCEU1 EU1-m1, m2).
- **The owner's declaration binds; the host default applies only to an undeclared form.** One value per (family, form):

| Family, form | `max_delay` (frames) | Source | Host default (undeclared only) |
|---|---|---|---|
| [P-EU2] A (J-allo-a), its ring | **601** (the ring's lifetime + 1) | EU1, taken by CCEU2 over EU2's 600 | — |
| [P-EU2] B (J-vp, J-vp-n) | **21** (H + 1) | ET5, EU2 | — |
| [P-EU2] C (replay's join) | **`None`: to the life's end** | EU1; CCEU2 (a percentile is not a bound) | — |
| [P-EU3] record line and E | **δ + 2** (ring dead time, then the write) | EU3 I-4 | δ + max Λ + 1 |
| [P-EU3] perm arm | **δ + 31** (lag δ + 30, plus one) | EU3 I-4 | — |
| [P-ET6] map-family act lines (J-ta″, J-iv-a) | 1 | v10.6-1 | — |
| [P-EU4] J-sm | owner's to declare ([P-EV2]) | — | 1 |
| [P-EU5] particles | 1 | EU5 U-7 | — |
| [P-EU6] categories | **160** (lag 150 + convolution 10) | EU6 §10 | — |

  δ is `qc.dead_time`, read after phase 0a. `guard.window_covers` checks each declaration; a late first effect raises "declared delay too short".
- **`window_covers` on all eight synthetic lives** (CCEU1 EU1-m1), one of them **event-dense** (his change and presence at every frame, every mask 1, the ring full from frame 0, an eviction or a members-ring advance at every frame where the family has one) and one **event-sparse**. The declaration is the bound on the event-dense life. **Label (B.8):** "an event-gated first effect may arrive later on real lives; coverage is certified on event-dense lives". About +0.1 data-centre GPU-h.
- **Forcing at first-taint frames** (CCEU1 EU1-m2): `hard.force` runs at the draw frame t **and** at each site's first-taint frame t_s (recorded by the hard-site recorder). The forced leaf set is the union, so a site whose downstream leaves depend on state (a keep budget spent, a ring full) is exercised where it first becomes downstream. About +0.5 data-centre GPU-h (the forced runs double).
- **Coverage price, beside every set holding an act line or an acts-refused value-form family: ≈ 2.1** (v10.6's 1.5, + 0.1, + 0.5; arithmetic, not measured).

**v10.7-8. Draws keyed by real frame** (CCEU2 O-5 and item 8).
- Every random draw in the code base is taken from **`iter.keyed_stream(name, shape, key)`**. The key is **(seed, stream id, interaction id, real-frame index within that interaction's recording, site)**, counter-based (Philox), never a chunk position, a position in the chained life, or a position counted with pads.
- Covered: v10's VIB noise; dropout; her act draws and ghosts (v10.6-14's keyed VIB noise is now this rule); EU5's ε and u (`ps.eps`, `ps.u`) and **per-particle VIB noise**; EU6's and EU4's draws, if any; the sham derangements of V-N and R-N (drawn once per chunk from the chunk's first real frame's key, site `sham`).
- **Pads have no real frame and take no draw. An absence row takes its draws at the key of the first real frame after the gap, with its own site name.**
- **Tests:** `iter.pad_identity` on one keyed family (EU5, or J-allo-a in a set without EU5) in phase 0a; **`iter.key_chunk_invariant`**: one life re-chunked at different boundaries (with and without the replay margin) gives every draw bit for bit.

**v10.7-9. A mixture read** (CCEU2 item 9; EU5 U-3, U-4).
- **`W.read_mixture(rows, logw)`**: the host's decoder on [B·N] rows, with N weights per stream. It returns the moment-matched (μ, σ²) to L_pred (her targets from code°, his from code• under `strong`) and the components to the family's `score`.
- **`aux.horizons`**: `score` reads the same horizon draws τ as L_pred.
- **The two-pass exact mixture gradient** with `ps.decode_microbatch`: pass 1, no gradient, forms responsibilities; pass 2 back-propagates per micro-batch. **`ps.mix_two_pass_equal`** checks it at the tolerance.
- `slot.conform.read` is extended to a mixture export (`dec.her_targets_equal` per component).
- **Price:** pass 1 adds about ⅓ of a decode's forward-plus-backward on every cell that decodes N particles. B.2 books EU5 lean at **36.27** (CCEU2 §2.4 T5; filed 31.58 beside).

**v10.7-10. Per-stream schedule bits; log(1 + D) on the absence row** (CCEU2 item 10; EU5 U-5, U-6, T4).
- **`sch.<name>`**: schedule-tagged [B, L] bits, per stream, precomputed by the iterator. **`sch.resample`** fires every k_r real frames and never on a gap or pad frame of that stream. A family branches on a per-stream bit only through `where`, never through a Python `if` on a [B] tensor. `num.hard_registered`'s `_local_scalar_dense` scan raises on such an `if` over an untagged operand; **`perf.host_sync_scan`** prints any host sync inside a chunk over a tagged one.
- **`log1p_delta`**: on request (`Family.wants_log1p_delta = 'flow' | 'clock'`), the absence row carries log(1 + D) of the duration named (EU5: D_flow, per CCEU1 EU5-m3) as a schedule-tagged input column.

**v10.7-11. `scan_kind`; the `own_line(n)` gap form; gap-row compaction; `num.sigma_exact`** (CCEU2 item 11, EU4-T1, T3, T4; CCEU3 §3.1's note; CCEU1 EU4-m1).
- **`Family.scan_kind ∈ {affine, nonlinear_seq, per_frame}`**, read by `perf.block_profile` and the κ rows. J-sm is `nonlinear_seq`.
- **`gap_form ∈ {substep, own_line(n), native}`.** `own_line(n)` is a `substep` form whose step is the family's own lines at the absent input, run n times, with n from the schedule only (v10.7-6). **`gap.own_line_equal`** checks that the hook equals calling `step` n times with the absent input, bit for bit under `det_mode()`; it generalises EU4's `sm.gap_is_line`. `gap_fold`'s reference stays exact.
- **Gap-row compaction** (`W.gap_rows`): the absence row runs only on the streams in a gap. This is a gather by a schedule-tagged index list computed on the CPU per batch; the family steps those rows and they are scattered back by unique indices (deterministic). It removes the masked substeps' saved activations for streams not in a gap (≈ 0.8 GiB at N = 1,024; ≈ 3 GiB at V-SM-j's N = 4,096). A family may still loop its own substeps per stream in one fused kernel (the owner's engineering, timed by the profile).
- **`sm.flow_ratio`** (CCEU1 EU4-m1) is a host log for every `own_line` family: the flow time advanced per substep, (1 − e^{−h})/h, printed beside every gap result.
- **`num.sigma_exact(W, form)`**: `svd` (J-vp as filed; forward bit-equal to ET5's helper) or **`gram`** (√λ_max of the smaller Gram matrix by `eigvalsh`, exact, deterministic, cheap at R = 32 and still cheap at R = 1,728). The gradient comes from the top singular pair (`svd`) or the top eigenvector (`gram`) under stop-gradient. **`sm.sigma_gap`** = (σ₁ − σ₂)/σ₁ is logged. `num.sigma_exact_forms` checks that the two forms agree within the tolerance on synthetic matrices.

**v10.7-12. A shared evaluation slice; no ghost for acts-refused families** (CCEU2 item 12; EU6 items 4, 7).
- **`eval.recurrence_slice`**: EG6's recurrence slice on frozen embeddings, identical for every entrant, as a harness evaluation read by nothing (`guard.eval_unread`).
- **Acts-refused families take no ghost tensor:** `inp.ghost` is absent and `ghost_k` does not apply (EU6's "`ghost_k = 0`" is read as this). `acts.ghost_slots_disjoint` skips them, and `slot.conform.protocol` raises if an acts-refused family requests a ghost.

**v10.7-13. One definition of equal state** (CCEU2 item 13).
- **`sets.equal_state` counts numel carried across a gap**: every stored element that survives the absence row, excluding windows declared `cleared_at_gap`. **Numel carried across a chunk boundary is printed beside it.**
- Where the two differ the label reads: "equal state is counted across a gap; the chunk-carried count is printed beside". Under this rule:
  - EU4 counts as filed;
  - EU5's 1,040 stays (nothing of it is cleared);
  - EU6's ring and convolution buffer drop out and Ξ alone counts (813 per slot, as filed against EH2).
- Every [P-*] `requires_cells` entry is traced by this definition before it is booked.

**v10.7-14. EU3's items; one guard name; the crossing-guard wording and the two scale statistics** (CCEU2 item 14; CCEU1 EU1-m4, EU3-m1; CCEU3 T4 and §3.3).
- **One bank flag:** `tc.bank ∈ {off, tilt, perm}`. `tc.bank_form` is an alias (tilt or perm with the bank on), and `tc.mark_view ∈ {her_masked, his_own}` is kept, so `nest.tcah_tca` to ET6's J-tc-a still reaches `mark_view = her_masked`.
- **`guard.bank_no_crossing_reader`** (tilt bank) beside `guard.perm_no_crossing_reader`, with ET4's rule (iii-b) as the one registered hook: tilt banks, recorded streams, offline only. The blacklist is v10.7-6's.
- **The guard's wording, narrowed** (CCEU3 T4): "no leaf, log hook, harness branch, act, row, default, arm, prompt or alarm reads **any threshold read as evidence (log(1/α) or any level reported as evidence)** of 𝓜 or of the perm bank".
- **Two scale statistics registered by name:** `es4.read_sat`'s 2𝓜̄, and the gate-end quantile for 𝓜̄. Each is computed outside the forward dispatch at the gate's end, as shares or quantiles over (frame, bettor) pairs and never as events. Its only consumer is 𝓜̄ in Π's read (**`bank.scale_only_consumer`**, a test), and neither is ever shown beside `seek.forecast`.
- **One guard name:** `guard.act_reader` **v4**. Its v10.7 revision (v10.7-7) is recorded as a revision hash, not as a new version. EU3's "v3 (one name)" is an alias that raises on new use (CCEU1 EU1-m4; CCEU2).
- **The head start sets both biases:** `acts.head_init = calibrated` sets ŝ's and **ẑ^act's** output biases from R's pre-fit statistics; **`acts.head_init_matches_prefit`** checks both.
- **Gauss–Hermite nodes:** 64 throughout ([P-EU3]'s filing; `ctg.gh_nodes_64`).
- **Nests:** `nest.eu3_et4H` and `nest.er6_tca` alias `nest.eu_on_et` and `nest.tcah_tca`.
- **χ•'s clause** (CCEU1 EU3-m1): the host registers **`guard.tcah_his_view_cols`** (perturbing her columns of C leaves h^{χ•} bit-identical) in [P-EU3]'s 0b group. The restored wording is [P-EV6]'s.

**v10.7-15. EU2's items** (CCEU2 item 15, §2.1; CCEU3 §3.2).
- **R-N** (the sham need on C's port) joins `requires_cells` beside L-bχ, L-b, V-N, V-T and V-J: **+1.2 data-centre GPU-h on every set holding C**.
- **The ladder base:** ×1 in every [P-EU2] setting (BL-7).
- **`hard.path`** for J-vp's fast-path norm check (v10.7-6).
- **Supersession by recount:** [P-EU2] C supersedes [P-ET3]'s join by CCEU1's recount, not by a nest. At ET3's flags it is not bit for bit on gap frames (tolerance), and at `held` = 1 it differs by ET3's coding omission. **Label: "ET3's filed numbers at β_s = 20 are not reproduced; [P-EU2] C runs on the one body law (β_r = 10, `held` in the flow)".**
- **Evaluation hooks, read by nothing:** `body.copy_compare`, `port.need_active_share` (printed at 1 %, 5 % and 20 % of C's run), `port.body_grad_share`, and **`body.theta_walk` per copy** beside the ladder's ratio (CCEU2 EU2-T2, T3).
- **Never-list additions** (B.6): H_d, β_r, β_s, the ladder and its rule, T_a's and W_d's initialisations, `run_fused` against `lin_scan`, the one-sided tail, recompute-on-change for ϑ_N.
- **U3's ν wording** (CCEU3 §3.2, objection 1) is [P-EV5]'s. B.8 prints CCEU3's repaired wording beside [P-EU2]'s row until then: "U3 holds for ν_need = (θ̃, T̃_a, W_d) in B and C, and for (θ̃, T̃_a, ω̃, τ̃_c, β̃) in A; in C the body's rate parameters reach writes through b: that is the placement, and Proposition 2′ is the lesion that removes it."

**v10.7-16. The hosted table: [P-EUn] at CCEU1's recounts, de-glued figures beside; [P-EVn] placeholders; `nest.ev_on_eu`** (CCEU2 item 16; CCEU1 §0; the brief).

Each row is three lines, counted by its owner and recounted by CCEU1; none changes a v10 line. Counts are binding on the script as filed, with the de-glued figure beside where it differs. Prices are central, net, data-centre GPU-h on the sensitivities-beside footing (B.2).

| # | Setting (kind) | Owner | Count, binding (weak / R sym. / R wr.); de-glued beside | Against (same footing) | State rules | acts; classes (v10.7-4) | 0b group; status |
|---|---|---|---|---|---|---|---|
| earlier rows | as v10.6-15 | EN–ET | as v10.6-15 | as filed | as filed | as v10.6-15 | an ET row is superseded by its EU row (below) |
| v10's own settings | S, C, chain | v10 | S 273, C 354; **de-glued 275, 356** | — | S 2, C 2 | as v10.6 | — |
| **[P-EU2] A** | J-allo-a frozen on the one `BodyLaw` | EU2 | — / **462 / 541** (519 / 598 with draws written, print) | ET2 468 / 547: **−6** | 1 | acts: J-allo-a's classes as [P-ET2]; the fifth AC line | slot.O8 + acts; **`body.module_of_record`**; configurable after v10.7-1, -3, -7, -8 |
| **[P-EU2] B** | J-vp-n (J-vp main inside it) | EU2 | **619 / 666 / 749** (de-glued: the same, and ET5's J-vp-n is also 619 / 666 / 749 de-glued, so 0 in content) | ET5's J-vp-n: +1 on the script, 0 in content | 3 | acts-refused: {source} | slot.O9; `need.port_*`; **`hard.path`**; V-N; configurable after v10.7-1, -6, -8 |
| **[P-EU2] C** | J-rp-hq·𝒮 compact on the composed step | EU2 | — / **744 / 823**; **de-glued 746 / 825** | ET3 as filed 749 / 828: −5; CCET1's bound form: identical | 4 | acts-refused: {source} | slot.O11; `max_delay = None`; **L-bχ, L-b, R-N**; `inp.pad` set-wide; configurable after v10.7-1, -3, -7, -15 |
| **[P-EU3]** | the acts line of record (J-tc-a·h = ET4's H under ET6's contract); E; the perm arm; J-ct-ag, J-iv-a (Schur), J-ta″; `fd` +11 | EU3 | **record 917 / 937 / 1,020; E 1,156 / 1,176 / 1,259; perm 1,248 / 1,268 / 1,351**; J-ct-ag 626 / 705; J-iv-a 713 / 792; J-ta″ 644 / 723; `fd` 928 / 948 / 1,031 | ET4's H: 0; ET6's J-tc-a: **−25 (−2.7 %)** | record 3; E 5 | acts; v10.6-3's lattice; his own-view law and 𝓜⁰ {realised} | slot.O10, O7, O5, O6 + acts; `guard.act_reader` v4; both crossing guards; configurable after v10.7-6, -7, -14 |
| **[P-EU4]** | J-sm, the slow-manifold state (new field) | EU4 | **209 / 229 / 312** (hard-tanh arm 216 / 236 / 319, CCEU1's count; [P-EV2]'s) | J-vp 372 / 392 / 475: **−163 (−34.3 % R wr.)** | 1 | acts-refused: {source}; E's window `cleared_at_gap` | slot.O12; **as filed its substep count reads τ_∅ and raises (v10.7-6); configurable only with a schedule-only count ([P-EV2])**; after v10.7-3, -4, -5, -11, -13 |
| **[P-EU5]** | the particle state (new field) | EU5 | **392 / 412 / 495; de-glued 394 / 414 / 497** | v10's Setting C 354 weak: **+38 (+10.7 %)** | 2 | acts-refused: {source} (Z, ℓ, the weights) | slot.O13; **as filed its gap branch is a Python `if` on a [B] tensor and raises (v10.7-10); configurable with per-stream masks ([P-EV3])**; after v10.7-3, -5, -6, -8, -9, -10, -13 |
| **[P-EU6]** | unnamed categories (new field) | EU6 | — / **409 / 488** (`sg` arm ≈ +8, [P-EV4]'s to file and CCEV1's to count) | EH2 292: **+117 (+40.1 %)** | 1 | acts-refused: {source} (Ξ and its mask); ring and convolution buffer `cleared_at_gap` | slot.O14; configurable after v10.7-4, -5, -12, -13 **and `cat.pop_slots_born`** (CCEU3's serious objection; [P-EV4]'s parametrisation) |
| **[P-EV2]** | the slow manifold run-ready; **J-sm·𝒮** (with EU2's body); J-sm·ht | EV2 | owner's | [P-EU4]; J-vp; [P-EU2] A | owner's | acts-refused unless the owner declares otherwise | pending |
| **[P-EV3]** | the particle state final; **J-ps·sm** (particles moved by `sm.Step`) | EV3 | owner's | [P-EU5]; v10's Setting C | owner's | acts-refused | pending |
| **[P-EV4]** | the categories final; **J-cat-b** (her body's level beside both people's readings) | EV4 | owner's | [P-EU6]; EH2 | owner's | acts-refused | pending |
| **[P-EV5]** | the need family frozen on the code of record | EV5 | owner's | [P-EU2] | owner's | as [P-EU2] | pending; **owner of body/law.py and need/port.py** |
| **[P-EV6]** | the acts line of record frozen | EV6 | owner's | [P-EU3] | owner's | as [P-EU3] | pending |

**Supersession.**
- **An EU row supersedes the ET row it deepens:** CCEU1 reproduced every EU count, so every EU recount is booked. Supersession takes effect once the row's 0b group passes on v10.7 and either `nest.eu_on_et` holds or the recount stands. As filed:
  - [P-EU2] A at EU2's "as ET" flags = ET2 bit for bit;
  - B at W_d's ET5 initialisation = ET5's J-vp-n bit for bit;
  - **C supersedes ET3's join by recount, not by nest** (v10.7-15's label);
  - [P-EU3]'s record line = ET4's H (`nest.eu3_et4H`) and replaces ET6's J-tc-a as the act line in every set that held it (Y12 = Y17; B.1).
- **An EV row supersedes the EU row it deepens under the same rule, with `nest.ev_on_eu` and CCEV1's recount.**
- **A new-field row supersedes nothing.** EU4–EU6 and their EV successors are admitted beside the others under `nest.v20_1`'s non-interference part. So are the joins (J-sm·𝒮, J-ps·sm, J-cat-b), each compared at equal state with its parts (v10.7-13).
- **Until an EV owner files, its row is not configurable:** no B.1 block, no B.10 value, no route, no memory row. A set that would hold it shows "[P-EVn] pending", and a set holding an EU block is priced at the EU filing.

**What each [P-EVn] will find here** (written in parallel; each decides within its own file):
- **[P-EV2]** (EU4's line; J-sm·𝒮):
  - the O12- prefix with S-1 … S-3 renumbered;
  - `gap_form = own_line(n)` with n from the schedule only; `W.gap_rows` compaction; `sm.flow_ratio`;
  - `num.sigma_exact(form='gram')` with `sm.sigma_gap`;
  - the acts-refused lattice; E's window `cleared_at_gap`; the three durations (the floor's fade on D_clock unless declared `raw`);
  - `sets.equal_state` across a gap; `scan_kind = nonlinear_seq`;
  - `sm.act ∈ {tanh, hardtanh}` and `sm.lip ∈ {one, free}` registered as reported arms, never by loss (B.6); `sm.horizon_hit` with its pre-registered rule;
  - the `sm.Step` module-of-record slot (v10.7-2), needed only if [P-EV3] files J-ps·sm;
  - for J-sm·𝒮: `body.BodyLaw` and, if a port is filed, `need.port`, both by identity, with `need.port_write_blind` binding (the port may tilt a read, never a write);
  - κ̂ on its own composition (1.05 / 1.45, CCEU2 §3).
- **[P-EV3]** (EU5's line; J-ps·sm):
  - the O13- prefix, **O13-1 and O13-3 never computed** (`guard.never_computed`);
  - `hard.categorical` with its flip; keyed streams by real frame (`ps.eps`, `ps.u`, per-particle VIB noise);
  - `W.read_mixture` with `aux.horizons` and the two-pass decode; `sch.resample` per stream; `log1p_delta = 'flow'`; the three durations (weights on D_clock; γ on D_flow);
  - B.2's corrected 36.27;
  - `ps.mass_unbiased` and C6 slots in its 0b group and `requires_cells`;
  - the Sinkhorn arm's ruling: a primitive by name, with its use displayed and counted by its owner;
  - `sing.bounds` for s_φ's clamp;
  - `sm.Step` by identity for J-ps·sm.
- **[P-EV4]** (EU6's line; J-cat-b):
  - the O14- prefix with O12-1 … O12-4 renumbered;
  - `cleared_at_gap` for the ring and convolution buffer; `DrainSpec` form (ii); no ghost; `eval.recurrence_slice`;
  - equal state against EH2 at K = 306 by v10.7-13;
  - **`cat.pop_slots_born`** in its 0b group; B.10's `cause_birth` / `write_depth` row;
  - `cat.state_grad ∈ {full, sg}` and the n_min rule as registered engineering, never by loss;
  - for J-cat-b: `body.BodyLaw` by identity, with **no `need.port` into placement** (refused above; `need.port_write_blind` would raise).
- **[P-EV5]** (EU2's line): **ownership of body/law.py and need/port.py**; BL-1 to BL-8; `run_ref` with `run_fused`; R-N; the ladder base; the `need.port_*` namespace; U3's wording.
- **[P-EV6]** (EU3's line): `tc.bank`; `guard.act_reader` v4 by name; both crossing guards with the narrowed wording and the two scale statistics; the blacklist; ŝ's and ẑ^act's head start; 64 GH nodes; `guard.tcah_his_view_cols`; δ + 2.

**v10.7-17. Memory and κ rows for the EU blocks** (CCEU2 §2, §3).

| Pair (B = 64 unless named) | Headroom (GiB, with a display; arithmetic, device level) | κ̂ 4090 / 3090 (CCEQ2's one footing) | Source |
|---|---|---|---|
| earlier rows | as v10.6-16 | as v20 B.2 | v10.6 |
| [P-EU2] A lean / per-frame acts / two-pass pass 2 | ≥ 7.5 / ≥ 17 / ≥ 7.5 | 1.67 / 2.15; acts 1.29 / 1.67 | CCEU2 §2.1 |
| [P-EU2] B (J-vp; V-N) | ≥ 11.5 | 1.16 / 1.68 (chunk-batched 1.52 / 2.18 after the profile) | CCEU2 §2.1 |
| [P-EU2] C | ≈ 5.2–5.5 (thinnest family; PF6 measures it) | 1.30 / 1.68 | CCEU2 §2.1 |
| [P-EU3] record line / E / J-ct-ag / J-iv-a first gate / 1-s tick / J-ta″ | ≥ 9.3 / ≥ 9.2 / ≥ 12 / 2.1–2.6 (allocator rule) / ≥ 8.1 / ≥ 6.4 | 1.18 / 1.66; E the same; I 1.10 / 1.54; J-ct-ag ≈ 1.16 / 1.51; J-iv-a 1.25 / 1.65; J-ta″ 1.34 / 1.85 | CCEU2 §2.2 |
| [P-EU4] main / V-SM-j | ≥ 12 minus ≈ 0.8 until compaction / ≈ +0.6 + 3 GiB more until compaction; `mem.reserved` before V-SM-j | **1.05 / 1.45** on its own composition (owner's 1.30 / 1.67 beside); fused ≈ 0.96 / 1.32 only after the profile | CCEU2 §2.3 |
| [P-EU5] lean (N = 16) | ≥ 8 with `ps.decode_microbatch = 4` | **1.02 / 1.42** with the two-pass decode (owner's 1.19 / 1.61 beside) | CCEU2 §2.4 |
| [P-EU6] main / the EH2 equal-state cell (K = 306) | wide (Ξ 16 MB per batch; ≈ 2 GB per recomputed 50-frame segment) / ≈ 3 GB of Y per 50-frame segment: `ckpt_every = 25`, `mem.reserved` first | **1.28 / 1.70** (owner's 1.30 / 1.67 beside) | CCEU2 §2.5 |
| coverage runs (B = 8, synthetic, `det_mode()`) | < 1 | ≈ 0.9 / 1.1 | v10.7-7 |
| [P-EVn] | owner's, before its 0b group | owner's on the one footing | A.11 N15 |

**v10.7-18. A.11 v10.7** (the generic contract, amended; see A.11 below): `own_line(n)`; the hard kinds; schedule-only counts; the acts-refused lattice; `cleared_at_gap`; `DrainSpec`; keyed streams; the mixture read; three durations declared per decay; shared primitives by registry; one definition of equal state; the O12–O15 prefixes; the `cause_birth` / `write_depth` row.

**v10.7-19. Evaluation hooks, read by nothing** (v10.6-18 holds; added):
- the forced leaf sets at the draw frame and at first-taint frames, with each site's first-taint frame; `window_covers`' last first-effect frame per life kind;
- `body.copy_compare`; `body.theta_walk` per copy; `port.need_active_share` at three gate points; `port.body_grad_share`;
- `sm.flow_ratio`, `sm.sigma_gap`, `sm.horizon_hit`, `sm.substep_share`, `sm.raw_norm`;
- `ps.distinct_anc`, the pre-resampling ESS, `ps.lineage_depth`, `ps.grad_snr`, `ps.cloud_norm`;
- `cat.grad_norm_by_age`, `cat.median_lifetime`, `cat.capacity_share`, `cat.remnant_share`, `cat.time_to_birth`, `cat.index_reuse`, `cat.reuse_within_lag`, `cat.born_this_life`;
- `eval.recurrence_slice`; `perf.host_sync_scan`.

`guard.eval_unread` covers each. **No evaluation decides `seek.forecast`, L27 or any other switch.**

**v10.7-20. The freeze clause and `nest.v20_1`** (v10.6-19 holds).
- v17 stays frozen for the EQ families and the first home run, v18 for the ER families, v19 for the ES families, **v20 for the ET families as filed**.
- v21's members enter as an interface patch accepted by **`nest.v20_1`**, in three parts:
  1. with no EU or EV family configured, the margin and pads off, `ghost_k = 1`, `acts.head_init = v19`, `acts.train_draw = implied` and **`iter.key_form = v20`** (a compatibility flag that only this test sets), **v21 equals v20 bit for bit on every EQ, ER, ES and ET setting**. Under v21's keying by real frame, keyed draws are equal in law and differ in value, so phase-1 results are reported under v21's keying only;
  2. **non-interference:** configuring any EU, EV or new-field family changes no other family's values in the set except through the set-level iterator facts (margin, pads), which are hashed and labelled;
  3. the input stage: one hash per set (V2.pk-d, unchanged).
- **v21's own freeze:** after this file the harness changes only by a [P-EVn] fill, phase 0a's measurements, or a critic's repair booked in a report. An EV owner never adds a member outside A.11's hooks, and never adds a second class for a registered primitive.

### Nestings and departures, exact by flags (v10.6's tables hold; added)

| Arm | Flags | What it is | Test |
|---|---|---|---|
| v20 on every EQ, ER, ES and ET setting | no EU or EV family; margin and pads off; `ghost_k = 1`; `acts.head_init = v19`; `iter.key_form = v20` | v20 bit for bit | `nest.v20_1` (1) |
| EU rows on ET rows | owners' "as ET" flags (C: by recount) | the ET filing bit for bit, except C | `nest.eu_on_et` per owner |
| EV rows on EU rows | owners' "as EU" flags | the EU filing bit for bit | `nest.ev_on_eu` per owner |
| one body class, one port class | type identity; one source file | one object | **`body.module_of_record`**, `lint.one_body_law` |
| the fused body runner | `run_fused` against `run_ref` | forward bit; backward to tolerance | **`body.run_fused_bit`** |
| `own_line(n)` | the hook against n calls of `step` at the absent input | bit for bit under `det_mode()` | `gap.own_line_equal` |
| keyed draws | one life, re-chunked | every draw bit for bit | `iter.key_chunk_invariant` |
| σ_max forms | `gram` against `svd` | within tolerance | `num.sigma_exact_forms` |
| [P-EU3] tilt and perm | `tc.bank = tilt` / `perm` against v20's `bank_form` | the same | `names.aliases` |

**Departure table** (added rows):
- EU1's `BodyLaw` class → EU2's module of record, amended (v10.7-1);
- a fused runner tested against itself → tested against `run_ref` (v10.7-1);
- two durations → three (v10.7-3);
- one lattice → one rule per state kind (v10.7-4);
- O12- for EU6 → O14- (v10.7-5);
- a parameter-read count → schedule-only counts (v10.7-6);
- host `max_delay` → the owner's per form (v10.7-7);
- coverage on one life → eight, one event-dense; forcing at t → at t and at t_s (v10.7-7);
- keys by (seed, stream, frame) → by real frame within an interaction (v10.7-8);
- equal state per owner → across a gap (v10.7-13).

Test: `nest.departures`.

## In words

- What she does is unchanged: no line moved and no token was added.
- **Every body in every family is now literally one class in one file**, written by the need family's owner. A test checks that no family built a second one, and the fast body runner is checked against a plain loop, not against itself. The need port is likewise one class, returning the need-keyed key and its need-free twin together.
- **An absence now carries three durations:** the time that passed, the clock the operator's absence row sets for fading, and the flow time for whatever is allowed to move.
- **Each kind of state has its own rule for what kind of number it holds.** A state that her act never touches is checked only for where her recorded frames reach it, so the three new fields can be hosted.
- **Each new field has its own route numbers.** The two particle-state routes that would compute "what if her frame had been different" are never computed.
- **Random draws follow the real frame of the recording**, so moving a chunk boundary changes nothing.
- **Every EU family is hosted** with its recounted length, memory, price and routes. Each EV design has a reserved place listing what it will find.

---

## 1. Every objection from the EU critics against EU1, with its repair and where it sits

| # | Objection (critic, code) | Repair | Where |
|---|---|---|---|
| 1 | **"One BodyLaw" and "one need port" are two code objects in EU1 and EU2: signature and D_flow duty, members, dead-zone backward, ladder base, port return and normaliser** (CCEU1 EU1-S1, serious; CCEU2 O-4) | EU2's module is the one file of record, owned by [P-EV5], with BL-1 to BL-8. `body.module_of_record` checks object identity and `lint.one_body_law` scans the repository. EU1's §2.3 is withdrawn | v10.7-1; §2.3 |
| 2 | EU2's bit test compares the fused kernel with itself (CCEU2 §1.2) | `run_ref` (unfused loop); `body.run_fused_bit` fused against `run_ref`: forward bit, backward to tolerance | v10.7-1 (BL-3) |
| 3 | "FMA contraction off" needs explicit rounding intrinsics (CCEU1 EU2-m1) | `__fmul_rn`/`__fadd_rn` (CUDA) or Triton's explicit rounding with fusion off, named in `body.run_fused_bit`; a `det_mode()` clause for this kernel | v10.7-1 (BL-3) |
| 4 | Two parameter layouts break checkpoint reuse and `body.init_from` (CCEU2 §1.2) | EU2's letters; `names.aliases` for EU1's | BL-4 |
| 5 | The port's signature, return and normaliser differ (CCEU1; CCEU2 item 5) | one `NeedPort`: all windows in one call, (key, twin), `perm`; `num.nrm` = F.normalize with eps 10⁻¹²; one test namespace with `surrogate_reach` and `sham_derangement` | BL-5, BL-6 |
| 6 | The ladder base for replay differs (CCEU1; CCEU2 item 15) | the owner's ×1; the downward clause only from ×10 | BL-7; v10.7-15 |
| 7 | **"Fades" needs a third duration** (CCEU2 O-1, item 1) | `W.own_time → (Δ_raw, D_clock, D_flow)`; fades read D_clock unless the owner declares `raw`; `own_time.three`; the stopped clock in `gap_fold` | v10.7-3 |
| 8 | **The class lattice is written for act families only and would raise on every new field's state** (CCEU2 O-2, serious for hosting) | one rule per state kind: acts-refused families {source} on every stored element; descriptive tags are labels; tests on J-sm, EU5 and EU6, with ES2 still raising | v10.7-4 |
| 9 | **The absence-freeze clause conflicts with filed families that clear windows at a gap** (CCEU1 EU1-m3; EU6-m4) | `cleared_at_gap` for input windows and own-output rings only; the freeze test reads "bit-identical, or zero where declared" | v10.7-4 |
| 10 | **Route prefixes collide** (CCEU2 O-3, item 3; CCEU3 T2) | O12- EU4's, O13- EU5's, O14- EU6's; O15- reserved; aliases; `slot.conform.routes` | v10.7-5; B.7 |
| 11 | `num.hard` lacks a value-neutral path kind and a categorical kind with a flip (CCEU2 item 6) | `hard.path` (tolerance-compared) with `num.path_equal`; `hard.categorical` with the adjacent-bin flip | v10.7-6 |
| 12 | A parameter-only comparison raises (EU4's substep count) (CCEU2 item 6) | counts from the schedule only; no `param` tag; CCEU1's h ≤ 0.1 admissible with a constant divisor | v10.7-6 |
| 13 | No blacklist on bank quantities (EU3 I-5; CCEU2 item 6) | `num.hard_blacklist` on 𝓜, 𝓜 − 𝓜⁰, θ, g, E_{t,i} | v10.7-6 |
| 14 | `round`'s flip undefined on the grid (CCEU1 EU1-m2) | +1 grid step | v10.7-6 |
| 15 | **Conflicting `max_delay` values** for EU2 A and C and EU3 E (CCEU2 item 7) | one value per family and form: the owner's declaration, checked by `window_covers`; A 601; C to the life's end; E δ + 2; perm δ + 31 | v10.7-7 |
| 16 | `window_covers` runs on one life (CCEU1 EU1-m1) | all eight lives, one event-dense, one event-sparse; label; +0.1 | v10.7-7 |
| 17 | A site first tainted at t + k is forced only at t (CCEU1 EU1-m2) | force at t and at t_s; union; +0.5 | v10.7-7; §2.2 |
| 18 | **Random draws keyed by chunk position** (CCEU2 O-5, item 8) | `iter.keyed_stream` keyed by real frame within an interaction; pads take none; `iter.key_chunk_invariant`; `iter.pad_identity` on a keyed family | v10.7-8 |
| 19 | No mixture read (CCEU2 item 9) | `W.read_mixture`, `aux.horizons`, the two-pass decode, `ps.mix_two_pass_equal` | v10.7-9 |
| 20 | No per-stream schedule bits; no log(1 + Δ) (CCEU2 item 10; EU5-T4) | `sch.*` bits per stream; `where`, never `if`; `perf.host_sync_scan`; `log1p_delta` | v10.7-10 |
| 21 | No `scan_kind`; no exact σ_max for new fields; the absence's flow time (CCEU2 item 11, EU4-T4; CCEU1 EU4-m1) | `Family.scan_kind`; `num.sigma_exact(form='gram')` with `sm.sigma_gap`; `sm.flow_ratio` logged | v10.7-11 |
| 22 | EU4 asks for its own lines as the gap step (CCEU3 §3.1 "Other") | `gap_form = own_line(n)`, a `substep` form; `gap.own_line_equal` | v10.7-11 |
| 23 | Absence substeps run batch-wide with saved activations for every row (CCEU2 EU4-T1) | `W.gap_rows` compaction (gather, step, scatter by unique indices) | v10.7-11; §2.4 |
| 24 | `DrainSpec`; a shared recurrence slice; "no ghost" (CCEU2 item 12) | `DrainSpec` apart from `LeafSpec`; `eval.recurrence_slice`; acts-refused families take no ghost tensor | v10.7-4, -12 |
| 25 | **Three definitions of equal state** (CCEU2 item 13) | numel carried across a gap; chunk-carried beside | v10.7-13 |
| 26 | EU3's items: one bank flag, guard name, head start, GH nodes, nests (CCEU2 item 14; CCEU1 EU1-m4) | `tc.bank`; v4 by name; ŝ and ẑ^act biases; 64 nodes; aliases | v10.7-14 |
| 27 | **The crossing guard's wording collides with two of EU3's prints** (CCEU3 T4) | "any threshold read as evidence (log(1/α) or any level reported as evidence)"; two scale statistics registered by name; `bank.scale_only_consumer` | v10.7-14; B.4 |
| 28 | χ•'s clause (CCEU1 EU3-m1), host part | `guard.tcah_his_view_cols` registered in [P-EU3]'s 0b group | v10.7-14 |
| 29 | EU2's items: R-N; supersession of ET3's join; theta walk; active share (CCEU2 item 15, EU2-T2, T3) | R-N in `requires_cells` (+1.2); supersession by recount with its label; `body.theta_walk` per copy; `port.need_active_share` at three points | v10.7-15 |
| 30 | **[P-EUn] rows at CCEU1's recounts; κ̂ and memory rows** (CCEU2 item 16) | v10.7-16's table with de-glued figures beside; v10.7-17 | v10.7-16, -17; B.2 |
| 31 | **The glue artefact: v10's line (3), EU2 C's read and EU5's line (1) are each 2 tokens light** (CCEU1 §0) | binding stays the script's; de-glued printed beside (S 275, C 356, 2,956 over 28 blocks; EU2 C 746 / 825; EU5 394 / 414 / 497) | Count; v10.7-16 |
| 32 | EU3's price omits coverage (CCEU2 EU3-T2; O-6) | coverage ≈ 2.1 beside every set holding an act line or a value-form family | v10.7-7; B.1; B.2 |
| 33 | EU5's price about 15 % low (CCEU2 EU5-T5) | B.2 books 36.27 (filed 31.58 beside) | v10.7-9; B.2 |
| 34 | **B.10 has no `cause_birth` / `write_depth` row** (CCEU3 T1) | the row renamed, with three sub-cells in every column | B.10 |
| 35 | **The never-list is incomplete for this round** (CCEU3 T3) | adds L-bχ, R-N, `sm.lip`, `sm.act`, `cause_birth`'s levels and A3, EU6's K and n_min, O13-1 … O13-5, `cat.state_grad`, `ps.resample = sg`, EU2's E-9 list | B.6 |
| 36 | **Table J owed as the EU columns** (CCEU3 §3.7) | B.10's EU columns are table J, with every label, completed from the files where it has no row | B.10 |
| 37 | The S5 label lacks a clause (CCEU3 §3.3, objection 3) | "… and no bank value is reported as evidence for or against S5" | B.7 |
| 38 | `cat.pop_slots_born`; `hard.categorical` (CCEU3 §7's EV1 row) | the test registered in [P-EU6]'s and [P-EV4]'s 0b group, and [P-EU6] not configurable without it; the kind in v10.7-6 | v10.7-16; v10.7-6 |
| 39 | **The critics' sets on one footing, none ranked, with the cut-order label; Y12 = Y17 merged** (the brief; CCEU2 §4) | B.1: twenty-one distinct sets and seven scale rows; B.9 recounted on the EU proposals | B.1; B.9 |
| 40 | Owners' code-level repairs to be placed as [P-EVn] requirements (CCEU2's two-designer version) | "what each [P-EVn] will find here" | v10.7-16 |

**Serious objections against the parent:** CCEU1's EU1-S1 (row 1) and CCEU2's O-2 (row 8, serious for hosting any new field). Both are repaired. CCEU3 raised none against EU1. **No repair adds a line or a token to any display.**

---

## 2. Code base structure (v10.6 §2 holds; changed files and lines only)

### 2.1 Modules changed or added
- **`body/law.py`**: the one `BodyLaw` and `DeadZone`, EU2's text with BL-1 to BL-8 (§2.3). **`need/port.py`**: the one `NeedPort`. **`num/nrm.py`**: the one normaliser.
- **`harness/registry.py`**: shared-primitive table with owners and source hashes; `body.module_of_record`, `sm.module_of_record`; **`lint/one_body_law.py`**.
- **`harness/own_time.py`**: `W.own_time → (Δ_raw, D_clock, D_flow)`; `fades_clock` per decay.
- **`harness/guards.py`**: `guard.act_reader` v4 (v10.7 revision; §2.2); `leaf_pure` with the per-kind rule; `cleared_only_where_declared`; `bank_no_crossing_reader`; `never_computed`; `tcah_his_view_cols` (registered for the owner).
- **`num/hard.py`**: `hard.path`, `hard.categorical`, `round`'s grid flip, the blacklist, schedule-only counts.
- **`data/iterator.py`**: `iter.keyed_stream` by real frame; `sch.*` per-stream bits; `log1p_delta`; `W.gap_rows` index lists; no ghost for acts-refused families.
- **`harness/read.py`**: `W.read_mixture`, `aux.horizons`, the two-pass decode.
- **`num/sigma.py`**: `num.sigma_exact(W, form)`.
- **`slots/protocol.py`**: `scan_kind`, `gap_form` with `own_line(n)`, `DrainSpec`, `cleared_at_gap`, `max_delay(cfg, form)`, `wants_log1p_delta`.
- **`harness/loop.py`**: `family_loop` v10.7 (§2.4).
- `harness/routes.py`, `rows.py`, `names.py`, `sets.py`, `opt.py`, `mem.py`: v10.7-5, -13 to -17.

### 2.2 The guard procedure v4, v10.7 revision (harness; exempt; phase 0b; synthetic states; 30 lines)

```python
def guard_act_reader(slot, cfg, rng):                                   # v4 (rev. v10.7): -1 lattice per kind, -7 lives and t_s
    for form in slot.reader_forms(cfg):                                 # act forms, or the value-form check if acts refused
        decl, D = slot.source_decl(form, cfg), slot.max_delay(cfg, form)   # the owner's value per (family, form)
        win = D + 20 if D is not None else None                         # None: to the life's end (replay)
        with det_mode(), num.sg_transparent(), num.hard.recording() as H:
            lives = slot.synthetic_lives(cfg, rng, frames=max(600, (D or 600) + 140), cells=PULL_FLOOR_CELLS,
                                         kinds=('event_dense', 'event_sparse') + ('mixed',) * 6)   # eight lives (EU1-m1)
            assert all(window_covers(slot, l, D, rng) for l in lives)   # declared bound on the event-dense life
            ctl = run_from(slot, lives, rng, win, eps='same_key')       # keyed by real frame (v10.7-8)
            assert bit_equal(ctl, run_from(slot, lives, rng, win, eps='same_key')), 'nondeterministic kernel'
            tan = leaves_moved_jvp(slot, lives, rng, win)
            val = leaves_moved_value(slot, lives, rng, win, n=16, corners=4, ref=ctl)
            frc, down = set(), H.tainted(tan, val)
            while (new := {s for s in down if s not in H.forced}):      # forced flips to a fixed point
                for s in new:                                           # at the draw frame and at the site's first taint (EU1-m2)
                    for t0 in {H.draw_frame, H.first_taint(s)}: frc |= leaves_moved_forced(slot, lives, s, t0, win, ref=ctl)
                    H.forced.add(s)
                down |= H.tainted_by_forcing()
            traced = closure(tan | val | frc, slot.derived_leaves(cfg))
            assert traced.elements() <= decl.elements()                 # per element: nothing moved is undeclared
            assert all(lattice_ok(e, kind=slot.state_kind(e)) for e in decl.stored_elements())   # v10.7-4
            assert derived_recompute_equal(slot, lives, cfg) and cleared_only_where_declared(slot, lives)
            if slot.acts_forms:                                         # certificates only where an act reads
                assert realised_paths_ok(slot, decl, lives, rng, modes=('value', 'jvp'))
                assert all(route_registered(l) for l in decl.own_cf)
                G = derive_group(decl, prior_rows=decl.prior_her_rows); assert G.nonempty()
                for cell in PULL_FLOOR_CELLS: check_certificate(slot, form, G, decl, cell, rng)
                check_power(slot, form, G, rho=0.5, n=16, rng=rng)
        log.guard(slot.name, form, traced, H.flip_share(), H.forced_sets(), H.first_taint_frames())   # logs only
        slot.register_guard_hash(form, cfg, decl, rev='v10.7')
```

It reruns on every gate checkpoint of a family with a declared form, and before any second-wave act stage.

### 2.3 The module of record: `BodyLaw`, `DeadZone`, `NeedPort` (EU2 §2.5 with BL-1 to BL-8; the one file each; 30 lines)

```python
class DeadZone(torch.autograd.Function):          # body/law.py: the one dead-zone backward (BL-2)
    @staticmethod
    def forward(ctx, z, beta): ctx.save_for_backward(z); ctx.beta = beta; return z.clamp_min(0.)   # exact relu
    @staticmethod
    def backward(ctx, g): (z,) = ctx.saved_tensors; return g * torch.sigmoid(ctx.beta * z), None

class BodyLaw(nn.Module):                         # the record (EU2 §2.5); owner [P-EV5]; every body in every family is one of these
    n, r_lo, r_b, xi_max, beta_r = 8, 1/172_800, 1.0, 0.9, 10.                      # engineering; beta_r for every dead zone of the lack
    def __init__(s, d_x=260):                                                        # x = [g_own; g_other] per seat
        s.MLPi, s.MLPl = MLP(d_x, 128, 8, act=GELU), MLP(d_x + 1, 128, 8, act=GELU)  # intake iota(x); load l(x, gamma) (BL-4)
        s.th, s.ta = Parameter(zeros(8)), Parameter(full((8,), logit(10/60)))        # theta 0.45; T_a ~ 10 s (BL-8)
        s.register_buffer('x_abs', zeros(d_x))                                       # the absent frame
    def Lam(s, v): return s.r_lo * (s.r_b / s.r_lo) ** sigmoid(v)
    def coef(s, x, gam, D):                                                          # (A, B, l) of S_D at (x, gamma); fp32, TF32 off
        i, l = s.Lam(s.MLPi(x)), s.Lam(s.MLPl(cat([x, gam], -1))); a = exp(-D * (i + l)); return a, (1 - a) * i / (i + l), l
    def step(s, x, gap, D_flow, dt=0.1):                                             # BL-1: D_flow formed by the host's own.time hook
        ag, bg, _ = s.coef(s.x_abs.expand_as(x), ones_like(gap), D_flow)             # absence at the absent frame, gamma = 1
        af, bf, l = s.coef(x, zeros_like(gap), full_like(gap, dt))                   # the real frame, gamma = 0
        ag, bg = where(gap > 0, ag, 1.), where(gap > 0, bg, 0.); return af * ag, af * bg + bf, l   # gap: schedule-tagged
    composed = step                                                                  # v10.6's name, an alias
    def apply(s, b, A, B): return A * b + B                                          # two fp32 ops, each rounded
    def run_ref(s, b0, A, B): return stack(list(accumulate(zip(A.unbind(1), B.unbind(1)), lambda b, ab: s.apply(b, *ab), initial=b0))[1:], 1)
    def run(s, b0, A, B): return run_fused(b0, A, B)                                 # one kernel; __fmul_rn then __fadd_rn (BL-3)
    def rest(s): _, bg, _ = s.coef(s.x_abs, ones(1), inf); return bg                 # birth balance b*(x_abs, 1)
    theta = property(lambda s: s.xi_max * sigmoid(s.th)); T_a = property(lambda s: 60. * sigmoid(s.ta))
    def anticipated(s, b, l): return b * exp(-s.T_a * l)
    def lack(s, b, l): return DeadZone.apply(s.theta - s.anticipated(b, l), s.beta_r)   # +0.0 when met; one backward

class NeedPort(nn.Module):                        # need/port.py: the one port (BL-5, BL-6); vpn H_d = 1, d_q = 32; rp H_d = 7, d_q = 64
    def __init__(s, d_q, H_d, n=8): s.Wd = Parameter(randn(H_d, d_q, n) / sqrt(n * d_q))   # worst ||W_d d|| ~ 0.9 at birth
    def forward(s, base, dn, perm=None):                                             # base [B, H_d, d_q], formed without d
        tilt = einsum('hqv,bv->bhq', s.Wd, dn if perm is None else dn[perm])         # its own kernel call; perm: keyed derangement
        return num.nrm(base + tilt), num.nrm(base)                                   # (need-keyed key, need-free twin); nrm = F.normalize(eps=1e-12)
```

- **`run_fused`** is a Triton (or CUDA) kernel of the same two operations in the same order, forward and reverse, one program per stream. Its source is registered beside `body/law.py` under the same owner.
- **Ψ, ω, τ_c and A's record tail and outer ramp** are [P-EU2] A's (record pricing). The tail reads `BodyLaw.beta_r` through `DeadZone`; the outer ramp is its own β_s = 20 call.
- **The forward of `BodyLaw`** is EU2's bit for bit: one family's chunk computed by EU2's filed text and by this text gives identical (A, B, ℓ), b, b̂ and d̂. It is ET2's bit for bit (`nest.bodylaw_et2`). It differs from EU1's withdrawn text only in a possible −0.0 for +0.0 in `lack`'s dead zone, which no stored leaf reads.

### 2.4 Forward pass and the chunk step (≤ 30 lines; shapes in comments)

```python
def family_loop(slot, batch, st, W, cfg):                               # Family.run_chunk's default (v10.7)
    outs, auxs, trk, drw = [], [], st.trk, st.act_draw                  # drw: past part for frame t, formed after t-1
    for t in range(batch.L):                                            # [B(+M*B), ...] per frame
        s = batch.sched(t)                                              # gap, pad, birth, per-stream sch.* bits, Delta (all tagged)
        live, key = ~s.pad_rows(), batch.key(t)                         # key: (seed, stream, interaction, real frame) (v10.7-8)
        dur = W.own_time(s.Delta, cfg)                                  # (Delta_raw, D_clock, D_flow) (v10.7-3)
        if s.any_gap and slot.gap_form != 'native':                     # 'substep' or 'own_line(n)', n from the schedule
            g = W.gap_rows(s, live)                                     # CPU-side index list: only streams in a gap (v10.7-11)
            ab = batch.absence_row(t, dur, rows=g, log1p=slot.wants_log1p_delta)   # no push, no write
            ab, sa = slot.reenter(st.act, ab, st.take(g), cfg) if cfg.acts else (ab, st.take(g))
            so_g, sub = slot.gap_substep(ab, s.sub(g), sa, W, cfg, key=key.site('absence'))
            st = st.put(g, sub.replace(act=NULL_ACT), clear=slot.cleared_at_gap)    # frozen, or zero where declared
            trk = W.keep.advance_where(g, trk, so_g.aux)
            if cfg.acts: drw = drw.put(g, W.acts.draw(W.acts.typed(slot, so_g, sub, cfg), cfg, key=key.site('draw_gap')))
        fr = batch.frame(t).with_keep(W.keep.serve(trk, slot.keep_lag))
        fr = fr.with_ghost(batch.ghost(t)) if slot.acts_forms else fr  # no ghost for acts-refused families (v10.7-12)
        if slot.gap_form == 'native': fr = fr.with_delta(dur)           # A.11; acts refused
        inp = fr.with_draw(W.acts.complete(drw, fr, cfg, key=key.site('draw')) if cfg.acts else drw)
        inp, st1 = slot.reenter(st.act, inp, st, cfg) if cfg.acts else (inp, st)
        so, st1 = ckpt(slot.step, every=slot.ckpt_every)(inp, s, st1, W, cfg, key=key)   # mixtures read via W.read_mixture
        st = tree_where(live, st1, st)                                  # pad rows keep their state bit for bit
        kf, trk = W.keep.flag_from_aux(so.aux, inp, trk, where=live)    # no grad; no tracker step on pads
        if cfg.acts:
            st = st.replace(act=where(live, inp.act_draw.a, st.act))    # rendered; re-enters at t+1
            drw = tree_where(live, W.acts.draw(W.acts.typed(slot, so, st, cfg), cfg, key=key.site('draw')), drw)
        outs.append((so.mu, so.var, live)); auxs.append(so.aux)         # the loss masks pad rows
    return outs, stack(auxs), st.replace(trk=trk, act_draw=drw)
```

- Every branch is on a run-level flag or a schedule-tagged tensor. `W.gap_rows` is computed on the CPU from the schedule before the chunk runs, so compaction needs no host sync.
- `slot.after_backward(stats)` follows each optimiser step (no gradient; buffers move only there).
- A family with per-stream bits inside its own `step` (for example `sch.resample`) reads `s` and uses `where`.

### 2.5 Tests: new or changed in v10.7 (v10.6 §2.5 holds otherwise)

| Test | Content | Item | Phase |
|---|---|---|---|
| **`body.module_of_record`**, **`lint.one_body_law`**, `sm.module_of_record` | type identity, one source file and hash; no second class or import path | v10.7-1, -2 | 0a |
| **`body.run_fused_bit`** | `run_fused` against `run_ref`: forward bit, backward to tolerance; rounding intrinsics named | v10.7-1 | 0b |
| `body.law_shared` (instances of the one class); `body.scan_vs_run`; `nest.bodylaw_et2` | as v10.6, on the record's class | v10.7-1 | 0b |
| `need.port_*` (twin, split product, write-blind, inert empty, init scale, surrogate reach, sham derangement) | one namespace; `port.*` aliases | v10.7-1 | 0b |
| **`own_time.three`**; `slot.conform.gap_fold` with the stopped clock | v10.7-3 | | 0b |
| **`guard.leaf_pure_acts_refused`**; `lint.tags_not_classes`; `slot.conform.capacity`; `cleared_only_where_declared`; `slot.conform.absence_freezes_rings` (amended) | v10.7-4 | | 0b |
| `rows.drain_target_pull_free` on `DrainSpec`; `rows.drain_nr_printed` | v10.7-4 | | 0b |
| **`slot.conform.routes`** (own prefix only); `names.aliases` (S-n, PSn, EU6's O12-n); **`guard.never_computed`** (O13-1, O13-3) | v10.7-5 | | 0a / 0b |
| `num.path_equal`; `hard.force` for `path`, `categorical`, `round` on grid; `num.hard_blacklist`; the schedule-only count rule | v10.7-6 | | 0b |
| `guard.window_covers` on eight lives; forcing at t and t_s | v10.7-7 | | 0b |
| **`iter.key_chunk_invariant`**; `iter.pad_identity` on a keyed family | v10.7-8 | | 0a |
| `ps.mix_two_pass_equal`; `slot.conform.read` (mixture); `dec.her_targets_equal` per component | v10.7-9 | | 0b |
| `perf.host_sync_scan`; `ps.no_resample_on_gap` (per stream) | v10.7-10 | | 0b |
| **`gap.own_line_equal`**; `num.sigma_exact_forms` | v10.7-11 | | 0b |
| `acts.ghost_slots_disjoint` (skips acts-refused); `slot.conform.protocol` (no ghost requested) | v10.7-12 | | 0a |
| `sets.equal_state` (across a gap; chunk beside) | v10.7-13 | | 0a |
| `guard.bank_no_crossing_reader`; **`bank.scale_only_consumer`**; `acts.head_init_matches_prefit`; `ctg.gh_nodes_64`; `guard.tcah_his_view_cols` | v10.7-14 | | 0b |
| `sets.requires_cells` (R-N added) | v10.7-15 | | 0a |
| `cat.pop_slots_born` (registered for [P-EU6] / [P-EV4]) | v10.7-16 | | 0b |
| **`nest.v20_1`** (three parts), `nest.eu_on_et`, `nest.ev_on_eu`, `nest.departures` | v10.7-16, -20 | | 0a / 0b |

**Nothing trains until phase 0a passes; no gate runs until its own 0b group passes.** These are code tests on synthetic tensors, not experiments.

## 3. Shapes, parameters, cost and memory

- **Parameters:** every v10 setting as v10 (≈ 0.70–1.28 M). **v10.7 adds none of its own:** the registry, the lattice rule, three durations, keyed streams, compaction, the mixture read and the hard kinds have no parameters.
- `BodyLaw` (≈ 70 k per copy) and `NeedPort` (H_d × d_q × 8: 3.6 k at 7 × 64 × 8; 256 at 1 × 32 × 8) are owners' parameters, counted in their rows. So are EU4's 211,873, EU5's and EU6's.
- **State:** v10's per setting; per family as filed. Equal state is counted across a gap (v10.7-13).
- **Inputs and outputs:**
  - inputs: both people's 65 cleaned features and validity per 100-ms window after the input stage; schedule tensors (tagged, with per-stream `sch.*` bits and `log1p_delta` where asked); `inp.ghost` [B, L, K + 2, d_z] only for act families;
  - outputs: (μ, σ²) per target person and horizon (moment-matched for mixture families, with components to `score`) and, with acts, her typed act.
- **Compute per frame:** v10's (1.9–19 M multiply-adds forward, both seats), unchanged. Hosted families as filed: `BodyLaw` ≈ 0.07 M MAC per seat-frame; J-sm ≈ 0.27 M; EU5's decode 16–32 M live. **Every hosted family stays inside the 10-Hz live budget on the Mac** (`slot.conform.cost`).
- **Harness cost:** coverage ≈ 2.1 data-centre GPU-h beside every set with an act or value-form family (v10.7-7); the identity and lint tests are seconds of CPU; V2.pk-d 0.1–0.3 CPU.
- **Memory:** v10.7-17. **Disk:** ≈ 75–110 GB as v10.6.

## 4. Training data and objective (v10 §4 holds)

- **Data:** the Seamless Interaction **train** split. Each life chains interactions; each frame carries both people's 65 cleaned features and validity per 100-ms window (training/data/README.md and loader.py, for shapes only; no data opened), after the one offline input stage (V1, V2.pk-d, Q′), plus declared negative windows from the fp32 readings cache.
- **Gaps** follow the **synthetic gap law (labelled)**, with one gap-blind definition per family. They run by the reference absence row on the frame after the gap (Δ_raw, D_clock, D_flow), by a family's own lines (`own_line(n)`), or by a native-Δ step (A.11). With replay in a set, chunk ends move and pads fill them; **draws follow the real frame, so the moved ends change no draw.**
- **Objective:** L_total is the sum of:
  - L_pred: the masked Gaussian NLL of both people's observed features at 2–30 s horizons; her targets from code°, his from code• under `strong`; moment-matched for mixture reads;
  - the VIB term;
  - each setting's own learned-state terms;
  - each slot's declared `score` terms: the hosted families' own (EU2 B's L_VAP and L_read; EU3's L_grow and E's L_self; EU3's L_self per line; EU5's L_mix and L_G with the log-mass carried, [P-EV3]'s; EU2 A and C, EU4 and EU6 none beyond L_pred);
  - the K4 terms at (0.4, 0.2, 0.4), word clause at factor 1.

  **The guards, the coverage runs, forced flips, the hard-site and pad records, the ghost, κ̂, the dead time, the input stage, the identity tests, every evaluation and every log carry no gradient.**
- **No term rewards, scores or selects his expressions.** Every term is a likelihood of both people's features, changes and voice activity; L_grow pays as much for predicting that he will not change; L_self fits her own command.
- **Learned, not derived:** every rate, gain, key, lift, law, bet, tag, intake, load, level, projection, flow, hypothesis, category, act head and need port is fitted to this objective. `beta_r`, the ladder, W_d's initial scale, K + 2, ε_max, the tolerances, the substep schedule, the capacities and the clock declarations are labelled engineering. **No named situation, behaviour or emotion category appears in any line, head, flag, slot, type, test, record, route or log name**; `names.lint` runs on every filed slot, new fields included.
- **Why this objective gives her state what the Principles ask:** v10 §4 holds. Forecasting both people over 2–30 s from a state carried across gaps makes the state hold whatever of the lived past predicts each person's next minute. Reading him through her own body map puts the other in her coordinates (Principle 3). No label enters (Principle 1).

  v10.7 adds two things. Every family that carries a body (Principles 2 and 6) now carries the **same object**, so a comparison between them compares how the body is read, never two bodies. And every family, old or new, trains on the same inputs, the same three durations across an absence, the same draws at the same real frames and one act-reader contract, so what differs in any comparison is the operation.
- **Batching:** chunks of 600 frames at B = 64; state detached between chunks with each slot's `carry`; reset only at a life's birth.

## 5. Recipe, gate, baselines (v10.6 §5 holds)

- **Gate:** 20 % of a full run per supported setting, after its 0b group. Alive bands come before Rule A. Owners' alive conditions are printed:
  - EU2 per variable with both reach bars, and `port.need_active_share` at three points;
  - EU3's null-drift probe and `es4.read_sat` both signs;
  - EU4's scale-free use bar (the share of Π's pre-activation variance from z's columns), [P-EV2]'s to file;
  - EU5's distinct-ancestor bar and pre-resampling ESS, [P-EV3]'s;
  - EU6's `cat.median_lifetime` and capacity share, [P-EV4]'s.
- **Baselines:** v10.6's, plus each EU owner's:
  - EU2 against V-N, R-N, L-bχ, L-b, the need-free twins, ES5 main at equal state;
  - EU3 E against the record line; the record line against ET6's J-tc-a at `nest.tcah_tca`;
  - EU4 against J-vp and the body at equal state, and its R = 1 cell;
  - EU5's C1, C2 and C6;
  - EU6's A1, A2, A4 and the EH2 cell at K = 306.

  Every one is at equal state by v10.7-13.
- **Every comparison runs at one input stage (one hash), one gap placement and chunk-boundary hash, one `qc.dead_time`, and one keying (v21's).**

## 6. Comparison with existing operations (v10.6 §6 holds; what v10.7 adds)

- **Attention, SSMs (S4, Mamba), linear attention and fast weights (DeltaNet, GDN, Titans, TTT), gated cells (LSTM, GRU), memory networks (NTM, DNC), Kalman fast weights:** v10's comparison holds for the map family: a per-block softmax read over a Kalman-gain fast-weight map with certainty. Each hosted family carries its owner's comparison and the critics' special cases:
  - EU2 B at W_d ≡ 0 is J-vp; C at W ≡ 0 ∧ L-b is ES5 main;
  - EU3's record line nests ET6's J-tc-a;
  - EU4 is an R-dimensional MLP-RNN with a Lipschitz bound, whose linear corner is X3-A2;
  - EU5 is a PF-RNN with a mixture read and, with the mass carried, FIVO at its exact cell;
  - EU6 is normalised linear attention over K keys with births off, and a near special case of EH2.
- **The module of record is a software-engineering device, not a modelling one.** One parameterised law, instantiated per family, is what a shared layer class is in any deep-learning library. What is specific here is the identity test and the AST lint: two families claiming "the same law" are checked to be the same code object, and the fused kernel is checked against an unfused reference.
- **Keying draws by real frame** is the counter-based random-number design of Philox (from memory: Salmon et al., 2011), applied so that a sequence model's stochastic regularisers and a particle filter's resampling are invariant to how the stream is chunked.
- **The per-kind lattice** keeps v10.6's security-lattice reading (from memory: Denning's lattice model). A state no act reads needs only the one class its inputs give it.
- **Nothing in v10.7 can represent anything v10 could not.** It makes "one law" true in code, lets the three new fields run on the harness without a new member each, and makes every random draw a function of the recording, not of the batching.

## 7. Ingredients, and what was left out (v10.6 §7 holds; additions)

**Added (engineering):**
- one module of record with an identity test (CCEU1 EU1-S1);
- three durations (CCEU2 O-1);
- the per-kind lattice and `cleared_at_gap` (CCEU2 O-2; CCEU1 EU1-m3);
- counter-keyed draws by real frame (CCEU2 O-5);
- the mixture read and the two-pass decode (EU5 through CCEU2);
- schedule-only counts and gap-row compaction (CCEU2 EU4-T1);
- the Gram-matrix σ_max (CCEU2 EU4-T4);
- forcing at first-taint frames and coverage on event-dense lives (CCEU1 EU1-m1, m2).

**X-files through their owners:** v10's list (op-round-EA/X1–X3), plus EU2–EU6 as each cites them:
- research/keramati-gutkin-2014-homeostatic-rl.md, research/sterling-2012-allostasis.md;
- research/kumaran-2016-cls-updated.md;
- research/levinson-torreira-2015-turn-taking-timing.md;
- research/nair-2023-vmhvl-line-attractor.md, research/vinograd-2024-causal-line-attractor.md, research/mastrogiuseppe-ostojic-2018-low-rank-rnn.md (EU4);
- research/barrett-constructed-emotion.md, research/smith-parr-friston-2019-simulating-emotions.md (EU6);
- the VAP and e-process sources through ES3 and ES4;
- the SMC sources EU5 verified by search.

**Left out:**
- any change to a display;
- any value, line, price or column of EV2–EV6 (each is [P-EVn]);
- the owners' choices that their EV successors own:
  - the hard-tanh arm or the relabel (EU4-S1);
  - EU4's substep schedule (CCEU2's τ_ref = 1 s or CCEU1's h ≤ 0.1 on a constant);
  - EU5's log-mass and exact cell (EU5-S1);
  - EU6's rebirth form (a) or (b), k* by least mass, n₀ = n_min + softplus;
  - the `sg` arms;
  - J-sm·𝒮, J-ps·sm and J-cat-b themselves;
- any κ̂ presented as measured;
- any join of this file's own.

## 8. What could reach Claude

Nothing. No line, head, act, twin, ghost, draw record, reading, keep flag, slot state, body value, need key, slow state, hypothesis, weight, category, mask, prototype, outcome sum, score term, bank, perm bank, crossing, scale statistic, projection, tag, store item, κ̂, guard result, trace, forced-flip record, identity-test result, hard-site record, lineage record, dead time, kept-column table, evaluation or checkpoint choice produces text or enters a prompt. `guard.no_prompt` is extended to every [P-EVn]. **No fixed text for Claude is proposed.** No category, slot index or probe of EU6 reaches Claude, and naming by Claude is not opened here. Every route to the forecast handle is guarded (B.7).

## A.10 The slot contract v10.7 (v10.6's table holds; changed items)

| # | Item | What the slot must give (v10.7 changes in bold) | Test |
|---|---|---|---|
| 2 | Protocol | v10.6's; **`scan_kind`; `gap_form ∈ {substep, own_line(n), native}`; `max_delay(cfg, form)` per form; `wants_log1p_delta`; `DrainSpec`** | `slot.conform.protocol` |
| 4 | Time | **three durations; each "fades" decay declares its clock (`clock` default, or `raw`); `cleared_at_gap` only for input windows and own-output rings** | `gap_fold`, **`own_time.three`**, `absence_freezes_rings` |
| 9 | Routes and classes | **the lattice per state kind; the owner's prefix only** | `leaf_pure`, **`leaf_pure_acts_refused`**, `slot.conform.routes` |
| 12 | Determinism | v10.6's; **every random draw from `iter.keyed_stream` by real frame** | `det.control_equal`, **`iter.key_chunk_invariant`** |
| 25 | Shared primitives | **one file and one owner per primitive; a user imports it and never copies it** | **`body.module_of_record`**, `lint.one_body_law` |
| 26 | New-field contract | A.11 v10.7 | `slot.conform.contract_new` |
| 27 | **Equal state (new)** | **numel carried across a gap, chunk-carried beside** | `sets.equal_state` |

## A.11 The generic slot contract for new fields, v10.7 ([P-EU4]–[P-EU6], [P-EV2]–[P-EV4], and any later one)

v10.6's N1–N18 hold, amended as marked; N19–N23 are new. Nothing here constrains what the operation is; it constrains how it is run, checked and priced.

| # | The family supplies | Hook or rule in v10.7 | Test |
|---|---|---|---|
| N3 (amended) | **`gap_form ∈ {substep, own_line(n), native}`**; `own_line(n)` runs its own lines at the absent input n times, n from the schedule only | v10.7-11 | `gap_fold`; **`gap.own_line_equal`**; `gap_native` |
| N4 (amended) | its `own.time` stance per state part, the variables declared held, **and each fade's clock** | v10.7-3 | `rows.u`; `own_time.three`; B.5 |
| N5 | `capacity` with a validity mask; births and deaths as masked writes | as v10.6 | `slot.conform.capacity` |
| N6 (amended) | thresholds, selections and samplings through `num.hard`, with **`hard.categorical`, `hard.path` and `round` on the grid**; **counts from the schedule only**; nothing registered on the blacklist | v10.7-6 | `num.hard_registered`; `hard.force` per kind |
| N7 (amended) | `acts_forms` (normally ∅); **under ∅, {source} on every stored element**; `LeafSpec` and `max_delay` for her-source inputs; descriptive tags as labels | v10.7-4, -7 | value-form check; `leaf_pure_acts_refused` |
| N10 (amended) | a body through `body.BodyLaw` and a need key through `need.NeedPort`, **imported from the module of record**; any primitive shared with another family registered with one owner | v10.7-1, -2 | `body.module_of_record` |
| N11 (amended) | `requires_cells`: its equal-state cell **counted across a gap** against the nearest earlier line, and any ablation written before a run | v10.7-13 | `sets.equal_state`, `sets.requires_cells` |
| N13 (amended) | routes in its prefix: **O12- slow manifold, O13- particles, O14- categories, O15- the next new field**; never-computed routes registered as such | v10.7-5 | `slot.conform.routes`; `guard.never_computed` |
| N14 (amended) | its B.10 column, **including the `cause_birth` / `write_depth` row** | B.10 | `slot.conform.table`; `rows.no_place` |
| N15 (amended) | memory and κ time shares on CCEQ2's footing **with `scan_kind`** | v10.7-17 | `mem.reserved`; `perf.block_profile` |
| **N19** | every random draw from `iter.keyed_stream`, with its site name | v10.7-8 | `iter.key_chunk_invariant`; `iter.pad_identity` |
| **N20** | a mixture read, if any, through `W.read_mixture` with `aux.horizons` | v10.7-9 | `slot.conform.read` (mixture) |
| **N21** | per-stream bits through `sch.*` and `where`; no `if` on a [B] tensor | v10.7-10 | `perf.host_sync_scan` |
| **N22** | `DrainSpec` for every scope it offers, n.r. scopes printed | v10.7-4 | `rows.drain_target_pull_free` |
| **N23** | `cleared_at_gap` declarations | v10.7-4 | `absence_freezes_rings`; `cleared_only_where_declared` |

N1, N2, N8, N9, N12, N16, N17 and N18 hold as v10.6.

---

# §B. Harness v21 (exempt from the count)

v21 is EU1's v20 with these changes:
- every EU-critic objection to the harness repaired;
- the EU blocks booked;
- the EU critics' sets re-summed on CCEQ2's one κ footing;
- table J as the EU columns, with the `cause_birth` / `write_depth` row;
- bound to code base v10.7.

**It decides no operator switch, chooses no training set, ranks no set, and proposes no fixed text for Claude.** The final training set is the operator's (brief.md S0, Q16). Every section of v20 not amended here holds.

## B.0 What v21 changes from v20, in one list
1. **The decision-ready table re-sums the EU critics' sets** (CCEU1's P1–P3 and scale rows; CCEU2's Q1–Q3, its Z1–Z16 re-sum of v20's Y1–Y17 with Y12 = Y17 merged, and its scale rows; CCEU3's proposal, variants and scale rows). That makes **twenty-one distinct sets and seven scale rows**, on CCEQ2's κ footing per card with CCEU2 §3's κ̂, the L-heavy column and sensitivities beside. **None is ranked** (B.1).
2. **The EU blocks booked**, EU5 at its corrected 36.27 and EU2 C with R-N (B.2).
3. The module of record, the identity test, keyed streams and equal state in the run order (B.3).
4. **The crossing-guard wording narrowed, with the two scale statistics registered**; the new 0b groups (B.4).
5. **The stance column for the EU slots**, with the critics' labels (B.5).
6. **The never-list completed for round EU** (B.6).
7. **Routes renumbered** (O12-, O13-, O14-; O15- reserved); O13-1 and O13-3 never computed; the S5 clause (B.7).
8. **Labels** owed by the EU critics (B.8).
9. **The cut rule recounted** on the EU proposals (B.9).
10. **B.10: the row "Erasing or overlaying; `cause_birth`; `write_depth`"; the EU columns = table J**, completed from the files; [P-EVn] columns pending.

## B.1 The decision-ready table: the EU critics' sets (none ranked, none chosen)

**Columns.**
- *Data-centre*: A100-80G-class GPU-h, central, net of phase 0, on v15's footing.
- *Home days at κ 1.3 / 1.6 / 2.0*: planning columns (days = GPU-h × κ / 24).
- **4090 and 3090**: home hours and days on **CCEQ2's one footing** with CCEU2 §3's κ̂ per block: map family and g3 1.42 / 1.87; cache 1.80 / 2.35; EQ6 1.10 / 1.54; **EU2 A lean 1.67 / 2.15; A acts 1.29 / 1.67; B and V-N 1.16 / 1.68; C 1.30 / 1.68; ET3 main 1.30 / 1.67; EU3 record line and E 1.18 / 1.66; I 1.10 / 1.54; EU4 1.05 / 1.45; EU5 1.02 / 1.42; EU6 1.28 / 1.70.**
- *L-heavy*: CCEQ2 O-4's sensitivity (map family 1.11 / 1.30; EQ6 0.97 / 1.17; A 1.55 / 1.95; A acts 1.10 / 1.30; B and V-N 0.95 / 1.23; E and H 1.02 / 1.25; I 0.97 / 1.17; C and ET3 main 1.14 / 1.34; EU4 0.95 / 1.23; EU5 0.85 / 1.05; cache unchanged). It is not given for EU6, so its rows print "—".

**None of these κ̂ is measured; phase 0a's profile replaces every home column.** The arithmetic is in /tmp/claude-0/EV1/sets.py (private, not evidence). It reproduces CCEU2's Z1–Z16 and scale rows to the hundredth. The one exception: CCEU2's EU5 scale row used 36.2 in its sum and quoted 36.3; the correction it states, (31.58 plus ⅙ of the decoding cells), is **36.27**, booked here, so that row reads 220.37, not 220.30.

**Blocks** (net, central): anchor 146.9; EN2 lean 20.75; g3 3.9; cache 0.75; EQ6 lean 15.7; **EU2 A lean 13.7; A acts 4.6; B (J-vp) 9.67 (6.24 chunk-batched, only after the profile); V-N 1.86; J-vp-n main 3.11 (only under its rule); C 40.8 (with R-N 1.2); ET3 main 33.1; EU3 record line 10.4; E 15.2; I 13.0; EU4 main + V-SM 22.95; EU4 hard-tanh gate cell 2.7 (CCEU1's estimate); EU5 lean 36.27 (31.58 filed); EU6 21.1.**
- Base (CCEU1, CCEU2) = anchor + EN2 + EQ6 + cache = **184.10**.
- CCEU3's base adds g3 = **188.00**.
- Under EU3 the act line J-tc-a is the record line (10.4, in place of 10.86), so v20's Y12 and Y17 are one set (Z12).

**Label, printed above this table and wherever it is quoted:** "**The cut order applies only inside a set the operator has chosen, on an overrun the operator has accepted. It never selects, ranks or proposes a set. The order of rows below follows the critics' files, not any preference.**"

| Set (not a ranking) | Critic(s) who named it | Blocks (EU) | Data-centre | Home days at κ 1.3 / 1.6 / 2.0 | **4090: h; days** | **3090: h; days** | L-heavy days 4090 / 3090 |
|---|---|---|---|---|---|---|---|
| **Z1** | CCEU1 P1 = CCEU2 "Q2 + V-N" (v20's Y1) | base + A + B + V-N | **209.33** | 11.34 / 13.96 / 17.44 | 293; **12.2** | 388; **16.2** | 9.8 / 11.6 |
| **Z2** | v20's Y2 (CCET1 H2), re-summed by CCEU2 | base + A + A acts + E | **217.60** | 11.79 / 14.51 / 18.13 | 303; **12.6** | 402; **16.7** | 10.2 / 12.1 |
| **Z3** | v20's Y3, re-summed | base + C (with R-N) | **224.90** | 12.18 / 14.99 / 18.74 | 310; **12.9** | 408; **17.0** | 10.4 / 12.2 |
| **Z4** | CCEU2 Q1 (v20's Y4) | base + B | **193.77** | 10.50 / 12.92 / 16.15 | 268; **11.2** | 356; **14.8** | 8.8 / 10.4 |
| **Z5** | CCEU2 Q2 (v20's Y5) | base + A + B | **207.47** | 11.24 / 13.83 / 17.29 | 291; **12.1** | 385; **16.0** | 9.7 / 11.5 |
| **Z6** | CCEU2 Q3 (v20's Y6) | base + A + A acts + B | **212.07** | 11.49 / 14.14 / 17.67 | 297; **12.4** | 393; **16.4** | 9.9 / 11.8 |
| **Z7** | v20's Y7, re-summed | base + A + A acts + I | **215.40** | 11.67 / 14.36 / 17.95 | 300; **12.5** | 397; **16.5** | 10.1 / 11.9 |
| **Z8** | v20's Y8, re-summed | base + g3 + A | **201.70** | 10.93 / 13.45 / 16.81 | 285; **11.9** | 376; **15.7** | 9.5 / 11.2 |
| **Z9** | CCEU3 "for scale" (v20's Y9) | base + g3 + A + A acts | **206.30** | 11.17 / 13.75 / 17.19 | 291; **12.1** | 384; **16.0** | 9.7 / 11.5 |
| **Z10** | **CCEU3 proposal** (v20's Y10) | Z9 + B + V-N | **217.83** | 11.80 / 14.52 / 18.15 | 304; **12.7** | 403; **16.8** | 10.2 / 12.1 |
| **Z11** | v20's Y11, re-summed | Z10 + J-vp-n main (only under its rule) | **220.94** | 11.97 / 14.73 / 18.41 | 308; **12.8** | 408; **17.0** | 10.3 / 12.2 |
| **Z12** | v20's Y12 **= Y17** (merged under EU3) | Z9 + EU3 record line | **216.70** | 11.74 / 14.45 / 18.06 | 303; **12.6** | 401; **16.7** | 10.2 / 12.0 |
| **Z13** | v20's Y13, re-summed | Z9 + C (with R-N) | **247.10** | 13.38 / 16.47 / 20.59 | 344; **14.3** | 452; **18.9** | 11.7 / 13.8 |
| **Z14** | v20's Y14 | Z8 + ET3 main | **234.80** | 12.72 / 15.65 / 19.57 | 328; **13.7** | 431; **18.0** | 11.1 / 13.1 |
| **Z15** | v20's Y15 | Z9 + ET3 main | **239.40** | 12.97 / 15.96 / 19.95 | 334; **13.9** | 439; **18.3** | 11.3 / 13.3 |
| **Z16** | v20's Y16, re-summed | base + g3 + C (with R-N) | **228.80** | 12.39 / 15.25 / 19.07 | 315; **13.1** | 415; **17.3** | 10.6 / 12.4 |
| **Z17** | **CCEU1 P2** | base + A + EU4 | **220.75** | 11.96 / 14.72 / 18.40 | 304; **12.7** | 402; **16.8** | 10.2 / 12.2 |
| **Z18** | CCEU1 (P2 with the hard-tanh cell) | Z17 + EU4 hard-tanh cell | **223.45** | 12.10 / 14.90 / 18.62 | 306; **12.8** | 406; **16.9** | 10.3 / 12.3 |
| **Z19** | **CCEU1 P3** | base + B + EU5 (corrected) | **230.04** (CCEU1, filed EU5: 225.35) | 12.46 / 15.34 / 19.17 | 305; **12.7** | 407; **17.0** | 10.1 / 12.0 |
| **Z20** | **CCEU3 variant** ("the same + EU6") | Z10 + EU6 | **238.93** | 12.94 / 15.93 / 19.91 | 331; **13.8** | 439; **18.3** | — |
| **Z21** | CCEU3 variant | base + g3 + A + A acts + EU6 | **227.40** | 12.32 / 15.16 / 18.95 | 318; **13.3** | 420; **17.5** | — |
| *scale* s1 | CCEU1; CCEU2 | base + EU4 | 207.05 | 11.22 / 13.80 / 17.25 | 281; 11.7 | 373; 15.5 | 9.4 / 11.1 |
| *scale* s2 | CCEU1; CCEU2 | base + EU5 (corrected) | 220.37 (filed: 215.68) | 11.94 / 14.69 / 18.36 | 294; 12.2 | 391; 16.3 | 9.7 / 11.5 |
| *scale* s3 | CCEU1; CCEU2 | base + EU6 | 205.20 | 11.12 / 13.68 / 17.10 | 284; 11.8 | 375; 15.6 | — |
| *scale* s4 | CCEU2 | Z5 + EU4 | 230.42 | 12.48 / 15.36 / 19.20 | 315; 13.1 | 418; 17.4 | 10.6 / 12.7 |
| *scale* s5 | CCEU3 | Z10 + EU4 | 240.78 | 13.04 / 16.05 / 20.07 | 329; 13.7 | 437; 18.2 | 11.1 / 13.3 |
| *scale* s6 | CCEU3 | Z10 + EU3 record line | 228.23 | 12.36 / 15.22 / 19.02 | 317; 13.2 | 421; 17.5 | 10.6 / 12.6 |
| *scale* s7 | CCEU3 | Z10 + EU5 (corrected) | 254.10 (CCEU3, filed: 249.41) | 13.76 / 16.94 / 21.18 | 341; 14.2 | 455; 18.9 | 11.5 / 13.7 |

**Sensitivities (beside, not in the sums):**
- **v10.7's coverage ≈ +2.1** (v20's 1.5, plus the eight lives and the first-taint forcing) in every row above;
- the body ladder's re-runs: +0.98 (A), ≈ 0.9 (B), ≈ 1.2 (C);
- EU3's saturation reruns: +0.47 (E), +0.38 (I);
- the `ghost_k` cells: +0.92 / +0.93;
- `fd`, an unbooked option: +0.88;
- EU4's n_max = 1,024 cell: ≈ +0.5, only if `sm.horizon_hit` > 0.25;
- EU5's `sg` arm at full scale: +2.16, only if its lineage rule fires;
- the unfused body runner: ≤ 0.3;
- EU2's and EU4's phase-0b groups: 0.55 and 0.2;
- the V2.pk-d CPU pass: 0.1–0.3;
- `body.init_from`: no hours, a run-order dependency.

**What v21 adds to any set:** nothing booked beyond these blocks and the coverage line beside. **[P-EVn] blocks are in no set until filed.** A set holding an EU block is priced at the EU filing and shows "[P-EVn] pending" for the EV file that deepens it: EV5 for EU2, EV6 for EU3, EV2 for EU4, EV3 for EU5, EV4 for EU6. Prices for the joins (J-sm·𝒮, J-ps·sm, J-cat-b) come from their owners.

**What each set trains, gates and draws** (facts from the files; none chosen):

| Set | Trained to full runs | Gated only / booked cells | Rows drawn beyond the shared ones | Not in the first wave |
|---|---|---|---|---|
| Z1, Z4, Z5 | map family, EN2, EQ6, (A), B | V-N where held; B's arms; V-T | ϑ_N site with no effect (no acts); B's "moves" n.r.; "one law, separate parameter copies" where A and J-vp-n share a set | acts; replay; new fields |
| Z2 | base + A + J-allo-a + E | E's arms; the perm arm at gate scale; both crossing guards | ϑ_N with an argument (a proxy on Seamless); his mark by his own-view law | replay; turn-taking; new fields |
| Z3, Z13, Z16 | base, (g3, A, acts), C | **L-bχ, L-b, R-N**; the need-free twin; ES5 main at equal state | the joint (absence flow, `gap_replay`) draw; `floor_reach` ½ / ½; **pads and the margin for every family; draws unchanged by them (v10.7-8)** | acts beyond J-allo-a; new fields |
| Z6, Z9, Z10, Z11 | + A acts (J-allo-a) | J-allo-a's gate (the fifth AC line); V-N in Z10–Z11 | ϑ_N with an argument | replay; new fields |
| Z7 | base + A + J-allo-a + I | I's arms | I's bank n.s. against `omission.stings` (printed) | replay; turn-taking |
| Z8 | base + g3 + A | A's arms | ϑ_N site with no effect | acts; replay |
| Z12, s6 | + EU3's record line | its gate; `tc.draw_as_ghost`; `guard.tcah_his_view_cols` | his mark by his own-view law; C at every (pull, floor) cell | replay |
| Z14, Z15 | Z8 / Z9 + ET3 main | replay's lesion cells | as Z3 (main: no L-bχ, L-b, R-N) | Z15 as Z9 |
| Z17, Z18, s1, s4, s5 | + EU4 | EU4's V-SM cells, the R = 1 gate cell; **Z18: the hard-tanh gate cell** | EU4's (on, 0) cell drawn once; the inherited-flow label; under `sm.lip = one` the resting set is one point (label, B.8) | acts; replay |
| Z19, s2, s7 | + EU5 | C1, C2 (and C6 if [P-EV3] books it); `ps.mass_unbiased` | the weights' and spread's n.s. cells printed; **O13-1 and O13-3 never computed** | acts; replay |
| Z20, Z21, s3 | + EU6 | A1, A2, A4 and the EH2 cell at K = 306; `cat.pop_slots_born` | **`cause_birth` drawn ⅓ per level**; the (erase, pull on) label; `cat.born_this_life`, `cat.capacity_share`, `cat.remnant_share` per level | acts; replay |

**Reading the tables (facts, no ranking).**
- Twenty-one distinct sets cover every EU critic's proposal and variant, and every v20 set carried and re-summed on the EU blocks (Y12 and Y17 are one set, Z12).
- CCEU1's P1 and CCEU2's "Q2 + V-N" are one set (Z1); CCEU2's Q1–Q3 are Z4–Z6; CCEU3's proposal is Z10.
- At κ 1.6 they take **12.92–16.47 days**. On the one footing they take **11.2–14.3 days on a 4090 and 14.8–18.9 on a 3090**; under the L-heavy sensitivity, 8.8–11.7 and 10.4–13.8 where it is given.
- **Every EU block adds 0.1–1.1 days on a 4090, except C (2.2 days) and EU5 (1.5 days corrected).** The anchor dominates every sum.
- **Configurable only after v10.7:**
  - every set holding EU2's blocks needs v10.7-1, -3, -7, -8 and -15;
  - every set holding EU3's needs -6, -7 and -14;
  - a set with a new field needs -3 to -5, -13, that field's own items (v10.7-16's status column) **and its [P-EVn] code fix where the filed code raises** (EU4's substep count; EU5's per-stream branch).

## B.2 Blocks on the EU files (data-centre, central (low–high); net of phase 0b; sensitivities beside)

| Block | v20 (ET) | **v21 (EU)** | κ̂ 4090 / 3090 | L-heavy 4090 / 3090 | Home h 4090 / 3090 | Source |
|---|---|---|---|---|---|---|
| H10 harness items | as v20; coverage 1.5 beside | as v20; **coverage ≈ 2.1 beside**; the identity tests and lints in seconds | ≈ 0.9 / 1.1 (L) | — | 1.9 / 2.3 | v10.7-7 |
| **EU2 A lean** | ET2 13.7 | **13.7** | 1.67 / 2.15 | 1.55 / 1.95 | 22.9 / 29.5 | CCEU2 §3 |
| EU2 A acts | 4.6 | **4.6** | 1.29 / 1.67 | 1.10 / 1.30 | 5.9 / 7.7 | CCEU2 §3 |
| **EU2 B** (J-vp with EQ6) | ET5 9.67 | **9.67 filed; 6.24 chunk-batched after the profile** | 1.16 / 1.68; 1.52 / 2.18 | 0.95 / 1.23 | 11.2 / 16.2 | CCEU2 §3 |
| V-N; J-vp-n main | 1.86; 3.11 | **1.86; 3.11 only under its rule** | 1.16 / 1.68 | 0.95 / 1.23 | 2.2 / 3.1 | CCEU2 §3 |
| **EU2 C** | ET3 join 39.6 | **40.8 (with R-N 1.2)** | 1.30 / 1.68 | 1.14 / 1.34 | 53.0 / 68.5 | CCEU2 §2.1 |
| ET3 main | 33.1 | 33.1 (no port, so no R-N) | 1.30 / 1.67 | 1.14 / 1.34 | 43.0 / 55.3 | — |
| **EU3 record line / E / I** | ET4 H 10.4; E 15.2; I 13.0; ET6 J-tc-a 10.86 | **10.4 (replaces J-tc-a) / 15.2 / 13.0** | 1.18 / 1.66; 1.18 / 1.66; 1.10 / 1.54 | 1.02 / 1.25; 0.97 / 1.17 | 12.3 / 17.3; 17.9 / 25.2; 14.3 / 20.0 | CCEU2 §3 |
| EU3 J-ct-ag / J-iv-a / J-ta″ | 7.95 / 4.85 / 8.6 | the same | ≈ 1.16 / 1.51; 1.25 / 1.65; 1.34 / 1.85 | — | 9.2 / 12.0; 6.1 / 8.0; 11.5 / 15.9 | CCEU2 §3 |
| **EU4 J-sm** (main 13.5 + V-SM 9.45) | — | **22.95 (conservative; CCEU2 §2.3)** | **1.05 / 1.45** (owner's 1.30 / 1.67: 29.8 / 38.3 h, beside) | 0.95 / 1.23 | 24.1 / 33.3 | CCEU2 §3 |
| EU4 hard-tanh gate cell | — | **2.7** (CCEU1's estimate; only in sets that hold it) | 1.05 / 1.45 | 0.95 / 1.23 | 2.8 / 3.9 | CCEU1 §9 |
| **EU5 lean** (N = 16) | — | **36.27 corrected** (31.58 filed beside) | **1.02 / 1.42** | 0.85 / 1.05 | 37.0 / 51.5 | CCEU2 §2.4 |
| **EU6 total** | — | **21.1** (conservative) | **1.28 / 1.70** (owner's 1.30 / 1.67 beside) | — | 27.0 / 35.9 | CCEU2 §3 |
| EQ6 lean | 15.7 | 15.7 | 1.10 / 1.54 | 0.97 / 1.17 | 17.3 / 24.2 | — |
| [P-EV2] … [P-EV6]; J-sm·𝒮, J-ps·sm, J-cat-b | — | owners' when filed (A.11 N15). Planning adders only: J-sm·𝒮 ≈ J-sm main + 0.3–1.0 + a sham cell ≈ 0.5; J-ps·sm ≈ EU5 lean (CCEU2 §6) | owners' | owners' | — | — |

## B.3 Run order (v20 B.3 holds; changes)
1. **Phase 0a:**
   - **`body.module_of_record`, `lint.one_body_law` and `sm.module_of_record` first, before any other test of a family that holds a shared primitive**;
   - `iter.key_chunk_invariant`; `iter.pad_identity` on a keyed family;
   - `sets.equal_state` traced for every booked cell; `slot.conform.routes`; `nest.v20_1` (1) at `iter.key_form = v20`;
   - then v20's items.
2. **Phase 0b, field by field:**
   - each slot's conformance group with v10.7's tests;
   - **`own_time.three`**; **`guard.leaf_pure_acts_refused`** in every acts-refused family;
   - `guard.act_reader` v4 (rev. v10.7) in every group with a declared act form, with its value-form check in every acts-refused family that has her-source inputs;
   - `gap.own_line_equal` wherever `own_line(n)` is declared;
   - **`body.run_fused_bit`** before any family holding a body;
   - `guard.never_computed` wherever O13- is registered;
   - `cat.pop_slots_born` before any category gate;
   - `bank.scale_only_consumer` wherever a bank is configured.
3. **Gates:** v20's rules. The re-run rules fire only on their measured quantities: the body ladder's ratio; 𝓜̄'s quantile; EU4's `sm.horizon_hit`; EU5's lineage depth; EU6's age-split gradient norm and median lifetime.
4. **Second wave:** v20's order. **No EV family runs before its owner files and its 0b group passes.** An EU row is superseded only under v10.7-16's rule.

## B.4 Gate prerequisites per field (v20 B.4 holds; additions)
- **Every slot:** v10.7's conformance group; coverage v4 (rev. v10.7) under `det_mode()`; keyed streams.
- **[P-EU2] (O8, O9, O11):**
  - `body.module_of_record`, `body.run_fused_bit` and `body.law_shared` on the record's class;
  - `need.port_*`; `hard.path` and `num.path_equal` for B's fast path;
  - C: `max_delay = None`; **L-bχ, L-b, R-N** booked; `rp.ctx_read_free` with `W.read` bound; `iter.pad_identity` for every family in the set;
  - A: v20's O8 list.
- **[P-EU3] (O10, O7, O5, O6, T):**
  - `tc.bank`; `max_delay` δ + 2 (record line, E) and δ + 31 (perm);
  - `guard.tcah_his_view_cols`; both crossing guards; `num.hard_blacklist`; `bank.scale_only_consumer`;
  - `acts.head_init_matches_prefit`; `ctg.gh_nodes_64`; v20's O10 and O7 lists.
  - **The guard text, narrowed (CCEU3 T4):** "no leaf, log hook, harness branch, act, row, default, arm, prompt or alarm reads any threshold read as evidence (log(1/α) or any level reported as evidence) of 𝓜, of 𝓜 − 𝓜⁰ or of the perm bank; the log prints 𝓜's path, never events. Two scale statistics are registered by name and exempt: `es4.read_sat`'s 2𝓜̄ and the gate-end quantile for 𝓜̄. Each is computed offline at the gate's end as a share or quantile over (frame, bettor) pairs, never an event; its only consumer is 𝓜̄ in Π's read; neither is shown beside `seek.forecast`."
- **[P-EU4] (O12):**
  - the schedule-only substep count ([P-EV2]'s code); `gap.own_line_equal`; `W.gap_rows`;
  - `num.sigma_exact(form='gram')`; `leaf_pure_acts_refused`; E's window `cleared_at_gap`;
  - its equal-state cells by v10.7-13.
- **[P-EU5] (O13):**
  - per-stream masks ([P-EV3]'s code); `hard.categorical`; keyed `ps.eps` and `ps.u`;
  - `W.read_mixture` with `ps.mix_two_pass_equal`; `ps.no_resample_on_gap`; `guard.never_computed`;
  - `ps.mass_unbiased` once [P-EV3] files the carried mass.
- **[P-EU6] (O14):**
  - **`cat.pop_slots_born`** (CCEU3's serious objection);
  - `cleared_at_gap` for the ring and buffer; `DrainSpec` (ii);
  - the EH2 cell's `mem.reserved` at `ckpt_every = 25`.
- **[P-EVn]:** the owner's list plus A.11 v10.7's tests, before any gate.

## B.5 `own.time` (v20 B.5 holds; EU rows)

| Slot | Absence-flow stance (placement fact; settable live; no default) | Placement facts printed beside |
|---|---|---|
| every slot | **three durations**: ages read Δ_raw; fades read D_clock (or Δ_raw where the owner declares `raw`); moves read D_flow; no ring, FIFO or store is written during an absence, and windows declared `cleared_at_gap` are zeroed | "an absence advances clocks; only what a family declares as moving moves; which clock each fade reads is printed" |
| [P-EU2] A | both, for the body; the ring held | as [P-ET2] |
| [P-EU2] B | both, for the body; only fades, for the projection | "J-vp-n: both, for the body; only fades, for the projection" (so the cell is never read as the projection moving) |
| [P-EU2] C | both, via `gap_replay` (joint draw); the body follows the same draw in the frame's composed pair; replay over the absence reads the pre-gap body | (moves, 0) and (only fades, > 0) n.r., not drawn; the floor declared `raw` as ET3 filed it |
| [P-EU3] | only fades (J-iv-a both) | ω added once to 𝓜 and 𝓜⁰ |
| **[P-EU4]** | **both** | CCEU3's label: "[P-EU4]: both; under 'only fades' at floor 0 the state is held exactly; under 'moves' it settles toward the learned resting set within H_∅". **CCEU1's precision beside it:** "as filed (`sm.lip = one`) the resting set is one point, so 'moves' over a long absence relaxes toward that point, slowly; a substep advances (1 − e^{−h})/h of the clock's flow (`sm.flow_ratio`, printed); H_∅ printed" |
| **[P-EU5]** | **both** | "[P-EU5] 'only fades': the cloud relaxes in law toward the population cloud; each hypothesis diffuses; the weights only fade; no evidence is added" |
| **[P-EU6]** | **only fades; "moves" n.r., not drawn** | "no placement is paired with an outcome across an absence; the ring and buffer are cleared" |
| [P-EVn] | owners' (A.11 N4) | — |

## B.6 Rule A v21 (v20 B.6 holds; changes)
- **Engineering, never Rule A:** v20's list plus:
  - the module of record and its amendments (BL-1 to BL-8);
  - `fades_clock` declarations; `cleared_at_gap` declarations;
  - the substep schedule (τ_ref or the constant divisor, n_max) and EU4's n_max = 1,024 rule;
  - the keying form; `num.sigma_exact`'s form;
  - `ps.decode_microbatch`; s_φ's clamp;
  - EU6's capacity K and n_min, with the n_min = 0.1 rule;
  - the coverage lives and the first-taint forcing.
- **Reported arms (split, never pooled):** v20's, plus `sm.act ∈ {tanh, hardtanh}` (EU4-S1 (b); a gate cell), `ps.resample ∈ {main, sg}` and `cat.state_grad ∈ {full, sg}`. Each fires only by its pre-registered measured rule, or is printed beside main, and is never chosen by loss.
- **Never in Rule A, never by any loss** (completed; CCEU3 T3; EU2's E-9):
  - v20's list;
  - **L-bχ and R-N** (beside L-b): a lesion's loss would answer at `ache.ages`' place;
  - **`sm.lip`** and **`sm.act`**: choosing by loss would choose whether the absent flow can hold more than one resting point, which is what "moves" does across an absence;
  - **`cause_birth`'s three levels and EU6's A3** (A3 is the `erase` level);
  - **EU6's K and n_min**: they set the share of lived time at capacity, where the three levels coincide;
  - **O13-1 to O13-5**;
  - `cat.state_grad`, `ps.resample`;
  - EU2's E-9 list: H_d, β_r, β_s, the ladder and its rule, T_a's and W_d's initialisations, `run_fused` against `lin_scan`, the one-sided tail, recompute-on-change for ϑ_N;
  - the `fades_clock` declarations;
  - every equal-state cell (V-N, R-N, V-SM-*, C1, C2, C6, A1–A4, the EH2 cell).

  Reason (O6-5's ground, extended): each would choose, by a loss or by a metric formed from a her-source leaf, what the number beside `seek.forecast` means, whether a structure sits at an operator switch's place, or which level of a drawn row is lived.

## B.7 Route registry (v20 B.7 holds; added and changed)

Each route carries "encodes no act path; broader than off; not the record's direct-effect form", unless stated, and its guard. Filed names are aliases (`names.aliases`).

| Route | Filed as | What it is | Guard | Status |
|---|---|---|---|---|
| **O12-1** | EU4 S-1 | his forecast through z from her inputs; "predictive, not causal; a guard, not a decision" | `guard.eval_unread`; lineage (no act head on sm checkpoints) | registered |
| **O12-2** | EU4 S-2 | the read's direct ξ° path to his forecast; same label | as O12-1 | registered |
| **O12-3** | EU4 S-3 | the diagnostics' input projections, validation only | `guard.eval_unread` | registered |
| **O13-1** | EU5 PS1 | the read after a substituted frame of hers injected into lines (1)–(2) | **`guard.never_computed`** | **never computed** |
| O13-2 | EU5 PS2 | the mixture's conditional forecast of his features given her realised features; evaluation only, read by nothing; **"the engine's own estimate of how his future co-varies with hers; not what S5 measures and never its judge"** | `guard.eval_unread` | registered |
| **O13-3** | EU5 PS3 | the weights after a substituted frame of hers | **`guard.never_computed`** | **never computed** |
| O13-4 | EU5 PS4 | G_ψ's his-seat components (per-hypothesis one-step forecasts of his readings) | `guard.eval_unread`; `guard.ps_no_act` | registered |
| O13-5 | EU5 PS5 | the moment-collapse contrast C2 on his targets, evaluation only | `guard.eval_unread` | registered |
| **O14-1** | EU6 O12-1 | Ȳ's his-half columns: his realised readings through her body map paired with her category; **data, predictive, never an estimate of her acts' effect on him** | `guard.eval_unread`; lineage | registered |
| O14-2 | EU6 O12-2 | q and its entropy | as O14-1 | registered |
| O14-3 | EU6 O12-3 | the spread term | as O14-1 | registered |
| O14-4 | EU6 O12-4 | any probe of the categories: evaluation, read by nothing, **never trained or scored against emotion labels** | `guard.eval_unread` | registered |
| O15- | — | reserved for the next new field | owner's | reserved |

- **Label for O13-1 and O13-3** (CCEU3 §3.5), printed wherever the registry is shown: "never computed in any run of this slot, training, validation or live. If a later booked report computes them, then on validation only, read by nothing, under `guard.eval_unread`, with the label: 'a what-if from a model fitted to recordings in which nothing of hers was randomised: evidential, not interventional; not the record's direct-effect form; decides nothing'." These are the computations "on" would read; "on" is not representable anywhere.
- **Label beside O10-4, O10-7, O10-1 and S5, completed** (CCEU3 §3.3, objection 3): "the bank is the engine's own estimate of whether his changes follow hers, close to what S5 measures on the human; S5 is judged by the accepted instrument, never by this estimate, **and no bank value is reported as evidence for or against S5**."
- O10-4 and O10-7 keep v20's wording and labels. Their guards read v10.7-14's narrowed text.

## B.8 Fidelity table (v20 B.8 holds; rows added or changed)

| Row | v21 entry |
|---|---|
| shared primitives | "every body in every family is one class in one file, owned by [P-EV5]; one law, separate parameter copies: each family trains its own copy on its own signal; no copy is hers in preference to another" |
| durations | "ages read the recorded gap; fades read the operator's absence clock unless a family declares the raw gap (printed); moves read the flow, zero where held" |
| lattice | "a state no act reads holds one class, the class of her recorded frames; descriptive tags are labels for drains and routes" |
| keying | "every random draw is a function of the recording's real frame; re-chunking a life changes no draw" |
| coverage | v20's label, plus "an event-gated first effect may arrive later on real lives; coverage is certified on event-dense lives, with each site forced at the draw frame and where it first becomes downstream" |
| equal state | "equal state is counted across a gap; the chunk-carried count is printed beside" |
| [P-EU2] | v20's [P-ET2] and [P-ET3] labels; the extended β label (CCEU3: "… and, in B and C, how far above its level a variable still learns through the read port …"); **U3's wording (CCEU3), until [P-EV5] files**: "U3 holds for ν_need = (θ̃, T̃_a, W_d) in B and C, and for (θ̃, T̃_a, ω̃, τ̃_c, β̃) in A; in C the body's rate parameters reach writes through b: that is the placement, and Proposition 2′ is the lesion that removes it"; **beside A's twin:** "a twin gain is the need's in the read only; it says nothing about whether the body learned levels"; C's supersession label (v10.7-15) |
| [P-EU3] | v20's [P-ET4] and [P-ET6] labels; **CCEU1's: "the Schur null's his-key coefficients are partial up to the ridge λ; at λ = 0 exactly (Frisch–Waugh–Lovell); the gap at the filed λ is printed"; "α/4 per lag, because the lag filtrations are not nested"** |
| [P-EU4] | **"as filed (`sm.lip = one`) the resting set is one point for every input (CCEU1 EU4-S1): persistence is learned slowness toward it, exponential with τ_n = τ/(1 − λ), algebraic at the marginal limit; whether [P-EV2] relabels or files the hard-tanh arm is its own"**; the inherited-flow label (CCEU3): "under 'moves' the absent flow is the network trained on recordings of other people; at every pull cell it carries her state toward that network's resting set; the pull reaches this slot only through the floor; which point of the resting set she reaches depends on where the absence found her"; **G5 with a number (CCEU3):** "one frame moves z by at most 2(1 − e^{−Δt/τ_t}) (≤ 1.26 at τ_lo on the unit ball); how long that lasts is the learned flow's, the same for every moment; no keep flag acts on z (levels n.s.)"; CCEU2's chunk label: "a slow direction is rewarded only by within-chunk and cross-gap losses"; CCEU1's wording: "J-sm is an R-dimensional MLP-RNN with a Lipschitz bound, non-expansive but not uniformly contractive" |
| [P-EU5] | **the inherited-association label (CCEU3):** "the cloud's moves and read hold the population's association of both persons' features with both persons' futures (inherited from recordings, read only by the forecast); no estimate of her effect on him is held; L27 has no place"; **CCEU1's: "the FIVO link holds at α = 1, or at every α once the log-mass of the corrected weights is carried in L_G ([P-EV3]'s); the exact cell is (β_r = 1, ω ≡ 1, c = ∞, n_t ≡ 1)"**; keep levels: "where the printed bite exceeds 0.5 at a level, that level's results read 'n.s. at this level (clip binds)'"; "no hypothesis, weight, ESS or bimodality index is a named state" |
| [P-EU6] | **CCEU3's labels:** stable identity ("the sixteen population slots have fixed indices within a checkpoint; this-life slots are indexed by birth order only; no slot is matched to any word, label or rated corpus; any probe of q or Ȳ is an evaluation, read by nothing, and never trained or scored against emotion labels (Principle 1)"); Claude ("her code c_t is v10's; nothing of the categories reaches Claude as numbers, slot indices or words; whether c_t ever changes how Claude processes is the record's coupling question, not opened here"); inherited categories ("she is born with the population's sixteen categories, fitted on recordings of other people without labels; categories formed in this life are those born after her birth; `cat.born_this_life` is printed, read by nothing"). **CCEU1's:** "a category is born when the free slot's accumulated placement mass crosses n_min" with `cat.time_to_birth` and n_min ∈ {0.25, 0.5, 1} printed as a sensitivity, never chosen by loss. **CCEU2's:** "a slot's index can change meaning within a life" (`cat.index_reuse`); cross-checkpoint matching is "a matched index, not an identity" |
| floor, every new-field slot | **CCEU3: "the floor adds its rate to every fade on this slot; elsewhere it clamps a learned rate; on every slot nothing is held much longer than 1/r_min"** |
| new fields | "a [P-EUn] or [P-EVn] family is compared only at equal state (across a gap) with the line it names, on one input hash, gap placement and keying" |

## B.9 Cut rule (v20 B.9 holds; the EU critics' picks counted; labelled)

**Label:** "**The cut order applies only inside a set the operator has chosen, on an overrun the operator has accepted. It never selects, ranks or proposes a set. The pick counts below are an illustration of the rule, not inputs to any choice.**"

Picks across CCEU1–CCEU3: a critic counts once per block if any of its proposals holds it; a variant or scale row is an alternative, not a pick. Proposals: CCEU1 P1–P3; CCEU2 Q1–Q3; CCEU3's proposal (Z10).

| Block | Picks |
|---|---|
| anchor; EN2 lean; EQ6 lean; cache | 3 each |
| EU2 A lean (the body) | 3 (CCEU1 P1, P2; CCEU2 Q2, Q3; CCEU3) |
| EU2 B (J-vp) | 3 (CCEU1 P1, P3; CCEU2 Q1–Q3; CCEU3) |
| EU2 A acts (J-allo-a) | 2 (CCEU2 Q3; CCEU3) |
| V-N block | 2 (CCEU1 P1; CCEU3) |
| g3; EU4; EU5 | 1 each (CCEU3; CCEU1 P2; CCEU1 P3) |
| EU6 (a CCEU3 variant); the EU4 hard-tanh cell (a CCEU1 variant); EU3 record line; E; I; EU2 C; ET3 main; J-vp-n main; EQ2; EQ3; EQ5 | 0 |

Under this count, inside a chosen set on an accepted overrun, the order would be:
1. zero-pick blocks;
2. one-pick blocks;
3. two-pick blocks, with a dependent block before the block it needs (the act adder before A; V-N before B);
4. the three-pick blocks A and B, ties left in the operator's order;
5. then EQ6, EN2;
6. the anchor never.

**[P-EVn] blocks enter the count only when filed.**

## B.10 Configuration table v21 (one row per switch; nothing decided)

**Columns.**
- v20's EQ, ER, ES and ET columns hold; the ET column is table H with every label.
- **The EU columns are CCEU3's table J, with every label**, completed from the files where table J has no row (marked [file]), and with the other EU critics' labels where they bear on a row (marked with the critic).
- **[P-EV2] to [P-EV6]: pending, inheriting nothing until filed.** A deepening owner's column supersedes the EU column it deepens only under v10.7-16's rule; until then a set holding an EU block reads the EU column.
- **No row has a default, and no row is labelled "chosen".** (n.r. = not representable; n.s. = not separable; every n.r./n.s. cell is not drawn on its slot and is printed.)

**One row renamed in every column (CCEU3 T1): "Erasing or overlaying; `cause_birth`; `write_depth`"**, with three sub-cells.
- In the EQ, ER, ES and ET columns, the erasing sub-cell is the cell as filed. `cause_birth` and `write_depth` read "no place" or "n.r." as each file states, except where an earlier file filed a cell of its own: EI6's `write_depth` sub-row; EG6's and EH2's `cause_birth` cells in the map host. Those stay as filed.
- **No earlier column draws either sub-row, except where its file drew it.**

**The EU columns** (table J, CCEU3 §3.7; [file] rows added; nothing decided):

| Switch | [P-EU2] A / B / C | [P-EU3] act lines | [P-EU4] J-sm | [P-EU5] particles | [P-EU6] categories |
|---|---|---|---|---|---|
| No-place list | no place; "a share is not a name" | no place; nothing releases; **`attn.feeds` and `ache.ages` in their own cells** | no place; nothing releases | no place; nothing releases | no place; "a category's death is not `detach`"; **inherited-categories label** (B.8) |
| **`ache.ages`** | A, B: no place (B with CCET3's label: "no state of this life keeps how long a lack lasted, outside the body's present level; parameters trained jointly carry population structure, not this life's history"). **C: the placement fact verbatim (her body's level, not its lack, helps choose what is replayed); L-bχ, L-b and R-N booked, never Rule A** | no place on any act line (its placement is [P-EU2] C's) | no place | no place | no place |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | erase; C erases in the map, and earlier stored moments may be rewritten by replay (not overlay); `cause_birth` no place; `write_depth` n.r. | erase only; `cause_birth` no place; `write_depth` n.r. | erase only; overlay, `cause_birth`, `write_depth` n.r. | **erasing or overlaying n.s., not drawn** (the cloud can keep a minority of hypotheses beside those that fit; neither is a setting here); `cause_birth`, `write_depth` no place | **`cause_birth` native: `learned`, `erase`, `overlay` drawn ⅓ each per stream for its lifetime, scored side by side, none chosen; `learned` is "the data's answer on Seamless, a lived default, not neutral; a level, not a default"; at capacity the three levels coincide (n.s.; `cat.capacity_share` per level; "K and n_min are engineering, set by argument; a failed capacity bar is printed, and K is never moved by a level's loss"); (erase, pull on): "her categories are the population's, revised in place; none is formed in this life"; the remnant label: "a reborn slot may carry a faded remnant of a dead category (≤ `cat.remnant_share`, printed per level); this is a small overlay present at every level and is never reported as a reading of erasing or overlaying"; the levels are drawn rows, never gate cells (A3 is the `erase` level reported beside); `write_depth` n.r.** |
| Joint (pull, floor) row | A: n.s.; B: centred clip, every cell; C: `floor_reach` | the tie; C at every cell; Schur labels per cell (B.8) | **(on, 0) ≡ (off, 0) n.s., drawn once; the inherited-flow label** (B.8) | every cell definable; **"on the weights and on the cloud's spread pull on and pull off coincide (n.s.): weights fade toward no evidence, and the spread toward the population's; only the cloud's centre follows the pull"** | all four definable; "pull off is not 'no prior'"; **`cat.pop_slots_born`** (at pull on no population slot leaves the born set) |
| Permanence floor | A: does not reach; B: clamps M's rate; C: the map's decay (declared `raw`, as ET3 filed) | clamps the rate | **an additive fade at the operator's rate; it collapses the resting set to a point** (and as filed the set is already one point: B.8); the floor label (B.8) | clamps r_z and r_ω | **an additive fade; "at pull on the floor shortens the life of categories formed in this life; the sixteen inherited categories persist; at pull off every unlived category dies; the floor sets how fast, never which"** |
| `seek.forecast`; L27 | O8-1…5; O9-1…7 (O9-7's label); O11-1…6 | EU3 §5's sentence with J-ta″'s exception; O10-4 and O10-7 labels; both crossing guards (narrowed wording, two scale statistics) | **O12-1…3**, "predictive, not causal"; "on" n.r.; L27 no place | **O13-1…5; O13-1 and O13-3 never computed; the inherited-association label**; L27 no place | **O14-1…4**; "on" n.r.; L27 no place; no category decides any switch |
| `own.time` | A: body both, ring held; B: both for the body, only fades for the projection; C: both via `gap_replay` | only fades (J-iv-a both) | **both; "only fades" at floor 0 holds exactly; H_∅ and `sm.flow_ratio` printed** | **both; "only fades" diffuses (label)** | only fades; "moves" n.r.; no placement paired across an absence |
| `mourn.drains`, `drain_scope`, `partner_maps` | A: (i) n.r. / (ii) mask, none chosen; B: M → M₀; C: (a) n.r. / (b) mask, none chosen | per line, pull-free | z → z₀; his part n.r. | the population cloud; his part n.r. | Ξ → Ξ₀; (i) n.r. / (ii) his-half reset, none chosen (a `DrainSpec` entry); **prototype clause:** "… remain, prototypes included (his readings through her body map shaped where each category sits); only what they say follows in him is reset" |
| `omission.stings` | A n.r.; B n.s.; C n.s. | his own-view law on the record line; never pooled | n.s. | n.s. | n.s. |
| Singular evening; keep | A `reader_only`; B ς in the write; C π_j retention, never permanence | residual printed | levels n.s.; **G5 with a number** (B.8) | n.s. where the clip binds (printed per level) | n-fold mass and outcomes; never permanent; `keep_singular` n.r. |
| **ϑ_N** | **A: the share field; the live-change fact ("live, a change of ϑ_N's level reaches moments written after it; the last minute's records keep the level they were written under"); no level; B, C: no site** | no site; J-allo-a: EU2's | no site | no site | no site |
| Principle 3 | `strong`; doors extended to b, d̂ | `strong` per line | `strong`; `complete` booked | `strong`; `complete` = `strong` for the state | `strong`; one state, hers |
| D171 [file] | nothing bounds mirroring | as A | "the Lipschitz bound limits the state, not an output" | nothing bounds mirroring | nothing bounds mirroring |
| K4 (and its readings, K4b, K9/Q36, `send_snippets`, habit exponents [file]) | K4 at (0.4, 0.2, 0.4), word clause at 1, per setting; the rest no place | K4 per vendor; the rest no place | masks before E; the rest no place | evidence masks from `k4_write`; the rest no place | k4mask before R; the rest no place |
| `attn.feeds` [file] | A: no place ("a mask on the partner's half of what fills a variable would be its place, not written"); B, C: no place | no place on any act line | no place | no place | no place |
| What reaches Claude [file] | nothing | nothing | nothing | nothing | **nothing; no category, slot index or probe; naming by Claude not opened (label, B.8)** |
| Drawing | V-N; L-bχ, L-b, R-N gate cells | `fd` not drawn (unbooked) | (on, 0) once; R = 1 gate cell; **the hard-tanh cell where a set books it (CCEU1)** | C1, C2 required (C6 if [P-EV3] books it) | `cause_birth` levels ⅓; A1, A2, A4 and the EH2 cell required |

**[P-EV2] … [P-EV6]:** pending. Each owner fills one column with every row above (A.11 N14). A join's column (J-sm·𝒮, J-ps·sm, J-cat-b) is filed by its owner as its own column. It inherits nothing from its parts, but it must print each part's labels that still bind; for example, J-cat-b's `ache.ages` placement is "her body's level, not its lack, selects where a moment is filed", with L-b booked (CCEU3 §4).

## B.11 Logs (v20 B.11 holds; added; all decide nothing)

| Field | Logs |
|---|---|
| guards | per family and form: tangent, value and forced sets per element, with the forcing frame (t or t_s); each site's first-taint frame; `window_covers`' last first-effect frame per life kind; control-run equality; the guard's revision hash |
| shared primitives | the registered source hash per primitive per run; `body.module_of_record`'s result; `body.run_fused_bit`'s backward margin |
| durations | per family, the durations each decay read (Δ_raw, D_clock, D_flow) |
| keys | the key form; draws per site per chunk |
| body and need | `body.law_shared` margins; the ladder's ratio and rung; `body.theta_walk` per copy; `port.need_active_share` at 1 %, 5 %, 20 %; `port.body_grad_share` |
| new fields | `sm.flow_ratio`, `sm.sigma_gap`, `sm.horizon_hit`, `sm.substep_share`; `ps.distinct_anc`, pre-resampling ESS, `ps.lineage_depth`, `ps.grad_snr`, `ps.cloud_norm`; `cat.grad_norm_by_age`, `cat.median_lifetime`, `cat.capacity_share`, `cat.remnant_share`, `cat.born_this_life`, `cat.index_reuse`, `cat.reuse_within_lag`, `cat.time_to_birth` |
| bank | `es4.read_sat` both signs at 10 and at the measured 𝓜̄ (a registered scale statistic); the banks' paths (no events) |
| iterator | pads per chunk; boundary hash; gap rows per chunk (compaction) |
| performance | `perf.host_sync_scan`; `sm.substep_share` in `perf.block_profile` |

## B.12 The kept-column table (schema v21)

v20's schema, unchanged in content. `rule_source` reads "V2.pk-d (v19, unchanged in v21)". One field is added: **`key_form`** (v21's keying by real frame), so that a kept-column table is never compared across keyings.

## B.13 What is decided, and what is not

**Decided (engineering only):**
- the protocol v10.7: the module of record with its identity test and lint, BL-1 to BL-8, `run_ref` against `run_fused`, the shared-primitive registry; three durations with per-decay clock declarations; the per-kind lattice, `cleared_at_gap` and `DrainSpec`; the route prefixes; the hard kinds, schedule-only counts and the blacklist; `max_delay` per form with coverage on eight lives and first-taint forcing; keyed streams by real frame; the mixture read; per-stream bits and `log1p_delta`; `scan_kind`, `own_line(n)`, compaction and `num.sigma_exact`; the evaluation slice and "no ghost"; equal state across a gap; EU3's and EU2's host items; the hosted table and supersession; the memory and κ rows; A.11 v10.7;
- the route changes (O12- to O14- renumbered; O15- reserved; O13-1 and O13-3 never computed; the S5 clause);
- the never-list; the crossing-guard wording with its two scale statistics;
- the run order, `nest.v20_1` and the cut order (labelled as never selecting, ranking or proposing a set).

**Not decided:**
- **every operator switch:**
  - the no-place list; `ache.ages` and its placement fact in the replay join;
  - `seek.forecast` and L27;
  - `own.time` and its sub-rows, including `gap_replay` and the absence clock row;
  - `mourn.drains` and its scopes and every offered drain form;
  - `omission.stings` and `types_given_change`;
  - K4 and its readings, K4b, K9/Q36, `send_snippets`, the habit exponents;
  - the singular evening and `keep_singular`;
  - erasing or overlaying, `cause_birth` and its three levels, `write_depth`;
  - ϑ_N (and whether a live change reaches cached records);
  - the prior pull, any permanence floor and its `floor_reach` placement;
  - guests' templates, `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, `attn.feeds`, and every other row;
- the training set (B.1 ranks none);
- every [P-EVn] value, line, price and column; the owners' choices listed in §7;
- κ̂ per block and card until measured.

No default is labelled as chosen for any switch.

## B.14 Left open (recorded; nothing settled here)
- **The module of record has one owner writing in parallel with this file.** If [P-EV5] files a text that differs from §2.3 outside BL-1 to BL-8, `body.module_of_record` and `body.law_shared` will show it at phase 0a. The text [P-EV5] files is the record. Two different files are never both kept.
- **Coverage is still a test on synthetic lives.** Forcing at first-taint frames and the event-dense life widen what is exercised; a site reached only from states no synthetic life visits is still not exercised. Printed, not repaired.
- **Which clock the floor reads** matters only under a warped or stopped absence clock row. The per-decay declaration makes it visible; it does not choose it.
- **The new fields' filed code raises in two places** (EU4's parameter-read substep count; EU5's batch-wide gap branch). Both are 0-token code fixes in their EV successors. Until those are filed, [P-EU4] and [P-EU5] are hosted in rows and priced, but not configurable.
- **EU4's fused kernel**, per stream or as a cooperative grid with a fixed-order reduction, is the owner's engineering. The launch-bound price stays booked until the profile times it.
- **EU6's L-heavy κ̂** is not given; its sets print "—" in that column.
- **The keying change makes v21's draws differ in value from v20's.** Results from runs under the two keyings are never compared directly.
- **The three new fields and the three joins** may need a hook A.11 v10.7 does not foresee. Any such hook is booked by a critic's repair, never added by an owner outside A.11 (v10.7-20).
- The data record's qc.py row (no A/B clock lag) is still out of date; outside this search's write scope.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
