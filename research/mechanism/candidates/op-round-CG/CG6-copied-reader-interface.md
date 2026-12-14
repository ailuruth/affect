# CG6: The copied reader. One box type used three times with its ports swapped (her, her read of him, her read of his read of her), his responses as a node upstream of her body, her command entering every reader of her only as a forward port, and Claude's reading of him as a fork of the approved pass

Designer CG6, round CG (deepening), 2026-12-14. Slot (00-brief.md, CG6 row): *the other and the interface. His responses as one node of the operation, upstream of her body; her reading of him and of his reading of her (depth two) by one copied box; the neutral place of `seek.forecast`; a reading of his words by Claude that carries no labels of her state and needs no new fixed prompt (or says exactly what would); her own words indexed in her command; in CF3's typed form with its stability lemma corrected (CCF1) and without becoming a grammar for adding modules (CCF3).*

**Binding sources read.** Round CG's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §1–3; report.md (summary, open-questions list with the round-CF notes on `seek.forecast`, K4 and K9/Q36, Report 82); research/questions.md Q36 (the approved fixed text, answer A, D104); CF3 and CF6 in full; CF4 §0–§5 (his section's place, its act and "off" form); CF1's instrument (Prop. 6) and its "off" form (Prop. 8), by search; critic-CCF1.md (§1, §2, §5, §8, §9, §10), critic-CCF2.md (§4, §7, §9, §11), critic-CCF3.md (§1, §4, §5.4–§5.5, §7, §8, §11–§13).

**Primary and prior sources.**
- *Confirmed by search this round (record or abstract):* Devaine, Hollard and Daunizeau, *The social Bayesian brain: does mentalizing make a difference when we learn?*, PLoS Comput. Biol. 10(12):e1003992, 2014 (k-ToM: the brain assumes others are Bayesian learners who learn about us; PMC4256068). Dashkovskiy, Rüffer and Wirth, *An ISS small-gain theorem for general networks*, Math. Control Signals Syst. 19:93–122, 2007 (arXiv math/0506434; for linear gains the condition is a spectral radius below 1). Gao, Ma, Lin and Callan, *Precise zero-shot dense retrieval without relevance labels* (HyDE), ACL 2023, arXiv 2212.10496 (an LLM writes a hypothetical document, a frozen encoder embeds it, the embedding is used instead of the query).
- *Cited by the round-CF critics and checked by them:* VanderWeele, Vansteelandt and Robins, Epidemiology 25:300–306, 2014 (randomised interventional analogues); Smithe, DPhil thesis, arXiv 2212.12538; Capucci et al., arXiv 2105.06332; Carmona and Nicholls, *Semi-modular inference*, AISTATS 2020; Plummer 2015; Jacob et al. 2017; Raileanu, Denton, Szlam and Fergus, ICML 2018; Mertens and Zamir 1985; Brandenburger and Dekel 1993; Perdomo et al. 2020.
- *From prior reading, cited by standard reference, not re-checked:* Wolpert, Doya and Kawato, *A unifying computational framework for motor control and social interaction*, Phil. Trans. R. Soc. B 358 (2003) (MOSAIC: the same forward–inverse modules used to act and to read another's action); Kilner, Friston and Frith 2007 (predictive coding account of the mirror system); Yoshida, Dolan and Friston, *Game theory of mind*, PLoS Comput. Biol. 2008 (recursive sophistication with one shared model); Baker, Saxe and Tenenbaum 2009 (inverse planning); Rabinowitz et al. 2018 (ToMnet); Gmytrasiewicz and Doshi 2005 (I-POMDPs); Pearl 2001; Didelez, Dawid and Geneletti 2006; Avin, Shpitser and Pearl 2005 (path-specific effects); Birkhoff 1957; Atar and Zeitouni 1997; Kulhavý 1987 (exponential forgetting as a power of the posterior); Di Lavore, de Felice and Román 2022 (monoidal streams); Capucci 2023 (feedback in open games); Hedges and Rodríguez Sakamoto 2024.

**No validation was run.** No simulation, scripted partner, gate or benchmark. Three equation checks (D1–D3, §15) in /tmp/claude-0/cg6/checks.py, each on one inequality or one formula.

**Independence.** I read no other round-CG design.

---

## 0. The operation in one paragraph

There is **one box type** B_θ: the joined line's filter (CF6's heads of causes with laws, rows, clock, act), with four typed ports: **S** (the box's own expressive output), **O** (the other's expressed signals), **Bd** (the body) and **C** (shared context). Her state is the box run **three times on one copied parameter wire**, with ports swapped at each level:
- **level 0 (her):** S is her command (a forward port, never evidence), O is **his responses**, Bd is her body (evidence);
- **level 1 (her read of him, M):** S is his face, voice and words (evidence, read through her own habit maps), O is her command (a forward port: he reacts to her), Bd is latent (his body, as hers would be);
- **level 2 (her read of his read of her, N):** the level-0 box's own **inversion**, run **forward** as his update: a Gaussian over the log-odds of his belief about her causes, translated each tick by the log-likelihood of her emitted command under her own habit, scaled by a learned sharpness that starts at 0.

His responses r_t (his expressed signals) are a **node**: they enter her own laws, her body rows included, as zero-mean regressors learned by living. That node is the one place where `seek.forecast` lives: "on" propagates do(u) through it; "off" feeds every child of r a draw from r's law under her habit (the randomised interventional analogue). Her words are **coordinates of her command**: which verbatim spans compose Claude's context, and which of Claude's drafts she selects, both lifted by one frozen text encoder. **Claude's reading of him** is the embedding of drafts written by a **fork of the approved pass** whose context is his turns only: world-caused, state-free, label-free by construction, echo-free without any regressor, and typed onto M only. One tick is CF3's four passes (predict, update, learn, act) over this fixed diagram. The diagram has exactly one box type and exactly these copies; no rule in the operation adds a box.

**The one-line form.**

  Π_{t+1} = 𝒰^{β}_{o_{t+1}} ∘ 𝒫_{Δ_t}(Π_t; u_t, r_t),  Π = (Π⁰, Π¹, Π²) = (B_θ, B_θ^{swap}, (B_θ^{†})_{fwd}),  u_t ~ p*(u) ∝ π^{(ϑ)}_{hab}(u | Π_t)·e^{−𝒥^{σ}_t(u)},  σ ∈ {TE, rIDE}.   (O)

---

## 0.1 Objection ledger

### Against CF3 (all serious and minor)

