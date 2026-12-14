# DE5: Need odds with the full posterior. A memory's retrieval strength stays DD4's: the predicted odds that it is the source of her next taken site. What changes is the posterior behind those odds. Each memory carries a vector of rate weights over a basis of decaying kernels. The basis spans two clocks (elapsed time and her block's own sites) and a third, rehearsal family. The weights carry a finite mixture of product-Gamma priors. Given the branching split of each use, the posterior is conjugate and closed form. Its evidence of silence is an **exposure**, E = G − h(t), read lazily from the traces already carried. Nothing is written in silence. DD4's class posterior is this family's point-mass limit, and its silence term is exactly the one CCDD1 asked for. The per-use mixture (DD4's failure 1) is the one-component case. The Bayesian predictive is non-increasing in silence (MON⁺), so the store's recall bound stays valid. Three need-free inputs are new:
- **importance**: a use's productivity per kernel depends on a learned, bounded function of the label-∅ body reading's displacement at encoding (mark-dependent productivity, as in ETAS);
- **re-entry**: dwell by need-free readers *in excess of* the entry's current odds feeds the rehearsal family, whose predictive worth the posterior learns;
- **presence**: the occurrence state has one label per block, never above the block's version; certified filings are inverse-weighted.

N4 is restated as IS-9's rule for need-driven readers; it is not a theorem of rational analysis. The spacing claim is narrowed. No readout that is monotone in the current traces can give the spacing reversal (Prop. DOM). Nonlinear-readout SSMs can give it, and so can MCM, MTS and MEMORIZE; this design gives it as a stated posterior. Nothing is named. 2 write rules, 2 kinds of state.

Designer DE5, round DE (a deepening round; full pace), 2026-12-14. Slot (00-brief.md, DE5 row): *need odds with the full posterior: the evidence of silence since last use; importance as a need-free encoding covariate; re-entry as a rehearsal clock read by label-free readers only; the history factor against the field's operations (MCM, MTS, MEMORIZE), with an honest expressivity comparison; presence labels of occurrence traces under DD6.*

**Read (binding).**
- Round DE's 00-brief.md and problem-core-operation.md.
- report.md: the summary after round DD, and Report 106.
- DD4 in full.
- DD6's statements and §§2–4 (PRES^#, MARGIN, SHARE, PREFIX, DISCRETE, the cell table).
- The DD4 sections, the DD5/DD6 joins and the DE slot tables of critic-CCDD1, critic-CCDD2 and critic-CCDD3, including CCDD3's DD6 S1 (decisive-moment bias), which names DD4's statistics.

**Independence.** I read no other round-DE design.

**Primary sources checked this session** (web search, bibliographic records and abstracts; nothing downloaded):
- Mozer, M. C., Pashler, H., Cepeda, N., Lindsey, R. and Vul, E. (2009), "Predicting the optimal spacing of study: a multiscale context model of memory", NIPS 22. MCM synthesises an encoding-variability theory with the multiple-time-scale model, and can be cast as a cascade of leaky integrators. I did **not** confirm the exact form of its error-correcting increment from the abstract; it is taken from CCDD2's account and my prior reading, and marked so in §7.
- Staddon, J. E. R. and Higa, J. J. (1996), "Multiple time scales in simple habituation", *Psychological Review* 103(4): 720–733. A two-unit cascaded-integrator model gives rate sensitivity: habituation to closely spaced stimuli is faster and more complete, and recovery is faster. The later MTS papers (1999 JEAB; Staddon, Chelaru and Higa 2002) carry this to memory decay.
- Tabibian, B., Upadhyay, U., De, A., Zarezade, A., Schölkopf, B. and Gomez-Rodriguez, M. (2019), "Enhancing human learning via spaced repetition optimization", *PNAS* 116(10): 3988–3993. Reviews form a marked temporal point process, scheduling is optimal control, and MEMORIZE is the resulting algorithm. The exponential-forgetting student model is the main case, with power law in an appendix. The exact update of the forgetting rate by recall marks is prior reading.
- Linderman, S. W. and Adams, R. P. (2014), "Discovering latent network structure in point process data", ICML, PMLR 32: 1413–1421. Hawkes processes with an auxiliary-variable (latent parent) formulation from Poisson superposition. That its weight updates are Gamma-conjugate given parents is prior reading.

**Prior reading, not checked this session:**
- Ogata (1988), ETAS: mark-dependent productivity.
- Veen and Schoenberg (2008): EM on the branching structure.
- Barlow and Proschan: mixtures of decreasing-hazard laws are decreasing-hazard.
- Settles and Meeder (2016): half-life regression.
- Horvitz–Thompson weighting.
- McGaugh (2004), via CCDD3.
- Roediger and Karpicke (2006): the testing effect.
- Howard and Kahana (2002): TCM contiguity.
- Anderson and Reder (1999): the fan effect.
- Bochud and Challet (2007), and Hardiman, Bercot and Bouchaud (2013): power-law Hawkes kernels as sums of exponentials.
- Fisher, Houpt and Gunzelmann (2018): bounded approximations of the base level.
- Press, Smith and Lewis (2022): ALiBi.
- All of DD4's prior reading (§14).

**No validation was run.** No person, party, situation, scripted partner, gate or benchmark is modelled. Short equation checks are in /tmp/claude-0/de5/ (chk.py, chk2.py, chk3.py; output in chk.out). Each evaluates a closed form on fixed or random numbers.

