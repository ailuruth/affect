# Critic CCW2 on round CW: originality against prior work, and expressivity

Critic CCW2, round CW (a deepening round; full pace), 2026-12-14. Angle (00-brief.md, Critique table): originality against prior work, read in the original (ML, neuroscience, physics, mathematics); what is genuinely new; expressivity against attention, SSMs, memories and each field's own standard operation.

## Summary table

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| CW1 the join written once with round CV's parts | 2 | 4 | no |
| CW2 her senses at the edge of the family | 2 | 3 | no |
| CW3 beliefs about beliefs where her act reads them | 1 | 4 | no |
| CW4 frames in the purification chart | 2 | 2 | no |
| CW5 what lasts on a need-free clock | 1 | 3 | no |
| CW6 held, fed and forgotten, and the labelled window | 2 | 2 | no |

**Most original: CW5.** Its split of one block's data by provenance, so that need may sample evidence but never the prior over change, has no counterpart I could find in change-point filtering, survival analysis, or forgetting in adaptive filters. **Boldest: CW6.** It stakes the whole tick on one gain-free verdict under every reactivation pattern, and it routes Claude's existing drafts by an exact dependence label. (Seconds: CW2 for originality, through misfit converted into occlusion with two readers; CW4 for boldness, which refuses to amend the count and removes every extra call.)

**Read, as the brief binds.**
- Round CW's 00-brief.md and problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles.
- constraints.md §§1–3 as the designs carry them: IS-9, K9, K10, K13.
- report.md: the summary after round CV, Report 98, and the open-questions list.
- Round CV's critiques: critic-CCV2.md in full (my predecessor), and the CW slot tables and objections against each parent in CCV1 and CCV3, as the designs' ledgers quote them.
- The "Fields used so far" list in op-round-CU/00-brief.md, plus round CU's five new fields.
- CW1–CW6:
  - CW2, CW3, CW4 and CW6 §§0–5 and their comparison sections in full;
  - CW5 §§0–12 in full;
  - CW1 §§0–2.7, 4, 6 (head) and 7 in full, the rest skimmed;
  - every constants, ablation and source table skimmed.

**The repository was searched before anything is called uncredited.** I searched research/ for: Lepski, Vapnik / structural risk, double-talk, Hammerstein, Stenger, Cooke, MNAR, Moreira / Wichert / quantum-like Bayesian, Khrennikov, Bhattacharyya, Rothblum, taint, provenance, Denning, implicit / backward Euler, time change / operational time, Fill, Nimark, Huo, Rantzer, Lan–DeMets.
- **In the record:**
  - double-talk freezing of room-path adaptation: CV1, CW1 (χ^{K4}), and many earlier rounds;
  - Hammerstein and Stenger–Kellermann: CW2;
  - Cooke's missing-data perception: CW2 and earlier rounds;
  - Ozawa–Khrennikov's instruments: CU4, CV4;
  - provenance semirings and taint tracking as precedents: CB1, CB3 and CJ4's provenance-typed tick;
  - information-flow typing as a field: CI2, after Gorinova et al.;
  - "conjugate Bayes is backward Euler": CS4, after Ollivier, Khan and Rue;
  - Fill 1991, Nimark, Huo–Takayama: CW3;
  - Rantzer 2015: CW6.
- **Not in the record:**
  - Lepski's method and its ordered "smallest accepted" form (Lepskii 1990; Spokoiny and Vial 2009);
  - structural risk minimisation (Vapnik and Chervonenkis 1974);
  - quantum-like Bayesian networks (Moreira and Wichert 2014, 2016) and Khrennikov's interference formula for contextual probability;
  - Rothblum's index theorem (1975) and Schneider's marked reduced graph;
  - secure multi-execution (Devriese and Piessens 2010) and faceted execution (Austin and Flanagan 2012);
  - the information-time clock of group sequential designs (Lan and DeMets 1983);
  - the essential-variable reading of a set function's Möbius support;
  - the incentive-salience gain model (Zhang, Berridge, Tindell, Smith and Aldridge 2009);
  - the pseudo-spectral and lifting literature on non-reversible chains (Diaconis, Holmes and Neal 2000; Paulin 2015);
  - Desoer and Haneda 1972 on backward Euler contractivity.

**Source status.** "Checked" means I saw an abstract, record or summary this session by web search. "Prior reading" means I did not re-check it. See §11.

**Checks** (/tmp/claude-0/ccw2/check.py; output in check.out). These are four identities on random numbers. None models her, a partner or a scenario.

| Id | What | Result |
|---|---|---|
| K1 | CW6's label: the union of a set function's Möbius support, against the set of its essential variables (indices whose flip changes the value somewhere), over 2 000 random functions on up to 4 indices | 0 mismatches. The label of Prop. LW is the essential-variable set |
| K2 | CW4's (HALF) weight update for two configurations, real amplitudes, C₁₂ = cos θ, against the quantum-like interference law p = K₁²p₁ + K₂²p₂ + 2K₁K₂√(p₁p₂)cos θ | equal to 1·10⁻¹⁶ |
| K3 | CW3's Prop. NA(b–c) on scalar types: the numerical abscissa of D_e^{½}ΓD_e^{−½}, against λ_max of the additive reversibilisation ½(Γ + Γ̂), over 500 random non-reversible Γ with 3–5 parties | equal to 2·10⁻¹⁵. The bound is the reversibilisation's spectral bound |
| K4 | CW6's Prop. GF identity, 1 − d = m·k, for a branch mixture of two implicit steps | 3·10⁻¹⁷ |

**Grades** (as CCV2). Fatal: no repair keeps the core. Serious (S): a claimed novelty is pre-empted, a load-bearing statement fails as written, or two designs contradict each other on something the join must settle. Minor (m): a missing credit or a framing to correct, with no effect on the core. Every objection carries a repair.

---

## 1. Round-wide findings

1. **No design adds a write rule.** Five designs are at 2 kinds of state outright. CW4 is at 2 kinds only by a reading that is invariant under nothing (§5, CW4-S2). The rest of the round's repairs are credits, restated claims and choices between siblings.

