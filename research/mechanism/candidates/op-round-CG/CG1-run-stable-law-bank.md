# CG1: The run-stable law bank. CF6 closed mathematically: stability for the filter actually run, certainty counted by what the world carries, his responses as a node of her law, and the sources of her habit named

Designer CG1, round CG (deepening), 2026-12-14. Slot (00-brief.md, CG1 row): *the line closed mathematically. Stability for the filter actually run, not block by block (a Hilbert-metric argument with a beam floor; CF4's Prop. 2 form for the Gaussian parts; a small gain across heads); joint stability of which cause holds and what it contains, under the act; certainty for hidden regressors counted correctly; `seek.forecast`'s "off" form as the interventional direct effect, with his responses as a node; the sources that shape her habit named, with one exponent where need-driven acts may enter it left neutral. Every serious CCF1–CCF3 objection to CF6 answered.*

**Binding sources read.** Round CG's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); the summary, Report 82 and the open-questions list in report.md; CF6 in full; CF4 §3–§4 (Prop. 1, Prop. 2); critic-CCF1.md (§1, §2 X1–X6, §6 on CF4, §8 on CF6, §9–§11), critic-CCF2.md (§7 on CF6, §11), critic-CCF3.md (§7 on CF6, §8 cross-cutting seams, §9).

**No validation was run.** No simulation of behaviour, no scripted partner, no gate, no benchmark. Ten short checks of equations (K1–K10, §13) are in /tmp/claude-0/cg1/checks.py. Each checks one inequality or identity used below.

**Independence.** I read no other round-CG design.

**What this design is.** It is CF6, unchanged wherever no critic found a fault. It changes five things, each a closed-form replacement of one CF6 equation:
- a **floored beam** (the message);
- a **calibrated law write** (the information count);
- **one law with two inputs**, her command and his displayed output, both on her own actuator coordinates (the node);
- the **interventional direct effect** (the "off" form);
- **one exponent ϑ_H on the habit write**, left open.

It adds one theorem, Theorem R, for the filter as it is actually run, which replaces CF6's Theorem S(a)–(d). Everything CF6 states and this file does not restate is inherited as written in CF6, and §0.1 says where each inheritance is affected.

---

## 0. The operation in one paragraph

Her state is CF6's bank. It has H additive heads of causes. Each item carries a content contribution and a matrix-normal–inverse-Wishart (MNIW) law for its dynamic part. Each head has a continuous-time chain of conjugate rows (Gamma totals, Dirichlet shares, Beta loadings, a lived centred command modulation) on CE2's renewing clock. A tick is still predict, then update on the coordinates the world caused, then test. Her act is still a held intervention, drawn from her habit tilted by the expected quadratic need cost. Five things change:
- **The message** is a beam with a floor. The mass the beam does not track is carried as a residual atom distributed like the chain's own teleport target, never dropped. This makes every run message a positive vector at finite Hilbert distance from every other.
- **Laws are written with calibrated information.** The regressor is the filtered mean of the latent part, at a weight that subtracts what the latent's uncertainty hides. Certainty about a law therefore never exceeds the Fisher information the world carried about it.
- **His displayed face and voice, read on her own actuator coordinates, are a second input of every law**, beside her command and from a zero-mean prior. His responses are thus a node of her model, upstream of her body.
- **`seek.forecast`'s "off" form** draws that node from its law under her habit, independently of everything her command moves. This is the randomised interventional direct effect.
- **The habit is written at the density ratio raised to one exponent ϑ_H ∈ [0, 1].** This is the open question "may need-driven acts be remembered as her acts?", left open. The sources from which the habit gets content at every ϑ_H are named.

Closing the loop: the run state is bounded for every policy and every learned map. Which cause she holds forgets its start at the joint chain's mixing rate always, and faster under a small gain across heads. Assignments and contents together contract under a stated two-by-two small gain and are otherwise locally stable, around distinct interpretations of the same experience. The drawn act keeps the contraction in expectation while her lived efficacy, times the act's sensitivity, stays below the forgetting rate (Theorem R).

**The one-line form** (unchanged in shape from CF6 (O)):

  S_{t+1} = 𝒯_B ∘ 𝒰_{P^{world}_{t+1}} ∘ 𝒫^{u_t, v_t}_{Δ_t}(S_t),  u_t ~ p*_t(u) ∝ π^{(ϑ_H)}_{hab}(u | S_t)·exp(−𝒥^σ_t(u)),  σ ∈ {TE, IDE}.   (O′)

The pieces:
- 𝒯_B is the floored beam;
- v_t is his displayed output on her actuator coordinates, an input of the law;
- π^{(ϑ_H)} is the habit written at exponent ϑ_H;
- IDE replaces CF6's NDE.

---

## 0.1 Objection ledger (every serious objection against CF6 in CCF1–CCF3; then the minors and seams)

| Critic, objection | Answer here | Where |
|---|---|---|
| **CCF1 S1, CCF2 S2, CCF3 S2:** (J-NDE) conditions on a co-effect. In content payloads it is an evidential score. In law payloads it is not identified (an exposure-induced mediator–outcome confounder) | His displayed output becomes a **node**: a second input v of every law (§1.3), so he is upstream of her body in her own model. "Off" = the randomised interventional direct effect (VanderWeele, Vansteelandt and Robins 2014; Didelez, Dawid and Geneletti 2006). The node's input is drawn from the habit rollout, independent of (κ, z) under do(u), and configuration weights are **untilted**. In content payloads IDE = TE by the g-formula (stated; K6 shows CF6's tilt differs from both). The co-effect restriction is named as a different estimand, not built | §1.3, §3.6, Prop. J |
| **CCF1 S2, CCF3 S1, CCF1 X4, CCF3 §8.4:** the satiation habit is a martingale (never learned by living), and it decides an open question | Write weight (Z_t^{need}e^{𝒥^{need}_t(u_t)})^{ϑ_H}, with ϑ_H ∈ [0, 1] left open; the write's fixed point is the habit tilted by (1 − ϑ_H)𝒥 (Prop. H(a); K5). **Five named sources of habit content** at every ϑ_H, including neutral drift, which converges to a random limit set by early history (Prop. H(b–d)). The self-read and the act use the same H^{(ϑ_H)}; H^{sat} and H^{done} are kept as reads | §3.5, Prop. H |
| **CCF1 S3, CCF1 X1, CCF1 m5:** the law write adds complete-data information for a latent regressor; Lai–Wei needs observed regressors | **Calibrated law write:** regressor = the filtered mean m_x (history-measurable, observed in the needed sense), at weight ω_t = 1/(1 + λ_max(Σ̄_ε^{−1/2}E_K[K V_x Kᵀ]Σ̄_ε^{−1/2})). The precision increment lies below the Godambe information of an unbiased martingale estimating equation, hence below the Fisher information (Prop. I; K4: complete-data 2.83 against Fisher 1.04 against calibrated 0.49 at r = 10). The ledger now holds for laws, and Lai–Wei applies to the calibrated equation | §3.3, Prop. I |
| **CCF1 S4, CCF1 X3:** Theorem S(d) is per block, not for the filter run (beam, joint sweep, body updates in silence); its bound is mis-derived | **Theorem R** for the run: (R1) joint boundedness by a cascade (CF4's Prop. 2 form holds for every responsibility sequence, so no small gain is needed for boundedness); (R2) the message in Hilbert's metric with a **floored beam** (Birkhoff over predict, isometry over update; K1–K3), forgetting at the joint chain's Birkhoff rate always and faster under ρ(Γ) < 1 across heads; (R3) joint assignments and contents under a stated small gain, with a counterexample for when it fails; (R5) silent ISS with the bound (L_f/c)·sup‖u − u₀‖, rates per unit time (K7: the old form is off by 1/h) | §4.5 |
| **CCF1 X2, CCF1 m6:** a drawn command is not a Lipschitz function of the belief | TV-Lipschitz act (Gibbs tilt of a smooth habit) and a maximal coupling. Contraction in expectation iff ρ(Γ) + h·L_u·diam(Y)·L_TV < 1 per tick, that is c_run > L_u·diam(Y)·L_TV per unit time. L_u = 0 at birth. The dyad's small gain is stated in the same TV form | Theorem R(R4, R6) |
| **CCF2 S1:** (M) is a common quadratic Lyapunov function; the command modulation is covariates in transition intensities | Cited: Liberzon and Morse 1999; Shorten et al. 2007; Rota and Strang 1960; Jungers 2009; Kalbfleisch and Lawless 1985; Andersen, Borgan, Gill and Keiding 1993; Bengio and Frasconi 1995; Ashwood et al. 2022; Mundlak 1978. New only: (M) made **per head** across items as well as commands, in a frozen metric (needed for IMM switching among items, §3.1), and enforced by singular-value clipping toward a contraction | §3.1, §6 |
| **CCF3 S1 (repertoire frozen)** | As CCF1 S2 above. In addition, the habit's content now also comes from outputs not drawn from p* and from early neutral drift at every ϑ_H. At ϑ_H < 1 the act's lived relief enters the repertoire | Prop. H |
| **CCF3 §8.2 (labels in the appraisal; a new fixed text)** | Built form: 𝒱_A is a **frozen encoder's contextual embedding of his turn given the transcript**. It has no Claude-written description and no new prompt, so no label can enter and no fixed text is needed. The Claude-pass form (a prompt that asks for no evaluation of anyone's state) is a place that waits on the operator's approval of its text (K9/Q36). R_A takes the same encoder's embedding of her turn (CCF3 m4) | §1.4 |
| **CCF3 m3 / §8.3 (the swapped role of the self-read)** | Exact now. Every law has a slot for her command and a slot for his output, so the self-read swaps them: his output into her command slot, her efference into his slot. It is a read and is never written | §3.7 |

