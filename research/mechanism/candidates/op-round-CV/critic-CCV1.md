# Critic CCV1 on round CV: mathematics and internal consistency (CV1–CV6)

Critic CCV1, round CV (a deepening round; full pace), 2026-12-14. Angle (00-brief.md, Critique table): shapes, well-definedness, claimed derivations and special cases re-derived, stability, what is learned and what is set.

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| CV1 the join written once with round CU's parts | 2 | 4 | no |
| CV2 her body a program, her senses an invariant | 1 | 3 | no |
| CV3 the access resolvent | 1 | 3 | no |
| CV4 construal in a frame against its classical rivals | 2 | 3 | no |
| CV5 what lasts, learned in her own life | 0 | 4 | no |
| CV6 one storage read twice, and the agreement wire | 1 | 3 | no |

**What I read this session.**
- Round CV's 00-brief.md; problem-core-operation.md; constraints.md §1–3 with the 2026-12-01 annotations (K4, K9, K10, K13).
- report.md: the summary after round CU and Report 97.
- Round CU: critic-CCU1.md (my predecessor) in full where it bears on the CV slots (§§1–4, 9–11).
- All six round-CV designs in full, except the source lists.
- The designers' own check outputs where they exist (/tmp/claude-0/cv1/checks.out).

brief.md, problem-internal-state-v2.md, CU1–CU6 and critic-CCU2/CCU3 I took as the designs and CCU1 quote them. I did not re-read them this session.

**Rules kept.**
- The strongest form of each design comes first.
- Every objection carries a repair. A design is fatal only if no repair keeps its core.
- **S** marks a serious objection: a stated claim, definition, count or guarantee fails as written, or two designs that must meet contradict each other and the host's version is the wrong one. **m** marks a minor one.
- No operator switch and no recorded reading is decided. Where an objection touches IS-9's reading of "world", I say what holds under each reading.
- No design names a situation or behaviour in its mechanism. Marked illustrations are not treated as parts.
- Checks are short evaluations of equations in /tmp/claude-0/ccv1/ (§10). None models her or anyone.

---

## 1. Summary

| Design | What re-derives | Main serious objection(s) |
|---|---|---|
| **CV1** | (EV′) as the exact Gaussian evidence. Prop. E′ (Jensen and Markov). (NC′)'s corrected increment. Prop. LG's Neumann bound in an induced block norm. (TW)'s need-freedom per path. The Owen identity. Spectral projection Π_s decouples the linear stable part. | **S1.** The occupancy typing (AT′) leaks over the room path's latency and echo tail. When her occupancy flag drops, her voice is still arriving at the microphone. So ζ^b on {o^• = 0} still holds (ℋ_true − ℋ_θ) applied to her last L samples, which is CU1-S1's product on offset windows (K5: 11 nonzero samples after each offset, up to 0.22). Prop. O's derivation fails. **S2.** The body's program/learned declaration is inconsistent. K_θ and I_θ are called learned and the actual body "a filter on learned rows" with a residual site, but nothing senses her simulated body (K10: no interoception). Either the actual body runs K_θ, and then the twin is exact with no drift, or it runs a declared K, and then K_θ is a redundant estimate of a known map. TW(b)–(c), the Π_s restriction's motivation and failure modes 1–2 rest on a drift the box does not have (CV2 settles it). |
| **CV2** | The Woodbury limit to P_W and P_WΦ = 0 (C1). The REML determinant term: −½ log det₊(P⁻) = +½ log det₊(P), with Φ shared across configurations. The trilemma P2. (GAP-𝔅) by subtraction. P6(c) at K ≡ 0. The telescoping of V_θ. | **S1.** The occlusion corner enters the twin's body, not only beliefs. Both runs integrate intake d(w), with w built from ζ^b = ŝ_b + S_bP_{W(y^•)}(o − ŝ). So ζ^b depends on her emission through the projector, multiplied by his innovation and by the learned predictive's error (K1: 2.87 across two emissions with a noisy predictive, 1.44 with an exact one). The twin is therefore not exact "on integrating directions too": on 𝒩, which CV2 chooses to read, the gap is a walk that never decays. And P9's "no model-error exception" fails, because the fill ŝ is a learned model. |
| **CV3** | Prop. W, for any 2 × 2 Γ, by detailed balance; equality 1/(1 − βρ), since λ_max ≥ \|λ_min\| when γ^{ii} ≥ 0. Prop. N(a)–(c). CS(c)'s c_k(p) from the bivariate-normal conditional. The Fisher row as one Fisher-scoring step. Prop. H as a valid upper bound. | **S1.** The repaired non-normal bound does not reach the copy her act reads. With τ_δ > 0, the act copy's latent gap inflates Var(m_c) under her measure, while A_{c0} is taken from P_c's write structure ("the same object in both copies"). So the act copy is always in Prop. H's mismatch case, never in Prop. W's (K3: whitened asymmetry 0.02). And Prop. H's N uses the contraction bound ‖A‖ ≤ 1, so ‖N‖₂ ≥ 1 for every row-stochastic Γ. Its a priori certificate is never below 1, and at β = 0.9 it is vacuous in 49 % of draws (K4). |
| **CV4** | (BORN) as a size-biased Gaussian construction. Prop. K(a). (KB), for φ = r. Prop. Inn(a). Prop. Id(a) via [G, √Φ]'s zero diagonal. The disc's slack operator in Prop. Sep(b), up to reflection and scale. The Möbius truncation with Γ^{(k)} omitting k equals Owen's extension at γ_k = 1. Theorem Z′(i). | **S1.** The count. The amended first kind is no longer a conditional-Gaussian family. The discrete configuration becomes a child of a continuous amplitude (J \| ψ ∝ ψ_J²), which CG distributions exclude. After the predict, ψ is a Gaussian scale mixture. The carried object is a PSD trace-one matrix on the index, so "the representation the family already carries" fails. **S2.** Prop. Inn's separation compares two different notions of neutrality, and the bookkeeping moves predictable transport out of the capped account. A framed construal with zero predictable displacement of the configuration weights on every state is the identity (Prop. K(a) with (b)). The disturbance Δw that a drift-free framed construal does produce is booked to θ's uncapped bettor-for. |
| **CV5** | (EV♯). E♯ with three components (Jensen and Markov at weight w). (HS). A♯ for both values of s. Prop. B's Ville step, and Σπ/(1 − π) ≈ log(1/s). Prop. R. Prop. T's corrected trilemma. Prop. D's staircase (v²m³/6). (GB)'s ¼. | None. The evidence formula is right. The drift bound holds after one correction (m1). CV5 also corrects CU3's trilemma, which CV1 and CV6 still repeat. |
| **CV6** | Prop. ONE(a)–(d) (Perron vectors of D^{½}N̄D^{−½}). The block-norm monotonicity step. Prop. CLK via the M-matrix Schur complement. (NN) by paths. (ADT) by products. Prop. AG(b) as an 𝓕_{s−}-measurable selection with fresh draws. | **S1.** The premise ρ(N̄) < 1 cannot hold in the join being certified. Under ℛ an unreactivated block is the identity (R0); lossless conventions are held exactly; her actual body's integrating coordinates have a unit eigenvalue (a carried node missing from Table N). Each is an SCC with root ≥ 1, so ρ(N̄) ≥ 1 and Prop. ONE never certifies the whole tick. (ADT)'s ρ̄ < 1 at held gains fails for the same reason. |

