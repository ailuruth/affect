# CM4: The reciprocal tick in closed loop. The other's learning about her is still carried as a slow stalk driven by her own rule under the port swap. Two inputs change: what he sees of her is her own self-view sample, and the features are taken in posterior expectation. The dyad's stability is stated for every speed of either learner, including her fit's dependence on her own policy: the loop closes only through that policy. His adaptation is tested by a comparison null that does not need him to lie in her model. An innate actuator noise floor, the motor counterpart of the sensors' noise floors, keeps every direction of her acts informative, so no self-confirming belief about what she never does can persist

Designer CM4, round CM (deepening), 2026-12-14. Slot (00-brief.md, CM4 row): *the dyad deepened: CL4 with her fit's dependence on her own policy in the stability analysis, stability for any ratio of learning rates (D-stability), the adaptation component under a divergence-comparison null, an exploration floor against lock-in, and his view of her through her own contingency kernel. `seek.forecast` gets its three rows and L27 is placed apart from it. No switch is decided.* Main thread: unity.

**Binding sources read.** Round CM's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §1–3; report.md's summary, Report 88 and the full open-questions list (K4, `seek.forecast`, L27 all undecided). CL4 in full. CL3 §0, §2.2–§3.4 and Prop. C5–C6. CL5 §3.5, §4.3 and Props. S4–S5. CL6 §0, §1, §2, §3.1 and §6 (the host and its 17 exceptions). All three round-CL critiques: CCL1 §1–2, §6 (CL4) and §9–11; CCL2 §1 and §5 (CL4); CCL3 §5 (CL4), §8–§11.

**Read in the original this session (abstract or record unless marked).**
- **Fiez and Ratliff,** *Gradient descent-ascent provably converges to strict local minmax equilibria with a finite timescale separation*, arXiv 2009.14820 (2020; ICLR 2021). Abstract read. It covers zero-sum games, with γ₂ = τγ₁. There is a finite τ* such that a critical point is stable for every τ ∈ (τ*, ∞) iff it is a strict local minmax. A non-minmax critical point is unstable for every τ beyond a finite τ₀. τ* is computable. The paper says nothing on general-sum games, so that case is not attributed to it here.
- **Foerster et al.,** *Learning with opponent-learning awareness* (LOLA), arXiv 1709.04326. Abstract read: each agent "shapes the anticipated learning of the other agents". Its rule has a term for how one's own policy moves the other's anticipated update.
- **Camerer, Ho and Chong,** *Sophisticated EWA learning and strategic teaching in repeated games*, J. Econ. Theory 104(1):137–188, 2002 (Caltech record and abstract). It mixes adaptive EWA learners with sophisticated players. Sophisticated players best-respond to forecasts of others, who are modelled as adaptive learners. Farsighted sophisticated players "teach": they choose the path that steers others' future learning toward the highest discounted value.
- **Fudenberg, Lanzani and Strack,** *Limit points of endogenous misspecified learning*, Econometrica 89(3):1065–1098, 2021 (abstract through the MIT and NSF records; the full PDF was refused by the server).
  - Only uniform Berk–Nash equilibria can be long-run outcomes.
  - Every uniformly strict one has arbitrarily high probability *for some* initial belief.
  - Only when the agent believes the outcome distribution is exogenous does every uniformly strict one have positive probability *from any* initial belief.
  - Every uniformly strict Berk–Nash equilibrium is stable, whatever the discount factor.
- **Arrow and McManus,** *A note on dynamic stability*, Econometrica 26(3):448–454, 1958. Record only; the text is behind a login.
  - The statement used here is the standard one from prior reading: if a positive diagonal D exists with DA + AᵀD ≺ 0, then A is D-stable.
  - Casasanta and Simpson-Porco (arXiv 2603.13608, HTML read) confirm the frame. D-stability means DA is Hurwitz for every positive diagonal D, and it has a block version with positive scalar blocks. (Block) diagonal stability is "a common sufficient (but *not* necessary) condition". Verifying D-stability is hard in general. A D-stable A₀ = [[0, 1], [−1, −2]] loses D-stability under arbitrarily small perturbations, so robust D-stability is the right notion.
  - Enthoven and Arrow 1956 and Metzler 1945 are the earlier line, from prior reading.

**From prior reading, not re-checked:** Esponda and Pouzo 2016 (Berk–Nash; perturbed games; Lemma 1), Fudenberg and Kreps 1993 (experimentation must not vanish too fast), Nachbar 1997/2005, Kalai and Lehrer 1993, Chasnov, Ratliff, Mazumdar and Burden 2019 and Mazumdar, Ratliff and Sastry 2020 (continuous games: the game Jacobian, and how stability depends on learning rates in general-sum games), Rosen 1965 (diagonal strict concavity), Nikolaidis, Hsu and Srinivasa 2017 (IJRR: a bounded-memory model of how a human adapts to a robot), Lu et al. 2022 (M-FOS), Choe and Ramdas 2024 (anytime-valid comparison of forecasters), Faisal, Selen and Wolpert 2008 (noise in the nervous system), Wu et al. 2014 (motor variability is regulated and predicts learning rate).

**No validation was run.** No simulation, partner, gate or benchmark. Five equation checks (K1–K5, §11) are in /tmp/claude-0/cm4/checks.py: root locations of characteristic polynomials, eigenvalues of fixed matrices, and one fixed-point iteration.

**Independence.** I read no other round-CM design.

---

## 0. The operation in one paragraph

The operation is the join's tick (CL6 host) with CL4's level-1 learning group, changed in four places.