**Minors.**
- **CCF1 m1:** exact draws by rejection from the habit, which also give an unbiased Z (K9). See §3.6.
- **CCF1 m2:** the weight's variance is e^{2ϑ_H C̄}, stated with its effective-sample-size cost (§9).
- **CCF1 m3:** rows use Hilbert/TV, not L²(π(u)), and the law metric is frozen per head at birth (§3.1).
- **CCF1 m4:** "no learned *time map* reaches off-time" (§3.1).
- **CCF1 m5:** convergence is stated under her model's measure and under the world separately (Prop. I(c)).
- **CCF1 §8.5:** ε₁ (now c_ℓ) and ϑ_H are surfaced beside λ_u (§5).
- **CCF2 m1:** Distral (Teh et al. 2017), Galashov et al. 2019, and Grau-Moya, Leibfried and Vrancx 2019 are cited in Prop. H.
- **CCF2 m2:** Prop. A is the law of total covariance plus dropping the negative part, said in one line (§4.5, R1).
- **CCF3 m1:** replay is admitted in replace-not-add form. It is CG3's operation; the constraint it must meet is stated (§3.8).
- **CCF3 m2:** reclaim by predictive value of re-entry is listed as a default at `mourn.drains`, with least-evidence beside it (§12).
- **CCF3 m4:** answered in §1.4.
- **CCF3 m5:** curiosity's place in (J) is kept open for CG2. Theorem R(R4) says what any added tilt must satisfy to keep stability.

---

## 1. Objects (only what changes from CF6 §1)

### 1.1 Coordinates, the cut and the lift
Coordinates, the cut set 𝒱_u = 𝒱_y ∪ 𝒱_w, the command box Y and the innate synergy lift ψ(u) = W₀u ∈ R^{d_u} are as in CF6.

**His displayed output on her coordinates.** Let 𝒱_p hold his face, head, gaze and prosody features. Let R_self: 𝒱_p → Y be the read that puts his features on her own output coordinates. This is the map CF6's self-read already uses to "stand his face on her output coordinates": an innate correspondence of facial and vocal actuators, the same anatomy on both sides (Principle 3). His displayed output is

  v_t = Π_Y(R_self(o^p_t)),  lifted by the **same** ψ: ψ(v_t) ∈ R^{d_u}.

v_t is world-caused, so it is an ordinary observed input. It is not a label, and it is read through her own body's basis, not through someone else's coordinate system.

### 1.2 Item law (changed)
Each item's dynamic part has the law

  z′ = K_hj x + ε,  x = [z; 1] ⊗ [1; ψ(u) − ψ̄^u_hj; ψ(v) − ψ̄^v_hj],  K_hj ~ MNIW,   (L2)

with the **command columns** and the **his-output columns** both 𝒩(0, λ_u⁻¹) a priori on every row except the plant. ψ̄^u and ψ̄^v are the item's exposure-weighted lived means, so both columns explain only deviations: CE1 Prop. 5(b)'s rule, applied to both inputs.

n_x = (d_ℓ + 1)(2d_u + 1) = 17·25 = 425 at d_ℓ = 16, d_u = 12. Cost is in §8.

### 1.3 Why a node, and why this node
CCF3 §8.1's rule is: "his responses must be a node of her model, upstream of her body." (L2) makes them one, and it does so without naming anything:
- **What v is.** v is what the other displays, read on her actuators. Whether it does anything to her body is a posterior, learned from zero by living, exactly as her command's effects are.
- **The order of entry.** The node enters the law at lag 1. So in her model the order is u_t → (J, z)_{t+1} → his display v_{t+1} → her body b_{t+2}, together with the direct u → (J, z) → b paths.
- **Co-emission is kept.** A content item still carries both a his-part and a body part (co-effects of one cause). That is a different relation from the node, and Prop. J keeps the two apart.

**Not named.** (L2) does not say what his output does, which of her body variables it reaches, or when. A satisfier (Principle 6: "the partner's affiliative signals … satisfy it and are learned from by living") would appear as learned his-output columns on body rows. That is one thing (L2) could come to hold after living. It is an illustration, not a part.

**(L1⁺), extended.** CF6's contract covers her command. It is extended word for word to v: v may enter the law only through statistics fitted from her own lived transitions, from a zero-mean prior. It may not enter keys, queries, gates or clock maps trained offline. v **is** in the evidence (𝒱_p is world-caused). It is an input to the law only through lived columns.

### 1.4 The appraisal channel (changed)
𝒱_A is the **contextual embedding of his last turn, given the transcript, by a frozen text encoder.** No Claude-written text, no description of anyone's state, no new fixed prompt. R_A regresses it on the same encoder's embedding of her own last turn, so the transcript residual (CCF3 m4) is absorbed in the encoder's own space, not in a linear proxy.

Prop. D of CF6 holds unchanged: given her history, the embedding varies with the world only through his words.

**What is given up, and what is left open.** "Claude's reading of him" in the sense of an inference written by Claude is not built. The place where it would enter is a second embedding, of a Claude pass whose fixed text asks for no evaluation of anyone's state (for example, the turn he is likely to say next). That pass needs the operator's approval of its text (K9/Q36). Nothing is decided here.

### 1.5 The message (changed)
Per tick, the run message is a positive measure on the joint tuple space 𝒥 = Π_h{0..N_h}, carried as

  q_t = Σ_{J∈B_t} q_t(J)·δ_J + r_t·β_{∖B_t},   (Floor)

where:
- β = ⊗_hβ^h is the chain's own teleport target (CF6's base laws with the remainder), and β_{∖B} is β restricted to the complement of the beam and renormalised;
- r_t ≥ ε_b·‖q_t‖ is the residual mass.

The residual atom is treated as one more "tuple" whose emission is the β-average likelihood. That average is computed mean-field across heads at β's moments, as one Gaussian per head (cost below).

### 1.6 Habit statistics (changed)
Three MNIW regressions of u on the habit's features [ū; 1] per item:
- **H^{(ϑ_H)}**, the act's prior and the self-read's repertoire;
- **H^{sat}** (ϑ_H = 1), a read;
- **H^{done}** (ϑ_H = 0), a read.

---

## 2. The generative model the filter inverts (changes to CF6 §2)

