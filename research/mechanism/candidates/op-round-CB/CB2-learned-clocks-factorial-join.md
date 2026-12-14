# CB2: Learned clocks and factorial depth in the evidential mobility flow

Designer CB2, round CB (core operation), 2026-12-14. Slot: time scales, consolidation and composition inside the join (00-brief.md, CB2 row). This file is bound by problem-core-operation.md, 00-brief.md, round CA (CA1, CA2, critic-CCA1.md §4 and §6), brief.md (Goal, Long-term goal, Principles), problem-internal-state-v2.md and constraints.md §1–3.

No validation of any kind. The only numerical work is six identity checks (K1–K6 below), in /tmp/claude-0/cb2/checks.py.

---

## 0. What this file adds, in one paragraph

The join (CCA1 §4) keeps CA1's evidential items as the content and CA2's law dZ/dt = (J − R)∇E as the dynamics. R is the inverse Fisher information of each item's accumulated evidence, times a learned modulation. I do not change that core. I add three things.

**1. Learned clocks.** Each item gets a second level to its posterior: beliefs about how its own cause behaves in time. There are two such beliefs:
- a **hazard** κ_j, the rate at which the item's cause stops holding, which drives the decay of its mass;
- a **volatility** v_j, the rate at which its content drifts, which drives the decay of its evidence and so raises its mobility.

Both are conjugate posteriors, updated by the same posterior-weighted count step that writes the item, from the item's own surprise (the ratio r_j/p_j of how much the content confirmed it against how much the context expected it). Integrating over the hazard posterior turns exponential forgetting into a **power law in the gap**, (1 + Δ/β_j)^(−α_j). So there is no time constant to set: each item's time scale is its own lived, tested survival divided by its observed endings.

**2. Factorial depth.** The heads become factors of **one** posterior over the content: each head contributes an additive Gaussian part, so the model is a product of mixtures. The mean-field E-step for head h is exactly the join's one operation applied to the **residual** that the other heads leave. The natural-gradient write then divides each surprise among the factors in proportion to their mobility (explaining away by evidence). Depth is more factors of the same posterior, whose deep, untied key maps read the lower factors' posteriors. So upper items are conjunctions that store only interaction residuals.

**3. Body without a body channel.** The body enters every head's key and value blocks as raw pass-through coordinates. Bodily addressing then lives in item statistics, written by living, not in outer weights. It is joined by two slower routes into the outer maps: lived replay, and the self-F proxy.

---

## 1. The join as I take it (not redefined)

To fix notation I restate only what I use from CCA1 §4/§6 and CA1 §2. Where CB1 writes it differently, CB1's form governs, and my additions attach to the same objects.

**Items.** For head h, item j has:
- a joint mean μ_hj = (μ^K_hj, μ^V_hj) ∈ R^{d_k^h} × R^{d_v};
- per-coordinate variance s²_hjc (with λ = 1/s²);
- per-coordinate evidence ν_hjc;
- mass n_hj.

The Fisher information of the mean is Π_hjc = λ_hjc(ν_hjc + ν_0). In the join, the mobility is the inverse Fisher information times a learned content modulation m_θ ≥ 0, plus a low-rank part:

R_hj = diag(m_θ(·) / Π_hj) + L Lᵀ.

**Presentation and energy.** A presentation is P = (o, π, ω), CA1's partial observation. The explaining energy of one head is the tempered negative log-evidence

E^h(o) = −log Σ_j n_hj Π_c N(o_c; μ_hjc, s²_hjc)^{π_c}

with item score ℓ_hj, responsibilities r_hj = softmax_j ℓ_hj, and key-only responsibilities p_hj (the same with π_𝒱 = 0). The write is the natural-gradient step of the flow on E (CCA1 C5):

Δμ_hjc = ω r_hj π_c (o_c − μ_hjc) / (ν_hjc + ν_0).

**What I replace.** CA1's per-tick retentions ρ_g (six hand-set groups) and CA2's floor μ_min. CCA1 S3 named both as hand-set and untrainable.

---

## 2. Learned clocks: retention and mobility as per-item posteriors

### 2.1 Two ways an item can become wrong, and why both are needed

An item is a summary of one cause: "in contexts like μ^K, content like μ^V follows". Time can make it wrong in two different ways, and they call for different state changes.

**(a) The cause stops holding.** It is replaced, in the contexts that address it, by something else. The right response is to lower the item's **mass** (prior probability that it is the operative cause) and to **keep its content**. If the cause comes back, the old content is still there. This is CA1's dormancy without erasure, and the latent-cause account of renewal (Gershman, Blei and Niv 2010).

**(b) The cause holds but drifts.** The right response is to **widen the uncertainty of the mean, without moving it**: a Kalman predict step. Evidence then falls, mobility rises, and the next presentation moves the item further.

A single retention ρ conflates the two. ERA's count decay did (a) to masses and (b) to evidence, with one hand-set ρ for both. Here each item carries one posterior for each.

### 2.2 The new item coordinates

Each item additionally carries:

| symbol | space | meaning |
|---|---|---|
| α_hj, β_hj | R_{>0} | Gamma posterior over the item's **hazard** κ (endings per unit time): κ ~ Gamma(α, β), with mean α/β |
| a_hj, b_hj | R_{>0} | Inverse-Gamma posterior over the item's **volatility** v (drift variance per unit time, in units of the item's own spread): v ~ IG(a, b) |
| e_hj | R_{≥0} | **untested exposure**: time elapsed since the item's survival was last tested |
| m_hj | R_{≥0} | **confirmed mass**: count of confirmations, as of its last test |

The mass used in ℓ is no longer a separately decayed count:

n_hj(t) = n_0 + m_hj · φ_hj(e_hj(t)),  φ_hj(e) = E_{κ~Gamma(α,β)}[e^{−κe}] = (1 + e/β_hj)^{−α_hj}.   (T1)

φ is the Laplace transform of the Gamma posterior (check K1: Monte Carlo 0.08261 against the closed form 0.08268). The **survival** of an item over untested exposure e is therefore a power law with the item's own exponent α and scale β, not an exponential with a set constant.

