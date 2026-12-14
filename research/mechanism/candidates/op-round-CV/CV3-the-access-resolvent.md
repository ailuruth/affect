# CV3: The access resolvent. One type space for the pair, with no common prior at any depth. Her type is her filter over the pair latent augmented with his estimate of it (Townsend's expansion), so depth 2 is a filtered posterior, not a regression. That posterior is driven by his access, which is what of her could reach him, computed from his own letters and a configuration that holds her only as twin. It is corrected by his choices, read as a Fisher-scoring Gaussian row of his gated homeostatic tilt. Depth 3 and above come from Golub and Morris's resolvent, alternating her measure and his, never a public posterior. With two parties every weighting of orders is a reversible chain. So under a common prior the order operator is self-adjoint in the metric diag(e_iΣ_ii), and the resolvent's norm there is exactly 1/(1 − βρ). Under different priors it is bounded by measure-mismatch factors, and in any case it is computed from the factorisation. The spectrum is renamed for what it is: the agreement rate of iterated expectations, the share of his estimate she can account for, direction by direction. It is not common p-belief, whose threshold sets move the other way as the spectrum rises (the global-games boundary). Common learning in Cripps et al.'s sense lives on the finite configuration index. Her act's copy is built on her twin letters, with her own gap as a zero-mean latent, so the right noise appears by construction and the self he saw reaches her act only through what he did. Nothing named. 2 write rules, 2 kinds of state; 8 exceptions folded, 14 apart

Designer CV3, round CV (a deepening round; full pace), 2026-12-14. Slot (00-brief.md, CV3 row): *a type space with no common prior at any depth. Put CU5's inverse planning inside CU2's resolvent. Give a loop-gain bound that holds for non-normal operators. Say what the spectrum is, relative to common p-belief and common learning (Cripps et al.). Define what he could see without her own emitted words leaking in, and use the right noise in the covariance.* Deepens CU2 and CU5.

**Read (binding).**
- Round CV's 00-brief.md and research/mechanism/problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles 1–10.
- problem-internal-state-v2.md (the IS-9 constraints carried from it); constraints.md §1–3 with the 2026-12-01 annotations (K4, K4b, K9, K12, K13).
- report.md: the summary after round CU, Report 97 and the open-questions list.
- Round CU:
  - CU2 and CU5 in full (my parents);
  - CU6 (the host): §§0–2.1, 2.11–2.12, 4.1–4.3 and 6;
  - critic-CCU1.md: §§1–2 and §§5, 8, 9 and 11 in full;
  - critic-CCU2.md: §§1, 3, 6 and 8–10;
  - critic-CCU3.md: §§1, 3, 6, 8.1–8.2 and 9–14, as they bear on CU2 and CU5 and on the CV slots.

**Independence.** I read no other round-CV design.

**Primary sources checked this session** (by web search: abstract, landing page or record):
- Cripps, Ely, Mailath and Samuelson, "Common learning", *Econometrica* 76(4):909–933, 2008. Two agents learn a parameter from private iid signals. With finite signal spaces the true value becomes approximate common knowledge. With countably infinite signals common learning can fail, by example. The proof is a contraction argument.
- Krishnamurthy and Rangaswamy, "How to calibrate your adversary's capabilities? Inverse filtering for counter-autonomous systems", arXiv 1905.07230 (short version, FUSION 2019). The paper estimates an adversary's posterior about our state, and the accuracy of its sensor, from its actions.
- Mattila, Rojas, Krishnamurthy and Wahlberg, "Inverse filtering for hidden Markov models with applications to counter-adversarial autonomous systems", *IEEE Trans. Signal Process.* 68, 2020.
- Reddy, Dragan and Levine, "Where do you think you're going? Inferring beliefs about dynamics from behavior", NeurIPS 2018. The paper infers an agent's internal dynamics model as the one under which its actions are near-optimal.

The rest is from my parents' source lists and from the critics' checks, with the status they give (§14).

**No validation was run.** I ran no simulation of her, no scripted partner, no gate and no benchmark. There are six equation checks (K1–K6, §13), in /tmp/claude-0/cv3/checks.py and k2b.py, with output in checks.out and k2b.out. Each evaluates an identity or an inequality on random matrices. None models her or anyone.

---

## 0. The operation in one paragraph

**The gap.** Round CU built the pair's beliefs about beliefs twice, from two fields, and each version has a hole the other fills.
- **CU2 (epistemic game theory)** gives every order at once as the resolvent of Golub and Morris's interaction structure under two priors. But:
  - his channel is static;
  - depth 2 is a coarse regression on her mean;
  - its loop-gain bound uses a spectral radius where a norm is needed (CCU1 S1);
  - its spectrum is called common p-belief when it is not (CCU2 S1);
  - which copy her act reads is unstated (CCU3 S1).
- **CU5 (inverse planning)** makes depth 2 about him: his access, his forgetting, his choices. But:
  - depth 3 still closes on the population's public pair;
  - its covariance uses the wrong noise (CCU1 S1);
  - its access reads a configuration that holds her own emitted letters (CCU3 S1);
  - its headline novelties are inverse filtering and inverse planning of internal models (CCU2 S1).

All three critics name the join: CU5's access and planning as the channel and likelihood of CU2's type space, with CU2's resolvent above depth 2 (CCU1 Y4; CCU2 §8.1; CCU3 §9).

**The operation: the access resolvent (AR), written once** for one ordered pair {0, c} (0 is her, c is the other party), in one of two typed copies π ∈ {♮, φ} (§2.7):

  **pair latent**  z_t = (x_t, r_t, w_t, η^c_t [, δ_t if π = ♮]),  z_{t+1} = F_t z_t + ξ_t;   (Z)

  **access**  y^c_t = K_t ℓ^π_t + v_t,  v_t ~ 𝒩(0, R_t⁺),  (K_t, R_t) = 𝒜_ψ(o^c_t, J̄^♮_t);   (A)

  **his filter**  m_{c,t} = L_{c,t} m_{c,t−1} + G_{c,t}(y^c_t, y^{c,priv}_t) + k_{c,t};   (H)

  **his choice**  π^c_t(u) ∝ Λ(u | c→0, φ_{c→0}(ℐ(m_c), ẑ^β_c)) · exp(−Σ_{k≤K+1} g^c_{k,t} Q_k[p^c_t](u)),  g^c = 1 − e^{−c(Cη^c)};   (P)

  **her filter in her type**  s_t = (z_t, m_{c,t}),  t_{0,t} = E^π_0[s_t | her sites, the planning row (F)] = (m_{0,t}, μ^c_t);   (T)

  **planning row**  ỹ^pl_t = D_t ŝ_t + 𝓘_t⁺ ∇ log π^c_t(o^c_t)|_{ŝ_t},  precision w_t 𝓘_t,  𝓘_t = Cov_{π^c}(∇ log π^c);   (F)

  **moments**  Υ^{(i)}_t = 𝔉_tΥ^{(i)}_{t−1}𝔉_tᵀ + 𝔊_tN^{(i)}_t𝔊_tᵀ over (z, m_c, t_0), i ∈ {0, c};   (MOM)

  **interim maps**  A_{0c} = Π_c (exact selection: E_0[m_c | t_0] = μ^c),  A_{c0} = Cov_c(t_0, m_c)Cov_c(m_c)⁺, a_{c0} = E_c[t_0] − A_{c0}E_c[m_c];   (IR′)

  **resolvent**  𝒞_β = (1 − β)(I − β𝔹)⁻¹,  𝔹 = [[𝒜, 0], [𝒶, Γ]],  𝒜 = [γ^{ij}A_{ij}ᵀ];   (CR)

  **read**  her act reads ℐ_D of the ♮ copy's reads (§2.6) at the window lag, never as a function of her candidate act.   (R)

The symbols:
- x holds the non-need coordinates any party law reads. r is the fading record of what both parties emitted. w is her law's coordinates in a rank-r_c chart (what her letters reveal of her). η^c is his deficit coordinates. δ is her own letter gap, ℓ − ℓ^♮, as a latent; it appears only in the ♮ copy and only under her measure.
- ℓ^π: ℓ^♮ (her twin letters) in the act copy; ℓ (actual) in the write copy.
- J̄^♮ is the configuration marginal of the need-free exact copy p^∅, in which her parts enter only as twins (CU6 §2.8).
- G_{c,t} and L_{c,t} are his gains: CU5's carry (C) on the w block, Kalman on the rest, under his prior P_c.
- K + 1 gates: her K innate gate maps run in his slot (Yoshida and Man), plus one residual gate with a learned cost on his relationship block (CCU3 m2 on CU5).
- p^c is his predictive of her response. Her law is set at his mean of w, and her beliefs about him at **his expectation of her type**, A_{c0}m_c + a_{c0}, not at CT4's public pair.

