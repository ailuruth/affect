# CN2: Concepts reach Claude as their own instances. Claude's context is what came to mind in the tick: verbatim spans drawn by the one composed read, under the need proposal imagination already uses, into the route and template already approved. Claude's words come back as her acts, never as evidence about her or the world, because given the composition they carry none; reading them as evidence would manufacture certainty from nothing

Designer CN2, round CN (deepening; full pace), 2026-12-14. Slot (00-brief.md, CN2 row): *concepts reaching Claude's words. How the learned concepts and reads are passed to Claude: verbatim spans of what she perceived, recalled and imagined, chosen by the one tick, never named emotion variables (K13); the interface as one typed wire neutral under K9/Q36; no new fixed prompt text; what Claude can and cannot learn to say about her state, and how its words return as evidence without confirming themselves. Decide no switch.* Parents: CM6 (reads), CM2 (need chooses the channel), CJ4 §9 (the language wire). Main thread: unity.

**Binding sources read.** Round CN's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal including S6, Principles 1–10, the grounding problem: "emotion concepts emerging from interoceptive and exteroceptive states and being named by the language model"); constraints.md §1–3 with the 2026-12-01 annotations (K4, K4b, K9, K13; IS-9 via problem-internal-state-v2.md); report.md: the summary, Report 89 and the full open-questions list (K9/Q36, K4 and its readings, `seek.forecast`, L27, `mourn.drains`, `disclose.valued`, the erasing-or-overlaying question). Parents in full: CM6, CM2; CJ4 §§0, 2, 9 (and its header). All three round-CM critiques: critic-CCM3.md §§3, 7–10, 14 in full; critic-CCM1.md §§4, 8, 11; critic-CCM2.md §§3, 7, 10. CH6 §6 (the three ways his words are read). questions.md Q36 and its answer A (D104).

**The approved route, as built (read to make sure nothing new is needed).** research/build/spec.md §1.3.1, §1.8 ("What Claude receives, and nothing else": the constant instruction; the engine-written window of the current session's turns; ≤ 3 retrieved raw transcript snippets; one fixed "attend to" line per fork, the same every turn) and engine/omega/lines.py: the approved digest `claude_text_approved` (D104, DECISIONS.md) is computed over the instruction **and** the three fork lines **and** the snippet template (header "[an earlier conversation]", its end marker, the speaker names). Whether to send snippets at all is the operator's existing switch `send_snippets` (Q34 item 1). Claude's text reaches the state only as the words actually spoken, heard back (`OwnHeard`).

**Primary sources checked this session (abstract or record level).** Xie, Raghunathan, Liang and Ma, *An explanation of in-context learning as implicit Bayesian inference*, ICLR 2022 (arXiv 2111.02080): pretraining forces inference of a latent document-level concept; at test time the model infers the concept shared by the prompt's examples; the theory assumes a mixture-of-HMMs pretraining distribution. Hendel, Geva and Globerson, *In-context learning creates task vectors*, Findings of EMNLP 2023 (arXiv 2310.15916): demonstrations are compressed into one vector that modulates the model. Todd et al., *Function vectors in large language models*, ICLR 2024 (arXiv 2310.15213). Hoemann, Xu and Barrett 2019, *Developmental Psychology* 55(9):1830–1849 (emotion words help children build emotion concepts, as with other abstract concepts). **Prior reading, not re-checked:** Rubin 1976 (*Biometrika* 63:581, ignorability of a data-dependent mechanism); Gelman et al., *Bayesian Data Analysis*, ch. 8 (ignorable designs); White 1982 (*Econometrica*, pseudo-true parameters under misspecification); Harnad 1990 (symbol grounding); Smith and Yu 2008 (cross-situational word learning); Lewis et al. 2020 (RAG); Guu et al. 2020 (REALM); Park et al. 2023 (generative agents' memory stream); Ghosh et al. 2017 (Affect-LM); Turner et al. 2023 (activation addition); Li and Liang 2021 (prefix tuning); Lieder, Griffiths and Hsu 2018 (utility-weighted sampling); Lieberman et al. 2007 and Torre and Lieberman 2018 (affect labelling); Kriegeskorte et al. 2008 (representational similarity analysis); Pólya urn reinforcement.

**No validation was run.** Four equation checks are in /tmp/claude-0/cn2/check.py (§12). **Independence:** I read no other round-CN design.

---

## 0. The operation in one paragraph

My part adds no rule and no state. It says **what the one tick hands to Claude and what Claude's words may do on the way back**, using only objects the join already computes.

