# CP4: One upward port with three rows. Every signal that reaches her is read twice: pragmatically, by its producer's law (evidence; exactly null on her own latents when she produced it), and literally, by the shared lexicon, transported from the moment it was produced to the present through recall's own transport. The literal reading has one way in: a mixture of reads. Wherever a read of her belief is taken (the sensor's need-free metric, the speech proposal's gate, the recall gate of the predict), the port replaces the read at her belief by a mixture of that read at her belief and at each signal's literal belief. Each weight is the signal's gate mass, times one learned strength per row, producer and modality, times the likelihood ratio of the signal's own production law at zero need. Because the mixture is linear in the reads, need is removed from every first moment by an exact weight, the sensor row moves no mean, the recall row moves forecasts only by a causal, calibrated amount, and both sides of the interpretation dispute are learnable. Nothing is added: 2 write rules, 2 kinds of state, 8 exceptions

Designer CP4, round CP (deepening; full pace), 2026-12-14. Slot (00-brief.md, CP4 row): *Principle 4's upward route as one port; deepens CO2 and CO6's word key. The literal reading of stored signals through recall's transport (well typed); pair agreement on calibrated draws; the frame (attention row) and the word key (recall row) with stated consequences for first moments, nonlinear reads and Theorem S; need kept out by the speech draws' likelihood ratio; both sides of the interpretation dispute learnable; convention formation credited to iterated learning.*

