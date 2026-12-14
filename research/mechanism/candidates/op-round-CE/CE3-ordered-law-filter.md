# CE3: The ordered law filter. Laws of change as item content, ordered by a learned chain, on integer clocks

Designer CE3, round CE (core operation; deepening slot), 2026-12-14. Slot (00-brief.md, CE3 row): *CD2 under CD3. Each item is a posterior over its own law of change (CD2), and the items are ordered by CD3's chain. All clocks are integer (Gamma–Poisson), so positivity holds (CCD1). The separation claims are restated as reweighting laws by evidence. The citations CCD2 asked for (variable-structure IMM, multiple-model RLS) are added. There is a self-read driven by his trajectory, and an act that chooses its law by expected relief, causally.*

**Binding sources read.** 00-brief.md of round CE; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §1–3; Report 80; the parents CD2 and CD3 in full; critic-CCD1.md, critic-CCD2.md and critic-CCD3.md on CD2 and CD3, including the joins and the slot proposals. §11 answers every serious objection the critics raised against CD2 and CD3, one at a time, together with the minor ones.

**No validation was run.** I ran no simulation, scripted partner, gate or benchmark. The only computations are eight identity checks (K1–K8, §14), in /tmp/claude-0/ce3/checks.py, with output in results.txt. I worked independently of the other CE designers.

---

## 0. The operation in one paragraph

Her state is a bank of **items** per head. Each item is a conjugate posterior over **one law of change**: a matrix-normal–inverse-Wishart (MNIW) over a bilinear operator that carries the head's lifted state one tick forward, given her own command. This is CD2's item, without its existence block. Which law holds is a **message** over the items, and that message is carried by a **learned, non-reversible jump chain among laws**. This is CD3's chain, with each row stored as a Gamma total exit rate times Dirichlet destination shares, plus CD3's destination-opportunity rates. **Every clock in the operation is a Gamma-mixed Poisson count of integer steps**:
- moves of the chain;
- operational steps of an unlived law, in session and off-time separately;
- the steps of forgetting.

So every gap and every horizon is applied by one matrix function, the negative-binomial generating function (I + c(I − X))^{−α}. It is positive and stationarity-preserving for every θ.

One tick is one filter step of one generative model, a Markov-jump linear system in lifted coordinates whose laws and switching rates are both posteriors:
- **predict.** The message goes through the chain. Laws and latents of untouched items go through their integer clocks.
- **select.** The chain's prediction is multiplied by each law's key and transition likelihood. This is the forward recursion, with IMM mixing of each law's conditional latent.
- **test.** Each row's (total, shares) is projected exactly on the two-slice posterior of the move.
- **update.** Each assigned law gets an RLS/VB step on the transition it was given.

The reads are the same filter queried, never conditioned:
- a horizon read in which a law gives way, within the horizon, to the laws that tend to follow it;
- a self-read in which his trajectory, presented on her own coordinates, is filtered by her own laws and her own chain;
- an act in which her command is an input to the laws, never evidence, chosen among per-law candidates by the relief it is expected to bring under what she believes holds.

---

## 1. Objects and shapes

**Ticks and raw experience.** As in CD2 §1:
- t counts 10 Hz ticks of length h while she runs;
- z_t ∈ R^{d_z} (d_z ≈ 280), with availability masks. Its blocks are her innate body b_t with set points b*, her face and voice o_t, his face and voice p_t (F-typed), the frozen embeddings of both speakers' words w_t (T-typed), and timing;
- a_t ∈ R^{n_a}, her command (face, voice, timing). It is an **input**. Its efference copy appears in o_{t+1}.

**Wall-clock intervals.** Δ_in is in-session time during which an item was not lived. Δ_off is time during which she did not run at all. The two are kept apart throughout (CCD3 S1 on CD2).

**Lift and heads.** These are CD2's, unchanged:
- φ_θ(z_{t−w:t}) = [z_t ; φ̃_θ(·)]. The sub-maps for o and p are weight-tied (Principle 3);
- head h observes y^h_t = [b_t ; P_hφ_θ(·)] ∈ R^{d_y} and carries a latent block ∈ R^{d_ℓ};
- u = [y ; ℓ] ∈ R^{d_s} and ū = [u ; 1];
- ψ(a) = [1 ; W_a a] ∈ R^r and x_t = ψ(a_t) ⊗ ū_t ∈ R^{n_x}.

Heads are indexed h = 1..H, and the index is dropped below.

**Item j = 1..N, plus the innate law j = 0.**

| block | variables | family | stored |
|---|---|---|---|
| key | where the law applies, on key coordinates k ∈ R^{d_k} | Normal–Gamma per coordinate | η^𝒦_j |
| **law** | K_j ∈ R^{d_s×n_x}, R_j: u_{t+1} = K_jx_t + ε | MNIW | evidence (E_j, H_j, Y_j, ν_j) |
| habit | L_j: a_t = L_jū_t + ε_a | MNIW | (E^a_j, H^a_j, Y^a_j, ν^a_j) |
| gate operator | D_j, frozen at the item's last write (§3.2) | — | its factors (E^{c½}_j V_j, s_j) |
| forgetting scale | v_j > 0 | log-normal | (μ^v_j, σ^v_j) |
| operational clocks | ρ^in_j, ρ^off_j: law steps per tick of unlived and of off time | Gamma, Gamma | (α^in_j, β^in_j), (α^off_j, β^off_j) |
| conditional latent | the head state if this law holds | Gaussian | (m_j, S_j) |
| bookkeeping | steps lived; Δ_in, Δ_off since last touch | — | |

The posterior read from evidence and the innate prior (M_0, Λ_0, Ψ_0, ν_0) is CD2's (Post):
- Λ_j = Λ_0 + E_j;
- K_j = (M_0Λ_0 + H_j)Λ_j⁻¹;
- Ψ_j = Ψ_0 + Y_j + M_0Λ_0M_0ᵀ − K_jΛ_jK_jᵀ;
- R̂_j = Ψ_j/(n_j − d_s − 1).

The innate prior is a **population constant**: learned offline and frozen live. Ψ_0 = ψ_0·diag(the population second moment of y), and that moment is also computed offline and frozen (CCD1 m3 on CD2). It is never a function of an item's content.

**The innate law j = 0** is the MNIW prior itself, never written. Its command columns are restricted (§3.10, structural).

**There is no existence block.** Ending, dormancy and return are marginals of the chain (CD3 §4.1). This removes CD2's frailty clocks, H_θ and R_θ.

**The chain (per head).** Each source i ∈ {0..N} has:
- a **world part**: a total exit rate κ_i ~ Gamma(A_i, B_i), and destination shares π_{i·} ~ Dirichlet(a_{i·}) over a sparse list 𝒩_i (k_nb ≈ 16) plus one remainder share a_{i⊥}. Under the prior these are independent. A remainder move lands on j with probability β_j ∝ 1 + Σ_i a_ij, the HDP-type base measure (CD3 §1), with the innate law carrying base mass n_0;
- an **opportunity part**: for j ∈ 𝒩_i, a rate κ^o_ij ~ Gamma(a^o_ij, b^o_ij), with exposure ϖ_j(t)h per tick. ϖ_j ∈ (0, 1] is j's key likelihood ratio, its addressability now (CD3 (G));
- an **age** e_i, the projected sojourn time not yet certified by a test (CD3 (P-age)).

**Messages.**
- α_t ∈ Δ^{N+1}: which law holds, given her own experience;
- α^o_t ∈ Δ^{N+1}: the self-read message (§3.9), which is never written;
- ξ_t(i, j): the two-slice posterior, formed only on the support.

---

## 2. The generative model the filter inverts

