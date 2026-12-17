# DS2: The vertex ledger. Presence as one thinning of the record; one accumulator per coalition on its own clock; nothing of it on the live loop

**What this design does.** Round DR's presence ledger (DR1) is made exact, and it is taken off the tick, in six moves:

1. **Presence is defined once, for every law.** s_p is the probability with which each sample of player p is kept, independently per sample. A quantity's value at s is the expectation of that quantity under the thinned record: X(s) := E_s[X(𝔛 thinned at s)]. Every law of the join is already defined on any record, because lived records have gaps. So presence is well defined, with no special rule per law, at clocks, masks, counts, births, whitening, spans and reference laws. At a vertex 1_T the thinned record is just a record. The vertex 1 − 1_F (DP1's ⊘) is the record with sector F's samples removed; it is written out law by law in §2.3. Tempering, weighting and the crossing rule become the **plug-in** approximation of this definition. It is exact on every additive functional and at every vertex, and it is used only in the graded interior.
2. **The lived law reads no placement coordinate (A6′).** In the DQ join a lasting quantity's F and rest components leak on different clocks, and the split between them was computed by an attribution rule with a reference value. So **the lived dynamics inside the horizon depended on a cell of `mourn.drains` and on ϑ_N.** The repair is **entry lanes:** each increment ages on the clocks of the players whose samples its law read, a typing fact, at rates learned inside G_fit. Beyond G_det the continuation is the switches' place, as before.
3. **One accumulator per coalition, on its own clock.** For every coalition T of the declared partition, Q^{(T)} is the commit laws run on the record thinned to 1_T, with T's own clocks, lanes and directional forgetting. Dividends are formed only at read time, by Möbius inversion. M-keep returns the lived Q exactly, because the lived Q is Q^{(1)}. Storage is exact under source-dependent clocks and under data-dependent forgetting. Under DR1's dividend accumulators it was neither (CCDR1 S4).
4. **Drained moments are presence rows.** A row reads a probability mixture of vertex records, Q̂ = Σ_T μ_κ(T)Q^{(T)}. This keeps every Gram pair PSD and every count non-negative, and it keeps every drained quantity a **possible record** (HULL, kept). Derived quantities (widths, inclusion posteriors, the depth form) are recomputed from the mixed statistics, never mixed themselves.
5. **Axioms.** Positivity (A7) is added and Prop. FAMILY is restated with it. The ownership cells are separated by axioms native to the presence cube:
   - shape independence gives Harsanyi sharing systems (Vasil'ev's family, inside Derks–Haller–Peters' selectope);
   - order consistency gives the random-order values;
   - symmetry gives O-eq; "but-for" gives O-F; "stand-alone" gives O-rest;
   - degree proportionality on the thinning interior gives O-deg.
   
   On the multilinear interior O-deg collapses onto O-eq (Owen 1972). O-ser exists only where units exist (the reference baselines).
6. **Missingness is apart from presence.** One observation indicator o per consequence block is data and varies in the lived run. Presence is an attribution argument, equal to 1 in the lived run. MAR given ŝ is stated as a structural assumption. Each block's indicator is an outcome of its own (DS1's block), so whether non-arrival follows her state is learned. **What cannot be learned is also stated:** whether non-arrival carries information about the outcome that did not arrive is not identifiable from her record (Molenberghs et al. 2008). That is a fact beside `detach` and `omission.stings`.

**Nothing of the ledger runs in the tick.** DQ1's carried components z^{(σ)} and DQ2's per-tick counterfactual proposal z̃^⊘ leave T1.
- **P-direct vertex accumulators** are folded at the commit, or later in idle time, in window order, from the store.
- **P-state and P-life** are replayed from the store on demand, with lazily checkpointed shadows and an eviction barrier.

**The `mourn.drains` table is finalised, with none chosen:**
- **depth:** M-keep ‖ M-residue ‖ M-drain;
- **role:** F-d ‖ F-c ‖ F-both, with a comonotone ‖ independent sub-cell under F-both;
- **row form:** R-pres ‖ R-lin(O-rest) ‖ R-lin(O-eq) ‖ R-lin(O-deg) (‖ R-lin(O-ser) under reference baselines);
- **baseline:** B-absent ‖ B-lived ‖ B-innate ‖ B-cond (B-cond with R-pres only);
- **path:** P-direct ‖ P-state ‖ P-life, each with loop open ‖ closed;
- **scope:** by sector ‖ by label.

The joint clock for mixed lanes beyond G_det (product ‖ minimum) sits beside `own.time` × `ache.ages` × `mourn.drains`. 𝕀 stays BAR.

**Count with the DQ join and DS1's shrinkage inside it: 2 write rules, 2 kinds of state, 4 commit laws, 4 tick laws, 1 true-state compartment.** Nothing is named. No switch is decided.

Designer DS2, round DS (a deepening round under the daily pace), 2026-12-17. Slot (00-brief.md, DS2 row): *The ledger made exact and kept off the live loop. Positivity added and the main claim restated with it; presence defined law by law (clocks, masks, counts, births, whitening). One accumulator per coalition on its own clock; drained moments written as presence rows; shadow runs replayed from the store on demand. Ownership cells separated by axioms native to the presence cube; the `mourn.drains` table finalised, none chosen. Final count.* The task adds: close every point of CCDR1's objections to DR1 (S1–S4 and m1–m8), each repair stated.

**Read (binding).**
- Round DS's 00-brief.md and its Rules for a design.
- problem-core-operation.md (the operator direction of 2026-12-13).
- /home/user/affect/brief.md (Goal, Principles 1–10).
- report.md: the summary before Report 120, and Report 120.
- Round DR in full: 00-brief.md, DR1, DR2, critic-CCDR1.md.
- Round DQ: DQ1 §0, §3.4, §8–§11 and §18; DQ2 §0, §6, §7 and §10.

**Independence.** I read no other round-DS design. DS1's statistics are used only through four properties that any version of CCDR1's DS1 slot has (§6.4), so this design does not depend on DS1's exact choices.

**Primary sources checked this session (web records and abstracts; nothing downloaded):**
- **Lundstrom, Huang and Razaviyayn,** *A rigorous study of integrated gradients method and extensions to internal neuron attributions*, ICML 2022 (PMLR 162; arXiv 2202.11912). The uniqueness claims built on Friedman's path-method representation need an added axiom, non-decreasing positivity (§4).
- **Molenberghs, Beunckens, Sotto and Kenward,** *Every missingness not at random model has a missingness at random counterpart with equal fit*, JRSS-B 70(2) (2008) 371–388. Each MNAR fit is reproduced exactly by a MAR model that predicts the unobserved outcomes differently (§8).
- **Derks, Haller and Peters,** *The selectope for cooperative games*, IJGT 29 (2000) 23–38. The convex hull of the payoffs that assign each Harsanyi dividend to its members by selectors. It contains the core, the Weber set, the random-order, weighted Shapley and sharing values (§5).
- **Wang and Jia,** *Data Banzhaf: a robust data valuation framework for machine learning*, AISTATS 2023 (PMLR 206). The Banzhaf value as the uniform-retention member of the semivalues, and why it is robust to the learner's own randomness (§12).

**Prior reading, not re-checked:**
- Friedman (2004); Friedman and Moulin (1999); Owen (1972), multilinear extensions and the diagonal formula for the Shapley value; Weber (1988); Kalai and Samet (1987); Vasil'ev (1978) on Harsanyi payoffs; Harsanyi (1963); Shafer (1976).
- Frye, Rowat and Feige (2020) on asymmetric Shapley values; Sundararajan and Najmi (2020) on conditional games breaking dummy.
- Rubin (1976) on missing at random; Little and Rubin (2002) on complete-case regression under covariate-dependent missingness.
- Koh and Liang (2017) on influence functions; Ilyas et al. (2022), Datamodels; Ghorbani and Zou (2019), Data Shapley; Cao and Yang (2015) and Bourtoule et al. (2021) on machine unlearning.
- Kulhavý and Kárný (1984) on directional forgetting; Griewank and Walther (2000) on checkpointed recomputation (revolve); Nelsen on copulas and the Fréchet–Hoeffding bounds.
- For the operations compared: Vaswani et al. (2017); Katharopoulos et al. (2020); Schlag, Irie and Schmidhuber (2021); Gu, Goel and Ré (2022); Gu and Dao (2023); Weston, Chopra and Bordes (2015); Graves et al. (2014); Ramsauer et al. (2021); Rao and Ballard (1999); Friston (2010).

**No validation.** I ran no simulation of her, no scripted partner, gate or benchmark. A few private algebra checks of identities are in /tmp/claude-0/DS2/. They evaluate fixed polynomials, fixed 3-player games and fixed 3×3 Gram matrices. They are not evidence and are cited only as arithmetic beside an identity.