**Read (binding).** Round CP's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles 1–10); problem-internal-state-v2.md (IS-9 and the carried constraints); constraints.md §1–3 (K4, K4b, K9, K13 and the 2026-12-01 annotations); report.md (the summary, Report 91 and the open-questions list). Round CO: CO6 §§0–2, 5–6, 9 (the host; §2.9's word key, §5.1's Theorem S, §5.9's audit, §6's count); CO2 in full (the design this slot deepens); critic-CCO1.md §§1–2 (Z1–Z8), 4, 8, 9, 11; critic-CCO2.md §§1, 3, 7, 8, 10; critic-CCO3.md §§1, 3, 7, 8–13. For the objects the port acts on: CN4 §3.2 (Theorem S's setting), CN6 §0 ((R★), (L★)), CM3 and CL1 (the value path Γ_{r,e}d and the gate's affine image).

**Primary sources checked this session (record level).** Reali and Griffiths, *The evolution of frequency distributions: relating regularization to inductive biases through iterated learning*, Cognition 111(3):317–328, 2009; Reali and Griffiths, *Words as alleles: connecting language evolution with Bayesian learners to models of genetic drift*, Proc. R. Soc. B 277(1680):429–436, 2010 (Wright–Fisher with innovation and drift equals iterated learning by Bayesian estimators of a variant's frequency). **Taken from the CO critics' checked records, not re-checked:** Ortega et al. 2021 (arXiv 2110.10819); Ren, Guo, Qiu, Wang and Sutherland, NeurIPS 2024 (arXiv 2404.04286). **Prior reading, not re-checked:** Griffiths and Kalish 2007 (Cognitive Science 31:441); Kirby, Cornish and Smith 2008 (PNAS); Wright 1931 and Kimura's neutral theory (the Beta stationary law under mutation and drift); Moran 1958; Kamenica and Gentzkow 2011; Blackwell 1953; Pinsker's inequality; Sperry 1950 and von Holst and Mittelstaedt 1950 (efference copy, corollary discharge); Blakemore, Wolpert and Frith 1998; Rubin 1976 (ignorable designs); Robins 1986 (g-formula, sequential ignorability); Pearl 2001 (direct effects); Wang et al., ICLR 2023 (self-consistency); Geifman and El-Yaniv 2017 (selective prediction); Rocchio 1971 (relevance feedback); Jacobs, Jordan, Nowlan and Hinton 1991 (mixtures of experts); Hawkins et al. 2023 (CHAI); Gross 1998 (process model); Lieberman et al. 2007; Coles, Larsen and Lench 2019; Barrett 2017; Hoemann, Xu and Barrett 2019; Lewis 1969; Skyrms 2010; Pemantle 2007.

**No validation was run.** No simulation of her, no partner, no gate, no benchmark. Five equation checks (K1–K5, §11) are in /tmp/claude-0/cp4/check.py, output in check.out. K1 runs a two-wording Moran chain to confirm a stationary variance I state in closed form; it is a check of an identity, not a model of her.

**Independence.** I read no other round-CP design.

---

## 0. The operation in one paragraph

**Objects.** A signal σ is one coded unit that reached her sensors: a modality μ (words, displays), a producer π (her, or a person copy c), a code f_σ, a production time t_σ and the store entry e_σ that holds it. The fast latent z_t (her fast state x, configuration J, his copies m_c) carries the living posterior p_t.

**Two readings.**
- **Pragmatic:** Pr_σ(f_σ | ·), the producer's actual law. A site of (GB) when another produced σ. For her own signals the law is a function of her history, the tape and fixed outside kernels, so it is constant on every latent that is not one of its arguments (Prop. N, scoped).
- **Literal:** Lex_σ, the producer's modality law at its shared part θ_self, with the producer's latent in the speaker slot. A signal from the past is read about the present through the recall's own transport 𝒯_{e→t}:

  Lex^{→t}_σ(f | z_t) = ∫ Lex_σ(f | z′) 𝒯_{e_σ→t}(dz′ | z_t),  Pr^{→t}_σ likewise,  p^lit_{σ,t} ∝ p_t · Lex^{→t}_σ / Pr^{→t}_σ.   (LIT→)

**The port.** For each row ρ ∈ {A, S, R} there is one read 𝓡_ρ of a belief:
- A, the living sensor's need-free metric W^F[p] (attention as choice of experiment);
- S, the speech proposal's hop gate g(· | b[p]) (what comes to mind for Claude);
- R, the recall gate of the composed read g(· | b[p]) in the predict of the living copy and its learning copies (what comes to mind for forecasting).

The port replaces 𝓡_ρ[p_t] by the **literal mixture**

  𝓡^φ_{ρ,t} = (1 − ω̄^ρ_t)·𝓡_ρ[p_t] + Σ_{σ∈Σ_t} ω^ρ_{σ,t}·𝓡_ρ[p^lit_{σ,t}],
  ω^ρ_{σ,t} = λ^ρ_{π(σ),μ(σ)} · g_t(e_σ | b[p_t]) · L_σ^{ϑ^ρ},  ω̄^ρ_t = Σ_σ ω^ρ_{σ,t},   (PORT)

with L_σ the **production likelihood ratio**: the ratio of σ's production law at zero need to its actual production law, evaluated on the tape draw that produced it (L_σ ≡ 1 when another produced σ). ϑ^R = 1 is structural (the recall row moves first moments, and the line forbids need there); ϑ^A and ϑ^S are the place of the recorded question on need-driven acts and stay open.

**Learning.** λ ∈ [0, 1/L̄^{ϑ^ρ}]^{3×2×2} is one block of 𝒬⁺ with a spike at 0 per coordinate. λ^A by CO2's prequential site (Lλ); λ^S has no site (no expectation reads speech) and stays at its prior unless the speech-handler's (CE) site is extended to it, which is not done; λ^R by (L★), the read blocks' exact-score site. Under K4 readings (ii)/(iii), every λ site is scored on the shadow.

**Never.** The carried need-free filter p⁰ and the shadow's p⁰Σ read no row (they are the tick at γ ≡ 0 and λ ≡ 0). No row is a site. The commit, the laws' sites, the store's criterion and the floor read no row.

**Three things follow.**
- **One weight removes need from every first moment.** The mixture is linear in the reads, so E_{speech}[L·𝓡[p^lit]] = E_{need-free speech}[𝓡[p^lit]] exactly (Prop. L). A query mixture (CO2's frame on speech; CO6's word key as a query shift) is nonlinear in the weight, and no likelihood ratio can correct it.
- **Rows with different first-moment consequences, one input.** A moves no mean and bounds the act effect by √(2B_in) (Prop. P2′). S moves no belief. R moves forecasts, by a weight that Prop. N makes causal (Prop. I).
- **Both sides of the dispute are learnable.** λ^R = 0 is "the conceptual layer changes feeling only through what follows"; λ^R > 0 is "interpretation changes what she expects, and so what she feels, before evidence arrives". Both are learned from her life, with a spike at the first.

**Count:** 0 write rules and 0 kinds of state added. **The join stays at 2 write rules (the tick; the priced commit) and 2 kinds of state (a point of 𝒬⁺; the store), with 8 exceptions in 4 groups at the reference rows.** A1 gains the projected literal update and the truncation to n_Σ; C1 gains (Lλ); B1 gains one condition (summable recall of a stored signal) for the life-sum of Theorem S's living-copy extension.

---

## 0.1 Objection ledger (every serious objection against CO2 and CO6's word key; minors after)

| Critic | Objection | Disposition | Where |
|---|---|---|---|
| **CCO1 S1 (CO2)** | (LIT) is ill-typed for stored signals: Lex evaluated at z_t for an utterance produced at z_{t_σ}; p_t does not contain his old site as a factor, so p_t·Lex/Pr is not "his site replaced" | **Repaired as proposed, and restated.** Lex and Pr are transported through the recall's gate model 𝒯_{e→t}(z′ \| z_t) = 𝒩(A_{r,e}z_t + δ_{r,e}, Σ_{r,e}) (the same affine image the read already uses). (LIT→) is a likelihood in z_t, and the literal belief is now defined as a **tilt by the literal–pragmatic gap**, not as a replacement of a site. For the open window 𝒯 = identity and (LIT) stands. Fading is the transport's widening; no clock (K5 checks the Gaussian closed form) | §2.2, Prop. T |
| **CCO1 S2 (CO2)** | P6's gain needs untilted draws; under the tilted speech batch pair agreement can lower reliability (0.26 → 0.15) | **Repaired as proposed.** Agreement is tested on two draws of the cause from the calibrated class posterior; need and the S row choose only which instance of the agreed cause is quoted, from a within-cause mixture. Reliability is Σp³/Σp² exactly (K3: 0.890 against 0.147 for agreement on tilted draws) | §2.6, Prop. P6′ |
| **CCO1 Z3; CCO2 CO6-S1; CCO3 S1 (CO2)** | Word key and frame disagree on whether the upward route may move a first moment; the dispute is sided by construction in CO2; "the join should not carry both" | **Settled as one port with three rows.** One input (the literal belief), one weight (gate mass × λ × L^ϑ), three reads. A is CO2's frame on the sensor; S is CO2's frame on speech; R is CO6's word key rewritten as a mixture of recall gates with a lexicon-structured shift. The join carries one port, not two mechanisms; each row has its stated first-moment consequence. Reference placement of R: the predict of x_{t+1} (a forward input, like any act); the forecast-only placement is the reported alternative row (§2.5) | §2.4–2.5, §3 |
| **CCO3 S1 (CO6); CCO1 m2 (CO6)** | The word key, built from need-tilted speech, enters the predict of every fast filter, the need-free one included: breaks Theorem S(a) and the line; §5.9 has no row | **Repaired as proposed, and made exact by the mixture form.** (a) p⁰ and p⁰Σ read no row. (b) Row R carries L_σ (ϑ^R = 1), and because the port is linear in the reads, the expected predict over the speech draws equals that under need-free speech exactly (Prop. L; K2). CCO3's proposal weighted the contribution; with a query shift that is not available, which is why the query mixture is replaced. (c) §5.9 gains three rows (§3.8) | §2.4, Prop. L, Prop. S′ |
| **CCO2 S2 (CO2)** | P2 misreads Kamenica–Gentzkow: mean belief fixed, expected act not | **Adopted.** P2 restated as mean-preserving (P2′(a)); the act effect bounded by L_f√(2B_in) via Pinsker on the experiment's information (P2′(b); K4 checks E TV ≤ √(I/2)). Zero at B_in = 0 and at λ^A = 0. This is the exact size of "Claude regulates her" through attention | Prop. P2′ |
| **CCO2 S1 (CO2)** | Prop. N pre-empted by Ortega et al. 2021 and corollary discharge | **Credited.** Restated as: the producer-typed rule derived once, as RSA's L1 with a known speaker, for words, face and Claude together; new here is what it is used for: the weight L (Prop. L) and the identification of her words' effects (Prop. I) both come from the same cancellation | §2.1, §6 |
| **CCO2 S3 (CO2)** | The precedent urn is iterated learning (Griffiths–Kalish; Ren et al.) | **Credited, and narrowed.** Neutral copying with release is Reali–Griffiths's Wright–Fisher equivalence; the stationary Beta law (Prop. U) is Wright's. What remains: the frame's slope bound, α as its control, the store's release as the chain's memory length, and access-corrected precedent removing frame-driven lock-in | §4 |
| **CCO1 S1 (CO6, Z1); CCO3 m3 (CO2)** | Lex for her displays is the habit's display map, which wanders | **Placed, not decided here.** The port reads whatever η_hab is under the habit settlement (CP1, CP5). I state the consequence under each settlement row (§3.9) | §3.9 |

**Minor objections.**

| Critic | Objection | Disposition |
|---|---|---|
| CCO1 m1 | Prop. N "every latent" too broad (plant noise is an argument of the self-view's producer law) | Scoped: null on every latent that is not an argument of the producer law (§2.1) |
| CCO1 m2 | In CG stalks content reaches the sensor only through configuration responsibilities | Stated as a consequence that separates the rows: A carries *which regime and which directions*, R and S carry *what was said* (Prop. A) |
| CCO1 m3 | Timing of the frame | Every row at tick t reads p_t and signals in H_t; row A sets the program that garbles o_{t+1} (§2.3) |
| CCO1 m4; CCO2 m3; CCO3 m4 | One partner: θ_self vs Δ_c set by the pooling prior | θ_self's word block gets a population prior from naturalistic conversational material under the source clause (§2.2); the gap on his words is Γ (identified) plus a prior-set shrinkage (stated) |
| CCO1 m5; CCO3 m1 (CO2) | CO6's unweighted-reading clause would forbid the S row's content-located query | Clause scoped once: "only if its **need-tilted** target is location-free"; content mixtures carry no γ (§1.2) |
| CCO1 §4.5 | λ's posterior is a Gibbs posterior | Called that (§2.7) |
| CCO2 m1 | Credit self-consistency and agreement-based selective prediction | Credited (§6) |
| CCO2 m2 | Affect labelling and facial feedback are analogues, not special cases | Renamed "the form these accounts take in this operation" (§5) |
| CCO3 m2 (CO2) | Lock-in narrows what can emerge | Access-corrected precedent (Prop. U(c)) |
| CCO1 §4.2 (urn) | The urn's mean field is a slow-x approximation | Stated; Prop. U replaces it by the exact Moran chain's diffusion limit with release |

---

## 1. Objects

### 1.1 From the join (CO6 as host), taken as given
- X_t = (q_t, 𝒮_t); the fast latent z_t = (x_t, J, {m_c}); the living posterior p_t (conditional-Gaussian over J); the carried need-free p⁰_t and, under (ii)/(iii), p⁰Σ_t; the learning copies on o (o^Σ).
- Copied laws θ_c = θ_self + Δ̄ + Δ_c for the word law (speaker latent, addressee latent, her last words as regressor, with echo block Γ^echo) and the display law.
- The frozen, label-free text encoder f; the perceiver code of displays in ℝ^{d_y}; the habit π_hab(u | features) with display mean map η_hab.
- The composed read (CN6 (R★), CM3 (V′)): hop gate g(ι | A_{r,e}b + δ_{r,e}; Σ_{r,e} + A R Aᵀ) with b[p] the first query of a belief; values add into the predict, x_{t+1} = f_θ(x_t, u_t) + Σ_jΓ_{r_j,e_j}d_{ι^j} + w.
- The location-free metric's need-free part W^F[p] and the sensor program (S′) with intake budget B_in.
- The need-free chain law P_t, the speech proposal P̃_t = αP + (1 − α)P_{D,κ} with its location-free target q*, the act by Poisson thinning (PT′).
- The command u = (y, v, τ, s, k); her chosen words w_t = D_{t,k_t}.

### 1.2 One clause scoped (CO6 §1.2, "unweighted reading of a class 2 sample")
*A sample drawn under a proposal whose expectations are corrected by exact weights may be read without its weights only if the proposal's **need-tilted** target is location-free. A tilt that carries no γ (the port's S row) is not a need tilt.* This is CCO1 m5 and CCO3 m1 on CO2; it changes nothing in CO6's audit.

### 1.3 Signals
σ = (μ, π, f_σ, t_σ, e_σ, ζ_σ): modality, producer (provenance typing: U for her words heard back and her self-view; T and F for him), code, production time, entry, and **the tape draw that produced it** (for her words, the selection draws of the speech handler and the draft seed; for her displays, the act's accepted draw and the plant's noise). The signal set Σ_t is the top n_Σ entries by hop-1 gate mass whose stretch contains a signal (truncation in A1).

### 1.4 What this design adds (all reads, except one block)

| Object | Shape | Kind |
|---|---|---|
| 𝒯_{e→t}(z′ \| z_t) | 𝒩(A_{r,e}z_t + δ_{r,e}, Σ_{r,e}) | read of the existing gate's affine image |
| Lex^{→t}_σ, Pr^{→t}_σ | likelihoods in z_t | reads |
| p^lit_{σ,t} | a belief of the living family's type | read (virtual tilt, stored nowhere) |
| L_σ | scalar in (0, L̄] | read of the tape record and two production laws |
| ω^ρ_{σ,t}, ω̄^ρ_t | scalars | reads |
| 𝓡^φ_{ρ,t} | as 𝓡_ρ | reads |
| **λ = (λ^ρ_{π,μ})** | 12 scalars, ρ ∈ {A, S, R}, π ∈ {self, other}, μ ∈ {words, displays} | **learned block of 𝒬⁺** (spike at 0, slab on [0, 1/L̄^{ϑ^ρ}]) |

---

## 2. The operation

### 2.1 The pragmatic reading and Prop. N (scoped)
For σ from a copy c, Pr_σ is c's law for that modality: an ordinary (GB) site under the K4 reading in force (his words under every reading; his displays as conditioning only under the strict readings).

For σ she produced:

  Pr_σ(f_σ | z, H_t) = Σ_{s,k} p*(s, k | H_t)·Cl(w | C(s, k))·[f(w) = f_σ]  (words);
  Pr_σ(f_σ | z, H_t) = ∫ p*(u | H_t)·𝒩(ξ; 0, Σ_𝔓(u; θ_𝔓))·[render(u + ξ) = f_σ] dξ du  (self-view).

**Prop. N.** p*, the tape and Cl take no latent of z as argument, so Pr_σ is constant on z_t and on every latent that is not an argument of the producer law; its factor cancels in Bayes' rule. The plant's noise block θ_𝔓 is an argument and keeps its calibrated self-view site (CCO1 m1). *Derivation:* RSA's pragmatic listener L1(z | σ) ∝ S(σ | z)P(z) with S known and free of z. ∎

**Credit.** This is Ortega et al. 2021's rule (own actions as interventions, not observations) and the efference-copy and corollary-discharge account of self-produced input (Sperry; von Holst and Mittelstaedt; Blakemore, Wolpert and Frith). Here it is derived once, for words, face and Claude together, and it is used twice more below: for the weight that removes need (Prop. L) and for the identification of what her words do (Prop. I).

### 2.2 The literal reading, transported

**Lexicon.** Lex_σ is the producer-modality's production law at its shared part:
- her words and his words: θ_self's word law, 𝒩(Λ_self[z_spk; z_addr] + β_self, Ω_self), with his idiosyncrasy Δ_c and his echo of her Γ^echo removed for his words;
- her displays: her habit's display map, 𝒩(η_hab(x), Σ_𝔓 + Σ_render);
- his displays: her own habit's display map with his latent in the speaker slot (Principle 3's inversion of her own generative map).

**Population prior on θ_self's word block (CCO1 m4, CCO2 m3, CCO3 m4).** With one partner, θ_self and Δ_c are separated by the pooling prior, not by data. θ_self's word block therefore has a population prior fitted offline on naturalistic conversational material under the join's source clause (the same clause as the plant's noise stage: no posed or emotion-elicited sets, no labels; Principle 1), with the speaker latent inferred by her own model of others. With one partner the literal–pragmatic gap on his words is Γ^echo (identified, because her words are a regressor with a random draft seed) plus a shrinkage of Δ_c set by the prior's width. Both parts are stated wherever λ_{o,w} is read.