1. **Which law holds.** J_t follows a chain on {0..N}. In each tick, source i emits world events at rate κ_i (each landing on j with probability π_ij, or on β through the remainder) and opportunity events toward j at rate κ^o_ijϖ_j(t). The tick ends in the source if nothing fires. If exactly one event fires, it ends at that event's destination. If two or more fire, it ends at a destination drawn from the posterior-mean first-event law p̄_i· (§3.5). This is a well-defined discrete-time chain, not an approximation of one (CCD1 m1 on CD3).
2. **Law of change.** u_{t+1} | J_t = j ~ N(K_jx_t, R_j), and a_t | J_t = j ~ N(L_jū_t, R^a_j) is her habit. Only the observed rows y_{t+1} are seen. The key is observed through the item's Normal–Gamma.
3. **Unlived time runs in integer steps.** While law j is not lived, its own dynamics take N_j ~ Poisson(ρ^in_jΔ_in/h + ρ^off_jΔ_off/h) steps, with each ρ Gamma-distributed. Lived ticks are one step each.
4. **Forgetting runs on the same steps.** Each operational step of item j applies its frozen gate D_j once to its evidence (§3.2). This is a power-discount evolution (West and Harrison's discount DLMs; Smith 1979; Kulhavý and Zarrop 1993), with a different exponent along each canonical direction.
5. **Learned departures,** all of which lose information:
   - a teleport ε_θ(c) on the message (a Markov kernel toward β);
   - the gate on rows (a power discount of (A, B, a, a^o, b^o) toward a thinned innate row, as in CD3 (P-rate));
   - key temperings.

No factor refers to a situation. The objects are which law holds, what tends to follow it, how fast it runs when not lived, and how fast its evidence fades. All of them are posteriors, learned maps, or innate priors left at the switches (§13). The transition depends on context only through observed history, so this remains a valid history-dependent state-space model (CD2 §2, CD3 §2).

---

## 3. The operation

### 3.1 The one clock algebra (integer, Gamma–Poisson)

**Lemma 0 (negative-binomial matrix calculus).** Let N | ρ ~ Poisson(ρT) and ρ ~ Gamma(α, β) with rate parameter β, and write c = T/β. For any square X whose spectral radius is below 1 + 1/c:

  E[X^N] = (I + c(I − X))^{−α},   (NB)

with the principal power. *Proof:* E[z^N] = (1 + c(1 − z))^{−α} is the negative-binomial probability generating function, and the matrix version follows by the holomorphic functional calculus. K1 checks this against the series for a non-normal Jordan-like X and real α = 2.3, with a discrepancy of 2·10⁻¹⁶. ∎

Every clock of the operation uses (NB). For a product of independent clocks (in-session and off-time), the factors are functions of the same X and therefore commute.

| use | X | c | result |
|---|---|---|---|
| latent mean over unlived time | K̄_j (the contracted habitual operator) | Δ/(hβ^·_j) | E[K̄^N] |
| latent covariance over unlived time | K̄_j ⊗ K̄_j acting on vec S | same | PSD for every θ (Prop. 1) |
| evidence over unlived time | the gate's eigenvalues γ²_{j,k} | same | (1 + c(1 − γ²_k))^{−α} per canonical direction |
| horizon read | the switching operator 𝒦 (§3.8) | learned c_m | (I + c_m(I − 𝒦))^{−α_m} |
| chain stay over an interval | e^{−h} per unit of the rate | (Δ + e)/B | ((B + e)/(B + e + Δ))^{A}, Lomax |

Within the family:
- α = 1 is the geometric law: (I + c(I − X))^{−1} = (1 − γ)(I − γX)^{−1} with γ = c/(1 + c). That is the discrete normalised resolvent, the successor representation (Dayan 1993);
- α → ∞ with αc = m fixed is the Poisson clock e^{m(X − I)}.

The family has no exact delays. A horizon is never sharper than Poisson. That is a structural choice: a filter whose own time is uncertain should not read exact delays (§12). CD2's continuous Gamma powers and the real-part branch rule are no longer needed, because no fractional power of a non-normal contraction is ever taken (CCD1 S1 and m5 on CD2).

### 3.2 The gate: a frozen operator applied once per operational step

**At each write** to item j (§3.6), recompute the gate operator from the item's current evidence (CD2 G1–G2, unchanged):
- centre by the Schur complement on the constant coordinate, giving E^c_j and ν^x_j;
- take the canonical correlations s_{j,k} and right directions V_j of the centred, command-modulated regression she lived;
- set the per-step retentions γ²_{j,k} = exp(−v_jq_θ(s_{j,k})), and γ²_{j,0} = exp(−v_jq_θ(0)) on the complement, the mean block, the residual and the key.

Then

  D^c_j = (E^c_j)^{1/2} V_j Γ_j V_jᵀ (E^c_j)^{−1/2},   one step:  E^c ← D^c E^c D^{cᵀ},  ν^x ← γ²_0ν^x,  S^res ← γ²_0S^res,   (G′)

with H⁻ = K^E E⁻ and Y⁻ = K^E E⁻K^Eᵀ + γ²_0S^res, as in CD2 (G). One application is exactly CD2's (G).

What is new is that **D_j is frozen between writes**. Over an unlived interval the item takes N integer steps, which is D_j^N, and the expectation over the clock is (NB) per direction:

  E^c⁻ = (E^c)^{1/2} V diag((1 + c(1 − γ²_k))^{−α}) Vᵀ (E^c)^{1/2}.   (G-NB)

The NB average of the evidence is a natural-parameter average of tempered MNIW posteriors. That average is the minimiser of the expected KL(q ‖ p_N) over the family (the I-projection barycentre), so (G-NB) is a projection, and I state it as one.

Writes refresh D. An incremental SVD (Brand 2006) makes the per-write refresh O(n_x d_s). There is no refresh period k (CCD1 m1 on CD2). Lazy items are touched only at writes and reads.

### 3.3 Predict

**Chain.** For each source i on the support of α_{t−1}, with age e_i:
- the stay probability is S_i = ((B_i + e_i)/(B_i + e_i + h))^{A_i} · Π_{j∈𝒩_i}((b^o_ij + e^o_ij)/(b^o_ij + e^o_ij + ϖ_jh))^{a^o_ij}. Each factor is (NB) for one tick;
- the branch probabilities T_ij come from the **same likelihoods** that §3.5 uses for the branch posteriors, integrated against the row's posterior. They are closed form (§3.5);
- the predicted message is α⁻ = α_{t−1}T, then α⁻ ← (1 − ε_θ)α⁻ + ε_θβ;
- ages follow CD3 (P-age). With no entrants, e′ = e + h exactly.

**Laws and latents of lived items.** One step under K_j(ψ(a_t)) with the command actually issued, the ordinary Kalman predict.

**Lazy items at a touch** (with lived steps n_ℓ and intervals Δ_in, Δ_off):
- the evidence by (G-NB), with the product of the in-session and off-time factors;
- the latent mean by m⁻ = μ*_{j} + K̄^{n_ℓ} E[K̄^N](m − μ*_j), with E[K̄^N] = (I + c_in(I − K̄))^{−α_in}(I + c_off(I − K̄))^{−α_off};
- the latent covariance by

  vec S⁻ = E[(K̄⊗K̄)^N] vec(S − Σ*) + vec Σ* + (the spread-of-means term),   (L-NB)

  with E[(K̄⊗K̄)^N] given by (NB) on the Kronecker square. Where Σ* does not exist, the form Σ_n P(N = n)[K̄^nSK̄^{nᵀ} + Σ_{k<n}K̄^kR̂K̄^{kᵀ}] is used directly. It is PSD term by term.

**Ages after a gap** (CCD1 m3 on CD3): mass that stayed through a gap enters the next tick with age e + σ^w_offΔ_off + Δ_in, by (P-age) applied with that exposure. σ^w_off is the chain's world-clock exposure per unit of off-time. It is a Gamma posterior with an innate prior at `own.time`, updated only at the first test after a lived absence (§3.7).

### 3.4 Select: forward recursion with IMM mixing

**Mixing.** IMM in its classical form (Blom and Bar-Shalom 1988), with the chain as its Markov matrix:
- c_j = Σ_i α_{t−1}(i)T_ij;
- each law's starting latent is the mix of the latents of the laws that tend to precede it: m_j^0 = Σ_i [α_{t−1}(i)T_ij/c_j] m_i;
- S_j^0 takes the matching spread term.

CD2's sticky mixing is the case T_ij = σδ_ij + (1 − σ)π_j.

**Score and responsibilities.**

  ℓ_j = log c_j + log 𝒩^𝒦_j(k_t) + log 𝒯_j(y_{t+1} | x̂_j, Cov x_j),   α_t(j) = r_j = softmax_j ℓ_j,
  ξ_t(i, j) ∝ α_{t−1}(i) T_ij 𝒩^𝒦_j 𝒯_j.   (F)

Here 𝒯_j is the matrix-t predictive of CD2 (E). Its width factor (1 + x̂ᵀΛ_j⁻¹x̂) is the law's own uncertainty. Under K4 strictness, his F-rows can be removed from 𝒯_j for (F) when (F) feeds writes and tests. A second, read-only message may keep them (§13).

### 3.5 Test of the chain: total × shares, exact on the branch set (CCD1 S1 and m1 on CD3)

Condition on J_{t−1} = i, with exposure B′ = B_i + e_i and, for each opportunity pair, b′_ij = b^o_ij + e^o_ij. Write Γ_i = κ_i + Σ_jκ^o_ijϖ_j for the total event rate. The **branches** and their likelihoods for a fixed rate vector are:
- **stay** (no event): e^{−Γ_ih};
- **one world event to j**: κ_iπ_ij h e^{−Γ_ih};
- **one opportunity event to j**: κ^o_ijϖ_j h e^{−Γ_ih};
- **two or more events**: 1 − e^{−Γ_ih}(1 + Γ_ih), with the destination drawn from p̄_i·.

These likelihoods sum to one for every rate vector. The branch weights are their prior-predictive integrals, which are closed form, because E[κ^m e^{−κh}] = Γ(A + m)/Γ(A) · B′^A/(B′ + h)^{A+m}.

The branch posteriors are:

| branch | total κ_i | shares π_i· | opportunity κ^o_ij |
|---|---|---|---|
| stay | Gamma(A, B′ + h) | Dir(a) | Gamma(a^o, b′ + ϖh) |
| world event to j | Gamma(A + 1, B′ + h) | Dir(a + e_j) | Gamma(a^o, b′ + ϖh) |
| opportunity event to j | Gamma(A, B′ + h) | Dir(a) | Gamma(a^o + 1, b′ + ϖh) on pair j |
| two or more events | closed-form moments (a derivative of the stay integrals) | Dir(a) | likewise |

The projection then runs in three parts:
- the total is projected by matching two moments, so one rate parameter is kept by construction;
- the shares are projected by Minka's Dirichlet moment match;
- each opportunity pair is projected by its own two moments.

The result is mixed with the untested row by the occupancy γ̃(i) and projected once more (CD3 (C2)). The exposure bookkeeping moves certified exposure from the age into B (CD3).

**Prop. 4 (identity on uninformative ticks, exact).** If L̃ is constant on row i's support, the row is returned unchanged.

*Proof.* The branch weights equal the prior-predictive branch probabilities, and the branch likelihoods partition unity for every rate vector. By total probability the mixture of branch posteriors is the prior. K6 checks the world part on the exact two-branch partition (stay, or at least one event, then a share): the total's first two moments and the share means are returned exactly. ∎

So CD3's "to first order in h" becomes exact (CCD1 m1). With one total per row, §4.1(b) of CD3 holds exactly: the lumped exit of i is Gamma(A_i, B_i) on the world clock (CCD1 S1).

### 3.6 Update: one VB/RLS step on each assigned law

This is CD2 (U), unchanged in form:
- E_j += w_j𝔼[xxᵀ], H_j += w_j𝔼[u′xᵀ], Y_j += w_j𝔼[u′u′ᵀ], ν_j += w_j;
- the habit and the key are updated likewise;
- the weights are w_j = r_jπ^w_t ≤ r_j ≤ 1, where π^w ∈ (0, 1] is the tempering-only salience of CD2 §3.8;
- the expectations come from the one-step two-slice smoother under K_j.

Then D_j is refreshed (§3.2) and the item's lived bookkeeping is reset.

**Recruitment.** Responsibility on the innate law j = 0 is carried by the lowest free slot. The slot starts at the prior M_0, with item 0's row as its row. This is CRP-style: item 0 is the "new law" table. When the bank is full, the slot with the least total evidence Σν is reclaimed. That is a structural capacity rule (§12).

### 3.7 Scales and clocks (state, learned by living)

**v_j (forgetting scale).** CD2 (V), with the information about log v corrected to ½d_y^effκ² (CCD1 m2 on CD2), and stated as a quasi-likelihood on the steady state, since (G′) is not a Markov kernel.

**ρ^in_j (in-session operational clock).** At a touch with Δ_in > 0, the first innovation's likelihood p(y | ρ) is projected into the Gamma by G-node Gauss–Laguerre ADF (CD2 §3.6). It is the identity when p is flat in ρ.

**ρ^off_j and σ^w_off (off-time).**
- Their priors are innate, and they are the place of `own.time` (§13);
- they are updated **only** at the first touch after a lived absence, by the same ADF;
- no in-session statistic reaches them (CCD3 S1 on CD2; CCD3 m1 on CD3);
- a shared per-stretch speed, which correlates all units' off-time, is CE2's slot. (NB) composes with it as a mixture over that speed.

### 3.8 Reads (ω = 0: queried, never written)

**(R1) One step.** Σ_j α⁻_{t+1}(j)𝒯_j: a mixture of matrix-t densities whose weights are the chain's prediction.

**(R2) Horizon, through the switching operator.** Stack q_i(n) = E[ū_{t+n}1{J_{t+n} = i}]. Under frozen habits, q(n+1) = 𝒦q(n), with

  𝒦 = (Tᵀ ⊗ I)·blockdiag(K̄_0, …, K̄_N).

This is the first-moment operator of a Markov jump linear system (Costa, Fragoso and Marques 2005). K8 checks it against Monte Carlo: (0.1955, 0.0240) against (0.1951, 0.0235).

The horizon read at measure m is

  Ŷ^{(m)} = [I … I] (I + c_m(I − 𝒦))^{−α_m} q(0),  q(0) = (α_t(i) ū_t)_i.   (H)

It is restricted to the support of α_t and its listed successors. The α_m are restricted to positive integers, so (H) costs α_m block-sparse linear solves.

In (H) a law gives way, within the horizon, **to the laws that tend to follow it**. CD2's two-block operator ("the law ends into M_0") is the special case in which every row's only destination is item 0.

**(R3) The closed-loop read** (CCD1 S2 on CD2). With habit feedback, a = L_jū, the law's one-step map ū ↦ K_j(ψ(L_jū))ū is quadratic. That is the place where one law can already be bistable (CCD1 F7b). The operation offers a short mean-field rollout of that map over the first n_c steps, after which the frozen-habit (H) takes over. Whether it is used is learned: the read-out (R5) sees both, and n_c is a cost choice.

**(R4) The need-tilted read.** CD2 (Ω-read), with the deficit precision Ω_t = g_θ(|b − b*|/σ_b) and g(0) = 0. It is kept for **perception and recall only**: which laws she perceives through and remembers under a deficit. It no longer chooses the law she acts from (§3.10; CCD3 m1).

**(R5) The learned read-out.** CD2 (R5), attention over item summaries under the priors {α, α^o, r^Ω}. The summaries are **gauge-invariant only** (CCD3 m5 on CD2):
- eigenvalue moduli and phases of K̄_j;
- canonical correlations;
- horizon reads on body rows;
- v_j and the clock posteriors;
- row and column summaries of the chain: the Gamma total's mean and shape, the share entropy, and the precision-weighted cycle affinities through j (§3.11).

Affinities are weighted by their posterior precision **by default**, which removes the inflation from near-duplicate items (CCD2 m3 on CD3).

### 3.9 The self-read, driven by his trajectory (CCD3 m2 on CD2; m3 on CD3)

Build his presentation on her coordinates. In y^{←p}_t, his tied lift φ̃(p) and his raw features stand on her own output rows o. The context c^{←p}_t is formed from that presentation, so the opportunity weights ϖ^{←p}_j are those of a present in which **his features stand where hers would**.

For each law j, marginalise her command under the law's own habit: a ~ N(L_jū, Σ^a_j). His implied transition is then scored by the law's habit-marginal transition likelihood on her output and latent rows only:

  α^o_t ∝ (α^o_{t−1} T^{←p}) ⊙ [𝒩^𝒦_j(k^{←p}_t) · 𝒯^{hab}_j(y^{←p}_{o,t} | ū^{←p}_{j,t−1})],

with conditional latents per law (a second, read-only IMM bank). The self-read yields:
- **which of her laws moves the way his face moves.** The message α^o can separate laws with identical stationary moments (Prop. 9);
- **where her body and latent would be** under those laws: the completions of the b and ℓ rows;
- **what she would be doing to move like that**: the posterior of the implied command â^{←p}_j = habit + gain·innovation. This is inversion of her own generative model (Yoshida and Man; Principle 3);
- **what tends to come next for someone in that state, by her own order**: the horizon (H) started from α^o.

Nothing of this enters (F) for her own message, nor (U), §3.5 or §3.7. It reaches c_{t+1} only through (R5). The body half of the completion is learned only by living, as in every design of the line.

### 3.10 The act: an intervention, chosen by expected relief under belief

**Candidates.** For each law j on the support, CD2's information-form solve gives the act that brings the body toward b* at the horizons, if law j holds now and the chain then runs:
- the body at horizon m after acting now is β_{j,m}(a) = Π_b[(H) started with block j at K_j(ψ(a))ū_t];
- this is affine in a, with Jacobian J_j;
- a_j = â_j + (Σ^a_j⁻¹ + J_jᵀΩ_tJ_j)⁻¹J_jᵀΩ_t(b* − β_j(â_j)).

**Choice.** The expected relief of a command a under **what she believes holds** is

  ER(a) = Σ_i r_i Σ_m log 𝒩(b*; β_{i,m}(a; T(a)), V_{i,m} + Ω_m⁻¹).

T(a) is the chain at t + 1 with opportunity weights computed from the context her command forms. That is the act's second causal route: a command can make a law **addressable** but cannot write it. The emitted command is a draw from Σ_j w_jN(a_j, Σ_j^{act}), with

  w_j ∝ r_j exp(ϑ_θ[ER(a_j) − ER(â)]).   (Act)

**Prop. 10 (causal act).**
- **(a) Exact satiation.** At Ω = 0, a_j = â_j, ER is constant in a, and w = r. The act is her habit mixture, and the need's effect vanishes exactly (Principle 6; CD2 Prop. A(a)).
- **(b) No pull without effect.** If K_j's command columns are zero on body rows for every law, and her command does not move ϖ, then J_j = 0, β does not depend on a, ER(a_j) = ER(â), and w = r. The act has no evidential route: her command is never placed in a likelihood as an observation (contrast CD1 S1 and CD3 S1). A deficit she cannot affect pulls no act.
- **(c) No optimism.** Each candidate is scored under the belief r, not under the need-tilted r^Ω. A law whose act would relieve only if that law held, while it is believed not to hold, gains nothing (CCD3 m1 on CD2).
- **(d) Commitment.** The emitted act is one candidate's act, not an average.
- **(e) Boundedness (obligation C3).** ER is a Gaussian log-density in b. It is maximised at b* and penalises overshoot, so no act is rewarded for pushing a body coordinate, or his responses that move it, beyond the set point.

**Why the learned command effects are causal (the back-door set).** On a lived tick, a_t is drawn by her own policy from her filtered state, which is a function of the observed history and of her own sampling noise. The transition noise ε_t is independent of both. So a_t ⟂ ε_t | history, which is sequential ignorability (Robins 1986). The two-slice regression of u_{t+1} on x_t = ψ(a_t) ⊗ ū_t, at the filter's posterior over ū_t, then estimates the interventional law E[u_{t+1} | do(a), ū]. Lived evidence about her command's effects is causal **because she generated the commands herself**.

**The one confounded source, and its structural repair.** Offline, the "commands" are recorded listeners' faces, generated from their own unobserved states. Command columns learned there would encode the faces that go with states: the evidential bias. So the innate law M_0 has command columns **only on her efference rows o**, the given face and voice plant (K12 admits the body). They are zero-mean, at the innate precision, on body, latent and his rows. Her command's effects on her body and on him are learned **only from lived ticks**. Because the gate returns command columns toward M_0 where their evidence fades, forgotten effects revert to "no known effect". They never revert to a correlation learned from others.

**Habit (CCD3 m3 on CD2).** The habit MNIW is written from emitted commands, need-tilted ones included. Satiation is exact per tick, not across her history. This is stated for the operator's information and is not decided.

**Calibration (CCD3 m4 on CD2).** g_θ, the μ_m and ϑ_θ get gradient only from the prediction-error loss of the tilted body forecast, with the command as a recorded input (CD2 §4.6). So g grows where acting on a deficit is borne out. On bond-type coordinates that runs through his responses: **g calibrates her efficacy**, which narrowed L25 admits, and which is bounded by (e).

### 3.11 Order, as a posterior

**Prop. 5 (order lives in the shares, dwell in the totals).** On the world-clock generator γ_ij = κ_iπ_ij, every cycle affinity is

  𝔄(C) = Σ_k log(π_{i_k i_{k+1}}/π_{i_{k+1} i_k}),

because each log κ_{i_k} appears once in a numerator and once in a denominator. The posterior of the affinity therefore depends only on the Dirichlet shares:
- E𝔄 = Σ_k[ψ(a_{i_k i_{k+1}}) − ψ(a_{i_k·}) − ψ(a_{i_{k+1} i_k}) + ψ(a_{i_{k+1}·})];
- its variance is closed form from Dirichlet trigamma terms;
- the dwell of each cause (Lomax from Gamma(A, B)) is an **independent** posterior.

K5b gives 1.1584 both ways, and K5c gives 1.5607 against a Monte Carlo value of 1.5575.

What tends to follow what, and how long each holds, are separate beliefs with separate evidence. The predictive-chain affinity Σ log(ā_{i_k i_{k+1}}/ā_{i_{k+1} i_k}), with ā the normalised share means, is reported beside the posterior mean (CCD1 m2 on CD3). The decomposition is defined on the listed subgraph with the remainder included as edges to β (CCD1 m5).

The Hodge split of the log-rates into barrier, depth and drive is Maes's activity–driving parametrisation with Schnakenberg's affinities (CCD2 m1 on CD3). I claim only its use as a learned prior mean for new rows (CD3 (K)), here over the laws' gauge-invariant summaries.

---

## 4. Derivations

### Prop. 1. PSD and stationarity for every θ (CCD1 S1 on CD2)

For any K̄ with spectral radius ≤ 1, any R̂ ⪰ 0, any S ⪰ 0 and any clock posteriors, (L-NB) returns S⁻ ⪰ 0. If S = Σ* (the stationary covariance), then S⁻ = Σ*.

*Proof.* S⁻ = Σ_n P(N = n)[K̄^nSK̄^{nᵀ} + Σ_{k<n}K̄^kR̂K̄^{kᵀ}] + the spread of means. Every term is an integer-power congruence or a sum of PSD terms, so S⁻ ⪰ 0. If S = Σ*, each bracket equals Σ*.

The Kronecker closed form equals the series (K2b, 4·10⁻¹⁶). On CCD1's counterexample K̃ = [[0.1, 0.9], [0, 0.1]], the integer clock gives a minimum eigenvalue of +0.179 from a nearly certain start (K2), and stationarity is kept to 3·10⁻¹⁶. CD2's fractional power gives −1.22 (K2c). ∎

The contraction (κ-projection) is still applied, because (NB) needs radius < 1 + 1/c for every c, that is, as gaps grow long. It is no longer needed for positivity at finite gaps.

### Prop. 2. The gate is Loewner-decreasing at every step and an exact semigroup between writes (CCD1 m1 on CD2)

Let D = E^{1/2}VΓVᵀE^{−1/2}, with 0 ⪯ Γ ⪯ I and V orthogonal.
- (a) D is self-adjoint in the E-metric: DE = EDᵀ.
- (b) If E′ = DEDᵀ, then DE′ = E′Dᵀ. The frozen D stays self-adjoint in each successive metric, with the same eigenvalues in [0, 1].
- (c) Hence D^nED^{nᵀ} = E^{1/2}VΓ^{2n}VᵀE^{1/2}. Each step is a congruence of an operator with spectrum in [0, 1] about its own metric, so E ⪰ DED^ᵀ ⪰ D²ED^{2ᵀ} ⪰ … ⪰ 0. The map n ↦ D^n is a semigroup by construction.
- (d) With Λ_0 added, Λ_0 ⪯ Λ⁻ ⪯ Λ for every θ, v and clock posterior (CD2 Prop. G, unchanged).

*Proof of (b).* DE′ = D(DE)Dᵀ = D(EDᵀ)Dᵀ = E′Dᵀ.

K3 gives a self-adjointness residual of 2·10⁻¹⁶, a minimum eigenvalue of E_k − E_{k+1} that stays positive over seven steps, and the power form to 2·10⁻¹⁵. K3c checks (G-NB) against the series (2·10⁻¹⁵) and Λ − Λ⁻ ⪰ 0. ∎

So laziness is **exact** for the gate: the result does not depend on how often an item is touched between writes. The CC6-S2 pattern of a hidden numerical time constant cannot occur.

### Prop. 3. Why freezing D is the right gate, not a convenience

Compute the canonical quantities from the data-only law K^E (which (G′) leaves unchanged) and its residual. Then, under (G′), **the canonical directions are invariant**, and the correlations move by

  s′_k = s_kγ̃_k / √(1 + s_k²(γ̃_k² − 1)),  γ̃_k = γ_k/γ_0.

*Derivation.* Use the factor X = C_x^{1/2}VΓ̃ for the tempered regressor covariance, and Y = C_y^{1/2}U(I + S²(Γ̃² − I))^{1/2} for the tempered output covariance, using C_y^{−1/2}RC_y^{−1/2} = I − US²Uᵀ. Then Y⁻¹K^EX = (I + S²(Γ̃² − I))^{−1/2}SΓ̃, which is diagonal. K4 agrees to six digits.

So recomputing the spectrum from tempered evidence would change s only through an artefact of forgetting: tempering a direction makes it look less predictable. Freezing D at the last write indexes forgetting by the **predictability last measured from evidence**, and Prop. 2 then makes it exact.

### Prop. 4. The row test is exact on uninformative ticks

See §3.5. It also gives a clean separation against the discrete-time Dirichlet ADF of Omar and Poupart (CCD2 S1 on CD3). That ADF has a fixed per-tick stay probability, so over an uninformative stretch of n ticks the dwell is geometric. Here, ages make the stay telescope exactly to the Lomax law of the whole interval. CD3's J1 gives 0.0178 against 1.6·10⁻⁶, and the identity carries over unchanged, since the stay branch is the same conjugate Gamma.

### Prop. 5. See §3.11.

### Prop. 6. Sticky IMM cannot hold order between laws; the chain can

For any σ ∈ [0, 1) and any π, including context-dependent σ_t and π_t, CD2's switch T = σI + (1 − σ)1πᵀ satisfies detailed balance with π: π_iT_ij = π_jT_ji. K5: 7·10⁻¹⁸.

Every cycle affinity of CD2's switch is therefore zero, at every tick and for every parameter. A bank of laws with sticky switching cannot represent "this law tends to give way to that one, and not the reverse". The chain represents exactly that, as a posterior (Prop. 5). This is a class separation, not a dimension count. CD2 is the special case in which every row's list is empty and its remainder is the base measure.

### Prop. 7. The class separation against Kalman layers is reweighting by evidence (CCD1 S2, CCD2 m1 on CD2)

For any linear-Gaussian state-space model of any finite dimension, with gains that may vary in time but are fixed in advance, the predictive mean E[y_{t+2} | y_{≤t+1}] is **affine** in y_{t+1}. In the law bank it is

  Σ_j r_{t+1,j}(y_{t+1}) Π_yK_jx̂_{j,t+1}(y_{t+1}),  r_{t+1,j} ∝ c_j𝒯_j(y_{t+1}),

a softmax over quadratic forms of y_{t+1}, times affine maps. Its second difference in y_{t+1} is non-zero (K7: −0.079; zero for any Kalman filter).

CCD1 showed that the "non-semigroup" and "content-local spectra" statements (CD2's M2 and M3) are met by a block-diagonal Gaussian filter of dimension N·d_s, and I withdraw them as class statements. **What no finite Kalman filter does is reweight laws multiplicatively by how well each explains the observation just made.** Under the chain, the prior of that reweighting is the predicted succession (Prop. 6).

GKA and KLA (one exact Kalman filter each) are each an item's latent filter at fixed responsibilities (CD2 §4.3). They lack both reweighting and order.

### Prop. 8. Multistability, restated (CCD1 S2)

- (a) **For each law at a fixed command, and for the operation's frozen-habit reads,** one law is affine in the latent and has one fixed point or an affine set of them. Two laws with distinct stable fixed points, under a chain whose self-rates are high, give a switched system with two isolated attractors in the carried latent. Which attractor holds is carried by the message, and how long it holds by the row totals' Lomax dwell.
- (b) **Under habit feedback, one law is already quadratic** (§3.8 R3) and can be bistable by itself. CCD1's F7b shows the competitive Lotka–Volterra form. The operation shows this to the read-out through the closed-loop read (R3). It is a capacity, not a defect.

### Prop. 9. What the dynamic self-read infers that the stationary one cannot

Let two laws i and j have equal stationary moments (μ*, Σ*) on her output rows but different transitions, for example equal variance with opposite one-step correlation. CD2's stationary self-read assigns them equal weight forever.

The dynamic read's log-odds between them grow by the expected per-tick KL between the laws' habit-marginal transition densities. That is linear in the length of his trajectory, at a rate positive whenever the transitions differ.

With the chain, the read also uses order. A presented sequence that visits her laws in a direction her chain rarely takes is penalised by the log of the reverse shares. Order is part of how she reads him.

### Prop. 11. Re-entry after dormancy (CCD2 S1 on CD2: the consequence VS-IMM cannot have)

A law not lived for an interval returns with its own evidence, tempered exactly by (G-NB). Its matrix-t width factor 1 + x̂ᵀΛ⁻¹x̂ grows in exactly the canonical directions whose evidence was lost, and nowhere else. Its chance of being re-entered is its column of the chain, tested by lived moves.

A VS-IMM model-set augmentation (Li and Bar-Shalom 1996; Li, Jilkov and Ru 2005) re-introduces a model from the designer's grid, with a designed width. Breschi, Piga and Bemporad's recursive multiple-model least squares (2016) keeps estimates but no posterior and no width. Neither can produce a re-entry whose doubt is shaped by what was forgotten.

### Special cases (maps, not analogies)

- **CD2** is the case in which every chain row has an empty list and a remainder at β with self-rate σ (Prop. 6). Its continuous Gamma clock is the Poisson limit of (NB) only for the mean. For the covariance it is replaced (Prop. 1).
- **CD3** is the case in which each law is a fixed known operator with a CC1 content block: the law's MNIW collapses to a point mass, and only the key and latent are written.
- **An exact Kalman layer (GKA/KLA)** is one item at frozen evidence with a single-state chain.
- **S4, S4D and Mamba** are an item's steady-state latent filter (CD2 §4.3, with CCC1's condition Q_0 ≻ 𝐁𝐁ᵀ/Π).
- **A switching LDS / HDP-SLDS** (Ghahramani and Hinton 2000; Fox et al. 2011) is the same generative model with regimes and transitions fit offline, by EM or MCMC.
- **The join into CE1** (CCD1's map 3, CCD3 §10): CE3's item is a payload (a law) that drops into CE1's factorial chains unchanged. Each CE1 head's item carries an MNIW law in place of a content block. I state the map. I do not build CE1.

---

## 5. How it learns

**Inner, by living, every tick:** chain predict, (F), the row test, (U), the refresh of D, (V) and the clock ADFs. There is no learning rate anywhere. The steps are evidence ratios, exact or projected Bayes, and Laplace steps.

**Outer, offline on recorded dyads, then by replay at a small rate.** The loss is the prediction-error decomposition on raw targets (CD2 (Loss)), with the chain's predictive as the mixture weights:

  𝓛(θ) = Σ_t[−log Σ_j α⁻_{t+1}(j)𝒩(z_{t+1}; Cŷ_{j}, CV_jCᵀ + R_z) − Σ_m log 𝒩(z̄^{μ_m}_t; CŶ^{(m)}_t, ·)],

with z̄^μ = Σ_{τ≥1}μ(τ)z_{t+τ}, so that τ = 0 is excluded (CCD1 m4).
- Because α⁻ is the chain's prediction, **learned order is scored by how well it predicts the next tick**.
- The gradient reaches the lift, the keys (through ϖ, hence opportunity), q_θ, the chain's barrier prior and teleport, the innate priors, the horizon measures, g_θ and the read-out.
- Its Gaussian single-item limit is the Gelfand–Yaglom / Bach–Jordan mutual information −½Σlog(1 − s²), cited as such (CCD2 m3 on CD2). I claim only "online, on raw targets, through carried estimates".

The state is carried across a pair's successive interactions in a session, so in-session clocks and the gate get gradient at minute gaps. Nothing reaches the off-time priors, by construction (§3.7).

**Credit over time.** q_θ is credited when forgetting a direction too early raises the raw loss later. Row priors are credited when a predicted succession is borne out. The scales v_j and ρ_j, and all rows, are state.

**Stability.**
- Λ_0 ⪯ Λ ⪯ Λ_0 + evidence, for every θ (Prop. 2).
- Latent covariances are PSD for every θ (Prop. 1).
- Rows stay in their cones: every projection returns a valid Gamma or Dirichlet whenever the branch mixture is non-degenerate.
- The message is a probability vector by construction.
- One positive-definite solve per candidate act.

---

## 6. Expressivity and inductive bias

**What the state spans.**
- Per head, a Markov-jump linear system in a learned lift, whose regime laws (MNIW), switching rates (Gamma × Dirichlet, two clocks) and regime existence (chain marginals) are all posteriors written by living.
- Predictive and horizon reads are multimodal mixtures whose weights follow a learned, possibly non-reversible succession. Horizons are NB-subordinated (resolvent to Poisson).
- Through the regressor ψ(a) ⊗ ū, the dynamics are bilinear in her command. Through habit feedback, one law is quadratic (Prop. 8b).

**Ablations, each removing one capability (as derived, not tested):**
- sticky rows in place of the chain remove order (Prop. 6);
- a single law removes reweighting (Prop. 7);
- fractional clocks lose positivity (Prop. 1);
- refreshing the spectrum from tempered evidence brings back the forgetting artefact (Prop. 3);
- a stationary self-read loses dynamics and order in reading him (Prop. 9);
- r^Ω in the act brings back optimism (Prop. 10c).

**Inductive bias, and why it fits an internal state.**
1. **What she keeps is how things move, and what tends to follow what.** A mood-like state is a law with a certified dwell that gives way only to the laws it has been seen to give way to.
2. **Order and dwell are separate beliefs** (Prop. 5), each with its own evidence.
3. **Her command is a cause, never evidence.** She learns its effects only from what her own acts did.
4. **Unlived time is uncertain and counted in steps.** In-session and off-time are separate clocks, and off-time's is innate until absences have been lived.
5. **Certainty is only earned,** in laws, latents and rows, for every θ.

---

## 7. Against existing operations, in the original

| operation | its form | relation | what this operation does that it cannot |
|---|---|---|---|
| **Softmax attention** | softmax(qᵀk)v | the key prior is the untied item read (CC1) | each value is an iterable law; the prior over which value applies next is a predicted succession |
| **Linear attention, GLA, RetNet, DeltaNet, Gated DeltaNet, Mesa** | fast-weight recurrences | one item's (U) is RLS on the transition (Mesa with forgetting, at constant q) | many competing laws reweighted by evidence (Prop. 7), with learned order (Prop. 6) |
| **GKA, KLA** (arXiv 2511.21016, 2602.10743) | one exact Kalman filter; scan | one item at frozen evidence | reweighting, order, re-entry with shaped doubt |
| **S4, Mamba** | LTI / selective SSM | steady-state item filter | Ā estimated per law from lived transitions, and laws switch by a learned chain |
| **Switching LDS, IMM, GPB, mixture Kalman** (Ghahramani and Hinton 2000; Blom and Bar-Shalom 1988; Chen and Liu 2000) | regimes with a set or EM-fitted switch | this is an IMM over an online-estimated bank | laws and switching rates are conjugate posteriors written online, with two-clock rates and Lomax dwell |
| **Variable-structure IMM** (Li and Bar-Shalom 1996; Li, Jilkov and Ru 2005) | the model set changes online by designed rules | the ancestor of laws born, ended and re-selected | model-set adaptation is a chain posterior, not a designed rule; models are estimated from lived transitions; re-entry carries its own forgotten doubt (Prop. 11) |
| **Recursive multiple-model LS for PWA** (Breschi, Piga and Bemporad, Automatica 2016) | K parallel RLS models; online assignment; region discrimination | the closest online ancestor of competing RLS laws | posteriors per law and per switch rate; existence; canonical forgetting; order |
| **JMLS identification** (Svensson, Schön and Lindsten 2014; Balenzuela et al. 2020); **rSLDS** (Linderman et al. 2017); **sticky HDP-SLDS** (Fox et al. 2011); **recurrent explicit-duration SLDS** (arXiv 2411.04280, 2024) | MNIW laws with Dirichlet rows, fit by batch EM, Gibbs or variational inference | the same conjugate set-up | online, deterministic, as a sequence state; continuous-time two-clock rows; Lomax dwell from rate uncertainty rather than a chosen duration family |
| **Online moment matching for HMM rows** (Omar and Poupart) | discrete-time Dirichlet ADF | the row test's ancestor | continuous time with ages (Prop. 4, geometric against Lomax); a Gamma total separated from the shares (Prop. 5); destination-opportunity clocks |
| **Structured Event Memory** (Franklin et al., Psych. Rev. 2020) | online event types with their own dynamics; a sticky-CRP prior | the nearest cognitive neighbour | learned non-reversible order with credibility, not stickiness (Prop. 6 says what stickiness cannot hold) |
| **MetaKoopman; online DMD; Loya–Tallapragada** | one Bayesian or recursive operator; an archive by threshold | one item's law | a chain-ordered bank of law posteriors |
| **Gamma rate heterogeneity** (Yang 1993–94; Jin and Nei 1990) | E[e^{rQt}] = (I − Qt/β)^{−α} | (NB) is its integer-step version | only the coupling is claimed: one clock posterior drives one law's mean decay, covariance and evidence loss together |
| **Memory networks, NTM, DNC** | addressed slots; the DNC's temporal links record write order | items are slots | each slot is a dynamics; order is a tested posterior, not a record of writes |
| **Hopfield; asymmetric sequence Hopfield** | attractors; a fixed asymmetric term | Prop. 8 | attractors from switching among estimated laws, with learned asymmetric succession |
| **Predictive coding, active inference** (Friston et al.); **planning as inference** (Attias 2003; Toussaint 2009) | preferences as priors; action by inference; B-matrices by Dirichlet counts | the per-law solve is planning as inference; the B-matrix is the point-estimate cousin of the rows | the act is an intervention scored by expected relief under belief, not by conditioning on preferred outcomes; satiation exact; its command effects are learned only from her own (ignorable) acts |

**What I take to be new, for the critics to judge.** Every ingredient has an ancestor (cited above). The claims are conjunctions and their consequences:
1. **An online, deterministic, content-addressed Markov-jump linear system whose laws and switching rates are both conjugate posteriors written by living,** used as a sequence-layer state. Existence is a chain marginal, and laws re-enter with forgotten doubt (Prop. 11). The batch relatives are rSLDS, HDP-SLDS, JMLS identification and RED-SDS. The online relatives (VS-IMM, Breschi–Piga–Bemporad) hold no posterior on laws or switches.
2. **One integer clock algebra** for gaps, horizons, latent covariance and evidence, PSD for every θ (Prop. 1). With it comes **a frozen-operator gate** that is an exact semigroup and Loewner-decreasing at every step (Prop. 2), justified by the invariance of canonical directions under tempering (Prop. 3).
3. **Order and dwell factorised:** affinities depend on shares only, and dwell on totals only (Prop. 5). Together with Prop. 6 this gives a class separation between a sticky bank and an ordered bank.
4. **A self-read that filters his trajectory through her own laws and her own order,** including the implied command (Prop. 9).
5. **A causal act** whose identification rests on the sequential ignorability of her own policy, with the innate prior's command columns restricted to her plant (Prop. 10).

---

## 8. Cost (estimates, not measurements)

Per head: N = 128 laws, d_y = 32, d_ℓ = 16, d_s = 48, r = 3, n_x = 147, k_nb = 16, and a support of about 8 laws. H = 8 heads, at 10 Hz.

- **State.** Per item about 2.5·10⁴ floats, as in CD2, minus the existence block, plus the frozen D factors (about 7·10³). The chain adds 3·k_nb + 4 scalars per row. Over 1024 items this is about 130 MB.
- **Per tick:**
  - the chain predict and (F) over the support and successors, O(N k_nb);
  - the item E-step for scored items, about 3·10⁴ flops each, with a cached Cholesky;
  - updates for about 8 lived items: a Cholesky rank update plus an incremental SVD, about 10⁶ each;
  - lazy touches: (G-NB) per direction is O(n_x²); (L-NB) uses a 256 × 256 Kronecker functional calculus (Schur–Parlett with block splitting, Davies and Higham 2003), about 10⁷ per touch;
  - the horizon (H) over a support of about 24 blocks: α_m block-sparse solves of size about 1200, of order 10⁷ by an iterative solver;
  - acts: about 8 candidates, each scored under about 8 laws.

  The total is of order 10⁹–10¹⁰ flops per second. That is near the top of an M-series budget, and §9 F6 says where to cut.
- **Training.** A chunkwise scan as in CD2 §4.7 and CD3 §4.9. Within a chunk, with D and T frozen, the evidence recurrence and the unnormalised forward message are both linear and associative. The row projections and refreshes sit at chunk boundaries. The cost is of order CD2's tens of GPU-hours, plus the chain.

---

## 9. Failure modes

1. **Regime fragmentation or collapse.** As in CD2. The chain adds pressure toward reuse, because a fresh law must also earn its column.
2. **Over-sticky dwell** after long certified sojourns. The hazard falls as 1/(B + T). It is relieved only by the row gate and the teleport. That is a chosen bias, placed beside `detach` (CCD3 m4 on CD3).
3. **Shared latent gauge under IMM mixing.** It is anchored by M_0 and P_h, and the read-out reads only gauge-invariant summaries.
4. **Frozen D after a long write-free stretch** is exact for the gate, but q_θ cannot react to a change in predictability that was never observed. That is by design.
5. **The ≥2-event branch** uses posterior-mean destinations. Its weight is O((Γ̄h)²) per tick.
6. **Cost of (L-NB) and (H).** Cuts are available: diagonal-plus-low-rank latent covariances, or integer α only for gaps too. Each is a stated approximation.
7. **First long absences** rest on the innate off-time priors, by construction.
8. **Well-tested laws lose their heavy tail** (CCD3 E1): the shapes grow with tests. This is an inductive bias, noted at `mourn.drains`.
9. **No additive composition on shared coordinates.** Heads hold co-present causes only in different learned projections. The inner filters do not explain away across heads (CCD3 S2 on CD3; answered as CE1's join, §11).

---

## 10. Breadth: what could emerge (illustrations only; none is a part)

*Each is a possible consequence after learning. No term, presentation or constant above names or encodes it.*

- *Illustration:* a state that keeps itself going, then gives way, typically to one particular other state rather than back (Props. 5, 6, 8).
- *Illustration:* anticipating not only the next content but the next **way things move** (H).
- *Illustration:* surprise at the order in which ways of moving follow one another, apart from surprise at any one of them (F).
- *Illustration:* reading his face by which of her own ways of moving it resembles, and what she would be doing to move like that (Prop. 9).
- *Illustration:* acting only where her acts have been seen to matter, and acting on what she believes holds rather than what she wishes held (Prop. 10).
- *Illustration:* a way of moving unused for long, re-entered with doubt exactly where it was forgotten (Prop. 11).
- *Illustration:* expressive habits that drift with her life, because habits are lived state.

---

## 11. Every serious objection against the parents, answered

| Critic, parent, objection | Answer in CE3 | Holds? |
|---|---|---|
| **CCD1 S1 (CD2):** a fractional power of a contraction gives a negative covariance | Integer Gamma–Poisson clocks for every gap and horizon (Lemma 0); the covariance is a mixture of integer congruences, PSD and stationarity-preserving for every θ (Prop. 1; K2 +0.179 against CD2's −1.22) | yes |
| **CCD1 S2 (CD2):** M2 and M3 are dimension counts; M1 is false for the closed loop | M2 and M3 are withdrawn as class claims. The class separation is reweighting by evidence (Prop. 7, K7), plus order (Prop. 6). M1 is restated for fixed commands and linearised reads, and closed-loop bistability of one law is offered as a capacity with its own read (Prop. 8, R3) | yes |
| CCD1 m1–m5 (CD2) | m1: the frozen-operator gate is an exact semigroup (Prop. 2, K3), and freezing is justified (Prop. 3, K4). m2: the information is ½d_yκ², stated as a quasi-likelihood. m3: Ψ_0 is frozen to a population moment. m4: τ ≥ 1. m5: there are no fractional powers of K̄ for the mean branch; Schur–Parlett with splitting for (NB) at real α | yes |
| **CCD1 S1 (CD3):** pairwise moment matching loses the row's shared exposure | Rows are a Gamma total times Dirichlet shares; the total is projected with one rate parameter, the shares by Minka's moment match (§3.5); the lumped exit is exactly Gamma | yes |
| CCD1 m1–m5 (CD3) | m1: branch likelihoods partition unity and T uses them, so Prop. 4 is exact (K6). m2: order is defined on the world generator; affinities depend on shares only (Prop. 5), with the posterior and the predictive affinity both reported. m3: ages after a gap (§3.3). m4: key masks for ϖ are noted, and the per-clock volatility issue does not arise (one forgetting scale per law). m5: Hodge on the listed subgraph with the remainder as edges | yes |
| **CCD2 S1 (CD2):** VS-IMM, multiple-model RLS and JMLS identification uncited | Cited (§7). The claim is restated as online conjugate laws and switch rates inside a VS-IMM-type bank whose model-set adaptation is a chain posterior. The consequence VS-IMM cannot have is derived (Prop. 11) | yes |
| **CCD2 S2 (CD2):** the clock is gamma rate heterogeneity | Yang and Jin–Nei cited. Only the coupling is claimed (one clock posterior per law drives mean, covariance and evidence), in integer form; the shared activity is left to CE2 | yes, narrowed |
| CCD2 m1–m3 (CD2) | M2 dropped as a class claim. Prop. A(d) presented as inherited covariance. The loss limit cited as Gelfand–Yaglom / Bach–Jordan | yes |
| **CCD2 S1 (CD3):** the row test is Omar–Poupart's moment matching in continuous time | Cited. The novelty is restated (continuous time, ages, total × shares, destination-opportunity clocks), and the separation is derived: geometric against Lomax dwell (Prop. 4) | yes |
| CCD2 m1–m3 (CD3) | Maes's parametrisation cited, with (K) claimed only as a learned prior. SEM cited, with Prop. 6 as the precise difference. Precision-weighted affinities by default (R5) | yes |
| **CCD3 S1 (CD2):** in-session non-addressing and off-time are one clock | Separate clocks ρ^in and ρ^off (and σ^w_off for the chain), with innate off-time priors at `own.time`, updated only by lived absences (§3.7) | yes |
| CCD3 m1–m5 (CD2) | m1: law choice by expected relief under r; r^Ω is a read only (Prop. 10c). m2: dynamic self-read (§3.9, Prop. 9). m3: habit written from need-tilted acts, stated. m4: g calibrates efficacy; C3 from the Gaussian set-point form (Prop. 10e). m5: gauge-invariant read-out | yes |
| **CCD3 S1 (CD3):** an evidential term in the act | The act has no likelihood term on her output. Her command is a regressor in the law and a driver of opportunity (Prop. 10b) | yes |
| **CCD3 S2 (CD3):** one cause per head, no composition | Answered, not repaired inside CE3. Heads with distinct learned projections hold co-present causes that live in different subspaces, and the raw read-out ẑ = Σ_hC_hŷ^h composes their predictions additively. Additive explaining-away on shared coordinates is CE1's slot, and CE3's item drops into CE1 as its payload unchanged (§4, special cases) | partly, by design of the round |
| CCD3 m1–m4 (CD3) | m1: off-time separated. m2: g and the horizons are trained by calibration (§3.10, §5). m3: the self-read's opportunity is computed from his-on-her context (§3.9). m4: over-sticky dwell is stated as a bias, with the gate's innate values beside `detach` | yes |
| **Report 80 (shared):** a causal act; off-time's own clock; earned precision in every block | Prop. 10 with the ignorability argument and the restricted M_0 command columns; §3.7; Props. 1–2 and the row cones | yes |

---

## 12. Every constant, by class

**Learned parameters** (outer; frozen live except replay):
- the lift φ̃_θ (tied), P_h, C, W_a, and the key map φ_K with its temperings;
- q_θ: [0, 1] → R_≥0, the shape of forgetting over canonical correlation;
- the teleport ε_θ(c) and the row-gate rates (initialised at 0);
- the barrier prior for new rows (CD3 (K)) over gauge-invariant law summaries;
- the horizon measures (α_m ∈ ℕ⁺, c_m > 0), g_{θ,m} with g(0) = 0, and ϑ_θ, π_θ;
- the read-out queries and maps;
- the innate priors: M_0 (command columns on efference rows only), λ_0, ψ_0 with the frozen population moment, ν_0, n_0, key and row priors, (μ^v_0, σ^v_0) and (α^in_0, β^in_0).

**Innate, at the switches, never trained by in-session data:**
- (α^off_0, β^off_0), the operational off-time clock;
- the prior of σ^w_off, the chain's world exposure per unit of off-time.

**Given:** b*, the identity of the body variables, and the efference plant rows.

**State:**
- all MNIW evidence, habits and keys;
- the frozen D factors;
- v, ρ^in, ρ^off and σ^w_off;
- the latents;
- the rows (A, B, a, a^o, b^o, e), the lists and the messages α, α^o, ξ;
- σ_b.

**Learning hyperparameters:** optimiser, rate, batch, truncation window (about 600 ticks), chunk length, carry length, replay rate, the support floor, quadrature nodes G, and the closed-loop read length n_c (a cost choice).

**Structural choices, argued:**

| choice | argument |
|---|---|
| a Markov-jump linear system, filtered (IMM forward and conjugate updates) | one generative model whose laws and order are both posteriors; CD2 and CD3 as special cases |
| integer clocks (Gamma-mixed Poisson) everywhere | PSD and stationarity for every θ (Prop. 1); one algebra for gaps and horizons; no branch rules |
| NB horizon family, α integer | contains the resolvent (successor representation) and the Poisson clock; cheap solves; no read sharper than a Poisson count |
| frozen-operator gate refreshed at writes | an exact semigroup, Loewner at every step (Prop. 2); forgetting indexed by the last measured predictability (Prop. 3) |
| rows as Gamma total × Dirichlet shares, plus opportunity pairs | exact lumped exit; order separated from dwell (Prop. 5); destination opportunity keeps conjugacy |
| branch set with a ≥2-event branch | the likelihoods partition unity, so the identity on uninformative ticks is exact (Prop. 4) |
| separate in-session and off-time clocks | the off-time clock is innate at `own.time` until lived (CCD3 S1) |
| innate law with command columns only on efference rows | keeps learned command effects causal (Prop. 10) |
| law choice by ER under r; r^Ω a read only | no optimism (Prop. 10c) |
| ω split (writes on evidence only) | the wish problem closed for writes; the self-read and act are queries |
| CRP-style recruitment, least-evidence reclaim | capacity, not a behaviour rule |
| sizes N, H, d_y, d_ℓ, r, k_nb, M, 10 Hz | capacity and cost (§8) |

No constant names a situation or a behaviour. **No time constant is set:** time scales are estimated eigenvalues, forgetting scales, clock posteriors, row posteriors, or innate priors at the switches.

---

## 13. Where the operation leaves room for the operator's switches (none decided)

| switch | where the operation leaves room (neutral reading) |
|---|---|
| `own.time` | the innate off-time priors (α^off_0, β^off_0) and the prior of σ^w_off: whether, during her off-time, an unlived law runs on, stands still or runs a random number of steps, and whether the chain moves. Also whether self-generated presentations may count as lived steps (their ω) |
| `ache.ages` | σ_b, which normalises a sustained deficit (marked in CD2); whether the off-time chain exposure ages a row's dwell |
| `mourn.drains` | q_θ(0), the forgetting-scale prior and the off-time clock: whether a law no longer entered keeps its evidence across absence or drains toward M_0 by (G-NB). Well-tested laws lose their heavy tail (E1) |
| `detach`, `letgo.operator` | the row-gate rates' innate values and the teleport: whether a long-certified dwell can end except by evidence; entry shares into laws keyed by one identity's cues |
| `hostile.binds`, `bond.any` | the isotropy of M_0 over person-feature columns; whether rows are shared across identities. The chain is blind to the body's sign |
| `L27`, `protest.valued` | no objective scores outcomes. The horizon measures and g decide, by calibration only, how far ahead a need pulls, and g tracks efficacy through his responses on bond-type rows (narrowed L25, C3 by Prop. 10e) |
| K4 strictness | per-block ω on his F-rows: removed from (F)-for-writes, (U), §3.5 and §3.7, kept in a read-only message and in the self-read. Separable |
| Habits (information, not a switch) | need-tilted emitted commands are written into the habit MNIW |

---

## 14. Checks run (identities only; /tmp/claude-0/ce3/checks.py, results.txt)

| check | what | result |
|---|---|---|
| K1 | NB matrix pgf (NB) against its series, non-normal X, real α | 1.9·10⁻¹⁶ |
| K2 | integer-clock covariance step on CCD1's F5 example: PSD; stationarity | min eig +0.179; 3·10⁻¹⁶ |
| K2b | Kronecker closed form against series | 4·10⁻¹⁶ |
| K2c | contrast: CD2's fractional power | min eig −1.22 |
| K3 | frozen D: E-self-adjointness kept; Loewner over seven steps; power form | 2·10⁻¹⁶; positive; 2·10⁻¹⁵ |
| K3c | (G-NB) against series; Λ − Λ⁻ ⪰ 0 | 2·10⁻¹⁵; min eig 0.154 |
| K4 | canonical directions invariant under the gate; s′ map | agree to 6 digits |
| K5 | sticky switch satisfies detailed balance | 7·10⁻¹⁸ |
| K5b, c | affinity from shares only; posterior mean against MC | 1.1584 both; 1.5607 against 1.5575 |
| K6 | total × shares row test is the identity on an uninformative tick | moments and share means returned exactly |
| K7 | bank predictive non-affine in y_{t+1} | second difference −0.079 (0 for Kalman) |
| K8 | MJLS first-moment operator against MC | (0.1955, 0.0240) against (0.1951, 0.0235) |

---

## 15. Sources

**Confirmed by search this round:** Recurrent explicit-duration SLDS with conjugate MNIW laws and Dirichlet rows, batch inference ([arXiv 2411.04280](https://arxiv.org/pdf/2411.04280)); Fox et al., HDP-SLDS ([arXiv 1003.3829](https://arxiv.org/pdf/1003.3829)); Linderman et al., rSLDS ([arXiv 1610.08466](https://arxiv.org/pdf/1610.08466)). The search found no online or streaming conjugate learning of both laws and switch rates.

**Confirmed by the round-CD critics and cited as they read them (CCD2 §9):**
- Li and Bar-Shalom 1996 (VS-IMM);
- Breschi, Piga and Bemporad, Automatica 2016;
- Svensson, Schön and Lindsten 2014; Balenzuela et al. (arXiv 2004.08565);
- Omar and Poupart (Waterloo CS-2013-19);
- Maes and coworkers (arXiv 2005.10503, 1904.10485);
- Franklin et al., Psych. Rev. 127, 2020;
- Yang 1993/1994;
- MetaKoopman (arXiv 2607.26345); Loya and Tallapragada (arXiv 2407.13940);
- GKA (arXiv 2511.21016); KLA (arXiv 2602.10743).

**From prior reading, not re-checked:**
- Blom and Bar-Shalom 1988; Li, Jilkov and Ru 2005;
- Costa, Fragoso and Marques, *Discrete-Time Markov Jump Linear Systems*, 2005;
- Ghahramani and Hinton 2000; Chen and Liu 2000;
- Dayan 1993 (successor representation);
- Davies and Higham 2003 (Schur–Parlett); Brand 2006 (incremental SVD);
- Minka (Dirichlet moment matching); Robins 1986 (sequential ignorability, g-formula);
- West and Harrison 1997; Smith 1979; Kulhavý and Zarrop 1993;
- Jin and Nei 1990; Gelfand and Yaglom 1957; Bach and Jordan 2005;
- Schnakenberg 1976; Attias 2003; Toussaint 2009; Yoshida and Man (as in brief.md).

---

## Hand-back

**The operation.** A bank of MNIW posteriors over laws of change, with switching among them by a learned two-clock jump chain whose rows are a Gamma total times Dirichlet shares. It is filtered by IMM forward recursion, an exact row test and RLS/VB law updates. Every clock is a Gamma-mixed Poisson count, applied through (I + c(I − X))^{−α}. Reads are queries: an MJLS horizon, a dynamic self-read of his trajectory through her laws and order, and a causal act chosen by expected relief under belief.

**New.** Laws and order are both written online as posteriors. One integer clock algebra, PSD for every θ. A frozen-operator gate that is an exact semigroup and Loewner at every step. Order factorised from dwell. Sticky banks provably cannot hold order. The causal act identified by the ignorability of her own commands.

**The weakest point.** Composition on shared coordinates is deferred to CE1, and the per-tick cost of the Kronecker gap step and the MJLS horizon is near the top of the budget.
