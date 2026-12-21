# EE6: harness v4. One configuration table for every entrant, the shared data path, the budget and the run order

Designer EE6, round EE, 2026-12-21. Slot: **harness v4, a specification** (op-round-EE/00-brief.md, EE6 row). It is not an operation, so the three-equation rule does not apply. Every other rule does: nothing named in a mechanism, nothing derived by hand about behaviour, **no operator switch decided**, **no new fixed text for Claude**, no experiments.

**Read:** op-round-EE/00-brief.md; problem-core-operation.md (both operator decisions, especially 2026-12-21); brief.md (Principles); report.md's open-questions list (lines on K4, ϑ_N, `own.time`, `mourn.drains`, the singular evening, `seek.forecast`, from Report 24 to Report 129) and Reports 127–129; constraints.md (K4, K4b and the 2026-12-01 annotation); problem-internal-state.md and results/operator-decisions-2026-12-01.md (K4 replaced by D172); op-round-DH/DH1 §3.1 and op-round-DP/DP1 (where the K4 readings are written out, as cited by the record); EB6 and critic-CCEB1..3; op-round-EC/00-brief.md (harness v2); op-round-ED/00-brief.md (harness v3); ED1–ED6 in full where they configure, train or budget, and critic-CCED1..3; training/data/README.md and loader.py for shapes only. **No data was opened. Nothing was trained, simulated or run. There was no private check.** Every GPU-hour figure below is arithmetic from the designs' and critics' stated shapes and step times, not a measurement.

**EE1–EE5 are being written in parallel.** I write against ED1–ED6 **as the EE brief says they will be repaired**. Each place where I assume the shape of a repair is marked **[assumed]** and collected in §1.2, so the critics can check each one against the EE file it concerns.

---

## 0. What harness v4 adds, in one list

1. **One configuration table (§2)** for EE1–EE5 and every baseline: for each operator row, what each setting does in each entrant, how it is drawn in training, and whether it is given as an input. Rows: the singular evening (`innovation_bound`, levels including "off"), `keep_singular`, K4 (readings on record, its scope, its word clause, and every broader setting labelled as broader), ϑ_N (`need_acts_stored`, with `self_write` and `need_query` beside it), `own.time` (`absence_clock`), `mourn.drains` (`partner_drain`, its object and scope, `partner_maps`), `seek.forecast` and the handles.
2. **One rule for drawing and giving rows (§2.1):** one per-stream draw from one data seed for every entrant; one input vector u; row-compliance unit tests that check each restrictive setting holds exactly, by construction.
3. **The operator's value replaces any learned bound (§2.2):** "off" at the singular evening sets every learned confirmation, replay or Student-t weight to its neutral value (ν = ∞), for every writer (CCED3 G1). "Learned" is its own trained level, never a default.
4. **The shared data path (§3):** one clip draw owned by the harness (CCED2 G1); decimation drawn per stream (CCED2 G2); her words and text from the live recogniser for every entrant (CCED2 G7); log(δt + 0.01 s) at a zero gap (CCED2 G8); the closing schedule and lived targets precomputed per chunk outside autograd (CCED2 G3); the gap flag and log δt removed from the decoder's known inputs (CCEB3 S2).
5. **One gate-cost rule (§5)** (CCED2 G9), the **GPU-hour budget and run order on one 24-GB GPU (§6)**, and **the decision rules, fixed in advance (§7)**.

Nothing here changes an entrant's equations.

---

## 1. Entrants

### 1.1 The list

| Entrant | From | What it is, as I assume EE will write it | Its own nesting baseline (decisive) |
|---|---|---|---|
| **EE1-S** | ED1 setting S | map code base, "size decides" (yield S) | the better of GDN-λ / GDN-γ; EB1 arm for the delayed write |
| **EE1-C** | ED1 + ED2 | map code base, "certainty decides": ED2's lines as setting C (moment-matched certainty by default, mean-field as an arm), evidence clock φ = min(1, ΔT/w) or its learned form, Student-t score weight with a floor on ν, participation-ratio read correction, ED1's pooled closings | GDN-κ (Λ frozen) |
| EE1 arms | ED1 §2.2 flags | GDN-λ, GDN-γ, GDN-κ, EB1 arm, `write_form = slot` (the per-slot convex write) and `write_form = delta` | — |
| **EE2** | ED3 | store and certainty map (J-C) on ED1's layout; certainty line from ED2 with a scalar gain; separate replay weight ν_R; `keep_singular` at several levels | A2 (= EE1-C) and A1 (store only); A6 (certainty frozen) for certainty claims |
| **EE3** | ED4 | two-seat SSM with a silent map on ED1's layout; `write_form = slot | delta`; a keep side | no lived map (η ≡ 0) |
| **EE4** | ED5 | event-time state relaxing to a lived map, ED4's per-slot convex write, event keys delayed by ~0.5, 5 and 30 s, chunks in observed seconds | A0 (dense, every frame an event); A1 (frames + events) for segmentation |
| **EE5** | ED6 | two towers, correcting (delta) write on value rows, convex normaliser row, coverage gain | N-window (memory off) and N-lin (window 0) |
| **GRU** | EB6 §5.3 | 1 layer, hidden 512 | — (anchors seed spread and β) |
| **Mamba-2** | EB6 §5.3 | 2 layers, d_model 256, d_state 64, log δt appended | — |
| **GDN (general)** | EB6 §5.3 | Gated DeltaNet, 2 layers, 4 heads of 64 | — |
| **TXL** | EB6 §5.3 | Transformer-XL control, 600-step segments plus one cached | — |
| **WST** | EB6 §5.3 | whole-session Transformer, the recall upper bound (EE5's N-full runs inside it) | — |
| Floors | EB6 §5.3 | evaluations of a trained entrant: his stream removed; shifted 30 s; interactions reset | — |

### 1.2 What I assume about EE1–EE5 (each one to be checked against the EE file)

- **A1 [assumed].** EE1, EE2 and EE3 use ED1's frozen layout (910 rows = 2 × 7 × 65; bins with edges 0, 0.1, 0.5, 1, 2, 5, 15, 60 s; K = 128 sparsemax slots from stored key logits; a 64-s ring; pooled closings, at most 4 per bin and step). EE3 runs one shared map in seat order by default, with per-seat maps as an arm. If EE3 keeps per-seat maps, only its `partner_drain` object changes (§2.7).
- **A2 [assumed].** Every entrant with a learned bound on one moment's evidence (EE1-C's Student-t ν, EE2's ν and ν_R, EE3's ν on e) exposes it so that the harness value can **replace** it. Where an EE file gives its own map from the level ℓ to its caps and floors, that map is used; where it gives none, the harness default in §2.2 applies.
- **A3 [assumed].** EE2 and EE3 have a `keep_singular` setting (EE2 on ring eviction; EE3 as a mask on the write fraction h, CCED3 ED4-m1). If EE3 instead states that it has no keep side, its row reads "none" and nothing else changes.
- **A4 [assumed].** EE4 and EE5 have no learned evidence weight, so for them the "learned" level of the singular evening equals "off".
- **A5 [assumed].** Every candidate implements `k4_write` per group (face, head, voice, words) as ED1–ED6 do, and accepts a second context path for writes (§2.4), which is what K4's readings (i) and (ii) need.
- **A6 [assumed].** EE1's default sets his seat's extra loss term off (λ_• = 0, as CCED2 recommends), so EE1's main run is already its extras-off run.
- **A7 [assumed].** EE4 is fed by a harness event iterator that chunks in observed seconds (60 s), shared by EE4, its A0/A1/A8 arms and the GRU paired with it.
- **A8 [assumed].** EE5's 30-s window is working context. It is not a lasting store, so K4's split between reading (ii-a) and (ii-b) applies to EE5's memory columns and not to window appends (§2.4).

