# CH4: The renormalised instrumented hierarchy. CG4's cone blocks share one fine transport, run at each scale on a learned random clock whose law follows a learned law in scale; every lag of her held act is instrumented by regressors frozen at the moment she chose it

Designer CH4, round CH (deepening), 2026-12-14. Slot (00-brief.md, CH4 row): *the instrument at every lag, and slow state learnable. Regressors computed when the act is chosen, for every lag of a held act (CCG1's counterexample); what strict K4 still costs under each reading (CCG3); CG4's scale blocks with parts shared across scales so day-scale prediction is learned by living, and exactly what must stay innate below the data's horizon (at `own.time`, `ache.ages`, `mourn.drains`).*

**Binding sources read.**
- Round CH's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles).
- From report.md: the summary, Report 83, and the open-questions list (own.time, ache.ages, mourn.drains, K4 and their round notes CB–CG).
- constraints.md: K4, K4b, the two-sector consequence, K10 (data scale).
- The parent, CG4, in full.
- critic-CCG1.md (§§1–3, §7, §10, §11), critic-CCG2.md (findings 1–4, §2.5, §5), critic-CCG3.md (§5, §8.1–8.3, the switch table).
- CCG1's counterexample script /tmp/claude-0/ccg1/c6.py (read only).
- CD6 §4.4 (the horizon proposition), for what an innate prior must carry below a data horizon.

**Checked this round by web search (records and abstracts).**
- Shi, Wang and Fox, *Sequence Modeling with Multiresolution Convolutional Memory*, ICML 2023 (PMLR 202:31312–31327): a wavelet-tree memory with filters shared across a dilated causal convolution tree, O(N log N) memory.
- Stern and Wolkowicz, *Exponential nonnegativity on the ice cream cone*, SIAM J. Matrix Anal. Appl. 12(1):160–165, 1991 (record only; the text is paywalled).
- Abry and Veitch, *Wavelet analysis of long-range-dependent traffic*, IEEE Trans. Inf. Theory 44(1):2–15, 1998; Veitch and Abry, IEEE Trans. Inf. Theory 45(3), 1999 (records).

**No validation was run.** There was no simulation of behaviour, no scripted partner, no gate and no benchmark. I ran one short check of an identity (K1, §16), in /tmp/claude-0/ch4/k1.py.

**Independence.** I read no other round-CH design.

---

## 0. The operation in one paragraph

Her state is CG4's typed product cone, S = (π, q):
- π is the bank of causes (orthant, per head), CF6/CG4 unchanged;
- q = (q^H, q^1, …, q^B) are Lorentz predictive blocks over an invertible causal Haar transform of the world-caused stream. Block b is touched once per 2^{b−1} ticks of its clock.

The tick is CG4's single positive map, Bayes for a defined model: the bank is the prior over the blocks' transports, and the blocks' predictive densities are the bank's likelihoods.

**Two things change.**

1. **The scale blocks are no longer separate parameter sets.** Every E-block uses one shared fine transport P(ψ, ι), with its command and cause parts, and one shared set of emission maps 𝒪_k. At scale b, the shared transport is run on a **random clock**: a learned number N_b = 1 + N′_b of fine steps per event, with N′_b negative-binomial. The coefficients are read in units D_b, an amplitude per scale and per coordinate group.
   - The few per-scale numbers φ_b (clock mean and dispersion, command gain, amplitudes) follow a **learned law in scale**, φ_b = Φ(b; β) + δ_b. The law's coefficients β are learned from the scales the data cover. The departures δ_b are exchangeable across scales and shrink to zero where a scale has had few events.
   - So the day-scale blocks are learned by living. Their transport and emission come from every fine tick, their clock and amplitude from the law fitted to the minute-to-hour scales, and their own departures from their own rare events as these come.
   - What stays innate below the data's horizon is one structural assumption: the law continues in its stated class, and unseen scales' departures are exchangeable with seen ones. The off-time rule at `own.time` is the other place.
2. **The instrument is frozen at decision time.** For a command held from t_c with known residual ε_c, every lag k of the hold is scored by an outcome y^{(k)} = φ(o_{t_c+k}) − ĉ^{(k)}(D_{t_c}) and a regressor G^{(k)}_{t_c} ⊗ ε_c. Both are computed from what she knew when she chose: no later observation enters either.
   - The k-step **held-step response** of every admitted outcome is then identified exactly, at every lag, under any misspecification (Theorem I′). This repairs CCG1's counterexample: the frozen moments recover 0.70, 1.26, 1.71, 2.07 against a true 0.70, 1.26, 1.71, 2.07 (K1).
   - The lags also teach the world's own propagation of her perturbation, free of confounding, which is the Markov-parameter (Ho–Kalman) reading (Prop. H).
   - Coarse scales use window instruments, in a reduced form that is always exact and a structural form (two-stage least squares) that is exact under the model's own aggregation assumption, which can be tested.

**The one-line form.**

  S_{t+1} = 𝒩[𝒜_{o_{t+1}, u_t}(S_t; P, 𝒪, φ_{1:B})],  φ_b = Φ(b; β) + δ_b,  θ ← IOR′(θ; {G^{(k)}_{t_c} ⊗ ε_c, y^{(k)}}_{k ≤ K_c}),   (O″)

where 𝒜 is CG4's (bank Bayes step) ⊗ (prior-averaged observe-and-carry of each block). Block b's operators are T^b_k(ψ, ι) = 𝒪_k ∘ 𝔼[P_b(ψ, ι)^{N_b}].

---

## 0.1 Objection ledger (every serious objection to CG4, and the minors)

| Critic, objection | Answer | Where |
|---|---|---|
| **CCG1 S1:** Theorem I fails after the first tick of a hold, because G_t and the nuisance read outcomes that ε_c moved (two-tick counterexample: 1.050 against 0.700) | **Repaired as CCG1 proposed, and extended.** Every regressor and baseline is frozen at t_c (Lemma D). The estimand is restated honestly: the lag-k held-step response, always identified; the structural command coefficient is its projection, equal to the truth at lag 1 or when the model's propagation is right. Lags beyond the hold and coarse windows use window instruments (reduced form always exact; 2SLS under a testable exclusion). Information is counted per hold, jointly across lags, and as a martingale across holds | §4, Theorem I′, Prop. H, K1 |
| **CCG1 S2:** Theorem S′(a) needs causes to agree on transport to about 10⁻⁵; "one contraction for the run" holds only where the bank barely matters | **Restated where it is true** (CCG1's repair). Theorem S″: (a) boundedness always; (b) the blocks forget their start, **given the bank's path**, at a shared certified rate per event, with no small-gain condition (a triangular cascade); (c) the bank's own forgetting belongs to CH3's per-head floors and observability, with Boyen–Koller, Russo–di Bernardo–Sontag, van Handel and Le Gland–Oudjane cited. S′(a) is kept only as a sufficient condition, with CCG1's numbers | §8 |
| CCG1 m1 (item-delta information) | Pre-observation responsibilities π⁻ in the quasi-score, and the prediction-error (RPEM) increment ψψᵀ/S as the bound for item deltas and shared operators. It never exceeds Fisher (CCG1 Y1, Q3) | §10 |
| CCG1 m2 (Stein needs Gaussian draws; projection makes atoms) | The act's draw is truncated to the interior by rejection, not projected. The estimand is stated as the linear projection of the response on her own act's variation, Σ_ε⁻¹Cov(Y, ψ \| D), which is always exact. It equals the average derivative when the draw is Gaussian away from the walls | §4.3(d) |
| CCG1 m3, CCG2 S3 (IDE reference changes with K4; marginal habit draw fails Miles's null) | His node is drawn from the habit world **given the cause path** of the do(u) rollout. The form is the same under every K4 reading, and the law used to draw it is stated per reading. CH6 owns the comparison of estimands; this design takes no side among them | §9 |
| CCG1 m4 (coarse blocks see a handful of samples a week) | Answered by tying (§2) and the learnability count (§6) | §§2, 6 |
| CCG1 m5 (LMI count) | Tying cuts the exact certificates from about (B + 1)·K per kernel and block to K + 1 shared ones; numbers given | §2.3, §12 |
| CCG1 m6 (H before E₁ is one of two orders) | Stated: both orders are well typed; the choice is structural; under strict K4 there is no H block | §9 |
| **CCG2 S1:** days-long state from rare events is the clockwork / multiresolution principle; Haar memory exists (Shi, Wang and Fox 2023) | Cited (MultiresLayer; Willsky 2002; Crouse, Nowak and Baraniuk 1998; Koutník et al. 2014; Chung, Ahn and Bengio 2017). The claim is narrowed to: a valid predictive density per scale under a convex cone certificate, evidence counted once by invertibility, and now **the scales tied by a learned scale law with exchangeable departures**, so the slow blocks are learnable. MultiresLayer shares filters across its tree; it carries no predictive density, no causes and no instrument | §§2, 11 |
| **CCG2 S2:** Theorem S′(a) is the network contraction theorem | Cited (Russo, di Bernardo and Sontag 2013; Šiljak). S′(a) is demoted; S″(b)'s cascade is elementary and is claimed only as its application | §8 |
| CCG2 m1–m4 | R-b restated against **time-homogeneous** finite predictive states (Kronecker's theorem; an age or clock input, as in HiPPO-LegS, can give power-law memory, and the bank carries that age); Dudley 1974 and Bronshteyn–Ivanov 1975 for R-a; Lansdell and Kording 2023 beside node perturbation; Prop. 1's collapse named GPB1/IMM on OOM operators | §11 |
| **CCG3 S1:** "strict K4 no longer costs her causal learning" holds only under the narrowest reading | **Withdrawn and replaced by a per-reading statement.** Theorem I′ holds for any regressor and baseline measurable at decision time, so a **shadow** copy that never reads his face keeps identification and loses only efficiency. The cost under each of the three readings is stated exactly (§5), including the slow-state cost under the original K4 | §5 |
| **CCG3 S2:** the days-long state cannot be learned in a life (block 20 about 25 events a year; offline data stop at scale 12) | **Repaired by tying, as CCG3 proposed, in a specific form:** shared fine transport, per-scale random clocks, and a learned law in scale with exchangeable departures. Its fixed point is exact self-similarity (Prop. T2(b)), and its other limit is Markov decimation (T2(c)). The learnability table gives every block's event count, offline and lived. The single innate assumption below the horizon is named (§7) | §§2, 6, 7 |
| CCG3 m1 (innate partition g of his face) | Removed. His channels enter as a continuous index through her own inverse plant (W₀P₀⁺, as CG5's Π and CG6's ψ_O) | §1 |
| CCG3 m2 (P_m from recorded strangers) | Stated as the population prior of K4b(ii), refined by living only under lax K4 | §9 |
| CCG3 m3 (R4 needs an injected perturbation of the Claude coupling) | Adopted: CG6's choice among K drafts drawn from a known p*(k) is R4's instrument, and nothing is injected. The residual is e_k − p* | §4.5 |

---

## 1. Objects

**What is unchanged from CG4.**
- The coordinates: her body; his face, head, gaze and prosody; his words, through a frozen contextual encoder trained without affect labels (CCG2's caveat applies: it is perception, not label-free in content); timing. Her face, voice and words are cut: computed, never scored.
- The bank 𝔅, as CF6/CG4.
- The H block (his channels, scored only under lax K4).
- The Haar transform 𝒲 with B ≈ 20 scales at h = 0.1 s.
- The collapse (Prop. 1), the self-read with ports swapped, the habit with ϑ left open.

**His channels as an index under strict readings (CCG3 m1).** The innate partition g is removed. His face enters as ι^p = ψ_O(o^p) = W₀P₀⁺ o^p: his face expressed in her own actuator coordinates by her innate plant's inverse (later, at S4, her learned inverse model). That is a continuous index, and no designer partition of his face is needed. Which coefficients on ι^p may be learned depends on the K4 reading (§5).

**Command and its known exogenous part.** u = (u^y, k):
- u^y ∈ Y (box), lifted by the innate synergy ψ(u) = W₀u;
- k is the index of the draft chosen among the language layer's K drafts (CG6 C2), drawn from a known p*(k).

Both are drawn from laws she knows exactly:
- u^y from the act's law p̃_t **truncated to the interior of Y by rejection** (not projected; CCG1 m2), with residual ε_c = ψ(u_c) − E_{p̃}ψ;
- k from p*, with residual e_k − p*.

*Typing rule (CG4's, kept):* a route carries a lived effect only if its emission has a known exogenous part.

**Clocks.** Each E-block b has events at every 2^{b−1} units of its operational time τ_b. In session, τ_b counts ticks. Over a gap, how τ_b advances is the off-time rule (§7.1), which sits at `own.time`.

**Shapes.**
- All E-blocks share one cone L^d, with d ≈ 24. Tying needs one state space across scales, so CG4's d₁ = 32, d_b = 12 become one d.
- The H block is L^{d_H}, with d_H ≈ 32.
- Haar coefficients at every scale have the stream's dimension d_w. Coordinates are grouped into G ≈ 4 groups (her body, timing, his face and voice, his words).

---

## 2. Tied transport across scales: one fine transport, a random clock per scale, a law in scale

### 2.1 The parameterisation

**Shared parts (one set for every E-block):**
- the fine transport P(ψ, ι) = P⁰ + Σ_j ψ̃_j P^j + Σ_s ι_s P^{Δ,s} on L^d, with σᵀP(ψ, ι) = σᵀ;
- emission maps 𝒪_k, k = 1..K, positive on L^d with σᵀΣ_k 𝒪_k = σᵀ;
- emission kernels 𝒩(μ_k, Σ_k) on **normalised** coefficients;
- the bank's contributions (in stream units), projected to each scale by 𝒲, which is linear and has no parameters.

**Per-scale numbers (a few per scale):**

  φ_b = (log m_b, log a_b, log g^u_b, log D_b^{(1)}, …, log D_b^{(G)}) ∈ R^{3+G}.

- m_b and a_b are the mean and shape of N′_b ~ NegBin(mean m_b, shape a_b).
- g^u_b is the command gain at scale b.
- D_b^{(g)} is the amplitude of group g's coefficients at scale b.

**Block b's operators:**

  T^b_k(ψ, ι) = 𝒪_k ∘ 𝒢_b(ψ, ι),   𝒢_b(ψ, ι) = 𝔼[P_b(ψ, ι)^{1+N′_b}] = P_b·(I + (m_b/a_b)(I − P_b))^{−a_b},   (T-tied)

with P_b(ψ, ι) = P⁰ + g^u_b Σ_j ψ̃_j P^j + Σ_s ι_s P^{Δ,s}, and the kernel of key k at scale b given by κ^b_k(c) = |D_b|⁻¹·𝒩(D_b⁻¹(c − m^b_J); μ_k, Σ_k). The command index at scale b is CG4's window-mean ψ̄^{(b)}.

The closed form is CD6's discrete subordination: E[P^N] for a Gamma-mixed Poisson count. So each scale's transport is the shared fine transport run on a **learned random clock**. That is the same object the line already uses for gaps and horizons (CD6, CE3), now used for scale.

**The law in scale and the departures:**

  φ_b = Φ(b; β) + δ_b,  Φ(b; β) = β₀ + β₁(b − 1) [+ β₂ spline terms in b, few and fixed in number],  δ_b ~ 𝒩(0, diag τ²) i.i.d. over b.   (L)

An optional per-scale low-rank adapter on P (rank r_a ≤ 1) has a zero-mean prior and is held inside the norm budget (B).

**Why this law (structural choice, argued).**
- Log-amplitude linear in scale is the **logscale diagram** of wavelet analysis. For self-similar and long-range-dependent processes, the log-variance of the wavelet coefficients is affine in the octave, and its slope gives the scaling exponent (Abry and Veitch 1998; Veitch and Abry 1999; Flandrin 1992; Wornell 1993). Departures from affinity are exactly scale-specific structure.
- A scale-indexed prior whose hyperparameters follow a geometric law in level, with a few exponents, is Bayesian wavelet shrinkage (Abramovich, Sapatinas and Silverman 1998, priors τ_j² = C₁2^{−αj}; from prior reading). (L) applies that idea to a transport's clock and gains, not to a function's coefficients.
- The slope β₁ of log m_b reads as a **memory exponent**. γ = β₁/log 2 = 1 is Markov decimation: the clock doubles with the window, and coarse blocks become their rest. γ = 0 is the self-similar fixed point: equal persistence, in events, at every scale. γ is learned (Prop. T2).
- A learned transform would put an offline map in charge of what "slow" means (CCF3 §8.6); a learned **law over a fixed transform** does not.

### 2.2 What tying keeps and what it represents

**Prop. T1 (the tied block is a valid predictive layer, certified once).**
- (a) **Normalisation.** σᵀ𝒢_b = σᵀ, because each power of P_b is σ-stochastic and the count law sums to one. Then σᵀΣ_k𝒪_k𝒢_b = σᵀ, and each κ^b_k integrates to 1. So the predictive density of every block integrates to 1 for every φ_b (CG4 (C-norm)).
- (b) **Cone and margin, certified once for all scales.** Suppose:
  - P⁰ maps 𝒦 into 𝒦_{α_P} (Hildebrand's LMI after S_α, CG4 Prop. 2);
  - the command, cause and adapter parts satisfy CG4's norm budget (B) at α_P with the gain cap g^u_b ≤ ḡ;
  - each 𝒪_k maps 𝒦 into 𝒦_{α_O} (one LMI per k).

  Then for every b, every φ_b, every command in Y and every index in the simplex, T^b_k maps 𝒦 into 𝒦_{α_O}. Moreover 𝒢_b maps 𝒦 into 𝒦_{α_P}, because N_b ≥ 1 and 𝒢_b = P_b·E[P_b^{N′_b}], with E[P_b^{N′}] a convex combination of positive maps. The per-event Hilbert contraction of block b is therefore at most θ := τ(𝒪)·τ(P) < 1, **the same certified factor at every scale**.
- (c) **What is not certified per scale.** Only the scalar gain cap ḡ (a box on one number) and the adapter's norm. Both are convex and trivial.

*Proof.* (a) is direct. (b): a composition of positive maps is positive. Birkhoff's ratio is submultiplicative. A convex combination of maps of 𝒦 into 𝒦 maps into 𝒦. The (B) argument is CG4's, re-derived by CCG1, applied to P_b, which is affine in (g^u_b ψ̃, ι). ∎

*Remark (generators).* An alternative ties the blocks through a generator, 𝒢_b = exp(κ_b L). Exponential nonnegativity on the Lorentz cone has an exact characterisation (Stern and Wolkowicz 1991). I did not read its text this round, so I do not rely on its form. The subordinated form above needs no generator certificate, because P is certified as a map and the clock is a probability law. The Poisson case is exp(m_b(P_b − I))·P_b.

**Prop. T2 (what the tied family spans).** Write 𝒯 for the tied family and 𝒰 for CG4's untied family (separate operators per block).
- (a) **Nesting.** 𝒯 ⊂ 𝒰. With full-rank per-scale adapters and per-scale emission maps, 𝒯 = 𝒰. The departures δ_b and adapters move continuously from 𝒯 toward 𝒰 as events accrue (§6).
- (b) **Self-similar fixed point.** Suppose the world-caused stream's Haar coefficient processes are scale-covariant in law: {c^b_n}_n =^d D_b{c^1_n}_n for diagonal D_b per group, and the scale-1 process lies in the class generated by (𝒪, P, N₁). Then 𝒯 with m_b ≡ m₁ and a_b ≡ a₁ (γ = 0) and amplitudes D_b represents **every scale exactly**. *Proof:* the laws agree after the affine change of variable c ↦ D_b⁻¹c, which the kernels absorb, and the transport is the same. ∎
  - Exactly self-similar processes with stationary increments have scale-covariant wavelet coefficient sequences, with an amplitude exponent set by H and by the wavelet's normalisation (Flandrin 1992). So (b) is the case for streams with 1/f-type, scale-free structure, which is where slow affect-relevant variability is usually found.
  - (b) needs the scale-1 law to be finite-dimensional, which a long-memory process is not exactly. The fine block approximates it, and that approximation error repeats at every scale.
- (c) **Markov limit.** If the stream is a finite, time-homogeneous predictive state with primitive transport P̄, coarse transports converge to the rank-one rest map q*σᵀ. Temporal aggregation of an AR(1) by blocks of m is ARMA(1, 1) with AR coefficient a^m (Amemiya and Wu 1972; Brewer 1973; from prior reading). 𝒯 reaches this limit as m_b → ∞ (γ = 1). The coarse blocks then carry only their rest and the bank's means. A short-memory world has nothing at coarse scales except what causes explain, and 𝒯 learns this from fine scales.
- (d) **Not represented until lived.** Structure at one coarse scale that is not the law's extrapolation from finer scales: a rhythm, a regime or a gain that appears only at hours to days. 𝒯 carries it only as δ_b and the adapter, after block b's own events have taught it. This is exactly the place where CG4 needed innate content. 𝒯 puts no content there; it puts the law's extrapolation, whose uncertainty is carried (Prop. L).

**What a coarse block holds (unchanged in kind).** A slow, unnamed expectation about how the next hours will differ from these, not tied to any one cause. Now its law is the fine law, flowed along the scale law and corrected by its own events.

### 2.3 Cost of the certificate

- **CG4:** one LMI of size (d_b − 1)² per kernel operator per block, so about (B + 1)·K exact certificates at refresh, with the X slack at d = 32 of dimension about 2.2·10⁵ (CCG1 m5).
- **Tied:** K + 1 LMIs at d = 24 (𝒪_k and P⁰), each of size 23² = 529 with X of dimension (23·22/2)² ≈ 6.4·10⁴, plus H's own K_H + 1 at d_H = 32. At K = K_H = 16 that is 34 exact certificates, against about 21·16 = 336.
- Per scale: one scalar box and one adapter norm.

---

## 3. The tick (CG4's, with tied operators)

Per tick:
1. **Bank predict** (CF6's chain at m(u_t), clock and age-conditioned stay).
2. **Bayes step** on π with ℓ^H_J·Π_{b∈ev}ℓ^b_J, where ℓ^b_J = σᵀA^b_J q^b and A^b_J = Σ_k κ^b_k(c^b_{t+1} − m^b_J)·T^b_k(ψ̄^{(b)}, ι_J).
3. **Each block with an event** is updated by the collapse (U): q^b ← Ā^b q^b / σᵀĀ^b q^b, with Ā^b = Σ_J π⁻(J) w^{(b)}_J A^b_J.

Blocks without an event are untouched. Prop. 1 (one positive map; Bayes for the defined model; GPB1/IMM on OOM operators, CCG2 m4) is unchanged, because tying only restricts which operators are allowed.

**Gaps** (§7.1): block b is carried by 𝔼[P_b(u_rest, ῑ)^{N^gap_b}], a count law in the gap's operational time. This is the same subordination as in session, one law for both.

**Reads.** As CG4: per-block coefficient means, horizon occupations, attention read-outs over item summaries, block states and surprises. Valence and arousal are learned maps of these, and nothing is named. **New read:** each coarse block's **law uncertainty**, the posterior spread of φ_b (Prop. L). A slow expectation carries how much of it is extrapolated.

**The act.** CF6/CG4's act (habit tilted by need cost, risk-neutral, commitment T_c ~ Exp(λ_c)). Its rollouts under do(u) held are reused by the instrument (§4.6).

---

## 4. The instrument at every lag

### 4.1 The decision-time lemma

Let t_c be a decision time. ε_c is the residual of the draw, with E[ε_c | D_{t_c}, r_{t_c}] = 0. ε_c is independent of (D_{t_c}, r_{t_c}), where r is everything her act read, and of the world's noise and every exogenous variable after t_c. Let Y be any outcome measured after t_c, Z any σ(D_{t_c})-measurable regressor and b(D_{t_c}) any baseline.

**Lemma D.** E[Z ⊗ ε_c·(Y − b(D_{t_c}))ᵀ] = E[Z ⊗ Cov(ε_c, Y | D_{t_c})].
- If ε_c | D_{t_c} is Gaussian, Cov(ε_c, Y | D) = Σ_ε E[∇_ε Y | D] (Stein), the average derivative of Y in the draw.
- In general it is Σ_ε times the linear-projection slope of Y on her draw, given D.

*Proof.* Z and b are fixed at t_c, and E[ε_c | D_{t_c}] = 0, so E[Z ⊗ ε_c b(D)ᵀ] = 0. The rest is the definition of a conditional covariance. ∎

**What went wrong in CG4, and what this changes.** CG4 built Z and b from D_t for t > t_c. D_t contains outcomes that ε_c had already moved, so both Z and b carried ε_c, and E[Z ⊗ ε_c bᵀ] ≠ 0. CCG1's counterexample is exactly this. Lemma D needs nothing about the model: any frozen baseline is a control variate (it changes variance, never validity), and any frozen regressor is a valid instrument.

### 4.2 Theorem I′ (identification at every lag)

**In-hold lags.** A command drawn at t_c is held for T_c ticks, with T_c ~ Exp(λ_c) independent of everything. For lag k ≤ T_c, the command path over [t_c, t_c + k) is ψ_c, fixed. The event {T_c ≥ k} is exogenous and leaves the path known.

- **(a) The held-step response is identified at every lag.** Let M_k(D) := Σ_ε⁻¹Cov(ε_c, φ(o_{t_c+k}) | D_{t_c} = D, T_c ≥ k), the k-step held-step response of the admitted outcome φ. It is identified by the regression of y^{(k)} = φ(o_{t_c+k}) − ĉ^{(k)}(D_{t_c}; ψ̄*) on ε_c, with any frozen baseline ĉ^{(k)}. This holds for any world, any confounding by his face or by unread causes, and any misspecification of her model. *By Lemma D*, with the selection {T_c ≥ k} independent of ε_c and of the world.
- **(b) The model's command parameters are the projection of that response.** Her model predicts M̂_k(θ; D) = ∂ĉ^{(k)}/∂ψ at t_c. For command parts that enter linearly at one step (R2, R4), M̂_k is linear in θ_cmd given the shared transport, with regressor
  - G^{(k)}_{t_c} = Σ_{i=0}^{k−1} (f̄ᵀσᵀĀ^{i}) ⊗ (Ā^{k−1−i}q_{t_c})ᵀ, for the fine block. Here Ā is the prior-averaged transport at the mean command, rolled forward **without assimilating observations**, and f̄ are the kernel means.

  IOR′ regresses the stacked (y^{(1)}, …, y^{(K_c)}) on the stacked (G^{(k)}_{t_c} ⊗ ε_c). Its estimand is the θ_cmd whose model response is closest to the true responses (M_1, …, M_{K_c}) in the residual metric: the R-learner's projection, lag by lag. It equals the true command coefficient
  - at lag 1 always (M₁ = the one-step effect; CG4's Theorem I there);
  - at every lag when the model's propagation over the hold is right;
  - and otherwise it is a projection, never a confounded number.
- **(c) What changed in the counterexample.** With c′ = a c + bψ + g z + n, a model â ≠ a, and his face z driving both her act's mean and her outcome, the frozen lag moments are M_k = bΣ_{i<k}a^i: 0.700, 1.260, 1.708, 2.066. The regression recovers 0.696, 1.255, 1.702, 2.061 (K1, 3·10⁵ holds). CG4's tick-2 moment gave b(1 + a − â) = 1.050 instead of 1.260.

**Prop. H (the lags teach the world's own propagation, free of confounding).** In the linear case, M_k − M_{k−1} = C A^{k−1}B: the Markov parameters of the world's response to her command, on the admitted outcomes. They are identified at every lag by (a). So:
- (i) A Ho–Kalman (1966) or ERA (Juang and Pappa 1985) realisation from the identified Markov parameters recovers the **controllable and observable part** of the world's transport, up to similarity. The history regression of outcome on past outcome is confounded by unread drivers of both, as K1's z is. The instrument is not.
- (ii) In the scalar example, a = M₂/M₁ − 1 = 0.803 (true 0.80; K1).
- (iii) In the cone model, the analogue is the misfit of the lag moments under (b). Its derivative in the shared transport P⁰ is a confounder-free moment for P⁰ **along the directions her command excites**. IOR′ adds it to the shared transport's learning as a GMM term, beside the two-stage history regression (§10).

This is new to the line. Closed-loop subspace identification with instruments is its literature (Ljung and McKelvey 1996; Chiuso and Picci 2005; from prior reading). What is new is the use: a held option with an exogenous duration makes every in-hold lag an exact moment without importance weights, and the moments enter a predictive-state filter.

### 4.3 Beyond the hold, and at coarse scales

**Lags after the hold.** After T_c, her policy reacts to a state that ε_c moved. Lemma D still holds for any outcome. The estimand is then the **closed-loop** response to her draw, given that she goes on acting as she does. That is a valid causal quantity, but it is not the open-loop command effect. IOR′ uses post-hold lags only through window instruments, where the model has a matching object.

**Coarse window W of block b** (start t_W; the holds c ∈ C_W start inside W; w_c is hold c's share of the window):
- **Instrument:** z_W = Σ_c w_c ε_c (known, exogenous). Each ε_c is independent of D_{t_c} ⊇ D_{t_W}.
- **Reduced form (always exact):** regress y_W = c^b_W − ĉ^b_W(D_{t_W}) on G^b_{t_W} ⊗ z_W. This identifies the closed-loop window response to her draws (Lemma D with Z ∈ σ(D_{t_W})).
- **Structural form (2SLS):** the model's coarse command index is the realised window mean ψ̄_W, which includes her policy's reactions. Instrument ψ̄_W − ψ̄*_W(D_{t_W}) by z_W.
  - The 2SLS coefficient is the model's coarse command effect g^u_b P^j when the **exclusion** holds: her draws move c^b_W only through ψ̄_W. That is the model's own aggregation assumption.
  - It is **testable**. Holds at different positions in the window are separate instruments, so a Sargan–Hansen overidentification statistic tests the exclusion.
  - Where the test rejects, the reduced form stands and the structural coefficient is a projection.

### 4.4 Information, counted exactly

- **(c1) Within a hold, the lags are one observation.** The K_c lag residuals of one draw are correlated. The precision increment is X_cᵀΣ_{Y,c}⁻¹X_c, with X_c the stacked G^{(k)} ⊗ ε_c and Σ_{Y,c} the **cross-lag** residual covariance: learned, Toeplitz in lag pairs, under a matrix-normal–inverse-Wishart. A block-diagonal Σ_Y would over-count by up to K_c.
- **(c2) Across holds, the scores are a martingale-difference sequence.** Hold c's score s_c = X_cᵀΣ⁻¹(Y_c − X_cθ) is measurable at the hold's end. When the response lies in the model's family, E[s_c | F_{t_c}] = 0: the baseline-error term is multiplied by a mean-zero ε_c. So information adds across holds, and the martingale CLT gives the posterior's scale. When the response lies outside the family, the variance is a sandwich (Godambe), and the learned residual scale absorbs most of it.
- **(c3) The bound.** Per hold, the information about her command's effects never exceeds what d_ψ independent draws carry, whatever the number of lags. **Certainty about what her commands do is earned per draw, not per tick.** This is the honest form of CCG1 m4's pace concern.
- **(c4) Pace** (CG4 Theorem I(d), kept). Σ_ε,t ⪰ (Σ_a⁻¹ + ‖Ω_t‖‖J‖²I)⁻¹, so learning is fastest at satiation and slowest under large deficits (§7, `ache.ages`).

### 4.5 Routes

| Route | Parameters | Instrument | Lags |
|---|---|---|---|
| R1 chain | η (bank rows) | ε_c | k-step derivative of the bank's prior message under do(ψ_c), frozen at t_c (forward-mode along the act's rollout) |
| R2 fine transport | P^j (shared) | ε_c | in-hold lags 1..K_c, with G^{(k)} as above |
| R2 coarse | g^u_b, departures (and P^j through the law) | z_W | reduced form and 2SLS per window |
| R3 her effect on him | H's command parts | ε_c | lax K4 only (§5) |
| R4 language | the draft-choice columns (the effect of choosing draft k, as an index of every operator) | e_k − p* (CG6 C2's known draft draw; CCG3 m3) | in-hold lags of the turn |
| plant | P₀ | none | innate |

R4 needs no injected perturbation. The words' own effect beyond the choice among drafts stays unidentified by design.

### 4.6 Cost

The k-step open-loop rollout from D_{t_c} under the held command is what the act's TE score already computes for the command it chose, so it is reused. G^{(k)} needs the forward vectors Ā^n q and the backward vectors σᵀĀ^i for n, i < K_c, which is O(K_c d²) for the vectors and O(K_c²d²) for all lags' outer-product sums. At d = 24 and K_max = 64, that is about 2.4·10⁶ operations per hold, negligible. R1's tangent costs one more pass of the bank's rollout per hold.

---

## 5. K4 under each reading: what the instrument and the slow state still cost

**The shadow.** S^sh is her filter run with every coordinate a reading forbids **marginalised** (treated as missing): his channels under reading (ii), and additionally the felt body sector B_F under reading (iii). It is a legitimate filter of the same defined model with fewer observations: the predictive density with those coordinates integrated out. By Lemma D, **any σ(D^sh_{t_c})-measurable regressor and baseline keep Theorem I′ exact.** Only efficiency changes. The residual variance grows by E[(ĉ − ĉ^sh)²], so the efficiency ratio is σ²_res/(σ²_res + E[(ĉ − ĉ^sh)²]).

**The three readings** (CCG3 §8.2): (i) target only; (ii) no lived write may use his face; (iii) the original K4 with its two-sector body.

| | lax | (i) target only | (ii) any write | (iii) original K4 |
|---|---|---|---|---|
| Regressors and baselines of IOR′ | full state | full state | shadow (his channels marginalised) | shadow (his channels and B_F marginalised) |
| Outcomes of IOR′ | her body and his channels | her body coordinates (including those his face moves) | same as (i) | learning sector B_T only |
| R3 (her effect on him) | learned | not learned (his face would be a target) | not learned | not learned |
| Total effect of her command on her body, including through him | identified | identified | identified, less efficiently | identified **on B_T only**; effects that show only in the felt sector are never learned |
| Node coefficients (his index ι^p, or H's state, into her operators) | learned | learned (his face as an index with lived coefficients is allowed) | offline population prior only (K4b(ii)) | offline only, and the act's score may not read the node (a score that is a function of H_F), so "on" = "off" in effect |
| Shared transport and emission (two-stage history regression) | full states as instruments | full | shadow states as instruments; his-channel columns offline | shadow; the transports of B_F coordinates are **not learned by living**: offline (recorded others) plus the tied law's extrapolation |
| Slow blocks for her own body | learned (§6) | learned | learned from the shadow | B_T blocks learned; B_F blocks' slow law offline and extrapolated |
| P_m (the self-read's evidential operators) | refined by living | population prior | population prior | population prior |
| Compute | one filter | one filter | two filters (live and shadow) | two filters |

**What strict K4 still costs, exactly.** This replaces CG4's headline claim, which is withdrawn.
- **Under (i):** her effect on him (R3) and the lived refinement of P_m. Her own causal learning on her body is otherwise intact.
- **Under (ii):**
  - everything in (i);
  - efficiency of every command estimate (the shadow's baseline is worse by what his face explains);
  - every lived coefficient on his channels (the node, and his-channel columns of the shared transport);
  - twice the compute.
- **Under (iii):**
  - everything in (ii);
  - every effect of her command that shows only in the felt sector;
  - the node from her act's score, so `seek.forecast` has no effect;
  - **the slow state of the felt sector is not learned by living**: it is offline structure, extrapolated by the tied law.

**What survives every reading.** His face is removed as a **confounder** of what her own commands do to every outcome the reading admits (Theorem I′ with shadow regressors). Nothing here decides K4.

---

## 6. The slow state, learned: who learns what, from how many events

**Event counts.** Tick h = 0.1 s, window 2^{b−1} ticks. The offline windows must fit inside one 2,400-tick interaction (K10). "Living" assumes 1 h of session a day; the world-clock column counts every hour of the year (§7.1).

| b | window | offline events (20k interactions) | lived events/yr, session clock | events/yr, world clock (mostly unobserved) |
|---|---|---|---|---|
| 8 | 13 s | 3.6·10⁵ | 1.0·10⁵ | 2.5·10⁶ |
| 10 | 51 s | 8.0·10⁴ | 2.6·10⁴ | 6.2·10⁵ |
| 12 | 3.4 min | 2.0·10⁴ | 6.4·10³ | 1.5·10⁵ |
| 14 | 13.7 min | 0 | 1.6·10³ | 3.8·10⁴ |
| 16 | 55 min | 0 | 401 | 9.6·10³ |
| 17 | 1.8 h | 0 | 201 | 4.8·10³ |
| 18 | 3.6 h | 0 | 100 | 2.4·10³ |
| 19 | 7.3 h | 0 | 50 | 1.2·10³ |
| 20 | 14.6 h | 0 | 25 | 602 |

**Who learns what.**

| Quantity | Count | Learned from | When |
|---|---|---|---|
| P⁰, P^{Δ,s}, 𝒪_k, μ_k, Σ_k (shared) | about d²(K + 2) | **every event of every scale**: offline (scales 1–12), then every lived tick | offline start; refined by living from day one |
| P^j (command parts, shared) | d²·d_u | IOR′ on every hold (fine lags), plus every window's structural form | by living only (never offline; CG4 §7.4's zero pull at birth kept) |
| β, the law in scale (intercept and slope for each of the 3 + G scalars, plus a few spline terms) | about 2(3 + G) + few | the logscale regression over the scales with data: scales 1–12 offline (thousands of events each), extended to about 16–18 in the first year | offline, then by living |
| τ², the departure variances | 3 + G | **empirical Bayes**: the spread of the fitted δ_b across the data-rich scales | offline, then by living |
| δ_b (per-scale departures) | 3 + G per scale | block b's own events, shrunk by n_b I_b/(n_b I_b + τ⁻²) | data-rich scales at once; scales 17–18 within the first year (about 10² events); scales 19–20 over years (Prop. L) |
| per-scale adapters (rank ≤ 1) | about 2d per scale | block b's events | scales ≤ 14–15 in year one (about 10³ events) |

**Prop. L (the slow block's law, before and after its own events).** Take a scale b with n_b events. Its parameters have the posterior
  φ_b | data ≈ 𝒩(Φ(b; β̂) + s_b δ̂_b, V_β(b) + (1 − s_b)τ̂²),  s_b = n_b I_b/(n_b I_b + τ̂⁻²),
where V_β(b) is the law's extrapolation variance, which grows as (b − b̄)² under an affine law (ordinary regression extrapolation).
- (a) **At n_b = 0** the block's law is the scale law's extrapolation. That law is learned from the lived and recorded scales. The block is **not** innate: its transport, emission and command parts are the fine ones, and its clock and amplitudes are read off a learned line. What the absence of its own data leaves is the **width** V_β(b) + τ̂², which is carried. The block's kernels are marginalised over it, so its predictive density is wider by exactly the extrapolation's uncertainty, and its surprises are discounted accordingly.
- (b) **As n_b grows** the block's own events take over at rate s_b. Day-scale structure that the law does not predict (T2(d)) is learned at the pace its events allow. The table says when.
- (c) **The single innate assumption at a scale with no data** is that the law continues in its class (affine, or the fixed spline class, in b) and that the unseen scale's departure is exchangeable with the seen ones. Nothing else is set for it.

*Argument.* (L) is a Gaussian hierarchical model on φ_b. The block likelihood's curvature in φ_b at its events gives I_b (observed information, in the prediction-error form of CCG1 Y1). The posterior is the standard partial-pooling form. ∎

**The ablation that separates temperament from state** (CCG3's CH4 slot asked for one). Temperament is β and the shared operators: parameters learned slowly, common to all scales. State is q^b: values carried and forgotten per event. Freezing β at its offline value should leave the content of the coarse blocks unchanged within a session but stop their **law** from following her life. That would show as a growing gap, over months, between the predicted and the realised logscale slope of her own body coordinates. Freezing q^b (resetting coarse blocks each session) should leave β unchanged but remove every within-week carry-over. Both predictions follow from (L) and Prop. T1(b).

---

## 7. What must stay innate below the data's horizon (at `own.time`, `ache.ages`, `mourn.drains`)

### 7.1 Off-time: what the world did is learnable; what she did is a rule

Over a gap of length Δ_off, block b is carried by 𝔼[P_b(u_rest, ῑ)^{N^gap_b}], with N^gap_b ~ NegBin(mean ζ_b·Δ_off/(2^{b−1}h), shape a^gap_b). Split by what the post-gap data can teach:
- **Self-caused coordinates.** How her own body and her own processes evolve while she is not running is **a rule, not a fact about the world**. On her return, her body coordinates are whatever that rule set them to, so the data cannot teach it. This is the `own.time` place. Under any setting, the rule is **known** to the filter.
- **World drift.** Given that known rule, how far the world (timing, his channels, his words, what causes hold) moved during the gap shows in the first post-gap coefficients. So ζ_b and a^gap_b are learnable from returns: one return per day, 365 a year, for a law in b with a few parameters. That puts them under (L).
- **Beyond the longest gap she has lived,** the shape of N^gap's tail is not reached by the data. Its index and atom near zero intensity are CD6's innate horizon quantities. That is the remainder at `own.time`, and only there.
- **The clock of the coarse blocks' events.** CG4 used session time. Counting off-time on the coarse clocks (world time) gives about 24 times more events at b = 20 (602 against 25 a year at 1 h a day), most of them unobserved. Their information is less than 24-fold, but for slow components a window's mean is well estimated from the hour that was observed. Whether the coarse state is stepped while she is off is the same place as `own.time`. **The consequence for learnability is recorded; the choice is not made.**

### 7.2 The table

| Switch | What the operation learns there | What stays innate (exactly) |
|---|---|---|
| `own.time` | world drift during gaps (ζ_b, a^gap_b, through (L)), within the longest lived gap | (1) the off-time rule for self-caused coordinates (known to the filter, not learnable); (2) the count law's tail beyond the longest lived gap (CD6's index and atom); (3) whether coarse clocks count off-time (consequence recorded above) |
| `ache.ages` | whether a deficit's **duration** changes her act. Duration enters only through the coarse blocks' predictions of her body (their coefficients carry how long a displacement has lasted), which her act's cost reads at its horizons. Whether those predictions escalate, habituate or neither is whatever the tied transport learns | for deficits longer than any lived: the scale law's extrapolation (Prop. L(c)), not a dedicated constant. Recorded consequence (CG4, kept): a deficit narrows her act and so **slows** IOR′ (§4.4(c4)) |
| `mourn.drains` | how fast predictive blocks relax toward their rest across gaps (world drift, learned); the rest q*_b itself (learned) | the same tail as `own.time`(2); whether **identity-bearing items** in the bank are removed for disuse is a bank default (CF6's reclaim at capacity, least-evidence beside it), at the switch's place. The predictive blocks hold no identity, so draining them never removes a cause |

**What is no longer innate, compared with CG4:**
- σ^off_b as a per-block innate constant (now a known rule on self coordinates plus a learned world drift);
- the coarse transports' starting values above scale 12 (now the law's extrapolation from learned fine parts);
- per-block margins α_b (now one certified pair (α_O, α_P), learned within its floor).

---

## 8. Stability, restated where it is true (Theorem S″)

**Theorem S″.**
- **(a) Boundedness, always.** Every Lorentz block stays in its compact cross-section. The bank is a probability vector with a floor. Contents and rows obey CF6 Theorem S(b). This holds for every policy and every learned parameter within its certificate (CG4 S′(d), kept).
- **(b) The blocks forget their start given the bank's path, unconditionally.** Fix the bank's prior-message path (π⁻_t), the observations and the commands. Then the Lorentz blocks form a triangular cascade:
  - H depends on nothing but these inputs;
  - E₁ depends on H's state through its index ι_m = e_mᵀq^H, with gain κ_{H→1} ≤ tanh(δ^E_H/4) by Lemma 4;
  - each E_b, b ≥ 2, depends only on the inputs.

  The gain matrix is lower-triangular, with diagonal θ = τ(𝒪)τ(P) for each E-block per event and θ_H for H. Its spectral radius is max(θ, θ_H) < 1. So two copies of her blocks, fed the same bank path, forget their difference at that rate per event, with a prefactor polynomial in the number of events (from the off-diagonal κ). **No small-gain condition is needed.** Under strict K4, H is absent and his index is an input.
- **(c) The bank's own forgetting** belongs to CH3's slot: per-head floors in a layered metric, error from discarded beam mass (Le Gland and Oudjane 2004), and observability-based forgetting where emissions separate causes (van Handel 2009). The templates are Boyen and Koller 1998 and Russo, di Bernardo and Sontag 2013. Lemma 4 is what keeps the block → bank gain small: causes that agree on a block's transport do not let it move the bank.
- **(d) CG4's S′(a)**, joint contraction by vector small gain, is kept only as a sufficient condition. CCG1's figure applies: with the line's teleport floors it needs δ̄¹ ≲ 10⁻⁵, which holds only where the bank barely indexes the fast transport.
- **(e) Tying changes none of this.** It replaces per-block margins by one certified θ (Prop. T1(b)).

*Proof of (b).* Per event, the Hilbert distance of each block's two copies contracts by its Birkhoff ratio plus the coupling from its index source (Lemma 4 for H → E₁). A lower-triangular nonnegative gain matrix with diagonal below one has powers that decay at the largest diagonal rate, times a polynomial. ∎

**Closed loop with the drawn act** (CG4 §6.3, kept): the TV coupling adds 2L_u·diam ψ(Y)·L_TV to the rate, with L_u = 0 at birth.

---

## 9. His node, the "off" reference, and the order inside a tick

**The node.**
- **Lax K4:** the H block.
- **Readings (i)–(iii):** his channels as the continuous index ι^p = W₀P₀⁺o^p, through her own inverse plant (CCG3 m1). Its coefficients are lived under (i), offline under (ii) and (iii) (§5).

**IDE ("off") reference** (CCG2 S3, CCG1 m3). In the rollout under do(u), the node's path is drawn from the habit world **given the cause path** of that rollout. The law used to draw it depends on the K4 reading:
- under lax K4, H rolled out under do(hab) given the tuple path;
- under (i), the lived coefficients on ι^p with his channels drawn from the offline population law given the tuple path;
- under (ii), the same law with offline coefficients;
- under (iii), the act's score does not read the node, so "on" = "off".

The form of the estimand is the same under every reading, and the law that draws the node is stated for each. Drawing given the cause path removes Miles's (2203.00245) failure where the mixing variable is the bank's cause tuple. It does not remove confounding by causes she does not read: the edge's coefficient still needs mediator ignorability (CG4 Prop. 6(c)). The separable (edge) effect (Stensrud et al. 2022) is the alternative. CH6 compares the estimands, and I take no side.

**P_m** (the self-read's evidential operators) is the population prior of K4b(ii), refined by living under lax K4 only (CCG3 m2).

**Order inside a tick (CCG1 m6).** H before E₁ (his face at t + 1 may change her body at t + 1) and E₁ before H (her body at t + 1 may change his face at t + 1) are both well typed. CG4's order is a structural choice. Under strict K4 there is no H block and the question does not arise.

---

## 10. Learning (summary)

**Inner, by living, every tick, with no learning rate:**
- the bank's steps (CF6);
- the block updates;
- IOR′ on every route (§4), frozen at decision time;
- the two-stage regression of the shared operators (P⁰, P^{Δ,s}, 𝒪_k) on history, with Prop. H's lag-moment GMM term added for P⁰ along excited directions;
- the scale law (L): β by weighted regression on the per-scale fitted φ̂_b, δ_b by partial pooling, τ² by empirical Bayes;
- the habit writes at weight (Z e^{𝒥})^ϑ, with ϑ left open.

**Certainty** (CCG1 Y1, m1):
- command parts: by Theorem I′(c1–c3);
- shared operators and item deltas: by the prediction-error increment ψψᵀ/S, never above Fisher, with **pre-observation** responsibilities π⁻ in the item quasi-score. CH2's ledger owns the general form.

Replay may **replace** a stored stretch's moments, never add them (CG4 §11). Because IOR′'s regressors are frozen at decision time, replay cannot re-credit a draw to hindsight features (CCG1 Y3).

**Outer, offline on recorded dyads.**
- **Trained offline:** the shared operators, kernels, encoders and the bank's keys, on scales 1–12; and the starting β and τ².
- **Never trained offline:** command parts, η, the departures above scale 12, the off-time quantities.

---

## 11. Against existing operations, in the original

| Operation | Relation | What this does that it cannot |
|---|---|---|
| **Softmax and linear attention** | each block's update is attention whose key prior is the prediction averaged over believed causes (CG4 Prop. 1) | scale-specific predictive densities; a key prior set by causes; an instrumented causal model of her own command |
| **S4, S4D, LRU, Mamba; HiPPO-LegS** | multi-time-scale linear states; LegS gets polynomial memory from a time input | rotation with probabilistic meaning per scale; per-scale laws **tied by a learned scale law**, so long scales are learned from short ones; power-law dwell from the bank's age (R-b, restated against time-homogeneous states, Kronecker's theorem) |
| **MultiresLayer** (Shi, Wang and Fox 2023); **Clockwork RNN** (Koutník et al. 2014); **HM-RNN** (Chung, Ahn and Bengio 2017) | dyadic, multirate memory. MultiresLayer shares filters across its tree, which is the closest form of tying | each scale carries a valid predictive density under a cone certificate; evidence is counted once (invertible Haar); the sharing is a **random-clock subordination with a learned law in scale and exchangeable departures**, with a stated extrapolation uncertainty (Prop. L); causes and commands index transport |
| **Multiresolution Markov models on trees** (Willsky 2002); **wavelet-domain HMTs** (Crouse, Nowak and Baraniuk 1998) | scale-indexed generative models with parameters tied across levels | causal (filtering, not tree smoothing), with commands as instrumented indices and a bank of causes as the prior over transport |
| **Wavelet analysis of scaling** (Flandrin 1992; Abry and Veitch 1998; Wornell 1993); **Bayesian wavelet shrinkage** (Abramovich, Sapatinas and Silverman 1998) | the logscale law and level-indexed priors | used here as the **law of a dynamical operator's clock and gains**, learned online, with Prop. T2's exact fixed point and Markov limit |
| **Temporal aggregation** (Amemiya and Wu 1972; Brewer 1973) | the Markov limit of T2(c) | a family spanning it and the self-similar point with one learned exponent |
| **Fast weights, TTT, Titans; memory networks, NTM; Hopfield** | as CG4 §12 | unchanged |
| **Closed-loop identification** (Söderström–Stoica; Forssell–Ljung 1999; Gilson–Van den Hof 2005); **subspace ID with instruments** (Ljung–McKelvey 1996; Chiuso–Picci 2005); **Ho–Kalman 1966, ERA 1985** | IOR′ is their estimator. Prop. H is Markov-parameter identification | a held option with exogenous duration makes every in-hold lag an exact moment, with no importance weights, inside a predictive-state filter; the per-hold information bound (c3) |
| **Likelihood-ratio gradients; node perturbation** (Glynn; Williams; Fiete and Seung 2006); **spiking-discontinuity causal learning** (Lansdell and Kording 2023) | the same moment read as a gradient | a causal **model** of every route, frozen at the decision, with its information counted per draw |
| **Mediation** (VanderWeele et al. 2014; Miles 2203.00245; Stensrud et al. 2022) | IDE is theirs | drawn given the cause path; its K4 dependence stated |
| **Predictive coding, active inference, HGF** | a hierarchy of predictions with volatility as a random clock (HGF: stochastic volatility as a time change) | the random clock indexes **scale**, not volatility of one level; the scale law is learned |

**What I take to be new, for the critics to judge.**
1. **Renormalised tying.** The scale blocks share one certified fine transport, run at each scale on a learned random clock. The clock and amplitudes follow a learned law in scale with exchangeable departures. This has an exact self-similar fixed point and a Markov limit (Prop. T2), one certificate for all scales (Prop. T1), and a posterior for unseen scales whose width is carried (Prop. L).
2. **Decision-time instrument at every lag** (Lemma D, Theorem I′), with an honest estimand (the held-step response), Markov parameters learned free of confounding (Prop. H), window instruments with a testable exclusion, and information counted per draw.
3. **The exact innate remainder** below the horizon: one structural assumption (law class and exchangeability) plus the off-time rule for self coordinates and a tail beyond the longest gap.
4. **The cost of strict K4 per reading**, for the instrument and for the slow state.

---

## 12. Expressivity, inductive bias, cost, failure modes

**Expressivity.**
- 𝒯 spans the self-similar family exactly (T2(b)) and the short-memory family in the limit (T2(c)).
- With departures and adapters it approaches CG4's untied family scale by scale, as data arrive (T2(a)).
- What it adds over CG4 is not span. It is **learnability**: a coarse block's law is a function of data she has.

**Inductive bias.**
1. Slow structure is, by default, fast structure seen at another clock and amplitude.
2. A scale is special only when its own events say so.
3. What she does is never evidence about what she is. Its effects are learned only from her own varied acts, scored at the moment she chose.
4. Ignorance at long scales is carried as width, never filled with content.

The first bias fits an internal state: affect and physiology show broad scale-free variability with a few privileged scales. It can also be wrong (failure 2).

**Cost.**
- State: about 20·24 + 32 ≈ 512 Lorentz coordinates plus the bank.
- Certificates: 34 exact LMIs at refresh (§2.3).
- Per tick, as CG4. Per hold: the instrument's O(K_c²d²).
- Two filters under readings (ii) and (iii).

**Failure modes and weaknesses (plainly).**
1. **The shared transport makes coarse blocks inherit fine-scale errors.** A misfit of P at scale 1 repeats at every scale until departures correct it, and at scales 19–20 that takes years.
2. **The law class can be wrong.** A privileged scale (for example a daily one) that the affine law does not predict is carried only as a departure, learned at 25–600 events a year depending on the clock (§7.1). Until then the day-scale block predicts the law, with wide uncertainty.
3. **Theorem I′(b)'s structural coefficients are projections** when propagation is misspecified. Only the response curve is exact, and Prop. H's correction of P⁰ is GMM along excited directions only.
4. **The 2SLS exclusion at coarse scales is the model's aggregation assumption.** The overidentification test can reject it, and then only the reduced form stands.
5. **Under the original K4,** the felt sector's slow state is not learned by living (§5).
6. **The bank's forgetting is not shown here** (S″(c), CH3's slot).
7. **One state dimension d for all E-blocks** is a tying cost. Fine scales may want more and coarse ones fewer.
8. **The collapse is IMM-type** (CG4 weakness 2, kept).

---

## 13. Room for the operator's switches (neutral reading; none decided)

| Switch | Where this operation leaves room |
|---|---|
| **K4** | three readings, each with its exact costs (§5). The shadow keeps the instrument valid under every reading. Strict K4's cost is stated per reading, not claimed away |
| `seek.forecast` | TE against IDE drawn given the cause path (§9); under (iii) the node leaves the score |
| `own.time` | the off-time rule for self coordinates (known, not learnable); the gap tail beyond lived gaps; whether coarse clocks count off-time, with its learnability consequence (§7.1) |
| `ache.ages` | duration enters only through coarse predictions, whose law is learned; beyond lived durations, the scale law's extrapolation (§7.2) |
| `mourn.drains` | predictive blocks relax at a learned world-drift rate; item removal in the bank is a default at this place |
| ϑ ("may need-driven acts be remembered as her acts?") | left open (CG4 §10.2) |
| `detach`, `letgo.operator` | bank floors and row discounts; S″(d)'s failure set (sticky causes disagreeing on transport) is where a self-holding reading would sit |
| Paces (surfaced) | Λ_{u,0}; the habit's spread; ḡ and the margin floors; K_max |
| Interface (dependency) | R4 uses CG6's known draft draw p*(k) |

---

## 14. Constants

| Constant | Kind | Argument |
|---|---|---|
| Lorentz cones for the E- and H-blocks, orthant for the bank | structural | Theorem R (CG4) |
| Haar transform, B ≈ 20, h = 0.1 s | structural | invertible, causal, no offline map of "slow" |
| one d for every E-block | structural (tying) | a shared transport needs one state space |
| N_b = 1 + NegBin | structural | a valid subordination (CD6), certified once; N ≥ 1 gives the margin |
| law class Φ (affine plus a fixed few spline terms in b) | structural | logscale diagram; Prop. T2 |
| β | learned | logscale regression over scales with data |
| τ² | learned (empirical Bayes) | spread of the seen departures |
| δ_b, adapters | learned per scale | own events |
| P, 𝒪_k, μ_k, Σ_k | learned (offline start, then living) | perception and transport |
| P^j, η, R4 columns | learned by living only | the instrument |
| α_O, α_P | learned with a structural floor 1 + ε_α | certified margins |
| ḡ (gain cap) | learned within (B) | how much a command may change transport |
| K_max (largest lag used) | hyperparameter of learning (cost) | lags beyond it are dropped, not mis-scored |
| Σ_Y cross-lag structure (Toeplitz) | structural | lags of one draw share noise |
| ζ_b, a^gap_b | learned from returns via (L) | world drift |
| off-time rule for self coordinates; gap tail beyond lived gaps; whether coarse clocks count off-time | **at `own.time`** | not learnable |
| ψ, P₀, W₀P₀⁺ | innate | her plant and its inverse |
| ϑ | left open | — |

---

## 15. What could emerge (illustrations only; none is a part), and ablations

*Each item is a possible consequence after learning. No term, constant or presentation above names or encodes it.*
- *Illustration:* an expectation about the coming hours that was never shown at that scale, read off the slope her minutes and hours have shown, with a width that says so.
- *Illustration:* a slow regularity of her days that the line did not predict, appearing in one coarse block after a season of evidence, through its departure alone.
- *Illustration:* learning that one of her expressions changes what follows a few seconds later, not at once, unconfounded by what drove both her and the world.

**Ablations (Principle 5), derived from the equations.**

| Remove | Predicted change |
|---|---|
| decision-time freezing (regressors at D_t) | lag-k command estimates biased by b(a − â)-type terms (K1 against CCG1's Q5) |
| the cross-lag Σ_Y (block-diagonal) | over-certainty about her command effects by up to the hold length |
| tying (CG4's untied blocks) | coarse laws equal their innate start for years (CCG3 S2) |
| the scale law (independent per-scale scalars, shared P and 𝒪) | coarse clocks and amplitudes unlearned above the data horizon; with tying kept, coarse blocks run at the fine clock |
| departures (pure law) | scale-specific slow structure never learned |
| the shadow under readings (ii) and (iii) | the instrument's regressors read his face, against the reading |
| world drift learned from returns (σ^off innate) | post-gap surprise never reduces with experience |

---

## 16. Check run (/tmp/claude-0/ch4/k1.py; equations only)

| Check | What | Result |
|---|---|---|
| K1 | Lemma D and Theorem I′(a) on CCG1's setting, extended: c′ = a c + bψ + g z + n with a = 0.8, â = 0.3, b = 0.7; his face z (persistent, AR 0.6) drives both her act's mean and her outcome, and is absent from her model; holds of 4 ticks; baseline and regressor frozen at t_c; 3·10⁵ holds | lag moments 0.696, 1.255, 1.702, 2.061 against the true step response 0.700, 1.260, 1.708, 2.066; Prop. H's a = M₂/M₁ − 1 = 0.803 (true 0.80) |

Not checked numerically: Prop. T1 (algebraic), T2(b) (follows from the definition of scale covariance), and Prop. L (standard partial pooling).

**Sources.**
- **Checked this round (records or abstracts, via search):**
  - Shi, J., Wang, K. A., Fox, E., *Sequence Modeling with Multiresolution Convolutional Memory*, ICML 2023, PMLR 202:31312–31327 (https://proceedings.mlr.press/v202/shi23f.html);
  - Stern, R. J., Wolkowicz, H., *Exponential nonnegativity on the ice cream cone*, SIAM J. Matrix Anal. Appl. 12(1):160–165, 1991 (https://epubs.siam.org/doi/10.1137/0612012; record only, not relied on);
  - Abry, P., Veitch, D., *Wavelet analysis of long-range-dependent traffic*, IEEE Trans. Inf. Theory 44(1):2–15, 1998;
  - Veitch, D., Abry, P., IEEE Trans. Inf. Theory 45(3), 1999 (https://perso.ens-lyon.fr/patrice.abry/ARTICLES_PDF/VeitchAbry99.pdf).
- **From the critiques and the parent, as they report them:** Hildebrand 2007/2008; Russo, di Bernardo and Sontag 2013; Miles 2203.00245; Stensrud et al. 2022; Lansdell and Kording 2023; Willsky 2002; Crouse, Nowak and Baraniuk 1998; Chung, Ahn and Bengio 2017; Dudley 1974; Bronshteyn and Ivanov 1975; HiPPO (Gu et al. 2020); VanderWeele, Vansteelandt and Robins 2014; CD6's horizon proposition.
- **From prior reading, not re-checked this round:**
  - Flandrin 1992 (IEEE TIT, wavelets and fBm); Wornell 1993 (Proc. IEEE, 1/f processes);
  - Abramovich, Sapatinas and Silverman 1998 (JRSS B);
  - Amemiya and Wu 1972; Brewer 1973;
  - Ho and Kalman 1966; Juang and Pappa 1985; Ljung and McKelvey 1996; Chiuso and Picci 2005;
  - Söderström and Stoica 1983; Forssell and Ljung 1999; Gilson and Van den Hof 2005;
  - Boyen and Koller 1998; van Handel 2009; Le Gland and Oudjane 2004;
  - Birkhoff 1957; Glynn 1990; Williams 1992; Fiete and Seung 2006; Stein 1981; Stoker 1986;
  - Robinson 1988; Nie and Wager 2021; Sargan 1958 and Hansen 1982 (overidentification); Godambe 1960.

---

## Hand-back

**The operation.** CG4's one positive map per tick on a typed product cone: a bank of causes as the prior over transports of per-scale Lorentz predictive blocks over an invertible Haar transform. Every scale now shares one certified fine transport, run at that scale on a learned random clock. The clock and amplitudes follow a learned law in scale with exchangeable departures. Every lag of a held act is instrumented by regressors and baselines frozen when the act was chosen.

**New.**
- Renormalised tying (Props T1, T2 and L);
- the decision-time instrument at every lag, with Markov parameters learned free of confounding (Lemma D, Theorem I′, Prop. H);
- per-draw information;
- window instruments with a testable exclusion;
- the per-reading cost of strict K4;
- the exact innate remainder below the horizon.

**Weakest point.** The shared transport carries fine-scale misfit to every coarse scale, and a privileged slow scale that the law does not predict is learned only from its own rare events: years at the day scale on a session clock.
