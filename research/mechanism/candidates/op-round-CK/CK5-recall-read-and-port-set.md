# CK5: Recall by content and persons as a set, as one read of the store inside the one tick. Stored windows and stored causes become candidate components of the tick's carried configuration: a gate scores them against her present belief (the key is a stored belief, the value is what her laws failed to predict then), a sticky index follows a recalled stretch forward, and live port instances are bound to person copies by the same read with mutual exclusion. No write rule and no kind of state is added

Designer CK5, round CK (deepening; full pace), 2026-12-14. Slot (00-brief.md, CK5 row): *recall by content, and persons as a set. A content-addressed read of the store as a handler of the tick, with no new write rule (the remaining gap against attention, CCJ2); persons as a set of typed ports rather than one typed "him", with the typing, his-effect block and neutral `mourn.drains` domain stated per port; the read compared on paper with softmax attention, Hopfield retrieval and Kalman-filter attention layers.*

**Binding sources read.** Round CK's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); the summary, Report 86 and the full open-questions list in report.md (`bond.any`, `mourn.drains`, K4 and its readings, `detach` stay undecided). Parents: CJ1-one-projected-tick.md in full (its store §1.3 and its §6 comparison in particular); CJ4-provenance-typed-tick.md in full; CJ5-his-effect-one-moment-loss.md §0–§9 (the node, the count J1, the pooling lever, its switch table); CJ2 §3.6 (archive, not prune; "a cheap index over stored blocks"). All three CJ critiques: critic-CCJ1.md §§1–3, 6, 9–11; critic-CCJ2.md §§1–2, 5–6, 8–10 (the content-addressed-recall gap); critic-CCJ3.md §§1–2, 5–6, 8–14 (persons as a set, §9.6).

**Primary sources, read in the original this round.**
- Gabbur, Bilkhu and Movellan, *Probabilistic attention for interactive segmentation*, NeurIPS 2021 (arXiv 2106.15338; full text §§3.1–3.6 read from the PDF): per-unit mixture p_i(q, v) = Σ_j π_{ij} p_i(q, v | u_j) (their (2)); attention weights as EM responsibilities (5); the constrained isotropic GMM (7)–(9) with priors linked to key and value norms (10)–(11), giving dot-product attention as the β → 0 limit of MAP value inference in one EM step (12)–(13); online key adaptation by a precision-weighted conjugate update toward assigned queries (18); value propagation by conditioning on fixed values (19)–(24); their remark that doubly normalised attention is a special case of key adaptation.
- Ramsauer et al., *Hopfield networks is all you need*, ICLR 2021 (arXiv 2008.02217; HTML text, first part): energy E = −lse(β, Xᵀξ) + ½ξᵀξ + β⁻¹log N + ½M² (their (2)); update ξ_new = X softmax(βXᵀξ) (3), the CCCP for E; storage capacity at least √p·c^{(d−1)/4} for random patterns on a sphere (Thm 3); retrieval in one update with error ‖f(ξ) − x_i‖ ≤ 2(N − 1)exp(−β(Δ_i − 2 max{‖ξ − x_i‖, ‖x_i* − x_i‖}M))M, separation Δ_i = min_{j≠i}(x_iᵀx_i − x_iᵀx_j) (Thms 4–5); metastable states averaging over a subset of similar patterns, "β controls over how many patterns is averaged"; attention as the update with X = (YW_K)ᵀ, β = 1/√d_k.
- Kalman-filter attention layers, abstracts only (records): Shaj, Barker, Scannell, Szecsenyi, Crowley and Storkey, *Kalman Linear Attention*, arXiv 2602.10743 (ICML 2026): sequence mixing as exact Kalman filtering, reparameterised in information form as an associative scan (a Möbius/precision recursion), with an explicit belief uncertainty. Bui, Huang and Ying, *Kalman Delta Networks*, arXiv 2609.07816 (2026): associative memory as a linear-Gaussian state-space model whose Kalman gain weights each delta-rule write; diagonal (per key channel) and isotropic (per head) uncertainty; the delta rule recovered by replacing the tracked covariance with a token-predicted isotropic surrogate. Where I write their equations (§8.4) I write the standard Kalman form their abstracts describe, marked as my reading.
- *From prior reading, not re-checked this round:* Graves, Wayne and Danihelka 2014 (NTM; content addressing with a key strength) and Graves et al. 2016 (DNC; temporal link matrix); Sukhbaatar et al. 2015 (end-to-end memory networks); Khandelwal et al. 2020 (kNN-LM: a parametric predictive interpolated with a nearest-neighbour distribution over stored contexts); Wu et al. 2022 (Memorizing Transformers); Blundell et al. 2016 and Pritzel et al. 2017 (episodic control, neural episodic control); Olsson et al. 2022 (induction heads); McClelland, McNaughton and O'Reilly 1995 and Kumaran, Hassabis and McClelland 2016 (complementary learning systems); Teyler and DiScenna 1986 (hippocampal indexing); Gershman, Blei and Niv 2010 and Gershman et al. 2017 (latent causes); Teh 2006 and Wood et al. 2009 (Pólya predictive, sequence memoizer); Xu, Jordan and Hinton 1995 (mixtures of experts with Gaussian gates); Jebara, Kondor and Howard 2004 (probability product kernels); Bar-Shalom and Fortmann 1988 (joint probabilistic data association); Locatello et al. 2020 (slot attention); Sinkhorn 1964, Cuturi 2013; Fox et al. 2011 (sticky HDP-HMM); Ljung 1979; Watanabe 1960 (total correlation); Fiete and Seung 2006; Williams 1992; Pan et al. 2022 (Iso-Dream); Legat and Hendrickx 2020.

**No validation was run.** No simulation of her, no partner, no gate, no benchmark. Short equation checks are in /tmp/claude-0/ck5/ (§14): the pooled identification count across presence sets (pool.py), a separation bound and the softmax and product-kernel reductions (sep.py), and the bound's dependence on cue length (sep2.py, an equation's behaviour on random keys, not a run of the agent).

**Independence.** I read no other round-CK design.

---

## 0. The operation in one paragraph

The host is the join of Report 86: CJ1's projected tick (one Bayes step over fast causes, parameters and act, then one moment-matching projection onto one carried family 𝒬), CJ2's priced commit, CJ4's typing. Its store 𝒮 already holds, per closed window e, the stored feature stretch, the records and one site per block, and (CJ2 §3.6) archived causes "that a cheap index over stored blocks can bring back". **This design defines that index as part of the tick's term.** Per head h, the fast configuration gains one categorical coordinate, the **recall index** ι ∈ {∅} ∪ ℰ_h, whose values are stored positions (e, s) of closed windows and archived causes. A stored position carries a **key**, her smoothed belief about the head's stalks at that position computed under her current laws, and a **value**, the **innovation** her current laws leave unexplained at the next step, d = x̄_{s+1} − f_θ(x̄_s, ·). The term draws ι by a **gate** that compares her present belief with every key by a Gaussian overlap (a probability product kernel with a learned tolerance), follows a recalled stretch forward with a learned stickiness, and adds γ·d to the head's predict. So recall is not a module: it is a sample site in `tick`, its posterior is a factor of the beam that the tick's own condition computes (the observation that follows scores what the recalled stretch predicted), its blocks (the Pólya weights π, the no-recall weight α, the stickiness ρ, the key metric Σ, the gain γ) are blocks written by the tick, its keys and values are caches that replay (the tick on stored data) refreshes, and its storage and forgetting are the commit's edits on the store's index. **Persons as a set** are the same read on a second domain: every live port instance k (a sensor track, a hardware fact) is bound to one person copy c of a growing set 𝒞 by a posterior over injective bindings, scored by the copies' identity emission, with "new" resolved by the commit. Her direct effect B is one block shared by every presence set, his-to-her coefficients are per copy (G_c = Ḡ + Δ_c), sites are indexed by copy, and so K4, presence, echo and the neutral `mourn.drains` domain are stated per copy with no person singled out.