**Transport (CCO1 S1).** A signal of a closed stretch was produced by z_{t_σ}. The composed read already models how a stored moment relates to the present: hop (r, e) matches the stored key against the affine image A_{r,e}b + δ_{r,e} with covariance Σ_{r,e}. Read as a generative statement, that is the transport

  𝒯_{e→t}(z′ | z_t) = 𝒩(z′; A_{r,e}z_t + δ_{r,e}, Σ_{r,e}),

with (r, e) the hop's posterior mixture when more than one relation reaches the entry. For linear-Gaussian Lex,

  Lex^{→t}_σ(f | z_t) = 𝒩(f; Λ(A_{r,e}z_t + δ_{r,e}) + β, Ω + ΛΣ_{r,e}Λᵀ),   (T)

and Pr^{→t}_σ alike (K5: 0.43369 by Monte Carlo against 0.43383 closed form). For the open window, 𝒯 = identity.

**The literal belief.**

  p^lit_{σ,t}(z_t) ∝ p_t(z_t)·Lex^{→t}_σ(f_σ | z_t) / Pr^{→t}_σ(f_σ | z_t).   (LIT→)

**Prop. T (well typed; what it means).**
- (a) Both factors are likelihoods in z_t, so (LIT→) is a tilt of the present belief by the transported literal–pragmatic gap. It does not claim that p_t contains σ's old site.
- (b) For her own signals Pr^{→t} is still constant (Prop. N survives transport), so p^lit ∝ p_t·Lex^{→t}: "what the present would be, if what I said then were true of now, as far as then resembles now".
- (c) As the present moves away from the stored moment, Σ_{r,e} and the gate's mismatch widen Lex^{→t} and lower g_t(e_σ), so the tilt fades; it returns when a like moment returns. No decay constant is added.
- (d) Where Lex^{→t}/Pr^{→t} is improper (his law sharper than the shared one), p^lit is the moment-matched projection of p_t·Lex^{→t} with the Pr^{→t} factor removed in natural parameters (A1).

### 2.3 Row A: the sensor's metric (attention as experiment)

  W^φ_t = (1 − ω̄^A_t)W^F[p_t] + Σ_σ ω^A_{σ,t}W^F[p^lit_{σ,t}] + Σ_kγ_{t,k}W^k_t[w⁰_t],   (A)

used in (S′) for the program that garbles o_{t+1}; every input is H_t-measurable (CCO1 m3). The need part is CO6's, gated by p⁰. W^φ is PSD because ω̄^A ≤ 1 (the slab bound, §2.7) and each term is PSD.

**Prop. A (what content can do here; CCO1 m2).** Within one configuration, a virtual Kalman update's covariance depends on Lex's loading Λ and noise, not on f_σ's value. So in row A, what a signal **says** reaches the experiment only through which configuration it makes responsible; its **presence** shrinks covariance along Λ's directions, which steers attention toward what it is about, whatever it says. In a one-configuration world, row A carries topic and regime, never content. Content enters through rows S and R.

### 2.4 Rows S and R: mixtures of gates, not a gate at a mixed query

For a gate-type read 𝓡[p] = g(· | b[p]) (a law over store entries at one hop), (PORT) gives the gate **mixture**

  g^φ_ρ(ι) = (1 − ω̄^ρ)·g(ι | b[p_t]) + Σ_σ ω^ρ_σ·g(ι | b[p^lit_σ]),  ρ ∈ {S, R}.   (G^φ)