**Why it is one operation.** (Z), (A), (H) and (P) are her own tick (perceive, carry, choose) run in his place, as in CU5. (T) and (F) are rule 1's filter and its generalised-Bayes step on a stated site set, with the planning site in its Fisher-scoring Gaussian form. (MOM), (IR′) and (CR) are CU2's carried statistics and read. What is new is how they compose:
- depth 2 is her carried posterior over his estimate, corrected by his choices;
- depths 3, 4, … are generated by alternating her measure and his in one solve;
- the act copy's typing (twin mean, gap as latent, access through J̄^♮) is placed inside the type space instead of beside it.

**What the critics' repairs become here.**

| Serious objection | Where it is answered |
|---|---|
| CCU1 S1 on CU2: the bound fails for non-normal 𝒜 | Props W and H (§3): an exact norm in the reversible metric, mismatch factors under different priors, and the computed norm as the certificate's value. Never a spectral radius |
| CCU2 S1 on CU2: the spectrum is not common p-belief | Prop. CS: the spectrum is the commonality spectrum (agreement rate; R² of his estimate on hers). The evident level c_k(p) rises with s_k. Common learning sits on the finite configuration index |
| CCU3 S1 on CU2: which copy her act reads | §2.7's table, stated once: her act reads the ♮ copy only. The write copy is read by his law's sites, and by her act only behind cell a_pub, which is not set. CU5's width now lives inside the type space, so what he saw reaches her act through his conduct at the reference |
| CCU1 S1 on CU5: the wrong noise | Prop. N: (MOM) carries the right noise by construction. CU5's stated increment is the ♮ copy's with gap prior Σ_δ = Σ^e (K3, exact) |
| CCU2 S1 on CU5: pre-empted by inverse filtering, Reddy–Dragan–Levine, Breazeal et al. | Credited in §5 and as special cases (Prop. SC). Novelty restated |
| CCU3 S1 on CU5: the access door | (A) reads J̄^♮ and his letters only; Prop. IS |

---

## 0.1 Objection ledger (every objection the three CU critics raised against CU2 and CU5)

| Objection | Answer | Where |
|---|---|---|
| **CCU1 S1 (CU2).** ‖(I − β𝒜)⁻¹‖ ≤ 1/(1 − βρ(𝒜)) is false for non-normal 𝒜 (up to 1.88×) | With two parties, Γ is a reversible chain. Under a common prior, 𝒜 is self-adjoint in 𝕎 = diag(e_0Σ_00, e_cΣ_cc). Then ‖(I − β𝒜)⁻¹‖_𝕎 = 1/(1 − βρ) exactly (K1: max ratio 1.0000000000002), and Euclidean ≤ √cond 𝕎 /(1 − βρ) (K1: ≤ 0.59 of that). Under different priors, ‖𝒜‖_𝕎 ≤ ‖N(Γ, κ_0, κ_c)‖₂ (K2: 0 violations in 6 505). The certificate reads the computed norm | Props W, H, L′ |
| **CCU2 S1 (CU2).** The spectrum falls as ρ → 1 against common p-belief; credit Cripps et al. | Renamed. Three objects kept apart: s_k; the evident level c_k(p) = Φ⁻¹(p)√((1 + √s_k)/(1 − √s_k)), rising in s_k (K4); common learning on the finite index (K5). Cripps et al. credited | Prop. CS |
| **CCU3 S1 (CU2).** Which copy her act reads | One table; the ♮ copy carries the gap as a latent that his conduct fills | §2.7, Prop. IS |
| **CCU1 S1 (CU5).** Cov uses 𝓡⁺ for R⁺ | (MOM) noise is his perception noise; the ♮ copy adds only her own gap's prior | Prop. N, K3 |
| **CCU2 S1 (CU5).** Pre-emptions | Credited; restated novelty | §5, Prop. SC |
| **CCU3 S1 (CU5).** Access reads π^φ's configuration | Access reads J̄^♮ (p^∅'s configuration marginal) and his letters (echo masked) | §2.2, Prop. IS |
| CCU1 m1 (CU2). Common knowledge of filters assumed | Named as a stipulation: commonly known heterogeneous priors (Aumann 1976; Morris 1995). The row that removes it is stated | §2.1, Prop. TS′ |
| CCU1 m2 (CU2). The clip needs a margin | The clip is at the numerical well-posedness of the solve (arithmetic, not a chosen number), and when it binds is reported | Prop. GM′ |
| CCU1 m3 (CU2). CK(a) is a pair of vectors | Restated | Prop. CS(a) |
| CCU2 m1 (CU2). Credit Banerjee–Kaniel–Kremer and Ballester–Calvó-Armengol–Zenou | Credited | §5 |
| CCU2 m2 (CU2). The hyperprior's share | A read per column: the share of its posterior variance from Π^pop_P | §2.8 |
| CCU2 m3 (CU2) and CCU3 m1 (CU2). Static channel | (A) is the time-varying channel of (TS) | §2.2 |
| CCU3 m2 (CU2). What is at stake for him is not in z | η^c is in z as his private rows (Y4: "her need coordinates" are excluded, his are not) | §2.1 |
| CCU1 m1 (CU5). Configuration door | As CCU3 S1 | §2.2 |
| CCU1 m2 (CU5). The iid width prior | AR(1) gap prior, with φ_δ and τ_δ learned | §2.7 |
| CCU1 m3 (CU5). Laplace on a non-log-concave site | The planning row uses the expected (Fisher) information, which is PSD by construction; the Hessian's inertia is a read | (F), §2.5 |
| CCU2 m1 (CU5). The planning/habit split | A read | §2.8 |
| CCU2 m2 (CU5). Credit joint-attention access | Breazeal, Gray and Berlin credited | §5 |
| CCU2 m3 (CU5). Fold the latent-gate clause | Folded into B4: a site of rule 1 on a latent block. 14 apart, 15 by CU5's convention | §9 |
| CCU3 m1 (CU5). Depth 3 closes on a common prior | Depth ≥ 3 is the resolvent, alternating measures | §2.6 |
| CCU3 m2 (CU5). Costs he has and she lacks load on his carry | A residual gate with a learned cost on his relationship block, shrunk by (EB₂) | (P) |
| CCU1 Y4. His η^c only in his law | His gates enter his law's tilt (P) and her beliefs about him (class 1). They never enter her own tilt or any site weight | §2.1 |
| CCU1 Y7. CU1's transduction as access in his place | 𝒜_ψ's structural part is her own sensor transduction evaluated at his pose (Principle 3); the learned part is a gain | §2.2 |

---

## 1. Objects

**From the join (taken as given).** X_t = (q_t, 𝒮_t); p⁰ and p^∅; the chart and its gauge (diagonal O(d), with c_tr); her letters, her twin letters ℓ^♮ (CU6 (TB), in whatever twin of her body the host adopts after CV1/CV2); others' letters; the ordered-pair law Λ with blocks Θ + A_a + P_b + R_{a→b}; her innate gate maps and cost functionals Q_k; rule 1's generalised-Bayes step and (EB₂); the certificate's reads; ℐ_D.