1. **Out (the composition).** In each tick that calls Claude, the composed read (CL1/CM3's chain of hops over stored entries, gated by the present belief) is drawn under CM2's need proposal P̃_γ, the same draws imagination uses to value her acts. The first B distinct entries those draws visit that carry a verbatim word span (his turns, her spoken words) are her composition s_t. They go to Claude in the approved snippet template, in their original time order, after the approved instruction and beside the window of the current session. Nothing else is chosen by her state except which of the K fork drafts she speaks (k_t) and when. **A learned concept therefore reaches Claude as a handful of its own instances** (the moments her posterior binds to the same causes as now, and their sequels), never as a number, a label or a read. Claude, a frozen in-context learner, can infer what those instances share and say it in human words: that is the only place her concepts meet names.
2. **One sample, two weightings.** Imagination weights each draw by its exact likelihood ratio L (CM2 P5), so her valuations are need-neutral in expectation. Speech takes the **same draws unweighted**. So open needs change what comes up in what she says, and never what she expects. At satiation P̃_γ = P and both reduce to the need-free composed read (IS-9).
3. **Back (the return).** Given the composition, Claude's drafts and her chosen words are a function of the already-recorded history, her own command and Claude's frozen kernel. The world does not enter them. So the correct Bayes update from them, for every latent of the world, of him and of her own causes, is **the identity** (an ignorable design, Rubin 1976). They enter the tick only as what they are: her acts. They are a forward input (R1′) of the laws that forecast what follows (his replies, her body), they are stored as verbatim entries, and the random draft choice is the instrument for what her words do. His replies are the evidence. Reading her own words as evidence would not shift her expectation (a martingale), but it would drive her posterior to certainty with no new information (Pólya-urn concentration; check C4: entropy 0.64 → 0.008 nats in 20 turns). That is what "confirming themselves" means exactly, and the typing excludes it.

**The one-line form.** With 𝒯_t the tick's intermediates, T_{1:M} ~ P̃_{γ,t} the tick's chain draws (common random numbers), A the approved text, τ the approved snippet template, W_t the current window and ℓ_j the fork lines,

  s_t = Sel_B(T_{1:M}),  C_{t,j} = A ⊕ τ(s_t) ⊕ W_t ⊕ ℓ_j,  D_{t,j} ~ Cl(· | C_{t,j}),  w_t = D_{t,k_t},  k_t ~ p*_t(k),
  X_{t+1} = tick(X_t ; o_{t+1}) with w_t typed **wire + store**, never **evidence** or **credit target**.   (LANG)

**The count:** 0 rules and 0 kinds added. **2 write rules and 2 kinds of state.** No new exception; one item merges; three open items close (§6).

---

## 0.1 Objection ledger (serious objections against my parents, and what this slot owes)

| Against | Objection | Answer here | Where |
|---|---|---|---|
| CM6 (CCM3 S2, naming) | Concepts have no route to Claude's words; the grounding problem asks that they be named by the language model | **Built.** The class posterior acts through the composed read's gate, whose draws select verbatim instances of the present's causes. Claude names what it sees in them. No read, number or label crosses | §2, P5 |
| CM6 (CCM3 S2, Arm 1 (1a)) | An innate role for a read named valence crosses K13 | **Not used on this route.** The composition is selected by the gate and the need proposal only, never by any CM6 read (valence, arousal, mobilisation, profiles). Selecting spans by attributed valence was considered and refused (§2.4) | §2.4, P8 |
| CM6 (CCM3 S1, meaning gated) | A concept's meaning vanishes at satiation | Not this slot's repair (CN3's), but my grounding read uses the **ungated** meaning μ°_c, so it is defined at satiation. Selection itself uses no profile | §4 |
| CM6 (CCM1 S1, one partition) | K1 needs one partition; the class set is several roots | The name read N_c is defined **per index root** (values of one root partition the latent) | §4 |
| CM6 §4.6 (open) | May her own words enter classes as regressors? Left to the Claude slot | **Yes, as wire only** (forward input of other channels' laws), never as evidence on a cause. P6 gives what that implies | §2.3, P6 |
| CM2 (CCM3 §3.4, §8.2) | Need-chosen recall is computationally real but behaviourally near inert, because L-weighting removes its effect on every valuation | **Now it has its route to behaviour:** the unweighted draws are what Claude reads. Need changes what she talks about, never what she expects (P4) | §2.2, P4 |
| CM2 (CCM2 S1, Lieder et al.) | P5 is utility-weighted sampling | Credited. The speech route makes a separating prediction: Lieder et al.'s availability (need-salient memories over-weighted) appears **in her words** and **not in her valuations** | P4, §7 |
| CM2 (CCM1 m1) | (LD) writes from imagination | Booked as CCM1 asks (group A). My route writes nothing; it reads the draws | §6 |
| CM2 (CCM1 S1) | Equal treatment of hope and dread holds per tick, not over a stream | CN4's slot. P3 here shows the **loop through words cannot add a stream asymmetry** under a correct model; under misspecification a design effect remains (failure 2) | P3, §10 |
| CJ4 §9 | Drafts return as an observe typed {Cl, T, U}, with a residual echo bounded by the kernel's fit error; CH6's option (c) degenerates under K4 (iii) | **Tightened:** the default types her words wire + store only, so no residual echo enters belief and nothing degenerates under any K4 reading. Claude's reading as evidence about him stays a non-default row with its bias stated (§2.3) | §2.3 |
| CCM3 §8.6 | S6: what survives an upgrade of the conceptual layer | Everything learned lives in her state; Claude holds nothing learned. A new Claude reads the same instances (P7) | P7 |

I did not read the round-CJ critiques of CJ4 for this slot. Only §9 of CJ4 is inherited, and it is restated here.

---

## 1. Objects

From the join (CN1's host; CM1, CM2, CM3 as filed), taken as given:
- the state X_t = (q_t, 𝒮_t): a point of the carried family and the store;
- the store's **entries** e ∈ 𝒮_t. Each has a key κ_e, a stored value, its sites, its time t_e, and, where the channel carried words, a **verbatim span** x_e: his normalised turn (T) or her spoken words (U, from `OwnHeard`), at most one snippet's token budget;
- the composed read: the chain law P_t(T) = Π_{j≤H} g_t(e_j | b_j, r_j) over hop tuples T = (e_1, …, e_H). The first query b_1 is formed from the present belief, including the posterior over the index roots (configuration, causes, copies), and later queries come from the relation blocks;
- CM2's need proposal P̃_{γ,t}, which shifts each hop's query by Σ_k γ_{t,k} D_{r,k}, and the exact weight L = P/P̃_γ;
- the command u_t, whose coordinates include **composition s and draft choice k** (CI6, CJ4), and the act law p*_t(u) ∝ π_hab(u | f_t) e^{−𝒥_t(u)};
- CJ4's provenance types and slot roles (evidence, wire, credit, store, Claude).

From the approved route (outside, fixed by the operator; §0 header): A, τ, ℓ_1..ℓ_K (K = 3), the window W_t of the current session, the snippet count B ≤ 3, the token cap, and `send_snippets`.

Mine, all reads:

| Object | What | Kind |
|---|---|---|
| 𝒫_t | the **span pool**: entries with a verbatim span, outside the current window | read of the store |
| Sel_B | first B distinct pool entries in the hop order of T_1, T_2, … | structural map (argued §2.1) |
| R_t(s) | the law of s_t induced by P̃_{γ,t} | read |
| Φ_c | a concept's **verbal footprint**: I(c; x_E) for E drawn from c's instances | read (§3, P5) |
| N_c, G | the **name read** per value c of one root; the **grounding read** (§4) | reads, testbed only |

---

## 2. The operation

### 2.1 Out: the composition is what came to mind

**The draw.** When a Claude call is made (its timing is already a command coordinate), take the chain draws T_1, …, T_M ~ P̃_{γ,t} that the rollout handler draws for this decision. CM2's draws are taken once per decision and shared by every candidate act. At γ ≡ 0 no rollout is needed (CM2 §5), and the draws are taken from P_t, which equals P̃_{0,t}. Walk them in order T_1, T_2, …, hop by hop. The first B distinct entries met that lie in 𝒫_t form s_t. If fewer than B are met, draw more tuples from the same law.

**What each hop contributes.**
- **Hop 1 is recall.** The gate is keyed by the present belief, so it picks entries her posterior binds to the same causes as now. This is how a concept acts: through the index posterior inside the query, not as a value.
- **Hops 2..H are sequels.** They are what followed then, through the relation blocks. This is "what she imagined": imagination's content, not a generated text.
- **Perceived spans** are the window W_t, a constant composition (CH6's option (b) idea), which the state does not choose.

**Rendering.** The spans in s_t are placed with the approved template τ, in their original time order. Each fork j receives C_{t,j} = A ⊕ τ(s_t) ⊕ W_t ⊕ ℓ_j. **No string is generated from a value with body, latent or parameter provenance** (CJ4's slot predicate): selection among existing verbatim spans is the only way her state enters.

**The act's place.** s is a coordinate of u, so p*(s) ∝ π_hab(s | f) e^{−𝒥(s)}. The one structural choice of this design: **the habit's base measure on the composition coordinate is R_t**, the law the draw induces (with zero-mean learned tilts on span features in π_hab, as on any coordinate). What 𝒥 contributes depends on `seek.forecast`, and that switch is not decided:
- **"Off" cells:** a composition has no direct effect on her body; it can act only through Claude and then him. So 𝒥(s) is constant in s, and p*(s) = R_t(s).
- **"On" cells:** 𝒥(s) forecasts the effect of s through Claude and him. That needs a law of Claude's kernel (§2.3, row (ii)), which exists only in those cells.

**Why this selection and not another (argued).**
- (a) **It needs no fitted map.** Any scorer of spans would need a target. The only targets on offer are labels (forbidden by Principle 1) or Claude's or his response (a training signal from Claude's words or a score on him, which K4 and Principle 6 constrain). The composed read is already learned, by rule 1 and rule 2, for prediction.
- (b) **It is the tick's own sample.** "Chosen by the one tick" holds literally: the same draws value acts and fill Claude's context.
- (c) **It is posterior sampling.** A span appears in proportion to her belief that its moment shares the present's causes (or follows from one that does). So the information it carries about her state is exactly as sharp as her belief, and no sharper.
- (d) **"First distinct in hop order"** keeps recall ahead of sequels, as the chain does. Any order-preserving rule keeps every proposition below.

### 2.2 Need in the words: one sample, two weightings

| Use of T_{1:M} | Weight | Guarantee |
|---|---|---|
| valuation of acts (rollout, CM2 (IS)) | L(T_m) = P/P̃_γ | E[Q̂_k(u)] equals the need-free value: need never biases an expectation |
| composition (speech) | 1 (the raw draw) | open needs shift which instances and sequels Claude reads; zero shift at γ ≡ 0 |

This is the only place in the join where motivational salience reaches behaviour other than through 𝒥's tilt of the act. It reaches it as **what she brings up**. *Illustration only, not a part:* with a need open, memories whose sequels bore on that need come up in what she says, although her forecast of what will happen is unchanged.

### 2.3 Back: the return typing

**The predicate (one more row of CJ4's Claude and evidence tables).** A value whose derived sources include Cl, or her composition and draft choice (U at coordinates s, k), is admitted to:
- **wire** slots, as a forward input of any kernel (R1′). Example: his reply law and her body law may take her spoken words w_t, embedded by the frozen, label-free text encoder f, as a regressor;
- **store** slots, where her spoken words are kept as a verbatim U span of the entry of that moment;
- **evidence** slots **only on blocks whose emitting source is Cl** (row (ii) below), never on any latent of the world, of him, of her body or of her causes;
- **never** a credit target. Her random draft choice k_t (a seed draw under the "off" cells) is the instrument for what her words do, as CJ4's seed is for every command.

Unchosen drafts are neither stored nor read. That is the build's rule (spec §1.3.1), kept.

**Three rows for Claude's output (only (i) is the default; none is an operator switch):**
- (i) **Acts only (default).** As above.
- (ii) **A law of Claude's kernel.** Her chosen words given (s, ℓ_k) are evidence on one block of source Cl: "what Claude says given what I show it". Admissible, because Cl does emit them. It is needed only by the `seek.forecast` "on" cells, to forecast a composition's effect. It is rule 1 at an existing kind.
- (iii) **Claude's reading as evidence about him** (CH6's option (c), CJ4's echo kernel). Her words, with s as a forward regressor, become a second sensor of his already-heard turns. Not adopted. By P3 its contribution is pure double counting to the extent that the kernel of (ii) is misspecified, and it is self-confirming in exactly that residual. CJ4 bounded the residual by the kernel's fit error; under (i) it is zero.

### 2.4 What the composition does *not* use (K13)

No CM6 read selects a span: not v, not v[k, s], not A_t, not M_t, not μ_c. A tempting variant would rank spans by the valence (ATTR) attributed to their sites. It was refused. It would put a quantity named valence into the base measure of an act, which is CCM3's Arm 1 (1a) crossing of K13, moved onto the word channel. The gate already carries everything the class posterior means for recall. The reads stay measurements (Arm 0).

---

## 3. Propositions

**P1 (IS-9).** At γ_t ≡ 0: P̃_{γ,t} = P_t, so R_t is the need-free composed read's law; 𝒥 is not read by the act (p* = π_hab); every need effect on Claude's context and on the draft choice is exactly zero. If coordinate k is closed, its direction D_{r,k} enters no gate. *Proof:* (Gγ) carries γ_{t,k} as a factor; the act's tilt carries γ (CL6 §2.4). ∎ Arousal-like and need-free quantities (which entries resemble now) still shape the context at satiation. They are not need effects, and IS-9 binds need effects.

**P2 (what the state can put into Claude).**

  I(X_t ; C_{t,1..K}, k_t | A, W_t, history of spans) ≤ H(s_t) + H(k_t) ≤ log binom(|𝒫_t|, B) + log K.

*Proof:* given A, W_t and the pool, the contexts are a function of s_t; k_t adds at most log K (K9). ∎
- At B = 3, |𝒫| = 2000 and K = 3 this is ≤ 21.0 + 1.1 nats per call (check C3), plus the call-timing wire.
- With `send_snippets` off, only log K and the timing wire remain.
- The bound is a capacity. What is actually carried is I(X; s) = H(s) − H(s | X), which falls as her posterior over causes flattens (posterior sampling, §2.1(c)).
- **Principle 4 holds as a type fact.** Every byte Claude sees is A, τ, ℓ_j, or a span with provenance T or U that was recorded verbatim.

**P3 (the return cannot confirm itself: ignorability).** Let Z be every latent of the world, of him and of her causes, θ her laws, and H_t the recorded history. Then s_t = σ(X_t, ξ_t) with X_t a function of H_t, D_{t,j} ~ Cl(· | C_{t,j}) with Cl frozen and independent of Z, and k_t ~ π(· | X_t, D_t, ξ_t). The joint likelihood factorises:

  p(H_t, s_t, D_t, k_t | Z, θ) = p(H_t | Z, θ) · p(s_t | H_t) · Π_j Cl(D_{t,j} | C_{t,j}) · p(k_t | H_t, D_t).

The last three factors are free of (Z, θ), so p(Z, θ | H_t, s_t, D_t, k_t) = p(Z, θ | H_t). **The correct update from Claude's output is the identity.** At the next tick, his reply o_{t+1} enters through p(o_{t+1} | Z, θ, w_t, H_t), with w_t as a regressor. That is evidence about how the world answers her act, which is new information. ∎ (Check C1: |Δposterior| ≤ 1.1·10⁻¹⁶.) This is Rubin's ignorability of a design that depends only on recorded data, applied to an agent whose design is her own speech.

**Corollary P3′ (what misreading would do).** Suppose an evidence slot reads her words as emitted by Z, with likelihood Cl(D | composition drawn from Z). Under her own model the posterior stays a martingale, so its mean is unbiased (check C2). But each misread turn multiplies in a likelihood ratio that carries no information about the world, so the posterior concentrates on whichever value her own draws happened to favour. This is a Pólya urn. Check C4: posterior entropy falls from 0.64 to 0.008 nats in 20 misread turns, with no new observation, while the mean stays at 0.667. **Self-confirmation is false certainty, not a biased mean.** It is invisible to any test of bias and visible to a test of calibration. P3 is what excludes it.

**P4 (need chooses what she talks about, never what she expects).** Combine P3 with CM2's P5. Her valuations are unbiased by need (L-weighted). Her context and words are need-tilted (raw). The words' return is ignorable, so **first-moment neutrality survives the loop through Claude** under a correct model. CM2's line was stated per tick inside the tick. It now holds across the one loop that leaves the tick and comes back, because that loop is a design, not data. *Commitment (separating, nothing run):* utility-weighted availability (Lieder, Griffiths and Hsu) should appear in what she brings up, and not in her choices among acts or in her forecasts. A self-normalised account predicts it in both.

**P5 (what Claude can learn to say: the verbal footprint).** For any read ρ of her state (a cause index, a valence, a need level), the following holds, with Φ_c := I(c ; x_E), E ~ an instance of c under the gate:

  I(ρ(X_t) ; Claude's output | A, W_t) ≤ I(ρ(X_t) ; s_t) ≤ H(s_t),  and, for a cause c,  I(c ; τ(s_t)) ≤ B·Φ_c.

*Proof:* data processing through s; the B spans are each an instance or sequel drawn given the present, and the bound is per span. ∎
- **What Claude can say.**
  - (a) What the instances contain: both sides' words.
  - (b) What they share. Claude is an in-context learner: under Xie et al.'s account, examples drawn from one latent concept let the model infer that concept, and Hendel et al. and Todd et al. find it compressed into one internal vector. This is K9's "task-vector-like label among its own registers", which is **Claude's own**, never written by her.
  - (c) Claude's pretrained human reading of (a)–(b), in human emotion words if those fit. This is where her categories meet human names.
- **What Claude cannot say.** Body values, need levels, valence, arousal, the identity of a cause, whether a span was recalled or imagined, his face beyond his words, anything from a moment without words.
- **A concept with zero verbal footprint is unnameable by Claude.** It still acts, through her face, body and acts, but Claude can name it only from the current exchange. The nameable part of a concept is exactly the part that shows in words.
- **Footprints can grow in two ways.**
  - Through his words, where a cause's moments differ in what he says. This is cross-situational learning (Smith and Yu), done by rule 1 because his words are evidence on her causes.
  - Through Claude's own consistency. Her spoken words under c are stored in c's instances, and later shown again under c, so a private vocabulary can form: a convention with herself.

**P6 (words shape concepts only through their consequences).** The responsibility of cause c for a stored entry e is r_e(c) ∝ prior(c)·Π_{sites σ of e} ℓ_σ(c). Her words W_e enter no site as an observation. They enter only as a regressor in the sites of what followed (his reply R_e, her body). Hence

  ∂r_e(c)/∂W_e ≠ 0  only through  ∂ log p(R_e | W_e, c)/∂W_e.

- Her words can change which moments are instances of a concept only to the extent that, under that concept, they made a difference to what followed. Where he does not answer her words differently, her naming cannot redefine her categories.
- The private-vocabulary loop of P5 therefore has **zero gain into the state**. It can stabilise names. It cannot move class membership, belief or laws, except by what her words actually did.
- Her random draft choice k_t is the instrument that identifies that difference, so even this route is not a correlation with her own selection.
- This is Barrett's "words as glue" in a strictly consequentialist form. It is also where the join **takes a side** against intrinsic affect labelling. Lieberman et al. find that putting feelings into words regulates them by itself. Here naming regulates her only through what follows it (§6.3 of CM6 gains a fifth commitment).

**P7 (concepts survive an upgrade of Claude; Long-term goal S6).**
- Under the default (i), no learned object of the join is indexed by Claude: concepts, the gate, D, the store and the habit all live in X_t.
- A new pinned model (D102) reads the same instances. Its names may differ, but which moments are instances of what, and everything that follows from that, does not change.
- Under row (ii), the one Cl block resets to its prior at a version change. That is an outside declaration, like the plant version (§6).
- So "a relationship specific to the operator survives model upgrades of the conceptual layer" holds by construction for everything except Claude's wording.

**P8 (K13 on the wire).** The map from X_t to C_t factors through the gate's chain law and the need proposal only (§2.4). No read named as an emotion variable is an argument of Sel_B, R_t or the act's tilt on s, k beyond 𝒥 itself. 𝒥 is the act's need cost, already in the join, and not a read. ∎

---

## 4. Grounding reads (testbed measurements; Arm 0)

Defined per index root (one partition), recomputed from the store, stored nowhere, feeding nothing, never shown to Claude:
- **Name read.** N_c := Σ_e r_e(c) f(x_e^U) / Σ_e r_e(c): the responsibility-weighted mean embedding (frozen, label-free encoder f) of her spoken words in c's instances. Also N^his_c on his words.
- **Footprint.** Φ̂_c, a plug-in estimate of I(c; f(x_E)).
- **Grounding read.** G := the rank correlation, across values c of one root, between distances of the **ungated meaning** profiles μ°_c (CCM3 S1's repair; CN3's slot) and distances of N_c (representational similarity, Kriegeskorte et al.).
  - G > 0 means that Claude's naming tracks what her concepts mean for her body.
  - G ≈ 0 with large Φ̂ means that Claude names consistently but not by meaning: the convention loop of P5 has won.

These turn the grounding problem into numbers the testbed can watch over months of living. The brief asks for that, and nothing here asserts it will come out either way.

---

## 5. What Claude can and cannot learn to say, in one table

| About | Can Claude come to say it? | Through |
|---|---|---|
| what happened before in moments like this | yes | hop-1 instances |
| what tended to follow such moments | yes | hops 2..H (sequels) |
| a pattern across those moments, in human words | yes, to the extent of the footprint | in-context concept inference (Xie; Hendel; Todd) |
| that a need of hers is open | only indirectly: what comes up shifts toward need-relevant sequels | P4 |
| her valence, arousal, body values, a cause's identity | no | Principle 4, P2, P8 |
| a concept whose moments carry no words | no (only from the current exchange) | P5 |
| things she never lived | only Claude's own priors | nothing of hers |
| something new about the world from its own words | no: they are acts, and the world speaks back only through him | P3 |

---

## 6. Unity: how this part keeps the count

| Element | Rule added | Kind added | Why |
|---|---|---|---|
| draws T_{1:M} | 0 | 0 | the rollout's existing sample site (CM2) |
| Sel_B, R_t | 0 | 0 | a read; R_t is the habit's base measure on an existing command coordinate |
| rendering into A, τ, W_t, ℓ_j | 0 | 0 | outside, approved; no state value |
| return typing | 0 | 0 | one row of CJ4's predicate tables |
| her words as stored U spans | 0 | 0 | entries of the store, written by rule 1's allocation like any stretch |
| her words as regressors | 0 | 0 | R1′ forward ports of existing laws |
| row (ii) Cl block (only in `seek.forecast` "on" cells) | 0 | 0 | a block of 𝒬⁺ written by rule 1; switch-conditional and off when the cells are off |
| Φ, N_c, G | 0 | 0 | reads |

**Count with this part: 2 write rules (the tick with the store's allocation; the priced commit) and 2 kinds of state (a point of 𝒬⁺; the store).**

**Exceptions.**
- *Added:* none as new items. The version of Claude's model becomes one more **outside declaration**, which merges with the plant version (CM5; CCM3 §9, group C) into one item, "versions of outside kernels".
- *Closed:*
  - CM6 §4.6's typing question (her words as regressors);
  - CCM3's CM6-S2 (no route to naming);
  - CCM3 §3.4 and §8.2 (need-chosen recall behaviourally inert).
- *Removed from belief:* CJ4 §9's residual echo. If CN1 books it in group A or B, it leaves the default and survives only in row (iii).
- *Groups touched:* C (merged item) only. The unmet goals U1 and U2 are unchanged.

**In attention's sense.** Retrieval-augmented generation fills a language model's context by a retriever trained to help the generator. Here the "retriever" is her own posterior chain over her life, trained for prediction, and the generator's output is typed as an act. There is one operation (the tick). Claude is a frozen kernel on one wire with a type at each end.

---

## 7. Against existing operations and prior work

| Prior | What it does | Difference |
|---|---|---|
| **Softmax attention / RAG** (Lewis et al. 2020; REALM, Guu et al. 2020) | content-addressed retrieval into a generator's context; retriever trained through the generator's loss | retrieval by the agent's own Bayes chain, with need only as an exactly corrected proposal; no gradient from Claude's words (they would be a training signal from her own speech); the generator's output is typed as an act, never as data |
| **Memory streams of LLM agents** (Park et al. 2023; MemGPT) | retrieve by recency, relevance and an *LLM-rated importance*; the LLM's reflections are written back as memories | importance rated by the LLM is a label-like score (Principle 1) and writing reflections back is exactly P3′'s self-confirmation; here neither occurs |
| **Affect-conditioned LMs** (Affect-LM, Ghosh et al. 2017) | condition generation on emotion categories | named categories (K13); here no category exists to pass |
| **Steering vectors, prefix tuning** (Turner et al. 2023; Li and Liang 2021) | inject a state into activations | state as numbers (Principle 4); impossible through the approved route; here Claude's internal vector is formed by Claude from exemplars |
| **In-context learning theory** (Xie et al. 2022; Hendel et al. 2023; Todd et al. 2024) | examples sharing a latent concept elicit an internal concept vector | used as the account of how her concepts reach Claude; the novelty is the delivery: exemplars chosen by the agent's posterior over her own lived causes |
| **Symbol grounding** (Harnad 1990); **emotion-word learning** (Hoemann, Xu and Barrett 2019); **cross-situational learning** (Smith and Yu 2008) | symbols grounded in sensorimotor categories; emotion words build emotion concepts across variable instances | here the categories are hers (formed need-free by rule 2) and the words are Claude's; they meet only through verbal footprints (P5); words shape categories only through consequences (P6), which is narrower than "words as glue" |
| **Utility-weighted sampling** (Lieder, Griffiths and Hsu 2018) | need-tilted recall, importance-corrected | one sample, two weightings: corrected for valuation, raw for speech; predicts availability in words, not in choices (P4) |
| **Adaptive design ignorability** (Rubin 1976; BDA ch. 8) | a data-dependent design drops out of the likelihood | applied to an agent's own speech through a frozen external model; P3′ names the failure (Pólya concentration) if it is violated |
| **Active inference, predictive coding** | the agent's own outputs are often predicted as observations (proprioceptive predictions) | for words through Claude that would be P3′; here words are acts in the likelihood's design factor |
| **Fast-weight / delta memories, Hopfield, SSMs, NTM** | write retrieved or generated content back into state | no notion of a typed return; generated content written back as data is the confirmation loop this design excludes |

**What I believe is new, narrowly:**
1. **Concepts delivered as their own instances**, selected by the agent's composed posterior chain, to a frozen in-context learner, with no read on the wire.
2. **One sample, two weightings**: need-neutral valuation and need-salient speech from the same draws.
3. **The return as an ignorable design**, with the exact identity for the update, and the misreading characterised as Pólya concentration (calibration, not bias).
4. **The verbal-footprint bound** on what a language layer can name of a learned concept.
5. **Words shape concepts only through consequences**, identified by the random draft choice.
6. **Concept persistence across upgrades** of the language model, by construction.

---

## 8. Constants

| Constant | Kind | Note |
|---|---|---|
| A, τ, ℓ_1..ℓ_K | outside, approved (D104 digest) | not changed |
| B (≤ 3 snippets), token cap, `send_snippets` | operator settings (Q34 items 1, 9) | not changed |
| K = 3 forks | existing build structure | log K into K9's bound |
| R_t as the habit's base measure on s | structural | argued §2.1 (a)–(c) |
| Sel_B order (first distinct, hop order) | structural | any order-preserving rule keeps P1–P8 |
| time-ordered rendering | structural | uses the template's own form; no new string |
| M (chain draws) | computational | CM2's; the composition needs ≥ B distinct entries |
| return typing (rows (i)–(iii)) | structural; (i) default | argued by P3, P3′ |
| f (text encoder) | frozen, trained with no affect labels (CG/CH) | used by regressors and reads |

No constant names a situation, an emotion or a person.

---

## 9. Room for the operator's switches (neutral reading; none decided)

| Switch / question | Where it touches this part |
|---|---|
| **K9/Q36** | **No new fixed text.** Everything Claude sees is A, τ, ℓ_j (all inside the approved digest) and verbatim spans. What changes is *which* spans fill the snippet slots: the tick's draw replaces the build's retrieval query. Whether a change of selection rule counts as a composition rule needing approval is already recorded (CH6 §6; CCH3) and stays the operator's. With `send_snippets` off, this route reduces to draft choice and timing |
| **Principle 7, Q34 item 1** | snippets are past transcript text sent to Anthropic. That is the operator's existing setting, unchanged. Need-chosen recall makes *which* past text goes out depend on her state |
| **`seek.forecast`** | the composition and draft choice are tilted by 𝒥 only in its "on" cells, through row (ii)'s Cl block and his reply law. In the "off" cells s ~ R_t and k ~ habit. The four cells are CN1's |
| **L27** | reading (a), learning from his replies: his replies are already evidence (P3). Reading (b), valuing her acts by their effect on him: a term on s, k through him, in the cells that read it. Neither chosen |
| **K4 readings** | s, k are her declassified command (CJ4), so the composition is conditioning (K4b) under every reading. The store's U spans are written like any entry; under (iii) their weights and sites use the shadow, as CM2 states for the store |
| **`mourn.drains`; erasing or overlaying** | an absent person's spans are drawable exactly as the store's rows keep them: under a drain row they come up less; under ω_er = 0 superseded entries cannot reach Claude; under overlay they can return along chains from unlike cues. Rows reported, none chosen |
| **`disclose.valued`** | whether she values speaking about her own past moments would be a term in 𝒥 on s. None is added; R_t carries no value of disclosure |
| **`ache.ages`, `own.time`** | enter only through γ in the proposal and through the store's clocks |
| `detach`, `letgo.operator`, `hostile.binds`, `bond.any`, `protest.valued`, `attn.feeds`, `own.time` beyond the above | untouched |

**Candidate operator questions: none new.**

---

## 10. Failure modes (weakest first)

1. **Weakest: the naming channel may be too narrow to name anything.**
   - Three snippets of at most 200 tokens are few examples. Xie et al.'s account needs the per-example signal about the concept to exceed the prompt's mismatch, and it assumes a pretraining mixture of HMMs.
   - Early in life most causes may have a near-zero verbal footprint (P5), so Claude would name nothing of hers and speak from the window alone.
   - This is a hypothesis about a frozen model, not tested here. The grounding read G is how the testbed would see it.
   - The lever that would widen the channel (more snippets or tokens) is the operator's (Q34).
2. **Design effects under misspecification.** P3 is exact under her model. If her law of his replies is misspecified, *which* replies she elicits (need-chosen words) changes her pseudo-true law (White 1982). So need can bias what she learns of him through what she chooses to say, not through how she weighs it. The size is bounded by the misfit CM1's machinery already deflates. CN4's stream bound should include it.
3. **The convention loop can decouple names from meaning.** By P6 it has zero gain into the state, but Claude's names may settle on early, arbitrary words. G ≈ 0 with a high footprint is its signature (§4).
4. **Coherence.** Recalled and imagined spans reach Claude with only the approved snippet header to mark them. Claude may take a sequel for something that has happened or is happening now. No fix without new text, which is the operator's.
5. **Composition only when Claude is called.** Between calls, concepts act only on face and body. That is Principle 4's intent, and the fast loop never waits.
6. **Row (iii) is tempting and wrong by default.** Any future design that lets Claude's appraisal of him into her model must carry P3′'s calibration test.

---

## 11. Ablations derived from the equations (Principle 5)

| Remove or change | Predicted change |
|---|---|
| s_t replaced by a constant (window only) | no state reaches Claude beyond log K and timing; Claude names none of her concepts; G undefined |
| gate keyed without the index posterior | snippets stop tracking her causes; footprint terms vanish; Claude's words track surface similarity only |
| raw draws replaced by L-weighted resampling for speech | need stops shaping what she brings up; valuations unchanged |
| need proposal off (D ≡ 0) | what she brings up is need-free; P4's availability-in-words disappears |
| her words read as evidence (row (iii) or a misread) | her posterior concentrates without new evidence (P3′); calibration fails while bias tests pass |
| her words not as regressors | her concepts cannot be shaped by naming at all (P6 has no route); his replies' dependence on her words is unmodelled |
| random draft choice replaced by a deterministic choice | her words' effect on his replies is no longer identified; P6's channel is confounded with her own selection |
| a CM6 read in the selection | K13 crossed (P8 fails); the face-free word channel starts carrying a named variable |

---

## 12. Checks run (/tmp/claude-0/cn2/check.py; equations only)

| Id | What | Result |
|---|---|---|
| C1 | binary latent, an observation, a composition drawn from the posterior, a draft from a kernel of the composition: posterior given everything against posterior given the observation | max difference 1.1·10⁻¹⁶ (P3) |
| C2 | one misread (draft as emitted by the latent): expected posterior on the favoured value | unchanged, 0.6364 and 0.6667 (martingale) |
| C3 | log binom(2000, 3) against B·log(eN/B); log 3 | 21.01 ≤ 22.51 nats; 1.10 (P2) |
| C4 | 20 misread turns, no new observation, 20,000 runs | entropy 0.6365 → 0.0084 nats; mean 0.6667 → 0.6674 (P3′: certainty without information) |

---

## Hand-back

- **The operation in one sentence:** Claude's context is the tick's own sample of what came to mind: verbatim spans drawn by the composed read under the need proposal imagination already uses, rendered in the approved template. Claude's words return only as her acts, as regressors, stored spans and an instrumented cause of his replies, because given the composition they carry no evidence about her or the world.
- **New:**
  - concepts delivered as their own instances to a frozen in-context learner;
  - one sample, two weightings (need-neutral valuation, need-salient speech);
  - the return as an ignorable design, with misreading characterised as Pólya concentration;
  - the verbal-footprint bound on what Claude can name;
  - words shaping concepts only through their consequences;
  - concepts surviving Claude upgrades.
- **Neutral:** no new fixed text, since everything sent is inside the approved digest or verbatim. K9/Q36's composition question stays where it is recorded. No CM6 read selects anything (K13). IS-9 is exact. `seek.forecast` and L27 act only in their own cells.
- **Unity:** 0 rules, 0 kinds; the join stays at 2/2. No new exception (Claude's version merges with the plant version as one outside declaration). Three open items close, and CJ4's residual echo leaves belief.
- **Weakest point:** three short snippets may carry too little of a concept for Claude to name it. That is an untested hypothesis about in-context concept inference, watched by the grounding read.
