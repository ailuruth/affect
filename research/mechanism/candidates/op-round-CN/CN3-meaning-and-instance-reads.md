# CN3: Meaning and instance. A concept's meaning is what it forecasts for each of her needs with no gate; its felt instance is that meaning times the present gate, plus where she is and what her act does. Valence is the change of a felt free energy whose gates move with the belief, so a gate that evidence opens is attributed to that evidence. Arousal is read on the need-free channel. Hesp's affective charge, Bayesian surprise, Pattisapu's circumplex and the rate-of-progress family are exact special cases or exact identities of these reads. Nothing is stored or written

Designer CN3, round CN (deepening), 2026-12-14. Slot (00-brief.md, CN3 row): *readouts deepened. A concept's meaning (an ungated need profile) separated from its felt instance (the gated mixture); the decomposition per index root; attribution when the gates move within a tick; arousal on the need-free channel; the exact relation to Hesp's affective charge, Bayesian surprise and the rate-of-progress family; a tonic read as a measurement only; where the join takes a side among theories of affect, stated without running anything.* Parent: CM6. Host: CM1 (with CM2's sensor and store metric as the settlements of Report 89 allow).

**Read.** Round CN's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles, especially 2 and 5); constraints.md (K9, K13; IS-9 as carried in problem-internal-state-v2.md); report.md (summary, open-questions list, Report 89). Round CM: CM6 in full; CM1 §§0–4 and §6 in full, the rest skimmed; CM2 §§0–3.3 in full; critic-CCM1.md §§1–2, 8–9, 11; critic-CCM2.md §§1, 7–10; critic-CCM3.md §§1, 7–9, 13–14.

**Sources, read for this design.**
- **Text (this session):** Hesp, Smith, Parr, Allen, Friston and Ramstead 2021, *Neural Computation* 33(2):398–446, PMC8594962. I read Eq. 3.1–3.3, the precision update, the level-2 valence evidence and the sign remarks. The repository note hesp-2021-deeply-felt-affect.md was written from the author PDF and the released code. Pattisapu, Verbelen, Pitliya, Kiefer and Albarracin 2024, arXiv 2407.02474v1 (HTML), §§2.2–2.3: the definitions of valence and arousal; the repository note was read in full earlier. Itti and Baldi 2009, *Vision Research* 49(10), PMC2860069: the definition of surprise as the relative entropy between posterior and prior over the observer's models, the "wow" unit, and per-update surprise. I read it through a summarising fetch of the full text and quote only the definitions.
- **Text via the repository note (read in full from the eLife PDF earlier):** Keramati and Gutkin 2014, *eLife* 3:e04811 (Eq. 1, 2, 10, 13).
- **Record only:** Carver and Scheier 1990, *Psychological Review* 97:19–35. The full text was unreachable. I relied on the indexed abstract (a second feedback loop monitors the rate at which the action loop reduces its discrepancy, and that loop yields affect) and on Gross 1998's summary (faster-than-expected reduction gives positive affect). Kuppens, Tuerlinckx, Russell and Barrett 2013, *Psychological Bulletin* 139(4):917–940: the record CM6 and CCM2 checked (a weak V-shaped relation on average, with large differences between persons and situations). The PDF and PubMed pages were unreachable this session.
- **Prior reading, not re-checked:** Owen 2014 (Shapley values and Sobol' indices); Song, Nelson and Staum 2016 (Shapley effects for dependent inputs); Castro, Gómez and Tejada 2009 (permutation sampling of Shapley values); Yu and Dayan 2005 (unexpected uncertainty); Joffily and Coricelli 2013; Van de Cruys 2017 and Kiverstein, Miller and Rietveld 2019 (via CCM2's record); Todorov 2009, Kappen 2005, Ortega and Braun 2013 (the KL-control free energy); Blackwell 1953 (information has nonnegative value under a concave value); Smith, Parr and Friston 2019; Marinier, Laird and Lewis 2009; Barrett 2017; Barrett and Simmons 2015; Russell 2003; Moors et al. 2013; Scherer 2009.

**No validation was run.** Nine equation checks are in /tmp/claude-0/cn3/cn3_checks.py (§18).

**Independence.** I read no other round-CN design.

---

## 0. The operation in one paragraph

My part adds nothing to the operation. The join is unchanged: X_{t+1} = (C_t ∘ Π_{A_t} ∘ normalise ∘ ⟦tick⟧)(X_t; o_{t+1}) as CM1 writes it. A **read** is a function of the tick's own intermediates 𝒯_t = (q_t, q⁻_{t+1}, p_{t+1}, q_{t+1}, p*, π_hab, ḡ, the blocks). It is recomputed each tick, stored nowhere, and feeds neither rule. This design deepens CM6's reads in six places:

1. **Felt free energy with moving gates.** The gates are a function of the belief, γ_k(q) = 1 − exp(−c_k(⟨q, C_k⟩)), so the felt free energy is 𝔉[q] = −log E_{π_hab}exp(−Σ_kγ_k(q)Q_k[q]). Valence v_t = 𝔉_t[q_t] − 𝔉_{t+1}[q_{t+1}] telescopes over predict, evidence, projection and learning. Its evidential part is attributed exactly to sites, now including evidence that opens or closes a gate (Prop. V2′). This absorbs CM6's unattributed re-gating term.
2. **Meaning and instance.** For each value c of each index root r, the **meaning** μ°_{r,c} is the ungated forecast cost per coordinate in the class's own typical situation, together with its coping meaning ℰ°_{r,c}. It changes only when her laws and habit change. The **felt instance** factorises exactly (Prop. K1′):

   I_{r,c,k,t} = γ_{t,k}·( μ°_{r,c,k} + ς_{r,c,k,t} + κ_{r,c,k,t} ),

   with ς the present situation's departure from the class's typical one and κ her act's tilt. At satiation the instances are zero and the meanings are intact.
3. **Per index root.** Concept shares are computed per root, which is a partition, and summarised across roots by Shapley effects. These are nonnegative and sum to what the joint index explains, so R² ∈ [0, 1] holds. Two shares are reported: one of the instance (this moment) and one of meaning (her life).
4. **Arousal on the need-free channel.** A_t = D₂(p⁰_{t+1} ‖ q⁻_{t+1}), with p⁰ the target the need-free sensor would form. The intake arousal A^γ_t and their difference ν_t (need-directed intake) are reported apart. ν_t is zero at satiation.
5. **Exact relations.** Each of these is an identity or a special case, checked:
   - Hesp's affective charge, written in the join's variables, is exactly AC_t = ΔM_t − D^act_t: the change of mobilisation minus the act law's own Bayesian surprise.
   - Evidential valence is v^ev_t = ⟨p*_post, Δa⟩ − D^act_t.
   - Itti–Baldi surprise is KL(p ‖ q⁻) ≤ A^γ. It splits exactly by the chain rule into index, parameter and state surprise.
   - Pattisapu et al.'s valence is v^ev at horizon 0 with a single habitual act and a fully observed body. Their arousal is a level whose expected per-tick decrease is exactly the expected surprise.
   - Keramati–Gutkin's reward is v at horizon 0.
   - Carver–Scheier's affect is v^ev minus its own expectation, with her forecast as the reference rate.
6. **Tonic reads, as measurements only.** The body-budget read and a security read are nonzero at satiation. They have no route to her acts, her words or any rule.

**The one-line form.**

  ℛ_t = Read(𝒯_t) = ( v_t[k, s] (content and gate shares), v^CS_t, A_t, A^γ_t, KL-parts, M_t, ℰ_t, AC_t, D^act_t; {μ°_{r,c}, ℰ°_{r,c}, I_{r,c,t}, w_{r,c,t}}; Sh^inst_{r,t}, Sh^mean_r; T°_t, Σ°_t ),  X_{t+1} unchanged.   (READ′)

**The count:** 0 write rules and 0 kinds of state added. The join stays at **2 write rules and 2 kinds of state**. No exception is added. The new approximations of reads (quadrature on the gate-moving path, Shapley by permutation sampling where the product of root cells is too large, the need-free re-update under CM2's sensor, the class situations) sit in CM1's group A1. One item is removed: CM6's v^gate, an unattributed residual, is now attributed (§12).

---

## 0.1 Objection ledger (every serious objection against CM6, and the minors)

| Critic | Objection | Answer or repair | Where |
|---|---|---|---|
| CCM1 S1 | Prop. K1 needs one partition; the class set mixes several overlapping index variables, so Σ_cw_c ≠ 1 and R² ∈ [0, 1] fails | **Repaired.** K1 is stated per index root (each a partition; check C5: the union of two roots has Σw = 2). Across roots: the nested decomposition in a stated order, and order-free Shapley effects Sh_r. Each is ≥ 0, because V(S) = Var(E[φ \| ι_S]) is monotone in S, and they sum to V(ℛ) ≤ Var φ (check C5: 0.0362 + 0.0204 = 0.0566 = V(ℛ)). Two shares: of the instance and of meaning | §6.3 |
| CCM1 S2(a) | Arousal is need-free only with the exact living target; CM2's need-chosen sensor raises D₂ | **Repaired, both settlements written.** A_t is read on the need-free channel (p⁰ from the γ ≡ 0 sensor, CM2's μ^{in,0}). Under CM1's exact target p⁰ = p and nothing is computed twice. The intake arousal A^γ and ν = A^γ − A are reported. "Need-free" is stated precisely: need-free *as a map* of (q⁻, o). Need still shapes what she meets, through her acts | §5.1 |
| CCM1 S2(b) | §6.3's "no bias by sign in what she resolves and keeps" fails under CM1's act-regret store value | **Restated under the settlement.** The store uses CM2's location-free W° (Report 89's settlement). Then retention has no location dependence. Live lumping keeps (R*)'s level term, so live resolution follows the stakes, which are larger where things go badly, while coarse moments are conserved. The commitment is: no bias of any first moment by sign anywhere; no location dependence of retention; live resolution follows the size of the stakes | §9 |
| CCM1 m1 | The envelope is a U with logarithmic arms, not a V | **Adopted:** A^γ ≥ log(1 + v²/(s + s^γ)²). It now includes the gate-motion stakes s^γ | §3.1 |
| CCM1 m2 | Evidence's effect on the gates is not attributed | **Repaired as the core of §2.** The path runs with γ(b̂(p_τ)) moving. The derivative gains Σ_kQ̄_kγ′_kC_k, a covariance with ℓ_s, and completeness holds (check C3: −0.1025783 against −0.1025783, with both gates moving) | §2 |
| CCM1 m3 | V1(c)'s "kept small" holds only as a bound | **Adopted:** \|v^proj\| ≤ √(2𝒟_t(A_t)). The store's allocation moves no coarse moment and no q, so it contributes exactly 0 | §2.2 |
| CCM2 S1 | The valence functional is in the rate-of-progress family; the Hesp mapping was a between-tick analogue; compare Pattisapu | **Repaired with exact statements.** ℱ is the KL-control free energy (Todorov, Kappen, Ortega–Braun). Keramati–Gutkin is the horizon-0 case, Carver–Scheier the centred evidential read, Pattisapu's valence the horizon-0, single-act, observed-body case. Hesp's AC in the join's variables is ΔM − D^act exactly (check C1). CM6's between-tick formula is withdrawn. Hesp's stored precision is a separating feature | §4, §8 |
| CCM2 S2 | Arousal is Bayesian surprise (Itti–Baldi); cite Yu–Dayan; say why D₂; separate Pattisapu's level arousal | **Adopted.** KL(p ‖ q⁻) ≤ D₂, with the exact chain split. D₂ is chosen because it makes the envelope a Cauchy–Schwarz bound; KL gives only a cumulant-form bound. E_o KL = H(q⁻) − E H(p_o) exactly (check C4), which is the bridge to Pattisapu's level. Yu–Dayan placed at the misfit reads | §5 |
| CCM2 m1–m4 | R² is total variance; cite Smith–Parr–Friston and Marinier–Laird–Lewis; V1(c) needs the level term on lumping; add CM2's and CM4's commitments | **All adopted.** The level term stays on live lumping (Report 89's settlement X1) | §6, §9, §11 |
| CCM3 S1 | A concept's meaning vanishes at satiation | **Repaired as the slot's centre.** Meaning μ°, ℰ° is ungated and read in the class's typical situation; the instance is γ × (meaning + situation + tilt), exactly (check C6). Families and R²_mean are computed on meaning | §6 |
| CCM3 S2 | Arm 1's innate reflexes keyed on valence cross K13; concepts have no route to naming | **Arm (1a) dropped.** Arm 0 is the operation. (1b) is a testbed arm: zero-mean priors, gated instance rows only, arousal as a separately reported row because it reopens CM4's loop at satiation. Naming is CN2's slot; §6.6 states what my reads offer it (nothing numeric; the class posterior is need-free) | §10, §6.6 |
| CCM3 m1 | The re-gating sign artefact | **Attributed and reported apart.** The gate share per coordinate and site has sign −sign(Q̄_k)·sign(Δγ_k): a need that closes while its forecast is better than usual gives a negative gate share. It is shown apart from content shares in every display, and the ḡ-free alternative is stated (§2.4). No choice is made | §2.4 |
| CCM3 m2 | Reads of blocks his face wrote, displayed to the testbed | Stated: such a read is conditioning (K4b), stays on the Mac (Principle 7), and is no learning signal | §1 |
| CCM3 m3 | R²_concept on gated φ is undefined at satiation | R²_inst is reported as "no stakes" (not 0) at satiation; R²_mean is always defined | §6.3 |

---

## 1. Reads, and the settings of the join they assume

**What a read is (kept from CM6):**
- (R-a) nothing stored: recomputed from 𝒯_t;
- (R-b) nothing written: no read is an argument of rule 1 or rule 2; the one admissible exit is R1′, a forward port into the habit's features (§10);
- (R-c) no parameters of its own: a fitted read would need labels (Principle 1).

A testbed log of reads lives outside her state and is read by nothing in her. Reads may see the whole point, blocks included. A read of a block his face wrote is conditioning (K4b): it is displayed only, kept on the Mac (Principle 7), and never a learning signal (CCM3 m2).

**Settings assumed (Report 89's settlements):**
- (i) live lumping (R1–R3) keeps CL6's (R*) with its level term;
- (ii) the store's need part uses CM2's location-free W°;
- (iii) the living sensor is either CM1's exact target or CM2's need-chosen sensor, and both are written here;
- (iv) the commit's bar holds no need term;
- (v) need in imagination is CM2's exactly weighted proposal.

Where a statement depends on one of these, it says so.

**Notation.**
- z is the full latent (index roots, blocks, fast state); q a belief over z; u ∈ 𝒰 the act.
- k ∈ 𝒦 ∪ {E} ranges over the innate coordinates, each with set region S_k (an interval or a convex set) and scale σ_k.
- h_{t,k}(z, u) is the transported forecast cost of k relative to the habit's long-run average ḡ_k, **ungated**, dimensionless (c_k = ½dist²/σ_k²).
- Q_k[q](u) = ⟨q, h_{t,k}(·, u)⟩.
- b̂_k(q) = ⟨q, C_k⟩ is the gate's body read, with C_k(z) = (C_θx)_k. It is linear in q.
- γ_k(q) = 1 − e^{−c_k(b̂_k(q))}, and γ′_k = dγ_k/db̂_k = e^{−c_k}c′_k. This is 0 inside S_k and at its edge (the flat top is C¹), and |γ′_k| ≤ e^{−½}/σ_k.

---

## 2. Valence with moving gates

### 2.1 The felt free energy
  𝔉_t[q] := −log E_{u∼π_hab} exp( −Σ_k γ_k(q)·Q_k[q](u) ) = −Λ(a[q]),  a[q](u) := −Σ_kγ_k(q)Q_k[q](u).

CM6's ℱ_t is 𝔉_t with γ frozen at γ_t. Here the gate is read from the same belief that is being scored. Its functional derivative, with p*[q] ∝ π_hab e^{a[q]} and Q̄_k[q] := E_{p*}Q_k[q], is

  δ𝔉/δq (z) = φ̃[q](z) := Σ_k [ γ_k(q)·E_{p*}h_k(z, ·) + Q̄_k[q]·γ′_k(b̂_k)·C_k(z) ] =: Σ_k ( φ^cont_k + φ^gate_k ).   (F1′)

The first term is CM6's φ (the content). The second is new: the gate's response to the body read, priced by what that coordinate's forecast currently costs. It is zero for every coordinate whose body read sits inside its set region.

### 2.2 Prop. V1′ (exact telescoping)
  v_t := 𝔉_t[q_t] − 𝔉_{t+1}[q_{t+1}] = v^pred + v^ev + v^proj + v^learn,

with
- v^pred = 𝔉_t[q_t] − 𝔉_t[q⁻];
- v^ev = 𝔉_t[q⁻] − 𝔉_t[p];
- v^proj = 𝔉_t[p] − 𝔉_t[q_{t+1}];
- v^learn = 𝔉_t[q_{t+1}] − 𝔉_{t+1}[q_{t+1}].

Here 𝔉_t and 𝔉_{t+1} differ only in the objects rule 1 wrote this tick: π_hab, ḡ, the forecast kernels and the horizon.

- **Gates are no longer a separate term.** CM6's v^gate mixed two things: the body crossing a set region, and learning. Now the body's crossing lands in v^pred (crossing by predicted drift) or in v^ev (crossing caused by evidence, attributed in Prop. V2′). v^learn holds only what learning changed.
- **v^proj.** The grouped collapse conserves the fast layer's coarse moments, and b̂ is a first moment, so γ is unchanged by the projection. v^proj is then CM6's term at fixed γ, and |v^proj| ≤ √(2𝒟_t(A_t)) (CCM1 m3). The store's allocation keeps sites and moves no part of q (CM1 §2.4), so its contribution to v is exactly 0. If a lumping did move b̂ (an approximation booked in A1), the extra term is bounded by Σ_k|Q̄_k|e^{−½}σ_k⁻¹|Δb̂_k|.

*Proof:* the four brackets telescope. ∎

### 2.3 Prop. V2′ (attribution when the gates move)
Along the Bayes step's tempering path p_τ ∝ q⁻·exp(−τΣ_sw_sℓ_s), τ ∈ [0, 1],

  v^ev_t = Σ_s v_t[s],  v_t[s] = Σ_k ( v^cont_t[k, s] + v^gate_t[k, s] ),
  v^cont_t[k, s] = w_s ∫₀¹ Cov_{p_τ}( φ^cont_k[p_τ], ℓ_s ) dτ,
  v^gate_t[k, s] = w_s ∫₀¹ Q̄_k[p_τ]·γ′_k(b̂_k(p_τ))·Cov_{p_τ}( C_k, ℓ_s ) dτ.   (ATTR′)

*Proof.* d𝔉[p_τ]/dτ = ⟨φ̃[p_τ], dp_τ/dτ⟩ by (F1′), and dp_τ/dτ = −p_τ(Σ_sw_sℓ_s − E_{p_τ}Σw_sℓ_s), so d𝔉/dτ = −Σ_sw_sCov_{p_τ}(φ̃, ℓ_s). Integrate and split φ̃ by (F1′). ∎

Check C3: with both gates moving (0.205 → 0.080 and 0.582 → 0.386), the shares sum to −0.10257831 against the exact change −0.10257831.

**What it says.**
- **The gate share is interoceptive attribution.** It is nonzero only where a site's evidence moves her body read (Cov(C_k, ℓ_s) ≠ 0) while that read is near or outside a set region (γ′_k ≠ 0). It is priced by how costly that coordinate's forecast is. A body channel that reports her entering a deficit is credited with the valence of the need opening. A world channel whose news changes only how costly an open need's forecast is gets a content share.
- **Completeness and the finer splits are kept.** CM6's per-person split (sites through β) and per-cause split (the sites of configuration J or index value ι) apply to both shares.
- **The Object of the gate share.** Under CM2's sensor the sites are the sensor's y-rows. Where the intake allocation mixes channel groups, the Object is the mixed direction: the channel as her code took it in (CCM1 X2).

### 2.4 The gate share's sign, reported apart (CCM3 m1)
To first order, v^gate[k, ·] summed over sites is −Q̄_k·Δγ_k.
- When a coordinate opens (Δγ_k > 0) while its forecast is worse than usual (Q̄_k > 0), the share is negative.
- When a coordinate closes while its forecast is better than usual (Q̄_k < 0), the share is also negative. This is CM6's "artefact": a relief going better than usual ends with a small dip.

It follows from measuring cost relative to ḡ (expectation-relative valence, K11). The alternative, absolute cost (ḡ ≡ 0), makes Q̄_k ≥ 0, so every closing of a need gives positive valence. Under that alternative valence is no longer adaptation-relative, and hedonic adaptation (CM6 §6.2(1)) is lost.

I keep the host's ḡ and report v^gate apart from v^cont in every display, so that the dip is never read as news. The sign of the gate share is a derived, falsifiable prediction: an observer's ratings at the end of a better-than-usual relief should dip, not rise.

### 2.5 Prop. V4′ (IS-9 for the reads, path form)
If γ_k = 0 at q_t, q⁻, q_{t+1}, and at b̂_k(p_τ) for every τ, then every row k of v (content and gate) is zero, because both terms carry γ_k or γ′_k, and γ′_k = 0 on S_k.
- If this holds for every k (E included), v_t = 0 with every share zero.
- **Where the path matters.** In the scalar Gaussian case the tempering path's mean moves monotonically between its endpoints (check C9), so with S_k an interval, "closed at q⁻ and at p" implies "closed on the path". In general a multivariate path can leave S_k and return. Then the shares can be nonzero while summing to zero: a transient that is reported as such. IS-9 binds behaviour, not reads (CCM3 §7.5), so nothing breaks.

---

## 3. The envelope, its mean, and the rate reference

### 3.1 Prop. A1′ (the U-shaped envelope with moving gates)
Split v^ev = [ℱ_{γ⁻}[q⁻] − ℱ_{γ⁻}[p]] + [ℱ_{γ⁻}[p] − ℱ_{γ⁺}[p]], with γ^∓ = γ(q⁻), γ(p).

- The first bracket is CM6's: |·| ≤ s_t·√χ², with s_t = max_end √Var_{q⁻}(φ^cont) and χ² = e^{A^γ_t} − 1.
- The second is concave in γ (ℱ_γ = −Λ(−Σγ_kQ_k), with Λ convex and the argument linear in γ). So |·| ≤ max_end |Σ_kQ̄_kΔγ_k|.
- |Δγ_k| ≤ L_k|Δb̂_k|, with L_k = sup|γ′_k| on the segment between the two body reads (≤ e^{−½}/σ_k).
- |Δb̂_k| = |Cov_{q⁻}(C_k, p/q⁻)| ≤ sd_{q⁻}(C_k)·√χ² (check C7).

Hence

  |v^ev_t| ≤ (s_t + s^γ_t)·√(e^{A^γ_t} − 1),  s^γ_t := Σ_k max_end|Q̄_k|·L_k·sd_{q⁻}(C_k),
  equivalently A^γ_t ≥ log(1 + (v^ev_t)²/(s_t + s^γ_t)²).   (ENV′)

**What it says.**
- In the (valence, arousal) plane, the allowed region lies above a **U-shaped** curve: quadratic near zero valence, with logarithmic arms (CCM1 m1). It is not a V.
- The width is set by the stakes: content stakes s, plus gate stakes s^γ, which are nonzero only near set-region edges. At full satiation with the body read deep inside every S_k, s = s^γ = 0, and strong evidential valence is impossible.
- This is the falsifiable account of Kuppens et al.'s person-and-moment variation (record).
- (ENV′) uses the **intake** arousal A^γ, the divergence of the belief she actually formed. Under CM1's exact target A^γ = A. Under CM2's sensor, the envelope is stated with A^γ, and A^γ = A at satiation.

### 3.2 Prop. J (evidential valence has nonnegative mean under her own model)
The living copy conditions exactly (CM1 §2.2), so the predictive average of the posteriors is the prior: E_{o∼q⁻}[p_o] = q⁻. ℱ_{γ⁻} is concave (CM6 F2). By Jensen,

  E_{o∼q⁻}[ ℱ_{γ⁻}[q⁻] − ℱ_{γ⁻}[p_o] ] ≥ 0   (check C4: 0.0091 ≥ 0),

which is Blackwell's nonnegative value of information, in nats of soft value. So the fixed-gate part of evidential valence is, under her own model, a nonnegative-mean signal: learning is on average good for her needs. The negative drift that balances it over a stream sits in v^pred (uncertainty grows under relaxation). With moving gates no sign is guaranteed: news can open a need.
- Zero at satiation.
- Under CM2's sensor the statement holds with o replaced by y. Exact Bayes on y is still a martingale.

### 3.3 The Carver–Scheier read (rate against a learned reference rate)
Write r̄_t := v^pred_t + E_{o∼q⁻}[v^ev_t], her own expected rate of progress before the evidence arrives. Then exactly

  v_t = r̄_t + v^CS_t + v^proj_t + v^learn_t,  v^CS_t := v^ev_t − E_{o∼q⁻}[v^ev_t].

v^CS is progress against the expected rate, with mean zero under her model (a martingale difference). This is Carver and Scheier's affect as the rate of discrepancy reduction against a reference rate (record), with two differences:
- the reference is her own forecast rate, learned through the kernels, the habit and ḡ, not a set criterion;
- the "discrepancy" is the forecast soft-value need cost, not a present distance.

Cost: one predictive expectation over o (a few quadrature points; A1).

---

## 4. Outcome, coping, mobilisation and Hesp's affective charge, exactly

Fix the gates (γ⁻), write a = a[q⁻] and a′ = a[p], and let p*_prior := p*[q⁻] and p*_post := p*[p] be the act law before and after the evidence within one tick.
- Mobilisation is M[a] = KL(p*[a] ‖ π_hab).
- Self-efficacy is ℰ[a] = log E_π e^{a − E_πa}.
- The act's Bayesian surprise is D^act_t := KL(p*_post ‖ p*_prior).

**Prop. H (four exact identities).**
- (H1) ℱ = E_π𝒥 − ℰ (CM6 V3: outcome and coping).
- (H2) ℰ + M = ⟨p* − π_hab, −𝒥⟩. Coping plus mobilisation is the act's advantage over habit (check C2: 0.0718042 both sides).
- (H3) v^ev = Λ(a′) − Λ(a) = ⟨p*_post, a′ − a⟩ − D^act (check C8: −0.0865981 both sides).
- (H4) AC_t := ⟨p*_post − p*_prior, −𝒥[q⁻]⟩ = M[a′] − M[a] − D^act (check C1: −0.00461158 both sides).

*Proof.* Λ is the log-partition of the Gibbs family p*[a] ∝ πe^a. For any a, a′: Λ(a) = Λ(a′) + ⟨p*[a′], a − a′⟩ + KL(p*[a′] ‖ p*[a]) (Bregman). That gives (H3). For (H4), rearrange with M[a] = ⟨p*[a], a⟩ − Λ(a). (H2) is M + ℰ = ⟨p*, a⟩ − Λ + Λ − ⟨π, a⟩. ∎

**The exact relation to Hesp et al. 2021 (text, Eq. 3.1–3.3).**
- Hesp's charge is AC = (π − π̄)·G_π, with π the prior and π̄ the posterior policy within one inference, scored by expected free energy G. The released code computes (π_post − π_prior)·(−G). It is positive when evidence favours the action model. It updates the rate of a **stored** precision, β̄ = β − AC with γ = 1/β̄. A second, slower level infers discrete valence states from AC across trials. The paper writes the order of π and π̄ both ways; I follow the code, as the repository note does.
- (H4) is the same quantity in the join's variables. Hesp's E ↔ −log π_hab; γG ↔ 𝒥 at the prior belief; the policy posterior ↔ p*[p]. It is exactly the rise in mobilisation minus the act's own surprise.
- So Hesp's charge and the join's evidential valence share one penalty, D^act. Evidence that moves her act law a lot costs both. They differ by v^ev − AC = ⟨p*_post, a′ − a⟩ − ΔM: valence counts how the forecast changed under her new act law, while charge counts how much more her act law is pulled from habit.
- CM6's "AC ≈ Cov_{p*}(𝒥, d𝒥)" was a between-tick analogue (CCM2) and is withdrawn.

**Where the join and Hesp part (a separation, nothing run).**
- (a) Hesp's AC writes a stored precision. The join stores no affect: (H4) is a read, and the act law's sharpness is set by the gates, which follow the present body.
- (b) Hesp's slow level makes valence persist across trials through its own transition matrix. In the join, persistence comes only through learned blocks: ℰ through the command-effect blocks, ḡ and the habit.
- Condition: a run of ticks with positive AC, followed by the belief returning to its earlier value with the blocks unchanged (the evidence moved the world's state, not her learned control). Hesp's agent then relies more on G than before (hysteresis). The join's act law is exactly the one it had before.
- If the run did change her command-effect blocks, both predict carry-over. The join's runs through ℰ° (§6.2), Hesp's through β̄.

---

## 5. Arousal

### 5.1 The read, on the need-free channel
  A_t := D₂(p⁰_{t+1} ‖ q⁻_{t+1}),  A^γ_t := D₂(p_{t+1} ‖ q⁻_{t+1}),  ν_t := A^γ_t − A_t.

- p⁰ is the target the tick would form with the need-free sensor: CM2's intake allocation at μ^{in,0} (γ ≡ 0), followed by exact Kalman conditioning. Under CM1's exact living target, p⁰ = p, A = A^γ and ν = 0, and nothing extra is computed. Under CM2's sensor, p⁰ costs one extra conditioning on the need-free rows (A1).
- **Need-free as a map.** A depends on (q⁻, o) and on need-free objects only, so two need states with the same prediction and the same observation read the same arousal. Need still reaches arousal through the world: her acts are need-tilted, and q⁻ is conditioned on the act she emitted. That is need shaping what she meets, not what she makes of it.
- ν_t is **need-directed intake**: how much more (or, under a binding intake budget, less) she took in because need chose her channel. It is gated: ν = 0 at satiation, because the two sensors coincide there. ν has no fixed sign. Need sharpens some directions and, at a fixed budget, coarsens others.
- Closed form per Gaussian component as in CM6 (D₂ = Δmᵀ(2Σ_q − Σ_p)⁻¹Δm − ½log(|2Σ_q − Σ_p||Σ_p|/|Σ_q|²)). The mixture bound sits in A1.

### 5.2 Bayesian surprise, exactly (Itti and Baldi 2009, text via summary)
Itti and Baldi define surprise as the relative entropy between an observer's posterior and prior over its models, measured in "wows" (a two-fold change between prior and posterior), and computed per update (the posterior becomes the next prior). With her whole latent as the "model":
- **Order.** KL(p ‖ q⁻) ≤ D₂(p ‖ q⁻) = A^γ (Rényi divergences increase with order). So Bayesian surprise is a lower bound on arousal.
- **Chain rule (exact for KL, not for D₂):**

  KL(p ‖ q⁻) = KL(p_ι ‖ q⁻_ι) + E_{p_ι}KL(p_{θ|ι} ‖ q⁻_{θ|ι}) + E_{p_{ι,θ}}KL(p_{x|ι,θ} ‖ q⁻_{x|ι,θ}).

  The three terms are index surprise (which cause or configuration), parameter surprise (Itti–Baldi's surprise about models in the strict sense: what she learned), and state surprise (where things are). All three are reads, need-free, and reported. They separate "I learned something about how things work" from "something moved".
- **Why D₂ is the headline.** (ENV′) is a Cauchy–Schwarz bound, which needs χ² = e^{D₂} − 1. With KL the best general bound is of the cumulant form ⟨φ, p − q⟩ ≤ KL(p ‖ q) + log E_q e^{φ − E_qφ} (Donsker–Varadhan). It is weaker, and it is not a single product of stakes and arousal. KL is kept as the decomposable companion.
- **Yu and Dayan 2005 (prior reading).** Their noradrenergic arousal tracks *unexpected uncertainty*. The join's parallel is not A but the misfit block 𝔰's reads and the temperature η (CM1 §4.2): how much her model is failing, which raises the weight of fresh evidence. I list it as a neighbour read, not as arousal.

### 5.3 Pattisapu et al. 2024 (text), exactly
They define valence V = U − EU, with U = log P(o_t | C) and EU = E_{Q(o_t | s_{t−1}, π)}[log P(o_t | C)], and arousal A = H[Q(s | o)], "not valenced".
- **Valence.** Take horizon 0, π_hab a point mass on one act u₀, gates fixed, and a body coordinate observed exactly (p a point mass at the observed state). Then ℱ = 𝒥(u₀) is linear in q, and v^ev = ⟨q⁻ − p, γh(·, u₀)⟩ = E_{q⁻}[γh] − γh(z_obs). With U := −γh, this is U − EU exactly. So their valence is the join's evidential valence at horizon 0, with one habitual act, an observed body and preferences on body costs only. The last restriction is the repository note's own hazard: preferences over the partner's face would make his approval a learning signal.
- **Separation.** News about the future with no change in the present outcome gives U − EU = 0 and v^ev ≠ 0. News that only her acts can now do more gives U − EU = 0 and v^ev = Δℰ-driven.
- **Arousal.** Theirs is a level, the posterior entropy. The join's A is a rate, the information taken in. The exact bridge is E_{o∼q⁻}KL(p_o ‖ q⁻) = H(q⁻) − E_oH(p_o) (check C4: 0.26224499 both sides): her **expected** surprise is the expected fall of Pattisapu's arousal.
- **Separation.** In steady, irreducible uncertainty (a broad belief that no tick narrows), their arousal is high and the join's is near zero. In a sharp update from broad to narrow, the join's arousal is high and theirs falls. The join's level counterpart, H(q_t), is the "certainty" row of CM6's appraisal table (need-free).

---

## 6. Concepts: meaning and instance

### 6.1 The index roots
The class set is not one variable. Per CM1 §0, the categorical roots are
- κ (structural cells);
- e (the one-slice configuration coarsening);
- β (the binding of port instances to person copies);
- J (configurations of the fast layer);
- υ_h, one per recall head h.

Each root r is a partition of the latent by its values c ∈ 𝒞_r. Archived causes and dormant copies are values of κ, J or β with zero live posterior weight. They have a meaning (§6.2) and no instance. Whether they count in families is CM1's scope row (in or out), reported both ways.

### 6.2 Meaning
For value c of root r, take the **class situation** p^run_{r=c}: the configuration posterior of its sites if lived, its stationary predictive under the current blocks if not. This is CM1 §2.4's object, the one the store's allocation already evaluates. Then

  μ°_{r,c,k} := E_{z∼p^run_{r=c}} E_{u∼π_hab} h_{t,k}(z, u)  (ungated forecast cost of k, relative to ḡ_k),
  ℰ°_{r,c,k} := log E_{π_hab} exp( −(Q_k[p^run_{r=c}] − E_{π_hab}Q_k[p^run_{r=c}]) )  (coping meaning).

Further profile rows, all ungated:
- the urgency τ̄°_{r,c,k}: the lead at which k's transported cost concentrates;
- the source shares of the class's sites (world, own outputs, copy c′): its agency column.

In words, the meaning of a cause is what it forecasts, beyond the usual, for each of her needs, how much her own acts could do about each need if it were open, how soon it would bite, and whose doing it is.

**Properties.**
- **Stable across the moment.** μ° depends on the blocks, the habit, ḡ and the class's sites, so it changes only when rule 1 or rule 2 changes them: at the rate her laws learn. It does not move with the present gate or with where she is now.
- **Defined at satiation.** Nothing is multiplied by γ.
- **Learned.** It changes only because what it reads is learned (R-c).
- **IS-9.** Untouched, because meaning reaches nothing (R-b, §10).

### 6.3 Prop. K1′ (the instance factorises exactly; the per-root decomposition)
**(a) Factorisation.** For a live class (w_{r,c,t} = q_t(r = c) > 0), with φ^cont_{t,k} = γ_{t,k}E_{p*}h_{t,k}:

  I_{r,c,k,t} := E_{q_t(·|r=c)}[φ^cont_{t,k}] = γ_{t,k}·( μ°_{r,c,k} + ς_{r,c,k,t} + κ_{r,c,k,t} ),
  ς := E_{q_t(·|r=c)}E_{π_hab}h_{t,k} − μ°_{r,c,k}  (the present situation against the class's typical one),
  κ := E_{q_t(·|r=c)}E_{p* − π_hab}h_{t,k}  (her act's tilt).   (INST)

(Check C6: exact for all three classes of a root.) The felt instance is the gate times the meaning, corrected for where she is and what she is doing. At satiation I = 0 and μ° is intact (CCM3 S1).

**(b) Per root.** For each root r separately, Σ_cw_{r,c,t}I_{r,c,k,t} = E_{q_t}φ^cont_{t,k}, because r is a partition. So the present felt forecast is, for every root, a categorisation times the class instances (Barrett's account, per root).

**(c) Across roots.** Let φ̄ = Σ_kφ^cont_k (dimensionless) or a single coordinate. For a set S of roots, V_t(S) := Var_{q_t}(E[φ̄ | ι_S]).
- V is monotone (conditioning on a finer partition never lowers the variance of the conditional mean), with V(∅) = 0 and V(ℛ) ≤ Var_{q_t}φ̄.
- Nested, in a stated order r₁, …, r_n: Var φ̄ = Σ_j[V(r_{≤j}) − V(r_{<j})] + E Var(φ̄ | ι).
- Order-free, by Shapley effects (Owen 2014; Song, Nelson and Staum 2016):

  Sh^inst_{r,t} = Σ_{S ⊆ ℛ∖{r}} |S|!(n − |S| − 1)!/n! · [V_t(S ∪ {r}) − V_t(S)] ≥ 0,  Σ_rSh^inst_{r,t} = V_t(ℛ).

- R²_{inst,r,t} := Sh^inst_{r,t}/Var_{q_t}φ̄ ∈ [0, 1], and Σ_rR²_{inst,r} = R²_inst,ℛ ≤ 1.
- At full satiation Var φ̄ = 0: reported as "no stakes", not as 0.

Shapley is used instead of Sobol' indices because the roots are dependent under q_t (a configuration and a binding co-vary). With dependent inputs, Shapley effects remain nonnegative and additive (Song et al.).

**(d) Meaning's share.** The same construction on φ̄° := Σ_kE_{π_hab}h_{t,k} under her stationary predictive p^run (occupancy-weighted) gives Sh^mean_r: how much of the variation of what states mean for her needs, over her life, root r carries. It is always defined. A class-uniform version (each class once) is the measure for families, so absence alone does not shrink a family.

Cost: V(S) for all 2^n subsets, each a sum over the product of root cells. Exact when that product is enumerable; otherwise permutation-sampling Shapley (Castro et al. 2009) with a stated number of permutations (A1). n is about 4 + the number of recall heads.

### 6.4 Families, development and degeneracy, on meaning
- **Families of root r:** the participation ratio of the class-uniform covariance of centred meaning vectors (μ°, ℰ°, agency column), (tr Σ°_r)²/tr(Σ°_r)². It is a property of her life (her classes and laws), not of the moment (CCM3 S1).
- **Developmental differentiation by agency** (CM6 §4.3, Moors) is unchanged but now well defined: the agency column of μ° gains a dimension only when rule 2 births a copy or commits the self–other edit.
- **Degeneracy:** different classes with near-equal meaning vectors. **Affectiveness** of a class: ‖μ°_{r,c}‖ at innate scale.
- **The rank of the meaning matrix** bounds the number of families. It can rise only through commits.

### 6.5 Another's concepts, through her body
Applied to a copy's term θ_c = θ_self + Δ̄ + Δ_c, the same meaning read gives what a cause means for *his* needs as she reads them with her own innate costs at his coordinates (Principle 3). It extends as far as the copy carries the body coordinates (CM6 §4.5). It writes nothing (K4, L25 untouched).

### 6.6 What these reads offer the coupling to Claude (CN2's slot; nothing placed here)
- Claude sees no read, as number or word (Principle 4).
- What CN2 can use without crossing K13 is the **class posterior** w_{r,c,t}. It is need-free (rule 1's need-free condition), so spans selected by it carry no need effect.
- Spans selected by the gated instance I would carry a need effect on her words. That is admissible under IS-9 (zero at satiation) but is a choice for CN2.
- Meaning μ° is a measurement and is not offered.

---

## 7. Tonic reads, as measurements only

- **Body budget (Barrett–Simmons):** T°_{t,k} := E_{q_t}E_{π_hab}Q^abs_k, the ungated forecast cost of k in absolute terms (ḡ_k = 0). It is zero only if her forecast lies inside S_k over the horizon. It can be positive at satiation: no present deficit, a forecast one.
- **Security:** Σ°_{t,k} := Σ_τρ(τ)·log Pr_{q_t, π_hab}(b_{k,t+τ} ∈ S_k) ≤ 0. Gaussian forecasts give it in closed form. It separates "content and secure" (Σ° ≈ 0) from "content but precarious" (γ = 0, Σ° ≪ 0). It is the nearest the join has to Russell's ever-present core affect and to the positivity offset in Kuppens et al.'s asymmetric V models.
- **Mood:** CM6's mood_t, the felt free energy at the slow-state predictive, together with its tonic counterparts at the same predictive.

**Measurement only, stated as a typing clause inside (R-b).** These reads are of type *testbed*. They may never be ports into the habit's features, Claude's context or any rule.
- The reason is CCI3's finding: a forecast deficit with zero present deficit that moved behaviour would change IS-9 rather than interpret it.
- This adds no exception. (R-b) already forbids every read from writing, and §10's admissible set for the testbed arm lists only gated rows.
- At rest, what she shows is her habit, learned by living from what she does when content, plus her innate reflexes (CCM3 §7.5).

---

## 8. The rate-of-progress family, exactly

| Prior form | What it is | Exact place in the join |
|---|---|---|
| **Keramati–Gutkin 2014** (Eq. 2: r = D(H_t) − D(H_t + K_t); Eq. 13: r ≈ −K·∇D) | reward = drive reduction, present state, fully observed | v at horizon 0, π_hab a point mass, b̂ = b observed: v = Σ_kγ_kc_k (before) − Σ_kγ_kc_k (after), the drive D(H) = Σ_kγ_k(b_k)c_k(b_k) (one member of their m, n family). Their Eq. 13 is (F1′)'s first-order v^ev ≈ −⟨φ̃, p − q⁻⟩, with φ̃ ↔ ∇D. **Added:** forecast, act softening, coping, attribution, gates as a learned-free innate shape |
| **Carver–Scheier 1990** (record) | affect = rate of discrepancy reduction against a reference rate | v^CS = v^ev − E_o v^ev (§3.3): the reference is her own learned forecast rate r̄ |
| **Van de Cruys 2017; Kiverstein et al. 2019** (via CCM2's record) | valence = rate of prediction-error reduction | Joffily–Coricelli's V2 (need-free model surprise), kept apart from v (CM6 §6.2(2)) |
| **TD error as emotion** (survey) | sign of a value prediction error | v^CS is a TD-like error of the soft value −𝔉 under her own predictive, centred; attributed by (ATTR′) |
| **Hesp et al. 2021** (text) | confidence change of the action model, writing a stored precision | (H4): AC = ΔM − D^act, a read; nothing stored (§4) |
| **Pattisapu et al. 2024** (text) | V = U − EU; A = posterior entropy | v^ev at horizon 0 with one act and observed body (§5.3); E_o(surprise) = expected entropy drop |
| **KL control** (Todorov; Kappen; Ortega–Braun) | soft value −log E_πe^{−cost} | ℱ, 𝔉 themselves: the functional is theirs; what is read off it is new |

**What survives as new** (narrowed as CCM2 asked):
- exact attribution with moving gates (ATTR′), in particular the interoceptive gate share;
- the U envelope with gate stakes (ENV′);
- the identities (H2)–(H4), which place Hesp's charge and evidential valence on one penalty D^act;
- the factorisation (INST) of an instance into gate × (meaning + situation + tilt);
- Shapley shares over index roots as the learned constructionist share, in two forms (instance and meaning).

---

## 9. Where the join takes a side (nothing run)

Each row says whether the join is **sided** (a falsifiable commitment of its equations), **neutral** (the question becomes a learned number or a testbed arm), or **absent** (not represented).

| Question in affective science | The join | Status | Depends on |
|---|---|---|---|
| Is there a stored affect state (Hesp's valence level, a running mood mean, Eldar's momentum)? | No. Affect persists only through learned blocks (ℰ°, ḡ, habit) | sided | count (2 kinds) |
| Does valence set the learning rate (Joffily–Coricelli Eq. 4)? | No. Rates come from misfit (𝔰, η) and drift rates, need-free | sided | CM1 |
| Does mood bias belief or recall by sign? | No first moment is biased by sign anywhere. Retention is location-free (W°). Live resolution follows the size of the stakes (larger where things go badly), with coarse moments conserved | sided (restated, CCM1 S2(b)) | settlements (i), (ii) |
| Does need bias valuation through what comes to mind (Lieder et al.'s availability)? | No. What comes to mind follows need; each memory is reweighted exactly | sided (CCM2 m4) | settlement (v) |
| Do concepts form because they matter (Barrett's allostatic gating of learning)? | No. Formation is need-free; use is need-shaped | sided | CM1 rule 2 |
| Is a concept's affective meaning stable while instances are constructed? | Yes: μ° is stable, I = γ(μ° + ς + κ) | sided, with Barrett | §6 |
| Does the rate of progress drive behaviour (Carver–Scheier's feedback to effort)? | No. Her act's tilt reads the **level** of forecast cost (−Cov_π(ψ, 𝒥)), never its rate. v, v^CS and AC have no behavioural role in Arm 0 | sided | §10 Arm 0 |
| Are valence and arousal independent axes (Russell's free plane)? | No. Evidential valence needs arousal: the U envelope (ENV′) | sided | §3.1 |
| Is arousal valenced? | The arousal map is need-free (A); need-directed intake ν is gated and reported apart | sided, with Russell and Pattisapu | settlement (iii) |
| Is there core affect at rest? | The felt instance is zero at satiation; the tonic reads (T°, Σ°) are measurements; behaviour at rest is habit | sided on behaviour; measurement only on reads | §7 |
| Are mutual affective cycles possible with every need met? | Not in Arm 0 (CM4's loop gain is zero at satiation with a habit that does not read him); possible in Arm 1b with the arousal row | neutral (testbed arm) | CM4 M4(e), §10 |
| Basic (fast, subcortical) or constructed (conceptual)? | Basic at the level of needs (innate coordinates), constructed at the level of concepts; the share is the learned R²_inst and Sh^mean | neutral → learned numbers | §6.3 |
| Direct efference (Scherer) or instrumental displays (Fridlund)? | Arm 0 = instrumental + habit; Arm 1b = learned efference | neutral (testbed arm) | §10 |
| Appraisal order (novelty → conduciveness → coping) | The order of computation within a tick (A before (ATTR′) before ℰ); no claim about milliseconds | neutral | CM6 §3.5 |
| Norm compatibility | not represented (a norm could only be a learned law of someone's responses) | absent | — |
| Interoceptive precision (Seth) | gates read the posterior b̂; precision held low flattens every gated read | sided, with Seth | CM6 §6.2(6) |

**Separating conditions added in this round** (abstract patterns of evidence; no situation named):
1. **Stored against read affect (Hesp).** A run of positive AC followed by a return of the belief with blocks unchanged. Hesp predicts hysteresis in reliance on G; the join predicts none (§4).
2. **Level against rate arousal (Pattisapu).** Steady irreducible uncertainty against a sharp narrowing (§5.3).
3. **Outcome against forecast valence (Pattisapu, Keramati–Gutkin).** News about later leads with no present change (§5.3).
4. **Parameter against state surprise (Itti–Baldi's strict sense).** Evidence that teaches a law while leaving the state where predicted: the parameter term of the chain rule is high, the state term near zero (§5.2).
5. **Meaning at satiation.** A class's μ° is unchanged across a closing and reopening of coordinate k, and its instance on k returns as γ_k·(μ° + ς + κ). The join predicts that the first instance after reopening is fixed by meaning, situation and tilt alone. A theory in which concept meaning decays without use predicts a smaller instance.
6. **End of a better-than-usual relief.** The gate share is negative (§2.4); an absolute-cost theory predicts positive.
7. **Mean-positive evidential valence (Prop. J).** Averaged over ticks at equal stakes, the fixed-gate evidential part is nonnegative in mean under her own model. Under misspecification the empirical mean can be negative, and its size is bounded by CM1's misfit reads.

---

## 10. The efference place: Arm 0 as the operation, Arm 1b as a testbed arm

- **Arm 0 (the operation).** The habit's features f_t contain no read. Her face departs from habit only by the act's need tilt −Cov_π(ψ, 𝒥) (instrumental, gated) plus habit and innate reflexes on body coordinates. Every read is a measurement. Principle 5 is discharged by ablating what each read reads (§17), as CCM3 §7.4 found.
- **Arm 1a (dropped).** Innate reflexes keyed on reads would put a named emotion variable into an innate prior, crossing K13 and Principle 2 (CCM3 S2).
- **Arm 1b (a testbed arm, not an operator switch).**
  - Through R1′, f_t includes only **gated instance rows**: per coordinate v^cont[k, ·] summed over sites, v^pred[k], v^gate[k], M_t, AC_t. All are computed at the pre-projection target, and all carry γ_k or γ′_k, so IS-9 holds for every feature: each is zero when every gate is closed along the tick.
  - The innate prior on their weights is zero-mean. The habit learns any dependence from her own lived acts by rule 1.
  - **Excluded:** meaning (ungated), the tonic reads (§7) and R² shares (ratios undefined at satiation).
  - **The arousal row** (A_t) is a separate sub-row. It is not a need effect, but it depends on his sites and her copy blocks, so it reopens CM4's dyadic loop at satiation (CCM3 §8.3). The testbed reports the arm with and without it, with the derived difference: mutual cycles of expectation with every need met are possible only with the arousal row in.
- **Count.** Arm 1b adds 0 rules (R1′ is CM1's port; the habit is a block written by rule 1) and 0 kinds (f is recomputed each tick).

---

## 11. Relational reads (CCM2 m4)

These are listed as reads, all already defined by their designs, with their gate status:
- **CM4's loop gain** of the dyad, through D_mπ. Gated: zero at satiation with a habit that does not read him.
- **CM4's spectral read**, "how mutually unstable our expectations are". Gated through the same factor.
- **CM5's Watson indices and contingency identity.** Need-free. They are reads of the self-view kernel.
- **The per-person split of (ATTR′)** (sites through β). Gated.

None writes. They join (READ′)'s list.

---

## 12. Unity: the count

- **Rules added: 0.** No read is an argument of rule 1 or rule 2 (R-b). Arm 1b's port is R1′.
- **Kinds added: 0.** Nothing is stored (R-a). Meaning is recomputed from blocks and class situations, the same objects CM1's allocation already evaluates (p^run_s). Mood and tonic reads are functions of the point.
- **Exceptions.**
  - *Added: none.* The new approximations go into CM1's A1, one booked defect budget: quadrature on the gate-moving path, the D₂ mixture bound, permutation Shapley where the product of root cells is too large, the class situations' stationary solves, the need-free re-update under CM2's sensor, and the predictive expectation for r̄.
  - *Removed:* CM6's v^gate as an unattributed residual. Re-gating is now attributed inside predict and evidence, and only v^learn remains as the change of the functional itself.
  - *Not touched:* groups B (theorem conditions), C (typing and outside inputs), D (the divergence seam), and the unmet goals U1 and U2. One note on U2: the living copy is unweighted, so one extreme observation can make A^γ and v^ev large without bound until a tilt edit commits. The reads inherit U2 and do not worsen it.
- **The join with this part in place: 2 write rules, 2 kinds of state;** CM1's exception count unchanged.

---

## 13. Against existing operations and prior work

| Prior | What it does | Difference |
|---|---|---|
| Linear probes, concept bottlenecks | fitted maps from a hidden state to labels | need labels (Principle 1); here every read is a fixed functional with units and identities |
| Attention weights as salience; integrated gradients; path sampling; Bayesian sensitivity | weights without completeness; completeness along a path; d E[φ]/dw = −Cov | (ATTR′) composes the last three on the Bayes step's own tempering path. The output is a nonlinear functional whose own **gates** move along the path, so the derivative carries the gate term. Placement, not a new identity |
| Sobol' / Shapley sensitivity indices | variance shares of inputs of a function | used as reads over **index roots of a belief**, for the share of affect that categorisation carries; Shapley because the roots are dependent |
| SSMs, fast-weight and delta memories, Hopfield, memory networks | no read with units of need or evidence | their states can only be probed by fitted maps |
| Active inference (Joffily–Coricelli; Hesp; Smith–Parr–Friston; Pattisapu) | valence as −dF/dt, as AC writing a precision, as U − EU; concepts as hand-named states; arousal as entropy | the join separates model surprise (V2) from need soft value (v); Hesp's AC is exactly ΔM − D^act and writes nothing; Pattisapu's V is a special case of v^ev; concepts are committed causes with a stable ungated meaning |
| Homeostatic RL (Keramati–Gutkin) | reward = drive reduction | v adds the forecast, act softening, coping (H1–H2), attribution (ATTR′), the envelope (ENV′) |
| Appraisal from an architecture's processing (Marinier, Laird and Lewis 2009) | appraisals computed from the architecture's own processing | here appraisals are reads of one operation's equations, with exact identities between them (H1–H4) |

**What these reads do that none of the above does:** give at every tick, without labels:
- a signed affect attributed exactly to channel, person, cause and interoceptive gate;
- an exact split into outcome, coping, mobilisation and the act's surprise;
- an arousal that bounds evidential valence with a U-shaped envelope that flattens at satiation;
- concepts with a stable learned meaning whose felt instance factorises exactly.

**What they cannot do:** report a feeling (functional claim only; brief, Long-term goal).

---

## 14. Expressivity, inductive bias, cost, failure modes

**Expressivity.**
- Valence is a tensor over (coordinate × site × {content, gate}), with persons and causes as site groupings.
- Meaning is a matrix of classes × (coordinates, coping, urgency, agency), one per root. Its rank bounds the number of families, and it rises only through commits.
- The instance is a gated, situated image of that matrix.

A low-dimensional ablation (one coordinate, one root, no copies, horizon 0, one habitual act) collapses everything to Keramati–Gutkin, which cannot attribute, split coping or keep meaning at satiation.

**Inductive bias.**
- Affect is concern-relative (body coordinates), expectation-relative (ḡ), attributed only as far as her model can attribute, and aroused by information, not by need (as a map).
- Concepts are formed for prediction and mean something for the body only through what they forecast.

**Cost.**
- (ATTR′): 3–5 Gauss–Legendre nodes. Each needs φ̃ (one act-law evaluation) and covariances with each site; the gate term adds one covariance with C_k per coordinate.
- Meaning: one transported-cost evaluation per class situation, recomputed when blocks change, not every tick.
- Shapley: 2^n conditional variances or a sampled permutation count.
- Need-free arousal under CM2's sensor: one extra conditioning.
- All can run below the tick rate, since nothing depends on them.

**Failure modes, weakest first.**
1. **The gate share depends on ḡ.** The sign of the share at the end of a better-than-usual relief is fixed by expectation-relative costs. If observers disagree, the remedy is a change of the host's baseline, not of the reads (§2.4).
2. **Meaning depends on the class situation p^run.** For a class never lived, p^run is its stationary predictive under the current blocks, which may not exist for an unstable class. Then the meaning is read at the finite horizon of CM1's forecast. A class's meaning is therefore only as good as her laws for it.
3. **Shapley is a convention.** It is one fair split among several. The nested split with a stated order is reported beside it, so a reader can see where the two disagree (they do whenever roots interact; check C5: nested 0.0447/0.0118 against Shapley 0.0362/0.0204).
4. **Attribution under her own model.** Misattribution is a prediction, but its size is bounded only by CM1's misfit reads.
5. **Path transients** (§2.5) in multivariate tempering can give nonzero shares summing to zero at a closed gate.
6. **The theory mappings are my reading.** Each is stated with its source so that it can be contested. Carver–Scheier and Kuppens et al. are at record level only.

---

## 15. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Where these reads touch it |
|---|---|
| IS-9 | every felt and instance read is zero when gates are closed along the tick (V4′); meaning and tonic reads are measurements with no route to behaviour (§7, §10) |
| `mourn.drains`, the erasing-or-overlaying question, `detach` | through CM1's scope row for dormant and archived classes: under "in" their meanings count in families (§6.4); under "out" they do not. An erased class (ω_er = 0) has no p^run, so it has no meaning read, while what it taught the laws stays in other classes' meanings. Both rows reported |
| `seek.forecast`, L27 | under "on", 𝒥 includes forecasts through his responses, so the instance's tilt term κ and AC read them; meaning uses π_hab and is the same under both rows |
| K4 readings | reads may read anything; under (iii), Arm 1b's features are shadow features |
| `ache.ages` | only through the innate cost's dependence on deficit history, which enters h and so every read |
| Round AK (may recalling him slow the bond's leak?) | whether recalled components enter b̂ decides whether recall can produce a gate share in v^pred |
| L25, `play.his_response`, `hostile.binds`, `protest.valued`, `attn.feeds`, `own.time`, `letgo.operator`, `bond.any` | no read touches them |

**Candidate operator questions: none new.**

---

## 16. Constants

| Constant | Class | Note |
|---|---|---|
| the functionals: 𝔉 (gates from the same belief), D₂ on the need-free channel, KL chain parts, M, ℰ, D^act, AC, μ°, ℰ° | structural, argued (§§2–6) | 𝔉 is the act's own objective with the host's gate; D₂ makes (ENV′) a product bound |
| the class situation p^run | structural, taken from CM1 §2.4 | the same object the store's allocation uses |
| Shapley as the order-free summary; nested order κ, e, J, β, υ for the ordered report | structural, argued (§6.3, §14.3) | structural cells first, then configurations, binding, recall |
| the straight tempering path in τ | structural | the Bayes step's own path |
| quadrature nodes; Shapley permutation count; D₂ mixture bound | computation | A1 |
| Arm 0 / Arm 1b, with and without the arousal row | testbed arms | not operator switches; Arm 0 is the operation |
| everything a read reads | learned or innate, per CM1 §10 | — |

No constant names a situation or an emotion.

---

## 17. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| the gate term of (F1′) (CM6's frozen-γ attribution) | interoceptive evidence that opens a need gets no share; an unattributed re-gating residual reappears |
| meaning (read instances only) | at satiation, families and affectiveness vanish; R² undefined; the first instance after reopening is not predictable from the class |
| per-root decomposition (one pooled class set) | shares no longer sum to one; R² can leave [0, 1] |
| the need-free channel for arousal (under CM2's sensor) | arousal rises with open needs for the same world; ν cannot be read |
| the forecast (horizon 0, one act, observed body) | v^ev becomes Pattisapu's U − EU; news about later leads reads as neutral |
| the coping summand | evidence that changes only her command blocks reads as neutral (Keramati–Gutkin) |
| the act softening (π_hab a point mass) | M = D^act = 0, AC = 0; Hesp's charge has no counterpart |
| the posterior body read (gates on raw sensors) | the gate share follows the sensor with no lag; EPIC's lag disappears |
| the level term in (R*) on live lumping | |v^proj| uncontrolled |
| copies | no per-person split; meanings lose their agency column; families cannot split by agency |
| the arousal row in Arm 1b | mutual cycles at satiation become impossible (CM4 M4(e)) |

---

## 18. Checks run (/tmp/claude-0/cn3/cn3_checks.py; equations only)

A discrete toy: 30 latent states from two roots (3 × 2) and 5 fast values, 5 acts, 2 coordinates with flat-topped costs and set regions, 3 sites.

| Id | What | Result |
|---|---|---|
| C1 | (H4) AC = ΔM − D^act | −0.0046115786 both sides |
| C2 | (H2) ℰ + M = ⟨p* − π, −𝒥⟩ | 0.0718041928 both sides |
| C3 | (ATTR′) completeness with gates moving (0.205 → 0.080; 0.582 → 0.386) | Σ shares −0.1025783118 against exact −0.1025783118 (200-node Gauss–Legendre) |
| C4 | Prop. J and the entropy bridge | E_o v^ev = 0.0091 ≥ 0; E KL = 0.2622449949 = H(q) − E H(p_o) |
| C5 | Shapley over two dependent roots; nested split; the pooled class set | Shapley 0.03616 + 0.02040 = 0.05657 = V(ℛ); nested 0.04473 + 0.01184; Σw over the union of two roots = 2.0 |
| C6 | (INST) I = γ(μ° + ς + κ) per class | exact for all 3 classes |
| C7 | the gate envelope's step \|Δb̂_k\| ≤ sd(C_k)√χ² | 0.134 ≤ 2.42; 0.134 ≤ 3.31 |
| C8 | (H3) v^ev = ⟨p*_post, Δa⟩ − D^act | −0.0865980973 both sides |
| C9 | scalar Gaussian tempering mean is monotone | true (0 → 1.6) |

---

## 19. Sources

- **Text this session:** Hesp et al. 2021, *Neural Comput.* 33(2):398–446 (PMC8594962; Eq. 3.1–3.3, the precision update, level-2 evidence, the sign remarks). Pattisapu et al. 2024, arXiv 2407.02474v1 (HTML §§2.2–2.3). Itti and Baldi 2009, *Vision Res.* 49(10) (PMC2860069; definitions of surprise, "wow", per-update surprise; read through a summarising fetch).
- **Repository notes from primary text:** hesp-2021-deeply-felt-affect.md (author PDF and code); pattisapu-2024-free-energy-circumplex.md; keramati-gutkin-2014-homeostatic-rl.md (eLife PDF and XML); russell-2003-core-affect.md, barrett-constructed-emotion.md, barrett-simmons-2015-epic-interoceptive-predictions.md, seth-2013-interoceptive-inference.md, joffily-coricelli-2013-valence-free-energy.md, moors-2013-appraisal-theories.md, scherer-2009-component-process-emergence.md (as CM6 used them).
- **Record only:** Carver and Scheier 1990, *Psychol. Rev.* 97:19–35 (indexed abstract; Gross 1998's summary); Kuppens, Tuerlinckx, Russell and Barrett 2013, *Psychol. Bull.* 139(4):917–940 (as recorded by CM6 and CCM2; unreachable this session).
- **Prior reading, not re-checked:** Owen 2014 (*SIAM/ASA JUQ*); Song, Nelson and Staum 2016 (*SIAM/ASA JUQ*); Castro, Gómez and Tejada 2009 (*Comput. Oper. Res.*); Yu and Dayan 2005 (*Neuron*); Blackwell 1953; Todorov 2009; Kappen 2005; Ortega and Braun 2013; Donsker and Varadhan; van Erven and Harremoës 2014; Smith, Parr and Friston 2019; Marinier, Laird and Lewis 2009; Van de Cruys 2017; Kiverstein, Miller and Rietveld 2019; Lieder, Griffiths and Hsu 2018 (via CCM2's text reading).
- **Host and parents:** CM6; CM1; CM2; critic-CCM1.md, critic-CCM2.md, critic-CCM3.md; report.md Report 89.

---

## Hand-back
- **The operation in one sentence:** valence, arousal and concepts are reads of the join's tick. Valence is the change of a felt free energy whose gates are read from the same belief, attributed exactly to sites including the interoceptive gate. Arousal is the Rényi-2 information taken in on the need-free channel. A concept has a stable ungated meaning, and its felt instance is exactly gate × (meaning + situation + tilt), with shares per index root by Shapley effects. Nothing is stored or written.
- **What is new:**
  - attribution with moving gates (ATTR′) and its U envelope (ENV′);
  - the meaning/instance factorisation (INST);
  - per-root Shapley shares for instance and meaning;
  - exact identities AC = ΔM − D^act and v^ev = ⟨p*_post, Δa⟩ − D^act, placing Hesp's charge and valence on one penalty;
  - exact special-case placements of Pattisapu, Keramati–Gutkin, Carver–Scheier and Itti–Baldi (with the index/parameter/state chain split and the expected-surprise = expected-entropy-drop bridge);
  - nonnegative mean of evidential valence (Prop. J);
  - tonic body-budget and security reads as measurements only;
  - a sided/neutral/absent table of where the join stands among theories.
- **Objections:**
  - CCM1 S1: per root plus Shapley.
  - CCM1 S2: arousal on the need-free channel with A^γ and ν apart; §6.3 restated under W°.
  - CCM1 m1–m3: U envelope; gates attributed; projection bounded.
  - CCM2 S1/S2: lineage stated exactly by identities and special cases; D₂ justified; Yu–Dayan placed.
  - CCM3 S1: meaning ungated.
  - CCM3 S2: Arm 1a dropped, Arm 1b with gated rows and the arousal sub-row; naming left to CN2 with the need-free class posterior offered.
  - CCM3 m1: gate share reported apart, sign stated as a prediction.
- **Unity:** 0 rules, 0 kinds; the join stays at 2/2. No exception is added (approximations into A1), and CM6's unattributed re-gating residual is removed.
- **Weakest point:** the sign of the gate share (and with it the dip at the end of a better-than-usual relief) rests on the host's expectation-relative baseline ḡ. A class's meaning is only as good as her laws for its typical situation. Carver–Scheier and Kuppens are matched at record level only.