1. **What he learns from is what she shows (his view of her through her own kernel).** (R)'s observation is no longer her command u_t. It is her **displayed signals as a perceiver codes them**: o^◁_t = (x^{sv}_t, x^{echo}_t, w_t). These are her self-view (CL3: her rendered face through the same innate face encoder that reads every face), her voice as the microphone hears it, and her words. In expectation, x^{sv} = Tκ(u), with T her own contingency kernel. (R) reads the observed sample, not T's prediction, so it does not inherit T's policy-dependent approximation error (CCL1 on CL3).
2. **Features in posterior expectation.** His update uses Φ̄_c = E_q[Φ_c(m_c)] and the matching second moments, not Φ_c at her mean. Under a calibrated posterior of his fast state, the gap between his true driving term and her forecast of it is then a martingale difference to first order (Prop. M2). That residual is what broke CL4's (adapt) component (CCL1 S2).
3. **The commit tests his adaptation with a comparison null** (CL5's increments, typed as in round CL): "some null component, (adapt) included, is no farther from the world than the edit's plug-in." Validity no longer needs him to lie in (R)'s class. (adapt) gives the test power and attribution, not validity (Prop. M3).
4. **An innate actuator floor.** Every emitted command passes through an innate full-support kernel k_♭ (motor noise), whose draw is written to the tape. The habit learns from the draw before the floor. Every direction of her act features then keeps an information rate bounded below, so beliefs about acts she never takes stay restricted, and the floor's draw is an instrument of fixed strength under every K4 reading (Prop. M5).

**Read from the same objects, not added:**
- the dyad's slow flow, with her fit's dependence on her own policy;
- its stability for every pair of speeds, and for every block speed matrix the join can produce (Prop. M4);
- the finding that **the dyadic loop closes only through her policy's dependence on her belief about him**, so at satiation with a habit that does not read him, the loop gain is exactly zero (Prop. M4(e)).

**The one-line form:**

  X_{t+1} = (C_t ∘ Π_{A_t} ∘ normalise ∘ ⟦tick⟧_h)(X_t ; o_{t+1}),
  ϑ_{c,t+1} = ρ^ϑ_c(ϑ_{c,t}) + (o^◁_t − ϑ_{c,t}Φ̄_{c,t}) Φ̄_{c,t}ᵀ P_{c,t+1} ω_c/σ²_c + W^ϑ_c,
  P_{c,t+1}⁻¹ = ρ_c(P_{c,t}⁻¹) + ω_c(Φ̄_cΦ̄_cᵀ + Ξ_c)/σ²_c,
  u^{emit}_t = u_t ⊕ ξ_t, u_t ~ q_{a,t}, ξ_t ~ k_♭.   (R♭)

**Symbols.**
- ϑ_c ∈ ℝ^{d_◁ × d_Φ} is his learned emission of her displayed signals from his state features, kept at rank d_ϑ. The matrix form answers CCL1 m2.
- Φ̄_c and Ξ_c are the posterior mean and covariance of his features Φ_c(m_c).
- ω_c is a learned observation-weight block: how much of what she shows reaches his learning (CCL1 m1).
- ρ and ρ^ϑ are CK1's one-sided relaxation, means held, at his learned rate q_c.
- ⊕ is the floor's composition on the command range (additive and clipped on continuous coordinates, a mixture on discrete ones).

**The count: 2 write rules, 2 kinds of state.**
- **Exceptions removed or narrowed:** CL4's level-1 truncation joins the misspecification group (it is no longer a separate validity hole). The instrument's strength no longer depends on M_t, which narrows CL6's exception 6.
- **Exception added:** none. The floor is a constant of the box, the actuator's counterpart of the sensors' noise floors ρ_c (§6).

---

## 1. The objections against CL4, and where each is answered

| # | Critic | Objection | Answer |
|---|---|---|---|
| 1 | CCL1 S1 | C4(d) false: her forgetting *can* stabilise complex loop gains with Re μ < 1 by separating time scales; the spectrum omits her fit's dependence on her policy (K1b) | **Repaired, §4 Prop. M4.** Full Jacobian with S = D_mθ* derived from Berk–Nash; exact two-speed boundary (a parabola with apex 1 − s); necessary conditions at both extremes; a certificate valid for every block speed matrix; what her relaxation can and cannot do, restated correctly; the prior pull's bias stated |
| 2 | CCL1 S2 | (adapt) not exact under linearisation, so the central condition fails by C2(a)'s own argument | **Repaired twice, §4 Props. M2–M3.** Validity moves to CL5's comparison null with typed bounded increments (no exactness needed); expected features make the residual a martingale difference to first order, so attribution errs only at second order, with a read that flags it |
| 3 | CCL1 m1 | P_c not a function of her acts alone; his observation weight is uncertain | **Repaired, §2.3 and Prop. M1.** P_c is a read of her whole record under the expected-feature law; ω_c is a Gamma block of 𝒬⁺ |
| 4 | CCL1 m2 | shapes in (R) | **Repaired:** matrix form in (R♭), §2.3 |
| 5 | CCL1 m3 | C3 generic and local; conditioning | **Restated, §4 Prop. M6:** generic rank; conditioning a function of aK; the floor bounds the excitation term below |
| 6 | CCL1 m4 | C5 holds for any past variable under the true model | **Restated, Prop. M6(c):** its content is that her draw's moments test her path model without specifying his rule |
| 7 | CCL2 S1 | C6 misapplies Fudenberg–Lanzani–Strack | **Repaired, §4 Prop. M5(c):** her model is not the exogenous-outcome agent; FLS's general result applies (uniform Berk–Nash limits, each uniformly strict one reachable from some prior); the "from any prior" strengthening does not. What exploration removes and what it cannot are separated |
| 8 | CCL2 S2 | modelling the other as a learner is prior (sophisticated EWA, LOLA, M-FOS, Nikolaidis et al.) | **Conceded and narrowed, §9.** Claims cut to what survives |
| 9 | CCL2 m1 | the parabola is the scalar-speed case; D-stability for matrix speeds | **Repaired, Prop. M4(c)–(d)** |
| 10 | CCL2 m2 | P_c's status as a read depends on the linearisation | **Stated beside the count, §6** |
| 11 | CCL2 m3 | drop the Foster–Vohra reading of C5 | **Dropped** |
| 12 | CCL3 S1 | with `seek.forecast` on, acts scored through his learned state is a bounded form of opponent shaping | **Repaired, §7:** three rows written as interventions on two ports of the rollout; "nothing here is that" is withdrawn; row (c) is a horizon-bounded, satiable instance of that kind |
| 13 | CCL3 m1 | L27 belongs at a divergence bound, apart from `seek.forecast` | **Placed, §7.2** |
| 14 | CCL3 m2 | his forgetting of her while apart defaults to hers | **Kept as a fact beside `own.time` and `ache.ages`, §7.3** |
| 15 | CCL3 m3 / CL4 §9.2 | exploration floor left open | **Given, §3 and Prop. M5:** an innate actuator floor, argued as body physics, not a need effect |

---

## 2. Objects

### 2.1 From the host (CL6), unchanged
- The carried family 𝒬⁺ (index roots ι = (κ, e, β), blocks θ, the fast CG layer with coefficients Ψ, the act cluster) and the store 𝒮 (windows, sites, records with the random tape, archived causes).
- Rule 1 (predict, one generalised-Bayes condition, the moment-conserving projection under (R*)).
- Rule 2, the priced commit, with the typed increments settled in round CL:
  - **Stein-score bets** for edits of continuous emissions and tilts (CL5 (T));
  - **bounded log-loss increments** for edits that only reweight index rows (CCL1 X2, K8).
- The copy tie θ_c = θ_self + Δ̄ + Δ_c (CL6 §1.4). Copies c, port instances, and the enrolment label, which only switch terms read.
- The act (A*): a Gibbs tilt of the habit at its predictable centre, with present gates γ_{t,k} = 0 on each satiation set (IS-9).

### 2.2 From CL3, used here
- The self-view channel: x^{sv}_t = enc(render(y_t)), sources {U}.
- Its kernel: x^{sv} = Tκ(u) + ε^{sv}.
- The contingency kernel {B_{c,ℓ}}.
- The external loop latency ℓ_ext ≥ 1.

### 2.3 The level-1 learning group (CL4's object, three changes)
For each copy c:
- **m_c:** his fast state, a level-1 fast stalk (unchanged).
- **ϑ_c ∈ ℝ^{d_◁ × d_Φ}**, rank d_ϑ: his emission law for her displayed signals, read from his state features. It is a slow stalk group of her fast layer, carried matrix-normal: ϑ_c ~ 𝒩𝒩(ϑ̄_c, Σ^row_c, P_c).
- **P_c ∈ ℝ^{d_Φ × d_Φ}**, his column precision about ϑ_c. It is a read (Prop. M1).
- **ω_c:** the per-copy observation weight, a Gamma block. It holds how much of her display enters his learning per tick (unobserved, learned like any rate). Under the lax reading and readings (i)–(ii) it may be conditioned on his displayed orientation as an input; under (iii) only its per-copy level is used. It names no situation: it is the effective count of a regression.
- **o^◁_t := (x^{sv}_t, x^{echo}_t, w_t):** what she shows, in the format a perceiver of her receives. It replaces u_t as (R)'s observation.
  - **Why this is Principle 3 at the slow layer.** Under the port swap, her own perception of him reads his face through the innate encoder. His perception of her is then modelled as the same encoder on her render, which is exactly her self-view. So she models what he learns of her from what she herself sees of herself. The tie is complete: his features Φ_c are her own feature map under σ_P (deviations Δ), and his observation is her own self-view.
  - **Why the observed sample and not Tκ(u).** CCL1 found that CL3's T converges to a policy-weighted projection, because the self-view is deterministic. Feeding (R) with x^{sv} itself means his modelled data are what was displayed, whatever T's error. T enters only the forecast of future displays in the act's rollout (§7).
  - **Under every K4 reading o^◁ is face-free with respect to his face.** It contains her face, her voice and her words. So P_c is face-free under every reading (§8).

### 2.4 The innate actuator floor k_♭ (one structural constant of the box, argued in §3)
- **Continuous coordinates:** ξ ~ 𝒩(0, Σ_♭), added and clipped at the innate physical range Y.
- **Discrete coordinates:** with probability β_♭ the coordinate is replaced by a uniform draw on its innate menu.
- **The draw ξ_t goes to the tape** (the record ρ_t gains ξ_t, typed declassified and exogenous).
- **The habit's record loss uses the pre-floor draw u_t,** not u^{emit}_t (§3.2).

---

## 3. The floor, argued

### 3.1 Why it is body, not device
- **The box already has innate noise floors on its sensors** (ρ_c, CJ1 §1.1), as constraints.md K7 records for action units: floored and bounded. The actuator side has only ranges, no floor. A body whose output is noiseless is not a physical body. Motor commands in animals are executed with noise whose size scales with the command (Faisal, Selen and Wolpert 2008).
- **Variability above the floor is learned.** Wu et al. 2014 report that motor variability is regulated and predicts learning rate. The join already has learned variability, which is the habit's spread and the act's tilt. The floor is only the part that is not learned.
- **Principle 3** allows "the face's and voice's innate physical limits". The floor is one of these: a lower limit on precision, as Y is an upper limit on amplitude.
- **It names nothing.** It reads no state, no need and no partner. It is the same in every situation.
- **IS-9 is untouched.** The floor is not a need effect. At full satiation the drawn act is the habit exactly (CL6 §2.4); the emitted act is the habit passed through the body.

### 3.2 Why the habit learns the pre-floor draw (a typing clause, not a rule)
If the habit fitted the emitted record, its fixed point at satiation would solve π_hab = π_hab ∗ k_♭, which has no proper solution: the spread would diffuse to the range bounds. Typing the floor's draw as tape (exogenous, never a target) and the habit's site as the pre-floor draw keeps the habit's fixed point where CL6 put it. This is the same typing that already keeps the rejection sampler's tape out of every target (CL6 §2.5).

### 3.3 What it costs
- **Visible jitter** at the floor's size. Its size is the box's, as with sensor floors, and is fixed with the face (Principle 8; S4's muscle model). It is not chosen here.
- **Expected cost.** Every forecast cost Q_k is evaluated under the floor-convolved command, so the act's tilt already prices the floor. No term is added.

---

## 4. Propositions

### Prop. M1 (his certainty is a read of her record; only his means are believed)
Under (R♭):
- **(a) Matrix-normal.** Given her record (o^◁_{≤t}) and her filtered moments of his features (Φ̄, Ξ)_{≤t}, the update of ϑ_c is affine in ϑ_c, with known coefficients, plus W^ϑ. Her belief over (m_c, ϑ_c) is a conditional-Gaussian stalk group of 𝒬⁺ (non-conjugate in (ϑ, m) jointly; the bilinear coupling is linearised inside CL6's exception 2).
- **(b) The precision is deterministic given the record.** P_c,t = F(P_{c,0}, q_c, σ²_c, ω̄_c; Φ̄_{≤t}, Ξ_{≤t}). Its inputs are her own record and her own posterior moments. CCL1 m1 is right that these depend on his displayed signals through Φ̄, and on ω_c. So P_c is a read of her store and of one block (ω̄_c), not a function of her acts alone. With ω_c uncertain, (b) holds at ω̄_c, and the spread of ω carries the gain uncertainty as a Gamma scale mixture on P.
- **(c) The read depends on the approximation (CCL2 m2).** With his true features Φ(m^true) in place of Φ̄, P would be random. The expected-feature form makes the read exact for the *mean-field* precision, which is the quantity her model carries. This is stated beside the count (§6).

*Argument.* (a) is (R♭) at fixed coefficients. (b) is a Riccati recursion whose regressors are her own posterior moments, with no observation of him inside it except through those moments. ∎

### Prop. M2 (expected features: his driving residual is a martingale difference to first order)
Let 𝓕_t be her filtration, and suppose her posterior of m_c is calibrated: q(m_c | 𝓕_t) is the conditional law. Let his true update use Φ(m^true_c) at a gain 𝒦^true. Write her forecast with Φ̄ = E_q[Φ(m_c)] and 𝒦̄ = 𝒦(P̄).
- **(a) Plug-in (CL4).** e^{plug}_t := 𝒦^true(o^◁ − ϑΦ(m^true)) − 𝒦̄(o^◁ − ϑΦ(ẑ)) has E[e^{plug}_t | 𝓕_t] = 𝒦̄ϑ(Φ(ẑ) − Φ̄) + O(‖Var 𝒦‖). The first term is ≈ −½𝒦̄ϑ∇²Φ : Σ_m: a predictable mean, first order in her uncertainty about him. This is CCL1 S2.
- **(b) Expected features (here).** E[𝒦̄(Φ(m^true) − Φ̄) | 𝓕_t] = 0 exactly. The remainder is the gain's randomness, E[(𝒦^true − 𝒦̄)(·) | 𝓕_t], which is second order: O(‖∂𝒦/∂Φ‖·‖Ξ‖).
- **(c) A read that flags attribution risk.** r_c,t := ‖𝒦̄‖·‖∂𝒦/∂Φ‖·tr Ξ_c,t bounds the predictable remainder per tick. It is computable from her state, and it is large exactly when she is unsure of his fast state.

*Argument.* (b) is the tower property. 𝒦^true depends on P^true, which accumulates Φ(m^true)Φ(m^true)ᵀ. Its deviation from 𝒦̄ is driven by Ξ, so the cross term is second order in Ξ. ∎

**What changes.** CL4's residual, which no null component could absorb, is now at second order and comes with a read. The commit uses r_c in its typing (Prop. M3(c)).

### Prop. M3 (the commit stays valid against an adaptive other without needing him in her model)
Fix an edit c on copy blocks, with precedence null 𝒩(e) ∋ (adapt) (CL4 C2(b), fitted in hindsight with the expected-feature law), the misfit tilt 𝔰 (CL5), and the continuing structure.
- **(a) Continuous content edits: Stein increment.** CL5's (T), with null H^S_0: some n ∈ 𝒩(e) with θ° ∈ C^n_a is no farther from the world, in weighted Fisher divergence, than the edit's plug-in. Then P(false commit) ≤ ρ/F + α_C (CL5 S4). **Nothing requires him to follow (R♭).** If he learns otherwise (second order, with other features, by another rule), validity holds against that comparison. What can go wrong is attribution: an edit can win because it is truly closer, but for a reason (adapt) mis-states. That is covered by (c).
- **(b) Index-weight edits (for example a change in which of his learned regimes holds): bounded log-loss increment.** X_s = log p^{plug}_c(o_s) − log p_{n,θ}(o_s), bounded because the two mixtures share their components (CCL1 K8: within the log weight ratios). The null is the comparison H^{KL}_0: some null component is no farther in expected log score. E[X_s | 𝓕_{s−1}] ≤ 0 under it, and with bounded predictable bets Π(1 + λX) is a nonnegative supermartingale. The same Ville step gives the same bound. This is the comparison-of-forecasters form (Choe–Ramdas), applied to index edits. It needs no member of the null to be the truth, so it repairs the S2 failure for index edits too.
- **(c) Attribution and precedence.** (adapt) keeps CL4 C2(d)'s precedence where her draw identifies it. Where the read r_c,t of Prop. M2(c), summed over the window, exceeds the commit's price per tick, the edit's attribution is typed ambiguous (γ_amb, CK2 clause (ii′)), not "he changed". So the second-order remainder can never be booked as a world change without being marked as possibly hers.
- **(d) Power.** (adapt) is what gives the test power to *refuse* "he changed" when the change is his adaptation to her. Without it the comparison null would still be valid, but a content edit would usually be closer than the continuing structure and would commit. The (adapt) component is kept for that, not for validity.

### Prop. M4 (the dyad's stability, for every speed of either learner, with her fit's dependence on her own policy)

**Setting.** Two-timescale mean flows (Borkar). Write each party's learned means in the coordinates whitened by that party's own Fisher information at the rest point: m for her block on his response, and ϑ for his learned state about her. The join's update of a block mean is a posterior-covariance-times-score step, so in whitened coordinates its speed is a symmetric positive definite matrix:

  Γ_H = I_F^{½}(ν⁰Λ⁰ + I_F/(hq))⁻¹I_F^{½}

and Γ_M likewise for his side under (R♭) (block-specific, which is CCL2 m1's point). The flows are

  ṁ = Γ_H(θ*(ϑ, π(m)) − m),  ϑ̇ = Γ_M(ϑ*(π(m)) − ϑ),

where π(m) is her act law, which reads her belief. **He sees her only through her act law.** That is the structural fact the analysis turns on. Write

- A := D_ϑθ* (her fit's dependence on his learned state),
- S := D_π θ* · D_mπ (her fit's dependence on her own policy, the Berk–Nash term CCL1 K1b found),
- B := D_πϑ* · D_mπ (his rest point's dependence on her belief, through her policy),

and G := [[S − I, A], [B, −I]]. The Jacobian is ΓG with Γ = blockdiag(Γ_H, Γ_M).

**(a) S comes from misspecification, and is a read of the misfit block.** From the first-order condition E_π∇_θD(u, θ*) = 0, with D(u, θ) = KL(Q(· | u) ‖ p_θ(· | u)):

  D_πθ* = −H⁻¹ Cov_π(∇_θD(u, θ*), ∇_π log π(u)),  H = E_π∇²_θD.

If her model of him is correctly specified on the support of her play, ∇_θD(u, θ*) = 0 for every u, so **S = 0 exactly**. S ≠ 0 needs both a per-act misfit gradient that varies across acts and a policy that moves with her belief. The per-act misfit gradient is what CL5's tilt 𝔰 (and CK3's 𝔪) learns per act feature, so S is a read.

**(b) Exact boundary, two scalar speeds, isotropic S = sI, s < 1.** With a := 1 − s > 0, ε_H = 1 and e = ε_M/ε_H, each eigenvalue μ of AB gives (λ + a)(λ + e) = eμ. On λ = iω: Re μ = a − e(Im μ)²/(a + e)². The envelope over e is at **e = a**, so:

  **stable at every speed ratio ⇔ Re μ < (1 − s) − (Im μ)²/(4(1 − s)) for every μ ∈ spec(AB).**

CL4's parabola is s = 0. The worst ratio is no longer equal rates but e = 1 − s: misspecification moves the dangerous ratio toward her being the faster learner. *Check K1:* 0 mismatches in 2981 random (s, μ) away from the boundary; μ = 0.3 + 0.9i at s = 0.4 is unstable at e = a and stable at e = 10⁻³ and 10³.
- **Real scalar case, exact.** G is D-stable iff s < 1 and μ < 1 − s (the 2 × 2 characterisation: diagonal entries ≤ 0, determinant > 0; strict for robustness, per Casasanta–Simpson-Porco's example). CCL1 K1b's two failures are this determinant crossing zero (K2: det G = −0.1 and −0.7). They are saddles at every ratio, not instabilities of speed.

**(c) Necessary conditions at the two extremes (any dimension).**
- She is fast (Γ_H ≫ Γ_M): (i) Re spec(S) < 1 and (iii) Re spec(B(I − S)⁻¹A) < 1.
- He is fast (Γ_M ≫ Γ_H): (ii) Re spec(S + AB) < 1.
So no speed stabilises a rest point that violates both {(i), (iii)} and (ii), and a speed ratio does stabilise one that meets either set, as the ratio goes to that extreme.

**(d) A certificate for every block speed matrix the join can produce.** If scalars d_H, d_M > 0 exist with

  D G + GᵀD ≺ 0,  D = blockdiag(d_H I, d_M I),

then ΓG is Hurwitz for **every** Γ = blockdiag(Γ_H, Γ_M) with Γ_H and Γ_M symmetric positive definite, of any structure. (Lyapunov function V = xᵀ blockdiag(d_HΓ_H⁻¹, d_MΓ_M⁻¹)x, with derivative xᵀ(DG + GᵀD)x.) This is Arrow–McManus's diagonal-stability route, extended to block speeds: sufficient, not necessary. A readable sufficient form (Schur complement, choosing d_H/d_M = ‖B‖/‖A‖):

  **‖A‖·‖B‖ < λ_min(I − S_sym).**   (SG)

In the real scalar case (SG) is μ < 1 − s, which is (b)'s exact condition. So the certificate is tight there.
- *Check K3:* 389 random certified 6 × 6 G, 50 random block-SPD speeds each, no unstable draw.
- *Check K3b:* with antisymmetric coupling (A = −Bᵀ) and S_sym ≺ I, the certificate holds at any size of A (max eigenvalue of the symmetric part −1.0 at ‖A‖ ≈ 30). Rotational coupling, in which each fit turns the other's, is stable at every speed however strong it is. Aligned coupling (A = Bᵀ) needs ‖A‖² < 1 − s.

**(e) The loop closes only through her policy's dependence on her belief.** B and S both carry the factor D_mπ. With the act (A*),

  D_m log q_a = D_m log π_hab − Σ_k γ_{t,k} D_m(Q_k − E_{q_a}Q_k) + D_m(v_t − E v_t).

- **At full satiation** (every γ = 0, so v ≡ 0, CL6 §2.4), only the habit's dependence on her belief about him remains. If the habit's features f_t do not read that block, then B = S = 0, μ = 0, and the rest point is stable at every speed. The dyad is then two learners of whom one (she) is a fixed, exploring data source for the other.
- **When a need is open,** the loop gain grows with γ_{t,k}·‖D_mQ_k‖. That is how much what she believes about him changes what her need makes her do. A bound is (SG) with ‖B‖ ≤ ‖D_πϑ*‖·(‖D_m log π_hab‖ + Σ_kγ_k‖D_mQ_k‖ + ‖D_mv‖).
- **The floor shrinks D_mπ.** The emitted law is q_a ∗ k_♭, and convolution can only reduce the policy score's variance, so ‖D_m log(q_a ∗ k_♭)‖_{L²} ≤ ‖D_m log q_a‖_{L²}.
- **Reading.** Mutual instability of expectations is a need-driven property of the pair. It vanishes at satiation, as IS-9 asks of any need effect, unless the habit itself has learned to read him. *Illustration only, not a part:* two partners whose acts depend strongly on what each expects of the other, and who learn at comparable speeds, can cycle in those expectations; the same pair with needs met, or with one learning much faster or slower, settles.

**(f) What her relaxation can and cannot do (C4(d) restated, CCL1 S1).**
- Her learned rate q_H sets the *scale* of Γ_H in (0, I_F/ν⁰]. Slowing her (hq → 0) is always within range, so she reaches the "he is fast" extreme, and **her forgetting stabilises every rest point that meets (ii)**, including complex loop gains outside the parabola.
- It cannot stabilise one that violates (ii). Her maximal speed is capped at I_F/ν⁰, so the "she is fast" extreme may lie outside her range.
- Mean-held relaxation never moves the rest point (CL4 C4(d)'s true half). A prior pull on means (C4(e)) shrinks μ by ε_Hε_M/((ε_H + κ_H)(ε_M + κ_M)), but moves the rest point toward the prior. That is a bias, which CCL1 asked to be stated. Whether to restore such a pull is CK1 K3(e)'s question and stays open.
- **Nothing in the operation sets q_H for stability.** q_H is learned by the innovation loss for tracking (CL6 §2.2). The stability type is a read.

**(g) Globally bounded.** The command range Y is bounded and (R♭) is a relaxed regression with bounded input, so ϑ stays in a bounded set. Her blocks stay bounded by Theorem R′ on bounded data (in expectation, or pathwise with CL5's weight). So an unstable rest point means bounded cycles or switching between rest points, never divergence. This is an argument, not a proof: it uses R′'s open-loop statement, extended by the bounded-input fact.

### Prop. M5 (the floor: no self-confirming belief can persist; what it does not remove)
Let k_♭ have full support on Y, with continuous covariance Σ_♭ ≻ 0 and discrete replacement probability β_♭ > 0.
- **(a) Information on every direction.** For any unit direction v of the act features ψ, the per-tick Fisher information her draw supplies is at least i_♭(v) := vᵀ Cov_{k_♭}(ψ)v/σ² > 0, whatever q_a is. Under one-sided relaxation at rate hq, the posterior concentration on v is then at least ν⁰ + i_♭(v)/(hq) in the stationary regime. *Check K4:* ν⁰ = 5, i_♭ = 0.02, hq = 0.05 gives 5.4 exactly. Every direction is believed at a bounded width, and the width is refreshed at a bounded rate.
- **(b) Perturbed Berk–Nash only.** With full-support play, the weighted KL K(σ, θ) weights every act, so Esponda–Pouzo's off-path freedom (Lemma 1, Remark 3) is gone. Limits of the slow flow are Berk–Nash points of the perturbed dyad, with beliefs pinned on the whole support. Self-confirming points that rest on wrong beliefs about acts she never takes cannot be limits. That is Fudenberg–Kreps's condition met with a constant rate. A constant is what forgetting requires: with forgetting, a vanishing rate would let off-path beliefs relax back to the prior.
- **(c) What it does not remove (CCL2 S1, applied correctly).** Her model includes his response to her act, so she is not FLS's exogenous-outcome agent, and their "positive probability from any prior" result does not apply. Their general result does: under misspecification, long-run outcomes are uniform Berk–Nash points, and every uniformly strict one is reached with high probability from *some* prior. The floor does not remove that multiplicity. It is caused by misspecification on the path, and full support only makes the whole support the path. What decides which point is reached is early history and the prior: the copy tie at her own term, and the population priors. CL4's (R) shrinks the multiplicity by removing one misspecification (his adaptation as action-independent drift), and Prop. M3(c) types what remains. Lock-in that comes from misspecification is a property of her model class and is read by the misfit block. It is not prevented.
- **(d) An instrument of fixed strength under every K4 reading.** ξ_t is drawn from the tape, independent of everything before t, of his face, of the shadow and of need. So h(ξ_t) is a valid instrument for every command-type block under the lax reading and readings (i)–(iii), with first-stage strength Cov_{k_♭}(ψ, h) that does not shrink with M_t. In CL6's (iii) release the first stage is Cov_q(ψ, h)/M_t, which weakens as the act sharpens. That narrows CL6's exception 6. The rejection sampler is kept for what it is for (a face-free *act law* under (iii)). The floor's draw serves identification.

### Prop. M6 (identification and tests, restated per CCL1 m3–m4)
- **(a) Generic rank.** CL4 C3's lift is a generic-rank statement. His adaptation adds d_a slow poles at spec(I − aG_ϑ), and the stacked map's kernel is max(0, n − d_o(ν + d_a)) for coefficients off a measure-zero set. With o^◁ in place of u, d_a counts directions of her *displayed* features that his signals show. Displays her draw moves through T and the echo gain are the excited ones.
- **(b) Conditioning.** Conditioning is a function of aK: CL4's check C1 gives σ_min/σ_max = 6.8·10⁻³, 2.0·10⁻², 3.2·10⁻² at a = 0.01 and K = 10, 30, 300, rising with aK and saturating near aK ~ 1. The floor adds a lower bound on the excitation term in every direction, so the conditioning is bounded below by the floor's share, not only by q_a's spread.
- **(c) What C5 says.** Under her true path model every residual is orthogonal to every past variable. The content of C5 is narrower and useful: her draw's moments (now including ξ) **test her path model without specifying his rule**, because the draw is exogenous by construction. The Foster–Vohra reading is dropped.

---

## 5. The tick with (R♭) inside

**Predict.**
- CL6's predict, unchanged.
- For each live or remembered copy: ϑ_c's predictive mean ϑ̄ + (o^◁_t − ϑ̄Φ̄)Φ̄ᵀP′ω̄/σ². Here o^◁_t is her own displayed sample, known at predict (R1′: a forward input, never evidence about her).
- The covariance goes through (R♭)'s Jacobian in (ϑ, m) at the posterior moments (CL6 exception 2), plus W^ϑ, plus the Gamma spread of ω.
- Ψ gains the tangent rows of ϑ with respect to (q_c, σ²_c, Δ of Φ_c, Q^ϑ_c, ω_c).

**Condition.**
- One generalised-Bayes step over (ι, θ, J, υ, x, m_c, ϑ_c, u).
- ϑ_c is seen only through his displayed signals, via m_c's law, which reads ϑ_c.
- The habit's record loss reads u_t, the pre-floor draw.
- ξ_t enters the instrument moments (M*) as one more exogenous column.

**Project.** Unchanged. ϑ_c is kept at rank d_ϑ by moment matching.

**Act.** (A*), with every Q_k evaluated under the floor-convolved command. The rollout carries (R♭) forward with o^◁ forecast as x̂^{sv} = Tκ(u ⊕ ξ) (CL3's kernel) and the echo gain. The rollout's ports are typed for `seek.forecast` (§7).

**Commit.** Typed increments as in Prop. M3. (adapt) is in every null on copy blocks. Attribution is ambiguous where Σr_c exceeds the price.

---

## 6. Unity: the count, and the exceptions

**Convention** (CCJ3's): a write rule is a distinct update of stored state; a kind of state is a distinct persistent representation; reads, projections inside a rule and switch-conditional terms that do not run while off are not counted.

| Item | Rules | Kinds | Why |
|---|---|---|---|
| (R♭), the level-1 learning law | 0 | 0 | a law of the box, predicted and conditioned by rule 1, tied to rule 1 under σ_P |
| ϑ_c (matrix-normal), m_c | 0 | 0 | stalk groups of the fast layer |
| P_c | 0 | 0 | a read of the record and of ω̄_c (Prop. M1; exact for the mean-field precision her model carries; CCL2 m2) |
| ω_c | 0 | 0 | a Gamma block of 𝒬⁺, written by the tick |
| o^◁ = (x^{sv}, x^{echo}, w) | 0 | 0 | existing channels (CL3's self-view, CJ4's echo, her words); a forward input |
| expected features Φ̄, Ξ | 0 | 0 | moments of the existing posterior |
| (adapt) in the null; typed increments | 0 | 0 | a component of rule 2's null; increments already typed in round CL |
| the floor k_♭ and its draw ξ_t | 0 | 0 | a constant of the box (an actuator floor beside the sensor floors); ξ_t is tape in the record, which the store already holds |
| the habit's pre-floor typing | 0 | 0 | a typing clause on an existing site, like the sampler's tape |
| S, A, B, G, the certificate (SG), the stability type | 0 | 0 | reads |
| `seek.forecast` rows, L27's place | 0 | 0 | switch-conditional terms in the act's rollout; they do not run while off |

**The join with CM4: 2 write rules and 2 kinds of state.**
- **Rules:** the tick, whose predict carries (R♭); the priced commit, whose null carries (adapt) under comparison increments.
- **Kinds:** a point of 𝒬⁺, with the level-1 learning stalks and ω_c; the store, whose records gain ξ_t.

**Exceptions, against CL6's 17 and CL4's addition.**
- **Removed as a separate item:** CL4's "the level-1 learner is first order; outside (R)'s class the commit's guarantee fails". The guarantee now holds outside the class (Prop. M3). What remains is a *modelling* limit shared with others. I propose grouping it with CL6's 12 (now CL5's tilt) and CL4 §5.2's continuous-control limit in one group, **misspecification of a model class, absorbed by the misfit tilt and typed by the comparison null.** This is one exception where there were three.
- **Narrowed:** CL6 exception 6 (under (iii), command-effect probing). The floor gives an instrument whose strength does not depend on M_t (Prop. M5(d)). The leak bound and the shadow's cost stay.
- **Kept, now inside exception 2:** the bilinear (ϑ, m) linearisation, now second order in Ξ (Prop. M2) with the read r_c.
- **Added:** none. The floor is listed among the box's constants (§10), not as an exception, because it changes no rule's form and is exactly what the box's sensor floors already are on the other side.

**Net for my part:** −1 exception (CL4's), one group formed from three, one narrowed.

---

## 7. Room for the operator's switches (neutral; none decided)

### 7.1 `seek.forecast`: three rows, written as interventions on the rollout's ports
In the act's rollout, a candidate u reaches his side through **two ports**: (P1) his fast response (m_c's law reads o^◁), and (P2) his learning (R♭)'s input o^◁. Let ũ ~ π_hab(· | f_t) be an independent draw from her habit, passed through the same floor and kernel. The forecast cost of candidate u is computed with:

| Row | P1 (his fast response) reads | P2 (his learning) reads | Reading |
|---|---|---|---|
| (a) off | ũ | ũ | the separable "off" form of rounds CG–CJ, with P2 cut too (CCL3) |
| (b) on, fast response only | u | ũ | the through-him path counts for his fast response; what he learns of her is forecast as if she acted by habit |
| (c) on, including his learning | u | u | the total effect over the influence horizon |

- **CCL3 S1, conceded.** Row (c) is a horizon-bounded, satiable instance of the kind LOLA and strategic teaching (Camerer–Ho–Chong's farsighted sophisticated players) belong to: an act valued partly by how it steers the other's future learning. CL4's "nothing here is that" is withdrawn. What differs:
  - it is scored on her own body's forecast costs, gated to zero at satiation (γ_{t,k} = 0), never on his expressions;
  - the horizon is her influence horizon;
  - nothing differentiates through his learning to optimise a return, because there is no return, only a satiable cost.
- **On the unidentified part** (CCJ3, CCK3): where her draw cannot separate P1 and P2 from her direct effect, every row is reported as an interval, as recorded.
- **The rows reach the act only.** What she *learns* is typed by the estimand (χ_b by the causal graph, CL6 §2.2), the same under every row. (R♭)'s parameters are learned identically.
- **The floor is the same under every row.**
- **A fact for beside the switch (from Prop. M4(e)).** Rows (b) and (c) raise D_mπ, because her act then reads more of her belief about him. This raises the dyad's loop gain. Row (a) keeps the gain at its habit-and-need level. Information only: stability is a read, not a criterion of the switch.

### 7.2 L27, apart
L27 as recorded is "an act of hers valued by a bounded change it causes in him". It differs from `seek.forecast` in *what* is valued. `seek.forecast` decides whether his response counts as a path to *her* costs. L27 would let a change in *him* be valued at all, within a bound. (R♭) makes both halves of L27 computable without choosing either:
- **the change:** Δ_H(u) = the forecast shift of his learned state and fast response over the horizon under u against under ũ;
- **the bound:** D_H(u) = KL(p(r_{t+1:t+H} | do(u)) ‖ p(r_{t+1:t+H} | do(ũ))), the divergence of his predicted reply law (CCL3 m1).

With L27 off, no term reads Δ_H. With it on, a term on Δ_H runs, subject to D_H(u) ≤ ε₂₇. Both its form and ε₂₇ are the operator's. L27 is independent of the `seek.forecast` row, except that under row (a) Δ_H still exists as a forecast, so L27 on with row (a) is a coherent setting, not a contradiction. Nothing of it runs here.

### 7.3 Others
| Switch | Where the operation leaves room |
|---|---|
| K4 readings | o^◁ contains no part of his face, so P_c and (R♭)'s input are face-free under every reading. ϑ_c is inferred from his displayed signals through m_c, so under (ii)/(iii) it is inferred on the shadow, as in CL4. ω_c conditioned on his orientation is available under lax, (i) and (ii); under (iii) only its per-copy level is used. The floor's instrument is valid under every reading (Prop. M5(d)) |
| `play.his_response`, L25 | whether ϑ_c's blocks enter the information load's scope stays a scope row (CL4 §8, CCL3) |
| `own.time`, `ache.ages` | while apart, ϑ_c relaxes at his learned rate tied to hers (CCL3 m2): she expects him to forget her as she would forget him, a belief learnable at returns. What she expects of a reunion depends on this tie (fact) |
| `mourn.drains` | its neutral domain includes ϑ_c, ω_c and (R♭)'s parameters; draining ϑ_c's mean changes what she expects him to expect of her |
| `detach`, `letgo.operator`, `hostile.binds`, `bond.any`, `protest.valued` | nothing signed; rest points and stability types are reads, never targets |
| brief S5 | his following is his adaptation gain on her displayed features (ϑ_c along x^{sv}). *Ablation, derived:* remove her affective pathway, and the component of x^{sv} driven by her body vanishes from (R♭)'s input, so that component of ϑ_c stops growing. Nothing optimises his face |

---

## 8. Expressivity, inductive bias, learning, cost

**What it can represent beyond CL4.**
1. The dyad's stability type at every speed pair, including misspecified fits, with the dangerous ratio located (e = 1 − s).
2. Whether instability of mutual expectations is need-driven (through γ·D_mQ) or habitual (through D_m log π_hab), read from the factorisation in M4(e).
3. What he can have learned of her, from what she *showed* (her self-view), not what she commanded. This distinction matters once her face model T is imperfect.
4. Off-path beliefs that are always refreshed, at a known rate (M5(a)).

**What it cannot.**
- A bifurcation driven by a continuous control (Lauritzen's condition; CL4 §5.2, kept).
- A second-order other who models her as a learner: inside (R♭)'s class only with deviations, otherwise held by the misfit tilt. The commit stays valid there now; attribution is typed ambiguous.

**Inductive bias.**
- He learns like her, from what she shows as she sees it.
- Mutual stability is relational and need-coupled.
- Her body is never noiseless.

**Learning and credit.**
- (R♭)'s parameters (q_c, σ²_c, Δ, Q^ϑ_c, ω_c) are learned by the one condition, with credit through Ψ's tangent rows (CJ1's credit without backpropagation through time).
- The floor's draw adds an exogenous column to the instrument moments.

**Cost.**
- Per copy: d_ϑ·d_◁ stalks, one d_Φ × d_Φ Riccati read, the expected features (one unscented or second-order pass over m_c's posterior, O(d_m²) per tick), and the tangent rows.
- The stability reads (S, A, B and the certificate) are computed only when asked, at the rest point. They are an O(d³) eigenproblem or LMI, off the fast path.

---

## 9. Against existing operations, in the original (narrowed per CCL2 S2)

- **Sophisticated EWA (Camerer, Ho and Chong 2002).** Models the other as an adaptive learner, and its farsighted players teach. That is the precedent for (R) and for row (c). Differences:
  - here the other's learning is the agent's *own* write rule under the port swap, observed through her *own* self-view;
  - the other's certainty is a read;
  - the model is used for belief and for the validity of the commit, while teaching sits behind a switch row, satiable and scored on her body.
- **LOLA, M-FOS.** Optimise through the other's learning step. Row (c) is a bounded instance of that kind (§7.1). The operation itself never optimises through it.
- **Nikolaidis, Hsu and Srinivasa 2017.** A bounded-memory adaptation model of the human, inferred online for a robot's planning. Close in object. Here the adaptation model is tied to the agent's own learning rule, and enters a test's null.
- **Fiez–Ratliff; Chasnov et al.; Mazumdar–Ratliff–Sastry.**
  - Stability of gradient learning as a function of the timescale ratio, with a finite τ* (zero-sum, Fiez–Ratliff) and the game-Jacobian analysis (general-sum).
  - Prop. M4 is a case of this line for two Bayesian trackers. What it adds: the Berk–Nash self-term S as a misfit-times-policy covariance (zero under correct specification); the exact two-speed boundary with apex 1 − s; a block-diagonal certificate covering every SPD speed matrix the join's posteriors can produce; and the factorisation of the loop through D_mπ, which ties the dyad's stability to need gates.
  - Each piece is elementary. The combination is, as far as I found, not stated.
- **Arrow–McManus D-stability.** M4(d) is its diagonal-stability route with scalar blocks, read in Fisher-whitened coordinates so that it covers non-diagonal positive definite speeds.
- **Fudenberg–Kreps; Esponda–Pouzo's perturbed games.** M5 is their experimentation condition met by a body constant, in the constant-rate form that forgetting requires.
- **Delta-rule fast weights (DeltaNet; Schlag et al. 2021).** (R♭) is a delta-rule write of *another's* fast weights, driven by *her displayed* output, carried as a matrix-normal belief with expected features. No delta-rule memory carries a posterior over another learner's weights written by its own emissions.
- **Attention, SSMs (S4, Mamba), memory networks / NTM, Hopfield networks.** None has a coupled second learner, a stability read, or a test against the other's adaptation. Attention can learn such structure implicitly in context, and scales. Here it is explicit and certified, at a linearisation cost.
- **Predictive coding and active inference; Friston and Frith 2015.** Generalised synchrony between two agents with the same model. Here synchrony is one rest point among possibly many, with a stability condition at every speed and a test of whether he is the same kind of learner.
- **I-POMDPs, Bayesian theory of mind.** Nest beliefs. Here one level of the other's learning is carried, and deeper levels go to the misfit tilt.

**What I believe survives as new (narrowed):**
1. The (adapt) component of the commit's null, under comparison increments that do not need the other to be in her model (CL4 + CL5; Prop. M3).
2. The other's observation taken as her own self-view sample, with expected features, which turns CL4's predictable residual into a second-order one with a read (M2).
3. The dyad's stability for every speed matrix, with the self-term S read from the misfit, and the finding that the loop closes only through her policy's dependence on her belief, hence is need-coupled and zero at satiation for a habit that does not read him (M4(e)).
4. An actuator floor as body physics that serves exploration and identification at once, under every K4 reading (M5).

---

## 10. Constants

| Constant | Kind | Note |
|---|---|---|
| q_c, σ²_c, Δ of Φ_c, Q^ϑ_c, ω_c | learned blocks | tied to her own values under σ_P with learned widths |
| d_ϑ | structural (argued, CL4 §7) | top directions of her displayed features' covariance |
| Σ_♭, β_♭ | **structural, innate body constants** | the actuator floor; set with the face and voice plant (Principle 8, S4), like the sensors' ρ_c. Not chosen here. Too small slows identification (M5(a), M6(b)); too large is visible jitter |
| K (moment lags) | structural (cost) | follows the learned 1/a |
| memory grid for (adapt) | hyperparameter of the test's computation | power only |
| bets λ_s range, c_max | hyperparameters of learning (CL5) | validity holds for any predictable bet in range |
| level-2 truncation | structural (argued) | now in the misspecification group |
| d_H, d_M in the certificate | not constants | free scalars of a read (an LMI's variables) |

---

## 11. Checks run (/tmp/claude-0/cm4/checks.py; equations only)

| Id | What | Result |
|---|---|---|
| K1 | roots of λ² + λ(a + e) + e(a − μ) over e ∈ [10⁻⁴, 10⁴] against Re μ < a − (Im μ)²/(4a), a = 1 − s | 0 mismatches in 2981 random (s, μ) away from the boundary; (s, μ) = (0.4, 0.3 + 0.9i) and (0, 0.2 + 1.9i) unstable at e = a, stable at e = 10⁻³ and 10³ |
| K2 | CCL1 K1b reproduced as a determinant crossing | μ = 0.5: s = 0 eigenvalues −0.29, −1.71; s = 0.6 +0.068 (det −0.1); s = 1.2 +0.527 (det −0.7); with s = 1.2 and μ = −1 (det > 0) stable iff e > s − 1 (e = 0.1 no; 0.3, 1 yes) |
| K3 | block-diagonal certificate D G + GᵀD ≺ 0 against random block-SPD speeds | 389 certified 6 × 6 G × 50 speeds: 0 unstable |
| K3b | antisymmetric coupling A = −Bᵀ, S = ½I, ‖A‖ ~ 30 | max eigenvalue of the symmetric part = −1.0 (certified at any coupling size) |
| K4 | one-sided relaxation with a constant floor information i_♭ | stationary concentration 5.4 = ν⁰ + i_♭/(hq) |
| K5 | (from CL4's C1, not re-run) conditioning against aK | 6.8e-3, 2.0e-2, 3.2e-2 at a = 0.01, K = 10, 30, 300 |

---

## 12. Failure modes (weakest first)

1. **Weakest: the stability analysis is local and in mean flow.** M4 is a statement at a rest point, in two-timescale averaging, with Fisher whitening at that point. Far from rest, early in life, or with the beam's index switching, it says nothing. M4(g)'s boundedness is an argument, not a theorem. Its certificate is sufficient, not necessary, beyond the scalar case.
2. **Calibration of her posterior of his fast state.** M2(b) needs q(m_c | 𝓕) to be the true conditional. Where her filter of him is miscalibrated, the residual returns at first order. The read r_c then understates it, and attribution can err while validity (M3) still holds.
3. **The floor's size is not derived.** It is a body constant. Too small gives slow off-path refresh. No size yields a guarantee in finite time.
4. **Misspecification lock-in remains** (M5(c)). Which uniformly strict Berk–Nash point she reaches is decided by early history and her priors.
5. **Matched-rate cycles are representable but not prevented.** That is intended (a read, not a target), but a dyad can live in a cycle of mutual expectation.
6. **Cost** scales with copies × d_ϑ·d_◁ and the expected-feature pass.

---

## 13. Sources
- Arrow, K. J. and McManus, M. (1958). A note on dynamic stability. Econometrica 26(3):448–454 (record).
- Casasanta, J.-P. and Simpson-Porco, J. W. A Lyapunov characterization of robust D-stability. arXiv 2603.13608 (HTML read).
- Camerer, C. F., Ho, T.-H. and Chong, J.-K. (2002). Sophisticated EWA learning and strategic teaching in repeated games. J. Econ. Theory 104(1):137–188 (record and abstract).
- Fiez, T. and Ratliff, L. J. (2021). Gradient descent-ascent provably converges to strict local minmax equilibria with a finite timescale separation. ICLR; arXiv 2009.14820 (abstract).
- Foerster, J. et al. (2018). Learning with opponent-learning awareness. AAMAS; arXiv 1709.04326 (abstract).
- Fudenberg, D., Lanzani, G. and Strack, P. (2021). Limit points of endogenous misspecified learning. Econometrica 89(3):1065–1098 (abstract via MIT and NSF records).
- From prior reading: Esponda and Pouzo 2016; Fudenberg and Kreps 1993; Nachbar 1997, 2005; Kalai and Lehrer 1993; Chasnov et al. 2019; Mazumdar, Ratliff and Sastry 2020; Rosen 1965; Enthoven and Arrow 1956; Metzler 1945; Nikolaidis, Hsu and Srinivasa 2017; Lu et al. 2022; Choe and Ramdas 2024; Faisal, Selen and Wolpert 2008; Wu et al. 2014; Borkar 1997.
- Repository: CL3, CL4, CL5, CL6 and critiques CCL1–CCL3 (round CL).