| Critic, objection | Answer here | Where |
|---|---|---|
| **CCF1 S1:** L4(iv), the drawn act is Lipschitz in the belief, is false for a draw from a multimodal tilted habit | The act enters only through **total-variation** Lipschitzness of p* and a maximal coupling; the stability statement is a contraction **in expectation** for the act actually drawn | Prop. T3, §4.5 |
| **CCF1 S2:** L4 is claimed "for every host", including beams and joint sweeps that are not positive maps | Restated for hosts whose backward maps are positive kernels; the beam is a pruning **input** with its remainder carried at the base law (floor), so the exact part contracts and the pruned part enters as a bounded per-tick input. The tightening of that input is CG1's | Prop. T3(d) |
| **CCF1 m1 / CCF2 m3:** L2 is the KL chain rule | Said so; used only as the local split of the learning objective | §8 |
| **CCF1 m2:** a tempered likelihood is a Gibbs posterior unless its normaliser is state-free | Said so at the β mask (§1.4) | §1.4 |
| **CCF1 m3:** L6's map has no fixed domain | Mean-field tower: each level is one belief in a fixed space (her message, his message, his-belief log-odds), and the stacked state has fixed dimension | §1.3, Prop. T3 |
| **CCF1 m4:** CF3's φ = 0 is a path-specific edge cut, not the randomised analogue | The place is now the **randomised interventional** form on a node: r drawn whole from its habit law, fed to every child of r, latents not conditioned on it. The path-specific form is stated beside it as the alternative it is | Prop. N2 |
| **CCF1 m5:** L7's replay | Dropped; replay is CG3's | — |
| **CCF2 S1:** closure by delayed trace is not missing from the field | Cited (Smithe's thesis; monoidal streams; Capucci 2023; iterated optics); no novelty claimed for closure | §9 |
| **CCF2 S2:** the β half of the masks is cut models and semi-modular inference | Cited (Plummer; Jacob et al.; Carmona–Nicholls); the claim is narrowed to the **causal port rule** (forward port vs evidence) with its stability consequence | §1.4, §9 |
| **CCF2 m1, m2:** Raileanu et al., Mertens–Zamir, Brandenburger–Dekel; performative prediction | Cited, plus the closer ones this slot needs: MOSAIC, Yoshida–Dolan–Friston, Devaine et al.'s k-ToM | §9 |
| **CCF3 S1:** the per-consumer showcase (her command as **evidence** in her model of his read of her) re-opens the echo | **Withdrawn and replaced.** In her diagram, every wire computed from her state is a **forward port** in every box, at every depth. His update on her face is a **law** of the level-2 box, not a likelihood in her filter. R1 is restated causally. Prop. T1 shows no gain term grows with her habit's sharpness alone | §1.4, Props. T1–T3 |
| **CCF3 S2:** without a fixed diagram the operation is a grammar for adding modules | **One fixed diagram**: one box type, three copies on one parameter wire, depth fixed by a computation tolerance. Nothing in the operation adds a box; structure changes only inside B_θ by the host's evidence rules | §1.1, §7 |
| **CCF3 m1:** the `seek.forecast` bit needs a mediator the host lacks | His responses are the node r; it is the O port of level 0 | §1.2, Prop. N2 |
| **CCF3 m2:** coupling strength offered as a designer-chosen feature | Not offered to the read-out. The gain matrix's spectral radius is an **analysis** quantity (it answers the brief's question about coupling strength) and is fed nowhere | §4.5 |
| **CCF3 m3, m4:** replay thin; curiosity absent | CG3's and CG2's slots; both enter this diagram as passes of B_θ and change no port | §7 |
| **CCF3 m5 / §8.2:** the appraisal carries labels and needs a fixed prompt | The reading fork (§6): no evaluation is asked of anyone, no new text; only a composition rule, stated exactly in case the operator counts it as text | Props. C1–C2 |

### Against CF6, where they touch this slot

| Critic, objection | Answer here | Where |
|---|---|---|
| **CCF1 S1, CCF2 S2, CCF3 S2:** (J-NDE) conditions on a co-effect; it is not Pearl's NDE; it removes co-emission routes | Replaced by the randomised interventional analogue on the node r. Co-emission (a cause behind his signals and her body) is kept. D2 shows CF6's conditioning form reversing the ranking of two commands when his responses have no effect on her body, while the new form equals the total effect exactly there | Prop. N2, D2 |
| **CCF3 m3:** the swapped role of the self-read is underspecified | Explicit port swap: in M, her command stands on the O port (what he reacts to) as a forward port | §1.2 |
| **CCF3 m4:** R_A absorbs only what is linear in her words | No R_A: the reading fork never sees her turns, so there is nothing to absorb (Prop. C1). In the fallback form her words are command coordinates in the encoder's own space | Props. C1–C2 |
| **CCF1 m6:** the dyad's small gain needs a Lipschitz map to commands | TV form, in Prop. T3 | §4.5 |
| **CCF1 S2, CCF3 S1 (habit):** the satiation habit learns nothing by living, and it is what she reads him through | The self-read (M's S-port maps) uses H^{(ϑ)} with ϑ **left open** (CCF3's place). This slot names two sources of habit content that are not her own draws: Claude's drafts (her words' repertoire comes from outside her habit; only the choice is hers), and the γ-bit on the copied wire (his expressions written into the shared maps). Neither is decided | §8.3 |
| **CF6 §10.1 / Report 82 K4:** strict K4 leaves his face as a back-door | Every command coefficient (including the word and composition coordinates) is estimated with CF1's residual instrument (CG4 owns it; adopted) | §8.2 |

---

## 1. Objects

### 1.1 The box type and the fixed diagram

**The box type B_θ** is the host, CF6's operation (O), as CG1 closes it: heads of causes with contributions and MNIW laws, chains with Gamma × Dirichlet × Beta rows and centred lived command modulation, CE2's clock, the act. This design changes nothing inside it. What it adds is the **port typing** of B_θ:

| Port | Carries | Coordinates |
|---|---|---|
| S (self) | the box's own expressive output | face, voice, timing in the innate actuator lift ψ = W₀(·); words in the encoder lift (§1.5) |
| O (other) | the other's expressed signals | the same lifts, read on the other's channels |
| Bd (body) | satiable body variables | the innate body's coordinates |
| C (context) | everything else that is shared | time, the clock, typed context features |

Every item of every head writes its contribution and its law over these four blocks. **Ports are typed blocks of coordinates, not situations.** The lift of his face into her actuator coordinates, ψ_O(r) = W₀P₀⁺ r_face, uses the given plant P₀ (her command to her efference features) inverted: his face is read in the coordinates of her own muscles (Principle 3, at the level of coordinates). Until S4 replaces P₀ by her learned inverse model, P₀⁺ is the pseudo-inverse of the given plant.

**The fixed diagram D₂.** One parameter wire θ is copied three times:

  D₂ = B_θ[S ← u (fwd), O ← r (fwd), Bd ← her body (ev), C ← context (ev)]
     ⊗ B_θ^{swap}[S ← his signals (ev), O ← u (fwd), Bd ← latent, C ← context (ev)]
     ⊗ (B_θ^{†})_{fwd}[input ← u, mask π],   (D)

with **query couplings** between levels: her heads' queries read M's assignment marginals, and M's heads' queries read N's belief, through the same learned map E (the host's layer coupling E_ℓ, CF6 §1), copied. "fwd" is a forward port (an input to the law), "ev" an evidence port (a likelihood).

**Why exactly this and nothing more (CCF3 S2).** The diagram is fixed by three facts, none a situation:
1. Principle 3: the agent reads another by its own generative mapping. So the reader is a copy of B_θ, not a new box type.
2. constraints.md §1: another person's channels are a typed set (H_F, H_T). One typed set gives one copy at level 1. (A second person's typed set would give a second copy; the operation does not depend on how many there are.)
3. Depth is a computation tolerance (§4.5): level 2 is where the stacked gain is first a product of two readers; level 3 is truncated at the habit marginal.

The categorical apparatus of CF3 (passes, masks, composition of local inversions) is kept as the **derivation** of the update of D₂. It is not an extension mechanism: no rule here adds, removes or rewires a box. Structural change happens only inside B_θ (the host's recruitment, CG3's split and merge), scored by evidence.

### 1.2 Level 1: M, her read of him

