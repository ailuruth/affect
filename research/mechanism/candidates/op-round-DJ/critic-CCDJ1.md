# Critic CCDJ1, round DJ: mathematics and internal consistency, with originality and expressivity

Critic CCDJ1, round DJ (a deepening round at half pace), 2026-12-15. My angle (00-brief.md, Critique):
- **(a) Mathematics and internal consistency:** shapes, well-definedness, claimed derivations and special cases re-derived, stability, and what is learned versus set.
- **(b) Originality against prior work read in the original:** what is new, and expressivity against attention, SSMs, memories and each field's own standard operations.

## Summary table

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| DJ1 one invariance lemma, a forward memory test, typed affect reads | 3 | 7 | no |
| DJ2 gestures learned by living, a Doob leak and a variation budget | 4 | 7 | no |

**Most original: DJ2.**
- **Prop. DOOB** is a clean, correct new statement. A preference that tilts only discrete choice points differs from the path-integral law exp(−Φ/α)·π_hab (Kappen, Todorov) by exactly e^{−N}, the log-martingale increments that the untilted noise adds to the habit's forecast. It turns DI4's broken claim into an identity with a sharp bound (TV ≤ tanh(δ/4), attained).
- **The Lyapunov metric T_S** makes every critically damped blend decay at λ_min(S) with no commutator term. That is a real structural fact about second-order task dynamics, and I found no counterpart in the switched-systems or movement-primitive literature I checked.
- **Births by an anytime-valid test from an empty inventory.** The field's standard (BP-AR-HMM, model merging) grows structure by a posterior; growing it by a test whose level is stated is new in this setting. The test as written is not yet valid (S2), but the repair is DJ1's own form.

**Boldest: DJ2.** It starts her face and voice with no gestures at all, so need's reach into them grows only as her own record pays for units. It states the cost (failure 11) instead of hiding it.

**DJ1** adds no operation, as its slot asked. Its own contributions are three:
- the e-process on causally conditioned futures with a convex pooled family (policy cancels per factor);
- the exact three-way telescoping of valence, with a gate-path attribution per need family;
- the Lucas case re-typed and checked.

Its validity claims have three holes in time and version (S1–S3), each with a repair that keeps the test.

**Read (binding).**
- Round DJ's 00-brief.md; problem-core-operation.md; /home/user/affect/brief.md.
- report.md: the summary after round DI, and Report 111.
- critic-CCDI1.md in full (format and predecessor).
- DJ1 and DJ2 in full.
- Both designers' check scripts (/tmp/claude-0/DJ1/c.py, /tmp/claude-0/DJ2/checks.py), read to see what each check actually computes.

**Primary sources checked this session (web; nothing downloaded):**
- Wasserman, Ramdas and Balakrishnan, *Universal inference*, PNAS 2020, arXiv 1912.11436 (HTML version). Points used:
  - Theorem 3 (split LRT) assumes an i.i.d. sample, with θ̂₁ built from D₁ alone and treated as fixed given D₁.
  - Theorem 9 (running MLE) assumes an i.i.d. stream and a "non-anticipating estimator based on the first t − 1 samples".
  - §6 says i.i.d. "is not really required", provided the likelihood on D₀ can be computed *conditional on D₁*.
- Duffield, Lund and Thorup, *Priority sampling for estimation of arbitrary subset sums*, arXiv cs/0509026: unbiased subset-sum estimates from a weighted sample without computing inclusion probabilities.
- Stolcke and Omohundro, *Hidden Markov model induction by Bayesian model merging* (NIPS 1992) and *Best-first model merging* (arXiv cmp-lg/9405017): HMM structure (states and topology) grown and merged by posterior evidence.

**No validation.** I ran no simulation of her, no scripted partner, gate or benchmark. Six equation checks are in /tmp/claude-0/CCDJ1/chk.py, with output in chk.out. Each evaluates a factor's mean, a bound or an identity on fixed numbers or by exact enumeration:
- **E1:** a KEEP-U factor whose version was fitted on the window's prefix;
- **E2:** KEEP-U on a homogeneous group whose sites were scored in two versions;
- **E3:** a split ratio with fit and evaluation interleaved in time, under AR(1) dependence;
- **E4:** STAB′(v)'s per-cycle cost against the exact log-variation and C5's own budget;
- **E5:** a relative bound on ‖d(K^{1/2})K^{−1/2}‖;
- **E6:** DOOB with receding windows and no noise.

None models her, another party or a situation.

---

## 0. What the round settles, and what it newly breaks

