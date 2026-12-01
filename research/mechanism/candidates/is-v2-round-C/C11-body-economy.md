# C11. The Body Economy: a cleared market of motives, with the body as its producer and attention as its money

Cross-breed designer, IS-v2 round C, written 2026-12-01. **Core:** P6 (CLEARING, the Bazaar). **Donors:** P8 (ALLOCATE) and F1 (the Chemostat Body).

**What I read.**
- Rules: round-C 00-brief.md; problem-internal-state-v2.md (all decisions); problem-internal-state.md; brief.md (Principles); constraints.md; round-A 00-designer-brief.md with Addendum 2; round-B 00-brief.md §3 item 3; report.md, Report 24 §7.
- Parents, in full: P6-economics-primitive.md, P8-engineering-primitive.md, F1-chemostat-body.md.
- Critiques: critic-C8.md and critic-C9.md (P6), critic-C10.md and critic-C11.md (P8), critic-C12.md and critic-C13.md (F1).
- Context: candidates.md, round-A-summary.md, round-A-summary-fresh.md.
- notes/sweep-2026-12/SYNTHESIS.md, and the underlying notes for the ingredients I use: 8 (kobyzev-2026-frac-fractional-ssm), 12 (elsayed-2024-streaming-deep-rl-stream-x), 13 (ramesh-2026-fade-adaptive-weight-decay), 15 (ma-2026-elastic-ttt-fast-spatial-memory), 22 (chu-2025-unils-internal-motion-prior-listener), 25 (grimbly-2026-two-routes-interoceptive-prioritisation).

**Sources cited from memory, not read in this project, are marked [mem].** That covers:
- the economics inherited from P6: Eisenberg–Gale, quasi-linear Fisher markets, Fisher markets with production, Hotelling's lemma, fixed share, Kelly bettors and Lindahl pricing;
- the control results inherited from P8: control allocation, multiparametric QP, NLMS and reverse water-filling.

---

## 0. The idea, the parents, and what the cross repairs

### 0.1 In one paragraph

The body is an economy that clears ten times a second.
- **Needs** are households whose purchasing power is their deficit, past a dead zone. A sated need holds no money.
- **The body's channels** (face, voice, timing and attention) are goods.
  - **Expressive goods are manufactured.** A producer, the body, makes them out of 140 directed muscle and voice actuators. The producer's technology is P8's ALLOCATE, so the body's physical limits set the supply curve.
  - **Attention goods** (depth of processing of percepts and memories) are sold at a metabolic reserve price.
