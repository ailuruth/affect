# EA2: a store of lived futures, read from both seats

Designer EA2, round EA, phase 2 (slot: a growing memory read by attention). 2026-12-21. No experiments, no data opened; a private shape check of the forward pass in /tmp/claude-0/EA2/ ran once and is not evidence.

## The operation (three equations)

For seat s ∈ {●, ○} (● her own seat, ○ his seat run by her own weights; s̄ is the other seat), frame t, elapsed time δt_t, and slots j of her store M:

**(1) Read.**  m^s_t = W_v Σ_j softmax_j( 1ᵀb_{j,t−1} + ½ 1ᵀlog λ_j − ½ Σ_c π^s_{t,c} λ_{j,c} (q^s_{t,c} − k_{j,c})² ) v_j

**(2) State.**  h^s_t = e^{−Δ^s_t a} ⊙ h^s_{t−1} + (1 − e^{−Δ^s_t a}) ⊙ (B z^s_t + C m^s_t),   Δ^s_t = δt_t · softplus(W_Δ [h^s_{t−1}; m^s_t] + b_Δ)

**(3) Write and forget.**  M_t = top_{N_max by 1ᵀb}( { (k_j, λ_j, κ_j, v_j, Γ_t b_{j,t−1} − δt_t κ_j e₁ + Σ_s r^s_{t,j} β^s_t) }_{j ∈ M_{t−1}} ∪ { (k_{t−H}, λ_{t−H}, κ_{t−H}, Y_{t−H}, (log σ(g_{t−H}), 0)) } )

