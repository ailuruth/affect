# CL1: Reads that compose by binding. Her beliefs are coded by their characteristic functions, so the operations of vector-symbolic architectures become operations on beliefs: bundling is mixture, binding is the sum of independent causes (or their joint, with independent frequencies), unbinding by a sure code is translation back, similarity is CK5's product kernel, and cleanup is the gate's posterior. The read becomes a short chain of content-addressed hops inside the one tick. Each hop applies a learned relation to the previous hop's belief and gates the store with it, and the next observation scores the whole chain. No write rule and no kind of state is added.

Designer CL1, round CL (widening; full pace), 2026-12-14. Slot (00-brief.md, CL1 row): *reads that compose. Binding and unbinding as the operation's read and write: reads that compose within a tick (one read's result keys the next), with learned query, key and value maps; what structured content (roles, relations, sequences) it can hold that the join's read cannot; whether it enters the join as a handler of the one tick with no new rule.*

**Binding sources read.**
- Round CL's 00-brief.md.
- problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles.
- constraints.md §1–3 (IS-9: every effect of a need is exactly zero when the present deficit is zero).
- report.md: the summary, Report 87 and the open-questions list.
- The host: CK1-the-join-written-whole.md §§0–2 (skimmed).
- The read this slot extends: CK5-recall-read-and-port-set.md, §§0–3 in full; §§4–14 by heading and where cited.
- The three CK critiques: critic-CCK1.md §§1–2, 7, 9, 11; critic-CCK2.md §§6, 8–10; critic-CCK3.md §§1, 6, 14.

**Primary sources in the field.**
- *Read this round, in the original:*
  - Kent, Frady, Sommer and Olshausen, *Resonator networks outperform optimization methods at solving high-dimensional vector factorization* (arXiv 1906.11684; the companion of Frady et al., Neural Computation 32(12), 2020). Read from the text: the factorization problem; the OP update x̂^(f)[t+1] = sgn(X_f X_fᵀ(ô^(f)[t] ⊙ c)), with ô^(f) the product of the other factors' current estimates; the OLS variant; the reading as heteroassociative Hopfield networks coupled through unbinding ("searching in superposition"); the reading of each step as a bipolarised alternating-least-squares step; no convergence guarantee, with limit cycles and apparently chaotic paths outside a high-fidelity regime; operational capacity growing as a quadratic in N.
  - Frady, Kleyko and Sommer, *A theory of sequence indexing and working memory in recurrent neural networks* (Neural Computation 30, 2018; arXiv 1803.00412; abstract). Sequences are indexed by a recurrent permutation; crosstalk noise limits retrieval; readout is by a linear (Wiener) filter or winner-take-all cleanup; forgetting buffers keep extensive capacity when the forgetting time constant is tuned to the noise and to N.
  - Frady, Kleyko, Kymn, Olshausen and Sommer, *Computing on functions using randomized vector representations* (arXiv 2109.03429; abstract). Fractional power encoding (FPE) is a random base vector raised to real powers. The distribution of its phases sets a kernel, and the resulting vector function architecture (VFA) is kernel machines with random features (Rahimi and Recht 2007).
- *From prior reading, not re-checked this round:*
  - Smolensky, *Tensor product variable binding and the representation of symbolic structures in connectionist systems* (Artificial Intelligence 46, 1990): roles ⊗ fillers summed; unbinding by dual roles; exact when roles are linearly independent.
  - Plate, *Holographic reduced representations* (IEEE TNN 6(3), 1995): binding by circular convolution, which is a Hadamard product in the Fourier domain; approximate unbinding by the involution; cleanup memory; superposition capacity linear in N; fractional powers of a unitary vector as codes for real values and positions.
  - Kanerva, *Hyperdimensional computing* (Cognitive Computation 1, 2009): bind, bundle and permute over quasi-orthogonal random vectors.
  - Gayler 2003 (MAP). Kleyko et al.'s two-part survey (ACM Computing Surveys 2022).
  - Danihelka et al. 2016 (Associative LSTM: complex HRR keys with redundant copies to lower crosstalk).
  - Schlag and Schmidhuber 2018 (*Learning to reason with third-order tensor products*, NeurIPS: multi-step TPR retrieval). Schlag et al. 2019 (TP-Transformer). Schlag, Irie and Schmidhuber 2021 (linear transformers are fast-weight programmers).
  - Sukhbaatar et al. 2015 (end-to-end memory networks, multi-hop: u^{k+1} = u^k + o^k).
  - Graves et al. 2016 (DNC temporal links). Ramsauer et al. 2021 (modern Hopfield). Smola, Gretton, Song and Schölkopf 2007, and Muandet et al. 2017 (kernel mean embeddings). Steinberg and Sompolinsky 2022 (associative memory of structured knowledge).
  - Softmax-resonator variants built on log-sum-exp Hopfield energies (record only).

**No validation was run.** No simulation of her, no partner, no gate, no benchmark. There are four equation checks (§12) in /tmp/claude-0/cl1/checks.py.

**Independence.** I read no other round-CL design.

---

## 0. The operation in one paragraph

The field's claim is that a few algebraic operations on high-dimensional codes compose into structured representations without new machinery:
- **bind** (⊛);
- **bundle** (+);
- **permute or shift**;
- **unbind**;
- **clean up**.

Structured representations include roles and fillers, sequences and relations. The algebra has three properties: its outputs have the same type as its inputs, which is why it composes; it holds products of parts never seen together; and it decodes them by unbinding and cleanup.

This design starts from one observation. **The characteristic-function code of a belief, c_Φ(p) = (E_p e^{iφ_nᵀx})_{n≤N}, takes the join's own operations on beliefs to exactly these VSA operations** (Prop. V1):
- **Mixture is bundling.** c(Σw_ip_i) = Σw_i c(p_i).
- **The sum of independent causes is binding.** With shared frequencies, c(p ∗ r) = c(p) ⊙ c(r).
- **The independent joint over different fields is binding** with independent frequency blocks.
- **Translation by a sure offset** is binding with a unit-modulus phasor, and unbinding is its conjugate.
- **Similarity is CK5's product kernel.** ⟨c(p), c(q)⟩/N → (2π)^{d/2}|Σ|^{1/2}𝒩(m_p; m_q, Σ + R_p + R_q) when the frequencies are drawn from 𝒩(0, Σ⁻¹) (check C1).
- **Cleanup** is the gate's posterior over stored components.