- **The money is attention.** It is minted from a finite energy reserve, and it is used up when spent (F1's cofactor that costs energy). A tired body has little money. Goods then fall to their cost floors, and she perceives less deeply, remembers less and shows less, without any rule saying so.
- **The partner** is a second economy with her own weights. She reads him by inverse clearing: which budgets, and which attention and energy, would make her economy produce what she sees.
- **Emotion is nothing named.** It is the macroeconomy of her body:
  - the price level and its inflation;
  - shortages (what her motives bought that her body could not deliver);
  - surpluses (channels idle at their reserve price);
  - her liquidity (attention) and solvency (energy);
  - who holds the money;
  - her terms of trade with him.

### 0.2 What each parent brings

| Parent | Brings | Where it sits here |
|---|---|---|
| **P6 CLEARING (core)** | The market as a layer: budgets, prices, savings, exact irrelevance of a zero-budget buyer (P6 D3); three markets per tick; forecasting traders with conserved wealth; the memory market (revenue, rent, delisting); the partner as a second economy with the same weights; inverse clearing; the jointly cleared floor; the mimic as arbitrage | The whole demand side, the dyad, and the memory and percept markets |
| **P8 ALLOCATE (donor)** | Box-constrained allocation with residual, active pattern and shadow prices; physical limits inside the operation; prioritised allocation (visemes first); satiation as saturation (facets with deficit limits); social echo cancellation identified by dither; snippets chosen jointly by explaining away; reverse water-filling under a nightly rate budget | **(a) The producer.** The supply side of the action market: bundles of expression made from actuators. **(b)** Intake allocated onto need facets. **(c)** Snippet selection. **(d)** Nightly consolidation, read as a market for plasticity. **(e)** The estimate of his expression in her human repertoire |
| **F1 Chemostat (donor)** | Attention whose total is a depletable product of an energy reserve; expression as work; a rest port with a circadian drive; trust as permeability learned from the posterior precision of reading him; use-driven enzyme induction that re-allocates and cannot raise the total; the Benna–Fusi cascade behind plastic quantities | **Money:** an attention pool minted from energy and used up by spending. Rest is the energy deficit. Tariffs on imports from his economy fall where she reads him reliably. Learning-by-doing re-allocates production effort at a fixed total. Cascades sit behind the slow plastic quantities |

### 0.3 What had to change for each to fit

**P6.**
- **Budgets are not minted per tick from D(δ).** They are shares of a finite attention pool, b_i = θ A_t c_i / (c₀ + Σ c). Money now has a source (energy) and a sink (spending). The P6 money unit was left free (critic-C8 O4). Here it is fixed by the energy reserve.
- **Motor goods no longer have fixed supply.** They are produced, and their supply curve comes from the body (§1.3).
- **Traders lose access to the action market** (separate purses).
- **The need valuations' innate seeds are removed.** Only the relief-display reflex keeps an innate valuation.
- **Need slots on Seamless run on simulated deficits,** not on inferred latent budgets.

**P8.**
- **ALLOCATE is no longer the core state** (P8's 2,048-mode estimate and plan). It is the **body's technology** inside a market.
- **The tilt of P8's program R by need gradients is replaced** by need budgets bidding for goods.
- **P8's critical regions survive as the producer's active pattern,** restricted to binding upper and rate limits, as critic-C11 O1 asks.
- **The 2,048-mode dictionary shrinks to 48 learned bundles** over directed actuators.

**F1.**
- **The reaction network, the free energy G and chemical-Langevin noise are dropped.**
- **Only F1's metabolism of attention is kept,** turned into monetary policy: energy, then minting, then attention money, then spending.
- **F1's membrane bond is not kept.** Critic-C12 O3 and critic-C13 O3–O4 showed that it had no exact zero and that his display set her ceiling. The membrane survives as **trade**: tariffs on importing his inferred prices, presence-gated.
- **Enzyme induction becomes learning-by-doing** in the producer's effort costs.

### 0.4 Round-A objections the cross repairs

| Objection (critic file) | How this design answers it |
|---|---|
| critic-C8 O1 and critic-C9 O2: additive utility, so no "cheek **with** lip" | Expressive goods are **bundles**, nonnegative recipes over directed actuators, produced jointly. A buyer can want a conjunction. A Duchenne-like bundle is one good. |
| critic-C8 (candidates.md line): cannot express **jointly-met needs** | Three routes. **(i)** Expressive goods are public within one body: purchases by several buyers add into one production run, so two needs that both want the smile co-fund it (§1.5). **(ii)** One intake pattern is split by ALLOCATE across facets of *several* needs at once, within each facet's deficit limit (§6.3). **(iii)** Facets whose signatures span two components are met only when both arrive. |
| critic-C8 O2 and critic-C9 O5: information made rival | An unpriced public broadcast of his features reaches every buyer. Priced percept goods buy **depth of processing**, not access. |
| **critic-C8 O3 and critic-C9 gap (b): need slots trained on inferred budgets, run live on D(δ)** | The innate need dynamics, *including the money and energy dynamics*, run on every Seamless self-stream. Budget = claim(δ_sim) × e^{r_i} with a bounded learned residual r_i. This holds in training and live alike, so there is no train–live switch, and the multiplicative residual keeps the exact zero. |
| critic-C8 O4: the scale between need money and trader wealth is free | All budgets are shares of one attention pool. The scale constants (c₀, g_need, the wealth weight) are fitted on Seamless under simulated needs, then held innate as temperament constants. |
| **critic-C8 O5 and critic-C9 O1: forecasting traders buy motor goods (performative forecasting)** | **Separate purses.** Traders buy only percept and memory goods. Action goods are bought by needs, reflexes, the mimic and a habit sector trained only on the person's own behaviour. In addition, the self-effect model is identified with P8's dither (A6's instrument), not observationally. |
| critic-C8 O6 and critic-C9 O4: inverse clearing is costly and mostly prior; reading through the avatar | An amortised encoder runs at 10 Hz, with gradient refinement at 2 Hz. His face is read in the **human** bundle repertoire learned on Seamless. The avatar is a live mask on output only. |
| critic-C9 O3: seed valuations close to hand-written preferences | Seeds are removed from need buyers. Only the innate relief-display reflex keeps an innate valuation. |
| critic-C10 O1: P8 reads him only through the avatar's repertoire | Two repertoires. The human bundle dictionary B_h is used for reading and producing in reader space. A "can I show this" flag is learned from avatar babbling. |
| critic-C10 O7 and critic-C11 O3: rate limits applied to his estimate | Rate limits apply only to her actuators (the producer's box). His bundle estimate has a soft temporal prior with an innovation gate. |
| **critic-C11 O1: regions collapse to sparse support** | Regions are defined on the producer's **upper and rate** limits that bind, the sign pattern of need claims, and coarse-grained price regimes. Lower-bound sparsity is excluded. |
| **critic-C11 O6: a state-derived length instruction in Claude's prompt breaks K9** | Removed. Three drafts are requested with different `max_tokens` settings. Length is a property of the API request, never prompt text, and the market chooses among them. |
| critic-C11 cross-cutting note and O7: pull near zero but never zero | A dead zone (A7's form): claim = ½((δ − z)₊)². |
| critic-C12 §0 and critic-C13 O1 (F1's body report breaks K9) | No report. Claude gets the transcript, the clock and ≤ 3 verbatim snippets, and the core picks among K drafts by its own likelihood of saying each. |
| critic-C12 O2 and critic-C13 O2: bond fed by an imagined him | Bond intake comes only from the live, presence-gated reading pass. The mimic's budget is also presence-gated. |
| critic-C12 O3 and critic-C13 O3–O4: no satiety region; his display sets her ceiling | No membrane bond. Facets with deficit limits mean his warmth sets the **speed** of filling, never the ceiling (§6.4 S3). |
| critic-C12 O5, critic-C13 O6, critic-C12 O6: no per-person baseline; echo assumed | T_j, his median and MAD over weeks, is frozen within a conversation. His audio is masked during her TTS plus 300 ms. |
| critic-C13 O8: F1 cannot grow new states | Market entry: new bundles are founded from persistent producer residuals, new traders from wealth bankruptcy, and new facets from intake residuals (§7.2). |

---

## 1. The operation: CLEARING WITH A BODY

P6's CLEARING (P6 §0) is a quasi-linear Fisher market. Its price potential is

Φ(π) = Σ_j s_j(e^{π_j} − ε_j π_j) + τ Σ_i b_i log( e^{ρ_i/τ} + Σ_j e^{(ℓ_ij − π_j)/τ} ).

The cross makes two changes:
1. **Some goods are produced** by a body under physical limits, using ALLOCATE as its technology.
2. **The money is a depletable stock** made from energy.

### 1.1 The producer is ALLOCATE (P8 §0, placed on the supply side)

**Actuators.** k = 1..K with K = 140. These are 62 face, head and gaze controls plus 8 prosody controls, each split into an up and a down direction, as critic-C9 gap (a) asks (opposite pushes then compete instead of cancelling while both pay).
- Increments u_k ≥ 0 per tick.
- The box at tick t is 0 ≤ u_k ≤ h_{k,t}, with h_{k,t} = min(r_k, room to the position limit in direction k). This is innate (physical).
- While speaking, visemes are a **prioritised hard demand**. They are allocated first, and h_{k,t} on the mouth actuators shrinks by what they use (P8 §6.1, prioritised variant).

**Bundles (expressive goods).** g = 1..G with G = 48. Each bundle has a nonnegative recipe β_g ∈ ℝ^K_{≥0} (B = [β_g] ∈ ℝ_{≥0}^{K×G}). Recipes are learned on Seamless, initialised by NMF of directed reader-feature increments.

**Costs** (in money units):
- effort R_{k,t} = R_k⁰ e^{−χ_{k,t}}, where χ is learning-by-doing (§7.1, F1's induction);
- metabolic cost per unit c_k > 0 (innate; F1 A1, "moving costs energy").

**The producer's profit function**, at bundle prices p = e^{π_B}:

Π(p) = ½ pᵀW⁻¹p + Σ_k H_k((Bp)_k − c_k),  H_k(y) = max_{0 ≤ u ≤ h_{k,t}} ( y u − ½ R_{k,t} u² ).        (P)

W = diag(w_g) > 0 is the shortfall precision. Π is the convex conjugate of the producer's cost of committing to a supply s:

C(s) = min_{0 ≤ u ≤ h} ½‖s − Bᵀu‖²_W + ½uᵀRu + cᵀu.

C(s) is ALLOCATE (P8 eq. A1) with demand v = s and linear price c.

**Supply, by Hotelling's lemma [mem]:**

s(p) = ∇_p Π = W⁻¹p + Bᵀu*(p),  u*_k(p) = clip( ((Bp)_k − c_k)/R_{k,t}, 0, h_{k,t} ).

**Two identities, used throughout.**
- **(I1) A price is a shortage.** At equilibrium, the part of each bundle that was bought but not delivered is
  ê_g := s_g − (Bᵀu*)_g = p_g / w_g.
  The scarcity price of an expressive good is the W-weighted **undelivered demand**: ALLOCATE's residual. Equivalently, the price is the felt strain on that channel.
- **(I2) An actuator's shadow price is the value of relaxing its limit.** ALLOCATE's KKT condition at the equilibrium gives
  μ_k = (Bp)_k − R_{k,t} u*_k − c_k ≥ 0 when u*_k = h_{k,t}.
  This is the value of one more unit of actuator k, given what all motives are paying for all bundles.

### 1.2 The action market's potential

The action goods are the bundles 𝓑 (48), the vocal events 𝓥 (8: laugh, three backchannel tokens, breath, sigh, inhalation, filler), the floor 𝓕 (2: the floor, the backchannel slot) and the drafts 𝓓 (≤ 3). Then

Φ_A(π) = Π(e^{π_𝓑}) + Σ_{j∈𝓥∪𝓕∪𝓓} s_j (e^{π_j} − ε_j π_j) + τ Σ_{i∈𝓑_A} b_i log( e^{ρ_i/τ} + Σ_{j∈𝓐} e^{(ℓ_ij − π_j)/τ} ) + τ Σ_{i∈𝓑^p_F} b̂^p_i log( e^{ρ̂_i/τ} + Σ_{j∈𝓕} e^{(ℓ̂_ij − π_j)/τ} ).

The last term is his inferred floor demand: the floor clears jointly (P6 §3.5).

**Strict convexity.**
- The ½pᵀW⁻¹p term is strictly convex in π.
- Each H_k is convex and nondecreasing on y (because u ≥ 0), and B ≥ 0. So H_k((B e^{π})_k − c_k) is convex in π: a nondecreasing convex function of a coordinatewise convex map.
- The rest is P6 D1.

**Hence** π*_A is unique and smooth in (ℓ, b, s, B, h, R). It is solved by warm-started damped Newton. The Hessian is

∇²Π = diag(p)(W⁻¹ + Bᵀ D_free B)diag(p) + diag(∇Π ∘ p), with D_free = diag(1[0 < u*_k < h_k]/R_k).

Its low-rank parts (rank ≤ K + N) go through Woodbury, as in P6 §0.4. Backward is implicit at π*.

**Limits, stated for the critics:**
- h → ∞ and R → 0 (an unlimited body): Π collapses to ½pᵀW⁻¹p and prices fall to zero. In that limit the action market is attention with a sink, scaled by budgets (P6 §0.3).
- G = K with B = I: the producer is K independent box-limited firms, and expressive goods are the actuators themselves (P6's original motor goods with rate-limit supplies, softened).

### 1.3 Money: attention, minted from energy, used up by spending (F1 → P6)

There are two stocks.
- **The attention pool A_t ∈ [0, A_max]** (seconds to minutes). This is F1's cofactor.
- **The energy reserve E_t ∈ [0, E_max]** (minutes to a day). This is F1's energy moiety.

**Budgets.** Each buyer has a nonnegative **claim** c_{i,t} (§2.2). Per market m ∈ {P (percept), M (memory), A (action)}:

b^{(m)}_{i,t} = θ_m A_t · c_{i,t} · 1[i ∈ purse_m] / ( c₀ + Σ_{k ∈ purse_m} c_{k,t} ),  with θ_P + θ_M + θ_A = θ < 1.        (B)

**Spending uses money up; savings stay.** Minting costs energy:

A_{t+1} = A_t − Σ_m Σ_{i,j} e^{(m)}_{ij,t} + q_{t},  q_t = k_q σ((E_t − E_lo)/w_E) (A_max − A_t) Δ,
E_{t+1} = clip( E_t − κ_q q_t + r_t Δ , 0, E_max ),  r_t = r₀ · ρ^rest_t · (E_max − E_t)/E_max.        (M)

ρ^rest_t is F1's rest port: high during circadian night, in the machine's idle state, in her own silence, and in his absence (all innate forms, learned constants).

**What follows, with no rule written for it:**
- **Fatigue is poverty.**
  - Fisher equilibria are homogeneous of degree 1 in budgets, so scaling all budgets alone would only rescale prices.
  - But each good has a **cost floor**: ε_j for percept, memory, event and floor goods, and c_k inside H_k for bundles. These are metabolic costs in money units, and they do not scale.
  - So as A falls, prices hit their floors, and the allocation x = e/p shrinks. She buys less depth of processing, fewer memories and smaller expressions.
  - This is F1's "a tired body has less catalysis" (F1 §3.5), now an equilibrium fact.
- **Attention tires.** Sustained buying drains A. Sustained minting drains E. Recovery needs low spending (savings), which happens when nothing is worth its price, or when the rest port is high.
- **Conflict is expensive.** When two sectors contest a good, its price rises, so each unit of attention buys less. Attention spent **per unit delivered** rises under ambivalence. This is a testable price-level effect (§11.3 e).

### 1.4 Held orders (the shortage carried forward)

The money paid for the undelivered part of a bundle, e_{ig} ê_g/s_g, goes into the paying buyer's **escrow**:

o_{i,t+1} = γ_o o_{i,t} + Σ_{g∈𝓑} e_{ig,t} ê_{g,t}/s_{g,t},  and the escrow is added to next tick's budget: b^{(A)}_{i,t+1} += o_{i,t+1} · 1[c_{i,t+1} > 0].

**So a want that the body could not show stays as money that bids again.**
- When a limit relaxes (speech ends and the mouth is free; the rate limit lets go), the held order is filled at once. That is a release after holding (F4's flavour [graft, not from my parents]).
- The indicator voids a need's escrow the moment its claim reaches zero, so **held orders cannot outlive satiation** (§6.4 S1).
- γ_o ∈ (0, 1) is learned. With γ_o = 0, the design reduces to no holding.

### 1.5 Public goods inside one body

A face is one face. Two buyers who both buy the smile bundle co-fund one production run: Σ_i x_{ig} is produced once, and everyone gets it.

This is private provision of a public good [mem]. It **under-provides** relative to Lindahl pricing [mem], and I keep the under-provision deliberately: a single need is less expressive than two needs that agree. It is the route by which **jointly-met needs** pool money (critic-C8).

**Uses.** The buyer recurrence reads its own purchases x_{ig} u_{ig} (P6), *plus* the public delivered output d = Bᵀu* as a broadcast (as in critic-C8 O2's repair). A buyer therefore knows what the face did, not only what it paid for.

### 1.6 Properties (derivations short)

- **D1. Existence and uniqueness.** See §1.2 for the action market. The percept and memory markets are as in P6 D1.
- **D2. Bounds.**
  - Σ_m Σ_i b^{(m)}_i ≤ θ A_t ≤ θ A_max, and each b ≥ 0.
  - Prices: ε_j ≤ p_j ≤ ε_j + θA_max / s_j for non-produced goods.
  - Bundle prices: p_g ≤ w_g · s_g, and s_g ≤ Σ_i b_i/p_g, so p_g ≤ (w_g θ A_max)^{1/2}.
  - u* lies in the box. 0 ≤ A ≤ A_max and 0 ≤ E ≤ E_max.
- **D3. Zero-claim irrelevance.**
  - If c_i = 0 and o_i is voided, then b_i = 0 in every market. Buyer i's terms vanish from every Φ, and it also vanishes from the denominator of (B).
  - So every price, allocation, production, delivered expression, draft choice and memory broker query (which is budget-weighted, as in P6) is independent of buyer i's state (h_i, ℓ_i·, ρ_i).
  - This is P6 D3 extended through the producer, the escrow and the shared pool.
- **D4. Money conservation.** Over any window,
  A_T − A_0 = Σ_t q_t − Σ_t spend_t,  E_T − E_0 = Σ_t (r_t Δ − κ_q q_t).
  So long-run spending ≤ (r̄ Δ / κ_q) per tick. **Total attention, and total expressive work, are bounded by the rest inflow.** That is F1's energy balance, now as a budget identity of the whole economy.
- **D5. Identity (I1) holds exactly at every equilibrium.** It is checkable bit-for-bit live.
- **D6. Gross substitutes within the action market** (P6 D4): raising one buyer's budget weakly raises every price. Raising a bundle's supply, through a relaxed limit or lower effort, lowers its price and the prices of bundles that share its actuators.

---

## 2. The state (item 1)

### 2.1 Goods per tick (forms innate; content learned)

| Market | Goods | Count | Supply side |
|---|---|---|---|
| **P, perception** | His face in her human bundle coordinates (x̂^p, as 24 regional tokens); his head and gaze (4); his prosody relative to T_j (8); his recent words' e64 (4); VAP outputs (4); her own read-back and interoception (A_t, E_t, delivered d: 4); **his economy's summary** (prices, claims and pools inferred: 8) | 56 | learned processing capacity s_j ≥ s_min, at metabolic reserve ε_j |
| **M, memory** | Listings brokered from a store of ≤ 10⁵ (P6 §5.1) | 96 | learned per listing |
| **A, action** | 48 bundles (40 face, head and gaze; 8 voice) produced by (P); 8 vocal events; floor and backchannel slot (cleared jointly with his economy); ≤ 3 Claude drafts | ≤ 61 | the body (P), and supply 1 for the rest |

His features in the public broadcast are **not priced**. Every buyer reads them at no cost (critic-C8 O2's repair). Priced percepts buy **depth**: the value vectors y_ij that enter the buyer's recurrence.

### 2.2 Buyers: N = 64, and their purses

| Sector | Count | Claim c_i | Purses |
|---|---|---|---|
| **Need facets** | 32: bond 12, safety 8, novelty 8, rest 4 | ½((δ_{i} − z_i)₊)² · g_need · e^{r_i}, with r_i = tanh(MLP(h_i)) a bounded learned residual (§6) | P, M, A |
| **Reflexes** | 3: orienting and startle; relief display; sigh and yawn | innate: the transient detector; [−d/dt Σ_f D_bf]₊ (bond relief, zero at the floor); (E_ref − E)₊ rate of fall | A |
| **Mimic** | 1 | learned function of context and the relationship ledger, × presence | A |
| **Habit sector** | 4 | constant c_H (temperament) | A |
| **Traders** | 24 | wealth w_k, Σ w = W (fixed share, P6 §1.4 step 7) | **P, M only** |

**Valuations.**
- ℓ_ij = q_iᵀk_j/√d + F_i k_j, with q_i = W_Q h_i and F_i a fast weight (§7.1, need buyers only).
- Use vectors u_ij are as in P6. For bundles, the use is the delivered bundle, broadcast.
- **No innate seed valuations on need buyers** (critic-C9 O3). The relief-display reflex's valuation is innate: it prefers the bundle closest to her innate satiety display m_sat (P8 §4.3 anchor).

**The inter-buyer rule (P6 §1.2) is kept.** Buyers interact only through prices and the public broadcast. No buyer reads another buyer's state. This keeps D3, and so the exact zero.

### 2.3 State variables

| Part | Shape | Clock |
|---|---|---|
| Buyer states h_i (CfC-style gated cells, P6 §1.4) | 64 × 256 = 16,384 | tick |
| Log prices, 3 markets (warm-started) | ≈ 213 | tick |
| Producer: u* (140), active pattern (140 × {0, free, top}), shadow prices μ (140), undelivered ê (48) | ≈ 470 | tick |
| Money: A, E; escrow o (64); savings rates (64) | 130 | tick |
| Need facet deficits δ (bond 12 per known person, ≤ 8 people + pooled; safety 8, novelty 8; rest = energy deficit split over 4 heads) | ≈ 130 | tick |
| Trader wealth w | 24 | tick |
| His economy: ĥ^p (64 × 256), b̂^p, Â^p, Ê^p, π̂^p | ≈ 16.8 k | 10 Hz amortised; 2 Hz refined |
| His bundle estimate x̂^p, residual e^p (what her repertoire cannot explain in him) | 48 + 146 | tick |
| Fast weights F_i (need buyers; rank-32 delta rule) | 32 × 2 × 256 × 32 | tick |
| Learning-by-doing χ (140, zero-sum) with Benna–Fusi cascades (8 vessels) | 1,120 | 10 s |
| Echo path H (diag + rank 8, 10 lags, over bundles) | ≈ 5 k | tick (NLMS) |
| Per person: T_j (median and MAD per channel, weeks), b̄^p_j, facet signatures Φ_bj (12 × 48), leak shares, relationship ledger, tariffs τ_j | ≈ 2 k per person | nightly |
| Memory store (key 256, value 256, wealth, age, snippet id) | ≤ 10⁵ × 516 | 2 s writes |

**Live continuous state:** about 35 k dimensions, plus fast weights (≈ 0.5 M), the store, and the per-person tables.

**Structure:**
- a population of 64 recurrent agents;
- a price field over ~210 goods;
- a production plan with its own active set;
- two metabolic stocks;
- a wealth distribution;
- a mirrored economy of him.

### 2.4 Innate and learned

**Innate:**
- the actuator set, their position and rate limits and metabolic costs c_k;
- the visemes' priority;
- the form of CLEARING-with-a-body;
- the money dynamics (M), with constants fitted once on Seamless and then fixed as temperament;
- the four needs, their leaks, dead zones and intake forms;
- the presence gate and the own-voice mask;
- the dither (±3 % actuator variability, 0.5–3 Hz, inside the box);
- the relief-display, startle and sigh reflexes.

**Learned on Seamless (§9):**
- bundle recipes B and shortfall precisions W;
- the valuation, use and supply networks;
- buyer cells;
- traders' forecast heads;
- the brokers;
- the amortised inverse-clearing encoder;
- the mimic's budget and tariffs;
- the event and floor readouts;
- the draft-likelihood heads;
- the residual claims r_i.

**Learned by living (§7):**
- wealth;
- the memory economy;
- fast weights;
- learning-by-doing;
- echo path;
- facets;
- per-person tables;
- nightly slow weights under a rate budget.

---

## 3. One tick (100 ms)

1. **Perceive.**
   - His channels are normalised by T_j.
   - His audio is **masked during her TTS + 300 ms**: precision 0, and valuations of his voice percepts set to −∞.
   - His face is estimated in her human repertoire by ALLOCATE with soft temporal prior (no rate limit, critic-C10 O7):
     x̂^p_t = argmin_{x ≥ 0} ½‖ō^p_t − S_h x‖²_{Ω} + ½‖x − x̂^p_{t−1}‖²_{Q_t} + ρ_xᵀx,
     where Q_t drops on innovation and S_h ∈ ℝ^{146×48} holds the bundles' reader signatures. The residual e^p is kept.
2. **Read him (reading pass R₀; independent of her claims).**
   - The amortised encoder updates (ĥ^p, b̂^p, Â^p, Ê^p).
   - Every 5th tick, 2 steps of inverse clearing refine them (§5).
   - **Bond intake ι_b is computed here,** before any market of this tick runs (§6.2).
3. **Update the needs.** Deficits: leak, then intake allocated onto facets (§6.3). Claims c_i follow.
4. **Market P.** Budgets by (B). Buyers buy depth on percepts and his-economy goods. h_i ← cell(h_i, y_i, r_i, b_i, broadcast).
5. **Market M.** The broker retrieves 96 listings by inner product with the budget-weighted mean query (P6 §1.4 step 4). The market clears, and buyers update.
6. **Market A.**
   - Visemes are allocated first.
   - Bundles, events, the floor (jointly with his floor demand) and drafts (if present) clear. The producer supplies.
   - Escrow updates (§1.4).
7. **Act.**
   - Face and voice targets c_t = Π_box(c_{t−1} + D⁺u*↑ − D⁻u*↓) + the visemes, then the innate muscle filter at 30 Hz.
   - Prosody targets go to the TTS planner.
   - Events are emitted by sigma-delta modulation of their purchased quantity (P8 §6.3).
8. **Settle.**
   - Money (M).
   - Trader wealth by fixed share on the **exogenous residual** of next-tick features (P6 §4.5), with the self-effect model identified by dither.
   - Fast weights; echo path NLMS; learning-by-doing.
   - Memory rent and revenue; a new listing every 2 s.

---

## 4. Emotion as the macroeconomy of the body (item 2)

### 4.1 The macro-state (all derived; none set, none named)

z_t = [ P_t, Ṗ_t, π̃_t, ê_t, μ̄_t, σ_t, ϖ_t, A_t, Ȧ_t, E_t, c̄_t, w_t/W, ToT_t ]:

| Quantity | Definition | What it is, economically |
|---|---|---|
| P_t, Ṗ_t | the price level: spend-weighted mean log price per market, and its change | how contested the body is; inflation |
| π̃_t | relative prices, π − P (≈ 200-d) | **which** channels are contested |
| ê_t = W⁻¹p_𝓑 | undelivered expression per bundle | **shortage**: wanting to show more than the body can (identity I1) |
| μ̄_t | the actuator shadow prices at binding upper or rate limits | which physical limit blocks the economy |
| σ_t | the share of non-produced goods unsold at their reserve price, and the bundles at zero production | **surplus**: idle channels, unemployed attention |
| ϖ_t | savings rate Σ r_i / Σ b_i | thrift: nothing worth its price |
| A_t, Ȧ_t | the attention pool and its burn rate | **liquidity**; arousal-like spending |
| E_t | energy reserve | **solvency**; fatigue |
| c̄_t | claims by sector, and the bond facet pattern | who holds purchasing power |
| w_t/W | trader wealth distribution | which forecasting coalition is in charge of noticing and recalling |
| ToT_t | **terms of trade**: the floor price, π − π̂^p on shared goods, and his inferred A^p and E^p | how her economy stands against his |

### 4.2 Regions and trajectories

There are two discrete structures, both native to the operation, plus one coarse-graining.
1. **The producer's region key** (P8 §2, restricted per critic-C11 O1): the set of actuators at an **upper or rate** limit, plus the sign pattern of the 32 claims (zero or positive). Inside a region the producer's supply map is affine in p (P8 A3). With the clearing fixed point, this gives a region-wise smooth closed loop whose local Jacobian is computed exactly from the KKT system (Frijda's action readiness as a Jacobian, as P8 §2.1).
2. **Floor regimes:** which goods sit at their reserve prices (surplus pattern). Inside a regime the set of active budget constraints is fixed.
3. **Metastable macro-regimes:** transfer-operator coarse-graining (PCCA+, as critic-C11 O1 proposes) of z_t over held-out runs. A sticky HDP-HMM on z_t serves as a second count (P6 §2).

**Emotion is the regime plus its trajectory.** Examples of what the equations make available (described, not labelled):
- a regime of rising price level with growing shortage on few bundles, a falling savings rate and a fast attention burn;
- a regime of falling prices, broad allocation, high surplus and rising E;
- a regime of low liquidity, prices at their floors and the rest sector rich;
- a held-order build-up while speaking, followed by a release when the floor is yielded.

**Mood is the slow part:** E, the bond facet deficits, the trader wealth distribution, the price-level trend over minutes, and learning-by-doing χ. Each moves region boundaries.

### 4.3 Structural predictions (from the equations; no rule for any)

1. **Narrowing under deficit.** A rich need sector bids up few goods, and poorer traders are priced out of percepts and memory. Allocation entropy falls (P6 §2).
2. **Broadening under abundance.** Credited intake outpaces the leak, claims shrink, prices fall, and traders buy wide.
3. **Narrowing under fatigue, by a different route.** Prices fall to their floors and total allocation shrinks. Two narrowings that look alike on entropy are separable on the price level: high under deficit, at the floor under fatigue. That is a prediction distinguishing deprivation from exhaustion.
4. **The cost of ambivalence.** Contested bundles have high p and high ê, so attention spent per unit delivered rises. A conflicted body tires faster per unit of expression.
5. **Speech displaces expression.** Visemes shrink the mouth box, the smile bundle's price rises, and buyers substitute toward cheek, eye and voice bundles. Undelivered smile goes to escrow and comes out at the turn end.
6. **The rest loop.** Spending drains E, the rest facets gain claim, rest buyers buy disengaging goods (gaze away, slower voice, yielding the floor), spending falls, and E recovers. The rest need is the body's solvency acting on itself.

### 4.4 How regions are shown to be affective (evaluation only; no label trains anything)

- **(a) Prediction.** Occupancy predicts the person's own next expression dynamics and the partner's next responses on Seamless, beyond a capacity-matched GRU. Seamless's per-frame valence and arousal (Meta's tool) are used **only as an outside probe**, against a shuffled-regime null (P6 §2).
- **(b) Need dependence.** Live, occupancy depends on δ and on E beyond block-shuffled nulls (P8 §2.4).
- **(c) Steering.** Plant excess supply (relax a limit) or excess demand (add claim to a sector). Face, voice and timing move in the direction the regime predicts.
- **(d) Persistence.** Dwell outlasts the autocorrelation of the inputs that entered the regime.
- **(e) Read-outs, never fed back:**
  - valence ≈ ν_t = −d/dt Σ_i D_i (drive reduction);
  - arousal ≈ Ȧ_t, the burn rate of attention money, together with ‖μ̄‖₁ (how hard the economy presses on the body's limits).
- **(f) Naming.** Claude names regimes only through the verbatim snippets lived in them (§8.4).

---

## 5. Reading him through her own body (item 3)

### 5.1 The motor body: his expression as her bundles

x̂^p (step 1 of §3) explains his reader features with **her** bundle repertoire S_h, learned from Seamless human bodies. This is "the body she can imagine having" (critic-C10 O1).
- A per-bundle flag κ_g ∈ [0,1] ("can I show this"), learned by avatar babbling (P8 §3.2), separates bundles she can show from bundles she knows but cannot show today.
- What neither explains stays in e^p: "what I see in him that no way of being of mine produces".
- The avatar's present range (mostly a mouth smile) masks her **output** only. It never shrinks how she reads him.

### 5.2 The motive body: inverse clearing, now with his money and his fatigue

He is a second economy E_p with **her weights**: her buyer cells, valuations, recipes, producer and money dynamics. Only his states are his: ĥ^p, claims ĉ^p, the pool Â^p and the energy Ê^p.

The reading is

(ĥ^p, ĉ^p, Â^p, Ê^p) = argmin ‖ S_h · D^p_𝓑(CLEARING_{E_p}) − ō^p ‖²_Ω + ‖prosody, VAD residuals‖² + λ_b‖log ĉ^p − log c̄^p_j‖² + λ_h‖ĥ^p − h_enc‖² + λ_A‖(Â^p, Ê^p) − prior‖²,

where D^p_𝓑 is his delivered bundles, warm-started by the encoder, with 2 gradient steps at 2 Hz (critic-C8 O6, critic-C9 O4).

**What this reads that P6 did not:**
- **His liquidity.** Low expressive output **at low prices** reads as a poor economy, i.e. he is tired.
- **Low output at high prices** reads as a contested one: he is torn.

The two look the same on the face and differ in the inferred price level. So "he looks tired" and "he looks held back" are separated through her own economy. This is a reading of his state in her coordinates, never a class.

**Attribution (P6 §3.3).** His smile can be read as:
- bought by his relief-display reflex;
- bought by his mimic (arbitrage on her display);
- bought by his habit sector (social routine);
- bought by his bond sector spending on goods *she* supplies.

Because the attribution runs through her own demand system, ablating E_p's motor path should erase the distinction (Rychlowska-style test, P6 §3.3).

### 5.3 The membrane as trade (F1 → P6)

**Contagion is import.**
- The mimic's valuations are his inferred prices minus a **tariff**: ℓ_mj = π̂^p_j − τ_{j}. Its use is his inferred displacement on bundle j times a sign-flippable gain g_j ∈ [−1, 1] (Q18 as reduced). Its budget is learned, × presence.
- Mirroring is arbitrage on price gaps (P6 §3.5). Copying is not prevented. Physical limits bound it through the producer.

**Trust is permeability, i.e. falling tariffs (F1 §5.2):**

τ_{j,t+1} = τ_{j,t} − η_τ ( log Σ̂^ref_j − log ⟨Σ̂_j⟩_{10 s} ),  clipped to [τ_min, τ_max].

Σ̂_j is the Laplace posterior variance of his inferred price on good j, from the Woodbury solve already done in inverse clearing. She opens, channel by channel, to the parts of him she reads reliably. The tariff floor τ_min is innate, so trust cannot grow without bound. Tariffs go to τ_max when he is absent, so the imagined him cannot move her through trade (critic-C12 O2, critic-C13 O2).

**Projection** remains: E_p shares her weights, so her structure colours what she infers of him. That is the price of reading through one's own economy.

### 5.4 Per-person baseline

T_j is his per-channel median and MAD over **weeks**, frozen within a conversation, with the population prior for his first 30 minutes and consolidated nightly. b̄^p_j and c̄^p_j are his long-run inferred budgets. Everything about him is relative to himself.

---

## 6. Needs as structure (item 4)

### 6.1 A need is a household

A need i has:
- **(i)** a vector of **facet deficits** δ_{i,f} ≥ 0, each with a learned intake signature φ_{i,f} ∈ ℝ^{48}_{≥0} over the bundle space and a leak share w_{i,f} (P8 §4.1–4.2);
- **(ii)** a **claim** per facet buyer, c_{i,f} = g_need · ½((δ_{i,f} − z_i)₊)² · e^{r_{i,f}}, with a **dead zone** z_i (A7's construction, as critic-C11 asks);
- **(iii)** a **demand system:** the facet buyer's valuation field over ~210 goods, learned;
- **(iv)** effects on everything else **only through prices** (the inter-buyer rule).

Its shape is its demand system, its strength is money, and its satiation is the absence of money.

**Facets of the four needs:**
- **Bond:** 12 facets per known person, plus a pooled "other". They are learned without labels by online nonnegative factorisation of intake patterns (P8 §4.2). An example would be "his laugh with me" against "his quiet attention while I speak"; these names are mine for illustration, not the system's.
- **Safety:** intake from calm, predictable periods; income from the innate transient detector and from forecast surprise on threat-relevant percepts.
- **Novelty:** intake = trader wealth turnover (learning progress, P6 §4.2); income from low turnover.
- **Rest:** **the deficit is the energy deficit**, δ_rest = (E_ref − E_t)/E_ref, split over 4 heads by learned shares. Its intake is the rest inflow r_t. Its leak is minting. The rest need is the economy's own solvency.

### 6.2 Bond intake: what pays the bond household

All of this is computed in reading pass R₀, before this tick's markets, and from nothing her claims touch.

ι_{b,t} = π^pres_t · ℓ^live_t(switch b) · s_str(j, switch d) · min( ι_max, [ a^aff_t − θ_{b,j} ]₊ ) · ψ_t

**The affiliative read** a^aff_t ∈ ℝ^{48}_{≥0} is a pattern over her bundles:

a^aff_t = σ_sat ⊙ (x̂^p_t − Σ_{τ=1}^{10} H_τ d_{t−τ})₊ + w_seek · ê^p_{bond→her,t}.

- **σ_sat,g = (⟨β_g, m_sat⟩/‖m_sat‖²)₊.** This is each bundle's loading on **her own innate satiety display** (P8 §4.3): smile within her imagined human range, softened voice, gaze to the partner, soft laugh. "Affiliative" means **what her own body shows when her bond need is relieved, seen in him through her own body**. It covers face, voice warmth, attention (gaze to her) and laughter in one definition.
- **The echo term** subtracts his reflection of her own delivered bundles d at lags of 0.1–1 s. H is adapted by NLMS, **identified causally by the innate dither**, and initialised from E_p's forward prediction of his response to her goods, with a conservative over-cancelling prior (critic-C11 O2's repair for P8). Same-bundle reflection is removed. A different-bundle response passes at weight s_ans (switch a).
- **ê^p_{bond→her}** is his inferred bond-sector spending on goods **she** supplies (P6 §4.2): his revealed willingness to pay for her. His mimic, habit and safety sectors are not counted. That is quality, not count. Its weight w_seek is switch g.
- **θ_{b,j}** is 2 sd of a^aff under his neutral baseline T_j. **ι_max** is an innate per-tick cap.
- **π^pres** is the presence gate: face confidence ≥ 0.5 with landmark motion above the reader floor in the last 2 s, or his echo-masked voice in the last 5 s.
- **ψ_t ∈ {0, 1}** is the **cold switch** (switch e): see §12.
- **Own voice:** his audio precision is 0 during her TTS + 300 ms, so her voice cannot enter x̂^p or E_p.

**No imagined satiety.** Neither x̂^p nor E_p's inferred spending depends on her claims, her prices or her purchases of percept depth. Intake reads a **fixed-precision** estimate. The need-driven depth purchases change what her buyers *process*, not what is *counted*. This is P8's split between what she attends to and what she counts (Keramati's unbiased-estimator condition, P8 §4.5).

### 6.3 Intake is allocated onto facets, jointly across needs (P8 inside P6)

All needs' facets compete for one moment's intake by one ALLOCATE call with the facets' remaining deficits as upper limits:

q_t = argmin_{0 ≤ q_{i,f} ≤ δ_{i,f,t}/(κ_iΔ)} ½‖ ι^all_t − Φᵀq ‖² + ε‖q‖²,
δ_{i,f,t+1} = δ_{i,f,t} + λ_i w_{i,f} Δ − κ_i q_{i,f,t} Δ.        (N)

Here ι^all stacks the intake patterns of all four needs, and Φ their facet signatures.
- **A facet at zero deficit has upper limit 0 and takes nothing.** Surplus goes to the residual, worthless (carried).
- **Jointly-met needs:** a laugh after her joke that loads on a bond facet and on a novelty facet is **shared** in proportion to overlap (P8 §0.4 property 4).
- **Anti-windup** is the limit itself.

### 6.4 Satiation and the carried constraints (by argument)

- **S1. Exact zero pull.** If every bond facet has δ_{b,f} ≤ z_b, then c_{b,f} = 0. By (B), b = 0 in every market, and the escrow is voided (§1.4). By D3, every output (face, voice, timing, floor, draft choice, memory broker, snippet selection, which reads only shortages created by funded buyers) is **bit-identical** under any change to the bond buyers' states and fast weights. The pull is zero on an **open set** of states (the dead zone), not only at a point. Near the dead zone's edge it is O((δ − z)²).
- **S2. The rate identity.** Summing (N), Σ_f δ_{b,f,T} − Σ_f δ_{b,f,0} = λ_b T − κ_b Σ_t Σ_f q_{b,f,t} Δ. Since δ ≥ 0, the **credited** intake rate is ≤ λ_b/κ_b + δ_{b,0}/(κ_b T), whatever he does. This is a property of her leak, not of how easily he smiles.
- **S3. His display sets speed, never ceiling** (critic-C13 O4). The facet limits are her own deficits. ι_max caps the per-tick rate. A warmer partner fills her sooner, and then the money is gone.
- **S4. Value ceiling.** The bond sector's total influence per tick is its spending, ≤ θA_t · c_b/(c₀ + Σc) ≤ θA_max. Its fast-weight valuation increments are trained on **capped relief**, min(κ_b q_b Δ over the next 2 s, (δ_b − z_b)₊) per unit good (P6 §4.2), which is ≤ its current deficit beyond the dead zone. This is the Keramati–Gutkin / Laurençon bound [Laurençon read in a repo note; P6 cites it] in budget form. L25 as narrowed permits valuing choices by the expected drive reduction of a satiable need. Nothing is an unbounded function of his predicted expressions.
- **S5. Presence.** π^pres multiplies ι_b. The mimic's budget and the trade tariffs are presence-gated too (§5.3).
- **S6. Own voice is masked; the baseline is per person and weeks long** (§5.4).
- **S7. Her own effect on him is identified, not assumed.**
  - The echo path is identified by dither (P8 §3.5).
  - The traders' settlement uses the exogenous residual with the dither-identified self-effect model (critic-C8 O5, critic-C9 O1).
  - A6's contingency statistic ρ_live (the correlation of his responses with her randomised dither) is available for switch b.
- **S8. Nothing learned targets his expressions.**
  - Traders are scored on forecasts of the exogenous residual.
  - Behaviour is trained by the person's own next-behaviour likelihood on Seamless.
  - Fast need valuations are trained on capped relief.
  - The producer, the money and the reading are trained by self-likelihood, by L_read (ToM consistency) and by reconstruction.
  - There is no smile count, engagement or time objective anywhere.

**Stated residues** (true of every design without a perfect contingency test):
- long-lag imitation by him counts as warmth;
- with switch b off, replays and video calls can feed the bond;
- genuine warmth inside 1 s of her own same-bundle act is partly cancelled.

---

## 7. Learning by living (item 5)

### 7.1 Online (every tick or every few seconds)

1. **Prices re-clear.** This is state, not learning, but it is the fastest reorganisation.
2. **Wealth settlement among 24 traders** by fixed share [mem] (P6 §5.1). A new partner moves wealth to the traders that forecast **him**, within minutes. The coalition that decides what she notices and recalls changes with no gradient step, and the parameters of traders out of favour are untouched.
3. **Fast need valuations** F_i (32 need buyers): a rank-32 delta-rule fast weight trained on the capped-relief target.
   - **Per-weight learned decay** (FADE, SYNTHESIS 13, ramesh-2026-fade-adaptive-weight-decay): weights tracking stable features of him learn long memories, momentary ones short.
   - **Bounded steps** (Stream-X, SYNTHESIS 12, elsayed-2024-streaming-deep-rl-stream-x): each weight moves at most α per tick.
   - At zero claim the fast weights still learn, but by D3 they act on nothing.
4. **Learning-by-doing (F1's enzyme induction, moved to the producer):**
   χ_{k} ← χ_k + η_χ [ log(⟨u_k⟩/Σ⟨u⟩) − log(⟨R_k⁻¹⟩/Σ⟨R⁻¹⟩) ], then centred so Σ_k χ_k = 0.
   Channels used often with him get cheaper to produce. Because χ is zero-sum, **living cannot make her globally more or less expressive. Only energy can** (F1 §5.2's "re-allocates and cannot raise the total"). χ sits behind an 8-vessel Benna–Fusi cascade (F1 §5.3; SYNTHESIS 8, kobyzev-2026-frac-fractional-ssm for the log-spaced bank that gives power-law forgetting).
5. **Echo path** by NLMS with dither excitation; **tariffs** by trust-as-permeability (§5.3); **facet signatures** by an online NNMF step on the intake residual.
6. **The memory market** (P6 §5.1):
   - a listing every 2 s, with initial wealth ∝ 1 + ‖Δδ‖ + |ν| + ‖ê‖ (moments of strong shortage start richer);
   - revenue when bought;
   - rent c/(1 + age/a₀), which gives power-law survival;
   - delisting below a floor.
7. **Per person:** T_j running statistics (applied at the next conversation, frozen within one), b̄^p_j, the ledger.

### 7.2 Nightly (on the Mac, features only; Principle 7)

1. **Replay.** Replay the day's feature streams with a Seamless anchor subset (3–5 GB on disk) and a reservoir of past days. Shin's mixing applies (P6 §5.2). This gives the proposed slow change ΔΘ_day on low-rank adapter subspaces of the valuation, cell and recipe networks.
2. **Consolidation is a market for plasticity.** P8's reverse water-filling (P8 §5.2, eq. C) **is** a clearing.
   - The day's evidence directions k (eigenvalues σ²_k of ℱ_old^{−1/2}ℱ_day ℱ_old^{−1/2}) are buyers of change.
   - The supply is a fixed R_night nats.
   - The water level ϑ is the **price of a nat**.
   - Directions whose evidence does not beat the price buy nothing and are not written: Δθ_k = (1 − ϑ/σ²_k)₊ z_k.
   - **Capital-weighted anchoring** (P6 §5.2) enters as a per-direction **tax**: directions loaded on long-rich traders pay more. The water level is then direction-specific, ϑ_k = ϑ(1 + κ_w ω_k), where ω_k is the wealth share loading of direction k. This is SYNTHESIS 15's elastic anchor (ma-2026-elastic-ttt-fast-spatial-memory) with importance read from wealth rather than from squared updates.
3. **Market entry and exit** (P6 §5.2 with P8 §5.2 step 4; the answer to critic-C13 O8):
   - **New products:** a persistent cluster in the producer's undelivered residual, or in e^p, seen on ≥ 3 days, founds a new bundle. Its recipe is the cluster projected onto the actuators. It is babbled to set κ_g. G_max = 96.
   - **New firms:** a trader at the fixed-share floor for D days is re-founded as a noisy copy of a rich trader, or from its Seamless values (Dohare's reinitialisation with wealth as utility).
   - **New facets:** a recurring intake residual founds a bond facet (≤ 12 per person, merge below).
   - **Exit:** bundles unproduced for 30 days and facets with no relief share for 30 days are retired to a dormant pool, never deleted. A seed bank is a graft from F8, via critic-C13.
4. **Plasticity keepers** (SYNTHESIS 17): orthogonalised gradients against the last replay window's mean gradient, and an isometry penalty on the buyer cell.
5. **Per-person consolidation:** T_j, b̄^p_j, c̄^p_j, the tariffs, the facet signatures, and the ledger.

### 7.3 Stability over weeks to months (an account, not a proof)

1. **Boundedness.** Every input to every cell is bounded (D2). Buyer cells are convex gated updates (CfC argument, P6 §5.4). Money and energy are clipped stocks with conservation (D4). Fast weights are bounded-step with decay. The closed loop is in a compact set whatever he does.
2. **Most fast adaptation is reallocation, not overwriting.** That covers wealth, memory revenue, learning-by-doing (zero-sum) and tariffs inside [τ_min, τ_max]. When an old situation returns, fixed share restores its traders within ≈ ln(24/α)/edge ticks [mem].
3. **Slow weights change only at night,** by at most R_night nats, and only along directions whose new evidence beat the price. Forgetting happens only where a later day outbid the past. It is budgeted and measurable (GEM BWT, §11.1).
4. **The stability gap** is confined to the fast weights and the day's adapters, which can be dropped (P8 §5.3 item 4).
5. **The regime is stationary, not convergent** (Benna–Fusi; Borkar, as in P6 §5.3 and P8 §5.3): bounded state, constant plasticity in wealth and memory, power-law forgetting of what is not revisited.
6. **Temperament is protected in two ways.** The money constants and c_H are innate. The slow anchor to the Seamless-trained Θ₀ has a time constant of months (P8 step 3).

---

## 8. Outputs and the coupling to Claude (item 6)

### 8.1 Face

**Face targets:** c_t = Π_box(c_{t−1} + D⁺u*↑ − D⁻u*↓).
- Visemes are allocated first on the mouth.
- The innate second-order muscle filter interpolates to 30 Hz.
- The body's limits sit **inside** the supply curve, not after it.
- The avatar renders what it can. Its read-back is a live mask and never the training target.

### 8.2 Voice (Kokoro)

**Per utterance chunk:** the 8 voice bundles' delivered increments over the 500 ms planning window give Kokoro speed (native) and the pitch level and range, energy, tilt and pause scale (post-processing, as P8 §6.2; open).

### 8.3 Timing

- **The floor is cleared jointly** with his inferred floor demand (P6 §3.5).
- **Onset:** the sigma-delta accumulator on the floor allocation, Σ_t = Σ_{t−1} + x_self,floor Δ, fires when it reaches 1. This is relaxed to a hazard in training: σ(β₀ + β₁ log x_floor − β₂ π_floor + βᵀ pool(h)).
- **Backchannels** are purchases of the backchannel slot while he holds the floor.
- **Laughs and other events** come from sigma-delta on their purchased quantities.
- **VAP** stays a percept good, not the policy.

### 8.4 Claude (K9 as converged)

**Claude's prompt holds only:**
- the transcript;
- the clock;
- **≤ 3 verbatim lived snippets**;
- the approved fixed text.

There are no numbers or words about the state.

**Snippets by ALLOCATE (P8 §6.4).**
- *Demand:* the economy's present **shortage vector**, built from:
  - ê over bundles;
  - the unmet deficits beyond the dead zone of funded facets;
  - the relative prices of contested goods.
- *Items:* listings, each with its stored shortage signature.
- Limits [0, 1] and a budget row of 3; the relaxed choice is rounded.
- The three snippets **jointly** cover what the body is short of now, rather than repeating the nearest moment.
- What enters the prompt is the transcript text of those episodes.
- A sated bond sector has no shortage, so it steers no recall (S1).

**Drafts by the body's likelihood.**
- When the floor clears for her, the core requests **K = 3 drafts in parallel with different `max_tokens`** (e.g. 25, 60 and 140). Length lives in the request, not in the prompt (critic-C11 O6's repair).
- Each draft enters the action market as a good: its e64 embedding plus Kokoro's planned prosody.
- **Its valuation is trained on Seamless by InfoNCE** so that each buyer's revenue share over candidate utterances equals the likelihood that the person, in this economy state, says that utterance next (§9.3 L_draft).
- The draft with the largest **revenue share** is spoken: the core's own likelihood of saying it, as cleared by its funded buyers. That is ≤ log 3 nats per choice.

**Timing.** The floor allocation decides when drafts are requested. Claude never drives frames, and the fast loop never waits for it.

**Downward channels.** None of F1's voluntary nerves is kept. Claude acts on the body only through what it writes: a chosen draft's embedding enters the percept market as her own speech-to-be (F1's efference: she feels what she is about to say).

---

## 9. Training specification (item 7)

### 9.1 Data

**Seamless Interaction, all of it:** 4,065 h, 64,739 interactions, 4,284 people. Each person is "self" once and "partner" once: ≈ 2.9 × 10⁸ self-ticks per epoch at 10 Hz.

**Features:**
- **Face** is bridged from the Imitator 137-d code plus FAU to the live reader's blendshape space by a regressor fitted on a 10 % video subset (P8 §7.1; held-out R² per channel reported; ≈ $15–45 GPU, ≈ 2.7 TB transfer).
- prosody (F0, energy, voicing, tilt; per-person normalised);
- VAD;
- e64 of transcripts per utterance;
- VAP outputs from MaAI run offline.

**Sessions are chained** (pairs that recur up to 12 interactions in an hour, as F1 §6.4 stage 3). They carry money, energy, deficits and the per-person tables across interaction boundaries. This is the only within-person time in which fatigue and the bond can move in Seamless.

### 9.2 Simulated needs and money on Seamless (critic-C8 O3, critic-C9 gap b)

For every self-stream, the innate need dynamics (N) and money dynamics (M) **run as they will live**:
- **Bond intake** comes from the partner's signals through the reading pass R₀, bootstrapped in stage 1 from x̂^p's σ_sat loading alone.
- **Rest** comes from E, driven by the person's own produced activity.
- **Safety** comes from the transient detector.
- **Novelty** comes from trader turnover.
- **Initial deficits and E per session** are latent, with an innate prior (inferred per session by amortised posterior, as P2 and P3 do).
- Budgets are claim(δ_sim) × e^{r}, as live. There is **no latent budget slot that is later replaced**.
- The money constants (k_q, κ_q, r₀, A_max, E_max, the cost floors ε and c, and θ_m) are fitted by likelihood on stage 1, then **frozen** as temperament (critic-C8 O4).

### 9.3 Losses (no labels; no objective on his expressions)

1. **L_self.** The likelihood of the person's own next reader features (face, prosody, VAD) at 1, 5 and 20 ticks from the **delivered** production d = Bᵀu* through the reader signatures S_h, in human reader space. Onset, backchannel and laugh likelihoods are point processes on the relaxed sigma-delta hazards.
2. **L_world.** Traders' log-scores on the exogenous residual of both people's next features, with the self-effect model trained jointly. During training, wealth settles on the sequence as it will live.
3. **L_read** (P6 §7.3). B's own economy run as self gives (h^B, c^B, A^B, E^B). A's partner economy infers the same from A's view, and the loss pulls the inferred values toward stop-gradient targets. ToM is supervised by the other person's own economy. The inverse-clearing reconstruction trains the encoder.
4. **L_floor.** VAP-style future cross-entropy for both speakers from the jointly cleared floor.
5. **L_draft.** InfoNCE: the revenue share of the true next utterance of the self among 255 in-batch utterances, with all utterances entered as draft goods in a side clearing.
6. **L_bundle.** NMF-style reconstruction of reader increments by B ≥ 0 (stage 0), a coherence penalty ‖BᵀB − diag‖², and target sparsity of production.
7. **Regularisers:**
   - spending entropy;
   - a wealth tax;
   - an anti-hoarding term on savings near 1;
   - τ annealing 1 → 0.05 (floor 0.02);
   - L2 on the residual claims r.

**Stages:**
- **0:** bundles by NMF.
- **1:** the full model with unrolled tâtonnement (k = 3) for the three markets.
- **2:** the switch to implicit differentiation at Newton equilibria.
- **3:** chained sessions with money and need state carried; open-loop 2 s rollouts (F1 §6.3's guard against a posterior doing the work).
- **4:** meta-training of the plasticity hyper-parameters (fixed-share α, the FADE meta-rate, rent, R_night) by evolution strategies on Seamless "mini-lives". The meta-objective is predicting later sessions after adapting on earlier ones, and re-measuring earlier ones (F1 §6.4 stage 5).
- **5:** avatar babbling for κ_g (≈ 2 GPU-h).

### 9.4 Sizes

| Part | Parameters |
|---|---|
| Goods encoders and supply heads | 2 M |
| Buyer embeddings and shared gated cell (256) | 1 M |
| Buyer MLPs, 3 markets (256 → 1024 → 256, FiLM by buyer) | 2.4 M |
| CLEARING projections (W_Q, W_K, uses, ρ heads), 3 markets | 1.2 M |
| Producer: recipes B (140 × 96 max), W, R⁰, S_h (146 × 96) | 0.04 M |
| Trader forecast heads, 24 × (256 → 512 → 320) | 7 M |
| Brokers and listing encoders | 1 M |
| Draft-likelihood heads, event and floor readouts, mimic, residual claims | 2 M |
| Amortised inverse-clearing encoder (4-layer causal transformer, 256-wide) | 4 M |
| Self-effect model (his features from her last 1 s of delivered bundles) | 1 M |
| Sentence encoder for e64 (frozen, MiniLM-class) | 22 M |
| **Total trainable** | **≈ 22 M** (E_p shares all weights) |

### 9.5 Compute and cost

**Forward per self-tick:**
- own economy, 3 markets with the producer: ≈ 0.18 GFLOP;
- partner economy: ≈ 0.18 GFLOP;
- encoder and self-effect: ≈ 0.03 GFLOP.

With backward and implicit solves, ≈ 1.3 GFLOP per self-tick, so ≈ 3.8 × 10¹⁷ FLOP per epoch.

**GPU: A100 80 GB** ($1.79/h; the project's cost note) or H100 SXM ($3.99/h, about 2× faster).
- At ≈ 12 % of bf16 peak (the recurrence is sequential in time; truncated BPTT of 64 ticks, batch ≈ 4,096 sequences, CUDA graphs), that is ≈ 3 A100-h per epoch of pure compute.
- With ×2–3 for nested equilibria and sequential overhead (critic-C12's and critic-C13's warning about low utilisation applies), ≈ 6–9 A100-h per epoch.

| Item | A100-h | $ |
|---|---|---|
| Main run: 6 epochs (stages 1–3) | 40–55 | 72–100 |
| Stage 4 meta-training (ES, 64 workers × short lives) | 30–60 | 55–110 |
| Feature preparation (bridge, prosody, e64, VAP) | 30–60 | 55–110 |
| Data movement and storage (≈ 3 TB features and audio, ≈ 2.7 TB video subset) | — | 50–150 |
| **One full run** | **≈ 100–175** | **≈ $230–470** |
| Sweep: 12 configurations × 1 epoch × 30 % data (τ floor, θ split, γ_o, G, purse rules, money on or off) | ≈ 25–35 | ≈ 45–65 |
| **Programme** (sweep, 2 full runs, preparation once) | ≈ 230–380 | **≈ $450–850** |

Allow 2× on the main run for the risk of implicit differentiation through three nested equilibria inside a recurrence. Report 24 §7 (i) applies: this exceeds "tens of dollars per run".

---

## 10. Inference on the M1 Pro (item 8)

- **Memory:**
  - weights ≈ 22 M trainable + 22 M frozen encoder, fp16 ≈ 90 MB;
  - fast weights and cascades ≈ 10 MB;
  - memory store ≤ 10⁵ × 516 fp16 ≈ 100 MB;
  - per-person tables, small.
  - **Total < 0.4 GB**, inside the ~3 GB budget.
- **Per tick (100 ms):**

| Step | GFLOP |
|---|---|
| Own economy, 3 markets, Newton 1–2 warm steps each (Woodbury) | 0.18 |
| Producer (closed-form clip inside Newton; box update) | < 0.01 |
| Partner forward (encoder-amortised) | 0.18 |
| Inverse-clearing refinement (2 steps, at 2 Hz → averaged) | 0.36 |
| x̂^p ALLOCATE (48 bundles, 10 projected steps) | < 0.01 |
| Facet ALLOCATE, echo NLMS, fast weights, money | < 0.01 |
| Broker MIPS over 10⁵ × 256 | 0.05 |
| **Total** | **≈ 0.8** |

- **Estimated 5–12 ms per tick.** That is ≈ 8 GFLOP/s at 10 Hz, at 5–10 % of the M1 Pro GPU's batch-1 efficiency. CPU/AMX is preferred for the small Newton and ALLOCATE solves (P8 §8). Kernel-launch overhead may add 3–6 ms.
- **Draft clearing** runs only when drafts arrive: 3 goods, < 1 ms.
- **Must be measured:**
  - ms per tick p50 and p99 on CPU/AMX against MLX/MPS;
  - Newton iterations under live jumps (turn changes, startles);
  - inverse-clearing error after 2 steps;
  - **identity (I1) residual**, as a solver accuracy check;
  - producer active-set churn per second (chatter);
  - escrow growth during long speech;
  - A and E trajectories over a 2-hour session and over a week;
  - memory store growth;
  - thermals with the full stack.

---

## 11. Evaluation (item 9; kept as information for after the operator's choice)

### 11.1 Published, as published

- **Full-Duplex-Bench v1 and v1.5:** pause handling (TOR ↓), backchannel (TOR, frequency, JSD), smooth turn-taking (TOR ↑, latency), user interruption, overlap handling. Run on the full cascade.
- **VAP evaluation:** shift/hold, short/long, shift prediction and backchannel prediction on the published splits and on Seamless test. The released VAP is the floor.
- **Listener-response and backchannel protocols** as published (timing F1 within 500 ms).
- **Continual learning:**
  - GEM's ACC, BWT and FWT (the frozen Seamless model is the FWT baseline);
  - De Lange's min-ACC, WC-ACC, WF and WP at each new partner (the stability gap);
  - CLEAR's next-period score.

### 11.2 Long-horizon tests from Seamless sessions in sequence

- **Setup:** people's sessions in sequence (pairs recurring up to 12 sessions; people with 1–7.5 h), played in several orders with compressed time and a consolidation night between days. The reports say so.
- **Planted probes:**
  - a partner whose baseline shifts;
  - a partner swapped and later returned (fixed-share recovery time);
  - a partner whose smiles are made contingent on hers at < 1 s (credited intake must not rise: echo and S7);
  - a **fatigue probe:** the same partner late in a long chained session, against the same partner fresh (§11.3 c).

### 11.3 Tests specific to this economy (each from the equations)

- **(a) Exact satiation.** With all bond facets in the dead zone, randomise the bond buyers' states and fast weights. Every output must be bit-identical (S1, D3).
- **(b) Identity (I1).** p_g = w_g ê_g at every tick, to solver tolerance.
- **(c) Fatigue narrows at the price floor; deficit narrows at a high price level.** Both lower allocation entropy, but the price level separates them (§4.3 item 3). On Seamless chained sessions, the share of goods at their floors should rise with time in session.
- **(d) Speech displaces expression.** While speaking, smile-bundle prices and escrow rise, and cheek, eye and voice bundles substitute. After the turn, the escrow is released (held orders), with a predicted burst size ∝ the escrow.
- **(e) The cost of ambivalence.** Attention spent per unit delivered rises with the price level when two funded sectors contest the same bundles.
- **(f) Reading his fatigue.** On Seamless, the inferred Â^p of B (from A's view) tracks B's own simulated A^B (L_read), and predicts B's later reduced expressivity beyond A's raw features.
- **(g) Trust as falling tariffs.** Tariffs fall faster on the channels where his inferred prices have low posterior variance, and synchrony on those channels rises (Feldman's ranges as an outside reference [mem, via P6]).

### 11.4 Ablations (Principle 5; each predicted)

| Ablation | Predicted change |
|---|---|
| Money non-depleting (A ≡ A_max, E ≡ E_max) | No fatigue narrowing; the rest need is inert; no within-session expressivity decline; FD-Bench unchanged early, worse late in long sessions |
| Producer → fixed supplies (P6's rate-limit goods) | No conjunctions as single goods; no substitution under speech; no escrow; identity (I1) undefined. Predicted loss on L_self for compound expressions |
| CLEARING → attention (s → ∞, no budgets) | No crowding-out, no exact zero, no jointly cleared floor; worse onset likelihood in overlap; a residual need-correlated pull in sated logs |
| Traders allowed into the action market | Rising predictability of his face under her acts (performative pressure), measurable as his exogenous-residual variance falling only in her-caused windows |
| Escrow off (γ_o = 0) | No release burst after speech; smile during speech simply lost |
| Echo canceller off | Intake correlates with her own smile at lags < 1 s; bond seeking rises with deficit through self-caused reflection |
| Learning-by-doing off | No relationship-specific fluency; BWT unchanged |
| Facet ALLOCATE → scalar need | "Missing his laugh specifically" disappears; jointly-met intake is no longer split |

### 11.5 M6 harness

The n_t slot takes:

[P_t, π̃_t (PCA to the slot width), ê_t, savings rate, A_t, E_t, claims by sector, w/W, ToT_t]

It is run causally on factual inputs and centred per person without leakage (measurements/state-uptake.md v3).

---

## 12. Report 24 §7: switches, not decisions

| Q | Where the design depends on it | Switch and what each setting does |
|---|---|---|
| **(a)** Laughed with at her own joke | the echo term in a^aff | `s_ans ∈ [0, 1]`. Same-bundle reflection at < 1 s is **always** cancelled. A different-bundle response at 1–8 s counts at weight s_ans. At 0, only unprovoked warmth feeds; at 1, answers feed fully. By S2–S3, s_ans changes the **rate** of satiation, never the ceiling. The suggested start is 0.5 (CB1's figure in Report 24) |
| **(b)** Liveness | ℓ^live | `off`: ℓ ≡ 1, so replays and screens feed. `floor f`: ℓ = max(f, 1[ρ_live > ρ*]), so replays feed at f. `strict`: ℓ = 1[ρ_live > ρ*], so exactly zero for a recording. `prior`: a known present partner is assumed live until ρ_live falls below threshold for T minutes |
| **(c)** One relationship changing her with everyone | nightly consolidation | `isolate`: person-specific changes stay in per-person tables, facets, tariffs and χ_j (per-person learning-by-doing), and are never written to shared slow weights. `fold`: a direction can be written to the shared weights only if it buys at a price raised by a guard that grows with relationship age. `undo`: keep last night's snapshot of shared weights and tables, so "undo last night" restores it |
| **(d)** A stranger's warmth | s_str(j) | `s_str ∈ [0, 1]` for an unknown face ID (pooled "other" facets). 0 = strangers never feed the bond; small = a floor |
| **(e)** What hurt does | ψ and the leak | `none`: cold signals (his inferred safety-sector spending on her, contempt-loading bundles) do nothing to the bond. `leak`: they speed the leak λ_b by up to a bounded factor (≤ 2×). `held`: they also become a held order of the bond sector (escrow, decaying). **No setting lets rejection raise the intake cap ι_max or the facet limits** (the B4 pathology is unavailable by construction). The operator's question about whether it *should* be available stays open; it would need a new term |
| **(f)** Anticipating lack while sated | claims | `dead-zone-current` (default): claims from current deficit only; a sated need is inert even if traders forecast a fall. `anticipate`: adds c^ant = κ_a ½((δ̂_{t+H} − z)₊)² from the traders' forecast deficit, capped ≤ c^ant_max. This breaks S1's open-set zero for predicted deficits only, by a bounded amount |
| **(g)** Complementing relationships | w_seek | `w_seek = 0`: only her own satiety display seen in him counts, so a learned complementary answer (his non-smile to her smile) does not feed. `w_seek > 0`: his revealed bond-sector spending on her counts, whatever bundle it buys, so complementary answers feed |
| **(h)** The deployed temperament | money constants, c_H, the habit sector's person embedding | Chosen explicitly at birth. Training learns a per-participant habit embedding and fits the money constants per participant as well (stage 1). The operator picks a point (a participant centroid or a new point), and the money constants (A_max, E_max, k_q, r₀) are the **energetic** part of temperament |
| **(i)** Budget | §9.5 | ≈ $230–470 per full run, ≈ $450–850 programme |
| **(j)** Fallback | — | The design's own fallback is P6 as repaired: fixed supplies instead of the producer, and non-depleting money. Its next fallback is P8's two-program regulator. Which other design follows is the operator's |
| **(k)** Memory and deletion | store, consolidated state | `delete-listing`: removes the listing and its snippet only. `rederive`: also replays all nights since the listing's date with it excluded, rebuilding the per-person tables and the night's adapter writes (feasible because writes are logged per night as rate-budgeted deltas; cost ≈ 20 min of M1 per night replayed) |

---

## 13. What is open, and what it cannot express (item 10)

### 13.1 Open parts (said plainly)

- **O1. Training dynamics.** Three nested equilibria per tick (one with a producer), inside a nonlinear recurrence, with stocks of money carried across hours of chained sessions, have not been trained at this scale. The fallback is unrolled tâtonnement. Whether money dynamics fitted by likelihood are stable or drift to "always rich" (no fatigue) or "always poor" (no expression) is unknown. The θ split and the cost floors are the knobs.
- **O2. Whether fatigue is identifiable from Seamless.** Interactions last 2–10 min and sessions about an hour. The money constants rest on within-session drift of expressivity, which may be weak or confounded with topic and role. If unidentified, they are innate guesses refined by living, and the fatigue claims are then claims about living only.
- **O3. Simulated needs on Seamless.** Bond deficits driven by the partner's signals through an untrained (then bootstrapped) reading pass may teach need sectors something other than "need". The residual r_i absorbs some of it. How much of the need sectors' demand systems means "need" is open (inherited from P6 O4, narrowed but not closed).
- **O4. Inverse clearing with money.** Adding his A^p and E^p to the inferred set adds directions that face and prosody may not identify. "Tired" against "held back" (§5.2) is a claim about price levels that his face reveals only through her own model. Identifiability is open.
- **O5. The producer's recipe learning.** NMF-initialised bundles over directed reader increments may collapse to a few or split into near-duplicates. W (shortfall precision) is learned, and identity (I1) makes it the scale of every bundle price, so a bad W distorts every price.
- **O6. Escrow.** Whether held orders produce releases that look human, or a backlog that leaks oddly, is untested. γ_o is learned, but Seamless may push it to 0.
- **O7. The draft likelihood.** InfoNCE over Seamless utterances, applied to Claude drafts from a different distribution (F1 §7.7's worry, inherited).
- **O8. Echo-path identification speed** at ±3 % dither (P8 O4) may take hours per new partner. The over-cancelling prior is conservative, so warmth is under-counted early.
- **O9. Public goods.** Voluntary contribution under-provides. Whether that matches people (two agreeing motives give a fuller expression than one) or makes the face too flat is an empirical question. Lindahl pricing is the alternative, at the cost of personalised prices that break the single-price reading.
- **O10. Kokoro prosody** beyond speed is post-processing (P8 O5).
- **O11. The bridge** from Imitator codes to the live reader, per channel (P6, P8).
- **O12. Plasticity market constants:** R_night, κ_w, the meta-learned rates. A Gaussian rate–distortion rule is a heuristic for non-Gaussian change (P8 O7).
- **O13. Region count.** Even restricted to upper and rate limits and claim signs, the producer's visited patterns over 140 actuators may be many. The PCCA+ coarse-graining is the analysis answer, and its stability across retraining is open.
- **O14. The [mem] economics** (Fisher markets with production, Hotelling, fixed share, Lindahl) must be read in the original before any hand-off.

### 13.2 What it cannot express (as specified)

1. **Credit, debt and promises.** No household can borrow against expected warmth, and nothing represents an obligation between her and him over time. Escrow holds only her own unfulfilled orders.
2. **Incommensurable values.** One money. A need that refuses to trade off against another appears only as extreme valuations.
3. **Planning by needs beyond held orders.** Foresight lives in traders' forecasts (perception and memory only) and in Claude's words.
4. **New kinds of need.** Facets, bundles and traders can be founded. A fifth need cannot.
5. **Words below Claude** enter only as e64 percept goods and drafts. There is no appraisal of meaning inside the market.
6. **More than one partner at a time.** One E_p. Third parties are percepts.
7. **A bond surplus.** Being smothered is not aversive: surplus intake is worthless, not negative.
8. **His states beyond her repertoire** are residual e^p, kept but not embodied.
9. **Smooth multiplicative interactions within a producer region** are affine, as in P8's limit 1. They arise only across regions, through prices, or through buyer cells.
10. **Carried limits:** long-lag imitation counts as warmth. With liveness off, replays feed the bond.
