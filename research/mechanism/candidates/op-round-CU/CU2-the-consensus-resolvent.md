# CU2: The consensus resolvent. What the pair can know in common is read from one operator: the Markov operator that two parties' posterior regressions on each other form, each under that party's own prior. Its resolvent, (1 − β)(I − β𝔹)⁻¹, gives every order of "what she expects he expects she expects …" at once, weighted by a learned depth rate. Its stationary weights give a consensus prior that is learned rather than stipulated (Golub and Morris). Its spectrum gives, direction by direction, how far each part of the world is commonly believed (squared canonical correlations under a common prior; Monderer and Samet's common p-belief at the boundary). No common prior is assumed: his prior is a learned block, his perception of the shared record has learned noise, and his private information is a learned precision. CT4's common-record collapse, Morris and Shin's public/private closure and CT4's forecast fixed point are special cases. Nothing named. 2 write rules, 2 kinds of state; it replaces CT4's four public copies with three carried Gaussian statistics and one solve

Designer CU2, round CU (widening; full pace), 2026-12-14. Slot (00-brief.md, CU2 row): *What the pair can know in common. Beliefs about beliefs without a stipulated common prior; approximate common knowledge from the shared record; what coordination the pair can reach and how fragile it is; whether it enters the join with no new rule or kind of state.* New field: epistemic game theory and global games.