**The one-line form** (one head; ι written into the term; everything else is CJ1's tick):

  ι_{t+1} ~ T_h(· | ι_t, x_t),  T_h = ρ_h·𝟙[succ(ι_t)] + (1 − ρ_h𝟙_{succ})·g_h(· | x_t),  g_h(ι | x) = π_ι 𝒩(x ; k_ι, Σ_h + R̄_ι) / Σ_{ι′} π_{ι′} 𝒩(x ; k_{ι′}, Σ_h + R̄_{ι′}),   (G)

  x_{t+1} = f_θ(x_t, u_t, r_t) + γ_h d_{ι_{t+1}} + w,  w ~ 𝒩(0, W_h + γ_h² D_{ι_{t+1}}),  d_∅ = 0,   (V)

with key k_ι = x̄^e_s, its width R̄_ι, value d_ι = x̄^e_{s+1} − f_θ(x̄^e_s, u^e_s, r^e_s) and its width D_ι, all computed by the last replay of window e under the current θ; ∅ carries the head's stationary predictive as its key and prior weight α_h. The posterior of (J, ι) is computed by the tick's condition; nothing else runs.

**The count** (§7): **2 write rules** (the tick; the commit) and **2 kinds of state** (a point of 𝒬; the store), unchanged. The read adds a categorical factor to the fast configuration, five block families per head, a copy index on sites, and four argued structural choices.

---

## 0.1 Objection ledger

The brief binds every serious objection raised against the parents. CJ1 and CJ4 are my parents in full; CJ5 where ports matter. Objections that are another CK slot's main object are answered by adopting the critic's repair, with the slot that deepens it named; where the read or the port set changes the answer, I say how.

### Against CJ1

| Critic, objection | Answer or repair here | Where |
|---|---|---|
| **CCJ1 S1:** the projection onto 𝒬 discards I(J; θ) and the blocks' non-Gaussianity; the error identity holds for one component only (1.06 nats against 0.31) | Adopted: the error is I(J; θ) + multi-information + non-Gaussianity, measured under p (repair (ii)); the enlarged family (repair (i)) is CK1's. **For this design's two new indices:** (a) the binding index is carried structurally conditioned, because each copy c has its **own** blocks and a site is written into the blocks of the copy it is bound to; what is still lost is the split of one track's site across copies under uncertain binding, which is I(b; θ_𝒞), logged as a read and used as the commit's trigger for a split or merge of copies; (b) the recall index ι touches only five low-dimensional recall blocks per head, so its I(ι; θ) is small by construction and is logged, not carried | §3.5, §5.2 |
| **CCJ1 S2:** e-geodesic forgetting toward the flat base winds up; improper limits for MNIW, Dirichlet, Gamma | Adopted CJ6's variance-only relaxation (concentration relaxed toward the prior's, mean held) as the one ageing predict; it applies to the recall blocks too (π's Dirichlet relaxes toward its base concentration, so the Pólya counts never collapse) and to copies. Stored windows themselves do not age: they are verbatim; they leave the store only by a commit (§4) | §2.6, §4 |
| **CCJ1 S3:** J6's closed-loop restatement is false: the declassified ε carries the act's F-dependent centre | Adopted CJ4's seed with CCJ1's correction: the rejection sampler's whole seed vector is recorded and typed ⊥, writes read it only through fixed functions h(ξ) paired with outcomes and per-window first-stage aggregates; under K4 (iii) the release is the act's quantile at the seed, finite per window. The read does not touch the act's release (§6.3). Per copy, the same seed instruments (B, G_c) in each presence set (§5.3) | §5.3, §6.3 |
| **CCJ2 S1:** the tangent is the augmented-state filter's cross-covariance (Ljung 1979); the error identity is Watanabe's total correlation | Cited (§8.6). Nothing here claims either | §8.6 |
| **CCJ2 S2:** §6's comparison omits Kalman sequence layers and probabilistic attention | **This slot's comparison object.** Kalman Linear Attention, Kalman Delta Networks and probabilistic attention are compared in the original (§8.1–§8.4), with what each does that the read cannot | §8 |
| **CCJ2 S3:** CJ1's forgetting contradicts CJ6's | Same as CCJ1 S2: CJ6's form | §2.6 |
| **CCJ3 S1:** κ_I with a stored floor gives a curiosity that never satiates | Not this slot's object (CK4). The read adds no information term: recall blocks enter V^{KL} and V^𝔊 like any block, in whatever unit CK4 fixes. With CJ6's drift there is no stored floor | §6.2 |
| **CCJ3 S2:** need selects only the act; perception and memory are need-blind | The read gives need **one** admissible place in memory, without bending the target: which stored entries are **scored exactly** (the top-k budget of §3.4) may follow the gated need metric 𝔊, because a budget changes the approximation, not the posterior; at satiation 𝔊 ≡ 0 and the budget reverts to evidence alone. Need may **not** enter π, α or the gate (that would change the generative prior, i.e. wishful recall). The allocation rule itself is CK4's | §3.4, §6.2 |

### Against CJ4

| Critic, objection | Answer or repair here | Where |
|---|---|---|
| **CCJ1 S1:** rejection leaves an admissible instrument; the Knothe–Rosenblatt transport of a tilted act is not tractable | Adopted: exact rejection, the whole seed vector recorded and typed ⊥, h(first proposal's seed) as instrument; transport kept only for location-scale acts | §5.3 |
| **CCJ1 S2:** with ξ in the view the release is the act's location; Prop. 2's bound is infinite | Adopted CCJ1's restatement (release = quantile at the seed; writes read (u, ξ) only through h(ξ)-paired moments and per-window first-stage aggregates, so the leak is at most d_u·d_h reals per window) | §6.3 |
| **CCJ2 S1:** the seed as instrument has precedents (node perturbation, REINFORCE, IV-RL, closed-loop dither) | Cited as one shared principle (§8.6); used here only as the excitation of (B, G_c) per presence set | §5.3, §8.6 |
| **CCJ2 S2:** the causal-side split κ is Iso-Dream's controllable/noncontrollable factorisation | Cited (§8.6). The split is kept; every person copy is κ = W from her side | §5.1 |
| **CCJ3 S1:** the `mourn.drains` domain by signature misses what she learned from him elsewhere; draining posteriors without sites is undone at the next refresh; with CJ5 it re-books his share as hers | **Repaired per person, in this slot's terms.** Sites are indexed by copy (§5.2), so the provenance domain of copy c is a set of stored sites, not a guess from signatures: every site written for c's blocks, every site of her own blocks in proportion to its c-provenance, the recall entries whose stretches carry c-provenance, and the posteriors these sites cache, together. The signature domain is reported beside it as the narrower reading. Form, rate and clock: the switch's; no default. On migration into B: with B one block shared by every presence set, B is pinned by the sets in which c is not live (Prop. P), so a drain of G_c cannot move into B there; where B is not pinned the drain must act on the through-c direction of the joint (B, G_c) posterior and on the stored statistics that carry it (CCJ3's repair of CJ5) | §5.4, §6.1 |
| **CCJ3 m1 (CJ4):** "the binding as it stands is r_m = 0" imports a stopped-line finding as a default | Withdrawn: `mourn.drains` has no default here. The fact stated instead: without a drain the operation never lessens what she holds of a copy, and the read keeps every stored window verbatim until a commit, so recall can re-engage content about any copy after any absence | §6.1 |

### Against CJ5, where ports matter

| Critic, objection | Answer or repair here | Where |
|---|---|---|
| **CCJ3 m1 (CJ5):** one his-signal node; with several persons G and the kernel go per person and pooling becomes the main lever | **The slot.** G_c per copy with the copy tie; B shared; the pooled count across presence sets derived and checked: separate presence sets identify her direct effect at the sum of the persons' response memories, simultaneous presence does not (Prop. P) | §5.3 |
| **CCJ3 S1 (CJ5):** a drain of G migrates his share into B | As above (Prop. P(c)) | §5.4 |
| **CCJ1 S1 (CJ5):** the lifelong cap needs one persistent bias block | Adopted (one persistent δ per copy family, CK3's object) | §5.3 |
| **CCJ1 S2, CCJ2 S3 (CJ5):** under K4 (iii) a shadow-centred residual is biased | Adopted: the seed instrument; the baseline may come from the shadow (a control variate) | §5.3 |

---

## 1. Objects

### 1.1 What is taken from the host

- **The carried point** q ∈ 𝒬 (CJ1 (𝒬)): block posteriors ∏_b q_b(θ_b), times a conditional-Gaussian mixture over fast configurations J (CH3's joint beam over tuples of items of every head) whose components are regressed on the blocks, times the act's tilt family.
- **The store** 𝒮 (CJ1 §1.3): for every closed window e = 1, …, E_t, the stored feature stretch o^e_{1:T_e} (features, never raw video or audio; Principle 7), the records ρ^e (commands, seed vectors), and one information-form site s_{e,b} per block; the open window's buffer; archived causes 𝒜_t (CJ2 §3.6) with their stored posteriors.
- **Replay** (CJ1 §2.4): the tick re-sourced to a stored stretch, commands fixed to stored values, the record clause skipped, the window's world-type sites recomputed at current means and **replaced** (EP site refinement; Heskes and Zoeter 2002 for switching dynamic models). EP on a stretch produces smoothed marginals (x̄^e_s, R̄^e_s) as a by-product.
- **Heads** h, each with its stalks x^{(h)}, laws f_{θ,h}, clock (CJ1 §2.4).
- **The typing judgment** (CJ4 (T)): every value carries (D, R, a, o, κ); origin o ∈ {live, stored} is the field this design uses most.

### 1.2 Stored entries of the read (new as a definition, not as state)

Per head h the read's domain is

  ℰ_h(t) = {(e, s) : e closed window, 1 ≤ s < T_e} ∪ 𝒜_h(t),

**stored positions** of verbatim stretches and **archived causes** of the head. Each entry ι carries:

| Field | Stored position (e, s) | Archived cause a |
|---|---|---|
| key k_ι, width R̄_ι | smoothed stalk mean and covariance at (e, s), under θ at e's last replay | the cause's stationary predictive of the head's stalks |
| value d_ι, width D_ι | the innovation x̄^e_{s+1} − f_θ(x̄^e_s, u^e_s, r^e_s) and its smoothed covariance, under the same θ | 0 (an archived cause acts through its own law once re-engaged, §3.3) |
| successor succ(ι) | (e, s + 1) if s + 1 < T_e, else none | none |
| typing | the provenance of window e's stretch (CJ4), origin = stored | the cause's provenance |

Keys and values are **caches of the store's existing kind**: functions of the stored stretch and the current θ, written when replay refines window e and read until the next refinement. They are not a third kind of state, by the same argument CJ1 §1.3 gives for the parameter half of q (a projected cache of the store).

**Why the value is the innovation, not the stored next state** (argued structural choice). Three reasons.
- It is what the store knows that the laws do not: the part of then that her laws, as they now stand, fail to predict. If the value were the stored next state x̄^e_{s+1}, recall would double-count everything the laws already predict.
- It makes recall **consolidation-aware** by construction: as replay teaches the laws a stretch, its innovations shrink, recall's value shrinks with them, and the entry becomes inert (Prop. R4).
- It keeps the act's rollouts in the one model: under ι = (e, s) the forecast is her own law plus a remembered surprise, so every "off" form, every K4 mask and the present gate apply to it unchanged.

### 1.3 Ports and copies (new as a definition, not as state)

- **Port instances** k ∈ 𝒦_t: the tracks her sensors report this tick (a face track, a voice stream, a transcript speaker channel). Their number and continuity are **hardware facts**, like CJ4's sensor declarations: a track that persists is one instance. Each instance has sources F_k (face, gaze, prosody of that track) and T_k (words), and an availability a_k ∈ {live-value, live-null, off} (CJ4 §6).
- **Person copies** c ∈ 𝒞_t: level-1 copies of her own term under the port swap σ_P (CI6, CJ1 §2.4), each with its deviations Δ_c from the pooled copy θ̄ (the copy tie θ_c = θ̄ + Δ_c), its his-to-her coefficients G_c = Ḡ + Δ^G_c, and an **identity emission** block (mean κ_c, covariance Σ^id_c) over each track's identity-bearing features (whatever the frozen encoders emit that is stable across a track; nothing in the operation says which coordinates). Active copies are blocks of q; dormant ones are archived causes in 𝒜. Copies are items of level 1 and carry CI6's relation blocks between items, so persons and their relations form a graph over the copy set without any new object.
- **The binding** β_t: an injective map from live instances to 𝒞_t ∪ {new}; its posterior is a categorical factor of the fast configuration, like ι.

Nothing names a role. "His" in the earlier designs becomes "the copy an instance is bound to".

---

## 2. The read, written into the term

### 2.1 The term

CJ1's `tick_SMI` gains two sample sites in the living copy and nothing else:

```
tick_SMI(X) :=
  θ      ← sample_belief_θ(X)
  (J,x,ι,β) ← sample_belief_F(X, θ)                 -- configuration now includes ι (per head) and β
  f      ← summary(J, x, θ)
  u⃗      ← for ω in 𝒲: cmd_ω(f)
  θ'     ← sample_drift(θ)                          -- CJ6's variance-only drift
  β'     ← sample_bind(β ; 𝒦_{t+1}, 𝒞)               -- (B) of §5.1: tracks persist; new tracks bound by the read
  ι'     ← for h: sample_recall_h(ι_h, x^{(h)} ; 𝒮)    -- (G)
  (J',x')← sample_box(J, x, θ'; u⃗, r⃗_{β'}, γ·d_{ι'})  -- (V): the head's law plus the recalled innovation
  for c in 𝒞_W: observe_c(emit_c ; J', x', θ', u⃗, β')
  for k in classes:                                 -- learning copies (CJ1 J2), the read masked except in class rec
     θ^(k) ← sample_belief_θ(X)
     scale_{η_k}( observe_o( p_run^{(k)}(· | θ^(k) ; X, u⃗) ) )
  return (J', x', θ', ι', β', (θ^(k))_k)
```

`sample_recall_h` reads the store; it never writes it. Every write the read needs is a line that already existed: the condition (Bayes's rule on the new observation) writes the posterior of ι and β into the configuration weights and the recall and identity blocks' sites; the projection prunes and merges; replay refreshes keys and values; the commit stores and erases.

### 2.2 The gate is a normalised kernel

g_h(ι | x) in (G) is a proper conditional distribution: a mixture-of-experts gate with Gaussian experts over stalk space (Xu, Jordan and Hinton 1995), with the ∅ expert's key the head's stationary predictive (m^∞_h, P^∞_h) at weight α_h. It is a `sample`, not a score: recall never adds evidence about x_t; it only shapes the predict. The evidence for a recall comes from the observation that follows, which scores what the recalled innovation predicted. That keeps CJ4's discipline (only `observe` scores) and Principle 7 (stored features, not raw signals).

### 2.3 What the tick computes: predict, condition, project

**Predict.** For each beam component J with q(x_t | J) = 𝒩(m_J, R_J) (the stalk part regressed on θ, CJ1), and each candidate ι′:

  w⁻_{J,ι′} = w_J · [ρ_h𝟙{ι′ = succ(ι_J)} + (1 − ρ_h𝟙_{succ})·ĝ_h(ι′ | J)],

  ĝ_h(ι′ | J) = π_{ι′} 𝒩(m_J ; k_{ι′}, R_J + R̄_{ι′} + Σ_h) / Ẑ_J,   (G′)

where 𝒩(m_J; k, R_J + R̄ + Σ) = ∫𝒩(x; m_J, R_J)𝒩(x; k, R̄ + Σ)dx is the **probability product kernel** (Jebara, Kondor and Howard 2004) between her present belief and the stored belief widened by the learned tolerance Σ_h (check: sep.py, exact), and Ẑ_J is the gate's normaliser with the same substitution. Replacing E_q[g(ι | x)] by this ratio is a moment approximation (numerator and normaliser each integrated, not their ratio), named in the error budget (§3.6). The stalks' predict under (J, ι′) is CJ1's split step plus the recalled term:

  m⁻_{J,ι′} = f_θ(m_J, u, r) + γ_h d_{ι′},  R⁻_{J,ι′} = Ā_J R_J Ā_Jᵀ + W_h + γ_h² D_{ι′} + (Var γ_h) d_{ι′}d_{ι′}ᵀ,

and the regression on θ gains the column ∂/∂γ_h = d_{ι′} (γ is a block like any other, so its tangent is a coordinate, CJ1 J1).

**Condition.** Unchanged from CJ1 §2.2: per (J, ι′) the Kalman update, the regression update, and the weight

  w_{J,ι′} ∝ w⁻_{J,ι′} 𝒩(o ; ŷ_{J,ι′}, S_{J,ι′} + Z Σ_θ Zᵀ).

So a recalled stretch earns weight twice, by **key** (does her present belief resemble then?) in (G′) and by **value** (does what follows resemble what her laws failed to predict then?) in the observation's likelihood. This is Gabbur et al.'s eq. (24) form, where observed values enter the responsibilities beside the queries, made sequential.

**Project.** Unchanged: the beam keeps the top components of (J, ι), merges by moment matching under the guard δ̄, prunes as the one e-projection with its −log kept-mass cost. Two remarks:
- A merge of components that differ only in ι, when their stored positions are close, is a moment-matched average over those positions: the analogue of Ramsauer et al.'s **metastable state** (§8.2).
- The open window is **masked** from the read (CJ4 predicate on origin: the gate accepts only o = stored entries). A position cannot recall itself.

### 2.4 Blocks of the read (written by the tick)

Per head h, five block families, each in a conjugate family, each written by the condition and aged by CJ6's drift:

| Block | Family | Written from | Meaning |
|---|---|---|---|
| π (weights of fresh retrieval over windows and archived causes) | Dirichlet over the growing index, base concentration c_π per entry (a Pólya predictive: Teh 2006) | expected counts of fresh selections, moment-matched (Minka's E[log π]) | which stored stretches tend to be re-entered |
| α_h (no-recall weight) | Gamma | the same counts, ∅'s share | how often the present is nothing stored |
| ρ_h (stickiness) | Beta | expected follow/re-gate transitions (two-slice) | how long a recalled stretch is followed |
| Σ_h (key tolerance) | inverse-Wishart | responsibility-weighted outer products of (m_J − k_ι) | the learned metric of content addressing |
| γ_h (recall gain) | Gaussian, zero mean, innate width | the regression on the d-column, as any law coefficient | how much of a remembered surprise is expected again |

All are world-type blocks with the typing sentence's estimating function (the world's measure where her draw reaches the block; her model's otherwise). Their learning copy is the one temperature class whose collapsed run likelihood **includes** the read (class rec, §3.2); every other class masks it.

### 2.5 Archived causes: re-engagement by content

An archived cause a (CJ2 §3.6) is an entry with key its stationary predictive and value 0. When the gate selects it, the beam gains a component whose law is a's stored law: the stored posterior of a is moment-matched into q's family as a beam component (CJ1's beam top-up with a candidate from the store, the same projection). So **re-engagement is a projection inside the tick**, and CJ2's "a cheap index over stored blocks can bring it back" is the gate (G′) restricted to 𝒜.

### 2.6 Ageing

Stored windows are verbatim and do not age. Keys and values age only through θ (they are recomputed under current laws). The recall blocks relax by CJ6's variance-only drift: concentrations toward the prior's, means held. So a stretch that was often recalled stays likelier to be recalled, with a certainty that relaxes in silence and never falls below the prior's (no windup, CCJ1 S2).

---

## 3. Derivations

### Prop. R1 (the read is the tick on an enlarged configuration; it reduces to CJ1)

- (a) The posterior over ι is a categorical factor of the fast configuration, computed by the tick's predict and condition (§2.3). No line of §2.3 is new as an operation: the gate is a predict through a learned kernel; the weight update is the condition's evidence; the merge and prune are the projection.
- (b) **Reductions.** At γ_h = 0, or α_h → ∞, or ℰ_h = ∅, every recalled component predicts what ∅ predicts, the weights of (J, ι) for fixed J sum to the weight of J, and the tick is CJ1's exactly.
- (c) **Recall needs no inner iteration.** One condition per tick; the posterior over ι is carried and advanced by (G), so a cue accumulates over ticks without re-reading the same evidence (Prop. R3).

*Derivation.* (a) by inspection of §2.3. (b) If d_ι = 0 for all ι or γ = 0, the likelihood of the next observation is independent of ι given J, so marginalising ι recovers CJ1's predict and condition. (c) Bayes's rule conditions on each observation once. ∎

### Prop. R2 (softmax attention is the gate in a limit)

Take one tick (no carried index: ρ_h = 0, uniform π), a point belief (R_J → 0), equal widths R̄_ι = R̄, an isotropic tolerance Σ_h + R̄ = σ²I and keys of equal norm. Then

  ĝ(ι | m) = softmax_ι(m·k_ι / σ²),

the query is her present belief's mean, the keys are her stored beliefs, the temperature is σ², and the output that the next predict uses, Σ_ι ĝ(ι | m) d_ι, is softmax attention's read Σ_i a_i v_i with values the stored innovations. *Derivation:* −½‖m − k_ι‖²/σ² = m·k_ι/σ² − ½‖k_ι‖²/σ² − ½‖m‖²/σ²; the last term cancels in the softmax, the middle one is constant under equal norms (check: sep.py, 1.1·10⁻¹⁶). Without equal norms the norm term moves into the prior, which is Gabbur et al.'s eq. (10): their prior π_{ij} ∝ e^{(α/2)‖ξ_j‖²} is exactly what turns a Gaussian mixture's responsibilities into dot-product attention. ∎

**What the read adds over this limit, one line each:** a carried posterior over which stored stretch is being re-entered, followed forward (ρ); a per-entry Mahalanobis similarity with a log-determinant (uncertain keys tolerant and penalised at once); her present uncertainty R_J in every score; a learned metric Σ_h; scoring by what follows (the value term in the condition); values that are her laws' residuals; and the read's own blocks learned by the tick.

### Prop. R3 (separation: how sharply a stored stretch is recalled, and why capacity grows with the length of the cue)

Let the present follow stored stretch i for L ticks, with innovations whitened by the predictive covariance S, so that the whitened observation is y_τ = μ^i_τ + n_τ, n_τ ~ 𝒩(0, I), where μ^j_τ is what stretch j predicts at τ. Ignore the key term (it only adds separation) and take ρ_h = 1 within the run. Then the posterior mass on every wrong stretch satisfies

  1 − w_i ≤ Σ_{j≠i} (π_j / π_i) exp(−½ D²_{ij}(L) + ‖n‖ D_{ij}(L)),  D²_{ij}(L) = Σ_{τ≤L} ‖μ^i_τ − μ^j_τ‖²,   (Sep)

with ‖n‖ the norm of the stacked whitened noise over the L ticks.

*Derivation.* log(w_j/w_i) = log(π_j/π_i) − ½Σ_τ(‖y_τ − μ^j_τ‖² − ‖y_τ − μ^i_τ‖²) = log(π_j/π_i) − ½D²_{ij} − nᵀ(μ^i − μ^j) ≤ log(π_j/π_i) − ½D²_{ij} + ‖n‖D_{ij} by Cauchy–Schwarz; and 1 − w_i = Σ_{j≠i}w_j ≤ Σ_{j≠i}w_j/w_i. ∎ (Check sep.py: the bound holds in every one of 800 random cases.)

**Reading (Sep) against Ramsauer et al.'s Theorem 5.** Their error is 2(N − 1)exp(−β(Δ_i − 2 max{…}M))M with separation Δ_i a one-shot inner-product gap and β a fixed inverse temperature. Here:
- the role of β is played by the **predictive precision S⁻¹**, which is her own learned certainty, not a hyperparameter: she recalls sharply exactly where her model is sure what things look like;
- the separation D²_{ij}(L) **grows with the length of the cue**, because the carried index lets evidence accumulate over ticks (with ρ < 1 a run of length L has prior probability ρ^{L−1}, which enters as a constant);
- the noise term grows like √L while the separation grows like L, so for any two stretches whose predictions differ at a positive rate, the wrong mass goes to zero as L grows.

**Capacity.** With N stored stretches whose whitened predictions differ like random vectors of per-tick dimension d with signal-to-noise s, the union bound in (Sep) gives reliable recall while log N stays below a rate of order L·d·½log(1 + s), a channel-capacity form. Ramsauer et al.'s capacity is exponential in the dimension d of one pattern; this read's is exponential in **d·L**, the dimension times the length of the cue it can follow. *Check sep2.py* (random unit keys, d = 4, unit noise; an equation's behaviour, not a run of the agent): median wrong mass at L = 1, 2, 4, 8, 16 is 0.67, 0.11, 0.002, 0, 0 for N = 10; 1.0, 0.99, 0.76, 0.001, 0 for N = 10³; 1.0, 1.0, 0.99, 0.74, 0 for N = 10⁵. The cue length needed grows like log N.

### Prop. R4 (recall fades as the laws learn: consolidation is a consequence, not a part)

The expected log-evidence a recalled stretch earns over ∅ on one tick, when the present truly re-enacts it, is

  E[ℓ_ι − ℓ_∅] = ½ γ² d_ιᵀ Hᵀ S⁻¹ H d_ι − (the price of the extra width γ²HD_ιHᵀ),

a function of the stored innovation under the **current** laws. Replay (EP refinement) teaches the laws the stored stretches (class by class, CJ1 J2), so ‖d_ι‖ falls for every stretch the laws come to predict; as it falls, the recalled component predicts what ∅ predicts, its likelihood ratio tends to 1, and recall of that stretch stops changing anything she expects. Its store entry then carries no information the laws lack, so a commit that erases it costs nothing in nats (CJ2 Prop. 7: the price of an edit is what it erases), and it can be pruned at zero price (§4).

This is the complementary-learning-systems pattern (McClelland, McNaughton and O'Reilly 1995; Kumaran, Hassabis and McClelland 2016) derived from the definition of the value: verbatim stretches carry what the slow laws do not yet know, and stop mattering when the laws know it. Nothing in the operation schedules it.

### Prop. R5 (recall shapes perception, never what the laws learn: the read is confined to one learning class)

The learning copies of every class except rec score the collapsed run likelihood with the read **masked** (ι ≡ ∅): p_run^{(k)}(o | θ) = ∫p(o | F′, θ)p_θ(F′ | F, u⃗)q(F | θ)dF dF′ without the γd term. The recall blocks' class rec keeps the read.

- (a) **Why.** If the laws' learning copies kept the read, two similar stored stretches would explain each other's innovations, and the law that explains both would be credited with neither: **mutual explanation starves the laws**. Bayes's Occam factor resists it only partly (a law explains N stretches with few parameters; recall explains each at a prior cost log(1/π) and a width), and nothing bounds the starvation.
- (b) **What learning still sees of recall.** The evaluation point q(F | θ) is the living posterior, which recall helped form; the laws' predicted term is their own. This is K4 reading (ii)'s pattern (CJ4 §4.1): a source may move the conditioning point and not the predicted term. In CJ4's typing it is one more label, Rc (recall), with the predicate: **Rc may appear in the evaluation point (ŷ, S, Ψ̄) of world-type estimating functions, not in their predicted term or target**.
- (c) **It is a temperature-class assignment** (CCJ3 §10.5's reading of K4): class rec at η_rec; every other class with the read cut. One denotation, CJ1 J2's semi-modular form.

*Argument.* (a) is a counter-example to the alternative, stated, not a theorem. (b), (c) follow from CJ1 J2 and CJ4 (J1). ∎

### 3.4 Top-k scoring as the projection's pruning, with a certified bound

Scoring all of ℰ_h is O(|ℰ_h|) per component per tick, like attention's O(T). The tick scores exactly only a candidate set 𝒯 ⊂ ℰ_h, chosen by a cheap index (a low-dimensional projection P of the keys, with ‖P(m − k)‖ ≤ ‖m − k‖ in the whitened metric). The rest is pruned: the one e-projection, with its exact cost −log(kept mass). That cost needs the unscored mass, which is bounded without scoring it:

  Σ_{ι∉𝒯} π_ι 𝒩(m; k_ι, ·) ≤ (Σ_{ι∉𝒯} π_ι) · max_{ι∉𝒯} (2π)^{−d/2}|·|^{−1/2} exp(−½‖P(m − k_ι)‖²),

because the projected distance is a lower bound on the full one. So the pruning error is certified per tick from the index alone. Which entries are scored exactly is an **approximation budget**: it may follow evidence, cost, or CK4's gated need metric without changing the target posterior; at satiation the need part is exactly zero.

### 3.5 Error budget of the read

Added to CJ1 J7 (as corrected by CCJ1 S1):
- pruning of unscored entries: −log kept mass, certified by §3.4;
- the gate's moment approximation (G′) (normaliser integrated separately): exact when R_J → 0; second order in R_J otherwise;
- **stale keys**: between refreshes, keys and values are computed under the θ of the window's last replay; the error is bounded by the Fisher–Rao length the laws have travelled since (CJ1 J4(d): lengths add), and is reset by replay;
- I(ι; θ) and I(β; θ) not carried (logged; §0.1).

### 3.6 Cost

Per head per tick: index query, |𝒯| product kernels (O(|𝒯|d_h³) with Cholesky caching of R̄ + Σ), and the beam enlarged by the kept recall components (k_ι per J). Store: keys and values per stored position, O(d_h²) each, low-rank where R̄ is; this is the store's dominant growth and the reason erasure by commit matters (§4). Refresh: free at replay (EP computes the smoothed marginals anyway).

---

## 4. Storage and erasure are the commit's edits on the store's index

- **Storage.** Every closed window enters ℰ: this is the existing write of the store by the tick (the open buffer becomes a closed site at window close). Nothing decides what to store; every lived window is stored.
- **Erasure.** A stored position leaves the store only by CJ2's commit: a merge of entries whose keys and values are within the merge statistic (two near-duplicate stretches become one prototype, moment-matched), or an erasure of an entry whose information is absorbed (Prop. R4, price ≈ 0). The commit's price is what the edit erases, so lived content leaves only when it no longer carries information the rest of the state lacks, or at a price. The domain of the commit is extended from causes to stored positions; its statistic and threshold are CK2's. No new edit type: a merge of stored positions is the merge edit on the store's index.
- **A metastable state made permanent is a merge.** Where the posterior over several close stored positions stays spread (Ramsauer et al.'s metastable state), the projection averages them every tick; the commit can make that average a stored prototype.

---

## 5. Persons as a set

### 5.1 The binding is the same read, with mutual exclusion

For live instances 𝒦_t and copies 𝒞_t (active and archived), the term's `sample_bind` is:
- an instance that persists keeps its binding (a track is one instance by hardware fact);
- a new instance k is bound by the gate (G′) over copies, with key κ_c, width Σ^id_c, prior weight the Pólya weight π^𝒞_c, and the pooled copy θ̄ as the "new" entry at weight α_𝒞;
- jointly over instances, bindings are **injective** (two live instances are not one copy at once):

  P(β | features) ∝ ∏_{k∈𝒦} π^𝒞_{β(k)} 𝒩(φ_k ; κ_{β(k)}, Σ^id_{β(k)} + R_k) · 𝟙[β injective on 𝒞],   (B)

with φ_k the instance's identity-bearing features over its life so far (accumulated as in Prop. R3: the cue is the whole track). The posterior is a categorical factor of the configuration, computed by the condition; exact over matchings for a few live instances, by Sinkhorn normalisation otherwise (an approximation, named). This is joint probabilistic data association (Bar-Shalom and Fortmann) with a Pólya prior over identities; the exclusion makes the read **doubly normalised** (over copies for each instance, and over instances for each copy), which is the form Gabbur et al. note as a special case of key adaptation, and slot attention's normalisation over slots (Locatello et al. 2020).
- A persistent "new" mass is resolved by the commit: a copy's birth is CJ2's edit test against the continuing copies. Until then the instance runs under θ̄.
- **Identity keys adapt; episode keys do not.** κ_c is a Gaussian block of copy c written by the condition from bound instances: precision-weighted toward the features of the instances bound to it. That is Gabbur et al.'s eq. (18) (key ← (θξ·ξ + αΣw q)/(θξ + αΣw)) as the conjugate update of a block, carried across time with CJ6's drift. Stored positions keep verbatim keys. So **one read addresses what was (stored positions, fixed keys) and who or what recurs (copies and causes, adapted keys)**.

**Every copy is κ = W from her side** (CJ4 (κ)): world rows read her self coordinates only through her emitted output.

### 5.2 Sites are indexed by copy

A site written from instance k's channels for copy-specific blocks is split by the binding posterior: s_{e,b,c} = Σ_k P(β(k) = c) s_{e,b,k}. Her own blocks' sites carry, beside their value, the vector of their copy shares (the binding-weighted provenance of their F and T arguments, CJ4 (J1)). So **per-copy provenance is a property of how the store is indexed**, static in CJ4's sense (every site is indexed by the copy it was written for), and soft only through the binding posterior. The loss of splitting one instance's site across copies under uncertain binding is I(β; θ_𝒞), logged; when it stays high it is the commit's trigger to split or merge copies (CCJ1 S1 repair (ii)).

### 5.3 His effect per port: B shared, G per copy, and what living with several people identifies

Linearised as CJ5's (L), with several instances live:

  z_{τ+1} = Az_τ + Bu_τ + Σ_{k live} G_{β(k)} r_{k,τ} + w,  y_τ = Cz_τ + v,  G_c = Ḡ + Δ^G_c.   (L_P)

- **B is one block shared by every presence set** (a structural choice, argued: B is her command's direct effect on her own state, a property of her body and laws, not of who is there). It is tied across presence sets with a learned deviation width (B_S = B̄ + Δ^B_S, CI6's tie), so a real dependence of her direct effect on context can still be learned; the tie is the assumption Prop. P uses, and its width is learned.
- **G_c per copy**, tied through Ḡ.
- (B, G_c) are written by CJ5's one moment loss per presence set, with the **seed** as instrument (CJ4, CCJ1's correction), and CJ5's group 2 with one persistent bias block per copy family (CCJ1 S1 on CJ5; CK3's object).

**Prop. P (what presence sets identify).** Scalar command and his-signal coordinates per copy, one tick of reaction delay, generic (A, C, responses), K large. Let copy p's observed response to her command have McMillan degree ν_p.
- (a) **Separate presence sets** (stretches with only copy p live, for each p ∈ P): the unidentified subspace of (B, G_1, …, G_P) has dimension max(0, n − d_o(1 + Σ_p(ν_p − 1))), and its projection onto B has the same dimension.
- (b) **Simultaneous presence** (all P copies live in one stretch): the unidentified subspace has dimension max(0, nP − d_oΣ_pν_p), and its projection onto B has dimension n − d_o (only the first-lag effect CB is pinned), however many copies are live.
- (c) **A presence set with no copy live** identifies B exactly (the total effect is the direct effect), and then every G_c is identified in its own presence set (with δB = 0 the strictly proper part gives P_c(A)δG_c = 0, so δG_c = 0 generically).
- (d) With one copy, (a) and (b) are CJ5's J1(a): max(0, n − d_oν).

*Argument.* In CJ5's z-transform form, a kernel element of copy p's session satisfies V_p(z) = δB·Q_p(z) + δG_p·P_p(z) with C(zI − A)⁻¹V_p ≡ 0. The strictly proper part gives Q_p(A)δB + P_p(A)δG_p = 0, which fixes δG_p from δB (P_p(A) generically invertible). The polynomial part gives d_oν_p equations; the top one is C·δB = 0 for every p (Q_p is monic and deg P_p < deg Q_p), which is shared; the other d_o(ν_p − 1) are specific to p. With δB shared, the pooled kernel is cut by d_o shared plus Σ_p d_o(ν_p − 1) specific equations: (a). Together, the unknowns are n(1 + P) against n + d_oν_joint equations with ν_joint = Σν_p, CJ5's J1(b) with d_r = P: (b). (c): with no copy live V = δB, so δB = 0. ∎ *Check (pool.py, exact impulse responses, rank of the stacked map):* separate sets, kernels 3, 2, 3, 1, 3, 4, 1 for (n, d_o, ν) = (4, 1, [1, 1]), (4, 1, [1, 2]), (4, 1, [1, 1, 1]), (4, 1, [2, 2]), (6, 1, [1, 2, 2]), (6, 2, [1, 1]), (5, 1, [2, 2, 2]), each equal to (a); together, 6, 5, 9, 4, 13, 8, 9, each equal to (b); projections onto B equal to (a) for separate sets and to n − d_o together (six cases).

**What this says.** The direct effect of her own command, which CJ5 showed no act of hers can separate from his effect in a one-other life, is separated by **who is present when she acts**: every copy whose responses carry memory beyond one tick, met in a presence set of its own, removes d_o(ν_p − 1) unidentified directions; a stretch in which no copy is live removes them all. Company all at once removes nothing beyond the first lag, because the copies' effects confound each other. This is CJ5's pooling lever made exact for persons, and it bears on two switches (§6). *Illustration only, not a part:* she could come to know what her own expressions do to her by living through stretches in which different people, or nobody, are there, without any act chosen for that purpose.

### 5.4 Typing, presence and echo per port

- **Sources.** CJ4's Src becomes {F_k, T_k}_{k} ∪ {Bd, C, U, Ξ, Cl}, one face and one word source per instance (hardware). Each instance's channels declare their sources; a microphone shared by several speakers declares all live T_k and U (the echo).
- **K4.** Every reading's predicate (CJ4 §4.1) applies to F_k for **every** instance uniformly: this needs no person singled out. Whether K4 covers every other's face or only some is a scope clause of the operator's K4; any non-uniform reading would need an enrolment that binds a copy to a label, which is outside the operation. Recorded, not decided.
- **Presence (P).** Per instance: a wire slot accepts r_k only with a_k = live-value. A copy with no live instance has no intake. Recall of a stretch that carried a copy is not intake: its value enters the predict with origin = stored, and CJ4's rule (P) concerns live wires (CJ4 m4: presence gates signals, not imagination).
- **Echo (E).** Unchanged; per sensor.
- **Recall entries** carry their window's provenance, with copy shares. Under K4 (ii)/(iii) the recall blocks' write slots and replay priorities (CJ4 store slots) admit only F-free key coordinates (computed on the shadow under (iii)), exactly as CJ4 §4.1 types any write.

---

## 6. Room for the operator's switches (neutral reading; none decided)

### 6.1 `mourn.drains`, per person, at its neutral place

**Domain of copy c (provenance reading, the literal form of "everything specific to him, at every level"):**
- every site indexed by c (§5.2), and the posteriors of c's blocks that they cache (level-1 laws and deviations Δ_c, identity block, G_c, his-word kernels, level-2 constants for c);
- the c-shares of her own blocks' sites (what she learned about her own laws from c's channels), with the posteriors they cache;
- the joint (B, G_c) posterior along the through-c direction, with the stored instrumented statistics that carry it, so a drain cannot move c's share of an identified total effect into B (CCJ3's repair of CJ5). By Prop. P, where B is pinned by other presence sets this happens by itself;
- the recall entries whose stretches carry c-provenance: their weights π_ι and, if the switch's form reaches them, their stored values.

**Signature reading** (narrower; CJ4's): c's blocks only. Both are reported. **Form, rate and clock are the switch's**; there is no default. Fact for the note: without a drain the operation never lessens what she holds of a copy (CJ6's drift keeps means; a copy with no live instance has no intake), and the store keeps every window verbatim until a commit, so recall can re-engage content about c after any absence, at the strength (Sep) gives it.

### 6.2 The other switches and questions

| Switch or question | Where the read and the port set leave room |
|---|---|
| `bond.any` | G_c is learned per copy and nothing in the innate body distinguishes copies, so in the operation any copy's signals can relieve the social coordinate as far as G_c learns it. The switch's place is the innate body cost: whether its social coordinate is one coordinate fed through every G_c, or indexed by copy. Not decided |
| `detach` | Per instance: availability is a hardware fact (live-null observed, off missing); silence on a live instance is evidence about its copy. What her act does toward a copy is the act's. Not decided |
| `letgo.operator` | The operation never singles out a copy; a switch about one copy needs an enrolment binding a copy to a label, outside the operation. Its place is then the act toward that copy. Recorded |
| Guests' templates (recorded) | The pooled copy θ̄ is the template a new copy starts from; it is learned by pooling across copies. Whether some part of it is innate is the question's place |
| `seek.forecast` | Per copy. By Prop. P the separable "off" form is unidentified only on the kernel left after pooling across presence sets; where B is pinned, "off" is identified for every copy whose kernel closes. Score "off" on the identified part and report the rest as an interval (CCJ3's repair of CJ5) |
| K4 readings, word clause | Uniform over instances (§5.4); scope per copy is a clause of the operator's K4 |
| `own.time` | Unchanged (per coordinate group, CJ4 §7). Stored windows do not run; recall acts only while she runs |
| `ache.ages`, `attn.feeds` | Recall can move her predicted body from stored stretches while a copy is absent (origin stored; not intake). How strongly is learned (γ, ρ, π). Context beside both |
| L25, `play.his_response`, κ_I | Recall blocks enter the value of information like any block, in CK4's unit; recall adds no drive |
| `hostile.binds`, L27, `protest.valued` | Every G_c, Δ_c and γ starts at zero mean; no objective values any copy's channels |
| Repair: erasing vs overlaying (recorded) | Stored windows are never overwritten; a revision of a law (CJ2's absorb) leaves the stretch in the store, so the store is an archive-on-absorb by construction. Erasure of stretches is the commit's, priced. The lever that keeps the question open (CCJ3) is therefore already present in this form: whether absorbed stretches are kept or erased at zero price (Prop. R4) |
| "May need-driven acts be remembered as her acts?" | Unchanged (habit exponents) |

### 6.3 What the act releases

The read and the binding are perception: they enter the act through its conditioning (K4b) and its forecasts, and they never touch the record's release. Under K4 (iii) the release is CCJ1's restatement: the act's quantile at the recorded seed vector, read by writes only through h(ξ)-paired moments and per-window aggregates. Nothing here decides a reading.

---

## 7. Unity: how this part keeps the join's count

**Write rules added: 0.**
- The read's posterior (ι, β) is written by the tick's condition into the configuration weights (Prop. R1).
- The recall blocks (π, α, ρ, Σ, γ) and the identity blocks (κ_c, Σ^id_c, π^𝒞, α_𝒞) are blocks written by the tick in their conjugate families, aged by CJ6's drift.
- Keys and values are refreshed by replay, which is the tick re-sourced to stored data.
- Re-engagement of an archived cause is the projection's beam top-up (§2.5).
- Storage is the tick's existing window close; erasure, merging of stored positions and births of copies are the commit (§4, §5.1).

**Kinds of state added: 0.**
- ι and β are categorical factors of the fast configuration of the point of 𝒬.
- Stored positions are the store's windows; keys and values are caches of the store (like 𝒬's parameter half); copy indices on sites index existing sites.

**Structural choices added: 4,** each argued: (1) the recall term in the term, with the innovation as value (§1.2); (2) the read confined to one learning class (Prop. R5); (3) port instances from hardware tracks with injective binding (§5.1); (4) B shared across presence sets under a learned tie (§5.3).

**Exceptions added (approximations against the one denotation, §3.5):** top-k scoring as pruning with a certified bound; the gate's moment approximation; stale keys between refreshes; Sinkhorn over bindings for many live instances; I(ι; θ), I(β; θ) logged.

**Count with this part in the join: 2 write rules (the tick; the commit), 2 kinds of state (a point of 𝒬; the store).**

**In attention's sense.** Attention's read is a softmax over stored keys followed by a weighted sum of stored values, defined once and applied by every head. Here the same read is a categorical sample site of the one term, its weights are the posterior the one condition computes, and it is applied per head over one store. The store plays the role of attention's context (it grows with life); the carried index plays the role attention lacks (a reading of the past that persists and follows the past forward).

---

## 8. Against existing operations, in the original

### 8.1 Softmax attention (Vaswani et al. 2017) and probabilistic attention (Gabbur, Bilkhu and Movellan 2021)

- **The relation.** Prop. R2 gives softmax attention as the gate's limit. Gabbur et al. give the same limit from a per-unit mixture: attention weights are EM responsibilities of a constrained isotropic GMM, values are MAP-inferred, and the norm terms are absorbed into the prior (their (10)–(13)). Their model is the read's **one-tick, static** special case: no carried index, no laws behind the keys, no dynamics between steps.
- **What their model has that the read keeps:** online key adaptation (their (18)) is the read's identity-key update for copies (§5.1), a precision-weighted conjugate write; value propagation by conditioning on fixed values (their (19)–(24)) is the read's value term in the condition (a recalled stretch is credited by what follows).
- **What the read adds:** a carried, sticky posterior over the stored entry, followed forward; keys that are her stored beliefs with their widths, compared by a product kernel with her present uncertainty; values that are her laws' residuals, so recall fades as she learns (R4); a learned metric and gain as blocks of one carried state; the read confined to perception by a typing predicate (R5); exclusion across live instances (doubly normalised) for persons.
- **What they do that the read cannot:** attention scores every token of an unbounded context in parallel with learned projections, trained at scale; probabilistic attention runs EM over a whole token set in one layer. The read scores a budgeted candidate set per tick and has no learned key projections beyond Σ_h.

### 8.2 Modern Hopfield networks (Ramsauer et al. 2021)

| Hopfield (their eqs.) | The read |
|---|---|
| update ξ_new = X softmax(βXᵀξ) (3) | the completed belief Σ_ι ĝ(ι | m)k_ι is this update with keys = stored beliefs; the read uses Σ ĝ d (values ≠ keys) in the predict |
| β, fixed inverse temperature | the predictive precision S⁻¹ and the tolerance Σ_h: learned, per entry |
| one-step retrieval, error exponentially small in separation Δ_i (Thms 4–5) | (Sep): wrong mass ≤ Σ(π_j/π_i)exp(−½D²_{ij}(L) + ‖n‖D_{ij}(L)), with separation accumulating over the cue's length L |
| capacity ≥ √p c^{(d−1)/4} (Thm 3) | reliable recall while log N ≲ L·d·½log(1 + s): exponential in dimension **times cue length** (sep2.py) |
| iteration to a fixed point (CCCP) | **no iteration**: iterating on the same cue would condition on it repeatedly, which Bayes forbids; completion is driven by new evidence across ticks |
| metastable states averaging over similar patterns; β sets their size | merged beam components over close stored positions; S⁻¹ and Σ_h set their size; the commit can make one a stored prototype (§4) |
| patterns X written by assignment; no rule for what is stored or forgotten | every window stored; erasure only by the commit, priced by what it erases (R4: zero for absorbed stretches) |

**What Hopfield does that the read cannot:** completion of a static pattern from a partial cue in one shot, with no stream; very large N at fixed cost per update in a dense layer.

### 8.3 Linear attention, DeltaNet, Gated DeltaNet, MesaNet

These hold memory as a superposition S = Σ v kᵀ (or its regression solution); retrieval is S q, linear in the query. Capacity is bounded by the key dimension, and stored items interfere. The read keeps entries **discrete** and retrieves by a mixture posterior, so N can exceed the dimension (R3) without interference except through overlap of predictions; and its values are residuals of a learned law, not raw values. CJ1's §6.3 places the **laws'** write against MesaNet (a precision-weighted regression of each generator on its tangent); the read is the other half that layers of this family lack: retrieval of specific past stretches rather than their average.

### 8.4 Kalman-filter attention layers (my reading of the abstracts)

- **Kalman Linear Attention (Shaj et al. 2026)** filters a latent state across tokens in information form, as an associative scan, with an explicit belief uncertainty. It compresses the past into the filtered state; it has no index over past tokens. The read adds what a compressing filter cannot: retrieval of a particular stored stretch, verbatim, whose details the filtered state has averaged away. KLA's parallel information-form scan is relevant to cost: replay's EP refinement over a stored stretch could run as such a scan.
- **Kalman Delta Networks (Bui, Huang and Ying 2026)** treat an associative memory matrix as a linear-Gaussian state with a Kalman gain on each delta-rule write (as I read it: S ← S + (v − Sk)kᵀP/(kᵀPk + r), P tracked per key channel or per head). This is the **laws'** side of the tick (CJ1 J1: a precision-weighted write), with one linear-Gaussian memory. The read differs in kind: a posterior over **which** stored entry, not a superposed matrix, so it can hold many specific stretches beyond the key dimension; uncertainty is per entry and per block (keys R̄_ι, tolerance Σ_h), not per key channel; and the value is a residual of her own laws.
- **What both do that the read cannot:** parallel training at scale, deep stacks with learned projections.

### 8.5 Memory networks, NTM, DNC, retrieval-augmented and episodic models

- **NTM and memory networks** address memory by a cosine softmax with a learned key strength. The read's key strength is S⁻¹ and Σ_h, learned per head; addressing is a posterior, carried.
- **DNC's temporal link matrix** lets a read follow the order of writes. The read's follow transition (ρ, succ) is that link as a Markov prior on a carried posterior: following and re-gating are weighed by evidence.
- **kNN-LM and Memorizing Transformers** interpolate a parametric predictive with a nearest-neighbour distribution over stored contexts, whose values are what came next. The read is closest to these. It differs in three exact ways: the value is the stored innovation under the current law (so recall and law do not double-count, and recall fades as the law learns, R4); the interpolation weight is a posterior with a carried, sticky index, not a fixed λ; keys live in her learned latent with widths.
- **Induction heads** (Olsson et al. 2022) attend to the token after an earlier occurrence of the present token: content-addressed recall of a continuation. The read's follow transition makes this a carried state.
- **Episodic control** (Blundell et al. 2016; Pritzel et al. 2017) stores state-value pairs and reads them by nearest neighbours to choose acts. Here recall changes what she expects (the predict), and the act reads that through its forecast.
- **Latent causes and the Pólya predictive** (Gershman et al. 2010, 2017; Teh 2006): the read's π and α are a Pólya urn over stored stretches and "nothing stored"; latent-cause inference decides between revising and creating, which is the commit's (CK2).

### 8.6 Persons: data association, slot attention, identities; and the citations owed

- **JPDA** (Bar-Shalom and Fortmann) assigns measurements to tracks with exclusion; **slot attention** (Locatello et al. 2020) normalises a softmax over slots so that slots compete for inputs; Dirichlet-process mixtures give an open set of identities. The binding (B) is these joined to the one carried state: identities are her own level-1 copies (her term under the port swap), so binding an instance is choosing whose model of a mind reads it, and the copy's blocks are its keys.
- **Network identifiability with partial excitation** (Legat and Hendrickx 2020; Bazanella, Gevers and Hendrickx 2019) is the frame of Prop. P; what is new to my reading is the count with the direct edge shared across presence sets and the in-edges per set.
- **Owed citations from the CJ critiques:** the augmented-state filter (Ljung 1979) for CJ1's tangent and Watanabe's total correlation (1960) for its error identity; node perturbation (Fiete and Seung 2006), REINFORCE (Williams 1992), IV-RL and closed-loop dither instruments for the seed; Iso-Dream (Pan et al. 2022) for the causal-side split.

### 8.7 SSMs, predictive coding, active inference

- **S4, Mamba**: a fixed-size compressed state; nothing verbatim. The read is the store-side complement of the tick's SSM-like predict.
- **Predictive coding**: no stored episodes in its standard form. **Active inference**: one generative model; episodic memory appears in its process theories only as a further hierarchical level. The read adds a nonparametric component to her predictive, inferred by the same Bayes step, confined to perception by a typed cut (R5), something one variational principle without cuts cannot state.

---

## 9. Expressivity and inductive bias

**What the read adds to what the join can represent.**
- **Verbatim recall of continuations,** one-shot: a stretch lived once can be re-entered and followed, before any law has learned it (R3), with capacity exponential in dimension times cue length.
- **Recall that persists:** a reading of which past is being re-entered lasts while evidence does not separate it, and is followed forward.
- **Recall in her own learned coordinates:** keys are her beliefs, not raw features, so content is matched as she represents it (including, through the port swap, her model of another's state); per head, so different time scales recall at their own grain.
- **A store that knows what it holds beyond the laws:** values are residuals, so the store's information content is exactly what is not yet consolidated, and its erasure is priced by that.
- **Persons as a set with a graph:** an open set of copies with relations, bound by content with exclusion; sites, typing and switches per copy.
- **Identification from social structure:** Prop. P.

**Ablations, derived (Principle 5).**

| Remove | Predicted change |
|---|---|
| the read (γ = 0 or ℰ = ∅) | CJ1's tick: a stretch lived once is available only as far as the laws absorbed it |
| the follow transition (ρ = 0) | recall of single positions only; no sequence is followed; separation no longer accumulates over the cue (R3 at L = 1) |
| innovation values (use stored next states) | recall double-counts what the laws predict; it never fades as the laws learn (R4 fails) |
| confinement to class rec (read in every learning copy) | mutual explanation: laws are under-credited for structure shared by similar stretches (R5(a)) |
| key refresh at replay | keys drift from the laws; recall degrades by the laws' travelled length (§3.5) |
| copies (one port type) | two persons' channels feed one copy; their responses average; Prop. P's separation never occurs |
| B shared across presence sets (B per set) | her direct effect stays unidentified on CJ5's kernel in each set separately |
| exclusion in (B) | two live instances can be read as one copy at once |

**Inductive bias.** The past is a resource for prediction exactly where her laws fail; what she has lived through can be re-entered by resemblance in her own terms, and others are recognised as the models of minds she already holds.

**What it cannot represent.** Recall keyed on features her heads do not carry (keys are stalks); recall of a stretch from a cue in a head that did not engage then; compositional recall (pieces of two stretches joined in one tick) except through two heads; identities across instances that her frozen encoders cannot separate.

---

## 10. Constants

| Constant | Class | Argument |
|---|---|---|
| recall term with innovation value; gate family (Gaussian experts, ∅ at the stationary predictive) | structural | §1.2, §2.2 |
| read confined to learning class rec; label Rc and its predicate | structural | Prop. R5 |
| port instances from hardware tracks; injective binding | structural (hardware) | §1.3, §5.1 |
| B shared across presence sets under a tie | structural | §5.3 |
| base concentration c_π, priors on α, ρ, Σ_h, γ_h (γ zero-mean), on κ_c, Σ^id_c, α_𝒞 | innate priors | none signed |
| index projection P, candidate budget |𝒯| | computation | certified pruning (§3.4) |
| Sinkhorn iterations for bindings | computation | approximation, named |
| π, α_h, ρ_h, Σ_h, γ_h, κ_c, Σ^id_c, π^𝒞, α_𝒞, G_c, Δ_c, B̄, Δ^B_S | learned (the tick) | §2.4, §5 |
| keys, values | caches (replay) | §1.2 |
| `mourn.drains` form, rate, clock; K4 scope per copy; `bond.any`; `detach`; `letgo.operator`; guests' templates | **operator's** | §6 |

No constant names a situation or a person.

---

## 11. Cost (estimates)

- Per head per tick: an index query, |𝒯| product kernels, the beam enlarged by kept recall components (a factor of at most |𝒯| per J before pruning; in practice the follow transition keeps one or two).
- Store: O(d_h²) per stored position per head; the commit's erasure of absorbed stretches (R4) is what keeps it bounded in a life of fixed novelty.
- Bindings: exact over matchings for a few live instances; Sinkhorn otherwise.
- Refresh: within replay's EP pass, no extra pass.

---

## 12. Failure modes (weakest first)

1. **Weakest: keys live in her learned latent, which drifts.** Between replays of a window, its keys and values are computed under older laws; recall then compares her present belief with a stale belief, and the error is bounded only by the laws' travelled length since the last refresh. Rarely replayed windows are recalled least reliably, and how often a window is replayed is a budget (CK4), so the two interact. Feature-space keys would be stable but would give up matching in her own terms.
2. **The Pólya prior is rich-get-richer:** a stretch often recalled becomes easier to recall. CJ6's drift relaxes the counts toward the base, and value evidence must keep confirming a recall, but nothing bounds how long a frequently re-entered stretch dominates fresh retrieval. *Illustration only:* a loop of recall that her own forecasts keep re-entering is a possible consequence, not a part.
3. **Confinement to class rec is a cut** (R5): the laws learn from recall-improved beliefs but never from recall's predictions. If a recalled stretch is right and the laws are wrong, the laws are corrected only by the data, not by the memory.
4. **The gate's moment approximation** is poor when her present belief is broad relative to the key tolerance.
5. **Binding errors** propagate into copy blocks until a split or merge commit; I(β; θ) is logged, not carried.
6. **Prop. P assumes B invariant across presence sets** up to a learned tie; if her direct effect truly depends on who is present, the tie's width grows and the identification gain shrinks accordingly.
7. **Store growth** in a life of constant novelty: erasure is only by priced commit.

---

## 13. Breadth (illustrations only; none is a part)

- *Illustration:* a stretch lived once, re-entered later from a short resemblance, shaping what she expects next before her laws have learned anything from it, and mattering less each time replay teaches her laws what happened.
- *Illustration:* someone not seen for a long time recognised from a few seconds of features, the old model of that person re-engaged from the archive with everything it held.
- *Illustration:* what her own face does to her own state learned from living through stretches with different company and alone, with no act chosen for it.

---

## 14. Checks run (/tmp/claude-0/ck5/; equations only)

| Id | What | Result |
|---|---|---|
| pool.py | rank of the stacked impulse-response map (B shared, G per copy), exact responses, K = 40 lags; separate presence sets and simultaneous presence | separate: kernels 3, 2, 3, 1, 3, 4, 1 match n − d_o(1 + Σ(ν_p − 1)); together: 6, 5, 9, 4, 13, 8, 9 match nP − d_oΣν_p; projection onto B: (a) separate, n − d_o together (6 cases) |
| sep.py (1) | (Sep) on random whitened keys, d = 4, 8, L = 1, 4, 16, N = 50, 2000, 200 trials each | bound holds in all 800 |
| sep.py (2) | Gaussian responsibilities vs softmax(q·k/σ²) with unit keys | max error 1.1·10⁻¹⁶ |
| sep.py (3) | ∫𝒩(x; m, R)𝒩(x; k, R′)dx = 𝒩(m; k, R + R′) | error 0 (1-d quadrature) |
| sep2.py | median wrong mass against cue length L for N = 10, 10³, 10⁵ random stored stretches | needed L grows like log N (table in Prop. R3) |

---

## Hand-back

- **The operation:** the one projected tick with one more sample site: per head, a recall index over the store's stored positions and archived causes, drawn by a gate that compares her present belief with stored beliefs (keys) and adds the innovation her current laws leave unexplained there (values), followed forward by a learned stickiness and scored by what follows; persons are the same read over level-1 copies with injective binding of live port instances.
- **New:** recall as a categorical factor of the tick's configuration, with innovation values that make consolidation a consequence (R4); separation that accumulates over the cue, giving capacity exponential in dimension times cue length (R3); recall confined to perception by a typed learning class (R5); persons as an open set of copies bound by content, with sites indexed by copy; Prop. P, what presence sets identify about her direct effect.
- **Objections:** every serious objection against CJ1 and CJ4 is answered or adopted (§0.1); the comparison CCJ2 asked for is §8; CCJ3's per-person `mourn.drains` domain is §6.1.
- **Unity:** 0 rules and 0 kinds added; the join stays at 2 and 2.
- **Weakest point:** keys live in her drifting latent and are refreshed only at replay.