---

## 2. The configuration table

### 2.1 How every row is drawn, given and tested

**One draw per stream.** At each epoch, each stream (one session, chained) draws every operator row once, from the stream's **data seed**. The data seed is shared by every entrant (EB6 §6.3), so every entrant sees the same row values on the same stream. That includes the rows it cannot act on. A row is a lifetime setting, so it does not change within a stream.

**One input vector.** Candidates receive the rows they implement as one vector u (the `OperatorRows` of ED1 §2.3), given to their context (c, c_t or u, as each names it). Baselines receive only 1/ℓ, in κ (§3.1). Two rows are **never** inputs:
- `absence_clock` acts through the δt the entrant is given;
- `partner_drain` is not drawn in the main runs (§2.7).

**Row-compliance tests** run before any training, beside the leak test (§6, phase 0). These are code tests, not experiments. For each restrictive setting, a finite-difference or autograd check confirms that the part of the state the row governs is exactly invariant to the inputs it excludes:
- `k4_write[g] = 0`: the lasting state (map, second state, store values, memory columns) is unchanged when his group-g inputs and targets are perturbed; only the read moves.
- K4 (i): the lasting state is unchanged when his covered **targets** (his future frames) are perturbed, and every write gain, evidence weight, replay weight and eviction weight is unchanged when his covered **inputs** are perturbed.
- K4 (ii): the lasting state is unchanged when his covered inputs are perturbed.
- K4 (iii): the lasting state equals that of a run with his covered groups removed from every input.
- `self_write = 0` and `need_acts_stored`: the lasting state is unchanged when her own write targets are perturbed.
- `innovation_bound = off`: every learned evidence weight returns its neutral value (u ≡ 1 for a Student-t weight).

A row whose test fails is reported as **not implemented** for that entrant, never as a reading.

**Which rows are trained.** "Trained" means sampled in training and given in u, so that one set of weights serves every value (EB6 §8). Rows that Seamless cannot exercise are marked **not trainable**, with what happens live.

### 2.2 The singular evening: `innovation_bound`

**On record.** "Whether an especially singular evening should be kept permanently (AB3's insoluble core)" (round AB); AC2's keep-or-dilute, now as a switch (round AC). Since round EA, every cap, clip or floor on one moment's evidence sits on this one row, is sampled in training including "off", and the data clip is on the same draw (CCEB3; CCEC3 G1; CCED3 G1). Round ED added that a **learned** confirmation or Student-t weight is also a bound on one moment, so "off" must override it rather than multiply on top of it (CCED3 G1; Report 129).

**Levels (one draw per stream; the harness owns it, CCED2 G1):**

| Level | Probability | Data side (every entrant, identical) | Learned evidence weights (EE1-C, EE2, EE3) | Fixed caps and floors |
|---|---|---|---|---|
| **off** | 0.25 | no clip (±∞); QC-flagged frames enter as presence 0 | **replaced by neutral**: ν = ∞ for every writer (late writes, replays, his seat and hers) | none; numerical floors only (ω_min = 10⁻⁶) |
| **learned** | 0.15 | no clip | the learned ν_g (and ν_R for replays), above its floor ν_min | none |
| **8** | 0.2 | clip at ±16 SD on inputs, write targets and loss targets | replaced: ν = ℓ² = 64 unless the EE file states its own map | influence cap ℓ = 8 SD; ω_min = ℓ⁻² |
| **4** | 0.2 | clip at ±8 SD | replaced: ν = 16 | cap 4; ω_min = 1/16 |
| **2** | 0.2 | clip at ±4 SD | replaced: ν = 4 | cap 2; ω_min = 1/4 |

- The ±2ℓ clip and the probabilities are CCED2 G1's. I split its ℓ = ∞ mass (0.4) into "off" and "learned", so that neither is the default (CCED3 ED4-m2: "no default; learned ν and off are both trained settings").
- The default map ν = ℓ² puts the peak of the redescending weight (at ε̃ = √ν, ED2 §3.3) at the cap. It is a harness default for an EE file that states none (A2), not a law.
- The cache stores **unclipped** values, and the clip is applied at load per stream (harness v3).
- **Given as input:** 1/ℓ (0 at "off" and "learned") goes into κ for **every** entrant. A bit "learned" goes into u for the three entrants that have a learned weight.
- **Log** (CCED3 G1): the clipped share per channel at each level; the learned u on QC-clean residuals above 4 SD, separately from all residuals; for EE2, replay's share of Λ − Λ₀ binned by the restored moment's birth surprise.

**What each level means in each entrant:**

