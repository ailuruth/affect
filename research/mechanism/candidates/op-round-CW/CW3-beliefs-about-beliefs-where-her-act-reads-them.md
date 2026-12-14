# CW3: Beliefs about beliefs where her act reads them. The access resolvent of CV3 is rebuilt so that the copy her act reads is a type space in its own right: the type space of the need-free reader, whose information never contained her own letter gap. Both interim maps of that copy are computed under that copy's own laws. Under a common prior the order operator of the act copy is then self-adjoint in the type-covariance metric and its resolvent norm is exact (the known self-adjointness of random-scan Gibbs operators, credited). The gap's prior is the lift of her body program's own dynamics, so no learned block measures how far need moved her. For any number of parties, with an order weighting that is a softmax over the parties present and need not be reversible, the order operator is a contraction under a common prior and its resolvent is bounded by its numerical abscissa, which is the spectral radius of the same operator under the additive reversibilisation of the weighting. Under different priors the bound uses whitened block norms; it is stated honestly where it reaches 1 (always, if the blocks are bounded by contraction; on the meet, where it is a neutral direction; and under large prior mismatch, where the orders genuinely amplify and the depth rate is learned inside the summable domain). Nothing named. 2 write rules, 2 kinds of state; 8 exceptions folded, 14 apart

Designer CW3, round CW (a deepening round; full pace), 2026-12-14. Slot (00-brief.md, CW3 row): *Beliefs about beliefs in the copy her act reads. CV3's higher-order part must reach the act. No block may measure how far need moved her. State the bound honestly when ‖N‖ ≥ 1. Extend to more than two parties without naming any. Credit Townsend, Golub–Morris and the known Gibbs self-adjointness.* Deepens CV3.

**Read (binding).**
- Round CW's 00-brief.md; research/mechanism/problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles 1–10.
- problem-internal-state-v2.md (the constraints carried from IS-9); constraints.md §1–3 with the 2026-12-01 annotations (K4, K4b, K9, K10, K12, K13).
- report.md: the summary after round CV, Report 98 and the open-questions list.
- Round CV: CV3 in full (my parent); CV1 (the host) in the sections that carry the operation, the pair column (§2.7), the act (§2.8), the wire (§2.9) and the count (§6); critic-CCV1.md, critic-CCV2.md and critic-CCV3.md in the sections on CV3, their cross-cutting findings, joins, counts and proposed CW slots.

**Independence.** I read no other round-CW design.

**Primary sources checked this session** (by web search: record or landing page):
- J. A. Fill, "Eigenvalue bounds on convergence to stationarity for nonreversible Markov chains, with an application to the exclusion process", *Ann. Appl. Probab.* 1(1):62–87, 1991. Bounds for a non-reversible chain through a reversible matrix built from the chain and its time reversal (the multiplicative reversiblization P*P).
- J. S. Liu, W. H. Wong and A. Kong, "Covariance structure and convergence rate of the Gibbs sampler with various scans", *J. R. Stat. Soc. B* 57(1):157–169, 1995. (One listing gives "Correlation structure" in the title; volume and pages agree.)

The rest is from my parent's and the CV critics' source lists, with the status they give (§13).

**No validation was run.** No simulation of her, no scripted partner, no gate, no benchmark. There are five equation checks (K1–K5, §12), in /tmp/claude-0/cw3/checks.py and tight.py, with output in checks.out and tight.out. Each evaluates an identity or inequality on random matrices. None models her or anyone.

---

## 0. The operation in one paragraph

**What round CV left.** CV3 built one heterogeneous-prior type space per ordered pair: Townsend's half-expansion at depth 2, a Fisher-scoring row of the other's gated choice correcting it, and Golub and Morris's resolvent above. Its three critics found:
- the exact norm never reached the copy her act reads, because that copy's two interim maps came from two different joint laws, and the fallback bound (Prop. H) was never below 1 (CCV1 S1);
- the reversible metric is the known self-adjointness of random-scan Gibbs operators (CCV2 S1);
- the gap's width τ_δ and persistence φ_δ were learned blocks whose estimand is the need gap itself, zero in a never-needy life, and her act read them at zero deficit (CCV3 S1);
- more than two parties were unstated, and there the weighting is not reversible (CCV1, CCV2, CCV3 slots).

**The operation: the twin-reader resolvent (TR), written once** over the parties present 𝒫_t = {0} ∪ 𝒪_t (0 is her; 𝒪_t are the other parties to whom the split attributes letters in the window), in one of two typed copies π ∈ {♮, φ}:

  **group latent**  z_t = (x_t, r_t, w_t, (η^c_t)_{c∈𝒪_t} [, d_t if π = ♮]),  z_{t+1} = F_t z_t + ξ_t;   (Z)

  **gap (♮ only)**  δ_t = J_Y d_t,  d_{t+1} = F_x d_t + F_u ν_t,  ν_t ~ 𝒩(0, Σ^u_hab);   (G)

  **access, any ordered pair a→b**  y^{a→b}_t = K^{a→b}_t ℓ^{a,π}_t + v_t,  (K, R)^{a→b}_t = 𝒜_ψ(o^b_t, pose^b_t, J̄^♮_t);   (A)

  **each party's filter**  m_{b,t} = L_{b,t} m_{b,t−1} + Σ_{a≠b} G^{a→b}_t y^{a→b}_t + G^{priv}_{b,t} y^{b,priv}_t + k_{b,t};   (H)

  **each party's choice**  π^c_t(u) ∝ Λ(u | c, φ_c(ℐ(m_c), ẑ^β_c)) · exp(−Σ_{k≤K+1} g^c_{k,t} Q_k[p^c_t](u)),  g^c = 1 − e^{−c(Cη^c)};   (P)

  **her type in copy π**  t^π_0 = E^π_0[(z, (m_c)_{c∈𝒪}) | her sites in copy π, the planning rows (F)] = (m^π_0, (μ^{c,π})_{c∈𝒪});   (T)

  **planning row, per c**  ỹ^{pl,c}_t = D^c ŝ_t + 𝓘^{c+}_t ∇ log π^c_t(o^c_t)|_{ŝ_t},  precision w_t 𝓘^c_t;   (F)

  **moments in copy π, under each measure P_i**  Υ^{(i,π)}_t = 𝔉^π_t Υ^{(i,π)}_{t−1} 𝔉^{π⊤}_t + 𝔊^π_t N^{(i,π)}_t 𝔊^{π⊤}_t;   (MOM)

  **interim maps in copy π**  A^π_{ij} = Cov^π_{P_i}(t_j, t_i) Cov^π_{P_i}(t_i)⁺, both from copy π's moments;   (IR♮)

  **order weighting**  γ^{ij}_t = exp(a_{ij}) / Σ_{k∈𝒫_t} exp(a_{ik});   (Γ)

  **resolvent**  𝒞^π = (1 − β)(I − β𝔹^π)⁻¹,  𝔹^π = [[𝒜^π, 0], [𝒶^π, Γ_t]],  𝒜^π = [γ^{ij}A^{π⊤}_{ij}],  β = β̃ / max(1, ‖𝒜^π‖_{𝕎_e});   (CR)

  **read**  her act reads ℐ_D of copy ♮'s reads (§2.8) at the window lag, never as a function of her candidate act.   (R)

The symbols:
- x holds the non-need coordinates any party law reads; r is the fading record of what the parties emitted; w is her law's coordinates in a rank-r_c chart; η^c is party c's deficit coordinates. Her own need coordinates and gates are never in z.
- d is the gap's carrier in her body program's state space, present only in the ♮ copy; δ = J_Y d is the gap in letter space. F_x, F_u and J_Y are the Jacobians of her declared body program (CV2's program, the host's generator 𝔊) at the twin run's state. Σ^u_hab is the dispersion of her need-free first proposal (the chain draw's habit), on command rows; on letter rows the program does not produce (word letters), (G) reduces to δ_t iid with covariance Σ^e (CU5's and CCV3's form).
- ℓ^{a,π}: for a = 0 (her), ℓ^♮ in copy ♮ and actual ℓ in copy φ. For a ≠ 0, party a's letters as perceived. In copy ♮, every party's access to her sees ℓ^♮ + δ.
- J̄^♮ is the configuration marginal of the need-free exact copy p^∅, under the host's repaired split (§2.4).
- 𝕎_e = diag(e_i Σ^{(i,π)}_{ii}) over i ∈ 𝒫_t, with e the stationary vector of Γ_t and Σ^{(i,π)}_{ii} party i's type covariance under its own measure in copy π.
- β̃ ∈ [0, 1) is the learned depth rate (one per bank member); ‖𝒜^π‖_{𝕎_e} is computed from the factorisation the solve holds.