2. **Convergences, each found independently.**
   - **The edge of the family.** CW1's Prop. EDGE (the commit raises the family's order on solo windows; windows outside the calibration hull are occluded) is the static, one-rung corner of CW2's per-window ladder. CW2 dominates on adaptivity, and CW1 dominates on support: CW2 has no rule for emissions outside the hull where ε̂ was fitted (CW2-S2). The join takes CW2's ladder with CW1's hull as its out-of-support rung.
   - **Intake reads observation only.** CW1 (OBS) and CW2 (INV^∂) wrote the same two-reader split. CW2 adds the observed-mass argument m^b and the mask-aware detector.
   - **Neutral directions, four times.** Each design contributes one piece of the neutral set:
     - CW5's Prop. SC: the neutral set of ℛ♯ on a block is ker A, plus the unreactivated blocks;
     - CW3's Prop. ONE(c): the meet and the constants;
     - CW4 §7.3: C at θ = 0, and C at zero hazard;
     - CW1's (n1)–(n3) and CW6's sources (a)–(d).

     CW6 is the frame that holds them all: they are its held sources, its fed sinks and its merged cyclic nodes. CW1's Schur-complement margin (e) is CW6's cyclic case, where CW6 shows the comparison root is always above 1 (§2.1), so CW1's report is uninformative there and CW6's Prop. MG is needed.
   - **Labels for Claude's drafts.** CW1's (UNION) label U_s (every need open at a turn whose word differs from the twin's) contains CW6's Möbius label L_s under the public-record reading. L_s is exact (K1: it is the set of needs the turn's word and onset actually depend on). CW4 removes the vertices' need for any call (Clause U), which is compatible with both.

3. **Contradictions the join must settle.**
   - **The age of a block.**
     - CW1 §2.5 removes gated exposure only from the hazard's data. Injection still runs on the full information age τ, so need ages blocks and lowers the prior mass of change on them.
     - CW5 counts age, injection and hazard data on the need-free clock τ^ν (Prop. NF(a)).
     - These differ per path, and CW5's form is the one that satisfies the class-2 sentence CW1 itself adopts (CW1-S1).
   - **The gap prior.** CW1 keeps Σ_δ = Σ^e with φ_δ a population constant. CW3 replaces both with the body program's Jacobians and the habit's dispersion (G). A population φ_δ is still a block whose estimand is the persistence of need gaps, only estimated on other people (CW1-S2).
   - **The gate.**
     - CW1: μ = 1[c(x) > 0]·(1 − e^{−c(x + V_θ)}). This is exact at zero deficit, but a learned potential can still drive an open gate to 0 and jump it at the boundary.
     - CW2: μ = 1 − exp(−c(x)·e^{v}). This is continuous and monotone in the deficit, and the learned part is a gain.
     - The two agree on IS-9. CW2's form is the known shape of state-dependent incentive gain (CW2-m2) and should be the join's.
   - **Need-shaped exposure: ignorable or excluded?**
     - CW3's Prop. NB argues that write-copy sites under need-shaped exposure are unbiased by Rubin's (1976) ignorability when the conditional model is right.
     - CW5's C5 shows a pooled-hazard bias, but only by making gated exposure five times as jump-prone, which is a hazard model that omits a covariate.
     - Both are right in their own terms. The join must say one sentence: need-shaped sampling is ignorable for evidence under correct specification, and the need-free clock is adopted for the prior over change *per path*, not because pooled exposure is biased in expectation (CW5-m1).

4. **Pre-emptions from outside the record**, each with the design that needs it:
   - CW2's ladder is Lepski's ordered selection and structural risk minimisation, applied with AEC's double-talk freeze (CW2-S1).
   - CW3's n-party bound is standard L² theory of non-reversible Markov operators (CW3-S1).
   - CW4's √w transport is the quantum-like Bayesian network's interference law (CW4-S1, K2).
   - CW5's "learned envelope" and per-block semi-contraction are textbook identities (CW5-S1).
   - CW6's held/fed/cyclic typing with Jordan chains is Rothblum's index theorem, and Clause LW is secure multi-execution with the essential-variable label (CW6-S1, S2, K1).

---

## 2. CW1: the join written once with round CV's parts

### 2.1 Strongest form
- One point of 𝒬⁺ plus the store, with two rules.
- The twin runs only programs.
- The microphone is split by the invariant with the echo tail in the design's support.
- Intake reads only the data share.
- Gates read the deficit.
- The pair column is CV3's access resolvent in the act copy.
- Every belief with sites forgets by ℛ♯, with a need-free hazard.
- The certificate is semi-contraction by a Schur complement on the neutral part.
- Claude's role sits on existing calls (AG plus union pieces).
- CV4's frames stay out.

It is the first host in which every CV critic's serious objection has a written disposition, and its claim of novelty is honestly limited to composition (§7).

### 2.2 Prior work
- Its components are credited as in CV1 and CCV2.
- New in the record:
  - (OBS), the typing of readers by consumption, is Cooke et al.'s (2001) missing-data perception typed by consequence (CW2 credits it; CW1 does not);
  - Prop. EDGE's family selection on solo windows is AEC's double-talk-gated adaptation (standard; checked) together with ordered model selection (CW2-S1).
- Its certificate (a)–(e) is the Schur-complement test for singular M-matrices (Berman and Plemmons, credited). Its reported margin (e) is the Perron–Frobenius fact CW6 states.

### 2.3 What survives as new
- Reader typing over a whole agent: posteriors for beliefs, data shares for satisfiers, programs and invariants for her own law.
- The class-2 estimand sentence applied to a gap block and a hazard together.
- The count with every round-CV part in place.

### 2.4 Expressivity
- Unchanged from CV1, plus exactness of the twin on every direction without a model.
- It loses p dimensions of hearing per emission window against a carried echo canceller, which is the honest price CW1 states.

### 2.5 Objections and repairs
- **CW1-S1 (serious; contradiction with CW5). Need still ages her blocks.**
  - Problem: CW1 removes gated sites from the hazard's data, but (R1) injects mass by S(τ) on the full information age. A block reactivated mostly under need becomes old fast, and its barrier B(τ) rises. So need lowers the prior probability that it is ever revised. That is the prior over change being need-shaped per path, which CW1's own sharpened line (ii) forbids for class-2 blocks.
  - **Repair:** take CW5's τ^ν for age, injection and hazard data (CW5 (AGE^ν), (HAZ^ν)). Gated sites remain evidence. Cost: CW5's retired branch per labile block.
- **CW1-S2 (serious; contradiction with CW3). The gap's persistence is still a need-measuring block.**
  - Problem: Σ_δ = Σ^e with "φ_δ a population constant" moves the estimand (how long need's departures persist) to other people. It does not remove it. It fails CCV3's sentence just as τ_δ did, only on population data.
  - **Repair:** take CW3's (G): the program's own propagation F_x, F_u, J_Y of the habit's dispersion, which has no learned scale or persistence.
- **CW1-m1. Credits.** Cooke, Green, Josifovski and Vizinho (2001) for (OBS). Double-talk detection (Gänsler, Benesty et al.; prior reading) and Lepski / SRM for EDGE (see CW2-S1).
- **CW1-m2. (UNION) is a superset label.**
  - Problem: U_s holds every need open at a differing turn. CW6's L_s holds only those the turn actually depends on, and it adds the strict-reading chain.
  - **Repair:** take Clause LW, with (UNION) as its conservative row.
- **CW1-m3. (SEMI)(e) reports a margin that is always positive on cyclic SCCs.** Any open-gate integrator is in a cycle (coordinate → gate → act → command), and an irreducible nonnegative block of size ≥ 2 has root above its largest diagonal entry. So ρ(S_𝔑) − 1 > 0 says nothing about the true loop.
  - **Repair:** CW6's Prop. MG (merge and solve a quotient Stein inequality), and credit Rothblum and Schneider as in CW6-S1.
- **CW1-m4. (GATE)'s shifted potential.**
  - Problem: x̃ = x + V_θ lets a learned block close an open deficit's gate and makes μ jump at c = 0.
  - **Repair:** CW2's multiplicative gain (Q8), which keeps IS-9 and is continuous.

### 2.6 One operation?
Yes: 2 write rules, 2 kinds. 8 folded, 14 apart, and 15–18 under other conventions, as stated. Each repair above swaps a clause body and adds no clause.

---

## 3. CW2: her senses at the edge of the family

### 3.1 Strongest form
- The edge is split three ways: time (support), form (ladder) and occlusion (irreducible).
- A per-window rung is chosen by a leak predicted from her emission's physics, learned on solo windows where the out-of-family residual is seen exactly, and checked by a nested test.
- Misfit that would leak becomes occlusion.
- A rank threshold from declared physics makes occlusion continuous at silence and monotone in loudness.
- Two readers: beliefs impute, satisfiers only count what was heard.
- Coalescence at joint clips erases the access corner on integrating directions.
- A deficit-gated gain makes every learned anticipation inert at zero deficit.

Q5's closed form of the hierarchy's gap at the sensor (the world's signal on the symmetric difference of two known subspaces) is the cleanest statement of the occlusion corner in the line.

### 3.2 Prior work
- **Ordered model selection.** "Take the smallest model that passes a test against every larger one" is Lepski's method in its ordered form: Lepskii 1990; Spokoiny and Vial 2009's smallest-accepted rule for ordered (nested) linear estimators (checked).
- **Structural risk minimisation** chooses the smallest member of a nested hierarchy whose guaranteed risk is low (Vapnik and Chervonenkis 1974; prior reading). Hendry's general-to-specific modelling is the econometric counterpart.
- **RESET and Hausman** are credited.
- **Echo cancellation.** Adapting the room path only where the near end is silent is the double-talk freeze of every acoustic echo canceller: detect double talk and halt adaptation (checked). Residual echo suppression and Hammerstein/Volterra cancellers are credited.
- **Missing-data perception** (Cooke et al.) is credited for the two readers.
- **Coalescence** is credited (Propp and Wilson).
- **The deficit-gated gain** (Q8): physiological state multiplying a learned value is the incentive-salience model of Zhang, Berridge, Tindell, Smith and Aldridge (2009; prior reading), and Keramati and Gutkin's (2014) drive-reduction form. Here the roles are reversed: the learned part is the gain, the innate cost the base.

### 3.3 What survives as new
- Model selection used as a *routing* decision whose loser is not a worse fit but an occluded subspace, so that model error can only move the boundary between hearing and not hearing. It can never put content of hers into his part. I know of no echo canceller or selection rule that converts misfit into missing data by design.
- The two readers with different admissibility, closing the forecast-satiation route.
- Q5's access corner as a known finite-rank operator, with the emission-blind corollary.
- The rank threshold from declared physics.

### 3.4 Expressivity
- Against softmax attention: one key is annihilated, and the span it annihilates is chosen per query by a learned index.
- Against predictive coding: attenuation is infinite on a selected subspace with no precision estimated (as CV2).
- Against AEC: lower hearing efficiency, in exchange for a per-path statement no carried filter can make.

### 3.5 Objections and repairs
- **CW2-S1 (serious; pre-emption). The ladder is Lepski's ordered selection with structural risk minimisation, adapted only on solo windows as a double-talk freeze.**
  - Problem: new item 1 is stated as "the ladder"; as a selection rule it is not new.
  - **Repair:**
    - credit Lepskii 1990; Spokoiny and Vial 2009; Vapnik and Chervonenkis 1974; Hendry; and double-talk detection in AEC;
    - restate novelty as (i) the loser of the selection becomes occlusion and (ii) the selection's criterion is a leak predicted from emission descriptors, not a fit.
- **CW2-S2 (serious; load-bearing statement). Q2's bound needs ε̂ calibrated where it is used, and need moves her voice out of the solo windows' support.**
  - Problem:
    - Q1(b) itself says a need-shaped louder voice raises the leak superlinearly.
    - ε̂_r is fitted on solo windows with an inverse-propensity weight π_hab/π_act. That reweights within the support; it cannot extrapolate beyond it.
    - Q2(b)'s "the calibration error is observable on her solo windows" holds only at emissions seen solo. On a louder emission never seen alone, δ̂ is unobserved, and the guarantee is a regression extrapolation.
    - This is covariate shift, and the IPW weight is not defined off support.
  - **Repair:**
    - add CW1's envelope as a rung condition: an emission outside the convex hull (or a declared quantile region) of solo emissions takes rung R;
    - or calibrate ε̂ by weighted conformal prediction under covariate shift (Tibshirani, Barber, Candès and Ramdas 2019; prior reading), whose guarantee holds only where the likelihood ratio is bounded, and send the rest to R.
    - Either keeps the core, at more occlusion when she is loud in ways she has not been alone.
- **CW2-m1. Credits.** Zhang et al. 2009 and Keramati–Gutkin for (GATE). New item 5 is a reparametrisation of a known form, made inert at zero by the product.
- **CW2-m2. Coalescence is the grand coupling** of monotone chains, standard since Propp and Wilson and in random dynamical systems as synchronisation by common noise. New item 4 is an application. It is worth stating, but as such.
- **CW2-m3. The two readers in RL terms.**
  - Problem: Dyna-style agents credit model-generated rewards. This design forbids exactly that for satisfiers, and the comparison sharpens Principle 6's "satiable from the world".
  - **Repair:** add the Dyna contrast (Sutton 1990; prior reading) to §6.

### 3.6 One operation?
Yes: 2 / 2, 8 folded, 14 apart. Its own count is correct. S2's repair adds one condition to (ACC) in C2.

---

## 4. CW3: beliefs about beliefs where her act reads them

### 4.1 Strongest form
- Each typed copy is a closed type space whose interim maps all come from one joint law.
- The act copy is the type space of the need-free reader, so every order of belief her act reads is computed, bounded and read in one copy.
- The gap latent's prior is the body program's own propagation of her need-free command spread, with nothing learned.
- n parties sit under a softmax over who weighs whom.
- An honest map of where the bound is 1: never under contraction bounds; neutral on the meet; expansive under prior mismatch, with the depth rate in units of the operator's norm.

### 4.2 Prior work
- **Credited:**
  - Townsend; Nimark; Huo and Takayama; Golub and Morris (who already treat n agents on any network);
  - the random-scan Gibbs self-adjointness (CCV2's S1, now credited);
  - Fill 1991; Dahlquist and Lozinskii; Feingold and Varga; Jafarpour et al.
- **Not credited:**
  - **Non-reversible Markov operators on L²(π).** Prop. NA is the standard theory: a Markov operator with stationary law π is an L²(π) contraction; its adjoint is the time reversal; the real part of its numerical range is bounded by the top of the additive reversibilisation ½(P + P*) (Fill 1991 for the multiplicative form; Montenegro and Tetali 2006; Paulin 2015's pseudo-spectral gap; prior reading). K3 confirms the identity numerically.
  - **"Circulation does not amplify."** Non-reversible lifting shows circulation can only speed contraction against the reversibilised chain (Diaconis, Holmes and Neal 2000; Chen, Lovász and Pak 1999; prior reading).
  - **β = β̃/max(1, ‖𝒜‖)** is spectral normalisation (Miyato et al. 2018; prior reading).

### 4.3 What survives as new
- The act copy as the type space of a reader whose information never held her own gap, so the higher orders her act reads are the need-free reader's hierarchy. This is a genuine construction: the epistemic game-theory literature has no analogue of a typed counterfactual reader.
- A gap prior with no learned parameter.
- The meet read as a neutral direction of the certificate.
- Prop. ID-K's per-column identification formulas at K10's scale.

### 4.4 Expressivity
- Through Γ as an attention over parties, n-party quantities no pairwise model holds: her expectation of c's expectation of d's.
- Against I-POMDPs and level-k: no chosen depth, a closed form, and bounded.
- Against attention: the values are other parties' expectations nested to every order.
- What it lacks: non-Gaussian higher orders, and planning against modelled others.

### 4.5 Objections and repairs
- **CW3-S1 (serious; pre-emption). New item 3 (n-party contraction, adjoint as time reversal, bound by the reversible part, circulation does not amplify) is standard L² theory of non-reversible Markov operators.**
  - Problem: CW3 itself observes that the order operator is a Markov operator on (party, type) under P ⊗ e (Prop. NA(a) proof). After that every statement of NA is known. Fill is credited only as an "ancestor".
  - **Repair:**
    - credit Montenegro–Tetali, Paulin, and Diaconis–Holmes–Neal;
    - restate item 3 as an application: the order operator of a heterogeneous-attention type space is a non-reversible random-scan Gibbs operator, so its known L² theory applies.
    - The genuinely new part, item 1, stands.
- **CW3-m1. Prop. ONE(a)** ("contraction-bounded blocks never certify") is monotonicity of the Perron root under the entrywise order. Say so in one line, and keep (b)–(d), which carry the content.
- **CW3-m2. (G) is the linearised covariance propagation of an EKF predict** applied to a command spread. Credit it as such (and Todorov and Jordan 2002's propagation of motor variability through the plant; prior reading). The novelty is the typing, not the propagation.
- **CW3-m3. The depth-rate cap is spectral normalisation.** Credit Miyato et al.
- **CW3-m4. Prop. NB's ignorability note conflicts in wording with CW5's motive** (§1.3).
  - **Repair:** keep the note. Add that the need-free clock is adopted for per-path typing of the prior over change, not for bias under correct specification.

### 4.6 One operation?
Yes: 2 / 2, 8 folded, 14 apart (15 with the latent-gate clause). The symmetric expansion is a row that widens fast copies, as stated.

---

## 5. CW4: frames in the purification chart

### 5.1 Strongest form
- No coherence matrix is carried. Stored are w (the root's law), per-configuration Gaussians and a unit aspect row per configuration.
- ρ = D^{½}CD^{½} is read.
- The only non-classical write is the transport exponent: √w with a signed Kraus operator, against w with a nonnegative kernel.
- Neutrality is compared like for like on a four-step ladder. The separation lives only at own-basis neutrality, and its whole content is a predictable displacement Δw. Δw is bounded by Hellinger information and booked at the drift's cap.
- Vertices read their own words through the nonselective instrument, so no call is added and no unheard transcript exists.

The like-for-like neutrality ladder (Prop. N) is a real clarification, and it answers CCV1's S2 on CV4 cleanly.

### 5.2 Prior work
- **Credited:** unravellings, information–disturbance, GHJW, Stinespring and Uhlmann, Burer–Monteiro, the elliptope, Pearl's virtual evidence against Jeffrey's rule, Heinosaari–Wolf, HQMMs, quantum cognition.
- **Not credited:**
  - **Quantum-like Bayesian networks** (Moreira and Wichert 2014, 2016; checked). Probabilities are replaced by amplitudes of modulus √p, marginals become |Σ√p e^{iθ}|², and the interference term 2√(p₁p₂)cos θ vanishes at θ = π/2, recovering the classical network.
  - **Khrennikov's** interference formula for contextual probability (the "formula of total probability with interference term", Khrennikov 2009; prior reading).

  CW4's (HALF) at real amplitudes is that law with cos θ = C_IJ (K2: equal to 10⁻¹⁶), and its "classical corner C = I" is their θ = π/2.
- **The Fisher–Rao sphere.** √w is the square-root embedding of the simplex onto the sphere, which is an isometry of the Fisher–Rao metric (Čencov; Amari; prior reading). The Bhattacharyya coefficient (Bhattacharyya 1943) is the inner product there, and it is the C^ω of Prop. K^ω.

### 5.3 What survives as new
- Prop. N's ladder.
- Δw booked at the drift's cap through θ².
- Counterfactual lives that read their own words nonselectively, so the wire carries no unheard turn (a clean answer to CCV3's S1 on CV4).
- Frames generated per signal from content by a skew query–key form under a Cayley map.

### 5.4 Expressivity
- **Gains:**
  - a relation among her configurations (n(n−1)/2 coordinates) that evidence never touches;
  - interference in weight updates;
  - information-tied order effects.
- **Concedes:** the OOM law class (Prop. OOM), and that her life switches a population-fitted frame family on or off rather than building frames (Prop. Id′).

### 5.5 Objections and repairs
- **CW4-S1 (serious; pre-emption). "The non-classical part located in one exponent" is the quantum-like Bayesian network's interference law.**
  - Problem:
    - Real amplitudes √w, a cross term weighted by a cosine, and a classical corner where the cosine vanishes are all in Moreira and Wichert and in Khrennikov.
    - What CW4 adds is the unit-row chart with phases replaced by a learned correlation matrix of rows. Moreira–Wichert's similarity heuristic for setting phases is the closest rival to CW4's content-generated frames.
  - **Repair:**
    - credit Moreira and Wichert, and Khrennikov;
    - name the √w step as transport on the Fisher–Rao sphere;
    - restate new item 1 as the chart and the counting argument, not the location of interference.
- **CW4-S2 (serious; load-bearing statement). Prop. Kind decides the count by a change of coordinates.**
  - Problem:
    - (w, E) modulo the common isometry carries exactly the information of ρ: rank ≤ d, by GHJW and Burer–Monteiro, both credited. A count of kinds that changes when the same object is written in a factorised chart is not a decision.
    - The feature that made ρ a third kind in CCV1's S1 is still there. The write of each configuration's block depends bilinearly on other configurations' blocks through Σ_{I,L}K_JIK_JL√(w_Iw_L)C_IL, a cross-configuration term that no mixture transport has.
    - The classical predict also mixes across configurations, but only linearly in w (first moments). That is the property CW4's (e) calls "the stricter test".
  - **Repair:**
    - decide kinds by an invariant: the class of sufficient statistics the writes keep closed. Under it, CW4 is at 3 kinds for θ ≠ 0 and at 2 at the spike, where the join is exact.
    - CW4's own (e) shows this test also touches the host's x^♮. But x^♮ is a program run (a point), which is not a statistic of a law at all, so it does not fall under the test. The repair keeps CW4's core and its price at 3 kinds (§3 there), which CW4 already wrote.
- **CW4-m1. Credits.** Bhattacharyya 1943 and Kailath 1967 for (KB^ω)'s coefficient; Čencov / Amari for √w.
- **CW4-m2. The unread instrument is the nonselective (Lüders-type) operation** of standard measurement theory (Wiseman and Milburn; prior reading). Name it so. Its use to remove every unvoiced transcript is the new part.

### 5.6 One operation?
2 write rules. Kinds: 2 at θ = 0; **3 for θ ≠ 0 under an invariant test**, and 2 only under CW4's reading of the sentence. 8 folded, 15 apart (14 if the half-weight clause is read into kind 1's sentence).

---

## 6. CW5: what lasts on a need-free clock

### 6.1 Strongest form
- ℛ♯ is kept: it is inert without reactivation, has exact evidence at each centre, and uses a mover–stayer survival in information age.
- Age, injected jump mass and every hazard datum run on a need-free clock, while gated sites remain evidence. So the prior over change is need-free per path (Prop. NF(a)), and the hazard's score is unbiased whatever the branch moments under the model (NF(b)).
- Lifetime boundedness is credited to Robbins' power-one property.
- One clock per owner of each memory, his carry on his clock in a linear corner.
- Per-block semi-contraction with neutral set ker A.
- Openings finite per regime.

### 6.2 Prior work
- **Credited:** Ville, Darling–Robbins, Robbins, e-detectors (CI4), Shiryaev–Roberts–Pollak, cure and mover–stayer models, Frydman, Maller–Zhou, IPCW, directional forgetting (Kulhavý–Kárný), Adams–MacKay, IMM, latent-cause memory, Hespanha–Morse, Jafarpour et al.
- **Not credited:**
  - **The information clock.** Taking information, not calendar time, as the clock of a sequential procedure is the information time of group sequential designs (Lan and DeMets 1983; prior reading).
  - **The intrinsic-clock hazard.** A hazard on an intrinsic clock is a random time change; "operational time" in survival analysis is Aalen, Borgan and Gjessing 2008 (prior reading).
- **Textbook facts (§6.5).** Two claimed novelties are identities:
  - Σ_r −log(1 − π_r) = log S(τ₀) − log S(τ_end) ≤ log(1/s) is the statement that a cure model's cumulative hazard is bounded by −log of its cure fraction;
  - Prop. SC's (P + A)⁻¹P, self-adjoint in P with unit eigenvalues exactly on ker A, is the information-form Kalman update's error map. That unexcited directions keep their covariance is the starting point of the directional-forgetting literature CW5 credits.

### 6.3 What survives as new
- **The provenance split of one block's stream into evidence and age.** Need-gated sites condition branches, but they never age a block, inject mass or teach the hazard. This is a design-based alternative to IPCW, with no model of the gate. I found nothing like it in change-point filtering, adaptive forgetting or survival analysis. It is this round's most original piece.
- The retired branch kept so that the need-free label closes at a stopping time of the need-free stream (R4′).
- His carry forgetting by *his* hazard in *his* information age, in a corner that keeps the resolvent linear.

### 6.4 Expressivity
- Against Mamba and Gated DeltaNet: forgetting that releases confidence rather than content, only under evidence, with a separation of which inputs may age a memory. No gated recurrence separates inputs that inform from inputs that age.
- Against HGF: volatility on a clock motives cannot advance.
- What it lacks: parallel scans and fixed cost (one retired Gaussian per labile block).

### 6.5 Objections and repairs
- **CW5-S1 (serious; pre-emption of claimed novelties 2 and 4).**
  - Problem:
    - Item 2's "envelope telescopes to log(1/s)" is the cumulative hazard of a cure model, which is bounded by −log(cure fraction) by definition. The power-one bound on top of it is credited.
    - Item 4's semi-contraction with neutral set ker A is the Kalman information-form update. Prop. OP's bound is Dubins' upcrossing inequality, credited as a tool.
    - Stating these as new invites the reader to discount item 1, which is new.
  - **Repair:**
    - restate 2 as "learning the cure fraction online from her own resolved revisions makes the power-one envelope finite for life", with Maller–Zhou credited for the identity;
    - restate 4 as the piece of CW6's certificate that ℛ♯ owns, standard per block;
    - lead with item 1.
- **CW5-m1. C5's "bias" needs a misspecified hazard.**
  - Problem: gated exposure is made five times as jump-prone, so the jump rate depends on a covariate π does not read. Under a correctly specified hazard, need-dependent sampling given the past is ignorable (Rubin 1976, as CW3 uses).
  - **Repair:** say that the need-free clock is adopted for the per-path statement NF(a) and for robustness to that misspecification, not because pooling is biased under the model. This aligns CW3 and CW5 (§1.3).
- **CW5-m2. Credits.** Lan and DeMets 1983 (information time); Aalen, Borgan and Gjessing 2008 (operational time).
- **CW5-m3. A Shiryaev–Roberts statistic with non-uniform weights over start times is the Bayesian Shiryaev procedure with a general prior on the change time** (Tartakovsky, Nikiforov and Basseville 2014; prior reading). Credit it beside Pollak.

### 6.6 One operation?
Yes: 2 / 2, 8 folded, 14 apart. The retired branch and w^ν are fields of the existing binary index root.

---

## 7. CW6: held, fed and forgotten, and the labelled window

### 7.1 Strongest form
- The certificate reads the tick's unit rows and types them by the comparison graph's condensation: held sources, fed sinks, cyclic nodes, and the excited rest.
- Weak contraction holds in one max-separable storage under every reactivation pattern.
- Semi-contraction holds modulo a kernel tilted by the excited part's DC response.
- Held-to-fed Jordan chains are reported with a slope.
- Cyclic SCCs are merged into one quotient Stein metric.
- The verdict is free of every gain and branch weight because implicit steps scale rows.
- Clause LW labels each existing call with the needs its context depends on and routes drafts at the label's gate monomial. AG is its empty label.

### 7.2 Prior work
- **Credited:** Jafarpour, Cisneros-Velarde and Bullo; De Pasquale et al.; Rantzer; Feingold–Varga; Berman–Plemmons; Šiljak; Dashkovskiy et al.; Hespanha–Morse; Rota; Owen; Grabisch; replay evaluation.
- **Not credited:**
  - **Rothblum's index theorem.** In the Frobenius normal form of a nonnegative or M-matrix, the index of the Perron root (the length of its longest Jordan chain) equals the longest chain of basic classes in the reduced graph (Rothblum 1975; Schneider 1986, the marked reduced graph and nonnegative Jordan chains; checked). CW6's held → excited → fed drift (Prop. SC(c)) is a chain of two basic classes (held and fed, both with unit diagonal) through a non-basic class. Its linear drift is the index-2 Jordan block the theorem predicts.
  - **Secure multi-execution** runs a program once per security level and takes each output from the run allowed to see only its level's inputs (Devriese and Piessens 2010; checked). **Faceted execution** (Austin and Flanagan 2012; prior reading) carries the per-level values together. Clause LW's f_r(S), "her selection under the tilt of S alone, on the coupled uniforms", is a multi-execution over the 2^K subsets of needs. Its label D_r is the set of essential variables of that set function (K1). The record has provenance semirings and taint tracking (CB3, CJ4), but not multi-execution.
  - **Backward Euler.** That an implicit (backward-Euler) step keeps a contraction or M-matrix verdict at every step size is classical (Desoer and Haneda 1972; Dahlquist's G-stability; the Bullo et al. contraction review's implicit-Euler rates, checked; prior reading for the rest). Prop. GF's 1 − d = m·k (K4) is that fact for a branch mixture.
  - **Common max-separable storages.** A common max-separable or copositive storage for a switched positive system is Mason and Shorten 2007 (prior reading). It belongs beside Rantzer for "one storage under every reactivation pattern".

### 7.3 What survives as new
- The kernel tilted by the excited part's DC response, used as a seminorm for a network of learners.
- The leak ledger: lifetime effect split into a quotient part and a neutral part, with whether the act reads it.
- The routing of a frozen language model's already-made drafts by an exact, zero-cost dependence label at the label's gate monomial. Multi-execution labels outputs. Here the label decides at which open needs a draft may act, and the 2^K executions are reweightings of draws that already exist.

### 7.4 Expressivity
Against SSMs and fast weights, it is the first account in the line of what an eigenvalue exactly at 1 in feedback with other learners does: held, fed or chained. Mamba's Δ → 0 channels are held sources in its terms. It adds no forward expressivity, by design.

### 7.5 Objections and repairs
- **CW6-S1 (serious; pre-emption). New item 1 is Rothblum's index theorem and Schneider's marked reduced graph.**
  - Problem: typing unit rows by the condensation into sources, sinks and cyclic classes, and reading Jordan chains from chains of basic classes, is that theory.
  - **Repair:**
    - credit Rothblum 1975, Schneider 1986, and Hershkowitz–Rothblum–Schneider;
    - restate item 1 as its use on an agent's per-tick comparison graph, with the tilted kernel as the new seminorm;
    - report the Rothblum index of the comparison matrix at its Perron root as the read: index 1 means no drift, index ≥ 2 means a chain.
- **CW6-S2 (serious; pre-emption). Clause LW is secure multi-execution over subsets of needs, and its label is the essential-variable set of a set function.**
  - Problem: item 5's "exact, zero-cost label" is exact by the same argument that makes multi-execution sound. Its zero cost comes from the coupled draws, which is the part that is new.
  - **Repair:**
    - credit Devriese–Piessens, Austin–Flanagan, and provenance semirings (Green, Karvounarakis and Tannen 2007, in the record);
    - say "essential variables" for D_r;
    - restate item 5 as routing at the label's gate monomial with multi-execution by reweighting existing draws.
- **CW6-m1. Credits.** Desoer–Haneda and Dahlquist for Prop. GF; Mason–Shorten for Prop. WK's common storage.
- **CW6-m2. The strict-reading label lasts a session.** Problem: CW6 states this honestly, but the read "the gap between (P) and (S) labels" is the only place it shows. Repair: list it in Table K′ beside W1–W3, so the cost of reading (S) is visible on the wire's own table.

### 7.6 One operation?
Yes: 2 / 2, 8 folded, 14 apart; +1 if the certificate's condition is counted apart.

---

## 8. Joins, special cases, and the count

### 8.1 How the six join (CW1 as host)
- **Senses:**
  - CW2's (ACC) + (INV^∂) replaces CW1's (INV) + EDGE, with CW1's calibration hull as the out-of-support condition for rung R (CW2-S2);
  - CW1's (OBS) = CW2's ζ^{obs} with m^b and mask-aware d;
  - CW2's (GATE) replaces CW1's (CW1-m4).
- **Pair:** CW3's TR replaces CW1's (AR), with (G) in place of Σ^e and φ_δ (CW1-S2). CW3's consensus node enters CW6 with its meet as a neutral source of type (d).
- **What lasts:**
  - CW5's ℛ♯^ν replaces CW1's ℛ♯ with need-free hazard data (CW1-S1);
  - CW5's (HAZ^c) replaces his constant ε_c in CW3's filters (H), and CW3's write-copy sites at G^ν weights are compatible;
  - CW5's Prop. SC is CW6's type-(a)/(b) row.
- **Certificate:** CW6 replaces CW1 §4.1. CW1's (SEMI)(a)–(d) is CW6's Prop. SC with T_t = 0, and CW1's (e) is CW6's cyclic case.
- **Wire:**
  - CW6's Clause LW replaces CW1's (UNION), which stays as the conservative row;
  - CW4's Clause U is compatible, but enters only with CW4's frames.
- **Frames:** CW4 enters only at the price of a third kind for θ ≠ 0 (CW4-S2), or at θ ≡ 0, where it is the join exactly.

### 8.2 Special cases
- CW1's EDGE = CW2's ladder with one rung per commit, plus an envelope. CV1's (AT′) = rung R; CV2's (INV) = rung 0 with the true family.
- CW1's (UNION) ⊇ CW6's L_s ⊇ ∅ = Clause AG.
- CV3 ⊂ CW3 (SC(a)); CV5's ℛ♯ = CW5's ℛ♯^ν with G^ν := G.
- CW1's certificate (SEMI) = CW6's Prop. SC at T_t = 0.
- CW5's his-carry hazard at s^c = 1 = CV1's ε_c (C3).
- CW4 at θ = 0 = the join's literal route; at r = 1, linearised, = (LIT♮′).

### 8.3 Count per design with the join (CW1 as host, the design's part in place)

| Design | Write rules | Kinds of state | Exceptions | Note |
|---|---|---|---|---|
| CW1 | 2 | 2 | 8 folded, 14 apart | with S1/S2 repairs, no change |
| CW2 | 2 | 2 | 8 folded, 14 apart | S2's support condition goes into C2 |
| CW3 | 2 | 2 | 8 folded, 14 apart (15) | the symmetric expansion is a row |
| CW4 | 2 | **3 for θ ≠ 0** under an invariant test; 2 at θ = 0 (2 throughout under its own reading) | 8 folded, 15 apart | the price at 3 is written in CW4 §3 |
| CW5 | 2 | 2 | 8 folded, 14 apart | fields of existing roots |
| CW6 | 2 | 2 | 8 folded, 14 apart (+1 if the certificate is counted apart) | reads only, plus one typing clause |

---

## 9. Expressivity of the round against the standard operations

| Operation | What the round adds | What it still lacks |
|---|---|---|
| Softmax attention | a key annihilated over a span chosen per query by a learned leak index (CW2); an attention over parties whose values are nested expectations of every order (CW3); a query–key rotation generator over configurations (CW4) | content-addressed composition at scale |
| Linear attention, DeltaNet, Titans | inputs that inform separated from inputs that age a memory (CW5) | parallel scans |
| S4, Mamba | a typed account of eigenvalues exactly at 1 in feedback (held, fed, chained; CW6) | HiPPO memory at fixed cost |
| NTM, memory networks | nothing new in storage | learned read/write programs |
| Hopfield, attractors | a certificate with neutral directions, and Bayesian hysteresis with a lifetime budget (CW5, CW6) | pattern completion |
| Predictive coding, active inference | satisfaction only from what was heard; imputation only for belief (CW2); motive kept off the clock of change (CW5) | one variational principle |
| Each field's own operation | Lepski / SRM selection whose loser is occlusion (CW2); non-reversible Gibbs operators on a typed counterfactual type space (CW3); the quantum-like interference law in a unit-row chart (CW4); cure models learned online on a provenance-split clock (CW5); Rothblum chains and multi-execution labels used to certify and route (CW6) | a model of non-Gaussian higher-order beliefs; frames built in her own life |

---

## 10. Picks, strongest operations, slots for round CX

**Most original: CW5,** for the provenance split of one stream into evidence and age. It is a design-based answer to motivated sampling that does not model the motive. Second: CW2, which converts model misfit into missing data by a routing selection, with two readers of different admissibility.

**Boldest: CW6.** It claims a verdict that no gain, branch weight or reactivation pattern can change, it reports Jordan drift rather than hiding it, and it routes a frozen language model's existing drafts by exact dependence at the open needs' monomials. Second: CW4, which refuses to amend the count and removes every call beyond her voiced onsets.

**Strongest operations.**
- CW2's (ACC) + (INV^∂) with the two readers, as the self-and-senses step.
- CW3's TR in the act copy, as the pair column for n parties.
- CW5's ℛ♯^ν, as the one forgetting clause.
- CW6's held/fed/cyclic certificate with Clause LW.

**Proposed slots for round CX (a widening round; six; four start from new fields).** None of the four new fields appears in the "Fields used so far" list or among round CU's five new fields.

| Slot | Starts from | Content |
|---|---|---|
| **CX1** | **new field:** adaptive immunology, namely self–nonself discrimination, clonal selection and immune memory (Burnet; Matzinger's danger model; Perelson and Oster's shape space; Varela and Coutinho's idiotypic networks) | **Tolerance and memory as one operation.** A repertoire of learned detectors selected by what they meet, with self-tolerance learned rather than declared (her own voice and render as "self"), memory that persists without restimulation, and affinity maturation as learning. Does a clonal-selection operation give the edge of the family and what lasts in one step? Nothing named |
| **CX2** | **new field:** programming-language semantics of multi-execution and incremental computation (Devriese and Piessens' secure multi-execution; Austin and Flanagan's faceted values; Acar's self-adjusting computation) | **IS-9 as noninterference by execution, not by typing.** Her state carried as a faceted value over subsets of needs, so that every read is exact per path by construction. The cost of facets against the twin, the cube and Clause LW, and change propagation for replay. Information-flow *typing* is used; execution semantics is not |
| **CX3** | **new field:** max-plus (tropical) algebra and timed event graphs (Baccelli, Cohen, Olsder and Quadrat; Heidergott, Olsder and van der Woude) | **Timing as a linear system in the max-plus semiring.** Onsets, turn-taking latencies and the need-free clock as max-plus recurrences. The cycle time as the max-plus eigenvalue. Contraction in Hilbert's projective (tropical) metric against CW6's semi-contraction. What timing a (+, ×) operation cannot represent |
| **CX4** | **new field:** reference-dependent preferences and habit formation in economics (Kőszegi and Rabin; Ryder and Heal; Becker and Murphy's rational addiction as the rival) | **Satiation with a moving reference.** Needs whose zero is a learned reference point, with IS-9 stated against that reference. When a reference that adapts to experience keeps a need satiable, and when it does not. Nothing named, no objective on the partner |
| **CX5** | CW1 + CW2–CW6 | **The join written once with round CW's parts.** CW2's ladder with CW1's hull (CW2-S2); CW3's TR with (G); CW5's ℛ♯^ν on the need-free clock (CW1-S1); CW6's certificate with Rothblum's index as a read, and Clause LW with (UNION) as its row; CW2's gate; every credit of this critique; one sentence on ignorability against the need-free clock; the count apart and folded |
| **CX6** | CW4 | **Frames by an invariant count.** Decide kinds by the sufficient-statistic class the writes keep closed (CW4-S2). Credit quantum-like Bayesian networks and the Fisher–Rao sphere (CW4-S1). Price the third kind against what Prop. Id′ says her life can earn, or show a frame family her own life can build |

If one slot must wait, CX6 can fold into CX5 as a priced row.

---

## 11. Sources

**Checked this session (record, abstract or summary, by web search):**
- Spokoiny, V. and Vial, C. (2009). Parameter tuning in pointwise adaptation using a propagation approach. *Ann. Statist.* 37(5B) (ordered "smallest accepted" Lepski-type rule; also arXiv 1507.05034's bootstrap-tuned version); Lepski-type sequential nested schemes (arXiv 1208.2929).
- Devriese, D. and Piessens, F. (2010). Noninterference through secure multi-execution. *IEEE Symposium on Security and Privacy*, 109–124.
- Rothblum, U. G. (1975). Algebraic eigenspaces of nonnegative matrices. *Linear Algebra Appl.* 12 (index theorem, via restatements); Schneider, H. (1986). The influence of the marked reduced graph of a nonnegative matrix on the Jordan form and on related properties: a survey. *Linear Algebra Appl.* 84; Hershkowitz, Rothblum and Schneider (1988).
- Moreira, C. and Wichert, A. (2014). Interference effects in quantum belief networks (arXiv 1409.8470); (2016). Quantum-like Bayesian networks for modeling decision making. *Front. Psychol.* 7:11.
- Bullo, F., Cisneros-Velarde, P., Davydov, A. and Jafarpour, S. (2021). From contraction theory to fixed point algorithms on Riemannian and non-Euclidean spaces (arXiv 2110.03623): convergence factors of explicit and implicit Euler for contracting fields.
- Nimark, K. Dynamic higher order expectations (UPF working paper 1118; CEPR DP11863).
- Acoustic echo cancellation: double-talk detection with frozen adaptation and residual echo suppression (patent and survey records, and arXiv 1602.08609).

**Prior reading, not re-checked:**
- Lepskii 1990;
- Vapnik and Chervonenkis 1974;
- Khrennikov 2009;
- Bhattacharyya 1943; Kailath 1967; Čencov; Amari;
- Fill 1991; Montenegro and Tetali 2006; Paulin 2015; Diaconis, Holmes and Neal 2000; Chen, Lovász and Pak 1999;
- Miyato et al. 2018;
- Todorov and Jordan 2002;
- Zhang, Berridge, Tindell, Smith and Aldridge 2009; Keramati and Gutkin 2014;
- Sutton 1990;
- Tibshirani, Barber, Candès and Ramdas 2019;
- Lan and DeMets 1983; Aalen, Borgan and Gjessing 2008; Tartakovsky, Nikiforov and Basseville 2014;
- Austin and Flanagan 2012; Green, Karvounarakis and Tannen 2007;
- Desoer and Haneda 1972; Mason and Shorten 2007;
- Wiseman and Milburn;
- Rubin 1976;
- Cooke, Green, Josifovski and Vizinho 2001.

**Repository:**
- round CW's 00-brief.md and CW1–CW6;
- critic-CCV2.md and the CW slot tables of CCV1 and CCV3 as quoted;
- op-round-CU/00-brief.md (fields used);
- report.md (summary, Report 98);
- CB1/CB3 and CJ4 (taint, provenance);
- CI2 (information-flow typing);
- CS4 (Bayes as backward Euler);
- CU4/CV4 (Ozawa–Khrennikov).

No dataset or code was downloaded. No experiment was run.
