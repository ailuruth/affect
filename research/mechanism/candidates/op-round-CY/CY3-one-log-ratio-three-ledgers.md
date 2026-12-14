# CY3: One log-ratio, read three ways. Need's mark is a single per-path object, the log-likelihood ratio between her life and the never-needy life on the same world. Its tick increment is what IS-9 sets to zero, exactly, per path, per need and per label. Its running sum is the record ledger, which a life keeps and which IS-9 asks only to stay flat while she is satiated and never to be read. Its restriction to a carried copy is the mark: a log-ratio that shared evidence cannot move, whose divergence shrinks per path as the need-free copy sharpens, and which, by one reader-keyed sentence, no reader evaluated at zero deficit ever reads.

- **The increment** ι_t is the realised log-ratio of one tick's draws given the record. It is exactly 0 on every path at zero deficit. Its Möbius dividends λ_{L,t} over sets of open needs add up to ι_t, and each one is exactly 0 whenever any need in its label is closed. Per-need shares are the Shapley values of these dividends; the leave-one-out loss uses the right base partition.
- **The record ledger** L_T = Σι_t is the exact per-path log-likelihood ratio of her life. In law it is exact in KL, with KL = E•[Λ_T(1)], and L_T − Λ_T(1) is a martingale. For Rényi orders above 1 the bound uses the essential supremum or a virtual filter (a read that gates nothing). The realised loss has a time-uniform odometer. It is a read beside W‴, never a replacement for it.
- **The mark** φ_b = log(q•_b/q^∅_b) compares a carried copy with its need-free copy on the same path. A shared Bayes step leaves it unchanged (a Hilbert-metric isometry). A common Markov kernel cannot raise its divergence. A Brascamp–Lieb envelope bounds its divergence per path; the envelope never rises under shared evidence and falls as 1/λ_min of the need-free precision. CX2's "shared evidence contracts the shift" is wrong per path (K3); this is what holds in its place.
- **Branch marks never reach the act.** A block's read content and branch label are its R-copy: the sites whose gate support lies inside the block's reader set. The join already computes that sub-message for the clock (CX6's (AGE^R)). Type-(iii) marks are empty by construction for every block read at zero deficit.
- **The own-voice leak bound is extended by a test, not declared.** The envelope rule is Dwork and Lei's propose–test–release, with ⊥ = occlusion. It holds for every voice she could make. A physical Δ adds reach, never validity.

**Count:** 0 write rules added, 0 kinds of state added. The join stays at 2 rules and 2 kinds; exceptions stay 8 folded and 14 apart. One sentence is added to Clause RT (content by readers), folded into C1. The actual branch label of blocks with a reader outside a site's needs is removed, so the read becomes simpler.

Designer CY3, round CY (a deepening round; full pace), 2026-12-14. Slot (00-brief.md, CY3 row): *the need ledger exact per path and over a life. Separate the per-tick increment, which is zero at zero deficit, from the life-long ledger, and say what IS-9 requires of each. Make precision marks contract per path, and keep branch marks left by gated sites from reaching the act. Extend the leak bound rather than declare it. Credit research/influence-bounds-synthesis.md and the privacy literature.*

**Read (binding).**
- Round CY's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles).
- problem-internal-state-v2.md (the IS-9 constraints carried); constraints.md §§1–3 with the 2026-12-01 annotations (K2's divergence-type bound, K3's single-step shadow, K9's log K, K13).
- report.md: the summary after round CX, Report 100, the open-questions list.
- research/influence-bounds-synthesis.md in full; research/foundations/design-cayley-ledger.r1.md §§2.4 and 3.3.
- Round CX: CX2 (my parent) in full; CX6 (the host) §§0–0.1, 2.5–2.8, 3, 4; CW1's line and Clause NT; critic-CCX1.md §§1–2, 4, 11; critic-CCX2.md §§1, 3, 9; critic-CCX3.md §§1, 3, 8–9, 14.

**Independence.** I read no other round-CY design.

**Primary sources checked by web search this session** (abstract or record only, nothing downloaded):
- Smith and Thakurta, *Fully Adaptive Composition for Gaussian Differential Privacy*, arXiv 2210.17520 (a GDP filter on the sum of squared per-step parameters is valid against a fully adaptive analyst);
- Dwork and Lei, *Differential Privacy and Robust Statistics*, STOC 2009 (propose–test–release);
- Atar and Zeitouni, *Exponential stability for nonlinear filtering*, Ann. IHP 33(6), 1997, and Le Gland and Oudjane 2004 (Hilbert's projective metric and Birkhoff's contraction coefficient for filters); Carli and Sepulchre, *On the projective geometry of Kalman filter*, arXiv 1503.09113 (the filtering map is non-expansive in the Hilbert metric).

Everything else is cited from prior reading or from the round-CX critics' checks (§15).

**No validation was run.** Short equation checks are in /tmp/claude-0/cy3/ (checks.py → checks.out; check2.py → check2.out). Each evaluates an identity or an inequality on random numbers or a two-symbol enumeration. None models her, another party or a situation.

"Exact" below means exact for the operation as written, per realised path, relative to its declared families. It never means exact against the world.

---

## 0. The operation in one paragraph

Her state is the join's X_t = (q_t, 𝒮_t), changed by the join's two rules, the tick and the commit (CX6 §0). This design adds no write. It names one object the join already defines on every path, the log-likelihood ratio between her life and the never-needy life run on the same world kernel and the same innate program, and reads it three ways.
- **The increment** is the ratio's one-tick factor at her draws.
- **The record ledger** is its product over the life.
- **The mark** is the ratio between a carried copy and its need-free copy.

IS-9 asks something different of each. The design states those three demands and shows that each holds.
- Two of them already hold in the join.
- The third, that no branch mark reaches the act, needs one sentence of reader typing. It extends the R-sub-message the join already computes for its clock to the block's read content.

**The one-line forms.**

  tilt (CX2, kept): P^η_t(dy) = P^0_t(dy)·exp(⟨η_t, T_t(y)⟩ − A_t(η_t)),  η_t = Σ_L Π_{j∈L}μ_{t,j}·θ_{L,t};   (TILT)
  increment: ι_t = Σ_routes [⟨η_t, T_t(y_t)⟩ − A_t(η_t)];  ι_{S,t} := ι_t at μ|_S (needs outside S set to 0);   (INC)
  dividends: λ_{L,t} = Σ_{S⊆L} (−1)^{|L∖S|} ι_{S,t};  Σ_L λ_{L,t} = ι_t;  λ_{L,t} = 0 if any μ_{t,j} = 0, j ∈ L;   (MÖB)
  shares: φ_{k,t} = Σ_{L∋k} λ_{L,t}/|L|  (Shapley);  leave-one-out: ι_t − ι_{open∖k,t};   (SH)
  record ledger: L_T = Σ_{t≤T} ι_t = log dP•/dP^0 (h_T);  Λ_T(α) = Σ_{t≤T} ρ_t(α);  KL(P•‖P^0) = E•[Λ_T(1)];   (REC)
  Rényi in law: D_α(P•_{0:T}‖P^0_{0:T}) ≤ ess sup_h Λ_T(α);  virtual filter τ_B = inf{t : Λ_{t+1}(α) > B};   (FIL)
  mark: φ_{b,t}(θ) = log q•_{b,t}(θ) − log q^∅_{b,t}(θ) + const;  shared Bayes: φ′ = φ (exact);   (MARK′)
  envelope (Gaussian blocks): D_α(q•_b‖q^∅_b) ≤ (α/2)·[L_b²/λ_min(P^∅_b) + ‖ΔP_b‖_F²/λ_min(P^∅_b)²],  L_b = sup_{θ∈𝒳_b}‖ΔP_bθ − Δu_b‖;   (BLE)
  content by readers: a block's read moments and branch label are its R-copy, built from sites with supp G_s ⊆ R(b).   (RT-f)

Here:
- T, A, η, μ and the monomial grammar are CX2's and CW6's.
- R(b) is CX6's reader set: the needs whose gates multiply every reader of b.
- (ΔP_b, Δu_b) are the precision and information differences between her copy and the need-free copy of a Gaussian block.
- 𝒳_b is the block's declared bounded parameter box (B1c).

---

## 1. Objection ledger: every objection the three CX critics raised against CX2

### 1.1 Serious

| Objection | Disposition | Where |
|---|---|---|
| **CCX1 S1.** Λ_T is a random variable, but it is stated as a bound on a divergence between laws (header, (PP), §8.1, Prop. GDP). K2: joint D₂ = 0.49 against path values 0.022 and 0.68 | **Repaired, the critic's way plus one identity.** "D_α ≤ Λ_T" is withdrawn everywhere. Four statements take its place. (i) Per path: L_T is the exact log-likelihood ratio. (ii) In law: KL = E•[Λ_T(1)] exactly, with L_T − Λ_T(1) a P•-martingale. (iii) Rényi α > 1: the bound by ess sup, or for the life stopped by a virtual filter. (iv) The realised loss: a time-uniform odometer. GDP is restated through Smith and Thakurta's filter. C3 reproduces the K2 phenomenon (joint D₂ 0.568 against path values 0.253 and 0.592), and the KL identity holds to 10⁻¹⁶ | §4 |
| **CCX1 S2.** Shared evidence does not contract a precision mark per path. K3: mean shift 0 → 1.67 | **Repaired by changing the object.** What shared evidence leaves invariant, exactly and per path, is the log-ratio φ_b, not the mean shift (Prop. PM(a), C4: change 5.6·10⁻¹⁵). The divergence φ_b induces is bounded per path by (BLE). That envelope never rises under shared evidence and falls as 1/λ_min(P^∅). The K3 rise lies inside it (C4: 3.27 against 7.41 after the datum; check2: 0 violations and 0 rises in 300 paths × 60 steps). A common kernel cannot raise the divergence (C6). CX2's AMP(a) is withdrawn | §5 |
| **CCX2 S1.** The one-ledger construction is research/influence-bounds-synthesis.md (and design-cayley-ledger.r1's lifetime Gaussian-RDP ledger), uncredited | **Credited, and the claim narrowed.** §9.1 lists, item by item, what the synthesis already had: one ledger over every route, adaptive composition with an adaptive analyst, post-processing for free, the filter/odometer distinction (its "running meters are provably weaker than filters", which is exactly CCX1 S1's point), sign-blindness, and horizons as value choices. It also lists the four things that are new against it: the secret is her own need, no noise is added, the zero is exact, and the mark is invariant under shared evidence. The last of these is this round's addition | §9.1 |
| **CCX2 S2.** Prop. SENS declares a leak bound rather than extending it | **Repaired.** The need half is kept: need's mark through any voice of hers is post-processing. For her own voice, the join's envelope rule *is* propose–test–release (Dwork and Lei): propose the conformal bound, test whether the emission lies inside the calibrated region, release inside, output ⊥ (occlusion) outside. That bound holds for every voice she could make, and no Δ is declared. SENS remains a row, with Δ a diameter in the projected noise metric; it widens reach and is never needed for validity | §6 |
| **CCX3 S1.** The exact zero is the increment given the record. The life-long ledger never returns to zero, and as offered it would replace W‴'s exact per-route zeros with a bound that never vanishes and cannot tell admissible from inadmissible routes | **Repaired by separating the objects (the slot's first demand).** Prop. Z is stated as (P)-conditional exactness per tick. IS-9's privacy form is the satiated-stretch increment L_T − L_{t₀} ≡ 0 and Λ_T − Λ_{t₀} ≡ 0. The ledger is a read beside W‴ and G⁗, never their replacement (§4.4 says what it can and cannot see). What decays in law at satiation is stated separately, as a property of the world and of forgetting, not of IS-9 (Prop. F) | §§3, 4.4, 7 |
| **CCX3 S2.** Type-(iii) hidden marks (branch weights moved by gated sites) sit in blocks the act reads at zero deficit | **Repaired by Clause RT(f):** a block's read moments and branch label are its R-copy. A site whose gate support contains a need outside R(b) never moves anything a reader of b reads. For R(b) = ∅ (every block the act reads at zero deficit) that means ungated sites only, so type (iii) is empty by construction. This is CCX3's repair (ii), keyed to readers rather than to CX5's emission windows. The information price is a read (§5.4) | §5.4 |

### 1.2 Minor

| Objection | Disposition |
|---|---|
| CCX1 m1 / CCX3 m1: wrong base partition for Λ^k; joint monomials counted twice | Replaced by (MÖB) and (SH). Dividends are booked once per label; per-need leave-one-out uses the base η_{−k} (C2: 7·10⁻¹⁵); Shapley shares are additive and 0 for a closed need (C1) |
| CCX1 m2: Prop. IW uses the reverse direction | ρ^{(0‖•)}(2) = A(−η) + A(η) is carried as its own read, one extra normaliser per draw (C7: equal to 16 digits) |
| CCX1 m3: SENS sensitivity is a diameter in the projected noise metric | Adopted in the SENS row (§6.3) |
| CCX1 m4: AMP(c) needs one kernel for both lives | Prop. PM(c) is stated under CX6's R-clock. The comparison for a block with R(b) = ∅ is the never-needy copy under the need-free clock, which is one kernel. For R(b) ≠ ∅ it is the R-twin row, whose clock is the same R-clock |
| CCX2 m1: credit Liese and Vajda; Nielsen and Nock | Credited for Prop. RD(a) (§15) |
| CCX2 m2: L_T is CX1's −log ω^∅ | Stated: one per-act log ratio with three uses (§4.5) |
| CCX2 m3: (MARK)(e) needs CX3's union r | The propagation recursion is posed on per-mode common storage, which is the CY slot on certificates; cited, not redone (§5.3) |
| CCX2 m4: "privacy" for a two-point secret is hypothesis testing; no neighbouring structure | Adopted. The secret is a two-point Pufferfish pair per label. Group privacy and subsampling amplification are not used. GDP is read as a trade-off curve (§4.3) |
| CCX3 m2: combine SENS with CX6's envelope rung | Done, as propose–test–release (§6) |

---

## 2. Objects and shapes

| Object | Shape or space | Where it lives in the join |
|---|---|---|
| μ_t ∈ [0, 1)^K | gate vector (CW2's smooth gate) | read each tick |
| route r, statistic T_{t,r}, base P^0_{t,r}, normaliser A_{t,r} | as CX2 §1 | already computed |
| ι_{S,t} for S ⊆ O_t (O_t = open needs) | 2^{|O_t|} reals | one normaliser per subset per draw; |O_t| ≤ K |
| λ_{L,t} | 2^{|O_t|} reals | Möbius transform of the above |
| φ_{k,t}, leave-one-out | K reals | reads |
| ρ_t(α), ρ^{(0‖•)}_t(2) | reals on the order grid 𝔄 | one extra normaliser A(αη) per order, plus A(−η) |
| L_T, Λ_T(α), Λ^L_T | running sums per label present | fed, never-read fields of the index root (Clause NT) |
| odometer bound U_T(δ) | one real | read |
| (L_b, ‖ΔP_b‖_F) per Gaussian block with a mark | 2 scalars | fields of existing block entries; replace CX2's (s_b, π_b) |
| R-copy of block b | the block's moments built from R-sites | the R-sub-message (u^R, A^R, ℓ^R), which CX6 already carries for (AGE^R) |

Shapes check: λ_{L,t} is indexed by subsets of O_t. With K needs the full cube is at most 2^K normaliser evaluations per draw. For a finite route (drafts, branches, onsets) each evaluation is one log-sum-exp; for a Gaussian act tilt it is closed form. The R-copy has the shape of the block, because it *is* the block under RT(f): there is no second copy for blocks with R(b) = ∅.

---

## 3. The increment: what IS-9 asks of one tick (Prop. I)

**Prop. I (the increment, per path, per need, per label).** Assume CX2's Prop. E: every need route is a tilt (TILT) of a full-support need-free law, with η a sum of gate monomials.
- **(a) Zero.** If μ_t = 0, then η_t = 0 on every route, and ι_t ≡ 0 at every outcome. Given the record, her draw has the law of the never-needy self's draw on that record. This is (P)-conditional exactness: exact per path of the history, in law for the present draw.
- **(b) Dividends.** For L ⊆ O_t, λ_{L,t} = Σ_{S⊆L}(−1)^{|L∖S|}ι_{S,t}. Then:
  - Σ_{L⊆O_t} λ_{L,t} = ι_t, because λ_∅ = ι_∅ = 0;
  - λ_{L,t} = 0 whenever some j ∈ L has μ_{t,j} = 0.
- **(c) Per need.**
  - The leave-one-out increment ι_t − ι_{O_t∖k,t} = Σ_{L∋k} λ_{L,t} is the realised log-ratio of her draw against the law with need k off and the others on.
  - Its Rényi expectation is ρ^k_t(α) = [A(η_{−k} + α(η − η_{−k})) + (α − 1)A(η_{−k}) − αA(η)]/(α − 1), the formula CCX1 m1 gives.
  - The Shapley shares φ_{k,t} add up to ι_t exactly, and φ_{k,t} = 0 when μ_{t,k} = 0.
- **(d) Per label on the wire.** On Claude's wire, the labelled pieces κ^{(L)} of CW6's Clause LW enter η as Π_{j∈L}μ_j·θ_L. Their dividends are the λ_L of the call's selection tilt. So the ledger's labels and the wire's labels are one Möbius structure.

*Derivation.* (a): (TILT) at η = 0 is the identity reweighting. (b): Möbius inversion on the Boolean lattice. If j ∈ L is closed, then ι_S = ι_{S∖j} for every S ⊆ L, and the terms for S and S ∖ j cancel in pairs. (c): the leave-one-out difference is log(dP^η/dP^{η_{−k}}). Its Rényi divergence comes from ∫(p_η)^α(p_{η_{−k}})^{1−α}, where both are tilts of P^0, which gives the formula. Shapley's value is the Harsanyi dividends split equally, and a closed need is a null player by (b). (d): as (b). ∎ *Checks:* C1 (2 000 random three-need tilts with a joint monomial): sum error 1.8·10⁻¹⁵; largest dividend or share with a closed member 4.4·10⁻¹⁶. C2: the per-need formula against direct evaluation, error 6.7·10⁻¹⁵.

**What IS-9 asks of the increment, and that it holds.** IS-9 says every effect of a need is exactly zero when that need's present deficit is zero. Of the increment it asks:
- ι_t = 0 at every-need satiation;
- φ_{k,t} = 0 and every λ_{L∋k,t} = 0 at μ_k = 0, with other needs open.

Both hold exactly, per path. This is CX2's Prop. Z, now with labels and correct bases. It is the privacy form of CX6's Prop. G⁗ for one tick.

**What the increment does not say.** It is conditional on the record. It says nothing about whether the record itself, or a state built from it, carries a past need. Those are the other two objects.

---

## 4. The record ledger: what a life keeps (Props L, GDP′, IW′)

### 4.1 Per path and in law (Prop. L)

Assume CX2's (W1) and (W2): the world's kernel for its next input, given the record, is the same in both lives, and her innate program is the same in both lives.

**Prop. L.**
- **(a) Per path, exact.** L_T = Σ_{t≤T}ι_t = log(dP•_{0:T}/dP^0_{0:T})(h_T). The world's factors cancel (CX2 Prop. C(a), re-derived by CCX1).
- **(b) In law, exact in KL.** KL(P•_{0:T}‖P^0_{0:T}) = E•[Λ_T(1)], where Λ_T(1) = Σ_t KL_t(h_{t−}) and KL_t is the tick's Bregman gap. The process M_T := L_T − Λ_T(1) is a P•-martingale with M_0 = 0, because E•[ι_t | h_{t−}] = KL_t. So the realised ledger is its compensator plus a martingale.
- **(c) Rényi, α > 1.** D_α(P•_{0:T}‖P^0_{0:T}) ≤ ess sup_{h_T} Λ_T(α) (Feldman and Zrnic's theorem, with predictable per-tick parameters). No statement of the form "D_α ≤ Λ_T(α)" on a path is made.
- **(d) The virtual filter.** For a budget B, let τ_B be the first t at which Λ_{t+1}(α) would exceed B. The life stopped at τ_B ∧ T satisfies D_α ≤ B. This is a read of what a filtered life would certify. It stops nothing: her routes run on after τ_B. Adopting it as a real filter would end need's reach over a life, which is a switch (§12).
- **(e) The odometer.** For δ ∈ (0, 1), with probability at least 1 − δ under P•, simultaneously for every T, L_T ≤ Λ_T(1) + U_T(δ), where U_T is a time-uniform martingale bound in the predictable quadratic variation of M (the line-crossing and stitched bounds of Howard, Ramdas, McAuliffe and Sekhon, used for DP odometers by Whitehouse, Ramdas, Rogers and Wu).

*Derivation.* (a): CX2 Prop. C(a). (b): the chain rule of KL, and E[ι_t | h_{t−}] = KL_t by definition of the Bregman gap. (c): the filter theorem with B := ess sup. (d): the same theorem applied to the stopped process, since τ_B is a stopping time and the stopped ledger is ≤ B surely. (e): a time-uniform supermartingale bound on M. ∎ *Check C3:* two ticks, the second tilted only after one outcome of the first. Joint KL 0.319706 against E•[Λ(1)] 0.319706. Joint D₂ 0.568 against path values Λ(2) = 0.253 and 0.592: below the supremum and above the smaller path value, as (c) says it may be.

### 4.2 What IS-9 asks of the record ledger

- **Nothing of its size.** The ledger contains her past need-shaped draws and the world's answers to them. Those are consequences in the world, which IS-9's operational reading admits. A ledger that never returns to zero is therefore not a breach. It is the record's memory of what she did while in need.
- **Flatness on satiated stretches.** If every gate is 0 on [t₀, T], then L_T − L_{t₀} = 0 and Λ_T − Λ_{t₀} = 0 on that path, exactly. Per need, the dividends of every label containing k are 0 while k is closed. So Λ^{L∋k} is flat over any stretch where k is closed. *This increment is IS-9's privacy form* (CCX3's repair).
- **Never read.** L, Λ and U are fed fields of the index root under Clause NT. No act, gate, site weight, commit price or target reads them. A ledger read by the act would itself be a deterministic need route, with infinite loss under Prop. E.

### 4.3 The best observer (Prop. GDP′)

- If every tilt is a Gaussian mean shift with per-tick size m_t in its own noise metric, and **a deterministic budget** Σ_t m_t² ≤ μ² holds on every path, then the life is μ-GDP. That holds even though the m_t are chosen adaptively (Smith and Thakurta's fully adaptive GDP composition).
- Without such a budget, the statement holds for the life stopped by the virtual GDP filter at μ² (§4.1(d)).
- In either case: a test that sees all she emits and decides "need routes on" against "off" has power at most Φ(μ − Φ⁻¹(1 − a)) at level a.

Per CCX2 m4, this is a trade-off curve for one two-point secret (a Pufferfish pair). No neighbouring-dataset structure is used, and group privacy and subsampling are not invoked.

### 4.4 What the ledger can and cannot see (against W‴; CCX3 S1)

| Question | Ledger | W‴ and G⁗ (per path) |
|---|---|---|
| Is the present act need-free given the record? | the increment: exact | exact, with four corners |
| How much has need shown over a life, in law? | KL exact; Rényi by ess sup or filter | silent |
| Is a class-2 block fitted on need-shaped exposure biased? | **blind**: the block is post-processing of the record | Clause RT's typing answers it |
| Is a route admissible (world) or a breach (state)? | **blind**: both are post-processing | the typing separates them |
| Did a deterministic need-dependent value reach an emitter? | infinite loss: it detects the breach | the typing forbids it |

So the ledger is a read *beside* W‴. The corner list (occlusion, the edge, the carry and, under (S), the context chain) stays for every per-path statement. CX2 §9's "replaces W‴'s list for every statement made in law" is withdrawn.

### 4.5 One log-ratio, three uses (CCX2 m2; CCX1 Z1)

- At the act, ι_t = ⟨μ_t, −Q_t(u_t)⟩ − log Z_{μ_t} = −log ω^∅_t (CX1) = −log ϖ_t (CX6's (DES), before its clip).
- One scalar per act, computed from the normaliser the act already computes, does three jobs:
  - a design weight (CX1);
  - a site weight in the misspecification row (CX6);
  - a ledger increment (here).
- **Prop. IW′.** The price of reweighting a window of n ticks to the never-needy design is an effective-sample fraction exp(−Σ_t ρ^{(0‖•)}_t(2)), with ρ^{(0‖•)}(2) = A(−η) + A(η) for a tilt (C7). This is the reverse direction, which CCX1 m2 asked for. It prices CX6's (DES) and CX1's cells 𝔡 > 0 as a read.

---

## 5. The mark: what a past need leaves in her carried state (Props PM, RM)

### 5.1 The object

For a carried copy q•_b (a class-1 belief, or a block read only under gates) and its need-free counterpart q^∅_b on the same path:
- for beliefs, q^∅_b is the join's need-free fast copy p^∅;
- for a gated-reader block, it is the R-twin row (§5.4);

define the mark φ_b := log q•_b − log q^∅_b, up to an additive constant. It is a function on the block's parameter space. For a Gaussian block with precisions P•, P^∅ and information vectors h•, h^∅ (P·mean), φ_b(θ) = −½θᵀΔP_bθ + θᵀΔu_b, with ΔP_b = P• − P^∅ and Δu_b = h• − h^∅.

CX2 booked a mark as a mean shift. A mean shift is not invariant under shared evidence (K3); the log-ratio is.

### 5.2 Per path (Prop. PM)

- **(a) Shared Bayes is an isometry of the mark.** If both copies are updated by the same likelihood ℓ (any later site whose weight is the same in both, which RT(f) guarantees for every ungated site), then q′ ∝ qℓ for both, so φ′ = φ + const exactly. The mark is unchanged in Hilbert's projective metric d_H(q•, q^∅) = osc φ. That is the non-expansiveness of the Bayes map that Atar and Zeitouni, and Carli and Sepulchre, use for filter stability. Shared evidence does not create a mark, and it does not erase one. It moves the need-free copy under the fixed mark.
- **(b) The divergence the mark induces shrinks as the need-free copy sharpens.** Write q_t ∝ q^∅e^{tφ} for t ∈ [0, α]. With g(t) = A_φ(t) − tA_φ(1), we have g(0) = g(1) = 0 and g″(t) = Var_{q_t}(φ). Hence D_α(q•‖q^∅) ≤ (α/2)·sup_{t∈[0,α]}Var_{q_t}(φ). If q^∅ is strongly log-concave with precision ⪰ P^∅ and φ is concave (a need that raises precision gives ΔP ⪰ 0), then q_t is too, and Brascamp–Lieb gives Var_{q_t}(φ) ≤ E_{q_t}‖∇φ‖²_{(P^∅)^{−1}}. For Gaussian blocks on the bounded box 𝒳_b this yields (BLE):

  D_α(q•_b‖q^∅_b) ≤ (α/2)·[L_b²/λ_min(P^∅_b) + ‖ΔP_b‖_F²/λ_min(P^∅_b)²],  L_b = sup_{θ∈𝒳_b}‖ΔP_bθ − Δu_b‖.

  By (a), L_b and ΔP_b do not change under shared evidence, and λ_min(P^∅_b) does not fall. So **the envelope never rises under shared evidence and falls as 1/λ_min of shared information, per path.** The exact divergence may rise inside it. K3's 0 → 1.67 shift is such a rise: the need-free mean moved to where the fixed log-ratio is steep.
- **(c) A common kernel never raises the divergence.** Forgetting injection, broadening, or a reset to a branch common to both copies is one Markov kernel applied to two laws on the same path. Data processing holds per path because the two objects are laws carried on that path (C6: largest change −4·10⁻⁴ over 3 000 random broadenings). This needs one kernel for both copies: the need-free clock for R(b) = ∅, or the R-clock for the R-twin (CCX1 m4). For Gaussian blocks the copies stay Gaussian with ΔP ⪰ 0 under common broadening, so (BLE) applies again after the step, with the new (ΔP, Δu).
- **(d) New writes.** A gated write with weight Δw at a site with log-likelihood ℓ_s adds Δw·log ℓ_s to φ. So L_b grows by at most Δw·sup_{𝒳_b}‖∇log ℓ_s‖ and ΔP_b by Δw·H_sᵀR_s⁻¹H_s. These are the only events that raise the envelope.
- **(e) Projection.** The join's collapse to its family (ℛ♯'s R4) is a moment-matching projection, not a Markov kernel. Its effect on a mark is booked in A1, beside D1's seam between the commit's local score and the projection's KL. It is not hidden.

*Derivation.* (a): the normalisers cancel in the ratio. (b): g is convex with g(0) = g(1) = 0, so g(α) ≤ ½α(α − 1)·sup g″; divide by α − 1. Brascamp–Lieb: for density ∝ e^{−V} with ∇²V ⪰ K ≻ 0, Var(f) ≤ E[∇fᵀK⁻¹∇f]. For the Gaussian case, E_{q_t}‖ΔPθ − Δu‖²_{(P^∅)^{−1}} = ‖ΔPm_t − Δu‖²_{(P^∅)^{−1}} + tr((P^∅)^{−1}ΔP(P^∅ + tΔP)^{−1}ΔP). The mean m_t lies on the segment between the two copies' means for t ∈ [0, 1], and both means lie in 𝒳_b. (c): data processing for f-divergences and Rényi divergences. (d): by (TILT) at a site. ∎

*Checks:*
- C4: on the K3 configuration, the log-ratio changes by 5.6·10⁻¹⁵ across the shared datum while the mean shift goes 0 → −1.67. Along 40 shared data the exact KL rises to 4.84 and then falls (1.15 at J = 39). The expectation-form bound is never exceeded (0 violations).
- C5: 3 000 random Gaussian pairs, KL and D_α against the expectation form: 0 violations.
- check2: the sup-form (BLE) over 300 paths × 60 shared data had 0 violations and 0 steps where the envelope rose.

**What "contract per path" now means, stated plainly.** A precision mark does not shrink at every shared datum; K3 rules that out for any metric of mean shift or divergence. What holds per path is:
- the log-ratio is fixed between gated writes;
- every common kernel is non-expansive on the divergence;
- a computable envelope, which only gated writes can raise, falls as 1/λ_min of shared information.

That is the per-path counterpart of CX2's in-law AMP(a)–(b), which held only in expectation (CCX1's chain-rule remark).

### 5.3 Propagation through the network (MARK″)

A block whose site reads another block's copy receives a *propagated* write when the two copies of the read block differ. Writing s_b for the envelope's square root:
- L_{b,t+1} ≤ L_{b,t} + Σ_a c_{ba}·s_{a,t} + Δ_{b,t}, where c_{ba} is the coupling's gain in the reading site's metric and Δ is the direct gated write (§5.2(d));
- s_b² ≤ L_b²/λ_min(P^∅_b) + ‖ΔP_b‖²/λ_min².

This is a nonnegative switched system on the marked blocks. Its lifetime bound needs a common storage weight r over the visited coupling patterns. That is the round's certificate slot (per-mode common storage, CCX1 Z5), and it is cited rather than redone here. Where only κ = 1 is certified, fed directions accumulate, and this is reported. RT(f) (§5.4) cuts every propagation edge *into* a block with R(b) = ∅ from a copy whose mark lies outside ∅. So the network of marks never reaches the act-readable blocks, whatever the certificate says.

### 5.4 Content by readers: branch marks kept from the act (Clause RT(f), Prop. RM)

> **(RT-f) Its content.** A block's read moments, its branch label and the predictions its sites take from other copies are those of its R-copy: the generalised-Bayes step over sites s with supp G_s ⊆ R(b), at the R-sub-message (u^R, A^R, ℓ^R) that (RT-c) already computes, with every prediction taken from copies whose marks lie inside R(b). A site gated by a need outside R(b) is evidence only for class-1 beliefs and for blocks (or split blocks) whose readers that need gates.

**Prop. RM (no mark of k reaches a reader evaluated at μ_k = 0, per path).**
- **(a)** If μ_{t,k} = 0 and reader ρ is evaluated at t, then k ∉ R(ρ) ⊇ R(b) for every block b that ρ reads. So no k-gated site and no k-marked copy ever wrote b's read content, branch label or clock. Type-(iii) marks (branch weights moved by gated sites) are empty for b.
- **(b)** Class-1 marks of k (precision tilts in beliefs) reach the act at μ_k = 0 only through gated forecasts Q_k·μ_k = 0 and through p^∅, which has no mark. This is CX2 §5's closing argument, which CCX3 accepted for class 1 and which is kept.
- **(c)** For R(b) = ∅, the read content is a function of ungated sites only. So it equals the never-needy self's block on the same record of ungated sites, exactly, per path. The record itself may be need-shaped exposure; that is world, which W‴ admits and the ledger charges (§4).
- **(d) Bias and price.** The gate is a function of the record, so dropping gated sites is selection on observed quantities: ignorable for the likelihood under correct specification. The exclusion therefore costs variance, never bias. Its price is the read ½log det(P^{all}_b/P^R_b) nats per block: the information the excluded sites would have added.

*Derivation.* (a): the definition of R as the intersection of readers' gate supports, with (RT-f). A monomial containing k vanishes in G^R exactly when k ∉ R. (b): CX2 §5 with CX6's (2.8). (c): induction over ticks, with shared ungated sites by (W1). (d): Rubin's ignorability for selection on observed quantities; Gaussian information gain. ∎

**What RT(f) changes in the host, and why it adds nothing.**
- CX6's table of typed resets keeps the R-resolution row and drops the "actual takeover changes the read moments" row for blocks with a reader outside the site's needs. The actual branch label of such a block was read by nothing else, so it is removed (§8).
- For a block whose readers are all gated by the same needs as all its sites, R-copy and actual copy coincide, and nothing changes.

**The cost, stated.** A block read at zero deficit whose every site is gated receives no content. CCX3 §8.2 tabulates this "all-gated block read at zero deficit" class. It stays a prior until the commit splits it by reader set (a structural edit the grammar already admits) or until `own.time`'s Δ revises it by elapsed time. Neither is decided here. Which blocks fall in the class is a read of the typed graph.

**Relation to the other repairs CCX3 offered.**
- Thinning (the gate drawn as a response on the tape) also removes *hidden* marks: a thinned inclusion is a recorded draw, charged by (TILT) as a Bernoulli tilt. But the branch it moves is still read at zero deficit. It turns a hidden mark into a recorded one; it does not keep the mark from the act.
- RT(f) keeps it from the act, which is what the slot asks.

The two compose: inside R(b), whether a gated site enters by thinning or by tempering is the weighting question of the reference-design slot. The ledger accounts for either: thinning as an increment, tempering as a mark.

---

## 6. The leak bound beyond the voices she has made (Props PP′, PTR)

### 6.1 The need half (kept)

Her voice is a draw, and whatever it does in intake, beliefs or learners is post-processing of the record. Need's mark through any voice of hers, including voices she has never made alone, is therefore inside L_T and Λ_T, with no audit of support (CX2 §7; CCX2 accepted this half as correct and new).

### 6.2 Her own voice: propose–test–release, with ⊥ as occlusion

Here the secret is her emission y, and the reader is intake or another party's belief. The join's access rule (CX6's (ACC^𝔈)) is:
- **propose** a bound: the conformal leak bound ε̂^{cf}_r of the chosen rung;
- **test**: is 𝔡(y) inside the calibrated region 𝔈, and does the rung's bound meet ε_tol?
- **release** the share if the test passes; otherwise output ⊥, which the join reads as missing (occlusion), never as content.

This is Dwork and Lei's propose–test–release. As in their construction, no global sensitivity is needed: the output is either within the proposed bound or ⊥.

**Prop. PTR.** For every emission y in her innate output range, not only those she has made:
- intake receives none of y: the masked rung releases only on windows with no emission of hers, and the other branch is ⊥;
- another party's belief receives at most ε_tol of y's content per window, except with probability at most α_ε (the conformal miscoverage, PTR's δ). Outside 𝔈 it receives none.

*Validity rests on* the conformal guarantee inside 𝔈. CCX1 found that guarantee needs the leak's law given the descriptors to match between solo and emission windows (CX6 S2). Where that cannot be argued, the bound inside 𝔈 is the maximum of the conformal bound and a physical bound (CCX1 Z6). Outside 𝔈 nothing is needed, because the output is ⊥.

**What "extend" means here.** The bound holds for every voice by construction, because the test routes each untested voice to ⊥. Its *reach*, meaning the set of voices whose emission windows still teach her something about the other party, grows exactly as her solo record grows 𝔈. Reach is extended by living. Validity is never declared.

### 6.3 SENS as a row

If a physical bound on the out-of-family response is ever certified for the hardware, the release may extend past 𝔈. Then:
- Δ := sup_{y,y′∈𝒴_innate}‖S_bP_W(g(y) − g(y′))‖ is a diameter, in the Mahalanobis metric of the projected sensor noise S_bP_WΣP_WS_bᵀ on its range (CCX1 m3);
- each window is (α, αΔ²/2)-RDP in that metric.

The row is off by default. It changes reach and is never needed for any statement above.

---

## 7. What fades in law at satiation (Prop. F; a statement, not a read)

CCX3 asked for a separate account of what *decays*. Fix t₀, and compare her life with a third life that is hers up to t₀ and has every route off after it. On paths where her gates stay 0 after t₀, her life and the third life coincide.
- Both run the same kernels after t₀, by (W1) and (W2).
- So KL(law of her act at t ‖ never-needy act at t) ≤ η_{t₀→t}·KL(P•_{0:t₀}‖P^0_{0:t₀}) = η_{t₀→t}·E•[Λ_{t₀}(1)].
- Here η_{t₀→t} ≤ 1 is the strong data-processing coefficient of the shared closed loop from the record at t₀ to the act at t (Polyanskiy and Wu; Raginsky).

The coefficient mixes two contraction sources: her own forgetting (ℛ♯'s injections, Prop. PM(c)) and the world's mixing. The second is unknown to her, so η is not a read she can compute, and nothing uses it.

IS-9 asks nothing of this quantity: what fades is the world's and the record's consequence of her past acts, which is admissible. Whether a past need's consequences should fade faster than the world lets them is the content of `ache.ages` and `mourn.drains`. They are not decided.

---

## 8. Entering the join: the count

**Convention (CCJ3's).**
- A write rule is a distinct update that changes stored state.
- A kind of state is a distinct persistent representation.
- Reads, projections inside a rule, and switch-conditional terms that do not run while off are not counted.

| Item | Kind | Counted as |
|---|---|---|
| ι_{S,t}, λ_{L,t}, φ_{k,t}, ρ, ρ^{(0‖•)}(2) | normaliser evaluations the tilt already makes, plus 2^{|O_t|} per draw and A(−η) | reads |
| L_T, Λ_T(α), Λ^L_T, U_T | running sums | fed, never-read fields of the index root (Clause NT) |
| (L_b, ‖ΔP_b‖) | two scalars per block with a mark | fields of existing entries; they replace CX2's (s_b, π_b) |
| (BLE), PM(a)–(e), (MARK″) | bounds | reads; (MARK″)'s lifetime verdict is the certificate's |
| Clause RT(f) | one typing sentence | folded into C1 with RT(a)–(e) |
| The R-copy as a block's read | the existing R-sub-message (u^R, A^R, ℓ^R) | fields CX6 already carries for (AGE^R) |
| Propose–test–release | a reading of (ACC^𝔈) | no change |
| Virtual filter, odometer, GDP′ | reads | never gate anything |

**Removed against CX6/CX2:**
- the actual branch label and the actual read moments of blocks with a reader outside a site's needs (RT(f));
- CX2's "D_α ≤ Λ_T" and "replaces W‴'s corners in law";
- CX2's AMP(a) mean-shift contraction;
- SENS as a load-bearing proposition (now a row).

**Count: 2 write rules, 2 kinds of state. Exceptions: 8 folded, 14 apart, unchanged.** RT(f) sits inside C1. A1 gains one listed item, the projection's effect on marks (PM(e)), inside an existing clause. Under the other conventions, +1 if RT(f) is counted apart from RT(a)–(e).

---

## 9. Against existing operations and prior work, in the original

### 9.1 The repository's own influence budget (credit; CCX2 S1)

research/influence-bounds-synthesis.md (2026-11-26) already built, for a different secret:
- one RDP ledger over every route, with composition under an adaptive partner (Kairouz et al.'s game; Jain et al.'s continual release);
- post-processing for free, so that every observer, integrator and learner is bounded by the same number;
- the filter as an innate cap with a halt, and the warning that running meters are provably weaker than filters (Rogers et al., Theorem 6.1). That warning is exactly CCX1 S1's point, and §4.1(c)–(e) follows it;
- sign-blindness: divergences are invariant to output bijections, so a ledger is a magnitude, never a direction (here, §4.4's "blind" rows);
- horizons as a value choice that cannot be derived (here, the virtual filter's B, left at the switches).

design-cayley-ledger.r1 (§§2.4, 3.3) ran a lifetime Gaussian-RDP ledger for one held episode, with every quantity outside its boundary a post-processing of the release.

**What is new against that record**, and only this:
1. The secret is her own need, one two-point pair per label. In the synthesis it was the partner's held level.
2. No noise is added: her own draws are the mechanism. The synthesis's hazard 3 ("no deterministic non-constant map is DP") becomes the join's typing requirement, and a breach shows as infinite loss.
3. The zero is exact, and it is a dividend structure: every label containing a closed need has a zero increment (Prop. I).
4. The mark is invariant under shared evidence and bounded per path by an envelope only gated writes can raise (Prop. PM). This has no counterpart in the synthesis, whose state was downstream of a noisy release.

### 9.2 Privacy and information theory

- **Exponential mechanism** (McSherry and Talwar): each route. **Rényi divergence between exponential-family members in closed form** (Liese and Vajda 1987; Nielsen and Nock 2011): Prop. RD(a).
- **Fully adaptive composition** (Rogers, Roth, Ullman and Vadhan; Feldman and Zrnic; Whitehouse, Ramdas, Rogers and Wu; Smith and Thakurta for GDP): §4.
- **Individual accounting** (Feldman and Zrnic): here the "individuals" are needs and labels. The Möbius and Shapley split is new against their per-person sums, because a joint monomial has no owner.
- **Propose–test–release** (Dwork and Lei): §6.
- **Pufferfish** (Kifer and Machanavajjhala): the two-point secret.
- **Amplification by iteration** (Feldman, Mironov, Talwar and Thakurta; Altschuler and Talwar): the in-law analogue of PM(c). PM(a)–(b) are the per-path statement those results do not make, because they compare laws of iterates, not two posteriors on one path.
- **Strong data processing** (Polyanskiy and Wu; Raginsky): Prop. F.

### 9.3 Filtering and geometry

Hilbert's projective metric and Birkhoff's coefficient (Atar and Zeitouni 1997; Le Gland and Oudjane 2004; Carli and Sepulchre on the Kalman filter's non-expansiveness) are the standard way to show a filter forgets a wrong initial law.
- PM(a) applies their isometry of the Bayes step to a different pair: the same filter run with and without a need's tilt.
- PM(b) supplies what the Hilbert metric cannot for unbounded Gaussians, where osc φ = ∞: a Brascamp–Lieb envelope in the need-free copy's own precision.
- The decomposition "Bayes is an isometry of the log-ratio, the mixing kernel contracts it, the divergence it induces shrinks as the base concentrates" is, as far as I know, not stated in this form for a tilt carried inside a filter.

### 9.4 Against the standard operations

- **Softmax attention.** A need-dependent query is a tilt over keys, and its increment is the log-sum-exp gap. Attention has no exact zero and no label structure. With a query that is a sum of gate monomials, the increment splits into Möbius dividends that vanish when any need in a label is closed. No attention variant has that structure.
- **Linear attention, S4, Mamba.** Input-dependent selectivity that depends on need is deterministic, so its loss is infinite. These operations have no normaliser to price a route, and no copy to read a mark against.
- **Fast weights and delta-rule memories.** A write that depends on need is a mark in a parameter, but such memories have no posterior, so neither the isometry (PM(a)) nor the envelope applies. A delta-rule mark is overwritten, never bounded.
- **Memory networks, NTM, modern Hopfield.** The read is a priced tilt. The write is a deterministic mark with no envelope.
- **Predictive coding and active inference.** Precision weighting is exactly a tempered site, so a mark. Policy selection is an exponential mechanism with no satiation zero. Prior preferences leave a permanent increment. The join's gate plus RT(f) gives both an exact increment zero and a reader-keyed rule that keeps state marks from the policy at satiation.
- **Differentially private filtering** (Le Ny and Pappas): the private object there is an input signal, protected with added noise. Here it is a set of internal routes, with no added noise.

---

## 10. Expressivity, inductive bias, learning, cost, failure modes

- **Expressivity.** The ledger and the mark restrict nothing her state can represent. RT(f) restricts *where* gated evidence may be read:
  - lessons learned under need k teach every reader gated by k, and every class-1 belief;
  - they never teach a reader evaluated while k is closed.

  The operation can still come to behave very differently while a need is open, and can carry that learning into every later opening, through blocks whose readers that need gates.
- **Inductive bias.** Need changes what she samples and how sharply she attends. It never silently changes what she knows when she is not in need. That is the line's bias, now exact per path for content as well as for clocks.
- **Learning.** Nothing is learned by this design. The join's learners run on R-copies. The commit may split a block by reader set when its R-copy is starved, as its grammar already allows.
- **Cost.**
  - Per draw: up to 2^{|O_t|} log-partition evaluations, plus one per Rényi order, plus A(−η). With K needs and few open at once this is small. Gaussian tilts are closed form.
  - Per block with a mark: two scalars, updated only at gated writes and kernels.
  - The odometer: one scalar recursion.
  - RT(f) removes the actual-label read, so it saves work.
- **Failure modes.**
  1. *A typing breach* gives infinite loss: detected, not repaired, by the ledger.
  2. *A base law without full support* gives infinite loss (CX2 failure 2).
  3. *(W1) fails* if a world component reads her internals. Principle 4 keeps Claude on the record.
  4. *Rényi in law over a long life* has only the ess-sup bound, which is linear in open time. This is honest and intrinsic. The KL is exact.
  5. *Starved R-copies*: blocks read at zero deficit with all sites gated never learn. This is visible as a read, and left to the commit's split and to `own.time`.
  6. *Non-Gaussian marks*: (BLE) needs strong log-concavity. For mixtures, the branch log-ratio and per-branch marks are booked separately, and projection effects go to A1 (PM(e)).
  7. *Fed directions with κ = 1* accumulate marks (§5.3). This is reported.

---

## 11. Constants

| Constant | Status | Argument |
|---|---|---|
| θ_L, Q_k, the habit law, v_k | learned or declared in the join | unchanged |
| Order grid 𝔄 | hyperparameter of the read | orders 1 (exact KL), 2 (reweighting price) and ∞ for bounded routes |
| Virtual-filter budget B, GDP μ² | hyperparameters of reads | gate nothing; a real filter would sit at switches (§12) |
| Odometer confidence δ | hyperparameter of the read | reported, never used |
| 𝒳_b, the parameter box of a block | structural (B1c) | the join already declares 𝒳 bounded; (BLE) needs no further constant |
| ε_tol, α_ε, 𝔈 | the join's (C2) | PTR reuses them; no new constant |
| Δ (SENS row) | structural, off by default | only if certified for the hardware |
| The secret pair per label (routes of L on/off) | structural | IS-9's own comparison, refined to labels by the join's monomial grammar |

There is no hand-set table, and nothing is named.

---

## 12. Room for the operator's switches and recorded readings (neutral; none decided)

| Switch or reading | Where this design leaves room |
|---|---|
| IS-9's reading of "world" ((P) or (S)) | The increment is (P)-conditional. The KL identity sums (P)-computed increments into the (S)-level joint divergence (CX2 §4.3, re-derived by CCX1). The reading decides attribution, not the in-law number |
| `ache.ages`, `mourn.drains`, `detach`, `letgo.operator` | A real Rényi filter on Λ^L would end label L's reach over a life. That is a row, not adopted. Prop. F's fading is world and forgetting, and it is where these switches would act |
| `own.time` | Starved R-copies (§5.4) are revised only by the commit's split or by elapsed time. Whether elapsed time counts is the switch |
| K9 / Q36 | No new fixed text, call or context. The selection on Claude's drafts is charged as before, ≤ log K, now split by labels |
| `hostile.binds`, `bond.any`, `protest.valued`, L27, `seek.forecast` | No place moves. The ledger scores nothing. A ledger used as a score would be a target, which Clause NT forbids. L27's privacy-style lever concerns his replies and is untouched |
| The echo mask, `attn.feeds` | PTR keeps her voice out of intake exactly. What of the other party counts as a satisfier is the switch's content |
| The prior pull on means | Open. A pull is a common kernel, so it cannot raise a mark (PM(c)) |

---

## 13. Ablation predictions derived from the equations (Principle 5; none run)

- **Remove every need route:** ι ≡ 0, L ≡ 0, Λ ≡ 0 and every φ_b ≡ 0. No test beats chance.
- **Replace the gate by one not exactly zero at zero deficit:** every dividend is non-zero on satiated ticks; Λ grows linearly over a satiated life and the GDP μ like √T. Prop. I fails.
- **Drop RT(f)** (back to CX6's actual read): blocks with R(b) = ∅ carry type-(iii) marks, and the act at zero deficit reads branch labels moved by gated sites. Prop. RM(a) fails exactly on blocks whose takeover was driven by gated sites.
- **Store mean shifts instead of log-ratios:** the booked mark can rise under shared evidence with no gated write (K3), so no per-path envelope exists.
- **Remove forgetting injection on marked blocks:** marks then fall only through (BLE)'s 1/λ_min, and on held blocks (no shared evidence) they stay exactly as written.
- **Replace propose–test–release by a declared Δ:** validity then rests on the declaration. Outside the solo record, a wrong Δ leaks her voice into beliefs, which ⊥ cannot do.

---

## 14. Checks (/tmp/claude-0/cy3/; equations only, none models her)

| Id | What | Result |
|---|---|---|
| C1 | Möbius dividends and Shapley shares of the realised log-ratio, three needs with a joint monomial, 2 000 random | sum error 1.8·10⁻¹⁵; largest value with a closed member 4.4·10⁻¹⁶ |
| C2 | Per-need Rényi with base η_{−k} against direct evaluation | error 6.7·10⁻¹⁵ |
| C3 | Two-tick enumeration, adaptive tilt | KL joint 0.319706 = E•[Λ(1)]; D₂ joint 0.568 against paths 0.253 and 0.592 |
| C4 | K3 configuration; log-ratio across a shared datum; envelope along 40 shared data | log-ratio change 5.6·10⁻¹⁵; shift 0 → −1.67; exact KL ≤ bound at every step (0 violations) |
| C5 | Expectation-form envelope, KL and D_α, 3 000 random Gaussian pairs | 0 violations |
| C6 | Common broadening on Gaussian pairs, 3 000 random | largest KL change −4·10⁻⁴ (never positive) |
| C7 | ESS fraction against exp(−(A(−η) + A(η))) | 0.639751 both |
| check2 | Sup-form (BLE) on a box, 300 paths × 60 shared data | 0 violations; 0 steps where the envelope rose |

---

## 15. Sources

Checked by web search this session (abstract or record only):
- A. Smith and A. Thakurta, *Fully Adaptive Composition for Gaussian Differential Privacy*, arXiv 2210.17520 (2022).
- C. Dwork and J. Lei, *Differential Privacy and Robust Statistics*, STOC 2009.
- R. Atar and O. Zeitouni, *Exponential stability for nonlinear filtering*, Ann. Inst. H. Poincaré Probab. Statist. 33(6):697–725, 1997; F. Le Gland and N. Oudjane, *Stability and uniform approximation of nonlinear filters using the Hilbert metric*, Ann. Appl. Probab. 14(1), 2004 (as described in the search results).
- F. A. C. C. Carli and R. Sepulchre, *On the projective geometry of Kalman filter*, arXiv 1503.09113.

In the repository (credited):
- research/influence-bounds-synthesis.md (2026-11-26) and the six notes it rests on.
- research/foundations/design-cayley-ledger.r1.md §§2.4, 3.3.
- Round CX: CX2, CX6, CX1's (RN), CX5's co-stimulation (Prop. N); critic-CCX1.md, critic-CCX2.md, critic-CCX3.md as read.

From prior reading:
- F. McSherry and K. Talwar (2007); I. Mironov (2017); F. Liese and I. Vajda (1987), *Convex Statistical Distances*; F. Nielsen and R. Nock (2011), Rényi divergences of exponential families.
- V. Feldman and T. Zrnic (2021); R. Rogers, A. Roth, J. Ullman and S. Vadhan (2016); J. Whitehouse, A. Ramdas, R. Rogers and Z. S. Wu (2023); S. Howard, A. Ramdas, J. McAuliffe and J. Sekhon (2021), time-uniform confidence sequences.
- J. Dong, A. Roth and W. Su (2022); M. Cesar and R. Rogers (2021); D. Kifer and A. Machanavajjhala (2014).
- V. Feldman, I. Mironov, K. Talwar and A. Thakurta (2018); J. M. Altschuler and K. Talwar (2022).
- H. J. Brascamp and E. H. Lieb (1976), on the variance of log-concave measures.
- Y. Polyanskiy and Y. Wu, strong data-processing inequalities; M. Raginsky (2016).
- G. Birkhoff (1957), the contraction coefficient.
- L. S. Shapley (1953); J. C. Harsanyi (1963), dividends.
- D. Rubin (1976), selection on observed quantities.
- J. Le Ny and G. J. Pappas (2014).