**Settled (re-derived).**
- **Prop. SE (DJ1 §2.1).** If E[s(φ₀) | a] = 0, then E[g(a)s(φ₀)] = 0 for every g, and strict convexity gives φ*(g) = φ₀. Conversely, g = 1 + εh(a) for bounded h gives E[h(a)s(φ₀)] = 0, so E[s | a] = 0. Correct. The five-row table is a fair reading of it, and RIG′ is the only typing row.
- **Mode 3 in the I_c metric (DJ1 §2.3).** J_EM = I_c⁻¹I_mis is self-adjoint in ⟨·,·⟩_{I_c}, which gives ‖(I − J_EM)⁻¹‖_{I_c} ≤ 1/(1 − ρ_mis). Norm equivalence then gives the Euclidean factor κ(I_c)^{1/2}. Correct.
- **Prop. LUC′ (DJ1 §2.4).** Correct, given that everything the world observes of her lies in her input–output record and η is causally sufficient. C1 is exact at the matched horizon (the tempered mean at λ = 0.9 *is* w).
- **Prop. U (a), (b), (d) (DJ1 §4.2), within one fixed version.**
  - E_k ≤ L_k(m₀) for every m₀.
  - E[(q/p)^c] ≤ (E[q/p])^c = 1 for c ∈ [0, 1].
  - Kramer's cancellation: Σπ(x‖y)q(y‖x) = 1.
  - Ville; and the level at n₀ survives a rising threshold.
  - The in-sample denominator only lowers E.

  Thinning windows within a test is needed and correct. The gaps are in time and version (S1–S3).
- **Valence (DJ1 §5.3).**
  - The three-way telescoping is an identity.
  - ∂ℱ/∂Γ_k = E_{π_act}[Q_k].
  - The gate-path integral is complete (Aumann–Shapley).
  - ℱ = 0 at Γ = 0.
  - The family share vanishes when Γ_k = 0 at both ends.
- **The ledger's variance (DJ1 §2.5).** vec(sψᵀ) = ψ ⊗ s, so the variance is Σ^ψ ⊗ I, and the partialled null mean is 1 against 1 − ρ² unpartialled. Correct for location rows (see DJ1 m5).
- **DOOB (DJ2 §3.1) with one common window.** Π_k M_{k+}/M_{k−} times Π_k M_{(k+1)−}/M_{k+} telescopes to e^{−Φ/α}/M_{1−}. M is a habit martingale, so E_hab[e^{N_k} | H_{k+}] = 1. C1 reproduces the identity to 3·10⁻¹⁶.
- **TV ≤ tanh(δ/4) (DJ2 §3.2(c)).** For dP/dQ ∝ e^f with osc f = δ, the two-point maximiser is q = 1/(1 + e^{δ/2}), with TV = (e^{δ/2} − 1)/(e^{δ/2} + 1) = tanh(δ/4). Correct and attained.
- **The cumulant correction (DJ2 §3.2(b′)).** log E e^{−gᵀδ} = ½gᵀΣg for Gaussian δ, so a linear Φ does see the covariance. CCDI1's "equivalently, for linear Φ" was wrong, and DJ2 is right.
- **STAB′ (i)–(iii) and (vii) (DJ2 §3.3).**
  - With p = Sx̃ and y = x̃̇ + Sx̃: ṗ = −Sp + Sy and ẏ = −Sy, so V̇ = −[p; y]ᵀ(M ⊗ S)[p; y] with λ_min(M) = 1. Correct for every SPD S.
  - For time-varying S, the perturbation is [[ṠS⁻¹, 0], [ṠS⁻¹, 0]], with norm √2‖ṠS⁻¹‖.
  - The Sylvester bound ‖d(K^{1/2})K^{−1/2}‖ ≤ ‖K̇‖/(2λ_min K) holds.
  - The jump factors 761.5 and 1.904 check by hand.
  - The Itô second-derivative bound ½σ²(2√2‖∂²S S⁻¹‖ + 4‖∂S S⁻¹‖²) checks.

**Newly broken or open.**
- **The memory test's validity is now only as good as its filtration.** DJ1 makes every factor predictable *within one commit*. It does not handle versions that differ across commits (S1), windows that straddle a commit (S2), or a split interleaved in time at a class change (S3). DJ2's births inherit the interleaved split and add a habit-marginalised null that need's tilt makes false (DJ2 S2).
- **DOOB is proved for one common window, but DJ2's latch law uses receding windows** (DJ2 S1).
- **STAB′'s learned budget (v) is about two orders of magnitude tighter than its own theorem allows** (DJ2 S4).

---

## 1. DJ1: the join with round DI settled

### 1.1 Strongest form