| Id | What | Result |
|---|---|---|
| E1 | DD4's K2 histories (five uses massed in [0, 1], or spaced every 20 ending at 1), 12 rungs τ = 2^{0…11}, β = 0.5. Crossover retention R* where spaced overtakes massed | class posterior frozen at last use: R* = 5.03; with the silence term: R* = 4.94; one-component Gamma (a = 1/12 per rung, b = 2): R* = 9.10 |
| E2 | Massed odds at R = 1024 | class posterior: 3.9·10⁻¹³; Gamma: 8.3·10⁻⁵ (the over-confidence of DD4's failure 1 is gone) |
| E3 | Predictive intensity in silence, class with silence term and Gamma mixture (K = 3, random shapes), 3 000–4 000 grid points | largest step −9·10⁻¹², −4·10⁻¹¹: non-increasing (MON⁺) |
| E4 | Prior-only (linear) odds, massed ≥ spaced at 200 retentions; trace dominance per rung at 50 retentions | true; true (Prop. DOM) |
| E5 | Binned compensator over 40 random sites against G − h(T) | equal (Prop. TEL) |
| E6 | Split branching, three entries with cross weights on a rate-1 stream | total 0.5517 = the stream bound; without the split, 0.8126 (CCDD1 m1 confirmed and repaired) |
| E7 | Point-mass components against DD4's class posterior with CCDD1's compensator | equal up to a constant (Prop. VERT) |

---

## 0. What changes against DD4, in one table

| DD4 | Here | Why |
|---|---|---|
| One latent rung and clock per entry, with posterior w over classes; PERS adds terms only at i's own uses | Rate weights γ_i ∈ ℝ₊^𝒥 over a kernel basis; prior a K-component mixture of product Gammas; posterior closed form given the branching split; silence enters as exposure E_ij(t) = σ_i(G_ij − h_ij(t)) | CCDD1 S1 (silence); DD4 failure 1 and CCDD2's per-use mixture |
| Λ_i = Σ w β h/τ + Σ_k a_{ki}(…) | Λ_i = posterior-predictive expected credit of the next site, with split branching σ_i = 1 − Σ_k a_{ik} | CCDD1 m1 (BND false as written) |
| Every use counts with productivity β | A use's productivity per kernel is g_{sj} = exp(θ_j φ(f_s)), with f_s the label-∅ body reading's displacement at encoding; θ learned, θ = 0 is DD4 | CCDD3 S1(a) |
| N4: no read writes, "because rational analysis forbids it" | N4 is IS-9's rule for need-driven readers. Need-free readers' **excess dwell** feeds a rehearsal kernel family whose weight is learned. A read-as-occurrence row is stated with its cost | CCDD2 S2; CCDD3 S1(b) |
| LIN′: SSMs cannot give spacing without history in their input | Prop. DOM: no readout monotone in the current traces can. Nonlinear readouts and nonlinear writes can (CCDD1's example, MCM, MTS, MEMORIZE); the claim is narrowed to "a stated posterior" | CCDD1 S2; CCDD2 S1 |
| Presence of occurrence traces not stated | Prop. LAB: one label per block, ⊑ the block's version. Certified filings carry inverse-share weights, with a floor. At 𝔡 strict the history factor learns only the prefix | brief; CCDD3's DD6 S1 |

---

## 1. The operation in one paragraph

Each learned block b keeps DD4's entries (retained or dormant) on its record 𝓡_b, keyed inside its label. Each entry carries an **occurrence state**:
- a trace for every kernel j in the basis 𝒥 = (𝒞 × [L]) ∪ 𝒥^r;
- the productivity mass G_ij that each trace has ever received;
- the count c_ij of its uses that the branching split has given to kernel j.

At a taken site, an entry's prior odds of being the source are its posterior-predictive expected credit for that site. These are its **history factor** Λ_i. They are computed from the Gamma posteriors (a_zj + c_ij)/(b_z + E_ij), mixed over components by their closed-form evidence. E_ij is the exposure, i.e. the compensator paid so far, and is read lazily. The newborn keeps the hazard's mass. The source posterior is the Luce product of history, context (key footprint at unit exponent) and content evidence (DD4's CRED, unchanged). At a credited use, its credit ρ_is is split among kernels and listed predecessors in proportion to what each predicted (the branching split). Traces, masses and counts are updated with weight ρ_is·g_sj·w_s, where w_s is the filing weight. Need-free readers add their excess dwell to the rehearsal traces. Nothing else writes the occurrence state, and nothing writes it in silence.

**One-line forms** (block b; entry i; kernel j = (c, ℓ) with time constant τ_j on clock c; component z ∈ [K]):

  productivity: g_sj = exp(θ_j·φ(f_s)), φ(f) = f/(f + f̄_b) ∈ [0, 1)   (IMP)
  trace:  h_ij(t) = Σ_{s} w_s ρ_is g_sj e^{−(t^c − t^c_s)/τ_j}  (j ∈ 𝒞 × [L]);   ṙ_ij = −r_ij/τ_j + q_i(t)  (j ∈ 𝒥^r)   (TRACE)
  mass:   G_ij = Σ_s w_s ρ_is g_sj  (j ∈ 𝒞 × [L]);   G_ij = ∫q_i  (j ∈ 𝒥^r)   (MASS)
  exposure: E_ij(t) = σ_i·(G_ij − h_ij(t))   (EXP; read, never stored)
  per-site expected credit of kernel j: m_ij(n) = σ_i·h_ij(t_{n−1})·(1 − e^{−Δ^c_n/τ_j})   (BIN)
  posterior mean: γ̄_izj(t) = (a_zj + c_ij)/(b_z + E_ij(t))   (CONJ)
  component weight: log ω_iz(t) = log π_z + Σ_j [lnΓ(a_zj + c_ij) − lnΓ(a_zj) + a_zj ln b_z − (a_zj + c_ij) ln(b_z + E_ij(t))] + const_i   (EVID)
  history: Λ_i(n) = Σ_z ω_iz Σ_j γ̄_izj m_ij(n) + Σ_{k∈𝒜(i)} a_ki Σ_j γ̄_kj m°_kj(n)   (HIST⁺; m° is m without σ)
  prior: n̄_new = π_t (HAZ);  n̄_i = (1 − π_t)·Λ_i/Σ_k Λ_k   (OCC, DD4's)
  branching split at a credited use: r_nj ∝ γ̄_ij m_ij(n), r_nk ∝ a_ki Σ_j γ̄_kj m°_kj(n), normalised; c_ij += w_n ρ_in r_nj; cross counts += w_n ρ_in r_nk   (SPLIT)
  re-entry: q_i(t) = [ρ^{rd}_i(t) − n̄_i(t)]_+, summed over need-free readers' reads, on wall time   (REH)
  filing weight: w_s = 1/max(p_s, p_min), with p_s = SHARE_{L_b}(s) for a selection-mediated datum and 1 otherwise   (IPW)

CRED, CTX, STEP, DOR♮ and REC♮ are DD4's. The only change is that REC♮'s stored bound is §3.4's. γ̄_kj in the cross term is k's posterior mean, mixed over its components.

---

## 2. Objects, shapes and the status of every constant

| Symbol | Shape | What | Status |
|---|---|---|---|
| 𝒞 | 2 | wall clock (elapsed time of the record) and site clock (count of b's taken sites) | structural (DD4 §3.4); clock prior at `own.time`/`ache.ages`'s place |
| τ_j, j ∈ 𝒞 × [L] | L per clock | DB6's geometric ladder | τ_1, r: structural (DB6 C2); L: commit |
| 𝒥^r | L^r ≤ L rungs, wall clock | rehearsal kernels | structural kind (argued §5); L^r: commit, 0 allowed |
| h_ij, G_ij, c_ij | 3|𝒥| floats per entry | traces, masses, branching counts | fields of the component or store entry |
| E_ij, γ̄_izj, ω_iz | — | exposure, posterior means, component weights | reads, never stored |
| (a_z, b_z, π_z) | K(|𝒥| + 2) per pool | product-Gamma mixture prior | **learned** (evidence, §8) |
| K | integer | number of prior components | commit; K = 1 is the per-use mixture, K = |𝒥| with point masses is DD4 (Prop. VERT) |
| θ | ℝ^{|𝒞|L} per pool | importance productivity per kernel | **learned**; θ = 0 recovers no covariate |
| φ, f̄_b | bounded map; running mean | φ(f) = f/(f + f̄_b), scale-free and bounded so that g ∈ [e^{−|θ_j|}, e^{|θ_j|}] | φ: structural (argued §4); f̄_b: a need-free read |
| f_s | scalar per use | ‖x^{∅}_s − x^{∅,rest}‖ in the body block's own norm: the label-∅ body reading's displacement from rest at the encoding site | read (DC2's label-∅ copy; DD2's network where that is the body block) |
| σ_i, 𝒜(i), a_ki | ≤ J pairs | self share and cross weights, Σ_k a_ik ≤ 1 per parent; within block b only | smoothed branching counts (inference); J: commit |
| p_s, p_min | scalar; hyperparameter | DD6's certified share of a filed selection datum; inverse-weight floor | p_s: a read (DD6 SHARE); p_min: hyperparameter of learning |
| π_t | scalar | newborn mass (HAZ) | as the line |

**Shapes check.**
- OCC sums to 1.
- Λ_i ≥ 0, and Λ_i > 0 once an entry has any trace mass, because a_zj > 0. So no old entry's prior is exactly 0.
- Each component's posterior is a proper Gamma for every t, because b_z + E_ij ≥ b_z > 0, which needs E_ij ≥ 0. And G_ij ≥ h_ij(t) holds, since each trace term is its mass times a factor ≤ 1.
- ω_iz is a proper distribution.

**The birth site (CCDD1 m4).** The site at which entry i is born is credited to the newborn, so it adds no SPLIT term and no log-likelihood term for i. It seeds i's traces and masses with weight ρ_{new,s}·g_sj·w_s, since a first use begets later uses like any other. No log 0 appears.

---

## 3. The full posterior

### 3.1 Generative reading

As in DD4, the block's taken sites are a superposition of one process per entry, plus the novelty process. Entry i's process has no baseline. Each of its uses s begets later uses of i at rate σ_i·Σ_j γ_ij g_sj κ_j(t − t_s), with κ_j(u) = e^{−u/τ_j}/τ_j on clock c(j), and uses of k at rate a_ik(…). Rehearsal dwell q_i begets uses of i at rate Σ_{j∈𝒥^r} γ_ij (q_i ∗ κ_j). The rate weights γ_i carry the prior Σ_z π_z Π_j Gamma(a_zj, b_z).

The **per-use mixture** asked for in DD4 failure 1 and CCDD2's slot is exactly this. Each use's offspring kernel is a mixture over rungs and clocks with entry-level weights. The single latent class is a degenerate prior over those weights (Prop. VERT).

### 3.2 One base measure for both clocks (Prop. TEL)

The two clocks give densities on different base measures: Lebesgue on wall time, and counting on sites. DD4 compared them by fiat. Here both are put on the **counting measure of b's taken sites**. The sites are taken by RK independently of need and are common to every hypothesis.
- **Per-site expected credit.** Under kernel j, the credit expected at site n is what j's process emits in the bin since the previous site: m_ij(n) = σ_i h_ij(t_{n−1})(1 − e^{−Δ^c_n/τ_j}) (BIN). On the site clock, Δ^c_n = 1. On the wall clock, Δ^c_n is the elapsed gap.
- **Pseudo-likelihood.** Each entry's credit at a site is scored with the Poisson pseudo-likelihood ρ log m − m. With soft credit this is the expected complete-data log-likelihood of a Bernoulli credit (EM's Q, up to an m² term that is negligible when m ≪ 1). So DD4's failure 2 is no longer an approximation of an unstated likelihood. It is the Q-function of a stated one.

**Prop. TEL (the compensator telescopes).** Summed over every bin up to t, including the open bin since the last site:

  Σ_{bins} m_ij = σ_i·(G_ij − h_ij(t)) = E_ij(t).

*Proof:* a use of mass μ at time s contributes μ·e^{−(t_{n−1}−s)/τ}(1 − e^{−Δ_n/τ}) to bin n. The sum over bins after s telescopes to μ(1 − e^{−(t−s)/τ}). Sum over uses. ∎ (E5.)

So the evidence of silence since the last use, at any length of silence, is the exposure. It is read from h_ij(t_i^{last}) and the elapsed clock at O(|𝒥|), and nothing is written. On the wall clock, silence lengthens exposure. On the site clock, exposure grows only as the block takes sites at which i is not the source. In a pause with no sites, the site clock does not move, so neither does that evidence. Which clock a memory follows is learned per entry (§3.3), so whether "time passing" or "other things happening" counts as evidence against a memory is a statistic of her record.

### 3.3 Conjugacy given the split, and the mixture (Props. CONJ, VERT)

**Prop. CONJ.** Fix the branching split. Kernel j's offspring of entry i are Poisson with mean γ_ij·E_ij(t) and observed count c_ij. Under component z's prior, the posterior of γ_ij is Gamma(a_zj + c_ij, b_z + E_ij(t)). Its marginal likelihood is the bracket in EVID. The z-free terms, namely the split's entropy and Σρ log m, cancel in ω_iz. ∎ This is the auxiliary-parent scheme (Veen–Schoenberg; Linderman–Adams), restricted to one entry's own kernels and run online.

**The split is mean-field.** SPLIT uses the mixture's posterior mean for every component, i.e. one shared factor q(branching), as in variational Bayes. That keeps c_ij shared over z and the state at 3|𝒥| per entry, not (K + 2)|𝒥|. The cost is the usual one: a slightly over-confident posterior (failure 1, §10).

**Prop. VERT (DD4 with CCDD1's repair is the point-mass limit).** Take K = |𝒥| components, with component z putting the whole branching mass β on kernel z: γ = β e_z, the limit of Gammas with shape → ∞ at fixed mean. Then

  log ω_iz = log π_z + Σ_{uses} ρ log(β m_iz) − β·σ_i(G_iz − h_iz(t)) + const
       = log π_z + S_iz + β σ_i h_iz(t) + const′,

since β σ_i G_iz is the same for every z when θ = 0. That is DD4's PERS with the compensator over the silence since last use, which is CCDD1's repair exactly (E7). The +βσh(t) term is the part of each hypothesis's compensator not yet paid. As silence lengthens it decays fastest for short rungs, so short-rung hypotheses pay for the recurrences they predicted and never saw. For θ ≠ 0 the masses differ per kernel, and EVID keeps the exact form.

**E1–E2 (re-running K2, as CCDD1 asked).**
- **Class posterior.** The silence term moves the crossover only slightly earlier, from R* = 5.03 to 4.94. In these histories the long rungs already dominate the spaced entry, and silence mostly deepens the massed entry's short-rung commitment.
- **One-component Gamma.** The crossover moves later, to R* = 9.10, and the massed entry's odds at R = 1024 are 8.3·10⁻⁵ instead of 3.9·10⁻¹³. The per-use mixture keeps some prior mass on long rungs, so the spacing reversal is smaller and later, and no memory is driven to effective zero by five uses.
- **Not decided here.** Which of these is closer to her record is for the commit's evidence to decide, through K and (a, b). The reference keeps the mixture, so both are reachable.

### 3.4 The recall bound for the Bayesian predictive (Prop. MON⁺)

**Prop. MON⁺.** In an interval with no credited use of i and no rehearsal dwell on i, the posterior-predictive intensity λ̄_i(t) = Σ_z ω_iz Σ_j γ̄_izj σ_i h_ij/τ_j is non-increasing on every clock.

*Proof.* Let λ_zj = γ̄_zj σ h_j/τ_j and λ̄_z = Σ_j λ_zj. Then:
- dh_j/dt = −h_j/τ_j, so dE_j/dt = σh_j/τ_j ≥ 0;
- dγ̄_zj/dt = −γ̄_zj·(dE_j/dt)/(b_z + E_j) ≤ 0;
- d log ω_z/dt = −λ̄_z + λ̄.

Hence dλ̄/dt = Σ_z ω_z dλ̄_z/dt − Var_ω(λ̄_z) ≤ 0, and each dλ̄_z/dt ≤ 0. ∎ (E3.) This is CCDD1's argument (E_w[λ′] − Var_w(λ)), extended to Gamma components. It is also the Barlow–Proschan fact that a mixture of decreasing-hazard laws has decreasing hazard.

**For the store.** The per-site credit satisfies m_ij(n) ≤ σ_i h_ij(t_i^{last}), and each γ̄ is non-increasing. So

  B_i := max_z Σ_j γ̄_izj(t_i^{last})·σ_i h_ij(t_i^{last})

bounds Λ_i at every later site until i's next write. DB6's certified top-k search keeps working with no refresh in silence. A write is a use, a filing or excess dwell. Rehearsal dwell can raise Λ without a site, which is the point of §5. It is a write, and it refreshes B_i.

### 3.5 Bounds with split branching (Prop. BND⁺; CCDD1 m1, m2)

- **Split.** Each parent k sends share σ_k = 1 − Σ_i a_ki of its offspring to itself and a_ki to i. Total offspring per parent equals its own branching, and the total intensity sums to the parents' own (E6: 0.5517 = the bound; 0.8126 without the split).
- **In the vertex limit:** Σ_i Λ_i ≤ β·g_max·ν_max, with g_max = e^{max|θ_j|}.
- **Under Gamma components** the branching is not fixed. The bound holds with β replaced by β̂_b := max_i Σ_j max_z γ̄_izj, a read on the block. The conditional source model cannot explode whatever β̂ is: RK fixes the number of sites, each site carries credit ≤ 1, so traces are bounded by h ≤ g_max·w_max·ν_max·τ, and OCC normalises the old entries among themselves. The newborn's share is π_t whatever Λ is.
- **The recall barrier (m2, corrected):** −log n̄_k = −log(1 − π_t) + log ΣΛ − log Λ_k ≤ log(β̂_b g_max ν_max/Λ_k) − log(1 − π_t).

### 3.6 ACT-R's base level, with the span stated (CCDD1 m3, m5)

Prop. BL holds when the prior-mean rung weights a_zj/b_z ∝ τ_j^{1−d} (one component, θ = 0, wall clock). This puts most prior mass on the longest rungs. The proportionality constant depends on the ladder's span τ_L, so β′ in DD4's BL depends on L, which the commit prices. Stated.

BL(b), the link to Bousquet–Warmuth's decaying-past mixing, is kept as a **correspondence** of priors only. Their tracking-regret bound is not transferred until the experts-as-entries log-loss setting with soft credit is written out (m5).

---

## 4. Importance as a need-free encoding covariate (CCDD3 S1(a))

**The row.** Each use's productivity per kernel is g_sj = exp(θ_j φ(f_s)). f_s is the label-∅ body reading's displacement from rest at the encoding site, in the body block's own norm. Where DD2's network is the body block, that is the twin compartment's distance from its complex-balanced rest. This is the earthquake model's mark-dependent productivity (ETAS: aftershock productivity grows with magnitude), with "magnitude" a need-free body reading.
- θ_j is per kernel, so importance may set **how much** a use begets and **how long** its offspring last (θ on long rungs against short).
- θ is learned by the history factor's own evidence (§8).
- At θ = 0 the design is §3's.

**Why φ is bounded.** φ(f) = f/(f + f̄_b) ∈ [0, 1) is scale-free, with f̄_b the block's running mean displacement (need-free). It is bounded, so g is bounded and BND⁺ holds with a finite g_max. A linear φ would let one extreme reading set an entry's odds for life. This is a structural choice, argued by BND⁺. The learned θ carries the magnitude.

**Prop. IMP-NF.** In every cell, f_s carries no label beyond the site datum's own. *Argument:* the label-∅ body reading is a functional of the record and the tape, and the tape is low for every version. At (𝔡 = 0, 𝔟 lived) it is low for ∅. At 𝔡 strict, its world inputs carry the same prefix labels as the site datum it encodes (DD6 PREFIX), so label(f_s) ⊑ label(site s). ∎ So importance opens no route for need. A lived gate never enters g: neither the lived body nor any need-labelled copy.

**N1 restated.** Credit still sums to 1 at every site (Σ_i ρ_is + ρ_new = 1), whatever her need. A need-free covariate may set the **productivity** of a use, i.e. its predicted consequence, which is a parameter of the recurrence law learned from her record. Need may not, because that is the clock/weight route of DD4 N2.

**What it can come to do** (illustration of a consequence, not a part). Suppose, in her record, sites whose encoding moved her label-∅ body far from rest tend to be followed by more, or later, recurrences of the same source. Then θ on the long rungs grows, and such memories keep their odds longer than others with the same use history. If her record shows no such relation, the evidence gradient has mean zero at θ = 0 under the model, and θ stays near 0. The relation is learned from her life, not built.

---

## 5. Re-entry and N4, restated (CCDD2 S2; CCDD3 S1(b), m1)

### 5.1 N4's reason, corrected

CCDD2 is right. In Anderson–Schooler, the event whose odds memory predicts is the item's being needed, and a retrieval is the paradigm need event. That is why ACT-R adds a presentation at each retrieval. Rational analysis therefore does not forbid reads from writing occurrences.
- **N4 (restated).** No read by a reader whose inputs include a lived gate, or any datum not low for the block's version, writes the occurrence state. This is IS-9's rule. A need-driven read inside a label would otherwise give entries a need dwelt on recurrence odds that outlast the need. It is a typing rule, and its reason is IS-9.
- **Imagined sites** (DD1's replay at design points, q_φ's dreams) never write TRACE, MASS, SPLIT or 𝒜 (CCDD3 m1). Replay may enter REH as dwell only if its schedule and content are those of a need-free reader (§5.2). Otherwise it writes nothing.

### 5.2 Reference row: re-entry as excess dwell on a rehearsal family

**Need-free readers.** A reader is NF for block b if every input it reads, other than b's own state, is low for b's version. Examples: the label-∅ twin reading a label-∅ block, and a copy-keyed reader (DC2's copy, low for its label by DA6's ONE) reading a labelled block.

**The dwell.** ρ^{rd}_i(t) is an NF reader's source responsibility for entry i at its read. These responsibilities are summed over NF readers and integrated over **wall time**, not counted per read. Integrating makes the dwell independent of how often readers run: counting reads would make a memory's odds depend on frame rate.

**Why excess.** q_i(t) = [ρ^{rd}_i(t) − n̄_i(t)]_+ is dwell **in excess of** the entry's current prior odds. A reader that only mirrors her odds would dwell in proportion to n̄_i, and its dwell would "predict" later sites only because odds do. Counting that would count the history factor twice, which is the confound behind DD4's original worry. Subtracting n̄_i leaves the part of re-entry that her odds did not already contain. The clamp is a hard step on data low for b (§6).

**The weights are learned.** The rehearsal kernels' weights γ_ij, j ∈ 𝒥^r, take Gamma priors like the others. A read is not counted as an observation of the record. It is a **candidate predictor**, whose worth is fitted by CONJ and EVID (CCDD3's framing):
- if excess dwell predicts later sites at which i is the source, the posterior raises γ^r;
- if not, the exposure term drives γ̄^r down;
- with L^r = 0 the family is absent.

### 5.3 The second row: a read as an occurrence (CCDD2's row), with its cost

In this row an NF read is itself an event of i's need process. It enters TRACE, MASS and SPLIT as a use on its own clock, as ACT-R does. It is IS-9-safe for NF readers. It gives the testing effect in its mnemonic form: a read strengthens a memory whether or not the world brings it back.

It costs two things the reference row does not:
- **(i) It changes the estimand.** The history factor would predict "the source of the next site **or** the next read". Its odds then depend on how NF readers are scheduled, which is a design artefact.
- **(ii) It enters the loop.** Reads follow odds, so odds feed themselves. It needs the excess correction anyway.

So it is stated as a row, priced by the commit like any other.

### 5.4 The testing effect, accounted

| Route | Reference | Row 5.3 | IS-9 |
|---|---|---|---|
| Self-caused recurrence through the world (DD4's mediator) | at the permissive 𝔡 cell only | same | the cell's reading (not decided) |
| NF re-entry that predicts later sites | **yes**, learned through γ^r | yes | safe: NF inputs |
| NF re-entry that strengthens regardless of later sites | no | **yes** | safe |
| Need-driven re-entry | no (N4) | no (N4) | the reason for N4 |

What the reference gives up is the third line, and it is stated. CCDD3's K11 asks that re-entry lengthen episodes. The reference meets that in the predictive form: re-entry lengthens a memory exactly as much as her own record shows re-entered memories to recur.

---

## 6. Presence labels of the occurrence state under DD6

**Prop. COUPLE (one label per block).** CRED normalises over every entry of the block (OCC is a softmax over Λ). SPLIT normalises over kernels and listed predecessors. Both are analytic. By DD6's DISCRETE, after the block's first filed site the credit at any site depends on every entry's occurrence state. So every entry's state carries the join of the labels of every datum the block has filed, plus its keys, its covariates and its NF dwell. Per-entry labels finer than the block's are impossible, and no hard step inside the history factor is there to certify. This is why 𝒜 stays inside one block: a cross-block row would join the two blocks' labels.

**Prop. LAB (the history factor never raises a block's label).** Let L_b be the block's version. Under PRES^#, block b files only data present at L_b. Its keys are its label's copy keys, low for L_b (ONE). f_s is no higher than its site (IMP-NF). NF dwell is low for L_b by definition. The only state other than these is the occurrence state itself. Hence the occurrence state is low for L_b in every cell where the filed data are. The occurrence row adds no presence cost. ∎

**Certified filing without the decisive-moment bias (CCDD3's DD6 S1, as it reaches DD4).** PRES^# files a selection-mediated datum at L_b only when L_b's own reading picked it by a margin beyond β_{L_b}. That thins her record by L_b's own confidence. Every occurrence statistic is a sum over filed uses, so IPW weights each increment of TRACE, MASS and SPLIT by w_s = 1/max(p_s, p_min), where p_s = SHARE_{L_b}(s).

**Prop. IPW.** For sites with p_s ≥ p_min, E[h^{IPW}_ij(t)] equals the trace the unthinned record would give, and so do E[G^{IPW}] and E[E^{IPW}]. The remaining bias is the mass of sites with p_s < p_min, which are withheld. The variance added to each trace is at most (1/p_min − 1)·Σ_s ρ²g²e^{−2(t−t_s)/τ}. *Proof:* Horvitz–Thompson, term by term, because traces are linear in filed increments. ∎ The branching counts c_ij are linear in filed increments **given** the responsibilities. Those responsibilities are computed from the thinned state, so c is unbiased only to first order. That is stated, not hidden.

**Where need could enter through IPW, and why it does not in mean.**
- **Label-∅ blocks.** SHARE_∅ reads the habit and the total declared width, both need-free, so w_s is need-free.
- **Labelled blocks.** SHARE_{L_b} reads the inside gates μ_k, k ∈ L_b, which are L_b's own. The thinning itself is then a need route: the "fourth route" of CY1/CCY3, through what a memory gets to see. IPW is its **removal** in expectation: E[h^{IPW}] is the need-free full-record trace. What remains need-dependent is variance, bounded by p_min, and the floor's withheld mass.
- **Pricing.** p_s enters only as the occurrence row's filing weight. It is never a term of the commit's price. DE4's slot owns the general rule for certified shares, and this design follows whatever that rule is.

**At 𝔡 strict.** By PREFIX, a world site after the first uncertified emission has p_s = 0, below any floor, so no weight restores it. A history factor at 𝔡 strict is fitted on the certified prefix. The withheld mass is the cell's, as DD6 showed. The operation neither recovers it nor adds to it.

**Hard steps in this operation:** DOR♮'s top-M, REC♮'s certified top-k, REH's clamp and IPW's floor. All four act on data already low for L_b (LAB), so none needs a certificate, and none can raise a label.

---

## 7. Expressivity, honestly (CCDD1 S2; CCDD2 S1)

### 7.1 What exactly cannot give the spacing reversal

**Prop. DOM.** Take two histories with the same number of uses, matched in order, where every use of A is no earlier than the matching use of B. Then at every t after both and for every non-negative kernel decreasing in lag, every trace coordinate of A is ≥ B's. *Proof:* term by term. ∎ (E4.)

**Corollary.** Any readout that is **non-decreasing in each current trace coordinate** ranks A ≥ B at every retention. This covers ACT-R's base level, any fixed decay mixture read linearly or through a monotone link, linear attention with decay, and softmax attention with any non-increasing distance bias grouped by entry (DD4 BL(c)). DD4's LIN is the linear case. DOM is the sharper statement CCDD1 asked for.

**What escapes DOM.** The reversal needs one of two things:
- **(i) a readout decreasing in some trace coordinate.** CCDD1's h_slow·exp(−c·h_mid) is one. A nonlinear-readout SSM, or a stacked SSM whose Δ reads lower layers, can learn it. DD4's LIN′ exclusion of such SSMs is **withdrawn**.
- **(ii) state beyond the current traces**, written nonlinearly at each use: MCM's error-correcting increments, MTS's coupled integrators, MEMORIZE's mark-updated rate, and here the branching counts c_ij and masses G_ij.

### 7.2 Against the field's own operations

| Operation | Per-item state | How spacing arises | Silence | Needs | Against DE5 |
|---|---|---|---|---|---|
| **MCM** (Mozer et al. 2009; cascade form confirmed; increment form prior reading and CCDD2's account) | N leaky integrators at fixed time constants | error-correcting write: a study adds to each scale in proportion to what faster scales did not already hold, so massed study feeds slow scales little | fixed decay; no evidence from non-occurrence | the error-correcting cascade | **SPLIT is the Bayesian form of this write.** A use is credited to kernels in proportion to what each predicted, so a massed use is "explained away" by short rungs. DE5 also gets silence as evidence (TEL), a calibrated predictive with a newborn alternative, and per-entry uncertainty. MCM's write is cheaper (no exposure read) |
| **MTS** (Staddon–Higa 1996; Staddon et al. 2002) | a cascade of integrators, each fed by the thresholded residual of the faster one | rate sensitivity: spaced input charges slow units, so recovery after spaced stimulation is slower | dynamic decay only | coupled integrators | the same class (ii), as a response model of one stimulus. It has no choice among sources, no posterior and no context factor. DE5's exposure has no MTS analogue; MTS's threshold nonlinearity has none in DE5 |
| **MEMORIZE** (Tabibian et al. 2019; update form prior reading) | one forgetting rate per item | the rate is updated at each review by its recall mark (success or failure) | recall probability decays exponentially at the current rate | **recall marks** | DE5 has no recall marks: a read always returns a posterior. Its analogue of a mark is the credit or its absence, which TEL turns into exposure. Per item, MEMORIZE is one rung, so power law comes only across items; DE5 is multi-rung per entry. MEMORIZE's contribution is optimal review scheduling. That is out of scope here, because no act is chosen by memory odds in this operation |
| **HLR** (Settles–Meeder 2016) | features of the review history | learned half-life 2^{θ·x} | exponential | labelled recall data | IMP is in this family (a learned covariate of persistence), fitted on her record's own recurrence, not on labelled recall |

**What is honestly new.**
1. The nonlinearity that gives spacing is a **posterior** with a stated prior (a K-component product-Gamma mixture) and likelihood (TEL's pseudo-likelihood). MCM's and MTS's are fitted dynamics. A nonlinear SSM head would be trained.
2. **Silence is evidence** in closed form, and the predictive is monotone in it (MON⁺). That gives a recall bound that never needs refreshing, which no fitted head guarantees.
3. **One family** contains DD4's class posterior (VERT), the per-use mixture (K = 1), and ACT-R's base level (§3.6).

I claim no expressivity strictly beyond a deep nonlinear SSM. Given enough width and a training signal, one could approximate the predictive map entry by entry. What it would lack is the stated prior, the calibration, MON⁺ and the ~3|𝒥| floats per entry with no backpropagation through the record.

### 7.3 Against the rest, in the original

- **Softmax attention.** Grouped by entry with a log-distance bias, it is ACT-R retrieval (DD4 BL(c)). With ALiBi's linear bias it is the one-rung exponential case; KERPLE's log bias is the power law. It falls under DOM. It keeps every token, and it has no newborn alternative.
- **Linear attention.** A one-rung decayed SSM; under DOM.
- **S4 / Mamba.**
  - With a linear readout, under DOM.
  - With nonlinear readouts or stacking, able to give spacing, by fitting (§7.1).
  - Selectivity depends on the present input. Here the effective decay depends on the entry's own posterior.
- **Fast weights / delta rule.** The write is error-driven on content, with no per-item recurrence kernel and no dormant source. SPLIT is error-driven too, but its "error" is between predicted and observed **credit**, not content.
- **NTM / DNC.** Usage-based allocation is a heuristic base level: no power law, no exposure, and freed slots are lost. Here they are dormant, with their occurrence state.
- **Hopfield** (classical, modern). Depth grows with storage frequency, with no recency, spacing or exposure.
- **Predictive coding / active inference.** Precision weights a prediction error. Here the prior over **sources** is learned from recurrence and non-occurrence. The closest active-inference object is a Dirichlet count over hidden-state transitions. Its "forgetting" is a fixed decay of counts, with no exposure.
- **Hawkes models** (Hawkes; Ogata; Mei–Eisner; Linderman–Adams; Veen–Schoenberg; Bochud–Challet; Hardiman et al.). The machinery is theirs, credited. New here:
  - the model is used as a prior over **sources at need-free sites**, normalised by OCC against a newborn;
  - the two clocks on one counting base (TEL);
  - the excess-dwell rehearsal family;
  - the label statements (COUPLE, LAB, IPW).
- **Temporal context model** (Howard–Kahana). The cross-excitation row gives TCM's contiguity: using one memory raises the odds of the memories that followed it (CCDD2 m2), credited beside the successor-representation reading.
- **The fan effect** as normalisation is the standard derivation (Anderson and Reder 1999), marked known (CCDD2 m3).

---

## 8. How it learns

**Inference per site** (no parameters): CRED, then SPLIT, then TRACE, MASS and counts at weight w_s ρ_is g_sj, then STEP at ρ (DB6). The branching split is one pass of mean-field EM. In silence, nothing.

**Parameters, per pool** (a_z, b_z, π_z, θ, and the Dirichlet smoothing of 𝒜) are trained on the line's one-step predictive evidence of taken sites, log(Σ_i n̄_i e^{C_i} Z_i + π_t Z_new). Its gradient in a prior parameter is Σ_i (ρ_i − n̄_i)·∂ log n̄_i/∂·, the posterior-minus-prior score.
- **(a, b, π):** ∂Λ is closed form through CONJ and EVID (digamma terms).
- **θ:** traces are linear in g, so ∂h_ij/∂θ_j = Σ_s w ρ g_sj φ(f_s) e^{−…}. That is one forward-mode trace per kernel, giving an extra |𝒞|L floats per entry when θ is learned online. The commit may instead fit θ on 𝓡_b and drop the derivative traces.

No backpropagation through the record is needed beyond these traces.

**Stability.**
- Every posterior is proper (§2), and OCC is a distribution.
- g is bounded (φ bounded).
- Λ is bounded (BND⁺), and the predictive is monotone in silence (MON⁺).
- a, b > 0 are kept by a log parametrisation.

**The commit prices** L, L^r, K, J, M_b and pool splits of (a, b, π, θ, 𝒜), on 𝓡_b, as in DC1.

**Per-party splits** (CCDD3 m2) are among those pool splits. They are learned splits on a content feature of the site, priced like any other, never a declared party. "What recurs in one company" can then come to differ from "what recurs in another" if her record pays for the split.

---

## 9. Cost

- **Per entry:** 3|𝒥| + 1 floats (h, G, c, t^{last}) plus J pairs. With |𝒞| = 2, L = 20 and L^r = 8, that is 145 floats, against DD4's ~90. The derivative traces add |𝒞|L when θ is learned online.
- **Per credited use:** O(K|𝒥|) for EVID and CONJ, O(|𝒥| + J) for SPLIT, and O(|𝒥|) writes.
- **Per site, for CRED:** O(K|𝒥|) per carried entry. Recalled entries are found by B_i, with no refresh.
- **Per NF read:** O(L^r) for each entry with positive excess dwell. With excess dwell, that is usually a few entries.
- **In silence:** zero writes.

---

## 10. Failure modes, each with a repair

1. **Mean-field split under-counts uncertainty.** One shared q(branching) makes ω slightly over-confident. *Repair:* per-component counts c_izj, a row at (K − 1)|𝒥| more floats.
2. **Weak identifiability of γ^r against long rungs.** Excess dwell and long-rung traces can both predict late recurrence. *Repair:* the Gamma prior shrinks γ^r, so the split credits whichever predicted the use. The commit can set L^r = 0 if the evidence does not pay for the family.
3. **Bin approximation.** BIN's Poisson pseudo-likelihood allows more than one credit per bin. *Repair:* a Bernoulli row, log(1 − e^{−m}), exact for one source per site. Conjugacy is lost, so it is a row, not the reference.
4. **IPW variance in labelled blocks with low certified share.** *Repair:* raise p_min, which trades variance for the floor's withheld mass. Both are stated reads.
5. **Covariate drift.** f̄_b moves as her body's range changes, which changes old uses' meaning. *Repair:* g is fixed at the use (stored in the increments), so the drift affects only new uses. f̄_b is a slow running mean.
6. **Dense site streams on the site clock** (DD4 failure 3). The information clock is a third clock row, unchanged.
7. **Loops through re-entry.** Removed by excess dwell. Odds alone cannot raise dwell above odds.

---

## 11. Every objection raised against DD4, answered

| Critic | Objection | Answer | Where |
|---|---|---|---|
| CCDD1 **S1** (serious) | PERS ignores the evidence of silence since last use, so Λ is not the posterior mean | The exposure E = σ(G − h(t)) is the exact compensator on a common base measure (TEL). DD4's class posterior with CCDD1's term is the point-mass limit (VERT). The Gamma mixture adds conjugate silence evidence. MON⁺ proved for the Bayesian predictive. K2 re-run: the crossover moves 5.03 → 4.94 with the silence term, and to 9.10 under the per-use mixture | §§3.2–3.4; E1, E3, E7 |
| CCDD1 **S2** (serious) | LIN′ overstates what SSMs and attention cannot do | LIN′'s exclusion withdrawn. DOM states the exact class (readouts monotone in the current traces). Nonlinear readouts and nonlinear writes escape it. The claim is narrowed to "a stated posterior, calibrated, monotone in silence" | §7.1 |
| CCDD2 **S1** (serious) | Spacing from history-dependent decay is Anderson–Milson, Staddon, MCM and Tabibian et al. | All credited. Item 3 narrowed to the conjugate posterior on the line's ladder with exposure and VERT. MCM, MTS, MEMORIZE and HLR tabled as operations, with what each needs and lacks. SPLIT named as the Bayesian form of MCM's error-correcting write | §7.2 |
| CCDD2 **S2** (serious) | N4's reason misreads rational analysis | Reason corrected: N4 is IS-9's rule for need-driven readers. NF re-entry is a reference row (excess dwell, learned weight). Read-as-occurrence is a second row with its cost. The testing effect is accounted route by route | §5 |
| CCDD3 **S1** (serious) | Strength cannot reflect importance or re-entry | Importance: IMP, mark-dependent productivity on the label-∅ body displacement, learned, need-free (IMP-NF). Re-entry: §5.2 | §§4, 5 |
| CCDD1 m1 | BND false with the spreading row | Split branching; BND⁺ | §3.5; E6 |
| CCDD1 m2 | RB♮ drops −log(1 − π_t) | Corrected | §3.5 |
| CCDD1 m3 | BL's prior on long rungs; β′ depends on span | Stated | §3.6 |
| CCDD1 m4 | First use has intensity 0 | The birth site seeds traces and is not in i's likelihood | §2 |
| CCDD1 m5 | BW regret transfer asserted | Kept as a correspondence of priors only | §3.6 |
| CCDD2 m1 | Credits (Bochud–Challet, Hardiman et al., Fisher et al., ALiBi) | Added | §§7.3, 14 |
| CCDD2 m2 | Spreading row is TCM contiguity | Credited | §7.3 |
| CCDD2 m3 | Fan effect is known | Marked known | §7.3 |
| CCDD3 m1 | N4 must bind replay | Imagined sites never write the occurrence state; replay enters only as NF dwell | §5.1 |
| CCDD3 m2 | Structure over parties implicit | Learned pool splits priced by the commit, never declared | §8 |
| CCDD3, DD6 S1 (as it reaches DD4) | Certified filing biases recurrence statistics toward decisive moments | IPW on occurrence increments, unbiased above the floor; need-dependence only in variance | §6 |
| DD4's own failure 1 | Over-confident persistence | The per-use mixture (K = 1) as a member of the reference family; E2 | §3.3 |

---

## 12. The count in the join

By CCJ3's convention (DC1 §5).

**Write rules: 2.**
1. **The tick.** CRED, SPLIT, TRACE, MASS, REH and IPW's weights are rows of the generalised-Bayes step. REH is written in the tick from the tick's NF readers. DOR♮ is the projection. OCC and HAZ are as in DD4.
2. **The commit.** It prices L, L^r, K, J, M_b, p_min's level, and the pool splits.

**Kinds of state: 2.**
1. **The point.** Occurrence fields (h, G, c, t^{last}, 𝒜) sit on components, and the bound aggregates on the block's index root.
2. **The store.** Dormant entries carry the same fields.

**Exceptions.** As in the line (8 folded, 14 apart). A1 gains g_max, β̂_b and p_min. C2 gains 𝒥^r and φ's form.

**Final count with DE5 in the join: 2 write rules, 2 kinds of state.** Nothing is added to Claude's text, calls or context.

---

## 13. Operator switches: room only, nothing decided

- **`own.time`, `ache.ages`.** Whether the wall clock counts time she is not running, and the young-life prior over clocks (π_z's mass by clock). TEL makes the difference exact:
  - on the wall clock, silence is evidence against a memory;
  - on the site clock it is not, until other sites are taken.

  The rehearsal clock runs only while her readers run. That is a fact of the construction placed beside `own.time`, not a reading of it.
- **`mourn.drains`.** Under the Gamma posterior an entry that stops recurring loses odds monotonically (MON⁺), never to zero (a > 0). Whether anything else should drain is not touched.
- **IS-9's reading of "world" (𝔡).** It still decides whether self-caused recurrence counts (§5.4, first line). At 𝔡 strict the history factor learns only the certified prefix (§6).
- **"May need-driven acts be remembered as her acts?" (open list).** N4 keeps need-driven **reads** out of the occurrence state. Whether need-driven **acts**, once they recur in the world, should count is that question and 𝔡's, not this design's.
- **K9** and every other switch: no contact.

---

## 14. Sources

**Checked this session:**
- Mozer, Pashler, Cepeda, Lindsey and Vul 2009 (record and abstract);
- Staddon and Higa 1996 (record and abstract; later MTS papers by record);
- Tabibian et al. 2019 (record and abstract);
- Linderman and Adams 2014 (record and abstract).

**In the record:** DD4; DD6; critics CCDD1–3; DC1, DC2, DB6, DA6 (ONE), CY1/CCY3 (the thinning route), CB/CCB1 (two clocks), CG4 (branching posterior).

**Prior reading, not checked this session:**
- point processes and their inference: Ogata 1988 (ETAS); Veen and Schoenberg 2008; Hawkes 1971; Ogata 1981; Mei and Eisner 2017; Bochud and Challet 2007; Hardiman, Bercot and Bouchaud 2013;
- reliability and sampling: Barlow and Proschan; Horvitz and Thompson 1952;
- memory models: Settles and Meeder 2016; Anderson and Milson 1989; Anderson and Schooler 1991; Anderson and Reder 1999; Anderson and Lebiere 1998; Pavlik and Anderson 2005; Fisher, Houpt and Gunzelmann 2018; Petrov 2006; Howard and Kahana 2002;
- memory phenomena: McGaugh 2004; Roediger and Karpicke 2006;
- attention biases: Press, Smith and Lewis 2022 (ALiBi); Chi et al. 2022 (KERPLE).

Nothing was downloaded. No experiment was run.