**Why it is one operation.** (Z), (A), (H) and (P) are her own tick (perceive, carry, choose) run in each other party's place (Principle 3; Yoshida and Man). (T) and (F) are rule 1's filter and its generalised-Bayes step. (MOM), (IR♮) and (CR) are carried statistics and a read. (Γ) is a softmax over the parties present, so the order operator's weights are an attention over parties with learned logits. What is new against CV3 is how the copies close:
- each copy is a type space whose two (or n) interim maps come from one joint law, so the act copy's higher orders are computed, bounded and read in the act copy itself;
- the gap is a latent whose prior is her program's own propagation of her need-free command spread, with no scale or persistence learned;
- the order operator for any number of parties is bounded through its additive reversibilisation, and the bound's honest failures are each given a meaning.

---

## 0.1 Objection ledger (every objection the three CV critics raised against CV3)

| Objection | Answer | Where |
|---|---|---|
| **CCV1 S1 (serious).** The act copy mixes A_{0c} (her act-copy law, δ latent) with A_{c0} (his write-copy law). Σ_cc differs, so Prop. W fails there (whitened asymmetry 0.02); Prop. H's N ≥ Γ entrywise, so ‖N‖₂ ≥ 1 always and the a priori bound never certifies | (i) Each copy's interim maps are computed from that copy's own moments under each measure (IR♮). The act copy is the type space of the need-free reader (Prop. TS♮), so under a common prior Prop. W holds there exactly (Prop. W♮; K1). (ii) Prop. H is replaced by whitened block norms and the numerical abscissa (Prop. H̃). (iii) Why ‖N‖ ≥ 1 for contraction-bounded blocks is proved, and every case where the true bound reaches 1 is named and given its treatment (Prop. ONE). (iv) The mismatch between copies, κ^{♮φ}, is a read for the record, with no column in her act | §2.2, Props TS♮, W♮, H̃, ONE |
| **CCV2 S1 (serious).** The reversible metric is the random-scan Gibbs operator's self-adjointness (Liu–Wong–Kong; Amit; Roberts–Sahu; Samet's chain on types) | Credited in full. Novelty restated: that metric used as the certificate's metric for the copy a need-typed act reads; the n-party bound by additive reversibilisation of the order weighting; the honest map of where the bound is 1 | Prop. W♮, §5 |
| **CCV3 S1 (serious).** τ_δ, φ_δ are learned blocks whose estimand is the need gap; zero in a never-needy life, nonzero in a needy one; her act reads them at zero deficit | Removed. The gap's prior (G) is her body program's own linearised propagation of her need-free command spread: structural, with no learned scale or persistence. A block test is adopted and every block of TR is audited against it | §2.3, Prop. NB |
| CCV1 m1. The arithmetic clip makes reads depend on float format | Removed. β = β̃/max(1, ‖𝒜‖): the learned depth rate lives in the summable domain by construction. No margin constant | (CR), Prop. ONE(d) |
| CCV1 m2. "Type space" in the act copy: she treats δ, which she knows, as latent | The act copy is the type space of a reader whose information never held δ: the twin reader. TS′ holds for the write copy as before | Prop. TS♮ |
| CCV1 m3. Prop. A cites CU6's leaking twin | Restated relative to the host's repaired split (CV2's invariant projection), with the occlusion corner listed among Prop. IS♮'s routes | §2.4, Prop. IS♮ |
| CCV2 m1. Credits: Fahrmeir–Kaufmann, Fahrmeir, Ollivier; Feingold–Varga | Credited | §5 |
| CCV2 m2. Cripps et al. need finite signals; CS(d) cited beyond its theorem | CS(d) is now a conjecture supported by an example, with the theorem's scope stated | Prop. CS |
| CCV2 m3. Say the join takes (T) and Props W/H, with NN as fallback | Stated: the join's pair column is TR; CV6's NN is Prop. H̃'s norm form; the abscissa form is tighter | §8 |
| CCV3 m1. Mental-state glosses on coordinates | Removed: "the gap latent", "the act copy's depth-2 width" | throughout |
| CCV3 m2. Little of him learned in her life; state when hyperprior shares fall below one half | A formula per column for the windows of contact needed, at K10's scale, as a prediction of the reads | Prop. ID-K |
| Slots (CCV1, CCV2, CCV3): the symmetric expansion priced; three or more parties; what one partner identifies | Priced (§2.7); the n-party operation (§2.6, Prop. NA); Prop. ID-K | |

---

## 1. Objects

**From the join (taken as given).** X_t = (q_t, 𝒮_t); p⁰ and p^∅; the chart and its gauge; her letters and twin letters ℓ^♮; others' letters; her body program 𝔊 and its twin run x^♮ (CV2's program twin, adopted by the host); the split with its typing; the ordered-pair law Λ with blocks Θ + A_a + P_b + R_{a→b}; her innate gate maps and cost functionals Q_k; rule 1's generalised-Bayes step and (EB₂); the certificate's reads; ℐ_D.

| Object | Shape | Kind | Written by |
|---|---|---|---|
| z (group latent), P_z | ℝ^m, m grows by the η^c rows of the parties present [, d in ♮] | coordinates of p⁰'s chart (no new state) | — |
| her type t^π_0 = (m^π_0, (μ^{c,π})_c), V^π_0 | ℝ^{m(1+|𝒪|)} | fast copy of the learning kind, one per typed copy | rule 1 (predict; sites; planning rows) |
| each party's gains (L_b, G^{a→b}), V_b | blocks | carried statistics (Riccati with stabilised forgetting, given access) | rule 1 (closed form) |
| access (K, R)^{a→b} | per ordered pair | read at the window | — |
| Υ^{(i,π)} and means | over (z, (m_b)_b, t^π_0), per measure i, per copy π | carried Gaussian statistics | rule 1 (predict) |
| ψ (access gain), P_b = (ζ_b, Σ_b; R^{priv}_b), ε_b | per party | hyperparameter blocks | (EB₂); ψ also population fit |
| a_{ij} (order logits), β̃ bank | per ordered pair; per bank member | hyperparameter blocks | (EB₂) |
| gate widths, Q_{K+1} per party | per party | blocks | (EB₂) |
| gap prior (F_x, F_u, J_Y, Σ^u_hab) | — | **not a block**: Jacobians of the declared program, and the habit's dispersion already in the join | — |
| (IR♮), 𝔹^π, 𝒞^π, ‖𝒜^π‖, ω^π, spectra, reads | — | reads | — |
| Π^pop_P, Π^pop_a | as P_b, a_{ij} | borrowed (U1) | offline |

Nothing here is a new kind. τ_δ and φ_δ, which CV3 learned, are gone.

---

## 2. The operation

### 2.1 Parties, without names

A party is an index the split attributes letters to (class 1). 𝒫_t holds her and every party with attributed letters inside the record's horizon. A party leaving the record keeps its blocks (P_b, ψ refinements, logits); its rows in z and its filter run predict-only, and it leaves Γ_t's support when its record weight falls below the record's own fading (the record r's coordinate for it reaches the predict's floor; no threshold is chosen, because r's fading is the join's). Nothing in the operation distinguishes one party from another except their blocks and their letters.

Each ordered pair a→b has its own access (A). The map 𝒜_ψ is one map for every pair: her own transduction ℋ evaluated at the perceiver b's pose (read from b's letters), times a learned gain κ_ψ of b's letters and the configuration. So "what of a could reach b" is her body used in b's place, as in CV3, now for pairs that do not include her.

### 2.2 Two typed copies, each a closed type space