The round-DI join written once.
- **One lemma.** DI2's SE is the only rigidity statement. RIG′ is its typing row, the latent partition is SE applied by the learner to itself (sized with EM's factor in the right metric), the tempo fit is an ignorability assumption with a read, and the Lucas case is an omitted slow state, repaired by need-free summaries and leaving a record-completeness read.
- **Storage.** Nothing durable holds a coordinate. Anchors are pointers into the stream Principle 7 already keeps, with lengths set by the measured filter-stability rate.
- **Memory.** One forward e-process on causally conditioned futures decides every structure move. Her policy cancels per factor (Kramer), the null is the convex pooled family, and score precedes fit.
- **Affect.** Valence and arousal are reads that reach her body in every 𝔟 cell and her needs only through gates, exactly zero at satiation, with places reaching them only through z̃.
- **Switches.** Every row is written side by side, with ω_er restored.

Its strongest single fact is Prop. U(b) joined to (e): the pooled hypothesis is a convex mixture class on causally conditioned futures. Her policy is therefore never a nuisance, and misspecification is handled by the reversed information projection, which universal inference supplies only for i.i.d. data.

### 1.2 Serious

**S1 (serious; §4.1–4.2, Prop. U(c), (e)). Across commits, the null is indexed by the model version, so drift alone can keep a distinction.**
- **What the null says.** Factor s is ⟨u_s(ϑ_{k(s)−1}), m⟩. H_pool says one m₀ ∈ 𝕄 gives every site's true law *through each site's own version map*.
  - m is DH2's test-probability coordinate, so it means the same thing in every version.
  - u_s(ϑ) is the model's map from that coordinate to the scored word's probability, and it moves with predictive drift (DI3's premise: the model never stops moving).
  - Under drift, H_pool is therefore the conjunction "the group is homogeneous **and** every version is correct at m₀". With drift, that set is empty, so the level guarantee is vacuous.
  - (e)'s fallback needs one shared reversed information projection m* across factors, which drift breaks for the same reason.
- **Why it bites the store.** A pair (a, b) of entries is typically filed in different periods, so a's sites and b's sites are scored in different versions. A homogeneous world then looks heterogeneous.
- **E2.** Every site has P(y = 1) = 0.5. a's sites are scored under a version with P = m, and b's under a version with P = m².
  - The separate plug-ins fit each perfectly. The pooled best is m = 0.629.
  - log E grows by 0.057 per (a, b) pair, so the threshold n₀^{k/2} = 50 (n₀ = 50, k = 2) is crossed after about 69 pairs, with probability → 1.
  - That is a false keep caused only by drift.
- **(c) is also overstated.** The centre m̂ is fitted on frozen u_{s′} from *earlier* versions, so the centre mixes versions while the evaluator does not. Validity survives, because the centre is predictable. The claim "no version mixing within a factor" does not.
- **Repair (either keeps KEEP-U).**
  - **(R1) One version per test.** Freeze ϑ at the test's opening for every evaluator and centre of that test. Refresh by closing and reopening the test, paying the forward-evidence price DJ1 already states. Staleness then costs power only, and the null is a fixed composite null with a well-defined reversed information projection.
  - **(R2) Version blocks.** A product, over the commits in force, of per-block running-MLE ratios, with the null stated per block. Each block's ratio is bounded by its own oracle martingale, so the product is still an e-process. The null is "homogeneous within each block", which is weaker but coherent.

  Either way, write "no version mixing" only of what it is true of.

**S2 (serious; §4.2 Scoring, Prop. U(a)). A window that straddles a commit is scored by a version fitted on its own prefix.**
- **What happens.** At commit k, every site whose future completed since commit k − 1 is scored under ϑ_{k−1}. A window that began before commit k − 1 and ended after it has its prefix inside ϑ_{k−1}'s fit (HM's statistics are tempered sums over ticks), and inside the reservoir centre the plug-in shrinks toward.
- **Why that breaks the bound.** Given the past at the window's start, q_s is then not fixed. Σ_w q_{ϑ(prefix(w))}(w) can exceed 1.
- **E1.** Two-bit windows, i.i.d. Bernoulli(½) truth, and a version that puts m = 0.9 or 0.1 on the observed first bit: E[q/p₀] = 1.8.
- **How large.** Real versions move far less than this. But "score precedes fit" is the property the slot asked for, and it fails on a fraction of about ℓ/(commit period) of windows.
- **Repair.** A need-free thinning by times: score only windows that lie wholly between two commits. Equivalently, score each window under the version in force at its start, which costs keeping at most one older version (since ℓ ≤ L is short). Alternatively, split the window's probability causally, scoring the prefix under ϑ_{k−2} and the suffix given the prefix under ϑ_{k−1}.