**Verdict in one line.** None is fatal. The round's three repairs that CCU1 asked for re-derive: the no-residual twin (CV1, CV2, CV6), the evidence at each centre (CV1, CV5), and a non-normal bound (CV1, CV3, CV6). The seven serious objections are of four kinds:
- **The round's own defect moves to the senses.** Removing model error from the body twin leaves *occlusion* as the one way her past emission reaches her own continuation. It enters the twin body through intake (CV2 S1). In CV1 it also arrives over the echo tail (CV1 S1).
- **What of her body is a program** (CV1 S2). CV2's criterion settles it against CV1, CV4 and CV6.
- **Bounds that do not reach the object certified** (CV3 S1, CV6 S1).
- **A count, and a bookkeeping of predictable transport** (CV4 S1, S2).

---

## 2. Where the designs meet: consistency findings

**Z1. Her body: CV2's criterion wins, and makes CV1's drift disappear.**
- CV2's criterion: a component is a program when the box consumes its output, and a model when the box consumes a sensor's reading of something real.
- This is the answer the brief asked for. Under K10 nothing senses her innate body, so the body is simulated, and its transition is a program. Learned parameters in it *define* it at each instant.
- CV1, CV4 (residual 2) and CV6 (Prop. TW(b)–(c)) keep "learned K_θ, I_θ, run open loop, drifting by model error", with a site that regresses "sensed body coordinates". On a simulated body there are none. The innate detectors d act on exafference, and they are inputs to the body, not readings of it.
- Mathematically there are two consistent cases, and in both the drift is zero:
  - the actual body runs K_θ (then the twin, which runs K_θ too, is exact);
  - or it runs a declared K (then K_θ only estimates a known map).