**Exposure clock.** de_hj/dt = 1 − ζ(1 − A_hj(t)), where A_hj(t) ∈ [0,1] is how strongly the present context could address the item (its key-only likelihood relative to the best item, ∈ [0,1]). The derivation in §2.3 holds for any ζ ∈ [0,1]:
- ζ = 0 is the **world clock**: the cause can end whether or not anything addressing it is present;
- ζ = 1 is the **opportunity clock**: the cause can end only while its contexts recur.

ζ is not decided here. §7 says why it is a place where operator switches act. Everything below is written for general ζ.

### 2.3 The test: the item's own surprise

At every presentation, each item is *tested* with weight

w_hj = ½(p_hj + r_hj) ∈ [0,1].

An item is tested to the extent that the context expected it (p) or the content ended up attributed to it (r). Weighting by p alone would let a dormant item never prove itself; weighting by r alone would ignore failed expectations.

**Posterior that the cause still holds.** Before the content arrives, the item holds with probability φ = φ_hj(e_hj). If it holds, the content is drawn from the mixture with j included. If it has ended, the content is drawn from the mixture without j. Writing L_i for the items' tempered likelihoods, so that r_j = p_j L_j / Σ_i p_i L_i, Bayes' rule gives

A*_hj = φ / ( φ + (1 − φ)(1 − r_hj)/(1 − p_hj) ).   (T2)

Check K2 matches this against the exact two-hypothesis computation to machine precision. Two cases:
- the content confirms j more than the context expected (r > p): then A* > φ;
- the content disconfirms it (r < p): then A* < φ.

The quantity (1 − r)/(1 − p) is the item's **own surprise** in the sense of the brief: how much the content moved belief away from that item, relative to what the context had predicted. Summed over items, its log is a per-item share of CA1's evidence shift D = KL(r‖p).

**Hazard write (conjugate, weighted by the test).**

α_hj ← α_hj + ω w_hj (1 − A*_hj),  β_hj ← β_hj + ω w_hj e_hj   (T3)

**Mass and exposure write.**

