# DD4: Need odds on her own record. A memory's retrieval strength is the predicted odds that it will be the source of her next taken site. The odds come only from the recurrence statistics of that memory in her own record. They factor in two parts. The **history factor** is a self- and cross-exciting intensity over the memory's past credited uses. It is carried as O(L) exponential traces on the line's geometric ladder, with a per-memory posterior over how long its recurrences persist. The **context factor** is the memory's footprint likelihood of the present cue (content and, inside a label, the body-reading key), at unit exponent. ACT-R's base-level activation is the history factor's prior-only limit (ln Σ t_j^{−d}, exact to a constant over the ladder's span). Its retrieval threshold is the newborn mass. Its partial matching and spreading activation are the context factor and the cross-excitation row. Its Luce rule is the posterior over sources. The line's floor, share target, recall share and recall exponent are removed (four learned blocks; the hazard is kept for newborns only). Retention and recall become one prior over every entry, retained or dormant. Need may **key**: it is a cue at unit weight, and it routes a site's credit inside a label. Need may never **weight**: not the credit, the kernel, the clock, a cue's exponent, or a read. A read never writes an occurrence. Power-law loss, frequency, Jost's law, the spacing crossover, the fan effect and a recall barrier that grows as d·log(gap) follow as consequences. Nothing is named. 2 write rules, 2 kinds of state.

Designer DD4, round DD (a widening round; full pace), 2026-12-14. Slot (00-brief.md, DD4 row): *new field: rational analysis of memory and cognitive architectures. Memory from need-free statistics of her own record. Retrieval strength as the predicted probability that an item will be needed, from her own record's recurrence statistics (Anderson–Schooler; ACT-R base-level activation, partial matching, spreading activation). Set against DC6's copies and DC2's keys: what need may key and what it may never weight. What one operation gives of the field's regularities, as consequences only, nothing named.*

