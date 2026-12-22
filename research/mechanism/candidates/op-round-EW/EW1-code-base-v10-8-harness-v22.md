# EW1: code base v10.8 and harness v22, with one body text of record, keyword-only durations, a tick-plan gap form, a snapshot kind, length-scaled tolerances, coverage on sparse lives, and round EW hosted

## Count and length, first

- **Count: three display lines (three assignments) in every supported setting, write form and flag; two in the chain primary.** v10's twelve displayed settings are unchanged. Only the harness (§B) is exempt from the count.
- **Length against the EV parent (EV1, v10.7): the same. 2,954 tokens over 28 display blocks on the binding script, byte-identical to v10.7 (and so to v10.6 … v10 and EO1); 0 tokens, 0 %. Neither longer nor shorter.** The de-glued figure is printed beside it: **2,956** (line (3) 158; S 275; C 356). These are the figures CCEV1 reproduced for EV1.
  - The five reprinted blocks were copied from EV1 by line range (md5 3d238633…, the same hash EV1 printed for its own copy). Per line on the script: (1S) 78, (2S) 39, (1C) 104, (2C) 94, (3) 156; S = 273, C = 354.
- **Against EV5 (the body module's parent): identical.** v10.8 holds no display of the need family. The nine blocks of A, B and C stay EV5's (A 462 / 541; B 619 / 666 / 749; C 744 / 823, de-glued 746 / 825), and the module of record changes no display token.
- **Counting convention:** CCEB1's, as kept through CCEN1, with CCEN1's R-N1 and CCEO1's R-O1 to R-O6. Hosted figures are printed on both R footings ("R sym."; "R wr."), at CCEV1's recounts, with the de-glued figure beside wherever it differs. CCER1's R-R1 (state rules beside every count; context, not a test) and CCES1's R-S1 flag ("independent components") are kept. R is printed both as a symbol and written out, as CCER1's state-rule column asks.
- **No v10.8 repair touches a display.** Every item below is a code interface, a harness test, a registry entry, a requirement on an owner's file, or a label. Displays that change this round (EW3's +2 `sg` arm; any join EW4 writes) are owners' displays, counted by their owners and recounted by CCEW1; v10.8 only registers their flags.

