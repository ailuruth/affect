# CF3: The typed lens. One parametrised Bayesian lens, composed and closed by delayed feedback, in which predict, update, learning and act are four passes over one diagram, and every switch place is one mask on one pass of one wire

Designer CF3, round CF (widening slot), 2026-12-14. Slot (00-brief.md, CF3 row): *start from categorical cybernetics and Markov categories. The operation as a composable lens: predict forward, update backward, act as an intervention; conditioning, intervention, her cut of her own output and the total-versus-direct split that leaves `seek.forecast` open, all as diagram rewrites. Say what the categorical view adds as an operation, not only as notation.*

**Binding sources read.** 00-brief.md of round CF; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §1 (typing; K4, K4b); the summary and Report 81 of report.md, with the open-list entry on `seek.forecast`; CE1 §0–§4.7 and CE6 §0–§4.7 (skimmed past that); the three round-CE critiques: CCE1 in full on CE1, CE6, cross-cutting and slots; CCE2 on CE6, the expressivity table and slots; CCE3 on CE6, §8 (seams) and §12–§13 (slots, switch notes).

**Primary sources of the field.** Read in the original this round where marked; the rest is from prior reading and cited by standard reference.
- **Smithe, *Compositional active inference I: Bayesian lenses. Statistical games*, arXiv:2109.04461 (read in the original, §3–§5).** Def. 3.7 (Bayesian lenses as Grothendieck lenses over the state-indexed category Stat); Def. 3.13 (exact lenses); **Thm. 3.14**: for exact lenses, (d ∘ c)^†_π ≈ c^†_π ∘ d^†_{c·π}, up to d·c·π-almost-equality ("Bayesian updates compose optically"); Rem. 3.16: Bayesian lenses, even exact ones, **fail the classical lens laws** (put-put and the like), because an update mixes the prior with the data instead of overwriting it; §3.4: parametrised Bayesian lenses as Para(BayesLens); Prop. 4.11: in a statistical game the composite fitness is the **sum of local fitnesses computed in local contexts**; Rem. 4.17: if fitness depends on the residual, summing may double-count, and "gluing together correlated fitness functions" is left open; Def. 5.9–Prop. 5.10: the KL free energy is an upper bound on the divergence from the exact inversion.
- Smithe, *Bayesian updates compose optically*, arXiv:2006.01631 (abstract read): the same theorem; Bayesian inversion as a state-dependent morphism in a fibred category.
- Braithwaite, Hedges and Smithe, *The compositional structure of Bayesian inference*, MFCS 2023, LIPIcs 272:24 (record and abstract read): Bayesian inversion as a functor into state-dependent optics; a "chain rule for Bayesian inference".
- Tull, Kleiner and Smithe, *Active inference in string diagrams*, arXiv:2308.00861 (abstract read): generative models, updating, planning and free energy in a cd-category; free energy is compositional. No intervention and no open games in the abstract.
- Jacobs, Kissinger and Zanasi, *Causal inference by string diagram surgery*, FoSSaCS 2019 (record read); extended version MSCS 31 (2021) 553–574 with counterfactuals: interventions as an endofunctor performing surgery on the syntactic category; comb disintegration.
- Lorenz and Tull, *Causal models in string diagrams*, arXiv:2304.07638 (record and abstract read): causal models and **functional** causal models in cd-categories; general (soft, conditional) interventions; open causal models with inputs; counterfactuals and identifiability treated diagrammatically; a normalisation box for conditioning.
- Capucci, Gavranović, Hedges and Rischel, *Towards foundations of categorical cybernetics*, ACT 2021, EPTCS 372:235–248 (record, slides read): Para(Optic) for controlled processes; they note that **feedback is missing** from Para(Optic).
- Sprunger and Katsumata, *Differentiable causal computations via delayed trace*, LICS 2019 (record read): St(C), causal stateful computations, with a **delayed trace** (lacking yanking and dinaturality); backpropagation through time as its differential.
- Bolt, Hedges and Zahn, *Bayesian open games*, Compositionality 5 (2023) (record read): open games with stochastic environments and Bayesian Nash equilibria; the category fails to be monoidal in an unexpected way once contexts are generalised.
- From prior reading: Fritz, *A synthetic approach to Markov kernels…*, Adv. Math. 370 (2020) (Markov categories, conditionals, deterministic morphisms, almost-sure equality); Cho and Jacobs, *Disintegration and Bayesian inversion via string diagrams*, MSCS 29 (2019); Fritz and Klingler, *The d-separation criterion in categorical probability*, JMLR 24 (2023); Jacobs, *The mathematics of changing one's mind, via Jeffrey's or via Pearl's update rule*, JAIR 65 (2019); Ghani, Hedges, Winschel and Zahn, *Compositional game theory*, LICS 2018; Fong, Spivak and Tuyéras, *Backprop as functor*, LICS 2019; Cruttwell, Gavranović, Ghani, Wilson and Zanasi, *Categorical foundations of gradient-based learning*, ESOP 2022; Hedges and Rodríguez Sakamoto, *Reinforcement learning in categorical cybernetics*, arXiv:2404.02688; Gavranović et al., *Categorical deep learning is an algebraic theory of all architectures*, ICML 2024.
- Outside the field, used in the derivations (prior reading): Birkhoff 1957 and the Birkhoff–Hopf contraction of positive maps in Hilbert's projective metric; Atar and Zeitouni 1997 and Le Gland and Oudjane 2004 (filter stability by Hilbert-metric contraction; ‖μ − ν‖₁ ≤ (2/log 3)·d_H(μ, ν)); Bougerol 1993 (the Riccati map as a contraction); Pearl 2001 (natural direct effect); Didelez, Dawid and Geneletti 2006 and VanderWeele, Vansteelandt and Robins 2014 (interventional, "randomised" analogues of direct effects, identifiable without cross-world assumptions); Plummer 2015 (cuts); Bingham et al. 2019 (Pyro) and Moore and Gorinova 2018 (effect handlers: `condition`, `do`, `block` as composable program transformations); McKelvey and Palfrey 1995 (quantal response equilibrium); Stahl and Wilson 1995, Camerer, Ho and Chong 2004 (level-k and cognitive hierarchy); Gmytrasiewicz and Doshi 2005 (I-POMDPs); Friston and Frith 2015 (*A duet for one*).

**No validation was run.** No simulation, scripted partner, gate or benchmark. Five identity checks C1–C4 (§13) are in /tmp/claude-0/cf3/checks.py, each on one inequality or identity of §5. The PDF of arXiv:2109.04461 was fetched to read it and is kept only in /tmp/claude-0/cf3/src/.