**Read (binding).**
- Round DD's 00-brief.md and problem-core-operation.md.
- report.md: the summary after round DC, and Reports 105, 102 and 101 (the site rule: need may choose what a memory sees, never how it counts it).
- On memory and keys:
  - CZ6, §§0–3.2 (the family, HAZ/FLR/PRI/BIR, Bjork's two strengths);
  - DA6, its nine statements and §§6–7 (keyed slots, footprints, ONE, SPLIT, KT, credits);
  - DB6, its statements, §3 (ladder, recall, crowding) and its count;
  - DC2's and DC6's statements;
  - DC1 §5 (the count convention);
  - critic-CCDC2 §10 (where this slot was proposed).
- ripgrep over research/ for Anderson–Schooler, Anderson–Milson, ACT-R, base-level activation, spreading activation, partial matching, Hawkes, ddCRP and distance-dependent CRP, Bousquet–Warmuth and "decaying past", Pavlik, Petrov, Jost, the fan effect and the testing effect.

**Independence.** I read no other round-DD design.

**What the record already has** (so it is not claimed here):
- **Retrieval odds as need odds:** Anderson and Milson (1989) and Anderson and Schooler (1991) are credited by CB2, CC1, CV5, DA1 and DA6 as a reading of the abundance, never as its law.
- **Power-law forgetting** comes as a Gamma frailty (CV5) or from a variance ladder (DB6, DC6 LAD).
- **Jost's law** is credited for the body (CU3, CV5).
- **Two clocks per memory** ("world time or chances to meet") are learned per memory (CB line, CCB1's placement at `ache.ages` and `own.time`).
- **Mixing past posteriors and Fixed-Share** (CX5, CY1, CY6) are credited as the abundance's tracking scheme, but not the decaying-past scheme.
- **Hawkes branching posteriors** are used as credit in the IS-v2 line (CG4, AQ4), never for memory strength.
- **Latent-cause memory** (Gershman et al. 2017) is credited by CZ6 for recall, not for its temporal prior.
- **Not in the record:** ACT-R's equations, the distance-dependent CRP, Pavlik–Anderson's spacing, the decaying-past MPP scheme, the testing effect and the fan effect.

**Primary sources checked this session** (web search, records, abstracts and one full-text page; nothing downloaded):
- Anderson, J. R. and Schooler, L. J. (1991), "Reflections of the environment in memory", *Psychological Science* 2(6): 396–408. Availability tracks the frequency, recency and pattern (spacing) of past exposures. The environment's need statistics (newspaper headlines, speech to children, electronic mail) show the same functions. Odds are preferred over probabilities.
- ACT-R's declarative equations, from secondary teaching and review sources:
  - B_i = ln Σ_j t_j^{−d}, derived from Anderson–Schooler;
  - A_i = B_i + Σ_j W_jS_ji;
  - a partial-matching penalty proportional to mismatch;
  - a retrieval threshold below which retrieval fails;
  - the fan effect lowers S_ji as a cue's fan grows.
  - The exact form S_ji = S − ln fan_j is prior reading (Anderson and Lebiere 1998), not confirmed this session.
- Pavlik, P. I. and Anderson, J. R. (2005), *Cognitive Science* 29: 559–586. Each presentation's power-law decay rate depends on activation at the time of presentation. ACT-R had no mechanism for spacing before it. The spacing benefit grows with practice and with retention interval.
- Gershman, S. J., Monfils, M.-H., Norman, K. A. and Niv, Y. (2017), "The computational nature of memory modification", *eLife* 6: e23763. Full text read, model section.
  - The latent-cause prior is P(z_t = k) ∝ Σ_{t′<t} K(τ(t) − τ(t′))·𝕀[z_{t′} = k] for an old cause and α for a new one, with K(Δ) = 1/Δ.
  - It is credited to Zhu, Ghahramani and Lafferty (2005) and stated as a special case of Blei and Frazier's (2011) distance-dependent CRP.
  - Anderson–Schooler is not cited for the kernel.
  - A retrieval trial is a world presentation and is treated as any other trial.
- Bousquet, O. and Warmuth, M. K. (2002), "Tracking a small set of experts by mixing past posteriors", *JMLR* 3: 363–396. Also Koolen and van Erven's account of its decaying scheme: the coefficient of past posterior q at trial t is proportional to 1/(t − q)^ρ, which lets previously good experts "glow" and recover quickly.

Everything else is prior reading, marked in §12.

**No validation was run.** No person, party, situation, scripted partner, gate or benchmark is modelled. The equation checks are in /tmp/claude-0/dd4/chk.py and chk2.py, with output in chk.out. Each evaluates a closed form on fixed numbers.

| Id | What | Result |
|---|---|---|
| K1 | Ladder τ_ℓ = 2^ℓ (34 rungs), weights τ_ℓ^{−d}·ln r, against Γ(d)Δ^{−d}, d = 0.5 | ratio 1.0000, 0.9999, 0.9996, 0.9987, 0.9959, 0.9871 at Δ = 1…10⁵: ACT-R's base level is the ladder's prior-only read, within 1.3 % over the span |
| K2 | Five uses massed (0–1) against spaced (−79…1, every 20), same last use; need at retention R, with per-entry class posterior (HIST) and without (prior only) | posterior: massed higher at R = 1 (0.59 against 0.029), spaced higher from R = 4 on (0.017 against 1.5e−4 at R = 16). Prior only: massed ≥ spaced at every R. The crossover needs the posterior (Prop. LIN) |
| K3 | Uniform stream of rate ν = 1 for 5 000 units, β = 0.5: largest class intensity | 0.4990 ≤ βν = 0.5. A total-intensity bound holds for life (Prop. BND) |
| K4 | Newborn share against old entry: Λ/(α + Λ) against ACT-R's logistic 1/(1 + e^{−(A − τ)}) with τ = ln α | 0.710950 = 0.710950 |
| K5 | −log Λ for one past use after gap Δ (ladder of K1) | 0.58, 1.73, 2.88, 4.04 at Δ = 10…10⁴: slope d·ln 10 = 1.15 per decade |
| K6 | Ratio of an old use's intensity (at 0) to a recent one's (at 9) as silence grows | 0.725, 0.958, 0.996, 1.000: recent and older uses converge in silence (temporal compression) |

---

## 0. What this design changes in the line, in one table

| Line now (CZ6 → DA6 → DB6, kept by DC1) | Here |
|---|---|
| Prior over slots: (HAZ) mover–stayer hazard ψ ∈ ℝ⁴; (FLR) floor rate λ; share target u_b; then (PRI) | HAZ kept as the **newborn** mass only. FLR, u_b and PRI's mixing are replaced by **OCC**: each old entry's prior is its own occurrence intensity |
| Recall: birth kernel share a, recall weights w_k ∝ v_k^γ (storage to a learned power; frequency only) | No recall share and no γ. Dormant and retained entries share one prior, Λ_k(t), which carries frequency, recency and spacing |
| Retrieval strength: "never in silence; elapsed time shifts mass to newborns at the next taken site" (qΔ, uniform over retained slots) | Nothing is written in silence, but the history factor is a function of elapsed time and is read lazily. The **ranking** among old entries changes in silence (Jost's law, compression, K6) |
| Key footprint log 𝒩(q; m_i, S_i) as "encoding specificity, derived" (DA6, DB6) | The same term, typed as the **context factor** at unit exponent. A spreading row (cross-excitation between entries) is added as a field |
| Site rule: need chooses what a memory sees, never how it counts it | Stated as a key/weight table over the five places ACT-R lets a quantity move activation (§4). One new item: **reads never write an occurrence** |

---

## 1. The operation in one paragraph

Each learned block b carries, on its one record 𝓡_b (RK, keyed inside a label as in DA6/DB6), a family of **entries**. Each entry is either retained (a component of the carried point) or dormant (an entry in the store). Besides its content moments, key footprint and storage strength, every entry carries an **occurrence state**: for each clock c and each rung ℓ of the shared ladder, a trace h_{icℓ} of its past credited uses, decayed at τ_ℓ, and a log-likelihood ℓℓ_{icℓ} of those uses under the hypothesis that its recurrences persist at that rung on that clock. At a taken site, every entry's prior odds of being the source are its **history factor** Λ_i(t). This is the posterior-mean intensity Σ_{c,ℓ} w_{icℓ}·β·h_{icℓ}(t)/τ_ℓ, plus the cross-excitation it receives from entries used just before it. The newborn takes the hazard's mass. The posterior source is the Luce product of history, context (footprint likelihood of the present cue at unit exponent) and the content evidence. The posterior credit ρ_i (Σρ = 1 per site, whatever her need) is added to the entry's traces and likelihoods. The carried point keeps the M_b entries of highest Λ, and the rest live in the store, searched by a bound that only loosens in silence. Readers read; no read adds an occurrence.

**One-line forms** (block b; entries 𝓔_b = 𝓘 ∪ 𝓓; clocks c ∈ 𝒞; rungs ℓ = 1…L):

  trace:  h_{icℓ}(t) = Σ_{s∈𝓡_b, t_s<t} ρ_{is}·e^{−(t^c − t^c_s)/τ_ℓ}   (TRACE)
  history: Λ_i(t) = Σ_{c,ℓ} w_{icℓ}·β·h_{icℓ}(t)/τ_ℓ + Σ_{k∈𝒜(i)} a_{ki}·Σ_{c,ℓ} w_{kcℓ}·β·h_{kcℓ}(t)/τ_ℓ   (HIST)
  persistence posterior: w_{icℓ} ∝ π_{cℓ}·exp ℓℓ_{icℓ},  ℓℓ_{icℓ} ← ℓℓ_{icℓ} + ρ_{is}·log(β h_{icℓ}(t_s⁻)/τ_ℓ) − β·ρ-mass compensator   (PERS)
  prior: n̄_new = π_t (HAZ, unchanged);  n̄_i = (1 − π_t)·Λ_i(t)/Σ_{k∈𝓔_b}Λ_k(t)   (OCC)
  context: C_i(z_t, q_t) = log 𝒩([c(z_t); ζ_t]; m_i, S_i + Σ_cue)   (CTX; ζ only for R(b) ≠ ∅)
  posterior credit: ρ_{is} ∝ n̄_i·e^{C_i}·Z_i(y_s | z_s, ζ_s),  Σ_i ρ_{is} + ρ_{new,s} = 1   (CRED)
  step: (θ_i, P_i) by the line's STEP at weight ρ_{is}; v_i ← v_i + ρ_{is}δτ_i; TRACE and PERS at weight ρ_{is}   (EV)
  carried set: 𝓘 = the M_b entries of largest Λ at the last taken site; others to the store with their occurrence state   (DOR♮)
  recall bound: Λ_k(t) = Σ_{c,ℓ} w_{kcℓ}β h_{kcℓ}(t_k^last)e^{−(t^c − t^{c,last}_k)/τ_ℓ}/τ_ℓ ≤ Λ_k(t_k^last) (exact per class, monotone); certified top-k as DB6   (REC♮)
  read: unchanged (the join's reads). **No read writes TRACE, PERS or 𝒜.**   (READ)

Z_i is the line's exact evidence. STEP, Π (join, lump, drop, promote), the commit and the keyed footprints are DB6's and DC1's, unchanged.

---

## 2. Objects and shapes

| Symbol | Shape | What | Status |
|---|---|---|---|
| 𝒞 | small set, here 2 | clocks: t^{wall} (elapsed time of the record) and t^{site} (count of b's taken sites) | structural, argued §3.4; prior over clocks at `own.time`/`ache.ages`'s place |
| τ_ℓ = τ_1 r^{ℓ−1} | L rungs per clock | the ladder: DB6's geometry, τ_1 the tick, τ_L the span of a life | τ_1, r: structural (DB6 C2); L: commit, priced on 𝓡_b |
| h_{icℓ} | ℝ₊^{|𝒞|L} per entry | occurrence traces, stored at t_i^{last} and decayed lazily | field of the component (point) or of the store entry |
| ℓℓ_{icℓ} | ℝ^{|𝒞|L} per entry | persistence log-likelihoods | same |
| w_{icℓ} | simplex over 𝒞 × [L] | persistence posterior, derived from π and ℓℓ | a read, not stored |
| π_{cℓ} | simplex, per pool | persistence prior | **learned** |
| β | ℝ₊, per pool | branching: expected credited recurrences per use | **learned** |
| 𝒜(i), a_{ki} | ≤ J pairs per entry | cross-excitation: the J entries whose uses most often precede i's, with weights | field of the entry; a_{ki} are smoothed counts (inference, not parameters); J is structural |
| H_{cℓ} | ℝ^{|𝒞|L} per block | aggregate Σ_k w_{kcℓ}h_{kcℓ} for the normaliser | field of the block's index root |
| π_t | scalar | newborn mass from (HAZ) | as CZ6/DA6 |
| (θ_i, P_i), (m_i, S_i), v_i | as DB6 | content, joint key footprint, storage | unchanged |

**Shapes check.** (OCC) gives n̄ on 𝓔_b ∪ {new}, which sums to (1 − π_t) + π_t = 1. Λ_i ≥ 0. Λ_i > 0 for every entry with at least one credited use, so no old entry's prior is ever exactly 0, and the power law has no zero. (HIST) is a non-negative combination of traces. The carried point holds at most M_b + 1 components, each with 2|𝒞|L + 1 extra floats and J pairs.

---

## 3. The step, row by row

### 3.1 The history factor is a recurrence model of her own record

**Generative reading.** The record's taken sites are a superposition of point processes, one per entry, plus a novelty process.
- Entry i's process is self-exciting with no baseline: each credited use begets future uses of the same entry at rate β·g(Δ). The kernel g is one of the ladder's exponentials, and the entry's rung and clock (c, ℓ) are latent, with prior π.
- Cross-excitation lets a use of k beget uses of i at rate a_{ki}β·g_k(Δ).
- Novelty is the line's hazard.

Given that a site occurs at t, the probability that entry i is its source is its intensity's share. That is exactly (OCC). With hard credit and K(Δ) = 1/Δ, this is the time-sensitive CRP (Zhu, Ghahramani and Lafferty 2005), the distance-dependent CRP's special case (Blei and Frazier 2011) that Gershman et al. (2017) use for latent causes. With soft credit and a fixed class mixture, it is Bousquet and Warmuth's (2002) decaying-past mixing scheme with ρ = d (§3.2).

**Why a recurrence model is the rational form.** Anderson's rational analysis (1990; Anderson and Milson 1989) sets an item's retrieval odds equal to its need odds. It writes them as a history factor (the item's own past use pattern) times a product of context factors (the likelihood ratio of each present cue). Anderson and Schooler (1991) measured the history factor in three environments and found power-law recency, frequency summation and a spacing interaction. Here the "environment" is her own record, and an "item's need" is the event "this entry is the source of the next taken site". The line already defines retrieval strength as the log prior mass with which an entry enters the next evidence comparison (CZ6). So the rational analysis does not add a quantity. It replaces the *law* of that quantity: in place of a change hazard plus a mixing floor plus a share target, the entry's own recurrence statistics.

### 3.2 The prior-only limit is ACT-R's base level (Prop. BL)

Fix w_{icℓ} = π_{cℓ} (no posterior), one clock, and π_ℓ·β/τ_ℓ ∝ τ_ℓ^{−d} on a geometric ladder. Then

  Λ_i(t) ≈ β′ Γ(d)·Σ_s ρ_{is}(t − t_s)^{−d}   over τ_1 ≪ t − t_s ≪ τ_L,

since Σ_ℓ τ_ℓ^{−d}e^{−Δ/τ_ℓ} ln r → ∫τ^{−d}e^{−Δ/τ}dτ/τ = Γ(d)Δ^{−d} (K1, within 1.3 % over five decades). So log Λ_i = B_i + const, where B_i = ln Σ_j t_j^{−d} is ACT-R's base-level activation with soft use counts.

Three identities follow at once.
- **(a) Threshold.** For one old entry against the newborn, n̄_i/(n̄_i + n̄_new) = 1/(1 + e^{−(A_i − τ)}), with A_i = log Λ_i and τ = ln[π_t·ΣΛ/(1 − π_t)] (K4 checks the identity Λ/(α + Λ) = logistic(A − ln α)). ACT-R's retrieval threshold is the newborn's log odds, and its noise s is fixed at 1 by Bayes. In ACT-R, retrieval failure means "no chunk above τ". Here it means "the newborn wins the credit", so a new memory is formed from the site's content.
- **(b) Decaying past.** Bousquet–Warmuth's decaying scheme mixes past posteriors with coefficients ∝ (t − q)^{−ρ}. Summed by entry, that is Σ_q (t − q)^{−ρ}ρ_{iq} = e^{B_i} with soft credit. ACT-R's base level is therefore the MPP decaying-past prior, and its tracking-regret bound applies to the history factor (§5.2).
- **(c) Attention with a log-distance bias.** Softmax attention over the record's sites with logit q·k_s − d·log(t − t_s), grouped by the entry each site is credited to, gives weight ∝ e^{B_i + q·k_i} per entry when k_s = k_i. That is ACT-R's activation (base level plus context match) under the Luce rule. A logarithmic distance bias is KERPLE's log variant (Chi et al. 2022, prior reading).

I found no prior statement that (a)–(c) are one object. I claim this joining only narrowly: each identity is one line, and every piece is credited.

### 3.3 Spacing needs the persistence posterior (Prop. LIN)

**Prop. LIN.** Let a history factor be linear in past uses with a non-increasing kernel, Λ(t) = Σ_j κ(t − t_j). Take two histories with the same number of uses, matched in order, where every use of A is no earlier than the matching use of B. Then Λ_A(t) ≥ Λ_B(t) at every t after both. *Proof:* term by term, t − t^A_j ≤ t − t^B_j, and κ is non-increasing. ∎

So no linear history (ACT-R's base level, any SSM's fixed decay mixture, attention with any non-increasing distance bias) can give a spaced history more strength than a massed history that ended at the same time. Anderson and Schooler found exactly that reversal in the environment, at long retention intervals. Pavlik and Anderson (2005) added it to ACT-R by a heuristic: decay depends on activation at presentation.

Here it follows from inference. A massed history is likely under short-rung hypotheses and unlikely under long ones, because the compensator penalises a long rung that predicts recurrences which never came. A spaced history is the reverse. The posterior w_{icℓ} moves accordingly, and the predicted intensity at long retention follows the long rung for the spaced entry only. K2 shows the crossover: massed ahead at R = 1, spaced ahead from R = 4 on. Without the posterior, massed is ahead at every R.

**Prop. LIN′ (the reversal is state-dependent decay, not input-dependent decay).** The effective decay of entry i depends on w_i, a function of i's own past. Mamba's Δ(x_t) depends on the present input only, and the state stays linear in past inputs given the Δ sequence. A selective SSM fed the same sequence of uses therefore falls under LIN whenever its Δ sequence is the same for both histories (identical inputs at each use). It can reproduce the reversal only if its input carries the history, which moves the computation outside the scan.

### 3.4 Clocks, and where `own.time` and `ache.ages` sit

The ladder runs on two clocks: the record's elapsed time, and the count of the block's taken sites. Each entry's persistence posterior weighs both. That is CCB1's "two hazards, one per clock, learned per memory", carried here into the history factor.

What remains at the operator's place is unchanged: the prior π over clocks for a young life, and whether elapsed time on the wall clock includes time when she is not running. This design leaves room on both sides and decides neither. Under either reading, every quantity is a functional of the record's time stamps, which are need-free.

### 3.5 Spreading: cross-excitation between entries

ACT-R's spreading activation lets chunks in buffers raise the activation of their associates, with S_ji ≈ log[P(i needed | j present)/P(i needed)]. Here, a use of k raises i's intensity by a_{ki}·(k's posterior-mean intensity) (HIST, second term).

The weights a_{ki} are the Hawkes branching posterior's smoothed counts: at each use of i, the credit ρ_{is} is split between i's own past (self-excitation) and the J listed predecessors, in proportion to their kernel contributions (the branching-structure posterior; Mei and Eisner 2017, as CG4 used it).

The constraint Σ_i a_{ki} ≤ 1 per k keeps every parent's total offspring rate at most β, so Prop. BND holds with the row on. With exponential rungs, this row is a discounted occupancy over entries: a successor representation over memories (Dayan 1993), the same object Mattar and Daw (2018) call "need" for replay, here estimated from the record and not from a transition model. J = 0 recovers self-excitation only.

### 3.6 Carrying, dormancy and recall

The carried point keeps the M_b entries of largest Λ, evaluated at each taken site. Between sites nothing is written.

A dormant entry is recalled when its n̄_k·e^{C_k}·Z_k earns credit. It then rejoins 𝓘, and the smallest-Λ retained entry leaves. No birth kernel is involved: CZ6's (BIR) recall branch, its share a and its exponent γ are gone. The newborn branch keeps the content-keeping birth.

**Prop. MON (the recall bound only loosens in silence).** Every trace decays monotonically between an entry's uses. So an upper bound Λ̄_k stored at t_k^{last} stays valid for every later t, and per-class aggregates in each node of DB6's search tree decay exactly by e^{−Δ/τ_ℓ}. The certified top-k search needs no refresh in silence. This is a cost property the hazard-and-floor prior did not have: there, the floor's mixing changed every entry's mass at every site.

---

## 4. What need may key, and what it may never weight

ACT-R gives five places where something other than content can move activation. Rational analysis gives each one its Bayesian role. IS-9 per path and the site rule (Report 101) then say which may carry need.

| Place | ACT-R | Rational role | Here | Need |
|---|---|---|---|---|
| **K1. A cue** | a goal slot as a source; partial match on the request | context factor: the likelihood of the present cue under the memory | the body-reading margin ζ (DC2's per-label copy, DB6/DC6's normal coordinates) is a coordinate of the cue in CTX, inside labelled blocks only | **may key** |
| **K2. Routing of a site's credit** | (none; ACT-R credits the retrieved chunk) | posterior source of an occurrence | ρ_{is} uses CTX, so the key routes which entry the site counts for, inside a label | **may key** (need chooses what a memory sees) |
| **N1. How much a site counts** | a presentation adds one t_j | each occurrence counts once | Σ_i ρ_{is} + ρ_{new,s} = 1 at every taken site | **never weights** |
| **N2. Kernel, clock, branching, newborn mass** | d, the decay of each presentation; τ | the environment's recurrence law | π, β, τ_ℓ, clocks, HAZ: need-free per pool | **never weights** |
| **N3. A cue's exponent** | W_j, source activation shared over goal slots | each cue's log likelihood ratio counted once | the exponent on CTX is 1; no W(μ) | **never weights** |
| **N4. A read** | every retrieval is a new presentation (the testing effect) | a read is a function of the state already conditioned on; counting it counts the same evidence twice | no read writes TRACE, PERS or 𝒜 | **never weights**, and no need-free read either |

**Prop. NF (the history factor is need-free per path).**
- (a) In a label-∅ block, every field of the occurrence state is a functional of the record and the tape only.
- (b) In a labelled block, it is a functional of the record, the tape and the label's copy keys (DA6's ONE). The lived body enters only through the reader's gate magnitude, as in the line.

*Proof sketch:*
- RK takes sites independently of need (key, never thin; DA6 KT).
- CRED's normalisation is need-free (N1).
- The kernel and clock are need-free (N2).
- CTX's exponent is 1 (N3), and CTX reads the copy key, never the lived margin.
- Reads add nothing (N4). ∎

**Why each "never" is forced, not chosen.**
- **N1.** A credit of μ_k per site is thinning. CY1/CCY3 showed that it is a fourth route: one block on the same data, means 0.529 and 0.581 under two need histories.
- **N2.** A need-dependent decay makes what lasts depend on a closed need's past through elapsed time. The route is the clock.
- **N3.** A cue exponent W(μ^•) puts the *lived* margin into CRED, hence into TRACE and PERS, hence into what lasts. That is the lived-body route DA6's ONE removed. At W ≡ 1 the factor is a likelihood, and its value at any key, including a satiated one, is the footprint's, not need's.
- **N4.** Inside a label, a read by an open-need reader is need-driven. If it wrote an occurrence, entries a need dwelt on would gain recurrence odds that last after the need closes. That is a route through reads, outside IS-9.
  - A need-free reader's read would not break IS-9, but rational analysis still forbids it: the read is not an observation of the record.
  - So the rule is the same for every reader, and the reason differs.

**What N4 gives up, stated.** A retrieval-practice benefit cannot come from reads. It can come only through the mediator: when her own act makes a content recur in the world and the record takes that recurrence as a site. Whether such a self-caused recurrence counts as world is the exposure cell 𝔡. That is IS-9's open reading, not decided here. Under 𝔡 = 0 it counts, and the benefit can appear. Under the strict cell it is a body reading (DC2), and it does not. Gershman et al. treat a retrieval trial as a world presentation. That matches the permissive cell, not a read.

**Set against DC6 and DC2.** The key is DC2's body-reading margin, which is an index and never an estimand (DC1). In this operation an index is exactly a cue: it enters CTX and CRED, and nothing else.
- DC6's averaged contraction tells how far a stored key can be from the lived margin that would have been read. That gap shows up only as footprint breadth S_i, never in the history factor.
- KEYLESS (DC6: deletion keeps the key on min_{W_k}μ of a read) changes only CTX's share, never Λ.
- A history factor with no key anywhere is the price-free part of the memory. It is identical under every copy policy, so the copy debate (DC1 against DC3 at strict cells) does not reach it.

---

## 5. What the operation can represent, and its inductive bias

### 5.1 Consequences, nothing named

Each item below follows from (HIST, PERS, OCC, CTX), with no term added for it.
- **Power-law loss of availability** over the ladder's span, with exponent set by π (Prop. BL, K1).
- **Frequency** adds through the traces, and **recency** through the kernel.
- **Jost's law and temporal compression.** Of two entries with equal Λ now, the older loses odds more slowly. As silence lengthens, the odds of older and newer entries converge (K6: 0.725 → 1.000), so an older entry regains share against a newer one after a long gap. The line's uniform qΔ shift could not reorder old entries.
- **Spacing crossover** (Prop. LIN, K2). Whether it appears in her life depends only on how her record's recurrences are spaced. This is the round's point: it is learned from statistics, not built.
- **Fan effect.** A cue covered by many footprints gives each a smaller posterior share (OCC's normaliser times CTX), so per-entry odds fall with fan. That is S_ji's −ln fan as a consequence of normalisation.
- **Encoding specificity and state-dependent access** (DA6, DB6), unchanged, now typed as the context factor.
- **Associative chaining.** The use of one entry raises the odds of the entries that have followed it (the spreading row).
- **No lock-in from age** (Prop. BND).

### 5.2 Bounds

**Prop. BND (total intensity bounded for life).** Let ν_max bound the record's site rate over every window of length ≥ τ_1 (on clock c). Then Σ_i Λ_i(t) ≤ β·ν_max for all t. *Proof:* each site carries total credit ≤ 1, each parent's offspring kernels integrate to ≤ β (with Σ_i a_{ki} ≤ 1), and an exponential trace of a rate-ν stream is ≤ ν·τ_ℓ. ∎ (K3: 0.4990 ≤ 0.5.)

So the content-keeping newborn's share is π_t, unchanged from the line. CZ6's Prop. NL and Ville's budget per regime (Prop. V1) hold as stated, because this design does not touch (HAZ) or the regime age.

**Prop. RB♮ (recall barrier).** For a dormant entry with uses at gaps Δ_j, the log prior cost of recall is −log n̄_k = −log(1 − π_t) + log ΣΛ − log Λ_k. Since ΣΛ ≤ βν_max, the barrier is at most log(βν_max/Λ_k). In the prior-only limit, −log Λ_k = d·log Δ + const for one use (K5: slope 1.15 per decade at d = 0.5). It is lowered by frequency and, through PERS, by spaced history.

This replaces CZ6's log(1/(a·w_k)), whose w_k ∝ v_k^γ counted storage and never recency. It is the decaying-past regret term: Bousquet and Warmuth's bound for returning to an expert last good q trials ago grows as ρ·log(t − q).

### 5.3 Inductive bias, and why it fits an internal state

The bias is "**what recurred in her record, recently, often and spaced, is what will be the source next**". It is the bias Anderson and Schooler measured in human environments. It is need-free by construction, so the strength of every memory reflects the world she lived in, never what she wanted while living it. Need then acts only as a cue at a read inside its label (K1). That is the brief's "learning by living" read literally: a memory's availability is a statistic of her life.

---

## 6. How it learns

**Inference (per site, no parameters):** CRED, then STEP at ρ, TRACE and PERS at ρ, and the branching split for 𝒜. This is EM-style mean-field credit. PERS uses the ρ-weighted point-process log-likelihood (Ogata 1981), an approximation with soft marks that is exact under hard credit.

**Parameters:** π (per pool, |𝒞|L − 1 free), β (per pool) and the cross-count smoothing (one Dirichlet concentration per pool). Their objective is the line's one-step predictive evidence of taken sites, log Σ_i n̄_i e^{C_i} Z_i + π_t Z_new.

Its gradient with respect to a prior parameter θ is Σ_i (ρ_i − n̄_i)·∂log n̄_i/∂θ, the usual posterior-minus-prior score. Credit over time is exact and cheap: Λ_i is linear in traces given w. ∂/∂β is closed form. ∂/∂π passes through w by the softmax Jacobian, using quantities already carried. No backpropagation through the record is needed beyond the traces.

**Stability.**
- (OCC) is always a proper distribution.
- Λ is bounded (BND).
- PERS is a Bayesian posterior over a finite class set, and it cannot diverge.
- π is a simplex. β is clipped below the stationarity line implied by ν_max, which the commit sets from 𝓡_b.

**What the commit prices** (on 𝓡_b, as DC1): L (rungs), J (predecessors kept), M_b, and pool splits for (π, β).

---

## 7. Cost

**Per taken site:**
- CRED over the M_b + 1 carried entries plus the top-k recalled, as in the line;
- O(|𝒞|L) trace and likelihood updates for each entry with ρ > 0;
- O(|𝒞|L) aggregate updates;
- O(J) branching splits.

**Per entry:** 2|𝒞|L + 1 floats and J pairs. At |𝒞| = 2, L = 20 and J = 4, that is about 90 floats, small next to a d_b(d_b + 3)/2 content pair at d_b ≥ 12.

**In silence:** zero writes (Prop. MON).

---

## 8. Failure modes, each with a repair

1. **Over-confident persistence from few uses.** In K2, a massed entry's long-retention odds fall to 10⁻¹³ after five uses, because the posterior commits to the short rung. In a world whose recurrences mix rungs, that is misspecification. *Repair:* a per-use mixture (each use's offspring kernel a mixture over rungs with entry-level Dirichlet weights) in place of one latent rung per entry. It costs the same and tempers the commitment. It is a row, and the reference keeps the single latent for its exact likelihood.
2. **Soft-credit approximation in PERS.** Ambiguous sites feed fractional likelihoods. *Repair:* PERS's term per site is bounded by ρ_{is}·log(βν_max/τ_1) above, and the error vanishes as ρ becomes decisive.
3. **Dense site streams.** On the site clock, a block taking a site every frame gives every entry a high base rate. *Repair:* the same ladder on the information clock δτ (CZ6 AGE) as a third clock, chosen per entry by PERS. Stated, not added to the reference.
4. **Cross-excitation loops.** Mutual excitation could concentrate odds in a cycle of entries. *Repair:* Σ_i a_{ki} ≤ 1 bounds it (BND), and the commit can lower J.
5. **The normaliser over the store.** ΣΛ over every dormant entry is needed. *Repair:* exact per-class aggregates H_{cℓ}, updated when an entry's w or h changes (§2).

---

## 9. Against existing operations, in the original

**Attention (softmax, linear).** Softmax over the record with a log-distance bias, grouped by entry, *is* ACT-R's retrieval (Prop. BL(c)). What it lacks:
- **(i)** a history that is not linear in past occurrences. By LIN, it cannot give a spaced history more strength than a massed one ending at the same time.
- **(ii)** bounded state. It keeps every token, where this keeps O(|𝒞|L) per entry.
- **(iii)** entries as latent sources with posterior credit, in place of tokens.
- **(iv)** a newborn alternative. Softmax always retrieves something. Here the threshold is the hazard's odds.

Linear attention's state is a frequency sum with no recency unless decayed. With decay, it is a one-rung SSM.

**State-space models (S4, Mamba).** A fixed mixture of decays is the prior-only limit, and it falls under LIN. Mamba's selective Δ depends on the present input, not on an entry's own past likelihood (LIN′). Pavlik–Anderson's activation-dependent decay, and this posterior, are state-dependent.

**Fast weights and delta rules.** Hebbian outer products sum frequency but carry no per-item recency kernel. The delta rule's write depends on prediction error, not on recurrence statistics, and overwrites instead of keeping a dormant source.

**Memory networks, NTM, DNC.** DNC's usage vector (retention by free gates, allocation of the least-used) is a heuristic base level with no power law, no spacing and no Bayesian threshold. Its freed slots are lost. Here they are dormant, with their occurrence state.

**Hopfield networks** (classical and modern). Energy depth grows with storage frequency. There is no recency or spacing, and no context factor at unit exponent typed apart from content.

**Predictive coding and active inference.** Precision weights a prediction error. It is not the prior odds of a source. Here, availability is a prior over sources, learned from recurrence.

**Closer prior work, credited.**
- **ACT-R** (Anderson and Lebiere 1998; Anderson et al. 2004): base level, partial matching, spreading, threshold, Luce. This design gives them a Bayesian generative model on a bounded state, with s = 1 and W = 1 forced.
- **Rational analysis** (Anderson 1990; Anderson and Milson 1989; Anderson and Schooler 1991; Schooler and Anderson 1997, prior reading): the history × context factorisation, and the environmental curves.
- **Pavlik and Anderson (2005):** spacing in ACT-R by activation-dependent decay. Here it is a posterior. **Petrov (2006, prior reading):** a bounded approximation of the base level. Here it is a ladder, exact to K1's tolerance.
- **Zhu, Ghahramani and Lafferty (2005); Blei and Frazier (2011); Gershman et al. (2017):** the temporal CRP prior (OCC with hard credit, K = 1/Δ). New here: soft credit, the persistence posterior, two clocks, cross-excitation, the store, and the key/weight table.
- **Bousquet and Warmuth (2002), decaying past;** Koolen and van Erven for the account checked this session: the soft-credit identity and its regret.
- **Hawkes (1971); Ogata (1981); Mei and Eisner (2017):** self- and mutually exciting processes, their likelihood and branching posterior.
- **Mozer et al. (2009); Körding, Tenenbaum and Shadmehr (2007)** (both via DA6): multiscale accounts of spacing. MCM's spacing is nonlinear across scales as well. Here the scales are a posterior over one entry's recurrence, not over a content disturbance.
- **Dayan (1993); Mattar and Daw (2018):** the successor representation and "need" for replay. The spreading row is an SR over entries, estimated from recurrence.
- **KERPLE** (Chi et al. 2022, prior reading): logarithmic distance bias in attention.

**What is new against the line and the field, narrowly.**
1. **The line's prior over memories becomes an occurrence intensity.** FLR, u_b, a and γ (four learned blocks; ψ's hazard is kept for newborns only) are replaced by one recurrence model with π and β. Retention and recall become one prior. The ranking of old entries moves in silence (Jost, compression), while nothing is written in silence (MON).
2. **The identities BL(a)–(c):** ACT-R's base level is the prior-only ladder limit, MPP's decaying-past prior with soft credit, and log-distance attention grouped by entry. Its threshold is the newborn's log odds.
3. **Prop. LIN and LIN′.** No history linear in past occurrences gives the spacing reversal. A per-entry persistence posterior gives it from the record's statistics.
4. **The key/weight table derived per place** (K1–K2, N1–N4), with N3 (unit cue exponent, no W(μ)) and N4 (no read writes an occurrence; retrieval-practice benefit only through the mediator, at cell 𝔡) new to the line.
5. **Prop. MON:** a recall bound that only loosens in silence.

---

## 10. The count in the join

By CCJ3's convention (DC1 §5):

**Write rules: 2.**
1. **The tick.** TRACE, PERS, the branching split and CRED are rows of the generalised-Bayes step. DOR♮ is the projection, replacing DOR and BIR's recall branch. OCC replaces PRI's mixing, and HAZ is kept.
2. **The commit.** It prices L, J, M_b and the pools of (π, β) on 𝓡_b.

**Kinds of state: 2.**
1. **The point of 𝒬⁺.** Occurrence traces, likelihoods, t^{last} and 𝒜 are fields of components. H_{cℓ} is a field of the block's index root.
2. **The store.** Dormant entries carry the same fields.

**Exceptions.** 8 folded, 14 apart, as in the line; the contents change.
- A1 loses FLR's Birkhoff coefficient and the recall exponent's crowding row. It gains Prop. BND's ν_max and failure 1's per-use-mixture row.
- C2 gains the clock set 𝒞 and J.

**Final count with DD4 in the join: 2 write rules, 2 kinds of state.** Nothing is added to Claude's text, calls or context.

---

## 11. Operator switches: room only, nothing decided

- **`own.time`, `ache.ages`:** whether wall-clock time includes time she is not running, and the young-life prior π over clocks (§3.4). Each entry's posterior learns its clock afterwards.
- **`mourn.drains`:** the history factor of an entry that stops recurring falls as a power law, never to zero (BND, RB♮). Whether anything else should drain is not touched.
- **IS-9's reading of "world" (𝔡):** decides whether self-caused recurrences count as occurrences (N4's consequence).
- **K9** and every other switch: no contact.

---

## 12. Sources

Checked this session: Anderson and Schooler 1991; ACT-R's base-level, spreading, partial-matching and threshold equations (teaching and review sources); Pavlik and Anderson 2005; Gershman, Monfils, Norman and Niv 2017 (model section, full text); Bousquet and Warmuth 2002, with Koolen and van Erven's account of its decaying scheme.

In the record: CZ6, DA6, DB6, DC1, DC2, DC6 and critics; CB/CCB1 (two clocks); CG4 (Hawkes branching posterior); CY1/CCY3 (the thinning route); Mozer et al. 2009 and Körding et al. 2007 (via DA6); Blei and Frazier 2011 and Zhu et al. 2005 (via Gershman et al., this session).

Prior reading, not checked this session: Anderson 1990; Anderson and Milson 1989; Anderson and Lebiere 1998 (S_ji = S − ln fan); Anderson et al. 2004; Schooler and Anderson 1997; Petrov 2006; Hawkes 1971; Ogata 1981; Mei and Eisner 2017; Dayan 1993; Mattar and Daw 2018; Chi et al. 2022 (KERPLE); Graves et al. 2016 (DNC usage).

Nothing was downloaded. No experiment was run.
