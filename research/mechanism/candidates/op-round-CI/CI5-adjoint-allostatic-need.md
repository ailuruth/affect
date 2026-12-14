# CI5: The adjoint allostatic need. Her belief is a measure that her learned kernel moves forward; her need is an innate body cost that the same kernel's adjoint moves backward; her act is the pairing of the two

Designer CI5, round CI (widening), 2026-12-14. Slot (00-brief.md, CI5 row): *new field, interoception and allostasis (Sterling 2012; Barrett & Simmons 2015; Stephan et al. 2016; Petzschner et al.; Seth). The need cost learned as allostatic prediction of her own body (satiation kept, nothing named), so that the act's objective comes from the same operation that builds her state. Say what stays innate.*

**Binding sources read.** Round CI's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles 2, 6, 10); problem-internal-state-v2.md (the IS-9 constraints: the pull is exactly zero at satiation; the rate identity; needs as structure inside the latent state); constraints.md §1–3 (with the 2026-12-01 annotations); the summary, Report 84 and the open-questions list in report.md (`ache.ages`, `mourn.drains`, `seek.forecast`, L25, K4); CH1 and CH5 (how the need cost 𝒥, caution 𝒞 and the regret metric 𝔊 are used); critic-CCH1.md, critic-CCH2.md, critic-CCH3.md (CCH1 §10 item 5 proposes this slot; CCH3 §8.1 the unity reduction; CCH3 m2 on `ache.ages`; CCH1 m4 on the permanent cautious turn-off).

**Primary sources checked this round** (record and abstract or text):
- Sterling, *Allostasis: a model of predictive regulation*, Physiol. Behav. 106(1):5–15, 2012. Regulation's goal is not constancy but to adjust the milieu; efficient regulation anticipates needs and prepares to satisfy them before they arise.
- Barrett and Simmons, *Interoceptive predictions in the brain*, Nat. Rev. Neurosci. 16:419–429, 2015 (EPIC). Agranular visceromotor cortices issue predictions of the body's state (the "body budget") to visceromotor nuclei and to granular insula; prediction errors return; interoceptive experience is largely the prediction, constrained by ascending signals.
- Stephan, Manjaly, Mathys, Weber, Paliwal, Gard, Tittgemeyer, Fleming, Haker, Seth and Petzschner, *Allostatic self-efficacy: a metacognitive theory of dyshomeostasis-induced fatigue and depression*, Front. Hum. Neurosci. 10:550, 2016 (text read). Homeostatic surprise S(y|m_H) = −ln p(y|m_H) with a hard-wired Gaussian reflex prior (their Eqs. 8–9); the reflex as a gradient of log evidence (Eq. 10); **allostasis as a shift of the reflex prior's mean and precision by higher predictions φ(t)** (Eq. 13); a metacognitive layer holding a belief about allostatic mastery, described in words only (log evidence or "free action" as the performance signal); no learning rule for set points is given.
- Petzschner, Garfinkel, Paulus, Koch and Khalsa, *Computational models of interoception and body regulation*, Trends Neurosci. 44(1):63–76, 2021. Models sorted into interoception (inferring body states), regulation (choosing actions), and forecasting (predicting how actions change body states over time).
- Sennesh, Theriault, Brooks, van de Meent, Barrett and Quigley, *Interoception as modeling, allostasis as control*, Biol. Psychol. 167:108242, 2022. Interoception as performance feedback for allostatic control, formalised by analogy to skeletomotor control.

**From prior reading, not re-checked:** Seth 2013 (TICS 17:565, interoceptive inference); Seth and Friston 2016 (Phil. Trans. B, active interoceptive inference); Keramati and Gutkin 2014 (eLife, homeostatic RL: reward as drive reduction); Juechems and Summerfield 2019 (TICS, value from homeostatic goal states); Pezzulo, Rigoli and Friston 2015 (Prog. Neurobiol.); Tschantz et al. 2022 (Biol. Psychol., homeostatic, allostatic and goal-directed interoceptive control under active inference); Todorov 2008 (CDC, duality of estimation and control) and 2009 (PNAS, linearly solvable MDPs); Kappen, Gómez and Opper 2012; Levine 2018 (control as inference and its optimism); Dayan 1993 (successor representation); Tomizuka 1975 (preview control); Joffily and Coricelli 2013 (valence as rate of change of free energy); Hesp et al. 2021 (affective charge); Ashby 1960 (essential variables).