m_hj ← m_hj · [ (1 − ωw_hj) φ_hj(e_hj) + ωw_hj A*_hj ] / φ_hj(e_hj'),  e_hj ← (1 − ωw_hj) e_hj  ≡ e_hj',  then m_hj ← m_hj + ω r_hj.   (T4)

That is: the tested fraction of the mass is replaced by its posterior survival, the untested fraction keeps its prior survival, and the division rescales so that n_hj(t) = n_0 + m φ(e′) reproduces the mixed survival at the new exposure. The final step is ERA's mass increment.

(T3) is the standard Gamma–Poisson update with one soft event. The likelihood of "no ending in exposure e" is e^{−κe}, which is exactly conjugate: β += e. The likelihood of "one ending in e" is approximated by κe·e^{−κe}, the one-event Poisson term, which is exact when κe ≪ 1: α += 1, β += e. A soft indicator mixes the two. This is assumed-density filtering on the mixture of the two Gamma posteriors, the same approximation reduced change-point models make (Nassar et al. 2010).

**Volatility write.** Let ε_c = o_c − μ_hjc be the innovation and P_c = 1/Π_hjc the posterior variance of the mean after the gap inflation (T6 below). The expected squared drift given the innovation is the Kalman-smoother moment

E[δ_c² | ε] = k_c² ε_c² + k_c s²_hjc(1 + 1/(ν_hjc+ν_0)),  k_c = v̄ s²_hjc e / (s²_hjc + P_c),  v̄ = b/(a − 1).

The Inverse-Gamma posterior then takes the usual conjugate step for a drift variance observed through this moment (EM for process noise, Shumway and Stoffer 1982; variational adaptive Kalman, Särkkä and Nummenmaa 2009):

a_hj ← a_hj + ½ ω r_hj Σ_c π_c,  b_hj ← b_hj + ½ ω r_hj Σ_c π_c E[δ_c² | ε] / (s²_hjc max(e_hj, Δt)).   (T5)

Here the test weight is r alone: drift is a property of content, and only the item that explained the content saw it.

**Why noise, drift and ending are separable.** This is the identifiability question Piray and Daw (2021) raise for stochasticity versus volatility. The three leave different signatures in the item's surprise history:
- **noise** (s², already written by the Welford step): errors that do not grow with the gap;
- **drift** (v): squared errors that grow linearly with the untested gap e;
- **ending** (κ): disconfirmations (r ≪ p) whose probability grows with the gap, followed by recovery elsewhere.

Irregular presentation (seconds apart within a conversation, days apart between them) is what makes the gap-dependence visible. Living, with its gaps, identifies these better than one continuous recording would.

### 2.4 The evidence coordinates over time (between presentations)

Inside the join, the count state is part of the flow. Between presentations, the Fisher information of every coordinate obeys

dΠ_hjc/dt = −v_hj s²_hjc Π_hjc² · (de_hj/dt)   (drift widens the mean's uncertainty)

and at a presentation it receives CA1's increment ω r π λ. With no input over a gap of exposure Δe this integrates exactly (check K4: ODE against closed form, 1.61289 against 1.61290). In counts:

ν_hjc + ν_0 ← (ν_hjc + ν_0) / (1 + v̄_hj (ν_hjc + ν_0) Δe).   (T6)

**The mobility floor is now an estimate.** With presentations at rate f and responsibility r, the steady state of dN/dt = f r − vN² is N* = (f r / v)^{1/2}. The steady mobility per coordinate is then

1/Π* = s² (v / (f r))^{1/2}.

CA2's hand-set μ_min becomes s² times the square root of the item's inferred volatility per unit of evidence rate. An item whose content has never been seen to drift over months has v̄ ≈ b/a, which keeps shrinking as tested quiet exposure accumulates (T5 adds little to b and ½Σπ to a), so its floor tends toward zero. Nothing bounds it from below except its lived history.

**Means and variances do not change in a gap through this route.** A Kalman predict step leaves the mean unchanged, and an ending leaves the content unchanged. This keeps CA1's dormancy without erasure. It also repairs CCA1 m1: if the prior pseudo-count ν_0 is forgotten with the same factor as the data (stabilised forgetting, Kulhavý and Zarrop 1993), the recursion is *exactly* an exponentially weighted estimate with a prior. Check K5 matches to 10⁻¹⁶.

**Whether means move during a gap is CB1's question (own.time).** It depends on whether the autonomous part of the flow runs during a gap. If it does, item j's displacement over the gap is the integral of its mobility against ∇E. Its "own clock" is

s_hj(Δ) = ∫_0^Δ dt / Π_hjc(t) = (1/λ)[ Δ/(ν+ν_0) + ½ v̄ Δ² ]

(from T6, with ζ = 0). So idle self-change, where it is allowed, is **accelerated by absence** for volatile items, quadratically in the gap, and stays near zero for items whose volatility posterior is near zero. My additions determine the rate; CB1's choice determines whether the flow runs at all.

### 2.5 What the state does across gaps of hours to days (from T1–T6)

1. **Masses decline as power laws, each at its own rate.** n_hj = n_0 + m_hj(1 + e/β_hj)^{−α_hj}. The instantaneous forgetting rate −d log φ/de = α/(β + e) *falls* with the length of the gap: the longer an item has been unaddressed, the more slowly it continues to fade (Jost's second law, as a consequence).
   - *Numerical illustration of the formula, not a setting:* an item with α = 2, β = 1 day keeps 92% of its confirmed mass after one hour, and 6% after three days. An item with α = 0.5, β = 30 days keeps 95% after three days.
2. **The competition shifts toward durable items.** For two items with equal mass at the start of a gap, the log-mass ratio after a long gap Δ grows like (α_1 − α_2) log Δ. After long absences, the posterior over items is therefore dominated by items with small hazard exponents. These are the items whose survival has been confirmed most often over long tests, so her expectations regress toward her most durable structure. This follows from (T1) and the log-mass term of ℓ, and nothing names it.
3. **Plasticity rises hyperbolically.** Evidence falls as (T6), so the gain of the next write rises:
   - for e ≫ 1/(v̄N), the count is about 1/(v̄ e), and the mobility grows linearly with the gap, at a slope equal to the volatility estimate;
   - items with no drift history stay hard;
   - re-opening after absence is therefore item-specific and estimated.
4. **The clock posteriors themselves do not change in a gap.** No evidence arrives. Only the exposure e grows (at the rate the ζ clock sets). An absence teaches her nothing about whether things last. It only makes the *next* test more informative.
5. **The first presentation after a gap is a strong test.** Say φ(e) is small after a long gap.
   - A confirmation (r ≳ p) gives A* ≈ 1 by (T2) while β grows by the whole gap e (T3). The hazard mean α/β drops sharply: one confirmation after a long gap certifies an item more than many confirmations after short gaps. *Illustration: this is the spacing effect, which Pavlik and Anderson 2005 and Mozer et al. 2009 model with hand-set multi-scale traces. Here it follows from the conjugate hazard update.*
   - A disconfirmation adds about one ending to α and drops the confirmed mass. The content stays, so the old item can win again later if its cause returns (renewal and spontaneous recovery, as consequences).
6. **The time scale estimated cannot exceed what she has lived.** κ̂ = (α_0 + endings)/(β_0 + total tested exposure). A months-long constant needs months of tested exposure. This is the honest version of "learned by living": no item claims a time scale its history does not support.

### 2.6 New items, and the hyperprior (the last level)

**Recruited items inherit from their neighbours.** When a broad free item is recruited by a presentation, its clock posterior is set to the responsibility-weighted moment match of the clock posteriors of the items that competed for that presentation (weights p). In words: a new cause in a region of content is assumed, until tested, to behave in time like its neighbours. This is local empirical Bayes.

**The population hyperprior is learned too.** (α_0, β_0, a_0, b_0) for items without neighbours is the moment match over all items' posteriors, weighted by mass. It is updated at the same rate as the items. With thousands of items its own posterior variance is negligible, so a third level would add nothing estimable from one life. That is the argument for stopping the hierarchy at two levels.

**At birth.** The innate items (the population prior of K4b(ii)) get their clock posteriors from offline training, where at most about 30 minutes of the same pair exist (K10). Their β therefore encodes at most about 30 minutes of tested survival. Beyond that, the Gamma tail extrapolates as a power law. That is the scale-free extrapolation, consistent with the power law of forgetting (Wixted and Ebbesen 1991; Anderson and Schooler 1991), rather than an exponential that would put a hard horizon at whatever constant was chosen.

### 2.7 How the learned modulation enters (keeping CB1's form)

The join's learned content modulation m_θ of mobility stays. I propose that a second learned term enter in one place only: the **log-odds of ending** in (T2),

logit A*_hj ← logit A*_hj − η_θ(z̄_hj, ū_hj),

where z̄ and ū are CA2's attention-pooled context and explained content, and η_θ is bounded with η_θ(·) = 0 at initialisation. Re-opening by match ("this context predicts that what I knew no longer holds") is then a *learned departure from the Bayes-optimal change prior*. It is trained by the outer loss within the window, and its effect propagates to masses and hazards through the same conjugate algebra instead of overriding them. Reconsolidation-like re-opening is thus possible as a learned consequence and is not a part.

---

## 3. Composition: heads as factors of one posterior

### 3.1 Why a mixture alone is not enough (the problem, stated by the equations)

CCA1 §2.4: a mixture represents a combination of independent aspects only by enumerating it as one item. Three precise costs follow. The third connects composition to §2.

- **Items needed.** K_1 × … × K_F items for F aspects with K_f values each, against Σ K_f for a factorial model.
- **Experience needed.** A mixture item exists only for combinations she has met, since items are written only when presented. One person's few hours a day sample a sparse corner of the product table.
- **Time scales are bundled (derived).** A conjunctive item for a combination survives only while *every* aspect in it holds. If aspect f has hazard κ_f and aspects end independently, the conjunction's hazard is Σ_f κ_f. Its survival is Π_f φ_f(e) ≤ min_f φ_f(e) (check K6, Monte Carlo within sampling error of the product of the Gamma transforms). **A mixture cannot hold one aspect of experience with a months-long time constant while another aspect of the same experience turns over by the minute.** Every item carries the fastest clock among its aspects. Only a factorial state lets each aspect keep its own clock.

### 3.2 The factorial joint model (product of mixtures)

Heads h = 1..H. Each head has its own key space and its own items. All heads share the value block: raw typed content and body, as in CA1. Given one item per head, J = (j_1, …, j_H):

**Keys.** Each head observes its own key: k_h ~ N(μ^K_{h j_h}, diag s²^K_{h j_h}), independently across heads.

**Values.** The value block is a sum of independent Gaussian contributions, one per head:

o^V = Σ_h x_h,  x_h ~ N(μ^V_{h j_h}, diag s²^V_{h j_h})  ⇒  o^V | J ~ N( Σ_h μ^V_{h j_h}, diag Σ_h s²^V_{h j_h} ).   (F1)

**Prior over tuples.** Product of masses, P(J) ∝ Π_h n_{h j_h}.

This is a cooperative vector quantiser with item-specific variances and per-head keys (Zemel and Hinton 1994; Ghahramani 1995). Unrolled over time it is a factorial hidden Markov model's emission structure (Ghahramani and Jordan 1997), with the chains replaced by persistent addressable item sets.

**Why additive in the value block, and not a product of experts.** A product of Gaussian experts combines means by precision-weighted *averaging*. It can let one factor own some coordinates, but it cannot add a deviation to a baseline. Additivity is the lowest-order form in which one aspect shifts what another predicts, and the only one in which **explaining away** holds (§3.4). Interactions that are not additive are left to depth (§3.5), on purpose.

### 3.3 Inference: the join's one operation, applied to residuals

The exact posterior over tuples is coupled, because each head's likelihood depends on the others' contributions. I take the mean-field posterior q(J) = Π_h q_h(j_h). Coordinate ascent on the mean-field free energy gives, for head h:

- residual presentation: õ^V_{−h} = o^V − Σ_{h'≠h} Σ_j q_{h'j} μ^V_{h'j};
- residual variance: V_{−h,c} = Σ_{h'≠h} Var_{q_{h'}}[x_{h'c}] (mixture variance of each other head's contribution);
- head-h presentation: P^h = ( [k_h ; õ^V_{−h}], [π_K 1 ; π_V ⊙ s²^V/(s²^V + V_{−h})], ω ), with the precision tempered per item by its share of the variance;
- q_h = the posterior r_h of the join's operation on P^h.   (F2)

So the **factorial E-step is the same one operation, applied once per head, to the residual that the other heads leave**. Each head attends to what is still unexplained. With H = 1, õ = o and V = 0, so (F2) reduces exactly to the join. Nothing in the existing operation is redefined.

**Sweeps over time instead of iterations.** One sweep per tick, in head order and warm-started from the previous tick's q, is a flow on the mean-field free energy. It is the same amortisation-by-time that slot attention gets from its fixed iteration count and predictive coding gets from settling. The posterior is a fast variable of the join, and the join already treats responsibilities that way.

### 3.4 The write: the surprise is divided by mobility (explaining away)

Take the expected energy under q for (F1), and its natural-gradient step with Fisher Π_hj per item (the join's mobility). For item (h, j) and coordinate c:

Δμ^V_hjc = ω q_hj · [ P_hjc / Σ_{h'} (s²_{h'c} + P_{h'c}) ] · ( o_c − Σ_{h'} ô_{h'c} ),  P = 1/Π.   (F3)

In expectation over q this is exactly the joint Kalman update for a sum of independent uncertain contributions (check K3 against the joint-Gaussian conditional, to machine precision).

**Reading.** A surprise in the content is not given to one item. It is split among the factors in proportion to each factor's *posterior variance of its mean*, its mobility:
- a factor with much evidence (long-confirmed, low volatility) absorbs almost none of it;
- a fresh or volatile factor absorbs most of it.

This is explaining away with the join's own mobility as the arbiter. An established aspect is protected from a surprise that a less certain aspect can account for. With the clocks of §2, this protection is itself learned: it weakens as an item's volatility posterior grows or its evidence decays over a gap.

**Keys and clocks per head.** Keys are written as in the join (each head's key block is its own). Each head's items carry their own hazard and volatility posteriors (T1–T6), tested by w_hj from q_h and p_h. So **each aspect keeps its own clock**, which a mixture cannot do (§3.1).

**Gauge.** (F1) is invariant to moving a constant between two heads' contributions. The tie is broken by the priors of the conjugate write: every head except the first has prior mean zero for its value contributions, and the stabilised forgetting of §2.4 relaxes dormant contributions toward that prior. Head order then breaks the remaining symmetry, much as deflation does in PCA: the first head takes the most predictable component.

### 3.5 Depth: stacked applications with deep untied key maps

**Layers are more factors of the same posterior.** Layer ℓ has heads h ∈ 𝓗_ℓ, and all heads of all layers contribute to the same value block through (F1). What differs is the key:

query k^ℓ_{h,t} = Q^ℓ_h(c^ℓ_t),  written key K^ℓ_h(c^ℓ_{t−1}),  c^ℓ_t = [x_t, b_t, τ_t, ρ^{<ℓ}_t, ρ^ℓ_{t−1}],   (F4)

where:
- Q^ℓ_h and K^ℓ_h are separate deep networks (untied). The score between a query and a stored key is then a general function of the two contexts, not CA1's PSD form (CCA1 S2);
- ρ^{<ℓ}_t are the read-outs of all lower layers at this tick: their posteriors q, residuals, reads, and the summary scalars H(q) and D;
- τ_t is clock input (time of day as a circular pair, and the tick interval Δ): a sense, like the body, naming no situation.

The sweep order is the layer order.

**What depth adds: conjunctions that store only interactions.** An upper item is addressed by a deep function of which lower items are active. Its value contribution is written by (F3) from the residual after the lower factors' contributions. So an upper item stores only the part of the content that the lower factors' additive prediction gets wrong for that combination: the **interaction term**, in the sense of an ANOVA decomposition.
- The lower factors carry main effects. These generalise to combinations never met.
- The upper items carry exceptions. These are learned only where she has met the combination and found the additive prediction wrong.

The stack is therefore an online functional (ANOVA-like) decomposition of her experience. Its interaction terms have their own clocks.

**Expressivity of the stack.**
- One layer represents Σ_h K_h items and Π_h K_h distinguishable joint states, with additive generalisation.
- With L layers and deep keys, the read is a sum of mixture terms whose gates are arbitrary learned functions of the lower posteriors. That is a mixture-of-experts hierarchy whose experts are additive in content and whose gates are deep.
- The read remains a mixture over tuples, so it is still multimodal (CA1 §6). The additive sum lets it leave the convex hull of stored means, which CCA1 §2.4 named as an ERA limit: the sum of two stored contributions need not lie in the hull of either head's means.

### 3.6 How factors emerge without being labelled

No head is told what aspect it tracks. Four pressures sort them.

1. **The mean-field gap is a total-correlation penalty.** The outer loss is the conditional negative log-likelihood of the next content under the *mean-field* read. The gap between the mean-field bound and the exact evidence is the mutual information between head assignments under the exact posterior. So training pushes the key maps toward heads whose assignments are *statistically independent* given the context, which is the factorial-code objective of Zemel and Hinton (1994), Ghahramani (1995) and total-correlation disentangling. Aspects of the world that vary independently (who is present, what is being talked about, the state of her own body, the time of day) are the cheapest way to make that gap small, *if* the context carries cues that predict them separately.
2. **Separate cues.** Each head's untied key map selects context features. Identity descriptors of face and voice predict offsets that persist across a person's interactions. Transcript embeddings predict faster-changing content. Body coordinates (§4) predict another part. Clock features predict another. A key map that mixes cues of independent aspects makes conjunctive assignments and pays the mean-field gap.
3. **Separate clocks.** §3.1: a head whose items bundle a slow aspect with a fast one inherits the fast hazard. Its items keep ending, lose mass and are rebuilt, and its predictions after any gap are poor. Within the training window, the outer loss sees this as worse prediction on the later interactions of a session. During living, the clock posteriors make it visible to the inner rule as well. Heads that sort aspects by time scale predict better across gaps.
4. **Explaining away sharpens the sorting.** Because surprises go to the most mobile factor (F3), a head that already holds a stable aspect is not pulled toward a new one. New variance flows to heads with fresh items, which then specialise on it.

So "people", "topics", "body" and "time" are what I expect factors to come to track, given Seamless's structure (about 9 interactions per pair, varied topics) and living's structure. They are not slots. If the data has other independent aspects, heads will track those instead. *Illustration of a possible outcome, not a part:* one head whose items are addressed mainly by identity descriptors and have low hazard; another addressed by transcript content with high hazard.

**A limit.** Constraints K10 notes that naturalistic Seamless barely separates partner from listener. Offline, the identity-like factor may therefore absorb listener consistency. Living with one person cannot separate them either. The factor structure is only as separable as the cues and the data.

### 3.7 What a low-dimensional or non-factorial ablation cannot do (derived)

| ablation | what is lost, by the equations |
|---|---|
| **H = 1** (one mixture, CA1/the join as is) | (i) Combinations never met cannot be predicted except by the nearest stored conjunction. (ii) Time scales are bundled: survival Π_f φ_f ≤ min_f φ_f, so no aspect can keep a time constant longer than the fastest aspect it co-occurs with (§3.1). (iii) A surprise in one aspect either corrupts the conjunctive item (if it modifies) or recruits a new conjunction with no transfer (if it recruits). Explaining away (F3) is unavailable, because there is only one factor to blame |
| **Factorial but one layer** | Purely additive aspects. Any interaction ("this aspect shifts content differently in combination with that one") is averaged into the main effects. The residual it leaves is permanent, and v̄ of the involved items is inflated by it, so they become falsely volatile |
| **Many layers, but keys tied or linear** | Upper gates are PSD bilinear forms of linear context features (CCA1 C2). Conjunctions of lower posteriors (an AND of two items being active) are not representable, because an AND needs a nonlinear gate |
| **Low-dimensional continuous state** (a d-dimensional linear-Gaussian or SSM state with d smaller than the number of aspects to hold) | (i) One mean per context: no incompatible expectations held at once. (ii) No item identity, so no dormancy and return: a changed contingency overwrites, because a Kalman state has no second mode. (iii) Interference: a write for one aspect moves the others in proportion to the cross-terms of the gain, which do not vanish when aspects share dimensions. (iv) One volatility per dimension, not per cause, so the clocks are per coordinate and cannot follow causes |
| **Clocks removed** (fixed retention groups) | Time scales beyond the training window are set by hand (CCA1 S3). There is no spacing-type certification, no per-item power law, and no regression toward durable structure after gaps, beyond what the hand-set groups happen to give |
| **Clocks of one kind only** (hazard or volatility) | Hazard only: drift is read as repeated endings, so items fragment into chains of recruits. Volatility only: endings are read as drift, so the old content is moved and lost when it should have been kept dormant (renewal is lost) |

**Effective dimensionality.** One layer stores Σ_h N_h(2D + 6) numbers and distinguishes Π_h N_h joint states. With the cost figures of §6, the second number exceeds the first by many orders of magnitude. The richness is in the structure (factors × items × layers × clocks), not in the parameter count, which is what the brief asks for.

---

## 4. Bodily structure in the outer maps when offline data has no body channel

The problem (CA1 §14.7). Offline, the body block is unobserved (π = 0). So the outer maps Q, K never see the body: neither as context nor as something whose distinctions the keys must make. At live time the maps are frozen. Body-relevant distinctions that did not predict observed content offline are then simply absent from key space. Three routes, in order of how much each relies on outer learning.

**Route 1: body as raw pass-through in key and value (state, not weights).** Every head's key block is extended by the raw body coordinates:

k_h = [Q_h(c) ; b_t],  μ^K_hj = [μ^{K,learned}_hj ; μ^{K,b}_hj],

with per-item key variances on those coordinates written by the same Welford step. Fresh items start with broad variances there, so the body does not address them until living has written them. No outer weight is needed for the body to address items: an item learns, by living, which bodily states it belongs to (its body receptive field), coordinate by coordinate. On the value side, the body block is already raw (CA1). Bodily structure is therefore carried first by **item statistics**, which the inner rule writes in one exposure each. This is the main answer, and it costs nothing offline.

**Route 2: the self-F proxy (offline).** In Seamless the "self" participant's face and voice are produced by a real body. Slow variance in her own F-blocks that is not predicted by the partner or the words is the visible trace of bodily state. Under the mean-field gap pressure (§3.6), a head that tracks that slow self-variance can emerge offline. Its body coordinates stay at prior offline. At live time, the conjugate write attaches body values to its already-separated items. What offline learning provides is the **factor geometry** (that there is an independent, slow, self-located aspect, and how to key it), not the body values.

**Route 3: lived replay into the outer maps (slow).** The outer maps continue to be trained, at a small rate with rehearsal of Seamless (as CA2 §7.1), on stored feature streams of her own life, which *do* contain the body channel. This uses the same objective, extended to the body block. Over weeks, the key maps acquire bodily features that predict content. Principle 7 allows this: replay stores features, not raw video or audio. This is also where the outer maps take on any bodily structure that Routes 1–2 cannot express, such as a body-dependent *nonlinear* gate for a conjunction.

**An option I do not adopt (stated for the critic).** One could run the innate body's own equations over the recorded streams offline, producing a counterfactual body channel for training. It would teach the key maps to read b before living. But the counterfactual body would be the innate body's response to other people's lives, entering the outer maps as if it were hers. It also embeds the innate intake functions into training data, where their effect is hard to ablate. Routes 1–3 make it unnecessary.

**Why Route 1 is consistent with the join.** In the join the body enters the energy as a presentation (CB1: the deficit-precision presentation on the body block). Body *value* coordinates are what that presentation observes. Body *key* coordinates are what lets items be addressed from the present bodily state. With both raw, the need presentation (value) and the state of the body (key) act on the same items without any learned map between them, so the satiation identity (zero precision at zero deficit) is untouched.

---

## 5. Against existing operations, in the original

| prior work | what it already has | what this design adds (or does differently) |
|---|---|---|
| **Exponential and stabilised forgetting** (Kulhavý and Zarrop 1993, "On a general concept of forgetting", Int. J. Control; recursive least squares with a forgetting factor) | a forgetting factor on the posterior's natural parameters; stabilised versions pull toward a prior | the forgetting factor is not set but is a **posterior per item**. Masses and evidence get separate clocks. Marginalising the factor gives a power law |
| **Bayesian change-point detection** (Adams and MacKay 2007; Fearnhead and Liu 2007); reduced Bayesian models (Nassar et al. 2010, J. Neurosci.; Wilson, Nassar and Gold 2013) | run-length posteriors; change-point probability and relative uncertainty setting the learning rate; usually **one** latent stream with a hand-set or learned global hazard | the hazard is inferred **per item of a content-addressed mixture**, from the item's own r/p ratio. An "ending" does not erase but makes dormant, because the item stays as content. Thousands of change-point processes share a learned hyperprior |
| **Volatility learning** (Behrens et al. 2007; Mathys et al. 2011, HGF; Piray and Daw 2020, volatile Kalman filter, PLoS Comput. Biol. 16(7):e1007963; Piray and Daw 2021, Nat. Commun.) | a second level estimating the drift rate of a tracked mean, whose estimate scales the learning rate; separation of stochasticity from volatility | the same second level is attached to every item of the join's state, so the join's mobility floor (CA2's μ_min) **is** the volatility estimate, through N* = (fr/v)^{1/2}. It is used together with a hazard, because items can end as well as drift |
| **Bayesian plasticity** (Aitchison et al. 2021, Nature Neuroscience 24:565; Kirkpatrick et al. 2017, EWC) | learning rate proportional to posterior uncertainty per weight; Fisher-protected weights | the same principle applied to *items of a state*, not weights, with the uncertainty given a learned drift and a learned ending hazard, and with the protection extended to the factorial split (F3) |
| **Power-law forgetting and multiscale memory** (Anderson and Schooler 1991; Wixted and Ebbesen 1991; Fusi, Drew and Abbott 2005, cascade; Benna and Fusi 2016; Mozer et al. 2009, multiscale context model; Pavlik and Anderson 2005) | power laws from many fixed time scales or coupled variables; spacing effects from multiscale traces with hand-set constants | a power law from **uncertainty over one hazard** (Gamma mixture of exponentials). Spacing-type certification from a conjugate update. Nothing multiscale is set; the scale is estimated per item |
| **Factorial models** (Zemel and Hinton 1994; Ghahramani 1995, "Factorial learning and the EM algorithm"; Ghahramani and Jordan 1997, factorial HMMs; Ross and Zemel 2006, MCVQ, JMLR 7) | additive or per-dimension-selected contributions of several vector quantisers; mean-field E-steps | the factors are persistent, content-addressed item sets with their own deep untied keys, per-item evidence and **per-factor clocks**. The mean-field step is the join's attention-like operation on residuals, and the write divides surprise by mobility |
| **Product of experts** (Hinton 2002) | factors multiply densities, giving precision-weighted averages | rejected for the value block, because it cannot add a deviation to a baseline (§3.2). It is still available as a per-coordinate gate through per-item variances |
| **Slot attention** (Locatello et al. 2020); RIMs (Goyal et al. 2021) | slots compete for inputs (softmax over slots); modules compete to update | here the competition is *within* each factor (softmax over items), and factors *cooperate* additively over the content. Explaining away replaces slot competition. Slots reset per example; items persist for months with clocks |
| **Product-key memory** (Lample et al. 2019) | a combinatorial address space from two sub-keys | addresses are combinatorial here too, but the *content* is combined additively, so unseen combinations are predicted, not just addressed |
| **TEM** (Whittington et al. 2020) | factorises structure from sensory content, with a conjunctive memory binding them | the closest analogue of the factor-plus-conjunction stack. Here the conjunctive layer stores only residual interactions, and all levels are one posterior updated by one operation |
| **Softmax and linear attention** | read by key match; linear attention is one matrix | each head application is attention on a residual. With H = 1, no clocks and the cache limit, CA1's identities hold. Neither form has time beyond positions or decay gates |
| **S4, Mamba, gated linear attention** | per-channel decay, input-dependent in Mamba and GLA | decay is replaced by evidence and survival posteriors that are **functions of the item's history**, not of the current input. Their gap behaviour is a power law with an item-specific exponent, not e^{−Δ·a} |
| **Memory networks, NTM, DNC** | usage-based allocation and decay of usage | allocation follows from mass and broad items. "Usage" becomes a tested-survival posterior that separates "unused" from "disconfirmed" |
| **Modern Hopfield networks** | attractor retrieval over stored patterns | masses change which attractors are deep after a gap, as power laws per item. The additive factors give attractors on combinations, not only stored patterns |
| **Predictive coding and active inference** | precision-weighted errors; hierarchical volatility (HGF) | the hierarchy here is over **which cause** and **how long causes last**, not over a continuous latent chain. Precision is per item, not per level |

**What I take to be new (the critic judges):**
1. Hazard and volatility posteriors per item of a content-addressed mixture state, tested by the item's own r/p surprise. This gives masses and mobility power-law gap behaviour with learned exponents, and estimated months-long time constants, with no time scale set.
2. The factorial E-step as the join's own operation applied to residuals, with a natural-gradient write that divides surprise by mobility (explaining away by evidence).
3. The bundling theorem: a conjunctive memory's hazard is the sum of its aspects' hazards. This makes factorisation a requirement of multi-timescale memory, not only of combinatorial generalisation.
4. Depth as more factors of one posterior, whose upper items store only interaction residuals.

---

## 6. Learning, stability and cost

**Inner (living).** Every addition is a conjugate count step ((T3)–(T5)) or an exact gap solution ((T1), (T6)). None of them has a free rate: step sizes are evidence ratios and test weights.

**Outer (offline, then replay).** The objective is the join's single objective: the masked conditional negative log-likelihood of the next content under the mean-field read, computed with the state as written. It is backpropagated through the writes in windows of about one minute.
- What it trains here: Q^ℓ_h and K^ℓ_h, the tempering precisions, η_θ, the head order's gauge priors (fixed at zero mean), and the innate items' clock posteriors.
- No gradient reaches beyond the window. That is now harmless, because the slow constants are no longer parameters: they are state, estimated by living.
- Credit over months is structural: carried by items, their masses and their clocks.

**Stability.**
- Clock posteriors only grow: α and β are non-decreasing, as are a and b.
- φ ∈ (0, 1] is monotone in e, so masses stay in [n_0, n_0 + Σ increments].
- (T6) keeps Π > 0.
- (F3) is a convex step per coordinate, since Σ_h shares ≤ 1, so CA1's convex-hull bound holds per head contribution. The sum can leave the hull, which is the point.
- In the join, the mobility stays PSD, so the Lyapunov property under held input is unaffected (the counts move only at presentations and by the exact gap solution).

**Cost.**
- Per item, six more scalars (α, β, a, b, e, m).
- Per tick, the test weights and (T2) cost O(N) per head. The volatility moment costs O(N·D), the same order as the write.
- The factorial sweep adds the residual computation, O(H·D), to H head applications. A stack of L layers costs L times one layer.
- At CA1's sizes (8 heads, N = 1024, D ≈ 330), arranged as 2 layers × 4 heads, inference stays near CA1's 1.1 GFLOP/s and its 33 MB state.
- Training remains sequential (no scan), as in CA1. The sweep order adds no extra sequential depth per tick, beyond the layers.

---

## 7. Failure modes, and room for the operator's switches

**Failure modes.**
1. **Mean-field misattribution.** When aspects are strongly coupled, the factorised posterior may split a surprise wrongly, for example blaming a durable factor too little. Bearing: upper layers catch persistent residuals, and their keys can read the lower posteriors.
2. **Head collapse.** One head explains everything and the others stay at prior. Bearing: the zero-mean gauge priors plus the mean-field gap. If that is not enough, a structural repair is a minimum per-head responsibility entropy as a learning-time regulariser (a hyperparameter of learning).
3. **Ending versus drift confusion** for moderate changes. The two posteriors compete for the same evidence. Bearing: their different gap signatures (§2.3). Where they cannot be separated, the design falls back to both moderately elevated, which errs toward plasticity.
4. **Overconfidence from correlated tests.** At 10 Hz, consecutive ticks are not independent tests. β grows with presented time, which is consistent with the model; α grows only by (1 − A*) increments, which are small for small e. So spurious endings do not accumulate beyond the prior rate unless r/p drops systematically. The volatility shape a grows with the number of observed coordinates per tick, which overstates confidence about v. Repair: count a tick's increments to a by an effective sample size, learned within the window.
5. **The test weight is circular** (p depends on mass). A dormant item is tested weakly through p but strongly through r if its content returns. That is why w averages the two.
6. **The world clock versus the opportunity clock** (ζ) changes what absence does (below). The derivation does not settle it.

**Where the operator's switches have room (neutral; none decided).**

| switch | where this design leaves room |
|---|---|
| `own.time` | whether the autonomous flow runs during gaps (CB1's choice); and whether self-generated presentations (re-entry, rollouts) count as tests of survival (the w of such presentations, learned from 0 or fixed at 0). My additions say only that, where idle motion is allowed, its rate per item grows with the item's volatility and with the gap (§2.4) |
| `ache.ages`, `mourn.drains` | the exposure clock ζ. With ζ = 0, items addressed only by an absent cue lose mass as power laws over the absence, while their content and clocks are kept. With ζ = 1, they do not age at all until their cues recur. Intermediate ζ is possible. How fast either happens is learned per item; which clock applies is not mine to decide |
| `detach`, `letgo.operator` | the learned ending log-odds η_θ, and whether disconfirmation of items addressed by one identity cue is allowed to raise their hazard. As written, it is, by (T2) |
| `hostile.binds`, `bond.any` | per-item body key receptive fields (Route 1): which bodily states address which items is written by living, with no innate restriction. A switch could restrict which body coordinates enter key blocks |
| `L27`, `protest.valued` | none. Nothing here values her outputs by their effect on him |

---

## 8. Every constant, by class

**Learned (outer, by backprop through the writes; frozen at live time except in replay):** Q^ℓ_h, K^ℓ_h (deep, untied); tempering precisions π_K, π_V per head; η_θ (ending log-odds modulation); the join's mobility modulation m_θ and low-rank L (CB1's); n_0 (as α_n/N_free per CCA1 m3), ν_0, s²_min; the innate item field, including its initial clock posteriors (α, β, a, b), whose content is valid only up to the window.

**Learned by living (state, not parameters):** every item's μ, s², ν, m, e, α, β, a, b; the population hyperprior (α_0, β_0, a_0, b_0) by mass-weighted moment matching; the body key receptive fields.

**Hyperparameters of learning:** optimiser, learning rate, batch, truncation window, checkpointing, chunk size, clip, epochs, replay rate and rehearsal mix; the effective-sample-size correction for a (failure 4), if used; the head-entropy regulariser (failure 2), if used.

**Structural choices (each argued):**

| choice | argument |
|---|---|
| two clocks per item (hazard on mass, volatility on evidence) | §2.1: an ending and a drift call for different state changes. One clock conflates them (§3.7, last row) |
| Gamma posterior for the hazard; Inverse-Gamma for the volatility | conjugacy (a closed-form inner rule with no rate). The Gamma's Laplace transform gives the scale-free power-law tail (T1) |
| test weight w = ½(p + r) | §2.3 and failure 5 |
| two-level hierarchy, pooled hyperprior | §2.6: a third level is not estimable from one life |
| exposure clock form, with ζ left undecided | §2.2; the operator's switches (§7) |
| additive value contributions (cooperative, not product of experts) | §3.2: the lowest-order form that can shift a baseline and that gives explaining away |
| mean-field posterior, one sweep per tick in head order | tractability, plus amortisation over time (§3.3). Head order fixes the gauge |
| zero-mean prior on non-first heads' contributions | gauge (§3.4) |
| layers as more factors of the same posterior, keys reading lower posteriors | §3.5: interactions as residual conjunctions, and no likelihood collapse, because all layers predict the raw value block |
| raw body coordinates in every key block and the value block | §4 Route 1: body addressing without outer weights trained on body data |
| clock features (time of day, tick interval) in context | time as a sense, structured by the same factor pressure; names no situation |
| H, L, N, d_k, tick (e.g. 2 layers × 4 heads, N = 1024, 10 Hz) | capacity and cost (§6), as in CA1 |

No constant names a situation or behaviour. **No time constant is set anywhere.** The only places where a time scale enters are:
- the training window, a learning hyperparameter that bounds what the innate clocks can know;
- the lived exposure itself.

---

## 9. Checks run (identities only, /tmp/claude-0/cb2/checks.py)

- K1, Gamma Laplace transform (T1): Monte Carlo 0.08261 against closed form 0.08268.
- K2, alive posterior (T2): exact two-hypothesis Bayes against the r/p formula; equal to machine precision.
- K3, factorial gain (F3): equals the joint-Gaussian conditional; equal to machine precision.
- K4, diffusion count decay (T6): Euler-integrated ODE 1.612885 against closed form 1.612903.
- K5, stabilised forgetting: recursion against the explicit exponentially weighted estimate with a prior; equal to 10⁻¹⁶ (repairs CCA1 m1).
- K6, conjunction survival equals the product of factor survivals: 3.62·10⁻⁴ against 3.56·10⁻⁴ (Monte Carlo, rare-event noise).

## Sources

Read or confirmed for this round:
- Piray and Daw, "A simple model for learning in volatile environments", PLoS Comput. Biol. 16(7):e1007963 (2020), and their 2021 Nat. Commun. follow-up;
- Ross and Zemel, "Learning parts-based representations of data", JMLR 7:2369–2397 (2006) (MCVQ, MCFA);
- Aitchison et al., "Synaptic plasticity as Bayesian inference", Nature Neuroscience 24:565–571 (2021).

From prior reading, as cited: Kulhavý and Zarrop 1993; Adams and MacKay 2007; Fearnhead and Liu 2007; Nassar et al. 2010; Wilson, Nassar and Gold 2013; Behrens et al. 2007; Mathys et al. 2011; Shumway and Stoffer 1982; Särkkä and Nummenmaa 2009; Kirkpatrick et al. 2017; Anderson and Schooler 1991; Wixted and Ebbesen 1991; Fusi, Drew and Abbott 2005; Benna and Fusi 2016; Mozer et al. 2009; Pavlik and Anderson 2005; Zemel and Hinton 1994; Ghahramani 1995; Ghahramani and Jordan 1997; Hinton 2002; Locatello et al. 2020; Goyal et al. 2021; Lample et al. 2019; Whittington et al. 2020; Gershman, Blei and Niv 2010.

---

## Hand-back

**Core equations.**
- Mass: n = n_0 + m(1 + e/β)^{−α}, with κ ~ Gamma(α, β).
- Test: A* = φ/(φ + (1 − φ)(1 − r)/(1 − p)); α += w(1 − A*), β += w e, w = ½(p + r).
- Evidence in gaps: (ν + ν_0) → (ν + ν_0)/(1 + v̄(ν + ν_0)Δe), with v ~ IG(a, b) written from Kalman-smoothed drift moments.
- Factorial model: o^V = Σ_h x_h. The E-step for head h is the join's operation on the residual o − Σ_{h'≠h} ô_{h'}.
- Write: the surprise is divided as P_h/Σ(s² + P).
- Layers are more heads, with deep untied keys reading lower posteriors.

**Across long gaps.** Means and variances are untouched through this route; whether the flow moves them is CB1's own.time choice, and where it does, the rate grows with the gap for volatile items. Masses fall as per-item power laws whose rate slows with the gap, so competition shifts toward durable items. Mobility rises roughly linearly with the gap, at the item's inferred volatility. The clock posteriors do not change. The first contact afterwards is a strong test: a confirmation sharply lowers the hazard (spacing-like), and a disconfirmation makes the item dormant without erasing it.

**How factors emerge.** Four pressures, no labels: the mean-field gap acts as a total-correlation penalty; untied key maps pick separate cues; the bundling theorem (a conjunction's hazard is the sum of its aspects' hazards) rewards sorting by time scale; and division of surprise by mobility sharpens specialisation.

**Constants by class.** No time constant is set.
- *Learned (outer):* key maps, precisions, η_θ, n_0, ν_0, s²_min, and the innate items with their window-limited clocks.
- *Learned by living:* all item clocks and the hyperprior.
- *Learning hyperparameters:* the usual, plus the window.
- *Structural, argued:* two clocks, the conjugate families, w, two levels, additive factors, mean-field order, zero-mean gauge, layers as factors, raw body keys, clock features, and ζ (left to the operator).

**Main open weaknesses.**
- Mean-field misattribution under coupled aspects.
- Ending versus drift confusion for moderate changes.
- Overconfidence of the volatility shape at 10 Hz.
- The ζ exposure clock is undecided and changes what absence does.
- Offline factor separation is limited by Seamless's partner graph.
- Bodily key structure is mostly learned in state (Route 1) and only slowly in the outer maps (Route 3).