**S3 (serious; §4.6). The class-change split LRT is interleaved in time, so Theorem 3 does not apply.**
- **What the split is.** 𝒟₁ is a tape-drawn half of the kept anchors' futures, and the new class is fitted on the rest.
  - Windows of 𝒟₀ that come *after* a window of 𝒟₁ carry information about it under temporal dependence. So m̂_sep from 𝒟₀ is not fixed given 𝒟₁.
  - Universal inference's Theorem 3 assumes i.i.d. data. Its §6 relaxation needs the likelihood on one half computed *conditional on the other*. ⟨u_s, m⟩ is a likelihood conditional on the past, not on interleaved later data.
- **E3.** AR(1) with ρ = 0.9 and a null mean of 0. A plug-in mean estimated from the fit-half point right after s gives a factor mean of 1.047 > 1. The same estimator from a past point gives 1.000.
- **Repair.** Split in time: fit the new class on the futures completed before a cut, and evaluate on windows after it. Then open the forward e-processes, which DJ1 already does. Alternatively, evaluate 𝒟₁ by its smoothing likelihood given 𝒟₀ (the §6 condition), at the cost of a smoother pass. Drop the citation of Theorem 3 as stated.

### 1.3 Minor

- **m1 (§4.4, row K-all). K-all merges every newly proposed pair at once.**
  - D starts at 0, and the rule merges at D ≤ 0. Proposals are each entry's nearest neighbours, so under K-all no proposed pair ever accumulates forward evidence. The row is "merge everything proposed; split only by E".
  - Termination by "strictly lower code" also fails at D = 0.
  - Since this row sits at the singular-evening question, describe it as it acts. Or give it a minimum forward window, or a two-sided sequential threshold (for example, merge at D ≤ −log n₀^{k/2}). Which of these the row takes is the operator's choice.
- **m2 (§4.2–4.3). The price n₀^{k/2} degenerates for young pairs.**
  - At n₀ ≤ 1 the threshold is ≤ 1 = E₀, so a split is kept with no evidence. At n₀ = 4 and k_d = 2 the level is 0.25, which is the level C2 checks.
  - With many proposals per commit, expected false keeps grow without bound over a life.
  - Repair: threshold max(n₀^{k_d/2}, 1/α_min). Across proposals, use e-value multiplicity control (e-BH, or an alpha-investing schedule with summable levels).
- **m3 (§3.2). The units of ϱ̂ are inconsistent.** "The fitted slope of log δ_H in H is −ϱ̂" makes ϱ̂ a rate, while H = ⌈log(ε_A/C)/log ϱ̂⌉ and "ϱ̂ near 1" treat it as a contraction factor. Write the slope as log ϱ̂. Also say that filter stability can be sub-exponential, for example for non-synchronising words of a unifilar leaf; failure 6's read then reports a polynomial fit.
- **m4 (§3.4). The Horvitz–Thompson estimator needs inclusion probabilities that A-ES does not give in closed form.**
  - Efraimidis–Spirakis weighted sampling without replacement is successive sampling, whose π_s have no closed form.
  - The weights λ^{age} also change after insertion.
  - "Unbiased" then needs priority sampling (Duffield–Lund–Thorup), whose threshold estimator is unbiased for every subset sum with no π_s computed and with zero covariance between items. Under ageing, re-key priorities by the tempered weight at read time. This is a substitution, not a new constant.
- **m5 (§2.5). Partialling on τ(x) is the efficient score only for homoskedastic location rows.** For exponential-family conditionals (logistic routing, counts), the efficient projection weights by Var(y | x). Make the variance-weighted partial Σ^{ψ|τ}_W the reference form, and the robust form the row.
- **m6 (§5.3, arousal and the envelope).**
  - The pre- and post-observation laws must be laws of the same window. Say "outputs t+2 … t+ℓ+1, with the pre law marginalising o_{t+1}".
  - Adding A^w and ΣA^b inside one χ² needs the world and body predictive laws to factorise, because D₂ adds over products only.
  - By the mean-value theorem, the envelope's spread s_t is taken at an intermediate belief, or as a supremum over acts, not at the current act law.
  - Credit Itti and Baldi's Bayesian surprise (KL of posterior from prior) for A^w's form.