where r^s_{t,j} is the softmax weight inside (1), Γ_t = diag(1, e^{−δt_t ρ}), e₁ = (1, 0), and Y_{t−H} is what actually followed frame t−H in the H frames since (both people's features, writer first; defined below).

**Projections** (each is one linear map followed by a named primitive, the way Q = XW_Q is in attention; none is a further equation). With z^s_t = [φ(f^s_t); φ(f^{s̄}_t); p_t] the seat's input and u^s_t = [h^s_{t−1}; z^s_t]:
- query q^s_t = W_q u^s_t; query precision π^s_t = softplus(W_π u^s_t);
- at birth, from her own seat at τ = t−H: key k_τ = W_k u^●_{τ+1}, key precision λ_τ = softplus(W_λ u^●_{τ+1}), hazard κ_τ = softplus(w_κ · u^●_{τ+1});
- birth gate g_τ = w_g · [h^●_τ; sg(ε_τ)], with ε_τ ∈ ℝ² the per-person prediction loss the operation incurred for frame τ (computed anyway by the objective, stop-gradient);
- use gains β^s_t = W_β^s h^s_t ∈ ℝ² (signed, learned).

**Output** (a stated MLP, not an equation): ŷ^s_t = MLP_dec([h^s_t; m^s_t]) gives the mean and log-variance of Y^s_t, both people's features at five horizons, in the seat's order (self, then other). The live face and voice are driven from the self half of ŷ^●_t at the first horizon.

**In words.** She keeps a store of moments she lived. Each slot holds a key describing the moment as her own seat saw it, a per-coordinate sharpness, a learned lifetime, and, as its value, **what actually happened in the four seconds after it**, to her and to him. A slot is born four seconds late, once its future is known. Each frame she reads the store twice with one set of weights: once from her own seat ("what followed moments like this, for me and for him"), and once from his seat ("what followed when I was where he is now"). The read changes her fixed-size present state; the present state sets the next query and the speed of her internal time. Each slot's standing in the softmax is a two-part learned bias: a log-mass that drifts down at the slot's own learned rate and can be raised or lowered by use, and a use trace that recovers. The weakest slots are dropped when the store is full. Nothing names what a slot is about; what is kept, for how long, and what reading does to it are all trained.

## 1. Shapes, parameters, cost

### Inputs per frame (100 ms, both people; from training/data/loader.py)

Per person, f_t has three parts:
- 73 continuous: face_bs [52], head_deg [3], head_xyz [3], voice [9] with nan → 0 plus one f0-present flag [1], speech, vad, word_onsets, stt_word_emits [4], face_present [1]. Each is z-scored with train-split statistics.
- text_last [384] (MiniLM).
- Mimi codes [32], dequantised by the frozen Mimi codebook to the 512-d embedding (training/data/mimi.py `dequantize`). Codes of −1 become zeros.

Presence p_t ∈ [0,1]²: face_present of each person (voice presence is already in the f0 flag and the VAD).

Encoder φ (shared by both people and both seats): φ(f) = LayerNorm(W_c f_cont + W_t f_text + W_m f_mimi + b), giving d_x = 64. So z^s_t ∈ ℝ^{130}.

### Targets and stored values

Y_τ ∈ ℝ^{730}: for each person (the writer first), the 73 continuous coordinates averaged over five horizon bins after τ: frames τ+1, τ+2..5, τ+6..10, τ+11..20, τ+21..40 (0.1 s to 4 s). That gives 2 × 5 × 73 = 730. H = 40. The stored value v_j is this raw vector. It is recorded data, not a function of θ, so stored values never go stale when the weights change. W_v is applied after the weighted sum, because it is linear.

### State

| Part | Shape | Notes |
|---|---|---|
| present state, two seats | h^●, h^○ ∈ ℝ^{256} each | diagonal selective recurrence (2) |
| store M | N ≤ N_max slots; slot = k ∈ ℝ^{32}, λ ∈ ℝ^{32}_{>0}, κ ∈ ℝ_{>0}, v ∈ ℝ^{730}, b ∈ ℝ² | 797 numbers per slot, about 1.6 kB in fp16 |
| prior slots | N₀ = 64 slots of the same form, learned parameters | the population's store she starts with |

**How the store grows and is bounded.** One slot is born per frame, for the frame H steps back. Its initial log-mass is log σ(g), which is never above 0, so a moment the gate passes over enters near log 0.001 and is among the first dropped. When N exceeds N_max (operator configuration; default 4096 live, 2048 in training), the slots with the smallest 1ᵀb are dropped. Because 1ᵀb is the slot's own additive term in the softmax logit, dropping slot j changes every read by at most its read weight, which is below e^{1ᵀb_j} / Z. Eviction therefore removes only what the read already ignores; it is a truncation of the softmax, not a new rule. How long the store spans is learned. It is not set by N_max/10 s: a slot born with a high gate and a small κ outlives thousands of births. In training, slots born inside the current chunk are exempt from eviction, so the birth gate always receives gradient.

### Parameters (d_x = 64, d_h = 256, d_k = 32, d_m = 64, decoder width 256)

| Parameter | Shape | Count |
|---|---|---|
| W_c, W_t, W_m, b, LayerNorm | 64×73, 64×384, 64×512, 64, 128 | 62.2 k |
| W_q, W_π, W_k, W_λ (+ biases) | 4 × 32×386 | 49.5 k |
| w_κ, w_g | 386, 258 | 0.6 k |
| W_β^●, W_β^○ | 2 × 2×256 | 1.0 k |
| ρ (use-trace recovery rate) | scalar | 1 |
| W_v | 64×730 | 46.7 k |
| a (decay rates, log-spaced 0.1 s to 1 h at init) | 256 | 0.3 k |
| B, C | 256×130, 256×64 | 49.7 k |
| W_Δ, low rank 320→16→256, b_Δ | | 9.5 k |
| prior slots (k, λ, κ, v, b) × 64 | 64 × 797 | 51.0 k |
| h₀ | 256 | 0.3 k |
| MLP_dec: 320 → 256 → 1460 (mean and log-variance of 730) | | 457.4 k |
| mixture weight head ω, memory variance σ²_mem | 321, 730 | 1.1 k |
| **Total** | | **≈ 0.73 M** |

### Cost per frame, live (both seats, N_max = 4096)

- Scores: about 3 · d_k · N_max · 2 ≈ 0.8 MFLOP.
- Weighted value sum: 730 · N_max · 2 ≈ 6 M multiply-adds.
- State, projections and decoder: about 1.2 M multiply-adds.
- **Total:** about 8 M multiply-adds per 100-ms frame (≈ 80 MFLOP/s). This is negligible on Apple silicon.
- Store: about 6.5 MB.

The operation is not a parallel scan: the query depends on h_{t−1}, and the bias depends on the read. Training therefore runs at the speed of a recurrent network (see §7).

## 2. Training data and objective

**Data.** Seamless Interaction, `official_split = train`, through `Windows`. The person-disjoint `v3_split` or `eval_disjoint` dev/test sets are used for evaluation. Other dyadic face-and-voice corpora count as "similar" data only if the operator extracts them with the same pipeline (training/data/), so that the features are identical.

**Episodes.** Every interaction of one pair in one session (index fields `vendor`, `session`, `persons`) forms a *pair episode*. Seamless records several conversations per session, but no order within a session (research/data-prep/seamless-spec.md §1.3: "No dates and no interaction order within a session"). So:
- interactions are concatenated in a random order each epoch;
- the gap between interactions is a learned δt_gap (one scalar).

The store and h are reset to (M₀, h₀) at the start of each pair episode. Each episode is run twice, once with A as "her" and once with B; each person has her own store.

**Objective.** One term, plus one optional term:

L = Σ_t Σ_{s∈{●,○}} −log[ (1 − ω^s_t) 𝒩(Y^s_t; μ^s_t, diag σ²^s_t) + ω^s_t Σ_{j∈top₆₄(r^s_t)} r̃^s_{t,j} 𝒩(Y^s_t; v_j, diag σ²_mem) ]  (+ λ_c L_NCE)

- Y^s_t is the 730-d future from frame t, in seat order: from seat ●, her future then his; from seat ○, his future then hers.
- (μ, σ²) come from MLP_dec, and ω^s_t = σ(w_ω · [h^s_t; m^s_t]).
- r̃ is the read weight renormalised over the 64 largest weights.
- Coordinates whose person has face_present < 0.5 in that horizon bin, or whose f0 is absent, are left out of every component's density. This is the marginal of a diagonal Gaussian, so it stays exact.
- Loss is reported in nats per frame per horizon.
- The second component is a **mixture of recalled futures**. Her prediction may literally be "one of the things that followed similar moments", with every branch kept, not their average (X3 A9: R117 DO3's finding that the mean of branches can be a future that never happens). This is the continuous, two-person analogue of kNN-LM's interpolation.

The optional term L_NCE is X2 I31 with shifted decoys. Given h^●_t, score his true next-second features against the same features shifted by ±2–20 s within the episode. The default weight λ_c = 0.1 is a training hyperparameter, not an operator switch.

**What is not trained here.** There are no body variables, needs or deficits in Seamless (X1 K1 caveat; X3 D6 caveat), so none are faked. The operation keeps two ports for them (§4).

## 3. Why this objective makes her state carry what the Principles ask

- **His future through her own body and her own life (Principle 3).** The ○ seat must predict his next four seconds, using her weights and *her* store. The only lived outcomes it can recall are hers, stored writer-first. Read from his seat, the "self" half of a recalled value is what happened *to her* after a moment that resembled where he is now, and it is scored against what happens to him. The loss is lowest when keys are written in a code where her moments and his are comparable, which is a code of her own body. Mirroring is not built in, nor prevented. If what followed her moments predicts what follows his, the read will use it; if not, the ○ read learns to weight the other half or the parametric component.
- **Expectation, recalled rather than computed.** Values are outcomes, so a good read *is* an anticipation, traceable to the slots behind it. The NLL rewards recall whenever a pattern recurs within an episode (the second time something happens), even once. A fixed-size state can do this only if it reserved capacity for that pattern in advance.
- **What she keeps is decided by what predicts.** The birth gate, the hazard κ and the use gains β receive gradient only through later reads that lower the loss. A moment lasts if its outcome keeps being useful, not because a rule calls it important. Habituation (β₂ < 0 with recovery ρ) and strengthening by use (β₁ > 0) are both reachable. Which one each kind of moment gets is set by data.
- **Arousal-like changes in processing without a variable (Principle 2).** Δ^s_t depends on the state and on what was just recalled (X2 I13), so the trained operation can speed up or slow down its own internal time. Valence and arousal are read out afterwards by probes on (h, r, Δ), never set, never fed back.
- **Content-dependent selection at the richness of attention** (brief.md, "Expressive structure"). What she perceives as similar to the present selects what she recalls and what she predicts. This structure lives over episodes (slots), people (seats) and time (each slot's own clock), not in scalar gauges.
- **One objective (Principle 10).** Everything above comes from one likelihood of two people's futures. No term is about a named situation.

What the objective cannot give, said plainly:
- **Long timescales.** Days and weeks of a relationship are not in Seamless. Its pairs last one session, and about 1.2 sessions per person (X1 §6). κ is learned only up to session scale.
- **Satiation.** Principle 6 needs body variables that Seamless lacks.

## 4. Ports and configurations the operator chooses (nothing decided here)

| Configuration | What it sets | Default for Seamless training |
|---|---|---|
| N_max | store capacity | 2048 training, 4096 live |
| horizons and H | the futures a slot holds | five bins to 4 s |
| store across sessions and restarts | whether M persists when she is restarted or her weights change | n/a in Seamless |
| long-gap clock | δt across hours or days; raw wall time or a warped c(δt) (X3 B7) | learned δt_gap between interactions |
| key refresh | when old keys are recomputed under new weights from the stored feature stream (X3 A7), for example in a replay pass | none within an episode |
| need port (query) | a deficit d enters only as q ← q + W_d d, W_d ≥ 0, zero at d = 0 (X3 D6, X2 I23) | off (no body in Seamless) |
| need port (read-out) | a read-time overlay on ŷ, which the state never reads back; the state is fed the need-free output (X1 K1, X2 I24) | off |

The need port in the query is the brief's "need-conditioned attention" in its narrowest form: a need may change which lived moments come to mind, never what they hold. Whether and when to open it is the operator's decision.

## 5. Comparison with existing operations

| Operation | What it shares | What this adds or does differently |
|---|---|---|
| **Softmax attention** (Transformer) | Read (1) is attention. With λ = π = 1, b_j = −½‖k_j‖², no bias dynamics and no eviction, (1) reduces exactly to softmax(qkᵀ)V (the q² term cancels in the softmax; X3 C1, checked by CCA1). | (a) Values are *futures*. A causal Transformer can recall "what followed the earlier moment like this" only with two layers forming an induction circuit (find τ, then attend to τ+1…). Here it is one hop. (b) Bounded cost with learned, per-item persistence instead of a context window. (c) Per-slot sharpness and query precision let partial or occluded evidence match by its present coordinates. (d) The same store is read from two seats. |
| **Memorizing Transformers** (Wu et al. 2022), **kNN-LM** (Khandelwal et al. 2020) | A large external (k, v) cache read by nearest neighbours; kNN-LM's mixture of a parametric and a retrieved distribution. | Their memories are FIFO and non-differentiable, and values are same-time hidden states or next tokens. Here eviction follows a learned, use-dependent bias, values are multi-horizon two-person futures, and the birth gate is trained. |
| **Neural Episodic Control** (Pritzel et al. 2017) | The nearest prior in spirit: a store whose values are outcomes (n-step returns), read by a kernel. | NEC stores scalar returns with LRU eviction and no learned key metric. Here values are the full futures of two people, so no reward is defined (Principle 6), the metric and lifetime are learned per slot, and the store is read from both seats. |
| **SSMs** (S4, S4D, Mamba) | Equation (2) is a diagonal selective SSM in ZOH form with δt in the step (X3 B7). | Its Δ is set by the state and the recall, not by the input alone (X2 I13). A fixed-size SSM state cannot recall many arbitrary past items exactly: associative recall needs state that grows with the number of items (Arora et al. 2023, "Zoology"; Jelassi et al. 2024). The store gives that one-shot recall. The cost is that the whole operation is no longer a parallel scan. |
| **Linear attention, fast weights, DeltaNet, Titans** | A memory written online with a surprise-gated write (Titans; X2 I9). Titans' persistent memory matches the learned prior slots. | A d_k × d_v matrix holds about d_k items before they interfere. Slots do not interfere: each moment is kept or dropped whole, and its lifetime is its own. The price is O(N) per read instead of O(d_k d_v). |
| **LSTM, GRU** | The present state h is a gated cell in spirit. | Gated cells forget by overwriting one vector. They cannot keep a rare moment for an hour without spending state on it from the start. |
| **NTM, DNC** (Graves et al. 2014, 2016) | Content addressing; DNC's usage vector and free gates resemble the bias b; DNC's forward temporal links give "what was written after slot j". | DNC needs an N × N link matrix for a one-step successor. Here the slot carries its whole four-second future, in O(N). DNC allocates by a fixed usage rule and writes by erase and add. Here writes are append-only (a lived moment is not edited), and survival is a learned recurrence of the slot's own read weight. There is no link matrix and no erase vector, so the update is one equation. |
| **Modern Hopfield networks** | (1) is one step of a Hopfield update. | Per-pattern metric (λ_j), per-pattern prior (b_j) and pattern turnover. |

**What it can learn that none of them can alone:**
- one-shot recall of what followed a rare moment, at bounded cost;
- lifetimes and use effects learned per lived moment;
- predictive branches kept apart as a mixture;
- reading the other through the outcomes of one's own life, from his seat, with the same weights.

**What it is not:** it is not more expressive than a full-context Transformer with enough layers. Its claim is the right inductive bias at bounded cost, for scarce two-person data.

## 6. Ingredients used (cited to the X-files) and left out

**Used:**

| Ingredient | X-file | Where it is in the operation |
|---|---|---|
| Episodic store whose values are filled in by what followed | X1 S8 (R22 A8, R25 C10, R27 Fx2, R31 J4) | values Y_{t−H}; delayed birth in (3) |
| Evidential slot memory with per-coordinate precision and mass | X3 A1 + C1 (R77 CA1; CCA1) | λ_j, π^s_t and the log-mass term in (1) |
| Presence as a point of the domain | X3 B8 (R77, R120 DR1, R121 DS2) | presence p_t in z, learned π; masked likelihood |
| Learned forgetting hazards per slot (power law by mixing) | X3 B5 (R77 CA1, R78 CB2, R81 CE2) | κ_j, the −δt κ_j e₁ term in (3) |
| Consumable key mass: depletion and regrowth | X1 U5 (R31 J4, R29 Gn2, R32 In1); X2 I8 (R42 T4: reading changes the store) | the use term Σ_s r β with recovery Γ in (3); the sign is learned, and only the bias is changed, not the value |
| Conserved competition for capacity | X2 I12 (R39 Q3, R43 U3) | softmax over slots plus top-N_max: a new strong moment takes room from old ones |
| Births at zero weight; sparsity set by data | X3 B13 (R119 DQ1, R123 DU2) | born log-mass log σ(g) ≤ 0 |
| Event-gated write, event learned; write by innovation | X2 I9 (R35 Kn1, R39 Q1); X3 B1 (R123–R125) | birth gate g reads sg(ε_τ) |
| One generator in two seats; one law for both people | X2 I2 (R41 S4, R39 Q4); X1 S2 (R22 A1, R33 M4); X3 A8 (R94 CR1, R92 CP5) | weights tied across seats ●, ○; seat-ordered values |
| Read him through her own generator, branches kept | X3 A9 (R103 DA5, R117 DO3, R118 DP1) | the ○-seat read of *her* store; mixture likelihood |
| State-dependent step size (internal time) | X2 I13 (R35 Kn2, R34 N2); X1 U6 | Δ^s_t from [h; m] in (2) |
| Log-spaced timescales | X1 S5 (R23 F3); X2 I4 | initialisation of a |
| Elapsed-time step | X3 B7 (R79, R80 CD4, R122–R124) | δt_t in (2) and (3) |
| Own acts as known inputs; need-free output fed back | X3 B3 (R81 CE6, R125 DW1); X2 I24; X1 K1 | her features enter as inputs; live, her generated features are fed back need-free |
| Population prior plus per-person fast part | X2 I5 (R53 AE1, R54 AF1); X3 D4 | θ and M₀ learned over all pairs; the lived store is the per-person part, reset per pair episode |
| Need may key a read, never shift a mean | X3 D6 (R89, R101 CY2, R102 CZ2); X2 I23 | the operator's query port (§4) |
| Multi-horizon likelihood of both people | X3 D1 (R57 AI6, R61 AM2); X1 T1; X2 I32 | the objective |
| Contrastive matched null | X2 I31 (R46 X2); X3 D2 (R59 AK2) | optional L_NCE |
| Stored records re-encodable under new weights | X3 A7 (R111 DI3) | raw values never stale; key refresh is a configuration |

**Deliberately left out:**
- **Rewriting values on recall** (X2 I8's reconsolidation of v): stored futures stay recorded data. This keeps them free of staleness and of Principle-7 concerns (feature streams only); recall changes only a slot's standing. It is an EB candidate if critics want drift of tone.
- **Joint dyad bilinear state** (X1 S1), **coupled signed bodies** (X2 I3), **origin split** (X2 I1). The read m mixes both people's outcomes, so the exact split of h by author no longer holds. Relational coupling here comes from seat-swapped recall instead.
- **Ridge inverse of her decoder** (X1 R1), replaced by weight tying across seats, which costs no equation.
- **Act residual** (X2 I28). This is the strongest omission. "What she caused" is not separated from co-occurrence. Repair for EB: key slots by her act residual instead of her raw features (one subtraction).
- **Reflection kernel** (X1 R2), **point-process onsets** (X2 I29), **knowable gap** (X2 I30). Each is a head or a loss that could be added later without changing the three equations.
- **Yield and hysteresis forms** (X1 U2, X3 A4, X2 I14–I15), **shrinkage** (X3 B9), **unitary or skew mixing** (X1 K3, X3 A2), **oscillators** (X2 I7), **antisymmetric lead** (X2 I17–I18), **regime posterior** (X3 A6; the mixture read covers its role), **bottleneck** (X3 D3), **distillation toward his own run** (X1 T2; within one Seamless session both stores hold the same moments from two seats, so the teacher would teach little).

## 7. Forward pass (pseudo-code, 30 lines)

```
# shapes: B streams (pair-episode x which person is "her"), seats S=2, d_h=256, d_k=32, Dv=730
def step(f_her, f_his, pres, dt, Y_born, eps_born, st):     # f_*: [B,73+384+512], Y_born: [B,730]
    z = cat(phi(f_her), phi(f_his), pres)                     # seat ●: [B,130]
    z = stack(z, cat(phi(f_his), phi(f_her), pres))           # [B,S,130], seat ○ swapped
    u = cat(st.h, z, -1)                                      # [B,S,386]
    q, pi = u @ Wq.T, softplus(u @ Wpi.T)                     # [B,S,32]
    l = st.b.sum(-1)[:,None] + .5*log(st.lam).sum(-1)[:,None] \
        - .5*(pi[:,:,None]*st.lam[:,None]*(q[:,:,None]-st.k[:,None])**2).sum(-1)   # [B,S,N]
    r = softmax(l, -1)                                        # eq (1)
    m = (r @ st.v) @ Wv.T                                     # [B,S,64]
    Dl = dt[:,None,None] * softplus(lowrank_WD(cat(st.h, m, -1)) + bD)
    e = exp(-Dl * a)                                          # [B,S,256]
    h = e*st.h + (1-e)*(z @ Bm.T + m @ Cm.T)                  # eq (2)
    beta = einsum('sij,bsj->bsi', Wbeta, h)                   # [B,S,2]
    b = st.b * stack(1, exp(-dt*rho)) - dt*st.kap[...,None]*e1 + einsum('bsn,bsi->bni', r, beta)
    hb = st.hist[:, -H]                                       # her-seat u at the born frame, [B,386]
    born = (Wk@hb, softplus(Wl@hb), softplus(wk@hb), Y_born,
            stack(logsigmoid(wg @ cat(hb[:, :256], sg(eps_born))), 0))
    k, lam, kap, v, b = append(st, born, b)                   # eq (3), append
    k, lam, kap, v, b = keep_top(N_max, b.sum(-1), exempt=born_this_chunk)   # eq (3), evict
    mu, logvar = MLP_dec(cat(h, m, -1)).split(730)            # [B,S,730] each
    om = sigmoid(cat(h, m, -1) @ w_om)                        # mixture weight
    return (mu, logvar, om, r), State(h, k, lam, kap, v, b, push(st.hist, u[:,0]))
# loss at t: -log[(1-om) N(Y_t^s; mu, e^logvar) + om * sum_{top64 r} r~ N(Y_t^s; v_j, s2mem)], masked
```

(Y_born is Y_{t−H}, known at t. eps_born is the stored per-person loss at t−H.)

## 8. Training recipe

- **Batches:** 32 pair episodes × 2 (each person as "her") = 64 streams.
- **Chunks:** truncated backprop over 600-frame chunks (60 s). h, the store and the biases carry across chunks, detached.
- **Gradients into the store:** keys, λ and κ of slots born inside the current chunk get gradient. Older slots are stored tensors whose biases still take gradient inside the chunk from their detached starting values.
- **Training capacity:** N_max = 2048 plus the slots born in the chunk.
- **Optimiser:** AdamW, lr 3·10⁻⁴ with cosine decay, weight decay 0.01, gradient clip 1.0, bf16 except the softmax logits and biases (fp32).
- **Initialisation:**
  - a log-spaced, so 1/a runs from 0.1 s to 1 h;
  - κ bias set so that lifetimes at init spread over 10 s to 10 h;
  - prior slots: values drawn from train-set futures, keys random;
  - ω bias σ⁻¹(0.3), so the recalled component is used from the start.
- **Throughput:** sequential over frames. A rough estimate (not measured): one epoch of Seamless train takes a few hours on one desktop GPU.
- **Learnability gate before any full run** (X1 T4: matched-GRU gate): train on 5 % of episodes against the matched GRU. If the store's NLL gain on later-in-episode frames is not visible there, stop and report.

## 9. Baselines it must beat, and the ablations it predicts

All baselines use the same encoder, decoder, data, loss and parameter budget (≈ 0.73 M, ±10 %). They are scored in nats per frame on held-out data (eval_disjoint and v3_split test), by horizon, by seat, and by position in the pair episode (first interaction versus later ones).

1. **Mamba-style selective SSM, and GRU**, same total parameters, no store.
2. **Causal Transformer with a 60-s window**, about equal FLOPs.
3. **Gated DeltaNet**, with fast-weight memory of equal bytes to the store.
4. **Memorizing-Transformer-style kNN memory**: same-time values, FIFO eviction, no seats.

**Ablations, each written as a prediction before any training (Principle 5):**

| Removed | Predicted change |
|---|---|
| the store (m ≡ 0) | NLL rises mainly on later interactions of an episode and on frames whose recent past resembles an earlier stretch. The first interaction is barely affected. |
| delayed values (store same-time features instead of futures) | the gain at horizons above 1 s disappears |
| the ○-seat read of her store (his seat reads only prior slots) | his-future NLL rises, more on channels both people share (smile muscles, head motion; X1 §6) than on words |
| bias dynamics (β = 0, κ fixed) | no recovery curve. Repeated similar moments are recalled with constant weight, and the NLL on third and later repeats is worse than with use effects. |
| λ = π = 1 | worse prediction when his face is absent or occluded (face_present low) |
| state-dependent Δ (Δ from δt alone) | the size of the read step stops covarying with the NLL. Probe prediction: the spread of Δ across frames collapses. |

If the store does not beat baseline 1 on later-in-episode frames, the candidate has failed on its own terms.