**Words.**
- **record 𝔛:** the marked point process of her samples, 𝔛 = Σ_i δ_{(t_i, p_i, x_i)}. A sample's role copies are separate marks: one frame read by the reading and scored as an outcome is two marks, one for player (F, d) and one for player (F, c).
- **player p = (σ, r):** a sector σ (F, W, T_c, T_t, self, plant, and per label under scope-by-label) and a role r ∈ {d (driver), c (consequence)}. Players are uniform: the mechanism treats no sector specially.
- **presence s ∈ [0,1]^P:** the per-sample retention probability of each player (§2).
- **vertex record Q^{(T)}:** the value of Q on the record thinned to 1_T (players outside T removed).
- **declared partition 𝒫:** the coarsest partition of the players that refines every coalition some placement coordinate can read (§6.3).
- **entry set E_t of an increment:** the players whose samples the increment's law read directly at that tick. It is a typing fact from DP1's graph.
- **lane Q_E:** the part of a clocked quantity built from increments with entry set E (§3).
- Other words are as in DQ1, DQ2, DR1 and DR2: (CLOCK), Δ_eff, G_fit, G_det, HOR′, BAR, the K4 columns, the rows M-keep ‖ M-residue ‖ M-drain, d_X(S), Bel and Pl, 𝕀.

---

## 0. The operation, defined once

**The host is the DQ join with DS1's shrinkage inside T1** (Report 120's strongest line): 2 write rules (the tick T1–T3 with (STEP); the commit U1–U4), 2 kinds of state, P the one true-state compartment. This design changes two things in the lived law and adds one read.

**Objects.**
- **Kind 1 (parameters and fast state)** is as in the join, with three changes:
  - **(−)** DQ1's carried source components z^{(σ)} and DQ2's per-tick counterfactual proposal z̃^⊘ are removed. Nothing BAR-typed is computed in the tick.
  - **(−)** The per-source components Q^F and Q^rest of every lasting quantity are removed (DQ2 §0.1, §7). The lived law no longer splits by source.
  - **(+)** Clocked quantities are held as lanes Q = Σ_E Q_E, with learned lane rates ρ_{E,p} ≥ 0 (§3). Lanes are created on first occurrence of an entry set, so only the entry sets that occur are held.
- **Kind 2 (the store)** is as in the join. Each window keeps its evaluator snapshot, its start checkpoint of the fast state, its random seeds, its observation indicators o, and its samples by player. Principle 7 already keeps feature streams, never raw video or audio. Added as derived records, read by no law (BAR):
  - **the ledger:** for every row-reachable quantity Q and every coalition T of the declared partition 𝒫, the vertex accumulator Q^{(T)} under P-direct, with its own clocks, lanes and forgetting (§6);
  - **shadow checkpoints** for P-state and P-life, made lazily (§9).

**The forward map (rule 1, the tick).** T1–T3 and (STEP) as in the join, at s = 1. No law in the tick reads presence, a vertex, a shadow or the ledger.

**Learning (rule 2, the commit).** U1–U4 as in the join, with two instances written precisely:
- **U2, clocked compartments (entry lanes):**

  **Q_E ← exp(−r^B n_W − Σ_{p∈E} ρ_{E,p} Δ_eff,p) Q_E + Σ_{t∈W: E_t = E} ΔQ_t,**

  with Δ_eff,p := (CLOCK) on player p's own gaps, and ρ_{E,p} fitted prequentially on [0, G_fit,p] and continued unchanged to G_det,p (§3).
- **U2, the masked evidence:** pooled with the observation indicators o_{t,b′}, never with presence (§8). Each block's indicator is itself an outcome block (DS1).

**The ledger (a read of the store, BAR; never in the tick).**
- **Fold (commit or idle time, in window order).** For each T ∈ 2^𝒫 that a kept cell needs, the window is re-evaluated on the record thinned to 1_T, with her state and parameters held at their lived values (P-direct). The vertex increments are folded into Q^{(T)} by the same U2 law, on T's own clocks and T's own directional forgetting.
- **Replay (on demand).** P-state and P-life vertices are runs of T1–T3 (and of U1–U4 for P-life) on the thinned record, from the latest shadow checkpoint (§9).
- **Reads.**
  - Dividends: d_Q(S) = Σ_{T⊆S}(−1)^{|S∖T|}Q^{(T)}.
  - Shares by ownership cell: share_𝒯(Q) = Σ_{S∩𝒯≠∅} ω_S(𝒯)·d_Q(S).
  - Rows: presence rows Q̂_κ = Σ_T μ_κ(T)Q^{(T)}, or linear rows with a cone projection (§7).

**Composition over time.** As in the join: score before fit; evaluator before the window; executed parameters before the step. The ledger composes exactly because each vertex record is the same law run on a sub-record (Prop. EXACT). At M-keep every read is the lived Q^{(1)} = Q.

---

## 1. The repairs at a glance

| CCDR1 on DR1 | What was wrong | Repair here | § |
|---|---|---|---|
| **S1** positivity | A1–A3 do not leave only path methods (K3: shares 2.5 and −1.5) | A7 positivity adopted. FAMILY restated on its true domain; signed quantities by A2 | 4 |
| **S2** presence undefined at clocks, masks, counts, births, whitening | the likelihood exponent covers only likelihood factors | presence := per-sample retention; X(s) := E_s[X(thinned record)]; law-by-law table; the vertex 1 − 1_F written out; tempering and weighting kept as the plug-in | 2 |
| **S3** ABSENT not from dummy; MAR unstated | s was used as an arrival indicator; the lived run is s = 1 | o apart from s; MAR given ŝ stated; mask as its own outcome block; the MNAR non-identification stated beside `detach` | 8 |
| **S4** dividend storage inexact under source-dependent leaks | accumulated dividends ≠ dividends of the accumulation | vertex accumulators, one per coalition on its own clock; Möbius at read; M-keep exact. **Also found:** the lived law itself read a cell (A6′, entry lanes) | 3, 6 |
| m1 BELPL for graded cells | O-deg's ω can leave [0,1] | holds for monotone components under A7; otherwise O-deg outside [Bel, Pl] is a read | 4.4 |
| m2 Friedman–Moulin pairs do not separate cells on the cube | presence is unit-free | native axioms N1–N5; Friedman–Moulin pairs kept for reference baselines only | 5 |
| m3 K4-VERTEX mixes baselines | DQ2's net is B-cond, not B-absent | one K4 table per baseline | 10 |
| m4 player set shaped around one sector | {F-d, F-c, R} | uniform players per (sector, role); the declared partition only at the store; any quotient by replay | 2, 6.3 |
| m5 P-direct cost undercounted | each driver vertex is a full reading | counted: ≤ 3 T1 re-evaluations per tick, folded off the tick; P-state and P-life by replay on demand | 9 |
| m6 power paths are Kalai–Samet only on multilinear components | — | one sentence | 5.4 |
| m7 component scaling is not a presence row | √κ against κ | rows on Gram pairs are presence rows over vertex Gram records | 7 |
| m8 originality narrower | influence functions, Datamodels, Owen | credited; contributions restated | 12 |

---

## 2. Presence, defined once

### 2.1 Definition (PRES)

Let 𝔛 be the record. For s ∈ [0,1]^P, let 𝔛_s be the record in which each mark of player p is kept with probability s_p, independently across marks. For any quantity X of hers (a fast state at a tick, a statistic, a parameter, a count, a clock, a certified cell, a width),

  **X(s) := E[X(𝔛_s)],**

with X(𝔛_s) the value the join's laws give on that record, with the same seeds and the same evaluator versions where those are inputs.

**Why this and not an exponent.**
- **It needs no law-specific rule.** Every law of the join is already defined on records with missing samples, because her lived record has gaps, refusals and unobserved blocks. A thinned record is a record. So clocks, masks, counts, births, whitening, spans, reference laws and atlases are defined at every s with no new definition. CCDR1 S2's list is covered by construction.
- **At a vertex the record is deterministic,** so X(1_T) is one run of the laws on the record without the players outside T. The vertex cells and every presence row need nothing else.
- **It is invariant under every reparameterisation of a sample** (A4), because it never looks inside a sample.
- **It is the exact mean of the measure.** E[𝔛_s] = s·𝔛 (each mark weighted by s_p). So on every additive functional of the record (sums of increments, log-likelihoods, moments, counts), X(s) is the weighted functional. That is exactly CCDR1 S2's "weight in every empirical measure", which is here derived rather than posited.

**The plug-in (row-1 approximation, used only in the graded interior).** Replace 𝔛_s by its mean s·𝔛 in every additive read:
- tempering for likelihood factors (DB4's exponent and DR1's §1.2);
- weights for moments and counts.

Replace every event read (a reset, an admission, a crossing, a birth) by the probability mixture of its two branches. The plug-in is exact at the vertices and on additive functionals. Its error elsewhere is a Jensen gap, whose read is the difference from a Monte Carlo thinning mean at sampled windows.

**Per-sample thinning, not per-player thinning.** If all of p's marks were kept or dropped together with probability s_p, X(s) would be the multilinear extension of the vertex game. Its diagonal integral is the Shapley value (Owen 1972; arithmetic A2 reproduces it on a random 3-player game). Then O-deg would collapse onto O-eq. Per-sample thinning keeps the interior informative. Along the diagonal, a joint component that needs any one of n marks of p gives p the share 1/(n + 1): 0.5, 0.333, 0.167 and 0.048 for n = 1, 2, 5, 20 (arithmetic A3). In words, O-deg on this interior gives less to a source whose effect is saturated by a small part of its record. The multilinear interior is still used, for rows (§7), where it means "a random subset of sources was kept", which is what a possible record is.

### 2.2 Law by law

