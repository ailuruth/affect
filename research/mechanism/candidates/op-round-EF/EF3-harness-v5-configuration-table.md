# EF3: harness v5. The configuration table re-tabulated from the files, the K4 phase, the comparison slice, the budget and the decision rules

Designer EF3, round EF, 2026-12-21. Slot: **harness v5, re-tabulated from the files, a specification** (op-round-EF/00-brief.md, EF3 row). It is not an operation, so the three-equation rule does not apply. Every other rule does: nothing named in a mechanism, nothing derived by hand about behaviour, **no operator switch decided**, **no new fixed text for Claude**, no experiments.

**Read:** op-round-EF/00-brief.md; problem-core-operation.md (both decisions, the 2026-12-21 section last); brief.md (Principles); report.md: the summary, the open-questions list and its per-round context notes (rounds AB, AC, CG, CH, CI, CJ, DH, DI, DJ, DP and EA–EE), Report 130 in full, Report 37's `own.time` line; constraints.md (K4, K4b and the 2026-12-01 annotation); op-round-DP/DP1 (its column list, for (P)); op-round-EE: EE1–EE6 in full where they configure, train or budget, and critic-CCEE1, CCEE2 and CCEE3 in full; training/data/README.md and loader.py for field names and shapes only. **No data was opened. Nothing was trained, simulated or run. No private check was made.** Every GPU-hour figure below is arithmetic from the files' and critics' stated shapes and step times, not a measurement.

**EF1 and EF2 are written in parallel.** I tabulate against the EE files as the EF brief says they will be repaired:
- EF1 is EE1 with EE2's store and EE3's keep side as flags, with the repairs listed in the brief;
- EF2 is EE5 with its coverage as the precision of its own delta step (EE5-K).