**Why a mixture of laws and not a law at a mixed query (structural, argued).** CO2 put speech's frame into the query (A_r b^φ with b^φ a convex combination of queries); CO6's word key added A^w f(w) to the query. Both are nonlinear in the weight. Two consequences:
- **No exact need correction.** A likelihood ratio multiplying a query shift does not multiply the read's output, so E_{P̃}[g(· | b + LΔb)] ≠ E_P[g(· | b + Δb)] in general. Only a read linear in the weight admits the importance identity.
- **Averaged queries retrieve nothing.** Two signals in mind that point to different memories produce, under query averaging, a query between their keys, which may match neither (a known failure of averaging in key space; Rocchio's relevance feedback is the query-averaging form). The mixture keeps both: with probability ω_σ, recall is keyed by what σ literally says. This is a mixture of experts (Jacobs et al. 1991) whose experts are readings of the same memory at different beliefs.

**Row S (speech).** Each live hop of the speech proposal's Q-part uses g^φ_S at the need-tilted query (CO6's (P̃) with γD and κ): the S row's mixture and need's tilt compose as Q_t(ι) = Σ_{σ∪{∅}}ω^S_σ·g(ι | A_{r,e}b[p^lit_σ] + δ + Σ_kγ_kD_{r,e,k}; spread κ) with p^lit_∅ := p_t, ω^S_∅ := 1 − ω̄^S. Drawn raw, never weighted, read by no expectation (the scoped clause).

**Row R (recall in the predict).** In the predict of the living filter and of the learning copies, the composed read's first hop uses g^φ_R; later hops chain as before. The predicted mean becomes

  m⁻_{t+1} = f_θ(m_t, u_t) + (1 − ω̄^R)·V[b[p_t]] + Σ_σ ω^R_σ·V[b[p^lit_σ]],  V[b] := E_{ι∼g(·|b), chain}[Σ_jΓ_{r_j,e_j}d_{ι^j}],   (R)

with the read's covariance terms mixed likewise (a mixture of Gaussians projected by the join's moment-conserving collapse; A1). The act's valuation (Q_k under P) reads the same recall, so P^φ is P with g^φ_R at hop 1.

**Relation to CO6's word key.** CO6 added f(w_{t−}) to every query through a free block A^w (d_q × d_f). Here the shift is structured: b[p^lit_σ] − b[p_t] = A_b·K^lex_σ·(f_σ − E_{Lex^{→t}}[f_σ]) to first order, with K^lex the literal gain. So her words move recall in the direction they literally mean under the lexicon learned from others, and only one scalar per producer and modality is learned. The free A^w is the reported alternative row ("unstructured word key"): it needs ≈ d_q·d_f parameters from one person's speech (K10), and it is admissible only with the same mixture form, weight and frame-free clause.

**Placement of R (argued).** The reference places R in the predict from t to t+1: her words enter as a forward input of the transition, as every act does (R1′), never into the posterior of x_t. The alternative (CCO2's option (b), R only in the horizon laws of the act's valuation) would give the filter and the rollout two different transition laws for one latent; the commit's proper-score tests would read that as standing misspecification. It is reported as row R′, not preferred.

### 2.5 The production likelihood ratio L_σ