**The failure CCV1 found.** CV3's act copy held δ latent under her measure but took A_{c0} from the write structure, so the act copy's interim maps were the regressions of two different joint laws. No metric made that operator self-adjoint.

**The repair.** Each copy π is a complete specification of a joint law of (z, (m_b)_b, t^π_0) under each party's measure P_i, and (IR♮) computes every interim map of copy π from copy π's moments.
- **Copy ♮ (the act copy).** Her own sites read ℓ^♮. Every other party's access to her sees ℓ^♮ + δ, with δ a coordinate of z distributed by (G) under *every* party's measure in this copy. Her type t^♮_0 is the posterior of a reader whose sites are ℓ^♮, other parties' letters and J̄^♮.
- **Copy φ (the write copy).** Her sites read actual ℓ; others' access sees ℓ; there is no δ.

Under P_c in copy ♮, party c's expectation of her act-copy type, E^♮_c[t^♮_0 | m_c], is "c's expectation of what the need-free reader of the record holds", computed from the copy-♮ joint law under P_c. This is the object the act needs: its higher orders are the higher orders of the need-free reader's hierarchy, and every one of them is computed in one copy.

**Prop. TS♮ (the act copy is a type space; answers CCV1 m2).** For each t and π, ({t^π_i}_{i∈𝒫_t}, (P_i)_i) with interim beliefs the Gaussian conditionals of copy π's joint law under P_i is a Harsanyi type space with heterogeneous priors (Golub and Morris §2). In copy ♮ the type t^♮_0 is the type of the need-free reader, whose information never contained δ. So her interim belief in copy ♮ is exactly that reader's posterior by the tower property, and nothing she "knows" is treated as unknown: the reader of copy ♮ is not her, it is the twin she acts from.
- *Argument.* Under each P_i, copy π's (z, m, t^π_0) is jointly Gaussian (every filter is affine in Gaussian noises once each planning row is linearised). t^♮_0 is a measurable function of the copy-♮ reader's sites. ∎
- *Stipulated, named (as CV3).* Common knowledge of the type space's structure: the commonly known heterogeneous priors of Aumann (1976) and Morris (1995). The private-prior row stays a row.

**The read the act no longer touches.** CCV1 asked for the mismatch κ_c(τ_δ) as a read. With (G) structural the analogue is κ^{♮φ}_c = λ_max((Σ^{φ}_{cc})^{−½} Σ^{♮}_{cc} (Σ^{φ}_{cc})^{−½})^{½}, the spread of c's estimate in the act copy against the write copy. In a Gaussian filter covariances are data-free given gains, but the write copy's gains are computed from the actual configuration, which holds her need-shaped occupancy. So κ^{♮φ} is reported for the record and has **no column in her act** (Clause NT). It is the size, in metric terms, of what cell a_pub would add.

### 2.3 The gap, with no block that measures need (answers CCV3 S1)