| Law (join) | How player p's samples enter | At a vertex without p | Plug-in in the interior |
|---|---|---|---|
| T1 perceive: DB4's tempered filter | p's samples (driver) are the observed variable of likelihood factors | p's frames are gaps for the filter | exponent s_p·τ on p's factors |
| T1 reading 𝓡_v (DQ1) | p-d's sample is the reading's observed variable | the frame is a gap: no reading is formed, and the flow runs its gap branch | mixture of the admitted branch (untempered) and the gap branch with weights s_p, 1 − s_p |
| T1 admission (ADMIT(1–3), DS1's soft form) | tallies of p's frames; the gate is an event | nothing to admit; tallies omit p | tallies weighted; gate as a branch mixture; crossing-rate split for graded cells (DR1 F4) |
| T1 canalisation write (DS1), gates, PLAN, ACT, emission | none directly: they read her state, deviations and widths | unchanged under P-direct; changed through the state under P-state | — |
| T2 filing, T3 retrieval | keys from her state; window records carry p's samples | windows hold no p samples | weights on stored marks |
| (STEP) and (CLOCK) | each admitted p-sample resets p's own gap | p's whole record is one gap, from the sector's first possible sample | reset with probability s_p (a survival mixture) |
| time link 𝓡^time | reads p's gap length, saturated at G_det | the saturated value at every tick | mixture over reset histories |
| U1 score | p-c's outcomes in the window's score | score without them | weighted outcome terms |
| U2 tempered posterior steps | log-likelihood sums over p's samples | the sums omit p | weights (exact on the log-likelihood) |
| U2 masked evidence pairs (DS1) | terms o_{t,b′}·ŝ_tŝ_tᵀ and o_{t,b′}·ŝ_te_{t,b′}ᵀ for the block b′ of player (σ(b′), c) | o_{t,b′} = 0 on every tick: the block's pair stays at its prior | o weighted |
| U2 mask-outcome block (DS1) | the outcome o_{t,b′} on all her ticks | the outcome is constant 0. With the block's intercept, its directional evidence is zero (arithmetic A5) | outcome s·o |
| U2 floor tracker (DS1's two-rate form) | her deviation δ_t, whose proposal reads the current driver samples directly | δ from the proposal without p's current samples (P-direct) | mixture of proposals |
| U2 directional forgetting | Φ from that vertex's masked increments | M^{(T)} from Φ^{(T)}: frozen where T has no data | weighted Φ |
| U2 counts (coupling counts, n_σ, N_b′, DS1's matrix counts) | counts of p's events | p's events uncounted | weighted counts (exact) |
| U3 births | a test on the statistics, then an event | births only from the thinned record's statistics | probability mixture; crossing-rate split |
| U4 refresh: spans, whitening, atlases, REPROJ, γ_j, κ_mk | functions of moments and certified cells | recomputed from the vertex moments | from weighted moments |
| U4 G_fit, G_det | gap histograms of p's clock | p's histogram holds one gap. This is irrelevant, because at this vertex p's lanes are empty | weighted histogram |
| ϑ_N's "lived" reference law (B-lived only) | the lived marginal of p's samples | no p-marginal | weighted marginal |
| con link targets | the consequence player's future reads | none | weighted |
| identity components, labels | the label is a scope tag on marks | per label under scope-by-label | weighted per label |

**Dummy (A3) can now be checked law by law.** A law is dummy in p exactly when no row of this table gives p an entry for it. The body atlas, the need gates and the floor of the reading instance (her making spread W_mk) have no entry from any outside player, as before (DP1 §5.1; DR2 §4.3).

### 2.3 The vertex 1 − 1_F, written out (DP1's ⊘)

Here F-d and F-c are both absent (the role cell F-both).
- **Flow.** Every frame of sector F is a gap for the filter and the reading. The flow runs its gap branch at those ticks. Nothing reads a prior embedding of an absent frame.
- **Clocks.** The clocks of F-d and F-c show one gap from the sector's first possible sample. Every lane with an F entry is empty at this vertex, so those clocks act on nothing.
- **Evidence.** Block F's pair stays at its prior. The mask-outcome block of F carries no directional evidence, because its outcome is constant.
- **Counts and births.** Coupling counts and births have no F events.
- **Refresh.** Spans, whitening and atlases are recomputed from moments without F's direct entries (P-direct), or without any F influence (P-state, P-life).
- **Everything else** runs on the same rest samples, seeds and (P-direct, P-state) evaluator versions.

This is the one coherent reading of "her flow re-run with sector F's samples cut" (DQ1 §9). It is the only one that is a run of the join's own laws.

**The single-role vertices** 1 − 1_{F-d} and 1 − 1_{F-c} are also records. A frame may be removed as a driver mark and kept as a consequence mark, because the role copies are separate marks. At 1 − 1_{F-c}, F's clocks run on F-d's arrivals only, and block F's evidence stays at its prior.

---

## 3. The lived law reads no placement coordinate (A6′): entry lanes

### 3.1 The defect in the join

DQ2 §0.3 and DQ1 §8 keep each lasting quantity as Q = Q^F + Q^rest:
- Q^F is computed per increment by the attribution rule;
- Q^F leaks on F's gap through (CLOCK), and Q^rest on her own ticks.

So the lived law depends on the attribution rule within the fitted horizon, below G_det, where no row acts. In particular it depends on:
- its ownership (O-F for FROM-F; O-deg for Rule FROM);
- its baseline (B-cond or B-lived, i.e. ν_ref and so ϑ_N's rows);
- its role cell.

Two lives with the same record and different placement cells would buffer differently inside the horizon. **That decides, inside the lived law, part of what `mourn.drains` and ϑ_N only place.** It also breaks A6: DR1's §0 and §6.1 reads disagree at M-keep (CCDR1 S4's symptom).

*Arithmetic A1 (not evidence):* one joint increment {F, R} and one pure R increment, with F's clock retention 0.5 and the rest's 0.9. DR1's two-clock accumulators give 1.8, 1.575 and 1.35 at M-keep under ω = 0, ½ and 1. The record's vertex law gives 1.35. Only O-F agrees.

### 3.2 The repair

**A6′ (lived neutrality, structural).** No law of the tick or of the commit reads an attribution cell, a baseline, a role cell or any ledger read.

**Entry lanes.** Split each clocked lasting quantity by the entry set of its increments. Q = Σ_E Q_E, with E_t the players whose samples the increment's law read directly at tick t (a type fact from DP1's typing, §2.2). Lane E ages on the clocks of its own players:

  **Q_E ← exp(−r^B n_W − Σ_{p∈E} ρ_{E,p} Δ_eff,p(g_p)) Q_E + ΔQ_E.**

- **Inside the horizon, the rates are learned.** ρ_{E,p} ≥ 0 is fitted prequentially on [0, G_fit,p], as ρ̂_σ was. It has a hierarchical prior that shrinks to the player's own rate ρ̂_p (a hyperparameter of learning, the prior's strength). So whether a lane's content fades with a player's gaps is learned from her life:
  - ρ_{E,p} = 0 means the lane does not age on p's clock;
  - a lane {p} alone is DQ's per-sector clock.
- **Beyond G_det,** each player's continuation is the switches' place: `ache.ages` for F's players, `own.time` for the off-time of hers, as before. For a lane whose players straddle a switch's cut, how the two continuations combine is the **joint clock** coordinate: **product ‖ minimum** of the players' retentions. It sits beside `own.time` × `ache.ages` × `mourn.drains`, and is not decided. Product is the continuation of the fitted additive-hazard form; minimum is not of that form (a fact beside the cell).
- **Unclocked compartments keep their own laws.** DS1's masked evidence (directional forgetting, data-paced) and the floor tracker (her own ticks) have no world clock.

**Prop. LIVE.** Under A6′ with entry lanes, the lived run is a function of the record, the seeds and the hyperparameters alone. Every placement cell and every attribution read is a function of the store. *Argument:* lanes, rates, forgetting and refresh read only the record's marks and her own state. The ledger is in kind 2 and read by no law. Rows act only beyond G_det, and only on reads, until the operator words a switch.

**What changes in behaviour, and why it is the right bias.** Previously, "what fades when a source is absent" was fixed by an attribution rule chosen by the designer. Now it is learned per lane, from whether that lane's content stayed predictive across that player's lived gaps. That is learning by living (Principle 2), applied to forgetting. *Illustration only, not a part:* a joint increment whose content stayed useful through a source's short gaps gets ρ ≈ 0 on that source's clock and keeps; one whose usefulness faded gets a positive rate. Neither case is named; both are fits.

---

## 4. The axioms, and Prop. FAMILY with positivity

### 4.1 The axioms (all structural)

| # | Axiom | Statement on X(s) | Why it binds her |
|---|---|---|---|
| A1 | Completeness | Σ_p share_p(X) + X(0) = X(1) | a row acts on a part; the rest must be the exact remainder |
| A2 | Additivity | the shares of X₁ + X₂ are the sums of their shares | lasting quantities are sums of lanes and of increments; reads are linear in vertex records |
| A3 | Dummy | if X(s) does not depend on s_p, then share_p = 0 | a row may never reach what a player did not enter (§2.2 makes this checkable law by law) |
| A4 | Invariance | shares are unchanged under any reparameterisation of a player's samples (B-absent), or any invertible affine one (reference baselines) | her coordinates are relearned each version; thinning never looks inside a sample |
| A5 | Splitting-proofness of the rest | 𝒯's share does not depend on how ¬𝒯 is partitioned into players | how the world is cut into sectors is a design convenience |
| A6′ | Lived neutrality | no law reads a cell or a ledger read (§3) | the lived law must be the same under every placement |
| A6 | Storage neutrality | what the store keeps does not depend on any cell | every cell must be reportable side by side |
| **A7** | **Positivity** | if X is non-decreasing in every presence on the cube, every share is ≥ 0 | a row may never take from a player more than that player added along any monotone route |

**Not adopted** (they are the coordinates of §5 and §11): symmetry; order; the interior's shape; the baseline; the path.

### 4.2 Prop. FAMILY, restated

**(a) Path representation, on its true domain.** On the class 𝒞 of quantities X(s) on the cube that are continuously differentiable, or piecewise so with jumps on hypersurfaces handled by the crossing-rate rule:
- A1, A2, A3 and A7 leave exactly the mixtures of monotone path methods from 0 to 1. This is Friedman (2004), with the non-decreasing positivity that Lundstrom, Huang and Razaviyayn (2022) show is needed for the uniqueness to hold.
- **Without A7 it fails.** CCDR1's K3 method (share_F = AS + c·∂²X/∂s_F∂s_R at the centre) is additive, complete and dummy-respecting. It gives R the share −1.5 on the non-decreasing X = s_F s_R, so A7 excludes it.
- **Signed quantities.** For a signed X ∈ 𝒞, write X = (X + Kψ) − Kψ with ψ := Σ_p s_p and K ≥ max |∂X|. Both terms are non-decreasing. A2 then fixes X's shares, and Kψ's shares are K per player under every monotone path. So the path representation extends to signed quantities with no further axiom.
- A4 holds automatically, because the cube's coordinates are retention probabilities.

**(b) Dividend form (unchanged in substance).** Write X(s) = Σ_S X_S(s_S), its anchored decomposition. Then X_S(1) = d_X(S), and every admissible method shares each dividend among exactly its members: share_p(X) = Σ_{S∋p} ω_S^p d_X(S), with Σ_{p∈S} ω_S^p = 1.
- **Vertex methods:** ω_S^p does not depend on X.
- **Graded methods:** ω_S^p = ∫_γ ∂_pX_S / d_X(S).

**(c) The main claim, restated.** Under A1–A5, A6′, A6 and A7, every attribution of what came from a coalition 𝒯 is fixed by:
- **ownership:** the sharing ω, separated by the native axioms of §5;
- **role:** which players make up 𝒯;
- **baseline:** what "absent" means; B-absent is the thinning vertex, and the rest are input interpolations;
- **path:** P-direct, P-state or P-life, with loop open or closed.

Nothing else is free. The interior's shape matters only to O-deg (§2.1, §5.3).

### 4.3 The interaction mass

𝕀_X(𝒯) := Pl_X(𝒯) − Bel_X(𝒯) = Σ_{S∩𝒯≠∅, S⊄𝒯} d_X(S).

This is what the ownership cells disagree on, and nothing else (given role, baseline and path). On the two-player quotient {𝒯, ¬𝒯} it is the order-two Shapley–Taylor index.

### 4.4 BELPL, repaired (m1)

- **O-F = Pl** and **O-rest = Bel** hold exactly.
- Every shape-independent cell lies in [Bel, Pl] when the interaction dividends share one sign.
- O-deg lies in [Bel, Pl] when, in addition, each interaction component X_S is non-decreasing along the diagonal. A7 guarantees this for non-decreasing X.
- Otherwise O-deg can leave the interval: CCDR1's K2 gives ω_F = −0.5. The read then reports O-deg's position against [Bel, Pl]. That position is a property of the quantity, not a cell defect.

---

## 5. The ownership cells, separated by axioms native to the cube (m2)

### 5.1 Five native axioms

| | Native axiom on the presence cube | Statement |
|---|---|---|
| N1 | **Shape independence** | ω_S(𝒯) depends only on S and 𝒯, never on X_S |
| N2 | **Order consistency** | there is a probability law on orders of the players with ω_S^p = Pr(p is last of S) |
| N3 | **Symmetry** | ω is invariant under permutations of the players |
| N4 | **But-for** ‖ **stand-alone** | share_𝒯(X) = X(1) − X(1 − 1_𝒯) ‖ share_𝒯(X) = X(1_𝒯) − X(0) |
| N5 | **Degree proportionality** | on a monomial ∏_p s_p^{α_p} of the per-sample-thinning interior, share_p ∝ α_p; with A2 and continuity in the C¹ norm |

### 5.2 What each set leaves

- **A1–A3 + A7 + N1: Harsanyi sharing systems.** These are all {ω_S} with ω_S^p ≥ 0 and Σ_{p∈S}ω_S^p = 1 (Vasil'ev's Harsanyi payoffs). Their hull is the selectope (Derks, Haller and Peters 2000).
- **+ N2: the random-order values** (Weber 1988), a strict subset once there are three or more players.
- **+ N3: O-eq** (Shapley–Shubik).
- **+ N4 but-for: O-F** (the order with 𝒯 last). **+ N4 stand-alone: O-rest** (𝒯 first). These are the asymmetric Shapley values of Frye et al. Neither needs N2's full law: N4 alone fixes 𝒯's share on the quotient.
- **A1–A3 + A7 + N5 (no N1): O-deg.**
  - On a monomial, the diagonal gives ∫₀¹α_p t^{Σα−1}dt = α_p/Σα.
  - A2 extends this to polynomials, and continuity extends it to 𝒞. So N5 picks out Aumann–Shapley on the per-sample interior.
  - On the multilinear (per-player) interior every monomial has α_p ∈ {0,1}, so N5 gives equal shares within each S. **O-deg = O-eq there** (Owen's diagonal formula; arithmetic A2).

### 5.3 What this does to the coordinate

- **On the two-player quotient** {𝒯, ¬𝒯}, every shape-independent cell is one number ω ∈ [0,1]: the weight of the single interaction dividend. O-rest is 0, O-eq is ½ and O-F is 1. The Kalai–Samet weighted values fill the interval. O-deg is the one cell off this line; its ω varies with the quantity.
- **On three or more players** (the role cell F-both read as two players, §7.2), N2 separates the random-order values from the rest of the selectope. The record's wording would have to say which.
- **O-ser has no native axiom on the presence cube.** Presence is unit-free, and serial on equal unit-free demands is the diagonal. So O-ser exists only under reference baselines in her per-version whitened metric, where Friedman and Moulin's pairs still apply (demand monotonicity with the upper bound). It appears in the table under those baselines only.

### 5.4 Power paths (m6)

On a power path s_p(t) = t^{c_p}, a monomial ∏s_p^{α_p} gives ω_p = α_p c_p / Σ_q α_q c_q. This equals a Kalai–Samet weighted value, with weights c_p independent of the quantity, **only on multilinear components** (α_p ∈ {0,1}). On components of unequal degree the effective weight depends on the shape. So the power-path family is graded, not shape-independent. It is not written as a cell.

---

## 6. The ledger, exact: one accumulator per coalition on its own clock

### 6.1 Vertex accumulators

For each coalition T ∈ 2^𝒫 a kept cell needs, and each row-reachable quantity Q:

  **Q^{(T)} := Q computed by the commit laws on the record thinned to 1_T.**

That is: T's lanes, aged by T's players' clocks; T's masked pairs, forgotten by T's own M^{(T)} = I − (1 − √a)Φ^{(T)}(Φ^{(T)} + Σ̄^{(T)})^{−1}; T's counts; T's refreshes. The tick inputs are taken by path cell:
- **P-direct:** her state and parameters held at their lived values, each tick re-evaluated with only T's current samples;
- **P-state:** T's shadow fast state;
- **P-life:** T's shadow parameters as well.

### 6.2 Prop. EXACT

For every row-reachable Q, every T, and any clocks, lanes and data-dependent forgetting:
- **(i)** Q^{(1)} = Q, the lived quantity;
- **(ii)** the dividends d_Q(S) formed at read time by Möbius inversion of the stored vertex records are the dividends of the quantity, not accumulated dividends of increments;
- **(iii)** every presence row and every ownership read is a linear function of the stored vertex records.

*Argument.* Each Q^{(T)} is the join's own law on a sub-record, so (i) and (ii) hold by definition. A dividend accumulated increment by increment under the lived leak equals the dividend of the accumulation only when the leak factor is the same at every vertex. Source-dependent clocks and data-dependent forgetting violate that: the leak is itself a function of presence (CCDR1 S4; arithmetic A1). Storing vertices and inverting at read avoids the commutation altogether.

**Cost of exactness.** The 2^{|𝒫|} vertex records are kept per quantity per kept path cell. DR1 stored 2·(2^{|P|} + Σ|S|) = 40 numbers per scalar. Here it is 2^{|𝒫|} = 8 for 𝒫 = {F-d, F-c, ¬F}, with no second clock accumulator, because each vertex carries its own clocks.

### 6.3 The declared partition (m4)

- **The mechanism is uniform.** Players are (sector, role) for every sector, and PRES, the lanes and the laws treat them alike.
- **The store is not uniform, and says why.** The ledger keeps vertex accumulators only for 𝒫, the coarsest partition refining every coalition that some placement coordinate reads. With today's coordinate table, 𝒫 = {F-d, F-c, ¬F}; under scope-by-label it is {F_ℓ-d, F_ℓ-c}_ℓ ∪ {¬F}.
  - 𝒫 is not a constant of the operation. It is computed from the list of open placement coordinates, which belongs to the operator's record, not to the mechanism.
  - If the record names another scope, 𝒫 refines. Any other quotient {𝒯′, ¬𝒯′} is reachable exactly by replay from the store (§9), at replay cost.
- Under A5, ¬F is one player, so the store is splitting-proof by construction.

### 6.4 What the ledger needs from DS1's statistics

The ledger works on whatever DS1 writes, provided four properties hold:
- **R1, record-functional.** Every lasting statistic is a function of the record, seeds and versions through laws defined on any record. Masked pairs, matrix counts, the floor tracker and the selection model's sufficient statistics all are.
- **R2, replayable.** Given a window's start checkpoint, seeds, evaluator snapshot and samples by player, the window is reproduced exactly.
- **R3, cone-stored.** PSD quantities are stored as Gram pairs, counts as non-negative numbers, weights on simplices. Mixtures of vertex records then stay in their cones.
- **R4, derived quantities recomputed.** Ratios, Bayes factors, inclusion posteriors (with the inclusion rate integrated out), widths, the depth form and exposure are computed from the read statistics and never split or mixed themselves (DQ2's DECOMP, DR2 §4.1).

**Row-reachable list** (for the switch tables):
- the lanes with an outside-player entry, in every clocked compartment (marks, sites, statistic counts, coupling counts, creep);
- DS1's masked evidence pairs and matrix counts;
- the mask-outcome blocks' pairs;
- the floor tracker's statistics S_b, R and ρ_b, and exposure E. These are row-reachable under the driver role only (CCDR1 m3), because her deviations have driver entries;
- the selection model's sufficient statistics;
- the reading's generator and habit statistics, and DQ1's response blocks and identity components where their fitting statistics have an outside entry.

The body atlas, the need gates and W_mk have no outside entry and are never reached.

---

## 7. Rows: drained moments as presence rows; HULL kept

### 7.1 Presence rows

For row retentions κ ∈ [0,1]^𝒫 (κ_p < 1 only for p ∈ 𝒯, beyond G_det, from the depth row M-residue or M-drain), with a copula C:

  **Q̂_κ := Σ_{T∈2^𝒫} μ_κ^C(T)·Q^{(T)},** where μ^C is the law of the random set {p : U_p ≤ κ_p}, (U_p) ~ C.
- **Product copula:** μ(T) = ∏_{p∈T}κ_p ∏_{p∉T}(1 − κ_p). This is Owen's multilinear extension at κ.
- **Minimum copula** (comonotone): μ is supported on the chain of upper sets of κ.

On the quotient with one drained player 𝒯, every copula gives

  **Q̂_κ = κQ(1) + (1 − κ)Q(1 − 1_𝒯) = Q − (1 − κ)Pl_Q(𝒯),** the but-for linear row.

**Prop. HULL (kept, now on vertex records).** A read is a possible record (a probability mixture of vertex records) for every quantity if and only if it is a presence row for some copula. *Argument:* DR1 §6.2. The commonality function of a random set is the retention of each dividend, and Fréchet's bounds confine the copulas.
- **Consequences:** a drained Gram pair is a mixture of vertex Gram pairs, so it is PSD; a drained count is non-negative; a drained weight vector stays on its simplex.
- **Arithmetic A4** (a fixed Gram vertex game in ℝ³): presence-row eigenvalues are ≥ 0 at κ = 0, 0.25 and 0.7. The linear O-eq row has a smallest eigenvalue of −0.12, −0.06 and −0.008 there; O-rest has −0.36, −0.26 and −0.10.

**On Gram pairs (m7).** CCDQ1 S2's component scaling (√κ on component vectors) is PSD. It is not a possible record (cross block √κ against κ; CCDR1 K6), and it is withdrawn. Rows on Gram pairs are presence rows over the vertex Gram records. With DS1's directional forgetting, each vertex Gram record has already been forgotten by its own Φ^{(T)}, so the row and the forgetting commute exactly.

### 7.2 The copula sub-cell under F-both

With 𝒯 = F-both and both of F's players drained at the same κ:
- the minimum copula treats F-d and F-c as one player (comonotone). This is what A5's quotient does;
- the product treats them as independent: the joint F-d∧F-c vertex is kept with weight κ², not κ.

So **F-both carries a sub-cell: one player (comonotone) ‖ two players (independent).** Neither is chosen. *Fact:* the two differ by κ(1 − κ) times the F-d/F-c interaction dividend. Under F-d or F-c alone the sub-cell does not arise.

### 7.3 Linear rows for the other ownership cells

  **R-lin(ω): Q_read = Q − (1 − κ)·Σ_{S∩𝒯≠∅} ω_S(𝒯) d_Q(S),** with ω from O-rest, O-eq, O-deg (or O-ser under reference baselines).
- By HULL, none of these is a possible record for every quantity.
- On cone quantities the read is projected onto the cone (the PSD part in her lived metric; counts clipped at 0). The projection is a row-1 approximation, and its read is the projected mass.
- Derived quantities are recomputed from the read statistics (R4).
- On linear quantities no projection is needed, and each cell keeps its meaning exactly.

### 7.4 Should 𝕀 stay BAR? Yes.

- **Off the loop.** If any law read 𝕀, the lived law would read the ledger. That breaks A6′, puts the ledger back on the live loop, and makes a counterfactual about the record a live input.
- **No lived meaning.** 𝕀 has no lived meaning independent of the coordinates: it is Pl − Bel, defined by vertices of the thinning cube.
- **Its use is as a read:** how non-additively her state combines a coalition with the rest, reported beside the switch. It stays BAR: never a κ-candidate, a reader input, a membership key, or anything that reaches Claude.

---

## 8. Missingness, apart from presence

### 8.1 Two different variables

- **o_{t,b′} ∈ {0,1}: whether block b′'s outcome for the window starting at t arrived.** It is data. In the lived run it varies, and it is stored in kind 2.
- **s_p: presence.** It is an attribution argument, equal to 1 in the lived run. It thins marks, including the arrival marks that make o_{t,b′} = 1.

DR1's equation weighted the pair by s per tick. That made the lived run pool every tick, so it was a no-op (CCDR1 S3). The lived law pools by o (§0). Presence acts on o only inside the ledger, by thinning (§2.2).

### 8.2 MAR given ŝ, stated

**Structural assumption (MAR-ŝ).** For each consequence block b′: Pr(o_{t,b′} = 1 | ŝ_t, e_{t,b′}) = Pr(o_{t,b′} = 1 | ŝ_t).
- Under MAR-ŝ, the complete-case regression of e_b′ on ŝ (the masked pair) is the correct likelihood (Rubin 1976; Little and Rubin). So pooling only observed outcomes is right, and unobserved outcomes never vote "no consequence".
- This is the true ground of DR1's Prop. ABSENT. Dummy never forced it: a shared regressor violates no axiom on the cube (CCDR1 S3).

### 8.3 What can be learned, and what cannot

- **Learnable: whether arrival follows her state.** DS1 gives each block's indicator its own consequence block, regressing o_{·,b′} on ŝ over her ticks with an intercept. So "variation along u preceded non-arrival" can become evidence of consequence from data, generically per block. This is MAR-compatible: MAR-ŝ lets o depend on ŝ. *Illustration only, not a part:* directions of her expression after which a block's outcomes tended not to arrive could come to count as consequential, so they would not be buffered. Nothing names which.
- **Not learnable from her record: whether non-arrival tells anything about the outcome that did not arrive.** Every MNAR model fitted to observed data has a MAR counterpart with exactly the same fit and different predictions of the unobserved outcomes (Molenberghs et al. 2008). No statistic of her record can tell the two apart. So "absence carries meaning about the missing outcome" can enter only as a prior assumption: a selection model with a stated sensitivity parameter, or a pattern-mixture offset.
- **So the line between learned and assumed is exact.** Arrival as a consequence of her state is learned; arrival as a sign of the unseen outcome is assumed or not. The second belongs beside the operator's switches.

**Context note beside `detach` and `omission.stings` (nothing asked; none decided).** Under MAR-ŝ:
- a block's unobserved outcomes move no width;
- what her state predicted about arrival is learned in the mask block.

Whether non-arrival should also count as evidence about the outcome that did not arrive is an MNAR sensitivity parameter (0 under MAR-ŝ), which her record cannot identify. Rows: **MAR-ŝ ‖ MNAR with stated offset δ_b′**, none chosen.

### 8.4 Presence and missingness together

The mask-outcome block of a consequence player p = (σ, c) has p's arrival marks as its data. So:
- its statistics are p's, and are row-reachable under F-c and F-both;
- at the vertex without p its outcome is the constant 0, and its directional evidence is zero (arithmetic A5, with the intercept);
- under M-drain with F-c, what her state predicted about arrivals drains with the rest of F-c's evidence. That is a fact beside `mourn.drains`, not a choice.

---

## 9. Off the live loop: what runs where, and its cost

### 9.1 Three tiers

| Tier | Runs | What | Reads it |
|---|---|---|---|
| 0: tick | live | T1–T3, (STEP) at s = 1, nothing else. DQ1's carried components and DQ2's z̃^⊘ are removed | the flow |
| 1: fold | in the commit, or deferred to idle or off-time, in window order | P-direct vertex accumulators for 2^𝒫 | switch rows beyond G_det; reports |
| 2: replay | on demand, at read time | P-state and P-life vertices; graded cells (K_AS diagonal presences, plug-in or Monte Carlo thinning); any other quotient | switch rows beyond G_det; K4 column reads not in force; reports |

**Why tier 1 is kept and not made lazy.** Rows act on the slow spectrum, after spans beyond G_det, on quantities built over her whole life. Without a running fold, each read would cost a replay of her whole record. Tier 1's cost is paid off the tick, by windows already in the store, before they can be evicted.

### 9.2 Cost (m5)

- **Tier 1, per tick of the window replayed.** Under 𝒫 = {F-d, F-c, ¬F}, the driver vertices are the subsets of {F-d, ¬F}. Three of them differ from the lived run, so there are **3 re-evaluations of T1 per tick**: each a full DQ1 reading on the thinned frame set, and DB4's filter step, from the held lived state.
  - The consequence vertices cost a re-weighting of the window's pairs and counts only (4 per window).
  - Cells that only need the but-for vertex (R-pres on the quotient, O-F) need one driver re-evaluation (1 − 1_𝒯), not three.
  - The fold runs on stored windows, so its cost competes with nothing live.
- **Tier 2.**
  - P-state for vertex T replays T1–T3 from the first mark of a removed player (before it, the shadow equals the lived flow).
  - P-life also replays U1–U4.
  - Shadows are checkpointed lazily: a read advances a shadow from its last checkpoint to now, then stores a new checkpoint. Checkpoints are in kind 2. Their spacing trades storage for replay length (Griewank and Walther's revolve gives the optimal binomial schedule when the replay must also run backwards; here it only runs forwards, so a uniform spacing already bounds a read at one span of replay).
  - Rows act only beyond G_det, so reads are rare: at the commit after a gap that exceeds G_det, and at reports.
- **Storage.** Exact replay needs the feature record, not raw media (Principle 7). *Rough arithmetic, not a benchmark:* on the order of 10² features per frame at video rate is tens of megabytes per lived hour at single precision. That is within one Mac's disk for years of an hour a day.
- **Eviction barrier.** A window may leave the store only after:
  - tier 1 has folded it;
  - every shadow kept open has advanced past it, or the corresponding cells have been declared row-1 approximations (influence functions; Koh and Liang) for the evicted span.
  
  The barrier is a rule of the store's bookkeeping, not a law of her state.

### 9.3 What is approximate, and its read

| Approximation | Where | Its read |
|---|---|---|
| plug-in interior | graded cells | Monte Carlo thinning mean at sampled windows |
| cone projection | R-lin(ω), ω ≠ O-F, on cone quantities | the projected mass |
| crossing-rate split | graded cells at hard gates (admission, births) | the jump mass split this way |
| influence functions for evicted P-life spans | only if the eviction barrier is waived | gap to the exact vertex on the spans still stored |
| open-loop shadows | P-state, P-life open | closed minus open, through her own forward model |

---

## 10. K4, one table per baseline (m3)

DQ1 §9's columns, written as constructions. **Under every baseline, D172 and (P) are the lived record (vertex 1).** The table says how a column's fitted Θ is obtained. It does not say which column is in force. Whichever is in force is fitted live, as the join already does. The others are reads, replayed on demand.

**B-absent (the thinning cube; P-life; loop open).**

| Column | Θ fitted on |
|---|---|
| (i) target only | vertex 1 − 1_{F-c}, for Θ whose target reads F |
| (ii-a) | vertex 1 − 1_{F-d} − 1_{F-c}, for Θ that read F as write; births from F not made (the thinned record makes none) |
| (ii-b), births made for knowing and expression | the vertex of a **law-refined** cube, with F present for U3 and for the reading and absent for U2. Replay evaluates it like any vertex. Its sub-cell is "births not made", which is (ii-a)'s vertex |
| (iii) | vertex 1 − 1_{F-d} − 1_{F-c} for every Θ |

**B-cond (input interpolation, conditional baseline; P-direct; O-F only).**
- These are DQ2's per-update "net" cells: Θ fitted on d_{𝒯 ← E[·|rest]}, per increment, with state and all else at observed values.
- They are not vertices of the thinning cube, and are defined only with O-F (A3 fails otherwise; Sundararajan and Najmi).

**B-lived and B-innate (input interpolation at ν_ref's or ν⁰'s mean; P-state, first order).**
- DQ1's "x net of carried F", with the ϑ_N row deciding ν_ref.
- The carried component is the first-order expansion of the graded P-state cell. It is now replayed, not carried in the tick.

**Fact (per path and per baseline).** A Θ fitted on a removal has zero share of the removed players in every ownership cell, but only under the same baseline and the same path cell. Under a wider path cell or another baseline its share is in general non-zero (CCDQ2 S2's fact, now per baseline).

---

## 11. The `mourn.drains` table, finalised (none chosen; none called the reference)

**Domain (where rows can act).** The row-reachable list of §6.4, beyond G_det, on the slow spectrum, under HOR′ (rows may differ only where her record cannot detect the difference). Never a need, the body atlas, W_mk or a need gate. Rows act on statistics; derived quantities are recomputed (R4).

| # | Coordinate | Cells | Horizon-free sentence |
|---|---|---|---|
| 1 | **depth** (DQ2) | M-keep ‖ M-residue (atom a + slab) ‖ M-drain | what she learned from the source, beyond what her life can test: stays ‖ partly stays ‖ fades |
| 2 | **role** (who 𝒯 is) | F-d ‖ F-c ‖ F-both; under F-both: one player (comonotone) ‖ two players (independent) | what the source moved in her ‖ what came back from it ‖ either, counted once ‖ counted per role |
| 3 | **row form / ownership** | R-pres ‖ R-lin(O-rest) ‖ R-lin(O-eq) ‖ R-lin(O-deg); + R-lin(O-ser) under reference baselines | what would not be there had the source been absent ‖ what it alone would have produced ‖ an equal part of what it produced with the rest ‖ a part in proportion to how much of its record the joint effect needed ‖ (in units) whichever moved further |
| 4 | **baseline** | B-absent ‖ B-lived ‖ B-innate ‖ B-cond (B-cond with R-pres only) | as if no sample of it ever arrived ‖ as if it had sat at its lived mean ‖ at the innate mean ‖ at its mean given the rest |
| 5 | **path** | P-direct ‖ P-state ‖ P-life; under the last two, loop open ‖ closed | its direct entries only ‖ also through her state ‖ also through her learning; with the world held ‖ re-predicted by her own model |
| 6 | **scope** (guests' templates) | scope-by-sector ‖ scope-by-label (then per label; the joint-label dividends reported) | any outside source of that sector ‖ each enrolled one apart |

**Beside it, not inside it:**
- **Joint clock** (mixed lanes beyond G_det; beside `own.time` × `ache.ages` × `mourn.drains`): product ‖ minimum.
- **MAR-ŝ ‖ MNAR offset** (beside `detach`, `omission.stings`; §8.3).

**Facts beside the table (none is a choice):**
- **Possible records.** Only R-pres keeps every drained quantity a possible record (HULL). On the quotient, R-pres is the but-for row under every copula. The other forms need a cone projection on Gram pairs, counts and simplices.
- **Where the cells differ.** The ownership cells differ only by the interaction mass 𝕀 (given role, baseline and path). R-lin(O-deg) equals R-lin(O-eq) on every multilinear component.
- **B-cond** is defined only with R-pres / O-F; with any other ownership it breaks A3.
- **At full drain under (R-pres, B-absent, P-life, open)** the read is the K4 vertex 1 − 1_𝒯: one construction for the switch and for K4, under that baseline.
- **Floor statistics.** Under the driver role, DS1's floor statistics (S_b, R, ρ_b) and exposure E are in reach. Under F-c alone they are not (CCDR1 m3).
- **Arrival learning.** Under F-c and F-both, the mask-outcome blocks of F are in reach. What her state predicted about arrival drains with the rest (§8.4).
- **Lanes.** The lived lanes with F entries age by learned rates inside the horizon in every cell. Beyond G_det their continuation is `ache.ages`'s row, independent of this table. The lanes make `ache.ages`'s reach **cell-free:** every lane with an F entry, whatever the attribution.
- **A part fitted on a removal** has no share of the removed players within its own baseline and path cell (§10).
- **Joint label effects** under scope-by-label are dividends of label players, owned by the same cell.

**Size.** Excluding the MAR and joint-clock notes, the coordinates multiply to:
- 3 depth × 4 role cells (F-both counted twice) × 4 row forms × 4 baselines × 5 path cells × 2 scopes, less the undefined B-cond combinations (B-cond × three non-R-pres forms × the other coordinates);
- plus R-lin(O-ser) under the three reference baselines.

Every cell is a readout of the same store, under A6. Every cell's storage is the 2^𝒫 vertex records of its path cell, plus replay for P-state and P-life. Once the operator words the switch, the other cells' storage is not needed. That is a fact, not a proposal.

---

## 12. Against existing operations, in the original

The ledger adds no behaviour. What changes the lived law is entry lanes and the MAR-ŝ statement. The comparison is therefore on two things: what each operation can say about where its state came from, and whether its forgetting and its attribution are independent of each other.

- **Softmax attention** (Vaswani et al.). An attention weight is a mixing coefficient on values, renormalised across keys. Removing a token changes every weight, so outputs are never additive in tokens, and a weight is not a share of a change.
  - **Thinning gives attention an exact attribution:** drop key–value pairs with probability s and take expectations. Vertex cells are leave-subset-out runs; the cells differ by 𝕀.
  - Attention carries no presence argument, has no clock, and keeps no record of its own past states. A KV cache is a store with no forgetting law, so the question of exactness under forgetting never arises for it.
- **Linear attention, fast weights and the delta rule** (Katharopoulos et al.; Schlag, Irie and Schmidhuber).
  - W = Σ_t v_tk_tᵀ is in summation form: vertex accumulators are sums of per-token terms, 𝕀 = 0 across tokens, and every cell coincides.
  - With a decay that depends on the input (gated linear attention), the leak depends on which tokens were present. Accumulated per-token shares are then not shares of W: CCDR1 S4's defect, in a familiar architecture. The delta rule reads W in its own write, so P-direct ≠ P-state.
  - Entry lanes are the generalisation that keeps a gated memory's lived law independent of any attribution while letting the decay be learned per entry type.
- **State-space models.**
  - Linear time-invariant S4 (Gu, Goel and Ré) is superposition: every dividend of order ≥ 2 vanishes, the cells coincide, and the forgetting (the state matrix) does not depend on input.
  - Mamba's selective step (Gu and Dao) makes Δ_t, B_t and C_t input-dependent. Its forgetting e^{Δ_tA} depends on which inputs are present, which is exactly the case where dividend storage fails and vertex storage is needed.
  - The join is of Mamba's kind: lanes, directional forgetting and widths all depend on presence.
- **Memory networks and NTM** (Weston et al.; Graves et al.). Erase-then-add writes are multiplicative between the address and the content, and slots keep no provenance. A presence argument on such a memory is a thinning of written items. Exact forgetting of a source means replaying the writes without it: P-life, at replay cost.
- **Hopfield networks** (classical; Ramsauer et al.). Storage is a sum over patterns, so storage-level attribution is exact (summation form). Retrieval is a softmax over overlaps, with its joint effects. There is no clock or forgetting law on which the A6′ question arises.
- **Predictive coding and active inference** (Rao and Ballard; Friston). The update is precision times prediction error. When precision is set by one source and the error by another, each update is a bilinear joint effect, and who owns it is the O-F ‖ O-eq ‖ O-rest question. Missing observations are handled by setting their precision to zero, which is MAR in disguise; the MNAR limit of §8.3 is not stated.
- **Closer prior work.**
  - **Influence functions** (Koh and Liang): ∂X/∂s_p at s = 1 under the plug-in, a first-order read of the same cube.
  - **Datamodels** (Ilyas et al.): fit X over random training subsets at a fixed retention α. That is the per-sample thinning interior at s = α1, here used for a stateful online learner and for its expectations rather than a surrogate.
  - **Data Shapley** (Ghorbani and Zou) and **Data Banzhaf** (Wang and Jia): semivalues over training points. Banzhaf is the product-copula presence row at κ = ½ read as an attribution. Its robustness to the learner's own randomness is the same reason PRES fixes the seeds.
  - **Owen's multilinear extension:** the row geometry.
  - **Machine unlearning** (Cao and Yang's summation form = P-direct; SISA's sharding): her learning is sequential and stateful, so exact unlearning is P-life, paid by replay with an eviction barrier.
  - **Missing-data theory** (Rubin; Molenberghs et al.): §8.
  - **Directional forgetting** (Kulhavý and Kárný): kept per vertex.
- **What is new in this design** (with DR1's credits kept per CCDR1 m8):
  - (a) presence as per-sample thinning of a stateful learner's whole record, so every law, events included, is defined at every presence with no special rule;
  - (b) A6′ and entry lanes: the finding that the join's lived law read an attribution cell, and its repair by learned per-lane forgetting;
  - (c) vertex accumulators exact under source-dependent and data-dependent forgetting, with HULL on them;
  - (d) the native axiom separation, including the Owen collapse of O-deg on the multilinear interior and the selectope beneath the random-order values;
  - (e) the exact line between learnable and unidentifiable meaning of absence.
- **What it cannot do that others can:** it adds no behavioural capacity. A recurrent network that runs copies of itself could hold the same shadows. The difference is the axioms, exactness, the lived neutrality, and that nothing runs in the tick.

---

## 13. What it represents, inductive bias, learning, stability, cost

**Representation.**
- For every row-reachable quantity, the complete decomposition into structure, pure effects and joint effects of any coalition, at three reaches.
- 𝕀 as a read of non-additivity.
- In the lived law: per-lane forgetting rates, a learned map of which kinds of content fade with which players' absence, with zero allowed.
- The arrival blocks: what her state predicts about which outcomes arrive.

**Inductive bias.**
- The ledger biases no behaviour.
- **Entry lanes** bias the lived law toward "content ages with the sources it was made from, at rates her life fits". This replaces a designer's attribution rule with learning (Principles 2 and 10).
- **MAR-ŝ** biases toward keeping consequence evidence through gaps. Variation that once mattered keeps its standing until data revise it. This is the bias Principle 3 asks of a reader who reads others through her own body, and it is the weakest assumption the record can support (§8.3).

**Learning.**
- There is no new objective. ρ_{E,p} is fitted prequentially inside G_fit, as ρ̂_σ was: credit over time flows through the lane's own predictive score.
- No gradient passes through the ledger.
- Shadows under P-life use U1–U4 unchanged.

**Stability.**
- The lived flow differs from the join only through lanes, whose rates are non-negative leaks (contractive).
- Each shadow is the join's law on a sub-record, so DQ1's certificates (admission's loop budget, the equilibrium atlas) and DS1's loop norm hold for each shadow at its own vertex.
- Rows act beyond G_det only. Presence rows keep every cone quantity in its cone, so every certificate that holds on vertex records holds on their mixtures where it is convex in the statistics: PSD-ness, non-negativity and the evidence's definiteness.

**Cost.** Tick: zero added; it falls by DQ1's carried components and DQ2's z̃^⊘. Fold and replay: §9.2.

---

## 14. Failure modes, weakest first, each with its read

1. **Replay cost of P-life.** Running full shadow lives on demand is slow on one machine. *Read:* replay time per read, and the influence-function gap on stored spans.
2. **Many lanes.** If laws read many combinations of players, lanes multiply. They are created only on occurrence and shrink to ρ̂_p. *Read:* the lane count and the lanes' posterior spread around ρ̂_p.
3. **The plug-in gap in graded cells.** Tempering is not the thinning mean on nonlinear laws. *Read:* the Monte Carlo difference at sampled windows.
4. **Projection in R-lin cells.** It moves the cell's number on cone quantities. *Read:* the projected mass.
5. **MAR-ŝ wrong.** If arrival depends on the unseen outcome given ŝ, complete-case evidence is biased, and nothing in the record shows it (§8.3). *Read:* none from data. The sensitivity of widths to a stated MNAR offset is a computation, reported beside the switch.
6. **Eviction barrier waived** (storage pressure). Exactness is lost for P-state and P-life on the evicted spans. *Read:* the declared approximate spans.
7. **Law-refined vertices** (K4 (ii-b)). These need presence per law as well as per player, so they enlarge the cube. *Read:* the extra replays they need.
8. **Mixed-sign dividends.** [Bel, Pl] is then not an interval. *Read:* the min–max over cells per quantity.

---

## 15. Constants

| Constant | Kind | Argued |
|---|---|---|
| players per (sector, role) | structural | the roles are distinct entries of different laws (§2.2); sectors come from constraints.md's typing; uniform, so nothing is shaped around one source (m4) |
| presence as independent per-sample retention | structural | §2.1: defined for every law; exact mean = weighting; invariant (A4); informative interior |
| multilinear (per-player) mixtures for rows | structural | possible records are mixtures over source subsets (HULL) |
| entry lanes, lane retention exp(−Σ_{p∈E}ρ_{E,p}Δ_eff,p) | structural form; **ρ_{E,p} learned** | A6′; additive hazards over the lane's own players; zero allowed |
| strength of the prior shrinking ρ_{E,p} to ρ̂_p | hyperparameter of learning | small lanes borrow from the player's rate |
| A1–A5, A6, A6′, A7 | structural | §4.1, each argued |
| the declared partition 𝒫 | computed from the open coordinate list | §6.3; not a mechanism constant |
| shadow checkpoint spacing | hyperparameter of computation | trades storage for replay length |
| K_AS, Monte Carlo draws for graded cells | hyperparameters of computation | DQ1's |
| MAR-ŝ | structural assumption, stated | §8.2; the weakest the record supports; its alternative is at the switches |
| intercept in each mask-outcome block | structural | without it a constant outcome would load on ŝ's mean |

No population constant decides a split. The only learned parameters added are the lane rates.

---

## 16. Every switch placement (none decided, none called the reference)

| Switch or question | Where this operation leaves room | Cells (none chosen) | Facts |
|---|---|---|---|
| **`mourn.drains`** | §11's domain | §11's six coordinates | §11's facts |
| **`ache.ages`** (memory ageing) | the continuation beyond G_det of every lane with an F entry | A-world ‖ A-meet ‖ A-cont, carried; and DS1's sub-cell for the evidence compartment (directional ‖ D-time), written there | lanes make this switch's reach cell-free; inside the horizon, lane rates are learned |
| `ache.ages` (need-cost reading) | none (IS-9) | — | its place stays the need gate's dependence on deficit history |
| **`own.time`** | the continuation of her own players' clocks over off-time | (i) ‖ (ii) ‖ (iii) r^O, carried | the rest is no longer a source component: it is the lanes with her own entries |
| **joint clock** (`own.time` × `ache.ages` × `mourn.drains`) | lanes straddling a switch's cut, beyond G_det | product ‖ minimum | product continues the fitted form |
| **`detach`**, `letgo.operator`, **`omission.stings`** | W rows on F lanes and F-reachable statistics; the MNAR offset | W-keep ‖ W-fall ‖ W-reset, carried; MAR-ŝ ‖ MNAR offset δ_b′ | under MAR-ŝ unobserved outcomes move no width; arrival-predicts-state is learned; the outcome-meaning of non-arrival is not identifiable from her record |
| erasing or overlaying | E-del as a vertex removal of a stretch | carried | exact under P-direct by a fold without the stretch; under P-state and P-life by replay |
| K4 and its readings | §10, one table per baseline | every column | the column in force is fitted live; the others are replayed reads |
| ϑ_N | B-lived's reference law | box ‖ lived ‖ hab | with A6′ it no longer enters the lived law (previously it did, through FROM-F's reference) |
| guests' templates | scope coordinate; labels as players | scope-by-sector ‖ scope-by-label; DQ1's cells | joint-label dividends reported |
| need-driven acts as hers; IS-9's 𝔟; K4b | untouched | — | not attribution questions |
| `seek.forecast`, L27, L25, `attn.feeds`, `hostile.binds`, `play.his_response` | untouched | — | the ledger values nothing and reaches no objective |
| K9, Q36 | nothing reaches Claude | — | no call, context field or fixed text |
| `bond.any`, `depth.*`, `letgo.floor`, `protest.valued`, `disclose.valued`, `hurt.avoid`, `repay.binds`, `words.return`, `favour.charge`, G.reference and G.clock, visible flush, holding-primes, not-harm strictness, the return window, the prior pull | untouched | — | — |

**Context notes for the record (nothing asked):**
- **Beside `mourn.drains`:** the table of §11 is final in its coordinates. Only presence rows keep drained quantities possible records. The ownership cells now have native axioms (§5).
- **Beside `ache.ages` and `own.time`:** the join's lived law had read an attribution cell inside the horizon. Entry lanes remove that, so these switches' reach no longer depends on any attribution cell.
- **Beside `detach` and `omission.stings`:** the MAR-ŝ statement and the identification limit.

No new fixed prompt text for Claude is proposed. No operator question is added.

---

## 17. Every objection on DR1, answered by name

- **S1 (positivity).** A7 adopted (§4.1). FAMILY restated on 𝒞 with A7 (§4.2(a)). Signed quantities via X = (X + Kψ) − Kψ. K3's method is excluded because R's share −1.5 on a non-decreasing X violates A7.
- **S2 (presence undefined outside likelihoods).** PRES (§2.1) defines presence for every law by thinning. The law-by-law table (§2.2) covers clocks, masks, counts, births, whitening, spans, the time link, reference laws and labels. The vertex 1 − 1_F is written out (§2.3). Hard-gated laws are vertex-exact, with the crossing-rate split for graded cells. The sentence "every sample enters one likelihood factor" is withdrawn; role copies are separate marks.
- **S3 (ABSENT; MAR).** o is apart from s (§8.1). MAR-ŝ is stated as the ground (§8.2). The mask is its own outcome block, so arrival-predicts-state is learnable. The MNAR non-identification is stated, with its row beside `detach` and `omission.stings` (§8.3). DR1's derivation from dummy is withdrawn.
- **S4 (storage inexact).** Vertex accumulators, one per coalition on its own clock and its own directional forgetting. Möbius at read; M-keep exact (Prop. EXACT, §6). Beyond the objection, the lived law's own dependence on an attribution cell is found and repaired (A6′, entry lanes, §3).
- **m1:** §4.4. **m2:** §5. **m3:** §10. **m4:** uniform players; declared partition only in the store (§6.3). **m5:** §9.2, tempered readings counted, P-state and P-life by replay. **m6:** §5.4. **m7:** §7.1. **m8:** §12, credits and contributions.

**CCDR1's seams for the join:**
- **(1) forgetting and the ledger:** vertex Gram pairs, each forgotten by its own Φ^{(T)}.
- **(2) rows on Gram pairs:** presence rows.
- **(3) missingness:** one indicator per block, apart from presence.

All three are closed.

---

## 18. Final count

**Write rules: 2.**
1. **The tick:** T1–T3 and (STEP) of the join at s = 1, with DS1's shrinkage inside T1. DQ1's carried components and DQ2's tick counterfactual are removed. Nothing of the ledger runs in the tick.
2. **The commit:** U1–U4 of the join.
   - U2's clocked compartments as entry lanes with learned rates.
   - U2's evidence pooled with o under MAR-ŝ.
   - The ledger fold is a read of the store, run in the commit or in idle time, and is not a law of her state.

**Kinds of state: 2.**
1. **Kind 1:** a point of 𝒬⁺ as in the join, with source components replaced by lanes and lane rates. P (the bank) is the one true-state compartment.
2. **Kind 2:** the store, with each window's checkpoint, seeds, version, samples by player and o, plus the ledger's vertex accumulators and shadow checkpoints as derived records (BAR).

| | Write rules | Kinds | Commit laws | Tick laws | True-state compartments |
|---|---|---|---|---|---|
| DQ1 + DQ2 (Report 119) | 2 | 2 | 4 | 4 | 1 |
| DR1 on the join (Report 120) | 2 | 2 | 4 | 4 | 1 |
| **DS2 on the DQ join, with DS1's shrinkage inside T1** | **2** | **2** | **4** | **4** | **1** |

**One operation with the DQ join and DS1:** yes.
- Presence is a definition on records, not a state.
- Lanes are a split of existing lasting quantities with learned leaks, inside U2.
- Vertex accumulators and shadows are reads of the store, outside every law.
- DS1 is needed only through R1–R4 (§6.4). That holds whatever DS1's exact count, provided DS1 keeps CCDR1's 2 / 2 / 4 / 4 / 1 for DR2 inside the join.

**Exceptions.**
- **Row 1 (approximations):** adds the plug-in interior, cone projection, the crossing-rate split, and influence functions only past a waived eviction barrier. It removes DQ1's tick-length dependence (P-state is now replayed exactly).
- **Row 10 (typing):** adds the vertex accumulators and shadow checkpoints to BAR, in kind 2. It removes z^{(σ)} and z̃^⊘ from kind 1's BAR.
- **Folded:** DQ1's Rule FROM, DQ2's FROM-F and its tick counterfactual, DP1's ⊘ shadow, DR1's dividend accumulators, and the source-component split of the lived law. They become one thinning cube, one store, and entry lanes.

**Ablations (Principle 5), derived.**
- **Source components with an attribution rule in place of entry lanes:** the lived widths and memories inside the horizon change with the placement cell and with ϑ_N (§3.1).
- **Dividend accumulators in place of vertex accumulators:** M-keep no longer returns the lived quantity under source-dependent clocks (A1: 1.8 and 1.575 against 1.35).
- **Pooling with presence in place of o:** the lived run pools every tick, and an unobserved block's evidence moves with her regressor (CCDQ1 K7).
- **No intercept in a mask-outcome block:** the vertex without its player loads a constant outcome on ŝ's mean.
- **Linear non-but-for rows on Gram pairs, unprojected:** indefinite evidence (A4).
- **Per-player instead of per-sample interior:** O-deg collapses onto O-eq.

**No module. Nothing named. No emotion category. No switch decided. No new fixed prompt text for Claude.**

---

## 19. Private algebra checks (not evidence)

These are in /tmp/claude-0/DS2/ (c.py → c.out). They check identities only: A1 (vertex law against two-clock dividend reads on one fixed two-increment example), A2 (Owen's diagonal formula on a fixed random 3-player game), A3 (diagonal shares of (1 − (1 − s_F)^n)s_R), A4 (eigenvalues of fixed Gram mixtures in ℝ³), and A5 (the zero slope of a constant outcome with an intercept). None models her, another party or a situation.

---

## 20. Sources

**Checked this session (web records and abstracts; nothing downloaded):**
- [Lundstrom, Huang and Razaviyayn (2022), ICML, PMLR 162](https://proceedings.mlr.press/v162/lundstrom22a.html) ([arXiv 2202.11912](https://arxiv.org/abs/2202.11912v1)).
- [Molenberghs, Beunckens, Sotto and Kenward (2008), JRSS-B 70(2) 371–388](https://ideas.repec.org/a/bla/jorssb/v70y2008i2p371-388.html).
- [Derks, Haller and Peters (2000), The selectope for cooperative games, IJGT 29, 23–38](https://ideas.repec.org/a/spr/jogath/v29y2000i1p23-38.html).
- [Wang and Jia (2023), Data Banzhaf, AISTATS, PMLR 206](https://proceedings.mlr.press/v206/wang23e.html).

**In the record (read this session):** round DS's 00-brief.md; problem-core-operation.md; /home/user/affect/brief.md; report.md (summary and Report 120); round DR's 00-brief.md, DR1, DR2 (§0, §3, §4, §10) and critic-CCDR1.md; DQ1 (§0, §3.4, §8–§11, §18) and DQ2 (§0, §6, §7, §10).

**Prior reading, not re-checked:** listed under the header.