**What I read.**
- Round CU's 00-brief.md (binding) and research/mechanism/problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles 1–10.
- problem-internal-state-v2.md (IS-9 and the constraints carried from it); constraints.md §1–3 with the 2026-12-01 annotations (K4, K4b, K9, K12, K13).
- report.md: the summary after round CT, Report 96, and the open-questions list with its context notes.
- Round CT: CT1 §§0–1.4 (the host's grammar, the trace boundary, the act, IS-9 stated once); CT4 §§0–7 in full (the design this slot touches); CT2's header and Clause ♮ as cited by the critics; critic-CCT1.md §§1, 6, 9.3–9.4, 11; critic-CCT2.md §§1, 5, 10; critic-CCT3.md §§5, 8, 14.

**Primary sources.**
- *Checked this session (original text, landing page or bibliographic record):*
  - Golub and Morris, "Expectations, networks, and conventions", arXiv 2009.13802 (2020). Read in the HTML original: the interaction structure B(tⁱ, tʲ) = γ^{ij}π^i(tʲ | tⁱ); higher-order average expectations x(n) = Bⁿ⁻¹Fy; the consensus expectation as the Abel limit lim_{β↑1}(1 − β)Σβⁿ⁻¹xⁱ(n); Proposition 1 (c = Σ p(tⁱ)Eⁱ[y | tⁱ], p the stationary vector of B, under joint connectedness); Lemma 1 (agent-type weights sum to eigenvector centrality); Proposition 2 (pseudopriors λⁱ = p/eⁱ); Definition 3 and Proposition 3 (common prior over signals gives c = Σ eⁱ𝐄^{μⁱ}y); the "tyranny of the least-informed".
  - Samet, "Iterated expectations and common priors", *Games Econ. Behav.* 24:131–141, 1998 (doi 10.1006/game.1997.0616): a common prior exists iff, for every random variable, it is common knowledge that all its iterated expectations converge to one value, equal to its expectation under the common prior; proof by type functions as Markov matrices. Extensions: Hellman, *Games Econ. Behav.* 72:163–171, 2011 (compact spaces); Di Tillio 2001 (nonconvergence when a player gives the true state probability zero).
  - Morris, Shin and Yildiz, "Common belief foundations of global games", *J. Econ. Theory* 163:826–848, 2016 (doi 10.1016/j.jet.2016.03.007): rationalizable actions in coordination games characterised through belief hierarchies; a unique rationalizable action under approximate common certainty of rank beliefs.
- *From prior reading, not re-checked this session:*
  - Aumann, "Agreeing to disagree", *Ann. Stat.* 4:1236–1239, 1976; Harsanyi 1967–68; Mertens and Zamir, *IJGT* 14:1–29, 1985; Brandenburger and Dekel, *J. Econ. Theory* 59:189–198, 1993 (hierarchies and the universal type space);
  - Monderer and Samet, "Approximating common knowledge with common beliefs", *Games Econ. Behav.* 1:170–190, 1989 (p-belief operators, evident p-belief events, common p-belief);
  - Rubinstein, "The electronic mail game", *Amer. Econ. Rev.* 79:385–391, 1989; Halpern and Moses, "Knowledge and common knowledge in a distributed environment", *JACM* 37:549–587, 1990;
  - Carlsson and van Damme, "Global games and equilibrium selection", *Econometrica* 61:989–1018, 1993; Morris and Shin, *Amer. Econ. Rev.* 88:587–597, 1998, and "Social value of public information", *Amer. Econ. Rev.* 92:1521–1534, 2002 (higher-order average expectations (1 − μᵏ)y + μᵏθ); Morris and Shin 2003 (global games survey); Kajii and Morris, "The robustness of equilibria to incomplete information", *Econometrica* 65:1283–1309, 1997 (p-dominance); Weinstein and Yildiz, *Econometrica* 75:365–400, 2007 (non-robustness of refinements);
  - Morris, "The common prior assumption in economic theory", *Econ. Philos.* 11:227–253, 1995; Feinberg, *J. Econ. Theory* 91:127–179, 2000 (no-betting characterisation of common priors); Dekel, Fudenberg and Morris, *Theor. Econ.* 2:15–40, 2007 (interim correlated rationalizability);
  - Townsend, "Forecasting the forecasts of others", *J. Polit. Econ.* 91:546–588, 1983; Pearlman and Sargent, *Rev. Econ. Dyn.* 8:480–497, 2005; Nimark, "Dynamic higher order expectations" (working paper 2011, later published); Huo and Takayama (higher-order beliefs in linear rational-expectations models, finite-state solutions);
  - Bar-Shalom and Campo, "The effect of the common process noise on the two-sensor fused-track covariance", *IEEE TAES* 22(6):803–805, 1986 (cross-covariance of two Kalman filters);
  - von Neumann's alternating-projection theorem (1950); Breiman and Friedman, *JASA* 80:580–598, 1985 (alternating conditional expectations; the maximal correlation); Hotelling 1936 (canonical correlations);
  - Page, Brin, Motwani and Winograd 1999 (PageRank, the resolvent of a stochastic matrix); Klicpera, Bojchevski and Günnemann, ICLR 2019 (APPNP: personalised-PageRank propagation in graph networks); Bai, Kolter and Koltun, NeurIPS 2019 (deep equilibrium models); Kosko, *IEEE SMC* 18:49–60, 1988 (bidirectional associative memory);
  - Camerer, Ho and Chong, *QJE* 119:861–898, 2004 (cognitive hierarchy); Gmytrasiewicz and Doshi 2005 (I-POMDPs); Friston and Frith 2015 ("A duet for one"); Nayyar, Mahajan and Teneketzis, *IEEE TAC* 58:1644–1658, 2013 (common information); Foerster et al. 2019 (BAD); Kenny and DePaulo, *Psychol. Bull.* 114:145–161, 1993; Mead 1934 (the generalized other);
  - Lawler and Sokal 1988 and Jerrum and Sinclair 1989 (Cheeger inequalities for Markov chains); Dellnitz and Junge 1999 (almost-invariant sets from eigenvalues near 1).

**No validation was run.** No simulation of her, no scripted partner, no gate, no benchmark. Seven equation checks (K1a, K1b, K2–K6, §12) are in /tmp/claude-0/cu2/checks.py and k1b.py, with output in checks.out and k1b.out. Each evaluates an identity on random matrices. None models her or anyone.

**Independence.** I read no other round-CU design.

---

## 0. The operation in one paragraph

**The gap it closes.** Round CT's boldest design (CT4) closed the hierarchy of beliefs about beliefs by taking "his belief about her" to be the posterior that any observer with the population prior would form from the common record. Every belief of order two or more then collapsed onto two public posteriors. All three critics accepted the move as a definition and named what it costs:
- **The collapse is a common prior by stipulation** (CCT2 CT4-S1): Harsanyi's common prior with public observations, under which the public posterior is common knowledge by construction (Aumann 1976). It cannot represent a partner who starts from a different prior, sees the record imperfectly, or knows something she does not.
- **Common knowledge is all or nothing** in CT4. Either something is in the record (and then common) or it is not. But a record seen through two different perceptual channels is never exactly common (Halpern and Moses 1990; Rubinstein 1989). What a pair can have is common p-belief, graded (Monderer and Samet 1989).
- **What he saw is not what she reads** (CCT3 CT4-S2): her act's model of how she is seen was built from a self he never saw.
- **Fragility is unstated.** Whether a coordination the pair reaches survives small private noise is the central question of global games (Carlsson and van Damme 1993; Morris and Shin 1998), and nothing in the join can say it.

**The field's answer.** Golub and Morris (2020) show that, for any finite type space with *heterogeneous priors*, the whole hierarchy of average expectations is generated by one row-stochastic matrix, the interaction structure B, built from first-order interim beliefs about each other's types. Higher orders are powers of B. Their Abel limit, the consensus expectation, is read off B's stationary vector, which defines pseudopriors that are *derived*, not assumed. Under a common prior the pseudopriors are that prior (Samet 1998). Without one they are a centrality-weighted mixture of the parties' own priors.

**The operation: the consensus resolvent (CR).** Written once, for one ordered pair {0, c} and a stacked linear-Gaussian type space:

  𝒞_β(𝔙) := (1 − β)(I − β𝔹[𝔙])⁻¹,  𝔹[𝔙] = ⎡ 𝒜  0 ⎤,  𝒜 = [γ^{ij}A_{ij}ᵀ]_{i,j∈{0,c}},  𝒶 = [γ^{ij}a_{ij}ᵀ]_{i,j},   (CR)
                       ⎣ 𝒶  Γ ⎦

with the interim regressions

  A_{ij} = Cov_{P_i}(m_j, m_i)·Cov_{P_i}(m_i)⁺,  a_{ij} = E_{P_i}[m_j] − A_{ij}E_{P_i}[m_i]  (i ≠ j);  A_{ii} = I, a_{ii} = 0.   (IR)

- m_i ∈ ℝ^m is party i's posterior mean of the pair latent z, computed by party i's own filter under party i's own prior P_i.
- Each (A_{ij}, a_{ij}) is party i's best affine forecast of party j's posterior mean, under *party i's* measure.
- Γ = [γ^{ij}] is a 2 × 2 row-stochastic matrix (how much each party's conduct weighs the other's expectation against its own), and β ∈ [0, 1) is the depth rate.
- 𝔹 acts on stacked affine reads θ = (w_0, w_c, c_0, c_c): if every party's order-n expectation of a read is ⟨w_i, m_i⟩ + c_i, the order-(n + 1) one is 𝔹θ.

So for any read y = ⟨w, z⟩, 𝒞_β applied to θ¹ = (w, w, 0, 0) returns, for each party, the β-weighted sum over all orders of "what i expects j expects i expects … y". One linear solve per window gives every order.

**Three reads of the one operator** (none stored; §2.5):
1. **The consensus point** ẑ^β_i = 𝒲_{i,β}ᵀm_i + c_{i,β}, the operator applied to the identity read (all coordinates of z at once). As β ↑ 1 it tends to the consensus expectation, the same for both parties (Prop. GM).
2. **The common-belief spectrum** spec(S), S = A_{c0}A_{0c}, the round trip "her estimate → his expected estimate → his expectation of hers". Under a common prior its eigenvalues are the squared canonical correlations between the two posterior means (Prop. CK; K2). Eigenvalue 1 is what is common knowledge. Eigenvalues near 1 are what is commonly p-believed for p near 1 (Prop. RB).
3. **The consensus pseudoprior**: the part of ẑ^β that comes from the two priors, weighted by the stationary vector of Γ and the flow of 𝒶.

**Where it sits in the join.** Every argument of (CR) is something the join already carries or a block it learns:
- m_0 is the marginal of her need-free filter p⁰ on z;
- P_c (his prior, his perception noise for the shared record, his private precision) is a hyperparameter block fitted by (EB₂) on his letters, with the population as hyperprior, not as his prior;
- the second moments under each P_i are carried Gaussian statistics (two Lyapunov recursions over (z, m_0, m_c), as in track-to-track fusion);
- (CR) and its spectrum are reads.

**What it replaces.** CT4's four public copies (𝔓^φ_c, 𝔓^∅_c, 𝔓^φ_0, 𝔓^∅_0) and its Prop. C, which becomes the special case "common prior, record seen without noise, no private rows" (Prop. CR0). CT4's forecast fixed point ŷ (Prop. F there, a series in the horizon) becomes, when a law is linear in the other's expected act, the closed form 𝒞_β at β equal to the law's slope (Prop. EQ; K4).

**2 write rules, 2 kinds of state** (§8). Exceptions: B4, A1 and C2 gain items; one item of CT4's A1 (the common-record approximation) is removed, because his perception of the record is now a learned noise.

---

## 0.1 What this design answers from round CT

| Objection (critic) | Answer here | Where |
|---|---|---|
| **CCT2 CT4-S1.** The collapse is a common prior by stipulation | No common prior. Each party has its own prior; his is a learned block with the population as hyperprior. The hierarchy is generated by the interaction structure (Golub and Morris), and the consensus prior is derived from it. CT4's collapse is the common-prior, noise-free-record special case | §2.2, Props GM, CR0 |
| **CCT2 CT4-S1 (c).** If a dyad-specific part is wanted, take the beauty-contest closure | Morris and Shin's public/private closure is a two-coordinate special case of (CR) (Prop. MS; K1b). The general case keeps every direction's own public weight | Prop. MS |
| **CCT3 CT4-S2.** Her model of how he sees her describes a self he never saw | His vantage filter is driven by what she actually emitted, as he perceives it (with his learned perception noise). In his law's forecasts (write sites, the world's correction) that is what is used. In her own law's columns the twin of her letters is used, following CCT3's own repair, so per-path IS-9 holds. The reading that would let the actual version into her law is placed beside IS-9's "world" (§9) | §2.6, Prop. N |
| **CCT1 CT4-S1.** ŷ in her habit breaks Prop. S(a) | ŷ is replaced by the consensus point read only through gauge-invariant contractions (§2.5); nothing in her law depends on her candidate act | Prop. G |
| **CCT1 CT4-m2, m4.** Which copy of the public belief about him; which version identifies ε^pub_0, τ^pub | One vantage model of him, at his actual inputs; its hyperparameters are fitted on his letters with his perceived record (the write version) | §2.4 |
| **CCT2 CT4-m3.** Credit the public/private line | Credited and made the centre: the public weight per direction is read from the spectrum | Props MS, CK |
| **CCT1 CT4-S2 / CCT2 CT4-S2.** The steering gauge | Inherited unchanged: whatever the join carries for the response block (O(d) × O(d) at the reference) applies; (CR) adds only gauge-invariant columns | Prop. G |

---

## 1. Objects