**The test (CCV3 §8.1's sentence, adopted).** A block is class 2 only if its estimand is defined, and its sites are weighted, as in a never-needy life with the same world.

**What fails the test in CV3.** τ_δ's estimand is the size of the departures need produced; in a never-needy life it is zero. φ_δ is their persistence; in a never-needy life it is undefined.

**The gap's prior, structural (G).** The gap is a difference of two runs of one declared program: δ = Y(x^•) − Y(x^♮). Linearised at the twin run's state, its carrier d evolves by the program's own transition F_x, driven through F_u by a command difference. The prior for that command difference is taken as the dispersion of her need-free first proposal, Σ^u_hab: "a departure of the size her need-free proposals already vary by, carried by her body as her body carries any command". Every ingredient is defined in a never-needy life:
- F_x, F_u, J_Y are Jacobians of the declared program (CV2: the box consumes its output, so it is a program, not a model). They are not learned and contain no need.
- Σ^u_hab is the spread of the chain draw, a quantity of her need-free habit, learned by the join's existing need-free sites (its estimand exists without need: a never-needy self also varies).
- On letter rows the program does not produce (word letters), (G) reduces to iid δ with covariance Σ^e, the residual of her law. That is CCV3's repair; it is CU5's covariance by Prop. N(c).

**Why this is argued, not chosen.** The gap's metric has to be fixed by something other than evidence of the gap, or it becomes a memory of need. The only gap-free objects that know how a command difference becomes a letter difference are the program's Jacobians; the only gap-free scale for a command difference is the spread of commands that occur anyway. Persistence comes from the program's own time constants, so CCU1's objection to an iid prior (a departure lasts many windows) is met without a learned φ_δ.

**What still moves.** The posterior mean of d (hence of δ) in copy ♮ is updated only by other parties' letters through their access: consequences in the world (class 1). At every-need satiation, her act reads μ^{c,♮} and its covariance. The covariance is now a deterministic function of access, gains and the structural prior; the mean moves only through what the others did.

**Prop. NB (no need-gap block).** Every learned block of TR passes the test:

| Block | Estimand in a never-needy life | Sites and weights |
|---|---|---|
| ψ (κ_ψ, ρ_ψ) | how a perceiver's letters depend on what reached them: defined | population dyads; then (EB₂) on each party's letters in the write copy, at the join's need-free site weight |
| P_b, ε_b | each party's prior, private precision, forgetting: defined | as ψ |
| a_{ij}, β̃ | the slopes of party laws on the consensus columns: defined | each party's law; population fit |
| gate widths, Q_{K+1}, per party | each party's own stakes: defined (their needs, not hers) | the planning rows, write copy |
| Σ^u_hab (the join's) | the spread of her need-free proposal: defined | the join's need-free habit site |

*On sampling.* The write-copy sites of ψ, P_b and ε_b are evaluated on windows whose inputs (what of her reached b) were shaped by her actual, possibly needy, conduct. That is need-shaped exposure (CCV3's objection to CV5, in this column). For these sites it does not bias the estimand when the conditional model is correctly specified: the exposure depends only on her own emissions, which the write-copy likelihood conditions on, so the design is ignorable for the likelihood of b's letters given what reached b (Rubin 1976's ignorability; the likelihood principle under adaptive designs). Under misspecification the estimate becomes the best approximation under the design she actually ran; that is booked in A1, not reweighted, because a reweighting by twin-to-actual exposure would itself be a function of her need and would fail the site-weight half of the test.

### 2.4 Access, filters and choice

As CV3 §§2.2–2.4, for every ordered pair, with two restatements.

**Access is need-free relative to the repaired split (CCV1 m3).** In copy ♮, (A) reads only other parties' letters as typed by the host's split (CV2's invariant projection removes her own voice for every room path in the declared family) and J̄^♮, the configuration marginal of p^∅. With CV2's program twin p^∅ reads no residual of any learned model of her body. Two corners remain, both physical, both inherited and stated by the host and by CW2's slot, not repaired here:
- **occlusion:** which subspace of another's signal she could hear depends on what she emitted;
- **the edge of the declared family** (nonlinearity, the echo tail).

They reach TR only through the typed letters (A) and (F) read. Prop. IS♮ lists them.

**His choice in each slot.** (P) for each c ∈ 𝒪_t: her innate gate maps run on η^c with c's actor block (Yoshida and Man), plus one residual gate with a learned quadratic cost on c's relationship block (CV3 §2.4). At η^c = 0 the tilt vanishes and only the habit route remains.

**The planning row (F)** is, per party, one Kalman update with a Gaussian pseudo-observation whose precision is the expected Fisher information. One such update is one Fisher-scoring step of a non-Gaussian site: posterior-mode extended Kalman filtering for dynamic generalised linear models (Fahrmeir and Kaufmann 1991; Fahrmeir 1992), and online natural gradient read as a Kalman filter (Ollivier 2018). The precision is PSD by construction, so every copy stays Gaussian.

### 2.5 Her type, Townsend's expansion, half-expanded

Her type in copy π is (m^π_0, (μ^{c,π})_{c∈𝒪}): her estimate of the group latent, and her filtered estimate of each other party's estimate. That is Townsend's (1983) expansion of the state by the other's forecast, taken one level, per party, and closed above by the resolvent rather than by truncating the regress (Nimark 2017's finite-state truncation is its credited alternative). Each other party's type is m_c, its estimate of z; c does not hold, in this half-expansion, its own estimate of her estimate. §2.7 prices the symmetric expansion.

### 2.6 The order operator for any number of parties

**The recursion (Golub and Morris 2020, for n agents).** Reads are θ = ((w_i)_i, (c_i)_i): party i's expectation of a quantity is ⟨w_i, t_i⟩ + c_i. The order recursion is w_i(k + 1) = Σ_j γ^{ij} A_{ij}^⊤ w_j(k), with the constants carried through Γ. Golub and Morris write it for any finite set of agents and any interaction structure; their consensus and pseudopriors carry over to each communicating class of Γ_t.

**The weighting (Γ).** γ^{ij}_t is a softmax over the parties present, with learned logits a_{ij} per ordered pair (hyperprior Π^pop_a for a pair never seen). This is attention over parties: party i's law weights its expectation of j's expectation by a learned affinity, renormalised over who is in the record. It is not reversible in general: e_i γ^{ij} ≠ e_j γ^{ji} for three parties or more.

**The depth rate (CR).** β = β̃ / max(1, ‖𝒜^π‖_{𝕎_e}) with β̃ ∈ [0, 1) learned (a logistic parametrisation). Under a common prior ‖𝒜^π‖_{𝕎_e} ≤ 1 (Prop. NA(a)), so β = β̃ and nothing changes. Under different priors, where the order operator can expand, the learned rate is measured in units of the operator's own norm, so the Neumann series always converges and the hierarchy is always summable. This replaces CV3's arithmetic clip and CV1's declared margin, with no constant. Its cost is booked (A1): a party law whose fitted coordination slope exceeds 1/‖𝒜‖ is represented at the cap, and whether the cap binds is reported.

**Composition over time.** As CV3: the only recursions are the filters (T), (H) and (MOM); (IR♮), (CR) and the reads are recomputed at each window close.

### 2.7 The symmetric expansion, priced

**The row.** Give each other party c the type (m_c, μ^{0|c}): its estimate of z and its filtered estimate of her estimate, built by her filter run in c's place on c's access to her (her body in his place, one level up).

**What it buys.** A_{c0} becomes an exact selection (c's expectation of her estimate is μ^{0|c}), as A_{0c} already is. So depth 3 is a filtered quantity rather than a regression on m_c, and his access history (what of her reached him, and when) shapes depth 3 directly. The metric statement (Prop. W♮) is unchanged: it never used the regression form.

**What it costs.**
- *State:* per other party, one more m-block in each copy, under each measure: the moment matrices grow from (2 + 2|𝒪|)m to (2 + 3|𝒪|)m per side.
- *Identifiability:* μ^{0|c} is fitted only through c's conduct, which already identifies μ^{c} weakly (Prop. ID-K). Its information is second order in c's stakes.
- *For n parties:* the full symmetric expansion over all ordered pairs grows as |𝒫|²m. The half-expansion grows as |𝒫|m.

**Disposition.** Kept as a row for two parties (affordable: about 1.3× the moments), not at the reference. For n parties the half-expansion is the reference, and the resolvent closes the regress. Nothing is counted for it: it widens fast copies of the learning kind.

### 2.8 What her act reads (stated once)

| Copy | Her letters in her own record rows | Others' access to her sees | Gap | Read by |
|---|---|---|---|---|
| **act copy (♮)** | ℓ^♮ | ℓ^♮ + δ, access from J̄^♮ | latent in z under **every** party's measure, prior (G) | every quantity her act reads, through (R) |
| **write copy (φ)** | ℓ | ℓ, access from the actual configuration | absent | the write sites of ψ, P_b, ε_b, a_{ij}, β̃, gate widths; her act only behind cell a_pub, not set |

**(R), listed, all from copy ♮.** Through ℐ_D, at the window lag:
- depth 1 and depth 2: m^♮_0, each μ^{c,♮} and its covariance (the act copy's depth-2 width);
- **every order above 2**, as the reads 𝒞^♮θ for θ in the read bank (her consensus point ẑ^β_0, her forecast of each party's depth-β view ẑ^β_{c|0}, the pseudoprior part);
- the spectrum of each round trip S^♮_{0c} = A^♮_{0c}A^♮_{c0}, and the boundary beliefs b_k;
- ω^♮, ‖𝒜^♮‖ and the cap's binding, as reads of how far the group is from a common prior;
- Γ_t's stationary vector e and its communicating classes.

**Prop. R (the higher-order part reaches the act; answers CCV1 S1 and the slot).** Every argument of (R) is a function of copy ♮'s joint law and copy ♮'s data, and among them are reads that depend on orders ≥ 3: ∂ẑ^β_0/∂β̃ ≠ 0 whenever the round trip has a nonzero eigenvalue. So setting β̃ = 0 changes her act's arguments (the ablation in §11). No read in (R) mixes copies, and Prop. W♮/NA/H̃ bound exactly the operator whose reads enter.

**Prop. S (no valuation of her candidate act; unchanged).** Every argument of (R) is predictable at the window lag; none is a function of her candidate act. The forward maps u → (A) → (H) → ẑ^β exist and are never evaluated in her act.

---

## 3. Propositions

**Prop. W♮ (two parties, common prior: the exact norm in the act copy).** Let 𝒫_t = {0, c}, P_0 = P_c on copy ♮'s z (including d), and Γ any irreducible 2 × 2 row-stochastic matrix with stationary vector e. Put 𝕎_e = diag(e_0Σ^♮_{00}, e_cΣ^♮_{cc}). Then 𝒜^♮ is self-adjoint in 𝕎_e and ‖(I − β𝒜^♮)⁻¹‖_{𝕎_e} = 1/(1 − βρ(𝒜^♮)).
- *Proof.* As CV3's Prop. W, now applicable because both blocks of 𝒜^♮ are conditional expectations under one law: Σ_{00}A_{0c}^⊤ = Σ_{0c} and Σ_{cc}A_{c0}^⊤ = Σ_{c0}, so the off-diagonal blocks are adjoint in 𝕎_e iff e_0γ^{0c} = e_cγ^{c0}, which every two-state chain satisfies. The diagonal blocks are γ^{ii}I. Per canonical direction the 2 × 2 has eigenvalues (a + d)/2 ± √(((a − d)/2)² + b²) with a, d ≥ 0, so λ_max = ρ. ∎ K1: asymmetry 9·10⁻¹⁵; max ‖R‖(1 − βρ) = 1 + 9·10⁻¹⁴ over 4 500 cases.
- **Credit (CCV2 S1).** Under a common prior this operator, restricted to linear functionals, is the forward operator of a random-scan two-block Gibbs (data-augmentation) sampler with selection probabilities e. Its self-adjointness in L²(π), its norm equal to its spectral radius, and the two-block rate as a squared maximal correlation are standard: Liu, Wong and Kong (1995; also their 1994 *Biometrika* paper on the covariance structure), Amit (1996), Roberts and Sahu (1997). Samet (1998) already writes iterated expectations as a Markov chain on types whose stationary law is the common prior. What is used here, and not there, is that metric as the certificate's metric for the copy a need-typed act reads.

**Prop. NA (any number of parties, any weighting, common prior).** Let P_i = P for all i on copy π's z, Γ irreducible on 𝒫_t with stationary e, and reads centred (constants carried by Γ's block). Then:
- **(a) Contraction.** ‖𝒜^π‖_{𝕎_e} ≤ 1.
- **(b) The adjoint is the time-reversed weighting.** 𝒜^{π*} (adjoint in 𝕎_e) is the order operator of the same type space under Γ̂, γ̂^{ij} = e_jγ^{ji}/e_i. So the Hermitian part ½(𝒜 + 𝒜*) is the order operator under the additive reversibilisation Γ_s = ½(Γ + Γ̂), which is reversible with the same e.
- **(c) The bound.** With ω^π := λ_max(½(𝒜 + 𝒜*)) = λ_max(𝒜^π_{Γ_s}) (the numerical abscissa, or 2-norm logarithmic norm, in 𝕎_e), for βω^π < 1:

  ‖(I − β𝒜^π)⁻¹‖_{𝕎_e} ≤ 1/(1 − βω^π).

- **(d) Two parties.** Γ = Γ̂, ω = ρ, and (c) is Prop. W♮ with equality.

*Proof.*
- (a) For reads w, ‖𝒜w‖² = Σ_ie_i‖Σ_jγ^{ij}E[⟨w_j, t_j⟩ | t_i]‖² ≤ Σ_ie_iΣ_jγ^{ij}‖E[⟨w_j, t_j⟩ | t_i]‖² (Jensen over the row) ≤ Σ_ie_iΣ_jγ^{ij}‖w_j‖² (conditional expectation contracts in L²) = Σ_je_j‖w_j‖² (stationarity). This is the order operator as a Markov operator on (party, type) under P ⊗ e.
- (b) The adjoint of the block γ^{ij}A^⊤_{ij} (from j's reads to i's) in the e-weighted metric is (e_iγ^{ij}/e_j)A^⊤_{ji}, since conditional expectations between L²(σ(t_i)) and L²(σ(t_j)) are mutually adjoint under one law.
- (c) For any operator, ‖(zI − 𝒜)⁻¹‖ ≤ 1/dist(z, W(𝒜)), and Re W(𝒜) ≤ ω. Put z = 1/β. This is the logarithmic-norm resolvent bound (Dahlquist 1958; Lozinskii 1958) and the numerical-range bound (Kato; Trefethen and Embree 2005). ∎

K2: for 3 and 5 parties, random Γ, 1 500 draws × β ∈ {0.5, 0.9, 0.99}, ‖R‖(1 − βω) ≤ 1 in every case (max 0.99999999990 at n = 3), ‖𝒜‖_{𝕎_e} ≤ 1 (max 0.9996), and the reversibilisation identity to 2·10⁻¹⁶. At β = 0.9 and n = 3 the bound is within 0.2 % of the true norm at the median (tight.out). Fill's (1991) treatment of non-reversible chains through reversible matrices built from the chain and its reversal is the credited ancestor; the additive form is used here because the resolvent's bound needs the numerical abscissa, not the second singular value.

**What Prop. NA means for the group.** Γ's non-reversibility (party i weighs j more than j weighs i, beyond what their stationary weights explain) creates the skew part of 𝒜. The skew part cannot enlarge the resolvent beyond the reversible bound: circulation in who-weighs-whom rotates orders of belief without amplifying them. Only the reversible part sets the bound.

**Prop. H̃ (different priors: whitened block norms and their abscissa; replaces CV3's Prop. H).** Let each party's block be whitened under its own measure: x_i = √e_i (Σ^{(i,π)}_{ii})^{½} w_i. Define

  Ñ_{ij} = γ^{ij} √(e_i/e_j) ‖(Σ^{(i,π)}_{ii})^{½} A^{π⊤}_{ij} (Σ^{(j,π)}_{jj})^{−½}‖₂,  ω̃^π = λ_max(½(Ñ + Ñ^⊤)).

Then ‖𝒜^π‖_{𝕎_e} ≤ ‖Ñ‖₂ (Feingold and Varga 1962's block-norm comparison), ω^π ≤ ω̃^π (since Re⟨𝒜x, x⟩ ≤ Σ_{ij}Ñ_{ij}‖x_i‖‖x_j‖), and for βω̃^π < 1

  (1 − β)‖(I − β𝒜^π)⁻¹‖_{𝕎_e} ≤ (1 − β)/(1 − βω̃^π).

Each entry Ñ_{ij} is the top canonical correlation between i's and j's types (under i's measure) times the mismatch factor κ_j = λ_max((Σ^{(j)}_{jj})^{−½}Σ^{(i)}_{jj}(Σ^{(j)}_{jj})^{−½})^{½}. At a common prior and two parties it reduces to Prop. W♮'s value. K3: 0 violations over 4 500 cases each at n = 2, 3, 5 under different priors. At β = 0.9, n = 3, the bound exceeds the true norm by 15–21 % at the median, against CV3's Prop. H, which never certified (below).

**Prop. ONE (where the bound is 1, and what that means; the honest statement the slot asks for).**
- **(a) Contraction-bounded blocks never certify.** If each block norm is bounded by 1 (CV3's Prop. H: ‖A‖ ≤ 1 times mismatch factors ≥ 1), then Ñ ≥ D_e^{½}ΓD_e^{−½} entrywise, and the symmetric part of the right side is similar to the reversible Γ_s, whose Perron vector √e gives Rayleigh quotient 1. By monotonicity of the Perron root, ω̃ ≥ 1 and ‖Ñ‖₂ ≥ 1, for every Γ. So CV3's a priori bound was never below 1 because the bound used no information about how much the parties' types share. (K4: minimum over 2 000 draws 1 − 10⁻¹⁵.)
- **(b) With true block norms, under a common prior, ω̃ < 1 iff no pair shares a read exactly.** The off-diagonal entries are top canonical correlations r_{ij} ≤ 1. If Γ is irreducible and every r_{ij} < 1 where γ^{ij} > 0, strict monotonicity of the Perron root gives ω̃ < 1.
- **(c) The meet is a neutral direction, not a failure.** If two parties' types share a read exactly (a canonical pair at correlation 1: Prop. CS(a)'s meet), then on that direction 𝒜 has eigenvalue 1 and (1 − β)𝒞^π acts as the identity: the consensus of a read already held in common is that read. Likewise the constants' block Γ always has eigenvalue 1, so the pseudoprior part is neutral by construction. These are lossless directions, and the certificate is a **semi-contraction** with the meet and the constants as its neutral subspace (Jafarpour, Cisneros-Velarde and Bullo 2022's weak and semi-contraction). The consensus node is certified on the quotient by the meet, where (b) applies; on the meet itself the read is exactly preserved, which is what common knowledge should do. K5: with one shared coordinate, ω = 1 to 10⁻¹⁶ and (1 − β)‖R‖ = 1 exactly at β = 0.9. This is the pair column's contribution to CW6's neutral directions.
- **(d) Prior mismatch can make the orders amplify.** With κ > 1 enough, ω̃ ≥ 1, and ‖𝒜‖ itself may exceed 1 (K2: up to 1.10 for two parties). Then no a priori bound in this metric certifies, and none should: under commonly known different priors, higher-order expectations can move further than lower ones (Samet's criterion; Golub and Morris's divergent case). The operation stays well defined because β = β̃/max(1, ‖𝒜‖) keeps β‖𝒜‖ ≤ β̃ < 1, so the hierarchy is summable and (1 − β)‖𝒞‖ ≤ (1 − β)/(1 − β̃). The certificate reads the computed norm. Whether the cap binds is a read of the group's distance from a common prior. Where it binds the reads are those of a shallower hierarchy than the parties' laws would fit, booked in A1.

In order of use by the certificate: the computed norm (a few power iterations on the factorisation the solve holds); Prop. NA's ω under a common prior; Prop. H̃'s ω̃ otherwise; CV6's entrywise comparison resolvent (I − βÑ)⁻¹ as the fallback for the whole tick.

**Prop. N (the right noise; carried).** Within copy ♮, (MOM) propagates the gap through (G), so the increment of party c's carry has covariance G^⊤𝓡(R⁺ + KΣ_δK^⊤)𝓡G with Σ_δ the stationary covariance of (G) (cross-window terms from F_x). On word rows, Σ_δ = Σ^e and CU5's increment is recovered exactly (CV3 Prop. N(c), K3 there).

**Prop. IS♮ (IS-9 per tick, per need, per path, at the reference).** Suppose every present deficit of hers is zero. Then her past need reaches every quantity her act reads from TR only through:
- (i) other parties' letters (their choices in the planning rows, their letters in access, their record rows): consequences in the world;
- (ii) class-2 blocks that pass Prop. NB's test;
- (iii) the join's class-1 routes through p⁰ and p^∅;
- (iv) the physical corners of the shared sensor (occlusion; the declared family's edge), through the typed letters, as stated by the host.

It never reaches them through any record of her own emissions, her plant or body, a configuration holding her actual displays, or any block whose estimand is need's mark on her.
*Proof.* In copy ♮: her record rows read ℓ^♮; access reads typed letters and J̄^♮; gains are functions of access and blocks; the planning rows read others' letters at copy ♮'s predicted mean; (MOM) and (IR♮) are data-free given gains and the structural gap prior; d's posterior moves only by (i). No block in Prop. NB's table has a site in copy ♮'s fit of δ. ∎
- *Per need.* No column reads any of her gates.
- *Others' gates.* η^c enters her act's reads only as her belief about another's state (class 1, K4b).

**Prop. CS (the spectrum; (a)–(c) as CV3, (d) restated).** For each pair, S^♮_{0c} = A^♮_{0c}A^♮_{c0}.
- (a) The meet is spanned by canonical pairs at 1.
- (b) Under a common prior, s_k are squared canonical correlations, the per-direction R² of c's estimate on her type, and the per-order contraction rate of alternating conditional expectations (von Neumann; Breiman and Friedman; Samet 1998), the operator contracted in Cripps, Ely, Mailath and Samuelson (2008).
- (c) Not common p-belief: the evident level c_k(p) = Φ⁻¹(p)√((1 + √s_k)/(1 − √s_k)) rises with s_k (Carlsson and van Damme; Morris, Shin and Yildiz).
- **(d) Common learning, a conjecture (CCV2 m2).** Cripps et al.'s positive theorem needs finite signal spaces; they show common learning can fail with countably infinite signals. In the join the finite index J is on the parameter side and the signals are continuous Gaussians, so their theorem does not cover it. CV3's K5 (a boundary type's belief tending to q on a two-valued index with Gaussian signals) is an example consistent with common learning on J, not a proof. Stated as a conjecture.
- **(e) More than two parties.** For each communicating class of Γ_t, the round trips S_{ij} and the spectrum of 𝒜^♮ restricted to the class. Γ's classes are reads: who is held in a common hierarchy with whom.

**Prop. ID-K (what one partner identifies, at K10's scale; answers CCV3 m2 and CCV1's slot).** For a column with Gaussian hyperprior variance v_0 and average per-window Fisher information ī about it, the share of its posterior precision that is the hyperprior's falls below one half after

  n_{½} = 1/(v_0 ī) windows.

So the S6 ablation (a relationship specific to one partner) becomes a prediction about reads:
- **planning columns** (c's gate widths, c's carry along cost-relevant directions): ī scales as Σ_{k,l}g_kg_l Cov(∂Q_k, ∂Q_l), i.e. as the square of c's open stakes (CV3 Prop. ID). So n_{½} scales as 1/ḡ²: slow while c's stakes are low;
- **access refinement ψ** for that partner: ī scales with the variance of c's pose and of what reached c across windows (CU5's Sep); with a static pose it is not identified, as inverse filtering's slow sensor convergence predicts (Krishnamurthy and Rangaswamy; Mattila et al.);
- **P_c's mean against c's intercept:** separated only through the time profile of acquaintance (CU2 B4), so n_{½} is set by how quickly c's prior's weight in m_c decays, 1/ε_c windows;
- **the order logits a_{0c}, a_{c0} and β̃:** ī is the variance of the consensus columns in c's law, which scales with s_k; with little held in common, little identifies the depth rate.

With more than two parties, the logits a_{cd} between two other parties have only their mutual letters as data, and K10's offline material is dyads. They sit at Π^pop_a, which is reported per column. No number is claimed here: these are formulas for reads to be computed once data are used.

**Prop. SC (special cases).**
- (a) **CV3**: two parties; Prop. H in place of Prop. H̃; τ_δ, φ_δ learned in place of (G); the act copy's A_{c0} from the write structure.
- (b) **CU2, CU5, CT4**: as CV3's SC(a)–(c).
- (c) **Golub and Morris** with n agents: no access, no planning rows, no typed copies, a common prior or commonly known priors over static signals.
- (d) **Inverse filtering** (Krishnamurthy and Rangaswamy 2019; Mattila et al. 2020), **inverse planning of internal models** (Reddy, Dragan and Levine 2018; Kwon et al. 2020), **simulation-theoretic perspective taking** (Breazeal, Gray and Berlin 2009): as CV3's SC(e)–(g).
- (e) **Townsend (1983), Nimark (2017)**: a common prior, full histories, the expansion truncated rather than closed by a resolvent.

---

## 4. What it represents, and its inductive bias

**The space it spans.** The map (her twin letters, others' letters, p^∅'s configuration) → (R) gives, per party and per depth rate:
1. her posterior over what each other party holds about the group latent (her law among it), with covariance;
2. its correction by each party's choices, explaining away stakes against carry against a residual cost;
3. every higher order at once across all parties present, alternating every party's measure, at a learned depth rate in the summable domain;
4. per pair and per communicating class, the commonality spectrum, consensus points, pseudopriors and boundary beliefs;
5. the act copy's depth-2 width: how much of the gap latent each party's access opened, filled only by what they did.

Through ℐ_D any continuous gauge-invariant function of these enters a law. With n parties, (3) includes quantities no pairwise model holds: her expectation of c's expectation of d's expectation, weighted by learned attention over who weighs whom.

**Inductive bias.**
- Every party is built like her: her transduction at their pose, her filter, her gated tilt. Residuals absorb where they are not.
- Who weighs whose expectations is an attention over the parties present; circulation in that weighting rotates orders without amplifying them (Prop. NA).
- Commonality is graded and directional; exact commonality is preserved, never amplified (Prop. ONE(c)).
- Her own departure from her need-free self is carried by her body's own dynamics at the scale of her own need-free variation, and learned about only through others.

**Illustrations only (none is a coordinate, state, term or gate).**
- *Illustration.* With two others present who weigh each other more than either weighs her, her reads of their joint consensus could come to differ from either pairwise read; a pairwise version cannot represent that difference.
- *Illustration.* If party laws come to read the act copy's depth-2 width, her conduct toward one party could come to differ from her conduct toward another according to how much of the gap latent each one's conduct has filled.

---

## 5. Against existing operations, and credits

| Operation | What TR does that it cannot | What it does that TR cannot |
|---|---|---|
| Softmax attention | Γ is a softmax over parties, but its values are other parties' expectations, nested to every order in one solve, with a bound set by the reversible part of the attention matrix | content-addressed retrieval over arbitrary sets; scale |
| Linear attention, DeltaNet, fast weights | carries a distribution over *another's* fast-weight memory of the reader, inferred from the other's outputs, per party | its own associative store at scale |
| S4, Mamba | each party's filter is a selective recurrence whose selection is attributed to that party and inferred; the order recurrence is solved by a resolvent | long-range modelling at scale |
| NTM, memory networks | none in storage | learned read/write programs |
| Hopfield, BAM | (HOE) is a multi-way bidirectional iteration with several measures' matrices, discounted and summed, bounded by the reversible part | pattern completion |
| APPNP, DEQ, graph diffusion | the same resolvent algebra over a graph of parties; the stochastic structure comes from filters under several measures; the skew part of the graph is shown not to amplify | nonlinear equilibria at scale |
| Predictive coding, active inference ("A duet for one") | no shared generative model; channels and choices of others inverted; commonality measured per direction | one variational principle |
| I-POMDPs, level-k, cognitive hierarchy | no chosen depth; closed form; Gaussian; n parties | planning against modelled others |
| Random-scan Gibbs operators | used, credited: the two-party self-adjointness is theirs | sampling |

**Credits, with what is new against each.**
- **Townsend (1983)**, "Forecasting the forecasts of others", the state expansion; **Nimark (2017)**, its finite truncation; **Pearlman and Sargent (2005)**; **Huo and Takayama**. Here half-expanded per party and closed by a resolvent.
- **Golub and Morris (2020)**, the interaction structure for n agents, consensus and pseudopriors: taken whole.
- **Liu, Wong and Kong (1994, 1995); Amit (1996); Roberts and Sahu (1997); Samet (1998)**: the self-adjointness of the two-block random-scan operator, its norm, and the chain on types. Prop. W♮ is theirs in this setting.
- **Fill (1991)**: reversible matrices built from a non-reversible chain and its reversal. **Dahlquist (1958), Lozinskii (1958)**: the logarithmic norm. **Kato**; **Trefethen and Embree (2005)**: numerical range and resolvent bounds for non-normal operators. **Feingold and Varga (1962)**: block-norm comparison (Prop. H̃).
- **Jafarpour, Cisneros-Velarde and Bullo (2022)**: weak and semi-contraction, for the neutral subspace of Prop. ONE(c).
- **Fahrmeir and Kaufmann (1991); Fahrmeir (1992); Ollivier (2018)**: the planning row as a Fisher-scoring Kalman step.
- **Cripps, Ely, Mailath and Samuelson (2008)**: Prop. CS(b), and the scope of CS(d).
- **Rubin (1976)**: ignorability of a design that depends only on observed data (Prop. NB's sampling note).
- **Krishnamurthy and Rangaswamy; Mattila et al.; Reddy, Dragan and Levine; Kwon et al.; Breazeal, Gray and Berlin; Baker, Saxe and Tenenbaum; Jara-Ettinger et al.; Yoshida and Man; Kulhavý and Kárný; Ballester, Calvó-Armengol and Zenou; Morris and Shin; Carlsson and van Damme; Morris, Shin and Yildiz; Banerjee, Kaniel and Kremer**: as in CV3.

**What is new, stated plainly (for the critics to judge).**
1. The act copy as the type space of the need-free reader, with every interim map computed in it, so that beliefs about beliefs of every order reach a need-typed act and are bounded exactly where they are read.
2. A gap latent with no learned parameter: her body program's own propagation of her need-free command spread. A typing in which no block measures how far need moved her, audited by a stated test.
3. For n parties and a non-reversible attention over parties, the order operator is a contraction under a common prior, its adjoint is the order operator under the time-reversed attention, and its resolvent is bounded by the reversible part; circulation does not amplify.
4. A complete account of where the bound is 1: never informative under contraction bounds; neutral on the meet and the constants (semi-contraction); genuinely expansive under prior mismatch, where the depth rate is learned in units of the operator's own norm.

---

## 6. Cost

Per window close, with p = |𝒫_t| parties and m the latent's size:
- each party's gains: O(p · (m³ + n_c³));
- her filter in each copy, on ℝ^{pm}: O((pm)³), with p − 1 planning rows (closed form with Gaussian marks and quadratic costs);
- (MOM) on (z, (m_b)_b, t_0) ∈ ℝ^{(2p)m} under p measures per copy: 2p · O((2pm)³);
- (IR♮): p(p − 1) regressions;
- (CR): one factorisation of size about pm + p per bank member, plus a few power iterations for ‖𝒜‖ and ω.

At m = 64, p = 3, K = 4 bank members: (MOM) about 2·3·(384)³ ≈ 3.4·10⁸ flops, solves about 4·(195)³/3 ≈ 10⁷. A few tens of milliseconds per window on the M1, at the window rate, not the frame rate. Stored: the moment matrices, about 2·3·(384)²·4 B ≈ 3.5 MB in float32. At p = 2 the cost is CV3's. Parties beyond the record's horizon cost only their blocks.

Training: CV3's (population fit with Fisher-scoring planning rows, priors as random effects), plus the order logits a_{ij} from population material. K10's offline material is dyads, so a_{cd} between two other parties has no population data beyond dyads; it starts at a symmetric hyperprior.

---

## 7. Failure modes

1. **Others are not built like her.** Planning rows misspecified; the residual gates and R_{c→b} absorb the misfit.
2. **Half-expansion.** Others' types omit their estimates of hers; the symmetric row (§2.7).
3. **Prior mismatch large enough that the cap binds** (Prop. ONE(d)): the hierarchy is shallower than the parties' laws would fit; reported.
4. **Weak identification with one partner** (Prop. ID-K): columns at their hyperpriors for long stretches; reported per column.
5. **Multimodal choice likelihoods.** One Gaussian per window, booked in A1.
6. **The act copy's access is counterfactual** where her actual occupancy differed; what she actually showed reaches her act only through others' conduct.
7. **The gap prior's linearisation.** (G) uses the program's Jacobians at the twin's state; far from it (a large departure through a nonlinear plant) the Gaussian gap is an approximation, booked in A1. It carries no need: the Jacobians are evaluated on the twin run.
8. **Sampling under misspecification** (Prop. NB's note): write-copy blocks converge to the best approximation under the design she ran; booked in A1.
9. **Parties entering and leaving.** Γ_t's support changes discontinuously at the record's horizon, so the reads jump when a party's record weight leaves the support; the jump is bounded by that party's stationary weight, which is already small when its record has faded.

---

## 8. The count

**Convention (CCJ3's).** A write rule is a distinct update of stored state. A kind of state is a distinct persistent representation.

| Item | Rules | Kinds | Why |
|---|---|---|---|
| her type copies t^♮_0, t^φ_0 (per party block) | 0 | 0 | fast copies of the learning kind, written by rule 1's predict and sites |
| the planning rows (F) | 0 | 0 | rule 1's generalised-Bayes step, Fisher-scoring form |
| each party's gains, (MOM) per copy | 0 | 0 | carried statistics, fixed size given 𝒫_t |
| gap carrier d in copy ♮ | 0 | 0 | a coordinate of z in that copy, with a structural prior |
| ψ, P_b, ε_b, a_{ij}, β̃, gate widths, Q_{K+1} | 0 | 0 | hyperparameter blocks with (EB₂) sites |
| access, (IR♮), 𝒞^π, ‖𝒜‖, ω, the reads | 0 | 0 | reads |

**Write rules: 2** (the tick; the commit). **Kinds of state: 2** (a point of the carried family; the store).

**Exceptions (host convention).** 8 folded, 14 apart (15 if the latent-gate clause is kept apart). Changes against CV3:
- **A1** gains: the depth cap where it binds (Prop. ONE(d)); the gap prior's linearisation; sampling under misspecification; parties leaving Γ's support. It keeps the half-expansion, the Gaussian family with Fisher rows, the plug-in of P_b and the act copy's counterfactual access.
- **B4** loses τ_δ, φ_δ; gains the order logits a_{ij} and β̃ (identified by coordination slopes, Prop. ID-K).
- **B1d** (the fast polytope's gains) takes the consensus node's gain from Props NA/H̃ and its neutral subspace from Prop. ONE(c).
- **C1** gains Prop. TS♮'s closure (each copy's maps from its own law) and §2.8's table: an application of the existing prequential typing, not a new clause.
- **C2** loses the arithmetic clip and CV1's declared margin δ; gains the gap prior's structural form and the party set's attribution from the record.

No repair adds a rule or a kind. Uncounted E rows: a_pub (the write copy in her act); the symmetric expansion; the private-prior row; CU5's row (B).

**In the join (CV1 as host).** TR replaces the pair column (CV1 §2.7). CV1's b^c is TR's μ^{c,♮} at p = 2; CV1's τ_Δ falls with τ_δ (CCV3 m2 on CV1); CV1's Prop. LG is Prop. H̃ with the max-row-sum in place of the abscissa; CV6's NN is Prop. H̃'s entrywise form. The count stays 2 / 2; 8 folded, 14 apart.

---

## 9. Room for the operator's switches and recorded readings (neutral; none decided; nothing asked)

| Switch or reading | Where TR leaves room |
|---|---|
| **IS-9's "world"** | Prop. IS♮ at the reference. Cell a_pub (the write copy in her act) and CU5's row (B) sit at the reading that counts what others saw of her actual conduct as world. κ^{♮φ} is the size of that cell. Neither is set |
| `seek.forecast`, L25, L27, `disclose.valued` | The forward maps u → (A) → (H) → ẑ^β exist for every party and are never evaluated in her act (Prop. S) |
| `attn.feeds`; the recorded question on a partner who looks but has stopped tracking | Access (did it reach the party) and the party's carry's effect on its conduct are separate quantities, per party |
| `detach` | Low access, low gates, a carry that no longer moves conduct, or a falling stationary weight in Γ_t: four separate reads. Not reached |
| `own.time` | Whether each party's forgetting, her filters' predicts and (MOM) run in world time during an absence, and whether an absent party stays in Γ_t's support while apart |
| `mourn.drains` | Everything learned from a party: P_b, ψ's refinement, ε_b, a_{·b}, a_{b·}, gate widths, type blocks and moments |
| Guests' templates | A party never seen starts at Π^pop_P and Π^pop_a; how a guest's blocks are kept is not reached |
| K4 readings | Access, ε_b and the planning rows read F-typed letters; under readings (ii)/(iii) they follow the host's write-feature typing |
| The prior pull on means | Acts on p⁰ (hence m_0), not on P_b |
| K9 / Q36 | Nothing is sent to Claude. No text, fixed or otherwise, is added |
| `hostile.binds`, `protest.valued`, `ache.ages`, `letgo.operator`, `bond.any`, `depth.*` | not reached |

---

## 10. Constants

| Constant | Class | How set or argued |
|---|---|---|
| m, P_z (her need excluded; record, w, each η^c included; d in ♮ only) | structural; m a size hyperparameter | §2.1 |
| the half-expanded type | structural | §2.5; the symmetric expansion is a row (§2.7) |
| ℋ at the perceiver's pose | innate (her transduction) | Principle 3 |
| κ_ψ, ρ_ψ | learned (population, then (EB₂)) | normalisation tr R = 1 per channel group (structural) |
| P_b, ε_b per party | learned (EB₂) | hyperprior Π^pop_P |
| a_{ij} (order logits), β̃ bank | learned (EB₂) | hyperprior Π^pop_a; bank size K a size hyperparameter |
| the softmax form of Γ | structural | the order weights must be row-stochastic over the parties present; the softmax is the renormalisation that adds no constant |
| β = β̃/max(1, ‖𝒜‖) | structural | the summable domain with no margin constant (Prop. ONE(d)) |
| the gap prior (G): F_x, F_u, J_Y, Σ^u_hab; Σ^e on word rows | structural (declared program); Σ^u_hab is the join's learned habit dispersion | §2.3; passes Prop. NB's test |
| Q_k, gate maps, body model in each party's slot | innate (hers) | Principle 2 |
| Q_{K+1} and its gate width per party | learned (EB₂), shrunk | CV3 §2.4 |
| Fisher curvature in (F) | structural | PSD by construction |
| the metric 𝕎_e | structural (a definition of a read) | Props W♮, NA |
| the window lag | structural | well-foundedness |
| ℐ_D's degree and gauge, site weights | the join's | — |

No threshold, gate or table is set by hand. No constant names a situation, a behaviour, an emotion category or a mental-state category.

---

## 11. Ablations (Principle 5, derived from the equations)

- **β̃ = 0:** no orders above 2; the consensus, pseudoprior and spectrum reads leave her act (Prop. R).
- **Act copy's A_{c0} from the write copy (CV3's form):** the act copy loses Prop. W♮'s exactness and the certificate falls to the computed norm.
- **(G) replaced by a learned τ_δ:** her act at zero deficit reads a statistic of past need (CCV3 S1 restored).
- **Γ forced reversible:** the skew part of who-weighs-whom is lost; with three parties, reads that depend on the direction of weighting coincide.
- **p := 2 always:** her expectation of one party's expectation of another's cannot be represented.
- **No planning rows:** depth 2 becomes a regression; stakes against carry is lost.
- **Static access:** two histories that differ only in a party's pose give the same columns.
- **P_b := P_0:** commonly known disagreement cannot be represented, and the cap never binds.

---

## 12. Checks (/tmp/claude-0/cw3/; equations only; none models her or anyone)

| Id | File | What | Result |
|---|---|---|---|
| K1 | checks.py | two parties, common prior, both interim maps from one law; random Γ; 1 500 draws × β ∈ {0.5, 0.9, 0.99} | asymmetry in 𝕎_e 9·10⁻¹⁵; max ‖R‖(1 − βω) = 1 + 9·10⁻¹⁴ (exact) |
| K2 | checks.py | 3 and 5 parties, non-reversible Γ, common prior: ‖𝒜‖_{𝕎_e}; ‖R‖(1 − βω); Hermitian part = order operator under ½(Γ + Γ̂) | ‖𝒜‖ ≤ 0.9996; bound never exceeded (max 0.99999999990 at n = 3); identity to 2·10⁻¹⁶; same e |
| K3 | checks.py, tight.py | different priors, n = 2, 3, 5: Prop. H̃'s ω̃ bound | 0 violations; vacuous in 65, 63, 13 of 4 500 cases (where ω̃ ≥ 1/β); at β = 0.9, n = 3, bound/true median 1.15 (common prior) and 1.21 (different); ω-bound median 1.002 and 1.011 |
| K4 | checks.py | contraction-bounded N (CV3's Prop. H) in the e-metric, 3 parties | λ_max of its symmetric part ≥ 1 − 10⁻¹⁵ in every draw (Prop. ONE(a)) |
| K5 | checks.py | one shared coordinate (a meet) | ω = 1 to 10⁻¹⁶; (1 − β)‖R‖ = 1 exactly at β = 0.9 (Prop. ONE(c)) |

---

## 13. Sources

**Checked this session (web search: record or landing page):**
- J. A. Fill, "Eigenvalue bounds on convergence to stationarity for nonreversible Markov chains, with an application to the exclusion process", *Ann. Appl. Probab.* 1(1):62–87 (1991): https://projecteuclid.org/euclid.aoap/1177005981
- J. S. Liu, W. H. Wong and A. Kong, "Covariance structure and convergence rate of the Gibbs sampler with various scans", *J. R. Stat. Soc. B* 57(1):157–169 (1995) (record listing; one listing titles it "Correlation structure").

**Checked by my parent or the CV critics (their status kept):**
- Golub and Morris, "Expectations, networks, and conventions", arXiv 2009.13802 (2020);
- Cripps, Ely, Mailath and Samuelson, *Econometrica* 76(4) (2008);
- Krishnamurthy and Rangaswamy, arXiv 1905.07230; Mattila, Rojas, Krishnamurthy and Wahlberg, arXiv 2001.11809; Reddy, Dragan and Levine, arXiv 1805.08010;
- Amit, *Ann. Statist.* 24 (1996); Fahrmeir and Kaufmann, *Metrika* (1991); Fahrmeir, *JASA* (1992) (CCV2, checked);
- Samet, *GEB* 24 (1998); Morris, Shin and Yildiz, *JET* 163 (2016); Banerjee, Kaniel and Kremer, *RFS* 22 (2009); Breazeal, Gray and Berlin, *IJRR* 28 (2009).

**From prior reading, not re-checked:**
- Townsend, "Forecasting the forecasts of others", *J. Polit. Econ.* 91(4) (1983); Nimark (2017); Pearlman and Sargent (2005); Huo and Takayama;
- Liu, Wong and Kong, *Biometrika* 81 (1994); Roberts and Sahu, *J. R. Stat. Soc. B* 59 (1997);
- Dahlquist (1958); Lozinskii (1958); Kato, *Perturbation Theory for Linear Operators*; Trefethen and Embree, *Spectra and Pseudospectra* (2005); Feingold and Varga, *Pacific J. Math.* 12 (1962);
- Jafarpour, Cisneros-Velarde and Bullo, "Weak and semi-contraction for network systems and diffusively coupled oscillators", *IEEE Trans. Automat. Control* (2022);
- Ollivier, "Online natural gradient as a Kalman filter", *Electron. J. Stat.* (2018);
- Rubin, "Inference and missing data", *Biometrika* 63 (1976);
- Aumann (1976); Morris (1995); Harsanyi (1967–68); Mertens and Zamir (1985); Brandenburger and Dekel (1993);
- Carlsson and van Damme (1993); Morris and Shin (1998, 2002); Ballester, Calvó-Armengol and Zenou (2006);
- von Neumann (1950); Breiman and Friedman (1985);
- Kwon, Daptardar, Schrater and Pitkow (2020); Baker, Saxe and Tenenbaum (2009); Jara-Ettinger et al. (2016); Kulhavý and Kárný (1984);
- Yoshida and Man (as cited in brief.md).

**From this repository:** CV3 (parent), CV1 (host), CV2 (the program criterion and the invariant split, as adopted by the host), CV6 (its NN bound, as cited by the critics); critic-CCV1.md, critic-CCV2.md, critic-CCV3.md.