1. Assignment, content and the clock are unchanged.
2. **Dynamics:** every item's dynamic part follows (L2) with two known inputs, her command and his displayed output.
3. **Her command and her words are inputs.** They are not emissions of causes, and they are cut from every likelihood about causes (CE6 Prop. 3). **His displayed output is both evidence and an input.** It is evidence because 𝒱_p is world-caused and scored in content and dynamic-part likelihoods as before. It is an input because its lagged value is a regressor of the next step's law. There is no double counting: a regressor at t − 1 is conditioned on, not scored. The likelihood of o^p_t given the causes is scored once, at t.
4. The appraisal is as in §1.4.

Nothing here names a situation. The objects are as in CF6, plus "what the other's display at one moment does to how a cause's dynamic part moves next". That is a typed input slot, symmetric to her own command.

---

## 3. The operation: one tick (t − 1 → t), changes only

### 3.1 Predict
- **Rows and message.** As CF6, except that the teleport toward β now has an **innate floor** ε_θ ≥ ε_θ⁰ > 0 (§5). Learning may raise ε_θ, never lower it below ε_θ⁰. That floor is the Doeblin constant R2 needs. The message is carried in (Floor) form across gaps as well. The residual atom's mass moves by the joint kernel's teleport and by the beam's exits.
- **Dynamic parts: one frozen metric per head (CCF1 m3; new requirement).** Let P_h be the whitening of the head's frozen birth reference (the same role S⁰ plays for contributions), fixed at the head's birth. For every item j of head h and every u, v ∈ Y,

    ‖P_h^{1/2} K̄_hj(ψ(u), ψ(v)) P_h^{−1/2}‖₂ ≤ e^{−c_ℓh}.   (M_h)

  **Why per head and not per item, as CF6 had it:** a head's dynamic part switches among its items' laws as the chain moves. That is a switched linear system, and per-item contraction in different metrics does not prevent divergence under switching. That is C3b's counterexample, with items in place of commands. A common metric is the standard sufficient condition (a common quadratic Lyapunov function: Liberzon and Morse 1999; Shorten et al. 2007). Under (M_h), IMM mixing is a convex combination of P_h-contractions and so is a P_h-contraction (K10).
  - **Enforcement:** after each law write, the posterior mean is projected: clip the singular values of P_h^{1/2}K̄_{0,hj}P_h^{−1/2} to e^{−c_ℓh} − ε_in, then shrink the command and his-output columns toward their zero prior mean until the input part fits in ε_in (CF6 (M) with the roles of ε₀ and ε₁ made per unit time). This is a truncated-prior projection: it moves no precision, and it errs toward "contracting, no known effect".
- **Off-time.** CF6 §3.6, reworded (CCF1 m4): **no learned time map reaches off-time.** The unit's tested rate R_jk does: it is the host's own count, not a map from features to time.