Designer EW1, round EW, 2026-12-22, under the operator decision of 2026-12-21. Slot: row EW1 of op-round-EW/00-brief.md (deepens EV1 together with EV5's body module). **Code base v10.8** (§A, under the three-equation rule) and **harness v22** (§B, exempt from the count). v10.8 is EV1's v10.7 with these changes, in this order:
1. **CCEV1's S-1 first: one body text of record.** The owner's file governs unconditionally; v10.8 holds no copy of it, only a pointer and requirements in the owner's names. Durations are keyword-only; `body.call_sites` lints every call into the module from every family; EU2's calculation order in `coef` is restored (v10.8-1).
2. **CCEV2's W-1 to W-28:** the tick-plan gap form, the snapshot kind, length-scaled tolerances with fp64 references, coverage on the event-sparse life, and the rest (v10.8-2 to v10.8-12).
3. **CCEV3's table K** as the EV columns of B.10; the never-list completed from the EV files; `ps.resample` split; silent sub-cells printed "not stated"; EU-only labels marked; `rows.one_stance_per_stream` (B.5–B.10).
4. CCEV1's EV1-m1 to m3 and EV5-m1 to m3, where they touch the host or the module.
5. **EW2–EW6, written in parallel, hosted as [P-EWn] placeholders.** The critics' sets are re-summed on CCEQ2's κ footing, none ranked, with the cut-order label.

**Read for this file:**
- op-round-EW/00-brief.md (its Rules for a design and the EW1 row);
- problem-core-operation.md (the operator decision of 2026-12-21, last section);
- brief.md at the repository root (there is no research/mechanism/brief.md);
- the top of report.md: the summary, the open list with its context notes, Report 147;
- critic-CCEV1.md, critic-CCEV2.md and critic-CCEV3.md in full;
- EV1 in full; EV5 in full except its displays' derivations (§1–§2, §4–§5, §11–§15, §18 read closely);
- EV2, EV3, EV4 and EV6 where they touch hosting: calls into the body module, gap steps, interface lists, settings rows (attn.feeds, K4, D171 rows checked by search), routes and prices.

training/data was not opened; no loader, data-prep or data file was read for this file (the shapes are the ones CCER2 §4 and CCES2 verified and every earlier file quotes). **No data was opened.**

**Private files** in /tmp/claude-0/EW1/. None of this is evidence.
- displays.md: the five display blocks, copied from EV1 by line range (md5 3d238633…).
- sets.py: B.1's arithmetic on CCEQ2's κ footing with CCEV2 §3's κ̂ per block. It reproduces CCEV2's Z1–Z21 and its scale rows to the hundredth, CCEV1's Q1–Q3 (with A-N booked) and CCEV3's sets.

---

# §A. Code base v10.8 (under the rule: at most three equations per setting)

## The three equations

v10's, verbatim (EP1 §A; unchanged through EV1). The two primary settings and the shared read are reprinted, copied from EV1 by line range. The other 23 blocks are EO1 §A's, byte for byte.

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

On CCEH1's script: S = 78 + 39 + 156 = 273; C = 104 + 94 + 156 = 354 (binding). De-glued, beside: line (3) 158; S 275; C 356 (CCEU1 §0; CCEV1 §0).

**State rules (R-R1):** S 2 (M, S); C 2 (M, Λ); the read 0. Hosted rows carry their owners' state-rule counts and R-S1's flag where it applies (v10.8-10).

**Hosted behind the interface, counted by their owners:**
- every earlier row as v10.7-16;
- **EV2–EV6 filled from their files at CCEV1's recounts** (v10.8-10), with each EV critic's repair that falls to the host placed here and each that falls to an owner placed as a [P-EWn] requirement;
- **EW2–EW6 as [P-EWn] placeholders**, written in parallel.

**Refused, as in v10.7, plus (from the EV critics, each with its reason):**
- **a second text of the body module anywhere**, including a host copy, a restatement in a harness file, or a "patched" import (two texts under one name; CCEV1 S-1). v10.8 states requirements and tests; it never prints the module's code;
- **a positional duration argument into the body module** (the silent wrong values of CCEV1 S-1 §3);
- **a second name for a port call** (`port.key`; two names for one port would let a second signature in; CCEV2 W-6);
- **a second derangement object** (EV4's `body.perm` hook; CCEV2 W-7, CCEV3 §3.4);
- **J-sm·𝒮 and J-cat-b sharing one body copy in one set** (two families, one body; refused since round ER; CCEV2 §6);
- **J-sm-b booked without its placement fact and lesion in the same file** (CCEV3 §3.2 ruling 4; CCEV2 §6);
- **a need port into EV4's placement or into EV2's population input** (the need would write the carried state; CCEV3 §4.2);
- any act head on EV3's cloud; any EV4 probe trained against labels; EV3's particles over EV4's categories (two selection rules in one state) (CCEV3 §4.2);
- **a crossing hook of any kind on any bank** (EV6's (iii-b′) replaces ET4's (iii-b); CCEV2 W-19);
- every refusal of v10.7.

### The where-list: what v10.8 changes (v10.3-1 … v10.7-20 hold unless amended here)

Order (the brief's EW1 row). CCEV1's codes in braces, CCEV2's W-items in brackets, CCEV3's objections as K1–K4 (its §3.1 objections 1–4) and K-s (§3.2 objection 2, one stance per stream):
1. **One body text of record (S-1): the owner's file governs unconditionally; durations keyword-only; `body.call_sites`; EU2's order in `coef`** {S-1, EV1-m1, EV5-m1 to m3} [W-1, W-2, W-3, W-6, W-7] (v10.8-1);
2. **the tick-plan gap form and the exact identity tick; `gap_form` per component; durations per declared part** [W-9, W-11, W-12, W-27] (v10.8-2);
3. **the snapshot kind; σ_max by the Gram matrix on the host** [W-10, W-14] (v10.8-3);
4. **length-scaled tolerances with fp64 references; denormals; fixed-order parameter gradients** [W-4, W-5, W-13, W-15] (v10.8-4);
5. **coverage on the event-sparse life; the tc family's one `max_delay`; `max_delay = 0`; EV4's hard sites** [W-17, W-18, W-25, W-26] (v10.8-5);
6. **the registry: `sm.Step` with the drive as argument; the lattice row for a body inside an act family** {EV1-m2} [W-16] (v10.8-6);
7. **`requires_cells` per EV family; A-N; the EV blocks** {EV1-m3} [W-8, W-22, W-23, W-24] (v10.8-7);
8. **the tc family's host rows** [W-19, W-20, W-21] (v10.8-8);
9. **never-list, routes, labels; `ps.resample` split; "not stated" cells; EU-only labels; one stance per stream; the provenance tag; the ladder rule offered to every body** [W-28] K1–K4, K-s (v10.8-9);
10. **the hosted table: [P-EVn] at CCEV1's recounts; [P-EWn] placeholders; `nest.ew_on_ev`** (v10.8-10);
11. memory and κ rows for the EV blocks (v10.8-11);
12. the freeze clause and `nest.v21_1` (v10.8-12).

**v10.8-1. One body text of record** (CCEV1 S-1, serious, 0 tokens; CCEV2 O-1, W-1 to W-3, W-6, W-7; CCEV1 EV1-m1, EV5-m1 to m3).

*What was wrong.* EV1 printed a module text (§2.3) and named a precedence rule under which EV5's text would govern only if it met BL-1 to BL-8, which named EV1's layout and method names. EV5 printed another text and a rule under which its text governs. The two differed in the file layout, the primary method (`step` against `composed`), where `run_ref` lives, the normaliser's home, the dead zone's `+ 0.`, and one rounding in `coef`. EV2's and EV4's joins called the retired `step(x, gap, D_clock, …)`, which EV1's text accepted with silently wrong durations and EV5's text rejected. `body.module_of_record` passed in every case, because it tests that a class is one object, not that a call passes the right argument.

*v10.8: who governs, stated once.*
- **The owner's file governs unconditionally.** The file of record is **`engine/body/law.py`**, owned by [P-EV5] and, once filed, by **[P-EW5]** (EV5's successor). It holds `BodyLaw`, `DeadZone`, `NeedPort`, `nrm`, `RunFused` and `derange`. **Its text is whatever the owner's latest filed text is. v10.8 prints no code of it.** EV1's §2.3 is withdrawn; v10.8's §2.3 is a pointer and a list of requirements. No precedence condition attaches to the owner's text: a requirement below that the text does not meet is not a reason to prefer another text. It makes the configuration that needs it raise at phase 0a, and it goes back to the owner.
- **How EW5's file attaches** (EW5 writes on the module in parallel with this file):
  - EW5's file, once filed, **is** the text of record for `engine/body/law.py` and for the test-side `tests/body_ref.py`. It supersedes EV5 §1.2 whole: the two are never both kept. Until EW5 files, EV5 §1.2 is the text of record.
  - This file adds nothing to that text. Its requirements BL-1 to BL-11 (below) are **checks the host runs against whatever text the owner files**, written in the owner's names. Where EW5's file already meets one, the check passes. Where it does not, the check fails at phase 0a, and every family that holds a body raises before its 0b group; nothing runs on a text that fails.
  - If EW5's file words a host item differently (`W.own_time`, `det_mode`, `num.hard`, the registries), the host item is v10.8's and EW5 follows it. On the module itself, EW5's text governs. These are the two halves of one rule, not two rules: **the module's text is the owner's; the host's interfaces are the host's.**
  - **The arbiter is a test, not a sentence:** `body.module_of_record` (identity), `body.text_of_record` (one file, its hash equal to the owner's filed hash), `body.call_sites` (every call site), and the bit and tolerance tests of v10.8-4. If two texts ever exist, `body.text_of_record` fails.
- **BL-1 to BL-11 v10.8: the requirements, restated in the owner's names** (CCEV1 S-1 (a)):
  - **BL-1. Durations from the host, keyword-only.** The one body step is **`composed(x, gap, *, D_flow, dt=0.1) → (A, B, ℓ)`**. D_flow is formed by the host's `W.own_time` hook (held per variable inside it, v10.8-2) and passed **by keyword only**; there is no positional duration parameter. **`step` is not a member.** `names.aliases` maps `step` to a raising stub whose message names `composed(…, D_flow=…)`. So every legacy positional call (EV2's `body.step(gh, gap, D_clock, D_flow)`, EV4's `W.body.step(x, gap, D_clock, held)`) raises at its first call, and phase 0a's `body.call_sites` finds it before any run.
    - *Why not CCEV2's "one function with two names that never raise":* with keyword-only durations, a second name adds nothing that `composed` lacks, and a raising alias makes every unrewritten call site visible. The safety CCEV2 wanted (no join fails at its first gap frame) is delivered by the lint at phase 0a, which runs before any frame. The two critics' repairs meet here: neither a silent wrong value (CCEV1) nor a first failure at run time (CCEV2).
  - **BL-2. One dead zone:** `DeadZone` (forward `clamp_min(0) + 0.`, so +0.0 at and below the level; backward g·σ(βz)); `ramp_st` retired. A's outer ramp calls the same function at β_s = 20.
  - **BL-3. One runner pair, the reference outside the module:** `run` = `RunFused`; `run_ref` lives in **`tests/body_ref.py`**, imports only torch, runs eager and never under `torch.compile` (an inductor graph may contract mul + add into an FMA; CCEV2 W-3). It has an fp32 mode (bit test) and an **fp64 mode** (the backward bound; v10.8-4). `body.ref_independent` asserts its import graph excludes `engine.body`.
  - **BL-4. One parameter layout:** `MLPi`, `MLPl`, `th`, `ta`, buffer `x_abs`; `names.aliases` maps EU1's `MLPk`, `tau_a`.
  - **BL-5. One port, keyword-only sham:** **`NeedPort.forward(base, dn, *, perm=None) → (key, twin)`**, base [B, H_d, d_q] formed apart, dn [B, 8]. No `key` method and no alias (CCEV2 W-6).
  - **BL-6. One normaliser:** `need.nrm` (F.normalize, dim −1, ε 10⁻¹²), in the module file. **`num.nrm` is a re-export of the same object (`is`-identical)**; the map family's `nrm` is that object.
  - **BL-7. The ladder base:** ×1 in every [P-EV5]/[P-EW5] setting; the rule is the owner's (v10.8-9 hosts it for every body).
  - **BL-8. Initialisation as EV5 §12.**
  - **BL-9 (new; CCEV1 S-1 (d)). EU2's association in `coef`:** B is computed as **`(1 - a) * i / (i + l)`** (left to right: ((1 − a)·i)/(i + l)), the order of EU2's and EV1's text, so that `nest.ev_on_eu` and `nest.bodylaw_et2` hold bit for bit. EV5 §1.2 as filed computes `(1 - a) * (i / (i + l))`; that text fails BL-9. **If [P-EW5] keeps EV5's order, it must declare it, and both nests are then held to tolerance (10⁻⁶ + 10⁻⁶|ref|) with the label "the body's forward is EU2's to rounding, not bit for bit"; v10.8 accepts either, never silently.** `body.coef_order` (a test on synthetic (a, i, l) chosen so that the two orders round differently) prints which order the filed text uses.
  - **BL-10 (new; CCEV1 EV5-m3). The twin's sign:** the twin is formed by the same operation as the key with the tilt replaced by a zero of the same provenance, so that key and twin are bit-identical at satiation including the sign of zero. Either form meets it: `nrm(base + 0.0)` on both paths where the tilt is +0.0 exactly, or the twin as `nrm(base + einsum(W_d, zeros_like(dn)))`. `port.twin_bit` runs with a base holding −0.0 entries.
  - **BL-11 (new; CCEV2 W-1, W-7). The one file holds `derange`.** `need.derange(B, key)` (a keyed derangement of batch rows, one per chunk) is the record's only sham index: V-N, R-N, A-N and EV4's **C-N** all draw it. No `body.perm` hook exists.
- **The layout (CCEV2 W-1).** EV1's three paths (`body/law.py`, `need/port.py`, `num/nrm.py`) are **re-exports** of `engine.body.law`'s objects, `is`-identical, defining nothing. `lint.one_body_law` takes **EV5's name scan** (no other `BodyLaw`, `NeedPort`, `composed`, `ramp_st`, `dead_zone`) **and EV1's member scan** (no other class defining `coef`, `lack`, `anticipated`, or a method taking a duration).
- **`body.call_sites`** (new; phase 0a; CCEV1 S-1 (c), CCEV2 W-2): an AST scan over the repository and every [P-*] family. For every call of a member of `engine.body.law`:
  - `composed` must name `D_flow` by keyword, and its value must be an expression rooted in `W.own_time(…)` (or its accessor `.flow(…)`) within the same function, never a literal, a parameter or a `D_clock`;
  - `NeedPort` calls must pass `perm` by keyword or not at all, and the `perm` value must come from `need.derange`;
  - no call of `step`, `key`, `ramp_st` or `rows.body_held` as a duration;
  - the arity matches the owner's signature (read from the module, not from this file).
  A failure names the file, line and family. The lint runs before `body.module_of_record`, so a join written against a retired signature fails at phase 0a, before its first frame.
- **The joins' calls, as the owners must write them** (CCEV1 S-1 (e); for EW2 and EW4 to file):
  - J-sm·𝒮 ([P-EW2]): `A, Bc, l = body.composed(gh, gap, D_flow=W.own_time.flow(inp, part='body'))`; `key, twin = port(base.flatten(0, 1)[:, None], dn.flatten(0, 1), perm=perm)`, reshaped back (CCEV2 W-6);
  - J-cat-b ([P-EW4]): `A, Bc, l = W.body.composed(x, inp.gap, D_flow=W.own_time.flow(inp, part='body'))`; the absence row holds b and the first real frame applies the pair (EV4's own `where`); the fade of Ξ reads D_clock outside the law.
- **The identity tests, renamed:** `body.module_of_record` checks `engine.body.law.*` (not EV1's paths), `is`-identity, never `isinstance`; **`body.text_of_record`** (new) checks that exactly one file defines the module's objects, that its hash equals the owner's filed hash, and that no harness file contains a function body copied from it (a token-sequence scan for any 40-token run shared with the module outside `tests/body_ref.py`, which is written independently and checked separately by `body.ref_independent`).
- **EV5-m1 and m2 (wording, the owner's tests, recorded here):** "the scan bit for bit against an independent runner; the law to tolerance against an fp64 display reference"; `body.display_ref` is written "from the display and the where-list's folded frame" (absence at x_∅, γ = 1, then the frame at γ = 0). Both are [P-EW5]'s wording; the host prints them beside `body.run_fused_bit`.
- **What changes in any filed number:** nothing displayed. If [P-EW5] restores BL-9, EV5's forward equals EU2's and ET2's bit for bit, and its "none of these choices changes a forward value" holds as written. If not, the declared label above applies.

**v10.8-2. The tick-plan gap form; the exact identity tick; `gap_form` per component; durations per declared part** (CCEV2 O-2, W-9, W-11, W-12, W-27).
- **`own_line(n)` gains a plan:** `gap_form = own_line(n, plan)` with **`plan ∈ {frame_loop, per_stream_ticks}`**.
  - `frame_loop` is v10.7's: substeps run inside the frame loop at each gap frame, with `W.gap_rows` compaction. Its sequential length is 600 + Σ over gap frames of n, about 2,400 ticks per chunk at birth for J-sm (CCEV2 W-11). It stays admissible and is priced as such.
  - **`per_stream_ticks`** (EV2's): **the family owns `run_chunk`.** On the CPU, per batch, the host expands each stream's chunk into its own sequence of frame ticks and substep ticks from the schedule (gaps, D_clock, D_flow) and the declared snapshot (v10.8-3), and pads every stream to the longest with **identity ticks**. All streams then advance in lockstep, so the sequential length is the longest stream's (≈ 1,246 ticks mean, 1,624 at the 95th percentile, by EV2's planning arithmetic; not measured). There are no masked rows and no host sync per gap.
  - The host supplies `W.tick_plan(batch, n_fn, snapshot) → (tick_kind [B, K] ∈ {frame, substep, pad}, src_frame [B, K], dt_f [B, K], dt_c [B, K])`, all schedule-tagged; the family consumes it. `perf.block_profile` prints the plan's host time per batch (`plan.host_ms`), since batch k + 1's plan can be built only after optimiser step k reads the snapshot (CCEV2 §1.3).
- **The identity tick is exact by selection, never by arithmetic** (CCEV2 W-12). On a pad tick, every carried tensor is passed through by `where(tick_kind == pad, old, new)` on the schedule-tagged bit. An arithmetic form that reduces to the identity only in exact arithmetic (zb + c(a z + (1 − a)T − zb) at a = c = 1 with zb ≠ 0) is not admitted as the pad path. **`iter.pad_identity` holds per tick**, bit for bit, at pull on and pull off.
- **`gap.own_line_equal`** compares the tick plan with n calls of the family's step per stream, bit for bit under `det_mode()`; for `per_stream_ticks` it is run per stream on a batch whose streams have different gap counts.
- **`gap_form` per component** (CCEV2 W-27). A family with two parts (J-sm·𝒮: z and the body; J-cat-b: Ξ and the body) declares `gap_form` per part: J-sm·𝒮's z `own_line(n, per_stream_ticks)`, its body `substep` (the composed pair applied on the real-frame tick); J-cat-b's Ξ `substep` (fade only), its body held on the absence row and the pair applied on the next real frame. `gap.own_line_equal` runs on the `own_line` part; `slot.conform.gap_fold` on the body part. **One stance per stream binds every part** (v10.8-9, `rows.one_stance_per_stream`).
- **Durations per declared part** (CCEV2 W-9). `W.own_time(Δ, cfg, part) → (Δ_raw, D_clock, D_flow[part])`, with `held` per declared part (A.11 N4): the body's D_flow is [B, L, 8] (`held` per body variable), a slow state's is [B, L, 1]. Accessors **`W.own_time.clock(inp)`** and **`W.own_time.flow(inp, part=…)`** read the same call's values. `own_time.three` traces every read to its declared part and duration.

**v10.8-3. The snapshot kind; σ_max on the host** (CCEV2 O-3, W-10, W-14).
- **`num.hard` kind `sched` with a declared snapshot.** v10.7-6's "counts from the schedule only, never the parameter itself" is amended: a count may also read **a declared snapshot**, a host float that is a detached copy of a parameter (or a pure function of parameters) taken **once between optimiser steps**, hashed into the step log, and never refreshed inside a forward or a backward. Within a forward pass it equals the parameter exactly, so a bound written on the parameter (EV2's h ≤ 0.8) holds in value; the gradient still flows through the parameter wherever the line uses it.
  - Registration: `W.snapshot(name, fn, every='opt_step')`; the forced flip of a `sched` count is n ± 1 at the drawn frame (`hard.force`).
  - Tests: **`num.snapshot_between_steps`** (the snapshot's hash changes only at optimiser-step boundaries; a forward that reads a parameter into a count without a declared snapshot raises) and the owner's `sm.n_schedule_only` (n and D_eff unchanged when every tensor of the graph is perturbed within a step).
  - This admits EV2's n = max(1, min(⌈D_flow/(0.8 τ̂_∅)⌉, n_cap)). **[P-EV2]'s raising path is closed by this item;** until [P-EW2] files, [P-EV2] is configurable on v10.8 with EV2's code and W-2's call fix.
- **σ_max by the Gram matrix, deterministically** (CCEV2 W-14). `num.sigma_exact(form='gram_host')`: UᵀU (or UUᵀ, the smaller) formed on the device, copied to the host in the same once-per-step read as the snapshot, eigendecomposed in fp64 on the CPU; the top eigenvector v returns to the device and σ_max = √(vᵀ UᵀU v) is formed there under stop-gradient on v, so the gradient is the top pair's. cuSOLVER is not called. At R ≤ 64 this costs microseconds. At V-SM-j (R = 1,728) a CPU `eigh` per step costs about 0.5–1 s: the cell books **+0.3–0.6 data-centre GPU-h beside**, or uses **`form='lanczos_k'`** (a fixed-iteration, warm-started Lanczos under stop-gradient, deterministic) with the label "σ_max approximate at V-SM-j". The form is the owner's engineering, never Rule A. `num.sigma_exact_forms` compares `gram_host`, `lanczos_k` and `svd` on synthetic matrices.

**v10.8-4. Length-scaled tolerances with fp64 references; denormals; fixed-order parameter gradients** (CCEV2 O-4, W-4, W-5, W-13, W-15; EV5-T1, EV2-T1, EV2-T2).
- **The rule** (one function, `num.tol`): a check between two computations of one recurrence is either
  - **(i) one step, teacher-forced** (both sides start each step from the same reference state): |Δ| ≤ 10⁻⁶ + 10⁻⁶|ref|, as v10.6-4; or
  - **(ii) a trajectory against an fp64 reference** run from the same inputs: |Δ_t| ≤ 10⁻⁶ + **K_t·c·u·(1 + |ref_t|)** for states, with u = 2⁻²⁴, K_t the number of ticks up to t, and c = ⌈log₂ N⌉ + 2 for a reduction of length N in the step (c = 2 for an elementwise recurrence); and **|Δg| ≤ 4·L·u·Σ_t|g_t|** for a backward over L ticks (CCEV2 W-4).
  - A fixed-tolerance trajectory comparison between two fp32 computations is not admitted (rounding differences do not decay along directions whose Jacobian eigenvalue is near 1; they add). Two fp32 computations are compared with each other only through (i), or each against the fp64 reference through (ii).
- **Where it applies:**
  - `body.run_fused_bit`: the **forward stays bit for bit** against `run_ref` in fp32 (same two ops, same order, rounding intrinsics); the backward is checked against **`run_ref` in fp64** under (ii), and on 32-frame chunks also at 10⁻⁶ + 10⁻⁶|g| (CCEV2 W-4). That is the owner's test; the host provides `num.tol` and the fp64 mode's harness.
  - `sm.kernel_vs_loop` (≥ 1,600 ticks), EV4's `chunk_vs_step`, `body.scan_vs_run`, `ps.mix_two_pass_equal` over a chunk, `gap.own_line_equal` where it compares a fused kernel with a loop: (i) per step and (ii) against an fp64 loop.
  - **Bit-for-bit claims stay bit for bit** where both sides run the same ops in the same order (the fused body forward, `nest.*` at equal code, `iter.key_chunk_invariant`, `iter.pad_identity`). (ii) is never used to excuse a bit claim.
- **Denormals** (CCEV2 W-5). A = e^{−D(ι + ℓ)} reaches the subnormal range on long gaps at fast rates. `det_mode()` gains a clause: **every registered kernel is compiled without flush-to-zero** (CUDA `-ftz=false`; under Triton, the equivalent compile option, named in the test output; from memory, to be confirmed when coded), and eager CPU runs with `torch.set_flush_denormal(False)`. **`num.denormal_keep`**: one synthetic chunk with subnormal A in `body.run_fused_bit` and in any registered kernel's bit test; the forward stays bit for bit.
- **Fixed-order parameter gradients** (CCEV2 W-13, for [P-EW2]'s reverse kernel and any later fused scan). A reverse kernel may not accumulate parameter gradients by global atomics under `det_mode()`. It writes the per-tick adjoints it needs (for J-sm: the pre-activation adjoint δ_t [B, K, N] and p_t) and the parameter gradients are formed by **one batched GEMM in a fixed order** (Σ_t δ_t z_{t−1}ᵀ, Σ_t p_t g_{z,t}ᵀ). Test **`det.param_grad_order`**: two backward runs are bit-equal, and the fused gradients meet (ii) against an fp64 autograd loop. Memory: ≈ 0.85 GB at K = 1,624 (CCEV2 §2.1); inside the family's headroom row.

**v10.8-5. Coverage on the event-sparse life; one `max_delay` per family; `max_delay = 0`; EV4's hard sites** (CCEV2 O-5, W-17, W-18, W-25, W-26).
- **`window_covers` asserts on the event-dense life only** (CCEV2 W-18). v10.7 asserted on all eight lives while saying the bound was the event-dense life's; on the event-sparse life an effect gated by exposure or presence can arrive after max_delay, and the guard raised by design. v10.8:
  - on the **event-dense** life (every gate open at every frame): assert, as declared;
  - on the **other seven** lives: the window is extended to the life's end; for every site the host records **its first-effect frame measured from its gating event** (the first frame after the draw at which the site's declared gate opens: exposure, his presence, a keep flag, a ring push; `Family.gate_events(life, site)`, declared by the owner) and prints **`guard.first_effect_by_life`** (per site: gating frame, first-effect frame, lag). A lag above max_delay is printed and flagged "exceeds the event-dense bound on this life", read by nothing. **No effect is silently uncovered:** a site with no gating event inside the life prints "not gated in this life".
  - The label stays: "an event-gated first effect may arrive later on real lives; coverage is certified on event-dense lives, and first effects on the other lives are printed from their gating events".
- **The tc family's one `max_delay`** (CCEV2 W-17; the owner's declaration binds): **δ + 31 family-wide** (EV6's), so the host reads no form flag. The per-form bounds (δ + 2 for the record line and E; δ + 31 for the perm arm) are printed as **`tc.first_effect_bound`**, measured from gating events as above ([P-EW6] files the measurement rule). Window = δ + 31 + 20 = **δ + 51**. Coverage price at that window under v10.8's forcing (at t and at first-taint frames): **≈ 2.1 central, ≤ 4.5 upper** (CCEV2's arithmetic: EV1's 2.1 scaled by EV6's window ratio, not measured); [P-EW6] files its figure, which replaces this one.
- **`max_delay` means the largest first-effect lag in frames, 0 allowed** (CCEV2 W-26). EV2 declares 0 (her readings reach z and the read on the same frame); the host default for an undeclared form is 1. The window is max_delay + 20 in every case.
- **EV4's hard sites** (CCEV2 W-25, EV4-T2): the held mask (`hard.cmp`); `first_true` as an **argmax kind** (`hard.categorical` with its adjacent-bin flip); the capacity drop; **c_t as a step kind** (its forced flip is the other side of its threshold); `put_at` as a unique-index scatter (deterministic). **`num.capacity_guard`**: a one-hot at an index of −1 (no free slot) raises at registration unless the site declares its capacity branch. EV4's `max_delay` 160. The log-birth term's stable form (log α = log(N + 1) + logsigmoid(·)) is [P-EW4]'s code; the host's `num.nan_scan` in phase 0b runs every registered family's forward and backward at the extremes of its declared ranges and raises on a NaN.

**v10.8-6. The registry: `sm.Step` with the drive as argument; the lattice row for a body inside an act family** (CCEV2 W-16; CCEV1 EV1-m2, EV3-m2; CCEV3 §3.3 objection 3).

| Primitive | Module (one file) | Owner of record | Users (as filed or proposed) | Identity test |
|---|---|---|---|---|
| `BodyLaw`, `DeadZone`, `NeedPort`, `nrm`, `RunFused`, `derange` | **engine/body/law.py** (EV1's three paths are `is`-identical re-exports) | [P-EV5], then **[P-EW5]** | [P-EV5] A, B, C; J-sm·𝒮 ([P-EV2] → [P-EW2]); J-cat-b ([P-EV4] → [P-EW4]); C-N's sham index; any later join holding a body | `body.module_of_record`, **`body.text_of_record`**, **`body.call_sites`** |
| **`sm.Step(z, C, τ, Δ^f, Δ, zb, r_min)`** (J-sm's lines (1)–(2) as one step, **the drive C passed in**) | sm/step.py | [P-EV2], then **[P-EW2]** | J-sm and J-sm·𝒮 (C = Wξ + η); J-ps·sm per particle (C = W[e; σ(e)⊙ε] + b) ([P-EW3]) | `sm.module_of_record` |
| `num.sigma_exact` | num/sigma.py | host | J-vp (`svd`), J-sm and its joins (`gram_host` or `lanczos_k`) | `num.sigma_exact_forms` |
| `num.tol` | num/tol.py | host | every trajectory check (v10.8-4) | `num.tol_forms` |

- **`sm.Step` is EV2's forward-Euler share**, a_t = 1 − Δ^f_t/τ_t with τ ∈ [0.125, 100] s and h ≤ 0.8 (CCEV2 W-16; CCEV1 EV3-m2). A user passes its own drive C, so EV3's J-ps·sm and EV2's J-sm share one step object; neither restates it. **If [P-EW3]'s J-ps·sm is written on any other share, `sm.module_of_record` fails and the join is not configurable.** The tick plan (v10.8-2) runs per particle row with ε = 0 and k = 0 on substeps, fades at D_clock/n per substep, and `sch.resample` only on real-frame ticks.
- **The lattice row for a body inside an act family** (CCEV1 EV1-m2; label, to be confirmed in the guard): "a body in an act family (A's b with acts on): **{source} under certificate (a)**, as ET2 filed it; her rendered frames move it through the realised route, which the act lattice governs". `guard.leaf_pure` runs this row on [P-EV5] A with acts, and on any later act family holding a body.

**v10.8-7. `requires_cells` per EV family; A-N; the EV blocks** (CCEV2 W-8, W-22 to W-24, O-6; CCEV1 EV1-m3).
- **`requires_cells` per family** (traced by v10.7-13's equal-state definition before booking):
  - [P-EV2]: V-SM-j, V-SM-b, V-SM-m; **V-N-sm and J-sm at R = 40** (J-sm·𝒮); the hard-tanh gate cell (inside its block, W-24); the n_cap = 2,048 cell only if `sm.trunc_move`'s rule fires;
  - [P-EV3]: **C1, C2, C6**; `ps.mass_unbiased` with its negative control; the J-ps·sm gate cell (≈ 3.3, beside);
  - [P-EV4]: A1, A2, A4 and the EH2 cell at **K_eq traced (307 or 511)**; under J-cat-b also **L-b and C-N** (C-N on `need.derange`);
  - [P-EV5]: **A-N** (A lean only; not drawn on the acts adder), V-N, R-N, L-bχ, L-b;
  - [P-EV6]: the record line's and J-ct-ag·h's nests; `ghost_k` cells beside.
- **A-N booked** (CCEV2 W-8): +1.3 data-centre GPU-h on every set holding A lean.
- **The EV blocks** (B.2): EV2's block **25.65** (main 13.5 + V-SM 9.45 + the hard-tanh gate cell 2.7, so **Z17 and Z18 are one set**, W-24) and the **J-sm·𝒮 adder 19.55**; **EV3 38.79** (C6 added, two-pass correction applied), `sg` at full scale **+12.6 beside** (EV1 printed +2.16, a gate-scale figure), **J-ps·sm gate cell ≈ 3.3 beside** (CCEV1 EV1-m3: EV1's "≈ EU5 lean" adder is withdrawn; a full J-ps·sm run is about EV3 lean, plus N × EV2's substeps on gaps); EV4 main 21.1, **J-cat-b 13.8 beside main** (26.1 alone); EV5 as filed plus A-N; EV6 as filed, **J-ct-ag·h 8.8** (not 7.95).
- **Seam (CCEV2 §1.4 "Fair" (ii)):** EV2 books an optional arm cell inside its block while EV3 and EV4 print theirs beside. v22's sets say which, in each row (B.1).

**v10.8-8. The tc family's host rows** (CCEV2 W-19 to W-21; CCEV3 §3.6).
- **No crossing hook is registrable** on any bank form (W-19). EV6's (iii-b′) (the bettors' mean of 𝓜 − 𝓜⁰ at the last frame of each interaction, on the reset copy and on shifted dyads) replaces ET4's (iii-b) as the bank's calibration check; "the last frame of each interaction" is the iterator's interaction boundary, never a frame chosen by a condition on the stream. "log 20" joins the narrowed wording. **The registered statistics of the bank outside the read are exactly `bank.scale_q90`, `es4.read_sat` and `es4.null_calib_fixed_time`**; each is offline and a fixed-time value, a quantile or a share over pairs, never an event; only `bank.scale_q90` has a consumer (𝓜̄ in the read). `bank.scale_only_consumer` checks all three (CCEV3 §3.6 objection 2). Negative controls: a crossing flag or a count hook raises.
- **J-ct-ag·h** (W-20): `ctg.rate_view ∈ {his, her}`, alias `ctgh`; a third mask χ• for ctg in the stacked MLP_c call; h^{χ•} declared `realised`; `guard.ctgh_one_way`, `guard.ctgh_his_view_cols`; `nest.ctgh_ctg` (at `rate_view = her` it is ET6's J-ct-ag bit for bit); B.2's row at 8.8; `ctg.count_null_pull_on` loops over the floor row (CCEV1 EV6-m2, the owner's test).
- **J-iv-a's key ring under "moves"** (W-21): reads D_flow, declared through A.11 N4.

**v10.8-9. Never-list, routes, labels; `ps.resample` split; "not stated" cells; EU-only labels; one stance per stream; the provenance tag; the ladder rule offered to every body** (CCEV2 W-28; CCEV3 §3.1 objections 1–4, §3.2 objection 2, §3.3 objection 2, §3.4; CCEV2 EV5-T2, EV2-T4).
- **The never-list completed from the EV files on filing** (CCEV3 objection 3): B.6 reads "v21's list, plus each [P-EVn] and [P-EWn] owner's never-list on filing, with its reason". The EV additions are written into B.6 now. **v22's checklist test `rows.never_complete`** fails if a filed column names a cell absent from B.6.
- **`ps.resample` split** (CCEV3 objection 2): `ps.resample = sg` never by loss (fires only by `ps.lineage_depth`'s rule); **`ps.resample = ot` a reported Rule-A arm on held-out L_pred**, as EV3 files it, labelled "never read as erasing or overlaying; under `ot` hypotheses are averaged, not copied" (B.6).
- **"Not stated" cells** (CCEV3 objection 1): a sub-cell of B.10 where a file says nothing prints **"not stated in the file; not drawn"** until its owner or a critic places it. "No place" and "n.r." are printed only where a file or a ruling says so. `rows.not_stated_printed` checks that no empty cell is rendered as "no place".
- **EU-only labels marked** (CCEV3 objection 4): B.8's "a category is born when the free slot's accumulated placement mass crosses n_min" is marked **"[P-EU6] only"**; [P-EV4] prints EV4's "a birth is a one-frame likelihood-ratio decision; sub-threshold mass is never kept", with CCEV1's "a frame whose write weight is below n_min opens no category" and `cat.birth_blocked_by_w`. B.7's "`guard.never_computed`" for O13-1 and O13-3 is marked **"[P-EU5] only"**; under [P-EV3] they have **no code path** and sit in `names.never` (the stronger form). `rows.label_scope` raises if an "[P-EU*] only" label is printed in an EV column.
- **One stance per stream** (CCEV3 §3.2 objection 2): **`rows.one_stance_per_stream`**. The `own.time` absence-flow stance is drawn or set **once per stream** and applies to every part of every family on that stream (a join's slow state and its body together; a particle cloud and its weights together). `W.own_time` reads one stance per stream from the row; a family may not declare a per-part stance. No mixed cell (z "moves", b "only fades") is drawn. The test asserts that every part's D_flow is zero exactly when the stream's stance is "only fades", for every family in the set.
- **The provenance tag** (host support for CCEV3 §3.3 objection 2; the guard itself is [P-EW3]'s): the iterator tags every input tensor with **(run seed, stream, interaction, real-frame counter, seat)**, the keys the step already holds for keyed draws (v10.7-8). `iter.provenance_tag(t)` exposes it; **`guard.input_provenance`** (registrable by any family) asserts that a seat's tag equals the stream's and frame's own. Deranged or shifted inputs (`need.derange`, EV6's shifted dyads) carry a **named sham or evaluation tag** and may enter only a cell registered under that name. Negative control: a stub that feeds row b + 1's her-frame into row b raises.
- **The ladder rule offered to every body** (CCEV2 EV5-T2, EV2-T4; [P-EW5] files the thresholds): the host registers **`ladder.body_alive`** for every family holding a body, reading `port.body_grad_share` (where a port exists; otherwise the body's gradient share against the read's) **and** `body.theta_walk`'s displacement-to-path ratio. It fires by measured quantities only, never by loss, under the owner's pre-registered thresholds (CCEV2's: share < 10⁻² at 5 % of the gate run, or displacement-to-path < 0.1 at 20 %, re-run at ×10, the booked re-run beside). Offered to J-sm·𝒮's and J-cat-b's bodies under their owners' declarations.
- **Routes and labels from the EV files** (W-28): O12-4 (J-sm·𝒮), O14-5 (J-cat-b), O13-1 and O13-3 in `names.never`, `guard.ps_input_provenance` and `guard.ps_realised_only` (B.7); EV2's V-11 with `sm.act`; EV4's item 12; EV5's V-7; EV6's I-12 (B.6).

**v10.8-10. The hosted table: [P-EVn] at CCEV1's recounts; [P-EWn] placeholders; `nest.ew_on_ev`** (the brief; CCEV2 §1.2's "in short").

Each row is three lines, counted by its owner and recounted by CCEV1; none changes a v10 line. Counts are binding on the script as filed, the de-glued figure beside where it differs. Prices are central, net, data-centre GPU-h (B.2).

| # | Setting (kind) | Owner | Count, binding (weak / R sym. / R wr.); de-glued beside | Against (same footing) | State rules | acts; classes | Status on v10.8 |
|---|---|---|---|---|---|---|---|
| earlier rows | as v10.7-16 | EN–EU | as v10.7-16 | as filed | as filed | as filed | an EU row is superseded by its EV row (below) |
| v10's own settings | S, C, chain | v10 | S 273, C 354; **de-glued 275, 356** | — | S 2, C 2 | as v10.6 | — |
| **[P-EV2]** | J-sm main; arm `sm.act = hardtanh`; **J-sm·𝒮** | EV2 | **209 / 229 / 312**; arm 219 / 239 / 322; **J-sm·𝒮 482 / 529 / 612** | EU4: 0; arm +10; J-sm·𝒮 against EU2 B: −137 | 1; join 2 | acts-refused {source} | **configurable after v10.8-1 (W-2, W-6 call fixes), -2 (tick plan, identity tick, gap_form per part), -3 (snapshot), -4 (tolerances; W-13 reverse kernel)**; J-sm·𝒮 also `body.call_sites` |
| **[P-EV3]** | particle state main; `ot` arm; **J-ps·sm** (tanh / hardtanh) | EV3 | **392 / 412 / 495** (binding = de-glued); `ot` 419 / 439 / 522; **J-ps·sm 440 / 460 / 543; 449 / 469 / 552** | EU5: 0 binding, −2 de-glued | 2 | acts-refused {source} (cloud, weights) | **main configurable as filed** (CCEV2 §1.3); J-ps·sm only after `sm.Step` (v10.8-6) and its restatement on EV2's share ([P-EW3]) |
| **[P-EV4]** | categories main; `sg` arm; **J-cat-b** | EV4 | **— / 467 / 546**; `sg` 493 / 572; **J-cat-b 625 / 704** | EU6: +58 (+14.2 % / +11.9 %) | 1; join 2 | acts-refused {source} (Ξ, mask); ring and buffer `cleared_at_gap` | configurable after v10.8-5 (hard sites, capacity guard), -7 (cells); J-cat-b after v10.8-1 (W-2 call fix) and C-N on `need.derange` |
| **[P-EV5]** | the need family frozen: A, B, C | EV5 | A **— / 462 / 541**; B **619 / 666 / 749**; C **— / 744 / 823** (de-glued 746 / 825) | EU2: identical | 1 / 3 / 4 | A acts (J-allo-a; the body row of v10.8-6); B, C acts-refused | **owner of engine/body/law.py**; configurable after v10.8-1 (BL-1 to BL-11 met, or BL-9 declared), -4 (W-4, W-5), -7 (A-N) |
| **[P-EV6]** | the acts line of record; E; perm arm; **J-ct-ag·h** | EV6 | **917 / 937 / 1,020**; E 1,156 / 1,176 / 1,259; perm 1,248 / 1,268 / 1,351; **J-ct-ag·h 646 / — / 725** | EU3: identical; J-ct-ag·h +20 (+3.2 % / +2.8 %) | record 3; E 5 | acts; v10.6-3's lattice | configurable after v10.8-5 (W-17, W-18), -8 (W-19 to W-21) |
| **[P-EW2]** | the slow manifold final, with J-sm·𝒮 (and J-sm-b if written) | EW2 | owner's (CCEW1 to recount) | [P-EV2] | owner's | acts-refused unless declared | pending; files `sm.Step` and the reverse kernel |
| **[P-EW3]** | the particle state final on `sm.Step`; the `sg`-on-q arm (+2) | EW3 | owner's | [P-EV3] | owner's | acts-refused | pending; J-ps·sm on `sm.Step` |
| **[P-EW4]** | the categories final; J-cat-b; J-cat-b·n and J-sm·cat if written | EW4 | owner's | [P-EV4] | owner's | acts-refused | pending |
| **[P-EW5]** | the need family's first-wave freeze | EW5 | owner's (displays expected identical) | [P-EV5] | owner's | as [P-EV5] | pending; **owner of engine/body/law.py once filed** (v10.8-1) |
| **[P-EW6]** | the acts line hosted on v10.8 | EW6 | owner's | [P-EV6] | owner's | as [P-EV6] | pending |

**Supersession.**
- **An EV row supersedes the EU row it deepens** (CCEV1 reproduced every EV count, so every EV recount is booked) once the row's 0b group passes on v10.8 and `nest.ev_on_eu` holds or the recount stands. [P-EV5] = EU2 bit for bit if BL-9 holds (else to tolerance, labelled); [P-EV6] = EU3 bit for bit; [P-EV2] main = EU4 with the forward-Euler share (a recount, not a nest: the share changed form token for token); [P-EV3] main = EU5 with the carried mass (a recount); [P-EV4] supersedes EU6 by recount (+58).
- **An EW row supersedes the EV row it deepens under the same rule, with `nest.ew_on_ev` and CCEW1's recount.**
- **A new-field row supersedes nothing**; joins are compared at equal state with their parts (v10.7-13).
- **Until an EW owner files, its row is not configurable**; a set holding an EV block is priced at the EV filing and shows "[P-EWn] pending".

**What each [P-EWn] will find here** (written in parallel; each decides within its own file):
- **[P-EW2]** (EV2's line): `own_line(n, per_stream_ticks)` with `W.tick_plan`; the identity tick by `where`; the `sched` snapshot for τ̂_∅ (v10.8-3); `gram_host` or `lanczos_k`; `num.tol` for `sm.kernel_vs_loop`; `det.param_grad_order` for the reverse kernel; **`sm.Step(z, C, …)` as the one step module, owned by it**; the join's calls as v10.8-1 writes them (keyword D_flow, the port's flatten-and-reshape); `gap_form` per part; `rows.one_stance_per_stream`; `ladder.body_alive` for the join's body; `sm.clip_share` as a print; `max_delay = 0` admitted; the O12- prefix with O12-4's wording (B.7).
- **[P-EW3]** (EV3's line): `sm.Step` by identity, on EV2's share; the tick plan per particle row; `ps.logmass` and `ps.sg_grad_unbiased` as its tests; the `sg`-on-q display arm (+2, CCEW1 to recount); `iter.provenance_tag` for `guard.ps_input_provenance` keyed by stream and real frame; the stance drawn per stream in training (½ each on synthetic gaps) or the label; per-stance bars; its own J-ps·sm column; `ps.resample` split in B.6.
- **[P-EW4]** (EV4's line): EV4's hard sites registered (v10.8-5); `num.capacity_guard`; `num.nan_scan`; the stable log-birth term in its code; the churn and gradient rules ordered in advance, pooled over the three `cause_birth` levels (one n_die per run); `cat.gain_bound` by mass band; C-N on `need.derange`; J-cat-b's call as v10.8-1 writes it; O14-5's wording; any new join (J-cat-b·n, J-sm·cat) counted by its owner, hosted as its own column, inheriting nothing.
- **[P-EW5]** (EV5's line): **the text of engine/body/law.py and tests/body_ref.py**; BL-1 to BL-11 checked against it; `run_ref`'s fp64 mode and the length-scaled backward bound (v10.8-4); the denormal clause; `ladder.body_alive`'s thresholds; A-N in `requires_cells`; the acts-adder label; its frozen set table, which v22's B.1 hosts as rows priced on the one footing.
- **[P-EW6]** (EV6's line): `Family.gate_events` for the tc sites; `tc.first_effect_bound` from gating events; the coverage figure at δ + 51 replacing v10.8-5's arithmetic; J-ct-ag·h's host rows; the three registered statistics; the `attn.feeds` and `ache.ages` wording; the tie clause in the common sentence and L27's.

**v10.8-11. Memory and κ rows for the EV blocks** (CCEV2 §2, §3).

| Pair (B = 64 unless named) | Headroom (GiB, with a display; arithmetic, device level) | κ̂ 4090 / 3090 (CCEQ2's one footing) | Source |
|---|---|---|---|
| earlier rows | as v10.7-17 | as v21 B.2 | v10.7 |
| [P-EV2] main / arm / J-sm·𝒮 (with W-13's adjoints ≈ 0.85 GB, the tick plan's drive ≈ 425 MB at K = 1,624) | **≥ 11** each; V-SM-j ≥ 9 (unfused) | **1.05 / 1.45** (block); J-sm·𝒮 adder **1.08 / 1.48**; tick-plan sensitivity (L .6) 1.02 / 1.38 beside | CCEV2 §2.1, §3 |
| [P-EV3] lean (N = 16, two-pass decode) / J-ps·sm | ≥ 8 / ≥ 6 | **1.02 / 1.42**; J-ps·sm gate cell ≈ 0.99 / 1.35 | CCEV2 §2.2 |
| [P-EV4] main / EH2 cell (K = 511, `ckpt_every = 14`) | wide / ≈ 9 GB, `mem.reserved` first | **1.28 / 1.70**; J-cat-b the same | CCEV2 §2.3 |
| [P-EV5] A lean / per-frame acts / B / C | ≥ 7.5 / ≥ 17 / ≥ 11.5 / ≈ 5.2–5.5 | A and A-N 1.67 / 2.15; acts 1.29 / 1.67; B and V-N 1.16 / 1.68; C 1.30 / 1.68 | CCEV2 §2.4 |
| [P-EV6] record line / J-ct-ag·h | ≥ 9.3 / ≥ 11.5 | 1.18 / 1.66; ≈ 1.16 / 1.51 | CCEV2 §2.5 |
| coverage (B = 8, synthetic, `det_mode()`); fp64 references (synthetic) | < 1; < 1 | ≈ 0.9 / 1.1 | v10.8-4, -5 |
| [P-EWn] | owner's, before its 0b group | owner's on the one footing | A.11 N15 |

**Every hosted EV family fits with ≥ 6 GiB headroom at its booked batch** (the tightest: J-ps·sm ≥ 6; A's per-frame acts with the two-pass decode ≥ 7.5; CCEV2 §2.6).

**v10.8-12. The freeze clause and `nest.v21_1`** (v10.7-20 holds).
- v17 stays frozen for the EQ families and the first home run, v18 for ER, v19 for ES, v20 for ET, **v21 for the EU families as filed**.
- v22's members enter as an interface patch accepted by **`nest.v21_1`**, in three parts:
  1. with no EV or EW family configured, **v22 equals v21 bit for bit on every EQ to EU setting.** The changed tolerance rule (v10.8-4) changes which comparisons pass, never a forward value; the keyword-only body signature changes no value (a call that passed by position under v21 now raises, which is the intent);
  2. **non-interference:** configuring any EV, EW or new-field family changes no other family's values in the set except through the set-level iterator facts (margin, pads; and under `per_stream_ticks`, nothing: the plan is the family's own), hashed and labelled;
  3. the input stage: one hash per set (V2.pk-d, unchanged).
- **v22's own freeze:** after this file the harness changes only by a [P-EWn] fill, phase 0a's measurements, or a critic's repair booked in a report. An EW owner never adds a member outside A.11's hooks, never adds a second class or a second text for a registered primitive.

### Nestings and departures, exact by flags (v10.7's tables hold; added)

| Arm | Flags | What it is | Test |
|---|---|---|---|
| v21 on every EQ to EU setting | no EV or EW family | v21 bit for bit | `nest.v21_1` (1) |
| EV rows on EU rows | owners' "as EU" flags | the EU filing bit for bit (EV5 under BL-9; else to tolerance, labelled) | `nest.ev_on_eu` |
| EW rows on EV rows | owners' "as EV" flags | the EV filing bit for bit | `nest.ew_on_ev` |
| one body text | one file, owner's hash; every call keyword-correct | one object, one text | **`body.text_of_record`**, **`body.call_sites`**, `body.module_of_record` |
| `own_line(n, per_stream_ticks)` | the plan against n calls of the step per stream | bit for bit under `det_mode()` | `gap.own_line_equal` |
| a pad tick | `where` on the tick bit | the identity, bit for bit | `iter.pad_identity` (per tick) |
| `sm.Step` users | J-sm's and J-ps·sm's step | one object | `sm.module_of_record` |
| J-ct-ag·h at `rate_view = her` | — | ET6's J-ct-ag | `nest.ctgh_ctg` |

**Departure table** (added rows): two texts of the body → one owner's text, no host copy (v10.8-1); positional durations → keyword-only (v10.8-1); batch-serial absence → per-stream tick plan (v10.8-2); identity tick by arithmetic → by selection (v10.8-2); counts from the schedule only → also from a declared snapshot (v10.8-3); fixed trajectory tolerances → length-scaled against fp64 (v10.8-4); coverage asserted on eight lives → asserted on the event-dense life, printed from gating events on the others (v10.8-5); per-form `max_delay` for tc → one per family (v10.8-5); a crossing hook → none (v10.8-8). Test: `nest.departures`.

## In words

- What she does is unchanged: no line moved and no token was added.
- **The body's code now has exactly one text: the file its owner writes.** The code base keeps no copy of it; it only checks it. A step that takes a duration must be told by name which duration it is, so an old call that passed the wrong one now fails loudly before any run, and a scan of every family's code finds such calls first.
- **An absence is now planned per stream:** each stream's own substeps and frames are laid out on the host and all streams advance together, padded with steps that change nothing exactly. That roughly halves the serial length of a chunk with absences for the slow manifold.
- **A count may read a parameter's value taken once between training steps**, which is what lets the slow manifold size its absence steps by its own learned time constant without breaking determinism.
- **Long recurrences are checked against double-precision references with tolerances that grow with length**, so a correct kernel is never failed by rounding that adds up legitimately.
- **Coverage is certified where every gate is open;** on the other synthetic lives each effect is timed from the event that opens its gate, and printed.
- **The configuration table now holds the EV designs' cells** as the principles critic filled them, with cells no file states printed as "not stated", and a test that one `own.time` stance binds every part of a stream.

---

## 1. Every objection from the EV critics against EV1 (and against EV5's module), with its repair and where it sits

| # | Objection (critic, code) | Repair | Where |
|---|---|---|---|
| 1 | **S-1: the body law is two texts (layout, `step` against `composed`, `run_ref`'s home, the normaliser's home, each file's precedence naming a different winner)** (CCEV1, serious; CCEV2 O-1, W-1) | the owner's file governs unconditionally; v10.8 prints no module code, only BL-1 to BL-11 as checks in the owner's names; EV1's three paths are `is`-identical re-exports; `body.text_of_record` | v10.8-1; §2.3 |
| 2 | **S-1: EV5's `coef` re-associates B; bit claims fail in the last bit** (CCEV1) | BL-9: EU2's order `(1 - a) * i / (i + l)`, or a declared change with both nests at tolerance and a label; `body.coef_order` prints which | v10.8-1 |
| 3 | **S-1: EV2 and EV4 call the retired `step(x, gap, D_clock, …)`; silent wrong durations under EV1's text, a raise under EV5's; the identity test sees neither** (CCEV1; CCEV2 W-2) | keyword-only `composed(x, gap, *, D_flow, dt)`; `step` a raising alias; **`body.call_sites`** (AST, phase 0a: keyword D_flow rooted in `W.own_time`); the joins' calls written for EW2 and EW4 | v10.8-1 |
| 4 | EV1-m1: the precedence rule points both ways (CCEV1) | one rule: the owner's text governs; requirements are checks, never a condition for which text wins | v10.8-1 |
| 5 | EV1-m2: the lattice row for a body inside an act family is not written (CCEV1) | "{source} under certificate (a), as ET2 filed it" (label; the guard runs it on A with acts) | v10.8-6 |
| 6 | EV1-m3: J-ps·sm's planning adder understates it (CCEV1) | EV3's ≈ 3.3 gate cell beside; a full run ≈ EV3 lean plus N × substeps | v10.8-7; B.2 |
| 7 | EV5-m1: "tested against an independent runner" over-claims (CCEV1) | the owner's wording "the scan bit for bit against an independent runner; the law to tolerance against an fp64 display reference", printed beside the test | v10.8-1 |
| 8 | EV5-m2: `display_ref`'s gap composition is in the where-list (CCEV1) | "from the display and the where-list's folded frame" | v10.8-1 |
| 9 | EV5-m3: the twin can differ in a sign bit at a −0.0 base (CCEV1) | BL-10: the twin by the same operation with a zero tilt of the same provenance; `port.twin_bit` with −0.0 entries | v10.8-1 |
| 10 | W-3: `run_ref` is a module method calling the module's own `apply` (CCEV2; CCEV1 §5) | BL-3: `run_ref` in tests/body_ref.py, torch only, eager, never compiled; fp32 and fp64 modes; `body.ref_independent` | v10.8-1 |
| 11 | **W-4 / EV5-T1: the fused backward's fixed tolerance fails a correct kernel over 600 frames** (CCEV2) | fp64 `run_ref`; \|Δg\| ≤ 4·L·u·Σ\|g_t\|; 10⁻⁶ + 10⁻⁶\|g\| kept on 32-frame chunks | v10.8-4 |
| 12 | W-5: denormals under flush-to-zero break bit equality on gap frames (CCEV2) | `det_mode()` compiles every registered kernel without FTZ; `num.denormal_keep` with subnormal A | v10.8-4 |
| 13 | W-6: EV2 calls `port.key(...)`, which the record lacks (CCEV2) | `port(base.flatten(0, 1)[:, None], dn.flatten(0, 1), perm=…)`; no `key` alias; `perm` keyword-only (BL-5) | v10.8-1 |
| 14 | W-7: two sham indices (`body.perm` against `need.derange`) (CCEV2; CCEV3 §3.4) | BL-11: `need.derange` only; C-N uses it | v10.8-1 |
| 15 | W-8: A-N missing from `requires_cells` and the sets (CCEV2) | A-N booked, +1.3 on every set holding A lean; B.1 re-summed | v10.8-7; B.1 |
| 16 | W-9: D_flow's shape per declared part (CCEV2) | `W.own_time(Δ, cfg, part)`; `.clock`, `.flow(part=…)` accessors | v10.8-2 |
| 17 | **W-10 / O-3: v10.7-6 rejects EV2's parameter snapshot; [P-EV2] raises** (CCEV2) | `num.hard` kind `sched` with a declared snapshot (once between optimiser steps, hashed); `num.snapshot_between_steps` | v10.8-3 |
| 18 | **W-11 / O-2: compaction does not shorten sequential time (≈ 2,400 ticks per chunk)** (CCEV2) | `own_line(n, per_stream_ticks)`: the family owns `run_chunk`, the host builds `W.tick_plan` (≈ 1,246 mean, 1,624 p95; planning arithmetic) | v10.8-2 |
| 19 | W-12: the pad tick is not exact at pull on (CCEV2) | identity by `where` on the tick bit, never by arithmetic; `iter.pad_identity` per tick | v10.8-2 |
| 20 | W-13: the reverse kernel's parameter gradients do not fit shared memory; atomics break `det_mode` (CCEV2) | per-tick adjoints written out, then one fixed-order GEMM; `det.param_grad_order` | v10.8-4 |
| 21 | W-14: `eigvalsh` through cuSOLVER is not bit-reproducible (CCEV2) | `gram_host` (fp64 on the CPU in the once-per-step read) or `lanczos_k` with its label at V-SM-j; +0.3–0.6 beside | v10.8-3 |
| 22 | **W-15: fixed tolerances over ≥ 1,600 ticks fail correct kernels** (CCEV2) | `num.tol`: (i) one step teacher-forced at 10⁻⁶ + 10⁻⁶\|ref\|, (ii) trajectories against fp64 at K·c·u(1 + \|ref\|) | v10.8-4 |
| 23 | W-16: `sm.Step` differs between J-sm and J-ps·sm (CCEV2; CCEV1 EV3-m2; CCEV3 §3.3) | `sm.Step(z, C, τ, Δ^f, Δ, zb, r_min)` with the drive passed in, on EV2's share, one owner | v10.8-6 |
| 24 | W-17: two forms of the tc family's `max_delay` (CCEV2) | δ + 31 family-wide (the owner's); per-form bounds printed as `tc.first_effect_bound`; coverage ≈ 2.1, ≤ 4.5 beside | v10.8-5 |
| 25 | **W-18 / O-5: `window_covers` raises on the event-sparse life by design** (CCEV2) | assert on the event-dense life; on the other seven extend to the life's end, time first effects from gating events (`Family.gate_events`), print `guard.first_effect_by_life` | v10.8-5; §2.2 |
| 26 | W-19: the crossing hook (CCEV2; CCEV3 §3.6 objection 2) | no crossing hook registrable; (iii-b′); "log 20"; exactly three registered statistics, one consumer | v10.8-8 |
| 27 | W-20, W-21: J-ct-ag·h's rows; J-iv-a's ring under "moves" (CCEV2) | as listed | v10.8-8 |
| 28 | W-22: `requires_cells` per EV family (CCEV2) | as listed, traced by v10.7-13 | v10.8-7 |
| 29 | W-23, W-24, O-6: B.2 stale for every EV block; EV2's block holds its arm (CCEV2) | B.2 v22; Z17 = Z18 | v10.8-7; B.1; B.2 |
| 30 | W-25: EV4's hard sites and capacity (CCEV2; EV4-T2) | the kinds registered; `num.capacity_guard`; `num.nan_scan` | v10.8-5 |
| 31 | W-26: the meaning of `max_delay = 0` (CCEV2) | the largest first-effect lag, 0 allowed; window max_delay + 20 | v10.8-5 |
| 32 | W-27: one family, two gap forms (CCEV2) | `gap_form` per part | v10.8-2 |
| 33 | W-28: never-list, routes, labels, columns (CCEV2) | B.6, B.7, B.8, B.10 | v10.8-9; §B |
| 34 | EV5-T2 / EV2-T4: an inert body is undetectable through the update ratio under Adam (CCEV2) | `ladder.body_alive` on gradient share and walk ratio, offered to every family holding a body; thresholds the owner's | v10.8-9 |
| 35 | **CCEV3 objection 1: a silent sub-cell reads as "no place"** | "not stated in the file; not drawn"; `rows.not_stated_printed` | v10.8-9; B.10 |
| 36 | **CCEV3 objection 2: `ps.resample` on the never-list while EV3 puts `ot` under Rule A** | split: `sg` never by loss; `ot` a reported Rule-A arm, "never read as erasing or overlaying" | v10.8-9; B.6 |
| 37 | **CCEV3 objection 3: the never-list must take the EV owners' additions** | B.6 completed now (V-N-sm, R = 40, n_cap and `sm.trunc_move`, n_die and the churn rule, the gradient rule and `sg`, L-b and C-N, A1–A4, the EH2 cell, A-N, the derangement key, O13-1 and O13-3 in `names.never`); `rows.never_complete` | v10.8-9; B.6 |
| 38 | **CCEV3 objection 4: two EU-only labels must not migrate** | marked "[P-EU6] only" and "[P-EU5] only"; `rows.label_scope` | v10.8-9; B.7, B.8 |
| 39 | CCEV3 §3.2 objection 2: one stance per stream must bind z and b | `rows.one_stance_per_stream`, for every family and part | v10.8-9; B.5 |
| 40 | CCEV3 §3.3 objection 2 (host part): the provenance guard admits another stream's frame | `iter.provenance_tag` (seed, stream, interaction, real frame, seat); `guard.input_provenance`; sham tags named | v10.8-9 |
| 41 | **CCEV3 §4.1: table K owed as the EV columns** | B.10's EV columns are table K, with every label, completed from the files where it has no row (attn.feeds, K4, D171 rows by search), "not stated" where a file is silent | B.10 |
| 42 | The critics' sets on one footing, none ranked, with the cut-order label; Z17 = Z18 (the brief; CCEV2 §4) | B.1: twenty-five distinct sets and twelve scale rows; B.9 recounted on the EV proposals | B.1; B.9 |

**Serious objections against the parent:** CCEV1's S-1 (rows 1–3, shared with EV5). Repaired, 0 tokens. CCEV2 raised none as serious against EV1 alone; its O-1 and O-2 it marked serious for body-holding joins and for EV2's price (rows 1–3, 18). CCEV3 raised none. **No repair adds a line or a token to any display.**

---

## 2. Code base structure (v10.7 §2 holds; changed files and lines only)

### 2.1 Modules changed or added
- **engine/body/law.py**: the owner's ([P-EV5], then [P-EW5]). **Not written by this file.** body/law.py, need/port.py, num/nrm.py: re-exports only.
- **tests/body_ref.py**: the owner's independent runner (fp32 and fp64 modes).
- **harness/registry.py**: the registry of v10.8-6; `body.text_of_record`; `sm.module_of_record`.
- **lint/call_sites.py**: `body.call_sites` (§2.3).
- **harness/own_time.py**: `W.own_time(Δ, cfg, part)` with `.clock`, `.flow`; one stance per stream.
- **harness/plan.py**: `W.tick_plan` (per-stream ticks; identity pads); `W.snapshot`.
- **num/hard.py**: kind `sched` with a declared snapshot; EV4's kinds; `num.capacity_guard`.
- **num/tol.py**: `num.tol` (one-step and length-scaled forms); **num/det.py**: no flush-to-zero; `det.param_grad_order`.
- **num/sigma.py**: `gram_host`, `lanczos_k`, `svd`.
- **harness/guards.py**: `guard.act_reader` v4 (rev. v10.8; §2.2); `guard.first_effect_by_life`; `guard.input_provenance`; the bank's three registered statistics.
- **data/iterator.py**: `iter.provenance_tag`; named sham and evaluation tags.
- **harness/rows.py**: `rows.one_stance_per_stream`, `rows.not_stated_printed`, `rows.never_complete`, `rows.label_scope`.
- **harness/ladder.py**: `ladder.body_alive` (thresholds the owner's).

### 2.2 The guard procedure v4, v10.8 revision (harness; exempt; phase 0b; synthetic states; 30 lines)

```python
def guard_act_reader(slot, cfg, rng):                                   # v4 (rev. v10.8): -5 dense assert, sparse timed from gates
    for form in slot.reader_forms(cfg):                                 # act forms, or the value-form check if acts refused
        decl, D = slot.source_decl(form, cfg), slot.max_delay(cfg)      # one value per family (W-17); 0 allowed (W-26)
        win = D + 20 if D is not None else None                         # None: to the life's end (replay)
        with det_mode(ftz=False), num.sg_transparent(), num.hard.recording() as H:   # no flush-to-zero (v10.8-4)
            lives = slot.synthetic_lives(cfg, rng, frames=max(600, (D or 600) + 140), cells=PULL_FLOOR_CELLS,
                                         kinds=('event_dense', 'event_sparse') + ('mixed',) * 6)
            assert window_covers(slot, lives[0], D, rng)                # the declared bound, on the event-dense life only
            for l in lives[1:]:                                         # the other seven: to the life's end; printed, read by nothing
                log.first_effect_by_life(slot.name, form, l.kind, first_effects(slot, l, rng, win=None, gates=slot.gate_events(l)), bound=D)
            ctl = run_from(slot, lives, rng, win, eps='same_key')       # keyed by real frame; provenance tags checked
            assert bit_equal(ctl, run_from(slot, lives, rng, win, eps='same_key')), 'nondeterministic kernel'
            tan = leaves_moved_jvp(slot, lives, rng, win)
            val = leaves_moved_value(slot, lives, rng, win, n=16, corners=4, ref=ctl)
            frc, down = set(), H.tainted(tan, val)
            while (new := {s for s in down if s not in H.forced}):      # forced flips to a fixed point; sched: n +/- 1
                for s in new:
                    for t0 in {H.draw_frame, H.first_taint(s)}: frc |= leaves_moved_forced(slot, lives, s, t0, win, ref=ctl)
                    H.forced.add(s)
                down |= H.tainted_by_forcing()
            traced = closure(tan | val | frc, slot.derived_leaves(cfg))
            assert traced.elements() <= decl.elements()                 # per element: nothing moved is undeclared
            assert all(lattice_ok(e, kind=slot.state_kind(e)) for e in decl.stored_elements())   # incl. body-in-act-family row
            assert derived_recompute_equal(slot, lives, cfg) and cleared_only_where_declared(slot, lives)
            if slot.acts_forms:                                         # certificates only where an act reads (v10.7 as filed)
                assert realised_paths_ok(slot, decl, lives, rng, modes=('value', 'jvp'))
                G = derive_group(decl, prior_rows=decl.prior_her_rows); assert G.nonempty()
                for cell in PULL_FLOOR_CELLS: check_certificate(slot, form, G, decl, cell, rng)
        log.guard(slot.name, form, traced, H.flip_share(), H.forced_sets(), H.first_taint_frames())   # logs only
        slot.register_guard_hash(form, cfg, decl, rev='v10.8')
```

It reruns on every gate checkpoint of a family with a declared form, and before any second-wave act stage. The registered-route check and the power check of v10.7 hold unchanged inside the `if` (elided for the line count; v10.7 §2.2 lines 26 and 29).

### 2.3 The module of record: a pointer, the requirements, and the call-site lint (30 lines)

**engine/body/law.py is the owner's text ([P-EV5] §1.2 until [P-EW5] files; then [P-EW5]'s). This file prints none of it.** BL-1 to BL-11 (v10.8-1) are checked against it by the tests below. The lint:

```python
def body_call_sites(repo, mod='engine.body.law'):                       # phase 0a, before body.module_of_record
    sig = signatures_from(import_module(mod))                           # the owner's signatures, read from the module itself
    bad = []
    for f in repo.python_files(include_families=True):                  # host, every [P-*] family and join, tests excluded
        tree, own_time = ast.parse(f.text), names_bound_to(f, 'W.own_time')   # names whose value comes from W.own_time(...)
        for c in calls_into(tree, mod, aliases=reexports(mod)):         # body/law.py, need/port.py, num/nrm.py resolve here
            m = c.member
            if m in ('step', 'key', 'ramp_st', 'body_held'):
                bad.append((f, c.line, f'retired name {m}')); continue
            if m == 'composed':
                kw = {k.arg: k.value for k in c.keywords}
                if len(c.args) > sig['composed'].n_positional:          # (x, gap) only; durations are keyword-only
                    bad.append((f, c.line, 'positional duration'))
                if 'D_flow' not in kw or not rooted_in(kw['D_flow'], own_time, accessors=('flow',)):
                    bad.append((f, c.line, 'D_flow not from W.own_time'))
                if 'D_clock' in kw or 'held' in kw:
                    bad.append((f, c.line, 'clock or held passed to the law'))
            if m in ('NeedPort.forward', '__call__@NeedPort'):
                kw = {k.arg: k.value for k in c.keywords}
                if len(c.args) > 2: bad.append((f, c.line, 'perm by position'))
                if 'perm' in kw and not (is_none(kw['perm']) or rooted_in(kw['perm'], calls_of('need.derange'))):
                    bad.append((f, c.line, 'sham index not from need.derange'))
            if not sig[m].binds(c):                                     # arity and names against the owner's signature
                bad.append((f, c.line, 'signature mismatch'))
    assert not bad, format_table(bad)                                   # file, line, family, reason
    log.call_sites(len(list(calls_into(repo, mod))), hash_of(mod))      # count and module hash per run
```

- **`body.text_of_record`** (phase 0a): exactly one file defines the module's objects; its hash equals the owner's filed hash (printed in every run header); no harness file shares a 40-token run with the module, except `tests/body_ref.py`, which is checked separately by `body.ref_independent`.
- **`body.module_of_record`** (phase 0a): `type(f.body) is engine.body.law.BodyLaw` and `type(f.port) is engine.body.law.NeedPort` for every configured family and join; `num.nrm is need.nrm`; never `isinstance`.
- **`body.coef_order`** (phase 0b): prints which association the filed `coef` uses (BL-9).
- The bit, tolerance and display tests (`body.run_fused_bit`, `body.display_ref`, `body.law_shared`, `body.loop_is_ref`, `body.scan_vs_run`, `port.*`) are the owner's, run under v10.8-4's `num.tol`.

### 2.4 Forward pass and the chunk step (≤ 30 lines; shapes in comments)

```python
def family_loop(slot, batch, st, W, cfg):                               # Family.run_chunk's default (v10.8)
    stance = W.own_time.stance(batch)                                   # [B] one stance per stream (rows.one_stance_per_stream)
    if slot.gap_plan == 'per_stream_ticks':                             # W-11: the family owns its chunk
        plan = W.tick_plan(batch, n_fn=slot.substeps, snap=W.snapshot.read(slot), stance=stance)   # host, per batch; tagged
        return slot.run_chunk(batch, plan, st, W, cfg)                  # kind [B,K] in {frame, substep, pad}; pads by where
    outs, auxs, trk, drw = [], [], st.trk, st.act_draw
    for t in range(batch.L):                                            # [B(+M*B), ...] per frame
        s, key = batch.sched(t), batch.key(t)                           # tagged schedule; key and provenance by real frame
        live = ~s.pad_rows()
        dur = {p: W.own_time(s.Delta, cfg, part=p, stance=stance) for p in slot.parts}   # per declared part (W-9)
        if s.any_gap and any(slot.gap_form[p] != 'native' for p in slot.parts):     # per part (W-27); frame_loop plan
            g = W.gap_rows(s, live)                                     # CPU-side index list (compaction)
            ab = batch.absence_row(t, dur, rows=g, log1p=slot.wants_log1p_delta)
            ab, sa = slot.reenter(st.act, ab, st.take(g), cfg) if cfg.acts else (ab, st.take(g))
            so_g, sub = slot.gap_substep(ab, s.sub(g), sa, W, cfg, key=key.site('absence'))
            st = st.put(g, sub.replace(act=NULL_ACT), clear=slot.cleared_at_gap)
            trk = W.keep.advance_where(g, trk, so_g.aux)
            if cfg.acts: drw = drw.put(g, W.acts.draw(W.acts.typed(slot, so_g, sub, cfg), cfg, key=key.site('draw_gap')))
        fr = batch.frame(t).with_keep(W.keep.serve(trk, slot.keep_lag))
        fr = fr.with_ghost(batch.ghost(t)) if slot.acts_forms else fr
        inp = fr.with_draw(W.acts.complete(drw, fr, cfg, key=key.site('draw')) if cfg.acts else drw)
        inp, st1 = slot.reenter(st.act, inp, st, cfg) if cfg.acts else (inp, st)
        so, st1 = ckpt(slot.step, every=slot.ckpt_every)(inp, s, st1, W, cfg, key=key)
        st = tree_where(live, st1, st)                                  # pad rows keep their state bit for bit
        kf, trk = W.keep.flag_from_aux(so.aux, inp, trk, where=live)
        if cfg.acts:
            st = st.replace(act=where(live, inp.act_draw.a, st.act))
            drw = tree_where(live, W.acts.draw(W.acts.typed(slot, so, st, cfg), cfg, key=key.site('draw')), drw)
        outs.append((so.mu, so.var, live)); auxs.append(so.aux)
    return outs, stack(auxs), st.replace(trk=trk, act_draw=drw)
```

- Every branch is on a run-level flag or a schedule-tagged tensor. The tick plan and `W.gap_rows` are computed on the CPU from the schedule and the declared snapshot before the chunk runs: no host sync inside a chunk.
- `slot.after_backward(stats)` follows each optimiser step; **the snapshot is refreshed there and only there** (v10.8-3).
- A `per_stream_ticks` family's `run_chunk` must emit, per real frame, the same (μ, σ², live) and aux as the default loop's contract (`slot.conform.read`), so the loss and every downstream harness item see one interface.

### 2.5 Tests: new or changed in v10.8 (v10.7 §2.5 holds otherwise)

| Test | Content | Item | Phase |
|---|---|---|---|
| **`body.call_sites`** | AST: keyword D_flow rooted in `W.own_time`; no retired names; `perm` from `need.derange`; arity against the owner's signature | v10.8-1 | 0a (first) |
| **`body.text_of_record`**; `body.module_of_record` (on `engine.body.law`); `lint.one_body_law` (EV5's name scan and EV1's member scan) | one file, the owner's hash; `is`-identity; re-exports only | v10.8-1 | 0a |
| `body.coef_order`; `port.twin_bit` with −0.0 base entries; `body.ref_independent` (eager, not compiled) | BL-9, BL-10, BL-3 | v10.8-1 | 0b |
| **`gap.own_line_equal`** (per stream, mixed gap counts); **`iter.pad_identity` per tick**; `plan.host_ms` in `perf.block_profile` | v10.8-2 | | 0b |
| **`own_time.three`** per part; **`rows.one_stance_per_stream`** | v10.8-2, -9 | | 0b |
| **`num.snapshot_between_steps`**; `hard.force` for `sched` (n ± 1) | v10.8-3 | | 0b |
| `num.sigma_exact_forms` (`gram_host`, `lanczos_k`, `svd`) | v10.8-3 | | 0b |
| **`num.tol_forms`** (one-step and length-scaled on a synthetic non-expansive recurrence with known rounding growth); **`num.denormal_keep`**; **`det.param_grad_order`** | v10.8-4 | | 0b |
| `guard.window_covers` on the event-dense life; **`guard.first_effect_by_life`** on the other seven; `Family.gate_events` declared | v10.8-5 | | 0b |
| `num.capacity_guard`; `num.nan_scan`; EV4's kinds in `hard.force` | v10.8-5 | | 0b |
| `sm.module_of_record` (one `sm.Step`; the drive as argument) | v10.8-6 | | 0a |
| `sets.requires_cells` (EV lists; A-N) | v10.8-7 | | 0a |
| `bank.scale_only_consumer` (three statistics); crossing-flag and count-hook negative controls; `nest.ctgh_ctg` | v10.8-8 | | 0b |
| **`rows.never_complete`**, **`rows.not_stated_printed`**, **`rows.label_scope`**; **`guard.input_provenance`** with its negative control; `ladder.body_alive` registered per body | v10.8-9 | | 0a / 0b |
| **`nest.v21_1`** (three parts), `nest.ev_on_eu`, `nest.ew_on_ev`, `nest.departures` | v10.8-10, -12 | | 0a / 0b |

**Nothing trains until phase 0a passes; no gate runs until its own 0b group passes.** These are code tests on synthetic tensors, not experiments.

## 3. Shapes, parameters, cost and memory

- **Parameters:** every v10 setting as v10 (≈ 0.70–1.28 M). **v10.8 adds none of its own:** the pointer, the lint, the tick plan, the snapshot kind, the tolerance rule, the gate timing, the provenance tag and the row tests have no parameters. Owners' parameters are counted in their rows (`BodyLaw` ≈ 69 k per copy; `NeedPort` 256 or 3,584; J-sm 211,873; the others as filed).
- **State:** v10's per setting; per family as filed. Equal state is counted across a gap (v10.7-13).
- **Inputs and outputs:** as v10.7 §3, plus the per-tick plan tensors for a `per_stream_ticks` family ([B, K], K ≤ 1,624 at the 95th percentile for J-sm by EV2's arithmetic) and the provenance tag per input tensor (five integers per row and frame, not read by any line).
- **Compute per frame:** v10's (1.9–19 M multiply-adds forward, both seats), unchanged; hosted families as filed. **Every hosted family stays inside the 10-Hz live budget on the Mac** (`slot.conform.cost`).
- **Harness cost:** coverage ≈ 2.1 data-centre GPU-h central (≤ 4.5 under EV6's window) beside every set with an act or value-form family; the fp64 reference checks run on synthetic tensors (≈ +0.05, my estimate, beside); the lint and identity tests are seconds of CPU; the tick plan a few milliseconds of CPU per batch; V-SM-j's host eigendecomposition +0.3–0.6 beside where booked.
- **Memory:** v10.8-11. **Disk:** ≈ 75–110 GB as v10.7.

## 4. Training data and objective (v10 §4 holds)

- **Data:** the Seamless Interaction **train** split. Each life chains interactions; each frame carries both people's 65 cleaned features and validity per 100-ms window (as training/data/README.md and loader.py describe them; quoted shapes, no data opened), after the one offline input stage (V1, V2.pk-d, Q′), plus declared negative windows from the fp32 readings cache. Similar real interaction data may enter through the same loader; none is booked.
- **Gaps** follow the **synthetic gap law (labelled)**. They run by the reference absence row, by a family's own lines (`own_line(n)`, under the `frame_loop` or the `per_stream_ticks` plan), or by a native-Δ step. One `own.time` stance per stream for every part (v10.8-9). Draws follow the real frame, so moved chunk ends change no draw.
- **Objective:** L_total is the sum of L_pred (the masked Gaussian NLL of both people's observed features at 2–30 s horizons; her targets from code°, his from code• under `strong`; moment-matched for mixture reads), the VIB term, each setting's own learned-state terms, each slot's declared `score` terms (EV5 B's L_VAP; EV6's L_grow and E's L_self; EV3's L_mix and L_G with the log-mass carried; EV2, EV4, EV5 A and C none beyond L_pred), and the K4 terms at (0.4, 0.2, 0.4), word clause at factor 1.
  - **The guards, the lint, the coverage runs, forced flips, the tick plan, the snapshot, the fp64 references, the hard-site and pad records, the provenance tags, the ghost, κ̂, the dead time, the input stage, every evaluation and every log carry no gradient.**
- **No term rewards, scores or selects his expressions.** Every term is a likelihood of both people's features, changes and voice activity.
- **Learned, not derived:** every rate, gain, key, law, bet, intake, load, level, projection, flow, hypothesis, category, act head and need port is fitted to this objective. The tolerances, the tick plan, the snapshot, the substep schedule, the capacities and the clock declarations are labelled engineering. **No named situation, behaviour or emotion category appears in any line, head, flag, slot, type, test, record, route or log name**; `names.lint` runs on every filed slot.
- **Why this objective gives her state what the Principles ask:** v10 §4 holds. Forecasting both people over 2–30 s from a state carried across gaps makes the state hold whatever of the lived past predicts each person's next minute; reading him through her own body map puts the other in her coordinates (Principle 3); no label enters (Principle 1). **What v10.8 adds is that every family that carries a body carries one text of one law and calls it with the duration the host formed**, so a comparison between body-holding families compares how the body is read, never two bodies or two clocks (Principles 2, 6, 10).
- **Batching:** chunks of 600 frames at B = 64; state detached between chunks with each slot's `carry`; reset only at a life's birth.

## 5. Recipe, gate, baselines (v10.7 §5 holds)

- **Gate:** 20 % of a full run per supported setting, after its 0b group; alive bands before Rule A; owners' alive conditions printed (EV2's scale-free use bar and `sm.clip_share`; EV3's distinct-ancestor bar, pre-resampling ESS and `ps.logmass`, per stance; EV4's `cat.median_lifetime`, `cat.capacity_share` per level, `cat.gain_bound` by mass band; EV5's per-variable reach bars, `port.need_active_share` at three points, `ladder.body_alive`; EV6's null-drift probe and `es4.read_sat`).
- **Baselines:** v10.7's, plus each EV owner's: EV2 against J-vp and the body at equal state, its R = 1 cell, V-N-sm and R = 40 under J-sm·𝒮; EV3's C1, C2, C6; EV4's A1, A2, A4, the EH2 cell, and L-b and C-N under J-cat-b; EV5's A-N, V-N, R-N, L-bχ, L-b and the need-free twins; EV6's record line against ET6's J-tc-a. Every one at equal state (v10.7-13).
- **Every comparison runs at one input hash, one gap placement and chunk-boundary hash, one `qc.dead_time`, one keying, one body text (its hash in the run header).**

## 6. Comparison with existing operations (v10.7 §6 holds; what v10.8 adds)

- **Attention, SSMs (S4, Mamba), linear attention and fast weights (DeltaNet, GDN, Titans, TTT), gated cells (LSTM, GRU), memory networks (NTM, DNC), Kalman fast weights:** v10's comparison holds for the map family (a per-block softmax read over a Kalman-gain fast-weight map with certainty). Each hosted family carries its owner's comparison and the EV critics' special cases: J-sm is an R-dimensional leaky RNN with a spectrally normalised one-hidden-layer MLP transition and an input-uniform algebraic forgetting modulus (CCEV1 §2); EV3 is a PF-RNN with a mixture read, FIVO at its exact cell; EV4 with births off and U frozen is normalised linear attention over K keys, near EH2; EV5 B at W_d ≡ 0 is J-vp; EV6's J-ct-ag·h at `rate_view = her` is ET6's J-ct-ag.
- **The tick plan is a scheduling device**: a ragged per-sequence scan padded to the longest sequence, the shape a batched variable-length RNN kernel takes. It changes when each stream's steps run, never what they compute (`gap.own_line_equal`).
- **The snapshot kind is the "parameters are constant within a step" fact made checkable**: the count reads a detached copy whose hash changes only between optimiser steps, so a data-dependent loop length stays graph-capturable.
- **Length-scaled tolerances against fp64** are the standard backward-error view of recursive summation (error grows with the number of operations), applied to recurrences whose Jacobian has eigenvalues near 1 (from memory: Higham's treatment of summation error).
- **Nothing in v10.8 can represent anything v10 could not.** It makes "one law" one text, lets the slow manifold's absence run legally and at half the serial length, and keeps correct kernels from failing their own tests.

## 7. Ingredients, and what was left out (v10.7 §7 holds; additions)

**Added (engineering):** one owner's text with call-site lint and keyword-only durations (CCEV1 S-1); the per-stream tick plan and the exact identity tick (CCEV2 W-11, W-12; EV2's design); the snapshot kind (CCEV2 W-10); length-scaled tolerances and fp64 references, no flush-to-zero, fixed-order parameter gradients (CCEV2 W-4, W-5, W-13, W-15); gate-timed coverage on sparse lives (CCEV2 W-18); one stance per stream, "not stated" cells, the never-list completion and the label scopes (CCEV3); the provenance tag (CCEV3, for EV3's guard).

**X-files through their owners:** v10's list (op-round-EA/X1–X3), plus the EV files' citations as each owner gives them: research/keramati-gutkin-2014-homeostatic-rl.md and research/sterling-2012-allostasis.md (the body); research/kumaran-2016-cls-updated.md (replay); research/levinson-torreira-2015-turn-taking-timing.md (J-vp); research/nair-2023-vmhvl-line-attractor.md, research/vinograd-2024-causal-line-attractor.md, research/mastrogiuseppe-ostojic-2018-low-rank-rnn.md (EV2); research/barrett-constructed-emotion.md, research/smith-parr-friston-2019-simulating-emotions.md (EV4); the SMC sources EV3 confirmed; the VAP and e-process sources through ES3 and ES4 (EV5 B, EV6).

**Left out:**
- any change to a display;
- **any text of the body module** (the owner's);
- any value, line, price or column of EW2–EW6 (each is [P-EWn]);
- the owners' choices that their EW successors own: the reverse kernel's code, the `sg`-on-q arm, the order of EV4's churn and gradient rules, J-sm-b, J-cat-b·n, J-sm·cat, the fp64 runner's code, `tc.first_effect_bound`'s measurement;
- any κ̂ presented as measured;
- any join of this file's own.

## 8. What could reach Claude

Nothing. No line, head, act, twin, ghost, draw record, reading, keep flag, slot state, body value, need key, slow state, hypothesis, weight, category, mask, outcome sum, score term, bank, statistic, projection, tag, provenance tag, tick plan, snapshot, store item, κ̂, guard result, trace, lint result, forced-flip record, gate-timing record, identity-test result, evaluation or checkpoint choice produces text or enters a prompt. `guard.no_prompt` is extended to every [P-EWn]. **No fixed text for Claude is proposed.** No category, slot index or probe reaches Claude, and naming by Claude is not opened here. Every route to the forecast handle is guarded (B.7).

## A.10 The slot contract v10.8 (v10.7's table holds; changed items)

| # | Item | What the slot must give (v10.8 changes in bold) | Test |
|---|---|---|---|
| 2 | Protocol | v10.7's; **`gap_form` per part; `gap_plan ∈ {frame_loop, per_stream_ticks}` (with `run_chunk` for the latter); one `max_delay` per family, 0 allowed; `gate_events`** | `slot.conform.protocol` |
| 4 | Time | **durations per declared part; one stance per stream for every part** | `own_time.three`, **`rows.one_stance_per_stream`** |
| 6 | Counts | **schedule-tagged tensors, constants, or a declared snapshot** | **`num.snapshot_between_steps`** |
| 12 | Determinism | v10.7's; **no flush-to-zero; fixed-order parameter gradients; one-step or length-scaled tolerances only** | **`num.tol_forms`, `num.denormal_keep`, `det.param_grad_order`** |
| 25 | Shared primitives | **one owner's text per primitive; keyword-only durations; every call site linted** | **`body.call_sites`, `body.text_of_record`**, `body.module_of_record`, `sm.module_of_record` |
| 28 | **Provenance (new)** | **every input tensor tagged; shams and evaluations under named tags only** | **`guard.input_provenance`** |

## A.11 The generic slot contract for new fields, v10.8 ([P-EV2]–[P-EV4], [P-EW2]–[P-EW4], and any later one)

v10.7's N1–N23 hold, amended as marked; N24–N27 are new. Nothing here constrains what the operation is; it constrains how it is run, checked and priced.

| # | The family supplies | Hook or rule in v10.8 | Test |
|---|---|---|---|
| N3 (amended) | `gap_form` **per part**; `own_line(n, plan)`, **n from the schedule or a declared snapshot**; under `per_stream_ticks` its own `run_chunk` consuming `W.tick_plan`, pads by `where` | v10.8-2, -3 | `gap.own_line_equal`; `iter.pad_identity` per tick |
| N4 (amended) | its declared parts, the variables held per part, each fade's clock; **no per-part stance** | v10.8-2, -9 | `own_time.three`; `rows.one_stance_per_stream` |
| N6 (amended) | hard sites through `num.hard`, **including `sched` with a declared snapshot, argmax and step kinds, and a declared capacity branch** | v10.8-3, -5 | `hard.force` per kind; `num.capacity_guard` |
| N10 (amended) | a body or a need key **from engine/body/law.py, called with keyword durations from `W.own_time`**; any shared primitive registered with one owner and **one text** | v10.8-1, -6 | `body.call_sites`; `body.text_of_record` |
| N11 (amended) | `requires_cells` as v10.8-7 | v10.8-7 | `sets.requires_cells` |
| N14 (amended) | its B.10 column; **"not stated" where its file is silent; its never-list with reasons** | v10.8-9 | `rows.not_stated_printed`; `rows.never_complete` |
| **N24** | its trajectory checks through `num.tol` (one-step or against fp64) | v10.8-4 | `num.tol_forms` |
| **N25** | `gate_events` per hard or gated site, for coverage on sparse lives | v10.8-5 | `guard.first_effect_by_life` |
| **N26** | provenance checks on its seats where its routes require them | v10.8-9 | `guard.input_provenance` |
| **N27** | a body's alive rule through `ladder.body_alive`, if it holds a body | v10.8-9 | `ladder.body_alive` registered |

---

# §B. Harness v22 (exempt from the count)

v22 is EV1's v21 with these changes: every EV-critic objection to the harness repaired; the EV blocks booked; the EV critics' sets re-summed on CCEQ2's one κ footing; table K as the EV columns; bound to code base v10.8. **It decides no operator switch, chooses no training set, ranks no set, and proposes no fixed text for Claude.** The final training set is the operator's (brief.md S0, Q16). Every section of v21 not amended here holds.

## B.0 What v22 changes from v21, in one list
1. **The decision-ready table re-sums the EV critics' sets** (CCEV1's Q1–Q3; CCEV2's Q1–Q3 and its Z1–Z21 re-sum with Z17 = Z18; CCEV3's proposal, variant and scale rows): **twenty-five distinct sets and twelve scale rows**, on CCEQ2's κ footing per card with CCEV2 §3's κ̂. **None is ranked** (B.1).
2. **The EV blocks booked**, A-N on every set holding A lean, EV2's arm cell inside its block, EV3 at 38.79 (B.2).
3. The lint, the text-of-record test and the snapshot test first in phase 0a (B.3).
4. Gate prerequisites for the EV families (B.4).
5. **The stance column for the EV slots, with one stance per stream** (B.5).
6. **The never-list completed from the EV files; `ps.resample` split** (B.6).
7. **Routes: O12-4 and O14-5 worded; O13-1 and O13-3 in `names.never`; EU-only labels scoped** (B.7).
8. **Labels owed by the EV critics** (B.8).
9. **The cut rule recounted** on the EV proposals (B.9).
10. **B.10: the EV columns = table K**, completed from the files, "not stated" where a file is silent; [P-EWn] columns pending.

## B.1 The decision-ready table: the EV critics' sets (none ranked, none chosen)

**Columns.** *Data-centre*: A100-80G-class GPU-h, central, net of phase 0. *Home days at κ 1.3 / 1.6 / 2.0*: planning columns (days = GPU-h × κ / 24). **4090 and 3090**: home hours and days on **CCEQ2's one footing** with CCEV2 §3's κ̂ per block (map family and g3 1.42 / 1.87; cache 1.80 / 2.35; EQ6 1.10 / 1.54; EV5 A lean and A-N 1.67 / 2.15; A acts 1.29 / 1.67; B, V-N and J-vp-n main 1.16 / 1.68; C 1.30 / 1.68; ET3 main 1.30 / 1.67; EV6 record line and E 1.18 / 1.66; I 1.10 / 1.54; **EV2 block 1.05 / 1.45; J-sm·𝒮 adder 1.08 / 1.48; EV3 1.02 / 1.42; EV4 and J-cat-b 1.28 / 1.70**). The L-heavy column of v21 is not carried: CCEV2 gives no L-heavy κ̂ for the EV blocks; v21's L-heavy figures for the unchanged blocks hold.

**None of these κ̂ is measured; phase 0a's profile replaces every home column.** The arithmetic is in /tmp/claude-0/EW1/sets.py (private, not evidence). It reproduces CCEV2's Z1–Z21 and scale rows to the hundredth, and CCEV3's sets.

**Blocks** (net, central): anchor 146.9; EN2 lean 20.75; g3 3.9; cache 0.75; EQ6 lean 15.7; EV5 A lean 13.7; **A-N 1.3**; A acts 4.6; B (J-vp) 9.67; V-N 1.86; J-vp-n main 3.11 (only under its rule); C 40.8 (with R-N 1.2); ET3 main 33.1; EV6 record line 10.4; E 15.2; I 13.0; **EV2 block 25.65 (arm cell inside); J-sm·𝒮 adder 19.55; EV3 38.79; EV4 main 21.1; J-cat-b 13.8 beside main (26.1 alone)**. Base (CCEV1, CCEV2) = anchor + EN2 + EQ6 + cache = **184.10**; CCEV3's base adds g3 = **188.00**.

**Label, printed above this table and wherever it is quoted:** "**The cut order applies only inside a set the operator has chosen, on an overrun the operator has accepted. It never selects, ranks or proposes a set. The order of rows below follows the critics' files, not any preference.**"

| Set (not a ranking) | Critic(s) who named it | Blocks (EV) | Data-centre | Home days at κ 1.3 / 1.6 / 2.0 | **4090: h; days** | **3090: h; days** | Δ vs v21's B.1 |
|---|---|---|---|---|---|---|---|
| **Z1** | CCEU1 P1 = CCEU2 "Q2 + V-N", re-summed (CCEV2) | base + A + A-N + B + V-N | **210.63** | 11.41 / 14.04 / 17.55 | 295; **12.3** | 391; **16.3** | +1.30 (A-N) |
| **Z2** | v20's Y2, re-summed | base + A + A-N + A acts + E | **218.90** | 11.86 / 14.59 / 18.24 | 306; **12.7** | 405; **16.9** | +1.30 |
| **Z3** | v20's Y3 | base + C (with R-N) | **224.90** | 12.18 / 14.99 / 18.74 | 310; **12.9** | 408; **17.0** | 0 |
| **Z4** | **CCEV2 Q1** | base + B | **193.77** | 10.50 / 12.92 / 16.15 | 268; **11.2** | 356; **14.8** | 0 |
| **Z5** | **CCEV2 Q2** | base + A + A-N + B | **208.77** | 11.31 / 13.92 / 17.40 | 293; **12.2** | 388; **16.2** | +1.30 |
| **Z6** | **CCEV2 Q3** | base + A + A-N + A acts + B | **213.37** | 11.56 / 14.22 / 17.78 | 299; **12.5** | 396; **16.5** | +1.30 |
| **Z7** | v20's Y7 | base + A + A-N + A acts + I | **216.70** | 11.74 / 14.45 / 18.06 | 302; **12.6** | 399; **16.6** | +1.30 |
| **Z8** | v20's Y8 | base + g3 + A + A-N | **203.00** | 11.00 / 13.53 / 16.92 | 287; **12.0** | 379; **15.8** | +1.30 |
| **Z9** | v20's Y9 | base + g3 + A + A-N + A acts | **207.60** | 11.24 / 13.84 / 17.30 | 293; **12.2** | 387; **16.1** | +1.30 |
| **Z10** | **CCEV3's first set** | Z9 + B + V-N | **219.13** | 11.87 / 14.61 / 18.26 | 307; **12.8** | 406; **16.9** | +1.30 |
| **Z11** | v20's Y11 | Z10 + J-vp-n main (only under its rule) | **222.24** | 12.04 / 14.82 / 18.52 | 310; **12.9** | 411; **17.1** | +1.30 |
| **Z12** | v20's Y12 = Y17 | Z9 + EV6 record line | **218.00** | 11.81 / 14.53 / 18.17 | 305; **12.7** | 404; **16.8** | +1.30 |
| **Z13** | v20's Y13 | Z9 + C | **248.40** | 13.46 / 16.56 / 20.70 | 346; **14.4** | 455; **19.0** | +1.30 |
| **Z14** | v20's Y14 | Z8 + ET3 main | **236.10** | 12.79 / 15.74 / 19.68 | 330; **13.8** | 434; **18.1** | +1.30 |
| **Z15** | v20's Y15 | Z9 + ET3 main | **240.70** | 13.04 / 16.05 / 20.06 | 336; **14.0** | 442; **18.4** | +1.30 |
| **Z16** | v20's Y16 | base + g3 + C | **228.80** | 12.39 / 15.25 / 19.07 | 315; **13.1** | 415; **17.3** | 0 |
| **Z17 = Z18** | CCEU1 P2 (with its arm cell) | base + A + A-N + EV2 block (arm cell inside) | **224.75** | 12.17 / 14.98 / 18.73 | 309; **12.9** | 409; **17.0** | Z17 +4.00; Z18 +1.30 |
| **Z19** | CCEU1 P3 | base + B + EV3 | **232.56** | 12.60 / 15.50 / 19.38 | 307; **12.8** | 411; **17.1** | +2.52 |
| **Z20** | CCEU3 variant | Z10 + EV4 main | **240.23** | 13.01 / 16.02 / 20.02 | 334; **13.9** | 442; **18.4** | +1.30 |
| **Z21** | CCEU3 variant | base + g3 + A + A-N + A acts + EV4 main | **228.70** | 12.39 / 15.25 / 19.06 | 320; **13.3** | 423; **17.6** | +1.30 |
| **Z22** | **CCEV1 Q1** | base + A + A-N + EV2 block + J-sm·𝒮 adder | **244.30** (CCEV1 filed 243.00 without A-N) | 13.23 / 16.29 / 20.36 | 330; **13.7** | 438; **18.2** | new |
| **Z23** | **CCEV1 Q2** | base + B + V-N + EV3 | **234.42** | 12.70 / 15.63 / 19.54 | 310; **12.9** | 414; **17.2** | new |
| **Z24** | **CCEV1 Q3** | base + A + A-N + EV4 main + J-cat-b | **234.00** (CCEV1 filed 232.70 without A-N) | 12.67 / 15.60 / 19.50 | 326; **13.6** | 431; **18.0** | new |
| **Z25** | **CCEV3 "the same + EV4 J-cat-b (as the slot)"** | Z10 + J-cat-b alone (26.1) | **245.23** | 13.28 / 16.35 / 20.44 | 340; **14.2** | 450; **18.8** | new |
| **Z26** | CCEV3 variant | base + g3 + A + A-N + A acts + J-cat-b alone | **233.70** | 12.66 / 15.58 / 19.48 | 327; **13.6** | 431; **18.0** | new |
| *scale* s1 | CCEV2 | base + EV2 block | 209.75 | 11.36 / 13.98 / 17.48 | 284; 11.8 | 377; 15.7 | +2.70 |
| *scale* s2 | CCEV2 | base + EV3 | 222.89 | 12.07 / 14.86 / 18.57 | 296; 12.3 | 395; 16.4 | +2.52 |
| *scale* s3 | CCEV2 | base + EV4 main | 205.20 | 11.12 / 13.68 / 17.10 | 284; 11.8 | 375; 15.6 | 0 |
| *scale* s4 | CCEV2 ("Q2 + EV2") | Z5 + EV2 block | 234.42 | 12.70 / 15.63 / 19.54 | 320; 13.3 | 425; 17.7 | +4.00 |
| *scale* s5 | CCEV3; CCEV2 | Z10 + EV2 block | 244.78 | 13.26 / 16.32 / 20.40 | 334; 13.9 | 443; 18.5 | +4.00 |
| *scale* s6 | CCEV3; CCEV2 | Z10 + EV6 record line | 229.53 | 12.43 / 15.30 / 19.13 | 319; 13.3 | 423; 17.6 | +1.30 |
| *scale* s7 | CCEV3; CCEV2 | Z10 + EV3 | 257.92 | 13.97 / 17.19 / 21.49 | 346; 14.4 | 461; 19.2 | +3.82 |
| *scale* s8 | CCEV2 | base + EV2 block + J-sm·𝒮 adder | 229.30 | 12.42 / 15.29 / 19.11 | 305; 12.7 | 406; 16.9 | new |
| *scale* s9 | CCEV2 | Z5 + EV2 block + J-sm·𝒮 adder | 253.97 | 13.76 / 16.93 / 21.16 | 341; 14.2 | 454; 18.9 | new |
| *scale* s10 | CCEV2; CCEV3 | base + EV4 main + J-cat-b | 219.00 | 11.86 / 14.60 / 18.25 | 301; 12.6 | 399; 16.6 | new |
| *scale* s11 | CCEV3 | Z10 + EV4 main + J-cat-b | 254.03 | 13.76 / 16.94 / 21.17 | 351; 14.6 | 465; 19.4 | new |
| *scale* s12 | CCEV3 | Z10 + EV2 block + J-sm·𝒮 adder | 264.33 | 14.32 / 17.62 / 22.03 | 355; 14.8 | 472; 19.7 | new |

CCEV1's "for scale: base + body + EV2 block (no join)" (223.45 as filed) is Z17 with A-N booked, not a separate row.

**Sensitivities (beside, not in the sums):**
- coverage ≈ +2.1 central, **≤ 4.5** under EV6's window δ + 51 (v10.8-5; [P-EW6] replaces it);
- the fp64 reference checks ≈ +0.05 (my estimate);
- the body ladder's re-runs +0.98 (A) / ≈ 0.9 (B) / ≈ 1.2 (C), and C's likely ×10 re-run under `ladder.body_alive`; the same rule for J-sm·𝒮's and J-cat-b's bodies (the owners' figures);
- EV6's `ghost_k` cells +0.92 / +0.93; confirmation gates +0.47 / +0.38;
- EV2's n_cap = 2,048 cell +1.5 (only if `sm.trunc_move` > 0.05); V-SM-j's host eigendecomposition +0.3–0.6;
- EV3's `sg` +12.6 (only if its lineage rule fires); the J-ps·sm gate cell ≈ 3.3;
- EV4's rule reruns 0–4.4;
- `fd` +0.88; the V2.pk-d CPU pass 0.1–0.3; the unfused body runner ≤ 0.3.

**Reading the tables (facts, no ranking).**
- **Twenty-five distinct sets** cover every EV critic's proposal and variant and every v21 set re-summed on the EV blocks (Z17 = Z18). CCEV2's Q1–Q3 are Z4–Z6; CCEV3's first set is Z10; CCEV1's Q1–Q3 are Z22–Z24.
- Data-centre **193.77–248.40**. **At κ 1.6 they take 12.92–16.56 days; on the one footing, 11.2–14.4 days on a 4090 and 14.8–19.0 on a 3090.**
- **What moved the sums from the critics' files:** A-N (+1.3 on every set holding A lean, ≈ +0.09 day at κ 1.6). CCEV1's Q1 and Q3 as filed omit it (243.00 → 244.30; 232.70 → 234.00); CCEV2's and CCEV3's sums already hold it. The anchor dominates every sum.
- **Configurable only after v10.8, and on the owners' code:**
  - every set holding EV5's blocks: v10.8-1 (BL-1 to BL-11, or BL-9 declared), -4 (W-4, W-5), -7 (A-N);
  - every set holding EV6's: v10.8-5 (W-17, W-18), -8;
  - Z17, Z22, s1, s4, s5, s8, s9, s12 (EV2): v10.8-1 (calls), -2, -3, -4 (W-13 in [P-EW2]'s kernel);
  - Z19, Z23, s2, s7 (EV3): v10.8-7 (cells); J-ps·sm also v10.8-6 and [P-EW3]'s restatement;
  - Z20, Z21, Z24–Z26, s3, s10, s11 (EV4): v10.8-5 (hard sites), -7; J-cat-b also v10.8-1's call and C-N on `need.derange`.

**What each set trains, gates and draws** (facts from the files; none chosen):

| Set | Trained to full runs | Gated only / booked cells | Rows drawn beyond the shared ones | Not in the first wave |
|---|---|---|---|---|
| Z1, Z4, Z5 | map family, EN2, EQ6, (A with A-N), B | V-N where held; **A-N** where A lean is held; B's arms | ϑ_N site with no effect (no acts); "one law, separate parameter copies" where A and B share a set | acts; replay; new fields |
| Z2, Z6, Z7, Z9–Z12 | + A acts (J-allo-a) | J-allo-a's gate; **A-N not drawn on the acts adder** (label) | ϑ_N with an argument (a proxy on Seamless); "no sham cell on the acts adder" | replay; new fields (Z12: + the record line's gate and nests) |
| Z3, Z13, Z16 | base, (g3, A, acts), C | L-bχ, L-b, R-N; the need-free twin | the joint (absence flow, `gap_replay`) draw; `floor_reach` ½ / ½ | acts beyond J-allo-a; new fields |
| Z14, Z15 | Z8 / Z9 + ET3 main | replay's lesion cells | as Z3 (main: no L-bχ, L-b, R-N) | — |
| Z17, Z22, s1, s4, s5, s8, s9, s12 | + EV2's J-sm (and J-sm·𝒮 in Z22, s8, s9, s12) | V-SM cells, the R = 1 and hard-tanh gate cells (inside the block); **V-N-sm and R = 40** under J-sm·𝒮; `sm.trunc_move`'s rule | (on, 0) drawn once; inherited-flow label; **one stance per stream binds z and b** | acts; replay |
| Z19, Z23, s2, s7 | + EV3 | C1, C2, C6; `ps.mass_unbiased`; `sg` only by its rule | stance drawn per stream; per-stance bars; **O13-1 and O13-3 have no code path** | acts; replay |
| Z20, Z21, Z24–Z26, s3, s10, s11 | + EV4 (and J-cat-b in Z24–Z26, s10, s11) | A1, A2, A4, the EH2 cell; **L-b and C-N** under J-cat-b | **`cause_birth` drawn ⅓ per level**; the churn rule pooled over the levels (one n_die per run); `cat.born_this_life`, `cat.capacity_share` per level | acts; replay |

## B.2 Blocks on the EV files (data-centre, central; net of phase 0b; sensitivities beside)

| Block | v21 (EU) | **v22 (EV)** | κ̂ 4090 / 3090 | Home h 4090 / 3090 | Source |
|---|---|---|---|---|---|
| H harness items | coverage ≈ 2.1 beside | **coverage ≈ 2.1 central, ≤ 4.5 beside; fp64 checks ≈ 0.05 beside**; lint and identity in seconds | ≈ 0.9 / 1.1 | 1.9 / 2.3 (≤ 4.1 / 5.0) | v10.8-4, -5 |
| EV5 A lean / **A-N** / A acts | 13.7 / — / 4.6 | **13.7 / 1.3 / 4.6** | 1.67 / 2.15; 1.67 / 2.15; 1.29 / 1.67 | 22.9 / 29.5; 2.2 / 2.8; 5.9 / 7.7 | CCEV2 §3 |
| EV5 B / V-N / J-vp-n main | 9.67 / 1.86 / 3.11 | the same | 1.16 / 1.68 | 11.2 / 16.2; 2.2 / 3.1; 3.6 / 5.2 | CCEV2 §3 |
| EV5 C (with R-N) | 40.8 | 40.8 | 1.30 / 1.68 | 53.0 / 68.5 | CCEV2 §3 |
| EV6 record line / E / I | 10.4 / 15.2 / 13.0 | the same | 1.18 / 1.66; 1.18 / 1.66; 1.10 / 1.54 | 12.3 / 17.3; 17.9 / 25.2; 14.3 / 20.0 | CCEV2 §3 |
| **EV6 J-ct-ag·h** / J-iv-a / J-ta″ | 7.95 / 4.85 / 8.6 | **8.8** / 4.85 / 8.6 | ≈ 1.16 / 1.51; 1.25 / 1.65; 1.34 / 1.85 | 10.2 / 13.3; 6.1 / 8.0; 11.5 / 15.9 | CCEV2 §3 |
| **EV2 J-sm block** (main 13.5 + V-SM 9.45 + arm cell 2.7) | EU4 22.95 (+ 2.7 cell) | **25.65** | **1.05 / 1.45** | 26.9 / 37.2 | CCEV2 §2.1 |
| **EV2 J-sm·𝒮 adder** (main 14.15 + V-N-sm 2.7 + R = 40 2.7) | — | **19.55** | **1.08 / 1.48** | 21.1 / 28.9 | CCEV2 §2.1 |
| **EV3 lean** (N = 16, C6, two-pass decode) | EU5 36.27 | **38.79** | **1.02 / 1.42** | 39.6 / 55.1 | CCEV2 §2.2 |
| EV3 J-ps·sm gate cell; `sg` at full scale | — ; +2.16 | **≈ 3.3 beside; +12.6 beside** | ≈ 0.99 / 1.35; 1.02 / 1.42 | 3.3 / 4.5 | CCEV2 §2.2; CCEV1 EV1-m3 |
| **EV4 main slot** | EU6 21.1 | **21.1** | **1.28 / 1.70** | 27.0 / 35.9 | CCEV2 §2.3 |
| **EV4 J-cat-b** | — | **13.8 beside main (26.1 alone)** | 1.28 / 1.70 | 17.7 / 23.5 | CCEV2 §2.3 |
| ET3 main; EQ6 lean; base parts | as v21 | the same | as v21 | — | v21 |
| [P-EW2] … [P-EW6] | — | owners' when filed (A.11 N15) | owners' | — | — |

## B.3 Run order (v21 B.3 holds; changes)
1. **Phase 0a:** **`body.call_sites` first**, then `body.text_of_record`, `body.module_of_record`, `lint.one_body_law`, `sm.module_of_record`; `num.snapshot_between_steps`; `iter.key_chunk_invariant`; `rows.never_complete`, `rows.not_stated_printed`, `rows.label_scope`; `sets.equal_state` and `sets.requires_cells`; `nest.v21_1` (1); then v21's items.
2. **Phase 0b, field by field:** each slot's conformance group with v10.8's tests; `num.tol_forms`, `num.denormal_keep`; `body.run_fused_bit` (forward bit, backward against fp64) before any family holding a body; `gap.own_line_equal` and `iter.pad_identity` per tick wherever `per_stream_ticks` is declared; `det.param_grad_order` wherever a fused reverse kernel is registered; `rows.one_stance_per_stream`; `guard.input_provenance` wherever registered; `guard.act_reader` v4 (rev. v10.8) with the event-dense assert and the gate-timed prints; `num.capacity_guard` and `num.nan_scan`; `bank.scale_only_consumer`.
3. **Gates:** v21's rules. The re-run rules fire only on their measured quantities: `ladder.body_alive` (gradient share and walk ratio); 𝓜̄'s quantile; EV2's `sm.trunc_move`; EV3's lineage depth; EV4's churn rule then gradient rule, in the order [P-EW4] files, pooled over the `cause_birth` levels.
4. **Second wave:** v21's order. **No EW family runs before its owner files and its 0b group passes.**

## B.4 Gate prerequisites per field (v21 B.4 holds; additions)
- **Every slot:** v10.8's conformance group; coverage v4 (rev. v10.8) under `det_mode(ftz=False)`; keyed streams; provenance tags.
- **[P-EV5] (O8, O9, O11):** BL-1 to BL-11 against the owner's text (BL-9 met or declared); `body.run_fused_bit` with the fp64 backward; `num.denormal_keep`; A-N, V-N, R-N, L-bχ, L-b booked as held; `ladder.body_alive`.
- **[P-EV6] (O10, O7, O5, O6):** `max_delay` δ + 31 family-wide; `tc.first_effect_bound` printed from gating events; no crossing hook; three registered statistics; `guard.ctgh_one_way`, `guard.ctgh_his_view_cols`; `nest.ctgh_ctg`.
- **[P-EV2] (O12):** the `sched` snapshot for τ̂_∅; `per_stream_ticks` with exact pad ticks; `gram_host` (or `lanczos_k` at V-SM-j with its label); `num.tol` for `sm.kernel_vs_loop`; `det.param_grad_order`; under J-sm·𝒮: `body.call_sites` on its calls, `gap_form` per part, one stance per stream, `ladder.body_alive`, V-N-sm and R = 40.
- **[P-EV3] (O13):** `sch.resample` per stream; `ps.mass_unbiased` with its negative control; `guard.ps_input_provenance` keyed by stream and real frame (on `iter.provenance_tag`); C1, C2, C6; J-ps·sm only on `sm.Step`.
- **[P-EV4] (O14):** `cat.pop_slots_born`; the hard kinds and `num.capacity_guard`; `num.nan_scan` at the birth term; the churn and gradient rules in their filed order, pooled over levels; under J-cat-b: `body.call_sites` and C-N on `need.derange`.
- **[P-EWn]:** the owner's list plus A.11 v10.8's tests, before any gate.

## B.5 `own.time` (v21 B.5 holds; EV rows; one stance per stream)

**Rule, printed above the table (CCEV3 §3.2 objection 2):** "**one stance per stream, drawn or set once, applies to every part of every family on that stream; no mixed cell is drawn**" (`rows.one_stance_per_stream`).

| Slot | Absence-flow stance (placement fact; settable live; no default) | Placement facts printed beside |
|---|---|---|
| every slot | three durations (ages Δ_raw; fades D_clock or declared `raw`; moves D_flow, per declared part) | as v21 |
| **[P-EV2]** J-sm (main, arm) | both | "under 'only fades' at floor 0 the state is held exactly; under 'moves' it settles toward the learned resting point (main: remainder ≤ √(8.39 τ_∅/D) of the radius, 0.051 at the live horizon) or resting set (arm: within one absence never farther from any resting point; convergence as the absent flow continues, CCEV1 EV2-m1) within H = 0.8·n_cap·τ_∅"; arm: "'moves' over an absence longer than H advances H of flow; `sm.horizon_hit` and `sm.trunc_move` printed per stance" (CCEV3) |
| **[P-EV2]** J-sm·𝒮 | both; **one stance binds z and b** | z as J-sm; the body through `W.own_time`'s D_flow in `composed` |
| **[P-EV3]** main | both | "'only fades': no move and no noise; each hypothesis relaxes toward the pull's centre at the learned rate softplus(r_z) (≥ r_min); at floor 0 this is a learned fade, not the identity; a long absence leaves N copies of the centre at uniform weights; the weights only fade; nothing is added" (CCEV3); stance drawn per stream in training (½ each) or "the 'only fades' rate was fitted under 'moves'" printed |
| **[P-EV3]** J-ps·sm | both | per particle as EV2's: "only fades" at floor 0 holds exactly; under tanh the cloud's spread after an absence of flow D is at most √(8.39 τ_∅/D) (CCEV1 EV3-m4) |
| **[P-EV4]** main / J-cat-b | only fades; "moves" n.r., not drawn / the body both, **one stance binds Ξ and b** | "no placement is paired with an outcome across an absence; the ring and buffer are cleared"; the absence row's fading reads her pre-gap level |
| **[P-EV5]** A / B / C | A body both, ring held; B both for the body, only fades for the projection; C both via `gap_replay` | as EV5 §15 |
| **[P-EV6]** | only fades (J-iv-a both) | ω added once to 𝓜 and 𝓜⁰ |
| [P-EWn] | owners' (A.11 N4) | — |

## B.6 Rule A v22 (v21 B.6 holds; changes)
- **Engineering, never Rule A:** v21's list plus: BL-1 to BL-11 and BL-9's declared order; the tick plan and its pads; the snapshot; `num.tol`'s constants; the FTZ clause; the σ_max form; `ckpt_every`; EV4's capacity guard.
- **Reported arms (split, never pooled):** v21's, plus **`ps.resample = ot`** (a Rule-A arm on held-out L_pred, as EV3 files it; label "never read as erasing or overlaying; under `ot` hypotheses are averaged, not copied").
- **Never in Rule A, never by any loss** (completed from the EV files on filing; CCEV3 objection 3), each with its reason:
  - v21's list;
  - **EV2:** V-N-sm; J-sm at R = 40; the n_cap levels and **`sm.trunc_move`'s rule**; `sm.act`, `sm.lip` (each would choose by loss what "moves" does across an absence, or whether the need-keyed read is kept);
  - **EV3:** **`ps.resample = sg`** (fires only by `ps.lineage_depth`'s rule); C1, C2, C6; **O13-1 and O13-3 in `names.never`** (no later file registers them without a new booking);
  - **EV4:** **n_die and the churn rule**; the gradient rule and the `sg` arm (`cat.state_grad`); **L-b and C-N of J-cat-b** (a lesion's loss would answer at `ache.ages`' place); A1–A4; the EH2 cell; `cause_birth`'s three levels;
  - **EV5:** **A-N** beside V-N and R-N; **the derangement key**; L-bχ, L-b; EV5's V-7 list;
  - **EV6:** EV6's I-12 list; `tc.rate_view`; the three registered statistics (as consumers of nothing but 𝓜̄);
  - every [P-EWn] owner's never-list on filing (`rows.never_complete`).

  Reason (O6-5's ground, extended): each would choose, by a loss or by a metric formed from a her-source leaf, what the number beside `seek.forecast` means, whether a structure sits at an operator switch's place, or which level of a drawn row is lived.

## B.7 Route registry (v21 B.7 holds; added and changed)

| Route | Filed as | What it is | Guard | Status |
|---|---|---|---|---|
| O12-1 … O12-3 | EV2 | as v21 | as v21 | registered |
| **O12-4** | EV2 (J-sm·𝒮) | **"his forecast decoded at the twin key, beside his forecast at the key, on validation only; what her need changes in what she expects of him; not an estimate of her effect on him; read by no act, row, loss or admission rule"** (CCEV3 §3.2 objection 3) | `guard.eval_unread` | registered |
| **O13-1, O13-3** | EU5 | the what-if routes | **[P-EU5] only: `guard.never_computed`. [P-EV3]: no code path; in `names.never`** | **withdrawn** |
| O13-2, O13-4, O13-5 | EV3 | as v21; O13-2 on her realised values only (`guard.ps_realised_only`) | as v21; `guard.ps_input_provenance` keyed by stream and real frame | registered |
| O14-1 … O14-4 | EV4 | as v21 | as v21 | registered |
| **O14-5** | EV4 (J-cat-b) | **"what her body's level changes in what she expects of him, through the embedding and the placement; predictive; not an estimate of her effect on him; validation only; read by nothing"** (CCEV3 §3.4 objection 3) | `guard.eval_unread` | registered |
| O15- | — | reserved for the next new field | owner's | reserved |

Every route carries "encodes no act path; broader than off; not the record's direct-effect form" and its guard. **No route computes her forecast of him under a changed frame of hers.** The inherited-association label and the S5 clause of v21 stand.

## B.8 Fidelity table (v21 B.8 holds; rows added or changed)

| Row | v22 entry |
|---|---|
| shared primitives | "every body in every family is one class in one file **whose text is its owner's alone**; every call names its duration; one law, separate parameter copies: each family trains its own copy on its own signal; no copy is hers in preference to another" |
| absence plan | "a stream's absence steps are laid out per stream and padded with steps that change nothing exactly; the plan changes when steps run, never what they compute" |
| tolerances | "long recurrences are checked against double precision with tolerances that grow with length; bit claims stay bit claims" |
| coverage | v21's label, with "**and first effects on the other lives are printed from their gating events**" |
| [P-EU6] | v21's labels, **CCEU1's birth label marked "[P-EU6] only"** |
| [P-EV2] | CCEV1's F label beside `own.time` and A6: "under `sm.act = tanh`, any trace of an earlier stretch of life is at most √(8.39 τ_hi/D) of the radius after D seconds of flow" (a fact about expressivity, not a switch); "with any floor, at least as tight"; G5 as "≤ 2·0.1/τ_t; at the learned τ distribution, `sm.step_size_q99`"; the inherited-flow label for main, arm and J-sm·𝒮's z; `sm.clip_share` beside A6, read by nothing |
| [P-EV3] | "the `sg` arm's gradient is unbiased for the expected likelihood estimate at every α at the exact cell; for −L_G (its log) it is biased at every α, as FIVO's own gradient is" (CCEV1 EV3-m1); "ω ≡ 1 by `ps.exact_cell`, which bypasses the fade" (EV3-m3); the "only fades" collapse label (B.5); the inherited-association label |
| [P-EV4] | "a birth is a one-frame likelihood-ratio decision; sub-threshold mass is never kept"; "a frame whose write weight is below n_min opens no category" with `cat.birth_blocked_by_w` (CCEV1 EV4-m1); "α is learned through the placement's forecast value; the threshold decision itself passes no gradient" (EV4-m2); "the hysteresis repair raised the worst-case young-category gain fivefold" (EV4-m3); "clearing below n_die completes a fade; it is forgetting, not a reading of erasing or overlaying"; stable identity, Claude and inherited-categories labels as v21 |
| [P-EV5] | U3 restated per setting (EV5 §3); the twin label; **"no sham cell on the acts adder; a gain of the acts adder over A lean says nothing about whether the pairing of her own need with her own stream matters; A-N covers A lean only"** (CCEV3 §3.5) |
| [P-EV6] | the common sentence **with the tie clause**: "… and except, at pull on, the tied population rows of the record line and J-ct-ag·h, which hold the population's her → him contingency equally in draw and ghost rows (inherited, read only by his forecast, never a contrast)"; L27's sentence the same (CCEV3 §3.6 objection 3); C₀ "the pull row's target (population point at pull on, 0 at pull off)" (CCEV1 EV6-m1) |
| new fields | "a [P-EVn] or [P-EWn] family is compared only at equal state (across a gap) with the line it names, on one input hash, gap placement, keying and body text" |

## B.9 Cut rule (v21 B.9 holds; the EV critics' picks counted; labelled)

**Label:** "**The cut order applies only inside a set the operator has chosen, on an overrun the operator has accepted. It never selects, ranks or proposes a set. The pick counts below are an illustration of the rule, not inputs to any choice.**"

Picks across CCEV1–CCEV3: a critic counts once per block if any of its proposals holds it; a variant or scale row is an alternative, not a pick. Proposals: CCEV1 Q1–Q3 (Z22–Z24); CCEV2 Q1–Q3 (Z4–Z6); CCEV3's first set (Z10).

| Block | Picks |
|---|---|
| anchor; EN2 lean; EQ6 lean; cache | 3 each |
| EV5 A lean with A-N (the body) | 3 (CCEV1 Q1, Q3; CCEV2 Q2, Q3; CCEV3) |
| EV5 B (J-vp) | 3 (CCEV1 Q2; CCEV2 Q1–Q3; CCEV3) |
| V-N block | 2 (CCEV1 Q2; CCEV3) |
| EV5 A acts (J-allo-a) | 2 (CCEV2 Q3; CCEV3) |
| g3; EV2 block; J-sm·𝒮 adder; EV3; EV4 main; J-cat-b | 1 each (CCEV3; CCEV1 Q1; CCEV1 Q1; CCEV1 Q2; CCEV1 Q3; CCEV1 Q3) |
| EV6 record line; E; I; EV5 C; ET3 main; J-vp-n main | 0 |

Under this count, inside a chosen set on an accepted overrun, the order would be: zero-pick blocks; one-pick blocks (a join's adder before the block it needs: J-sm·𝒮 before EV2's block, J-cat-b before EV4 main); two-pick blocks (the act adder before A; V-N before B); the three-pick blocks A and B, ties left in the operator's order; then EQ6, EN2; the anchor never. **[P-EWn] blocks enter the count only when filed.**

## B.10 Configuration table v22 (one row per switch; nothing decided)

**Columns.**
- v21's EQ, ER, ES, ET and EU columns hold (the EU columns are table J with every label; CCEU1's birth label marked "[P-EU6] only").
- **The EV columns are CCEV3's table K, with every label**, completed from the files where table K has no row (marked [file]: `attn.feeds`, K4, D171, by search of EV2, EV3, EV4 and EV6), with CCEV1's labels where they bear on a row (marked CCEV1). **J-ps·sm has its own column** (CCEV3 §3.3 objection 3).
- **A sub-cell that no file and no ruling states prints "not stated in the file; not drawn"** (CCEV3 objection 1).
- **[P-EW2] to [P-EW6]: pending, inheriting nothing until filed.** An EW owner's column supersedes the EV column it deepens only under v10.8-10's rule; until then a set holding an EV block reads the EV column.
- **No row has a default, and no row is labelled "chosen".** (n.r. = not representable; n.s. = not separable; every n.r./n.s. cell is not drawn on its slot and is printed.)

| Switch | [P-EV2] J-sm (main, arm) / J-sm·𝒮 | [P-EV3] main | [P-EV3] J-ps·sm | [P-EV4] main / J-cat-b | [P-EV5] A / B / C | [P-EV6] act lines |
|---|---|---|---|---|---|---|
| No-place list (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates) | no place; nothing releases / "a share is not a name" | no place; nothing releases | no place; nothing releases | no place; "a category's death (and its clearing) is not `detach`"; inherited-categories label / "a body level is not a name" | no place; "a share is not a name" | no place |
| **`attn.feeds`** [file] | no place / no place (his channels reach the body only through R) | no place | not stated in the file; not drawn | no place; its place would be a mask on his half of e_t's input (described, not written) / also on his half of the body's intake (described, not written) | A: no place ("a mask on the partner's half of what fills a variable would be its place, not written"); B, C: no place | **"no place on the record line, E, J-ct-ag·h, J-iv-a or J-ta″; on J-allo-a, EV5's described site (a mask on his half of the body's intake; not written)"** (CCEV3 §3.6) |
| **`ache.ages`** | no place / **no place: "the level enters no write"; J-sm-b recorded, not booked** | no place | no place | no place / **placement fact: "her body's level, not its lack, changes which category a moment is filed in, whether one opens, and how fast categories fade"; L-b and C-N gate cells, never Rule A; no level** | A, B no place; **C: the placement fact verbatim; L-bχ, L-b, R-N booked** | **"no place on any act line (its placement is the need family's C: [P-EV5] once filed, [P-EU2] until then)"** |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | erase only; overlay, `cause_birth`, `write_depth` n.r. | **n.s., not drawn (soft and `ot` alike; "under `ot` hypotheses are averaged, not copied; neither form is a reading of erasing or overlaying")**; `cause_birth`, `write_depth` no place | n.s., not drawn; `cause_birth`, `write_depth`: not stated in the file; not drawn | **`cause_birth` native, ⅓ each per stream, none chosen; `learned` "a level, not a default"; Facts 1–2 (at capacity the levels coincide; at (erase, pull on) none is formed in this life); Prop. 3: "a newborn holds nothing of a dead or inherited category, at every level"; "clearing completes a fade; it is forgetting"; the churn rule pooled over the three levels; `write_depth` n.r.** | erase; C erases in the map, the store retains; `cause_birth` no place; `write_depth` n.r. | erase only; `cause_birth` no place; `write_depth` n.r. |
| Joint (pull, floor) row | (on, 0) ≡ (off, 0), drawn once; inherited-flow label; **(moves, > 0): "converges to the floored map's fixed point, which depends on the pull through z̄₀ (at pull off it lies between 0 and the flow's rest); two pasts differ by at most min(e^{−r_min D_clock}·d₀, √(8.39 τ_∅/D_eff))"** (CCEV3 §3.2) / z as J-sm; body not reached | weights and spread coincide at pull on and off; only the centre follows | **(on, 0) ≡ (off, 0), drawn once; inherited flow per particle; the main line's "only the centre follows the pull" does not hold here** | all four definable; "pull off is not 'no prior'"; `cat.pop_slots_born` / body not reached | A: n.s.; B: centred clip; C: `floor_reach` | the tie; C and C-ct at every cell; **on the contrast the pull has no reach** |
| Permanence floor | additive fade; collapses any resting set to a point; "with any floor, at least as tight" (CCEV1) | clamps r_z, r_ω | c_t only | additive fade; "shortens this-life categories at pull on; the floor sets how fast, never which" | A: does not reach; B: M's rate; C: the map's decay | clamps the rate |
| `seek.forecast`; L27 | O12-1…3 / + **O12-4 (worded, B.7)**; inherited-flow label; "on" n.r.; L27 no place | O13-2, -4, -5; **O13-1, -3 withdrawn (`names.never`); provenance keyed by stream and real frame**; inherited-association label | as main, with EV2's labels per particle | O14-1…4 / + **O14-5 (worded, B.7)**; "on" n.r. | O8-, O9- (O9-7), O11- | the common sentence **with the tie clause** (B.8); no crossing anywhere |
| `own.time` | both; at floor 0 "only fades" holds exactly; moves within H (arm label) / **one stance binds z and b** | **both; "only fades" a learned fade; the collapse label; the stance drawn in training** (B.5) | both; "only fades" at floor 0 holds exactly | only fades / body both, **one stance binds Ξ and b** | A body both, ring held; B both / only fades; C `gap_replay` | only fades (J-iv-a both) |
| `mourn.drains`, `drain_scope`, `partner_maps` | z → z₀; his part n.r. / body EU2's forms, none chosen | population cloud; his part n.r. | as main | Ξ → Ξ₀; (i) n.r. / (ii) with the prototype clause, none chosen / body EU2's forms | as EU2 | per line, pull-free |
| `omission.stings` | n.s. | n.s. | n.s. | n.s. | n.r. / n.s. / n.s. | his own-view law; J-ct-ag·h n.s. |
| Singular evening; keep | levels n.s.; **G5: ≤ 2Δt/τ_t ≤ 1.6, with `sm.step_size_q99`** | n.s. where the clip binds | n.s. where the clip binds | n-fold; **opens at n_min/n_keep** | `reader_only`; ς; π_j | residual printed |
| **ϑ_N** | no site | no site | no site | no site | **A: share field; live-change fact; no level; acts-adder label**; B, C no site | no site; J-allo-a EV5's |
| K4 (and readings, K4b, K9/Q36, `send_snippets`, habit exponents) [file] | K4's masks before E; body at `k4_write` / the rest no place | evidence masks from `k4_write`; (0.4, 0.2, 0.4), word clause at 1; the rest no place | as main | `k4mask` before R; the rest no place | K4 per setting; the rest no place | K4 per vendor; the rest no place |
| Principle 3; D171 [file] | `strong`; `complete` booked; door to b, d̂ / the Lipschitz bound limits the step only, not an output | `strong`; "the clip bounds evidence per frame and the box bounds the hypotheses; neither bounds any output" | as main | `strong`; one state, hers; nothing bounds mirroring | `strong`; doors extended; nothing bounds mirroring | `strong` per line; nothing bounds mirroring |
| What reaches Claude | nothing | nothing | nothing | **nothing; no category, slot, body level or probe; naming not opened** | nothing | nothing |
| Drawing | (on, 0) once; R = 1 and arm gate cells / V-N-sm, R = 40 | C1, C2, C6 required; per-stance bars | its gate cell (≈ 3.3) beside | ⅓ levels; A1, A2, A4, EH2 cell / + L-b, C-N | A-N (lean only); V-N; L-bχ, L-b, R-N | never pooled across lines |

**[P-EW2] … [P-EW6]:** pending. Each owner fills one column with every row above (A.11 N14), "not stated" where its file is silent. A join's column (J-sm·𝒮 and any J-sm-b; J-ps·sm; J-cat-b and any J-cat-b·n or J-sm·cat) is filed by its owner as its own column, inherits nothing from its parts, and prints each part's labels that still bind.

## B.11 Logs (v21 B.11 holds; added; all decide nothing)

| Field | Logs |
|---|---|
| body text | the owner's file hash per run; `body.call_sites`' count; `body.coef_order`'s result |
| plan and snapshot | ticks per chunk (mean, p95) per family; `plan.host_ms`; the snapshot's hash per optimiser step |
| numerics | each trajectory check's margin against `num.tol`; the denormal case's result; `det.param_grad_order`'s result |
| coverage | per life kind and site: gating frame, first-effect frame, lag, "exceeds" flag, "not gated in this life" |
| stance | the stance per stream, and every part's D_flow sum under it |
| provenance | tag mismatches (expected zero), sham and evaluation tags per cell |
| ladder | `port.body_grad_share`, `body.theta_walk`'s ratio per body copy at 5 % and 20 % |

## B.12 The kept-column table (schema v22)

v21's schema, unchanged in content. Two fields are added: **`body_text_hash`** (the owner's file hash, so that a kept-column table is never compared across body texts) and **`tol_form`** (one-step or length-scaled, per check).

## B.13 What is decided, and what is not

**Decided (engineering only):**
- the protocol v10.8: one owner's text for the body module with BL-1 to BL-11 as checks, keyword-only durations, `body.call_sites`, `body.text_of_record`; the tick plan with exact pads; `gap_form` and durations per part; the `sched` snapshot kind; `gram_host` and `lanczos_k`; `num.tol` with fp64 references, no flush-to-zero, fixed-order parameter gradients; coverage asserted on the event-dense life and gate-timed elsewhere; one `max_delay` per family, 0 allowed; EV4's hard kinds and the capacity guard; `sm.Step` with the drive as argument; `requires_cells` per EV family; the tc family's host rows; the provenance tag; `ladder.body_alive` as a hook (thresholds the owners'); the hosted table and supersession; memory and κ rows; A.11 v10.8;
- the route changes (O12-4 and O14-5 worded; O13-1 and O13-3 withdrawn under [P-EV3]; label scopes);
- the never-list completion and `ps.resample`'s split;
- the run order, `nest.v21_1` and the cut order (labelled as never selecting, ranking or proposing a set).

**Not decided:**
- **every operator switch:** the no-place list (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates); `attn.feeds`; `ache.ages` and its placement facts (EV5 C, EV4's J-cat-b); `seek.forecast`; `own.time` and its sub-rows (one stance per stream is how a level is applied, not which level); `mourn.drains`, its scopes and every offered drain form; `omission.stings`; K4 and its readings, K4b, K9/Q36, `send_snippets`, the habit exponents; the singular evening and `keep_singular`; erasing or overlaying, `cause_birth` and its three levels, `write_depth`; ϑ_N; the prior pull and any permanence floor; every other row;
- **the body module's text** (its owner's);
- the training set (B.1 ranks none);
- every [P-EWn] value, line, price and column;
- κ̂ per block and card until measured.

No default is labelled as chosen for any switch.

## B.14 Left open (recorded; nothing settled here)
- **EW5 writes the module in parallel.** If EW5's file keeps EV5's association in `coef`, BL-9's declared-change branch applies (both nests at tolerance, labelled); if EW5's file meets BL-9, the bit nests hold. Either way there is one text and the run header names its hash. If EW5's file words BL-1's or BL-5's signature differently, `body.call_sites` reads the owner's signature, and the joins' calls written in v10.8-1 must follow it: the lint, not this file, decides whether they pass.
- **The tick plan's ≈ 1,246 ticks per chunk is EV2's planning arithmetic**, not a measurement. `perf.block_profile` replaces it; the price row keeps its tick-plan sensitivity beside.
- **The FTZ compile option for Triton is named from memory**; the test prints which option was used, and a kernel that cannot be compiled without FTZ is run under the CUDA form or stays unfused.
- **`Family.gate_events` is the owner's declaration.** A site whose gate the owner does not declare prints "not gated in this life" on every sparse life, so the gap is visible, not filled.
- **`num.tol`'s constant c** is set by argument (⌈log₂ N⌉ + 2); a correct kernel that exceeds it is printed with its margin, and the constant is changed only by a critic's repair booked in a report, never by an owner.
- **Coverage is still a test on synthetic lives.** A site reached only from states no synthetic life visits is still not exercised. Printed, not repaired.
- **J-cat-b·n, J-sm·cat and J-sm-b** are [P-EW4]'s and [P-EW2]'s to write or refuse; v10.8 reserves their columns and refuses nothing about them beyond the refusals listed in §A.
- The data record's qc.py row (no A/B clock lag) is still out of date; outside this search's write scope.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
