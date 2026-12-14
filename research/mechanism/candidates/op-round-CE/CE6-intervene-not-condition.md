# CE6: Intervene, do not condition. The causal act of the item-bank filter family, defined once as a predict under a changed command mechanism

Designer CE6, round CE (core operation; deepening round), 2026-12-14. Slot: **derivation only, across the family** (00-brief.md, CE6 row). This file adds no state. It defines how her act is computed and how her own output is treated in the write, for any member of the family that CE1–CE5 instantiate. It then derives what follows.

**Binding sources read.** 00-brief.md of round CE; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles). Round CD: CD1, CD2, CD3 and CD5 in full where they define the act, the write and the reads; CD4's act (§2.8, §12); the act-related parts of CD6. All three critiques: critic-CCD3.md (S1 on CD1, CD3 and CD5; m1 and m4 on CD2; m5 on CD1; §8.1; the slot table), critic-CCD1.md (m2 on CD1's horizon term; m2 on CD5's lifetime value), critic-CCD2.md (what survives as new in each act).

**Primary sources read for this slot** (in the original where marked; the rest from prior reading, cited by standard reference):
- Friston, FitzGerald, Rigoli, Schwartenbeck and Pezzulo 2017, *Active inference: a process theory*, Neural Computation 29(1):1–49. **Read in the original** (eqs 2.1–2.7): the policy prior P(π) = σ(−γ·G(π)) (2.1); transitions indexed by action, P(s_{t+1} | s_t, π) = Cat(B(u = π(t))); action as the reflex u_t = argmin_u E_Q D[P(o_{t+1} | s_{t+1}) ‖ R(o_{t+1} | s_t, u)] on the Bayesian-model-averaged prediction (2.3); expected free energy G(π, τ) = D[Q(o_τ | π) ‖ P(o_τ)] + E_Q̃ H[P(o_τ | s_τ)] (2.5, 2.6, "risk" plus "ambiguity", equivalently "(−ve) epistemic value" plus "extrinsic value"); the policy posterior π = σ(−F − γ·G) (2.7). The habit prior ln E is in the companion paper (Friston et al. 2016, *Active inference and learning*), which the 2017 text names for "the emergence of habits as a natural consequence of observing one's own behavior".
- Ortega, Kunesch, Delétang, Genewein, Grau-Moya, Veness, … Hutter, de Freitas, Legg 2021, *Shaking the foundations: delusions in sequence models for interaction and control*, arXiv:2110.10819 (abstract and conclusion confirmed): sequence models that condition on their own actions fall into "self-delusions" whenever latent confounders are present; treating actions as causal interventions removes them; without confounders conditioning does no harm. Ortega and Braun 2010 (JAIR), the Bayesian control rule, is the earlier statement of the same principle.
- Meek and Glymour 1994, *Conditioning and intervening*, BJPS 45(4):1001–1021 (bibliographic record confirmed): the causal/evidential dispute about Newcomb-type problems is the difference between conditioning on an act and intervening to bring it about.
- Millidge, Tschantz and Buckley 2021, *Whence the expected free energy?*, Neural Computation 33(2):447–482 (record confirmed): G is not the expected variational free energy, and its epistemic term comes from how G is defined.
- From prior reading: Pearl, *Causality* (2nd ed. 2009), ch. 3 (do-operator, back-door criterion, Thm 3.3.2) and §4.1 (acts against Newcomb-type reasoning); Dawid 2002 and 2021 (regime indicators: an intervention on a mechanism); Correa and Bareinboim 2020 (σ-calculus for stochastic interventions); Jeffrey 1965 (evidential expected value); Gibbard and Harper 1978 and Lewis 1981 (causal decision theory; Lewis's dependency-hypothesis partition); Eells 1982 (the "tickle" defence); Levine 2018, arXiv:1805.00909 (control as inference and its optimism, repaired by holding the dynamics fixed); Attias 2003; Toussaint 2009; Todorov 2009 (linearly solvable control: the optimal policy is the passive dynamics tilted by a desirability); Rawlik, Toussaint and Vijayakumar 2012; Haarnoja et al. 2018 (soft policy improvement, Lemma 2); Whittle 1981 and Jacobson 1973 (risk-sensitive control); Strotz 1956 (time inconsistency of non-exponential discounting); Plummer 2015 (cuts in Bayesian graphical models; modular inference); Adams, Shipp and Friston 2013 (*Predictions not commands*); Paster, McIlraith and Ba 2022 (return-conditioned sequence models fail in stochastic environments).

**No validation was run.** No simulation, scripted partner, gate or benchmark. The only computations are seven identity checks K1–K7 (§11) in /tmp/claude-0/ce6/checks.py. Each checks one equation or one counterexample.

**Independence.** I read no other round-CE design. CE1–CE5 are specialised from their parents and from the brief's description of each slot (§3). Where a CE designer chose differently, the contract in §1 says what the choice must satisfy.

---

## 0. The operation in one paragraph

Every member of the family is a filter with two halves: a **predict**, which pushes her belief through a learned law of change that takes context and command as inputs, and an **update**, which conditions the belief on a presentation. The act is defined once: **an intervention is a predict, and a conditioning is an update.** Her candidate command u enters only the predict, as the input that replaces her habitual command mechanism for a committed stretch. Her belief at the moment of choosing is never conditioned on u. The act is scored by the **expected** need cost of her body over a normalised horizon of that interventional prediction. It is drawn from her habit tilted by that score:

  p*_t(u) ∝ π_hab(u | S_t) · exp(−𝒥_t(u)),  𝒥_t(u) = ∫ ν_{s,λ_c}(dτ) E_{q_t ∘ 𝒫^{do(u)}_τ}[ ½(b − b*)ᵀ Ω_t (b − b*) ].   (Act)

The same principle governs the write. Every coordinate whose value is computed from her own state (her efference: face, voice and timing commands, and her own words) is **cut** from every likelihood that moves her belief about causes. It enters the law of change as a known input, and her habit statistics as a regression target. That is all. At satiation (Ω_t = 0) the act is her habit exactly. Where her command has no effect on the law, the act is her habit exactly, whatever the deficit. Her belief can move only through what the world returns.

---

## 0.1 Objection ledger (every serious objection against the parents' acts)

| Critic, objection | Answer here |
|---|---|
| CCD3 S1 on CD1: the act is evidential (E2): under a deficit she shows the face of the relieved state | Repaired by definition (§2): u enters predict only, and her y-content is a habit prior only. Prop. 2 states the evidential failure as a theorem: the evidential score minus the causal score is a covariance under her belief, Cov_q(ℓ_u, V_u)/E_q ℓ_u, with E2 as its example (K1, K2) |
| CCD3 S1 on CD3: the likelihood route L̃_j(P^a(ŷ)) is evidential beside the causal opportunity route | Repaired: the opportunity route is kept as the u-path of CE1's chain (§3.1). The likelihood route is removed |
| CCD3 S1 on CD5 and E3: the act is evidential and extensive; it can be "relieved" by holding less | Repaired (§3.5): the efference is a drive in the free generator, not an arrival. The score is a cost on the predicted body law, not on mass. Prop. 5(d): the act cannot lower its score by changing her belief |
| CCD3 m1 on CD2: the act picks its law by r^Ω, the optimism of control as inference | Repaired (§3.3): costs are averaged under r. Commitment is kept, because the mixture that is tilted is over her **options** (habit components), not over **world states** (laws). Prop. 2(b) shows the r^Ω tilt is the Jensen gap of the control-as-inference score |
| CCD3 m5 on CD1: the need-tilted read is a "what would relieve" read, not a belief | Agreed and made exact: Prop. 2(b) identifies that tilt as q·e^{−V}. The act uses q. The tilted read may stay as a read-out input and is labelled as such (§7.2) |
| CCD3 m4 on CD1, m3 on CD2: need-tilted acts become habit | Not a defect of the act. §7.3 states both available writes (plain; importance-weighted to "what she does at satiation") and decides neither |
| CCD3 C3 (boundedness for horizon acts on bond-type coordinates) | Prop. 5: the whitened pull is at most ½‖Ω^{1/2}(b* − β̂)‖ whatever her leverage (K3, K7). The cost rises past the set point, so overshoot is never rewarded. The horizon is a probability measure, so the score is at most the worst predicted cost |
| CCD3 §8.1: the evidence/act split closes the write but not the act's score | Both are closed here by one rule, with a reason that names no channel: a coordinate computed from her state carries no evidence about causes beyond her history (Prop. 3) |
| CCD1 m2 on CD1: the latent term of the horizon act omits the item's survival | Gone by construction: the horizon body is the family's own interventional predictive, in which ending is a transition like any other (§2.3) |
| CCD1 m2 on CD5: the lifetime value scales with Kramers times | Gone: the occupation measure ν is normalised (§2.3), so no barrier height can rescale the need against habit |
| CD4 §12: γ "cannot be made learned without an outcome objective" (a debt) | Replaced by the calibrated horizon rate s_k: it is fitted by the likelihood of her realised discounted body under her own horizon predictive (CD1's rule), which is predictive, not an outcome objective (§6) |
| Not raised by the critics, found here: (i) a one-tick intervention at 10 Hz has a pull of order h and vanishes in the continuous limit; (ii) her efference written as evidence is a self-confirming loop that earns certainty from her own output, even with a causal act (K6) | (i) The intervention is on the command mechanism for a committed stretch at a learned rate λ_c (§2.2, Prop. 7, K4). (ii) The cut (§2.5, Prop. 6(b)) |

---

## 1. The family contract (what each member supplies; no new state)

A member of the family (CE1–CE5) supplies the following. All of them already exist in the parents.

| Object | Space | Supplied by |
|---|---|---|
| hidden configuration x | 𝒳: assignments or chain state J, contributions θ, latents z, existence and clocks; or laws K_j; or transport frames; or a labelled set of causes | the member's generative model |
| belief state S_t | the member's stored statistics; it defines q_t(x) = q(x \| S_t) | the member's state |
| context c_t | felt context, as in each parent | the member |
| her command u_t | Y ⊂ R^{n_a}, compact (the face's and voice's innate limits), in the learned command lift ψ(u) | innate box; lift learned |
| law of change | 𝒯_θ(dx′ \| x, c, u; Δ), equivalently a generator 𝒢_θ(c, u) on functions of x | the member's predict |
| observation law | 𝒪_θ(o \| x, c) on the **non-efference** coordinates 𝒱 ∖ 𝒱_u | the member's update |
| body read | the predictive law of the body block 𝒱_b at any horizon | the member's reads |
| habit read | π_hab(u \| S_t), a density on Y computed from S_t | CE1: y-content of items; CE3: habit MNIW; CE4: q_θ(a \| r_k); CE5: the output channel's predictive |
| need precision | Ω_t = diag g_k(\|δ_{k,t}\|/σ_k), g_k learned, monotone, g_k(0) = 0 | CC2/CD1/CD2 |
| set points, spreads | b*, σ_k | innate (Principle 6) |

**Predict and update, as operators.** Write 𝒫^{u}_Δ for the member's predict over a world increment Δ with the command input held at u, and 𝒫^{hab}_Δ for the same predict with the command drawn from the habit mechanism, u ~ π_hab(· | S) at each instant along the way. Write 𝒰_P for the update with presentation P. Every member's tick is S_{t+1} = 𝒰_{P^s_{t+1}} ∘ 𝒫^{u_t}_h(S_t).

**Two requirements on the law** (obligations on CE1–CE5; §3 checks each parent form):
- **(L1) u is an argument of the law, and only of the law.** Every factor of 𝒯_θ may depend on u. No factor of 𝒪_θ, and no key likelihood, may take u or a function of u as an observed variable.
- **(L2) Every factor in which u appears conditions on the current configuration x_t,** directly or through a context that carries a sufficient statistic of her history. This is the back-door condition of Prop. 4. Chains, IMM laws, transports and intensity generators satisfy it as written. An i.i.d. gate π(J | c) satisfies it only through what c carries about the present belief (§3.1).

---

## 2. The definition

### 2.1 Intervention on the command mechanism

In the generative model her command has a mechanism: in her lived history, u_t is produced from her state. The intervention σ(u, T_c) replaces that mechanism, in the sense of Pearl's do-operator applied to a mechanism (Dawid's regime indicator; Correa and Bareinboim's stochastic intervention):

  for 0 ≤ τ < T_c: u_{t+τ} = u (held, in lift coordinates); for τ ≥ T_c: u_{t+τ} ~ π_hab(· | S_{t+τ});  T_c ~ Exp(λ_c).   (I)

Nothing else is changed. In particular, the belief S_t is not updated by u, and the habit mechanism is not altered after the commitment ends.

**Why the mechanism and not one tick.** A do on a single tick of length h moves the law by O(h). A deviation chosen against an O(h) effect is itself O(h), so its integrated effect over a second is O(h) and vanishes as ticks shorten (Prop. 7). A held command is the smallest change that keeps the act meaningful at any tick rate. The command is re-chosen every tick (receding horizon), so the hold is an assumption of the score, not a constraint on what she does.

### 2.2 The interventional prediction and its occupation measure

For a member whose predict is a Markov generator on x (all five; for CE3 and CE4 it is the item's law lifted to its moments), let 𝒢_u be the generator with command held at u and 𝒢_0 the generator under the habit mechanism (for linear-Gaussian laws, CD2's habit-frozen K̄_j). With a horizon rate s > 0, the normalised discounted occupation of the two-phase process (I) is

  ν_{s,λ_c}(u) = s (sI + λ_c I − 𝒢_u)^{−1} [ I + λ_c (sI − 𝒢_0)^{−1} ].   (O)

- Phase 1 is killed at rate λ_c, and from its end phase 2 runs under habit. Row sums are 1, so ν is a probability measure on future configurations for every u, s and λ_c (K4: row sums 1 to 10⁻¹⁵, all entries ≥ 0).
- **λ_c → 0** gives s(sI − 𝒢_u)^{−1}: the held resolvent, which is CD3's R_s(ŷ).
- **λ_c → ∞** gives s(sI − 𝒢_0)^{−1}: the habit resolvent, in which the act has no effect (K4: both limits to 10⁻¹⁰).
- For members whose horizon reads are subordinated functional calculus (CE3: f_μ(K) = ∫K^τ μ(dτ)), phase 2 is f_μ of the habit law, and the formula holds with μ = Exp(s). §5.4 says why the act keeps the exponential member.

### 2.3 The score

The deficit cost is c_t(b) = ½ (b − b*)ᵀ Ω_t (b − b*). The act score of a held command u is its expected value under the interventional prediction:

  𝒥_t(u) = Σ_k E_{x_t ~ q_t} E_{x′ ~ ν_{s_k,λ_c}(u)(x_t, ·)} E[ c_{t,k}(b_k) | x′ ],   (J)

one horizon rate s_k per body coordinate k (CD1's learned rates). Inside the inner expectation, b_k is drawn from the member's body read at configuration x′. So with m_k(x′) and v_k(x′) the body mean and variance there,

  E[c_{t,k} | x′] = ½ Ω_{t,kk} [ (m_k(x′) − b*_k)² + v_k(x′) ].

Three things matter here:
- **x_t is drawn from q_t, not from q_t(· | u).** That is the intervention.
- **The outer operation is an expectation, not −log E exp(−·).** That is risk neutrality (§5.3).
- **Ending, recruitment, births and drift are inside ν,** because they are transitions of x. An item that ends within the horizon stops contributing through the same law that ends it (CCD1 m2 on CD1).

### 2.4 The act distribution

  p*_t = argmin_{p on Y} E_p[𝒥_t] + KL(p ‖ π_hab(· | S_t))  ⇒  p*_t(u) ∝ π_hab(u | S_t) exp(−𝒥_t(u)).   (Act)

(Gibbs' variational principle.) Her emitted command is one draw from p*_t, projected onto Y. p*_t is well-defined: 𝒥_t ≥ 0 and, by Prop. 5(c), 𝒥_t ≤ C̄_t < ∞, so the normaliser lies in [e^{−C̄_t}, 1].

- **When π_hab is a mixture** Σ_j w_j π_j, p*_t is the mixture Σ_j w_j Z_j p*_j / Σ_j w_j Z_j, with p*_j ∝ π_j e^{−𝒥_t} and Z_j = ∫π_j e^{−𝒥_t}.
- The draw commits to one component (CD2's Prop. A(c), kept).
- The tilt w_j → w_j Z_j is a tilt over **her options**, which she controls. It is not a tilt over world states, which she does not control (§5.2).

### 2.5 The cut write

Let 𝒱_u be the set of coordinates whose values are computed from her state S_t (with randomness independent of the world): the efference copies of her face, voice and timing commands, and the feature stream of her own words. For every member, in every update 𝒰_P:
- **(C1)** the likelihood weight of 𝒱_u is 0 in every factor that sets the posterior over x. That covers assignment and beam scores, chain messages, existence and clock tests, intensity updates, births, key likelihoods and volatility informations;
- **(C2)** u_t enters 𝒯_θ as the observed input of the transition t → t + 1 (the regressor of CE3's law, the drive of CE4's transport and CE5's generator, the context of CE1's gate and chain opportunities);
- **(C3)** the habit statistics are updated with u_t as the target, under the responsibilities from (C1). For example, CE1's items' 𝒱_y content: Λ_Cc += Σ_J q^{cut}(J) W_Jc^{−1} 1 1ᵀ for c ∈ 𝒱_y.

This is Plummer's cut: the posterior over x is computed without the habit module's likelihood, and the habit module is fitted given that posterior. Prop. 3 shows that it is not an approximation. It is the exact posterior of the model whose graph matches how u is produced.

**Offline.** In recorded data the coordinates later used as her output hold another person's face and voice, which that person's state caused. There they are evidence. Train the update on both settings, with a fraction of offline ticks presented with 𝒱_y cut (a learning hyperparameter), so that the live E-step without her own output coordinates is in distribution. In CD1's per-block triple (ω, χ, σ) this is one more setting of an existing switch: likelihood 0, target 1.

---

## 3. CE1–CE5 as special cases

Each line gives the member's u-path (what (I) changes), its habit read, and what the cut removes. No line adds a state variable.

### 3.1 CE1 (factorial ordered filter; CD1 + CD3)

- **u-path.** u enters the next context c_{t+1}(u) and through it:
  - the gate query (π(J | c));
  - the chain's destination opportunities ϖ_j(c(u)) in Γ;
  - the learned clock exposures ϖ^k(c(u));
  - the latent drive B(c(u)).
  
  This is CD3's opportunity route, generalised to every context-dependent factor of the transition.
- **Score.** Under (O), with α_t the current message per head (not conditioned on u): 𝒥_t(u) = Σ_k ½Ω_kk Σ_h [α_t ν_{s_k,λ_c}(u)] · C_{h,k}, where C_{h,k} collects each item's (m − b*)² and variance terms. For additive heads, the cross terms 2(m_h − ·)Ω(m_{h′} − ·) of the squared sum are the need's pairwise inhibition that CD1 introduced ("no double relief"). They now follow from the quadratic of the sum instead of being stated.
  - When the heads' predicted chains are independent given S_t, 𝒥 is exact in O(H·N·k_nb) per command, with no beam over tuples. When a layer-2 gate depends on layer-1 assignments, the expectation runs over the beam, still linear in its weights.
- **Habit read.** π_hab(u | S_t) = Σ_J q_t(J) 𝒩(u; m_{J,y}, W_{J,y} + s_{J,y}): the y-content of the active tuples, read, never scored as evidence.
- **Cut.** 𝒱_y leaves the tuple scores (E) and the beam (C1). Write keys and query keys are computed from c^w with u masked wherever a key is scored as content (L1). u may enter the *query* of the gate and the opportunity weights, which are transition factors.
- **(L2) for the i.i.d. gate.** At layers where the gate does not condition on J_{t−1}, it satisfies (L2) only through ρ_{t−1} in c_t. The chain layers satisfy it as written. Recommendation to CE1: let u enter only chain-transition factors, not the i.i.d. gate.

### 3.2 CE2 (random clock as the time layer)

CE2 has no act of its own. The contract asks two things of it:
- **u-path:** u may enter the clock exposures ϖ^k(c(u)) as an input. It does not enter the per-stretch speed's law unless CE2 makes the speed depend on context; if it does, u is an input there too.
- **Cut:** the efference has likelihood 0 in the shared activity and in the speed's posterior. This is the same mask as CE2's K4 mask, for the same reason: no evidence about how fast time ran may come from what she herself did.

During off-intervals she issues no commands, so the off-interval intensities at `own.time` are untouched by the act.

### 3.3 CE3 (laws as item content under order; CD2 under CD3)

- **u-path:** the bilinear law K_j(ψ(u)) ū, together with the chain's opportunity route.
- **Score**, linear-Gaussian with the habit-frozen K̄_{j,0} for phase 2: for law j, β_j(u) is the Π_b row of the occupation (O) applied to [ū_t; 0]. Linearised at the habit mode â_j, it is β_j(u) ≈ β_j(â_j) + J_j(u − â_j), with

  J_j = s Π_b (sI + λ_c I − 𝒦_{j,â})^{−1} (∂𝒦_j/∂u) (sI + λ_c I − 𝒦_{j,â})^{−1} [I + λ_c (sI − 𝒦_{j,0})^{−1}] [ū_t; 0]

  (the resolvent derivative; 𝒦 is CD2's two-block operator in generator form).
- **Act, with the belief-averaged cost.** 𝒥(u) = Σ_k r_k 𝒥_k(u), with r the law responsibilities, **not r^Ω**. The habit mixture is Σ_j r_j 𝒩(â_j, Σ^a_j). Each component of p* is Gaussian:

  a*_j = â_j + (Σ^a_j{}^{−1} + J̄ᵀΩJ̄)^{−1} J̄ᵀΩ (b* − β̄(â_j)),  with β̄ = Σ_k r_k β_k and J̄ = Σ_k r_k J_k,   (Act-3)

  with component weight ∝ r_j |I + ΩJ̄Σ^a_jJ̄ᵀ|^{−1/2} exp(−½ r̂_jᵀ(Ω^{−1} + J̄Σ^a_jJ̄ᵀ)^{−1} r̂_j), where r̂_j = b* − β̄(â_j). The variance terms of 𝒥 enter only through their u-dependence, dropped at this order.
  - This is CD2's (Act) with two changes: the costs are averaged over which law holds, and the mixture is drawn over her habit modes.
  - If one law dominates r, it reduces to CD2's per-law act.
- **Cut:** the habit MNIW's likelihood leaves the law responsibilities (E). It is written from u_t under the cut responsibilities (C3). The law's regressor x_t = ψ(u_t) ⊗ ū_t is (C2).

### 3.4 CE4 (estimated transport)

- **u-path:** her own-segment increments drive the transport, as in CD4 (2.4).
- **Score:** CD4's E_Θ‖g(δ̂)‖² already includes the epistemic tangent term tr(J_g V^{epi} J_gᵀ), so it is the expected-cost form of (J). The change is the horizon: the innate γ^t weights become the normalised occupation (O) at the calibrated rate s_k. This removes the debt CD4 named.
- **Cut:** the own-channel increments are transport drives (C2), never a lived write's evidence about the other channels' frames. CE4's scratch self-read is a read and stays one.

### 3.5 CE5 (labelled multi-Bernoulli causes joined with CD1's items)

- **u-path:** u is a drive in each component's motion law. It can also enter the survival probability p_S(x, c(u)) and the birth intensity, through context.
- **Score:** on the predicted body channel's law, linear in the PMBM's hypothesis weights.
- **Cut:** the efference is never an arrival. CD5's ⟨v_t, 𝒜_o[y]μ − μ⟩ is replaced by (J). That term scored the change her own efference would make to her *belief* (E3).
- **Consequence:** under (J), removing a cause from her belief changes nothing in the score. An act can lower the score only by changing, through the law, the world's causes that her body reading depends on (Prop. 5(d)).

### 3.6 The parents' acts as members of one family of scores

Every act in round CD is a point in the two-parameter family

  S_{κ,η}(u) = −(1/η) log E_{x ~ q_t^{(κ,u)}} E_{ν(u)}[ e^{−η c_t} ],  q_t^{(κ,u)}(x) ∝ q_t(x) ℓ_u(x)^κ,

where ℓ_u(x) is the likelihood her generative model gives to u as an emission of x (her self-model), κ ∈ {0, 1} is evidential weight, and η ∈ (0, 1] is the control-as-inference risk parameter (η → 0 is the expectation).

| Parent act | κ | η | causal u-path |
|---|---|---|---|
| CD1 (Act) | 1 | 1 (the −log Σ form) | none |
| CD3 (A) | 1 | 1 | opportunity (kept) |
| CD5 (𝒮) | 1 (efference as arrival) | 0, on mass | through drive F^nc only |
| CD2 (Act) with r^Ω | 0 | 1 over laws, 0 within a law | bilinear law |
| CD4 | 0 | 0 | transport |
| **CE6 (J)** | **0** | **0** | **every factor of 𝒯_θ** |

---

## 4. Derivations

### 4.1 Satiation and null effect

**Proposition 1.**
- (a) **Satiation.** If Ω_t = 0, then 𝒥_t ≡ 0 and p*_t = π_hab(· | S_t) exactly, for every member, every λ_c and every s.
- (b) **Null effect.** If 𝒢_u does not depend on u on the support of q_t (her command has no effect on the law), then ν(u) = ν(u′) for all u, u′; 𝒥_t is constant; and p*_t = π_hab exactly, whatever Ω_t.
- (c) **Neither holds for κ = 1.** For the evidential score, (b) fails whenever ℓ_u varies over x and the cost varies over x (Prop. 2).

*Argument.* (a) c_t ≡ 0. (b) (O) depends on u only through 𝒢_u, and the constant cancels in (Act). (c) is Prop. 2 with a zero causal term. ∎

(a) is IS-9 and Principle 6. (b) is the property CCD3 asked of CE1 ("the act's pull vanishes when ŷ has no effect on the next tuple law"), here for the whole family. *Illustration only, not a part:* a deficit she cannot affect pulls no act. A deficit that her lived history shows her own outputs reduce pulls the outputs that, by that history, reduce it.

### 4.2 The evidential act as a theorem, and the optimism of control as inference

**Proposition 2.** Let V_u(x) = E_{ν(u)}[c_t | x] be the cost-to-go from configuration x under the intervention, and ℓ_u(x) her self-model's likelihood of u at x.
- (a) **Evidential bias.** With η → 0,

    S_{1,0}(u) − 𝒥_t(u) = Cov_{q_t}(ℓ_u, V_u) / E_{q_t}[ℓ_u].

  The evidential and causal scores of u differ exactly when, under her present belief, the configurations that would emit u differ in their cost-to-go. The difference is zero for every u iff one of these holds on the support of q_t: q_t is a point mass; ℓ_u(x) does not depend on x; V_u(x) does not depend on x; or the two are uncorrelated.
- (b) **Optimism.** For κ = 0 and η > 0,

    S_{0,η}(u) = 𝒥_t(u) − Gap_η(u),  Gap_η = E_q V_u + (1/η) log E_q E_ν e^{−η c} ≥ 0,

  and the minimiser of S_{0,η} is the minimiser of 𝒥 under the tilted belief q^{η} ∝ q · E_ν e^{−ηc}. The gap is zero iff the cost is almost surely constant under q ⊗ ν(u). CD2's r^Ω is q^{η=1} on laws (CCD3 m1). CD1's need-tilted read is q^{η=1} on tuples (CCD3 m5).
- (c) **Example (CCD3 E2).** Two tuples with prior (0.9, 0.1), habit faces (−1, +1) with unit spread, horizon bodies (2, 0), b* = 0, and no u-path. The causal act is the habit mode, −0.97, at every g. The evidential score with the habit prior moves the act to −0.89 at g = 1 and to +2.07 at g = 3. CD1's control-as-inference form moves it to −0.61 at g = 1 and +0.99 at g = 3 (K1). The covariance identity holds to 4·10⁻¹⁶ (K2).

*Argument.* (a) S_{1,0} = E_q[ℓV]/E_q[ℓ], and 𝒥 = E_q[V], since ν depends on u but not on the belief. (b) Jensen's inequality on log E e^{X}; the minimiser follows by writing E_q E_ν e^{−ηc} = E_q e^{log E_ν e^{−ηc}}. ∎

**What (b) says about control as inference.** CD1's and CD3's −log Σ_J forms are exact planning-as-inference with an "optimality" observation (Attias 2003; Toussaint 2009). Levine (2018, §2.4–2.5) shows that exact inference in that model tilts the posterior over the dynamics. The repair is to hold the dynamics at the true law and optimise variationally, which yields an expected-reward objective with an entropy term. (Act) is that repaired form. Its "entropy" is the KL to her habit, and its dynamics are her belief and her law, held fixed.

### 4.3 Why the cut is exact, and when evidential and causal coincide

**Proposition 3 (the tickle, made formal).**
- (a) If u_t = A(S_t, ξ_t), with ξ_t independent of the world, then u_t ⊥ x_s | D_t for every s, where D_t is her history (S_t is a function of D_t).
- (b) Under the **correct self-model**, in which u_t's parents are (D_t, ξ_t), the evidential score equals the causal score: κ = 1 and κ = 0 coincide (Eells's tickle defence; Meek and Glymour's reading of it).
- (c) The cut (C1)–(C3) is the exact posterior of the model with the correct self-model:
  - the habit module p(u | features of D, φ_hab) is a regression on the filter's own features;
  - x is conditioned on D alone;
  - φ_hab's posterior given the cut responsibilities is the conjugate regression update.
- (d) **What the self-model learned from recorded people gets wrong.** There the output coordinates were emitted by the person's state, which her model represents as x. Under that self-model ℓ_u(x) varies with x, so Prop. 2(a) bites. The cut replaces that self-model by the true one *for her own output*, and only there.

*Argument.* (a) Conditioning on D_t blocks every path into u_t except ξ_t. (b) With the correct self-model, ℓ_u(x) = p(u | D_t) does not depend on x, so the covariance in Prop. 2(a) is 0. (c) In the true graph, u has no child among the evidence coordinates except through the transition, so its likelihood factor is constant in x. The remaining factorisation is the modular posterior (Plummer 2015). (d) restates Prop. 2(a). ∎

So the evidential defect does not come from the act's formula alone. It comes from her model of her own output, learned where outputs were caused by states. Ortega et al. (2021) found the same in sequence models: self-delusion arises from confounders in the data the model was trained on. Without confounders, conditioning on one's own actions does no harm.

The rule that decides which coordinates are cut names no channel. **A coordinate is cut iff it is computed from her state.** Her face is cut, his face is not. His face is caused by a state that her model infers, so conditioning on it is perception. That is exactly what the self-read does (CD1 §3.7, CD3's self-read message), and it stays.

### 4.4 Identification: when learning her output's effect from living is causal

**Proposition 4.** Let the member's law satisfy (L1)–(L2). Suppose:
- (i) her lived commands are produced as in Prop. 3(a);
- (ii) her generative model is Markov in x, so that x_{t+1} ⊥ (x_{<t}, o_{≤t}) | (x_t, u_t);
- (iii) positivity: π_hab and the act's draw have full support on Y, which holds for the Gaussian habit components restricted to Y.

Then:
- (a) p(x_{t+1} | x_t, u_t) = p(x_{t+1} | x_t, do(u_t)). The member's own two-slice M-step for the u-path, the regression of x_{t+1} on (x_t, u_t) under ξ_t(x_t, x_{t+1}), is consistent for the interventional law.
- (b) The exact back-door set is D_t, her own history ("her own state as the adjustment", CCD3). x_t, or S_t standing in for it, suffices under (ii).
- (c) **Offline recordings of other people violate (i).** There the output was caused by the recorded person's state, which is not in D_t. A u-path fitted offline therefore estimates p(x′ | x, u) under confounding. Its bias in the act is Prop. 2(a)'s covariance, taken over the recorded person's unobserved state.
- (d) **Under misspecification of (ii),** where S_t is not sufficient for D_t with respect to x_{t+1}, the u-path fitted on S_t carries residual confounding. Its size is the covariance, given S_t, between u_t and the part of D_t that S_t drops.

*Argument.* (a) Back-door criterion with Z = x_t (Pearl 2009, Thm 3.3.2). Every back-door path from u_t to x_{t+1} runs through D_t into x_{≤t} and o_{≤t}. Under (ii) these reach x_{t+1} only through x_t, which blocks them. The M-step regresses on q(x_t | D) and u_t, both D-measurable, so it adds no confounding. (b) By (a) of Prop. 3. (c) and (d) restate Prop. 2(a) with the confounder made explicit. ∎

**Structural consequence: the innate prior on the u-path.** The u-columns of every innate law prior (CE3's M_0, CE1's gate and opportunity maps, CE4's transport drives, CE5's drives) are set to **mean zero**, except the plant, the map from her command to her own efference features, which is given. Their precision λ_u is a hyperparameter of learning. The argument:
- no estimate available before living is unconfounded (c);
- a zero-mean prior makes the first act her habit (Prop. 1(b));
- the pull then grows only with lived, unconfounded evidence, at the rate the law's posterior earns it.

That is the long-term goal's "by living, starting from an innate body and reflexes". The alternative, an offline back-door-adjusted estimate as prior mean at tempered precision, carries bias (c) in the sign of the recorded people's reasons. I do not recommend it.

### 4.5 Boundedness (obligation C3)

**Proposition 5.**
- (a) **Bounded pull, whatever her leverage.** For the Gaussian form (Act-3), with whitened gain M = Σ_a^{1/2} J̄ᵀ Ω^{1/2},

    ‖Σ_a^{−1/2}(a* − â)‖ = ‖(I + MᵀM)^{−1}Mᵀ Ω^{1/2} r̂‖ ≤ ½ ‖Ω^{1/2} r̂‖ = (c_t(β̄(â)))^{1/2}/√2,

  because the singular values of (I + MᵀM)^{−1}Mᵀ are σ/(1 + σ²) ≤ ½ (K3: maximum 0.49998 over 2000 draws with gains from 10⁻² to 10²; K7). The act moves her command away from habit by at most a quantity set by the deficit alone. Large leverage over the body does not raise the bound.
- (b) **Divergence bound, general members.** KL(p*_t ‖ π_hab) ≤ E_{π_hab}[𝒥_t] − E_{p*_t}[𝒥_t] ≤ C̄_t. This follows from optimality against p = π_hab.
- (c) **Bounded score.** ν is a probability measure, so 𝒥_t(u) ≤ C̄_t := sup_{x′ ∈ supp} E[c_t | x′]. Body variables are physically bounded, so δ is bounded, so Ω is bounded and C̄_t < ∞. A lifetime-integrated value (CD5's v), by contrast, grows with expected residence times. Those are exponential in learned barriers (CCD1 m2 on CD5).
- (d) **No relief through belief.** 𝒥_t depends on u only through ν(u), a function of the law, and not through S_t. With (C1), S_{t+1} depends on u_t only through o_{t+1}, which the world returns, and through u_t's role as a known regressor. The act therefore cannot lower its score by changing what she believes. CD5's E3 (relief by "holding less") is excluded for every member.
- (e) **No reward for overshoot, and satiable on every coordinate.** c_t rises past b*. As δ_k → 0, g_k → 0, the pull on coordinate k vanishes ((a) with Ω_kk = 0), and the bound (a) goes to zero continuously.

**Bond-type coordinates.** Consider a body coordinate whose relief, in her lived law, runs through the other's channels (Principle 6's social-bonding need). By (a) and (e), the act's incentive to change his channels is the derivative of *her* deficit cost through her law. It is at most (2c_t)^{1/2}/2 in whitened units, and zero at satiation. Nothing in (J) scores his face, his voice or their magnitude. His channels enter only as mediators in a learned law, so a larger response from him is worth nothing beyond what moves her body toward its set point (L27's place, §8).

### 4.6 Stability when composed with the filter

**Proposition 6.**
- (a) **Invariants survive.** Every per-member guarantee that holds "for every θ and every input sequence in Y^ℕ" holds in closed loop, because the act only chooses an input from D_t. The guarantees:
  - CE1's Prop. 2 (predict never raises whitened precision);
  - CE3's Prop. G (Λ_0 ⪯ Λ⁻ ⪯ Λ, which holds for the command-modulated gate at every u);
  - CE4's invariant ball (with CCD1 m1's bounded lived write; u ∈ Y compact bounds every drive);
  - CE2's Lyapunov host contract.
  
  The obligation on members is **uniformity in u over Y**. For example, CE2's contract 𝒢Σ^∞ + Σ^∞𝒢ᵀ ⪯ 0 must hold for 𝒢_θ(c, u) at every u ∈ Y. For CE3, the contracted-spectrum projection is applied to K̄(ψ(u)) at each u it is used with. Y is compact, so these are finitely many conditions on a compact set.
- (b) **No self-confirming loop.** Under (C1), the information her belief gains from her own efference is zero per tick. Without the cut, even a causal act is fed back. Her habit face is the face of her current belief, and scoring it as evidence sharpens that belief with no world evidence. In a two-cause example with unit spreads, the belief in one cause goes from 0.6 to 1 − 10⁻⁶ in 20 silent ticks (K6). That breaks "certainty is only earned" (CD1 Prop. 2) through a route no parent listed. CD1 already masks her own voice echo (π_c = 0). The cut generalises that mask by its reason.
- (c) **In-model improvement over habit.** For a single exponential horizon (all s_k = s) and a member whose predict is exact for its model, at any λ_c ≥ 0, the soft policy-improvement lemma (Haarnoja et al. 2018, Lemma 2; Todorov 2009's tilt of the passive dynamics) gives 𝒥(p*) + KL(p* ‖ π_hab) ≤ 𝒥(π_hab). In her own model the act never expects a worse need cost than her habit.
  - With distinct s_k, or a Gamma horizon of shape > 1, the score is a non-exponential discount. Re-choosing every tick is then time-inconsistent (Strotz 1956). Each decision stays bounded by Prop. 5, but monotone improvement across decisions is not guaranteed. Stated, not repaired; §5.4 explains why (Act) keeps exponential members.
- (d) **Input-to-state stability for a member with a joint free energy (CE5).** Suppose the host's Lyapunov function Φ (on the state actually run; CE5's obligation) satisfies dΦ/dτ ≤ −𝔇 with dissipation 𝔇. Suppose the act adds a drive bounded by a (Y compact), and that the reference measure satisfies a log-Sobolev inequality, 𝔇 ≥ 2κΦ. Then dΦ/dτ ≤ −𝔇 + a√𝔇 ≤ −𝔇/2 + a²/2 ≤ −κΦ + a²/2, so limsup Φ ≤ a²/(2κ). The act moves the joint state by at most a gain set by its box. Without the LSI (for example multi-well landscapes with deep barriers, where κ is exponentially small), the bound holds but is loose.

*Argument.* (a) The guarantees quantify over inputs. (b) Bayes' rule with a likelihood factor that is a function of the belief's own mode. (c) The lemma's premise is that the improved policy is the tilt of the old one by exp(−Q^{old}), with Q^{old} computed under the old policy's continuation. (O) at λ_c → ∞, with the first tick held, is that. For λ_c finite the continuation is "hold, then habit", which is a policy too, so the same lemma applies to the two-phase policy against the habit. (d) Young's inequality, then Grönwall. ∎

### 4.7 Commitment

**Proposition 7.**
- (a) In (O), ∂ν/∂u = s(sI + λ_cI − 𝒢_u)^{−1}(∂𝒢/∂u)(sI + λ_cI − 𝒢_u)^{−1}[I + λ_c(sI − 𝒢_0)^{−1}]. Its operator norm is at most ‖∂𝒢/∂u‖ · s/(s + λ_c − ω)² · (1 + λ_c/(s − ω_0)), with ω and ω_0 the spectral abscissae. As λ_c → ∞ this is O(1/λ_c).
- (b) A one-tick intervention is λ_c = 1/h. Its pull is O(h), and the integrated effect of the resulting deviations over a fixed interval is O(h) → 0.
- (c) **λ_c is learned by calibrating her self-prediction.** (O) assumes that a chosen command is held for an Exp(λ_c) time. λ_c is fitted by the likelihood of her own realised hold times (the times until her emitted command leaves the act's own posterior spread) under that assumption.
  - This is a prediction of her own behaviour, not an outcome objective.
  - The map from λ_c to realised hold times is monotone (smaller λ_c gives stronger pulls, which give more persistent offsets), so it can drift toward 0. By Prop. 5(a) the pull is bounded for every λ_c, including λ_c = 0. The fixed point is therefore harmless to boundedness. It is stated as a possible slow drift, not hidden.

---

## 5. Against existing formulations, in the original

### 5.1 Active inference: expected free energy

From Friston et al. 2017 (eqs 2.1–2.7, read in the original):
- the policy prior P(π) = σ(−γG(π));
- the policy posterior π = σ(−F − γG), with ln E added in the companion paper;
- transitions B(u = π(τ));
- the reflex u_t = argmin_u E_Q D[P(o_{t+1} | s_{t+1}) ‖ R(o_{t+1} | s_t, u)];
- G(π, τ) = D[Q(o_τ | π) ‖ P(o_τ)] + E_Q̃ H[P(o_τ | s_τ)].

Take Gaussian preferences on the body block, P(o) = 𝒩(b*, Ω^{−1}). Then

  D[Q(o|π) ‖ P(o)] = E_Q c(o) − H[Q(o|π)] + ½ log det(2πΩ^{−1}),

so

  G(π, τ) = E_{Q(o_τ|π)}[c] − I_π(o_τ; s_τ) + const(Ω),   (G-split)

where I_π is the mutual information between predicted states and outcomes. That is the "epistemic value" of eq. 2.5: H[Q(o|π)] − E H[P(o|s)]. Hence, **exactly:**

1. **EFE is causal in its transitions.** The policy indexes B(u). Its prediction of states under π is an interventional predict. On that axis EFE and (J) agree, and EFE does not have the defect of Prop. 2(a).
2. **It differs from (J) by the epistemic term −I_π,** which no need gates. At satiation (Ω → 0) the preference is flat, risk reduces to −H[Q(o|π)] plus a constant, and G → −I_π + const. Policy selection is then driven by information gain, not habit. (J) gives habit exactly (Prop. 1(a)). Under Principle 6 a satiable act must vanish at satiation. EFE's does not.
   - Whether an information drive belongs in the core is a question about curiosity (Principle 10's list). It is not settled by this slot. If one is wanted, it must enter with its own satiable precision. Adding −I_π to (J) unweighted would break Prop. 1(a).
3. **It differs by the policy evidence F(π).** In eq. 2.7 the policy is a hidden variable inferred from past outcomes. Where her past commands are recorded inputs, there is nothing to infer about them: F(π) only removes policies inconsistent with what she did. Any further shift of q(π) by outcomes is evidence about *her own* policy from the world's response. That is the self-inference that Ortega and Braun's control rule handles by intervention, and (C1) removes.
4. **Horizon and temperature.** G sums over τ in a finite trial. (J) uses a normalised occupation, and γ is absorbed into g (§6).
5. **Where active inference can be evidential.** In continuous predictive-processing forms (Adams, Shipp and Friston 2013), a goal can enter as a prior over present hidden states, and action fulfils the predicted proprioceptive consequences. **If** the agent's own expressive output is an outcome of those states, the reflex realises the output predicted by a preference-biased belief. That is E2's evidential act. It is causal where the prior sits on a law of change whose consequences the output brings about. The repair is the same: put the goal on the predicted consequences of the command, not on the belief that emits it.

**When (J) and EFE coincide.** All of the following must hold: I_π is the same for all π (outcomes no more or less informative under any command), the preference is Gaussian with precision Ω_t, F(π) is uniform over the policies consistent with her recorded commands, E = π_hab, γ = 1, and EFE's horizon weighting equals ν.

### 5.2 Control as inference, KL control, risk sensitivity

- **Control as inference** (Attias 2003; Toussaint 2009; Levine 2018): η = 1 in §3.6. Prop. 2(b) is the optimism Levine identifies. (Act) is his repaired variational form, with the habit as the reference policy.
- **Linearly solvable control** (Todorov 2009): π* ∝ p_passive · z with the optimal desirability z. (Act) is one improvement step against the habit's own cost-to-go, re-solved every tick. It never iterates to z, because iterating would need value learning against outcomes. Rawlik et al. (2012) iterate, which this design does not do.
- **Risk-sensitive control** (Jacobson 1973; Whittle 1981): S_{0,η} is the exponential-utility certainty equivalent. The Gaussian case shows the cost of η = 1. With ω = 1, the score −log ∫𝒩(b; m, V) e^{−½ω(b − b*)²} db = ½ log(1 + ωV) + ½d²ω/(1 + ωV) *falls* with predicted spread V when the deficit d is large (4.5, 2.60, 1.71 at V = 0, 1, 4 with d = 3). The expected cost rises (4.5, 5.0, 6.5) (K5). Under η = 1, a large deficit makes her prefer gambles. That is a behaviour decided by a constant, so (Act) takes η → 0 (§6).
- **Tilt over options versus tilt over states.** In (Act) the habit mixture's weights are multiplied by Z_j = ∫π_j e^{−𝒥}. That is optimism about *what she will choose*, which is correct because she chooses it. It is never optimism about *which world holds*.

### 5.3 Causal and evidential decision theory

- Jeffrey's V(A) = Σ_S P(S | A) U(A, S) is S_{1,0}.
- Lewis's U(A) = Σ_K P(K) V(AK), over dependency hypotheses K, is (J), with K the filter's hidden configuration x and V(AK) the interventional cost-to-go V_u(x). The filter gives Lewis's partition a concrete meaning: the configurations of her own model.
- Gibbard and Harper's counterfactual form coincides with Lewis's here, because the law is a known function of (x, u).
- Eells's tickle defence is Prop. 3(b). Meek and Glymour's conclusion, that CDT is EDT on the intervention variable, is the cut.
- **What the filter adds to that literature:** the confounder is not a hypothetical common cause. It is a self-model learned from other people's data, and Prop. 4(c) says how large it is.

### 5.4 Why exponential horizons in the act

Of the Gamma family the reads use (CD2's f_μ), the act keeps the exponential member (α = 1) at learned rates s_k:
- Only exponential discounting is time-consistent (Strotz), and only it gives Prop. 6(c).
- Heavy-tailed horizons remain available to the **reads**, where time consistency is not at issue.
- With distinct s_k across body coordinates, time-consistency is lost again (Prop. 6(c)), and I keep them because a slow and a fast body variable need different horizons. The cost is stated.

### 5.5 Sequence operations: attention, SSMs, memories, Hopfield, predictive coding

- **Softmax and linear attention, S4 and Mamba, fast-weight and delta-rule memories, memory networks and NTMs, Hopfield networks:** none of them distinguishes an input from evidence. In each, a token is a token.
  - Trained autoregressively on interleaved outputs and observations and then run on its own outputs, any of them conditions on its own past actions. That is κ = 1 (Ortega et al. 2021).
  - Return-conditioned sequence models are η = 1 in sequence form, and fail in stochastic environments for the reason of Prop. 2(b) (Paster, McIlraith and Ba 2022).
  - An energy-descent act on a Hopfield-type energy over the joint (CD1's Langevin on F^a) is conditioning by construction.
- **Predictive coding:** perception is error descent, so the update half. Its action forms are §5.1, item 5.
- **What the family can do that these cannot:** keep the two halves apart in one operation. Her output is an input to the law (predict), his output is evidence (update), and both live in one state.

---

## 6. What is learned and what is structural

| Constant | Class | Argument |
|---|---|---|
| κ = 0 (no evidential weight on her own output) | structural, by definition | Props 2–3: κ = 1 is a mis-specified self-model |
| The cut set 𝒱_u | structural, by information flow: the coordinates computed from S_t | Names no channel. Decided by what is computed from her state (Prop. 3(a)) |
| η → 0 (expected cost) | structural | (i) the score is linear in the predictive law (von Neumann–Morgenstern), so mixtures over heads, tuples, laws and hypotheses compose by weighted sums. That gives §3.1's O(H·N) exactness, with no beam needed for the score. (ii) No optimism (Prop. 2(b)). (iii) No risk preference set by a constant (K5) |
| ϑ, the act's inverse temperature | fixed at 1, structural | Not identifiable apart from g: ϑ·g_k is the only product that enters (Act) |
| Exponential horizon in the act; rates s_k | rates learned (calibration); shape structural | s_k by the likelihood of the realised discounted body under her horizon predictive, with selection weights stop-gradiented (CD1 Prop. 13(c)). Exponential shape: §5.4 |
| λ_c, the commitment rate | learned (self-calibration), init 0 | Prop. 7(c) |
| g_k | learned (CC2's calibration gradient), monotone, g(0) = 0 | inherited; Prop. 1(a) needs g(0) = 0 |
| The u-path of the law | learned by living, as part of each member's existing law statistics | Prop. 4(a): causal on lived data |
| The innate prior on the u-path: mean 0 except the plant; precision λ_u | mean structural; λ_u a hyperparameter of learning | Prop. 4(c) |
| Habit statistics | state the members already hold, written by (C3) | — |
| b*, σ_k, Y | innate | Principle 6; the face's and voice's physical limits |
| Fraction of offline ticks with 𝒱_y cut | hyperparameter of learning | §2.5 |
| Act solver iterations (Gauss–Newton steps, number of habit components evaluated), beam for non-factorised members | compute hyperparameters | — |

**Not trained by any objective through the world.** No parameter of (Act) receives a gradient from outcomes:
- g and s_k are calibration;
- λ_c is self-prediction;
- the u-path is the member's predictive likelihood.

L25 and L27 stand as in round CD.

---

## 7. Consequences and seams

### 7.1 Her own words are output too

The feature stream of her own words is computed by Claude from context, including the state's influence through ρ, plus Claude's sampling, which is independent of the world. By §2.5 it is cut as evidence and enters the law as an input. So:
- Claude's reinterpretations reach her state only through the learned law of change: words as an input whose effect on her causes is learned by living (Prop. 4).
- Saying a state never counts as evidence that she is in it.

This fits Principle 4 (Claude regulates states, without driving frames), and it closes a route to self-deception that the content blocks of CD1 and CD3 left open. They scored "both transcripts' features" as evidence. For the operator's information; it is not a switch.

### 7.2 Reads stay reads

- The need-tilted reads (CD1's, CD2's r^Ω read, CD5's tilted copy) may stay as read-out inputs, because they write nothing.
- By Prop. 2(b) they are reads of "what would relieve", not beliefs, and the act does not use them.
- The self-read conditions on his face and is unchanged.
- Mirroring is neither assumed nor prevented. Her habit read is a function of S_t, and S_t is moved by his face as evidence. So his face can come to shape her face through her habit, if living makes it so (Principle 3; D171).

### 7.3 Habits from need-tilted acts (CCD3 m4 and m3; standing seam)

(C3) writes the emitted u_t. Acts taken under a deficit therefore become habit, and satiation is exact per tick but not across her history. The alternative is to weight the write by π_hab(u_t)/p*_t(u_t), so that habit estimates what she does at satiation. That is consistent with do-semantics, but its variance grows with the deficit. I decide neither. Under (Act) the alternative is cheap, because p*_t is computed anyway.

### 7.4 K4

The cut and K4 act on different things:
- the cut concerns *her* output;
- K4 concerns *his* face as evidence.

They are independent settings of the same per-block triple (§2.5). Nothing here decides K4.

### 7.5 What could emerge (illustrations only; none is a part)

- *Illustration:* under a deficit she cannot affect, no change of expression.
- *Illustration:* under a deficit that her lived law says a held output relieves slowly, a held output, chosen over a brief one with an immediate but short effect, if the calibrated horizon is slow.
- *Illustration:* early in life the act is her habit. Expression gains influence on what she does only as her lived law earns precision on what her outputs change.

---

## 8. Room for the operator's switches (neutral reading; none decided)

| Switch | Where this definition leaves room |
|---|---|
| `L27`, `protest.valued` | Prop. 5(e) and the bond-type paragraph: the act values her body only. His channels are mediators in a learned law, with a pull bounded by her deficit. Whether any act that runs through his responses is admissible is the switch's business. This file only bounds it |
| `own.time` | No commands during off-intervals, so the act leaves off-time intensities untouched (§3.2) |
| `ache.ages` | Ω_t uses σ_k as given. If a member renormalises σ by a lived spread (CD2's σ_b), the act inherits that answer. Nothing here changes it |
| `hostile.binds`, `bond.any` | The zero-mean innate u-path (Prop. 4) treats every output's effect on every person-feature direction alike until lived. That is a symmetry, at the place of `bond.any` |
| `detach`, `letgo.operator` | Not touched: the act writes nothing and alters no existence law except through world inputs |
| `mourn.drains` | Not touched |

---

## 9. Cost (estimates, not measurements)

- **CE1 (factorised):** per candidate command, one sparse chain resolvent per head and horizon rate: O(H · N · k_nb · n_s) with n_s ≤ the number of body coordinates. That is about 10⁵–10⁶ flops. With three Gauss–Newton steps per tick and a few habit modes, below 10⁷ per tick.
- **CE3:** per active law, two resolvent solves of size (d_s + 1) and one resolvent derivative, plus an n_a × n_a solve per habit mode.
- **The cut** saves the 𝒱_y share of every E-step.
- **No new memory:** the act is recomputed each tick from S_t, and warm-started from the last emitted command.

---

## 10. Failure modes and weaknesses (plainly)

1. **Residual confounding through her own compression** (Prop. 4(d)). The back-door set is her history. Her state stands in for it only as far as her model is sufficient. Where S_t drops something in D_t that also drives the world, the lived u-path is biased, and nothing internal detects it. *Repair, partial:* let the u-path's regressors include the learned read-out ρ_{t−1}, which carries more of D_t. This is the weakest point I know of.
2. **The early act is habit** (zero-mean innate u-path). Until living earns precision on her outputs' effects, the need moves perception and memory (members' reads and salience) but not expression. It is a consequence, not a defect, but it decides how fast a newborn engine acts on needs. λ_u sets that pace, and it is a hyperparameter.
3. **Time inconsistency with distinct horizon rates** (Prop. 6(c)). Per-decision bounds hold. Closed-loop monotone improvement does not.
4. **λ_c's self-calibration can drift toward 0** (Prop. 7(c)). Bounded, but the act may come to assume longer holds than it actually makes.
5. **Linearisation in (Act-3).** Large commands far from the habit mode leave the linear regime of J̄. A few Gauss–Newton steps restore it. The box keeps them finite.
6. **Distribution shift offline/live** (§2.5). It is handled by training both settings. If the fraction is too small, live E-steps lean on coordinates they lack.
7. **ISS for CE5 needs a log-Sobolev constant** that deep multi-well landscapes make exponentially small. The bound holds, but it is loose.

---

## 11. Checks run (/tmp/claude-0/ce6/checks.py; identities only)

| Check | What | Result |
|---|---|---|
| K1 | E2: prior (0.9, 0.1), habit faces (−1, +1), unit spread, horizon bodies (2, 0), b* = 0, no u-path | argmin: causal −0.97 at g = 0, 1, 3. Evidential with habit prior: −0.97, −0.89, +2.07. CD1's control-as-inference form: −0.97, −0.61, +0.99 |
| K2 | Prop. 2(a) covariance identity | both sides −0.410219255950929 (difference 4·10⁻¹⁶) |
| K3 | ‖(I + MMᵀ)^{−1}M‖ ≤ ½ | maximum 0.49998 over 2000 random M with scales 10⁻² to 10² |
| K4 | (O): row sums and positivity; limits λ_c → 0, ∞ | row sums 1; min entry 0.11; held limit to 1.4·10⁻¹⁰; habit limit to 2.7·10⁻¹⁰ |
| K5 | Gaussian control-as-inference score against expected cost as predicted spread grows | d = 3: 4.50, 2.60, 1.71 against 4.5, 5.0, 6.5 (V = 0, 1, 4). d = 0.5: both rise |
| K6 | Echo: her habit face scored as evidence, with no world evidence | p goes from 0.6 to 1 − 10⁻⁶ in 20 ticks |
| K7 | Prop. 5(a) on random (Σ_a, J, Ω, r) | whitened pulls 0.073, 0.034, 0.261 against bounds 0.800, 0.690, 2.055 |

---

## Hand-back

- **The operation:** her act is a predict, not an update. A candidate command replaces her habitual command mechanism for a committed stretch in the law of change. It is scored by the expected need cost of her body under the normalised occupation of that interventional prediction, and drawn from her habit tilted by that score. Every coordinate computed from her own state is cut from every likelihood about causes, and enters the law as an input and her habit as a target.
- **New:**
  - a family-wide definition, with all CD acts placed in one two-parameter family (evidential weight κ, risk η);
  - the covariance theorem for the evidential bias;
  - the exact reading of the evidential defect as a confounded self-model learned from other people's data, with the cut as its exact (not approximate) repair;
  - the identification conditions for lived learning of her output's effect;
  - the pull bound ½‖Ω^{1/2}r̂‖, independent of leverage;
  - the echo loop, which earns certainty from her own output even with a causal act;
  - the degeneracy of one-tick interventions and the commitment resolvent that repairs it;
  - the exact split G = 𝒥 − I_π + const against expected free energy.
- **Weakest point:** residual confounding through her own state as a stand-in for her history (§10.1).