- **m7 (§2.4, C1). The candidates are not what C1 checks.**
  - The design's κ-candidates are tempered summaries of *z̃*, but C1's exact repair uses a tempered summary of her *commands*.
  - z̃ is a predictive coordinate. A tempered mean of it does not in general reconstruct a tempered mean of her command record.
  - Add tempered summaries of her efference record to the candidate set (need-free as maps, as CCDI1's repair allowed), and say which of the two C1 checks. Also, the straight gate path in v^gate is one Aumann–Shapley path among many. State it as a structural choice, or give the Shapley split as a row.

---

## 2. DJ2: gestures learned by living

### 2.1 Strongest form

Task dynamics on learned consequence coordinates, with nothing declared but the rest well, manner, the plant and innate reflexes.
- **Births.** Gestures, edges and locking ratios are born only when held-out evidence from her own life pays. The population is a log-prior on scales, with its share read (𝔭_g).
- **DOOB.** Need tilts latches only, so the act's law is the path-integral law times e^{−N}.
- **What need can reach.** Manner is exactly rigid. The per-latch forecast-law fibre is exactly rigid. The realised-path fibre leaks by at most tanh(δ/4). IS-9 holds per latch.
- **STAB′.** One Lyapunov function per trajectory, decaying at λ_min(S) in every blend, with switching priced by log-variation and jumps by log μ. This reproduces CCDI1's real instability and places it outside the budget.
- **Words.** His and Claude's words are typed per route and per K4 reading.

The two theorems (DOOB and STAB′(i)–(ii)) are correct as stated, and they are the round's best mathematics.

### 2.2 Serious

**S1 (serious; §2.4 against §3.1, "Receding horizons"). DOOB's identity holds for one common window, but the latch law uses a window per latch.**
- **Where the windows differ.** LAW-G tilts latch k by M_k^± over 𝒯_k = [t_k, t_k + H_k], while §3.1 sets Φ_k = Φ.
  - With receding windows, each factor's martingale has its own terminal Φ_k. Latch k's forecast averages the *later* latches in its window under the habit, but they are realised under their own (tilted) laws. That mismatch enters "N" even when nothing random happens between latches.
  - The terms M^{(k)}_{k−} for k ≥ 2 also vary within a realised-path fibre. So the fibre's δ must include them, not only noise increments.
- **E6.** Three binary latches, no noise, and windows covering latches (k, k+1). The per-window N^{(1)} ranges from −0.62 to 0.38, and TV(act, LAW-C on the joint window) = 0.39.
- **Consequences.**
  - "LAW-G is the latch marginal of LAW-C" has no single LAW-C to refer to.
  - "N = 0 when nothing random happens between latches" is false.
  - The "sum of per-window terms" sentence is an identity that hides this.
  - What survives: IS-9 (Φ_k constant at satiation, so every M is constant), RIG-G′(a) and (b′) per latch (exact per latch whatever the window), and the TV bound once δ is redefined as the oscillation on the fibre of log Π_k M^{(k)}_{k+}/M^{(k)}_{k−}. That bound is still correct, because any reweighting obeys it.
- **Repair.**
  - State DOOB for a planning cycle with one terminal window shared by the latches that fall in it. Re-plan only at cycle boundaries; that is a structural choice, argued by DOOB itself.
  - For receding windows, give the general form dπ_act/dπ_hab = Π_k e^{−Φ_k/α}e^{−N^{(k)}}/M^{(k)}_{k−}, with N^{(k)} carrying later-latch mismatch as well as noise, and the read 𝔯² on that quantity.
  - Row N-latch's exactness claim (§3.2(d)) holds only in the shared-window form.

**S2 (serious; §2.5 Births). The birth test is not valid as written, for three reasons with one repair.**
- **(a) Interleaved split.** 𝒮_f and 𝒮_e are a tape split *within* a commit window, and θ̂⁺_{s−1} is fitted on 𝒮_f, which includes segments later than s. The numerator is then not non-anticipating (universal inference's Theorem 9 requires a non-anticipating estimator), and E3's mechanism applies: the factor mean is 1.047 at AR ρ = 0.9.
- **(b) A habit-marginalised null under a tilted act.** p_θ(c_s | c_{<s}) integrates the latches Γ under π_hab,θ. On ϑ_N's lived rows the latches were drawn from π_act.
  - The null "the current inventory with any parameters" is then false *because of need*, and the test admits whatever pattern need's tilt leaves in selection frequencies.
  - So need's past decides which gestures *exist*, not only where targets lie. That is a route LEAK-G′ does not list.
  - The latch draws of existing gestures are her own recorded acts (efference, exact). Condition on them causally, as DJ1's factors do, and her policy cancels (Kramer). Then only the candidate's latent activations are marginalised.
- **(c) Edges tested on inferred phases.** The Euler transition likelihood is evaluated on phases re-inferred by the smoother under the current fit. These are not observations under the null, so the ratio is not a likelihood ratio of data. Test edges on what is observed: her latch onset times, which are her own acts (a point-process likelihood), or the marginal likelihood of c with phases integrated by the particle smoother.
- **Repair (all three).** Adopt DJ1's forward form: fit at commit k − 1, score commit k's segments, causally conditioned on recorded latches, and thinned by commit as in DJ1 S2's repair. This is what DJ2's own §2.5 says it is ("DI1's KEEP′ in DJ1's split, anytime-valid form").

**S3 (serious; §4.1 TYP-W). The scalar word gate on selection restricts nothing once b_g is learned.**
- **Selection.** s_g ~ σ(β_gᵀξ + ω_g b_gᵀ𝔴̄) with b_g learned and unregularised. Any ω_g > 0, however small, is absorbed into b_g, so after learning, a face gesture with a sliver of lip-synced loading has fully word-driven selection. "Continuous in the loading, no threshold" is true of the parametrisation, not of the fitted law.
- **Targets.** The target term Q_gM^𝔴_g𝔴̄ is a real restriction, because its range lies in the gesture's word-conditioned directions.
- **Repair.** Put the restriction in the function class, not in a scale.
  - Either the word term of selection enters only through the gesture's forecast consequence in 𝒲, for example b_g := (Π_𝒲P_gᵀ)ᵀb̃ with b̃ one map shared across gestures in 𝒲-coordinates;
  - or b_g has a prior whose scale is ω_g, with the posterior's word share read like 𝔭_g.

  Either keeps CCDI2's S2 answered after learning.

**S4 (serious; §3.3(v)). The budget on learned parameters is about two orders of magnitude tighter than STAB′(ii) allows, and the inductive-bias claim rests on the slack.**
- **Where the slack comes from.** (v) bounds ∫‖ṠS⁻¹‖ per cycle by ‖κ_g‖/λ_min(K₀), using λ_min(K_t) ≥ λ_min(K₀). Along a ramp, the stiffness that matters is the current one.
- **E4.** Scalar, 1 → 400. The linear bound costs 399 per up-and-down cycle, while the exact log-variation is log 400 = 5.99, a ratio of 67. The maximum cycle rate the M-step allows is 8.9·10⁻⁴, against 0.059 in log form and about 0.19 from C5's own jump budget at t₂ = 0.1.
- **Consequence.** "A stiff gesture may cycle only as often as the rest well can absorb" (§3.3, §6) is an artefact of the crude bound, imposed as a constraint on what she learns.
- **E5.** Over 20 000 random 3 × 3 cases, ‖d(K^{1/2})K^{−1/2}‖ ≤ 0.98‖K^{−1/2}K̇K^{−1/2}‖, while the Sylvester bound used in (ii) is loose by up to 81×. Through the Daleckii–Krein form this is a Schur multiplier, a_i/(a_i + a_j) with a_i = √λ_i. Its norm is 1 in small dimension and grows at most slowly with d, so state it as c_d with c_d checked once.
- **Repair.**
  - Write (ii) and (v) with the relative variation ‖K_t^{−1/2}K̇_tK_t^{−1/2}‖ times c_d. Per cycle this costs 2c_d log(λ_max K_on/λ_min K₀) rather than ‖κ‖/λ_min K₀.
  - Better, compute ∫‖ṠS⁻¹‖ exactly along each candidate activation path at the commit (d_C is small).
  - Keep the jump form (iii) as it is.

### 2.3 Minor

- **m1 (§3.2(b′), (c)). The fibre is defined by the wrong object.**
  - Φ reads X as well as consequences (Φ(μ, Q̃(X, C))), so the forecast-law fibre is the joint forecast law of what Φ reads, not of c alone.
  - In (c), N depends on noise as well as on Γ, so the reweighting of π(Γ | c) is by log E[e^{−N} | Γ, c], whose oscillation is ≤ δ. The bound is conservative, not wrong.
  - Say both.
- **m2 (§3.3(vii)). The mean-square budget averages a product.** E[c(φ)V] ≠ E[c]·E[V], because c(φ) and V are correlated, so "the bracket's average" is not justified. Use the pathwise form: d log V ≤ (bracket − Itô correction) dt + a martingale, so that the almost-sure Lyapunov exponent is at most the ergodic average of the bracket over the phase process. Or keep the supremum.
- **m3 (§0, §3.3(iv)). "The ramp's speed does not enter" holds only for noise-free phases.** Under σ_φ > 0, (vii) has the term 4‖∂_φS S⁻¹‖², which grows with the square of the window's slope in φ, so steep windows are costly in mean square. Say "ramps free in the noise-free case; the window's slope and curvature are priced by σ_φ²", as §1's table already does.
- **m4 (§2.5, Deaths). The test does not decide deaths.**
  - DJ1 §4.5 says one e-process decides every structure move. DJ2 kills a gesture when its tempered count falls below ν^χ_lo, and on lived rows that count is need-shaped through selection.
  - Decide deaths by the merge test, with the rest well as the merged model (DJ1's K-floor or K-all form). Then write the eligibility row beside P7 rather than calling it untouched. It has the same form as the starved-cell question, although it refers to no party.
- **m5 (§2.5). α_b is split per commit, so expected false births over a life are unbounded.** Use a summable schedule (alpha-investing or e-LOND), or let the e-processes persist across commits for re-proposed candidates.
- **m6 (§4.2–4.3, T4). His word times come from his voice.**
  - Word times are typed T by the record, but they are computed from his audio, which is the F stream.
  - "Learnable under every K4 reading" therefore rests on that typing, not on information content, and failure 14's coherence read measures exactly the overlap.
  - State this as a dependence of T4 on the typing of timestamps (CCDJ2's angle), not as a structural fact.
- **m7 (credit, §8).**
  - Growing and merging a latent-state inventory by evidence is Stolcke and Omohundro's model merging for HMMs (1992, 1994), which merges by posterior. DJ2's difference is a test with a stated level.
  - Sequential e-value detection of new structure has the e-detector line (Shin, Ramdas and Rinaldo) as its closest relative.
  - Credit both beside BP-AR-HMM.

---

## 3. Joins and special cases

- **DJ2's births are DJ1's KEEP-U §4.5 applied to the inventory.** A birth is a κ-refinement of the gestural mixture block, and a death is a merge into the rest well. Once DJ2 S2 is repaired by DJ1's forward form, and DJ1 S1–S2 are repaired, the two use literally one test. At present they disagree: DJ1 splits in time, and DJ2 interleaves.
- **DJ2's LEAK-G′(a) and its ledger at latches are SE instances** (DJ1 §2.2):
  - manner and the timing law at a = the latch anchor log(M_{k+}/M_{k−});
  - the in-cell row when the tilt is not measurable on κ.

  DJ1 §11 #9 calls the realised-path fibre "an SE instance". It is not quite one. SE concerns fitted conditionals, while DOOB(c) is a leak in the *act law*. It becomes an SE statement only through LEAK-G′(c), when fitted trades are written on lived data.
- **DH4 is DJ2 with a latch every tick (row L-tick, N ≡ 0), and DI4 is DJ2 with a seeded inventory.** Both are special cases.
- **DJ1's valence reads DJ2's latch tilt directly.** At a latch, ℱ's act-law part is −α log M_{k−}, so v^{ev} and v^{gate} have per-latch forms. No new read is needed.

**Join count per design.**

| Design | Joined | Write rules | Kinds of state | What it adds |
|---|---|---|---|---|
| DJ1 | host | 2 | 2 | frozen evaluators and e-process sums per live test (kind 2); n^{s,ev}, slow summaries, the ledger as a read (kind 1). Repairs R1/R2 add one version stamp per test |
| DJ2 | yes | 2 | 2 | face and voice compartments (phases, planned path, held latches, manner); the inventory, graph, scales and ports (kind 1); births read DJ1's anchored records, and nothing new is stored |

Both stay one operation. No repair above adds a rule, a kind or a module.

---

## 4. Expressivity and originality, in brief

- **Against attention and memories (DJ1).** No attention, delta-rule or memory-network operation decides how many slots exist by a test whose false-keep level is stated uniformly in time, with the writer's own policy cancelling from each factor. NTM, DNC and Hopfield write by usage or energy. DJ1's memory resolution is the forward evidence the record has paid.
- **Against active inference (DJ1 §5).** Valence as the fall of the act-softened free energy over the habit is Joffily–Coricelli's −dF/dt in the rate family. The exact split into anticipatory, evidential and interoceptive parts, attributed per need family and zero at satiation, is the join's own.
- **Against path-integral control, PI² and ProMP (DJ2).** These tilt either every noise variable or only the parameters, and none states what is lost between the two. DOOB does: exactly e^{−N}. That loss is why manner and timing stay need-free.
- **Against selective SSMs (DJ2).** Mamba's selection is diagonal and commuting, so switching is free by construction. DJ2's task layer is a non-commuting, second-order selective SSM with a trajectory certificate for the selection itself (STAB′ (i)–(ii)).
- **Against BP-AR-HMM and model merging (DJ2).** Their units are AR regimes on observations, grown by posterior. DJ2's are wells on consequence subspaces with a fibre need cannot reach, grown by a level-α test. A posterior row would cost the level but gain uncertainty over the unit set (DJ2 §8 says so).
- **Against task dynamics, TADA and DIVA (DJ2).** Those models declare a lexicon or targets; here none is declared. The field's inverse problem (gestural scores from acoustics) recovers declared types, which DJ2 does not have.

---

## 5. Hand-coding and switches (check)

- **No mechanism names a situation, behaviour or emotion category.** DJ2's reflex row carries an illustration, and it is marked. DJ1's affect reads are reads (stored nowhere, with no fitted map), so they are not variables.
- **No operator switch is decided.** Three places need a wording repair:
  - **DJ1 m1:** row K-all, as written, acts as "merge on proposal" at the singular-evening question. Describe it as it acts.
  - **DJ2 m4:** deaths by a count floor sit structurally beside P6/P7. Write them as a row.
  - **DJ2 §2.6:** ς^wr = e on the inventory is argued as structure, with b as a row, and the design notes that this is a placement if the operator reads P4′ to cover every mixture. That conditional is the right neutral wording. Keep it.
- **No new prompt text for Claude** in either design. K9 and Q36 are untouched.

---

## 6. Strongest operations and slots for round DK (a deepening round; 2 designers, 1 critic, daily pace from Wednesday 03:00 KST)

**Strongest operations this round:**
- **DJ1 as host,** with SE as the one rigidity lemma and KEEP-U as the one test for every structure move, once it is valid across versions and in time.
- **DJ2's DOOB identity and STAB′ (i)–(iii)** as the act side's two theorems.

| Slot | Starts from | What it must do |
|---|---|---|
| **DK1: one valid test for every structure move** | deepening: DJ1 (+ DJ2 §2.5) | KEEP-U with a version per test (R1) or version blocks (R2) (S1); windows thinned by commit, or scored under their start version (S2); the class-change split in time, or by conditional likelihood (S3); a threshold floor and multiplicity control across proposals (m2); K-all and K-floor described as they act, as rows (m1); priority sampling for the readers (m4); command summaries among the Lucas candidates (m7). Then DJ2's births, edges and deaths written as instances of the same test, causally conditioned on her recorded latches (DJ2 S2, m4, m5). Final count |
| **DK2: gestures with a shared-window Doob law and a relative variation budget** | deepening: DJ2 | DOOB for planning cycles with a shared terminal window, and its general receding form with N^{(k)} (S1); TYP-W's selection restriction in the function class (S3); STAB′ (ii) and (v) in relative variation with c_d, or the exact path integral (S4); the pathwise Itô form (m2, m3); the fibre on Φ's full forecast law (m1); edges tested on latch times (S2(c)); the typing dependence of T4 stated (m6); credit for model merging and e-detectors (m7) |

No operator switch is decided. No new prompt text for Claude is proposed.

---

## 7. Sources

**Read in the original this session (web):**
- Wasserman, Ramdas and Balakrishnan 2020, *PNAS*, arXiv 1912.11436 (HTML v4): Theorem 3 and its i.i.d. setting; Theorem 9 and its non-anticipating estimator; §6 on conditional likelihoods for non-i.i.d. data; the remark on supermartingales under powered likelihoods.
- Duffield, Lund and Thorup, arXiv cs/0509026 (priority sampling; unbiased subset sums).
- Stolcke and Omohundro, NIPS 1992 and arXiv cmp-lg/9405017 (model merging for HMM structure), abstracts.

**In the record:** critic-CCDI1.md; DJ1's and DJ2's check scripts (/tmp/claude-0/DJ1/c.py, /tmp/claude-0/DJ2/checks.py); DI1–DI4 via DJ1 and DJ2.

**Prior reading, not re-checked:**
- Kramer 1998; Ville 1939; Dawid 1984;
- Kappen 2005; Todorov 2009; Theodorou, Buchli and Schaal 2010; Paraschos et al. 2013;
- Hespanha and Morse 1999; Gao, Liberzon, Liu and Başar 2018;
- Fox, Hughes, Sudderth and Jordan 2014;
- Itti and Baldi 2009 (Bayesian surprise); Joffily and Coricelli 2013;
- Efraimidis and Spirakis 2006; Shin, Ramdas and Rinaldo (e-detectors);
- Daleckii–Krein (derivative of matrix functions).

No dataset or code was downloaded, and no experiment was run.