**Independence.** I read no other round-CF design.

---

## 0. The operation in one paragraph

Her state is a **diagram**: a finite string diagram in a Markov category whose boxes are parametrised, stateful Bayesian lenses and whose wires are typed. Each box holds a belief over its own state wire and has a forward kernel (one tick of its law of change, with its inputs) and a backward map (its approximate Bayesian inversion at the prior the diagram pushes into it). One tick is **one operation run in four passes over the same diagram**: a *forward* pass (predict: push every belief through the composite, her emitted command entering as an input); a *backward* pass (update: the composite lens's inversion, built from the boxes' local inversions by the optic composition rule, conditioning on what the world returned); a *parameter* pass (learning: the reverse pass of the Para construction on the sum of the boxes' local free energies, which sums exactly to the diagram's free energy); and an *act* pass (a forward pass of the diagram with her command wire surgically replaced by a held intervention, scored by her body's expected need cost and used to tilt her habit). Time is the **delayed trace**: the diagram's state wires feed themselves one tick later. Every wire endpoint carries three masks, one per pass that can be withheld: **β** (may the backward pass condition on it), **γ** (may the parameter pass learn through it), **φ** (may the act pass propagate her intervention through it). Every mask setting gives again a lens of the same type, so the cut of her own output, the K4 place, the `seek.forecast` place and the lived-only command path are each one bit on one pass of one wire, set or left open without redesign. What the categorical view adds as operation, beyond notation, is listed in §0.1 and derived in §5.

---

## 0.1 What the categorical view adds as an operation (and what it does not)

| Addition | What it does that a monolithic filter does not | Where |
|---|---|---|
| **Composition is the update rule.** The backward pass of any composite is computed from local inversions, each at the prior the forward pass pushes into it (Smithe Thm. 3.14) | Adding, removing or rewiring a part (a head, a layer, a clock, a model of another agent, an appraisal channel) derives its update; it is exact when the parts are exact, and its error is bounded by a sum of local terms when they are not | §5.1, §5.2 |
| **The free energy of a diagram is the exact sum of its boxes' local free energies** (KL chain rule), which repairs Smithe's Rem. 4.17 for the joint case | Each box learns from its own local term; no double counting; one objective for the whole diagram | §5.2 |
| **A per-pass, per-endpoint mask algebra** (β, γ, φ) | The cut, K4, `seek.forecast`, the lived-only command path and graded attenuation become one bit each, and every setting is well typed. **One wire can be cut for one consumer and evidence for another:** her own output is cut in her own box and is evidence in her model of the other's model of her | §3, §5.3, §5.5, §5.6 |
| **Closing by delayed feedback gives a stability statement across ticks** | A small-gain contraction of the closed act–filter loop in Hilbert's projective metric, with the cut shown to remove the only loop gain that grows with learning | §5.4 |
| **The dyad is a composite of two copies of one box type on a copied parameter wire** | Principle 3 as an equation (her model of another agent is her own box, parameters copied); mutual reading to any depth as a contraction fixed point; the dyad's coupling strength as the loop gain of a composite, a read-out | §5.6 |
| **Replay is a backward pass over the delayed trace** | An offline pass that moves the state by re-crediting stored evidence (smoothing) without adding any | §5.7 |

**What it does not add.** The lens says nothing about what is inside a box. All representational power (additive heads, ordered rows, Lomax dwell, law posteriors, random clocks, certainty only earned) is the host's. Without a host the typed lens is empty. §8 states this in both directions.

---

## 1. Objects

**The ambient category.** 𝐂 is a Markov category with conditionals (Fritz 2020): a symmetric monoidal category with copy Δ_X : X → X ⊗ X and discard !_X : X → I on every object, in which every joint state factors into a marginal and a conditional. Concretely 𝐂 = BorelStoch. The computed subcategory is whatever parametric families the host uses: finite stochastic matrices for assignments, Gauss for linear-Gaussian blocks, finite mixtures of these. A morphism f : X ⇝ Y is a Markov kernel; f is **deterministic** if it commutes with copying. A state is a morphism π : I ⇝ X.

**Typed wires.** The objects are products of typed spaces (constraints.md §1):
- world-caused, observed: the other person's face and voice features 𝒪_F, his words 𝒪_T, her body sensors 𝒪_B, and an **appraisal** channel 𝒪_A (features from a language-layer pass that does not receive her state; CCE3 §7.5's repair);
- computed from her state: her command U (face, voice and timing commands in their learned lift) and her own words W;
- hidden: each box's state wire S_b (the host's configuration: assignments, contributions, latents, laws, clocks);
- parameters: Θ_b per box type.

**A box (the one building block).** A box b is a tuple (S_b, In_b, Out_b, f_b, f_b^♯, F_b) with
- forward kernel f_{b,θ} : S_b ⊗ In_b ⊗ T ⇝ S_b ⊗ Out_b, one tick of the box's law of change and its emission (T carries the world increment Δ and on/off time, as the host's clock requires);
- belief π_b : I ⇝ S_b, stored as the host's sufficient statistics;
- backward map f_{b,θ}^♯(π_b, i) : Out_b ⇝ S_b, an approximate Bayesian inversion of f_{b,θ}(·, i) at the prior π_b, marginal on the new state (a state-dependent morphism, Smithe Def. 3.7);
- local free energy F_b(q; o, π_b, i) = E_q[log q(s′) − log (π_b ⊗ f_b(·, i))(s′, o)], with q the box's posterior. It is the D_KL-free energy of Smithe Def. 5.9.

A box is a **parametrised stateful Bayesian lens**: a morphism of Para(St(BayesLens_𝐂)), using Para for parameters (Capucci et al.; Cruttwell et al.) and Sprunger–Katsumata's St for state carried across ticks.

**A diagram.** D is built from boxes by
- sequential composition (an output wire of one box is an input wire of another),
- parallel composition ⊗,
- copy Δ and discard ! on any wire,
- deterministic boxes (for instance the sum + : V ⊗ V → V that makes contributions additive),
- the **delayed trace**: a state wire leaving at t re-enters at t + 1.

D's external wires are the observed world-caused wires, her emitted U and W (inputs to the law, §2), and the parameter wires. Parameter wires may be **copied** to several boxes: one box type, one parameter, several uses.

**Masks.** Every endpoint e (a wire w entering or leaving a box b) carries three masks:

