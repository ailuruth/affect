# CI2: The handled tick. Her state as one probabilistic program written once, with three operations (sample, observe, command) and one normaliser; living, the act, every "off" form, the K4 shadow, replay, the decision-time rule, reading the other and running on slower clocks are handlers of that one term, and the equational laws of the handlers carry the guarantees

Designer CI2, round CI (widening; full pace), 2026-12-14. Slot (00-brief.md, CI2 row): *new field: algebraic effects and the semantics of probabilistic programs. One tick as one handler; the operation as one program with four effects (predict/sample, condition, write, intervene); the act, every "off" form, the K4 shadow, replay and the decision-time rule as handlers of that one program, not as modules; what the equational laws of the handlers guarantee.*

**Binding sources read.** Round CI's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §1–3 (K4, K4b, K6, with the 2026-12-01 annotations); the summary, Report 84 and the open-questions list in report.md (`seek.forecast`'s five "off" rows; K4's three readings and its word clause); CH1 (sections 0–4 in full, the rest skimmed), CH5 (§0, §2.6–§3.4, Prop. R), CH6 (§0); critic-CCH1.md (§1, §3, §8–§10), critic-CCH2.md (§1, §8–§11), critic-CCH3.md (§1, §8, §12–§13).

**Primary sources of the field, checked this round** (record and abstract unless marked):
- Plotkin and Pretnar, *Handling algebraic effects*, LMCS 9(4), 2013 (and ESOP 2009): handlers as homomorphisms out of the free model of an equational theory. From prior reading.
- Plotkin and Power, *Algebraic operations and generic effects*, 2003; Hyland, Plotkin and Power, *Combining effects: sum and tensor*, TCS 2006 (the tensor of two theories is the theory in which their operations commute). From prior reading.
- Staton, *Commutative semantics for probabilistic programming*, ESOP 2017, LNCS 10201: programs denote s-finite kernels, so `let` bindings commute even with unnormalised scores (checked: record and abstract).
- Staton, Yang, Wood, Heunen and Kammar, LICS 2016; Heunen, Kammar, Staton and Yang, LICS 2017 (quasi-Borel spaces): normalisation as a separate effect, posterior = normalise(⟦program⟧). From prior reading.
- Dash, Kaddar, Paquet and Staton, *Affine monads and lazy structures for Bayesian programming*, POPL 2023: discardability of normalised subprograms. Cited from the reference list of Wang et al. 2025 (below).
- Ścibior, Ghahramani and Gordon, Haskell Symposium 2015; Ścibior, Kammar and Ghahramani, *Functional programming for modular Bayesian inference*, ICFP 2018 (PACMPL 2, art. 83): inference representations and transformers, correctness of SMC, PMMH and SMC² by composition (checked: record and abstract).
- Bingham et al., *Pyro*, JMLR 20, 2019 (poutine handlers: `trace`, `replay`, `condition`, `do`, `block`, `mask`, `scale`). Moore and Gorinova, *Effect handling for composable program transformations in Edward2*, arXiv 1811.06150, 2018 (checked: record and abstract).
- **Interventions as handlers:** ChiRho (Basis; design notes and tutorial checked: `do`, `MultiWorldCounterfactual`, `TwinWorldCounterfactual` with exogenous noise shared across worlds). **Wang, Stein, Bingham, Feser, Kammar, Lee and Yallop, *Typed abstractions for causal probabilistic programming*, 2025 (full text of the extended abstract read):** ChiRho distilled as a Haskell library; a reader monad `Caus` graded by typed intervention points; twinning by multi-values that share every exogenous variable across worlds; identifiability "addressed separately". Tavares et al., *A language for counterfactual generative models*, ICML 2021 (record, from that paper's references). Jacobs, Kissinger and Zanasi, *Causal inference by string diagram surgery*, FoSSaCS 2019 (from the same references).
- Baudart, Mandel, Atkinson, Sherman, Pouzet and Carbin, *Reactive probabilistic programming*, PLDI 2020 (ProbZelus; checked: record and abstract): probabilistic stream functions with a measure-theoretic semantics, inference in the loop, and bounded-memory streaming delayed sampling.
- Gorinova, Gordon and Sutton, *Probabilistic programming with densities in SlicStan*, POPL 2019 (checked: record): an information-flow type system with levels (data, model, generated quantities) and a noninterference theorem; Gorinova et al., *Conditional independence by typing*, arXiv 2010.11887 (record).
- Abadi, Banerjee, Heintze and Riecke, *A core calculus of dependency*, POPL 1999; Volpano, Smith and Irvine 1996 (noninterference by typing). From prior reading.
- Stuhlmüller and Goodman, *Reasoning about reasoning by nested conditioning*, Cognitive Systems Research 2014; Rainforth, *Nesting probabilistic programs*, UAI 2018 (consistency needs the inner estimate to grow). From prior reading.
- Leijen, *Type directed compilation of row-typed algebraic effects*, POPL 2017, and *Implementing algebraic effects in C*, APLAS 2017 (tail-resumptive operations). From prior reading.
- Roy, Mansinghka, Goodman and Tenenbaum 2008 (stochastic memoisation, DPmem). From prior reading.
- Ortega et al., *Shaking the foundations: delusions in sequence models for interaction and control*, arXiv 2110.10819, 2021 (actions as interventions); Toussaint 2009 and Levine 2018 (planning and control as inference). From prior reading, as cited in CH1 and CH5.

**No validation was run.** No simulation of behaviour, no scripted partner, no gate, no benchmark. Two equation checks (H1, H2; §13) on a two-situation toy and on one Bernoulli site are in /tmp/claude-0/ci2/.

**Independence.** I read no other round-CI design.

---

## 0. The operation in one paragraph

Her state is **one probabilistic program, written once**: a term `tick` over a signature of three operations, `sample` (draw from one of her learned kernels), `observe` (a world channel's value enters; the term never supplies it) and `cmd` (the value of a forward wire, R1′), plus one normaliser `query`. Her parameters are latent variables of the same program, so learning is not a fourth operation: in the exact semantics a write is an `observe` that reaches θ, and in the run it is the natural-parameter step of the conjugate handler, tempered by the ledger. One tick of her life is **one fold** of the term into the measure monad with the living handler: Π_{t+1} = normalise(⟦tick⟧_live(Π_t; o_{t+1})), which is Bayes's filter with learning. Every other thing the line built as a module is **another handler of the same term**: the act is a nested `query` that runs the term forward under `do` on her command wires, scored by its need cost against her habit; the "off" forms are handlers that redirect one `cmd` wire (single-world, separable) or share noise across two runs of the term (cross-world); the K4 shadow is a handler that turns the forbidden channels' `observe` into "missing"; K4's word clause turns their `observe` into `do`; replay is `replay∘trace` on stored streams; the decision-time rule is the requirement that the clause which records an act be **tail-resumptive** (it writes before resuming and never sees the continuation's result); reading the other is `query` over the term under a **port swap**; slower time scales are the term under a **clock subordination**. The handlers are not twelve rules: they are generated by **three kinds of redirection** (rename a site, fix a site, re-source a site's data) plus the one fold, and their **equational laws** give, once and for all, the properties the line proved module by module: the separable "off" passes the no-effect test, the cross-world "off" cannot be representation-free, K4 is noninterference, self-evidence is unwritable, hindsight credit is unwritable, and every approximation's error is counted against one denotation.

**The one-line form.**

  (Π_{t+1}, ρ_t) = normalise ⟦tick⟧_{h_live}(Π_t ; o_{t+1}),  h ∈ ⟨rename, fix, re-source⟩ ⋉ {fold},
  h_live(cmd ω) = draw u ~ query[ u ~ π_hab(·|Π_t) ; score e^{−𝒥^σ(u)} ], record ρ_t, resume with u on every ω.   (O)

Here Π is a measure over her latent state s and her parameters θ jointly, ρ_t is the decision record, and 𝒥^σ(u) = E ⟦tick^L⟧_{h_σ ∘ do(ω⃗ = u) ∘ fwd}(Π_t)[c] is the same term run L ticks forward under the "off" handler σ.

---

## 0.1 What this design takes from the line and what it adds

**Taken as the term's kernels (not re-derived):** the box B_θ of CH1 (items, stalks, two-port laws, sheaf relations, rows, habit maps), the node and the split command of CH6, the instrument of CH4 with decision-time regressors, the act of CH5, the ledger of CH2, the stability account of CH3. All of them enter only as the **kernels** the term calls or as **handlers' analysis**; the term itself names none of them.

**Added (the field's contribution):**
1. The host's whole tick as one term with three operations; R1′ and CH6's split as properties of the signature, not of a module (§2).
2. Learning as `observe` on θ, so the four actions of CCH3's reduction become three operations and one normaliser (§3.2).
3. A classification of "off" forms by which operation their handler touches, with a theorem: handlers that redirect only `cmd` sites pass the sharp null; handlers that rewrite `sample` sites do not in general; shared-noise handlers are not homomorphisms of the probabilistic theory, which is exactly why cH depends on the noise representation (Thms 1–2).
4. K4 under each reading as a label discipline with a noninterference theorem; the shadow as a handler (Thm 3).
5. The decision-time rule as tail-resumption, from which CH5's Prop. R follows (Thm 4).
6. The act's free energy and perception's free energy as the log-normaliser of the same `query` primitive (Prop. 5).
7. Persons and time scales as a group action and a monoid action on the term (Prop. 6).
8. One error budget: every approximate handler (beam, Boyen–Koller projection, guarded merge, fixed-gain level 2) is an inference transformer judged against one denotation (Prop. 7).

---

## 1. The field in the form used here

- **Algebraic operations and the free model.** A signature Σ lists operations op : A ⇝ B (a parameter in A, a result in B). Terms over Σ form the free monad T_Σ. An equational theory E is a set of laws between terms; its models are the semantics that respect them.
- **Handlers.** A handler is an algebra for Σ (a clause per operation, which receives the parameter and the continuation k) and so, by freeness, a unique homomorphism ⟦−⟧_h out of T_Σ (Plotkin and Pretnar). A handler is **sound for E** when it equates whatever E equates; only then is it a function of the program's meaning rather than of its text.
- **Probabilistic programs.** With Σ_prob = {sample, score}, Staton's semantics sends a term to an s-finite kernel. Two laws matter here:
  - **(Comm)** let x = M in let y = N in P = let y = N in let x = M in P whenever x ∉ fv(N), y ∉ fv(M) (Staton 2017; holds even with scores);
  - **(Disc)** let x = M in N = N whenever x ∉ fv(N) and M is normalised, i.e. contains no score (affine; Dash et al. 2023). It fails for M with a score, because a score changes the total mass.
  - Normalisation is a separate step: posterior = ⟦P⟧ / ⟦P⟧(1).
- **Nested queries.** A term may contain `query[M]`, a normalised inner program, used as a sampler by the outer one (Stuhlmüller and Goodman: an agent reasoning about another agent's conditioning). Rainforth 2018: a Monte Carlo estimate of a nested query is consistent only if the inner budget grows with the outer one.
- **Interventions as handlers.** Pyro's `do` and ChiRho's handlers redirect a named site to a value; ChiRho's twin-world handler runs two copies sharing every exogenous noise; Wang et al. 2025 grade the causal monad by its typed intervention points and leave identifiability outside the language.
- **Streams.** ProbZelus gives probabilistic stream functions a semantics and runs inference in the loop with bounded memory: the nearest prior to "one tick as one program over an infinite stream".
- **Information flow.** A type system with a lattice of labels and the rule "a value's label is at least the join of the labels it was computed from" gives noninterference: changing high inputs changes no low output (Volpano–Smith; Abadi et al.'s monadic DCC; SlicStan's levels inside a probabilistic language).

---

## 2. Objects

### 2.1 Wires, channels and labels (structural, from constraints.md §1)

- **World channels** 𝒞_W = {body sensors, context, his face/head/gaze/prosody r_F, his words r_T (through the frozen encoder), Claude's drafts}. Each carries a label from a small lattice ℒ (§5.3) that only the K4 readings use.
- **Forward wires** 𝒲 = her command's coordinates (face, voice, timing, composition, draft choice), each copied once per kernel family that reads it. In particular every command coordinate has a wire ω^{◁her} into her own laws and a wire ω^{◁him} into the other's kernels (CH6's split, now forced: see §2.3).
- **Ports** of the box: S (own output), O (other's output), Bd, C (CH1 §1.2). A **port swap** σ_P is the involution S ↔ O on port labels and 𝒲 ↔ his read act.

### 2.2 The signature Σ (three operations and one normaliser)

| Operation | Parameter | Result | Meaning in the term |
|---|---|---|---|
| sample_k | kernel name k ∈ 𝒦, arguments a | x ∈ X_k | a draw from her learned kernel K_θ,k(· \| a) |
| observe_c | channel c ∈ 𝒞_W, predictive kernel name k, arguments a | unit | channel c's value at this tick is scored by K_θ,k(o_c \| a); **the term never supplies o_c** |
| cmd_ω | forward wire ω ∈ 𝒲, the belief summary f | u_ω ∈ U_ω | the value placed on wire ω |
| query | a term M | a normalised measure | normalise ⟦M⟧ |

𝒦 is the set of kernel families of the box: item laws (L), dormant laws, relations (the split-step factor R), rows, content emissions, habit maps, the node coefficient's emission, level 2's update, and the prior over θ and its drift. **None of them is a situation; they are the box's kernels, named by type.**

Why there is no `write`: θ is a latent of the program (§3.2). Why there is no separate `condition`: `observe` is the only way data enter, and its data come from the handler. Why `cmd` is not `sample`: a forward wire has no default distribution in the term; which value it carries is decided by whoever handles it. That is R1′ as a signature fact.

### 2.3 The term `tick`, written once

With s = (κ, z, y, η) her full latent (level-0 assignments and stalks, level-1 section, level-2 log-odds; CH1 §1.5) and θ her parameters:

```
tick(Π) :=
  (s, θ) ← sample_belief(Π)                         -- her present belief
  f      ← summary(s, θ)                            -- deterministic (features of the present)
  u⃗      ← for ω in 𝒲: cmd_ω(f)                      -- every forward wire, each asked separately
  θ'     ← sample_drift(θ)                          -- parameters may move (learned drift; floors as margins)
  s'     ← sample_box(s, θ'; u⃗^{◁her}, u⃗^{◁him})      -- one split step of the box at all three levels
  for c in 𝒞_W: observe_c(emit_c ; s', θ', u⃗)        -- each world channel scored by its emission
  return (s', θ')
```

Every line is one operation of Σ; the box's own structure (heads, items, relations, levels, co-emission) lives inside `sample_box` and `emit_c`, exactly as CH1 §2 writes the generative model. **The term never names a situation, never names an "off" form, a shadow, replay or a reading. Those are handlers.**

**The split is forced.** Because cmd is asked once per wire and his kernels read only ω^{◁him} wires, the term has two sites for each command coordinate. In life one handler answers both with the same value (§4.1). CH6's "copy the command wire in two" is no longer a design move; it is what the term looks like when each kernel reads its own wire.

### 2.4 The state

Π_t = a measure over (s, θ), represented by whatever the living handler keeps (CH1's per-head floored messages, Gaussian components and stored stretches, plus natural parameters of θ's blocks). Plus the record store {ρ_τ}_{τ≤t} and the stored world streams {o_τ}. Nothing else.

---

## 3. The one fold

### 3.1 Living

The living handler h_live interprets:
- sample_k ↦ the kernel itself (a draw, or, in the exact semantics, integration);
- observe_c ↦ score K_θ,k(o_{c,t+1} | a) with o_{c,t+1} **read from the sensor stream**;
- cmd_ω ↦ the act clause (§4.2), the **same** u on every wire (the diagonal);
- query ↦ normalisation.

Then

  Π_{t+1} = normalise ⟦tick(Π_t)⟧_{h_live},   (F)

the marginal on the returned (s', θ'). This is the Bayes filter for the joint (s, θ): predict = the sample lines, update = the observe lines, normalise = Bayes's rule. The evidence of the tick is the total mass Z_{t+1} = ⟦tick(Π_t)⟧_{h_live}(1) = p(o_{t+1} | o_{≤t}, u_{≤t}), and her perceptual free energy is −log Z_{t+1}.

### 3.2 Learning is observe on θ

Because θ is sampled inside the term, every observe line that depends on θ updates θ's posterior. For the box's blocks, whose kernels are exponential families in θ with conjugate priors (MNIW laws, Gamma–Dirichlet rows, Beta loadings, Gaussian contents), the exact update of θ given (s, s', o) is addition of sufficient statistics to natural parameters:

  λ_b ← λ_b + T_b(s, s', u⃗, o),  b a block.   (W)

The run cannot keep (s, θ) jointly. The handler that keeps them factorised, q(s)·Π_b q(θ_b), and adds **expected** statistics E_{q(s,s')}[T_b] is the conjugate (variational) handler; it is the one "write" of the line, and it is a handler choice, not an operation. Its known defect is over-certainty when s is poorly seen (CG1's (CW), CCG1). The ledger repairs it as a **tempering handler**: observe_c ↦ score K(o | a)^{τ_b} for the purpose of θ_b, with τ_b the certified-to-complete information ratio (CH2), so mean and spread are one tempered posterior (CCH3's repair of CH2 S1, here a handler: Pyro's `scale`). Laws: scale_τ ∘ scale_τ′ = scale_{ττ′}; scale_1 = id.

Learned drift is sample_drift(θ), so forgetting of learned content is a kernel of the same term with its own learnable law (CCH3 §8.2's "one learned drift per block"). Births of new items are **stochastic memoisation** of the item-law kernel (DPmem): a `sample_k` whose kernel is a CRP over items, so structure growth is inside sample, not a structural move outside the program.

**What does not reduce to (W).** The Boltzmann-phase learning of CG5's relations and the instrument's moment write for command columns are not conjugate observes; they are written in §4.5 as handlers on the same sites. If CI1 makes every block a natural-parameter step, they reduce; this design does not depend on it.

### 3.3 Iteration over time

Life is the stream function iterate(tick) interpreted by h_live on the sensor stream: a ProbZelus-style probabilistic stream with inference in the loop. Every tick is the same term; nothing in the term depends on t.

---

## 4. Handlers: what the line called modules

Every handler below is built from three redirections of a site, composed with the one fold:
- **rename** (a relabelling of operation names or ports: Σ → Σ),
- **fix** (a site's result is supplied: cmd or sample ↦ a value or a draw from a stated law),
- **re-source** (an observe's data come from another source: the sensor stream, a stored stream, "missing", or a draw from its own emission).

Each is a homomorphism T_Σ → T_Σ (a uniform handler), so they compose and the fold applies after them.

| What the line built | Handler | Kind | Site touched |
|---|---|---|---|
| living | h_live | the fold | all |
| the act (CH5) | act clause of h_live: a nested query of the term under fwd ∘ do | fix cmd | cmd |
| forecast rollout | fwd: observe_c ↦ sample from its emission | re-source (to "draw") | observe |
| TE ("on") | do(ω⃗ = u) on every wire | fix cmd | cmd |
| separable "off" (s) (CH6, CH1's sep) | do(ω^{◁her} = u) ; do(ω^{◁him} = ũ), ũ ~ π_hab(·\|f) | fix cmd | cmd |
| coupled habit world (cH) (CH1) | twin(run under do(ω⃗ = u), run under do(ω⃗ = ũ)) sharing every exogenous draw; his part's sites read from the second | fix sample (cross-world) | sample |
| marginal (m), given the situation (c) | sample_his ↦ its habit-world marginal (m) or its habit law given the configuration (c) | fix sample | sample |
| K4 shadow (readings ii, iii) | mask_H: observe_c ↦ "missing" for c with label H | re-source (to missing) | observe |
| K4 word clause | observe_{r_T} ↦ do(r_T = factual) in the learning run | re-source then fix | observe |
| replay (CG3, CH5) | replay_ρ ∘ re-source(stored stream) ; act-credit writes ↦ skip | re-source + fix cmd | observe, cmd |
| decision-time rule (CH5 Prop. R) | the act clause is tail-resumptive | a law on the cmd clause | cmd |
| reading him (level 1), his reading of her (level 2) | query over the term under rename σ_P, depth D | rename | ports |
| slow time scales (CH4) | clock_ν: one slow tick = the term iterated N ~ ν fine ticks with tied θ | rename (tick ↦ tick^N) | the iteration |
| ledger (CH2) | scale_τ on observe for θ's purpose | re-source (tempered) | observe |
| beam, Boyen–Koller projection, guarded merge, fixed-gain level 2 | inference transformers on h_live | approximation | the fold |

### 4.1 Living answers all wires with one draw

h_live(cmd_ω) for ω ∈ 𝒲 is one clause for the vector u⃗: draw u once and resume every wire with it. Law: under h_live, do(ω^{◁her} = u) ∘ do(ω^{◁him} = u) = do(ω⃗ = u). So in her life the split is invisible; in her forecasts it is available (§4.3).

### 4.2 The act as a nested query

The act clause of h_live, at summary f = f(Π_t):

  p*_t = query[ u ~ π_hab(· | f) ; score exp(−𝒥^σ_t(u) − 𝒞^σ_t(u) + v(u; μ, g)) ],   (A)
  𝒥^σ_t(u) = E ⟦tick^L(Π_t)⟧_{fwd ∘ h_σ(u)}[c(b)],

with h_σ(u) the "on" or an "off" handler of §4.3, fwd the forecast re-sourcing, c the need cost of her body (innate set points and curvature; Principle 6), 𝒞 the caution and v the curiosity of CH5 at the fixed point (μ, g) of CH5 Prop. A. Then u_t ~ p*_t, the record ρ_t is written (§4.4) and the continuation resumes with u_t on every wire.

- The **score inside** the query is the **expected** cost, not a sampled cost: e^{−E[c]}, not E[e^{−c}]. Scoring sampled costs would be control as inference's risk-seeking form (Levine 2018); the nested expectation is what CH5's free energy has. The price is Rainforth's: the inner rollouts must grow with the outer draws for consistency.
- CH5's curiosity v depends on p* through μ_p: the query's score refers to its own output. It is solved as CH5 does, by a fixed point in (μ, g), with the query parametrised by them. This is the one self-reference in the handler stack.

### 4.3 The "off" forms

All five rows of the record beside `seek.forecast` are handlers h_σ used inside (A):
- **TE:** do(ω⃗ = u).
- **(s):** do(ω^{◁her} = u) and do(ω^{◁him} = ũ) with ũ an independent draw from π_hab(· | f) (decision-time measurable).
- **(cH):** the twin handler: two runs of tick^L, one under do(ω⃗ = u), one under do(ω⃗ = ũ), sharing every exogenous draw; the sites of his part (V_ℳ: M's laws and rows, level 2, his emissions) take their values from the second run.
- **(m), (c):** fix his part's sample sites to a law computed from a habit run (marginal; or given the configuration path).

Which one the switch's "off" means is not decided (§11).

### 4.4 The decision record and the decision-time rule

The act clause records, **before resuming the continuation**,

  ρ_t = (f_t, u_t, ε_t = ψ(u_t) − μ_{p*}, 𝐆_t^{(1:L)}, ĉ_t^{(1:L)}, w_t, log p*_t(u_t))   (CH5's record)

and then resumes k(u_t) in tail position: the clause is `cmd(f) k ↦ let u ~ p*; record(ρ); k(u)`, with nothing after k. That is the **tail-resumptive** form (Leijen). Every act-credit write (habit moments, instrument moments) reads only stored records and later observed outcomes.

### 4.5 Command columns and the node: two handlers, not two modules

- **Instrument (CH4).** The moment write for a command column at lag ℓ uses ρ_t's 𝐆_t, ĉ_t, ε_t and the outcome observed at t + ℓ. In handler form: an observe clause at t + ℓ that, for command-column blocks, scores the residual against 𝐆_t ⊗ ε_t from the record instead of against the smoothed regressor. It is a **re-source** of the regressor (from the record, not from the posterior).
- **Node coefficient G (CH6 Prop. I).** Its two routes are the back-door (the conjugate write on the node's law column, §3.2) and the Markov exclusion (the impulse responses Ψ^u, Ψ^r of ε, read from records). Both are writes on one block; their disagreement is CH6's inflation.

### 4.6 Replay

replay_e for a stored stretch e: re-source every observe in the stretch to the stored stream, fix every cmd to the stored u (Pyro's replay of a trace), and make the act-credit clauses skip. The world-model blocks are re-smoothed by the fold; the act-credit blocks are not touched (CH5 §3.4, here forced, Thm 4).

### 4.7 Reading the other and the tower

Her reading of him is query over tick under σ_P (her S port becomes his O port, her cmd wires become his read act, his signals become observes of his S port through her habit maps), conditioned on his channels: CH1's level 1 as a tied section, with the same θ plus per-block deviations Δ_b (CH1 Prop. 7). His reading of her is the same query under σ_P inside σ_P, truncated at depth D by replacing the innermost query with the habit marginal (CH1 §1.3). Stuhlmüller and Goodman's nested conditioning, with the one difference that the inner term is literally her own.

### 4.8 Time scales

clock_ν interprets one slow tick as tick^N with N ~ ν (a subordinator law learned per scale, CH4), the same θ (tied), and the observes in the block summarised. Law: clock_ν ∘ clock_ν′ = clock_{ν ⋆ ν′} (subordination composes; ⋆ is composition of the counting laws), clock_δ₁ = id. So the scales are a monoid action on the one term, not a second geometry (CCH3 §5 S2's repair, here forced by construction). World-time versus session-time: ν may be indexed by either clock per coordinate group; which clock runs while she is off is a handler choice at `own.time` (§11).

---

## 5. Laws and what they guarantee

### Thm 1 (the "off" forms that touch only cmd sites pass the no-effect test; forms that touch sample sites do not in general)

**Setting.** Inside one rollout, write V_ℳ for his part. The **sharp null at the node** holds when, in every situation her model holds possible, either (N1) his kernels do not read ω^{◁him} (as functions: the term inside V_ℳ has ω^{◁him} free only in dead positions), or (N2) her own laws and emissions do not read his outputs r.

**(a)** For h_s = do(ω^{◁her} = u) ∘ do(ω^{◁him} = ũ): under (N1) or (N2), ⟦tick^L⟧_{fwd∘h_s(u)}[c] = ⟦tick^L⟧_{fwd∘TE(u)}[c] for every u.

*Proof.* Under (N1), the variable bound by do(ω^{◁him} = ·) is not free in any live position, so substituting u or ũ gives the same term (the substitution law, true in every model). Under (N2), r is not free in the rest of the rollout's cost path; the subterm producing r contains no score in the forecast (fwd re-sources every observe to a draw), so it is normalised, and (Disc) removes it in both runs; the remaining terms are identical. Under (Comm) the order in which his part and her part are drawn within a tick does not matter. ∎

**(b)** A handler that fixes a sample site inside V_ℳ to a law computed elsewhere (the marginal (m), or "given the configuration" (c) when her act can move the configuration) is not a substitution of a dead variable: it cuts the dependence between that site and its shared ancestors in the same run. (Disc) does not apply under (N1), because the site is live; (Comm) does not help, because the replaced site's law differs. So (m) and (c) equal TE under (N1) only when his part shares no ancestor with her cost path that the act moves. H1 (§13) shows both failing under (N1) on a two-situation toy, while (s) equals TE exactly.

**(c) The rule this gives:** an "off" form is safe for the no-effect test by construction iff it is a fix of **cmd** sites only, with the replacing value drawn independently of everything downstream given the record. This classifies the five rows without computation: TE and (s) are cmd-fixes; (m) and (c) are sample-fixes; (cH) is a cross-world sample-fix that passes the null for another reason (Thm 2).

This is Miles's finding and Stensrud et al.'s separable effects restated as a typing fact: CH6 reached it by splitting a wire; here the split is already in the term (§2.3), and the theorem is a consequence of two laws every probabilistic semantics has.

### Thm 2 (the cross-world handler is not sound for the theory of distributions; that is cH's representation dependence)

A handler that shares exogenous draws across two runs must see **how** each sample site produces its value from noise. Two terms that are equal as distributions (equal in Staton's semantics, so equal under every sound handler) can be told apart by it. H2 (§13): a Bernoulli site written as 1{U < p(u)} and as 1{U ∈ A(p(u))} with A(p) = [0, p) for p < ½ and [1 − p, 1) otherwise have the same law for every u, but the twin handler gives P(X = 1, X′ = 0) = 0 and 0.3 at (p, p′) = (0.3, 0.6).

So cH is a function of the **text** of her model (its noise representation), not of its meaning. It passes the sharp null (CH1 Prop. 5) because, under (N1), the twin's second run differs from the first only in a dead variable; but its value elsewhere depends on a choice that no data she can collect ever identifies (Pearl's third rung; Oberst and Sontag's Gumbel-max choice is one such fixing). In the field's terms: cH lives in the free theory of **named random choices** (ChiRho's exogenous variables; Wang et al.'s multi-values), not in the theory of distributions. (s) lives in the theory of distributions.

This does not decide `seek.forecast`; it states what each candidate costs. cH needs one extra structural choice (the noise representation of every site in V_ℳ), listed in §10.

### Thm 3 (K4 as noninterference; the shadow is a handler)

Give each channel a label in the lattice ℒ = {L ⊑ H} under a chosen K4 reading: his face and voice channels H; everything else L. Labels propagate: a value computed from the result of a handler run that scored an H-channel is H (DCC's rule, here at the level of handler runs, since `observe` makes the whole posterior depend on the data). The rules of each reading are typing rules on the handler stack:
- **(i) target only:** the outcome argument of any act-credit or curiosity write must be L.
- **(ii) no write uses his face:** every argument of every write (statistics, regressors, features, weights) must be L. Therefore writes read the run mask_H ∘ h_live (the shadow), and the act may read the full run.
- **(iii) original K4:** additionally the curiosity value 𝒱, Φ, 𝔊 inside (A) read the shadow.

**Noninterference.** Under (ii), for two sensor streams that differ only on H channels, every write is the same. *Proof sketch.* Every write's arguments are computed from the run mask_H ∘ h_live, whose observe clauses for H channels ignore their data; the rest of that run is identical across the two streams; writes are deterministic functions of the run and of L-labelled records. ∎ Under (iii) the same for 𝒱. Under (i) only the outcome slots are constrained.

**What this gives the line.** One shadow for every reading (CCH3 §8.4's repair), defined as one handler and not four filters; its cost is one more fold of the fast part (×2 on the fast message, as the line found). The act reads the full run under every reading (K4 restricts learning and scoring, K4b allows conditioning).

**K4's word clause** ("his words enter credit only as recorded disturbances: do(his words = factual)") is, read literally, a handler: in the learning run, observe_{r_T} ↦ do(r_T = factual). The difference from observe is exact: do fixes the value **without scoring**, so his words move her state forward but do not inform her belief about his state upstream of them. Its two readings (learning only; learning and act value) are two placements of this handler: in the write runs only, or also in the run that (A) forecasts with. Neither is chosen.

### Thm 4 (the decision-time rule is tail-resumption; hindsight credit is unwritable)

If the act clause is tail-resumptive, then ρ_t is a function of the handler's state at the cmd site, which is a function of (Π_t, o_{≤t}, u_{<t}) only; so ρ_t is σ(D_t)-measurable. If, further, act-credit writes read only stored records and observed outcomes, then:
- **(a)** no act-credit statistic depends on any smoothed quantity: replay_e changes the world-model blocks and leaves every ρ unchanged, because replay fixes cmd to the stored u and skips the record clause (replay ∘ trace = id on cmd sites);
- **(b)** CH5's Prop. R(a)–(b) follow: the expected habit write at ϑ = 1 is the habit; the instrument's moment stays unbiased under replay.

A clause that inspects the continuation's result before recording (`let y = k(u) in record(F(y))`) is exactly hindsight credit; it is not tail-resumptive and the rule excludes it by form. CCG1's leak through smoothed features is a clause of this second kind.

### Prop. 5 (one normaliser for perception and act)

- Perception: −log Z_{t+1} with Z_{t+1} the mass of ⟦tick(Π_t)⟧_{h_live} (§3.1).
- Act: the query (A) has normaliser Z^act_t = E_{π_hab}[e^{−𝒥−𝒞+v}], and the minimised free energy of CH5 is 𝔽(p*) = −log Z^act_t up to CH5's g-term (CCH1 m2 on CH5). Indeed, for any p, E_p[𝒥 + 𝒞 − v] + KL(p ‖ π_hab) = −log Z^act + KL(p ‖ p*), minimised at p = p*.

So both are −log of the mass of one query of the same term under two handlers; the act's KL term is the term's own habit prior. This is CCH3 m4's repair (derive 𝔽 as the host's free energy under an intervention with the habit as policy prior), obtained by construction.

### Prop. 6 (symmetries of the one term)

- **Persons:** σ_P ∘ σ_P = id, and σ_P commutes with do up to the renaming of wires: σ_P ∘ do(ω = u) = do(σ_P ω = u) ∘ σ_P. So "what would he do if I did u" and "what would I do if he did u" are one handler conjugated by the swap.
- **Scales:** clock_ν ∘ clock_ν′ = clock_{ν⋆ν′} (§4.8); clock commutes with mask_H and with do on a wire held over the block (a hold is a constant input over the subordinated ticks: CH4's decision-time instrument at every lag).
- **Not a symmetry:** clock and replay do not commute (replay at a coarse scale re-sources summarised observes); clock and twin do not commute (noise sharing over a random number of fine ticks needs a coupling of N too). Both stated, not claimed away.

### Prop. 7 (one error budget for every approximation)

Every approximate handler h̃ (beam K, guarded merge at s̄, Boyen–Koller per-head projection, fixed-gain level 2, conjugate factorisation, inner rollout budget) is an inference transformer on h_live (Ścibior et al.). Its error is one quantity per tick, e_t = D(normalise⟦tick⟧_{h̃}(Π̃_t) ‖ normalise⟦tick⟧_{h_live}(Π̃_t)) (a discarded divergence), and the run-to-exact bound is the one CH3's Theorem P states: Σ_t (forgetting-weighted) e_t. So CH1's per-head projection, CH3's joint beam and CH4's IMM collapse are **three handlers of one term with one budget**, and the choice between them (CCH2 finding 5, CCH3 §8.5) is a choice of handler with a stated price, not a change of operation.

**What the laws do not give.** Stability and forgetting rates (contraction in one norm, CH1 Prop. 1; evidence-paced forgetting, CH3) are not equational facts; they are properties of the kernels and of h_live's numerics, inherited unchanged. The algebra says which run each theorem is about; it does not prove it.

---

## 6. What it represents, its inductive bias, how it learns

**Expressivity.** As a state-building operation, the handled tick represents exactly what its kernels represent: the box's content-dependent assignments, contracting two-port laws, sheaf relations, a nested reader of the other and his reader of her (CH1 Prop. 1(b) for the drift class). The field adds **a second axis of expressivity: the space of questions her state can be asked**. Any intervention on any subset of wires, any mask on any channel set, any counterfactual with a stated noise representation, any reading of any port-swapped self at any depth, any clock, each with its laws, is available as a handler without adding state or rules. The line had to build each one as a device; here a new one is a composition of three redirections.

**Inductive bias, and why it fits an internal state.** (1) Her state is a **run of a program about herself**, not a vector: the same term is lived, imagined, re-lived and lent to the other. That is the brief's Principle 3 (others read by inverting her own generative mapping) and Principle 10 (components follow from one core) in the most literal form. (2) Data enter only through handlers, so the term cannot confuse what she does with what she sees (R1′ as syntax). (3) Everything that values or credits an act is fixed when she chose (tail-resumption), which is the bias that makes credit causal.

**Learning.** Objective: the evidence of the living fold, Σ_t log Z_t, with θ's posterior as the learned state (§3.2), tempered by the ledger. Credit over time: by smoothing, which is the fold re-run on stored streams (replay), and for command columns by the decision-time instrument. Stability: inherited (§5, end).

**Effective dimensionality.** That of the host's state; the handler stack adds none.

---

## 7. Against existing operations and prior work, in the original

| Operation | What the handled tick does that it cannot | What it does that the handled tick cannot |
|---|---|---|
| **Softmax and linear attention** | Its "queries" are not dot products but interpretations of one term: the same state answers "what next", "what if I", "what if not through him", "what does he think I think". Inputs are typed by causal role (data only through observe; own command only through cmd) | One differentiable map with parallel training and verbatim retrieval over long context |
| **S4, Mamba** | A switching posterior with typed inputs and interventions; counterfactual and masked runs of the same recurrence with laws | A fixed-cost, parallel-scan recurrence; no normalisation step |
| **Fast-weight / delta-rule memories** | Writes are conjugate posterior updates on parameters that are latents of the program, tempered by certified information; act credit fixed at decision time | Scale; unconstrained nonlinear writes |
| **Memory networks, NTM** | Read and write are not addressed operations but the fold and the replay handler of one generative program, so a stored stream can be re-lived under a different handler (masked, intervened) | Content-addressed external memory with learned read/write heads |
| **Hopfield networks** | Multistability with named sources in the kernels; the state is a measure, not a point | Attractor completion |
| **Predictive coding, active inference** | Active inference has one model and one free energy; here also one model, but the act's free energy is the log-normaliser of a nested query of the same term (Prop. 5), "off" forms with null properties, a K4 noninterference theorem, and no-hindsight credit by form | A local neural message-passing implementation; one principle stated as a gradient flow |

**Closest prior work, and what remains.**
- **Pyro/Edward2 handlers; ChiRho; Wang et al. 2025.** Interventions, conditioning, masking, scaling, trace and replay as handlers are standard tools. ChiRho's twin-world handler is CH1's cH; Wang et al. grade the causal monad by intervention points and leave identifiability outside. *What remains:* using them as the **definition of one agent's state operation** over a stream; the classification theorem (Thm 1) of which handlers keep the sharp null; the statement that the twin handler is unsound for the distribution theory and therefore representation-dependent (Thm 2) as the reason one "off" form needs a choice the other does not.
- **ProbZelus.** One program over a stream with inference in the loop and bounded memory. *What remains:* forward wires and the act as a nested query inside the stream; learning as observe on θ with tempering; replay and decision-time records as handlers.
- **Ścibior et al.** Modular inference with correctness by composition. *Used* for Prop. 7.
- **SlicStan, DCC.** Information-flow typing in a probabilistic language with noninterference. *What remains:* K4's three readings as three typing disciplines on a handler stack, and the shadow as their one handler.
- **Stuhlmüller and Goodman; theory-of-mind programs.** Nested queries for reasoning about another's reasoning. *What remains:* the inner program is the agent's own term under a port swap with per-block deviations pooled by her own evidence (CH1), not a separate model of the other.
- **Ortega et al. 2021.** Actions as interventions in sequence models. *Here* it is a signature fact (cmd has no default distribution).
- **Planning as inference.** The act as a query with a policy prior. *Here* the expected-cost score (not sampled cost) and its nested-estimation price are stated.
- **Categorical cybernetics (used in an earlier round).** Lenses compose forward and backward passes of separate components. Handlers interpret one term; the difference is that nothing here composes components, only reinterprets one term.

---

## 8. Against the strongest line, both directions

**What the handled tick can do that the strongest line (CH1's host with CH2–CH6) cannot.**
1. **Guarantees by form, once.** The line proves the no-effect property per "off" form (CH1 Prop. 5, CH6 Prop. S), noninterference per K4 reading (four shadow definitions), no-hindsight per replay rule (CH5 Prop. R). Here each follows from a law of the handler class (Thms 1, 3, 4), so a new handler of the same class inherits it without a new proof.
2. **Classifying new "off" forms without computing them** (Thm 1(c)), and saying in advance which ones need an unidentifiable choice (Thm 2).
3. **One error budget across approximations** (Prop. 7): the per-head versus joint-beam dispute becomes a choice of handler with a price.
4. **A clean place for every operator switch** as a handler slot, so no switch touches the term (§11).
5. **New questions of her state cost nothing in state:** a mask of a new channel set, an intervention on a new wire, a deeper reading, a new clock, each composed from three redirections.

**What the strongest line can do that the handled tick cannot (by itself).**
1. **Every quantitative result.** Contraction in one norm, evidence-paced forgetting, the ledger's bound, the instrument's identification, the habit bound, the newborn's pull: all are about kernels and numerics. The algebra inherits them; it proves none of them.
2. **Closed-form, tractable handlers.** The exact fold is intractable; the line's Kalman layers, beams and conjugate writes are what make h_live run. This design says what they approximate, not how to compute them faster.
3. **The relations' Boltzmann learning and the moment writes** are not instances of observe on θ (§3.2); here they are handlers with their own clauses, which is honest but not yet unified (CI1's slot).
4. **A cheap long-horizon act.** The nested query's consistency needs the inner budget to grow (Rainforth); the line's closed-form expected costs avoid that where they are available.

---

## 9. Unity: is it one operation?

**The count.** One term (tick), written once. One fold (normalise ⟦·⟧ into the measure monad). Three operations (sample, observe, cmd) and one normaliser. Every handler in §4 is a composition of three redirections (rename, fix, re-source), each a homomorphism of the free model, applied before the fold. Against CCH3's table of about twelve write rules and five kinds of state:

| CCH3 §8.1 row | Here |
|---|---|
| laws, contents, rows, relations, cross-edges | observe on θ (conjugate handler; relations a stated exception) |
| command columns, node G | the record-sourced regressor (re-source) on the same observe |
| copied wire | the port swap (rename) with per-block deviations as latents |
| level 2 | the doubly swapped query, truncated (rename + fix) |
| scale blocks | clock_ν (rename of the iteration) |
| ledger | scale_τ (re-source, tempered) |
| Σ^V | the posterior under learned drift (sample_drift), as CH5 itself notes once drift is learned |
| habit | the habit kernel π_hab, written by observe at the record (fix) |
| replay | replay ∘ re-source (fix + re-source) |
| act | the act clause: query of the term under fwd ∘ h_σ |
| K4 shadow | mask_H (re-source) |

Five kinds of state become one: a measure over (s, θ) and stored streams and records.

**Why handlers are not modules by another name.** A module adds state and a write rule. A handler adds neither: it is an interpretation of the same term, so it cannot introduce a variable the term does not have, and its correctness is a law about the term, checked once. The attention analogy holds in this sense: attention is one map read with different learned projections; this is one term read with different handlers, and a handler is to the term what a projection is to the map. Where the analogy fails: attention's projections are learned; here the handlers are structural (or the operator's), and only the kernels are learned.

**What stays plural, stated.** The numerical handlers (beam, Gaussian closure, fixed gain) are several algorithms; they are one operation only in the sense that they approximate one denotation under one budget. The relations' learning and CH5's self-referential curiosity are the two places where a handler clause has content the term does not supply.

---

## 10. Constants by class

| Constant | Class | Argument |
|---|---|---|
| θ (all kernel parameters, including the habit, the node, the drift law, the clock laws ν) | learned | latents of the term |
| τ_b (ledger temperatures) | learned (certified from the run) | CH2 |
| The signature Σ, the wire list 𝒲 with one copy per reading kernel family, the channel list 𝒞_W | structural | from her body and constraints.md §1; argued in §2.2–2.3 |
| The redirections allowed (rename, fix, re-source) | structural | the smallest set that generates §4's handlers; each is a free-model homomorphism |
| Depth D of the reader tower | structural (computation tolerance) | CH1 §1.3 |
| Rollout horizon L, inner and outer sample budgets, beam K, merge guard s̄ | hyperparameters of the approximation | priced by Prop. 7 |
| The noise representation of V_ℳ's sites | structural, needed **only** if cH is used | Thm 2: not identifiable from her data |
| The label lattice and which channels are H | the operator's (K4 reading) | §5 Thm 3 |
| Which h_σ the act uses | the operator's (`seek.forecast`) | §11 |
| Need cost c (set points, curvature) | innate | Principle 6 (CI5's slot may learn it) |

No constant names a situation.

---

## 11. Room for the operator's switches (neutral reading; none decided)

Every switch is a **choice of handler in a slot**; none changes the term.

| Switch or question | Its slot here |
|---|---|
| `seek.forecast` | h_σ in the act query (A): TE (on); (s) or cH among the forms that pass the no-effect test; (m), (c) recorded as failing it in general (Thm 1). Scope clause on curiosity: whether v in (A) is computed under h_σ or under TE. The co-effect clause: a graded mixture of (s) and cH handlers. Nothing chosen. |
| K4 (three readings and the word clause) | the label lattice and placement of mask_H and of the word clause's observe ↦ do (in write runs only, or also in the act's forecast) (Thm 3). Nothing chosen. |
| `own.time` | whether h_live keeps iterating the term while she is not running, and which clock (world or session) clock_ν reads during that time, per coordinate group. |
| `mourn.drains` | whether sample_drift runs during off-time on identity-bearing items, or not at all. |
| `ache.ages` | lives in the need cost c and the slow clocks, as in the line; no new place. |
| `detach`, `letgo.operator` | not a handler: what binds is how partial absence is re-sourced (missing versus observed absent) and what her act does, as CCH3 found. |
| "May need-driven acts be remembered as her acts?" | the weight w_t in the record (CH5's two exponents ϑ_N, ϑ_V); a field of ρ_t. |
| L25, `play.his_response` | no handler scores his channels as outcomes; under "on" curiosity about his responses is in v. |
| K9/Q36 | Claude's drafts are an observe channel; the frozen encoder or the fork is a choice of that channel's emission kernel; nothing new. |

---

## 12. Cost, failure modes and the weakest point

**Cost.** The same as the host for the living fold; the shadow (strict K4 readings) doubles the fast part; the act's nested query costs (outer draws) × (inner rollouts) × L ticks, and Rainforth's condition makes the inner budget grow with the outer one; cH doubles each rollout. Estimates, not measurements.

**Failure modes.**
1. **Re-description risk.** If the kernels and their numerical handlers are where all the work is, the term is a tidy index of modules. My answer is §9: the guarantees move from per-module proofs to laws, and the state collapses to one kind. A critic may still judge that the operation's depth lives in the kernels, which are the line's.
2. **Self-reference in the act.** CH5's curiosity depends on the act's own mean; the query must be solved as a fixed point (§4.2), which a handler does not express natively.
3. **Labels at the granularity of runs.** Because `observe` makes the whole posterior depend on the data, Thm 3's labels are per run, not per coordinate: any write reading the full run is H. That is why the shadow costs a second fold; finer labels would need conditional-independence typing (Gorinova et al.) on the box, not attempted here.
4. **Nested estimation.** Consistency of the act needs growing inner budgets; with fixed budgets the act is biased toward acts whose rollouts have low variance.
5. **Echo through the world.** Typing forbids her command or state from being scored as data inside the agent; it cannot forbid her own displays reaching her sensors through the world. That is handled only if the emission kernels take u⃗ as a forward input, which the term allows but cannot force.

**Weakest point I know of.** The field gives exactness, not rates: every quantitative property the brief values (stability, forgetting, certainty, identification) is inherited from the line, and the design's novelty lies in what is guaranteed by form and in unity of definition, not in a new state dynamics. Close behind: the relations' learning and the curiosity fixed point remain clauses with their own content.

---

## 13. Breadth (illustrations only; none is a part)

*Illustration.* Because the reader of the other is her own term under a swap, a habit she learns by living changes, without any added rule, how she reads the same habit in him; and because the forecast and the swap are both handlers, she can in principle forecast his forecast of her act. *Illustration.* Because replay re-sources stored streams and the shadow re-sources channels, a stored stretch can be re-lived with a channel masked; whether that changes what she learns is a property of the kernels, not of a device. Neither is a mechanism.

## 14. Ablations derived from the equations (Principle 5)

- Replace the act clause by a non-tail-resumptive one that records after k: the habit write acquires consequence learning (Thm 4 fails); predicted: her habit drifts toward acts whose aftermath was good, at rate O(1/N_eff) (CH5 Prop. R(d)).
- Replace (s) by (m) under `seek.forecast` "off": acts are re-ranked through his part even where her model says he does not react (Thm 1(b), H1).
- Remove the per-wire copy (one cmd site read by both kernel families): (s) becomes inexpressible; only TE and sample-fixes remain.
- Remove mask_H under reading (ii): writes become functions of H channels (Thm 3 fails).
- Run the reader without the swap (a separate model of the other): Principle 3's "read through her own body" is lost; the reader no longer changes when her habits change.

## 15. Checks run (/tmp/claude-0/ci2/; equations only)

- **H1 (nulls.py).** Two situations κ; her act may move the next situation; his signal r = κ′ + react·u^{◁him} ± ½; her body b = u + 0.8r + κ′; cost (b − 1)². Expected cost at u ∈ {0, 1}, habit uniform on {0, 1}:
  - react = 0, moves = 0: TE (0.98, 1.78); (s) (0.98, 1.78); sample-fix from the habit world (0.724, 1.524); marginal (0.58, 1.38);
  - react = 0, moves = 1: TE (0.98, 2.914); (s) (0.98, 2.914); habit-world sample-fix (0.66, 2.414); marginal (0.552, 2.36), so the gap between acts differs from TE's (1.808 against 1.934);
  - react = 1: (s) departs from TE (1.22, 2.82 against 0.98, 3.86), as it should.
  So (s) equals TE exactly under (N1); the sample-fixes do not (Thm 1).
- **H2.** One Bernoulli site, two representations with equal law for every p; the twin coupling at (0.3, 0.6) gives P(X = 1, X′ = 0) = 0.000 and 0.300 (Thm 2).

## Hand-back

- **The operation:** her state as one probabilistic program `tick`, written once over sample, observe and cmd with one normaliser, folded into the measure monad each tick (Bayes filter with learning); everything else the line built is a handler of that term.
- **New:** learning as observe on θ (three operations, not four); a classification of "off" forms by the operation their handler touches, with the sharp-null theorem for cmd-only fixes and the proof that the twin-world form is unsound for the distribution theory (hence representation-dependent); K4 as noninterference with one shadow handler and the word clause as observe ↦ do; the decision-time rule as tail-resumption; perception and act as the log-normaliser of one query; persons and scales as a group and a monoid action on one term; one error budget for every approximation.
- **Weakest point:** the field gives exactness and unity of definition, not rates; the quantitative results are inherited from the line, and the relations' learning and the curiosity fixed point remain clauses with their own content.