- **The join's form:** CV2's (RUN) on every component the box computes. Π_s becomes a *reading* of what the chain draw sees (CV2 P7 against CCU1's ω_𝒩 = ∅ row), no longer a necessity. Only the room path is a model.

**Z2. Her senses: CV2's (INV) dominates CV1's (AT′) as the split, but both leave occlusion in the body.**
- CV1's imputation on {o^• = 1} is (INV) with the removed subspace equal to the whole window. CV2's removes only span Φ(y^•) (p of T_w dimensions). So CV2 keeps more of him.
- CV2's Φ carries L delays, so it also covers the echo tail that CV1's flag misses (CV1 S1).
- In both, intake w depends on which subspace her need-shaped emission occluded. Both runs integrate w.
- CV1 reads the twin body only on Π_s, so there the occlusion decays at the leak. CV2 reads 𝒩 as well, so there it accumulates (CV2 S1).
- The join must state Prop. O / P5 as a corner of the *twin body*, not of beliefs alone.

**Z3. The non-normal bound: CV3's metric, CV6's block norms.**
- CV1's Prop. LG holds as stated: the Neumann series in an induced block-max norm. But "κ = ρ" holds only for two parties with γ^{0c} = γ^{c0} (K2: κ/ρ up to 2.19 otherwise).
- CV3's Prop. W is exact for any 2 × 2 Γ in 𝕎 = diag(e_0Σ_00, e_cΣ_cc). I re-derived it: detailed balance e_0γ^{0c} = e_cγ^{c0} holds for every 2-state chain, so 𝒜 is self-adjoint.
- CV6's (NN) holds for any 𝒜, but needs the whitened metric for its claim a, b ≤ 1.
- **The join's form:** CV6's block-norm comparison in CV3's e-weighted metric. With exact block norms in place of CV3's ‖A‖ ≤ 1, this is also CV3 S1's repair. It reduces to Prop. W at a common prior.

**Z4. What lasts: CV5's ℛ♯ replaces CV1's ℛ; CV1's and CV6's trilemma is false.**
- CV1's ℛ is ℛ♯ with:
  - s = 0 and κ = 0;
  - the jump merged into the fresh branch before conditioning (GPB order);
  - the hazard scored on π instead of the post-flow weight;
  - events booked at the filtered responsibility.
- CV1 Prop. L(d) and CV6 §2.8 keep CU3's "finite jump mass → lock-in; bounded drift with revision needs a restoring force". Under evidence resolution this is false. With s > 0, a persistent shift of δ widths is taken over after ≈ 2[log(1/π_r) + log(1/ε_N)]/δ² reactivations for any π_r > 0, while total jump mass is finite (CV5 Props B, R, T; re-derived).

**Z5. Claude's wire: three schedules, nested.**
- CV6's agreement set 𝒜 (calls where actual and twin onset and context coincide) is exactly the subset of CV1's E14 calls and of CV4's Clause W calls that the current wire already makes.
- So Clause AG is E14 or W2 restricted to zero extra calls, with membership class 1.
- CV4's W0 + (Miss) is the reference wire without AG.
- These are rows of one schedule, not rivals.

**Z6. The cube.** CV1's (LIT♮′) is CV4's (ACT^M) at r = 1, linearised at p^∅, θ = 0, with vertex bodies dropped (CV4 Prop. Corner; re-derived). CV4's vertex body twins are CV2's (RUN) on the tapes u^{(T)} (CV2 §9). Under Z1 they are exact, with no drift, so CV4's residual 2 disappears.

---

## 3. CV1: the join written once with round CU's parts

### 3.1 Strongest form
CU6 as host with every round-CU part in its winning version, and every serious CU objection answered in a ledger.
- **The body:** CU1's generator on three tapes. The twin reads no residual (Clause ♮″(b′), the sentence all three critics asked for). The transfer is a controlled direct effect. The chain draw reads only the stable spectral part.
- **The senses:** the split typed by accountability, so typed readers never hold her voice as his.
- **The literal route:** the cube's order-one corner.
- **The pair column:** CU5 inside CU2, with the corrected covariance, twin-typed access and a whitened bound.
- **What lasts:** CU3's ℛ with the corrected evidence and a hazard pooled over her own blocks.
- **CU4's frames** are left out under the count as written.
- **The count:** 2 rules, 2 kinds, 8 folded, 14 apart, every clause booked.

### 3.2 Audit (re-derived)
- **(EV′).** With prior 𝒩(θ^i, (P^i)⁻¹) and a quadratic log score ℓ(θ) = ℓ(θ^i) + uᵀ(θ − θ^i) − ½(θ − θ^i)ᵀA(θ − θ^i), the evidence is e^{ℓ(θ^i)}·e^{½uᵀ(P + A)⁻¹u}·det(I + P⁻¹A)^{−½}. ✓ This matches the designer's V3, which equals the exact values in CCU1's K3 cells.
- **Prop. E′.** w⁺ is concave in BF, so Jensen gives E_h[w⁺] ≤ π (at w = 0 before flow), and Markov gives P(w⁺ ≥ ½) ≤ π/(1 − π). ✓
- **(NC′).** Cov(Δh | her letters) = Gᵀ𝓡R⁺𝓡G. ✓
- **Prop. LG.**
  - ‖𝒜‖_♭ ≤ κ, and the Neumann series converges in an induced norm. ✓
  - Under a common prior, the whitened blocks are C and Cᵀ, the canonical correlation matrix and its transpose. ✓
  - But κ = ρ only when γ^{0c} = γ^{c0} (m1).
- **Prop. TW(a).** The right side of (TW) contains u^♮, η, w and blocks only. ✓ Need-free per path whatever K_θ's error, relative to w.
- **Π_s.** For linear f_𝔅, the spectral projector commutes with the transition, so Π_sx^♮ has decoupled dynamics. ✓ For nonlinear or state-dependent maps, see m4.
- **(LIT♮′).** Owen's identity ✓. The coupling identity at μ_k = 0 ✓.
- **Count.** 2 and 2 by the line's convention ✓. The index roots range over blocks as well; that is a stated widening.

### 3.3 Objections and repairs

**S1. The occupancy flag misses the room path's latency and tail, so her voice is still counted as his after she stops.**
- *The claim.* (AT′) gives typed readers ζ^b only "where her executed occupancy on g is off". Prop. O(a)'s derivation says "ζ^b on {o^• = 0} holds no self part". §7 adds "count none of her own voice as his, in content, on any shared group, whatever her room-path model's error".
- *Why it fails.* The microphone receives h ∗ y^•: her waveform convolved with the room path, which has a latency and an echo tail of length L. For L − 1 samples after her occupancy flag drops, o still holds Σ_{k}h_ky^•_{t−k}.
  - The split subtracts the learned ℋ_θ's prediction of it, so ζ^b holds (h − ĥ) ∗ y^• on those samples.
  - That is exactly CU1-S1's product (model error × her need-tilted voice), now on offset windows. It reaches intake to both runs, π^♮'s coordinates of him, and her own law.
  - K5: with a 20 % path error and L = 12, all 11 tail samples after an offset are nonzero, up to 0.22.
- *Repair (keeps the core).* Define the flag on g as her occupancy dilated by the declared latency bracket plus the declared echo-tail bound. C2 already declares the latency brackets, and CV2's family declares L.
  - Better, replace (AT′) on the microphone by CV2's (INV) (Z2). Its Φ(y^•) holds the L delayed copies, so the tail is removed exactly, and only p of T_w dimensions are occluded instead of the whole window.
  - Prop. O then holds as stated, with its occlusion mass now set by the projector.

**S2. The body's program/learned declaration is inconsistent, and the drift it creates does not exist.**
- *What §1.1 declares.*
  - f_𝔅 is declared.
  - K_θ and I_θ are "learned blocks", identified with "her body's next sensed value" as target (L3, "the sensed innate coordinates").
  - The actual run x^• is "a filter on learned [rows] (its site is the reafference residual)" (§2.1).
- *Why it is inconsistent.* K10 gives her no interoception, and her innate body is computed by the box. So nothing senses it: there is no "next sensed value", and no reafference residual on the body. The innate detectors d act on exafference, so they are inputs to the body, not readings of it.
  - If the actual body is computed with K_θ, the open-loop twin running the same K_θ is exact on every direction. Then TW(b)'s drift, TW(c)'s unbounded diffusion on Π_0 (V1b) and failure modes 1–2 describe nothing.
  - If the actual body is computed with a declared K, then K_θ is a redundant estimate of a known map, and the twin should run K.
- *Consequence.* The motivation for Clause ♮″(c)'s exclusion of Π_0 from her continuation ("an open-loop drift that grows without bound", §11) is a modelling artefact. The exclusion may still be chosen, but as a reading (CV2's P7 against CCU1's row), not as a necessity.
- *Repair (keeps the core).* Adopt CV2's criterion and table (Z1): K and D are declared, the learned satisfier enters as a potential on the read, and only the room path ℋ is a model.
  - TW(a) is kept. TW(b)–(c) and A1's "open-loop twin drift" are deleted.
  - Π_s becomes a stated row: whether the chain draw reads 𝒩 as the never-needy self's body.

**m1. Prop. LG's equality and its β range.**
- κ = ρ(𝒜) under a common prior needs γ^{0c} = γ^{c0}. In general ρ = √(γ^{0c}γ^{c0})‖C‖ while κ = max(γ^{0c}, γ^{c0})‖C‖ (K2: κ/ρ up to 2.19).
- "Whiten each party's block by its posterior covariance under the measure that computes it" gives block j two metrics under heterogeneous priors (one as an output of A_{ij}, one as an input of A_{ji}). An induced norm needs one metric per block.
- The depth clip is at (1 − δ)/ρ, while the bound needs βκ < 1.
- *Repair:* use CV3's e-weighted metric, one metric per block (its own measure), with mismatch factors, and CV6's block-norm comparison (Z3). Clip on the computed norm, which §2.7 already allows.

**m2. Prop. L(d) is false under the evidence-resolved step.** "Finite total jump mass → lock-in" holds only for an evidence-ignoring collapse. With evidence, any π_r > 0 lets a persistent shift take over in finite time while Σπ_r < ∞ (Z4). *Repair:* CV5's Prop. T. Bounded drift together with revision at every age needs a stayer atom, not a restoring force. Slow tracking is what needs the pull.

**m3. The hazard's type-II site scores the wrong predictive.** Σ_rlog[(1 − π)Z^h + πZ^f] ignores the fresh weight w already present before the flow. The mixture at the tick is (1 − w)(1 − π)Z^h + [w + (1 − w)π]Z^f. *Repair:* CV5's three-component score (HS), with booking at resolution.

**m4. Π_s for nonlinear or state-dependent bodies.** Π_s comes from "the Jacobian of x ↦ x + f_𝔅(x) on the set regions", but the twin runs off the set regions during need, and K_θ(x), I_θ(x) depend on state. The spectral split is then not invariant along the trajectory. *Repair:* declare a linear leak on fixed coordinates, or a contraction metric on the stable coordinates (C2).

### 3.4 One operation?
- **Rules and kinds:** 2 write rules and 2 kinds, with or without the repairs.
- **The repairs:** S1 changes a definition of the flag, or swaps in (INV). S2 changes the declaration table and deletes A1 items.
- **Exceptions:** 8 folded, 14 apart. A1 loses "open-loop drift" and gains "the room family's misfit" (CV2's).

### 3.5 Learned versus set
- The program/learned table is the real structural choice (S2).
- The stable/integrating split is declared ✓.
- The hazard's classes are declared ✓.
- α and q are learned ✓, but below the ages reached, the "innate form" is set. CV1 says so.

---

## 4. CV2: her body a program, her senses an invariant

### 4.1 Strongest form
- **The criterion.** A program is what the box consumes; a model is a sensor's reading of something real. It sorts the box exactly.
  - Her body has inputs and no innovation, so the twin is the program on the need-free tape with shared exogenous draws: exact on every direction, with learned parameters inside.
- **The trilemma P2.** No statistic of a real component's sensor is exact, faithful and computable without knowing the map. CU6's form and CU1's form each lose one property; CCU2's anchor loses one too.
- **Her voice.** Her own voice letters are render-read.
- **The microphone split.** It is agency inference at a known efference. In the improper room-prior limit it becomes the REML / blocking-matrix projection P_W, which removes every member of the declared family's image of her waveform, whatever the room is.
- **Occlusion.** What remains is stated as a corner (P5), with a maximal-invariant argument that it is irremovable.
- **Learned satisfiers** act as a potential on the read.

### 4.2 Audit (re-derived)
- **Woodbury.** C⁻¹ = W − WΦ(σ⁻²I + ΦᵀWΦ)⁻¹ΦᵀW → P_W, and P_WΦ = 0. ✓ C1 re-run in spirit: the projection is identical across room paths. ✓
- **The REML term.** −½ log det₊(P⁻) = ½ log det₊(P) = −½[log det V + log det ΦᵀV⁻¹Φ] + const, and Φ is the same for every configuration, so the responsibilities are correct up to a common constant. ✓
- **P2.** Two members of 𝓗 that agree on h(u^•) and differ on h(u^♮) give the same o and different targets. ✓
- **(GAP-𝔅).** By subtraction ✓. P6(c) at K ≡ 0 ✓.
- **P8(d).** Σ_t[V(w_{t+1}) − V(w_t)] telescopes ✓.

### 4.3 Objections and repairs

**S1. Occlusion enters the twin body through intake, multiplied by the learned predictive's error, and on 𝒩 it never decays.**
- *Algebra.* With one other source, ζ^b − s_b = −(I − S_bP_{W(y)})(s_b − ŝ_b) + S_bP_{W(y)}n.
  - For two emissions y^•, y^♮ on the same world, ζ^b(y^•) − ζ^b(y^♮) = S_b[P_{W(y^•)} − P_{W(y^♮)}][(s_b − ŝ_b) + n].
  - The first factor is a function of her need-shaped emission. The second is his innovation plus the error of the learned predictive ŝ (p⁰'s model of him).
  - K1: 2.87 with a noisy predictive, 1.44 with an exact one, against ‖s‖ = 13.6.
- *Where it goes.* §2.4 feeds w "only from (INV)" into **both** body runs, d(w) drives the body, and the twin is read on 𝒩 as well (P7).
  - So the twin body, which her own law reads, carries a function of her past emission. P1(a) does write "except through w".
  - On a marginal direction the per-window differences accumulate without decay. K1's last line shows an integrated intake gap that wanders (0.006, 0.021, −0.115 after 1, 10 and 50 windows).
- *Which claims fail as written.*
  - The header's "on stable and integrating directions alike".
  - Statement 7's "information lost, never content misattributed … class-1 information". It is in the body twin, a carried need-free statistic, not in a belief.
  - P9's "There is no model-error exception": ŝ is a learned model, and its error multiplies the need-dependent projector difference.
- *Repair (keeps the core).*
  - (i) State P5 as a corner of the twin body as well as of beliefs, with its per-window bound ‖S_b(P_{W(y^•)} − P_{W(y^♮)})‖·‖o − ŝ‖.
  - (ii) Do not let 𝒩 read the twin body (CCU1's ω_𝒩 = ∅ row, which §10 rejected on the ground that "it gains nothing in exactness"; it gains exactly this). Or keep 𝒩 and book the accumulating occlusion walk there as a stated door beside IS-9's reading.
  - (iii) Optionally, compute the twin's intake on occluded windows from ŝ alone (a function of p⁰, class 1) rather than from the contrast part, which removes the innovation factor at the price of the twin hearing less.
  - Under the line's operational reading, (i) with (ii) restores P9 with occlusion listed as its only exception, decaying on 𝒞.

**m1. P_W is undefined at rank-deficient Φ, and it is scale-invariant, so it is discontinuous at silence.**
- A narrowband or very short emission makes ΦᵀWΦ singular, so a pseudo-inverse is needed.
- P_W(εy) = P_W(y) for every ε ≠ 0 (K1: difference 1·10⁻¹⁶), while P_W(0) = W. So an arbitrarily quiet emission occludes p full dimensions.
- *Repair:* (ΦᵀWΦ)⁺ with a declared rank threshold set by the emitted energy against the sensor noise R. The thresholding error goes in A1.

**m2. P8(d) is a range bound, not a shaping invariance.**
- Ng–Harada–Russell's theorem is about policy invariance under potential-based reward shaping. Here V_θ shifts x̃, which enters gates nonlinearly (1 − e^{−c(x̃)}). So V_θ changes her acts, and through the world it changes the relief actually achieved.
- What holds is the integral bound relief ≤ leak + diam(𝒳_𝔅), for every V. The telescoping shows only that V_θ adds nothing to the integral of the read.
- *Repair:* state (d) as the range bound, and credit the shaping theorem only for the telescoping.

**m3. L1's target is the per-window LS fit.** By the definition of ζ^∅, the residual o − Σ_bζ^b − ζ^∅ equals Φĥ_LS. So L1 averages per-window least-squares fits, which should be GLS in W to match (INV). *Repair:* ĥ_{GLS} = (ΦᵀWΦ)⁺ΦᵀW(o − ŝ).

### 4.4 One operation?
- **Rules and kinds:** 2 and 2. (RUN), (INV) and (BODY) are inside rule 1, and (INV) carries nothing across windows.
- **Exceptions:** 8 folded, 14 apart.
- **With S1's repair:** A1 gains the occlusion's body route, and either an E row (𝒩 read) or a C2 declaration (𝒩 not read). No rule is added.

### 4.5 Learned versus set
- The program/model table, 𝓗 (basis, L, T_w), K, D and 𝒳_𝔅 are declared and argued ✓.
- V_θ, ℋ_θ, g_φ, Π_θ and the configuration priors are learned ✓.
- λ is a learning hyperparameter ✓.

---

## 5. CV3: the access resolvent

### 5.1 Strongest form
- **The type space.** It is half-expanded (Townsend): her type holds her filtered posterior over his estimate. So depth 2 is a filter, corrected by his choices through a Fisher-scoring row of his gated homeostatic tilt.
- **Access** is built from her own transduction at his pose and a configuration that holds her only as twin.
- **Higher orders.** Depth ≥ 3 is the Golub–Morris resolvent, alternating the two measures, with no common prior at any depth.
- **The norm.** With two parties every Γ is reversible, so under a common prior the order operator is self-adjoint in diag(e_iΣ_ii), and the resolvent norm is exactly 1/(1 − βρ).
- **The spectrum** is placed between agreement rate, evident p-belief (which moves the other way) and common learning on the finite index.
- **The noise.** CU5's covariance is recovered as the act copy's case Σ_δ = Σ^e.

### 5.2 Audit (re-derived)
- **Prop. W.**
  - Σ_00A_{0c}ᵀ = Σ_{0c} and Σ_ccA_{c0}ᵀ = Σ_{c0}, so with e_0γ^{0c} = e_cγ^{c0} the off-diagonal blocks are adjoint in 𝕎. ✓
  - The diagonal blocks γ^{ii}I are self-adjoint ✓.
  - Per canonical direction, the 2 × 2 has eigenvalues (a + d)/2 ± √(((a − d)/2)² + b²) with a, d ≥ 0, so λ_max ≥ |λ_min| and λ_max = ρ. The resolvent norm 1/(1 − βρ) is then exact. ✓
- **Prop. H.** This is the block-norm bound with contractions of norm ≤ 1 and mismatch factors κ_i. It is valid ✓, but see S1.
- **Prop. N.** (a) and (b) follow from (MOM); (c) uses 𝓡(R⁺ + KΣ^eKᵀ)𝓡 = 𝓡𝓡⁺𝓡 = 𝓡. ✓
- **CS(c).**
  - P(X_c ≥ b | X_0 = b) = Φ(−b√((1 − r)/(1 + r))) ≥ p ⇔ b ≤ −Φ⁻¹(p)√((1 + r)/(1 − r)). ✓
  - It rises in s = r² and diverges as s → 1. ✓
- **(F).** A Kalman update with pseudo-observation Dŝ + 𝓘⁺g at precision w𝓘 is one Fisher-scoring step ✓. 𝓘 ⪰ 0 by construction ✓.
- **Count:** 2 and 2 ✓.

### 5.3 Objections and repairs

**S1. The exact-norm proposition never applies to the copy her act reads, and the fallback a priori bound never certifies contraction.**
- *Where the act copy stands.* In the act copy, δ is a latent with prior τ_δ²Σ^e. It enters his channel (y = K(ℓ^♮ + δ) + v), so under her act-copy measure Var(m_c) is larger than under P_c's write structure.
  - CV3 computes A_{c0} under P_c with "the write structure" and says "A_{c0}'s coefficients … are the same object in both copies".
  - Then A_{0c} (her measure, act copy) and A_{c0} (his measure, write copy) come from different joint laws of (t_0, m_c). The cross-covariance is unchanged by an independent δ, but Σ_cc is not.
  - So at τ_δ > 0 the act copy is a measure mismatch on his block even under a common prior over z, and Prop. W's self-adjointness fails there (K3: whitened asymmetry 0.020; the norm ratio is 1.0002 in that draw, small, but not the identity Prop. W asserts).
  - The act copy is therefore always Prop. H's case, with κ_c² = λ_max((Σ^φ_cc)^{−½}Σ^♮_cc(Σ^φ_cc)^{−½}) > 1.
- *Why Prop. H does not certify.* N = [[γ^{00}, γ^{0c}κ_c], [γ^{c0}κ_0, γ^{cc}]] dominates entrywise a row-stochastic matrix, so ‖N‖₂ ≥ 1 always (K4: minimum 1.0009).
  - The bound (1 − β)/(1 − β‖N‖₂) is then ≥ 1 for every β. It never shows that the consensus loop has gain below one.
  - At β = 0.9 it is vacuous outright (β‖N‖₂ ≥ 1) in 49 % of draws (K4), while the true (1 − β)‖R‖ has median 0.76.
- *What survives.* The "computed" norm in Prop. L′(i), which CV3 lists first. So the certificate is not broken. What fails is the slot's a priori bound "that holds for non-normal operators" for the copy that matters.
- *Repair (keeps the core).* Use exact block norms in place of the contraction bound 1. In the e-weighted metric with each block whitened under its own measure, put Ñ = [‖𝕎_e^{½}𝒜_{ij}𝕎_e^{−½}‖]_{ij} (the whitened blocks: top canonical correlations times mismatch factors).
  - Then ‖𝒜‖_{𝕎_e} ≤ ‖Ñ‖₂, and the resolvent bound (1 − β)/(1 − β‖Ñ‖₂) holds (K4: 0 violations, median 0.90 against the true 0.76) and is informative.
  - At κ = 1 it reduces to Prop. W.
  - Report the act-copy mismatch κ_c as a function of τ_δ, as a read.

**m1. The clip set "by arithmetic" is a hidden hyperparameter.** β̄ at cond(I − β𝒜) ≤ 1/√ε_mach makes the reads depend on the floating-point format the solve runs in (float32 against float64 move β̄ by orders of magnitude). *Repair:* clip at β‖Ñ‖ ≤ 1 − δ with a declared margin (B1), and report when it binds.

**m2. "Type space" in the act copy.** Prop. TS′'s "her interim belief is her own posterior, exact by the tower property" holds for the write copy. In the act copy she treats δ, which she knows, as latent. So the act copy is a typed construct, not a Harsanyi type for her actual information. *Repair:* state TS′ for the write copy, and call the act copy a typed restriction of it, with Prop. IS as its guarantee.

**m3. Prop. A and Prop. IS(iii) cite CU6's Prop. W♮ for p^∅'s need-freedom and π^♮'s echo masking.** Those are exactly the routes round CU found leaking. *Repair:* state both relative to the repaired split (CV2's (INV) or CV1's (AT′) with S1's repair), and list the occlusion corner among Prop. IS's routes.

### 5.4 One operation? / learned versus set
- **Count:** 2 and 2; 8 folded, 14 apart (15 with the latent-gate clause apart). The repairs change one bound and one clip.
- **Learned and set:**
  - ψ, P_c, ε_c, Γ, β, τ_δ, φ_δ and Q_{K+1} are learned ✓.
  - Σ_δ ∝ Σ^e and Fisher curvature are structural and argued ✓.
  - The clip is not structural (m1).

---

## 6. CV4: construal in a frame against its classical rivals

### 6.1 Strongest form
- **The representation.** The literal configuration law is read as the diagonal second moment of a Gaussian amplitude. Construal is one Kraus push-forward K = U√ΦUᵀ in a content-generated Cayley frame, and evidence stays diagonal Bayes.
- **Placement against rivals, with a proof each:**
  - no new law class beyond OOMs;
  - no finite classical refinement reproduces the route exactly (psd against nonnegative rank, via the disc's slack operator);
  - displacement bounded by Hellinger information (KB);
  - first-order invisibility, so θ's information is singular at the spike.
- **The cube** is closed on her body, with vertex twins and vertex gates, and read through the degree-r Möbius truncation of costs.
- **Calls** are timed at the chain draw's onsets, so membership is exact with no shadow call.
- **The count** is stated both ways.

### 6.2 Audit (re-derived)
- **(BORN).** Under the size-biased law ∝ ‖ψ‖²𝒩(0, ρ) with J | ψ ∝ ψ_J², P(J) = ρ_JJ/tr ρ. ✓
- **Prop. K.**
  - (a): r_a = r_b for all a, b with Σw̃r = 1 forces r ≡ 1, so K = I. ✓
  - (b): Δw_J = −Σ_{a≠b}U_JaU_JbH²_abρ̃_ab, and Cauchy–Schwarz on orthonormal columns gives (KB), when φ = r (m1). ✓
- **Prop. Inn(a).** Nonnegative matrices summing to I are diagonal, so they commute. ✓
- **Prop. Id(a).** ∂_θK|₀ = [G, √Φ], whose diagonal is zero. With ρ and √Φ diagonal every first-order diagonal term vanishes. ✓ The aspect weights also move only at O(θ²), since G_aa = 0. ✓
- **Prop. Sep(b).** cos²(α − β) = (1 + cos 2Δ)/2, which is half the disc's slack 1 − cos(2Δ + π). ✓ The disc has infinite nonnegative rank. ✓
- **(ACT^M).** Σ_SΓ^{(k)}(S)μ[Q_k](S) = Σ_{S∌k}Π_Sγ·(μQ(S) + μQ(S ∪ k)), which is Owen's extension at γ_k = 1. ✓ Every term with j ∈ S carries γ_j for j ≠ k ✓ (Theorem Z′(i)).
- **Clause W.** E[calls]/E[voiced onsets] = 1/E[acceptance at onset]. ✓

### 6.3 Objections and repairs

**S1. The count: the amended family is not conditional-Gaussian, so "the representation the family already carries" fails.**
- *In the family.* In the carried family (CU6's 𝒬⁺), a Gaussian sits *under* each configuration: the configuration is the parent.
- *In (BORN).* The configuration is drawn *from* a continuous amplitude (J | ψ ∝ ψ_J²), so a continuous variable is the discrete variable's parent.
  - Conditional-Gaussian distributions exclude discrete children of continuous parents (Lauritzen and Wermuth 1989).
  - The joint (BORN) constructs is size-biased, not Gaussian.
  - After the predict, ψ′ = K₀ψ + Σξ_{IJ}K_{IJ}ψ with random multipliers, a Gaussian scale mixture. So "zero-mean Gaussian" holds only after moment projection.
- *What is carried.* What the operation carries and propagates is a PSD trace-one matrix over the index: a density matrix, whatever it is called.
- *Consequence.* The amended sentence changes the family's class rather than reparameterising it. "2 kinds under the amended sentence" is a new convention, not the old count kept. CV4 is candid that the strict count is 3. The rhetoric that the coherences are already "the representation the family carries everywhere" is what fails.
- *Repair (keeps the core).* Write the first kind as "a point of a hybrid family: a PSD trace-one operator on the configuration index whose diagonal is the configuration law, with a Gaussian per configuration". Say that this family strictly contains the CG family (equal at θ ≡ 0), and let the round decide whether that is one kind. CV1's exclusion stands until it does.

**S2. Prop. Inn's separation compares unlike neutralities, and predictable displacement is booked off the capped account.**
- *The comparison.* Inn(a) takes classical construals whose nonselective action is the identity on *configuration weights*. Inn(b) takes framed construals that are drift-free in *their own frame* (aspect weights a martingale).
  - But a drift-free framed construal moves the configuration weights predictably, by Δw (Prop. K(b); D4: 0.044).
  - And a framed construal whose predictable configuration displacement is zero on every state is the identity: Δw ≡ 0 for all ρ forces H²_ab = 0 wherever U mixes a and b, hence r_a = r_b and K ∝ I by K(a).
  - So at equal neutrality the dichotomy "classical order lives in the drift, framed order in the innovation" disappears: both carry predictable configuration drift.
- *The bookkeeping.* §0.1's "correction" books Prop. Dist's disturbance, which is predictable, to θ's bettor-for. That moves predictable transport out of λ^D's capped bettor-against, the line's guard on predictable movement.
- *Repair (keeps the core).*
  - Book Δw on the drift's capped account, and only the frame-martingale part on θ's bettor.
  - Restate Inn as a statement in the frame basis.
  - Rest the case against (Ker) on Prop. K (displacement tied to information) and Prop. Coh′ (act-silent coordinates at equal |𝒥|), which do hold.

**m1. (KB) holds for φ = r only.** With ω^J < 1 and ω^D ≠ 0, E_f√(φ_aφ_b) ≠ C_ab. *Repair:* define C^ω_ab := E_f√(φ_aφ_b) and state (KB) with 1 − C^ω.

**m2. Prop. Sep(b)'s reachability.** Invertible Kraus steps keep rank, so from a mixed diagonal start the pure states are reached only in the limit. The argument needs the *closure* of the reachable set, which is enough because polyhedral lifts are closed. *Repair:* say "the closure of the reachable states contains the circle".

**m3. Theorem Z′'s premises.**
- It is stated relative to a need-free ŵ, which CV2 S1 shows carries occlusion.
- Its residual 2 (the vertices' open-loop body drift) disappears under Z1.
- *Repair:* restate with the twin by CV2's (RUN) and occlusion listed as a residual.

### 6.4 One operation?
- **Rules:** 2.
- **Kinds:** 3 as the family is written. 2 only if the round adopts the hybrid family as one kind (S1); 2 in fact at θ ≡ 0.
- **Exceptions:** 8 folded, 15 apart (14 with the Born read in A1).
- **Body twins:** |𝒱_r| vertex body twins are fast copies of p⁰'s kind ✓.

### 6.5 Learned versus set
- θ_c and the frame maps are learned (population, then her life) ✓.
- r and M_U are computational ✓.
- The Born read is structural ✓.
- Prop. Id(c)'s singular rate (θ ≳ n^{−1/4}) is an honest statement that θ is effectively *set* by population material at her data scale, unless it is large.

---

## 7. CV5: what lasts, learned in her own life

### 7.1 Strongest form
- **The step.** Each block is filtered under a jump latent with three components conditioned separately and collapsed after conditioning (the IMM order), weighed by the exact per-centre evidence.
- **The hazard** is a mover–stayer survival in information age, learned as a block of the join from her own blocks' resolved revisions, pooled hierarchically over structural classes, with population material as a weak hyperprior.
- **The bound.** The stayer atom makes total jump mass per regime finite. So false revisions over a whole life are finite (Ville on the mean-one odds), while every persistent detectable shift is still revised at a cost logarithmic in age.
- **The trilemma** is corrected: slow tracking, not revision, needs a restoring force.
- **One clock.** The join's relaxation is an exact corner of ℛ♯, and one clock covers blocks, public copies and the slowest feature member.

### 7.2 Audit (re-derived)
- **(EV♯).** As in §3.2 ✓.
- **E♯.**
  - X := (λ^FZ^F + λ^NZ^N)/Z^H has E_H X = w + (1 − w)π, and w⁺ = X/(λ^H + X) is concave. So E w⁺ ≤ w + (1 − w)π. ✓
  - Markov gives P(X ≥ λ^H) ≤ E X/((1 − w)(1 − π)). ✓
- **(HS).** ∂/∂π of log[(1 − w)(1 − π)Z^H + wZ^F + (1 − w)πZ^N] = ρ^N/π − ρ^H/(1 − π). ✓
- **A♯.** −log π with π ≈ (1 − s)α(1 + τ)^{−α−1}δτ/S(τ), S → s, gives (1 + α)log(1 + τ) + log(s/((1 − s)αδτ)). ✓
- **Prop. B.**
  - Ville: a nonnegative martingale starting at π/(1 − π) reaches (1 − ε)/ε with probability ≤ (π/(1 − π))·ε/(1 − ε). ✓
  - Π(1 − π_r) → S(∞) = s, so Σπ_r/(1 − π_r) ≈ log(1/s). ✓
  - The geometric count of regimes ✓.
- **Prop. R and T.** A persistent shift: an injection at any π_r > 0 gains ≈ ½δ² nats per reactivation and takes over in finite time. ✓ So finite mass does not mean lock-in, and CU3's trilemma is correctly moved (Z4).
- **Prop. D.** Σ_{i≤m}½(vi)² ≈ v²m³/6, giving step (6v(B + log 1/ε))^{1/3}. ✓
- **(GB).** p(1 − p) ≤ ¼ ✓ (with m2).
- **Count:** 2 and 2 ✓. No exception is added; B3, B4 and C2 are widened.

### 7.3 Objections and repairs

**m1. (BD)'s per-takeover displacement is not a bound.**
- "Each takeover moves the read by at most the fresh branch's posterior width, ≤ k^{−½}" is false. The fresh branch's posterior mean is (Kθ^h + Σdata)/(K + nA). Its distance from θ^h is bounded by the data mean's deviation, which has Gaussian tails.
- Conditional on a *false* takeover, which is a selection event, the displacement is at least of order √(2(B(τ) + log 1/ε_N)/a). That grows with age, since B grows like (1 + α)log τ.
- *What survives.* Prop. B's conclusion. Summing the conditional second moments against the takeover probabilities gives Σ_r(ε_N/(1 − ε_N))·π_r/(1 − π_r)·2(B(τ_r) + log 1/ε_N)/a. This converges for s > 0, because π_rB(τ_r) ~ τ^{−α−1}log τ, and diverges at s = 0, consistent with check 5.
- *Repair:* replace (BD)'s second term by this sum. The headline "bounded for life with the pull off" stands.

**m2. (GB)'s spread is taken between the wrong means.** The merge is of F⁺ and N⁺ *after* conditioning, so the spread is ‖θ^{F+} − θ^{N+}‖², not ‖θ^f − θ^h‖². *Repair:* read the post-conditioning means, which the step already holds.

**m3. "Exactly a special case" (§8.1) changes the projection.** The join's (INF♭) is ℛ♯ with the moment collapse replaced by geometric pooling (an e-projection). So it is a corner of ℛ♯ *with a different projection*, not of ℛ♯ as written (which uses Π_𝒬, an m-projection). *Repair:* say so, and keep the e-projection as a row.

**m4. Learned versus set: the boundedness rests on the hyperprior's support.**
- s is identified only after follow-up τ ≳ s^{−1/α} (H1(b)). With the declared low-median hyperprior (s ~ 10⁻⁹ in the worked example), that is never reached in a life.
- So "bounded without the pull" is guaranteed by the structural choice that the hyperprior on s excludes 0, and ϰ's size is set by its median, not learned.
- This is legitimate, but it should be booked as a structural choice with its argument (§14 lists it as a learning hyperparameter).
- *Repair:* list "the support of s excludes 0" as structural and argued, and report ϰ's posterior range beside 𝔴_s.

### 7.4 One operation? / learned versus set
- **Count:** 2 and 2; 8 folded, 14 apart. The rebooking replaces stored site messages within rule 1's store writes ✓.
- **Learned and set:** ψ_j and d_j are learned ✓; n₀ and the hyperprior are learning hyperparameters; m4 concerns the support of s.

---

## 8. CV6: one storage read twice, and the agreement wire

### 8.1 Strongest form
- **One certificate.** One nonnegative comparison matrix of block norms, each in its node's own metric, over every carried statistic and every learner. Its Perron root certifies the whole tick, its Perron vectors give one block-diagonal storage, and the same storage is read again at the world port, for passivity with the loop's sign.
- **The clocks** separate exactly by an M-matrix Schur complement, whose slow first-order limit is CT5's comparison matrix with the fast DC gains in it.
- **Non-normality** goes into the node metrics.
- **Labile gains** enter by an average-dwell-time term set by ℛ's hazard.
- **The wire.** The agreement class 𝒜 identifies, at zero cost and with no new text, which calls the wire already makes are the twin's calls, with membership class 1.

### 8.2 Audit (re-derived)
- **Prop. ONE.**
  - (a) M := D^{½}N̄D^{−½} has left and right Perron vector (ℓr)^{½}, so ‖M‖₂ = λ. ✓
  - (b) ‖(Jz)_v‖_{X_v} ≤ (N̄ζ)_v, and monotonicity of the weighted norm gives V(Jz) ≤ λ²V(z). ✓
  - (c) and (d) ✓.
- **Prop. CLK.** I − N̄ is a nonsingular M-matrix iff ρ(N̄) < 1, iff its fast block and Schur complement are (Berman–Plemmons). ✓ The first-order expansion ✓.
- **(NN).** Path sums of block-norm products bound every block of 𝒜^k. ✓
- **(ADT).** The product of per-tick bounds in one storage ✓.
- **Prop. AG(b).** a_s is 𝓕_{s−}-measurable and the drafts use fresh draws, so the calibrated factor is mean-preserving per arrival ✓. Class 1 under the line's definition ✓.

### 8.3 Objections and repairs

**S1. The certificate's premise ρ(N̄) < 1 cannot hold in the join it certifies.**
- *Unit diagonal entries.* Three kinds of carried node have them.
  - Under ℛ, a block with zero site weight is the identity (R0). Its diagonal entry is exactly 1 and its inflow is zero, so it is a singleton SCC with root 1.
  - Lossless conventions are "held exactly between openings" (§2.8).
  - Her actual body's integrating coordinates have a unit eigenvalue. The actual body block is a carried node whose next value the tick computes, yet it is missing from Table N.
- *Consequence.* By Prop. ONE(d), λ = max over SCCs ≥ 1 on every tick on which any block is not reactivated, which is almost every tick.
  - So "if λ < 1 the whole tick, fast and slow, contracts" never applies.
  - (ADT)'s ρ̄ := ρ(N̄^{held}) < 1 fails for the same reason. C6's ρ̄ = 0.999 is not a value the joined form produces.
  - The slot asked for one certificate over the whole join; as stated, it certifies nothing there.
- *Repair (keeps the core).* State Prop. ONE as **semi-contraction** with a declared neutral subspace: inert blocks, lossless directions and the integrating body coordinates.
  - Nodes with unit diagonal and no inflow are exogenous. Certify contraction of the remaining SCCs, those with inflow, with the neutral nodes as inputs. That gives incremental ISS of the rest with respect to the neutral coordinates (weak and semi-contraction for networks: Jafarpour, Cisneros-Velarde and Bullo, from prior reading).
  - (ADT) then applies per opening, to the block that opens and its SCC.
  - Add the actual body to Table N as a node with its declared split.

**m1. (NN)'s "a, b ≤ 1 (canonical correlations)".** This holds only when the consensus node's metric whitens each block. In Euclidean coordinates a regression coefficient can exceed 1, and βρ(N_𝒜) < 1 is then not automatic. *Repair:* state the node metric as CV3's e-weighted whitening (Z3).

**m2. Prop. TW(b)'s constant.**
- In the comparison of the twin with the never-needy self under true physics, u^♮ is common to both runs, because the twin is need-free per path. So the homogeneous part is the body's stable-part transition, not N♮♮ (the habit loop gain).
- The bound also omits (I_θ − I)w and f misfit.
- Under Z1 the drift is zero, so TW(b)–(c) are moot.
- *Repair:* adopt CV2's (RUN), and drop TW(b)–(c).

**m3. §2.8 repeats CU3's trilemma** ("a strictly bounded spread for lossless conventions needs a restoring force"). This is contradicted by CV5 Props B and T (Z4). *Repair:* restate the lossless row with ℛ♯'s stayer atom.

### 8.4 One operation? / learned versus set
- **Count:** 2 and 2; 8 folded, 14 apart (15 with CU5's clause apart; +1, not +2, if the certificate's condition is counted apart).
- **With S1's repair:** C2 gains the neutral-subspace declaration. No rule is added.
- **Learned and set:** Stein margins and Perron weights are reads ✓. The region is a read hyperparameter ✓. Clause NT ✓.

---

## 9. Picks, joins, unity, the strongest operation

### 9.1 Most original and boldest
- **Most original: CV2.** It turns the round's last defect into a definition (program against model) and proves the trilemma that shows no twin of anything real can be exact, faithful and model-free at once. It then finds the one operation the trilemma leaves: agency inference at a *known* efference, which collapses to an invariant projection (REML's contrasts, the blocking matrix) that removes her voice for every room in the family. Its serious objection narrows one corner; it does not touch the construction.
- **Boldest: CV4.** It defends a quantum-form construal against every classical rival with a proof each, including an exact separation through psd against nonnegative rank and an honest statement that approximation is cheap. It closes the cube on whole counterfactual lives through her body. And it rewrites the first kind of state to admit it, which is the boldness the count now has to price.

### 9.2 Joins and special cases
- **The host (CV1) takes:**
  - CV2's (RUN) and (INV) for the body and the microphone (Z1, Z2);
  - CV3's half-expanded pair column in place of its b^c column. CV1's b^c is CV3's μ^c marginal; CV1's Prop. LG is CV3's Prop. W at γ^{0c} = γ^{c0};
  - CV5's ℛ♯ in place of ℛ. CV1's ℛ is ℛ♯ at s = 0, κ = 0, pre-conditioning merge and filtered booking;
  - CV6's certificate in semi-contraction form, and Clause AG.
- **Special cases.**
  - CV1's (AT′) imputation is (INV) with the whole occupied window removed.
  - CV1's (TW) on learned rows is CV2's (RUN) once K_θ is declared.
  - CV1's (LIT♮′) is CV4's (ACT^M) at r = 1, linearised at p^∅, θ = 0.
  - CV4's vertex twins are CV2's (RUN) on u^{(T)}.
  - CV3's Prop. H with exact block norms is CV6's (NN) in CV3's metric. CV6's (NN) at a whitened common prior with two parties gives CV3's Prop. W's value as an upper bound.
  - CV6's 𝒜 is the zero-cost subset of CV1's E14 and of CV4's W2. CV4's W0 is the current wire without AG.
  - CU2 and CU5 are CV3's SC(a), (b). CT4 is SC(c).
  - The join's (INF♭) is CV5's ℛ♯ with e-projection (m3 there).

### 9.3 Unity: the count with each design in the join

| Design | Write rules | Kinds of state | Exceptions (with the repairs above) |
|---|---|---|---|
| CV1 (host) | 2 | 2 | 8 folded; 14 apart (A1 swaps: drift out, room misfit in) |
| CV2 | 2 | 2 | 8 folded; 14 apart (A1 gains occlusion's body route; 𝒩 read as an E row or C2) |
| CV3 | 2 | 2 | 8 folded; 14 apart (15 with the latent-gate clause apart) |
| CV4 | 2 | **3 as the family is written; 2 only if the round adopts the hybrid family as one kind; 2 in fact at θ ≡ 0** | 8 folded; 15 apart (14 with the Born read in A1) |
| CV5 | 2 | 2 | 8 folded; 14 apart (B3, B4, C2 widened) |
| CV6 | 2 | 2 | 8 folded; 14 apart (C2 gains the neutral subspace) |

No repair here adds a write rule:
- CV1 S1 changes a flag's definition, or swaps in (INV);
- CV1 S2 changes the declaration table;
- CV2 S1 states a corner and a reading of 𝒩;
- CV3 S1 changes one bound;
- CV4 S1 is a statement of the family; CV4 S2 is a booking;
- CV6 S1 restates a proposition.

### 9.4 Strongest operation(s)
- **The join (CV1) with:**
  - CV2's body and senses (program criterion, (RUN), (INV), render-read voice, occlusion stated in the body);
  - CV3's access resolvent with the block-norm bound in its metric;
  - CV5's ℛ♯ with (BD) corrected;
  - CV6's one storage in semi-contraction form, and Clause AG on the current wire;
  - (LIT♮′) with CV4's cube as its general form, and the frames held as a row until the family is decided.

  With these, per-path IS-9 through her body no longer depends on any model being exact. Its one remaining dependence is physical occlusion, stated. Conventions are bounded for life with the pull off. The consensus loop is bounded for every operator in a metric with meaning.
- **CV2's (INV) on its own:** the cleanest new operation of the round. An attention over sources in which one key is annihilated rather than scored, because its prior is a Dirac.
- **CV5's ℛ♯:** the first lifetime law in this line that is learned in her own life and bounds drift without a restoring force.

---

## 10. Checks (/tmp/claude-0/ccv1/; equations only, none models her)

| Id | File | What | Result |
|---|---|---|---|
| K1 | k1.py → k1.out | CV2 (INV), 200-sample window, 12-tap family. ζ^b under two emissions on the same world, with a predictive off by noise of 0.5 and with an exact predictive. P_W at εy against y. The integrated intake gap over windows (y¹, y² random) | 2.87 and 1.44 (against ‖s‖ = 13.6). P_W(10⁻⁶y) − P_W(y) = 1·10⁻¹⁶, while \|W − P_W(y)\| = 0.11. The integrated gap: 0.006, 0.021, −0.115 at 1, 10 and 50 windows |
| K2 | k2.py → k2.out | CV1 Prop. LG: κ = max γ·‖C‖ against ρ(𝒜) = √(γ^{0c}γ^{c0})‖C‖, whitened two-party blocks, random γ | κ/ρ up to 2.19; example ρ = 0.45, κ = 0.90 |
| K3 | k3.py → k3.out | CV3, act copy: δ latent (Σ_δ = Σ^e) under her measure, A_{c0} from P_c's write structure, common prior on z; symmetry in 𝕎 and the resolvent norm | cross-covariances identical, Σ_cc differs; whitened asymmetry 0.020 in the act metric against 9·10⁻⁸ in the write metric; (1 − βρ)‖R‖_𝕎 = 1.0002 against 1.0000 |
| K4 | k4.py → k4.out | CV3 Prop. H: ‖N‖₂ for N built from contraction bounds; vacuity at β = 0.9; a tightened Ñ of whitened block norms in the e-weighted metric, 500 draws with act-copy inflation | min ‖N‖₂ = 1.0009 (never below 1); vacuous in 48.8 %; true (1 − β)‖R‖ median 0.76; the tightened bound holds in every draw, median 0.90 |
| K5 | k5.py → k5.out | CV1 (AT′): her voice through a 12-tap room path, learned 20 % off; the subtracted echo's residual on samples after her occupancy ends | 11 nonzero samples after each offset, max 0.22 |

Hand derivations (no code):
- CV1: (EV′), E′, (NC′), Π_s's commutation.
- CV2: Woodbury and the REML term, P2.
- CV3: Prop. W's adjointness and equality, Prop. N(c), CS(c), the Fisher row.
- CV4: (BORN), K(a)–(b), Inn(a), Id(a), Sep(b)'s slack, (ACT^M) against Owen.
- CV5: E♯, (HS), A♯, Prop. B's Ville and Σπ/(1 − π), Prop. R, Prop. D, and m1's conditional displacement.
- CV6: Prop. ONE(a)–(b), CLK, (NN), ADT, AG(b).

---

## 11. Proposed slots for round CW (a deepening round; up to 6)

| Slot | Deepens | Content |
|---|---|---|
| **CW1** | CV1 + CV2–CV6 | **The join written once with round CV's parts.** CV2's program criterion and (INV) for body and microphone (CV1 S1, S2). CV3's access resolvent in the e-weighted block-norm bound. CV5's ℛ♯ with (BD) corrected, in place of ℛ; the trilemma restated. CV6's certificate in semi-contraction form, and Clause AG. CV4's cube as the literal route's general form, frames held. The count clause by clause, folded and apart. Nothing new added |
| **CW2** | CV2 + CV1 | **Occlusion through her body.** The one remaining way her past emission reaches her continuation: the twin's intake from a shared sensor. Its per-window bound. Whether 𝒩 is read (CV2 P7 against ω_𝒩 = ∅). Intake on occluded windows from p⁰'s predictive alone. The rank threshold at quiet emissions. The tail. Stated beside IS-9's reading, undecided |
| **CW3** | CV3 + CV6 | **Beliefs about beliefs, bounded where her act reads them.** The act copy's mismatch κ_c(τ_δ) as a read. The tightened block-norm bound reducing to Prop. W. The symmetric expansion (his type with his estimate of hers). Three or more parties with a non-reversible Γ. What one partner identifies (P_c, ψ, Γ, β) as information bounds at K10's scale |
| **CW4** | CV4 | **Construal in a frame, priced.** The hybrid family's class stated: what it contains beyond CG, and what the count becomes under each convention. Prop. Inn at matched predictable displacement. Δw booked under the drift cap. (KB) with ω. Whether θ can be earned in her life (Prop. Id) against population pretraining |
| **CW5** | CV5 + CV6 | **What lasts across the whole join.** ℛ♯ on the pair column's carried statistics and the slowest features (one clock), with whose forgetting each is (hers or his). (BD) as a sum. The support of s argued as structural. ADT with the mover–stayer hazard. Neutral on the pull, `mourn.drains`, `own.time` and `ache.ages` |
| **CW6** | CV6 | **One certificate in semi-contraction form.** The neutral subspace declared (inert blocks, lossless directions, integrating body). Incremental ISS of the rest. Her actual body as a node. The port with the same storage. Per-opening (ADT). Clause NT kept |

If one slot must wait, CW4 can. CW1 should not: four of this round's seven serious objections (CV1 S1, S2; CV2 S1; CV6 S1) are settled only in the host.

---

## 12. Sources

- **Read this session (repository):** the files listed at the top.
- **Not fetched this session; from prior reading, cited for re-derivations:**
  - Lauritzen and Wermuth 1989, "Graphical models for associations between variables, some of which are qualitative and some quantitative", *Ann. Statist.* 17 (conditional-Gaussian distributions: no discrete child of a continuous parent).
  - Patterson and Thompson 1971 (REML); Griffiths and Jim 1982 (the blocking matrix); Ng, Harada and Russell 1999 (shaping).
  - Berman and Plemmons, *Nonnegative Matrices in the Mathematical Sciences*, 1994 (M-matrices, Schur complements).
  - Trefethen and Embree 2005 (non-normal resolvents).
  - Ville 1939 (maximal inequality); Maller and Zhou 1996 (cure models, sufficient follow-up).
  - Gouveia, Parrilo and Thomas 2013; Yannakakis 1991 (lifts and slack operators).
  - Hespanha and Morse 1999 (average dwell time).
  - Jafarpour, Cisneros-Velarde and Bullo (weak and semi-contraction for network systems; cited as the form of CV6 S1's repair).
  - Owen 1972 (multilinear extensions).

No dataset or code was downloaded. No experiment was run.