| mask | pass | values | meaning |
|---|---|---|---|
| β_e | backward | [0, 1] | weight of w's likelihood when b's inversion conditions on it: 1 full evidence, 0 discarded, in between a tempered (power) likelihood |
| γ_e | parameter | {0, 1} | whether the reverse pass of Para routes the local free energy's gradient through e into the parameters that produced e's prediction (0 is a stop-gradient on that wire only) |
| φ_e | act | {0, 1} | in the act pass, whether her intervention reaches b through e (1), or e is fed an independent draw from its own law under her habit regime (0) |

Masks are not parameters and not hand-set tables. They are a typing (§3). Some are derived from a rule; four are the places of the operator's switches and are left open.

---

## 2. The operation

Write D for the diagram, Π_t = (π_b)_b for the beliefs it holds, θ for its parameters, u_{t−1} and w_{t−1} for her last emitted command and words, and o_t for what the world returned at tick t.

**(F) Forward (predict).** The composite pushforward

  Π⁻_t = f_D(Π_{t−1}; u_{t−1}, w_{t−1}, Δ_t),   (F)

and, for every box b, its **local prior** ρ_b = the marginal that the composite pushes into b's inputs and state. Her command and words enter here, as inputs to the law of whatever boxes they are wired into.

**(B) Backward (update).** The composite inversion at Π⁻_t, built by the optic rule:

  (d ∘ c)^♯_ρ = c^♯_ρ ∘ d^♯_{c·ρ},  (c ⊗ d)^♯_{ρ⊗σ} = c^♯_ρ ⊗ d^♯_σ (independent parts),   (B)

applied to o_t with every observed endpoint's likelihood raised to β_e. The result writes each box's belief: π_b ← its posterior. Two composition rules matter in practice:
- **A box that couples parts through one observation** (a deterministic sum + ∘ (c ⊗ d) feeding one observed wire) is inverted **jointly**, as one box. Its inversion is not c^♯ ⊗ d^♯: explaining away between c and d lives exactly there. This is CE1's joint beam sweep, which in this design is one box (§4).
- **Feedback.** The backward pass is run for the newest slice of the delayed trace only (filtering). Running it further back over stored slices is replay (§5.7).

**(P) Parameter pass (learning).** With 𝓕_D = Σ_b E[F_b] the diagram's free energy (which is the exact joint free energy, §5.2),

  θ ← θ − η_θ ⊙ ∇^γ_θ 𝓕_D,   (P)