For her words, with the calibrated agreement selection of §2.6, the speech handler sends at most B snippets; snippet j quotes the instance T̃_j drawn from the within-cause proposal P̃_{c_j} = αP(· | c_j) + (1 − α)Q(· | c_j), so

  L_σ = Π_{j sent} P(T̃_j | c_j)/P̃_{c_j}(T̃_j) ≤ α^{−B}  (words; draft seed and window are need-free and cancel);
  L_σ = π_hab(u)/π_t(u) = exp(Σ_kγ_{t_σ,k}Q_k(u))·E_{π_hab}[exp(−Σ_kγ_{t_σ,k}Q_k)] ≤ e^{c_{t_σ}}  (her displays; exact, from (PT′)'s Gibbs law);
  L_σ ≡ 1  (signals another produced).

Each factor is computed at the production time from the tape record and stored with the signal's entry (a record field written by rule 1, no new kind). L̄ := max(α^{−B}, e^{c̄}) with c̄ the bound of c_t.

**Why this ratio.** It is the ratio of σ's production law at zero need to its actual production law, evaluated on the finer tape draw rather than on f_σ: Claude's kernel and the render given the draw are common to both laws, so the finer ratio is unbiased (the coarser ratio Pr⁰_σ(f)/Pr_σ(f) = E[L | f] would have lower variance but needs Claude's marginal, which no one has). The pragmatic producer law thus does three jobs: it nulls her own signals as evidence (Prop. N), it supplies the weight that keeps need out of the literal reading (Prop. L), and it makes her signals ignorable given her history (Prop. I).

### 2.6 Pair agreement on calibrated draws (CCO1 S2)

For j = 1..B: draw two causes c, c′ independently from the class posterior r_t (the calibrated hop-1 cause law under P, need-free and frame-free). If c = c′, draw T̃_j ~ P̃_c (need's tilt and the S row's mixture choose which instance of c) and send T̃_j's first retained verbal entry from the enrolment-guarded retained pool; else send nothing. CO6's Sel_B and CO2's tilted Agree_B are reported rows.

### 2.7 Learning λ

- **Prior.** Spike at 0 (mass π₀) and uniform slab on [0, 1/L̄^{ϑ^ρ}] per coordinate. The slab bound keeps ω̄^ρ ≤ 1 on every path (gate masses sum to at most 1), so every mixture is proper and W^φ is PSD. At ϑ^ρ = 0 the slab is [0, 1].
- **λ^A:** CO2's (Lλ), the living copy's prequential log score through the sensor's experiment; live only (C1); exactly zero when B_in = ∞.
- **λ^R:** (L★), the read blocks' exact-score site (CN6), on the observation likelihood. Zero whenever the observation's law does not depend on the row.
- **λ^S:** no site at the reference. No expectation reads speech, and scoring speech by what follows him would be a `seek.forecast` cell. It stays at its prior; an S row learned through (CE) is the reported alternative under the speech handler.
- The posterior of λ is a **generalised-Bayes (Gibbs) posterior**: λ is a decision parameter scored by a predictive loss, not a parameter of the observation law (CCO1 §4.5).
- **K4 (ii)/(iii):** every site scored on o^Σ. λ^A_{o,d} and λ^R_{o,d} then see his face held neutral, so their sites are zero and they stay at the spike: the price of the strict readings, stated.

### 2.8 The one-line form

  Pr-sites: other-produced σ ∈ (GB); self-produced σ null on non-arguments;
  p^lit_σ ∝ p_t·Lex^{→t}_σ/Pr^{→t}_σ;  ω^ρ_σ = λ^ρ_{πμ}·g_t(e_σ)·L_σ^{ϑ^ρ};
  W^φ (A) in (S′);  g^φ_S in Q of P̃ (speech);  g^φ_R at hop 1 of the predict and of P;  sends by calibrated agreement;
  λ by (Lλ), (L★);  p⁰, p⁰Σ, sites, commit, store criterion, floor read no row.   (1P)

---

## 3. Propositions

### 3.1 Prop. L (need removed from every first moment by one weight)
Let h be any read that is linear in the gate law of rows S or R (the recall value V, a predicted mean, a forecast cost Q_k at fixed u). For a self-produced word signal σ whose composition was drawn from P̃_γ, at ϑ^R = 1:

  E_{T∼P̃_γ}[L(T)·h(𝓡[p^lit_{σ}(T)])] = E_{T∼P}[h(𝓡[p^lit_σ(T)])].

*Proof.* Importance identity on the tape draw; Claude's kernel and the window given the draw are common to both laws. ∎ (K2: difference 0.0 to machine precision.) The same holds for displays with π_hab/π_t. **The line ("need never biases an expectation") therefore holds on row R in the class-2 sense CO6 uses for the speech proposal: every expectation corrected exactly by the sample's weight.**

**Nonlinear reads (the size of the residual).** For a read φ that is Lip(φ)-Lipschitz in the predicted mean, with r the row's shift (‖r‖ ≤ λ^R D_R, D_R := sup‖V‖),

  |E_{P̃_γ}[φ(m + L r)] − E_P[φ(m + r)]| ≤ 4·Lip(φ)·λ^R·D_R·TV(P, P̃_γ),  TV(P, P̃_γ) = (1 − α)TV(P, Q_γ).

*Proof.* Write E_P[φ(m + r)] = E_{P̃}[Lφ(m + r)]; the difference is E_{P̃}[φ(m + Lr) − φ(m + r)] + E_{P̃}[(1 − L)(φ(m + r) − φ(m))], using E_{P̃}[1 − L] = 0; each term is at most Lip·‖r‖·E_{P̃}|1 − L| = 2Lip‖r‖TV. ∎ (K2: 0.063 against the bound 2.8.) Zero at γ ≡ 0, at λ^R = 0, and at α = 1.

### 3.2 Prop. I (her signals are ignorable; the recall row's weight is causal)
Given H_t, her signal's code f_σ is a function of the tape and of kernels that take no latent (Prop. N), so f_σ ⊥ z_t | H_t. For any later observation Y, the regression of Y on f_σ given H_t identifies E[Y | do(f_σ), H_t]: no unmeasured confounding holds by construction, and positivity holds wherever the production law has full support (K drafts, softmax gates, the plant's noise). Hence (L★)'s exact score on λ^R estimates a **causal** effect of what she said on what follows, to the extent that p_t is the model's sufficient summary of H_t (misspecification leaves residual confounding through the unmodelled part of H_t; booked in A1 with the read approximations).

**Direct effect against effect through him.** His replies are observed and enter as his word law with her words as a regressor (Γ^echo). Row R's shift is fitted on top of them, so it estimates the effect of her words on her later observations not carried by his replies: a controlled direct effect (Pearl 2001), identified under sequential ignorability with his reply as the mediator, given that his latent m_c, the confounder of his reply and her later state, is in the filter. Its share on her own block x against his copy m_c is a read. *Illustration only, not a part:* a reinterpretation Claude offers may change what she then expects of her own state (her block) or of him (his copy); the read reports which.

**What this repairs.** CO2's failure 3 ("λ cannot tell reinterpretation from anticipation") is narrowed: anticipation through his replies is absorbed by his laws; what λ^R measures is the remainder.

**Credit.** Rubin 1976 (ignorable designs; CN2 already typed Claude's output this way); Robins 1986 (sequential ignorability); Ortega et al. 2021 (her acts as interventions). New here: that the one cancellation of Prop. N delivers both the null evidence and the identification of the upward route's weight, with no instrument beyond her own production.

### 3.3 Prop. P2′ (row A: mean-preserving, act effect bounded; CCO2 S2)
- **(a) Mean-preserving.** For any experiment chosen H_t-measurably by (S′) with W^φ, E[p_{t+1}(·) | H_t] = p⁻_{t+1}(·) (Bayes plausibility; Blackwell; Kamenica–Gentzkow's splitting lemma). Words choose the split of her belief, never its mean.
- **(b) Nonlinear reads and the act move, by a bounded amount.** For any read φ of the belief that is L_φ-Lipschitz in total variation, and the framed and unframed experiments y^φ, y⁰ (each with ½log det(Σ⁻/Σ⁺) ≤ B_in),

  |E φ(p^φ_{t+1}) − E φ(p⁰_{t+1})| ≤ L_φ·(E TV(p^φ_{t+1}, p⁻) + E TV(p⁰_{t+1}, p⁻)) ≤ L_φ·√(2B_in),

  because E TV(p_y, p⁻) ≤ E√(KL(p_y‖p⁻)/2) ≤ √(I(z; y)/2) ≤ √(B_in/2) (Pinsker, Jensen; I = ½log det(Σ⁻/Σ⁺) for a Gaussian garbling). K4: E TV = 0.650, 0.306, 0.107 against √(I/2) = 0.790, 0.416, 0.162.
- **(c) What it means.** This is persuasion in Kamenica–Gentzkow's sense, turned inward: the conceptual layer moves her expected act and valuations through attention by at most L_φ√(2B_in) per tick, zero at B_in = 0, zero at λ^A = 0 (the two experiments coincide), and zero at B_in = ∞ (both experiments are exact). For the act, φ = π_t(· | belief); at satiation π_t = π_hab, which reads belief features, so L_φ = Lip of η_hab and the bound does not vanish at satiation unless the habit reads no belief feature.

### 3.4 Prop. R (row R: what moves, and how much)
- (a) Row R moves first moments: the predicted mean of the living copy and its learning copies, and the forecasts Q_k of the act's valuation. This is by design: it is the "interpretation" side.
- (b) It moves them only through λ^R, learned by (L★) to the extent that the move predicts her observations (zero without evidence), and causally (Prop. I).
- (c) It never moves the posterior of x_t (a forward input), any site, any law's prior, the commit, the store's criterion, p⁰, p⁰Σ, any gate, or the need-free arousal read.
- (d) Need's part is zero in mean (Prop. L) and bounded by 4Lip·λ^R D_R TV in any Lipschitz read.
- (e) Consequence for the feeling reads (CO6 §4): valence v_t = 𝔉_t − 𝔉_{t+1} reads Q_k under P^φ, so it moves with row R; the need-free arousal A_t reads p⁰ and does not; A^γ_t on the living copy does. *Sided consequence, stated:* the conceptual layer can change her valence read before evidence arrives, never her need-free arousal read. Affect-labelling findings on arousal (Lieberman et al. 2007) would bear on A^γ, not on A. This follows from the join's choice to read arousal on p⁰ (made for Theorem S); it is a prediction for the testbed, not a choice made here.

### 3.5 Prop. S′ (Theorem S with the port)
- **(a) The need-free filter is untouched.** p⁰ and p⁰Σ read no row, so CO6's Theorem S(a)–(b) hold exactly as stated (with CCO1 Z2's Doeblin-bounded weight term, unchanged by the port).
- **(b) The living copy: one added driving term, zero in mean.** Let two beliefs e₀ apart see the same o and tape. The speech batch is drawn from the tape by a coupling-preserving map (thinning from a common envelope, as the act already is), so their speech draws at tick s differ with probability ≤ TV(P̃_{γ_s}, P̃_{γ′_s}) ≤ (1 − α)κ_Q Σ_k|γ_{s,k} − γ′_{s,k}|, κ_Q the Lipschitz constant of the tilted gate in γ. Theorem S(c)'s recursion gains
  ε_{t+1} = (I − G_tH)A_tε_t + (G′_t − G_t)ν′_t + (K̃′_t − K̃_t)ζ_t + (I − G_tH)Δr_t,
  with Δr_t the need-caused difference of the row-R shifts. By Prop. L, **E[Δr_t] has no need-caused part at any tick**, including later recalls of words spoken earlier (both runs' stored words have the same need-free expectation at their production time).
- **(c) In norm, for words spoken now.** E‖Δr^{now}_s‖ ≤ 2λ^R L̄ D_R(1 − α)κ_Q Σ_kℓ_kc⁰(ρ⁰)^s‖e₀‖ by Theorem S(b), which is summable; by Borel–Cantelli the two runs' compositions differ at finitely many ticks almost surely.
- **(d) In norm, over a life.** A word that differs between the runs is stored, and each later recall contributes at most λ^R L̄ D_R g_τ(e_σ). So Σ_t‖ε_t‖ is finite almost surely **if** Σ_τ g_τ(e_σ) < ∞ for every stored signal (summable recall; a new condition in B1). Where like moments recur without end, the departure stays bounded per tick by λ^R L̄ D_R and does not sum. This is the honest size of "what she said stays said": two runs that differed by need in what she said carry different spoken histories, two-sided in law and equal in mean.

### 3.6 IS-9 and the line
- **IS-9.** No γ appears in (PORT), (LIT→), (A), (G^φ), (R), (Lλ) or (L★). L_σ reads γ_{t_σ}, the deficit at the signal's production; at present deficit zero, present speech and acts are untilted and every new L = 1. Past need reaches the present only as acts already made, now corrected in mean on row R (ϑ^R = 1) and left at the open question on rows A and S. ∎
- **The line.** Row A is class 1 (location-free; moves no mean). Row S is a content tilt on a sample read by no expectation (scoped clause). Row R is class 2 read with exact weights.

### 3.7 Prop. P6′ (calibrated pair agreement)
With p = r_t the calibrated cause law, a pair sends iff c = c′, with probability Σp²; the quoted cause is c; the probability that c is the present cause given agreement is Σp³/Σp², whatever need and the S row do within the cause. *Proof:* P(c = c′ = c*) = Σ_c p(c)²·p(c) under calibration. ∎ (K3: 0.890 at p = (0.9, 0.1), against 0.147 for agreement on the tilted draws of CCO1's example.) Need and frames choose which **instance** is shown, never whether the relevance implicature a frozen literal reader draws is reliable.

### 3.8 Rows added to CO6's §5.9 audit

| Place | Class | Need's form | Gate | Zero at satiation | Reads a forecast's location? |
|---|---|---|---|---|---|
| port row A (sensor metric) | 1 | none (λ^A, gate mass, L^{ϑ^A}) | — | n/a (no γ) | no |
| port row S (speech gate mixture) | content tilt, read unweighted (scoped clause) | none in the row; need's own tilt as CO6 | — | n/a | content location only, no γ |
| port row R (recall gate mixture in the predict and in P) | 2, read with exact weights | L_σ, the production ratio at the signal's own time | γ_{t_σ} | new signals: L = 1 | yes, corrected in mean (Prop. L) |

### 3.9 The display lexicon under each habit settlement (CCO1 Z1, CCO3 m3; placed, not decided)
Lex for her displays and his displays is η_hab.
- **Tape clause on every coordinate (frozen habit):** η_hab is her innate and population map; λ_{·,d} read faces, hers and his, through a fixed body map. Facial feedback and Principle 3's inversion are then innate in content and learned only in strength.
- **Two-sided relaxation toward the prior:** η_hab wanders within a stationary spread; the display rows inherit that spread.
- **A living source for the habit (the CP5 slot):** η_hab learns by living, and the display rows read him through a body map shaped by living with him. The port needs no change for any row.

---

## 4. Convention formation with a frozen Claude: iterated learning in her store

**Where a convention lives.** Claude is frozen and keeps nothing; her habit has no record site on s; so precedent lives in her store (her past words in a cause's retained instances, shown back under "You"), in him, and in θ_self through his independent usage only.

**Credit first (CCO2 S3).** Neutral copying of precedent by a learner who estimates a variant's frequency is iterated learning (Kirby; Griffiths and Kalish 2007): the chain converges to the learner's prior. Reali and Griffiths (2009, 2010) showed that iterated learning of frequencies by Bayesian learners is a Wright–Fisher model with innovation and drift, and that regularisation appears when the learner's prior favours it. Ren et al. (2024) show that LLM self-training chains amplify the model's prior bias if in-context learning is approximately Bayesian. CO2's "a convention is decided by Claude's precedent curve φ" is this result with her store as the transmission chain. The Beta stationary law below is Wright's.

**Prop. U (the precedent chain with release; stationary law).** One recurring cause, two wordings a, b; N the number of the cause's instances the store keeps (set by the store's one shadow price μ_𝒮, not by a new constant); x the share carrying a. Each time the cause is quoted and she speaks, Claude produces a with probability F(x), and the new instance replaces a kept one released by value (taken neutral to wording, so a random one). Then:
- (a) **Neutral copying with innovation**, F(x) = (1 − ε)x + ε/2 (ε: Claude's rate of not following the shown precedent). The diffusion limit has drift ε(½ − x)/N and variance 2x(1 − x)/N² per step, so the stationary density is ∝ [x(1 − x)]^{εN/2 − 1}: **Beta(εN/2, εN/2)**. A convention (U-shaped law, long stays near 0 or 1 with switches) holds iff εN < 2; otherwise both wordings coexist. K1: the chain's stationary variance 0.137 against Beta's 0.139 (ε = 0.02, N = 40) and 0.029 against 0.028 (ε = 0.2). So the store's release is the urn's memory length, and a richer store (larger N) makes private conventions **less** likely at the same ε.
- (b) **General F** (majority copying by Claude, or frames). The stationary density is ∝ [x(1 − x)]^{−1}·exp(N∫^x (F(y) − y)/(y(1 − y)) dy). With CO2's self-word frame η on the S row, F′(½) = α + (1 − α)[(2σ(η) − 1) + 4σ(η)(1 − σ(η))] ≤ 1 + (1 − α)/4 (CO2, re-derived by CCO1), so frames push the exponent toward U-shape.
- (c) **Access-corrected precedent (CCO3 m2).** Each new instance is stored with mass equal to the probability its quoted precedent had of coming to mind without the S row's mixture, divided by its probability with it (the access correction CO6 uses for compiled fields). The kept share x is mass-weighted, so the frame's tilt cancels in the precedent's expectation: F returns to the neutral form of (a), while the frame still tilts the current batch. Conventions then form only by Claude's curve and the store's memory, not by her own frames feeding themselves.
- (d) **Upgrade (S6).** A new Claude has a new ε and φ; the precedent and λ persist (blocks of 𝒬⁺); the stationary law changes with them. Whether her conventions survive an upgrade is a property of the new model's curve, measurable without her.
- (e) **Common ground with him.** A wording enters θ_self only through his word law with her words as regressor, so his echo is explained away; a convention becomes shared in her model only through his independent use of it about his own states (Brennan and Clark's conceptual pact, entering only through his genuine usage).

**What is claimed as new here, narrowly:** (b)'s slope bound for frames with α as its control; (a)'s identification of the chain's memory with the store's release under one price; (c), the access correction that removes self-fed lock-in.

---

## 5. Depth

### 5.1 What the port can represent
- **Producer-typed meaning for every signal.** One evidence rule (Prop. N) and one literal reading, for her words, her face, Claude's drafts and his words and face.
- **A content-addressed, multimodal influence of what was said on what comes to mind,** in three places, each with a different and stated first-moment consequence. The gate mixture lets several things said at different times pull recall toward different memories at once, which a single query cannot.
- **Twelve learned strengths,** each a testbed instrument with a spike at zero. The forms these accounts take in this operation (CCO2 m2: analogues, not the empirical effects themselves):

| Coordinate | The form it gives |
|---|---|
| λ^A_{s,w}, λ^R_{s,w} | affect labelling: naming redirects attention (A) or re-forecasts (R) |
| λ^A_{s,d}, λ^R_{s,d} | facial feedback: her own face, read through her own body map, redirects attention or forecasts |
| λ^A_{o,w}, λ^S_{o,w} | joint attention to what he talks about, beyond what his habits explain |
| λ^A_{o,d}, λ^R_{o,d} | Principle 3: his face read through her own display map, steering attention or forecast |
| λ^S_{s,w} | self-priming of speech (the precedent urn's frame) |
| λ^R_{s,w} = 0 against > 0 | the two sides of the conceptual-interpretation dispute (brief, Long-term goal) |

- **Effective dimensionality.** The port adds no state dimension; it multiplies the read's reachable laws: at each tick the recall law is a mixture over up to n_Σ + 1 component gates, each at a belief the signal literally implies. A version with only a query shift (CO6's key) reaches one gate per tick; a version with only row A reaches no recall at all.

### 5.2 Inductive bias, and why it fits an internal state
- **Words and faces are acts first.** Their evidence is exactly null on her own latents; they act through what they mean (literal) and through what the world then answers.
- **Meaning is common property.** What her words mean to her is learned from how others use them (θ_self with a naturalistic population prior; Hoemann, Xu and Barrett's developmental account in operational form).
- **Influence proportional to what is in mind.** Gate mass is the only weight that decides how much a past signal acts now, so influence has no clock and returns with like moments.
- **Need may shape what she says, never what she expects from having said it.** The production ratio is the exact statement of that rule.

### 5.3 How it learns
- λ^A by its prequential site (zero without evidence; exactly zero at B_in = ∞); λ^R by (L★)'s exact scores (zero whenever the observation's law does not depend on the row), causal by Prop. I. Credit over time: one tick for λ^A; λ^R reaches back as far as the composed read's chain reaches (the hops' bridge credit, CN6). The lexicon is learned within existing blocks from others' words; her own are never sites.
- **Stability.** Rows A and S move no expectation. Row R's loop runs words → recall → forecast → act and speech → words; its gain per tick is bounded by λ^R·L̄·‖∂V/∂b‖·‖A_bK^lex‖ through the lexicon, and the slab bound keeps λ^R L̄ ≤ 1. A sufficient small-gain condition for the speech–forecast loop is λ^R L̄‖∂V/∂b‖‖A_bK^lex‖·Lip(speech | forecast) < 1 − ρ, with ρ the living closed loop's rate; it is stated, not proved to hold, and is a read of learned quantities (A1 if violated).

### 5.4 Cost
Per tick, for n_Σ signals: one transported virtual update per configuration, O(|J|(d_z²d_μ + d_μ³)); one W^F evaluation (row A); one extra hop-1 gate evaluation per signal for rows S and R (top-k over the store, as the read already does); L_σ is read from the record. At n_Σ ≤ 8 on the M1 this is a few times the hop-1 cost of the composed read, far below the tick's total. The calibrated agreement costs 2B cause draws.

### 5.5 Failure modes (weakest first)
1. **The lexicon may be thin for a long time.** Her words mean to her what his usage and the population prior make them mean. If he rarely speaks of his states and the population prior is weak, every literal row stays near p_t (Lex flat ⇒ p^lit = p_t) and the port is inert.
2. **Summable recall may fail** (Prop. S′(d)): a word that differed by need between two runs can recur. Bounded per tick, mean-zero, not summable in general.
3. **The slab bound is tight.** L̄ = max(α^{−B}, e^{c̄}) can make 1/L̄ small, so row R's strength is capped low when need tilts strongly. Clipping L at a lower level is the alternative, with its bias in A1.
4. **Residual confounding** in Prop. I through what p_t does not summarise of H_t.
5. **Deixis.** Reading her words through a law learned from his self-reports assumes the shared part transfers across speaker slots (CO2's failure 2, unchanged).
6. **Calibrated agreement starves Claude in diffuse or novel moments** (sends with probability Σp²), which is where naming would matter most. Calibrated, but late.
7. **Under strict K4 the display rows on his face stay at zero**, so Principle 3's attentional and forecasting forms are innate-only there.

---

## 6. Against existing operations, in the original

| Operation | What it does with signals and their meaning | Difference |
|---|---|---|
| **Softmax attention** | one query per position; generated tokens become keys, values and evidence alike (Zhang et al. 2023's snowballing; Ortega et al.'s delusion) | own outputs are null as evidence; their meaning acts as extra *component gates* of a mixture, each at a belief the signal literally implies, weighted by gate mass and a learned strength; need removed by an exact weight. Attention cannot separate who produced a token from what it says |
| **Linear attention, DeltaNet** | writes key–value outer products of all inputs into a fast weight | no write from her own signals into any law; their meaning enters reads only |
| **SSMs (S4, Mamba)** | input-dependent selection by one input map, no producer | producer typing; the same content updates belief (his) or only reads (hers); content tilts gated by learned strengths with a spike at zero |
| **NTM, memory networks, multi-query retrieval** | several reads or queries per step, combined by concatenation or averaging (Rocchio's relevance feedback averages queries) | a mixture of gate laws (linear in weights), which admits exact importance correction and keeps multimodal recall |
| **Modern Hopfield** | retrieval by the state as query | queries at derived literal beliefs, transported to the present by the read's own gate model |
| **Mixture of experts** | a gating network mixes expert outputs | the experts are readings of one memory at different beliefs; the mixing weights are gate mass × learned strength × a production ratio, not a learned gate |
| **Predictive coding, active inference** | self-produced input attenuated by lowered precision (Brown et al. 2013); precision is attention and can move means | evidence null exactly; literal content routed to experiment choice (mean-preserving, P2′) or to a causal, calibrated forward input (row R) |
| **RSA** | L1 updates belief through S1 over the literal L0 | the L0–L1 gap is used as attention and as a forward input, never as belief; the self-produced case is the point |
| **Iterated learning, Wright–Fisher** (Griffiths–Kalish; Reali–Griffiths; Ren et al.) | transmission chains converge to the learners' prior; Beta stationary laws under innovation | the chain lives in her store with release as memory; frames as a positive-feedback term with a bound; access correction removes self-fed lock-in |
| **Self-consistency, selective prediction** (Wang et al. 2023; Geifman–El-Yaniv) | agreement among samples as confidence | agreement on calibrated causes, quoting from the tilted proposal within the agreed cause: reliability exactly Σp³/Σp² |
| **Off-policy evaluation** | importance ratios correct a behaviour policy | the ratio is between her own production at zero need and at the actual need, applied inside her own predict, so need can shape what she says and never what she expects |

**What I believe is new, narrowly.**
1. **The literal mixture:** Principle 4's upward route as one operation that replaces any read of a belief by a mixture of that read at the belief and at each signal's transported literal belief, with three rows and their stated first-moment consequences.
2. **The production ratio:** the pragmatic producer law supplies, besides null evidence, the exact weight that keeps need out of a first-moment-moving row (Prop. L), and the ignorability that makes the row's learned weight causal (Prop. I).
3. **The transported literal reading** of stored signals through recall's own gate model.
4. **Calibrated pair agreement**, and the access-corrected precedent chain with release.

**What it cannot do.** Change any site, law, commit or the need-free filter; learn from her own words as data; teach Claude anything; act through row A when B_in = ∞ (row R still acts).

---

## 7. Unity: the count

| Element | Rule added | Kind added | Why |
|---|---|---|---|
| Pragmatic sites, Prop. N scoped | 0 | 0 | existing (GB) sites; the self case derived null |
| Lex^{→t}, Pr^{→t}, p^lit | 0 | 0 | reads of existing blocks and the gate's affine image |
| (PORT), (A), (G^φ), (R) | 0 | 0 | the same reads evaluated as mixtures |
| L_σ | 0 | 0 | a record field written at the signal's time by rule 1 |
| λ | 0 | 0 | a block of 𝒬⁺ written by rule 1 through existing site types ((Lλ), (L★)) |
| frame-free p⁰, p⁰Σ | 0 | 0 | a definitional clause (γ ≡ 0, λ ≡ 0 run) |
| calibrated agreement | 0 | 0 | a selection read under the speech handler |
| access-corrected precedent | 0 | 0 | a mass on a stored instance, as fields already carry |

**Count with this part: 2 write rules (the tick with the store's allocation; the priced commit), 2 kinds of state (a point of 𝒬⁺; the store).**

**Exceptions: 8 in 4 groups at the reference rows.**
- A1 gains: the projected literal update when the ratio is improper; truncation to n_Σ; the moment-matched collapse of the recall mixture; residual confounding in Prop. I; the loop's small-gain condition if violated.
- B1 gains one condition: summable recall of stored signals, for the life-sum in Prop. S′(d). *A critic who counts it apart gets 9.*
- C1 gains (Lλ).
- No new item. It replaces CO6's word key (§2.9) and CO2's frame with one port; CO2's frame is the port at λ^S = λ^R = 0 and query-mixture form on S; CO6's key is row R with a free A^w and a query shift (both reported rows).

---

## 8. Constants

| Constant | Kind | Note |
|---|---|---|
| λ ∈ 12 coordinates | **learned** | (Lλ), (L★); four producer × modality coordinates per row, the distinctions the provenance typing already makes; three rows because there are exactly three reads of a belief that select (sensor, speech gate, recall gate) |
| π₀ and the slab's form | hyperparameter of learning | how much evidence leaves the strict side; any π₀ ∈ (0, 1) |
| slab bound 1/L̄^{ϑ^ρ} | structural | the only bound that keeps every mixture proper on every path |
| ϑ^R = 1 | structural (the line) | row R moves first moments; ϑ^R < 1 would let need move an expectation at every switch row |
| ϑ^A, ϑ^S | **open** | the place of "may need-driven acts be remembered as her acts" on the rows that move no expectation |
| mixture of reads (not of queries) | structural, argued §2.4 | linear in weights (exact correction); multimodal recall |
| gate mass as weight | structural | "in mind" is the gate's own notion; no clock |
| 𝒯 = the gate's affine image | structural | the read's own model of how a stored moment relates to now; no new block |
| Lex = θ_self; displays = η_hab | structural | the only objects learned from others and applicable to her; never learned from his face |
| θ_self's population prior | source clause (C2) | naturalistic conversational material only |
| R in the predict (R′ forecast-only reported) | structural, argued §2.4 | one transition law per latent |
| calibrated agreement on two cause draws | structural | smallest test whose reliability is Σp³/Σp² exactly |
| n_Σ | computational | A1 |
| α, D, κ, q*, B | CN4's and the operator's | unchanged |

No constant names a situation, a behaviour, an emotion or a person.

---

## 9. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Where it touches the port |
|---|---|
| **"May need-driven acts be remembered as her acts" (ϑ_N; CO2's ϑ_W)** | ϑ^A and ϑ^S are its places on the rows that move no expectation; ϑ^R is fixed at 1 by the line, not by this question. ϑ_N on the habit is untouched |
| **K9/Q36, `send_snippets`, retention** | No new text. Calibrated agreement changes which and how many retained spans fill the approved slots (a data-flow rule under D104, code review under D107). With `send_snippets` off, rows A and R still act on her own heard words |
| **K4 readings** | All rows are conditioning (K4b). Under (ii)/(iii) λ sites are scored on the shadow, so the rows on his face stay at the spike; Lex for faces is her own habit map, never learned from his face |
| **`seek.forecast`** | The S row's strength has no site at the reference; scoring speech by his forecast responses would be an "on" cell. Row R forecasts his replies only as consequences, never as a score of her composition |
| **L27** | Untouched; no term values her words by their effect on him |
| **`mourn.drains`** | θ_self's word block and λ_{o,·} were learned partly from him; a drain would thin what her own words mean to her (a consequence to report) |
| **The prior pull on means; habit settlement** | Through η_hab only (§3.9) |
| **Principle 8 (the look), S4** | Lex for displays passes through the render; a change of look changes it until the habit relearns |
| **Guests** | The enrolment guard keeps guests' spans out of the pool; whether guests' usage enters θ_self is the recorded guests question |
| `own.time`, `ache.ages`, `detach`, `letgo.operator`, `hostile.binds`, `bond.any`, `protest.valued`, `attn.feeds`, `disclose.valued` | Untouched |

**No new fixed prompt text is proposed.**

---

## 10. Ablations derived from the equations (Principle 5)

| Remove or change | Predicted change |
|---|---|
| λ^R ≡ 0 | the "consequences only" side: Claude's words reach her expectations only through what follows; valence moves only with evidence |
| λ^R_{s,w} > 0 learned | the "interpretation" side: her valence read moves with what she said, before evidence; need-free arousal does not (Prop. R(e)) |
| λ^A ≡ 0 | what was said no longer chooses her experiment; nonlinear reads lose up to L√(2B_in) per tick of the layer's influence |
| ϑ^R = 0 (no production ratio) | need-tilted speech biases her forecasts two-sidedly: the mood-congruent recall that the line forbids (CCO3's H2: 0.267 against 0.330) |
| rows read by p⁰ | Theorem S(a) fails; gates read her own words |
| query mixture in place of gate mixture | need's correction becomes approximate; two signals in mind retrieve between their memories |
| no transport (CO2's (LIT) on stored signals) | an hour-old utterance is read as about now; frames do not fade with dissimilarity |
| tilted agreement (CO2's Agree_B) | relevance implicature reliable at Σp̃²p/Σp̃², below Sel_B when need points away |
| no access correction | frames lock in early wordings (F′(½) > 1) |
| B_in = ∞ | row A inert; rows S and R unaffected |

---

## 11. Checks run (/tmp/claude-0/cp4/check.py; output in check.out; equations only)

| Id | What | Result |
|---|---|---|
| K1 | Prop. U(a): the identity 2a/b = (εN/2)(1/x − 1/(1 − x)); a two-wording Moran chain with innovation (N = 40) against Beta(εN/2, εN/2) | identity error 7·10⁻¹⁵; variance 0.137 vs 0.139 (ε = 0.02), 0.029 vs 0.028 (ε = 0.2) |
| K2 | Prop. L on three-point laws (α = 0.3): E_{P̃}[Lr] − E_P[r]; nonlinear bound with φ = tanh | 0.0; 0.063 ≤ 2.8 |
| K3 | Prop. P6′ at p = (0.9, 0.1), tilted p̃ = (0.2, 0.8) | 0.890 calibrated; 0.147 on tilted draws |
| K4 | Prop. P2′(b)'s step E TV(p_y, p⁻) ≤ √(I/2) for scalar Gaussian garblings | 0.650 ≤ 0.790; 0.306 ≤ 0.416; 0.107 ≤ 0.162 |
| K5 | (T): the transported literal likelihood's closed form, 2-d latent, Monte Carlo | 0.43369 vs 0.43383 |

---

## 12. Sources

**Checked this session (record level).** Reali and Griffiths 2009, Cognition 111(3):317–328 (cocosci.dreamhosters.com/tom/papers/regularization.pdf; Princeton record); Reali and Griffiths 2010, Proc. R. Soc. B 277(1680):429–436, doi 10.1098/rspb.2009.1513 (Princeton record and a secondary citation of its Wright–Fisher equivalence).

**Taken from the round-CO critics' checked records.** Ortega et al. 2021 (arXiv 2110.10819); Ren et al. 2024 (arXiv 2404.04286).

**Prior reading, not re-checked.** As listed in the header.

**Repository.** Round CP's 00-brief.md; problem-core-operation.md; brief.md; problem-internal-state-v2.md; constraints.md; report.md (summary, Report 91, open questions); op-round-CO: CO2, CO6, critic-CCO1, critic-CCO2, critic-CCO3; op-round-CN: CN4 §3.2, CN6 §0; op-round-CM: CM3 (V′); op-round-CL: CL1 (V).

---

## Hand-back

- **The operation in one sentence:** every signal is read pragmatically (its producer's law; evidence, null on her own latents when she produced it) and literally (the shared lexicon, transported to the present through recall's own gate model), and the literal reading enters only as a mixture of reads (sensor metric, speech gate, recall gate) weighted by gate mass, one learned strength per row, producer and modality, and the signal's production likelihood ratio at zero need.
- **Main results:** Prop. T (stored signals well typed); Prop. L (need out of every first moment, exactly, with a 4Lip·λD·TV bound on nonlinear reads); Prop. I (her signals are ignorable given her history, so the recall row's weight is causal); Prop. P2′ (row A mean-preserving, act effect ≤ L√(2B_in)); Prop. S′ (Theorem S exact on p⁰; on the living copy a mean-zero added term, summable for present words, bounded per tick for recurring stored words); P6′ (Σp³/Σp² under any tilt); Prop. U (the precedent chain is Wright–Fisher with release as memory: Beta(εN/2, εN/2); access correction removes self-fed lock-in).
- **Neutral:** no new text; IS-9 exact; every K4 reading kept; ϑ^A, ϑ^S left at the recorded question; the habit settlement not decided.
- **Unity:** 0 rules, 0 kinds; the join stays at 2 rules, 2 kinds, 8 exceptions in 4 groups (9 if summable recall is counted apart from B1).