Every cell that rests on how EF1 or EF2 will write a repair is marked **[B#]** and collected in §1.2, so the critics can check each one against the file it concerns. Where the EE files and v4 disagree, the file wins and v4 is corrected (CCEE2 S1; CCEE3 S1, m2).

---

## 0. What harness v5 changes from v4, in one list

1. **The singular evening (§3.1):** one dilute function for every entrant: the monotone influence cap at ℓ (Huber), with the data clip ±2ℓ on the same draw. The redescending Student-t form lives only at "learned". "Off" overrides every learned and every fixed bound on one moment, and a fixed bound that "off" cannot reach makes the entrant fail its row-compliance test. One split of the draw, with **equal shares across the five levels**.
2. **The keep side (§3.2), re-tabulated from the files.** EE1, EE4 and EE5 have keep sides, which v4 said they lacked. One keep code per stream, mapped by each entrant; a **keep-criterion column**; one rule for keep together with a cap, which every entrant implements; `keep.decay` (EE2's `ages`, EE4's missing coordinate, EE5's λ_k); and the row `keep_vs_drain` (§3.3).
3. **The erasing-or-overlaying row (§3.4)**, which the record says is owed (rounds DI and DJ; Report 130).
4. **K4 (§3.5):**
   - the readings on record, cited exactly;
   - CCEE3's ruling on "weight" in reading (i);
   - **the corrected word clause:** both readings are met at factor 1 in every entrant, and factor 0 is labelled broader;
   - the strict readings built per entrant, with their costs re-priced (EE3 needs a shadow z).
5. **The K4 phase (§4):** equal shares within the phase, broader settings folded into it, sub-batching by reading, and **one whole-run bias run** on EF1-C.
6. **The cross-family comparison slice (§6):** baselines are compared with candidates only on the settings the baselines can represent (CCEE2 H4).
7. **ϑ_N, `own.time`, `mourn.drains` and `seek.forecast` (§3.6–§3.9):**
   - ϑ_N is stated to have no effect anywhere until an act generator exists;
   - `partner_drain` is not drawn in any main run (EE4 and EE5 drew it);
   - EE3's default of two maps is tabled.
   - Also: the operator rows v4 left out (`map_rebuild`, `ring_seconds`, `store_persistence`, `partner_memories`), and one row for the switches with no place in any entrant.
8. **The ring interface (§5):** EE1's fixed ring written out of place, or lists of fixed blocks, for every map and event entrant (CCEE2 H3).
9. **The budget and the run order, reconciled (§7):**
   - first wave: EF1 (with EE2's store-off arm shared), EE2 reduced, and EF2 or EE3;
   - EE2 is priced at CCEE2's per-epoch figure and EE3 at eager figures;
   - the K4 phase is priced at equal shares, with the bias run added.
10. **The decision rules (§8):** every family rule applies at every level of every row; "headline" and "robustness" are struck everywhere; EE2's rules are checked as EE2 wrote them.
11. **An entry template (§10)** for any new entrant (EF4–EF6), so each new design fills the same rows.

Nothing here changes an entrant's equations.

---

## 1. Entrants

### 1.1 The list

| Entrant | Code | What it is (from its file, as the EF brief says it will be repaired) | Its own nesting baselines (decisive) |
|---|---|---|---|
| **EF1-S** | EF1, `second = size` | EE1's size setting, delta or slot write; keep with seat-normalised gain [B1] | the better of GDN-λ / GDN-γ; EB1 arm |
| **EF1-C** | EF1, `second = cert` | EE1's certainty setting: delta form with `read_corr = lived`, slot form with `read_corr = none` [B1]; the predictive Student-t weight at "learned" | GDN-κ; ν = ∞ (ED2's baseline 2) |
| **EE2** | EF1 with `store = on` [B1] | EE1-C plus the store: one exact joint Kalman step for closing and replayed moments; `keep_singular` over the ring with `ages` | **A2 ≡ EF1-C** (shared runs, by import); the better of A1 / A1′; A4; R-off (see §7) |
| **EE3** | EE3's own code; map write from EF1's `write_S` with the keep mask [B3] | two-seat SSM reading per-seat maps (`maps = two`, the default); silent map; keep per row with a top-n cap [B3] | no lived map (η ≡ 0); scannable nesting; EF1 with the same write form (reported) |
| **EF2** | EE5's code base | EE5-K: two towers, the value rows written by the coverage-preconditioned delta step, normalised as in Longhorn and Kalman Delta Networks; coverage row counting writes; F as a cumulative sum in the where-list [B2] | **EE5 as published (coverage not used as precision)** [B2]; N-window; N-lin; N-slot; N-count-off |
| **EE4** (second wave) | EE4 as written | event-time map, four lag groups; repairs not yet applied (tanh at "off", far keys, key buffer) [B4] | A1, A0, A8 (J-E), A-reach |
| **GRU** | EB6 §5.3 | 1 layer, hidden 512 | — (anchors the seed spread and β) |
| **Mamba-2** | EB6 §5.3 | 2 layers, d_model 256, d_state 64, log δt appended | — |
| **GDN (general)** | EB6 §5.3 | Gated DeltaNet, 2 layers, 4 heads of 64 | — |
| **TXL** | EB6 §5.3 | Transformer-XL control, 600-step segments plus one cached | — |
| **WST** | EB6 §5.3 | whole-session Transformer, the recall upper bound (EF2's N-full runs inside it) | — |
| Floors | EB6 §5.3 | evaluations of a trained entrant: his stream removed; shifted by 30 s; interactions reset | — |

EF4–EF6 are new designs. They enter through the template of §10, so they are not tabulated here.

### 1.2 What I assume EF1 and EF2 will write, and how I read EE3 and EE4 (each to be checked)

- **[B1] EF1.** EE1's modules, with:
  - EE2's store, replay and joint `cert_write` as one flag set, so that A2 ≡ EF1-C by import (CCEE2 EE2-S1);
  - EE3's keep mask as an option of `write_S`;
  - `maps = two` coded;
  - a `write_context` pass for K4 readings (i) and (ii) (CCEE2 H5);
  - in setting S, the keep gain normalised over the two seats (CCEE2 EE1-S1, CCEE1 EE1-m1);
  - `read_corr` set per write form (CCEE1 EE1-S1);
  - EE2's ν_d floored at 1, so the replay cap holds (CCEE1 EE2-m1);
  - EE2 with one ς (Huber alone at a dilute level) and EE1's ω and read (CCEE2 H2).

  I also assume EF1 defines **every combination of keep and cap**, with keep acting on the moments that cross its criterion and the cap on the rest (CCEE3 EE1-m3). If EF1 instead keeps EE1's "never drawn together", §3.2's joint rule binds as harness engineering, and EF1 must add that branch. This is flagged for CCEF2 and CCEF3.
- **[B2] EF2.** EE5-K in three lines (read, V, n), with F in the where-list (CCEE1 EE5-S1). I assume:
  - no learned weight that reads one moment's surprise size, so "learned" ≡ "off" there as in EE5;
  - the eviction gate γ stays learned and logged on QC-clean extremes, as EE5 has it;
  - `keep_singular` as EE5's reserved columns, with a flagged entry writing its **unclipped** value (CCEE3 EE5-m4);
  - `partner_drain` not drawn, with EE5's drawn form kept as the arm `drain_trained` at gate scale (CCEE3 G4; CCEE2 EE5-minor 4);
  - B = 128 (CCEE2 EE5-minor 3);
  - under reading (i), clock rates taken from the read stream, with "rates also filtered" labelled broader (CCEE3 EE5-m5);
  - the word clause at factor 1 (the EF brief's EF2 row).

  If EF2 states its own monotone write-side cap, it replaces the harness's in §3.1, subject to the row-compliance test.
- **[B3] EE3** runs as written, with CCEE1 EE3-S1's repair (the full-share keep gain σ set per row; the hold κ a top-n_k threshold per row) and CCEE2's repairs (EE1's ring positions; booked at eager figures until the fused kernel passes its equality test). Its default is **two maps, one per seat**, so v4's assumption A1 (one shared map) is withdrawn.
- **[B4] EE4** is not revised in round EF. Until its tanh repair (CCEE3 EE4-S1) lands, its "off" fails the row-compliance test of §2.3 and is reported as **not implemented** at "off", per the v4 rule kept in §2.3. It runs in the second wave.
- **[B5]** Each file's own decision rules are used **as pre-registered**, except for the level clause, which §8 rule 3 replaces in every family (CCEE3 G1). That replacement is stated, not hidden.

---

## 2. How every row is drawn, given and tested

### 2.1 One draw per stream, from the data seed (kept from v4)

At each epoch, each stream (one session, chained) draws every operator row once, from the stream's **data seed**. The data seed is shared by every entrant, so every entrant sees the same row values on the same stream, including rows it cannot act on. A row is a lifetime setting and does not change within a stream.

**Equal shares (new, and one principle for every row with levels):**
- Where a row's levels are all trained settings with no default, each level gets an equal share of streams.
- The reason is the one CCEE3 gave for the K4 phase (S3): a level trained on fewer streams looks costlier for that reason alone, and that leans the information placed beside the switch.
- **Exceptions, each stated:**
  - `self_write` and `k4_write` per group keep {0, ½, 1} with p (0.25, 0.25, 0.5). The ½ values are interpolations, not readings (EE5's wording).
  - Rows not drawn at all are named where they occur (`partner_drain`, ϑ_N).

### 2.2 One input vector u (harness-owned layout)

Candidates receive the rows they implement as one vector **u ∈ ℝ^28**, with zeros for the rows they do not implement. Each file maps it into its own context input (c, c_t or u). Layout:

| Slots | Row |
|---|---|
| 1 | `self_write` |
| 4 | `k4_write` for face, head, voice and words |
| 1 | `k4_words_input` bit |
| 1 | 1/ℓ (0 at "off" and at "learned") |
| 1 | the "learned" bit |
| 1 | keep on |
| 1 | keep level code ∈ {⅓, ⅔, 1} |
| 1 | keep budget code ∈ {⅓, ⅔, 1} |
| 1 | `keep_criterion` bit (common or own) |
| 1 | `keep.decay` bit (exempt or ages) |
| 5 | K4 reading, one-hot: D172, (i), (ii-a), (ii-b), (iii) |
| 3 | `k4_scope`, one-hot |
| 3 | broader-modifier bits: rates masked under (i); recall masked under (i); `k4_evidence` |
| 1 | the `certainty_bounds` / floor code |
| 3 | store codes: `ring_seconds`, ψ, n_gap (EE2 only) |

Two rows are **never** inputs:
- `absence_clock`, which acts through the δt the entrant is given;
- `partner_drain`, which is not drawn (§3.8).

Baselines receive only 1/ℓ, in κ.

### 2.3 Row-compliance tests (code tests, run before any training; extended from v4)

For each setting, a finite-difference or autograd check that the governed part of the state behaves exactly as stated. **A row whose test fails is reported as "not implemented" for that entrant, never as a reading.**

| Setting | What the test checks |
|---|---|
| `k4_write[g] = 0` | the lasting state is invariant to his group-g targets; **this alone is not reported as reading (i)** (CCEE3 §7) |
| K4 (i) | the lasting state is invariant to his covered **targets**. Every **per-moment** weight (evidence weights, write gains, replay weights, eviction gates) is invariant to his covered **inputs**. Keys and forgetting rates **may** vary with them |
| K4 (i), rates masked (broader) | as (i), and forgetting rates and clocks are also invariant |
| K4 (ii-a) / (ii-b) | the lasting state is invariant to his covered inputs. Under (ii-b), record births may vary |
| K4 (iii) | the lasting state equals that of a run with his covered groups removed from every input |
| `self_write = 0` | the lasting state is invariant to her own write targets |
| `innovation_bound = off` | every learned per-moment bound is neutral, **and no fixed function caps one moment's written content**: the written content's derivative with respect to the moment's standardised size stays away from 0 for sizes beyond 10 SD |
| dilute at ℓ | the moment's influence on what is written is **monotone** in its standardised size and **capped at ℓ**: non-decreasing, and equal to ℓ beyond ℓ (the Huber profile) |
| keep with a cap | a moment that crosses the keep criterion writes its **unclipped** content at the keep gain, whatever ℓ is; a moment below it is capped at ℓ |
| `keep.decay = exempt` | kept content is invariant to Δt over a gap; under `ages` it decays at the entrant's learned rate |

### 2.4 Which rows are trained

"Trained" means sampled in training and given in u, so that one set of weights serves every value (EB6 §8). Rows that Seamless cannot exercise are marked **not trainable**, with what happens live.

---

## 3. The configuration table

### 3.1 The singular evening: `innovation_bound` (the dilute side)

**On record:**
- "whether an especially singular evening should be kept permanently (AB3's insoluble core)" (round AB);
- AC2's keep-or-dilute, now as a switch (round AC);
- since round EA, every cap, clip or floor on one moment's evidence sits on this one row;
- since round ED, "off" overrides any learned weight;
- since round EE, one function per level for everyone, "the near-zero form only at 'learned' or as a separately labelled level" (Report 130, round-EE note).

**Levels:** one draw per stream, owned by the harness, with equal shares.

| Level | p | Data side (every entrant, identical) | Write side: **one function for every entrant** | Learned weights (EF1-C, EE2, EE3) |
|---|---|---|---|---|
| **off** | 0.2 | no clip; QC-flagged frames enter as presence 0 | none: the identity; numerical floors only (ω_min = 10⁻⁶) | replaced by neutral: ν = ν_R = ∞ for every writer |
| **learned** | 0.2 | no clip | none from the harness | the entrant's learned weight (the predictive Student-t score weight, ν > 1; EE2's separate ν_R for replays) |
| **8** | 0.2 | clip ±16 SD on inputs, write targets and loss targets | **H_ℓ(z) = z · min(1, ℓ/\|z\|)**, the Huber influence cap, written ℓ · rsqrt(max(z², ℓ²)) · z so that no 0/0 and no gradient of a square root at 0 arises (CCEE2 EE1 table) | **ν = ν_R = ∞: the cap alone acts** (no bound on top of another) |
| **4** | 0.2 | clip ±8 SD | H_4 | ν = ∞ |
| **2** | 0.2 | clip ±4 SD | H_2 | ν = ∞ |

- **Why the monotone cap at fixed levels** (CCEE1 EE6-S1; CCEE3 S4):
  - The record's switch asks how far one moment may move her. A cap answers that directly: the influence is never above ℓ and never falls.
  - The Student-t weight is redescending. At ν = 16, a 20-SD moment moves the mean about 0.8 SD and a 4-SD moment about 2.1 SD, so "dilute at 4" would discard the most extreme moment. That is a different answer from capping it.
- **The redescending form** is the "learned" level. It is not offered as a fixed level here.
  - The learned level already trains it with a learned ν.
  - A labelled "discount at ℓ" level (with ν = 4ℓ², so that the peak influence is about ℓ, per CCEE1 EE6-m2) is named as available for any entrant with a Student-t primitive, if the operator asks. It is not drawn in the budgeted runs.
- **v4's default map ν = ℓ² is withdrawn.**
- **What z is, per entrant: the "reference" column below.** The function is the same everywhere. What it acts on is the moment's standardised write residual:
  - against **her own forecast**, where the entrant writes such a residual;
  - against the **population** (the standardised value itself), where it writes none.
- **Given as input:** 1/ℓ in κ for every entrant; the "learned" bit in u for entrants with a learned weight.
- **Logged** (kept from v4):
  - the clipped share per channel at each level;
  - the learned weight on QC-clean residuals above 4 SD, separately from all residuals;
  - for EE2, replay's share of Λ − Λ₀ binned by the restored record's birth surprise.
- **Learned gates are not on this row** (the standing position since round ED; CCEE3's round-EE checklist accepted it for EE4 and EE5). Gates that read content set how much **any** moment counts, not a bound on one moment's size: EE3's η, EE4's ῑ (which reads 1/ℓ), EE5's and EF2's eviction gate γ. They are logged on QC-clean extremes above 4 SD against all moments, so the operator sees whether a gate learned to discount real extremes. **Flagged for CCEF3.**

**What each level does in each entrant:**

| Entrant | Reference of z (what H_ℓ caps) | off | learned | 8, 4, 2 |
|---|---|---|---|---|
| EF1-S | the standardised innovation δ against the map's recall (her own forecast) | no cap, no clip | = off (S has no learned weight; τ is a width on elastic content, not a bound) | H_ℓ on δ in the gain (ς = ℓ/max(\|δ\|, ℓ) in rsqrt form); clip ±2ℓ |
| EF1-C | ε̃, the predictive normalised surprise (her own forecast) | ς = 1, ν = ∞; ω_min numerical | ς = (ν + 1)/(ν + ε̃²), ν > 1 | ς = H_ℓ factor; ν unused; ω_min = ℓ⁻² |
| EE2 (EF1, store on) | ε̃ of each writer, late and replayed | ν = ν_R = ∞; no cap; ω_min numerical; replays restore at full weight | learned ν (late writers), learned ν_R (replays) | **the H_ℓ factor alone**, ν = ν_R = ∞ (CCEE2 H2: not both); ω_min = ℓ⁻² |
| EE3 | r = (o − μ̂) e^{−ŝ}, her seat's whitened guess error | e = m ⊙ r (ν = ∞) | ν = 2 + softplus(·), the floor 2 | **e = m ⊙ H_ℓ(r)** with ν = ∞, in place of EE3's ν = ℓ² [B3] |
| EF2 | no residual in standardised units is written (values are learned projections): **the write stream's standardised inputs, against the population** | no cap, no clip | = off [B2] | H_ℓ on the write stream's inputs (a clip at ±ℓ); the read stream keeps the data clip ±2ℓ [B2: replaced by EF2's own monotone cap if it states one] |
| EE4 | as EF2: the event content x̃ against the population | **fails the test while v = tanh(·)** (CCEE3 EE4-S1): reported as not implemented | = off | H_ℓ on x̃ in the write; clip ±2ℓ. CCEE3's alternative (v linear at off/learned, ℓ·tanh(·/ℓ) at ℓ) is a monotone cap of the same kind; EE4's next revision picks one [B4] |
| GRU, Mamba-2, GDN, TXL, WST | — (no write separate from the read) | no clip | = off | data clip ±2ℓ only. **The write-side cap is not representable** |

- **The comparison arm, not an operator setting:** EE2's `replay_conf = off` (u_R ≡ 1 at every level). It is chosen by EE2's decision rule (§8 rule 4).
- **Scoring:** every entrant on **unclipped** targets at every level, side by side (v4 §3.1, kept).

### 3.2 The keep side: `keep_singular`, its criterion, its decay, and one rule with the cap

**On record:**
- "a `keep_singular` eviction setting at a level you choose" (round EC);
- "sampled at several levels" (round ED);
- "Every design now has a 'keep' side for each 'dilute' side … the five designs mean five different things by 'singular' (repair: a keep-criterion column in the configuration table)" (Report 130, round-EE note).

**One keep code per stream** (CCEE2 H1), drawn from the data seed:
- **unset** with p = 0.5;
- else uniformly over a **level code** {low, mid, high} × a **budget code** {small, mid, large};
- plus a **`keep_criterion`** bit (common or own, ½ each);
- plus a **`keep.decay`** bit (ages or exempt, ½ each).

Every cell is given in u. Each entrant maps the codes to its own parameters (the "map" column below), as it maps ℓ.

**The level is unit-free.** The level codes are the stream's running {99th, 99.9th, 99.99th} percentiles of the chosen criterion statistic (v4's form, kept). The budget codes are each entrant's own small, mid and large counts.

**The keep criterion: what makes a moment "singular"** (the brief's checklist; CCEE3 G3).
- **Common statistic, owned by the harness and identical for every entrant:** the moment's **normalised surprise against her own forecast through the shared decoder**: z̄²_t = the mean over QC-clean live channels of ((Y_{t+0.1 s} − μ_t(0.1 s)) / σ_t(0.1 s))², computed without gradient on **unclipped** targets.
  - Every entrant, baselines included, has the shared decoder, so the statistic is defined everywhere.
  - It is the reading closest to "singular for her" rather than "extreme in the population" (CCEE3 G3).
  - Its percentile per stream keeps it free of units while the decoder trains.
- **Own statistic:** each file's own, kept beside the common one (next table). Neither is a default; both are trained.
- **Start:** keep codes are drawn only after the single-interaction curriculum (the first 15 % of steps), for both criteria and every entrant, because the decoder's forecast is uninformative before that. Logged.

| Entrant | Own criterion (from its file) | What is kept, and from what | Map of level × budget | `keep.decay` | Accumulated (non-singular) content keepable? |
|---|---|---|---|---|---|
| **EF1-S** | the moment's standardised surprise \|δ\| against the map's recall ≥ κ | the gain becomes 1 − (1 − β)^n, **normalised over both seats** [B1], so the write crosses τ and becomes plastic at once. No protection from later overwrites | κ at the level's percentile; n ∈ {10, 30, 100} | n/a: no hold. Permanence through `gamma_rate_bounds` (live only) | no (per moment) |
| **EF1-C** | the moment's ε̃ ≥ κ | the moment counts as n confirmations, so certainty rises by nπ and later moments move it little. No hold | κ; n ∈ {10, 30, 100} | n/a: decays with the association at r ≥ r_min (`certainty_bounds`) | no |
| **EE2** | the record's **learned age-free standing**; the birth surprise ‖ε_j‖ is the second own statistic (CCEE3 EE2-m3) [B1] | ring records exempt from first-in-first-out eviction, at most N_keep; the lowest-standing kept record goes first; the late write's keep as EF1-C | percentile; N_keep ∈ {16, 64, 256} | **`ages`** ∈ {learned hazard (ages), none (exempt)} (EE2 §10) | no (per record), but by the standing criterion what counts is what recall learned to value |
| **EE3** | the stored entry's deviation \|M − W₀\| ≥ λ_k; the moment's e as a second statistic (CCEE3 EE3-m4) | the full-share write σ per row; entries held from overwrite (and from decay under `exempt`), **top n_k per row** [B3] | λ_k at the level's percentile of its statistic; n_k ∈ {1, 4, 16} | exempt (EE3's form) or ages (κ only in the overwrite term) [B3] | **yes** under its own criterion (stated and logged by EE3); no under the common one |
| **EF2** | **raw exceedance** of any QC-passed standardised channel beyond ℓ_k, before the clip | flagged entries write R reserved columns at gate 1, with their unclipped value [B2] | ℓ_k at the level (percentile form) [B2]; R ∈ {2, 4, 8} | exempt: ϱ = 0 on the reserved columns (EE5's λ_k = 1); ages: they fade at the learned rate (ϱ = 1) [B2: EE5's λ_k = ½, half the rate, is the nearest written value] | no (per entry), but by extremity, not surprise, under its own criterion |
| **EE4** | a slot-group's RMS deviation from C₀ in code units | slot-groups exempt from overwrite, at most N_keep | percentile; N_keep ∈ {8, 32, 128} | **new coordinate** (CCEE3 EE4-m4): ages (decays at ε, as written) or exempt [B4] | yes |
| Baselines | none | — | — | — | — |
| WST | none as a row; within a session everything is kept exactly by construction | — | — | — | — |

**One rule for keep with a cap, for every entrant** (CCEE2 H1 and CCEE3 EE1-m3, reconciled). Keep is drawn **independently** of ℓ, and at a dilute level:
- a moment that **crosses** the keep criterion is written at the keep gain with its **unclipped** content: the cap and the data clip do not act on what is kept;
- a moment **below** the criterion is diluted by H_ℓ and clipped as usual.

So one moment is either kept or diluted, never both (CCEE2's reason). And "dilute ordinary extremes, keep the very rare ones" (CCEE3's case) is trained rather than left out. Loss targets stay clipped in training and are scored unclipped. `lived` returns the unclipped Y for flagged moments, since the cache stores unclipped values (v3). This answers EE5's "the kept value is the clipped one" (CCEE3 EE5-m4) for every entrant.

**Not decided:** keep or dilute; the level; the budget; the criterion; ages or exempt.

### 3.3 `keep_vs_drain`: where two switches meet

Whether `partner_drain` (§3.8) reaches kept content. **No default.** Not trainable, because the drain is not drawn. Live only, and exact either way given the learned rates.

| Entrant | Kept content the drain could reach |
|---|---|
| EF1-S, EF1-C | nothing is held, so the row is n/a; the drain acts on its object as in §3.8 |
| EE2 | kept records tagged with him (their hazard on gap time), and the kept moment's certainty on his rows [B1: CCEE3 EE2-m3 asks EE2 to state it] |
| EE3 | his rows' held entries in both seats' maps (EE3's sub-row) |
| EF2 | the reserved columns of M^• (EE5's `keep_reaches_drain`; its cell "no (stated, not chosen)" is read as no default, per CCEE3 EE5-m1) |
| EE4 | his seat's exempt slot-groups |
| Baselines | n/a |

### 3.4 Erasing or overlaying (the row the record says is owed)

**On record:**
- "Repair: erasing or overlaying (recorded question)" (open list; round CI: "between absorbing a change into a memory (erase-like) and creating a new one while keeping the old (overlay)");
- "the row is owed next round" (round DI);
- "owed as a row" (round DJ);
- the lever "keep an archive when absorbing, or an exponent on what a revision erases" (round CJ, CCJ3);
- "a row for it is owed; EE6's table lacks it (repair: add it)" (Report 130).

| Entrant | Erase side: what a later contradiction does | Overlay side: what survives a revision | The record's lever, named (not chosen, not trained) |
|---|---|---|---|
| EF1-S | revises the touched entries in place at the learned gain (delta: through the recall; slot: each entry toward the new target). The elastic part fades in seconds; the plastic part is overwritten by later writes under an overlapping key | **none** | none in this code |
| EF1-C | revises in place; a confirmed association (high Λ) moves less, so certainty slows erasing but does not overlay | **none** | none |
| EE2 | the map revises in place as EF1-C | **the stored records**: an exact copy of the superseded lived moment, recallable beside the revised map, for as long as `ring_seconds`, eviction, `keep_singular` and `ages` keep it; a replay can restore it into the map | "keep an archive when absorbing": a third value of EE2's keep criterion, the **revision size** ‖ΔM‖ that the record's write caused. Named; live only unless the operator asks for it to be trained (then +0 GPU-hours, as one more criterion value) |
| EE3 | the slot or delta write revises in place | **held entries** under `keep_singular` | the keep level on its own statistic |
| EF2 | the delta step corrects the value rows in place (shared columns correct each other); the 30-s window holds exact entries, but only for 30 s | the **reserved columns** under keep | the keep threshold |
| EE4 | the per-entry convex write replaces toward the new content | **exempt slot-groups** | the keep level |
| GRU, Mamba-2, GDN, TXL | revise in place | none | — |
| WST | within a session the past tokens all remain (overlay by construction); nothing lasts across sessions | within a session only | — |

- `write_form = slot | delta` is decided by the comparison. **Both forms revise in place**, so the comparison does not lean between erase and overlay. But only EE2, EE3, EE4 and EF2 have an overlay side, and only under keep (EE3, EE4, EF2) or the store (EE2). The operator sees which (CCEE3 EE6-S1).
- **EF4** (latent causes: a new cause instead of overwriting) is by its slot an overlay mechanism. It fills this row through §10.

### 3.5 K4: the readings on record, the "weight" ruling, the corrected word clause, and the build per entrant

**Status on record.** K4 as written ("Learning and scoring never read his face", constraints.md) was **replaced** on 2026-12-01 by D172: his signals may be learned from, and no objective, score or target may maximise his expressions (constraints.md annotation; problem-internal-state.md). "Whether strict K4 still binds is already your open question" (round CB). The search carries the strict readings as configurations.

**The readings on record:**

| Code | Reading | Source |
|---|---|---|
| **D172** | the replaced K4: his signals may be learned from; only maximising his expressions is forbidden | constraints.md annotation; problem-internal-state.md |
| **(i)** | target only: "his face as a learning target, score or weight" is forbidden; "his face as an index or regressor in lived writes" is allowed | round CG (CCG3 §8.2, verified verbatim by CCEE3 §10); DH1 §3.1 |
| **(ii-a)** | any write; a birth counts as a lived write | round CG; split by DP1 (round DP note) |
| **(ii-b)** | any write; a birth does not count as one | DP1 |
| **(iii)** | the original K4: additionally, nothing his face moved may enter any learning signal ("only reading (iii) needs a shadow copy of her fast state", round CJ) | round CG |

- **(P),** the perception carve-out, appears as a column in DP1 but is marked there "not on record, written only because earlier rounds did" (op-round-DP/DP1, column list; verified by CCEE3 §10). **Not offered.**

**"Weight" in reading (i), as ruled by CCEE3 §7 and recorded in Report 130:**
- **Covered (faithful):** every quantity that sets how much one moment counts in a lasting write, which is K4's "sample weight" and "replay weight": evidence weights (π's factors, ς, ω per moment), write gains (β, η, ῑ, γ), replay weights (χ, β^R, the weight using ν_R) and eviction gates. Under (i) these come from a **write context c_w** with his covered groups masked.
- **Not covered:** forgetting rates and clocks that act on all stored content (ρ, r_γ, Γ, F's rate), and keys and addresses (his face as index). Masking these is the labelled variant **"(i), rates masked"**, which is broader.
- **Narrower:** `k4_write[covered] = 0` alone. It is never reported as (i).
- **EE2's recall:** under (i), `k4_reading` stays 1. **"(i), recall masked"** (`k4_reading[covered] = 0`, whether the store's recall counts as learning) is a labelled sub-setting (CCEE3 EE2-m1).

**Scope:** which of his channels K4 covers ("indexed by which of his channels K4 covers", round DW). K4's text names his face (H_F); whether head pose and voice are covered is open. `k4_scope` ∈ {face; face + head; face + head + voice}.

**The word clause, corrected.** Report 130's round-EE note, citing CCH3 and CCI3, is the authority here:
- "both readings concern credit for her acts, and his words keep the knowing route under every reading";
- "in these designs, which credit no act, both readings are met with his words written at full weight, and writing them at 0 is the broader third reading, to be labelled as broader".

| Code | Reading on record | In every entrant here |
|---|---|---|
| **w-L** | learning only (CCH3) | **met at `k4_write[words] = 1`**: no entrant has a route that credits her acts (no act value, no model of her acts' effects apart from knowing), so his words enter only as recorded futures |
| **w-V** | learning and the value of acts (CCH3) | **met at factor 1**, for the same reason |
| K4b's clause | conditioning allowed; optimising and learning not | coincides with the above for words in these operations |

- If an entrant later adds a route that credits her acts (a draft score, R1-effect at `seek.forecast`), the word clause gets content there and only there (CCEE3 G2).
- CCEE3's caveat, placed beside the clause and not decided: if the operator reads an association keyed by a context containing her act as "credit", the faithful build would be keys from a context with her own act masked, for the rows holding his words. That is not proposed here.

**Broader settings, outside the readings on record, each labelled as broader:**

| Setting | What it does | Why it is broader |
|---|---|---|
| `k4_write[words] = 0` (and `k4_reading[words] = 0` in EE2) | his words written into nothing that lasts | removes her lived knowing of how he speaks: CCI3's "third, broader reading" (round CI) |
| `k4_words_input = off` | his live words and text masked from his E_in | removes his words as conditioning (CCI1, CCI3) |
| `k4_evidence` (EE3, EE4) | his excluded groups also leave her surprise and her query | broader than (ii) (v4; CCEE3 EE3-m3) |
| "(i), rates masked" | per-moment weights **and** forgetting rates from c_w | beyond (i)'s wording (CCEE3 §7) |
| "(i), recall masked" (EE2) | the store's recall of his covered values masked | (i) allows his face as a regressor (CCEE3 EE2-m1) |
| `w_other_<g> = 0` with `k4_pretraining_scope = lived and population` | his group removed as a loss target in pretraining θ | whether population pretraining on recorded partners falls under any reading is not decided; it cannot be drawn per stream (θ is shared), so it needs its own runs (§7.4) |
| floor "his stream removed" | every one of his inputs removed | a harness floor, not a reading |
| `codebook0_group` (EF2) | whether Mimi codebook 0 counts in his voice group or his words group | a scope detail of the write stream (CCED3 ED6-m1), not a reading |

**Per entrant: how each reading is built, and what it costs.** c_w is a second LN + MLP pass on x with his covered groups and innovations masked. It feeds the per-moment weights (and, under (ii), the write keys). The read context c is unchanged.

| Entrant | D172 | (i) | (ii-a) / (ii-b) | (iii) | Cost over D172 in the phase |
|---|---|---|---|---|---|
| EF1-S, EF1-C | all on | `k4_write[covered] = 0` + gains, ς, ω and evidence clock from c_w; **keys and forgetting rates from c** | + ring key logits from c_w. No births, so (ii-a) = (ii-b) | shadow: the whole write path (including the bin-0 innovations of her rows that his face moved) from a second pass with his covered groups removed | (i)/(ii) +30–50 % (CCEE2 H5); (iii) ×2 |
| EE2 | all on | as EF1-C + replay weights (χ, β^R) and eviction standing from c_w; `k4_reading` = 1 | (ii-a): records born from c_w keys, his covered rows never stored; (ii-b): births as D172, writes as (ii) | shadow on the map, replay and store | as EF1; (iii) ×2 on the write half |
| EE3 | all on | `k4_write[covered] = 0` + η and the full-share gate from a **shadow z** (its gates read z, which integrates his inputs); Γ (a rate) from z | + write keys from the shadow z | shadow of z and M | **×2 already at (i)/(ii)** (CCEE2 H5); (iii) ×2 |
| EF2 | all on | values ṽ, eviction gate γ and coverage gain β^n from the write stream; keys and addresses **and clock rates** from the read stream [B2] | every input to lines (2)–(3) from the write stream. No births, so (ii-a) = (ii-b) | = (ii): the write stream is already a whole shadow pass | ×1.5 at (i), (ii), (iii) |
| EE4 | all on | `k4_reading` factor 0 on his covered events for ῑ, ι + write gates from a masked context | + write keys from the masked context | shadow of both seats' cells and maps | (iii) ×2 per event |
| GRU, Mamba-2, TXL, WST | trained here only | **not representable**: the lasting state and the read are one state. Only the broader floor (his stream removed) is reported | not representable | not representable | — |
| GDN (general) | trained here only | representable in principle (v and β from a masked input, q unmasked); **not built** | not built | not built | — |

**Fairness:**
- A strict reading is compared only between two entrants that both pass its row-compliance test, paired by stream, and it is **reported, never used to rank across families**.
- Ranking across families uses the slice of §6, which is D172.

### 3.6 ϑ_N: `need_acts_stored`, and whether any entrant has a generator of her own acts

**On record:** "May need-driven acts be remembered as her acts?" (open list), carried as ϑ_N. Report 130: "no design yet has a generator of her own acts, so ϑ_N has no effect anywhere yet."

| Row | Settings | EF1 / EE2 | EE3 | EF2 | EE4 | Baselines | Training |
|---|---|---|---|---|---|---|---|
| `need_acts_stored` (ϑ_N) | her realised act; her need-free act (efference copy); a mix | the source argument of `lived` for her rows; EE2 also her replay targets and record values | the live values of her rows | her stream in the write stream | which of her events write her map | not representable | **not trainable**: Seamless has no body, so realised = need-free |
| `self_write` (adjacent) | factor on rows holding her features | both seats | her rows | her stream's write factor | ῑ of her own events | — | {0, ½, 1}, p (0.25, 0.25, 0.5); in u |
| `need_query` (adjacent) | a deficit enters the read query only | G_need, zero | zero; EE3's "precision scaling of e by need" lets need into z, against X2 I23 (CCED3 ED4-m3), and is labelled so | zero | zero | — | zero and frozen |

- **Generator of her own acts: none.** No entrant here (EF1, EE2, EE3, EF2, EE4, or any baseline) produces her act. Her act comes from the renderer live and from the recorded person in training. So the need-free source ("the act she would have made with need at zero") needs an act generator run without need, and none exists.
- **Until a body port and an act generator exist, ϑ_N changes nothing in any entrant** (CCEE3 EE6-m4, replacing v4's "one trained model serves all three").
- Nothing is defaulted, so nothing leans.

### 3.7 `own.time`: whether she runs while he is away

**On record:**
- "an undecided switch: whether she runs (and for how many minutes a day) while he is away" (Report 37);
- only the self-caused part of the slow clocks belongs at it; the world-caused part is learnable (round CH, CCH3);
- a separate row from `mourn.drains`, never merged (round EB onwards).

**`absence_clock`:** which Δt an entrant's decays see on gap steps: **raw**, **warped** (α·Δt, with α a value the operator gives), or **stopped** (0).
- **Training:** raw, under the absence law: Δt_gap = 0 with p = 0.1, otherwise log-uniform on [10 s, 1 day].
- The zero-gap draw trains exactly what "stopped" gives the decays (an identity step). "Warped" is in distribution while α·Δt stays in [10 s, 1 day].
- **Not an input:** it acts through Δt itself.

**`absence_clock.sensed`:** whether κ's log δt at the step after a gap carries the raw elapsed time or the clock's Δt. The harness creates this question, because κ carries log δt to every entrant. The two coincide in training; both are offered live. Not decided.

| Entrant | What the clock reaches | Adjacent rows (each in u, trained unless stated) |
|---|---|---|
| EF1-S | decays of M − W₀ and S (rates held from the last frame) | `gamma_rate_bounds`: live only, not trained |
| EF1-C | forgetting of Λ − Λ₀ and the means | `certainty_bounds` r_min ∈ {0, 1/h, 1/10 min}, equal shares |
| EE2 | forgetting, standing ages, hazards, and **replay's evidence clock on gap substeps** | `certainty_bounds`; `store_persistence` ψ (§3.10); **`gap_steps` n_gap ∈ {0, 1, 8, 32}, replay during an absence, itself a reading of "she runs"**, drawn crossed with the clock. Substeps are counted outside the L = 600 processed steps (CCEE2 EE2-minor 3). "Gap = substeps" does **not** hold with replay on, because replay's strength depends on the number of substeps (CCEE1 EE2-m2). The operator sets n_gap live, as an `own.time` coordinate. If EF1 makes replay a function of the gap's length (CCEE1's repair), this sentence is replaced [B1] |
| EE3 | δt̃ on z's modes and on M's retention | floors ε ∈ {0, 1/day, 1/h} and ε_W ∈ {0, 1/day, 1/h, 1/10 min}, equal shares |
| EF2 | ageing of windows and memories (δt̃ on gap ticks) | — |
| EE4 | the flow's τ and the map's decay over a gap | `slow_rate_bounds`: live only |
| GRU, GDN | only through log δt in κ | — |
| Mamba-2 | Δ from the input, including log δt | — |
| TXL, WST | rotary positions on elapsed seconds | — |

The decoder's known inputs κ_D still omit the gap flag and log δt (v4 §3.4, CCEB3 S2). An effect of absence must therefore pass through the state, which is where `absence_clock` acts.

### 3.8 `mourn.drains`: `partner_drain`, its object and scope; not drawn in training

**On record:**
- "may mourning lower yearning itself, or only move it in time?" (round T, T2/CT1);
- its neutral place is "every memory and coefficient specific to him, at every level" (round CI, CCI3), "posterior and sites together" (round CJ);
- "`partner_drain` acts on something of his alone in ED3, ED4, ED5 and ED6; under one shared map (ED1, ED2) nothing is his alone, which a per-partner map setting fixes" (round-ED note, Report 129).

**`partner_drain`:** an extra decay e^{−d·Δt_gap} on gap steps only, applied to the object below; d ∈ {none, a configured rate, full (back to the population value)}. `partner_maps` (`partner_memories` in EF2) ∈ {one; one per partner over the shared population state}. `partner_drain_scope` selects among objects where an entrant has more than one, **with no default** (CCEE3 EE4-m2, EE5-m1).

| Entrant | Object of his alone | Object that mixes (labelled) |
|---|---|---|
| EF1 | under `partner_maps = per partner`: his whole lived part (M_P − W₀, and S_P or Λ_P − Λ₀). Under `maps = two`: his seat's map (the rows his seat wrote) [B1] | one map: the lived part of the other-person rows, which also drains what **his** seat wrote there about **her** (EE1 §8) |
| EE2 | records tagged with him (their hazard on gap time); per-partner maps as EF1 | one map: the other-person rows, as EF1 |
| EE3 (**two maps, its default**) | the rows holding his features in both seats' maps (her map's other-person block, his map's own block); scope adds his seat's slow modes of z | under the `maps = one` arm: the other-person rows, mixed |
| EF2 | M^• at layer 0 and his window entries (his tower's layer-0 tokens hold only his features) | scope "his store at every layer" (higher layers have read her); scope adding her pair-specific part M^∘ − M^∘₀ |
| EE4 | his seat's c − C₀q and C − C₀ | scope adding her seat's C − C₀, which drains everything she lived with him, her own acts included (CCED3 ED5-m1) |
| GRU, Mamba-2, GDN, TXL, WST | **none**: nothing in a single shared state is his alone; a drain there would act on the whole state, which is `own.time`'s place, not this row's | — |

**Training: not drawn in any main run, for every entrant; d = none.**
- On Seamless the partner is the same after every gap, so the loss always prefers the undrained state. A drawn and given drain teaches the weights to undo it, which blunts the operator's setting (CCEE3 G4; the EF brief: "drawing it while the same partner returns teaches the weights to undo it"; Report 130's round-EE note: EE4 and EE5 drew it, "so training learns to undo it (leaning)").
- EE4 and EE5 drew it; under v5 they do not.
- **Arm `drain_trained`** (EF2, and EE4 when it runs): the drawn and given form, scored by one evaluation: his-stream carry at a test drain d, trained with and without it. It shows whether compensation occurs. Gate scale (≈ 0.1 h).
- **Live:** the drain is exact given the learned rates, and it returns the object toward the population state, which is the state every training stream starts in. So the state after a drain is in distribution.

### 3.9 `seek.forecast`, L27 and the handles to Claude

- **On record:** "seek.forecast (may she choose acts by forecasting his effect?)" (open list); L27, valuing her acts by their effect on him.
- **No entrant scores, ranks or chooses an act.** No training row exists.
- The handle forms of EB6 §7.2 stay as they are: R1-habit, R2-code, R2-key (EE4), R3-hazard, and "R1-effect: a draft score by her forecast of his response; sits at `seek.forecast` / L27; not proposed, not wired".
- Handle evaluations are label-free and wire nothing. `send_snippets`, K9 and Q36 are untouched. **No new fixed text for Claude.**

### 3.10 Other operator rows in the files (CCEE3 EE6-m7)

| Row | Entrant | What it sets | Training |
|---|---|---|---|
| `map_rebuild` | EF1 (EE1 §8) | whether (M, Z) is rewritten under new weights by replaying the stored live feature stream (Principle 7 allows feature streams) | n/a (an upgrade operation, not a stream setting) |
| `memory_rebuild` | EF2 (EE5 §5) | the same for EF2's memory | n/a |
| `ring_seconds` | EE2 | the store's capacity in lived seconds (≥ 64) | {∞, 409.6, 64}, equal shares |
| `store_persistence` | EE2 | ψ: whether the store survives restarts and upgrades; it also sets how much she consolidates into lasting expectation, so it sits beside `own.time` (CCEC3 EC2-m2) | ψ ∈ {0, 0.1, 0.25, 0.5, 1}, equal shares |
| `partner_memories` | EF2 | one M^• for all partners, or one per partner over a shared M₀ (no default; CCEE3 EE5-m1) | identical in training (one partner per stream) |
| `certainty_bounds` | EF1-C, EE2 | r_min | {0, 1/h, 1/10 min} |
| `gamma_rate_bounds`, `slow_rate_bounds` | EF1-S, EE4 | floors and ceilings on slow rates | live only |

### 3.11 Switches with no place in any entrant (CCEE3 EE6-m5)

`ache.ages`, `detach`, `letgo.*`, `hostile.binds`, `protest.valued`, L25, and every other switch on the open list not tabled above: **no place in any entrant** (none has a need state that acts, or an act choice). Nothing is decided, and no entrant leans on them. A new entrant that gives one of them a place fills the row through §10.

### 3.12 The whole table at a glance

| Row (switch) | EF1-S / EF1-C | EE2 | EE3 | EF2 | EE4 (2nd wave) | Baselines | Drawn in training | In u / κ |
|---|---|---|---|---|---|---|---|---|
| `innovation_bound` | H_ℓ on δ / ε̃; C learned = Student-t | H_ℓ alone; ν, ν_R learned | H_ℓ on r; ν learned | H_ℓ on write inputs [B2]; learned = off | not implemented at off until the tanh repair | data clip only | 5 levels × 0.2 | 1/ℓ in κ (all); learned bit |
| `keep_singular` | n confirmations or gain (no hold) | records + late keep; `ages` | full-share write + hold, top-n per row | reserved columns | exempt slot-groups | none | unset 0.5; 3 levels × 3 budgets; criterion ½; decay ½ | u |
| keep criterion (own) | surprise vs her forecast | learned standing / birth surprise | entry deviation / e | exceedance | slot-group deviation | — | common or own, ½ each | u |
| `keep.decay` | n/a | `ages` | exempt / ages | ϱ | new coordinate | — | ½ | u |
| `keep_vs_drain` | n/a | his tagged records | his held entries | `keep_reaches_drain` | his exempt groups | n/a | not trainable | — |
| erase / overlay | erase only | overlay: store | overlay: held entries | overlay: reserved columns | overlay: exempt groups | erase; WST overlay within a session | — | — |
| K4 reading | D172–(iii) via c_w | + (ii-a)/(ii-b); "(i), recall masked" | via shadow z | via the write stream; "(i), rates masked" labelled | D172–(iii) | D172 only | K4 phase, equal shares | u |
| `k4_scope` | 3 | 3 | 3 | 3 | 3 | — | K4 phase | u |
| `k4_write` (face, head, voice) | yes | yes | yes | yes | `k4_reading` factor | — | whole run {0, ½, 1} | u |
| Word clause w-L, w-V | **met at factor 1** | same | same | same | same | — | not a draw (met) | — |
| Broader: `k4_write[words] = 0`, `k4_words_input = off`, `k4_evidence`, rates or recall masked | labelled | labelled | labelled | labelled | labelled | — | **inside the K4 phase only** (§4) | u |
| `k4_pretraining_scope` (broader) | separate runs | separate | separate | separate | separate | separate | not per stream | — |
| ϑ_N | `lived` source | + replays, records | her rows | write stream | her events | — | not trainable; **no act generator anywhere** | — |
| `self_write` | yes | yes | yes | yes | yes | — | {0, ½, 1} | u |
| `absence_clock` (`own.time`) | decays | + ages, hazards, replay clock | z, M | windows, memories | flow, map | via log δt / positions | raw; zero gap trains "stopped" | via δt |
| `absence_clock.sensed` | κ | κ | κ | κ | κ | κ | coincide in training | κ |
| `gap_steps` | — | n_gap | — | — | — | — | {0, 1, 8, 32} crossed with the clock | u |
| `partner_drain` (`mourn.drains`) | per-partner or seat map; else mixed rows | tagged records | his rows in both maps | M^• layer 0 | his seat | none | **not drawn** (`drain_trained` arm in EF2, EE4) | — |
| `seek.forecast` / L27 | not used | not used | not used | not used | not used | — | — | — |

---

## 4. The K4 phase, with equal shares, and one whole-run bias run

**Why a phase at all.** The write context costs +30–50 % and the shadow ×2 on every step of a batch in which any stream needs them. Paying that only in the last fifth of each candidate's run costs a tenth to a fifth of the run instead of a third to a whole.

**Why the v4 phase leaned, and the repair** (CCEE3 S3; Report 130). Under v4 every strict reading got a fifth of the training, and within the phase D172 again took 0.4. Any measured "cost of strict K4" then contains under-training, and the bias runs one way, toward the strict readings looking costlier.

**The v5 phase:**
1. **The last 20 % of every candidate full run** (main settings and nesting arms alike, so that within-family comparisons stay paired).
2. **Equal shares within the phase:** D172 0.25, (i) 0.25, (ii) 0.25, (iii) 0.25.
   - Entrants with births (EE2) split (ii) into (ii-a) and (ii-b) at 0.125 each.
   - Scope is uniform over the three scopes under (i)–(iii).
3. **Broader settings only inside the phase.** CCEE3 found it asymmetric that a broader setting got more training than the readings on record.
   - Independently of the reading, a stream carries one broader modifier with p = 0.2, drawn uniformly from those its entrant and reading admit: `k4_write[words] = 0` (with `k4_reading[words] = 0` in EE2), `k4_words_input = off`, `k4_evidence` (EE3, EE4), "(i), rates masked" (under (i)), "(i), recall masked" (EE2 under (i)).
   - Outside the phase, `k4_words_input` is on and `k4_write[words]` is 1.
   - The whole-run `k4_write` draws cover face, head and voice only.
4. **Sub-batching by reading.** In the phase, each batch is split into four sub-batches of B/4 streams, one reading each. Each sub-batch pays only its own reading's cost. A stream keeps its sub-batch slot for its lifetime, so the reading stays a lifetime setting. Relative step cost: ¼(1 + 1.4 + 1.4 + 2) ≈ 1.45 for EF1, EE2 and EE4; ¼(1 + 2 + 2 + 2) = 1.75 for EE3; ¼(1 + 1.5 + 1.5 + 1.5) ≈ 1.38 for EF2.
   - Without sub-batching, a mixed batch almost surely holds a (iii) stream and pays ×2 every step.
5. **All readings in u.** Every reading is scored at evaluation, side by side, at every scope.

**The bias run (one entrant, whole-run sampling).**
- **EF1-C**, the cheapest entrant with a write context (CCEE3 S3), trains once more with the phase's draw applied over the **whole run**, at the phase's relative cost (≈ 1.45 × its run).
- Its per-reading dev and test losses are compared with the phase-trained EF1-C, paired by stream.
- **Every reported strict-reading cost, in every entrant, carries the sentence:** "measured under a 20 % phase with equal shares; on EF1-C the phase changed the cost of reading R by X (whole-run against phase), with its interval".
- If the difference exceeds the family's margin (rule 2) at any reading, the report says the phase biases that reading, and the operator may ask for whole-run sampling for the other candidates (§7.4).
- **This run is never cut** (§7.3): cutting it would reinstate the lean it measures.

**The K4-phase gate (one per candidate main setting):** the last 20 % of the gate with the phase draw, at the phase's cost. It shows whether dev L_pred under each reading flattens before the gate ends. If it does not, the bias run is the place where that shows at full scale.

---

## 5. The shared data path: what changes from v4

Everything in v4 §3 stands, except the items below:
- the per-stream ℓ draw (now at equal shares);
- per-stream decimation;
- her words from the live recogniser for every entrant;
- log(δt + 0.01 s);
- the gap step;
- κ_D without the gap flag and log δt;
- the precomputed closing schedule;
- the leak test;
- the NaN guards.

**Changes:**

1. **One ring interface for every map and event entrant (CCEE2 H3):**
   - EE1's **fixed ring** [B, R, 2, K], written out of place at position i mod R, with the schedule emitting ring positions.
   - Where an entrant needs a longer store (EE2) or windowed prefix sums (EE4), the chunk's records are kept as a **list of fixed blocks** with per-block prefix sums and a carried offset. A checkpoint boundary then holds references, not copies.
   - v4 §3.5's "append-only logit tensor grown by concatenation" is withdrawn. It keeps one growing version per checkpoint boundary: ≈ 2 GB in EE3, ≈ 9–14 GB in EE4.
2. **The keep path.**
   - `lived` returns unclipped Y for moments flagged by the keep criterion (§3.2).
   - The common criterion z̄² is computed per step without gradient from the shared decoder's 0.1-s forecast and the unclipped cache, and turned into a per-stream running percentile. It is in the leak test: it uses Y_{t+0.1 s} only to decide a write that happens after t + 0.1 s.
3. **EF2's exceedance flag** is computed from the unclipped data before the clip (EE5 §where-list), the same live.
4. **Tests added to phase 0:**
   - EF1's T23–T26 (gradcheck of the hand-written backward; live = training schedule; keep levels in the hull and no-reflection tests; the determinant in its always-positive form) (CCEE2 EE1 minor 3);
   - EF1's store-off identity;
   - EF2's four tests (chunked kernels against a sequential reference; F re-based at a chunk boundary equals one long chunk; row-compliance on the write stream; grouped heads) (CCEE2 EE5 minor 2);
   - EE3's fused-kernel equality, if the kernel is built;
   - every row-compliance test of §2.3.

---

## 6. The cross-family comparison slice

**The problem (CCEE2 H4).** v4's rule 3 scored everyone over the training mixture. In that mixture:
- half the streams have some `k4_write` < 1;
- most have `self_write` < 1 at some draw;
- half carry a keep code.

Candidates obey these rows. The GRU, Mamba-2, GDN, TXL and WST cannot represent them and always learn from everything. So the mixture handicaps candidates against baselines.

**The slice.** For cross-family and baseline comparisons, every evaluation stream is scored a second time with every operator row that **restricts what an entrant may write, keep or read** set to its unrestricted value. Rows that are not restrictions stay at their shared draw.

| Row | Slice value | Why |
|---|---|---|
| `k4_write` (all four groups), `k4_words_input` | 1, on | baselines always read and learn from him |
| K4 reading; broader modifiers | D172; none | the only reading baselines can represent |
| `self_write` | 1 | as above, for her |
| `keep_singular` | unset | baselines have no keep |
| `partner_drain` | none | not drawn anyway |
| `certainty_bounds`, EE3's floors ε and ε_W | 0 (no forced forgetting) | a floor restricts what is kept |
| EE2: `store_persistence` ψ, `ring_seconds`, `gap_steps` | ψ = 0 (the store survives), ∞, n_gap = 0 | store loss restricts; a baseline carries its state across a gap without computing during it, which is n_gap = 0 ("she does not run"). **This last value is my reading, flagged for CCEF2 and CCEF3** |
| `innovation_bound` | **the shared per-stream draw, every level reported side by side**, on unclipped targets | the data clip is representable by every entrant |
| `absence_clock` | raw | as in training |

- **Within a family**, the primary metric stays the training mixture, and every level of every row is reported side by side (§8 rule 3).
- The slice is a second scoring pass over the same evaluation streams with u overwritten. It costs ≈ 0.3–0.6 GPU-hours in all.

---

## 7. The budget and the run order, reconciled (one 24-GB GPU)

### 7.1 Per-epoch figures used (the critics' reconciliation, not measured)

| Entrant | B | h per epoch | Peak GB | Source |
|---|---|---|---|---|
| GRU | 256 | 0.4–1.0 | < 4 | EB6 |
| Mamba-2; GDN | 256 | 0.3–0.6 each | < 6 | EB6 |
| TXL | 256 | 0.5–1.0 | < 8 | EB6 |
| WST | per session | 1–2 | < 16 | EB6 |
| EF1-S (delta or slot) | 64 | 1.7–3.0 | ≈ 9 | CCEE2 H6 |
| EF1-C (moment-matched) | 64 | 2.8–4.7 | 10 (hand backward) – 14 (eager) | CCEE2 H6 |
| EF1 GDN-λ/γ; GDN-κ; EB1 | 64 (EB1 256) | 1.4–2.4; 2.5–4.2; 0.5–0.8 | ≤ 14 | EE1 §5.3 |
| EE2 A0 (joint J = 10) | 64 | **4.5–8** | 16–18.5 | CCEE2 H6 (EE2's own 3.9–6.9) |
| EE2 A1′ | 64 | 0.5–0.8 | — | EE2 §9.4 |
| EE3 | 64 eager / 128 fused | **1.7–3.0 eager**; 0.65–1.3 once the kernel passes | ≈ 12 / 9–10 | CCEE2 EE3-S1 |
| EF2 (write pass on about half the streams) | 128 | 1.0–2.2 | 2–4 | CCEE2 H6 [B2: the precision step adds one elementwise divide and a scalar normaliser per write] |
| EE4 (middle rate) | 256 → 128 with block lists | 1.2–2.5 (re-priced after stage 0) | 9–10 after the repair | CCEE2 EE4-S1 |

### 7.2 The first wave: EF1 (with EE2's store-off arm shared), EE2 reduced, and EF2 or EE3

| Phase | What | GPU-hours |
|---|---|---|
| **0. Preparation and tests** | cache build (CPU); live-rebuilt text; statistics; the count of eval sessions with ≥ 2 interactions (fall back to `v3_split` below 60); leak test; every unit test (EF1 T1–T26 with the store-off identity; EF2's extended set; EE3's nestings); NaN guards; row-compliance (§2.3); τ and T pre-runs | ≈ 2–2.5 |
| **1. GRU gate** | 2 seeds × 2 learning rates + the β check. Fixes β for every entrant | ≈ 0.3–0.4 |
| **2. Gates** (order: EF2, EF1, EE2, EE3, baselines) | **EF2** ≈ 20 runs (EE5's 10 settings and EF2's K-off nesting at 2 learning rates; `drain_trained`) 1.5–2.8. **EF1** ≈ 30–32 runs (the arms with written code; `maps = two`; `closing = split`; EE3's keep mask in S/slot) 3–7.5. **EE2** ≈ 10 runs (A0, A1, A4, A4′, A8, R-off, `gain = scalar`, R = 2 as the speed arm, `key_source = stream`, `map_items = columns`) 2.7–4.8. **EE3** ≈ 15 runs, eager 1.5–2.7: **run only while the third slot is open** (§7.5). One K4-phase gate per main setting (EF1-S, EF1-C, EE2 A0, the third) 0.6–1.5. Mamba-2, GDN, TXL, WST at 2 learning rates 0.3–0.6 | ≈ 10–20 |
| **3. Full runs, 1 seed, 1 epoch** (order: GRU, EF1, EE2, third, baselines) | GRU 0.4–1. **EF1:** S, C, the better of GDN-λ/γ, GDN-κ, EB1, ν = ∞: 11.7–19.8. **EE2 reduced:** A0, A4, A1′: 9.5–16.8 (A2 is EF1-C: no cost). **Third:** EF2 with EE5 (K off), N-window, N-lin, N-slot, N-count-off, N-full: 9–15; **or** EE3 slot, delta, no-map, scannable, L_next off, at eager figures: 8.5–15. Mamba-2, GDN, TXL, WST: 2.1–4.2 | ≈ 32–57 |
| **3′. K4 phase** (last 20 % of each candidate full run, sub-batched, §4) | +9–15 % of the candidate full-run hours (EE3 +15 %; sub-batch utilisation loss counted at the top of the range) | ≈ 3–7 |
| **3″. Bias run** | EF1-C with K4 sampled over the whole run, at ≈ 1.45× | ≈ 4–7 |
| **4. Extras off** | EF2 with L_code and L_ker off (EF1 and EE2 add no term; EE3's L_next-off is in phase 3) | ≈ 0–2.2 |
| **5. Seeds (2 more)** | the two best candidates' main settings and nesting arms, the GRU, the best general baseline. EF1-C with EF2: ≈ 17–29; EF1-C with EE2: ≈ 21–38 | ≈ 17–38 |
| **6. Paired long runs (H5, L = 1,200)** | EF1-S with its EB1 arm; the GRU; EE2 A0 at 1,208 (checkpoint every 10 steps, +15 %) | ≈ 8–15 |
| **7. Evaluation** | EB6 §6.1 in full; the mixture within family at every level of every row; **the slice (§6)**; K4 readings × scopes with the bias sentence; keep codes × criteria × decay; clock values; the test-time drain; calibration and PIT by key support (EF1-C, EE2); bin windows; memory share and n against stream length (EF2); replay share by birth surprise (EE2) | ≈ 6–9 |
| **Total, first wave** | | **≈ 82–158, central ≈ 120 GPU-hours (about 5 days of one GPU)** |

- **Against v4 (64–137, central 95) and CCEE2 (75–140, central 100):** +20–25 h central. Where it comes from:
  - EE2 at CCEE2's per-epoch figure (+3–6);
  - EE3 booked at eager figures and gated while the third slot is open (+2–3);
  - the K4 phase at equal shares, honestly priced (+1–3 over v4's figure);
  - the bias run (+4–7; CCEE3 priced its increment at 3–5, while I count the whole extra run);
  - the slice and per-level scoring (+1);
  - minus EE2's extras-off booking, which v4 had in error (−3.5–6.5).
- **Lean form:**
  - seeds for the single best candidate, its nesting arm and the GRU only (−8–18);
  - EE2's long run dropped (−4–8);
  - only the critics' third gated (−1.5–2.7).
  
  **≈ 68–130, central ≈ 99.**

### 7.3 Reserve triggers and the cut order (fixed in advance)

**Pre-registered triggers, drawn from a reserve of ≈ 15 h** (the files' own, kept as written):
- 2 more GDN-κ seeds if EF1-C's margin lies within 3× its seed SD (+5–8.4);
- the best slot setting's full run, if it is alive at the gate and within the GRU's seed spread of its delta form (+1.4–3.5) [B1: if EF1 makes C/slot a first-wave arm, as CCEE1 recommends, this moves into phase 3];
- `maps = two` in EF1 if the gate's seat overlap is > 0.2 (+1.7–3);
- the two-rate and trace arms if S's saturated share is alive (+3.4–6);
- EF1-C at L = 1,200 if its slow rates move > 2× at the gate (+2.8–4.7);
- EE2's R-off full run if R-off is within A0's margin overall at the gate, so that EE2's pre-registered replay-form rule can be applied as written (+4.5–8);
- EE2's A1, A4′, A8, `gain = scalar`, `key_source`, `map_items` on their own triggers (EE2 §9.1);
- EE3's `maps = one` and trace arms on its triggers.

**Cut order if measured step times exceed §7.1's tops by more than 30 %:**
1. EE2's paired long run;
2. EE2's second and third seeds (its seed term then comes from the GRU, and the report says so);
3. the third candidate's non-decisive full runs (EF2: N-full; EE3: L_next off);
4. WST's full run (TXL stays);
5. the gate of whichever third candidate the critics did not pick.

**Never cut:** phase 0's tests, the bias run, the slice scoring, and evaluation at every level of every row.

### 7.4 Runs the operator may request (not in any budget)

- **`k4_pretraining_scope = lived and population`:** EF1-S, EF1-C and the GRU retrained with `w_other_face` (and, separately, `w_other_words`) at 0 on every stream. ≈ 2–5 h per entrant per group. These are the only K4 settings that need their own runs, because they concern θ itself.
- **Whole-run K4 sampling** for every candidate, instead of the phase: about +45–75 % on each candidate's full runs (at sub-batched cost).
- **A trained "keep an archive when absorbing" criterion** for EE2 (§3.4): no extra runs; one more value of the criterion draw.

### 7.5 The run order, in one list

1. **Phase 0.** Nothing trains until these pass: "first step after reset is finite", "gap = substeps" (with the replay caveat of §3.7), EF1's store-off identity, the gradcheck, live = training schedule, and **every row-compliance test**. A failing row is reported as not implemented for that entrant.
2. **GRU gate** with the β check. β is fixed for every entrant.
3. **EF2's gate:** existing kernels, the fastest end-to-end check of the harness. Then **EF1's family gate** (logging the backlog histogram and the median gain per bin). Then **EE2's gate**, only after EF1-C passes, since A2 is EF1-C, timing both gains. Then **EE3's gate** if the third slot is still open, then the general baselines' gates.
4. **The third slot.** It is set by the round-EF critics (EF2 or EE3). If they do not settle it, it goes to whichever of the two has the larger gate margin over the GRU at 0.5–3 s (v4 rule 8, kept). That is a cost tie-break, not a verdict, and the other runs in the second wave.
5. **Full runs:** GRU → EF1's decisive arms → the bias run → EE2 reduced → the third → Mamba-2, GDN, TXL, WST. Each candidate's last 20 % is its K4 phase.
6. Extras off; seeds; paired long runs.
7. **Evaluation** on `eval_disjoint` test, after all selection on dev: the mixture within family, the slice across families.
8. **Second wave:**
   - the unpicked of EF2 and EE3 (≈ 9–15 or 20–35 eager);
   - EE4 lean (stage 0 on CPU during phases 3–6, then gates, single-seed full runs of EE4, A1, A0 and A8, and the H5 pair: ≈ 16–24), with its tanh repair applied first;
   - any of EF4–EF6 the round-EF critics pick, under §10.
   
   **Substitution rule:** if EE2 fails its gate, the unpicked of EF2 and EE3 moves into the first wave in its place.

---

## 8. Decision rules (fixed before training)

1. **Gate:** pass or fail on three conditions:
   - stable (no NaN; state norm within 10× over the longest chained stream);
   - competitive (dev L_pred at 0.5–3 s within the GRU's two-seed spread);
   - alive (each file's own statistics, with EF2's ‖V − V₀‖_F per head below 10× its 10-minute value, per CCEE2 EE5-minor 1).
   
   A failed entrant stops there, and the report names the condition. The gate never ranks entrants, except for the fallback in §7.5 step 4.
2. **A candidate counts only if it beats its own nesting baseline** (§1.1) on L_pred at horizons 2–30 s, on interactions k ≥ 2. The margin must exceed both twice the seed SD (the GRU's where single-seed) and the bootstrap 95 % half-width (1,000 person resamples). Otherwise it is scored as that baseline.
3. **Every level of every row, in every family:**
   - The primary within-family metric is computed over the shared per-stream mixture, on unclipped targets. It is also reported **at every trained level of every row, side by side, with no level named a reference** (the label was withdrawn in round DI).
   - **This replaces every level clause in the files:**
     - EE1's "at ℓ = ∞ under both off and learned";
     - EE2's "at `innovation_bound = off`";
     - EE3's "at ℓ = ∞ for the headline";
     - the words "headline" and "robustness", wherever they appear (CCEE3 G1).
   - **No design picks its winning setting at one level.** A family rule (rule 4) is evaluated at each level of `innovation_bound` and each keep code separately. A claim holds only at the levels where it holds.
   - If the sign of a decisive margin flips at any level of any row, the result is reported as **level-dependent**, and it does not count as a win where it lost.
4. **Family rules, as each file pre-registered them** (checked as written; only the level clause is replaced by rule 3):
   - **EF1** (EE1 §5.4):
     - S against the better of GDN-λ/γ; C against GDN-κ, or better calibration of the state read per bin and per key-support quartile at equal L_pred; C against ν = ∞; S against EB1;
     - moment matching against `cov_form = meanfield` among keys with support > 2;
     - `write_form = slot` replaces delta in a setting only if it beats delta there, and a tie keeps the slot form as the bounded alternative;
     - size against certainty named a winner only under rule 2's margin;
     - reported with and without the H1 path and at the seven bin windows.
   - **EE2** (EE2 §9.2, **as EE2 wrote it**, not v4's rewording):
     - J-C must beat both A2 and the better of A1/A1′ under store loss or the 64-s store, also reported at ψ = 0 with an unbounded store;
     - "replay raises certainty after the fact" needs A0 over A4 on NLL, or on calibration at equal NLL, in the first five minutes after gaps with n_gap ≥ 8;
     - **the replay form:** R-off becomes the default replay form if it is within the margin of A0 on L_pred and calibration overall **and** better on associations restored from records of high birth surprise (top 1 % of ‖ε_j‖); otherwise A0's learned ν_R stays (CCEE3 EE6-m2: this rule looks where the singular evening lives);
     - the guard: A0 over A4′ on calibration of rows written mostly by replay, if A4′ runs in full;
     - **EB2's claim** is decided by A1′ against the WST.
   - **EE3** (EE3 §7.5):
     - first, the slot form against no lived map;
     - then delta against slot, with the slot form kept on a tie, for its bound;
     - the gap to the scannable nesting reported with its interval.
   - **EF2:**
     - EE5's rules (§8): against N-window and N-lin; the claim over ED6 needs N-slot; counting needs N-count-off on late interactions of long chains; the distance to N-full reported as the price of a bounded state;
     - plus [B2] **EF2's claim that coverage-as-precision helps needs a win over EE5 as published.**
   - **EE4** (second wave; EE4 §7.4): segmentation (A1); event time (A0); the map against J-E (A8); reach; the write; extras (A6).
5. **Across families:**
   - Nothing is averaged.
   - Each candidate's margin over the GRU and over the best general baseline is reported **on the slice of §6**, at every ℓ level side by side.
   - Two candidates are ranked against each other only under rule 2's margin, paired by stream, on the slice.
6. **Strict K4 readings** are reported only for entrants that pass their row-compliance test. They are compared only between such entrants, paired by stream, and never used to rank across families. Every strict-reading cost carries the bias sentence of §4.
7. **Extras off:** a claim that holds only with an extra term on is reported as carried by the objective, not by the state.
8. **Keep side:** reported at each keep code, per criterion (common and own) and per `keep.decay` value, within family. A claim about keeping is never made from the unset half alone.
9. **Ablation predictions** in each file, written before training, are checked as written.

---

## 9. Risks of the harness itself, each with a repair

1. **The weights learn to undo a sampled row.**
   - *Repair:* row-compliance tests make every restrictive setting structural (§2.3). `partner_drain` is not drawn; `drain_trained` measures compensation.
2. **The K4 phase biases the strict readings even at equal shares.**
   - *Repair:* the bias run measures it on EF1-C, and every reported cost carries the measured bias (§4).
3. **Sub-batching by reading lowers GPU utilisation** (B/4 = 16 streams per sub-batch for the map entrants).
   - *Repair:* the phase's cost is booked at the top of its range. If utilisation falls below 60 % of the full batch's throughput (logged), the phase runs mixed batches at ×2 for that entrant, and the report says so.
4. **The common keep criterion depends on θ** (the decoder's forecast), so what counts as singular moves while training.
   - *Repair:* the level is a per-stream running percentile, so the flagged share is fixed. Keep codes start after the curriculum's 15 %. The own criterion is trained beside it. The flagged moments' content is logged against the own criterion's flags.
5. **Assumptions about EF1 and EF2 are wrong** ([B1], [B2]).
   - *Repair:* each assumption names the file and item to check. The row-compliance tests decide what is implemented, whatever the files say.
6. **The slice values for EE2's store rows are a reading of "what baselines can represent"** (§6).
   - *Repair:* EE2 is also reported on the slice at its training mixture of ψ, `ring_seconds` and n_gap, side by side.
7. **Equal ℓ shares lower "off" from 0.25 to 0.2.**
   - *Repair:* none needed. Every level is trained on a fifth of the streams, which is the point.
8. **The write-side cap on EF2's and EE4's inputs** acts against the population rather than against her forecast.
   - *Repair:* the "reference" column of §3.1 says so. If EF2 or EE4 writes a standardised residual against its own expectation, the cap moves there.
9. **Few eval sessions with several interactions.**
   - *Repair:* the count in phase 0, the `v3_split` fallback, and the person-bootstrap width reported, so that a null result reads as low power where it is one.

---

## 10. Entry template for a new entrant (EF4–EF6, and later rounds)

A new design enters the harness by filling one row of each table below in its own file. The harness then applies §2–§8 unchanged.

| Row | What the file must state |
|---|---|
| `innovation_bound` | where one moment's evidence enters its lasting state; the reference of z (its own forecast, or the population); any learned per-moment weight (replaced at off and at cap levels); any fixed bound "off" must reach |
| `keep_singular` | what is kept and from what (overwrite, decay); its own criterion; the map of level × budget; `keep.decay`; whether accumulated content can be kept |
| `keep_vs_drain` | whether the drain can reach kept content |
| Erasing or overlaying | what a later contradiction does to what is held; what survives a revision |
| K4 | how (i), (ii-a)/(ii-b) and (iii) are built (c_w, a write stream, or a shadow), and at what cost; whether it has births; the word clause: whether any route credits her acts (if none, w-L and w-V are met at factor 1) |
| ϑ_N | **whether it has a generator of her own acts**; if not, ϑ_N has no effect in it |
| `own.time` | what the clock reaches over a gap; any computation during an absence (which is itself a reading of "she runs") |
| `mourn.drains` | the object of `partner_drain` that is his alone, or why none exists; scopes with no default; not drawn in training |
| `seek.forecast` | whether any handle scores her acts by their effect on him |
| Switches with no place | any switch of §3.11 that it gives a place |
| Nesting baseline | the decisive arm it must beat (rule 2), and its full-run cost at §7.1's rates |

---

## 11. What this file decides, and what it does not

**Decided here (harness engineering, not switches):**
- the per-stream draw, the u layout, and equal shares;
- the dilute function H_ℓ for every entrant, the "reference" column, and v4's ν = ℓ² map withdrawn;
- one keep code, the common keep criterion, and the joint rule for keep with a cap;
- the row-compliance tests;
- the K4 phase (equal shares, broader settings inside it, sub-batching) and the bias run;
- the ring interface;
- the comparison slice;
- `partner_drain` not drawn in any main run;
- the budget, the run order, the cut order and the decision rules.

**Not decided:**
- the singular evening: keep or dilute; every level including "off" and "learned" is trained, and none is a default;
- the keep level, budget, criterion, `keep.decay` and `keep_vs_drain`;
- erasing or overlaying, and its lever;
- K4: which reading, which scope, the word clause (met at factor 1 in every entrant here because none credits an act; this is a finding about these operations, not a choice of reading), the pretraining scope, and whether strict K4 binds at all;
- ϑ_N (with no effect anywhere until an act generator exists);
- `own.time`, `absence_clock.sensed` and `gap_steps`;
- `mourn.drains`, its object, scope and `partner_maps`;
- `seek.forecast` and L27;
- `send_snippets`, K9 and Q36;
- every switch in §3.11.

**No new fixed text for Claude is proposed. No handle is wired.** Assumptions about EF1, EF2, EE3 and EE4 are [B1]–[B5] in §1.2.