where ∇^γ is the reverse derivative of Para(St) (backpropagation through the delayed trace, Sprunger–Katsumata) with every endpoint of γ_e = 0 treated as a stop-gradient. Where the host has conjugate updates (the item bank's counts, rows and regressions) those are the parameter pass for their blocks, and (P) covers only the amortised maps (keys, lifts, read-outs). A copied parameter wire sums the gradients of its copies (the reverse of copy is sum), except at endpoints with γ = 0.

**(A) Act pass.** For a candidate command u, rewrite D by **surgery** on her command mechanism (Jacobs, Kissinger and Zanasi): the box that produces U is replaced by the held intervention σ(u, T_c) of CE6 (u held for an Exp(λ_c) time, then habit). At every endpoint with φ_e = 0, the wire is cut from the intervention and fed an independent draw from its law under the habit regime. Call the rewritten diagram D^φ_u. Its normalised discounted occupation ν^φ_{s,λ_c}(u) (CE6's (O), on D^φ_u's generator) gives

  𝒥_t(u) = Σ_k E_{x ~ Π_t} E_{x′ ~ ν^φ_{s_k,λ_c}(u)(x, ·)} [½ Ω_{t,kk} ((m_k(x′) − b*_k)² + v_k(x′))],
  p*_t(u) ∝ π_hab(u | Π_t) · exp(−𝒥_t(u)),   (A)

with the score averaged over her belief (risk-neutral, CE6's η = 0, with CCE1's S1 repair: costs averaged, not predictions). Her emitted u_t is one draw, projected onto the face's and voice's innate limits. The act pass is a read: it writes nothing.

**Iteration.** One tick is (F) → (B) → (P) → (A), and the delayed trace carries Π_t to the next tick. Nothing else exists: every read (horizon predictions, the read of the other through her own boxes, the learned read-out) is a forward pass of D or a sub-diagram of it, never written.

---

## 3. The typing: which masks are derived and which are left open

### 3.1 Derived masks (rules that name no channel)

- **(R1) The cut.** β_e = 0 at every observed endpoint whose value is computed from the **consuming box's own belief**. Her command U and her words W, as observations of her own boxes, are such endpoints. They enter those boxes only as inputs to the law (F), and their habit statistics are fitted as regression targets given the posterior computed without them (CE6's (C1)–(C3)). §5.3 shows this is the exact inversion of the right diagram.
- **(R2) World evidence.** β_e = 1 at every world-caused endpoint, or a learned tempering in (0, 1] where the host tempers (CE1's π_c). The appraisal channel 𝒪_A is world-caused: it is computed from his words by a pass that does not receive her state.
- **(R3) The command path is learned only by living.** γ_e = 0 on every endpoint into the parameters of the u-path (the parts of any law that read U) when the tick comes from recorded data in which the "command" wire carries another person's output. Those parameters start at a zero-mean prior and are written only by her own lived ticks. This is CCE3 §8.1's repair stated as one bit: other people's recordings are never a teacher of what her output does.
- **(R4) Default act propagation.** φ_e = 1 everywhere except at the switch place of §3.2.

R1 is **per consumer**, not per wire. The same wire U is an observation of her own boxes (β = 0 there, by R1) and, in her model of how the other reads her (§5.6), an observation of the other's box, whose belief it is not computed from. There it is world-caused for that box: he does see her face. So β = 1 there, by R2. The algebra types the two endpoints differently, and nothing else needs to be said.

### 3.2 Places left open (operator switches; neutral reading, nothing decided)

| Switch | The bit | Both settings are well-typed lenses |
|---|---|---|
| `seek.forecast` | φ on the endpoints where her intervention reaches the box that models the other agent (the mediator) | φ = 1: total effect of her command; φ = 0: interventional direct effect (§5.5) |
| K4 (strict versus K4b) | γ on the other's face endpoints (learning through them); β on the same endpoints stays 1 under K4b (conditioning allowed) | strict K4: γ = 0 there; K4b's conditioning is β = 1, which K4 does not forbid |
| graded attenuation of her own face (CCE2's information note on facial feedback) | β on her own face endpoint into her own boxes, in [0, 1] | R1 fixes 0 as exact under the correct self-model (§5.3); a value above 0 would be a modelling choice, recorded and not taken |
| whether a box models the other's act as need-tilted (§5.6) | not a switch: a learned tilt κ_o ≥ 0, initialised 0 | |

---

## 4. The strongest line as one diagram

The joined family of round CE (CE1 host, CE3 law payload, CE2 clock, CE6 act and cut) is one diagram D*:
- **Heads** are boxes b_h in parallel. Their contributions meet in one deterministic sum box + before the shared observation. The block (+ ∘ ⊗_h b_h) is inverted **jointly**: CE1's beam sweep over joint tuples, (F) and §3.3 there, is its backward map. It must not be split into per-head inversions (§8).
- **Layers** are sequential composition with a copy of the lower heads' assignments into the upper heads' queries (CE1's E_ℓ).
- **An item's law** (CE3's MNIW payload) is a box inside a head box: nesting is sequential composition on the item's latent wire.
- **The clock** (CE2's renewing speed) is one box on the time wire T, **copied** to every box that reads T. Copy is what makes it shared. Its inversion receives the sum of the gradients of all consumers (the reverse of copy), which is CE2's pooled update.
- **The act** is (A), CE6's definition on D*.
- **The read of the other through her own body** (CE1's self-read) is a second copy of the head boxes, on a copied parameter wire, with his face entering her expressive slot. That is §5.6 at depth 1.

So D* is a special case of the typed lens, and every result of §5 applies to it. Conversely, the typed lens with D* as its diagram is the strongest line plus the five additions of §0.1.

---

## 5. Derivations

### 5.1 Proposition L1 (the update is the composite of local updates, exactly for exact boxes; the masked update is exact Bayes for the masked diagram)

(a) *Exact composition.* If every box's backward map is its exact Bayesian inversion, then (B) is the exact inversion of the composite, up to almost-sure equality under the composite prior (Smithe Thm. 3.14; for finitely supported states, equal outright, Rem. 3.15). By induction it holds for any diagram built from ∘ and ⊗, provided boxes that share an observation are inverted jointly.

(b) *Masks.* Let D_β be the diagram D in which every endpoint with β_e = 0 is replaced by discard, and every endpoint with β_e ∈ (0, 1) by a box whose likelihood is the β_e-th power. Then (B) with masks is the exact inversion of D_β (for exact boxes). Every mask setting is therefore Bayes for *some* model. What R1 adds (§5.3) is that, for the cut, D_β is the right model.

(c) *Approximate boxes give a Jeffrey cascade.* With approximate inversions, c^♯_ρ ∘ d^♯_{c·ρ} applied to o first computes q_d = d^♯_{c·ρ}(o), a distribution on the middle wire, and then pushes it through c^♯_ρ. That second step is Jeffrey's update of c's state by a distribution on the middle wire, not Pearl's update by an observation (Jacobs 2019). Approximate composites update the upper parts of a diagram by Jeffrey's rule on the lower parts' posteriors. §5.2 bounds the cost.

*Argument.* (a) Thm. 3.14, by induction over the diagram's term. (b) Bayes' rule with a discarded or tempered factor. (c) Definition of the composite. ∎

### 5.2 Proposition L2 (the diagram's free energy is the exact sum of the boxes' local free energies)

Take a sequential composite: prior π on X₁, kernel c : X₁ ⇝ X₂, kernel d : X₂ ⇝ Y, observation y. Let the backward maps produce q₂(x₂ | y) (box d, at its local prior c·π) and q₁(x₁ | x₂) (box c, at π), so the composite posterior is q(x₁, x₂) = q₂(x₂)q₁(x₁ | x₂). Then

  F_joint := E_q[log q − log π(x₁)c(x₂ | x₁)d(y | x₂)] = F_d^{c·π}(q₂; y) + E_{q₂}[ KL(q₁(· | x₂) ‖ c^†_π(· | x₂)) ],   (L2)

where F_d^{c·π} is box d's local free energy at its local prior and c^†_π is the exact inversion of c. Equivalently, F_joint = E_{q₂}[log q₂ − log d(y | x₂)] + E_{q₂}[F_c(q₁; x₂, π)]: box d scores only its entropy and its likelihood, and box c scores its own free energy with the middle wire as its datum. Consequences:
- **No double counting.** Each local term uses its own kernel once. Smithe's Rem. 4.17 leaves open how to glue local fitnesses that depend on the residual. For the joint free energy along a composite, (L2) is that gluing, and the plain sum is exact.
- **The composite's marginal error is bounded locally.** KL(q₁ ∘ q₂ ‖ (d ∘ c)^†_π(y)) ≤ [F_d^{c·π}(q₂; y) + log p(y)] + E_{q₂}KL(q₁ ‖ c^†_π) (data processing on the joint). The Jeffrey cascade of L1(c) is no worse than the sum of the boxes' own excess free energies.
- **Learning is local in the objective, global only through priors.** θ_c appears in the second term and in the local prior c·π of the first. So (P) needs the reverse pass only where a box's local prior depends on upstream parameters, which is what Para's reverse composite computes.

By induction (L2) holds for any tree-shaped composite, and over the delayed trace it is the time-sum of local free energies. C3 (§13) checks (L2) on a random discrete instance: 3.6422365308 both ways.

*Argument.* Expand log q and log p; c^†_π(x₁ | x₂) = π(x₁)c(x₂ | x₁)/(c·π)(x₂); the d-part is box d's free energy at prior c·π; the remainder is the conditional KL. ∎

### 5.3 Proposition L3 (the cut is the exact inversion of the closed diagram; with β > 0 the inversion belongs to the wrong diagram)

Close her box b by its own output: u_t = A(Π_t, ξ_t), with ξ_t independent noise and A the act pass. In the closed diagram, U_t is a deterministic function of (Π_t, ξ_t), and Π_t is a function of the history. So U_t ⫫ S_{b,t} | history (d-separation; Fritz and Klingler give it as an equation between diagrams). Conditioning b on U_t therefore changes nothing, and the exact inversion of the closed diagram has β = 0 at that endpoint. Inverting with β = 1 is the exact inversion of a *different* diagram, in which U_t is emitted by S_b through the habit kernel: the diagram of a recorded other person, whose face his own state causes. This is CE6's Prop. 3 and the reafference principle (cited by CCE2), stated as a rewrite. The categorical form adds the per-consumer statement of §3.1: the rule reads "computed from **the consuming box's** belief", so it can hold for one consumer of a wire and fail for another.

### 5.4 Proposition L4 (stability across ticks of the closed act–filter loop: a small-gain contraction, and the gain the cut removes)

*Setting.* Take the discrete part of the state that changes fastest: a box's assignment message p ∈ Δ^{n−1} (CE1's per-head message; CE5's well chain), with the box's content statistics frozen over the stretch considered. One tick of the closed loop is

  p ↦ Φ(p) = Norm( diag(L_o) · p T(u(p)) ),

with T(u) the predict kernel under her command u, L_o the likelihood of what the world returned (the same for every belief, under the cut), and u(p) her act. The act is a draw; take it with common noise, so that u(p) is a measurable function of (p, ξ). Use Hilbert's projective metric d_H on the simplex.

*Facts used.*
- (i) Multiplication by a positive diagonal is an **isometry** of d_H: Bayes' rule with a likelihood that does not depend on the belief never expands distances (C1).
- (ii) A positive kernel contracts d_H by its Birkhoff coefficient τ(T) = tanh(Δ(T)/4), with Δ(T) its projective diameter (Birkhoff–Hopf; C1: worst ratio 0.9992 ≤ 1 over 2000 draws). If T carries a teleport (1 − ε)T′ + ε 1βᵀ toward a full-support base law (CE1's ε_θ), then Δ(T) ≤ 2 log(1 + (1 − ε)/(εβ_min)) < ∞ (C1b: no violation in 2000 draws), so τ̄ := sup_{u∈Y} τ(T(u)) < 1.
- (iii) For two kernels, d_H(qT(u), qT(u′)) ≤ 2 max_{ij} |log T_ij(u) − log T_ij(u′)| ≤ 2 L_T ‖u − u′‖, with L_T the Lipschitz constant of log T in u (C2: no violation).
- (iv) Assume the act map is Lipschitz: ‖u(p) − u(p′)‖ ≤ L_a d_H(p, p′). This holds for (A) with a bounded score: 𝒥 is linear in the belief and bounded by C̄_t (CE6 Prop. 5(c)), ‖p − p′‖₁ ≤ (2/log 3) d_H(p, p′) (Atar–Zeitouni), and the Gibbs tilt of a smooth habit is smooth in its weights.

*Claim (cut).* For every history,

  d_H(Φ(p), Φ(p′)) ≤ (τ̄ + 2 L_T L_a) · d_H(p, p′).

If τ̄ + 2L_T L_a < 1, the closed loop **forgets its initial belief exponentially**, uniformly over every history the world can return. Its trajectory is a continuous function of the world's input and not of where she started.

*Claim (echo).* If her own output is admitted as evidence (β = 1 at her command's endpoint), the likelihood gains a factor ℓ(u(p) | j), which depends on the belief. Then a third term enters:

  d_H(Φ(p), Φ(p′)) ≤ (τ̄ + 2L_T L_a + λ_y · diam_j(m_{j,y}) · L_a) · d_H(p, p′),

for a Gaussian habit of precision λ_y with means m_{j,y}. That is the oscillation over j of log ℓ(u | j) − log ℓ(u′ | j), exact for this case (C4: 0.1, 1.0 and 10.0 at λ_y = 1, 10, 100). **This term grows as her habits sharpen and as her causes' habitual faces become distinct, that is, as she learns.** A loop that is stable for a newborn engine loses the contraction once habits are learned, and the self-confirming certainty of CE6's K6 is the resulting second fixed point.

*Scaling with the tick.* With per-tick teleport ε = h·e, 1 − τ̄ ≈ 2heβ_min. With a one-tick effect of the command L_T = O(h) (CE6 Prop. 7), both sides scale with h, and the condition becomes a statement per unit time: ℓ_T L_a < e β_min (+ the chain's own mixing), independent of the tick rate.

*The Gaussian blocks.* In the strongest line the act enters each item's latent mean only (CE1 (P3)), and covariances do not depend on u. The covariance recursion is the Riccati map, a contraction in the Riemannian metric on positive matrices under detectability (Bougerol 1993). The means are affine in u with gain (I − F)D̄, so ISS with gain ‖(I − F)D̄‖ L_a follows from the contraction of F. Joint stability of assignments and contents together, with contents changing, is **not** shown: content statistics change with responsibilities, which change with p.

*Why the composition matters.* L4 is a statement about closing a lens by delayed feedback through a wire whose backward mask is 0. Feedback that enters only as an *input* to kernels adds an input-gain term (iii). Feedback that enters the likelihood adds a term with no a priori bound (the echo). The rule "close feedback only through forward ports" is checkable on any diagram. It holds for every endpoint typed by R1, so L4 holds for every host with mixing chains, not for one design.

*Argument.* Triangle inequality in d_H: d(Φ(p), Φ(p′)) ≤ d(pT(u), p′T(u)) + d(p′T(u), p′T(u′)) [+ d(diag ℓ(u)·, diag ℓ(u′)·)], then (i)–(iv). ∎

**Relation to what Report 81 asks.** Report 81 lists "a stability statement across ticks for the closed loop of act and filter" as unsolved. L4 gives one for the assignment message at frozen contents, and an ISS bound for the Gaussian means. It is conditional on a mixing margin that, from the teleport alone, is small (§11).

### 5.5 Proposition L5 (`seek.forecast` as one bit: total against interventional direct effect, both bounded and satiable)

Let M be the wires of the box that models the other agent (her read of him through her own boxes), and let her intervention reach her body box both directly (through her own laws) and through M (through his predicted responses).
- **φ = 1 on M's endpoints (total effect).** D^1_u propagates do(u) through every path. ν^1(u) is CE6's (O) on the full diagram.
- **φ = 0 on M's endpoints (interventional direct effect).** D^0_u feeds M's input endpoints from an independent draw of her command under the habit regime, held at its law, while do(u) acts on every other path. In string diagrams this is a single surgery available in any Markov category: replace the wire U → M by the state (habit marginal of U) ⊗ discard of the intervened U at that endpoint. It is Didelez–Dawid–Geneletti's and VanderWeele–Vansteelandt–Robins's interventional (randomised) analogue of the direct effect.

*Three properties hold for both settings.* ν^φ(u) is a probability measure for every u (it is the occupation of a Markov process), so:
- exact satiation, Ω = 0 ⇒ p* = π_hab (CE6 Prop. 1(a));
- zero pull without effect (CE6 Prop. 1(b)): under φ = 0 the condition reads "no effect on the direct paths", so an engine whose only lived effect runs through him has zero pull when the switch is off;
- the bound KL(p* ‖ π_hab) ≤ C̄ and the whitened pull bound (CE6 Prop. 5).

*What the categorical view adds to CCE3's proposal.* CCE3 proposed Pearl's **natural** direct effect. As a diagram, the natural direct effect needs the mediator held at the value it **would have taken** under the habit command *in the same world*. That requires a **functional** model (deterministic mechanisms with exogenous noise) and a twin diagram that copies the noise into both worlds (Lorenz and Tull's counterfactuals). Her boxes are Markov kernels, not functional mechanisms, so the natural form is not identified by her lived data without further assumptions. The interventional form above is. The two coincide when nothing affected by her command confounds the mediator and her body; otherwise they differ. **Recommendation for the place, not for the switch:** write "off" in the interventional form, which needs only the diagrams she already has. Whether off or on is the operator's.

`seek.forecast` (a φ-bit) and K4 (a γ-bit on another wire) are on different passes, so they are independent by construction, as CCE3 §8.3 states.

### 5.6 Proposition L6 (the dyad as a composite of one box type; mutual reading to any depth; the loop gain as a read-out)

*Principle 3 as an equation.* Her model of the other agent is a copy of her own box type B_θ, on a **copied parameter wire** θ → (θ, θ), with his face and voice entering the slot where her own command enters her own boxes (CE1's self-read). The reverse pass of a copy is a sum. So whether living with him writes her parameters through his box is the γ-bit on that copy: γ = 1 means her own laws learn from her read of him, γ = 0 means her read of him uses her laws and never writes them. That bit is the K4 place in its parameter form (§3.2).

*Depth.* B_θ has an input for "the other's output". Fill it recursively:

  B^{(0)} = B_θ[other := habit marginal],  B^{(k+1)} = B_θ[other := B^{(k)} with ports swapped].

B^{(1)} is her read of him (the depth of CE1's self-read). B^{(2)} adds her read of his read of her. In B^{(2)} her own emitted command is an observation of the inner box that models him reading her. By R1–R2 it has β = 1 there and β = 0 in her own boxes (§3.1): the per-consumer typing does exactly what the cut must not forbid.

*Contraction.* Let Ψ map a belief about the other's belief to the next level's belief, at fixed observations. If Ψ is a contraction with constant L_Ψ < 1 in d_H (by L4's argument, L_Ψ ≤ τ̄ + 2L_T L_a for one level, with the other's act map in place of hers), then the depth-k read converges geometrically to a unique fixed point B^{(∞)}, and truncating at depth k errs by at most L_Ψ^k/(1 − L_Ψ) times the first step. Mutual reading has a well-defined infinite-depth form computed at finite cost. When L_Ψ ≥ 1, fixed points may be several. The read is then not unique, and §11 names that as a failure mode.

*The other's act.* Inside B^{(k)}, the other's output is predicted by the box's own act pass (A) run on its inferred state with his inferred need precision, tilted by κ_o g(·). κ_o ≥ 0 is learned with initial value 0 (habit only). At κ_o > 0 the closed pair of act passes is a logit (quantal response) equilibrium of the one-step game in the McKelvey–Palfrey sense. Nothing in the operation requires it.

*Coupling strength.* The brief asks what coupling strength between two agents' states would mean. In the typed lens it is a computable quantity of her own diagram: the loop gain of the composite her-box ∘ swap ∘ other-box ∘ swap, that is, the product of the cross-sensitivities (the spectral radius of the cross-Jacobian of the closed composite at the current belief). It is a generic read-out feature like CE1's order drive, offered to the learned read-out and named nowhere in the mechanism.

*The real dyad.* Her diagram closed with the real other agent (who is not her model) is the composite the brief's open problem names: two agents as one system. L4 applies to it with his true gain in place of her model of it. Her model's loop gain is her estimate of whether the joint system contracts.

### 5.7 Proposition L7 (replay as a backward pass over the delayed trace: re-crediting without new evidence)

Store, for a window of K past ticks, the inputs and observations (feature streams; Principle 7) and the per-tick local priors. An offline pass runs the backward map of the unrolled diagram over the window (fixed-lag smoothing, the lens composite over time). For each tick in the window it produces smoothed responsibilities r̃_{j,τ} in place of the filtered r_{j,τ}, and the host's statistics are corrected by Σ_τ (r̃_{j,τ} − r_{j,τ}) × (that tick's sufficient statistic).

*Certainty only earned.* For every tick Σ_j r̃_{j,τ} = Σ_j r_{j,τ} = 1. The correction moves evidence between items and rows but adds none. Replay therefore never increases total evidence, which is what "replayed evidence is not new evidence" (CCE3's CF4 obligation) requires. Replay as **re-presentation** (feeding stored observations back through (B) as if new) would double-count, and the categorical view says why: it composes the same observation's likelihood twice into one composite.

*State tagging.* The stored local priors are the state each tick was lived in. Removing them makes the backward pass use today's priors on yesterday's data, a different composite. That is the place of the S6 ablation ("removing state tagging from replay removes relationship specificity"), stated as an equation. Replay is CF2's slot. L7 only shows that the lens has a native, non-double-counting form of it.

---

## 6. Expressivity and inductive bias

**What the operation can represent.** The class of filters closed under ∘, ⊗, copy, deterministic boxes and delayed trace, over a host's box types. In particular:
- **Compositional reuse.** One learned box type used in several places through copied parameters: her laws read the other agent with no other-specific parameters, and a new other agent is read from the first tick (zero-shot reuse of her own body model; Principle 3).
- **Nested agent models to any depth** as a contraction fixed point (L6). I-POMDPs (Gmytrasiewicz and Doshi) hold nested beliefs with an explicit level and their own models at each level. Here every level is the same box, so depth adds no parameters.
- **Mixed typing.** One wire with different evidential status for different consumers (§3.1), which a monolithic filter with one mask per channel cannot express.
- **Several reads of one diagram.** Total and direct horizon effects, smoothed and filtered beliefs, forward predictions at any horizon: all are passes or rewrites of one diagram, never written.

**Inductive bias.** Modularity, with explicit wires. Interactions between parts are only those wired, and each wire says on which passes it carries what. For an internal state, this fits in three ways:
- Principle 3 *is* a wiring (her body model copied onto the other).
- Principle 4's rule that the language layer never reads the state below it is a wire that does not exist.
- The project's typing rules (constraints.md §1) are per-channel statements about what may be evidence and what may teach, which is what masks are.

**Effective dimensionality.** That of the host's state, multiplied by the number of box copies in use (one copy per other agent per depth level), with no added parameters. A low-dimensional version (one box, no copies) cannot hold her read of his read of her, and cannot type one wire two ways.

---

## 7. Learning

- **Objective.** The time-sum of the diagram's free energy, 𝓕 = Σ_t Σ_b E[F_b] (exact by L2), plus CE6's calibration of the horizon rates s_k and the commitment rate λ_c from her own realised body and hold times (predictive, not outcome objectives).
- **Credit over time.** The reverse pass of St (backpropagation through the delayed trace) for amortised maps, truncated to a window; conjugate online updates for the host's statistics (counts, rows, regressions), which need no backpropagation.
- **What is learned live and what offline.** Live: the host's statistics, the u-path from zero (R3), κ_o from 0. Offline, frozen live: key, lift and read-out maps, as in the host. The γ-masks say which parts each data source may write, per wire.
- **Stability of learning.** The parameter pass changes the kernels the act pass uses. L4 holds at every fixed θ, so the slow parameter drift is safe as long as τ̄ + 2L_T L_a < 1 holds along the path. L_T grows as the u-path learns an effect, so the loop's margin is spent as she learns what her output does. That is a design consequence to monitor, not a hidden constant.

---

## 8. Against the strongest line, in both directions

**What the typed lens can do that the strongest line (CE1 + CE3 + CE2 + CE6) cannot, as written:**
1. **Derive the update for any change of structure.** Adding a head, a layer, an appraisal channel, a model of another agent, or a second clock is a rewiring, and (B) follows (L1). The strongest line's sweep is written for its own fixed structure.
2. **State the diagram's objective as a sum of local terms, exactly** (L2), and bound the composite's error by local excesses.
3. **Type each endpoint on each pass.** The cut, K4, `seek.forecast` and the lived-only command path are one bit each, and **one wire can be evidence for one consumer and cut for another** (§3.1). The strongest line has one (ω, χ, σ) triple per block (CE1 §1) and no per-consumer typing, so it cannot represent her model of the other's read of her without either cutting it or echoing it.
4. **A stability statement across ticks** for the closed loop (L4), and the identification of the echo as the one loop gain that grows with learning.
5. **Mutual reading beyond depth one**, with a contraction criterion and a loop-gain read-out (L6).
6. **Replay as smoothing that adds no evidence** (L7).
7. **An exact, identifiable "off" form for `seek.forecast`** that needs no functional model (L5).

**What the strongest line can do that the typed lens cannot, by itself:**
1. **Everything about content.** Additive explanation, order, dwell, earned certainty, law posteriors and the random clock are the host's. The typed lens with a trivial host has none of them.
2. **Explaining away across heads** happens only in a joint inversion of the sum box. The lens's default composite (B) inverts parts separately, and doing so here would lose explaining away (L1(c), the Jeffrey cascade). The typed lens must treat CE1's joint beam step as one indivisible box. The categorical view does not find that boundary; it only says that one must exist wherever parts share an observation.
3. **Certainty theorems.** CE1's clipped-spectrum Prop. 2 and CE3's bounds are per box. Composition keeps them (a composite of information-losing predicts loses information; data processing), but the lens proves none of them.
4. **Cost.** The strongest line's monolithic sweep can share work across heads that a generic composite would repeat.

**Net.** The typed lens is the strongest line's grammar and closure, not a rival host. The strongest line is the best content found for its boxes.

---

## 9. Against existing operations, in the original

- **Softmax and linear attention.** Attention is one box: a kernel smoother whose "inversion" is a softmax over stored keys (CE1's key-only read). It has no backward pass in this sense, no composition law for updates, and no typing of what may be evidence. A transformer layer stack is a sequential composite of forward maps only (Gavranović et al. 2024 put attention in the categorical-deep-learning frame). *Attention can:* attend over an unbounded context and train in parallel, which the typed lens inherits only if a box does.
- **State-space models (S4, Mamba).** A linear SSM is one box with a Gaussian forward kernel. Its discretised recurrence is the forward pass of one stateful lens, with no inversion. *SSMs can:* hold long convolutional memory at fixed cost.
- **Fast weights and delta-rule memories.** The delta rule is one box's parameter pass (a regression write). The typed lens separates the state pass from the parameter pass and types both. *They can:* write nonlinear memories by gradient at scale.
- **Memory networks, NTM.** Reading and writing are separate heads on one memory, with no composition law and no typing of self-produced input. *They can:* store verbatim.
- **Hopfield networks.** Energy descent in one box. The typed lens has no attractor completion of its own.
- **Predictive coding and active inference.** Closest in spirit. Tull, Kleiner and Smithe already write predictive processing and free energy in string diagrams and show free energy is compositional. Differences: (i) the act here is an intervention (surgery) scored risk-neutrally and exactly satiable, not expected free energy, which does not vanish at satiation (CE6's G-split); (ii) self-produced input is typed per consumer, where active inference uses a graded sensory attenuation (Brown et al. 2013, cited by CCE2) on one precision; (iii) L2's exact gluing and L4's closed-loop contraction are not in those papers as far as I read them (abstracts only for Tull et al.).
- **Bayesian lenses and statistical games (Smithe).** The building block is Smithe's. New here: the three-pass mask algebra (β, γ, φ) with a per-consumer rule; the act pass as surgery inside a lens diagram; the closure by delayed trace (which Capucci et al. note is missing from Para(Optic)) with a stability statement; the KL-chain gluing for Rem. 4.17's joint case.
- **Open games (Ghani, Hedges et al.; Bolt, Hedges and Zahn).** Open games compose players whose best-response predicates hold at equilibrium. L6's κ_o > 0 gives a logit equilibrium, but the typed lens does not assume the other optimises (κ_o starts at 0), and her own act is a Gibbs tilt of habit, not a best response.
- **Probabilistic programming effect handlers (Pyro's `condition`, `do`, `block`; Moore and Gorinova 2018).** These are the closest operational ancestor of the masks: `block` hides a site, `do` intervenes, `condition` observes, and handlers compose. The typed lens's masks are per pass (forward act, backward state, backward parameter), and per consumer. The derivation that one of them (β per consumer) is exact for a self-closed agent (L3), and the stability consequence (L4), are not in that literature as far as I know.
- **I-POMDPs and level-k models.** Nested beliefs at explicit levels with separate models. Here one box type at every level, a contraction criterion, and depth as a truncation of a fixed point.
- **Friston and Frith 2015 (*A duet for one*).** Two agents with the same generative model synchronise. L6 gives the same structure (copied parameters) with a computable loop gain and a contraction criterion, inside one agent's model.

---

## 10. Constants

| Constant | Kind | Note |
|---|---|---|
| the host's parameters and hyperparameters | as in the host | unchanged |
| masks from R1–R4 | structural, derived | a typing rule that names no channel |
| φ on the mediator (`seek.forecast`), γ on his face (K4), graded β on her own face | **operator switch places** | left open; §3.2 |
| κ_o (tilt of the other's predicted act) | learned, initialised 0 | |
| depth k of mutual reading | hyperparameter of computation | chosen by tolerance, L_Ψ^k/(1 − L_Ψ) |
| replay window K | hyperparameter of computation | |
| λ_c, s_k | learned by calibration (CE6) | |
| η_θ (parameter step) | hyperparameter of learning | |
| which boxes share an observation and are inverted jointly | structural | argued: wherever explaining away must hold (§8) |
| one other-agent box per typed set of another agent's channels | structural | constraints.md §1's typing; names no situation |

---

## 11. Failure modes and weaknesses (plainly)

1. **The weakest point.** The field's operational additions are about composition, typing, closure and analysis, not about new content inside the state. A critic may read §0.1 items 1–2 as a reorganisation of the strongest line. What I hold to be operation rather than notation: per-consumer typing (§3.1), the closed-loop contraction with the echo gain (L4), depth-k mutual reading on one box type (L6), the identifiable off form (L5) and non-double-counting replay (L7).
2. **L4's margin may be tiny.** From the teleport alone, 1 − τ̄ ≈ 2heβ_min, which falls with the number of items. Unless the chains themselves mix, the condition τ̄ + 2L_T L_a < 1 may only just hold, and it is spent as the u-path learns. L4 also freezes content statistics. Joint stability is not shown.
3. **Mutual reading may not contract** exactly when the dyad is strongly coupled (L_Ψ ≥ 1). The depth-k read then depends on k and on initialisation. This could be read as an emergent property (several stable mutual readings). As an operation it is a defect: the read is not unique.
4. **Joint-inversion boundaries are not found by the theory.** Splitting a box that shares an observation loses explaining away silently (L1(c)). Which boxes to keep whole is a structural choice per diagram.
5. **Jeffrey cascades with approximate boxes** can propagate a confident lower-layer error upward with full weight. L2 bounds the cost, but only by the lower box's own excess free energy, which is not observed.
6. **Per-consumer typing is a new place for errors.** A wire wrongly typed as world-caused for some consumer re-opens the echo in that consumer. R1 is a rule, but applying it requires knowing, for every consumer, whether the wire is computed from that consumer's belief. Inside her model of the other this is a modelling claim about him.
7. **Cost.** Each other agent at depth k adds k copies of the host's box per tick. The strongest line's beam cost multiplies accordingly. Depth 1 to 2 is the practical range.

---

## 12. Room for the operator's switches (neutral reading; none decided)

- **`seek.forecast`.** One φ-bit on the mediator endpoints (§5.5). Both settings are satiable and bounded. The off form is written as the interventional direct effect because the natural one needs a functional model she does not have. Independent of K4.
- **K4.** One γ-bit on his face endpoints and on the copied parameter wire into her model of him (§5.6). K4b's conditioning is β = 1 there. CCE3's note stands: strict K4 leaves his face as an unconditioned path when she learns what her output does. In the lens view, that is a γ = 0 endpoint upstream of a γ = 1 endpoint on the u-path.
- **Graded attenuation of her own face** (an information note from CCE2, not a switch): one β ∈ [0, 1]. L3 says 0 is exact. L4 says any value above 0 adds a loop gain that grows with learning (proportional to β·λ_y·diam). That is a fact to place beside the question if it is ever put.
- **`own.time`, `ache.ages`, `mourn.drains`.** Inside the host's boxes and clock (CE2's off-time intensity on the copied time wire). The typed lens adds nothing and decides nothing.
- **`L27`, `protest.valued`, `hostile.binds`, `detach`, `letgo.operator`.** No term of the typed lens touches them. With φ = 1, the act pass runs through the model of the other agent, so whatever the host's laws say about his responses enters the score, bounded by CE6 Prop. 5.

**Illustration only, not a part of the mechanism.** With φ = 1 and a learned u-path through her model of him, the act pass could come to prefer outputs that her lived history shows move his responses in ways that relieve her deficit. With φ = 0 it could not, and only her direct effects would pull. Which of these she does is the switch's.

---

## 13. Checks (/tmp/claude-0/cf3/checks.py; identities only)

| Check | What | Result |
|---|---|---|
| C1 | Bayes multiplication is a d_H isometry; kernel contraction by tanh(Δ/4) | isometry true; worst ratio 0.9992 ≤ 1 (2000 draws) |
| C1b | teleport diameter bound Δ ≤ 2 log(1 + (1 − ε)/(εβ_min)) | 0 violations / 2000 |
| C2 | input sensitivity d_H(qT(u), qT(u′)) ≤ 2 max |log T(u) − log T(u′)| | 0 violations / 2000 |
| C3 | (L2) on a random discrete chain | F_joint = F_d + E KL₁ = 3.6422365308 |
| C4 | echo oscillation = λ_y·|u − u′|·diam(m) | 0.1, 1.0, 10.0 at λ_y = 1, 10, 100, equal to the prediction |

---

## Hand-back

- **Operation in one sentence.** Her state is a string diagram of parametrised, stateful Bayesian lenses closed by delayed feedback, and one tick is four passes over it (predict, composite update, parameter learning, and an act pass by surgery on her command mechanism), with every endpoint typed by three masks.
- **New.** Per-pass, per-consumer typing, under which one wire is cut in her own boxes and is evidence in her model of the other's read of her. An exact KL-chain gluing of local free energies (Smithe's Rem. 4.17, joint case). A small-gain contraction across ticks of the closed act–filter loop, with the echo shown to be the loop gain that grows with learning. Mutual reading to any depth on one box type as a contraction fixed point, with the dyad's loop gain as a read-out. An identifiable off form for `seek.forecast`. Replay as smoothing that adds no evidence.
- **Over the strongest line.** Structure changes derive their update. Switch places are single bits. It has a stability statement, depth beyond one in reading the other, and per-consumer typing. **The reverse:** all content (additive heads, order, dwell, laws, clocks, certainty theorems) is the host's; joint inversions that carry explaining away must be kept whole, and the lens does not find where.
- **Weakest point.** The additions are compositional and analytic rather than new content. L4's margin may be tiny and freezes contents. Mutual reading need not contract when coupling is strong.