**No validation was run.** One symbolic check (§9) in /tmp/claude-0/ci5/: a Stein identity, a caution identity, satiation and the newborn's zero gradient on a random linear instance.

**Independence.** I read no other round-CI design.

---

## 0. The operation in one paragraph

The host already has one learned transition kernel K_θ (CH1's box: causes, stalks, two-port laws, chains, on the host's clock) and one pairing between what it holds and what it scores. Its belief Π_t is a **measure** on the latent space X, moved forward by K_θ and then conditioned on evidence. This design adds no new kernel and no new write rule. It defines her **need as a function** on the same space X: an innate, satiable cost on her body ports (the only innate content: which body coordinates exist, their set regions and scales), transported **backward** through the **adjoint** of the same learned kernel under her habit, over the future, with weights gated by whether her own forecast leaves the set region. The act chooses the kernel's input to lower the pairing ⟨Π_t, K^u_θ N_t⟩. So the need cost is not given; it is her own allostatic prediction: what her body will need, read through everything her state has learned about what moves her body. Caution, the regret metric that values curiosity, and a self-efficacy readout are moments and derivatives of this one function. At satiation, defined as her forecast body staying in its set region over the horizon, the function is identically zero and the act is her habit, exactly.

**The one-line form.**

  Π_{t+1} ∝ ℓ_θ(o_{t+1} | ·) · (K^{u_t}_θ Π_t)   (belief: forward on measures)
  N_t = Σ_{τ=1}^{H} w_τ · (K^{hab⊤}_θ)^{τ} [ c*_{Ω_{t,τ}} ∘ C_θ ]   (need: backward on functions)
  u_t ∼ p*_t = argmin_{p∈𝒫(Y)} E_{u∼p}⟨Π_t, K^u_θ N_t⟩ − 𝒱_N(p) + KL(p ‖ π_hab)   (act: the pairing)
  θ ← W(θ; o_{t+1}, record_t)   (the host's one write rule; nothing added)   (O-CI5)

with c*_Ω(b) = Σ_k Ω_k · ½ (dist(b_k, S_k)/σ_k)², Ω_{t,τ,k} = g_k(dist(m_{t,τ,k}, S_k)/σ_k), m_{t,τ} = E[b_{t+τ} | Π_t, habit], all defined in §1.

---

## 1. Objects, shapes and the forward map

### 1.1 What the host supplies (unchanged)

- X: the host's latent space. For the closed forms below, one engaged item's stalk z ∈ R^{d_ℓ} (d_ℓ ≈ 16) together with the discrete cause and chain configuration κ ∈ 𝒦 of each head. Π_t ∈ 𝒫(X) is the host's message (CH3's joint beam, or CH1's per-head product).
- K^u_θ: X → 𝒫(X), the host's one-tick predict under command u (laws, relations, chains). For a stalk under configuration κ: z′ = A_κ z + B_κ ψ(u) + G_κ r + w, w ∼ N(0, Q_κ), with r his displayed node (CH6).
- C_θ: X → R^{d_b}, the learned emission to her **body ports** b (d_b innate coordinates, a handful). Her body is evidence in the host (CH1 (R1′)): b is inferred, not read. That is Barrett and Simmons's point: the body the cost sees is the model's body, constrained by the sensors.
- π_hab(u | f_t): her habit (CH5), the default command law.
- Y: her real command range (innate physical limits).

### 1.2 What is innate (the reflex level)

Stephan et al. place hard-wired Gaussian priors at the reflex level and let higher predictions shift them. I keep exactly that split.

- **Body coordinates** k = 1..d_b: which variables are regulated (Principle 2: "what is innate is a set of body variables to regulate and a few reflexes"; Principle 6 includes the social bond among them). Their satisfiers are not innate: what moves each coordinate is in K_θ and C_θ, learned by living.
- **Set regions** S_k = [b*_k − d_k, b*_k + d_k] and **scales** σ_k per coordinate.
- **The cost's form** c*_k(b_k) = ½(dist(b_k, S_k)/σ_k)²: zero on the set region, quadratic outside. Outside S_k it is Stephan's Eq. 8 surprise of a Gaussian reflex prior up to a constant; the flat top is what makes satiation a region rather than a point (Principle 6: every body variable is satiable).
- The body's physical range (bounded), reflexes, and Y.

Nothing else about the need is innate: not its urgency profile over time, not which of her states predict need, not which act relieves it, not its horizon shape beyond one discount (§5).

### 1.3 What is learned (the allostatic level)

**The allostatic gate.** Let m_{t,τ} = E[b_{t+τ} | Π_t, habit] be her own forecast of her body τ ticks ahead under the habit (the host's forecast; CH5 already computes horizon body laws). The gate on coordinate k at lead τ is

  Ω_{t,τ,k} = g_k( dist(m_{t,τ,k}, S_k) / σ_k ),  g_k monotone, g_k(0) = 0,

with g_k the learned monotone need precision of the line (CD1/CE5/CE6), now read at the **forecast** body, not the present one. This is Stephan's φ₂ (an allostatic prediction that sets the reflex prior's precision), computed from her own forecast. It is frozen at decision time (CH5's decision-time rule): it is a constant of the backward pass, not a function of the act.

**The need field.** For any function f on X write (K^{hab⊤}f)(x) = E[f(x′) | x, u ∼ π_hab] (the adjoint, the Kolmogorov backward operator of the habit closed loop). Then

  N_t(x) = Σ_{τ=1}^{H} w_τ · ((K^{hab⊤}_θ)^{τ} [c*_{Ω_{t,τ}} ∘ C_θ])(x),   (N)

computed by the backward recursion V_H = 0, V_{τ−1} = w_τ c*_{Ω_{t,τ}}∘C_θ + K^{hab⊤}V_τ (with w absorbed per step), N_t = V_0 evaluated past the first step. The weights w_τ are the host's clock persistence (CH4's learned Laplace transform of the subordinator) times ρ^τ, ρ ≤ 1 one innate discount (§5).

**Why this is "learned as allostatic prediction of her own body".** Everything in N_t except c*'s set regions and scales is her own learned model: what her body will do (K_θ, C_θ), what she will do by default (π_hab), how urgent a forecast deviation is (g_k), and how long her forecasts last (the clock). Sterling's allostasis is regulation that anticipates needs before they arise; N_t is nonzero now whenever her own forecast leaves the set region at any lead within the horizon, whatever her present body. Barrett and Simmons's interoception is prediction constrained by the senses; N_t is computed on the predicted body. Petzschner et al.'s three parts (interoception, regulation, forecasting) are here the forward message, the act and the backward message.

### 1.4 The act

The act is CH5's decision cycle with its need part replaced by the pairing with N_t:

  𝔽_t(p) = E_{u∼p} 𝒥_t(u) − 𝒱_N(p) + KL(p ‖ π_hab),  𝒥_t(u) = E_{θ∼post} ⟨Π_t, K^{u}_θ (c*_{Ω_{t,0}}∘C_θ + N_t)⟩.   (A)

- The expectation over the parameter posterior is taken **inside** the pairing. Its parameter-variance part is CH5's caution 𝒞; it is not a separate term (§2, Prop. 2).
- 𝒱_N is CH5's probing value with its regret metric replaced by the curvature of the minimum of (A) in the command-effect parameters (Prop. 4). It is a functional of p through the instrument's residual about μ_p, exactly as in CH5.
- The hold lasts the host's hold; after the hold the backward pass uses the habit.

### 1.5 Composition over time and what changes with experience

Each tick: forward predict and condition (host); one backward sweep of length H on the frozen gate (this design); the act (A); the host's write. Nothing in N_t is written. It is recomputed from θ, π_hab and g each decision, so it changes with experience exactly as fast as her model of her body does. The parameters that change with experience are the host's θ (one rule), the habit (CH5's write), and g_k (the line's calibration). Replay changes N_t only through θ.

---

## 2. Propositions

**Prop. 1 (exact satiation, read predictively).** If m_{t,τ,k} ∈ S_k for every k and every τ = 0..H, then Ω_{t,τ} = 0 for all τ, so N_t ≡ 0, 𝒥_t ≡ 0, the curvature in Prop. 4 is 0, 𝒱_N ≡ 0, and p*_t = π_hab exactly.
*Proof.* g_k(0) = 0 and dist = 0 on S_k, so every term of (N) and (A) vanishes identically in x and u; 𝒱_N is a quadratic form in a zero metric; the minimiser of KL(p‖π_hab) is π_hab. ∎

The IS-9 constraint "at satiation, the need's effect on behaviour vanishes" is kept exactly, with "satiation" read as **her forecast body stays in its set region over the horizon under her default behaviour**. The line's present-weighted cost (CH5 Ω_t = g(|δ_t|/σ)) is the special case of (N) with the gate read at τ = 0 for every lead. The difference is the point of allostasis: if her present body is in its set region but her own forecast leaves it, the line's pull is zero and this one's is not. I flag this as a reading of a binding constraint, not a change of it: in Sterling's sense a forecast deficit is a present need. Critics may prefer the present gate; the operation computes both and differs only in which τ the gate reads.

**Prop. 2 (one integral gives need and caution).** For a linear-Gaussian stalk with uncertain command columns B (mean B̄, entrywise variance s²) and a constant gate, the one-hold cost is
  𝒥(u) = ½ψ̃ᵀ(B̄ᵀPB̄ + s² tr(P)·I)ψ̃ + ψ̃ᵀB̄ᵀ(PAz + q) + const,
where P is the need field's quadratic part (Prop. 3). The s² tr(P) term is caution: it appears because the parameter expectation is inside the pairing, not added. The minimiser ψ̃* = −(B̄ᵀPB̄ + s² tr P)⁻¹B̄ᵀ(PAz + q) is Åström's cautious control. (Checked numerically, §9.) At satiation P = 0 and caution vanishes with the need, so CCH1 m4's permanent cautious turn-off cannot occur at satiation; it can occur under need with B unknown, where it is the correct cautious answer and is offset by 𝒱_N.

**Prop. 3 (the need field is her body's observability Gramian).** For the stalk part with closed-loop habit dynamics A_h = A + BK_hab, and a quadratic approximation of c* about the boundary point of S, N(z) = ½zᵀPz + qᵀz + r with
  P = Σ_{τ≥1} w_τ (A_hᵀ)^τ Cᵀ Ω_{t,τ} C A_h^τ.
With constant gate and w_τ = ρ^τ, P solves the Stein equation P = ρA_hᵀ(CᵀΩC + P)A_h (checked, §9). P is the discounted **observability Gramian of her latent through her own body**, weighted by forecast urgency. Its rank is at most min(d_ℓ, d_b·H): the need lives on exactly those latent directions that her own dynamics carry into her body within the horizon. A latent direction that never shows in her body costs nothing; a direction that shows only later costs now.

**Prop. 4 (curiosity and self-efficacy are derivatives of the same function).**
(a) *Self-efficacy.* Define E_t as the need her best act removes relative to her habit: E_t = 𝒥_t(μ_hab) − min_p 𝔽_t(p) without 𝒱. In the setting of Prop. 2, E_t = ½ hᵀH⁻¹h with h = B̄ᵀ(PAz + q), H = B̄ᵀPB̄ + s² tr(P)·I + (habit curvature): the need gradient's squared norm in the command-effect metric. This is a formal version of Stephan et al.'s allostatic self-efficacy (which they give only in words): how much of her forecast need her own acts can remove. It is a **readout**, fed to nothing.
(b) *Newborn.* With B̄ = 0 (the line's innate command prior is centred), h = 0, so E_t = 0 and the need's pull on the act is zero whatever the need (checked, §9). Her early acts under need are her habit plus curiosity; the need first moves her act as she learns what her commands do to her body.
(c) *Curiosity.* The value of learning B is the expected reduction of the minimum of (A) under the preposterior of B. Its quadratic metric is ∂²(min 𝔽)/∂B² at B̄, which is proportional to Ω through P. So 𝒱_N is CH5's 𝒱 with the regret metric 𝔊 replaced by the need field's curvature in B. It vanishes at forecast satiation (Prop. 1) and is largest where need is forecast and self-efficacy is uncertain. CCH1's request that curiosity's spend be tied to self-efficacy is met by construction: it is the same derivative, at second order.

**Prop. 5 (anticipation is preview control on her own forecast).** If her law forecasts a disturbance d_{τ} to her body at lead τ (any learned cause whose path reaches her body), the optimal held command gains a feedforward term −H⁻¹B̄ᵀ Σ_τ w_τ (A_hᵀ)^τ CᵀΩ_{t,τ}(C d_τ-induced deviation), the preview-control feedforward of Tomizuka 1975. The effective set point her act aims at (Stephan's φ₁) is therefore b*-shifted against her own forecast of what will push her body. It is derived, not set, and it is learned because the forecast is.

**Prop. 6 (boundedness and the rate identity).** The body range is bounded, so c* is bounded by c̄; N_t ≤ c̄·Σ_τ w_τ max g_k. The pull is bounded by the act's KL regularisation (CE6 Prop. 5 carries over). If the closed loop is stationary and keeps the forecast in S except on a set of ticks of frequency f, then in the long run her relieving input to each coordinate equals its leak plus a term bounded by f·(range): the rate identity of IS-9 holds up to the time spent forecasting deficit.

**Prop. 7 (the wish is not written).** N_t, Ω and c* enter only (A). The forward message, every likelihood, every write and the ledger never read them. So her need cannot make her believe her body or anything else is better than her evidence says (CE5 Prop. W, kept). This is why the need is the **adjoint** pass on a separate function and not, as in control-as-inference, a pseudo-observation multiplied into her belief: conditioning her belief on "my body will be regulated" would write the wish into the state, and it is optimistic about the world's noise (Levine 2018). The expectation semiring (not log-expectation) keeps the act risk-neutral in the world and cautious in her parameters.

---

## 3. Expressivity and inductive bias

**What N spans.** Every function of her latent state that is a discounted, urgency-weighted forecast of innate body cost under her own learned dynamics. Because X includes the cause bank, the chains, the tied section reading the other through her own maps (CH1 level 1) and the slow heads (CH4), N_t is a **field over persons, episodes, topics and time scales**, not a gauge per body variable: for each item, ∂N/∂(its weight) is how much its presence forecasts her body leaving or returning to its set region. Need-relevance of every learned structure is thus learned, with no list of satisfiers. This answers problem-internal-state-v2's direction "needs as structure inside that state: an energy landscape over the latent space, with satiation a property of that structure". Its zero set {x : N(x) = 0} is a flat valley (the forecast-satiated states), not a set of isolated attractors.

**Effective dimensionality.** The quadratic part has rank up to min(d_ℓ, d_b·H) per engaged item, plus one value per configuration of the discrete causes. A low-dimensional version (the cost on present body coordinates only, rank d_b, gated by the present body) cannot produce a pull from a latent direction that is invisible in the present body and visible only in its forecast (Prop. 3). *Illustration only, not part of the mechanism:* a learned cause whose presence has historically been followed, after a delay, by a fall in one body coordinate would make her act now, before that fall; with the present gate it cannot.

**Content-dependent selection.** The gradient ∇_x N_t is a query over her state: which items, heads and directions bear on her forecast need. Through (A) it selects acts; through Prop. 4(c) it selects what is worth learning. In the form of linear attention, N(z) = ½Σ_τ w_τ‖Ω^{1/2}_{t,τ} C A_h^τ z‖²: z is scored against **future-projected keys** C A_h^τ, keys made by her own dynamics rather than stored from the past. Using ∇N also as replay priority (Mattar and Daw's need × gain) is available but is a structural option I do not adopt (it would let need choose what is re-smoothed, a soft route by which the wish shapes learning; §7).

**Inductive bias, and why it fits.** (i) Needs are innate only at the body; everything about what serves them is learned (Principle 2, Principle 6's "learned from by living"). (ii) Regulation is predictive (Sterling) and the body is perceived by prediction (Barrett). (iii) Satiation is a region of the forecast, so a sated agent is inert and an agent whose own model forecasts trouble is not. (iv) The need inherits all of the host's structure for free: whatever the host can represent about what moves her body, the need sees.

**Valence-like readouts** (read out, not set; Principle 2): the TD residual of the need under her model, δ_t = c*_{Ω}(b_t) + N_{t+1}(x_{t+1}) − N_t(x_t) (better or worse than her own forecast; cf. Joffily and Coricelli's rate of change of free energy), the level N_t, and self-efficacy E_t. A region of state with high N and low E (need she forecasts and cannot act on) is one structure in which Stephan et al.'s account would place fatigue-like and helplessness-like states; here it is a readout only, named by nothing.

---

## 4. Against existing operations

| Operation | What it is | What this does that it cannot |
|---|---|---|
| **Softmax attention** | content routing by similarity of queries and stored keys | no objective, no transport through dynamics; here the "query" ∇N is computed by the adjoint of a learned law and vanishes at satiation |
| **Linear attention / fast weights / delta rule** (Schlag et al. 2021) | Σ vkᵀ over the past, written by outer products | P is a sum of outer products over **future-projected** keys C A^τ, recomputed from the law, never written; no write rule added |
| **S4 / Mamba** | forward convolution with kernel C A^τ B on inputs | the same kernel's adjoint on an output-side innate cost gives a quadratic form over the state: an objective, not a filter |
| **Memory networks / NTM** | addressable stored content | nothing is stored; need-relevance of stored content is a derivative of N |
| **Hopfield / modern Hopfield** | energy whose minima are stored patterns (Hebbian W) | an energy whose W is her body's observability Gramian under her own dynamics and whose minimum set is a flat satiation valley |
| **Predictive coding / active inference (EFE)** | risk KL(Q(o)‖P*(o)) + ambiguity, with hand-set log-preferences C over outcomes | preferences only on innate body ports, flat-topped; EFE's risk carries −H[Q] and its epistemic term does not satiate, so EFE is never exactly zero; here both need and curiosity are exactly zero at forecast satiation (Prop. 1), and ambiguity is replaced by caution (aversive, Prop. 2) plus curiosity valued through regret (Prop. 4(c)) |
| **Homeostatic RL** (Keramati and Gutkin 2014) | reward = drive reduction; value learned by TD, model-free | model-based adjoint of the same kernel that builds her state, no separate critic; anticipatory through her forecast; exact zero by a forecast gate |
| **Linearly solvable control / control as inference** (Todorov 2009; Kappen et al. 2012; Levine 2018) | desirability z = backward message in the probability semiring | expectation semiring: risk-neutral in the world (no optimism), cautious in parameters, and never multiplied into belief (Prop. 7) |
| **Successor representation** (Dayan 1993) | value = M·r with M learned by TD | M is implicit in the host's law; no second write |
| **Preview control / MPC** (Tomizuka 1975) | feedforward from known future disturbance | the disturbance forecast is her own state's (Prop. 5) |
| **Stephan et al. 2016** | allostasis as shifts of reflex priors' mean and precision; self-efficacy in words | the shifts (φ₁, φ₂) computed from her own forecast; self-efficacy as a closed-form readout (Prop. 4(a)) |
| **Sennesh et al. 2022; Tschantz et al. 2022** | allostasis as control; interoceptive active inference with horizons | the control objective is the adjoint of a rich learned state model over persons and time, with exact satiation |
| **Todorov 2008 (duality)** | estimation and control are dual | used, not claimed: the same learned kernel is run forward on belief and backward on need |

**What is new, narrowly.** The adjoint/value identity is textbook (policy evaluation; the Kolmogorov backward equation). What I claim: (1) the need cost of an affective core as the adjoint of the **same** learned kernel that builds her state, with innate content only at the body ports; (2) a **forecast-gated** innate cost, which makes satiation exact while keeping anticipation, and which reduces to the line's present-gated cost as a special case; (3) caution, the curiosity metric and a formal self-efficacy as the parameter moment, the second derivative and the first-order gain of the one function; (4) the observability-Gramian reading of where a need lives in a latent state.

---

## 5. Constants

| Constant | Kind | Argument |
|---|---|---|
| d_b, which body coordinates | innate | Principle 2 |
| S_k (b*_k, d_k), σ_k | innate | the reflex level (Stephan: hard-wired); Principle 6's satiability needs a region |
| c* quadratic outside S | structural | Gaussian reflex surprise (Stephan Eq. 8) beyond the set region; quadratic makes Props. 2–4 closed-form |
| g_k (monotone, g(0) = 0) | learned (line's calibration) | inherited from CD1/CE5; now read at the forecast |
| θ (K_θ, C_θ), π_hab | learned (host's write; CH5's habit write) | unchanged |
| w_τ clock part | learned | CH4's clock persistence |
| ρ (discount on future need) | **structural hyperparameter**, one per agent | needed only when her own habit closed loop forecasts a chronic deficit (else the sum converges with ρ = 1, since the forecast settles in S and Ω = 0 there). It is "how far ahead her body budget counts": a temperament constant with an ablation (ρ → 0 recovers a one-step need) |
| H | computational | truncation where w_τ is negligible |
| gate read at the forecast (τ) vs the present | structural, argued in Prop. 1 | Sterling; the present gate is the special case |
| κ_* (drift of S_k toward her lived body) | place only, §8 | not set |

---

## 6. Learning, credit and stability

- **Objective.** None added. θ is learned by the host's rule on her evidence; N is recomputed from θ. The need's correctness is the correctness of her body forecast: an error in N is an error in her model, corrected by the evidence that corrects the model.
- **Credit over time.** The backward recursion assigns the future body cost to present latent directions through the learned law (exact in the linear-Gaussian stalk; for discrete causes, the backward operator on the configuration chain). Under CH1's per-head product, the backward pass factors per head with the Boyen–Koller error; under CH3's joint beam it is exact on the beam.
- **Interaction with the instrument.** The act's command columns B are identified by the host's instrument (CH4 IOR, CH6 Prop. I). The need's gradient in u, B̄ᵀ(PAz + q), therefore uses unconfounded B. Model exploitation (choosing acts her model wrongly believes help) is limited by caution (Prop. 2) and by the KL to her habit.
- **Stability.** N adds no state and no write, so it adds no dynamics to the host's stability statements. It changes the act, whose effect on stability is CH1's (Eff) per head with the act entry; the act entry is bounded by Prop. 6.
- **Cost.** One backward sweep per decision: H steps of a Stein-like recursion per engaged item (d_ℓ³ ≈ 4·10³ per step) plus the backward operator on configurations. The host's horizon rollout under do(u) (CH5) is replaced, not added to: the pairing with N needs one forward step per candidate u.

---

## 7. Failure modes (stated)

1. **Forecast error is need.** Early in life, or after a change in the world, a wrong forecast of her body produces anticipatory pulls with nothing behind them, or none where there should be one. Bounded (Prop. 6) and corrected by learning, but a persistent model bias is a persistent need bias.
2. **Satiation by the mean.** The gate reads the forecast mean. A forecast whose mean is in S but whose spread reaches outside it gives no pull. Gating on a quantile would see that risk but makes exact satiation impossible under Gaussian forecasts. I keep the mean and state the price.
3. **Chronic forecast deficit needs ρ.** If her model forecasts that her habit never returns her body to S, the sum diverges without ρ < 1. ρ is the one new constant.
4. **Need-prioritised replay** (not adopted) would let need choose what is learned.
5. **Readouts need not separate.** E_t can be small because B is believed small or because P is small; the two are told apart only jointly with N_t.

---

## 8. Places for the operator's switches (none decided)

- **`ache.ages`.** In this operation, duration enters the need in two learned ways and one place. Learned: a deficit her model forecasts to persist costs more than one of equal size forecast to resolve (Prop. 3 sums over leads); and whether long deficits persist is whatever her law has learned. The place: **κ_***, a slow drift of the set regions S_k toward her lived body (hedonic adaptation). κ_* = 0 keeps the innate regions forever; κ_* > 0 lets a sustained deficit stop counting as need. That is the switch's question in this operation; the design computes either. (CCH3 m2 asked to move the note to the need cost; it is here.)
- **`mourn.drains`.** N stores nothing, so draining is entirely in θ; this operation does not move the switch's place.
- **`seek.forecast`.** The adjoint runs on the host's tower, so each "off" form (cH, sep) is the same backward pass on the off-world kernel. Nothing new.
- **L25, `play.his_response`.** Curiosity 𝒱_N vanishes at forecast satiation over the horizon (Prop. 1), which is stricter than CH5. Whether curiosity should persist at satiation lives in its horizon H_V: with H_V > H, curiosity persists while need is forecast beyond H. H_V is the place; not set.
- **K4.** N scores only her body; his channels are mediators in K_θ. Under the original K4 (iii), N would be computed on the shadow copy (CH1's fourth copy), at ×1 extra backward sweep.
- **May need-driven acts be remembered as her acts?** Unchanged: CH5's ϑ_N on the need tilt.

---

## 9. Sanity check (symbolic, not validation)

/tmp/claude-0/ci5/stein.py, a random 4-dimensional stalk, 2 body ports, 2 command units:
- Σ_τ ρ^τ (Aᵀ)^τCᵀΩCA^τ against the Stein fixed point: residual 1.3·10⁻¹⁵.
- E[BᵀPB] for B with entrywise variance s² against B̄ᵀPB̄ + s² tr(P)·I (Monte Carlo, 2·10⁵ draws): max error 2.5·10⁻³ on entries of order 1.
- Satiation (Ω = 0): P = 0, act = habit. Newborn (B̄ = 0): need gradient exactly 0.

---

## 10. Against the strongest line, both directions

**What this does that the line (CH1 with CH2–CH6) cannot.**
1. Regulate ahead: a pull when her present body is in its set region and her forecast is not. The line's present gate makes 𝒥 ≡ 0 there (Prop. 1).
2. Give caution, the curiosity metric and self-efficacy from one function, so CH5's three need-weighted pieces (Ω_t, 𝒞, 𝔊) become derivatives of N; the line has them as separate formulas.
3. Say where a need lives in her latent state (Prop. 3), and give a formal self-efficacy readout.
4. Place `ache.ages` on one constant of the need cost (κ_*), separate from every forgetting pace (CCH3 §8.2's demand that switches not sit on stability paces).

**What the line does that this cannot.**
1. Keep satiation in its strict present reading: under the line, a body at its set point is never pulled. Here it is pulled by forecast. If the operator reads IS-9 strictly, the gate must be read at τ = 0 and Prop. 5 is lost.
2. Be robust to forecast error: the present gate needs only the present body to stop pulling.
3. The line's horizon rollout under do(u) is per-candidate and needs no discount; this needs ρ when a chronic deficit is forecast.

---

## 11. How it bears on unity

The operator's goal is one operation, defined once. CCH3's reduction gives one box, two symmetries, one write rule and four actions per tick (predict, condition, write, intervene). This design adds **no fifth action and no write rule**. It uses the one thing every Markov operator has, its adjoint. Predict acts on measures (belief); its adjoint acts on functions. Replay (smoothing) is the adjoint applied to likelihoods of stored evidence; **the need is the adjoint applied to one innate function on her body**; the act chooses the input that lowers the pairing of the two. So the act's objective comes from the same operation that builds her state, in the exact sense that it is that operation's kernel, read the other way. Her state is a measure, her need is a function, and her act is their pairing.

It removes from the host's module count the present-weighted need cost, the separate caution formula and the separate regret metric (CH5 (J), (C), (DM-E)), which become one function and its derivatives. What remains un-unified: g_k's calibration rule (inherited; if CI1's one natural-parameter rule covers a precision on a pseudo-likelihood, it folds in), and ρ.

---

## 12. Summary

- **The operation in one sentence:** her need is the innate body cost on a satiable set region, transported back from her own body forecast through the adjoint of the same learned kernel that moves her belief forward, gated by whether that forecast leaves the set region, and her act lowers the pairing of belief and need under KL to her habit.
- **New:** the need cost as the adjoint of the state-building kernel with innate content only at the body; a forecast gate that keeps exact satiation while regulating ahead; caution, the curiosity metric and a closed-form allostatic self-efficacy as moments and derivatives of one function; the need's support as her body's observability Gramian.
- **Against the line:** it regulates ahead and unifies three need-weighted formulas; the line keeps satiation in the strict present sense and is robust to forecast error.
- **Unity:** no new action, state or write rule; predict and its adjoint carry belief and need, and replay is the same adjoint.
- **Weakest point:** satiation and need are only as right as her body forecast. The gate reads the forecast mean, so a forecast whose spread reaches beyond the set region does not pull, and a chronic forecast deficit needs the one innate discount ρ.