**From the join (taken as given).** X_t = (q_t, 𝒮_t). The need-free filter p⁰ and its linearised predict (F_t, Q_t); the chart (her body's coordinates, Principle 3); her letters and other parties' letters; CT2's efference twin ℓ^♮ (with CU-round's twin plant, whatever form the host gives it); the party law Λ(· | a→b, φ_{a→b}) with blocks Θ + A_a + P_b + R_{a→b}; rule 1's generalised-Bayes step; (EB₂); the certificate's reads.

**The pair latent z ∈ ℝ^m (structural, argued).** z := P_z·(the coordinates of the carried point that any party law reads, excluding every need coordinate and every gate), augmented with the pair's recent record r_t (the fading development of what both parties emitted, CS5's G at one rate, in the world garbling). Two reasons:
- **Need excluded.** The join's line says need never reaches a feature of the party law (CT1 §0). A type space whose latent held her deficits would let every order of belief carry them.
- **The record inside the latent.** What was emitted is a fact of the world, and each party sees it through its own channel. Putting it in z makes "the record" a coordinate that two noisy channels observe, rather than a stipulated common object. That is what turns common knowledge into common p-belief.

P_z is a fixed linear map chosen with the chart; m is a size hyperparameter (§10).

**Objects of this design.**

| Object | Shape | Kind | Written by |
|---|---|---|---|
| m_{0,t}, V_{0,t} | ℝ^m, m × m | marginal of p⁰ (existing) | rule 1 |
| her vantage under twin letters m^♮_{0,t} | ℝ^m | p⁰'s marginal with her own record coordinates from ℓ^♮ (CT2's typing) | rule 1 |
| his vantage model 𝒱_c = (G_{c,t}, V_{c,t}) | his filter's gains and covariance under P_c: m × n_c, m × m | carried statistic (Riccati; data-free given blocks) | rule 1 (predict) |
| joint second moments Υ^{(i)}_t, i ∈ {0, c} | Cov_{P_i}(z, m_0, m_c): 3m × 3m, and its mean ν^{(i)}_t ∈ ℝ^{3m} | carried Gaussian statistics (Lyapunov) | rule 1 (predict) |
| P_c = (ζ_c, Σ_c; R^{rec}_c, R^{priv}_c; R_{0\|c}) | his prior mean and covariance on z; his perception noise of the record; his private rows' precision; his model of her channel | hyperparameter block | (EB₂) |
| P_0 = (ζ_0, Σ_0; R_0; R_{c\|0}) | her prior (p⁰'s at enrolment of the pair), her channel, her model of his channel | existing (her filter) and part of P_c's block | rule 1, (EB₂) |
| Γ, the depth bank {β_k} | 2 × 2 stochastic; K scalars | hyperparameter blocks | (EB₂) |
| (IR), 𝔹, 𝒞_β, the three reads | §2 | reads | — |
| slopes of party laws on the invariant columns of the reads | per group | columns of existing blocks | rule 1 |
| Π^pop_P (the population distribution of priors and channels) | as P_c | borrowed (U1) | offline |

None of these is a new kind. 𝒱_c and Υ^{(i)} are fixed-size recursive functions of the blocks and the stream (CT1's sentence on carried need-free statistics); P_c, Γ and β are hyperparameter blocks with (EB₂) sites.

---

## 2. The operation

### 2.1 A type space with two priors

Under party i's measure P_i:

  z_0 ~ 𝒩(ζ_i, Σ_i),  z_{t+1} = F_t z_t + ξ_t,  ξ_t ~ 𝒩(0, Q_t),
  o_{k,t} = C_k z_t + η_{k,t},  η_{k,t} ~ 𝒩(0, R^{(i)}_k),  k ∈ {0, c},   (TS)

where R^{(i)}_k is party i's model of party k's observation noise, including the correlation of the two parties' noises on the record rows (R^{(i)}_{0c}).
- **Her channel C_0**: the record rows (what both emitted, as she perceives it) and her private rows (her own perceptions of non-need coordinates).
- **His channel C_c**: the record rows as he perceives them, with noise R^{rec}_c, and his private rows C^{priv}_c (his own body and life), whose data she never sees and whose precision R^{priv}_c is learned.
- **Each party's filter runs under its own prior and its own noise model:** m_{k,t} = F m_{k,t−1} + G_{k,t}(o_{k,t} − C_kF m_{k,t−1}), with G_{k,t} from party k's Riccati recursion under P_k.
- **No common prior.** P_0 ≠ P_c in general: means, covariances and channel models may all differ.

**The type of party i is m_i** (its posterior mean). Then each party's interim belief about the other's type is the Gaussian conditional under its own measure, whose mean is (IR).

**Prop. TS (an exact heterogeneous-prior type space on coarsened types).** For each t, ({m_0, m_c}, P_0, P_c) with interim beliefs P_i(m_j | m_i) is a Harsanyi type space with heterogeneous priors, in the sense of Golub and Morris §2 (types, priors per agent, interim beliefs as conditionals of the agent's own prior).
- *Argument.* Under P_i the triple (z_t, m_{0,t}, m_{c,t}) is jointly Gaussian, because each m_k is affine in the Gaussian observations and initial state. Conditioning on σ(m_i) gives a Gaussian whose mean is the regression (IR) and whose covariance is the Schur complement. ∎
- *What is exact and what is not.* The type space is exact for parties whose type is their posterior mean. A party that keeps its whole history knows more: its forecast of the other's mean uses its smoothed past, not only m_i. This is Townsend's (1983) regress of forecasting the forecasts of others. Taking m_i as the type is a coarsening, booked in A1. It is exact when the stream is static within a window, or when z holds enough of the record that m_i is sufficient (the reason r_t is in z). Nimark's truncation and the finite-state solutions of Pearlman–Sargent and Huo–Takayama are reported alternatives.

**Why this is not a stipulated common prior.** The join's universe is her model. Everything in (TS) is her model of the pair. But nothing in it says that she and he start from the same place:
- P_c is learned from his conduct (§2.4);
- the population enters as the *distribution* from which priors are drawn (Π^pop_P), not as anyone's prior;
- by Mertens and Zamir (1985) and Brandenburger and Dekel (1993), any coherent belief hierarchy is a type in some type space whose structure is common knowledge. So representing hierarchies by a type space costs no generality. The restriction is to the Gaussian family (A1), not to a common prior.

### 2.2 The interaction structure and its resolvent

Let a read be θ = (w_0, w_c, c_0, c_c): party i's expectation of something is ⟨w_i, m_i⟩ + c_i. Golub and Morris's recursion x^i(n + 1) = Σ_j γ^{ij}E^i[x^j(n)] becomes, by (IR),

  w_i(n + 1) = Σ_j γ^{ij}A_{ij}ᵀw_j(n),  c_i(n + 1) = Σ_j γ^{ij}(⟨w_j(n), a_{ij}⟩ + c_j(n)),  i.e. θ(n + 1) = 𝔹θ(n).   (HOE)

The order-one read of y = ⟨w, z⟩ is θ¹ = (w, w, 0, 0). The **resolvent**

  Θ_β := (1 − β)Σ_{n≥1}β^{n−1}𝔹^{n−1}θ¹ = 𝒞_β θ¹   (CR′)

is the geometric average over orders, Golub and Morris's Abel sum at β < 1. Its block form (K6):

  (I − β𝔹)⁻¹ = ⎡ (I − β𝒜)⁻¹                         0           ⎤
               ⎣ β(I − βΓ)⁻¹𝒶(I − β𝒜)⁻¹      (I − βΓ)⁻¹ ⎦.

- **The coefficient part** (I − β𝒜)⁻¹ propagates how much each party's own estimate still counts at depth: it decays along every direction the two parties do not share and survives along the directions they do.
- **The constant part** collects, order by order, the gap between what each party expects of the other and what the other's estimate would be at its own prior. It is mixed by Γ, whose stationary vector e gives the weights.

**Depth as a learned rate, not a chosen level.** β is the weight of order n + 1 relative to order n. It is learned (§2.4) as a small bank {β_k} with per-member slopes, exactly as the join's fading rates are a bank of time rates. A bank of geometric weights spans, by mixtures, the completely monotone weightings over orders, which include the shape of cognitive-hierarchy weights to good approximation (Camerer, Ho and Chong use Poisson weights; a mixture of geometric sequences is a row).

**Prop. EQ (the resolvent is the equilibrium of a linear coordination law; K4).** Suppose each party's conduct along a read is a_i = (1 − r)E^i[y] + rE^i[a_j] (a beauty-contest law: weight 1 − r on the world, r on the other's expected conduct). In linear strategies a_i = ⟨w_i, m_i⟩ + c_i the equilibrium is θ* = (1 − r)θ¹ + r𝔹θ*, so θ* = 𝒞_r θ¹.
- *Proof.* (HOE) gives E^i[a_j] = (𝔹θ)_i. The fixed point is unique when rρ(𝒜) < 1, by the Neumann series. K4: resolvent against 2 000 Picard steps, difference 1.1·10⁻¹⁶. ∎
- *Consequence.* CT4's forecast column ŷ was defined by a fixed point solved as a series in the horizon (Prop. F there). Wherever a law reads the other's expected conduct linearly with slope r, that fixed point is 𝒞_r in closed form. The depth rate β is the coordination slope of the law, and is identified wherever that slope is.

### 2.3 The forward map at a window close

At each window close t, in this order:
1. **Her filter** (existing): m_{0,t}, V_{0,t} from p⁰; m^♮_{0,t} from p⁰ with her own record coordinates replaced by the twin's (CT2).
2. **His filter's gains** under P_c: one Riccati step, G_{c,t}, V_{c,t}. Data-free: it depends on blocks only.
3. **The joint moments** under each P_i: with (z, m_0, m_c)_t = 𝔉_t(z, m_0, m_c)_{t−1} + 𝔊_t(ξ_t, η_{0,t}, η_{c,t}), where 𝔉_t and 𝔊_t hold F_t and both gains,

  Υ^{(i)}_t = 𝔉_tΥ^{(i)}_{t−1}𝔉_tᵀ + 𝔊_t N^{(i)}𝔊_tᵀ,  ν^{(i)}_t = 𝔉_tν^{(i)}_{t−1},   (MOM)

  with N^{(i)} = blockdiag(Q, R^{(i)}) and the record rows' cross-noise in R^{(i)}_{0c}. This is the two-sensor cross-covariance recursion of Bar-Shalom and Campo (1986), run once under each party's measure.
4. **(IR)** from Υ^{(i)}, ν^{(i)}: four m × m regressions and four offsets.
5. **(CR)**: one (2m + 2)-dimensional factorisation per depth β_k, applied to the identity read (all m coordinates at once).
6. **The reads** (§2.5) into the party laws' columns.

**Composition over time.** (MOM) and the Riccati step are the only recursions; (IR), (CR) and the reads are recomputed from them at each close. Between closes nothing runs. The join's one-sided relaxation acts through Q_t: when the record stops being refreshed, the cross-covariances decay, the spectrum of S falls away from 1 and the commonly believed directions shrink. Whether that decay runs in world time or session time during an absence is where `own.time` acts (§9).

### 2.4 Learning

- **Objective.** Rule 1's weighted marginal log-likelihood of other parties' lifted letters, with the new columns in every party law, plus (EB₂). Nothing is scored by any party's response to her act.
- **His prior and channels P_c.** His law reads his own consensus point ẑ^β_c and its invariants (evaluated at her posterior over his type, E^0[m_c] = a_{0c} + A_{0c}m_{0}, with her actual letters inside his perceived record, because these are his letters' regressors: CCT1 CT4-m4). The evidence of his letters as a function of P_c is the type-II site. Π^pop_P is the hyperprior. Only directions his law reads are identified; the rest stay at the hyperprior.
- **Separating his prior from his constant manner (B4).** His prior mean ζ_c and his actor intercept A_c both shift his conduct. They differ in time profile: the prior's weight in m_c is V_{c,t}Σ_c⁻¹ (to first order), which falls as acquaintance grows, while an intercept does not. So they are separated by acquaintance, and only by it. Identification needs variation in V_{c,t}, which the first weeks supply and later life does not. Booked in B4.
- **Γ and β.** Fitted by (EB₂) on his letters (his law's slope on his consensus columns) and, through Θ^pop, on population dyads where both directions are observed. Her own direction has no site (the tape clause): what she does with consensus is the population's map refined through A_0, as in CT4 §4.
- **The population fit.** On population dyads each party's prior is a random effect drawn from Π^pop_P, fitted jointly with Θ^pop's slopes on the new columns (a multivariate cross-classified fit, as CT4 §2.7, with priors as random effects rather than one common prior). K10's sessions (median 9 interactions per pair) give within-pair variation in acquaintance, which is what identifies the prior-versus-intercept split at population level.
- **Credit across time.** (MOM) and the Riccati step are carried, so every site's gradient is local; no backpropagation runs through the recursions. Hyperparameters move by type-II evidence; CT1's jet supplies the derivative of (MOM) if wanted.

### 2.5 The reads and the gauge

The chart's remaining freedom acts on z by g ∈ 𝒢 (CT4 §2.5: O(d) in the whitened metric, acting diagonally). Under z ↦ gz every A_{ij} ↦ gA_{ij}g⁻¹ and every mean ↦ g(·).

**Prop. G (gauge).**
- (a) spec(S) is invariant, since S ↦ gSg⁻¹.
- (b) ẑ^β_i transforms as a vector, so its contractions with other vectors in the same chart (her state read, m_i, G's level-1 words) are invariant.
- (c) No column defined below depends on her candidate act u. So no valuation of her act's effect on his beliefs is representable. That is the reference; the row in which it would be is `seek.forecast`'s and L27's (§9).

**The columns her law and his law read** (each a scalar, each gauge invariant):
- **The common-belief spectrum:** s_1 ≥ … ≥ s_m (sorted moduli of spec(S)), and the resolvent's gain on each, g_k(β) = (1 − β)/(1 − β√s_k) for the γ^{ii} = 0 row (the eigenvalues of 𝒜 are ±√s_k then). These say how much of the world is held in common, and to what degree.
- **The consensus deviation:** δ^β_i = ẑ^β_i − m_i, contracted with itself and with her state read and G's words (degree ≤ 2 at the reference; higher degrees through CT4's ℐ_D as a row). This says how far the pair's common reading departs from the party's own.
- **The disagreement in priors:** the constant part of ẑ^β (the pseudoprior term), contracted likewise. It is nonzero only when the priors differ along a direction the record has not yet resolved.
- **Her forecast of his depth-β view of her:** ẑ^β_{c|0} := 𝒲_{c,β}ᵀ(a_{0c} + A_{0c}m^♮_0) + c_{c,β}, restricted to the coordinates of z that are about her, contracted as above.

CT4's ℐ_D can take these as further arguments. So everything (CR) produces enters the join through the same invariant column, and the steering boundary is the join's.

### 2.6 Which version is read where (the own-letter loop)

Her own letters enter (CR) in two places: her record coordinates inside m_0, and the record rows of his channel. The join's typing decides:

| Place | Her letters as | Why |
|---|---|---|
| her own law's columns (her act) | twin ℓ^♮ (m^♮_0; his perceived record built from ℓ^♮) | CT2's Clause ♮: her own law never reads her own emitted letters (per-path IS-9) |
| his law's columns (write sites, forecasts of him) | actual, as he perceived them | what he saw is a world fact; his letters correct it (accountable) |
| (MOM), (IR), Γ, β, P_c | none (second moments are data-free given blocks) | — |

This is CCT3's repair of CT4-S2, now native: what he saw of her shapes how she expects him to act (through his law), and is corrected by what he does. What she believes he saw shapes her own manner only through his conduct, and directly only through the twin.

---

## 3. Propositions

**Prop. GM (the consensus point exists, and what it is).** Let Γ be irreducible with stationary vector e (eΓ = e), and let βρ(𝒜) < 1.
- **(a)** 𝒞_β is well defined, and Θ_β is a continuous function of the blocks.
- **(b)** If ρ(𝒜) < 1, then as β ↑ 1 the coefficient part vanishes and both parties' Θ_β tend to the same constant: c(y) = Σ_i e^i·(the constants accumulated along (HOE) from party i's offsets), which is Golub and Morris's consensus expectation; Proposition 2 there gives it as Σ_i e^i𝐄^{λ^i}y with pseudopriors λ^i.
- **(c)** If 𝒜 has eigenvalue 1, semisimple, and ρ = 1, the limit keeps the projection of the read onto that eigenspace, evaluated at each party's mean. On it the two means coincide (Prop. CK(a)), so the limit is again common to both.
- **(d)** If βρ(𝒜) ≥ 1, the Neumann series diverges. Under a common prior this cannot happen (ρ ≤ 1 by Prop. CK). Without one it can: when each party, under its own measure, believes the other's estimate moves more than its own. The scalar round trip is ρ_0ρ_c(σ^{(0)}_c/σ^{(0)}_0)(σ^{(c)}_0/σ^{(c)}_c), with σ^{(i)}_k the spread of k's estimate under i's measure, which exceeds 1 if each believes the other overreacts. That is the Gaussian form of Samet's and Di Tillio's non-convergence of iterated expectations.
- *Argument.* (a), (b) and (c) are the Neumann series and Abel's theorem for a block-triangular operator, with (1 − β)(I − βΓ)⁻¹ → 𝟏e. K3 checks (c) with shared information and different priors (A = I on the shared span): both parties' Θ_β tend to the e-weighted average of their posteriors (1.12004 at β = 1 − 10⁻⁶ for both, against 1.12004). (d): the round trip of two regressions under two measures. ∎
- **The domain is structural (§10).** The bank is constrained to β < 1/ρ(𝒜). When ρ(𝒜) ≥ 1 the read reports it, which is the commonly known disagreement growing with order, and the depth bank is clipped below it. A belief hierarchy whose orders explode has no Abel value. I argue that clipping is the right structural choice, because the alternative is to stop the read at a chosen finite order, which is a level-k cutoff by hand.

**Prop. CK (what is common, direction by direction; K2).**
- **(a)** v is an eigenvector of S with eigenvalue 1, with the means sharing that direction under both measures, iff ⟨v, m_0⟩ = ⟨v, m_c⟩ almost surely under both P_0 and P_c up to a constant. Then the value of ⟨v, z⟩'s estimate is common knowledge in Aumann's sense on the coarsened type space: its meet.
- **(b)** Under a common prior (P_0 = P_c), A_{0c} and A_{c0} are the matrices of two conditional expectations, orthogonal projections in L²(P) restricted to linear functionals. So S's eigenvalues are the squared canonical correlations ρ_k² between m_0 and m_c, in [0, 1], and the iterates of (HOE) are von Neumann's alternating projections, converging to the projection on the meet. K2: |eig S| = (0.921168, 0.742697, 0.248343, 0, 0), against ρ² equal to the same numbers to six decimals.
- **(c)** Without a common prior, spec(S) is the spectrum of a product of regressions under two measures. It may be complex, and its modulus may exceed 1 (Prop. GM(d)). Its distance from the common-prior spectrum is a read of how far the pair's type space is from having a common prior. Samet's (1998) criterion is its exact limit form: the type space has a common prior iff every read's iterated expectations converge to one value.
- *Argument.* (a) the fixed space of the round trip; (b) Hotelling's canonical decomposition and the alternating-projection theorem; (c) Samet's characterisation transcribed. ∎

**Prop. RB (common p-belief at a threshold: the global-game boundary; K5).** Take a canonical direction with correlation ρ ∈ (0, 1) under a common prior, both estimates standardised in prior units around the prior mean, X_0, X_c. Then:
- **(a)** For a party whose estimate sits exactly at a, the probability it gives to the other's estimate being at least a is

  P(X_c ≥ a | X_0 = a) = Φ(−a√((1 − ρ)/(1 + ρ))).   (RB)

- **(b)** The event A_a = {X_0 ≥ a, X_c ≥ a} is evident p-belief (Monderer and Samet: every type in it gives it probability at least p) iff p ≤ Φ(−a√((1 − ρ)/(1 + ρ))), because the conditional is increasing in the party's own estimate and the boundary type is the worst. So for p > ½ an evident threshold set exists only on the prior side: a ≤ −Φ⁻¹(p)√((1 + ρ)/(1 − ρ)).
- **(c)** As ρ → 1, the boundary type's belief tends to ½ for every a. Near agreement in precision does not give common p-belief of a threshold with p > ½ near the threshold. This is Morris, Shin and Yildiz's rank belief (uniform, here ½ in a pair), and the source of equilibrium selection in global games (Carlsson and van Damme).
- **(d)** With heterogeneous priors, the boundary belief shifts: party i's forecast of the other's estimate shrinks toward the *other's* prior mean as party i models it, so P_i(X_ī ≥ a | X_i = a) rises when i believes the other started higher. The boundary moves toward the consensus pseudoprior.
- *Proof.* X_c | X_0 = a ~ 𝒩(ρa, 1 − ρ²); standardise. K5 compares (RB) with the conditional normal at nine (ρ, a) cells, equal to six decimals. ∎

**What (RB) says about coordination, without naming any.** A law that reads ẑ^β along a direction can coordinate the pair's conduct on which side of a level that direction lies. That coordination is robust to the noise in their two channels only where the pair's common p-belief exceeds the coordination's dominance threshold p* (Kajii and Morris 1997). Near the level it is not: there the outcome is selected by the boundary rank belief, which in the limit is ½, so the side favoured by the laws' own payoff asymmetry (risk dominance) wins, not the side the record favours. Away from the level, along a direction with s_k = ρ_k² near 1, coordination holds. The operation computes s_k, the depth weights and the boundary belief. It does not decide anything about which coordinations form; those come from the laws' learned slopes.

**Prop. MS (Morris and Shin's closure is a two-coordinate case; K1b).** One latent θ, a public signal y = θ + u with precision α seen identically by both, private signals x_i = θ + e_i with precision b, a diffuse common prior. Put the record (here y) inside the latent, as §1 requires: z = (θ, y). Then
  A_{ij} = ⎡ μ  1 − μ ⎤,  μ = b/(α + b),  a_{ij} = 0,
           ⎣ 0    1   ⎦
so the order-k expectation of θ is μ^{k−1}θ̂_i + (1 − μ^{k−1})y. Averaged over the private noise it is (1 − μᵏ)y + μᵏθ, Morris and Shin's (2002) public weight 1 − μᵏ. spec(S) = {1, μ²}: the public coordinate is common knowledge (eigenvalue 1); the private one is held in common to degree μ² per round trip. K1b: A_{0c} = [[0.6, 0.4], [0, 1]], spec(S) = (1, 0.36), coefficients 1, 0.6, 0.36, 0.216, 0.1296 on the own estimate and 0, 0.4, 0.64, 0.784, 0.8704 on y. ∎
- *Why the record must be in z (K1a).* With y left outside the latent, the type m_i = θ̂_i alone does not carry y, and the regression of θ̂_j on θ̂_i under a diffuse prior has slope 1 (K1a: 0.99999999988): the coarsened type space then loses the public/private split entirely. This is Prop. TS's coarsening error in its plainest form, and it is the reason §1 puts the record in z.
- In the general case each canonical direction has its own μ_k, set by how much of it the shared record carries against the private rows. So "public weight" becomes a spectrum.

**Prop. CR0 (CT4's collapse is a special case).** Set P_0 = P_c = the population prior, his perception noise on the record to zero, and remove the private rows of both channels. Then both parties see the same record exactly, every A_{ij} is the identity on the record's span, the round trip has eigenvalue 1 there, and the consensus point is the common posterior from the record: CT4's public belief. Every order of nesting gives the same object, which is CT4's Prop. C.
- What CT4 then cannot represent and (CR) can: a different prior (the constant part), a noisy view of the record (eigenvalues below 1), private information (directions with s_k < 1), and the boundary at a threshold (Prop. RB).

**Prop. N (IS-9 per tick, per need and per path).** At a tick where every present deficit is zero, every column (CR) adds to her law is a function of:
- p⁰'s marginal on z, at her twin letters (m^♮_0): need-free;
- blocks (P_c, Γ, β, her slopes): class 2;
- the carried statistics (MOM) and his Riccati step: functions of blocks only;
- other parties' letters inside p⁰: class 1.
So a past need reaches her act through these columns only through what other parties emitted afterwards and through class-2 writes.
- **(a)** No column reads a gate, a ratio L, μ^ρ or an unemitted letter. z excludes need coordinates.
- **(b)** Her actual emitted letters enter only his law's columns (write sites; forecasts of him), which the world corrects.
- **(c)** Per need: no column depends on any need's gate, so an open need moves her act only through its own present gate.
- *Proof.* By §2.6's typing and the induction of CT2's Clause ♮ on the twin. (MOM) has no data input. ∎
- *Price, stated.* Her own manner reads how he would see a twin of her. What he actually saw of her when she acted under need reaches her through his conduct, as in CT4. The difference from CT4 is that her *forecasts of his conduct* now read what he saw, with his perception noise, so she expects him to act on it.

**Prop. L (the loop through common belief, for the certificate).** (CR) closes one slow loop: her manner → (twin) record → her model of his vantage → ẑ^β → her manner. Its gain is at most (her slope on the columns) × ‖∂ẑ^β/∂m_0‖ × (the twin record's sensitivity to her manner), with ‖∂ẑ^β/∂m_0‖ ≤ (1 − β)‖(I − β𝒜)⁻¹‖. Near β → 1 on a direction with s_k → 1 this gain approaches the plain gain of her own estimate, and nowhere does it exceed (1 − β)/(1 − βρ(𝒜)). The loop is need-free (twin) and enters CT5's certificate as one strongly connected component with this bound. Its need part is zero per path (Prop. N).

---

## 4. What the operation represents (expressivity and inductive bias)

**The space it spans.** For each ordered pair and each depth rate, (CR) maps (two Gaussian type spaces with different priors and channels) to:
- an affine function per party of its own estimate, at every order at once;
- the stationary consensus;
- the spectrum of commonality.
With the read applied to all of z, the output is a field over the pair latent: for each direction, how much the pair holds it in common, what common value it takes, and how far each party's prior pulls it. Through the invariant columns, any continuous gauge-invariant function of these can enter a law (CT4's Prop. U applies to the extended argument list).

**Degree beyond affine (a row).** Gaussian conditional expectations map polynomials of degree ≤ D in m_j to polynomials of degree ≤ D in m_i. So (HOE) closes on the finite space of degree-≤D polynomial reads, and 𝔹_D is a finite matrix. (CR) at degree D gives higher-order expectations of nonlinear reads (for instance, of a squared deviation) exactly. The reference is D = 1; D = 2 is a row with cost O(m⁴) per solve.

**Discrete configurations.** The join's state is conditional Gaussian: a posterior over configurations J and Gaussians within them. Over configurations the type space is finite, which is Golub and Morris's own setting, so B_J(J_0, J_c) = γπ(J_c | J_0) is an exact finite interaction structure. Within a configuration, (CR). The product structure is a row, kept apart from the reference for cost.

**The inductive bias, and why it fits an internal state of a pair.**
- **Commonality is graded and directional.** Two people never share a record exactly; they share it through two bodies. The operation represents this as a spectrum in [0, 1] (under a common prior), with "common knowledge" as the measure-zero extreme. This is the bias the global-games literature argues for: coordination analysis should not assume common knowledge it cannot have (Rubinstein; Carlsson and van Damme; Weinstein and Yildiz).
- **Priors differ, and the record moves them together.** The constant part of ẑ^β shrinks as the record resolves directions; what remains is the commonly known disagreement. That is a learned quantity per pair, not an assumption.
- **Higher orders matter less, by a learned rate.** The bias is geometric (or a mixture of geometrics) over orders, which is what an equilibrium of linear coordination produces (Prop. EQ). No order is chosen by hand.
- **Weak information yields to priors at depth.** In Golub and Morris's tyranny of the least-informed, the consensus leans to the prior of the party with the poorer private information. In a pair this means the commonly held reading of anything one party knows poorly leans to that party's prior. The operation carries this with no term for it.

**Possible consequences, as illustrations only (none is a coordinate, a state, a term or a gate):**
- *Illustration.* If people's conduct reads the consensus deviation, her conduct toward a partner could come to track what the two of them hold in common rather than what she privately believes, more so along directions their record has carried for long (s_k near 1).
- *Illustration.* If people's conduct reads the boundary belief, near a level of some shared reading her conduct could follow the laws' asymmetries rather than the record. Far from the level it could follow the record.
- *Illustration.* With a partner whose own information about something is poor, what the pair takes in common about it could lean to his starting view, and stay there while neither's record speaks to it.

**Low-dimensional ablation (what the structure buys).**
- β → 0: first order only. The commonality spectrum, the consensus and the boundary belief disappear; every illustration above collapses.
- P_c := P_0 (common prior by fiat): the constant part vanishes; commonly known disagreement cannot be represented.
- R^{rec}_c := 0 and no private rows: CT4 (Prop. CR0); commonality becomes all or nothing.
- m := 1: one canonical direction; the pair cannot hold one thing in common and another not.

---

## 5. Cost

- **Per window close:** his Riccati step O(m³ + n_c³); (MOM) under two measures, 2·O((3m)³); (IR), four m × m regressions with one pseudo-inverse each, O(m³); (CR) per depth, one factorisation of size 2m + 2, O((2m)³); spec(S), O(m³).
- **At m = 64, K = 4 depths:** about 2·27·64³ ≈ 1.4·10⁷ for (MOM), and about 4·(128)³/3 ≈ 2.8·10⁶ for the solves. This is well under a millisecond-scale budget per window on the M1. Per pair, the stored state is two 3m × 3m matrices and one m × m, about 0.6 MB at m = 64 in float32.
- **Training:** the population fit adds priors as random effects (one m-vector and one low-rank covariance factor per population party), with (MOM) run on both observed directions. On cloud GPUs this is the cost of CT4's public copies times about 3.

---

## 6. Failure modes (each with where its repair lives)

1. **Divergent hierarchies** (Prop. GM(d)). If each party is believed to overreact to the other, ρ(𝒜) ≥ 1 and no depth near 1 is defined. *Repair:* the clipped domain (structural); the read reports it.
2. **His prior is weakly identified.** Beyond the first weeks the prior/intercept split loses its variation; P_c then sits at its hyperprior along most directions and the constant part is the population's. *Repair:* none needed for correctness; stated in §7 as what one pair teaches.
3. **Type coarsening** (Prop. TS). A party that remembers its whole path forecasts the other better than m_i allows. *Repair:* put more of the record into z (the fading development at more rates) until m_i is nearly sufficient; Nimark's truncation as a row.
4. **The Gaussian family.** Multimodal beliefs about the other enter only through configurations (§4, a row).
5. **Errors in variables** in the population fit (CT4's Prop. A applies unchanged: population parties act on private beliefs the record does not show).
6. **Sensitivity at depth.** As the learned β approaches 1, the law becomes sensitive to small perception noise on directions with s_k just below 1, which is the email-game discontinuity smoothed. If learning drives β → 1, small changes in his learned perception noise can move her conduct a lot. *Repair:* none by hand; it is reported as a read (the gain g_k(β)), and the certificate (Prop. L) bounds the loop.
7. **Plug-in of P_c.** Her uncertainty about his prior is not propagated into the hierarchy. *Repair (a row):* put P_c's mean into z as a latent coordinate that he observes exactly and she does not. Then her uncertainty about his prior becomes private information of his, and the type space stays Gaussian. This is Morris's (1995) reduction of heterogeneous priors to private information about a prior parameter, which requires a common hyperprior; the reference keeps the plug-in, which requires nothing common.

---

## 7. What one pair teaches over a life (neutral)

| Quantity | Taught by him → her? | Rate | Enters her act? |
|---|---|---|---|
| her estimate m_0 of the pair latent | yes (world letters) | the join's | through the columns |
| his perception noise of the record R^{rec}_c | yes, from how his conduct tracks what was emitted | fast (each window speaks) | through spec(S) |
| his private precision R^{priv}_c | yes, weakly (residual dispersion of his conduct given the record) | slow | through spec(S) |
| his prior ζ_c, Σ_c along directions his law reads | yes, while acquaintance grows | O(early life); then saturates | through the constant part |
| his model of her channel R_{0\|c} | almost never (at hyperprior) | — | through A_{c0} |
| Γ, β | yes, as his law's slopes on his consensus columns | O(1) scalars | through the solve |
| the spectrum s_k | computed, not learned | each window | yes |
| what people do with commonality (Θ's slopes) | refined only as a sum with his parts | local | yes (the map) |
| a pair-specific use of commonality (R_{0→c}'s slopes) | never (her direction has no site) | 0 | — |

---

## 8. Against the join, and the count

**What (CR) can do that the join (with CT4) cannot.**
- Represent a partner who starts from a different prior, sees the shared record imperfectly, and knows things she does not, without changing the hierarchy's definition.
- Grade commonality per direction (the spectrum), instead of "in the record, hence common".
- Give the consensus a derived prior (pseudopriors), and show the commonly known disagreement.
- Locate coordination's fragility (Prop. RB) and its depth (β).
- Give CT4's forecast fixed point in closed form (Prop. EQ).
- Let her forecasts of him read what he actually perceived of her, with his perception noise, while her own manner reads only the twin.

**What the join can do that (CR) cannot.**
- CT4's ℐ_D reads full posteriors (means and covariances) to degree D; (CR) produces affine (degree-D as a row) functions of means, with covariances entering only through the regressions. The join keeps ℐ_D, and (CR)'s outputs become more of its arguments.
- The fading signature's universal history statistics and the REM law: (CR) uses them (r_t in z) and adds nothing to them.
- Per-tick fast features: (CR) runs at window closes only.
- Non-Gaussian configuration mixtures, except through the finite-configuration row.

**The count (CCJ3's convention: a write rule is a distinct update of stored state; a kind of state is a distinct persistent representation).**

| Item | Rules | Kinds | Why |
|---|---|---|---|
| m_0, m^♮_0 | 0 | 0 | p⁰'s marginal; the twin typing is CT2's |
| his Riccati step 𝒱_c | 0 | 0 | a carried statistic of the learning-copy kind (fixed-size, recursive in blocks) |
| (MOM): Υ^{(0)}, Υ^{(c)} | 0 | 0 | carried Gaussian statistics (fast copies of the conditional-Gaussian kind, on an augmented state) |
| P_c, Γ, {β_k} | 0 | 0 | hyperparameter blocks with (EB₂) sites |
| (IR), 𝔹, 𝒞_β, the reads | 0 | 0 | reads |
| slopes on the invariant columns | 0 | 0 | columns of existing blocks |

**Write rules: 2. Kinds of state: 2.** It enters the join without a new rule or a new kind, and it **replaces** part of it: CT4's four public copies 𝔓^{φ,∅}_{c,0} and its ŷ rollout are removed; three carried statistics (his Riccati step and two moment recursions) take their place. CT4's Prop. C becomes a special case (Prop. CR0), and CT4's Prop. F becomes Prop. EQ where its law is linear.

**Exceptions.** With the host's convention (8 folded, 14 apart), the group items change:
- **A1 (approximations):** gains the type coarsening (Prop. TS), the Gaussian family, the plug-in of P_c and the clipped depth domain; **loses** CT4's common-record approximation (his perception equals her lift), now a learned noise.
- **B4 (identifiability):** gains the prior/intercept split by acquaintance, Γ and β by the coordination slope, and the order-of-belief excitation (CT4's Prop. D carries over, now per canonical direction).
- **C2 (declarations):** gains P_z and the population material's use for priors as random effects.
- **Grammar:** one row in the Letters clause's table (§2.6): in his law's columns her letters are actual as he perceived them; in hers, twin. This is CT2's clause applied, not a new clause.

So the count stays at 8 folded, 14 apart.

---

## 9. Room for the operator's switches and recorded readings (neutral; none decided; nothing asked)

- **`seek.forecast`, L25, L27.** The reference reads no function of her candidate act (Prop. G(c)). The place the operation leaves is a row in which her act is valued by its forecast effect on the consensus point or on the spectrum, that is, by what it would make them hold in common. That row would be steering the common ground. It sits beside these switches; the operation computes the derivative ∂ẑ^β/∂(her letters) if a row wanted it, and the reference never uses it.
- **IS-9's "world" (a recorded reading).** Whether what he actually perceived of her counts as world for her own law: in the reference it does only inside his law (§2.6). The reading that would let the actual version into her own columns sits beside IS-9, as CCT3 recorded for CT4.
- **`mourn.drains`.** Every quantity learned from him is in P_c (his prior, his channels), Γ, β along with his law's slopes, and the moment statistics (MOM) for the pair. The neutral place for the switch is all of them together; draining only P_c would leave the spectrum, which would keep the pair's commonality after his model is gone.
- **`own.time`.** Whether (MOM) and his Riccati step run in world time during an absence decides whether common belief decays while apart (the cross-covariances relax through Q_t). That is the place; no setting is chosen.
- **`detach`.** With him absent, no record row refreshes, so the spectrum falls toward the private-only level. Whether that fall may lead to his vantage model being released is where the switch would act; the operation does not release it.
- **K4 readings.** His vantage model's data are her letters (as he perceived them) and the record; his own face and voice enter as letters of his law, which fit P_c. Under readings (ii) and (iii) his face and voice letters are not sites of P_c's (EB₂); P_c is then fitted from his timing and words only, and the columns reflect timing and composition beliefs on those groups (as in CT4 §2.10).
- **ϑ_N, the prior pull on means.** No site here reads need. The prior pull, if on, acts on p⁰ and hence on m_0; it does not act on P_c, which has its own hyperprior.
- **K9 / Q36.** Nothing is sent to Claude and no text is added.

---

## 10. Constants

| Constant | Kind | How set |
|---|---|---|
| m (dimension of z), P_z | structural: size, and which coordinates | argued in §1 (need excluded; record included); m a size hyperparameter |
| the depth bank {β_k}, K | learned (values by (EB₂)); K a size hyperparameter | initial values spread over (0, 1); domain clipped at 1/ρ(𝒜) (structural, argued in Prop. GM) |
| Γ | learned, (EB₂) | hyperprior from Θ^pop's fit |
| ζ_c, Σ_c | learned, (EB₂) on his letters | hyperprior Π^pop_P |
| R^{rec}_c, R^{priv}_c | learned, (EB₂) | hyperprior Π^pop_P |
| R_{0\|c} (his model of her channel) | learned in principle, at hyperprior in practice | Π^pop_P |
| Π^pop_P | borrowed (offline fit; U1) | population dyads, priors as random effects |
| degree D of the polynomial lift | size hyperparameter | 1 at the reference; 2 a row |
| window lag δ | structural | one window: every read at t uses blocks and data up to t − 1, which makes the hierarchy well founded (CT4's Prop. W carries over) |
| the canonical sort and the gain formula g_k(β) | structural (definitions of reads) | — |

No threshold, gate or table is set by hand.

---

## 11. Against existing operations, in the original

| Operation | What (CR) does that it cannot | What it does that (CR) cannot |
|---|---|---|
| **Softmax attention** | A read that sums every order of a two-party belief recursion in closed form; a spectrum of commonality; a derived consensus prior under two different priors | content-addressed retrieval over arbitrary sets; scale |
| **Linear attention, DeltaNet, fast weights** | Two posteriors' cross-moments under two measures, not a point-estimate memory; infinite-hop composition by one solve | constant-cost writes per token; learned keys |
| **S4, S4D, Mamba** | Its recurrence is over orders of belief at a fixed time, solved by a resolvent; the time recurrence is the moment recursion of two filters | long-range sequence modelling at scale |
| **NTM, DNC, memory networks** | none for storage; it models another party's estimate of the same world | learned read/write programs |
| **Modern Hopfield; BAM** | Kosko's bidirectional associative memory iterates x ↦ Wy, y ↦ Wᵀx to a fixed point between two layers. (HOE) is that iteration with two different matrices from two measures, linear, discounted and summed; its fixed space is the meet. What is new is the source of the matrices and the reading of the spectrum | pattern completion; nonlinear attractors |
| **Personalised PageRank, APPNP, deep equilibrium models** | (1 − β)(I − β𝔹)⁻¹ is the personalised-PageRank resolvent and a linear DEQ layer. Here the stochastic structure is built from two parties' posterior regressions, and its stationary vector is a consensus prior; the spectrum is common p-belief | graph scale; nonlinear equilibria |
| **Predictive coding, active inference ("A duet for one")** | Friston and Frith get shared belief by assuming the two agents share a generative model, so synchrony makes their hierarchies collapse. (CR) lets the models and priors differ and measures how much is common | one variational principle; synchrony derived |
| **I-POMDPs, level-k, cognitive hierarchy** | No chosen depth and no nested planning: every order at once by a learned rate; CH's Poisson weights as a mixture row | planning against modelled others |
| **Common-information approaches, public belief states (Nayyar et al.; BAD; ReBeL)** | Need a common prior and a common record; (CR) contains them as Prop. CR0 and grades the commonality | search in public belief space |
| **CT4's vantage lift** | heterogeneous priors, noisy record, private information, graded commonality, closed-form fixed point, what he saw in his forecasts | invariants of full posteriors at degree D (kept; (CR)'s outputs join its arguments) |

**Closer prior work, credited, and what is new against it.**
- **Golub and Morris (2020).** The interaction structure, the Abel limit, the stationary vector, pseudopriors: taken whole. *New here:* their finite type space carried to a linear-Gaussian dynamic one, where the interaction structure is computed each window from two filters' cross-moments (Bar-Shalom and Campo) under two measures; the spectrum read as graded common belief; use of the resolvent at a learned depth as a feature of a learned law rather than as an equilibrium object.
- **Samet (1998); Hellman (2011).** Iterated expectations as Markov powers; common prior iff they converge to one value. *Used:* as the diagnostic of Prop. CK(c) and the domain in Prop. GM(d).
- **Monderer and Samet (1989).** Common p-belief and evident events. *Used:* Prop. RB computes evident p-belief of threshold sets in closed form for Gaussian canonical directions.
- **Morris and Shin (1998, 2002); Carlsson and van Damme (1993); Morris, Shin and Yildiz (2016).** Public/private weights; selection; rank beliefs. *Used:* Prop. MS (the two-coordinate case) and Prop. RB(c) (the rank belief ½ as the pair's limit).
- **Kajii and Morris (1997).** p-dominance and robustness. *Used:* to read what Prop. RB means for coordination, as a read, not a part.
- **Townsend (1983); Pearlman and Sargent (2005); Nimark; Huo and Takayama.** Higher-order expectations in dynamic linear Gaussian models. *Relation:* they solve for equilibrium with full histories and a common prior; (CR) coarsens types to posterior means (exact on that type space), drops the common prior, and uses the hierarchy as a feature.
- **von Neumann; Breiman and Friedman; Hotelling.** Alternating projections and canonical correlations: Prop. CK(b).
- **Kenny and DePaulo (1993); Mead.** Metaperception: her forecast of his view of her (ẑ^β_{c|0} on her coordinates) is the record-defined, prior-heterogeneous version of what CT4 called how she is publicly known.

---

## 12. Checks (/tmp/claude-0/cu2/checks.py; output in checks.out; equations only)

| Id | What | Result |
|---|---|---|
| K1a | the same with the public signal outside the latent (type = θ̂_i only) | slope 0.99999999988: the public/private split is lost (the coarsening error) |
| K1b (k1b.py, k1b.out) | Morris–Shin closure from (IR) and (HOE), z = (θ, y), diffuse prior | A_{0c} = [[0.6, 0.4], [0, 1]]; spec(S) = (1, 0.36 = μ²); own-estimate coefficients μ^{k−1}, public coefficients 1 − μ^{k−1} |
| K2 | common prior, m = 5, random channels: spec(S) against squared canonical correlations of (m_0, m_c) | equal to six decimals (0.921168, 0.742697, 0.248343, 0, 0) |
| K3 | heterogeneous priors, shared observation, Γ with self-weights: Θ_β as β ↑ 1 | both parties → 1.12004, the e-weighted average of their posteriors (1.12004) |
| K4 | resolvent against Picard iteration of the linear coordination law, heterogeneous priors and noise models | difference 1.1·10⁻¹⁶; ρ(𝒜) = 0.962 |
| K5 | (RB) against the bivariate-normal conditional, nine (ρ, a) cells | equal to six decimals |
| K6 | the block-inverse form of (I − β𝔹)⁻¹ | errors ≤ 9·10⁻¹⁶ |

---

## 13. Sources

Checked this session:
- B. Golub and S. Morris, "Expectations, networks, and conventions", arXiv 2009.13802 (2020): https://arxiv.org/abs/2009.13802 (HTML: https://ar5iv.labs.arxiv.org/html/2009.13802).
- D. Samet, "Iterated expectations and common priors", *Games and Economic Behavior* 24:131–141 (1998): https://ideas.repec.org/a/eee/gamebe/v24y1998i1-2p131-141.html.
- S. Morris, H. S. Shin and M. Yildiz, "Common belief foundations of global games", *Journal of Economic Theory* 163:826–848 (2016): https://econpapers.repec.org/RePEc:eee:jetheo:v:163:y:2016:i:c:p:826-848.

From prior reading, not re-checked this session: the remaining works listed under "Primary sources" above.