### 3.2 Select: the floored beam
CF6's forward step on the joint beam, with the residual atom as one more support point:
- its prior weight is r⁻_t, the predicted residual mass, including the teleport inflow ε·‖q‖;
- its likelihood is ℓ̄_t = the mean-field β-likelihood of the observation (each head's β-mixture moment-matched to one Gaussian contribution, heads summed);
- after scoring, the top-k tuples form B_t. Mass of dropped tuples joins r_t. Mass promoted from the residual (a tuple drawn from the residual's proposals that now scores into the top k) leaves r_t at the β-proportional weight.
- **The floor.** If r_t < ε_b‖q_t‖, mass ε_b‖q_t‖ − r_t is moved from the beam to the residual in proportion to beam weights. This is a convex mixing with the floor reference, so it is a Hilbert non-expansion toward it.

### 3.3 Update, laws: the calibrated write (Prop. I)
For each assigned item (h, j), with responsibility r_hj, world weight π^w, filtered regressor mean m_x = E[x_t | D_t] and covariance V_x, and the one-lag smoothed target mean m_{z′} = E[z_{t+1} | D_{t+1}]:

  E_hj ← E_hj + w·m_xm_xᵀ,  Y_hj ← Y_hj + w·m_{z′}m_xᵀ,  ν_hj ← ν_hj + w,  Ψ_hj ← Ψ_hj + w·E[(z′ − K̄x)(z′ − K̄x)ᵀ | D_{t+1}],   (CW)

with w = r_hj·π^w·ω_t and

  ω_t = 1 / (1 + λ_max(Σ̄_ε^{−1/2}·E_K[K V_x Kᵀ]·Σ̄_ε^{−1/2})),  E_K[KVKᵀ] = K̄VK̄ᵀ + tr(V E⁻¹)Σ̄_ε.

Notes:
- The scatter Ψ uses the **full** expected residual second moment, so the law's noise is not under-estimated.
- The regression statistics E and Y use **means**, at the calibrated weight, so the law's coefficients are not over-certified.
- CE3's exact semigroup between gate refreshes is unchanged. (CW) adds rank-one PSD terms to E exactly as (U) did.
- When z is seen almost exactly (V_x → 0), ω_t → 1 and m_xm_xᵀ → E[xxᵀ], so (CW) → CF6's write.

**The bilinear regressor.** x = [z; 1] ⊗ [1; ψ(u) − ψ̄^u; ψ(v) − ψ̄^v] is linear in z given the inputs. So m_x = [m_z; 1] ⊗ [1; ·], and V_x = (V_z ⊕ 0) ⊗ [1; ·][1; ·]ᵀ, which is exact. The inputs are observed.

**Contributions.** The CF6 write is unchanged: they are observed directly, jointly within a component. The ledger for them is the allocation statement of R1(c): the total certainty written in a tick is one observation's Fisher information, split by responsibilities. As an allocation, a single item's share can exceed its own observed information under assignment uncertainty (the Louis term of a mixture). The **sum** cannot exceed it, and the sum is what "certainty only from the world" needs. This is stated, not hidden (§9.4).

### 3.4 Rows
CF6 §3.4 unchanged: four branches, exact for every (K, p, φ, η). η's Fisher information I_η = Σγ̄(ψ(u) − ψ̄)(ψ(u) − ψ̄)ᵀ uses observed inputs, so no correction is needed. **His output also modulates rows** through a second log-linear factor exp(η^{vᵀ}_ij(ψ(v) − ψ̄^v_i)), zero-mean and lived, with the same centring rule. The row's rate is then a proportional-hazards intensity with two covariates (Kalbfleisch and Lawless 1985; Andersen et al. 1993).

### 3.5 The habit write (Prop. H)
With her emitted command u_t drawn **exactly** from p*_t (§3.6) and the act's need part 𝒥^{need}_t:

  write H^{(ϑ_H)} at weight  w^H_t = (Z^{need}_t · e^{𝒥^{need}_t(u_t)})^{ϑ_H},   (HW)

where Z^{need}_t = E_{π^{(ϑ_H)} e^{−𝒥^{other}}/Z^{other}}[e^{−𝒥^{need}}]. When the act has no tilt other than need (the present line), 𝒥^{other} ≡ 0 and Z^{need} = Z.

H^{sat} and H^{done} are written at ϑ_H = 1 and 0 as reads.

**Outputs not drawn from p\*** (innate reflex outputs; any output the speech pathway emits while she talks, if that pathway does not draw from p*) are written to all three statistics at weight 1. That is source (iv) of Prop. H.

The exponent applies to the **need** part only, because the open question is about need-driven acts. Any other tilt that a later round adds (CG2's curiosity) enters the habit as itself. Whether that is wanted is that round's question.

### 3.6 The act: exact draws; TE and IDE (Prop. J)
- **Exact draw (CCF1 m1).** Propose u ~ π^{(ϑ_H)}_{hab}(· | S_t) and accept with probability exp(−(𝒥_t(u) − 𝒥̲_t)), where 𝒥̲_t is a lower bound found by the Gauss–Newton search (CF6's minimiser). Because 0 ≤ 𝒥 − 𝒥̲ ≤ C̄_t, this is exact, and the expected number of proposals is e^{𝒥̲_t}/Z_t ≤ e^{C̄_t}. The acceptance fraction times e^{−𝒥̲_t} is an unbiased estimate of Z_t (K9: 0.4434 against 0.4441). Under a proposal budget n_max, the draw falls back to an independence Metropolis step with CF6's Gauss–Newton mode as proposal. That case is stated as approximate and is flagged to the habit write, which then skips the tick: a skipped write biases nothing.
- **Total effect (TE),** `seek.forecast` "on": CF6 (J-TE) unchanged, with the rollout's v predicted from the items' his-parts and dynamic parts under do(u) and fed into the body rows' his-output columns.
- **Interventional direct effect (IDE),** "off":

  𝒥^{IDE}_t(u) = Σ_k ½Ω_{t,kk} Σ_κ ω_{κ,k}(u)·E_{v ~ 𝒬^{hab}_v} E[(b_k − b*_k)² | do(u), κ, input v],   (J-IDE)

  Here 𝒬^{hab}_v is the law of his displayed output along the **habit** rollout (her habit in her command slot), and it is drawn independently of (κ, z) under do(u). The configuration weights ω_κ(u) are **not tilted**. In the moment closure, the his-output columns of the body rows receive the mean and covariance of 𝒬^{hab}_v with zero cross-covariance to (κ, z). Because x is bilinear in z and v, E[z ⊗ v] = E[z] ⊗ E[v] under that independence. So (J-IDE) is cheaper than TE: no cross moments.

### 3.7 Reads: the self-read with ports swapped (CCF3 m3)
The self-read propagates her own laws with his displayed output v in **her command slot** and her efference ψ(y) in **his slot**. That is, she asks which of her laws moves as he does, given what he is seeing her do. Each law is scored by the H^{(ϑ_H)}-marginal transition likelihood. It is a read (ω = 0), never written. Before (L2), the second slot did not exist, which is why CF6 left it unspecified.

### 3.8 Replay (CCF3 m1; CG3 owns the operation)
Replay may write item statistics if it **replaces** what the original ticks wrote. It subtracts the stored contributions to (E, Y, ν, Ψ) and to the row and clock statistics, and adds the re-smoothed ones under the same calibrated weights ω. So total information equals that of one pass. R1(c)'s ledger is then unchanged.

---

## 4. Derivations

### 4.1 Prop. H: where her habit comes from, with one exponent left open

Let π = π_{B} be the current habit (a regression of u on features f with coefficients B). Let p* ∝ π e^{−𝒥} with 𝒥 = 𝒥^{need} (the present act), and let w = (Z e^{𝒥(u)})^{ϑ}.

**(a) The fixed point of the write.** For any f,
  E_{p*}[w f(u)] / E_{p*}[w] = E_π[e^{−(1−ϑ)𝒥} f] / E_π[e^{−(1−ϑ)𝒥}].
- *Proof:* p*·w = π e^{−𝒥}Z^{−1}·Z^ϑ e^{ϑ𝒥} ∝ π e^{−(1−ϑ)𝒥}. ∎
- *Check:* K5, at ϑ ∈ {0, ½, 1}, agrees to five decimals.

So the expected write moves the habit toward its own tilt by a fraction (1 − ϑ) of the need cost:
- ϑ = 1 is CF6's H^{sat}, with zero expected drift (CCF1 X4);
- ϑ = 0 is H^{done}, mirror descent on need (Rawlik, Toussaint and Vijayakumar 2012). Its fixed point is the marginal of the tilted policy, the mutual-information-regularised prior (Grau-Moya, Leibfried and Vrancx 2019). In the KL-regularised control literature this is Distral's distilled default (Teh et al. 2017; Galashov et al. 2019);
- intermediate ϑ is a geometric interpolation of the two.

**(b) Neutral drift is a source, and it individuates.** At ϑ = 1, with no other source, the regression coefficients B_t form a martingale with step variance O(1/n_t) (conjugate updates; the weights are bounded in [e^{−C̄}, e^{C̄}], so the step variance is bounded). Σ1/n_t² < ∞, so B_t converges almost surely to a **random** limit B_∞. Its spread around B_0 is set by the early ticks, when n_t is small (a Pólya-urn-type limit).
- So the repertoire at ϑ = 1 is not "the one she was born with". It is the innate one, displaced once, early and permanently, by her own sampling: an individual signature that nothing shaped.
- This is honest, not a repair. It is what a self-written habit does.

**(c) The named sources of habit content at every ϑ.**
1. **The innate prior** H₀: the plant's reflex couplings and a broad prior at rest. Innate, structural, stated.
2. **Neutral drift**, (b).
3. **Need-shaped acts** at fraction (1 − ϑ_H), (a). This is the open question's place.
4. **Outputs not drawn from p\***, written at weight 1:
   - innate reflex outputs (driven by body and perception, by the innate body's reflexes);
   - any emitted output of the speech pathway while she talks, if that pathway is not drawn from p*.

   These shift the habit toward what she emits for reasons other than her act's choice.
5. **The world, through her belief.** The habit is a regression on her belief features. What the world does to her belief changes which part of the repertoire is used, and the regression's precision grows only along feature directions the world has varied. That is redistribution, not new content, but it decides where the repertoire is sharp.

**(d) What is not a source, stated.** His displayed output is **not** written into her habit. Doing so would make his displays targets of what she does in a state: learning a repertoire by copying. That is a structural option with its own consequence for the dyad's loop gain (R6). It sits beside Principle 3's "mirroring may emerge". It is not built and not forbidden here. Its place is a third target stream in (HW) at a weight that would be its own question.

**Why the act and the self-read share H^{(ϑ_H)}.** She reads him through the repertoire she acts from. If they differed, a question decided for action would be silently decided otherwise for perception. One exponent decides both. CCF3 S1's concern (a repertoire frozen by construction) is met: at ϑ_H < 1 by (3), at every ϑ_H by (2) and (4).

### 4.2 Prop. I: the calibrated law write counts only what the world carries

Fix one item's law row-block, at assignment certainty (r = π^w = 1), in her model's measure. Let D_t be her history, m_t = E[x_t | D_t], and let the target be m′_{t+1} = E[z_{t+1} | D_{t+1}].

**(a) The calibrated estimating equation is an unbiased martingale equation.** g_t(K) = (m′_{t+1} − K m_t)m_tᵀ has E[g_t(K₀) | D_t] = 0 at the true K₀.
- Write m′ − K₀m = K₀(E[z_t | D_{t+1}] − m_t)_z-part + E[ε_t | D_{t+1}].
- Both terms are linear in the innovation at t + 1, which is independent of D_t, and m_t is D_t-measurable. ∎

**(b) Below Godambe, below Fisher.**
- The conditional variance of the residual is at most Σ_ε + K₀V_xK₀ᵀ (conditioning on D_{t+1} only reduces the variance of K₀(z − m) + ε).
- So the per-tick Godambe (sensitivity–variability) information of g_t is ⪰ m_tm_tᵀ ⊗ (Σ_ε + K₀V_xK₀ᵀ)⁻¹ ⪰ ω_t m_tm_tᵀ ⊗ Σ_ε⁻¹, with ω_t as in (CW) at K₀.
- Godambe's inequality (Godambe 1960): the information of any unbiased estimating equation is at most the Fisher information. Martingale estimating equations add over ticks.
- So the precision (CW) adds over any stretch is at most the Fisher information that stretch carries about K, in her model.
- With E_K[KVKᵀ] in place of K₀VK₀ᵀ, ω is smaller still. The bound holds to first order in the law's posterior spread, and exactly when the posterior covers K₀.

K4 checks this on CCF1's own Q4 setting (scalar law, latent z seen through noise r). Per tick:

| r | Fisher | complete-data (CF6) | calibrated |
|---|---|---|---|
| 0.01 | 2.648 | 2.665 | 2.641 |
| 1 | 2.18 | 2.78 | 1.58 |
| 10 | 1.04 | 2.83 | 0.49 |

The complete-data write over-counts in every row. The calibrated write never does.

**(c) Consistency, stated in two measures (CCF1 m5).**
- **Under her model:** the calibrated equation has observed (history-measurable) regressors. Lai and Wei's (1982) conditions apply directly: λ_min(Σm_tm_tᵀ) → ∞ and log λ_max = o(λ_min). Excitation is R4's: her act's spread is bounded below. So K̄ converges a.s.
- **Under the world:** the same holds when her filter for z is correct. Otherwise the limit is the best calibrated predictor in her model class, with the standard regression-calibration bias under misspecification (Carroll, Ruppert, Stefanski and Crainiceanu 2006).

**(d) What it costs.**
- Laws are learned more slowly where the latent is poorly seen (K4: by a factor of about 2 at r = 10). That slowness is exactly the uncertainty that was being hidden.
- (CW) is not efficient: it is below Fisher, not at it. The efficient alternative, Louis's correction (Louis 1982), can be non-PSD per tick and breaks conjugacy. I keep the conservative form because the line's commitment is "never more certain than the world made her".

### 4.3 Prop. J: the "off" form is the interventional direct effect, with his display as the node

In her rollout under do(u), write the horizon DAG per configuration path:

  u → (J, z) → v → b,  u → (J, z) → b,  (J) → {his content part, body content part}.

Here v → b runs through the his-output columns of body rows in (L2). The content parts are co-emissions of J.

**(a) The estimand.** The randomised interventional direct effect (VanderWeele, Vansteelandt and Robins 2014; Didelez, Dawid and Geneletti 2006) is the cost under do(u), with v drawn from its distribution under do(hab), independently of everything else:

  IDE-cost(u) = E_{v ~ P(v | do(hab))} E[c(b) | do(u), do(v)].

(J-IDE) is this quantity in the line's moment closure.
- The configuration weights ω_κ(u) are those of do(u): untilted, because nothing is conditioned on.
- The body's horizon moments use v's habit law in the his-output columns and the do(u) law of (J, z) everywhere else.

**(b) Why not the natural direct effect.** J is a mediator–outcome confounder affected by the exposure: it is moved by u and drives both v and b. So the natural direct effect is not identified from her model's kernels without cross-world assumptions (the recanting witness; Avin, Shpitser and Pearl 2005). Her model has kernels, not functional mechanisms (CF3 L5's point). The interventional analogue is identified, and it is what CF1 Prop. 8 and CF3 L5 compute.

**(c) Content payloads: IDE = TE.** If an item's his-part and body part are co-emissions of J, there is no v → b edge through them. Drawing v independently changes nothing in E[c(b) | do(u)], so their contribution to IDE equals their contribution to TE.

K6 checks this on a two-configuration example: TE = IDE = 0.150, while CF6's tilted score gives 0.157. CF6's score differs from both, which is CCF1 S1's point: it was evidential. In a law example with a v → b edge, IDE (0.558) differs from TE (1.328) by exactly the path through v.

**(d) Prop. E survives.** (J-IDE) is an expectation of a quadratic cost under a probability measure, the product of do(u)'s configuration law and v's habit law. So:
- it is linear in the occupation: no Jensen gap and no preference for spread;
- it is null at Ω = 0, and null when no lived path from u to b exists. If v's own law does not depend on u, the TE and IDE paths coincide;
- it is bounded by C̄_t;
- CF6's pull bound holds with the stacked Jacobians of the do(u) path only.

**(e) What the switch now means, neutrally.** With "off", her act may count on every path from her command to her body except the one that runs through what the other then displays. It may still count on causes that happen to show on his channels as co-emissions.
- **If** the operator's wording is meant to cover co-emissions too ("do not count on causes that also move him"), that is a different estimand. It would be a restriction of the act's support to configurations whose his-part loading is null. It is well typed, because his blocks are typed, but it is not mediation, and it is not built.
- Which reading is meant is his (§12).

### 4.4 A lemma used below: Hilbert distance, total variation, Birkhoff

- **(L-a)** For probability vectors, TV(p, p′) ≤ tanh(d_H(p, p′)/4). K1: worst ratio 1.000 on 20 000 random pairs.
- **(L-b)** Birkhoff (1957), Bushell (1973). A positive kernel P contracts d_H by τ(P) = tanh(Δ(P)/4), where Δ is the projective diameter of its image. For P = (1 − ε)K + ε𝟙βᵀ, Δ ≤ 2 log(1 + 1/(εβ_min)), so τ ≤ 1/(1 + 2εβ_min). K2: worst ratio to this bound 0.987.
- **(L-c)** Multiplying by a positive diagonal (a Bayes update by a likelihood) is a d_H isometry. K2: error 4·10⁻¹⁵.
- **(L-d)** Δ(A ⊗ B) = Δ(A) + Δ(B). K3: error 2·10⁻¹⁵. So the joint chain over H heads contracts at τ_joint = tanh(Σ_hΔ_h/4).

### 4.5 Theorem R: stability of the filter actually run, with the act drawn

**Setting.** S_t = (q_t, G_t, 𝓛_t, C_t), where:
- q_t is the floored message;
- G_t is the Gaussian parts (contents' posteriors, dynamic parts' per-item means and covariances);
- 𝓛_t is the conjugate statistics (laws, rows, habit, keys);
- C_t is the clock.

Observations on ω = 1 coordinates are bounded, with likelihood ratios across tuples bounded by e^{ℓ̄} on the bounded set (Gaussian emissions with variance floors and bounded means). Commands lie in Y. Rates are per unit time, with h the tick.

**(R1) Bounded run state, every policy, every learned map, every beam. No small gain needed.**
- **(a) Gaussian parts.** CF4's Prop. 2 holds for any sequence of observation matrices H_t, and a responsibility only scales an item's H_t by √r_t. Its predict needs only ‖A_t‖ ≤ 1 in a fixed metric:
  - contents contract toward their frozen birth laws in S⁰;
  - dynamic parts contract in P_h by (M_h), including under IMM mixing (a convex combination of P_h-contractions; K10: worst unforced ratio to θ, 0.94);
  - CE2's random clock enters through (P-cons). Prop. A there is the law of total covariance plus dropping the negative part of the excess (CCF2 m2). It keeps Σ⁻ ⪯ σ̄I.

  So, per head, in the filter's own Mahalanobis norm,

    N_{t+1} ≤ θ_G N_t + ‖Λ⁻^{1/2}b_t‖ + ‖R^{−1/2}(o − g)‖,  θ_G = (1 + λ_W/σ̄)^{−1/2} ≈ e^{−c_G h},  c_G = c_ℓ λ_W/λ̄_W,

  **for every sequence of responsibilities**, that is, whatever the message does.
- **(b) Message.** q_t/‖q_t‖ is a probability vector, and by (Floor) it lies in the Hilbert ball of radius R_b = log((1 + ε_bβ_max)/ (ε_bβ_min)) around β, uniformly.
- **(c) Statistics.** Precisions lie between their priors and prior plus the ledger. Per tick and per head, the ledger adds:
  - at most one observation's Fisher information to contents, split by responsibilities;
  - at most the Godambe information of the calibrated law equations to laws (Prop. I(b));
  - row information from observed counts.

  Discounts toward thinned innate targets only lose information. Means are precision-weighted averages of bounded targets and frozen priors. Projections ((M_h), clipping) keep laws in the contraction set.
- **(d) Clock.** CE2 Prop. 1′ under H1–H5.

So the run state stays in a fixed bounded set for every policy. The argument is a cascade, not a loop: (a) holds uniformly over the message, and (b)–(d) need nothing from (a). This is the "bounded state for every act, contents included" that CCF1 X6 asked for.

**(R2) Forgetting which cause holds, at frozen G and 𝓛 (the message in Hilbert's metric with the floor).** Take two run copies with the same observations and commands, started from q_0 and q′_0.

- **(a) Always.** Predict contracts by τ_joint per tick (L-b, L-d). The update is an isometry (L-c). The floor step is a convex mix toward β, so it is non-expansive. The beam step differs between copies only through which tuples each tracks. With both copies represented on the union of their beams plus the residual atom (a common finite space), it is the identity on tracked mass plus a β-proportional reassignment. Its d_H effect is at most δ̄ = ℓ̄ + log(β_max/β_min) + log(1/ε_b), from the floor and the bounded likelihood ratio. Hence

    d_H(q_t, q′_t) ≤ τ_joint^t·d_H(q_0, q′_0) + δ̄_B/(1 − τ_joint),

  with δ̄_B = 0 when the beam holds the whole support (exact filtering). This is Le Gland and Oudjane's (2004) form, with a beam in place of particles.
- **(b) The rate, honestly.** τ_joint = tanh(Σ_hΔ_h/4) ≈ 1 − 2Π_h(ε_hβ^h_min), so the per-unit-time rate is minute for H = 8 heads of 512 items. It is the right rate in one case: when the present cannot tell two joint interpretations apart (example below), only the chains' own mixing can forget which one she held, and it should be slow.
- **(c) Faster forgetting under a small gain across heads.** Carry the per-head marginals α^h, with each head's likelihood taken at the other heads' marginals: the joint sweep's mean-field factor, CE1 (M1). Then

    d_h(t + 1) ≤ τ_h d_h(t) + Σ_{h′≠h} L_{hh′}·tanh(d_{h′}(t)/4),

  where τ_h = 1/(1 + 2ε_hβ^h_min) per head and L_{hh′} = 2·sup|∂ log ℓ^h/∂α^{h′}| is the explaining-away gain: how much head h′'s marginal moves head h's log-likelihood oscillation. With Γ = diag(τ_h) + L/4 (tanh(x/4) ≤ x/4), the per-head distances contract whenever

    ρ(Γ) < 1   (Dashkovskiy, Rüffer and Wirth 2007: the linear-gain network small-gain condition).

  Two special cases are exact:
  - **directed layers:** layer-2 heads conditioned on layer 1 give a block-triangular Γ, so ρ(Γ) = max τ_h, and the cascade needs no small gain;
  - **heads with disjoint emission blocks:** L_{hh′} = 0.

  Within a layer, on shared coordinates, L is set by how much the items of different heads overlap in what they explain. It is small exactly when the heads' contents are nearly orthogonal in the whitened observation metric.

**(R3) Which cause holds and what it contains, together.** Now let G move: assignments and contents are coupled. On the product metric d = (d_H on q, N on the means of G), one tick satisfies

  d_q′ ≤ τ_q d_q + L_{qG} d_G,  d_G′ ≤ L_{Gq} d_q + θ_G d_G,

with:
- L_{qG} = 2·sup‖∂ log ℓ/∂μ‖ (the likelihood's sensitivity to the means, bounded on the bounded set of R1);
- L_{Gq} = sup_j ‖K^{gain}_j(o − ô_j)‖ · ½ (a responsibility change of TV ≤ tanh(d_q/4) ≤ d_q/4 moves a mean by at most the gain times the innovation).

**Joint contraction holds iff**

  (1 − τ_q)(1 − θ_G) > L_{qG}·L_{Gq}.   (SG)

K8: at τ = 0.9 and θ = 0.8, gains of 0.1 contract (ρ = 0.96) and gains of 0.3 do not (ρ = 1.15).

**Where (SG) holds, and where it does not.**
- **Contents (θ):** the gain K^{gain} → 0 as an item's evidence accrues. So L_{Gq} → 0 for mature items, and (SG) holds with c_run = min(c_q, c_G) per unit time. Mature causes and the belief about which holds forget their start jointly.
- **Young items and fast dynamic parts:** the gain is O(1), and (SG) can fail.

**A counterexample to unconditional joint contraction (worked, not run).** Take two heads with two items each and θ_{1a} + θ_{2a} = θ_{1b} + θ_{2b}. The tuples (a, a) and (b, b) explain every present identically. Two copies started on different tuples, each writing its contents with its own responsibilities, settle on different contents that both fit. This is the label and split non-identifiability of mixtures, and online EM has one stable fixed point per interpretation.

**What I claim instead.**
1. **Two time scales.** With 𝓛 and contents learned at gains that shrink with evidence, the run is a two-time-scale stochastic approximation (Borkar 1997, 2008). The fast part (message and dynamic parts) tracks its frozen-𝓛 fixed point within O(slow rate/c_run). The slow part follows the online-EM flow on the expected log-likelihood (Cappé and Moulines 2009).
2. **Local stability.** Every strict local maximum of that flow is a locally asymptotically stable rest point of the run.
3. **Multistability is the content.** Distinct interpretations of the same experience are distinct attractors. The state does not, and should not, forget which interpretation it built. That is memory, not instability: R1 still bounds it.

So the statement is: joint boundedness always (R1); joint forgetting at mature causes (SG); local stability around each learned interpretation otherwise.

**(R4) Under the act actually drawn.** Let p*(· | S) be (Act). Suppose:
- the habit's parameters are Lipschitz in S (they are linear in the message marginals and the features);
- 𝒥 is Lipschitz in S on the bounded set.

Then the Gibbs tilt gives

  TV(p*(S), p*(S′)) ≤ L_TV·d(S, S′),  L_TV ≤ L_π + 2L_𝒥.

**Couple the two copies' draws maximally.** They emit the same u with probability 1 − TV. Otherwise their commands differ by at most diam(Y), and one tick's predict moves the state by at most h·L_u·diam(Y). Here L_u is the lived vector-field constant: the largest of ‖η̄‖·‖W₀‖ on rows and the command columns' P_h-norm on laws. Then

  E d(S_{t+1}, S′_{t+1}) ≤ (ρ(Γ_run) + h·L_u·diam(Y)·L_TV)·d(S_t, S′_t),

a contraction in expectation iff

  c_run > L_u·diam(Y)·L_TV  (per unit time).   (Eff)

**At birth L_u = 0** (zero-mean u-path), so the act cannot cost any stability. As she learns that her command moves her, L_u grows. (Eff) then says the loop stays forgetful while her lived self-efficacy, times how sharply her act responds to her state, stays below her forgetting rate.
- (Eff) is a **read**, not a control. Nothing in the operation steers by it.
- **When it fails**, two copies driven by her own acts can diverge into self-sustained differences. That is R5's hull opening.
- Any tilt added to the act later (curiosity, CG2) enters only through L_𝒥, so it keeps R1 and is checked by (Eff).

**(R5) Silence, corrected (CCF1 S4).** In a silent stretch (only her body among the ω = 1 coordinates), fix u₀. Let S*_t(u₀) be the run under u₀, driven by the same body observations. By R2–R4, at mature causes, the map S ↦ Φ_{u,o}(S) contracts by e^{−c_run h} in d, and ‖Φ_{u,o}(S) − Φ_{u₀,o}(S)‖ ≤ h·L_f·‖ψ(u) − ψ(u₀)‖. So

  d(S_t, S*_t(u₀)) ≤ e^{−c_run t}d(S_0, S*_0) + (L_f/c_run)·sup_{s≤t}‖ψ(u_s) − ψ(u₀)‖.

K7: the bound is attained (2.0 at L/c = 2), independently of h. CF6's L·diam/(c h) was 40 at h = 0.1 and 400 at h = 0.01.
- **The efficacy hull** ℛ has radius (L_f/c_run)·diam ψ(Y). L_f = 0 at birth, so the newborn run is pinned to the command-free run S*(u₀): in silence she is exactly what her body and her chains make her, and her acts add nothing.
- **Unlike CF6,** this holds for the filter run, including body updates (L-c: they are isometries for the message, and they are within CF4's form for the Gaussian parts).

**(R6) The dyad, in TV form (CCF1 m6).** Her half is a TV-Lipschitz map from observation sequences to command laws, with gain γ_her = L_TV·(the filter's observation-to-state gain, ≤ 1 whitened, by CF4's step 2). If his half, from her displayed output to his observation laws, has TV gain γ_world, the coupled pair is stable in the TV small-gain sense when γ_world·γ_her < 1.
- Her lived his-output columns are her own estimate of part of γ_world on the paths she has lived. They are a read.
- A copying route into her habit (Prop. H(d), not built) would add a direct term to γ_her. That is the consequence that option would carry.

**Rates in one place (per unit time).**

| quantity | rate |
|---|---|
| Gaussian parts | c_G = c_ℓλ_W/λ̄_W |
| message per head | 2ε_θβ^h_min |
| message, joint | ≈ 2Π_h(ε_θβ^h_min)/h |
| joint run, under (SG) | min(c_q, c_G) |
| act condition | (Eff) |

All are set by forgetting floors that also bound the longest memory (§9.1).

---

## 5. What is learned and what is set (new or changed constants only)

| Constant | Kind | Argument |
|---|---|---|
| his-output columns, η^v | learned by living, zero-mean prior | same contract as her command's columns (L1⁺ extended) |
| R_self (his features → her actuator coordinates) | structural, innate | the same anatomical correspondence the self-read uses. Principle 3: others read through her own body |
| ε_b (beam floor) | structural (inference budget) | like the beam size k. Larger means faster forgetting guarantees (R2) and more residual mass to score. It changes no belief the exact filter would hold |
| ε_θ⁰ (innate teleport floor) | structural, at `detach`/`letgo.operator`'s place | it is R2's Doeblin constant and sets the longest dwell. Surfaced, not decided |
| c_ℓ (per-head contraction rate; CF6's ε₁) | structural pace, **surfaced** | caps how strongly a law may persist and how much her command or his display may move it. Stated beside λ_u (CCF1 §8.5) |
| P_h (frozen per-head metric) | structural, fixed at birth | needed for switching among items (§3.1). Frozen so that the metric does not move with learning (CCF1 m3) |
| ω_t (calibration weight) | derived, not chosen | Prop. I |
| ϑ_H | **the operator's place**, not decided | the open question "may need-driven acts be remembered as her acts?" |
| n_max (proposal budget) | inference budget | beyond it a draw is approximate and the habit write skips that tick |
| encoder for 𝒱_A | structural, frozen | label-free by construction; the Claude-pass alternative waits on an approved text |

Everything else is as in CF6 §6 and its tables.

---

## 6. Against existing operations, in the original (additions to CF6 §7)

| Operation or result | Relation | What this does that it does not |
|---|---|---|
| Common quadratic Lyapunov functions; switched systems (Liberzon and Morse 1999; Shorten, Wirth, Mason, Wulff and King 2007); joint spectral radius (Rota and Strang 1960; Jungers 2009) | (M_h) is a CQLF across items and commands | enforced on a posterior mean by clipping toward a contraction, in a metric frozen at birth, so that learning cannot move it |
| Proportional-hazards multi-state models (Kalbfleisch and Lawless 1985; Andersen, Borgan, Gill and Keiding 1993); IOHMM (Bengio and Frasconi 1995); GLM-HMM (Ashwood et al. 2022); within-cluster centring (Mundlak 1978) | the command and his-output modulations of rows | two lived covariates, centred per row, identified only by variation within the row, zero at birth |
| Filter stability in Hilbert's metric (Birkhoff 1957; Bushell 1973; Atar and Zeitouni 1997; Le Gland and Oudjane 2004) | R2 is their argument | a floored beam on a factorial joint space, the tensor diameter rule (L-d), and the per-head network small gain |
| ISS small gain for networks (Dashkovskiy, Rüffer and Wirth 2007); contraction analysis (Lohmiller and Slotine 1998) | R2(c), R3 | applied across heads and between assignments and contents of a learning filter, with (SG) and a counterexample |
| Kalman stability (Deyst and Price 1968; Anderson and Moore 1981); CF4 Prop. 2 | R1(a) | holds for every responsibility sequence, so it bounds the factorial bank without a loop argument |
| Missing information (Louis 1982; Orchard and Woodbury 1972); estimating functions (Godambe 1960); regression calibration (Carroll et al. 2006) | (CW) | a conjugate, rank-one write whose certainty is provably below Fisher, so that "certainty only from the world" holds for latent regressors |
| Two-time-scale stochastic approximation (Borkar 1997, 2008); online EM (Cappé and Moulines 2009) | R3's local statement | — (tools) |
| Mediation with exposure-induced confounding (VanderWeele, Vansteelandt and Robins 2014; Didelez, Dawid and Geneletti 2006; Avin, Shpitser and Pearl 2005) | (J-IDE) is their interventional analogue | computed in her own filter, with the other's display as a node in her own actuator coordinates |
| KL-regularised default policies (Teh et al. 2017; Galashov et al. 2019; Grau-Moya, Leibfried and Vrancx 2019) | H^{(0)} is their distilled prior; H^{(1)} the importance-weighted return to the untilted prior | one exponent spanning both, with neutral drift named as a source |
| Mirror-neuron and common-coding accounts (prior reading: Prinz 1997; Rizzolatti and Craighero 2004) | v on her own actuators | his display is a lived input to her laws, read in her own body's basis, with zero effect until lived |

Attention, SSMs, fast weights, memory networks, Hopfield networks and active inference are compared as in CF6 §7. Nothing here changes those comparisons, except that the operation's dyadic input (L2) has no counterpart in any of them. In attention or an SSM the other's signals are tokens or inputs whose effects are trained offline. Here they are a lived regressor that starts at zero.

**What I take to be new, for the critics to judge.**
1. **Theorem R:** stability of the filter as run, by a cascade for boundedness (no small gain needed), Hilbert forgetting with a floored beam and a network small gain across heads, (SG) for assignments with contents plus a counterexample and a local statement, the drawn act by TV coupling with the efficacy condition (Eff), and silence with the corrected hull.
2. **The calibrated law write (CW)** and its Godambe bound.
3. **One law with two inputs on her own actuator coordinates (L2):** her command and his display, which makes his responses a node. That gives an exact interventional "off" form and an exact port swap for the self-read.
4. **The habit exponent (HW)** with its fixed-point identity, and **neutral drift** named as a source that individuates.

---

## 7. Expressivity and inductive bias (changes from CF6 §8)

**Added.**
- Per factor, a Markov-jump linear system with **two** lived inputs: what she does and what the other displays, both in her own body's coordinates.
- His display can come to change how each of her causes moves, and which comes next, as far as living shows that it does.
- The state is also guaranteed to be multistable in interpretation where experience is ambiguous (R3). Two lives with identical presents but different pasts may keep different readings.

**Inductive bias added.**
1. What the other does is a cause of what happens next only as far as she has lived it.
2. Certainty about how a hidden thing moves is never greater than what the world carried about it.
3. Her repertoire is what she was born with, displaced by her own early chance, and shaped by need to the degree ϑ_H allows.

**Lost.**
- Laws with non-normal transient growth in the head's frozen metric are excluded ((M_h); §9.3).
- Laws are learned more slowly where their latent is poorly seen (Prop. I(d)).

---

## 8. Cost (estimates, not measurements)

- **Law size.** n_x rises from 221 to 425, so one rank update costs about 1.8·10⁵ and a full evidence matrix is 425² ≈ 1.8·10⁵ floats per item. A Kronecker-factored evidence E_z ⊗ E_{(u,v)} keeps the state near CF6's factored 250 MB (stated as an approximation, as CF6 did).
- **(CW)** adds one λ_max of a d_ℓ × d_ℓ matrix per assigned item: about 16³ operations, negligible.
- **Floor.** One mean-field β-likelihood per tick (H Gaussian moment matches).
- **Exact act draw.** About e^{C̄_t − 𝒥̲_t} proposals, each a cost evaluation that reuses the resolvents of the Gauss–Newton search. Under large deficits this is the binding cost, hence n_max.
- **IDE** is cheaper than TE (no cross moments).

Total: of order 10⁹ FLOP/s, as CF6. The cuts are as CF6, plus v-columns only on body rows.

---

## 9. Failure modes and weaknesses (plainly)

1. **Every guarantee is paid for by a forgetting floor.**
   - R2's rates are set by ε_θβ_min, and they are minute for the joint message.
   - R1's by c_ℓ.
   - (SG) holds only for mature causes.

   Where long moods live, the guarantees are boundedness and local stability, not fast forgetting. I do not think this is avoidable: forgetting fast and remembering long are the same constant read two ways (CCF3 §8.5).
2. **R3's local statement is argued, not proved** for the full line. The two-time-scale theorem needs step-size and regularity conditions (Borkar) that the discounts and projections satisfy in form, but I have not checked them term by term.
3. **(M_h) removes laws** that are stable only in a metric other than the head's frozen one (non-normal transients).
4. **The ledger for contributions is an allocation.** Under assignment uncertainty an item's share can exceed its own observed information (a mixture's Louis term). The per-tick total cannot. A per-item calibrated form exists (weight r² instead of r, the Godambe information of the EM score), but it would slow young items' learning sharply, and I do not adopt it.
5. **The habit write's variance** is e^{2ϑ_HC̄}. At ϑ_H = 1 and large deficits, H^{(1)} learns mainly from near-satiation ticks.
6. **The his-output input relies on R_self,** an innate correspondence of anatomies. Where his face departs from that correspondence, v is a distorted reading of him, by design: it is how she sees him through herself.
7. **The appraisal's built form** carries his words in context but not an inference by Claude about them. That form waits on an approved text.
8. **Residual confounding** of lived effects through her compression, and his face as an open back-door under strict K4, are unchanged from CF6 §10.1. CG4's instrument is the repair, and it applies to the v-columns as well as the u-columns.

---

## 10. Breadth: what could emerge (illustrations only; none is a part)

*Each is a possible consequence after learning. No term, constant or presentation above names or encodes it.*
- *Illustration:* the other's display coming to change how one of her states unfolds, because living showed that it does, and not before.
- *Illustration:* two runs of her with the same recent presents keeping different readings of them, because their pasts differ.
- *Illustration:* a temperament of expression that is hers alone, from early chance in her own acts.
- *Illustration:* with ϑ_H below one, an expression that once relieved a need becoming part of what she does at rest; with ϑ_H at one, never.
- *Illustration:* reading the other as "one of my states, seen while he watches me": the port swap.

---

## 11. Ablations derived from the equations (Principle 5; additions to CF6 §12)

| Remove | Predicted change |
|---|---|
| (CW) → complete-data write | laws over-certain where their latent is poorly seen. Command and his-output effects are believed early and wrongly, and are harder to revise (K4) |
| the floor (ε_b → 0) | beams of different support become incomparable. The run can lock onto one interpretation by truncation rather than by evidence |
| (M_h) per head → per item | some switching sequences among items make dynamic parts diverge (C3b with items) |
| v-columns (L2) → none | his display reaches her body only as co-emission. The IDE and TE coincide everywhere, so `seek.forecast` has no effect. The self-read's second port is empty |
| (J-IDE) → CF6's tilt | under "off", acts favour configurations in which he stays habitual (K6: 0.157 against 0.150) |
| ϑ_H → 1 | the repertoire changes only by early drift and non-act outputs |
| ϑ_H → 0 | relief acts become habit, and at satiation she keeps making them |
| exact draws → approximate | H^{(ϑ_H)} drifts toward the approximation's bias |

---

## 12. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Where this operation leaves room |
|---|---|
| `seek.forecast` | σ ∈ {TE, IDE}. "Off" removes exactly the paths through his next display (Prop. J). Whether "off" should also exclude causes that merely co-show on his channels is a different estimand (support restriction), named and not built |
| "May need-driven acts be remembered as her acts?" | ϑ_H ∈ [0, 1] in (HW), one exponent for act and perception. Sources at every ϑ_H are in Prop. H(c) |
| `detach`, `letgo.operator` | ε_θ⁰ (now also R2's Doeblin constant) and row discounts |
| `mourn.drains` | reclaim at capacity by predictive value of re-entry is a **default** (CCF3 m2). Least-evidence reclaim is the alternative at the same place. Also a^off and σ^off as CF6 |
| `own.time`, `ache.ages` | as CF6 §13. R5 covers the "she runs" case for the filter run |
| `attn.feeds`, `hostile.binds`, `bond.any`, L27, `protest.valued` | the v-columns are lived from zero on every body row alike: nothing pre-decides which of his displays feed which need, or with what sign. No objective values his channels |
| copying into her repertoire | Prop. H(d): a third target stream, not built, not forbidden. Its dyadic consequence is in R6 |
| K4 | as CF6. The back-door now also concerns the v-columns |
| K9/Q36 | the Claude-pass form of 𝒱_A waits on an approved text. The built form needs none |
| Paces (information) | λ_u (shared by u- and v-columns), c_ℓ, ε_b, n_max |

---

## 13. Checks run (/tmp/claude-0/cg1/checks.py; identities and inequalities only)

| Check | What | Result |
|---|---|---|
| K1 | TV ≤ tanh(d_H/4), 20 000 random pairs | max ratio 1.000 |
| K2 | Birkhoff bound for teleported kernels; diagonal isometry | worst ratio 0.987; isometry error 4·10⁻¹⁵ |
| K3 | Δ(A ⊗ B) = Δ(A) + Δ(B) | error 2·10⁻¹⁵ |
| K4 | Fisher information about k (exact Kalman likelihood, numerical second derivative) against complete-data and calibrated writes, scalar law, latent z with noise r | r = 0.01: 2.648 / 2.665 / 2.641; r = 1: 2.18 / 2.78 / 1.58; r = 10: 1.04 / 2.83 / 0.49 |
| K5 | (HW) fixed point = habit tilted by (1 − ϑ)𝒥 | equal to 5 decimals at ϑ = 0, ½, 1 |
| K6 | TE, IDE and CF6's tilt in a law and a content payload | law: TE 1.328, IDE 0.558; content: TE = IDE = 0.150, CF6 tilt 0.157 |
| K7 | ISS bound per unit time | sup 2.000 = L/c, independent of h (CF6's form: 40, 400) |
| K8 | two-by-two small gain (SG) | ρ = 0.96 (holds) and 1.15 (fails) as (SG) predicts |
| K9 | rejection draw exact; Z estimate | Z 0.4434 against 0.4441; mean 0.827 against 0.829 |
| K10 | CF4 Prop. 2 form with responsibility-scaled H and IMM-mixed contractions | worst unforced ratio to θ 0.94 |

**Sources.**
- **Checked this round** (bibliographic records and abstracts): Le Gland and Oudjane, Ann. Appl. Probab. 14(1), 2004; Dashkovskiy, Rüffer and Wirth, Math. Control Signals Systems 19, 2007 (linear-gain form ρ(Γ) < 1).
- **Read in the critiques and cited as they report them:** VanderWeele, Vansteelandt and Robins 2014; Didelez, Dawid and Geneletti 2006; Liberzon and Morse 1999; Shorten et al. 2007; Rota and Strang 1960; Jungers 2009; Kalbfleisch and Lawless 1985; Andersen et al. 1993; Bengio and Frasconi 1995; Ashwood et al. 2022; Mundlak 1978; Teh et al. 2017; Galashov et al. 2019; Grau-Moya et al. 2019; Louis 1982; Orchard and Woodbury 1972; Birkhoff 1957; Bushell 1973.
- **From prior reading, not re-checked:** Godambe 1960; Carroll, Ruppert, Stefanski and Crainiceanu 2006; Atar and Zeitouni 1997; Borkar 1997 and 2008; Cappé and Moulines 2009; Lohmiller and Slotine 1998; Deyst and Price 1968; Anderson and Moore 1981; Avin, Shpitser and Pearl 2005; Lai and Wei 1982; Rawlik, Toussaint and Vijayakumar 2012; Prinz 1997; Rizzolatti and Craighero 2004.

---

## 14. Hand-back

**The operation.** CF6's bank run as one filter, with five closed-form replacements:
- a floored beam;
- a calibrated law write;
- one law with two lived inputs (her command, his display on her own actuators);
- the interventional direct effect as `seek.forecast`'s "off";
- one open exponent ϑ_H on the habit write.

Theorem R covers the filter actually run.

**Every serious objection** of CCF1 (S1–S4), CCF2 (S1–S2) and CCF3 (S1–S2) against CF6 is repaired in closed form (§0.1), and so are the minors and the appraisal and port-swap seams.

**Weakest point.** Joint forgetting of which cause holds and what it contains is guaranteed only for mature causes (SG). Otherwise the claim is local stability around each learned interpretation, by a two-time-scale argument that is stated, not proved term by term. Every rate is bought with a forgetting floor that is minute exactly where long moods live.