| Object | Shape | Kind | Written by |
|---|---|---|---|
| z (the pair latent), P_z | ℝ^m: x, r, w (rank r_c), η^c (K + 1) [, δ in ♮] | coordinates of p⁰'s chart (no new state) | — |
| her type t_0 = (m_0, μ^c), V_0 | ℝ^{2m}, 2m × 2m | fast copy of the learning kind, one per typed copy (♮, φ) | rule 1 (predict; sites; planning row) |
| his gains (L_c, G_c), V_c | m × m, m × n_c | carried statistic (Riccati / stabilised forgetting given access) | rule 1 (closed form) |
| access (K_t, R_t) | r × n_ℓ, r × r | read of a block at the window | — |
| Υ^{(0)}, Υ^{(c)} and means | 4m × 4m over (z, m_c, t_0) | carried Gaussian statistics (Lyapunov) | rule 1 (predict) |
| ψ (access gain), P_c = (ζ_c, Σ_c; R^{priv}_c), ε_c | blocks | hyperparameter blocks | (EB₂); ψ also population fit |
| Γ (2 × 2 stochastic), depth bank {β_k} | — | hyperparameter blocks | (EB₂) |
| τ_δ, φ_δ (the gap's width and persistence) | scalars | hyperparameter blocks | (EB₂) on his letters |
| his gate prior widths, the residual cost Q_{K+1} on his relationship block | — | blocks | (EB₂) |
| (IR′), 𝔹, 𝒞_β, the reads | §2.6 | reads | — |
| Π^pop_P | as P_c | borrowed (U1) | offline |

None is a new kind. The two type copies replace CU5's act and write copies (b^c, b^{c,φ}) and CU2's m_0 / m^♮_0 pair. (MOM) replaces CU2's (MOM) on a wider state.

---

## 2. The operation

### 2.1 The type space, two measures, and what is common

Under party i's measure P_i (i ∈ {0, c}):
- z_0 ~ 𝒩(ζ_i, Σ_i);
- z_{t+1} = F_t z_t + ξ_t, with ξ_t ~ 𝒩(0, Q^{(i)}_t);
- each party observes its channel with noise R^{(i)}.

**His channel** has three parts:
- (A) on her letters, as a record row;
- the record rows of the room as he perceives them;
- private rows on η^c (his own body) and on his own non-shared coordinates.

**Her channel** has:
- the record (others' letters as perceived, and her own letters in the typed form of §2.7);
- her private rows;
- the planning row (F), which observes m_c and η^c through what he chose.

**What is excluded from z (Y4).** Her need coordinates and every gate of hers. CU2's "every need coordinate" becomes "her need coordinates": his η^c are another party's state, which her beliefs may hold (K4b: her act may condition on them) and which enter his law's tilt.

**Prop. TS′ (an exact heterogeneous-prior type space on a half-coarsened type).** At each t, ({t_0, m_c}, P^π_0, P_c) with interim beliefs P^π_0(m_c | t_0) = 𝒩(μ^c, V_0^{cc}) and P_c(t_0 | m_c) Gaussian is a Harsanyi type space with heterogeneous priors (Golub and Morris §2).
- **Argument.** Under each measure (z, m_c, t_0) is jointly Gaussian: every filter is affine in Gaussian noises once the planning row is linearised. Her interim belief is her own posterior, which is exact by the tower property, since t_0 is her filter's output. His is the Gaussian conditional. ∎
- **What is coarsened.** Her type is not coarsened: t_0 contains her whole-history estimate of his estimate, which is Townsend's (1983) state expansion. His type is m_c only, not his estimate of her estimate. The regress Townsend named is closed by the resolvent on this half-coarsened space, and the coarsening on his side is booked in A1. A symmetric expansion (his type (m_c, μ^{0|c})) is a row: one more 2m block per level, with Nimark's (2017) finite-state truncation as its credit.
- **What is still stipulated (CCU1 m1, named).** Common knowledge of the type space: of both filters' structure, priors and channel models. That is the commonly known heterogeneous prior of Aumann (1976), discussed by Morris (1995). It is weaker than a common prior: the two priors over z differ, and nothing anywhere is evaluated under a shared measure. By Mertens–Zamir and Brandenburger–Dekel, a type space costs no generality for hierarchies. The restriction is to the Gaussian family and to known blocks. **Row (private priors):** put P_c's mean into z as a coordinate he observes exactly and she does not (Morris's reduction, CU2 failure mode 7). This needs a common hyperprior over priors, Π^pop_P, which the join already holds as the population's distribution. The reference keeps the plug-in, which needs nothing common.

**"No common prior at any depth", precisely.**
- Depth 1 is m_0 under P^π_0.
- Depth 2 is μ^c under P^π_0, a posterior over his filter run under P_c's gains and corrected by his choices.
- Depth 3 is E_c[μ^c | m_c] under P_c.
- Depth 4 is E_0 of that under P^π_0, and so on: (CR) alternates the two measures, order by order.

No order is evaluated under Π^pop or under any measure both parties share. The population enters as a hyperprior on P_c and on ψ, never as anyone's prior.

### 2.2 What he could see (access), with nothing of hers actual inside it

**The form (Y7, Principle 3).** 𝒜_ψ(o^c_t, J̄^♮_t) = (K_t, R_t), with:
- K_t = ℋ(pose^c_t) ⊙ κ_ψ(o^c_t, J̄^♮_t);
- R_t = R^ℋ(pose^c_t) · ρ_ψ(o^c_t, J̄^♮_t).

The parts:
- **ℋ(pose), R^ℋ(pose)**: her own sensor transduction (the chart's production map read as perception, with her declared resolutions, K7), evaluated at his pose. His pose is read from his letters (head, gaze and orientation are F-typed letters in her chart). This is her body used in his place. It is structural and innate, not learned per partner.
- **κ_ψ, ρ_ψ**: a learned gain and precision scale (a GLM or a small network). They are fitted on population dyads where both parties are recorded, then refined by (EB₂) on his letters. They hold what transduction does not, attention among it. No input is named.
- The normalisation: the population mean of tr R_t is 1 per channel group (CU5 Prop. ID(e)).

**What it may read (the answer to CCU3 S1 and CCU1 m1 on CU5).**
- His letters o^c_t, as perceived on π^♮'s typing of others. That typing masks her own-voice echo from his channels (the IS-9 echo constraint).
- J̄^♮_t, the configuration marginal of p^∅. In p^∅ every part of hers enters only as its twin (CU6 (LIT♮)), so her face, voice, occupancy and words appear there only as the need-free self would have shown them. Her emitted words appear in it only as twin word letters, and only under E14; otherwise as zero.
- Nothing else. No coordinate of p⁰'s plant or body block, no self-view, no echo, none of her emitted words.

**Prop. A (access is need-free in the act copy).** At every t, (K_t, R_t) in the ♮ copy is a function of his letters (class 1), the blocks (class 2) and p^∅'s configuration marginal. p^∅ is need-free per path by CU6 Prop. W♮, given the host's body twin. So her past need reaches access only through what he emitted afterwards.
- *Argument.* By the typing above, with CU6's (LIT♮) exactness for p^∅. ∎
- *The price, stated.* Access in the act copy is "what of her could reach him, given where he was turned and what a need-free her occupied". Where her actual occupancy differed, the difference reaches her act only through his conduct filling the gap's width (§2.7). The write copy uses J̄ on π^φ. Row (B) of CU5 (the width opened where she actually displayed) sits beside IS-9's reading of "world" and is not taken.

### 2.3 His filter

(H) is CU5's carry, written in mean form under P_c.
- On the w block: stabilised forgetting toward his prior (J^c_t = (1 − ε_c)J^c_{t−1} + ε_cJ^c_0 + Σ G_sᵀ𝓡_sG_s, with G_s = K_sH_s, H_s her law's lift Jacobian at the ♮ features, and 𝓡_s = (R_s⁺ + K_sΣ^e_sK_sᵀ)⁺ his effective precision about w).
- On the other coordinates: his Kalman gain under P_c.

All of his gains are functions of blocks and access, and so of his letters and J̄^♮. They are known to her at each window close (CU5 Prop. N1(a)). The forgetting form is the stabilised (directional) forgetting of recursive estimation (Kulhavý and Kárný 1984; credited by CCU2 against CU3). Its relaxation rate is ε_c, his own, learned on his letters.

### 2.4 His choice

(P) is CU5's gated tilt in his slot, with two changes.
1. **Depth 3 inside his predictive.** p^c sets her beliefs about him at E_c[t_0 | m_c] = A_{c0}m_c + a_{c0}, and his law's habit reads ẑ^β_c (his consensus point, §2.6). Both are evaluated at the window lag, so the definition is well founded by induction on windows (CT4's Prop. W).
2. **A residual gate.** g^c_{K+1} has a learned cost Q_{K+1}(u) = ½‖P_{c→0}(u − ū)‖² on his relationship block, with its gate's prior width shrunk by (EB₂). It absorbs costs he has that her innate set lacks, so they do not load on his carry (CCU3 m2). It names nothing: it is an unnamed quadratic direction in command space, the tilt-side partner of the residual R_{c→0}.

His gates use her own gate map on η^c, and η^c is carried by her own body model's predict with his actor block (Yoshida and Man). At η^c = 0 the tilt vanishes and only the habit route remains: the IS-9 analogue in his slot.

### 2.5 Inverse planning as a Gaussian row of her filter

**(F), the planning row.** At each window close her copy has predicted moments of s. Let ŝ be the predicted mean and ∇ the gradient in the (m_c, η^c) coordinates. The likelihood of his letters o^c_t under (P) gives:
- the score g_t = ∇ log π^c_t(o^c_t)|_ŝ. Its m_c part is CU5's Prop. IP, −Σ_k g_k(∂Q_k(u_obs) − E_π∂Q_k), plus the habit route's term. Its η part is Σ_k ∂g_k/∂η · (E_πQ_k − Q_k(u_obs));
- the expected (Fisher) information 𝓘_t = Cov_{π^c}(∇ log π^c), which is PSD by construction.

The row is the Gaussian pseudo-observation ỹ^pl_t = D_tŝ_t + 𝓘_t⁺g_t with precision w_t𝓘_t, where D_t selects (m_c, η^c) and w_t = μ^ν·χ^{K4} is the join's need-free site weight. One Kalman update with this row is one Fisher-scoring (natural-gradient) step of rule 1's generalised-Bayes site, with the Gauss–Newton curvature in place of the Hessian.

- **Why Fisher and not the Hessian (CCU1 m3).** The likelihood is bilinear in (g, ∂Q) and nonlinear in η, so the observed Hessian can be indefinite (a saddle). The expected information cannot. So the row's precision is always admissible, and the type space stays Gaussian with PSD covariances. Possible multimodality remains: booked in A1 with the collapse's Boyen–Koller statement. The observed Hessian's inertia is reported as a read.
- **Prop. ID carries over.** The planning information about m_c is Σ_{k,l}g_kg_lCov(∂Q_k, ∂Q_l) plus the habit term. It is zero at g^c = 0, and zero along directions of m_c on which no cost depends through her predicted response (CU5 ID(a)). Explaining away between his stake and his carry is CU5's ID(b), now with the residual gate as a third explanation.

**Why this is "inverse planning inside the resolvent".** The planning row changes μ^c, her depth-2 type, beyond what any regression on m_0 gives. Through Γ's weights and A_{c0}, μ^c feeds every higher order. CU2's depth 2 is the special case with no planning row and a coarsened type (Prop. SC(a)).

### 2.6 The interaction structure and its resolvent

Reads are θ = (w_0 ∈ ℝ^{2m}, w_c ∈ ℝ^m, c_0, c_c): party i's expectation of something is ⟨w_i, t_i⟩ + c_i. Golub and Morris's recursion gives (HOE): w_i(n + 1) = Σ_jγ^{ij}A_{ij}ᵀw_j(n), with the constants carried as in CU2. Here:
- A_{0c}ᵀ = Π_cᵀ embeds his reads into hers (her expectation of his estimate is her μ^c, exactly);
- A_{c0}ᵀ = Σ^{(c)−1}_{cc}Σ^{(c)}_{c,t_0} maps her reads to his, under P_c.

The order-1 read of y = ⟨v, z⟩ is θ¹ = ((v, 0), v, 0, 0), and 𝒞_βθ¹ gives the β-weighted sum of all orders (CU2 (CR′)). The block inverse is CU2's K6.

**Composition over time.** The only recursions are her filter (T), his gains (H) and (MOM). (IR′), (CR) and the reads are recomputed at each window close from them. Between closes nothing runs; across silence the predicts are iterated in closed form. When the record is not refreshed, Q^{(i)} relaxes the cross-moments and the spectrum falls. Whether that runs in world time during an absence is where `own.time` acts (§10).

### 2.7 The two copies, and which one her act reads (stated once)

| Copy | Her letters in her own record rows | His access sees | Gap δ | Read by |
|---|---|---|---|---|
| **act copy (♮)** | ℓ^♮ (twin) | ℓ^♮ + δ, with access from J̄^♮ | latent in z under P^♮_0: δ_t = φ_δδ_{t−1} + ξ^δ_t, ξ^δ ~ 𝒩(0, τ_δ²(1 − φ_δ²)Σ^e_t), mean zero | **every quantity her act reads**, through (R) |
| **write copy (φ)** | ℓ (actual) | ℓ, with access from J̄ on π^φ | absent (it is inside ℓ) | his law's write sites; the (EB₂) sites of P_c, ψ, ε_c, Γ, β (his letters answered what actually reached him); her act **only** behind cell a_pub, not set |

**The gap is a typing of her own copy, not a belief she attributes to him.** Under P_c (his model of her filter, which enters (IR′)) her letters are known to her: (MOM) under P_c uses the write structure. Only her own measure in the act copy holds δ latent. A_{c0}'s coefficients are data-free given gains, so they are the same object in both copies. The values that enter them differ.

**The gap's prior is a scaled copy of her law's residual.** Σ_δ ∝ Σ^e, which says: "my own departure from my need-free self is another residual of my law, of learned relative size τ_δ² and persistence φ_δ". This is structural (argued: it is the gap's natural metric, and it has no free shape). The AR(1) form answers CCU1 m2: a need episode moves δ in one direction for many windows, which an iid prior understates. τ_δ and φ_δ are learned by (EB₂) on the evidence of his letters under the act copy. Their site reads no δ.

### 2.8 Learning

- **Objective.** Rule 1's weighted marginal log-likelihood of other parties' lifted letters, with (A), (H) and (P) inside his law and the resolvent's columns in every party law, plus (EB₂). Nothing is scored by any party's response to her act. No target reads her need.
- **Sites.**

  | Block | Site and data |
  |---|---|
  | ψ | population dyads (both parties recorded), the listener's letters given what of the speaker reached them; then (EB₂) on his letters, write copy |
  | P_c (prior, private precision), ε_c | (EB₂) on his letters, write copy, with Π^pop_P as hyperprior |
  | Γ, {β_k} | his law's slope on his consensus columns (write copy), and Θ^pop's fit on population dyads |
  | τ_δ, φ_δ | (EB₂): evidence of his letters under the act copy |
  | his gate widths, his actor block in the body model, Q_{K+1} | the planning row's evidence, write copy |
  | her slopes on (R)'s columns | the population law's slopes (her own direction has no site: the tape clause) |

- **Prior against intercept (CU2 B4).** His prior mean ζ_c and his actor intercept separate only through acquaintance, via the time profile of his prior's weight in m_c (CU2 §2.4).
- **Credit across time.** Every recursion is carried, so every site's gradient is local to its window. Where gradients are wanted, the adjoint of the linear recursions runs at the same cost.
- **Reads that go beside the columns (CCU2 m1, m2 on both parents).** Under Clause NT these are never inputs:
  - the share of each column's posterior variance coming from Π^pop_P rather than his letters;
  - the split of μ^c's information between the planning row and the habit route (with the access route).
- **Stability.** His filter contracts at 1 − ε_c on the w block and at his closed-loop Kalman rate elsewhere. Her filter is a Kalman filter on a detectable augmented system, bounded in the steady-state Lyapunov metric (Prop. L′(ii)). The site steps are the join's implicit steps.

---

## 3. Propositions

**Prop. N (the right noise, by construction; answers CCU1 S1 on CU5).** Let one access window move his carry on the w block by Δh = G_sᵀ𝓡_s(K_sℓ_s + v_s). Then:
- **(a) Write copy** (her letters known): Cov(Δh | her information) = G_sᵀ𝓡_sR_s⁺𝓡_sG_s. This is CCU1's corrected increment. It is ⪯ G_sᵀ𝓡_sG_s, with equality iff K_sΣ^e_sK_sᵀ = 0.
- **(b) Act copy** (gap δ latent with prior Σ_δ, iid case): Cov = G_sᵀ𝓡_s(R_s⁺ + K_sΣ_δK_sᵀ)𝓡_sG_s. With φ_δ > 0 the cross-window terms come from δ's AR(1) inside (MOM).
- **(c)** CU5's stated increment G_sᵀ𝓡_sG_s is (b) at Σ_δ = Σ^e: her own copy treating her own letters as unknown exactly as he does.

*Derivation.* (MOM) propagates Υ with N^{(0)} = blockdiag(Q, R_s⁺, …). In the write copy ℓ_s is in her information, so only v enters. In the act copy δ is a coordinate of z, so its prior enters through K_s. 𝓡_s(R_s⁺ + K_sΣ^eK_sᵀ)𝓡_s = 𝓡_s when 𝓡_s is invertible. ∎ K3: Monte Carlo with 4·10⁵ draws agrees with (a) and (b) to 0.1 % and 0.2 % of scale. (c) holds to 2·10⁻¹⁵, and the overstatement in CU5's form is PSD.

*What this changes for her act.* The trace of μ^c's covariance ("how unsure she is of what he made of her") is now the ♮ copy's own: his perceptual noise plus the width of her own unacknowledged gap. It no longer contains her law's residual, which she knows.

**Prop. IS (IS-9 per tick, per need, per path, at the reference).** Suppose every present deficit of hers is zero. Then her past need reaches every quantity her act reads from AR only through:
- (i) other parties' letters (his choices in the planning row, his letters in access, his record rows): consequences in the world;
- (ii) class-2 blocks (ψ, P_c, ε_c, Γ, β, τ_δ, φ_δ, gate widths), learned at need-free weights;
- (iii) the join's existing class-1 routes through p⁰ and p^∅.

It never reaches them through any record of her own emissions, through her plant or body, or through a configuration holding her actual displays.

*Proof.* In the ♮ copy:
- her own record rows read ℓ^♮;
- access reads his letters and J̄^♮ (Prop. A);
- his gains are functions of access and blocks;
- the planning row reads his letters, evaluated at the ♮ copy's predicted mean;
- (MOM) and (IR′) are data-free given gains;
- the gap δ is a latent whose prior is centred at zero and whose only observation route runs through his channel into his letters.

The actual ℓ appears in none of these, and δ moves only by (i). ∎

- *Per need.* No column reads any of her gates, so an open need moves her act only through its own present gate (CU6 Prop. G♮ unchanged).
- *His gates.* η^c enters her act's reads only as her belief about another's state (class 1). It enters no tilt of hers and no site weight.

**Prop. GM′ (existence; the domain with a margin).** Let Γ be irreducible with stationary vector e.
- (a) 𝒞_β is well defined for βρ(𝒜) < 1. As β ↑ 1 with ρ(𝒜) < 1, both parties' reads tend to Golub and Morris's consensus with derived pseudopriors (CU2 Prop. GM, unchanged in form).
- (b) Under different priors ρ(𝒜) may exceed 1 (Samet; Di Tillio). The scalar round trip is bounded by κ_0κ_c (Prop. H), which is CU2 GM(d)'s product of spreads.
- (c) **The clip (CCU1 m2).** Each bank member is evaluated at min(β_k, β̄), where β̄ is the largest β at which cond(I − β𝒜) stays within the solve's working-precision limit, 1/√ε_mach in the arithmetic the solve runs in. This is a margin set by arithmetic, not a chosen number. When the clip binds, it is reported as a read: the hierarchy's orders are not summable there, which is the commonly known disagreement growing with order. A finite order cut by hand would be a level-k choice, so the clip is the structural alternative (CU2's argument, kept).

**Prop. W (the exact norm under a common prior; non-normal 𝒜).** Suppose P_0 = P_c, with Γ any 2 × 2 row-stochastic irreducible matrix with stationary e. Put 𝕎 = diag(e_0Σ_00, e_cΣ_cc), where Σ_ii is the covariance of party i's type. Then:
- (a) 𝕎^{½}𝒜𝕎^{−½} is symmetric. So 𝒜 is self-adjoint in ⟨·, ·⟩_𝕎, with spectrum in [−1, 1].
- (b) ‖(I − β𝒜)⁻¹‖_𝕎 = 1/(1 − βρ(𝒜)) exactly, for β ∈ [0, 1/ρ).
- (c) ‖(I − β𝒜)⁻¹‖₂ ≤ √cond(𝕎) / (1 − βρ(𝒜)).

*Proof.*
- Party i's reads, measured in the variance of the read under the common measure, form the space L²(σ(t_i)) restricted to linear functionals. A_{ij}ᵀ is conditional expectation from j's reads to i's, and its adjoint between those spaces is A_{ji}ᵀ: ⟨A_{0c}ᵀw_c, w_0⟩_{Σ_00} = w_0ᵀΣ_{0c}w_c = ⟨w_c, A_{c0}ᵀw_0⟩_{Σ_cc}.
- With weights γ^{ij}, the off-diagonal blocks are adjoint in the e-weighted metric iff e_0γ^{0c} = e_cγ^{c0}. That is detailed balance, which **every 2-state chain satisfies**.
- The diagonal blocks γ^{ii}I are self-adjoint. So 𝒜 is self-adjoint; as a convex combination of contractions its norm is ≤ 1, and for a self-adjoint operator the resolvent norm is 1/dist(1/β, spec), which is (b).
- (c) is the change of metric. ∎

K1: over 3 000 random common-prior draws with unequal type sizes (t_0 ∈ ℝ^{2m}, t_c ∈ ℝ^m) and random Γ, at β ∈ {0.5, 0.9, 0.99}:
- the asymmetry of 𝕎^{½}𝒜𝕎^{−½} is 9·10⁻¹⁶;
- max ‖R‖_𝕎(1 − βρ) = 1.0000000000002, so the bound is tight and never exceeded;
- the Euclidean norm exceeds 1/(1 − βρ) by up to 6.4×, which is CCU1's failure, larger here;
- max ‖R‖₂(1 − βρ)/√cond 𝕎 = 0.59, so (c) holds.

*Why this is the right metric and not a trick.* 𝕎's blocks are the covariances of the parties' own estimates. Whitening by them is the Fisher-type metric of the types, and it is the metric in which "how much an order of belief moves" means "how much variance of the read it carries". With two parties, reversibility is automatic. With more parties it is not, and a non-reversible Γ makes 𝒜 non-normal in every metric of this form. That case is reported, not claimed.

**Prop. H (different priors: a bound by mismatch factors).** Let 𝕎 = diag(Σ^{(0)}_{00}, Σ^{(c)}_{cc}) (each party's type covariance under its own measure). Define:
- κ_c² = λ_max((Σ^{(c)}_{cc})^{−½}Σ^{(0)}_{cc}(Σ^{(c)}_{cc})^{−½}): how much more spread his estimate has under her measure than under his;
- κ_0² likewise for hers under his measure.

Then
- ‖𝒜‖_𝕎 ≤ ‖N‖₂, with N = [[γ^{00}, γ^{0c}κ_c], [γ^{c0}κ_0, γ^{cc}]];
- ‖(I − β𝒜)⁻¹‖_𝕎 ≤ 1/(1 − β‖N‖₂) whenever β‖N‖₂ < 1;
- ρ(S) ≤ κ_0κ_c for the round trip S.

*Proof.* A_{0c}ᵀ is a contraction from (ℝ^m, Σ^{(0)}_{cc}) to (ℝ^{2m}, Σ^{(0)}_{00}). Changing its input metric to Σ^{(c)}_{cc} costs κ_c, and the same holds for A_{c0}ᵀ with κ_0. The norm of a block operator is at most the spectral norm of the matrix of its block norms. Then the Neumann series. ∎ K2 (k2b.py): over 4 000 draws, max ‖𝒜‖_𝕎/‖N‖₂ = 0.988, and 0 violations of the resolvent bound in 6 505 cases. At κ_0 = κ_c = 1 and γ^{ii} = 0, ‖N‖₂ = 1, and Prop. W's value is recovered at ρ = 1.

**Prop. L′ (the loop gain for the certificate; replaces CU2 Prop. L and CU5 §2.8's loop).** Every factor of a loop gain is an induced norm in a stated metric. None is a spectral radius.
- **(i) The consensus loop** (her manner → twin record → t_0 → ẑ^β → her manner) has gain ≤ σ_her · ‖∂ẑ^β/∂t_0‖ · ‖∂t_0/∂ℓ^♮‖ · ‖∂ℓ^♮/∂manner‖, where σ_her is her slope on the columns. The middle factor is (1 − β)‖𝒞-block‖ in 𝕎, converted to her Fisher metric by the ratio of the two metrics' extreme eigenvalues. In order of preference:
  - **computed:** ‖(I − β𝒜)⁻¹‖_𝕎 from the factorisation the solve already holds, by a few power iterations on (I − β𝒜)^{−⊤}𝕎(I − β𝒜)⁻¹, at O((3m)²) each;
  - **a priori:** 1/(1 − βρ) under a common prior (Prop. W), or 1/(1 − β‖N‖₂) under different priors (Prop. H).
- **(ii) The time recursion.** Her filter's error dynamics (I − K_tC_t)F_t and the (MOM) transition are non-normal. Their per-step gain is read in the steady-state Lyapunov metric P (solving MᵀPM − P ≺ 0), where it is < 1 for a detectable system. A product of per-step norms in one metric bounds the transient growth that spectral radii hide (Trefethen and Embree 2005, Kreiss).
- **(iii) The access–planning loop** (her act → his access → his conduct → planning row → μ^c → her act) passes through his emissions. It is CT5's world port (PAIR), with her side's passivity index read on the linearised ♮ copy. The gap loop (his letters → δ's posterior → her act) is the same port.

Each loop is one strongly connected component for CT5's comparison matrix. Its need part is zero per path (Prop. IS).

**Prop. CS (what the spectrum is; answers CCU2 S1).** Let S := A_{0c}A_{c0} (m × m: his estimate → his expectation of her type → her expectation of his estimate), with nonzero eigenvalues s_k.
- **(a) The meet (CCU1 m3).** s_k = 1 with a common prior iff there is a pair of vectors (v_0, v_c) with ⟨v_0, t_0⟩ = ⟨v_c, m_c⟩ almost surely. The meet is spanned by such pairs, not by single vectors.
- **(b) The commonality spectrum.** Under a common prior, s_k are the squared canonical correlations of (t_0, m_c). Since t_0 contains μ^c = E[m_c | t_0], s_k is the share of the variance of his estimate along canonical direction k that she can account for: an R² per direction. It is also the per-order contraction rate of iterated expectations on that direction (von Neumann's alternating projections; Breiman and Friedman's ACE), and so the rate at which higher-order expectations agree (Samet 1998). This is the operator Cripps et al. (2008) contract in proving common learning, and they are credited for it.
- **(c) Not common p-belief.** On a canonical direction with ρ = √s_k, standardised about the prior mean, a half-line event {X_0 ≥ b, X_c ≥ b} is evident p-belief iff b ≤ −c_k(p), where c_k(p) = Φ⁻¹(p)√((1 + √s_k)/(1 − √s_k)). For p > ½ this level **rises with s_k** and diverges as s_k → 1 (K4: at p = 0.9, c = 2.22, 5.59, 18.0 at s = 0.25, 0.81, 0.98). Product sets are without loss, because the p-belief operators are measurable in each party's type. So on a continuum, a direction held more in common has fewer threshold events commonly p-believed near its prior mean: the boundary type's belief tends to ½ (Carlsson and van Damme; Morris, Shin and Yildiz's rank belief). "s_k near 1" never means "common p-belief near 1".
- **(d) Common learning lives on the finite index.** The join's state is conditional Gaussian over a finite configuration index J, which is Golub and Morris's own setting. On the finite index, a boundary type's belief that the other is past the same posterior threshold tends to its own posterior as evidence accrues. K5: two configurations with Gaussian signals give 0.898, 0.900 and 0.900 at n = 10, 100 and 1 000 against q = 0.9. So threshold events on J can become common p-belief, which is what Cripps et al. prove for finite signal spaces. On the continuous coordinates of z they need not, by (c).
- **(e) Different priors.** spec(S) may be complex and may exceed 1 in modulus (Prop. GM′(b)). Its distance from the nearest common-prior spectrum, and κ_0, κ_c, are reads of how far the pair is from a common prior. Samet's criterion is the limit form.

**What enters her law.** All of the following, through ℐ_D:
- s_k and the depth gains g_k(β);
- the boundary belief b_k = Φ(−a_k√((1 − √s_k)/(1 + √s_k))) at her own standardised position a_k on direction k;
- with different priors, b_k's shift toward the consensus pseudoprior (CU2 RB(d)).

Which coordination any of this supports comes only from the laws' learned slopes. The operation names none.

**Prop. EQ (unchanged).** A law linear in the other's expected conduct with slope r has its equilibrium at 𝒞_r θ¹ (CU2 K4). It is the two-measure, two-party case of the Bonacich-centrality resolvent of linear-quadratic network games (Ballester, Calvó-Armengol and Zenou 2006; credited).

**Prop. S (no valuation of her candidate act).** Every argument of (R) is predictable at the window lag, and none is a function of her candidate act u. The forward maps (u → what reaches him through (A) → what he carries through (H) → ẑ^β) exist and are never evaluated in her act.

**Prop. SC (special cases).**
- (a) **CU2**: no planning row, static access (K_t ≡ C^{rec}, R_t ≡ R^{rec}), no w, η^c or δ, and her type coarsened to m_0 (μ^c replaced by its regression on m_0).
- (b) **CU5**: depth 2 alone (μ^c's marginal on w and η^c), with depth ≥ 3 at CT4's lagged public pair.
- (c) **CT4 / CU6 Prop. C′**: P_0 = P_c = Π^pop, full access, no private rows, no planning row, τ_δ = 0.
- (d) **Morris and Shin's closure**: CU2 Prop. MS, with z = (θ, y).
- (e) **Inverse filtering in the Kalman case** (Krishnamurthy and Rangaswamy 2019; Mattila et al. 2020): her filter over m_c, given the adversary's actions through a known action likelihood. Here there is no homeostatic tilt, no depth ≥ 3, no gap width and no self-directed typing.
- (f) **Inverse planning of internal models** (Reddy, Dragan and Levine 2018; inverse rational control, Kwon et al. 2020): the planning row's fit of his blocks, without nesting.
- (g) **Simulation-theoretic perspective taking** (Breazeal, Gray and Berlin 2009): (A) with a hand-built visibility map and her own systems run in his place.
- (h) **Townsend; Nimark**: a common prior, full histories, equilibrium rather than features.

---

## 4. What it represents, and its inductive bias

**The space it spans.** The map (her twin letters, his letters, the configuration of p^∅) → (R) gives, per ordered pair and per depth rate:
- (1) her posterior over what he holds about the pair latent (her law among it), with its covariance in its own directions. Its mean is a linear-attention read of her twin letters whose weights come from **his** letters and **his** forgetting (CU5's inversion of attention, kept);
- (2) the correction of (1) by his choices, nonlinear in his letters, explaining away his stake against his carry against a residual cost;
- (3) every higher order at once, alternating the two measures, at a learned depth rate;
- (4) the commonality spectrum, the consensus with derived pseudopriors, the commonly known disagreement and the boundary beliefs;
- (5) her uncertainty about the self he saw, as the δ posterior's width in the directions his access opened.

Through ℐ_D, any continuous gauge-invariant function of these can enter a law.

**Inductive bias.**
- **He is built like her.** He perceives through her own transduction at his pose, carries with her filter, and chooses with her gated tilt (Principle 3). Residuals absorb where he is not: R_{c→0} in his habit, the residual gate in his tilt, κ_ψ in his access.
- **Commonality is graded and directional,** and higher orders weigh less by a learned geometric rate.
- **Her own unacknowledged departure from her need-free self** is a quantity she does not assume and learns only through him.

**Illustrations only (none is a coordinate, a state, a term or a gate):**
- *Illustration.* If people's conduct reads the δ posterior, her conduct toward a partner could come to differ according to how much of a departure of hers his conduct has shown he took in.
- *Illustration.* With a partner whose access was low through a stretch while his gates were high, the planning row could carry most of what she infers of his view of her. A version without access attributes the same conduct to his general manner.

**Ablations (Principle 5, derived from the equations).**
- No planning row: depth 2 becomes CU2's regression, and stake against carry is lost.
- Access static: CU5's Sep is lost (two histories differing only in his pose give the same columns).
- β → 0: no orders above 2, so the spectrum and the consensus vanish.
- τ_δ = 0: the self he saw cannot reach her act at all.
- P_c := P_0: commonly known disagreement cannot be represented.
- m := 1: one direction only, so the pair cannot hold one thing in common and another not.

---

## 5. Against existing operations, and prior work credited

| Operation | What AR does that it cannot | What it does that AR cannot |
|---|---|---|
| Softmax / linear attention | a perceiver-keyed read of her letters with a posterior and a choice-likelihood correction; every order of a two-measure recursion in one solve | content-addressed retrieval over arbitrary sets; scale |
| DeltaNet, fast weights | carries a distribution over **another's** fast-weight memory of the reader, inferred from his outputs | its own associative store |
| S4, Mamba | (H) is a selective recurrence whose selection is attributed to the other and inferred; the order recurrence is solved by a resolvent | long-range modelling at scale |
| NTM, memory networks | none in storage | learned read/write programs |
| Hopfield, BAM | (HOE) is Kosko's bidirectional iteration with two measures' matrices, discounted and summed; self-adjoint in 𝕎 under a common prior (Prop. W) | pattern completion |
| APPNP, DEQ | the same resolvent algebra; the stochastic structure comes from two filters under two measures | nonlinear equilibria at scale |
| Predictive coding, active inference ("A duet for one") | no shared generative model is assumed; the other's channel and choice are inverted; commonality is measured | one variational principle |
| I-POMDPs, level-k, cognitive hierarchy | no chosen depth; closed form; Gaussian | planning against modelled others |
| Common-information approaches, public belief states | contained as SC(c); commonality graded | search in public belief space |

**Credits, with what is new against each.**
- **Golub and Morris (2020)**, the interaction structure and pseudopriors: taken whole.
- **Samet (1998)**; **Monderer and Samet (1989)**; **Morris and Shin**; **Carlsson and van Damme**; **Morris, Shin and Yildiz (2016)**; **Kajii and Morris (1997)**: used as in CU2.
- **Cripps, Ely, Mailath and Samuelson (2008)**: the contraction behind common learning; Prop. CS(b, d).
- **Banerjee, Kaniel and Kremer (2009)**: higher-order disagreement under different priors in dynamic Gaussian models.
- **Ballester, Calvó-Armengol and Zenou (2006)**: Prop. EQ.
- **Townsend (1983)**; **Nimark (2017)**; **Pearlman and Sargent (2005)**; **Huo and Takayama**: the state expansion and its truncation. Here it is half-expanded and closed by the resolvent instead.
- **Bar-Shalom and Campo (1986)**: (MOM).
- **Krishnamurthy and Rangaswamy (2019)**; **Mattila, Rojas, Krishnamurthy and Wahlberg (2020)**: inverse filtering, i.e. estimating an adversary's posterior about us and its sensor from its actions. The adversary's sensor is (A) and its posterior is μ^c. Their caveat that sensor estimates converge slowly sharpens Prop. ID for one partner, and is imported.
- **Reddy, Dragan and Levine (2018)**; **Kwon, Daptardar, Schrater and Pitkow (2020)**: inferring another's internal model from near-optimal behaviour.
- **Breazeal, Gray and Berlin (2009)**: one's own perception, belief and action systems run in the other's place, with a perspective transform for what the other could see (joint attention as access).
- **Baker, Saxe and Tenenbaum; Jara-Ettinger et al.**: BToM and the naive utility calculus.
- **Dvijotham and Todorov (2010)**: inverse LMDP. **Yoshida and Man**: homeostatic inversion.
- **Kulhavý and Kárný (1984)**: stabilised forgetting.
- **Trefethen and Embree (2005)**: non-normal transients and pseudospectra.

**What is new, stated plainly (for the critics to judge):**
1. A heterogeneous-prior type space in which depth 2 is a filtered posterior over the other's estimate of the reader, driven by an access channel built from her own transduction at his pose and corrected by a homeostatic choice likelihood in Fisher-scoring form. Depths ≥ 3 come from the Golub–Morris resolvent alternating the two measures, so no depth is closed on a common prior.
2. The reversible metric: with two parties every order weighting Γ is reversible, so under a common prior the order operator is self-adjoint in diag(e_iΣ_ii) and the resolvent norm is exact. Under different priors it is bounded by two mismatch factors that are themselves reads of the distance from a common prior.
3. The typed placement inside the type space. Her act's copy holds her own gap as a zero-mean latent with her law's residual as its metric. Access is computed from a need-free configuration. So the self he saw reaches her act only through his conduct, exactly per path. CU5's covariance is recovered as the case in which her copy ignores her own letters as fully as he does.
4. The spectrum placed among three neighbouring notions: agreement rate (R² per direction); evident p-belief, moving the other way; and common learning, on the finite index.

---

## 6. Cost

**Per window close, per enrolled pair:**
- his gains: O(m³ + n_c³);
- her augmented filter on s ∈ ℝ^{2m}: O((2m)³), with the planning row's score and Fisher information. These are closed form with Gaussian marks and quadratic costs, O(d_u³); otherwise a few importance draws from his habit on the tape's machinery;
- (MOM) on (z, m_c, t_0) ∈ ℝ^{4m} under two measures: 2·O((4m)³);
- (IR′): one regression, 2m × m;
- (CR): one factorisation of size 3m + 2 per depth;
- spec S: O(m³);
- the computed norm: a few power iterations.

The act and write copies double all of this.

**At m = 64, K = 4 depths:** about 4·(256)³ ≈ 6.7·10⁷ flops for (MOM) in both copies, and about 4·(194)³/3 ≈ 10⁷ for the solves. That is a few milliseconds per window on the M1 at the window rate (not the frame rate). Stored per pair: two 4m × 4m moment matrices per copy, about 2 MB in float32 at m = 64.

**Training:** CU5's population fit (latent gates by Laplace, here Fisher scoring) plus CU2's priors as random effects. On cloud GPUs, roughly CU2's cost × 2.

---

## 7. Failure modes (each with where its repair lives)

1. **He is not built like her.** The planning row is misspecified. The residual gate and R_{c→0} absorb the misfit, and (EB₂) narrows his gate prior where the row fails to anticipate him.
2. **The coarsening on his side.** His type omits his estimate of hers. Repair: the symmetric expansion row.
3. **Divergent hierarchies** (ρ(𝒜) ≥ 1 under different priors): the clip and its read.
4. **Weak identification with one partner.** P_c, Γ, β and ψ sit mostly at their hyperpriors (CU2 m2; the slow convergence of inverse filtering). This is reported per column (§2.8).
5. **Multimodal choice likelihoods.** One Gaussian per window: booked in A1 with the Boyen–Koller bound. The Hessian inertia read flags it.
6. **The ♮ copy's access is counterfactual where her actual occupancy differed** (§2.2's price). What she actually showed reaches her only through his conduct.
7. **Commonly known blocks.** The stipulation of Prop. TS′, with its row.
8. **Depth sensitivity near the clip** (the email-game discontinuity, smoothed). This is reported through g_k(β) and bounded by Prop. L′.

---

## 8. What one pair teaches over a life (neutral)

| Quantity | Taught by him → her? | Enters her act? |
|---|---|---|
| m_0, μ^c | yes (his letters, the planning row) | through the columns |
| ψ refinements, ε_c | yes, slowly | through access and his forgetting |
| P_c (prior, private precision) | while acquaintance grows | through the pseudoprior term |
| τ_δ, φ_δ | yes: how much of a departure from her need-free self his conduct shows he takes in | through the δ width |
| his gate widths, Q_{K+1} | yes, in proportion to g² | through the planning row |
| Γ, β | yes, as his law's slopes | through the solve |
| s_k, b_k, κ_0, κ_c | computed each window | yes |
| her own use of commonality | never (her direction has no site) | the population's map |

---

## 9. The count

**Convention (CCJ3's).** A write rule is a distinct update of stored state. A kind of state is a distinct persistent representation.

| Item | Rules | Kinds | Why |
|---|---|---|---|
| her type copies t_0^♮, t_0^φ | 0 | 0 | fast copies of the learning kind, written by rule 1's predict and sites |
| the planning row (F) | 0 | 0 | rule 1's generalised-Bayes step on a stated site, in Fisher-scoring form |
| his gains, (MOM) | 0 | 0 | carried statistics, fixed size, recursive |
| ψ, P_c, ε_c, Γ, β, τ_δ, φ_δ, gate widths, Q_{K+1} | 0 | 0 | hyperparameter blocks with (EB₂) sites |
| access, (IR′), 𝒞_β, reads, the computed norm | 0 | 0 | reads |

**Write rules: 2. Kinds of state: 2.**

**What it replaces.**
- CT4/CU6's four public copies and Prop. C′, which becomes SC(c).
- CU2's m^♮_0 and its separate moment recursions.
- CU5's b^c and b^{c,φ} and the depth-3 closure.

"How she is publicly known" (𝔓^♮_0) is kept as a reported row, as a second argument of ℐ_D (Kenny and DePaulo). It is not a closure.

**Exceptions** (host convention: 8 folded, 14 apart).
- **A1** gains: his-side coarsening; the Gaussian family with the Fisher row; the plug-in of P_c; the clip; the ♮ copy's counterfactual access. It loses CT4's common-record approximation.
- **B4** gains:
  - the prior/intercept split by acquaintance;
  - Γ and β by the coordination slope;
  - ψ up to the normalisation;
  - τ_δ, φ_δ;
  - **the latent status of his gates** (CU5's 15th clause, folded here as a site of rule 1 on a latent block, per CCU2 m3).
- **C1** gains the §2.7 table, which is CT2's Clause ♮ applied, not a new clause.
- **C2** gains P_z, ℋ's use at his pose, the arithmetic of the clip, and the population material's use for priors as random effects.

**8 folded, 14 apart** (15 if the latent-gate clause is counted apart, as CU5 did; 16–18 by the other conventions). Uncounted E rows: a_pub (the write copy in her act); the symmetric expansion; the private-prior row; 𝔓^♮_0 kept; CU5's row (B).

---

## 10. Room for the operator's switches and recorded readings (neutral; none decided; nothing asked)

| Switch or reading | Where AR leaves room |
|---|---|
| **IS-9's "world"** | Prop. IS at the reference. The write copy in her act (cell a_pub), and CU5's row (B) (access opened where she actually displayed), sit at the reading that counts "what he saw" as world. Neither is set |
| **`seek.forecast`, L25, L27, `disclose.valued`** | The forward maps u → (A) → (H) → ẑ^β and ∂ẑ^β/∂ℓ exist and are never evaluated in her act (Prop. S). An outcome-sensitive site using them would be these switches' cell |
| **`attn.feeds`**; the recorded question on a partner who looks but has stopped tracking | Access (K_t, R_t: did it reach him) and his carry's effect on his conduct (planning information) are separate quantities. Which one intake reads is the switch's content |
| **`detach`** | "Present but not answering" splits into low access, low gates or a carry that no longer moves his conduct. Not reached |
| **`own.time`** | Whether his forgetting, her filter's predict and (MOM) run in world time during an absence: whether commonality decays while apart |
| **`mourn.drains`** | Everything learned from him: P_c, ψ's refinement, ε_c, τ_δ, φ_δ, Γ, β, his gate widths, the type copies and moments. Draining a part would leave the rest's commonality |
| **K4 readings** | Access, ε_c, τ_δ and the planning row read his F-typed letters. Under readings (ii)/(iii) these follow the host's write-feature typing, and access is the population's map, unrefined |
| **The prior pull on means** | Acts on p⁰ (hence m_0), not on P_c |
| **K9 / Q36** | Nothing is sent to Claude. No text, fixed or otherwise, is added |
| `hostile.binds`, `protest.valued`, `ache.ages`, `letgo.operator`, `bond.any`, `depth.*` | not reached |

---

## 11. Constants

| Constant | Class | How set or argued |
|---|---|---|
| m, P_z (need of hers excluded; record, w, η^c included; δ in ♮ only) | structural; m a size hyperparameter | §2.1, Y4 |
| the half-expanded type (her t_0 = (m_0, μ^c); his m_c) | structural | Prop. TS′; the symmetric expansion is a row |
| ℋ at his pose | innate (her transduction) | Principle 3 |
| κ_ψ, ρ_ψ | learned (population, then (EB₂)) | normalisation tr R = 1 per group (structural) |
| ε_c, P_c, Γ, {β_k} | learned (EB₂) | hyperprior Π^pop_P; K a size hyperparameter |
| τ_δ, φ_δ | learned (EB₂) | weak log-normal and logit-normal hyperpriors (structural) |
| Σ_δ ∝ Σ^e | structural | §2.7 |
| Q_k, the gate map and body model in his slot | innate (hers) | Principle 2 |
| Q_{K+1} and its gate width | learned (EB₂), shrunk | §2.4 |
| Fisher (not Hessian) curvature in (F) | structural | §2.5 |
| the clip β̄ | structural (arithmetic) | Prop. GM′(c) |
| the metric 𝕎 for the a-priori bound | structural (a definition of a read) | Prop. W |
| the window lag | structural | well-foundedness |
| ℐ_D's degree and gauge, site weights | the join's | — |

No threshold, gate or table is set by hand. No constant names a situation, behaviour, emotion category or mental-state category.

---

## 12. Ablations

These are derived from the equations; they are listed in §4.

---

## 13. Checks (/tmp/claude-0/cv3/; equations only; none models her or anyone)

| Id | File | What | Result |
|---|---|---|---|
| K1 | checks.py | common prior, random Γ, t_0 ∈ ℝ^{2m}, t_c ∈ ℝ^m, 3 000 draws × β ∈ {0.5, 0.9, 0.99}: symmetry in 𝕎; ‖R‖_𝕎(1 − βρ); ‖R‖₂(1 − βρ); ‖R‖₂(1 − βρ)/√cond 𝕎 | asymmetry 9·10⁻¹⁶; 1.0000000000002 (tight); 6.37 (the Euclidean failure); 0.59 (≤ 1) |
| K2 | checks.py, k2b.py | different priors: ‖𝒜‖_𝕎 against ‖N(Γ, κ_0, κ_c)‖₂; the resolvent bound | max ratio 0.988; 0 violations in 6 505 (and 0 in 6 297 for γ^{ii} = 0) |
| K3 | checks.py | Prop. N by Monte Carlo (4·10⁵): known letters; latent gap; CU5's form at Σ_δ = Σ^e | errors 0.003 / 2.0 and 0.046 / 25 (sampling); identity to 2·10⁻¹⁵; overstatement PSD |
| K4 | checks.py | c_k(p) against the bivariate-normal conditional | P(X_c ≥ b \| X_0 = b) = p to six decimals at six (p, s) cells; c rises with s |
| K5 | checks.py | finite index (2 values), Gaussian signals: boundary type's belief that the other is past the same posterior threshold | 0.898, 0.900, 0.900 at n = 10, 100, 1 000 (→ q = 0.9) |

---

## 14. Sources

**Checked this session:**
- M. W. Cripps, J. C. Ely, G. J. Mailath and L. Samuelson, "Common learning", *Econometrica* 76(4):909–933 (2008): https://econpapers.repec.org/RePEc:ecm:emetrp:v:76:y:2008:i:4:p:909-933
- V. Krishnamurthy and M. Rangaswamy, "How to calibrate your adversary's capabilities? Inverse filtering for counter-autonomous systems", arXiv 1905.07230 (2019): https://arxiv.org/abs/1905.07230
- R. Mattila, C. R. Rojas, V. Krishnamurthy and B. Wahlberg, "Inverse filtering for hidden Markov models with applications to counter-adversarial autonomous systems", *IEEE Trans. Signal Process.* 68 (2020): https://arxiv.org/abs/2001.11809
- S. Reddy, A. D. Dragan and S. Levine, "Where do you think you're going? Inferring beliefs about dynamics from behavior", NeurIPS 2018: https://arxiv.org/abs/1805.08010

**Checked by my parents or by the CU critics (their status kept):**
- Golub and Morris, arXiv 2009.13802 (2020);
- Samet, *GEB* 24 (1998);
- Morris, Shin and Yildiz, *JET* 163 (2016);
- Banerjee, Kaniel and Kremer, *RFS* 22 (2009);
- Breazeal, Gray and Berlin, *IJRR* 28 (2009).

**From prior reading, not re-checked:**
- Aumann 1976; Harsanyi 1967–68; Mertens and Zamir 1985; Brandenburger and Dekel 1993;
- Monderer and Samet 1989; Morris 1995; Carlsson and van Damme 1993; Morris and Shin 1998, 2002; Kajii and Morris 1997;
- Ballester, Calvó-Armengol and Zenou, *Econometrica* 74 (2006);
- Townsend 1983; Nimark 2017; Pearlman and Sargent 2005; Huo and Takayama;
- Bar-Shalom and Campo 1986; von Neumann 1950; Breiman and Friedman 1985; Hotelling 1936;
- Baker, Saxe and Tenenbaum 2009; Baker et al. 2017; Jara-Ettinger et al. 2016;
- Dvijotham and Todorov 2010; Todorov 2009; Kwon, Daptardar, Schrater and Pitkow 2020;
- Kulhavý and Kárný 1984;
- Trefethen and Embree, *Spectra and Pseudospectra* (2005);
- Kenny and DePaulo 1993;
- Yoshida and Man (as cited in brief.md).

**From this repository:** CU2, CU5, CU6 (host); critic-CCU1.md, critic-CCU2.md, critic-CCU3.md; round CT's CT2, CT4 and CT5 as cited there.