| Entrant | off | learned | 8, 4, 2 |
|---|---|---|---|
| EE1-S | no cap on the raw standardised innovation; no clip | = off (S has no learned bound; τ is a width on elastic content, not a bound on evidence) | cap ℓ on the raw innovation; clip ±2ℓ |
| EE1-C | no cap; ν = ∞ (u ≡ 1); ω_min numerical only | learned ν_g ≥ ν_min | cap ℓ on ε̃; ν = ℓ²; ω_min = ℓ⁻² |
| EE1 GDN, `slot`, `delta` arms | no cap | = off (GDN-κ: = EE1-C's learned column if it carries ν) | cap ℓ on the innovation; clip |
| EE2 | no cap; ν = ∞ and **ν_R = ∞** (replays restore at full weight); ς_min numerical | learned ν (late writes) and learned ν_R (replays) | cap ℓ; ν = ν_R = ℓ²; ς_min = ℓ⁻² |
| EE3 | ν = ∞ on e; no clip | learned ν ≥ ν_min | ν = ℓ²; clip ±2ℓ |
| EE4 | no clip on event content | = off | clip ±2ℓ on event content |
| EE5 | no clip; the memory's total read mass e^ω is cross-referenced here, not a cap | = off | clip ±2ℓ on both streams |
| Baselines | no clip | = off | clip ±2ℓ (data only) |

- **The comparison arm, not an operator setting:** EE2's `replay_conf = off` (w^conf ≡ 1 for replayed writers at every level). It is chosen by the decision rule (§7).
- **"Keep" and "dilute" sides.** Every entrant has a "dilute" side (any finite level, and "learned" where it exists). Its "keep" side is "off" (one moment writes its full size) together with `keep_singular` where that exists (§2.3). Where an entrant has no protection against later overwrites, §2.3 says so.

### 2.3 `keep_singular`

**On record:** EC2's first-in-first-out ring keeps a singular moment exactly only if everything is kept, so the repair is "a `keep_singular` eviction setting at a level you choose" (round EC); it was sampled at one level only in ED3, so the repair is "sampled at several levels" (CCED3 ED3-m2; Report 129).

**Levels:** unset (p = 0.4), or on, with the level drawn uniformly from the stream's running {99th, 99.9th, 99.99th} percentile of the entrant's own learned single-moment statistic, and N_keep drawn uniformly from {16, 64, 256}. A percentile of a running per-stream distribution keeps the level free of units. **Given as input:** the two codes in u. **Log:** the kept share against stream length.

| Entrant | What `keep_singular` does | Its statistic |
|---|---|---|
| EE1 (all settings) | **none.** There is no exact store. A slot can hold one moment if the encoder gives it one (ED1 §7.3), but later writes under an overlapping key can overwrite it. The keep side is `innovation_bound = off` only | — |
| EE2 | ring eviction skips kept entries, at most N_keep; the lowest-standing kept entry goes first when full; kept entries still age by their learned hazard (ED3 §9) | learned age-free standing |
| EE3 [A3] | a mask on the write fraction h: slots whose single-moment write mass exceeded the level are exempt from later overwrites (h = 0) and from decay below their row's floor, at most N_keep slots (CCED3 ED4-m1) | single-moment write mass per slot |
| EE4 | **none.** One event can take a slot whole (ῑ = 1), and a later write under an overlapping key changes it | — |
| EE5 | **none.** The 30-s window is exact; beyond it a column can be replaced | — |
| GRU, Mamba-2, GDN, TXL | none | — |
| WST | none as a row; within a session everything is kept exactly by construction | — |

### 2.4 K4: the readings on record, its scope, and its word clause

**The status on record.** K4 as written ("Learning and scoring never read his face"; constraints.md) was **replaced** on 2026-12-01 by D172: his signals may be learned from, and no objective, score or target may maximise his expressions (problem-internal-state.md; results/operator-decisions-2026-12-01.md). "Whether strict K4 still binds is already your open question" (round CB). The search has carried the strict readings as configurations ever since.

**The readings on record** (round CG, CCG3: "target only; no write may use his face; the original K4"; written out in op-round-DH/DH1 §3.1, and split by DP1 for births; round DP of the open list):

| Code | Reading | Wording on record |
|---|---|---|
| **D172** | the replaced K4 | his signals may be learned from; only maximising his expressions is forbidden |
| **(i)** | target only | his face may not be a learning target, score or weight. It may be a regressor or an index |
| **(ii-a)** | any write; a birth counts as a lived write | additionally, his face may not be a regressor in any lived write |
| **(ii-b)** | any write; a birth does not count as one | as (ii-a), except that recording a new episode is not a write |
| **(iii)** | the original K4 | additionally, nothing his face moved may enter any learning signal ("only reading (iii) needs a shadow copy of her fast state", round CJ) |

- **(P),** the perception carve-out, is **not on record** (DH1 and DP1 say so). It is not offered.
- **"Weight" in (i) [my reading of the wording; flagged for CCEE3].** K4's text lists "sample weight, write rule, replay weight". So I read "weight" as covering every write gain, rate, evidence weight, replay weight and eviction weight. Under (i), therefore, the heads that compute those must not read his covered groups. This matters because in every ED design the gains are heads of a context c that contains both people's innovations. So `k4_write = 0` alone (which stops his values from being written) implements (i)'s "target" half but not its "weight" half. The repair is on record for (ii) and (iii) (CCN3: "reads the gates for writes from the shadow"). Here it is applied to (i)'s weight clause as well: a **write context** c_w computed with his covered groups masked. If CCEE3 reads "weight" more narrowly, (i) needs only `k4_write`.

**Scope: which of his channels K4 covers** (round DW: the K4 table is "indexed by which of his channels K4 covers"). K4's text names his face (H_F). Whether head pose and voice are covered is the same open question and is not decided. `k4_scope` ∈ {face; face + head; face + head + voice}. Words have their own clause (below).

**The word clause** (round CH, CCH3: "his words survive every reading of strict K4. Under the original K4 its word clause has two readings (learning only, or learning and the value of acts), and K4b's clause may also apply"; K4's text: "His words enter credit only as recorded disturbances: do(his words = factual)"):

| Code | Reading on record | In these operations |
|---|---|---|
| **w-L** | learning only | ED4's mapping, which CCED3 G2 asks every design to adopt: the words write factor `k4_write[words] = 0` (his live speech row and his text never written into anything lasting). His live text still enters E_in as conditioning |
| **w-V** | learning and the value of acts | **identical to w-L in every entrant**, because no entrant values an act (no handle scores her acts; §2.8). Said so, not a third setting |
| K4b's clause | conditioning allowed; optimising and learning not | coincides with w-L for words in these operations |

- **An implementation note on w-L, not a reading [flagged for CCEE3].** K4's sentence admits his words "only as recorded disturbances". In an operation that writes his words only as recorded futures, and never attributes them to her acts, that sentence is arguably already met at factor 1. DP1 tabled the same split under (iii) as "open as recorded outcomes ‖ prior". I keep CCED3's mapping (factor 0) as w-L's implementation and report factor 1 under D172. I do not add a reading.

**Broader settings, outside the record's readings, each labelled as broader:**

| Setting | What it does | Why it is broader |
|---|---|---|
| `k4_words_input = off` | his live words (emissions, live text) masked from his E_in | it removes his words as **conditioning**, which no reading on record does (CCI1, CCI3 warned against it as a third reading) |
| `w_other_<group> = 0` with `k4_pretraining_scope = lived and population` | his group removed as a **loss target in pretraining θ** on recorded partners | EB6 §8's `w_other_face` question: whether population pretraining on recorded partners falls under a K4 reading at all. Not decided. It cannot be sampled per stream (θ is shared), so it needs separate runs (§6.4) |
| floor "his stream removed" | every one of his inputs removed | a harness floor (EB6), not a reading |
| `codebook0_group` (EE5) | whether Mimi codebook 0 counts in his voice or his words group | a scope detail of EE5's write stream, named for what it is, not a reading (CCED3 ED6-m1) |

**Per entrant: how each reading is built.** "Write context" means c_w, computed from E_in with his covered groups masked, which feeds every gain, rate, evidence weight, write key, replay weight and eviction gate. The read context c is unchanged.

| Entrant | D172 | (i) | (ii-a) / (ii-b) | (iii) | Cost over D172 |
|---|---|---|---|---|---|
| EE1 (S, C, arms) | everything on | `k4_write[covered] = 0` (no target) + gains and evidence from c_w (no weight); keys from c | + write keys (the ring's stored logits) from c_w. No births, so (ii-a) = (ii-b) | shadow: the whole write path, including the bin-0 innovations of **her** rows that his face moved, from a second pass with his covered groups removed | (i)/(ii) ≈ +30–50 % (second encoder and context pass); (iii) ≈ ×2 |
| EE2 | everything on | as EE1 + his covered rows out of stored episode values (`k4_reading` on values) + replay weights from c_w | (ii-a): episodes born from c_w keys only, his covered rows never stored; (ii-b): births as D172, writes as EE1 (ii) | shadow on map, replay and store | as EE1; (iii) ≈ ×2 on the write half |
| EE3 | everything on | `k4_write[covered] = 0` + the gates Γ, η, Δ of writes from c_w | + write keys from c_w. ED4's `k4_evidence` strict bit (his groups also out of her e, q and his seat's input) **is broader than (ii)** and is kept labelled as such | shadow of z and M | (i)/(ii) ≈ +30 %; (iii) ≈ ×2 |
| EE4 | everything on | `k4_reading` factor s = 0 on his covered events for writes (ι, ῑ) + write gates from a masked context | + write keys from the masked context | shadow of both seats' cells and maps | (iii) ≈ ×2 per event |
| EE5 | everything on | `k4_write` on the write stream (an excluded group enters nothing that lasts: no M, no gate, no clock rate) | (ii-a) and (ii-b) apply to memory columns only [A8]: the eviction gate and address from a masked write stream | shadow write stream through all layers | (iii) ≈ ×1.5 (the write pass already exists) |
| GRU, Mamba-2, TXL, WST | trained here only | **not representable**: their lasting state and their read are one state. Only the broader floor (his stream removed) is reported | not representable | not representable | — |
| GDN (general) | trained here only | representable in principle (v and β from a masked input, q unmasked), **not built**; reported as not run | not built | not built | — |

- **Fairness rule.** Comparisons under a strict reading are made **within a family only**: a candidate against its nesting arm, both of which carry the rows. Cross-family and baseline comparisons use D172.

**How K4 is trained (a harness training choice, not a reading):**
- **Whole run:** `k4_write` per group drawn from {0, ½, 1}, with all ones at p = 0.5 (as in ED1–ED6). `k4_words_input` is off at p = 0.25 (broader, labelled). `w_other_*` = 1.
- **K4 phase: the last 20 % of each candidate's full run.** The reading is drawn per stream: D172 0.4, (i) 0.15, (ii-a) 0.15 (EE2 also draws (ii-b) inside this mass, half and half), (iii) 0.15, scope uniform over the three scopes, word clause w-L at p = 0.5. All of these go in u.
  - Why a phase: the write context costs +30–50 % and the shadow ×2 on every step of a batch in which any stream needs them. Paying that only in the last fifth costs +6–20 % of a run instead of +30–100 %, and still trains one set of weights for every reading.
  - The operator may ask for whole-run sampling at the full cost.
- **Not trainable here:** none of the readings; all five are trained.
- **Evaluation:** every candidate is scored at every reading and scope, side by side (§7).

### 2.5 ϑ_N: whether need-driven acts may be remembered as her acts

**On record:** "May need-driven acts be remembered as her acts?" (open list), carried as ϑ_N and placed per design since round CO. It has been a `need_acts_stored` row in every design since round ED (Report 129).

| Row | Settings | EE1 | EE2 | EE3 | EE4 | EE5 | Baselines | Training |
|---|---|---|---|---|---|---|---|---|
| `need_acts_stored` (ϑ_N) | her realised act; her need-free act (efference copy); a mix | the source argument of `lived` for her rows | her rows of Y, episode values and replays | live values of her rows | which of her events write her map | her stream in the write stream | not representable (no separate lasting write) | **not trainable**: Seamless has no body, so realised = need-free. One trained model serves all three live |
| `self_write` (adjacent) | factor s^∘ on rows holding her features | both seats | evidence factor | rows of her features | ι, ῑ of her own events | what of her stream lasts past the window | — | drawn from {0, ½, 1} with p (0.25, 0.25, 0.5); in u |
| `need_query` (adjacent) | a deficit enters the read query only | G_need, zero | zero | zero; **EE3's "precision scaling of e by need" option lets need into the carried state, against X2 I23 (CCED3 ED4-m3), and is labelled so** | zero (`need_entry = gate` only as an arm) | zero | — | zero and frozen |

### 2.6 `own.time`: whether she runs while he is away

**On record:** "an undecided switch: whether she runs (and for how many minutes a day) while he is away" (Report 37); "if she vanishes during her own time … if she runs …" (round AR). Only the self-caused part of the slow clocks belongs at it; the world-caused part is learnable (CCH3). It is a separate row from `mourn.drains`, never merged (round EB onwards).

**`absence_clock`:** which Δt an entrant's decays see on gap steps: **raw**, **warped** (α·Δt, α a value the operator gives), or **stopped** (0).
- **Training:** raw, under harness v3's absence law: Δt_gap = 0 with p = 0.1, otherwise log-uniform on [10 s, 1 day].
- **The zero-gap draw trains exactly what "stopped" gives the decays** (an identity step). So "stopped" is inside the training distribution. "Warped" is inside it while α·Δt stays in [10 s, 1 day].
- **Not an input:** it acts through Δt itself.

**`absence_clock.sensed`:** whether κ's log δt at the step after a gap carries the raw elapsed time or the clock's Δt.
- This is a question at `own.time`'s place that the harness creates, because κ carries log δt to every entrant. It is not a reading. It is not decided.
- The two coincide in training. Both are offered live.

| Entrant | What the clock reaches | Adjacent rows (each in u, trained) |
|---|---|---|
| EE1-S | decays of M − W₀ and S (rates held from the last frame; `gap_rates` is an arm) | `gamma_rate_bounds`: live only, not trained |
| EE1-C | forgetting of Λ − Λ₀ and the means | `certainty_bounds` r_min ∈ {0, 1/h, 1/10 min} |
| EE2 | forgetting, standing ages, hazards | `certainty_bounds`; `store_persistence` ψ ∈ {0, 0.1, 0.25, 0.5, 1} (ED3: it "sits beside `own.time`"); `gap_steps` n_gap ∈ {0, 1, 8, 32}, replay during an absence. **Replay while he is away is itself a reading of "she runs"**, so n_gap is drawn crossed with the clock in training, and the operator sets both live |
| EE3 | δt̃ on z's modes and on M's retention | floors ε ∈ {0, 1/day, 1/h} and ε_W ∈ {0, 1/day, 1/h, 1/10 min} |
| EE4 | the flow's τ and the map's decay over a gap | `slow_rate_bounds`: live only |
| EE5 | ageing of windows and memories (δt̃ on gap ticks) | — |
| GRU, GDN | only through log δt in κ | — |
| Mamba-2 | Δ from the input, including log δt | — |
| TXL, WST | rotary positions on elapsed seconds: the clock sets the position gap | — |

### 2.7 `mourn.drains`: `partner_drain`, its object and its scope

**On record:** "may mourning lower yearning itself, or only move it in time?" (round T, T2/CT1). Its neutral place is "every memory and coefficient learned from him, posterior and sites together" (CCJ3; CCI3: "every memory and coefficient specific to him, at every level"). Since round EC, `partner_drain` must act on something of his alone, or the file must say why not (Report 129: under one shared map nothing is his alone, which a per-partner map setting fixes).

**`partner_drain`:** an extra decay e^{−d·Δt_gap} on gap steps only, applied to the object named below; d ∈ {none, a configured rate, full (to the population value)}. `partner_maps` ∈ {one; one per partner over the shared population state}. `partner_drain_scope` selects among the objects where an entrant has more than one.

| Entrant | Object of his alone | Object that mixes (labelled) |
|---|---|---|
| EE1 | under `partner_maps = per partner`: his whole lived part (M_P − W₀, and S_P or Λ_P − Λ₀) | under one map: the lived part of the other-person rows, which also drains what **his** seat wrote there about **her** (ED1 §8) |
| EE2 | episodes tagged with him (their hazard on gap time); per-partner maps as in EE1 | one map: the other-person rows, as in EE1 |
| EE3 | per-seat maps: the rows holding his features in both seats' maps; scope adds his seat's slow modes of z | shared map in seat order [A1]: the other-person rows, mixed as in EE1 |
| EE4 | his seat's lived deviations c − C₀q and C − C₀ | scope adds her seat's C − C₀, which drains everything she lived with him, her own acts included (CCED3 ED5-m1) |
| EE5 | M^• at layer 0 and his window entries (his tower's layer-0 tokens hold only his features) | scope "his store at every layer" (higher layers have read her); scope adds her pair-specific part M^∘ − M^∘₀ |
| GRU, Mamba-2, GDN, TXL, WST | **none.** Nothing in a single shared state is his alone; any drain would act on the whole state, which is `own.time`'s place, not this row's | — |

- **Training policy (one rule for every entrant): not drawn in the main runs; d = none.** No stream in Seamless loses a partner.
  - A drain sampled in training and given as an input meets a loss that always prefers the undrained state, because the partner is the same after every gap. So the weights are pushed to compensate for it, which would blunt the operator's setting.
  - ED6 drew it and gave it as an input, as CCEC3 asked. For EE5 that form is kept as the arm `drain_trained` and scored by one evaluation: his-stream carry at a test drain d, trained with and without it. It shows whether compensation occurs.
- **Live:** the drain is exact given the learned rates, and it returns the object toward the population state, which is the state every training stream starts in. So the state after a drain is in distribution.

### 2.8 `seek.forecast`, L27 and the handles to Claude

- **On record:** "may she choose acts by forecasting his effect?" (open list; CQ1/CQ2); L27, valuing her acts by their effect on him.
- **No entrant scores, ranks or chooses an act**, so no training row exists. The handle forms of EB6 §7.2 stay as they are: R1-habit, R2-code, R3-hazard, and "R1-effect: a draft score by her forecast of his response; sits at `seek.forecast` / L27; not proposed, not wired" (CCEB3 EB6-S1).
- Handle evaluations (EB6 §7.4) are label-free and wire nothing. `send_snippets`, K9 and Q36 are untouched. **No new fixed text for Claude.**

### 2.9 The whole table at a glance

| Row (switch) | EE1 | EE2 | EE3 | EE4 | EE5 | Baselines | Drawn in training | In u / κ |
|---|---|---|---|---|---|---|---|---|
| `innovation_bound` (singular evening) | §2.2; "learned" ≡ off in S | §2.2 incl. ν_R | §2.2 | clip only | clip only | clip only | off 0.25, learned 0.15, 8/4/2 0.2 each | 1/ℓ in κ (all); learned bit in u |
| `keep_singular` | none | ring eviction | mask on h [A3] | none | none | none | unset 0.4; else 3 levels × 3 N_keep | u |
| K4 reading | D172, (i), (ii), (iii) | + (ii-a)/(ii-b) | D172–(iii); `k4_evidence` broader | D172–(iii) | D172–(iii); (ii-a/b) on columns | D172 only | K4 phase (last 20 %) | u |
| `k4_scope` | 3 scopes | 3 | 3 | 3 | 3 | — | K4 phase | u |
| `k4_write` per group | yes | yes | yes | `k4_reading` factor | yes | — | whole run | u |
| Word clause | w-L = w-V | same | same | same | same | — | K4 phase | u |
| `k4_words_input` (broader) | yes | yes | via harness flag | yes | yes | — | off 0.25 | u |
| `k4_pretraining_scope` (broader) | separate runs | separate | separate | separate | separate | separate | not per stream | — |
| `need_acts_stored` (ϑ_N) | `lived` source | Y, episodes, replays | her rows | her events | write stream | — | not trainable | — |
| `self_write` | yes | yes | yes | yes | yes | — | {0, ½, 1} | u |
| `absence_clock` (`own.time`) | decays | decays, ages, hazards | z and M | flow and map | windows and memories | via log δt / positions | raw; zero gap trains "stopped" | via δt |
| `absence_clock.sensed` | κ | κ | κ | κ | κ | κ | coincide in training | κ |
| `partner_drain` (`mourn.drains`) | per-partner map, or mixed rows | tagged episodes | his rows (per seat) or mixed | his seat | M^• layer 0 | none | not drawn (EE5 arm) | — |
| `seek.forecast` / L27 | not used | not used | not used | not used | not used | — | — | — |

---

## 3. The shared data path

### 3.1 One shared clip draw

- The harness owns one `innovation_bound` level per stream (§2.2), drawn from the data seed. Every entrant gets the same level on the same stream, and the same clip of ±2ℓ on standardised inputs, on the `lived` write targets and on the loss targets.
- 1/ℓ is in κ for every entrant. The cache stays unclipped. QC-flagged frames enter as presence 0 at every level.
- **Evaluation** scores every entrant on unclipped targets at every level, side by side (§7), so that clipped loss targets in training never make a forecast look better than it is.

### 3.2 Per-stream decimation

- **Decimation k ∈ {1, 2, 3}** with p = (0.6, 0.25, 0.15) is drawn **per stream per epoch**, not per chunk (CCED2 G2 (a)). A jitter drop of 0.02 per remaining frame stays. `drop_mode = aggregate` stays (EB6 §4).
- With k fixed for a stream, no decimation change carries 10-Hz ring records into a 0.3-s chunk. At most two moments then close per bin and step (jitter only). Every map entrant still uses ED1's pooled closing rule (CCED2 G2 (b)), so the backlog path is tested but almost never taken.
- **Event entrant (EE4):** decimation does not apply. Robustness to frame rate comes from EE4's own camera-frame dropout and timestamp resampling. The GRU paired with EE4 in observed-second chunks sees the same per-stream k as everywhere else.
- **Evaluation** at δt ∈ {0.1, 0.2, 0.3} s and with 10 % irregular drops (EB6 §6.1).

### 3.3 Her words, and every channel of hers, from one named live source

Every entrant reads the same sources (CCED2 G7). This is an engineering choice for the build, not an operator switch.

| Her channel | Training (Seamless) | Live (the Mac) |
|---|---|---|
| live speech row (`stt_word_emits`, clipped to 3) | the live recogniser (Kyutai stt-1b-en_fr, `stt.py`) on her recorded audio, as cached | **the same recogniser run on her TTS output**, so the emission delay (p90 ≈ 0.75 s) matches training |
| live text (64-d) | utterances rebuilt from `stt_words` at `utt_gap_s` (read from the engine), MiniLM, the engine's frozen PCA | the same, rebuilt from the recogniser on her TTS output. **Never** her released text at its emission times, and never TTS word timings at a synthesised delay (CCED2 G7, against ED3 and ED6) |
| face_bs (52), presence | MediaPipe means | the renderer's ARKit weights, resampled by timestamp to 100-ms frame means; presence 1 while shown |
| head_deg (3), head_xyz (E_in only) | MediaPipe pose | the renderer's head pose, through the per-person calibration |
| voice (9, incl. `vad_live`) | `voice.frames` on her audio | the same on her TTS output, taken digitally before the speaker |
| Mimi codes | the cached codes | rustymimi on her TTS output (parity unmeasured, seamless-spec M7) |

- `own_privileged` (her intended act or words in place of the observed ones) stays off (EB6 §2.5). The fallback `text_input = released_lag` (released text delayed by 1.5 s) is a harness arm applied to **both** people at once, never to hers alone.
- **The Mac parity check** (the operator's; no GPU) includes her synthesized voice leaking into his microphone: his `vad_live`, voice columns, word emissions and Mimi codes are measured while only she speaks, with LiveAEC on (harness v3). If bleed remains, a presence gate on his voice channels during her speech is a data-quality mask, like the QC flags. It is the operator's to apply, and it is not decided here.

### 3.4 log δt at a zero gap, and the gap step

- **Every log-time input is log(δt + 0.01 s)** (CCED2 G8). This applies to κ, to the baselines' appended log δt, and to any candidate's own time input. The gap flag carries whether a gap occurred, including a zero-length one.
- Decays use the raw δt, so a zero gap is an exact identity on every decay. No log or reciprocal of a raw Δt appears anywhere. The unit tests check this (§6, phase 0).
- **The gap step** (harness v2 and v3, unchanged): inputs 0, presence 0, m = 0 on every row and every write; every ring record invalidated; lived targets cut at interaction ends. Δt_gap is 0 with p = 0.1, otherwise log-uniform on [10 s, 1 day]. The carry gain is reported per gap decade.
- **The decoder's known inputs κ_D drop the gap flag and log δt** (CCEB3 S2). The core keeps both. An effect of absence must then pass through the state, which is where `absence_clock` acts, rather than through a decoder shortcut that no configuration reaches.

### 3.5 The precomputed closing schedule and other interfaces

- **`closing_schedule(dt, gap, reset, fidx) → (idx [B,L,7,4], w, ΔT [B,L,7], valid)`** together with the pooled `lived` targets (Y, m), computed per chunk, vectorised, **outside autograd**, before the forward pass (CCED2 G3). None of it depends on θ.
  - The map entrants (EE1, EE2, EE3) gather from an append-only logit tensor: the previous chunk's last 640 records, detached, then this chunk's logits as produced.
  - No mutable ring, no pointer moves, and no float64 times sit inside a checkpointed or compiled step.
  - ED1's `fidx`/`T` fields stay in the schedule builder.
- **`history(slot, t)` and `lived(slot, t, source)`** as in H3. `source` is `need_acts_stored`'s argument.
- **The event iterator** (EE4 [A7]): merged events aligned to 60-s chunks of observed time, padded to E_cap per stream, bucketed by event count for ragged batches. The GRU, A0, A1 and A8 paired with EE4 use the same chunks.
- **The leak test** (EB6 §3.3, extended by H3) covers the inputs, κ, `lived`, `history`, the closing schedule and the event iterator: permute every frame after t and check that everything used at t is bit-identical.
- **NaN guards, tested:** the first step after a reset is finite; zero closings and zero presence give m = 0, not 0/0; ΔT = 0 gives evidence 0; no square root is evaluated at exactly 0 inside the gradient (CCED2 ED1-S1).

---

## 4. Equal terms (unchanged from EB6 and harness v2–v3, gathered here)

- **Loss:** EB6's formula 2 for everyone, with the shared stochastic 64-d code, the shared decoder, the H1 linear skip from every entrant's read vector (CCEB2 H1), InfoNCE on the real run only, and β chosen on the GRU only (EB6 §6.4).
- **Core budget:** 1.0 M ± 10 % parameters. Live state bytes are reported, not matched.
- **Truncation:** L = 600 processed steps for every main run, the state carried and detached. A paired L = 1,200 run (H5) is given equally to a candidate, its nesting arm and the GRU. For EE4: 60-s chunks of observed time, with A0, A1, A8 and the GRU at the same chunks.
- **Batch:** B per entrant as its file states (map designs 64, EE3 64–128, EE4 256, EE5 and fixed-state baselines 256). A paired comparison uses the same B. If an entrant's measured peak at the gate exceeds 22 GB, B is halved for it **and** for its paired arms.
- **Extras-off policy (harness v3 F2):** an entrant whose default includes an extra loss term also runs once with every extra term off, reported against the GRU. If an entrant's default is the common loss alone, its with-extras form is an arm at gate scale. EE1 is in the second case [A6].
- **Seeds:** the data seeds are shared by every entrant. 3 seeds for the two best candidates' main settings, their nesting baselines, the GRU and the best general baseline. Single-seed entrants use the GRU's seed spread as their seed term, and the report says so (CCEB2 H2).
- **Harness settings, not switches:** τ_max = 30 s, n_τ = 4, β, λ_fb, α, the negatives, `text_target`, `text_input`, `norm_scope`, `drop_mode`, the decimation probabilities, L, B, the Mimi codebooks, `utt_gap_s`, κ's turn features (`who_live`, `floor_live`; CCEB3 G4 keeps them under question; a `kappa_turns = off` arm on the GRU only, at gate scale).

---

## 5. One rule for gate costs

**One gate run** is one entrant at one learning rate: **three passes over the fixed 2 % gate subset** of train sessions (about 140 sessions, drawn once from the data seed), **stopped at 2 GPU-hours** if not done (CCED2 G9). It is booked at its measured cost and estimated at **6 % of that entrant's epoch**.

- **Two learning rates** {10⁻³, 3·10⁻⁴} for: the GRU (with 2 seeds), each general baseline, and each family's main settings (EE1-S, EE1-C, EE2 A0, EE3 default, EE4 main, EE5 main).
- **Nesting arms and design arms reuse their parent's learning rate.** They share the parent's code and parameters.
- **β check:** three values on the GRU only.
- **Pass conditions (EB6 §6.4):** stable (no NaN; state norm within 10× over the longest chained stream), competitive (dev L_pred at 0.5–3 s within the GRU's two-seed spread), and alive (each file's own statistic, neither stuck at 0 nor at 100 %). The row-compliance tests (§2.1) are a precondition, not a gate condition.
- **One K4-phase gate run per candidate main setting:** the last 20 % of the gate with readings drawn, at that phase's cost.

---

## 6. The GPU-hour budget and the run order on one 24-GB desktop GPU

### 6.1 Per-epoch estimates (from CCED2 §2 and G5, and the ED files; not measured)

| Entrant | B | h per epoch | Peak GB (estimate) |
|---|---|---|---|
| GRU | 256 | 0.4–1.0 | < 4 |
| Mamba-2; GDN | 256 | 0.3–0.6 each | < 6 |
| TXL | 256 | 0.5–1.0 | < 8 |
| WST | per session | 1–2 | < 16 |
| EE1-S | 64 | 1.7–3.0 | ≈ 9 |
| EE1-C | 64 | 2.6–4.3 | 10 (custom backward) to 14 (eager) |
| EE1 GDN-λ/γ; GDN-κ; EB1 arm; `slot` | 64 (EB1 256) | 1.4–2.4; 2.3–3.9; 0.4–0.6; 1.4–2.4 | ≤ 14 |
| EE2 A0; A6; A8; A1′ | 64 | 3.5–6.5; 3–5.5; 3.5–6.5; ≈ 0.5 | 13–14 |
| EE3 [A1] | 64–128 | 1.5–3 (≈ 2× ED4's per-seat map at K 64) | 10–18 |
| EE4 (middle rate) | 256 | 1.3–3 | 4–6 |
| EE5 (with write pass) | 256 | 0.9–2.2 | 2–4 |

### 6.2 The first wave (the critics' agreed core: EE1 and EE2, plus a third, EE3 or EE5)

| Phase | What | GPU-hours |
|---|---|---|
| **0. Preparation** | cache build (CPU, hours); live-rebuilt text (MiniLM on GPU); statistics; count of eval sessions with ≥ 2 interactions (fall back to `v3_split` below 60, EB6 §6.1); **tests before any training:** leak test (§3.5), unit tests of every entrant's nestings, NaN guards, "gap = substeps", closing rule under jitter, ring capacity, prefix-sum targets, per-stream decimation, log δt at zero gap, **row-compliance tests (§2.1)** | ≈ 2 |
| **1. GRU gate** | 2 seeds × 2 lr + β check (6 runs). Fixes β for everyone | ≈ 0.2–0.4 |
| **2. Candidate gates** (order: EE5, EE1, EE2, EE3) | EE5 first: existing kernels, the fastest end-to-end harness check (CCED2). EE5 ≈ 9 runs (0.5–1.2); EE1 ≈ 26 runs (3–5); EE2 A0 × 2 lr, A1, A1′, A4′, A6, A8 (1.3–2.5); EE3 default × 2, per-seat, delta, no-map, scannable, EC3 by flags (0.5–1.2); five K4-phase gate runs (1–2.5) | ≈ 6.5–12.5 |
| **3. Baseline gates** | Mamba-2, GDN, TXL, WST at 2 lr | ≈ 0.3–0.6 |
| **4. Full runs, 1 seed, 1 epoch** (order: GRU, EE1, EE2, third, other baselines) | GRU 0.4–1; **EE1** S, C, the better GDN-λ/γ, GDN-κ, EB1 arm (8.4–14.2, plus the K4 phase 0.4–1.5); **EE2 reduced** A0, A1′, the better of A6/A8 (7.5–13.5, plus 0.3–1.3); **third**: EE3 default, no-map, delta (4–8) or EE5, N-window, N-lin, N-additive (3.3–8.2); Mamba-2, GDN, TXL, WST (2.1–4.2) | ≈ 23–43 |
| **5. Extras off** | EE2 (L_○, L_state off) 3.5–6.5; EE3 (L_next off) 1.5–3, or EE5 (code_target, kernel_match off) 0.9–2.2; EE1 none [A6] | ≈ 4.5–9.5 |
| **6. Seeds (2 more)** | the two best candidates' main settings and their nesting baselines, the GRU, the best general baseline. If the two best are EE1-C and EE3: 16–32; if EE1-C and EE2: 24–46 | ≈ 16–46 |
| **7. Paired long runs (H5, L = 1,200)** | EE1-S and its EB1 arm, the GRU, EE2 A0 (B halved if needed) | ≈ 6.5–15 |
| **8. Evaluation** | EB6 §6.1 in full; every operator row at every trained level on dev/test (§7); per-ℓ unclipped scoring; K4 readings × scopes; `keep_singular` levels; clock values; test-time drain; calibration and PIT by key support (EE1-C, EE2); bin windows; memory share against stream length (EE5); replay share by birth surprise (EE2) | ≈ 5–8 |
| **Total, first wave** | | **≈ 64–137, central ≈ 95 GPU-hours (about 4 days of one GPU)** |

- **Where the range comes from:** mostly the memory bandwidth of the map steps (CCED2 G5), and whether EE2 is among the two best (its seeds cost ≈ 10–14 h more than EE3's).
- **Lean form:** seeds for the single best candidate, its nesting baseline and the GRU only. This saves 8–20 h, at the cost of a seed term borrowed from the GRU for the second best.
- **Reserve triggers** (ED1 §5.5, drawn from the reserve, pre-registered):
  - 2 more GDN-κ seeds if EE1-C's margin lies within 3× its seed SD (+5–8);
  - two maps if seat overlap > 0.2 (+2–3);
  - two-rate and trace arms if S is alive (+3–5).
- **Cut order if measured step times exceed the top of §6.1 by more than 30 %,** fixed in advance:
  1. EE2's paired long run;
  2. EE2's second and third seeds (its seed term then comes from the GRU);
  3. the third candidate's delta or N-additive arm;
  4. WST's full run (TXL stays).

### 6.3 Second wave (only if the first leaves the budget, or as a substitute)

| What | GPU-hours |
|---|---|
| **EE4:** stage 0 (event rates measured at three tokenizer rates), then gates of EE4, A0, A1, A8, A2, A5, A6 at the middle rate, full runs of EE4, A1, A0 and A8 in observed-second chunks with the GRU paired, the H5 pair | ≈ 14–20 |
| The unpicked of EE3 / EE5: full main and nesting runs, extras off | ≈ 6–12 |
| **Substitution rule:** if EE2 fails its gate, the unpicked of EE3/EE5 moves into the first wave in its place | — |

### 6.4 Runs the operator may request (not in any budget)

- **`k4_pretraining_scope = lived and population`:** EE1-S, EE1-C and the GRU retrained with `w_other_face` (and, separately, `w_other_words`) at 0 on every stream, ≈ 2–4 h per entrant per group. These are the only K4 settings that need their own runs, because they concern θ itself.
- **K4 readings sampled over the whole run** instead of the last 20 %: about +30–100 % on each candidate's full run.

### 6.5 Run order, in one list

1. Phase 0. Then the leak test, the unit tests and the row-compliance tests. **Nothing trains until "first step after reset is finite", "gap = substeps" and every row-compliance test pass.**
2. GRU gate with the β check. β is fixed for every entrant.
3. EE5 gate, then EE1's family gate (S, C, GDN arms, EB1, ED2's arms, `slot` and `delta`), then EE2's and EE3's gates, then the general baselines' gates. Each logs its alive statistics, closing-count histogram and backlog.
4. Full runs: GRU → EE1's decisive arms → EE2 reduced → the third pick → Mamba-2, GDN, TXL, WST. Each candidate's last 20 % is its K4 phase.
5. Extras-off runs.
6. Seeds.
7. Paired long runs.
8. Evaluation, scored once on `eval_disjoint` test after all selection on dev.
9. Second wave, under §6.3's rule.

---

## 7. Decision rules (fixed before training)

1. **Gate:** pass or fail on §5's three conditions. A failed entrant stops there, and the report names the condition. The gate never ranks entrants. The one exception is the fallback in rule 8.
2. **A candidate counts only if it beats its own nesting baseline** (§1.1) on L_pred at horizons 2–30 s, on interactions k ≥ 2, by more than both twice the seed SD (the GRU's where single-seed, H2) and the bootstrap 95 % half-width (1,000 person resamples). Otherwise it is scored as that baseline (EB6 §6.5).
3. **Which operator-row values the primary metric uses.** Evaluation streams carry the **same seeded per-stream draws** as the training distribution (§2.1), the same for every entrant. The primary metric is computed over that mixture. It is also reported **at every trained level of every row, side by side, with no level named a reference** (the record withdrew such a label, round DI).
   - If the sign of a decisive margin flips at any level of any row, the result is reported as level-dependent, and it does not count as a win at the levels where it lost.
   - Strict K4 readings are compared within a family only (§2.4).
4. **Family rules, as each file pre-registers them** (checked as written, no rewording):
   - **EE1:** S against the better of GDN-λ/γ; C against GDN-κ, or better state-read calibration at equal NLL; S against the EB1 arm. Size against certainty is named a winner only under rule 2's margin. Reported with and without the H1 path and at the seven bin windows.
   - **EE2:** J-C must beat A1 and A2 under store loss or the 60-s ring. Certainty claims need A6, and "certainty rather than size" needs A8, at equal state. "Replay raises certainty" needs A4; the guard needs A4′; `replay_conf = off` is decided on calibration of rows written mostly by replay. **A1′ against WST decides EB2's claim.**
   - **EE3:** first against no lived map; then the layout; then `write_form` (slot against delta).
   - **EE4:** segmentation (A1); event time (A0); the map (K = 1); the relaxation (fast cells off); the point-process term (η_pp = 0).
   - **EE5:** against N-window and N-lin; the repair of EC5 against N-additive; the distance to N-full reported as the price of a bounded state.
5. **Across families:** nothing is averaged. Each candidate's margin over the GRU and over the best general baseline is reported on the same slice. Two candidates are ranked against each other only under rule 2's margin, paired by stream.
6. **Extras off:** a claim that holds only with an extra term on is reported as carried by the objective, not by the state.
7. **Ablation predictions** in each EE file, written before training, are checked as written.
8. **Fallback for the third first-wave slot,** used only if the critics do not settle it: run the one of EE3 and EE5 whose gate margin over the GRU at 0.5–3 s is larger. This is a cost tie-break, not a verdict, and the other runs in the second wave.

---

## 8. Risks of the harness itself, each with a repair

1. **The weights learn to undo a sampled operator row.** A row given as an input can be compensated by other paths.
   - *Repair:* row-compliance tests make every restrictive setting structural (§2.1). `partner_drain` is not drawn in the main runs; EE5's drawn form is an arm with a compensation test (§2.7).
2. **The K4 phase is too short for the strict readings to be learned well.**
   - *Repair:* the K4-phase gate shows whether 20 % suffices: dev L_pred under each reading should flatten before the run ends. If it does not, the operator's whole-run option (§6.4) is the fallback. Either way, evaluation reports every reading.
3. **"Weight" in K4 (i) read too broadly or too narrowly** (§2.4).
   - *Repair:* both implementations are cheap to switch: the write context c_w, or `k4_write` alone. CCEE3 is asked to rule on the wording. The table keeps both until then.
4. **Clipped loss targets flatter forecasts at low ℓ.**
   - *Repair:* evaluation is on unclipped targets at every level (§3.1).
5. **Per-stream decimation reduces within-stream rate variety.** No stream sees its tick change.
   - *Repair:* within-stream jitter remains, and evaluation includes irregular drops. Live, the tick is fixed at 100 ms (EB6 §4), so within-stream changes are not the live case.
6. **The memory-bandwidth estimate is wrong by more than 30 %.**
   - *Repair:* §6.2's cut order, fixed in advance.
7. **Few eval sessions with several interactions.**
   - *Repair:* the count in phase 0, the `v3_split` fallback, and the person-bootstrap width reported so that a null result reads as low power where it is one (EB6 §9).

---

## 9. What this file decides, and what it does not

- **Decided here (harness engineering, not switches):**
  - the per-stream draw and the u vector;
  - the level probabilities and the default ν = ℓ² map, where an EE file gives none;
  - decimation per stream;
  - the recogniser path for her words;
  - log(δt + 0.01 s);
  - the decoder's κ without the gap flag and log δt;
  - the precomputed schedule;
  - the gate-cost rule;
  - the K4 phase;
  - `partner_drain` not drawn in the main runs;
  - the budget, the run order and the decision rules.
- **Not decided:**
  - the singular evening (keep or dilute; every level including "off" and "learned" is trained, and none is a default);
  - `keep_singular`'s level;
  - K4: which reading, which scope, the word clause, the pretraining scope, and whether strict K4 binds at all;
  - ϑ_N;
  - `own.time`, and `absence_clock.sensed` beside it;
  - `mourn.drains`, its object and scope, and `partner_maps`;
  - `seek.forecast` and L27;
  - `send_snippets`, K9 and Q36.
- **No new fixed text for Claude** is proposed. No handle is wired.
- **Assumptions about EE1–EE5** are A1–A8 in §1.2.