So the join's CG family **already is a VSA up to the choice of coordinates**. What it lacks is the step the field is built for: feeding one read's output, which is a belief, into the next read as its query. **The read here is a chain of H hops inside one tick.**
- Hop j applies a learned relation r_j (an affine query map A_r, δ_r, an offset k_r along the stored stretch, a rebinding of a categorical field, and a value map Γ_r) to the belief returned by hop j − 1.
- It then gates the store with that related belief, using CK5's kernel.
- It returns the stored belief at the chosen entry and offset. That belief keys hop j + 1.
- The predict adds Σ_jΓ_{r_j}d_{ι^j}: each hop's stored innovation through its relation's learned value map.
- The next observation scores the whole tuple (ι^1, …, ι^H). One Bayes step gives every hop's credit; no gradient is passed through the chain.
- The tuple's posterior is a categorical factor of the configuration, computed by the tick's condition and kept by the tick's projection.
- The code supplies a cheap, certified index: each candidate tuple's prior and its unscored mass are computed in code space at O(N) per entry. It also supplies the field's factorizer: the resonator, read as one-pass Fourier marginalisation (Prop. V4). Neither enters the denotation.

**The one-line form** (one head; everything not written is the join's tick):

  r_j ~ ϖ_h,  ι^j ~ T_j(· | ι^j_{t−1}, b^{j−1}) = ρ_j𝟙[succ(ι^j_{t−1})] + (1 − ρ_j𝟙_succ)·g(· | A_{r_j}b^{j−1} + δ_{r_j}),  b^j = β(ι^j ⊕ k_{r_j}),  j = 1..H ~ λ_h,   b⁰ = q_t(x)   (R)

  g(ι | b) = π_ι ∫𝒩(x; k_ι, R̄_ι + Σ_r) b(dx) / Z(b),   x_{t+1} = f_θ(x_t, u_t, r_t) + Σ_{j≤H} Γ_{r_j} d_{ι^j} + w.   (V)

Here:
- β(ι ⊕ k) is the stored smoothed belief k positions after entry ι, within its window;
- b⁰ is her present belief: the configuration mixture's stalk marginal;
- H is drawn from a learned depth law λ_h on {1, …, H_max}.

At H = 1, with the identity relation and Γ = γI, (R)–(V) is CK5's read exactly (Prop. V2). CK5's stickiness is the relation "shift by one".

**The count** (§7): **2 write rules** (the tick; the priced commit) and **2 kinds of state** (a point of the carried family; the store), unchanged. The read adds:
- H_max − 1 more categorical recall coordinates per head;
- one relation index per hop;
- six block families per head;
- one computational constant N with a certified error;
- no named exception to the denotation.

---

## 1. The field, and what it gives the join

### 1.1 The field's operations, and why they compose
In every VSA a code is a vector in a high-dimensional space with quasi-orthogonal random atoms. Four operations act on codes:
- **Bundling** (+) is a superposition. It stays similar to each summand: an OR, a set.
- **Binding** (⊛) is dissimilar to both inputs, preserves distances (⟨a⊛c, b⊛c⟩ = ⟨a, b⟩ for unitary c) and distributes over +: an AND, a role–filler pair.
- **Unbinding** undoes binding, exactly for unitary atoms (Plate's unitary vectors; phasors in FHRR), approximately otherwise.
- **Cleanup** maps a noisy code to the nearest atom of a codebook. It is a Hopfield or nearest-neighbour step, and dense memories make it softmax attention.

Smolensky's tensor product is binding without compression: exact, with dimension multiplied. HRR compresses it by circular convolution, which is a Hadamard product after a Fourier transform.

**Composition is the point.** A structure is bound and bundled once into a code of the same type as its parts. A query is a code built by binding and unbinding other codes. A result can be bound again into the next query. Multi-step retrieval is a chain of unbind–cleanup steps, each keyed by the last: TPR-RNN's chained n ⊗ r → e lookups (Schlag and Schmidhuber 2018), and a resonator's unbinding of the other factors' estimates.

**Three facts from the field this design uses.**
- **(F1) FPE is random-feature kernel computation** (Frady et al. 2022). A real value x is coded as z(x) = (e^{iφ_nx})_n, with the phases φ_n drawn from a spectral law μ. Then ⟨z(x), z(y)⟩/N → ∫e^{iφ(x−y)}dμ(φ) = k(x − y) (Bochner), and binding z(x)⊙z(δ) = z(x + δ) is translation.
- **(F2) The resonator** factorizes a composite s = x^(1)⊙…⊙x^(F) over codebooks X_f. For each factor in turn it unbinds the other factors' current estimates and cleans up: x̂^(f) ← g(X_fX_fᵀ(s ⊙ ⊙_{l≠f}x̂^(l))) (Kent et al. eq. 7). It searches the product of codebooks in superposition, at a cost linear in Σ_fD_f per sweep. It has no convergence guarantee, but converges in a high-fidelity regime whose capacity grows as N² (Kent et al. §6.2).
- **(F3) Sequence indexing.** Position is a power of a permutation or phasor. Shifting a whole sequence by k steps is one binding with the k-th power (Frady, Kleyko and Sommer 2018; Plate 1995). Crosstalk noise, not the operations, limits capacity, and a superposed buffer with forgetting keeps capacity extensive in N.

### 1.2 The bridge: characteristic-function codes of beliefs

**Definition (the code).** Fix N frequency vectors φ_n ∈ ℝ^d, drawn once from 𝒩(0, I) and mapped by a learned metric: φ_n = L_r ξ_n, with L_rL_rᵀ = Σ_r⁻¹. For a belief p over a head's stalks, define

  c_Φ(p) = (E_p e^{iφ_nᵀx})_{n=1..N} ∈ ℂ^N,  so  c_Φ(𝒩(m, R))_n = exp(iφ_nᵀm − ½φ_nᵀRφ_n).

For a categorical field f (a copy, a structural cell, a head), each value v carries a phasor code z_f(v) = (e^{iψ_{f,n}ᵀu_v})_n. Here u_v ∈ ℝ^{d_f} is a learned embedding of the value, and its belief codes the same way. §2.3 says which embedding. The code of a point mass at u is FPE (F1), so FPE is the code of a sure belief.

**Prop. V1 (the join's operations are VSA operations under the code).** For beliefs p, q, r on one field with shared frequencies, and p_f on distinct fields f with independent frequency blocks:
- (a) **Bundling is mixture.** c(Σ_iw_ip_i) = Σ_iw_i c(p_i).
- (b) **Binding is the sum of independent causes.** c(p ∗ r) = c(p) ⊙ c(r), where p ∗ r is the law of X + Y with X ~ p and Y ~ r independent. For r = δ_a this is translation: c(p) ⊙ z(a) = c(p(· − a)). Unbinding by a sure code is exact: c(p) ⊙ z(a)* ⊙ z(a) = c(p).
- (c) **Binding is the independent joint** across fields. With rows of independent blocks, c(⊗_fp_f) = ⊙_f c_f(p_f). Its similarity is the product of field similarities in expectation over the frequency draw.
- (d) **Similarity is the expected kernel.** (1/N)Σ_n c(p)_n c(q)_n* → E_{x~p, y~q}k_Σ(x − y), with k_Σ(v) = e^{−½vᵀΣ⁻¹v}. For Gaussians this is

  E k_Σ(x − y) = |I + Σ⁻¹(R_p + R_q)|^{−1/2} exp(−½(m_p − m_q)ᵀ(Σ + R_p + R_q)⁻¹(m_p − m_q)) = (2π)^{d/2}|Σ|^{1/2}·𝒩(m_p; m_q, Σ + R_p + R_q),

  which is CK5's probability product kernel (G′) up to a factor common to every entry.
- (e) **Uncertain binding blurs.** Binding with an uncertain r multiplies every code entry by |c(r)_n| = e^{−½φ_nᵀR_rφ_n} < 1. Its similarity to the sure result falls by |I + Σ⁻¹R_r|^{−1/2} (check C4: 0.6665 against 0.6667).
- (f) **Finite N.** Every entry of a code has modulus at most 1. So each similarity estimate has error at most √(2 log(2M/δ)/N) uniformly over M scored pairs, with probability 1 − δ (Hoeffding; check C3: largest error 0.037 against a bound of 0.074 at N = 4096 and M = 2000).

*Derivation.* (a) Linearity of expectation. (b) The characteristic function of a sum of independent variables is the product of theirs. (c) The joint characteristic function of independent blocks factorises, and with independent frequency draws the expectation of a product of field terms is the product of their expectations. (d) E_φ e^{iφᵀv − ½φᵀBφ} with φ ~ 𝒩(0, Σ⁻¹) is a Gaussian integral giving |I + Σ⁻¹B|^{−1/2}exp(−½vᵀ(Σ + B)⁻¹v), with B = R_p + R_q, and |I + Σ⁻¹B|^{−1/2} = |Σ|^{1/2}|Σ + B|^{−1/2} (check C1: 0.1278 code, 0.1274 closed form at N = 4·10⁵). (e) is (d) with B = R_r. (f) Hoeffding with a union bound. ∎

**What V1 says, plainly.**
- The join's carried point (a mixture of Gaussians over fields, regressed on blocks) *is* a bundle of bound codes.
- CK5's gate *is* cleanup.
- The join's sum-of-causes structure (a law plus a recalled innovation, (V)) *is* binding.
- So the field's composition can be imported as a statement about beliefs, with no new state.
- The code is a coordinate system for computation. In the limit N → ∞ every expression below is the closed-form Gaussian one, and the denotation never depends on N.

**Prior art for V1.** Each piece is known:
- characteristic functions of sums (classical);
- FPE as random features (Frady et al. 2022);
- mean embeddings of Gaussians in closed form (Muandet et al. 2017);
- HRR's binding as a Fourier-domain product (Plate 1995).

What I have not found stated, and what CCL2 should check: that the *belief* code turns mixture, independent sum, independent joint and expected kernel into VSA's four operations **at once**, so that a CG filter's carried point is a VSA bundle and a mixture-of-experts gate over beliefs is VSA cleanup.

---

## 2. The operation

### 2.1 Objects (nothing new as state)

From the host and CK5 (taken as given):
- the carried point q_t (CK1's 𝒬⁺);
- the store 𝒮 (verbatim stretches, records, sites, archived causes);
- per head h, the stored entries ℰ_h with key belief 𝒩(k_ι, R̄_ι), innovation value d_ι (width D_ι) and successor;
- copies c with deviations Δ_c;
- the binding β of live tracks to copies;
- the typing judgment (CJ4).

Keys and values are store entries written by replay (CCK1 m4's reading).

**Stored belief at an offset.** β(ι ⊕ k) := 𝒩(x̄^e_{s+k}, R̄^e_{s+k}) for ι = (e, s) and 0 ≤ k ≤ K, defined while s + k < T_e. Its value is d_{ι⊕k}. For an archived cause, β(a ⊕ k) is its law's k-step predictive.

**Categorical fields of an entry.** Each entry ι carries its window's fields φ(ι) = (copy set bound during the window, structural cell, head). These come from the record, with provenance. They are already in the store; the design names no new field.

**Relations** r ∈ ℛ_h, a finite learned set (its size is a structural cap |ℛ|_max; unused relations keep their prior weight). Each relation is a tuple of blocks:

| Block | Family | Role |
|---|---|---|
| A_r, δ_r | matrix-normal–inverse-Wishart (MNIW) on [A_r δ_r], prior centred at [I 0] | **query map**: the related belief is A_r b + δ_r. It is affine, so it is closed on Gaussian mixtures |
| k_r | Dirichlet over {0, …, K} | **offset**: which position after the chosen entry is returned (F3's shift) |
| P_r | Dirichlet rows over a categorical field's values, prior centred at the identity | **field rebinding**: which field value the query requires. Through codes this is unbind z_f(v), bind z_f(v′) (V1(b)). Under learned field embeddings it acts as a learned translation of u_v |
| Γ_r | MNIW (matrix gain), prior centred at 0 | **value map**: how much, and which directions, of the hop's stored innovation enter the predict (CCK2's CK5-S3 repair) |
| Σ_r | inverse-Wishart, low rank plus diagonal | **key tolerance**: the learned metric of the hop's content addressing |
| ϖ_h | Dirichlet over ℛ_h | which relations are used |
| λ_h | Dirichlet over {1, …, H_max} | **depth law**: how many hops a tick's read takes |
| ρ_j | Beta | per-hop stickiness: a hop's entry follows its stretch forward between ticks |

Query and key maps are one map: only A_rb + δ_r against k_ι is identified. The key side's freedom is absorbed, as in attention, where only W_QᵀW_K is identified.

### 2.2 The term

CK5's `sample_recall_h` becomes a chain. Nothing else in `tick_SMI` changes.

```
sample_read_h(ι⃗_prev, q_t ; 𝒮):
  H ← sample λ_h
  b ← stalk marginal of q_t                   -- b⁰: her present belief
  for j = 1..H:
    r_j ← sample ϖ_h
    ι^j ← sample T_j(· | ι^j_prev, A_{r_j} b + δ_{r_j}, P_{r_j})   -- (R): follow forward, or gate the store
    b  ← β(ι^j ⊕ k_{r_j})                      -- the hop's result keys the next hop
  return (H, r⃗, ι⃗)
sample_box(...) adds Σ_j Γ_{r_j} d_{ι^j}       -- (V)
```

The gate with field rebinding is

  g(ι | b, r) = π_ι · E_{x~A_rb+δ_r}𝒩(x; k_ι, R̄_ι + Σ_r) · Σ_v P_r(v | v_b) K_f(v, φ_f(ι)) / Z_r(b).   (G_r)

Here v_b is the field value carried by the query belief (for b⁰, the live binding's posterior), and K_f(v, v′) = E k(u_v − u_{v′}) is the field kernel of V1(d) over learned embeddings. With P_r = I and quasi-orthogonal field codes, the field term is "same field value". (G_r) is a `sample`, not a score: only the next `observe` scores (CJ4's discipline).

**Why hop j's query is a stored belief, not a stored value.** Hop j returns β(ι^j ⊕ k): what she believed *then*, k steps on. That has the same type as b⁰, so it can key the next hop, and composition is closed (V1(a): a soft result is a bundle of beliefs, still a belief). The value d (what her laws failed to predict then) is what enters the predict, as in CK5. Keys chain; values add. This is the TPR split between the structure that is navigated (roles) and the content that is read out (fillers).

### 2.3 Field embeddings: rooted at her own term

The categorical field the read rebinds most is the copy. The embedding u_c of copy c is the posterior mean of its deviation Δ_c, taken in the coordinates of her own term. CCK3's CK5-S5 repair is adopted: θ_c = θ_self + Δ̄ + Δ_c.
- **Two copies are similar for the read** when they deviate from her alike.
- **Rebinding a copy (P_r)** asks: "the same content, with someone who differs from me as this one does".
- This keeps Principle 3: persons are compared in her own generative coordinates, never in a borrowed identity space.
- **No new object.** Δ_c already exists. Its code is a function of a block.

For structural cells and heads, the embedding is the one-hot (quasi-orthogonal codes). Rebinding across cells or heads is then a learned stochastic matrix P_r, with no geometry assumed. This is an argued structural choice: there is no lived similarity between structural hypotheses to learn from, so none is imposed.

### 2.4 What the tick computes

**Predict.**
- **Prior over hop tuples.** For each beam component J and each candidate tuple (H, r⃗, ι⃗), the prior weight is λ_h(H) ∏_j ϖ(r_j) T_j(ι^j | …). This is a chain: hop j's gate depends only on hop j − 1's entry and relation.
- **Stalks under a tuple.** Under a tuple the stalks predict f_θ + Σ_jΓ_{r_j}d_{ι^j}, with covariance W + Σ_jΓ_{r_j}D_{ι^j}Γ_{r_j}ᵀ + (Γ-uncertainty terms). The regression on θ gains the columns d_{ι^j} for the Γ blocks (CJ1's tangent).

**Condition.**
- **Tuple weights.** w(J, tuple) ∝ w⁻ · 𝒩(o; ŷ_{J,tuple}, S + ZΣ_θZᵀ): the join's condition, unchanged.
- **Hop credit.** Each hop's credit is its marginal posterior responsibility. It comes from one Bayes step on the observation; it is not propagated back through a computation.

**Project.**
- **Beam.** The tuple space is pruned and merged by the join's projection, with CK4's lumping: unscored tuples become one moment-matched remainder component (CCK3's CK5-S4 repair). Which tuples are scored exactly is an approximation budget, never a prior.
- **Code-space scoring.** The candidate tuples are chosen in code space (§2.5).

**Cost per tick and head.**
- Code-space scoring: O(H_max·|ℛ|·k·N·|ℰ_h|) multiply-adds. Here k is the per-hop beam width carried into the next hop's query.
- Exact Gaussian scoring of the kept tuples: O(|𝒯|·d²).
- At H_max = 1 this is CK5's cost.

### 2.5 The code as a certified index, and the resonator as one-pass marginalisation

**The index.**
- **Prior scoring.** Hop j's unnormalised gate for every stored entry is one inner product ⟨c(A_rb + δ_r) ⊙ field code, c(key_ι) ⊙ z_f(φ_f(ι))⟩. That is one pass over the store at O(N) per entry. The key codes are store entries written by replay.
- **Certified pruning.** By V1(f), an entry whose code score is below 2√(2log(2|ℰ|/δ)/N) may be left out, with its unscored mass certified ≤ (that bound)·Σπ. This replaces CK5 §3.4's projection index. It needs no low-dimensional projection and handles bound fields natively.

**Prop. V4 (the resonator's first step with priors is exact marginalisation in the code limit).** Take a composite observation in additive form, o = Σ_{f≤F}μ^f_{a_f} + ε, ε ~ 𝒩(0, S), with independent categorical priors π_f over codebooks {μ^f_a}. Take frequencies φ_n ~ 𝒩(0, S⁻¹). Then

  p(a_f = a | o) ∝ π_f(a) · lim_{N→∞} Re (1/N) Σ_n e^{iφ_nᵀo} e^{−iφ_nᵀμ^f_a} ∏_{l≠f}(Σ_{a′}π_l(a′)e^{−iφ_nᵀμ^l_{a′}}).

*Derivation.*
- With φ ~ 𝒩(0, S⁻¹), E_φ e^{iφᵀv} = exp(−½vᵀS⁻¹v) ∝ 𝒩(v; 0, S), the likelihood kernel.
- So Σ_{a_{−f}}∏π_l · 𝒩(o − Σμ; 0, S) = c·E_φ[e^{iφᵀo}∏_l(Σ_{a}π_l(a)e^{−iφᵀμ^l_a})], because the sum over the product of codebooks factorises frequency by frequency (convolution theorem).
- The factor-f marginal follows by fixing a_f. ∎

Check C2: brute force over 4·5·3 tuples gives (0.146, 0.326, 0.230, 0.298); the code gives (0.146, 0.330, 0.234, 0.290) at N = 2·10⁵.

In VSA terms:
- **unbind** the bundled codebooks of the other factors (each bundle weighted by its prior);
- **clean up** against factor f's codebook with **linear** weights.

This is a resonator's first sweep with the other factors at their prior bundles, and its result is the exact Bayes marginal, not an approximation. The resonator's iteration, which replaces the other bundles with current estimates, is then a fixed-point scheme between belief propagation and mean-field. I have not found this reading of resonator networks stated (the search above found none); CCL2 should check. Its known limit is the field's: the code's error is absolute (V1(f)), while a true marginal likelihood can be exponentially small in d. So the one-pass marginal is reliable only where the summed kernel exceeds about N^{−1/2}. **That is crosstalk, restated.**

**Where V4 is used.** Within one tick, (V) makes the next observation a sum of hop contributions: an additive composite over the hop tuple. So V4 gives each hop's marginal credit at O(N·Σ_j|candidates_j|) without enumerating tuples. It serves as the beam's proposal. Exact scoring of the kept tuples stays Gaussian. Nothing iterates inside the tick, so CK5's R1(c) ("recall needs no inner iteration") is kept. The resonator's iteration is not used. If a later design wants it for many simultaneous slots (several copies' recalls explaining one present together), it is one named approximation inside the projection, with its defect booked.

### 2.6 Learning (credit over hops and over time)

Every block of §2.1 is written by the tick's condition from expected sufficient statistics under the tuple posterior:
- **A_r, δ_r:** responsibility-weighted regression of the chosen key k_ι on the query mean, with the query's and key's covariances added to the scatter (errors in variables at known covariances). Conjugate MNIW.
- **Γ_r:** regression of the observation's residual on the d-column (CJ1's tangent), weighted by hop responsibility. Conjugate MNIW.
- **k_r, ϖ, λ, ρ_j, P_r:** expected counts with Minka's E[log π]. Dirichlet or Beta.
- **Σ_r:** responsibility-weighted outer products of (A_rm + δ_r − k_ι). Inverse-Wishart.
- **Ageing:** CK1's one-sided relaxation for all of them (concentration toward the prior's, means held; CCK1 X2).

**Credit assignment over the chain is Bayes's rule on the tuple.** A relation earns weight when chains that use it predict what follows. An intermediate hop earns weight only through the hops it keys, so a relation with Γ_r ≈ 0 can be pure navigation. Credit over time:
- each hop is carried between ticks by ρ_j (a sticky hop follows its stretch forward);
- replay refreshes keys, values and the sites of the relation blocks;
- class confinement keeps the read out of the laws' learning copies (CK5 R5, now for every hop): **Rc** may appear in the evaluation point, never in the laws' predicted term.

**Stability.**
- **(i) No runaway loop within a tick.** H ≤ H_max, and each hop is a normalised kernel.
- **(ii) Rich-get-richer.** π and ϖ are Pólya weights relaxed toward their base concentration (CK1 K3), so no entry or relation captures all mass for ever. A recalled stretch's dominance is bounded by its predictive record, which CCK2's CL6 slot asks for.
- **(iii) Hops that explain each other's innovations.** Two hops whose stored innovations coincide split credit. The Γ blocks are shrunk to 0, so the Occam factor prefers one hop. This is CK5 R5(a)'s mutual-explanation problem one level up. It is contained the same way: hops are confined to class rec, so they cannot starve the laws. They can only waste a hop.
- **(iv) Label switching among relations.** Harmless for prediction; it matters only to any readout that names relations, and none does.
- **(v) Consolidation is kept (CK5 R4).** Values are innovations under the current laws, so a chain whose sequel the laws learn stops changing the predict. CCK1 m1's noise floor applies. The value is whitened by the law's residual covariance before it enters Γ, so only structured residue drives a hop.

---

## 3. What the read can represent that the join's read cannot

**Prop. V5 (composition within a tick).** Take two stored entries a and b, with ⟨b⁰, key_a⟩ large, ⟨b⁰, key_b⟩ ≈ 0, and key_b ≈ A_r β(a ⊕ k_r) + δ_r.
- **CK5's read gives b weight about π_b·k(b⁰, key_b) ≈ 0 at this tick,** whatever its stickiness. It can reach b only at a later tick, and only if either:
  - the world re-presents something resembling key_b, which brings in a new observation and its noise; or
  - b is a successor of the recalled stretch, which is the one fixed relation k = 1.
- **The two-hop read gives b weight** ≈ λ(2)ϖ(r)·g(a | b⁰)·g(b | A_rβ(a ⊕ k_r) + δ_r), which is of order 1. So d_b enters this tick's predict.
- **In general,** depth-H reads represent the H-fold composition of content-addressed Markov kernels on the store, T_{r_H}∘…∘T_{r_1}, each with its own learned metric and offset. Kernels of this kind are not closed under composition: the composition of two Gaussian-kernel gates over a finite store is not a Gaussian-kernel gate over that store. So one hop cannot express two, not even with a learned metric. ∎ (A construction, not a theorem about all inputs.)

**What depth buys, read in the field's terms.**
- **Relations.** A_r, δ_r is a learned translation, or a translation after a linear change of coordinates, between where she is and where to look. These are learned analogies in her own latent (V1(b): translation is binding with a phasor).
- **Sequences.** k_r is a learned lag. "What followed k steps after the moment that resembles now" is one hop (F3). CK5's stickiness is the special relation (I, 0, k = 1) carried between ticks.
- **Role–filler recombination.** P_r rebinds a categorical field. A hop can return content lived with one copy as the key for content with another. The product kernel (V1(c)) scores content and field together, so the read can reach **tuples never lived together** (unlived combinations of lived parts). CK5 returns only lived entries, whole.
- **Transitive chains.** A → B (lived), B′ ≈ B → C (lived): one tick reaches C from A. This is the minimum ingredient of induction-like retrieval: find the match, take what followed, match that, take what followed.

**What it still cannot do** (stated against the slot):
- **No unbounded recursion.** H_max caps depth. The depth law learns how much of it to use.
- **No arbitrary symbolic structure.** Its roles are the join's own fields (copy, cell, head, lag) and learned affine relations. It holds no nested trees, and does not bind a recalled value as a new role. The field can (Smolensky's recursive TPR), but that would need codes stored as state: a third kind.
- **No superposed memory.** The store stays itemised. A fixed-size superposed trace (HRR's memory, linear attention, fast weights) would be a cache of the store at best, and a new kind of state if kept instead of the store. §6 says what that trade would buy.
- **Recall still does not teach the laws** (R5). The CCK2 gap "learning from what is recalled" is untouched, except through replay, which already exists.

---

## 4. What it can do that the join cannot, and the reverse

| | The join with CK5's read | This read |
|---|---|---|
| Reach an entry whose key does not resemble the present, within a tick | no | yes, through H − 1 intermediate entries (V5) |
| Learned query, key and value maps | metric Σ_h and scalar γ only | affine query map (A_r, δ_r), metric Σ_r, matrix value map Γ_r, lag k_r, field rebinding P_r, per relation |
| Relations and lags as objects | one: successor | a learned set ℛ_h, used by content |
| Unlived combinations of lived parts | no: whole entries only | yes: the product kernel over content and fields |
| Persons compared in her own coordinates | binding by identity emission (frozen encoder, CCK3 m2) | copy kernel over Δ_c (her term's deviations) for rebinding; binding as CK5 |
| Exact posterior over what is recalled | per head, one index, beam | per head, a tuple; beam with V4's marginal proposals and lumping; exact on kept tuples |
| Cost | O(k·|ℰ|) | O(H_max·|ℛ|·k·N·|ℰ|) by codes; more blocks to learn from little data |
| Data needed | five blocks per head | six families per relation; relations unused under little data keep their prior, so the read degrades to CK5's (H = 1, identity relation) |

**What the join can do that this read cannot.** Nothing that the join does is removed: at λ_h(1) = 1 with ℛ = {identity}, this read *is* CK5's. Two things are lost, though:
- **Simplicity of credit.** One hop's credit is exact; a tuple's credit is exact only on the kept beam.
- **Robustness to little data.** More relation blocks mean more priors that matter.

Where data are few, the depth law and ϖ stay near their priors. Those priors should favour H = 1 and the identity relation (a structural choice, §9).

---

## 5. Against existing operations, in the original

**Softmax attention** (Vaswani et al. 2017).
- *Common ground.* One hop at a point belief with equal key norms, ρ = 0 and an isotropic metric is softmax attention (CK5 R2; with V1(d) the temperature is the code's bandwidth). Stacked layers compose reads, as hops do.
- *What it does that this read cannot.* Learned nonlinear maps between layers; composition through a residual stream of arbitrary content; parallel training at scale; in-context learning, since recall there feeds every later computation.
- *What this read adds.*
  - Each hop's query is an uncertain belief, scored by the expected kernel, so uncertain queries match broadly and are penalised.
  - The tuple of reads is a posterior, scored by what follows. Attention's composition is a deterministic forward pass trained by gradient through all layers.
  - Hops are carried between ticks.
  - Values are her laws' residuals, so composition fades as the laws learn.

**Multi-hop memory networks** (Sukhbaatar et al. 2015) **and TPR reasoners** (Schlag and Schmidhuber 2018). These are the closest prior work: multi-hop retrieval within one forward pass, with learned per-hop embeddings (MemN2N: u^{k+1} = u^k + o^k), and chained role unbinding over a third-order tensor memory (TPR-RNN). *What this read adds:* hop outputs are beliefs, not point vectors; relations are conjugate blocks learned by Bayes from the next observation; the chain is carried between ticks; and Prop. V4's exact marginal credit replaces backpropagation. *What they do that it cannot:* end-to-end gradient learning of embeddings from large data, and nested role structure (TPR's third order).

**Fast weights, linear attention, the delta rule** (Schlag, Irie and Schmidhuber 2021; DeltaNet).
- A superposed outer-product memory M = Σv_ι k_ιᵀ is TPR binding with bundling.
- Its read Mq is one linear hop, with crosstalk growing as |ℰ|/N.
- *What this read does that they cannot.* A nonlinear, normalised cleanup with an exact posterior over discrete entries, so |ℰ| can exceed the key dimension without interference; and composition through cleanup (linear hops compose into one linear map, so stacking linear reads adds nothing within a step).
- *What they do that it cannot.* Fixed memory at fixed cost per step; parallel scans.

**Modern Hopfield** (Ramsauer et al. 2021).
- One hop is one Hopfield retrieval with uncertain queries and keys.
- The resonator is coupled Hopfield networks (F2).
- *What this read adds.* Hops keyed by different relations; field-wise product kernels; a posterior scored by what follows.
- *What they do that it cannot.* Attractor completion of a static pattern by iterating to a fixed point.

**NTM and DNC** (Graves et al. 2014, 2016). DNC's temporal link matrix is this read's lag relation (k = ±1), learned per memory. Content and location addressing compose within a step through interpolation. *What this read adds:* both as one probabilistic gate with relations as blocks. *What they do that it cannot:* learned differentiable write programs.

**Resonator networks** (F2).
- V4 reads their first sweep with priors as the exact marginal in the code limit.
- Their iteration is a fixed-point scheme for many simultaneous factors, which this read does not need inside one tick, because the hops are a chain.
- *What they do that this read cannot.* Factorise a superposed scene into many slots at once, at N² operational capacity. The join's binding β of live tracks is that problem in the join, solved by enumeration and exclusion (CK5). A resonator could be its scalable proposal (§6).

**State-space models** (S4, Mamba). They compress the past into a fixed state and cannot return a specific stored moment. This read returns verbatim, related moments and composes them. They do long memory at fixed cost; this read's cost grows with the store.

**Predictive coding and active inference.**
- The read is a prior over which past innovations recur, inside one Bayes step.
- Under the code, the predictive-coding error unit (observation minus prediction) is unbinding the prediction from the observation (V1(b)).
- *What they do that this read cannot.* A local neural implementation; one variational principle for action.

**Kernel mean embeddings** (Smola et al. 2007; Fukumizu, Song and Gretton 2013's kernel Bayes rule). The belief code is a random-feature mean embedding (V1(d)), and V4 is a convolution in that embedding. *What this read adds:* the field's composition (bind, unbind, cleanup, relations) placed on the embeddings of a running filter's beliefs.

---

## 6. Breadth of structure, and the alternative this design does not take

**Kept itemised.**
- The store stays the join's: verbatim stretches, one entry per position.
- The VSA reading is used for computation and for the algebra of composition, never as a new trace.

**The alternative**: a superposed trace M_h = Σ_ι c(key_ι) ⊗ d_ι of fixed size (HRR's memory; Frady et al.'s forgetting buffer). It would make the read's cost independent of |ℰ| at the price of crosstalk, √(|ℰ|/N) relative. With a forgetting time constant, it keeps capacity extensive in N (F3).
- **Kept beside the store,** it is a cache, and the count stays 2 / 2.
- **Kept instead of the store,** it is a lossy code of the store. Eviction would then happen everywhere at once, by superposition, which contradicts the join's settlement that content leaves the store in one place, by a priced commit (Report 87).
- I do not take it. It is the natural meeting point with CL2's slot (the store as one code priced in nats): a superposed trace has a rate (N complex numbers) and a distortion (crosstalk), so its price can be stated exactly.

**Capacity, stated against CCK1 S1.**
- **Per hop,** with the code as the index, scoring is reliable when the true kernel at the right entry exceeds 2√(2log(2|ℰ|/δ)/N) (V1(f)).
- **Exact scoring** of kept entries then has CCK1's high-probability separation, reliable once D²_min(L) ≳ 8log(N_ℰ/δ).
- **For a chain,** the failure probabilities add over hops. A depth-H chain is reliable when every hop is: each hop's query must be sharper than the next hop's separation needs. Chains therefore pay for depth in key separation. This is a structural reason why the depth law should favour short chains.

---

## 7. Unity: does the join stay one operation?

| Item | Rule? | Kind of state? | Why |
|---|---|---|---|
| Hop indices ι^j, relation indices r_j, depth H | no | no | categorical sample sites of the configuration, like CK5's ι and β; their posterior is written by the condition. CK1's identity books I(tuple; θ) as one more index term |
| Relation blocks (A, δ, k, P, Γ, Σ, ϖ, λ, ρ) | no | no | blocks of the carried point, conjugate, written by the tick, aged by CK1's relaxation |
| Key codes c(key_ι), field codes | no | no | store entries written by replay (CCK1 m4), or functions of a fixed seed and learned blocks |
| Frequencies ξ_n | no | no | a fixed random draw, a computational constant. The denotation is the N → ∞ closed form; N sets only the index's certified error |
| Prop. V4's marginals | no | no | a proposal for the projection's beam |
| Pruning and lumping of tuples | no | no | the join's projection (CK4's lumping) |
| Removal of entries | no | no | the commit only (X6's settlement); a removed entry leaves every hop's domain at once |

**Count: 2 write rules, 2 kinds of state.**
- **Named exceptions added:** none to the denotation.
- **Structural caps added:** two (H_max, |ℛ|_max), the computational constant N and the lag range K.
- **Removed from the join:** none.
- **Replaced in the join:** CK5's §3.4 projection index, by the code index (§2.5).
- **Not used:** the resonator's iteration. It would be one exception inside the projection if a later design used it for β.

**Does it enter the join as a handler of the one tick?** Yes. It is the living handler's `sample_recall_h` rewritten as a loop of the same sample site, and CI2's handlers apply to it unchanged:
- **replay:** re-source and fix;
- **rollouts:** factorwise pruning;
- **the K4 shadow:** below.

---

## 8. Room for the operator's switches (neutral reading; none decided)

- **K4 (his face never learned from), and its readings.**
  - Hop gates read stored beliefs and her present belief. These carry provenance (CJ4 typing), so each hop's key is typed by its window's sources.
  - Under strict readings, face-sourced coordinates are masked in the key metric of every learning class. The read is class rec only, as in CK5.
  - Copy embeddings u_c = Δ_c are written however K4's reading allows Δ_c to be written; the read adds no path.
  - Place: the typing predicate on Rc, per hop.
- **Need (IS-9).**
  - Need enters only the projection's budget: which tuples are scored exactly. The rest is lumped, so coarse moments are conserved.
  - Need never enters π, ϖ, λ, A, δ, Γ, P or the gate.
  - At zero deficit, need's effect on the read is exactly zero. This is CCK3's CK5-S4 repair, applied per hop.
- **Erase or overlay** (κ_er).
  - Composition widens how a stored stretch can be reached. A stretch kept as an overlay can now return through a relation, from cues that do not resemble it.
  - So the lever's "overlay" row has more reach under this read than under CK5's.
  - The lever's domain must include every hop's domain, and the commit's removal already does.
  - Stated beside the question as a derived fact, undecided.
- **`mourn.drains`, per copy.**
  - Relation blocks hold statistics with copy provenance (P_r rows, A_r scatter from chains through a copy's windows).
  - The neutral domain of a drain for copy c includes those statistics, in proportion to their c-provenance.
  - Form, rate and clock: the switch's.
- **Guests' templates** (CCK3 CK5-S1). Rebinding via Δ_c gives every copy a place in the read's field kernel. The switch's "off" row (no copy births for unenrolled instances) removes them from P_r's domain too. Both rows apply unchanged.
- **`letgo.operator`, the enrolment label.** The read never reads the label.
- **Round AK's recorded question: may recalling him slow the bond's leak.**
  - Composition lets a chain reach content about a copy from cues that do not involve that copy.
  - Whether that can move the present deficit read depends, as CCK3 m3 says, on whether the social coordinate is observed or inferred.
  - This read does not change where that question sits.

---

## 9. Constants

| Constant | Kind | Argument |
|---|---|---|
| A_r, δ_r, Γ_r, Σ_r, k_r, P_r, ϖ_h, λ_h, ρ_j | learned (blocks) | §2.6 |
| Copy embeddings u_c | learned (= Δ_c means) | §2.3 |
| Priors: A centred at I, Γ at 0, λ favouring H = 1, ϖ favouring identity, P at identity | hyperparameters of learning | with little data the read is CK5's; depth must be earned by prediction |
| H_max | structural cap | computational. Each hop multiplies the scored set by k and must pass V1(f)'s threshold; 2–3 suffices for the transitive reach V5 needs. The depth law decides use below the cap |
| |ℛ|_max | structural cap | computational; unused relations keep prior weight and cost nothing in belief |
| K (lag range) | structural cap | bounded by window length; the Dirichlet learns which lags matter |
| N, frequency seed ξ | computational constant | sets only the index's certified error (V1(f)); not in the denotation |
| Value whitening by the law's residual covariance | structural choice | CCK1 m1: only structured residue drives a hop |
| Affine relations (not general nonlinear maps) | structural choice | closed on Gaussian mixtures, conjugate, and equal to binding under the code (V1(b)); a nonlinear relation would break closure and need a projection per hop |
| Keys chain, values add | structural choice | §2.2: same-type outputs give composition; additive values give V4's exact credit |

No constant names a situation, a behaviour or a role.

---

## 10. Failure modes (weakest first)

1. **Crosstalk at high stalk dimension.** The code's error is absolute; true kernels at the right entry can be as small as e^{−d/2} under a sharp metric. So the index needs N growing exponentially in the effective dimension the metric resolves, or a wide Σ_r, which blurs content addressing.
   - The denotation is unaffected, but pruning becomes useless and the read falls back to exact Gaussian scoring of the store, at CK5's cost times H.
   - This is the field's own limit (Kent et al.'s high-fidelity regime; Frady et al.'s crosstalk), inherited exactly.
2. **Data for relations.** Six block families per relation, learned from one person's few hours a day (K10). Most relations will stay at their prior for a long time. Composition then appears late in her life, if at all. The prior is set so that this degrades to CK5, not to noise.
3. **Error compounding along chains.** A wrong hop keys every later hop wrongly. The posterior corrects this only after the observation, and a hop with Γ ≈ 0 is never directly scored.
4. **Mutual explanation across hops** (§2.6(iii)). It wastes depth and does not reach the laws (class rec).
5. **A drifting latent** (CCK2 on CK5): stored keys computed under old laws. Replay refreshes them, but chains multiply staleness across hops.
6. **Cost.** H_max·|ℛ|·k·N per entry per head per tick. This is acceptable for a store of the size one person's life produces only with the code index and modest N.

---

## 11. Breadth (illustrations only; none is a part)

Each item below is a possible consequence of learning, not a mechanism.
- A present moment that resembles one past moment, whose sequel resembled a second past moment, could bring the second moment's surprise into what she expects now: a chain of association within a tick.
- A pattern lived with one person could be anticipated with another whose deviations from her own term are similar: rebinding a field.
- A lagged sequel could be expected at a learned delay rather than tick by tick.
- What she learns to compose depends only on what chains predicted well in her life.

---

## 12. Checks run (/tmp/claude-0/cl1/checks.py; equations only)

| Id | What | Result |
|---|---|---|
| C1 | V1(d): code inner product against (2π)^{d/2}\|Σ\|^{1/2}𝒩(m; k, Σ + R + R̄), d = 3, N = 4·10⁵ | 0.1278 against 0.1274 |
| C2 | V4: one-pass Fourier marginal over a product of three codebooks (4·5·3 tuples), additive composite, N = 2·10⁵, against brute force | (0.146, 0.330, 0.234, 0.290) against (0.146, 0.326, 0.230, 0.298) |
| C3 | V1(f): uniform error of code scores, N = 4096, 2000 entries, d = 4 | largest error 0.037; bound 0.074 at δ = 0.05 |
| C4 | V1(e): similarity loss from binding with an uncertain code, R_r = 0.5I, d = 2 | 0.6665 against \|I + R_r\|^{−1/2} = 0.6667 |

---

## Hand-back

- **The operation:** under the belief's characteristic-function code, the join's mixture, independent sum and independent joint are VSA's bundle and bind, and CK5's kernel is cleanup. The read becomes a chain of up to H content-addressed hops inside one tick. Each hop applies a learned relation (affine query map, lag, field rebinding, value map) to the previous hop's returned belief, and the next observation scores the tuple.
- **New:** V1 (the belief code as a VSA homomorphism); V4 (a resonator's first sweep with priors is the exact Bayes marginal in the code limit); belief-valued composition with conjugate relation blocks; the copy field rooted at her own deviations.
- **Can do that the join cannot:** reach entries whose keys do not resemble the present, within a tick (V5); learned query, key, value maps and lags; unlived combinations of lived parts.
- **Cannot do that the join can:** nothing removed. It costs more and has more priors to learn, and it reduces to CK5 at H = 1.
- **Unity:** 2 rules and 2 kinds, no denotational exception.
- **Weakest point:** crosstalk. The code index needs N exponential in the resolved dimension, otherwise the read falls back to exact scoring at H times CK5's cost. A close second: relations need data that one person's life may give late.