M is B_θ with ports swapped and its own state (beliefs over his heads' items, laws, rows; a small beam k_M):
- **S ← his signals, as evidence.** His face, voice and words are emitted through the S-port maps of the copied items, the maps that in her own box are her habit. This is CF6's self-read turned into a filter with its own state (it was a read). It is the reader Principle 3 asks for: which of her own causes, by her own expressive mapping, would show as he shows.
- **O ← her command, as a forward port.** Her face, voice and words enter M's laws where his responses enter hers: he reacts to what she shows. The coefficient is the **same copied parameter** as her reaction to him (§1.3), plus a per-copy deviation Δ_M with prior mean 0, learned from his signals (a γ-place, §14).
- **Bd ← latent.** His body is never observed. M's body coordinates are predicted by her body's laws, copied: "where his body would be, by mine". M's act, used only to predict his S-port output, is his habit tilted by his inferred need with weight κ_o ≥ 0, learned from 0 (CF3 L6; at κ_o > 0 a quantal response).
- **C ← shared context, as evidence**, jointly with level 0 (both explain the same context coordinates, so they are inverted jointly, CF3 L1's rule).

**Co-emission is kept.** Her own heads may still carry contributions θ^O_{hj} on his channels: a cause of hers can show on him too (a shared cause). So his signals are o^O = E_S(M's state) + Σ_h θ^O_{hJ_h} + noise, and their likelihood is inverted jointly over her heads and M's heads (explaining away between "a cause of hers that shows on him" and "his own state"). This is one sweep over the joint beam of all heads, as CF6 §3.2 already does across her heads.

### 1.3 Level 0's O port: his responses as a node

**The node.** Let r_t = his expressed signals at t (his face and voice in her actuator lift ψ_O, his words in the encoder lift). In every law of her own heads, the dynamic part's regressor gains one block:

  z′ = K_hj x + G_hj ψ_O(r_t) + ε,  G_hj ~ 𝒩(0, λ_O⁻¹) on every row,   (N)

and every row's command modulation gains a factor exp(ϑ_ijᵀ(ψ_O(r) − ψ̄^O_i)) with prior mean 0, centred at the row's mean (CF6's centring rule applied to r). Her **body rows** are among the rows of z. So r is a node upstream of her body: it causes changes in her body and in what comes next for her, by coefficients learned only from her lived transitions, starting at zero.

**This is the copied parameter.** G is also what M uses on its O port: her command's effect on his laws is her reaction to him with ports swapped, plus Δ_M. She starts by assuming he reacts to her as she reacts to him (simulation), and evidence from his signals moves Δ_M (if the γ-place allows it).

**Why a node and not only co-emission.** Before this design (CF6), his signals and her body were co-emissions of her causes, and nothing could stand for "what he does changes her". The node is the minimal structure in which:
- his responses can relieve or disturb her body as a lived regression (Principle 6: his signals satisfy her bond need "and are learned from by living", with no named need for them);
- "through him" has a meaning (Prop. N2).
Prop. N1 shows CF6 is the special case G = 0, Δ_M-free, with M trivial.

### 1.4 The port rule (the masks, restated causally)

Each endpoint carries CF3's three masks, β (evidence), γ (learning), φ (act propagation). The rule that sets β:

**(R1′) Causal port rule.** In her diagram, an endpoint has β = 0 (it is a forward port) iff the wire is computed from her state Π_t, **whichever box consumes it**. Her act reads the whole of Π_t (all three levels), so her command u, her word selection, her context composition, and anything computed from them are forward ports in **every** box of D₂. A wire not computed from Π_t (his signals, her body sensors, context, the reading fork's drafts) has β ∈ (0, 1].

This replaces CF3's per-consumer rule. The per-consumer case CF3 showcased (her command as evidence in her model of his read of her) does not exist under R1′: in her model, he updates on her face, so her face is an **input to the law of his belief**. That is how her own filter must type it (CCF3 S1's repair). Per-consumer typing keeps a use only for a wire that is world for one consumer and self for another inside the modelled world. An example is her rendered face seen back on a camera at S4: the camera's frame is world for her body-sensing box, and it is her output for the box that produced it.

A β ∈ (0, 1) is a tempered likelihood. It is exact Bayes for a tempered model only when the likelihood's normaliser does not depend on the state (Gaussian with state-dependent mean); otherwise it is a Gibbs posterior (CCF1 m2). It is semi-modular inference's η (Carmona and Nicholls 2020), and β = 0 is Plummer's cut. What is not in that literature is R1′'s derivation from the closed loop and its stability consequence (Prop. T1, T3).

### 1.5 Her command, including her words

Her command at t is u = (y, v, τ, s, k):
- y, v, τ: face, voice, timing, as in CF6, lifted by the innate synergy projection W₀;
- **s: the composition of Claude's context**, i.e. which verbatim spans of the transcript and recalled past moments are placed in the main pass's context (K9's only composition route);
- **k: the selection** of one of the K drafts the main pass writes.

**Lift of her words.** Let f be a frozen text encoder (offline, the same one that embeds his words in 𝒱_T; it is a perception map, not Claude). Let D_t = {d₁, …, d_K} be the main pass's drafts under composition s, and A_t = {a₁, …, a_{K_A}} the reading fork's drafts (§6), which do not depend on s. Then

  ψ_w(u) = [ f(d_k) − f̄(D_t) ;  f̄(D_t) − f̄(A_t) ],   f̄(X) = mean_{x∈X} f(x).   (W)

The first block is **her choice** within the set Claude offered. The second is **her composition's shift** of what Claude offers, measured against what Claude writes with her absent. The baseline f̄(A_t) is the world's part (evidence, §6). So Claude's output splits into three parts on one encoder's coordinates: what the world calls for (A_t), what her recall adds (s), and what she picks (k). The last two are command coordinates; everything they do downstream is a lived command effect, learned from zero by (N)'s rule and identified by the instrument (§8.2). This is "her own words indexed in her command".

**K9 is kept.** Selection carries at most log K nats per resampled block, composition carries verbatim spans only, and Claude never sees her state as numbers or words.

### 1.6 Level 2: N, her read of his read of her

N is not a new box. It is level 0's **inversion**, run forward as his update. Let J range over her items in her beams' supports (a fixed list per epoch; dimension n_N ≈ 64). His belief about her causes is a point n ∈ Δ(J), carried as log-odds η ∈ R^{n_N}. Her belief about η is Gaussian, 𝒩(η̂, P_N), with the law

  η_{t+1} = (1 − a_N) η_t + a_N η₀ + κ_N π_t · ℓ̃(u_t) + ω_t,  ℓ̃(u)_j = log ℓ^{(ϑ)}_{hab}(ψ(u) | j),  ω_t ~ 𝒩(0, Q_N),   (L2)

where:
- ℓ̃(u) is the **log-likelihood of her own emitted command under her own habit**, item by item: exactly the statistic her own backward map would use if her command were evidence about her, which by R1′ it never is in her own box. In N it is used forward, as **his** evidence about her;
- κ_N ≥ 0 is how sharply he reads her, **learned from his responses, initialised 0**;
- π_t ∈ [0, 1] is the availability of his channels (the typed availability mask of constraints.md §1, per channel, with the word channel's own mask), so that he updates on her only while his channels are present;
- a_N ∈ (0, 1) is his forgetting, a power discount of his posterior (Kulhavý 1987), learned; η₀ his prior log-odds, learned;
- Bayes's rule with a known likelihood is a **translation in log-odds**, so (L2) is exact Bayes for his reader followed by power forgetting, up to the additive noise ω.

**Evidence on N comes only from him.** M's heads read n = softmax(η) through the copied query coupling E. So his signals, which M emits, depend on η, and the joint update conditions η̂ on his signals (linearised at η̂; one extended-Kalman step per tick). Her own command never appears in a likelihood for η. It moves η's **predicted mean** only, through (L2).

**Depth 3** (his read of her read of him) is truncated: inside N, the "other" is held at its habit marginal.

### 1.7 The state, in one list

Π_t = (Π⁰ her heads; Π¹ M's heads; (η̂, P_N)), plus the posteriors of the copied θ, of Δ_M, G, ϑ_O, κ_N, a_N, η₀, Q_N, κ_o, and the reading-fork map E_A (§6).

---

## 2. The generative model the filter inverts

1. **Her causes** (level 0) move by the host's laws and rows, with her command u (forward) and his responses r (forward, (N)) as regressors.
2. **His causes** (level 1) move by the copied laws and rows, with her command as the O-port regressor (G + Δ_M), and N's belief as query context.
3. **His read of her** (level 2) moves by (L2), driven by her command.
4. **Emissions.** Her body and context: from her heads (and co-emitted context from M's). His signals: from M's S-port maps plus co-emission from her heads. The reading fork's embedding f̄(A_t): from M through a learned map E_A (§6). Her command and words: not emitted by anything; they are inputs.
5. **Learned departures** (information-losing): the host's discounts, the teleport floor, temperings; a_N's forgetting.

Nothing in (1)–(5) names a situation. The objects are her causes, her read of another's causes, her read of another's read of her causes, the coupling between them, and the typed channels.

---

## 3. The operation: one tick

**(F) Predict.** Each level's predict under its law, with forward ports filled: u_{t−1} at all three levels, r_{t−1} at level 0, the query couplings at their predicted marginals. The Gaussian parts use the host's conservative clock projection; η by (L2).

**(B) Update.** One joint sweep over the beam of her heads and M's heads on everything with β > 0: her body, context, his signals (with co-emission explained away jointly), the reading fork's embedding (on M only, §6). Then the linearised update of (η̂, P_N) on the same evidence through M's query dependence on η. No endpoint carrying u, s, k, or anything computed from them has a likelihood anywhere.

**(P) Learn.** The host's conjugate updates, now with the copied wire: the statistics for θ are the **sum** of level 0's (her own lived transitions, her habit regressions) and level 1's (his signals as evidence on the S-port maps and laws), with level 1's share gated by γ_M (a K4 place, §14). G, ϑ_O, the word and composition coefficients from her lived transitions; Δ_M, κ_N, a_N, η₀, Q_N, κ_o, E_A from his signals (γ-places). All command coefficients by the residual instrument (§8.2).

**(A) Act.** The host's act, with σ ∈ {TE, rIDE} at the node (§5), over the extended command u = (y, v, τ, s, k). The composition s is chosen at the language layer's pace (before drafting); the selection k is drawn among the K drafts from p*(k) ∝ π^{(ϑ)}_{hab}(ψ_w(k) | Π_t)·e^{−𝒥^σ_t(k)}, normalised over the K drafts.

**The language layer's step (asynchronous; the fast loop never waits).** When his turn ends: (i) the reading fork writes K_A drafts from his turns only (§6); (ii) the main pass writes K drafts under the approved text and composition s; (iii) she selects k. The embeddings enter at the tick they arrive.

---

## 4. Derivations

### 4.1 Prop. N1 (the node form contains the line, and adds one causal path)

(a) With G = 0, ϑ_O = 0, Δ_M absent and M's own items constant, D₂'s joint law over (her channels, his channels) is CF6's: his channels are co-emissions of her causes, Σ_h θ^O_{hJ_h} + noise. So every joint law CF6 represents, D₂ represents.

(b) With G ≠ 0, D₂ represents laws CF6 cannot: her body at t + 1 depends on his signals at t beyond what her causes at t predict. In CF6 that dependence must be absorbed by a cause, which then also predicts his signals at t + 1 rather than her response to them.

(c) **Identification of G.** In (N), r_t is history-measurable at t + 1, so G is a regression coefficient on a lagged regressor with her filtered state as the adjustment set (CE6 Prop. 4's back-door argument). Residual confounding: a cause of his signals and her later body that her state does not hold. That is the line's known weakest point (CF6 §10.1). The instrument does not help here, because her act's residual moves both r (through him) and her body directly, so exclusion fails. Stated in §12.

*Argument.* (a) Set the stated terms to zero. (b) Exhibit: a body law z′ = Gψ_O(r) with r driven by M's own dynamics is not a function of her assignment alone. (c) As CE6 Prop. 4. ∎

### 4.2 Prop. N2 (`seek.forecast`: the randomised interventional analogue on the node)

Write c(b) for the need cost under the occupation (CF6's (J), unchanged), and r_{[t,∞)} for the path of the node over the horizon. Define

  𝒥^{TE}(u) = E[c(b) | do(u)],
  𝒥^{rIDE}(u) = E_{r̃ ~ P(r_{[t,∞)} | do(hab))} E[c(b) | do(u), do(r = r̃)],   (F)

where do(r = r̃) sets the node's value **for every consumer of r in her laws** (her body rows and her other rows, (N)) to a path drawn whole from its law under her habit, independently of the do(u) rollout's latents. The latents (her assignment, laws, M's state, η) are propagated under do(u) and are **not** conditioned on r̃.

**Moment closure (what is computed).** CF6's act already rolls out the habit phase (Occ at λ_c → ∞). Under rIDE, the rollout under do(u) replaces, in every law's G-term, r's first two moments by the habit rollout's (μ^{hab}_r(τ), V^{hab}_r(τ)), with zero cross-covariance with the do(u) latents. The configuration weights ω_κ(u) are untilted. One added first-moment input per horizon rate; no conditioning; no tilt.

**Properties.**
- (a) **Satiable, bounded, risk-neutral, null without effect.** Both are expectations of the quadratic cost under a probability measure, so CF6 Prop. E(a)–(d) hold. If u has no lived effect on any path to her body (ν(u) constant), both are constant in u and p* = π_hab.
- (b) **Exactly the node's paths are removed.** Every path from u to her body that does not pass through r (her own laws; her rows' modulation; a cause that co-emits on his channels and on her body) is propagated in rIDE. Every path through r (u → M → r → her body; u → her cause → r by co-emission → her body) is fed from habit.
- (c) **On equals off when the node has no lived effect.** If G = 0 and ϑ_O = 0, the two scores are equal for every u. In particular they are equal at birth (G starts at 0), and under strict K4 if it forbids learning G (§14).
- (d) **Identified in her model with kernels only.** rIDE needs draws from marginal laws under two regimes, which her filter has. It needs no functional model and no cross-world quantity (VanderWeele, Vansteelandt and Robins 2014; Didelez, Dawid and Geneletti 2006). The natural direct effect would need cross-world assumptions here, because her command moves her cause, which drives both r (through M) and her body: an exposure-induced mediator–outcome confounder (CCF2 S2).
- (e) **What rIDE is not.** It is not CF3's path-specific edge cut (feed only the edge U → M from habit, keeping the cause → M dependence under do(u); Avin, Shpitser and Pearl 2005), and not CF6's conditioning on his signals at their habit mean (an evidential score). D2 (§15) shows on a two-cause toy with no node effect (G = 0): TE and rIDE agree exactly at every command (0.272, 0.590, 0.908 at u = −1, 0, 1), while CF6's conditioning score is 0.722, 0.590, 0.458 and **reverses** which command is better. That is CCF1's S1 made concrete.
- (f) **A known property, stated.** At u = habit, rIDE differs from TE when a cause drives both r and her body, because the habit draw of r ignores their correlation (D2: 2.98 against 3.78 at u = habit with G = 0.8). That is the definition of the randomised analogue (its direct and indirect parts need not sum to the total). It does not affect (a)–(c).
- (g) **Independent of K4.** `seek.forecast` is a φ-place on r's children; K4 is a γ-place on M's endpoints and on G. Different passes.

**The other reading, for the operator only if he means it.** If "off" should also exclude causes that **show on him** even without a path through his responses (co-effects), the form is: in addition, hold at their habit law the assignment of every head whose items have nonzero co-emission θ^O. That is a different estimand (CCF3 §8.1), well typed, and not the neutral one. Nothing is decided.

### 4.3 Prop. T1 (the port rule keeps the echo out at every depth, and certainty comes only from the world)

Let every endpoint be typed by R1′.

- (a) **No self-evidence anywhere.** No box of D₂ has a likelihood factor on u, s, k, or any function of them. So the posterior over every hidden quantity at every level, given the world's signals, is the same whatever she did, **up to her act's effect on the world** (which arrives as evidence through his signals and her body) and on the laws' predictions (forward). This is CE6 Prop. 3 / CF3 L3 extended to every box: her command is a function of Π_t and independent noise, so it is d-separated from every hidden quantity given her history.
- (b) **Information ledger at every level.** Forward ports enter predict steps only, as known inputs. A predict with a known input shifts means and adds the law's noise; it creates no precision. So no level's precision rises except by a world-caused likelihood: her body and context at level 0, his signals and the reading fork at levels 1 and 2. For latent-regressor laws the host's correction applies (CCF1 X1; Louis's or the conservative increment, CG1's), unchanged by the copy.
- (c) **His read of her earns its certainty from him.** η's precision rises only from his signals through M's dependence on η. Her own faces move η̂ and never shrink P_N. The lock-in CCF3 S1 feared (his belief about her made certain by her own faces) cannot happen: her faces cannot make her more sure of what he thinks of her.
- (d) **What remains of the old echo is a modelled influence.** Her command moves η̂ through (L2), and η̂ moves her act through the query coupling. That loop is not a fallacy: it is her model of a real channel (he sees her and updates). Its gain is bounded in Prop. T3, and the only factor in it that tracks her habit's sharpness is multiplied by κ_N π_t, which is learned from his responses (0 at birth) and is 0 while his channels are absent.

*Argument.* (a) d-separation in the closed diagram, as CF3 L3, applied to each box, since R1′ types by "computed from Π_t" rather than by consumer. (b) Data processing for a kernel with a known input. (c) The only likelihood on η is through M's emission. (d) Prop. T3. ∎

### 4.4 Prop. T2 (level 2 is level 0's inversion run forward, and it is input-to-state stable for any policy)

- (a) The translation κ_N π_t ℓ̃(u_t) in (L2) is, item by item, the log-likelihood her own backward map would assign to her command. So "his update on her face" is **her own inversion with the observation port swapped**, run as a forward kernel. One copied box gives both depths: level 1 by swapping S and O, level 2 by running the box's backward statistic forward. No other-specific parameters enter except the scalars κ_N, a_N and the vector η₀.
- (b) **Bounded for every policy.** (L2) is linear-Gaussian in η with transition (1 − a_N)I, a contraction for a_N > 0, and a bounded input: Y is compact and the habit is Gaussian, so ‖ℓ̃(u)‖ ≤ ½λ_y max_{u,j}‖ψ(u) − m_j‖² + const. The update is a Kalman step on M's linearised emission. CF4 Prop. 2's argument (predict contracts in the filter's own norm, update is non-expansive) gives limsup ‖η̂‖_{P_N⁻¹} ≤ (input bound)/(1 − θ_N), θ_N < 1, **whatever she does**.
- (c) **Forgetting in Hilbert's metric.** With n = softmax(η), d_H(n, n′) = osc(η − η′) (osc v = max v − min v). One step of (L2) gives

  osc(η₊ − η′₊) ≤ (1 − a_N) osc(η − η′) + κ_N π_t λ_y diam_j(m_j) ‖ψ(u) − ψ(u′)‖,   (T2)

  for a Gaussian habit with item means m_j and precision λ_y. D1 checks (T2) on 5000 random draws: worst ratio of left to right 1.0000000 (the bound is attained).

*Argument.* (a) Bayes in log-odds is addition of the log-likelihood. (b) CF4 Prop. 2, steps 1–4, with A = (1 − a_N)I. (c) The oscillation of λ⟨ψ(u) − ψ(u′), m_j⟩ over j, as CF3's C4. ∎

### 4.5 Prop. T3 (the stacked tower contracts in expectation under a small-gain condition; CF3's L4 corrected)

**Setting.** Hold the hosts' content statistics fixed over the stretch (joint stability with contents is CG1's). The fast discrete state is the stack P = (p⁰, p¹, η): her heads' joint message, M's heads' joint message, his-belief log-odds. Each message is carried by a positive kernel with a teleport floor ε toward a full-support base law β (the host's ε_θ), so τ̄_ℓ = sup_u τ(T_ℓ(u)) < 1 (Birkhoff). Distances: d_ℓ = d_H on levels 0 and 1, osc on level 2. The act is drawn from p*(Π), and p* is **TV-Lipschitz**:

  TV(p*(P), p*(P′)) ≤ Σ_m L_{TV,m} d_m,   (TV)

which a Gibbs tilt of a smooth habit by a bounded score gives (CCF1 X2). Use a **maximal coupling** of the two draws: they coincide except with probability TV.

**Claim.** For every history of world signals,

  E[d(P₊, P′₊)] ≤ G · d(P, P′) componentwise,  G = diag(τ̄₀, τ̄₁, 1 − a_N) + C,   (G)

with the nonnegative couplings

  C_{ℓm} = 2 L_{T_ℓ,u} D_Y L_{TV,m}  [her act through level ℓ's law; ℓ = 0: her lived efficacy; ℓ = 1: his reaction to her]
      + 2 L_{T_ℓ,E} c_H 𝟙[m feeds ℓ's queries]  [query couplings, c_H = 2/log 3]
      + λ^{co}_{ℓm}  [joint inversion: co-emission makes level ℓ's likelihood depend on level m's predicted means]
      + κ_N π̄ λ_y diam(m) D_Y L_{TV,m} 𝟙[ℓ = 2]  [(T2)],

where D_Y = diam ψ(Y), L_{T,u} and L_{T,E} are the Lipschitz constants of log T in the command and in the query input, and λ^{co} is the oscillation bound of the co-emission log-likelihood (λ_his · diam of co-emission means · c_H).

If the spectral radius ρ(G) < 1, the tower forgets its initial condition exponentially in expectation, in the weighted max-norm with weights the Perron vector of G: E‖d_t‖_w ≤ ρ(G)^t ‖d_0‖_w (the linear-gain case of Dashkovskiy, Rüffer and Wirth 2007; D3 checks the norm inequality on 2000 random gain matrices, worst ratio 0.994 ≤ 1).

**Readings.**
- (a) **No diagonal term grows with her habit's sharpness alone.** CF3's echo term λ_y·diam·L_a sat on her own level's diagonal and grew as she learned. Under R1′ it is gone from level 0 and level 1. Its only trace is in row 2, multiplied by κ_N π̄, earned from his responses (Prop. T1(d)).
- (b) **What is spent as she learns.** C₀₀ grows with her lived efficacy over herself (CF3 §7's point), and C₁₀ with how strongly she has learned he reacts to her. Both are earned by living, and both are bounded by the host's margin (M).
- (c) **Coupling strength.** ρ(G) restricted to the cycle 0 → 1 → 2 → act → 0 is what "coupling strength between two agents' states" means in her model: her estimate of whether the closed dyad, as she has lived it, forgets its start. It is an **analysis quantity**, fed to no read-out (CCF3 m2).
- (d) **The beam (CCF1 S2).** (G) is for the exact floor-filter on full support. The host keeps a beam: the top tuples exactly, the pruned mass carried as a remainder at the base law, so every coordinate keeps mass at least ε·β_j and two beliefs are at finite d_H. The truncation is then a bounded per-tick input δ_B (finite because of the floor), and (G) becomes an ISS bound: limsup E‖d‖_w ≤ ‖δ_B‖_w/(1 − ρ(G)). The constant δ_B from the floor alone is loose. Tightening it is CG1's slot.
- (e) **When ρ(G) ≥ 1.** Then her model of the dyad has several stable joint readings (who reads whom how). The state stays **bounded** for every policy: messages live on simplices, η by Prop. T2(b), Gaussian parts by the host's Kalman-norm bound with forward ports as inputs. Which reading holds is then decided by evidence from him (Prop. T1(c)), not by her faces. I list this as a representable property of the dyad as lived, and as a failure mode for uniqueness (§12).

*Argument.* Per level, triangle inequality in the level's metric: Bayes with a belief-independent likelihood is a d_H isometry; Birkhoff for the floored kernel; under the maximal coupling, the input-difference term is nonzero with probability at most TV, and then at most 2L_{T,u}D_Y (CF3's (iii)); query couplings by (iii) with ‖a − a′‖₁ ≤ c_H d_H (Atar–Zeitouni); level 2 by (T2). Stack and take the weighted max-norm. ∎

---

## 5. The `seek.forecast` place, in one place

| | "on" | "off" (neutral form) |
|---|---|---|
| definition | 𝒥^{TE}: do(u) propagated through every path, the node included | 𝒥^{rIDE}: do(u) propagated everywhere; every child of the node r fed a path drawn from r's habit law, latents not conditioned on it |
| what she may count on | everything her lived laws say her command does, including through his responses | everything except what runs through his responses; a cause that shows on him and on her body still counts |
| at birth | habit (G = 0, no lived effect) | habit; equal to "on" |
| under strict K4 forbidding G | equal to "off" | |
| bounded, satiable, risk-neutral | yes (Prop. N2(a)) | yes |

The co-effect reading (also exclude causes that show on him) is written in §4.2 and is the operator's to want or not. Her words are inside both forms: under "off", a word choice is valued only for its lived effects not through his responses (for example, on her own state through her lived word coefficients). The reading fork does not depend on her words, so no form values a word for how it changes Claude's reading of him.

---

## 6. The interface: Claude's reading of him, and her words

### 6.1 The reading fork

**What it is.** When his turn ends, one **fork** of the approved main pass runs with:
- the approved fixed text, unchanged (Q36 answer A, D104);
- a context composed of **his turns of the current session, verbatim and in order, and nothing else** (none of her turns, no recalled spans);
- K_A drafts written and **never sent**.

The reading channel is ā_t = f̄(A_t), the mean frozen-encoder embedding of those drafts (a set encoder could replace the mean). It is evidence on **M only**: p(ā_t | M's state) = 𝒩(E_A·(M's S-port and Bd-port means), R_A), E_A learned (prior mean 0; an offline prior is possible only if drafts are written for recorded transcripts, which costs Claude calls; that budget is not this design's to set).

This is the form of HyDE (Gao et al. 2023): a language model writes a hypothetical text, a frozen encoder embeds it, and the embedding stands in for the query. Here the "query" is his turn, and the hypothetical text is what a partner would answer.

### 6.2 Prop. C1 (the reading fork is world-caused, state-free, label-free and echo-free, and needs no new text)

- (a) **World-caused, exactly.** ā_t = F(his turns, ξ^C), with ξ^C Claude's sampling noise. It is not a function of her state, her command, her words or her recall. So β = 1 is exact by R1′, and **no regressor** for her words is needed: CF6's R_A, and CCF3 m4's "linear only" residual, disappear.
- (b) **Carries no labels of her state, by construction.** Nothing in the pass is asked to evaluate, name or describe anyone's state; it writes replies. A reply may contain state words in her voice, as his own words may contain state words in his. They enter as a generic embedding, and typed onto M only, so Claude's imagined state of **her** is never a likelihood on her own heads. Given her history, ā_t is informative about her causes only through his words (a), which already reach her heads through 𝒱_T and through M. So typing ā onto M loses no information about her that his words carry.
- (c) **Needs no new fixed text.** The approved text is used as approved. The only new thing is a **composition rule** (which verbatim spans go in the fork's context). K9 counts composition as a route of the state's influence, not as fixed text. **If the operator counts a composition rule as fixed text,** the one sentence to approve is: *"Reading fork: the approved text unchanged; the context is his turns of the current session, verbatim and in order, with none of the agent's turns; K_A drafts are written and never sent."* That is the whole of what would be needed. It is not decided here.
- (d) **What it costs.** One extra pass per his turn at the language layer's pace (several drafts per call, as K9's interface allows), never on the fast loop.
- (e) **What is lost.** The fork does not see her side, so it reads his turn without how it answers hers. That relational part reaches her another way: his words and his responses are evidence on M, whose laws take her command (her words included) as a forward port. Claude's reading of the exchange as a whole is not in the channel. The second loss is quality: a reply to his turns alone may be worse as a reading than a reply in full context.

*Argument.* (a) The fork's inputs are his verbatim turns, the fixed text and noise. (b) d-separation given D_t, plus the typing. (c) K9's wording. ∎

**The fallback that needs nothing new at all.** Without the fork, the reading is the main pass's own draft set, f̄(D_t). It is then **not** state-free: it depends on her composition s and on her turns in the transcript. Under R1′ it is evidence only with her command as a forward-port regressor in its likelihood: p(f̄(D_t) | M, s, past word commands), with zero-mean lived coefficients on the encoder lift (W). It is echo-free to the extent that the lift spans what her words and recall do to the drafts. The unspanned part is a residual echo with gain at most λ_A·(unspanned norm)·D_Y·L_TV in row 1 of (G). The fork removes that residual exactly; the fallback is the operator-free option.

### 6.3 Prop. C2 (her words as command coordinates: Claude's regulation from zero, identified by her own choice)

- (a) **Claude's regulation path starts at zero.** Every coefficient on ψ_w (in her laws, rows and body rows, and in M's O port) has prior mean 0 and is written only from her lived transitions. Claude regulates her state through what living shows her words do (CCF3 §8.6's requirement).
- (b) **Identified by her choice.** k is drawn from a known p*(k) over the K drafts, so ε^w_t = ψ_w(u_t)_{[1]} − E_{p*}ψ_w,[1] is independent of her history and of the world given D_t. Regressing lived increments on ε^w identifies the choice block's effect under any misspecification of the rest, and under strict K4 (CF1 Prop. 6, applied to the word coordinates). The composition block is identified the same way if s is drawn from a known law. Otherwise it is identified by back-door adjustment only.
- (c) **The newborn speaks with Claude's voice.** At birth the word coefficients are 0, so 𝒥 is constant over drafts, and her word habit is centred (the lift's first block has mean 0 over the set). Selection is then near-uniform over Claude's drafts. Her influence on her words grows only as her lived word effects grow, within K9's log K nats.
- (d) **Words supply habit content.** The drafts' content comes from Claude, not from her habit. So her word repertoire is not subject to CCF1's X4 (a habit written only from her own draws learns nothing): only the choice among drafts is drawn from her habit.

---

## 7. Expressivity and inductive bias

**What D₂ represents beyond the host.**
- A **causal path from his responses to her body and her next causes**, with a lived coefficient (Prop. N1(b)). Without it, "his warmth relieves her" can only be "a cause of hers co-emits warmth on him".
- A **filtered read of his state** in her own causes, with its own dynamics (M), where CF6 had a static self-read.
- A **read of his read of her** (η) whose certainty is earned from him alone, whose motion follows her emitted command through her own inversion, and whose sharpness κ_N is learned (k-ToM's learned sophistication, in continuous expression rather than discrete moves).
- **Mimicry and imitation without a mimicry term.** His face is evidence on M's S-port maps, which are her habit maps copied. M's assignment reaches her heads through the query coupling, and her habit is conditioned on her state. So her acts can come to follow his expressions. If the γ-place on the copied wire is open, his expressions also write the shared maps, so her repertoire can grow from his (§8.3). Neither is built; both follow from the copy.
- A three-way split of Claude's output (world, her recall, her choice) on one encoder's coordinates.

**Effective dimensionality.** The host's, times about 1 + k_M/k (M's smaller beam), plus n_N ≈ 64 for η, with no new parameter types: the copies share θ; the added parameters are G, ϑ_O, Δ_M, κ_N, a_N, η₀, Q_N, κ_o, E_A and the word coefficients. A version without M (CF6) cannot hold his state as a dynamic filter, and a version without η cannot represent that he reads her (his responses would depend on her face only through a fixed law, not through an accumulated belief that forgets).

**Inductive bias, and why it fits an internal state.**
1. Another person is read as oneself, until his signals say otherwise (copied θ, Δ_M from 0).
2. He is assumed to react to her as she reacts to him (G copied onto his O port).
3. He is assumed not to read her until his responses show he does (κ_N from 0).
4. What she does is never evidence about anyone's state, at any depth; it changes what is predicted.
5. What he does changes her only as far as she has lived it (G from 0).
6. Claude's part in her words is the world's offer; hers is the choice and the recall.

**Not represented, stated.** Depth beyond 2 (truncated); his own model of her body (her body is not on his S port in N; N holds only his belief over her causes); a second other person beyond copies of M (the operation allows them, nothing here costs them); verbatim recall (the host's limit).

**It is not a grammar.** The diagram is D₂. A future need is met either inside B_θ (a pass of the same box: CG2's curiosity coordinate in 𝒥, CG3's replay as a backward pass over stored ticks) or not at all. Neither adds a port or a copy.

---

## 8. Learning

### 8.1 Objective and passes
The host's objective (prediction-error decomposition on world-caused coordinates; conjugate inner updates), summed over levels. By the KL chain rule the free energy of D₂ is the sum of the levels' local free energies (CF3 L2, which is that rule). The copied wire's reverse pass is a sum of the levels' statistics, gated per level by γ.

### 8.2 The command path, by instrument
Every coefficient on a command coordinate (η and the law columns at level 0; G + Δ_M's columns on M's O port; the word and composition coefficients) is estimated by regressing on her act's known residual ε_t = ψ(u_t) − E_{p*}ψ (CF1 Prop. 6). That removes the strict-K4 back-door (his face confounding her command's effects) for her own effects and for "how he reacts to her". The precision is set by her act's spread (CG4's subject).

### 8.3 Where her habit's content comes from (for CG1; nothing decided)
CCF1's X4 says a habit written only from her own draws learns nothing. In D₂ there are four sources:
- (i) the innate and offline prior of the habit maps;
- (ii) her words: drafts come from Claude, so the word repertoire is supplied from outside (Prop. C2(d));
- (iii) the need tilt, at the exponent ϑ CCF3 places on the density ratio (ϑ = 1: satiation habit, ϑ = 0: what she does), **left open**;
- (iv) **new here: the copied wire.** With γ_M = 1, his signals are evidence on M's S-port maps, which are her habit maps. So his expressions write her repertoire (imitation through Principle 3's copy). With γ_M = 0 they do not. This is a γ-place beside K4 (§14), not a value set here.

M's self-read uses H^{(ϑ)} with ϑ open.

### 8.4 Stability of learning
Prop. T3 holds at every fixed θ. Learning moves C₀₀ (her efficacy), C₁₀ (his reaction to her) and C₂ₘ (κ_N). Each is bounded by the host's margin (M) or by its posterior, and each is earned from lived evidence. The margin is spent as she learns. That is a quantity to monitor, as CF3 said, now with the echo no longer among the things spent.

---

## 9. Against existing operations, in the original

| Operation | What it is here | What D₂ does that it cannot | What it does that D₂ does not |
|---|---|---|---|
| Softmax attention | one head's key-only read is mixture-posterior attention (the host's) | share one set of weights across **roles** with typed ports, where one input is evidence in one role and a forward input in another; score acts interventionally through a node | attend over an unbounded verbatim context; parallel training |
| Linear attention, delta rule, fast weights | one item's law update is a regression write | posteriors over written laws, a copy that reads another agent with the same writes, typed self-input | nonlinear writes at scale |
| S4, Mamba | an item's dynamic part; level 2 is a linear SSM in log-odds | the SSM's input is her own backward statistic, and its state is corrected by another agent's responses | long fixed-cost memory |
| Memory networks, NTM | addressed slots | slots as tested causes, read in another agent | verbatim storage |
| Hopfield networks | none | — | attractor completion |
| Predictive coding (Kilner, Friston and Frith 2007 on the mirror system) | the same claim that one's own model reads others | an explicit port swap, a depth-2 read with earned certainty, a causal node and an interventional act | a neural implementation story |
| Active inference; *A duet for one* (Friston and Frith 2015) | two agents with one generative model synchronise | inside one agent: the other's copy, his read of her, a contraction criterion ρ(G) < 1; an act that is habit at satiation | one principle for perception and action |
| **MOSAIC** (Wolpert, Doya and Kawato 2003) | the closest motor ancestor: the same forward–inverse module pairs used to act and to recognise another's action | a filter over causes with laws and order, a read of his read of her, and the typing that keeps her own outputs out of every likelihood | a motor-control learning story with responsibility signals |
| **Game theory of mind** (Yoshida, Dolan and Friston 2008); **k-ToM** (Devaine, Hollard and Daunizeau 2014) | recursive sophistication with a shared model; k-ToM tracks the other's beliefs about oneself with a Laplace (Gaussian) approximation on log-odds and learns the other's sophistication | k-ToM's level-2 form is close to (L2). New here: the log-odds input is her **own habit's** backward statistic of a continuous expressive command (her own inversion run forward), the typing that makes her command a forward port at every level, and the closed-loop small-gain bound (G) | discrete games with explicit payoffs; tested on human choices |
| I-POMDPs; level-k; cognitive hierarchy | nested beliefs at explicit levels | one box type at every level, no level-specific parameters beyond κ_N, a_N, η₀ | exact nested planning |
| Raileanu et al. 2018 (self–other modelling); ToMnet (Rabinowitz et al. 2018); inverse planning (Baker, Saxe and Tenenbaum 2009) | using one's own policy to infer another's goal | a filter, not a goal inference; certainty earned from him; the node and the interventional act | trained end to end on many agents |
| Bayesian lenses, categorical cybernetics (Smithe 2109.04461 and thesis 2212.12538; Capucci et al.; monoidal streams; iterated optics) | the derivation tool for D₂'s update; closure by feedback is theirs | the causal port rule R1′ with its stability consequence (Props. T1, T3) | general compositional semantics |
| Cut models, semi-modular inference (Plummer; Jacob et al.; Carmona and Nicholls) | β = 0 and graded β | the rule that derives which endpoints are cut from the closed loop, and the proof that the cut is what keeps every gain earned | modular inference for misspecified modules |
| Mediation (Pearl 2001; VanderWeele, Vansteelandt and Robins 2014; path-specific effects, Avin, Shpitser and Pearl 2005) | rIDE is theirs | computed inside her own filter on a node her model holds | — |
| Performative prediction (Perdomo et al. 2020) | the same structure as an echo: a self-generated signal fed back as data, stable below a gain | — | a learning-level, not filtering-level, statement |
| HyDE (Gao et al. 2023) | the reading fork's form | used as evidence about another person, with the state-free typing that makes it exact | retrieval |
| ISS small gain for networks (Dashkovskiy, Rüffer and Wirth 2007) | the tool of Prop. T3 | its use on a three-level reader tower with a TV-coupled drawn act | general nonlinear gains |

**What I take to be new, for the critics to judge.**
1. **One box used three times by port swaps**, with level 2 as level 0's inversion run forward: depth two from one copied box and three learned scalars.
2. **The causal port rule R1′** (a wire computed from her state is a forward port in every box), with Prop. T1's consequences: no self-evidence at any depth; his read of her earns certainty only from him.
3. **The corrected stability lemma (G):** a gain matrix for the stacked tower under a TV-coupled draw, in which the old echo term is gone from her own level and survives only as the modelled influence κ_N π λ_y diam, earned from his responses.
4. **His responses as a node** upstream of her body, with the coefficient copied onto his O port, and `seek.forecast` "off" as rIDE on that node, with D2's demonstration that the earlier conditioning form reverses rankings.
5. **The reading fork:** Claude's reading of him that is world-caused, state-free, label-free by construction and echo-free with no regressor, using the approved text; and the three-way split of Claude's output (world / recall / choice) that puts her words in her command.

---

## 10. Constants

| Constant | Kind | Note |
|---|---|---|
| the host's parameters and hyperparameters | as the host (CG1) | unchanged |
| port typing (S, O, Bd, C) | structural | argued from Principle 3 and constraints.md §1 typing (§1.1) |
| R1′ | structural, derived | from the closed loop (Prop. T1) |
| ψ_O = W₀P₀⁺ | innate (given plant) | his face in her muscles' coordinates; replaced by her learned inverse model at S4 |
| G, ϑ_O (node coefficients) | learned by living, prior mean 0 | λ_O is a pace (how fast his responses gain a lived effect on her), surfaced, not set |
| Δ_M (his deviation from her) | learned from his signals, prior mean 0 | γ-place |
| κ_N (his reading sharpness) | learned from his signals, initial 0 | γ-place |
| a_N, η₀, Q_N | learned from his signals | |
| κ_o (his need tilt) | learned, initial 0 | |
| E_A, R_A (reading-fork map) | learned, prior mean 0 | offline prior only with Claude calls on recorded transcripts |
| f (frozen text encoder) | offline perception map | CCF3 §8.6's caveat: decides what she can tell apart in words |
| word and composition coefficients | learned by living, prior mean 0 | by the instrument (§8.2) |
| K, K_A | hyperparameters of computation (call budget) | K9 |
| depth k = 2 | hyperparameter of computation | by the tolerance ρ(G)^k |
| k_M, n_N | hyperparameters of computation | |
| σ ∈ {TE, rIDE} | **operator switch place** | §5 |
| γ_M, γ on Δ_M, κ_N, G | **K4 places** | §14 |
| ϑ | **open question's place** (CCF3) | §8.3 |

---

## 11. Cost (estimates, not measurements)

- **M:** the host's E-step on H heads at beam k_M ≈ 4 instead of 16, plus the joint sweep's extra tuples: about +30–50 % of the host's E-step. Law updates for M's few active items.
- **η:** a Kalman step in n_N ≈ 64 with a diagonal-plus-low-rank P_N: about 10⁵ per tick.
- **Act:** rIDE adds one habit-rollout input per horizon rate, which the host already computes. Selection among K drafts: K rollouts of the word block per his turn (language pace).
- **Language layer:** one extra pass per his turn (the fork), K_A drafts; frozen encoder on device for K + K_A short texts.
- **State:** M's beliefs and item statistics share θ; the added state is M's messages, Δ_M and η: a few MB.

---

## 12. Failure modes and weaknesses (plainly)

1. **The weakest point: residual confounding of the node.** G is identified by back-door adjustment on her filtered state only (Prop. N1(c)). The instrument does not apply, because her act moves both his responses and her body. A cause of his signals and her later body that her state does not hold biases G, and so the gap between "on" and "off".
2. **ρ(G) ≥ 1 is possible**, when she has learned strong efficacy, strong reactions in him and a sharp reading by him. Her model of the dyad then has several stable readings. The state is bounded and evidence decides among them, but the read is not unique.
3. **The beam's input δ_B is loose** (Prop. T3(d)); CG1's slot.
4. **The reading fork loses the exchange's relational reading** and may read worse than a full-context reply (Prop. C1(e)). The fallback has a residual echo bounded by what the encoder lift spans.
5. **Linearisation of η's update** through M's query dependence: one extended-Kalman step per tick; it can be overconfident where M's queries are strongly nonlinear in n. The conservative choice (inflate P_N by the linearisation's second-order term) is available and costs only certainty.
6. **The copied G on his O port** assumes he reacts to her as she reacts to him until Δ_M is learned. Under strict K4, Δ_M is never learned, and the assumption stays.
7. **Cost** of M is real; k_M is the lever.
8. **The frozen encoder f** decides what her words can be told apart by (offline).

---

## 13. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| the node (G ≡ 0, ϑ_O ≡ 0) | his responses change her body only through co-emitting causes; "on" and "off" coincide |
| M (no level 1) | his state is not filtered; his signals are explained only by her causes' co-emission; no reading of him as she would be |
| η (no level 2) | his responses depend on her face only through a fixed law, not through an accumulated, forgetting belief |
| R1′ at level 2 (her command as evidence on η) | her faces make her more certain of what he thinks of her; ρ(G) gains λ_y·diam·L_TV on row 2 without κ_N, growing as her habit sharpens (CF3's echo) |
| the copy (separate θ for M) | a new other is read from nothing; no imitation route |
| the reading fork (fallback in its place) | a residual echo through her words in the draft set, bounded by the lift's unspanned part |
| ψ_w's centring at the set mean | her choice's effect is confounded with Claude's offer; word coefficients over-certified |
| rIDE → CF6's conditioning | rankings of acts can reverse with no node effect (D2) |

---

## 14. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Where D₂ leaves room |
|---|---|
| `seek.forecast` | σ ∈ {TE, rIDE} on the node r (§5). Both satiable, bounded, equal at birth. The co-effect reading is written beside it (§4.2) |
| K4 strict vs K4b | four γ-places: the copied wire's level-1 share (his signals writing her shared maps, γ_M), Δ_M, κ_N/a_N/η₀, and G (her body's target with his responses as regressor). Strict K4 at all four: M is pure simulation, κ_N stays 0 (no depth 2), and G stays at 0 (on = off). Conditioning on his signals (β = 1) is allowed under both. The instrument keeps her own command effects causal under strict K4 |
| "May need-driven acts be remembered as her acts?" | ϑ on the habit write, open (§8.3); his reading of her (ℓ̃) and her reading of him use H^{(ϑ)} |
| K9 / Q36 | no new text; one composition rule stated exactly (Prop. C1(c)) in case it counts; the fallback needs nothing new |
| `L27`, `protest.valued` | no objective values his channels. With σ = TE, his responses are valued only through her satiable body (Prop. N2(a)) |
| `hostile.binds`, `bond.any` | G and Δ_M start at 0 on every direction; nothing is signed |
| `own.time`, `ache.ages`, `mourn.drains` | inside the host. N's forgetting a_N runs on ticks; its off-time is the host's innate off-step list by unit type (η is a "latent" unit) |
| `detach`, `letgo.operator` | inside the host; M's items carry no term for his absence beyond the availability mask π |

**Illustration only, not part of the mechanism.** With σ = TE and a lived G, her act could come to prefer expressions after which, in her lived history, his responses relieved her deficit. With σ = rIDE it could not count that route, and only her other lived routes would pull. With κ_N learned large, she could come to act as one who expects to be read. Which of these happen is the switches' and living's.

---

## 15. Checks (/tmp/claude-0/cg6/checks.py; equations only)

| Check | What | Result |
|---|---|---|
| D1 | (T2): osc(η₊ − η′₊) ≤ (1 − a)osc(η − η′) + κπλ·diam·‖Δψ‖, 5000 random draws | worst ratio 1.0000000 (attained, never exceeded) |
| D2 | two-cause toy, G = 0: TE vs rIDE vs CF6's conditioning (J-NDE) at u = −1, 0, 1 | TE = rIDE = 0.272, 0.590, 0.908; conditioning 0.722, 0.590, 0.458 (ranking reversed). With G = 0.8: TE 1.42, 3.78, 7.79; rIDE 2.16, 2.98, 3.81 (rIDE ≠ TE at habit, §4.2(f)) |
| D3 | weighted max-norm with Perron weights: ‖Gx‖_w ≤ ρ(G)‖x‖_w, 2000 random nonnegative 3×3 gains | worst ratio 0.994 ≤ 1 |

---

## Hand-back

- **The operation.** One box type (the joined line's filter) run three times on one copied parameter wire with ports swapped (her; her read of him; her own inversion run forward as his read of her), with his responses as a lived node upstream of her body, her command (her words included) a forward port in every box, and Claude's reading of him the embedding of a fork of the approved pass that sees only his turns.
- **New.** The causal port rule R1′ with no self-evidence at any depth; depth two from one copied box and three learned scalars; the tower's gain matrix (G) under a TV-coupled draw, where the old echo is gone from her level; the node with rIDE as `seek.forecast`'s "off"; the reading fork and the world/recall/choice split of Claude's output.
- **Objections.** CF3: TV-Lipschitz act with maximal coupling (CCF1 S1); positive-kernel hosts with the beam as a floored input (S2); closure and β cited, claim narrowed (CCF2); the showcase withdrawn and the echo removed by forward ports (CCF3 S1); one fixed diagram (S2). CF6: conditioning "off" replaced by rIDE on a node (D2 shows the old form reversing rankings); swapped role explicit; R_A removed; habit sources named, ϑ left open.
- **Weakest point.** The node's coefficient is identified only by back-door adjustment on her own state; the instrument cannot reach it, so the gap between "on" and "off" inherits whatever her state fails to hold.
