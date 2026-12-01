# P6. CLEARING: a market-equilibrium layer, and the Bazaar core built on it

Designer P6 (field: economics and game theory). IS-v2 round A, new-primitive group. Written 2026-12-01.

**What I read.** In this folder, only 00-designer-brief.md and 00-primitive-addendum.md. Outside it: problem-internal-state-v2.md (decisions two to six), problem-internal-state.md, internal-state-obligations.md (v2 section and A–F), brief.md (Principles), to-test/internal-state.md (IS-9, for its carried constraints only), index.md (reading rounds 7 and 9), and the notes on Seamless, GPU cost and Mac inference, Full-Duplex-Bench, VAP, backchannels, Liu…Dulac 2025, Laurençon 2021 and Benna–Fusi 2016. M6 (measurements/state-uptake.md) was skimmed for its n_t slot.

**Economics sources, flagged.** The economics and learning-theory results used below are **cited from memory**, not read in this project; no note exists for them:
- Eisenberg–Gale (1959), the convex program for Fisher markets;
- Chen, Ye and Zhang (2007), and Cole et al. (2017), quasi-linear Fisher markets and their convex programs;
- Wu and Zhang (2007) and Zhang (2011), proportional-response dynamics;
- Gao and Kroer (2020), first-order methods for market equilibria;
- Afriat (1967), revealed preference;
- Kelly (1956), and Beygelzimer, Langford and Pennock (2012), prediction markets with Kelly bettors;
- Hanson (2003), LMSR;
- Herbster and Warmuth (1998), fixed share;
- Simon (1971), the scarcity of attention.

They should be read before any hand-off.

---

## §0. The operation: CLEARING

### 0.1 The idea in one line

Attention asks each query to split one unit of weight over the keys, **independently of every other query**. A market asks every buyer to spend a **budget** on **goods in limited supply**. **Prices** then rise until no good is over-sold, and a buyer may **keep its money** when nothing is worth the price.

CLEARING computes that equilibrium as a differentiable layer. It returns four things:
- the allocation;
- the prices, a dual vector that says how contested each good is;
- each buyer's unspent money;
- each buyer's mixed output.

### 0.2 Inputs and outputs

**Inputs:**

| Symbol | Shape | Meaning |
|---|---|---|
| H | N × d | buyer tokens |
| G | M × d | goods tokens |
| b | ℝ₊^N | budgets, given or b = softplus(H w_b) |
| s | ℝ₊^M | supplies, given or s = s_min + softplus(G w_s); s_min > 0 |
| ρ | ℝ^N | value of keeping money (the outside option); default 0 |
| ε | > 0 | reserve price |
| τ | > 0 | temperature |

**Learned maps:**
- Q = H W_Q and K = G W_K, so ℓ_ij = q_iᵀk_j/√d, the log value per unit of good j to buyer i;
- a use map u_ij = U(h_i, g_j) ∈ ℝ^{d_v}, what buyer i does with a unit of good j. In the simplest case u_ij = G W_V, as in attention.

**Outputs:**

| Symbol | Shape | Meaning |
|---|---|---|
| π* | ℝ^M | log prices; p = e^{π*} |
| X | ℝ₊^{N×M} | allocation: units of good j held by buyer i |
| E | ℝ₊^{N×M} | spending |
| r | ℝ₊^N | savings (unspent money) |
| Y | N × d_v | buyer outputs |
| Z | M × 3 | goods outputs: [π_j, revenue R_j = Σ_i e_ij, sold fraction Σ_i x_ij/s_j] |

### 0.3 The equations

**The price potential (strictly convex in π):**

Φ(π) = Σ_j s_j (e^{π_j} − ε π_j) + τ Σ_i b_i · log( e^{ρ_i/τ} + Σ_j e^{(ℓ_ij − π_j)/τ} ).

**The equilibrium:** π* = argmin_π Φ(π).

**Spending shares.** Buyer i spends by a softmax over "keep the money" (index 0) and the goods, ranked by **bang per buck** ℓ_ij − π_j:
- a_i0 = e^{ρ_i/τ} / Z_i;
- a_ij = e^{(ℓ_ij − π*_j)/τ} / Z_i, where Z_i = e^{ρ_i/τ} + Σ_k e^{(ℓ_ik − π*_k)/τ}.

**Spending, savings, allocation and output:**
- e_ij = b_i a_ij;
- r_i = b_i a_i0;
- x_ij = e_ij / p_j;
- y_i = Σ_j x_ij u_ij.

**Clearing (the first-order condition ∇Φ = 0):**

s_j (p_j − ε) = Σ_i b_i a_ij for every j,

so Σ_i x_ij = s_j (1 − ε/p_j) ≤ s_j. No good is ever over-allocated. The reserve ε holds back a sliver of unsold supply, and a good nobody wants sits at price ε.

**Limits:**
- **τ → 0.** The second term of Φ becomes Σ_i b_i max(ρ_i, max_j(ℓ_ij − π_j)). With ε = 0 and ρ = 0, this is the dual of the **quasi-linear Fisher-market** convex program (Chen–Ye–Zhang; Cole et al.). Each buyer spends only on goods of maximal bang per buck, and only while that is ≥ 1; otherwise it keeps its money. So CLEARING at small τ is a smoothed competitive equilibrium. By Fenchel duality (a sketch, to be checked), it is the optimum of the entropy-regularised quasi-linear Eisenberg–Gale program, i.e. a budget-weighted Nash-welfare allocation.
- **s_j → ∞ for all j (no scarcity).** Prices fall to ε, and a_ij becomes softmax_j(ℓ_ij/τ) with an extra "sink" slot. So **attention with a sink, scaled by the budget, is CLEARING's zero-scarcity limit**. This is a fact about the limits, stated for the critics, not a claim of novelty.
- **N = 1.** Attention with a sink, whose price vector bends the weights away from goods of small supply.

### 0.4 Solving it

**Newton on Φ:**
- the gradient is g_j = s_j(p_j − ε) − Σ_i b_i a_ij;
- the Hessian is H_Φ = diag(s ∘ p) + (1/τ) Σ_i b_i (diag(a_i) − a_i a_iᵀ), where a_i is buyer i's vector of goods shares. The second term is PSD, because Σ_j a_ij ≤ 1;
- H_Φ = D̃ − UUᵀ, with D̃ = diag(s∘p + (1/τ)Σ_i b_i a_i) and U = Aᵀ diag(b)^{1/2}/√τ (M × N). So **Woodbury** gives each Newton step in O(N²M + N³) rather than O(M³).

**Convergence:**
- From a cold start, 5–8 damped Newton steps reach |g| < 10⁻⁶ in my numerical check (the script is in the scratchpad, not kept).
- Live, **warm-started** from the previous tick's prices, 1–2 steps suffice.

**The cheap alternative: tâtonnement / proportional response.**
- The update is p_j ← ε + (1/s_j) Σ_i b_i a_ij(π), damped in log price.
- It is preconditioned gradient descent on Φ, at O(NM) per iteration.

### 0.5 Cost

**Time per call:**
- O(NMd) for the valuations (as attention);
- plus k_N Newton steps at O(N²M + N³), or k_T tâtonnement steps at O(NM);
- the backward pass costs one more Woodbury solve.

**Memory:** O(NM + Md).

**At the sizes used below** (N = 64, M = 256, d = 256):
- 4.2 M MAC for the valuations;
- about 1.3 M for each Newton step;
- so CLEARING costs about 1.5× an attention head of the same shape.

### 0.6 What it computes that attention or a recurrent update cannot

1. **Hard capacity across queries.** Σ_i x_ij ≤ s_j holds jointly over all buyers. Priority comes from willingness to pay (budget × relative value), and the buyer who loses a contested good is **redirected to substitutes** in the same operation. Attention's weights for one query do not depend on any other query. Clipping a sum of attention outputs to a range discards who wanted what.
2. **Exact abstention, and abstention that frees resources for others.**
   - A buyer with b_i = 0 drops out of Φ entirely. Every output of the layer is then **independent of that buyer's features** (∂/∂h_i ≡ 0), and its own output is exactly 0.
   - Its leaving **lowers the prices** others pay, so they get more. A gate on an attention head can silence a head, but it cannot hand the head's share of a limited resource to the others.
   - A buyer with budget whose valuations are all below price keeps its money (r_i = b_i): "nothing here is worth it" is an output.
3. **A dual summary.** π* ∈ ℝ^M is the marginal value of one more unit of each good, given **everyone's** demands. It is a global variable that attention never forms. Attention's column sums are unnormalised and fed nowhere; Sinkhorn-type normalisation fixes both marginals and has no budgets or outside option.
4. **Influence that scales with magnitude.** Attention normalises the query away. Here a buyer with twice the budget, at the same values, wins about twice the contested goods. The size of a drive therefore matters, but only up to the supply.

**A worked example** (τ = 0.05, ε = 0.2; my numerical check).
- **Three goods of unit supply:** lip-corner pull, brow lower, gaze to the partner.
- **Two buyers:**
  - buyer A values lip 3 and gaze 2;
  - buyer B values brow 3 and gaze 3;
  - all other values are 0.01.

| Budgets (A, B) | Prices (lip, brow, gaze) | A gets (lip, brow, gaze) | B gets | B's savings |
|---|---|---|---|---|
| (2, 1) | (1.54, 0.99, 1.06) | (0.87, 0, 0.62) | (0, 0.80, 0.19) | 0 |
| (0.5, 1) | (0.70, 0.70, 0.70) | (0.71, 0, **0**) | (0, 0.71, 0.71) | 0 |
| (0, 1) | (**0.20**, 0.70, 0.70) | **(0, 0, 0)** | (0, 0.71, 0.71) | 0 |
| (2, 6) | (2.20, 2.82, 2.82) | (0.91, 0, **0**) | (0, 0.93, 0.93) | **0.76** |

- **Attention**, with the same logits, gives A the weights (1, 0, 0) and B the weights (0, 0.5, 0.5) **in every row**: no row of the table changes them.
- **Under CLEARING:**
  - the contested gaze goes by budget;
  - a poorer A **substitutes**, giving up gaze and keeping lip;
  - a zero-budget A vanishes, and lip's price falls to the reserve;
  - a rich B buys out gaze and **saves**, because nothing else is worth its price.

### 0.7 The companion operation: INVERSE CLEARING (revealed preference)

**The problem.** Given an observed allocation of the motor goods, x^obs ∈ ℝ₊^{M_m}, and **one's own** valuation and use maps, find the budgets (and buyer states) that would make one's own market produce it:

b̂, ĥ = argmin_{b ≥ 0, h} ‖R(CLEARING(h, G, b, s)) − o^obs‖²_Σ + λ_b ‖log b − log b̄‖² + λ_h ‖h − h_prior‖²,

where R is the readout from allocation to observable expression.

**How it is solved.**
- Gradients pass through CLEARING by implicit differentiation, so this is analysis by synthesis in the coordinates of one's own market.
- An amortised encoder gives the initial guess. Then 2–3 gradient steps per tick are taken, warm-started.

**Where it comes from.** This is Afriat-style revealed preference made differentiable: infer the budgets that rationalise the observed choices under a known demand system.

**What it identifies.** Budgets are identified up to buyers whose demand vectors on the observed goods are collinear (§3.4).

### 0.8 Training CLEARING

- **The forward pass:** Newton to tolerance, with the solve itself under no-grad.
- **The backward pass, by the implicit function theorem at π*:**
  - dπ*/dθ = −H_Φ⁻¹ ∂_θ∇_πΦ;
  - for an upstream gradient ḡ, solve H_Φ w = ḡ_π by Woodbury, then accumulate −wᵀ∂_θ∇_πΦ into the gradients of ℓ, b and s;
  - the gradients through a, e, x and y given π* are ordinary.
  
  Because the equilibrium is unique (§0.9, D1), the implicit gradient is exact at convergence. No special estimator is needed.
- **τ is annealed** from 1 to 0.05. Below about 0.02, gradients concentrate on ties.
- **An unrolled alternative:** k tâtonnement steps, backpropagated through. It is biased but simple, and useful as a check.

### 0.9 Properties (derivations, short)

**D1. Existence and uniqueness.**
- Φ is a sum of s_j e^{π_j} (strictly convex), −s_j ε π_j (linear) and τ b_i · logsumexp of affine functions of π (convex). So Φ is strictly convex.
- It is coercive:
  - as π_j → +∞, s_j e^{π_j} dominates;
  - as π_j → −∞, −s_j ε π_j → +∞.
- Hence there is a unique π*, depending smoothly on (ℓ, b, s) for τ > 0.

**D2. Bounds.**
- ε ≤ p_j ≤ ε + Σ_i b_i / s_j ≤ ε + B_max/s_min;
- 0 ≤ x_ij and Σ_i x_ij ≤ s_j;
- 0 ≤ r_i ≤ b_i;
- ‖y_i‖ ≤ max_j ‖u_ij‖ · Σ_j x_ij, which is bounded.

**D3. Zero-budget irrelevance.**
- If b_i = 0, buyer i's terms vanish from Φ, so π*, X_{−i}, Y_{−i} and r_{−i} do not depend on (h_i, ρ_i), and y_i = 0.
- By D1's smoothness, ‖∂(π*, X, Y)/∂b_i‖ is bounded, so the effect is continuous as b_i → 0.

**D4. Monotonicity.**
- Raising s_j lowers p_j.
- Raising b_i weakly raises every price; this is a gross-substitutes property of the log-sum-exp demand.

### 0.10 Failure modes

- **Price blow-up** when a supply goes to 0. The fix is a floor s_min > 0. Intentional masking sets a good's valuations to −∞ instead of zeroing its supply.
- **Dead buyers.** A buyer whose ρ is too high relative to its values saves forever. Fixes: monitor savings rates, regularise ρ, and re-initialise as in §5.
- **Winner-take-all.** When budgets are themselves earned (§1.4), money can concentrate. Fixes: the fixed-share floor and a wealth tax (§5).
- **Ties at small τ** give flat or noisy gradients. Fix: τ ≥ 0.02.
- **Newton ill-conditioning** when all demand for a good is tiny. The reserve ε keeps the diagonal ≥ s_j ε.
- **Additive values.** Within one call, a buyer's utility is additive over goods. Complements (good j is worth something only together with good k) need either bundle goods or a second layer (§10).
- **Non-rival goods.** Information goods are not really used up. Treating them as rival imposes scarcity, which is useful as a model of limited attention, but artificial if supplies are set badly (§10).

---

## §1. The state: the Bazaar core

**The agent's internal state is an economy that clears ten times a second.**
- **Needs, learned dispositions, reflexes and an imitator** are buyers.
- **The agent's muscles, voice, conversational floor, perceptual attention, memories and Claude's drafts** are goods in limited supply.
- **What the agent does** is the allocation of its motor goods.
- **How it feels** is the trajectory of its prices, wealth and savings.
- **The partner** is modelled as a second economy with the agent's own demand system, read by inverse clearing.

### 1.1 The goods: M = 256 per tick (the forms are innate)

| Group | Count | Supply s_j | Use vector u_ij |
|---|---|---|---|
| **Motor: face** | 52 (ARKit-like controls) | innate: the per-tick range available, i.e. the rate limit Δc_max,j | tanh(w_jᵀh_i) · e_j: buyer i pushes control j up or down |
| **Motor: head and gaze** | 10 | innate rate limits | as above |
| **Motor: voice** | 10: Kokoro speed, pitch shift, energy, pause scale, F0 range, laugh, breath, "mm", "yeah", onset readiness | innate | as above |
| **Floor** | 2: the floor (speak now), the backchannel slot | 1 each; **cleared jointly with the partner economy** (§3.5) | the token itself |
| **Percept** | 48: his face in the agent's own control coordinates (24 regional tokens), his head and gaze (4), his voice prosody relative to his baseline (8), his recent words' e64 projections (4), VAP outputs (4), own bodily percepts (4) | learned, ≥ s_min. This is the price of attention; the scarce good is attention (Simon) | value-projected content |
| **Partner economy** | 6: summary tokens of his inferred prices and budgets | learned | content |
| **Memory listings** | 124, brokered each tick from a store of up to 10⁵ entries (§1.3) | learned per listing | the listed content (key 256 + value 256) |
| **Drafts** | ≤ 4: Claude drafts or snippets when present, as an e64 and a prosody plan | 1 | content |

### 1.2 The buyers: N = 64

| Buyers | Count | Budget b_i | Valuations |
|---|---|---|---|
| **Need buyers:** bond, safety, rest, novelty, 4 heads each | 16 | ω_ih · D_i(δ_i), with **D_i(δ) = δ²/2**: superlinear, D(0) = D′(0) = 0. ω_i· is a learned split over the heads | learned network with an innate seed term (§4.2) |
| **Reflex buyers:** orienting and startle; relief display | 2 | innate: the transient detector's output; the bond relief flow [−dD_b/dt]₊ | innate |
| **Mimic trader** (§3.5) | 1 | learned function of context and the relationship ledger | partner prices minus learned tariffs |
| **Forecasting traders** | 45 | their **wealth** w_k (§1.4) | learned |

**The inter-buyer rule.** Buyers interact **only through prices**. There is no attention or mixing between buyer tokens; each buyer's MLP reads only its own state and its own purchases. This one structural choice is what makes satiation exact (§4.3).

### 1.3 The state variables

| Part | Shape | Dynamics |
|---|---|---|
| **Buyer states** h_i | 64 × 256 = **16,384** | per buyer, a CfC-style convex update of its own [h_i; purchases y_i; savings r_i; budget b_i] |
| **Log prices** π (three markets per tick) | 3 × ≤ 256 | warm-started equilibria |
| **Need deficits** δ ∈ [0,1]⁴ | 4 | leak and credited intake (§4) |
| **Trader wealth** w | 45, Σw = W | settlement (§1.4) |
| **Partner economy:** ĥ^p (64 × 256), b̂^p (64), π̂^p | ~16.7 k | inverse clearing (§3) |
| **Memory store:** listings (key, value, wealth, age, snippet id) | ≤ 10⁵ × 516 | listing, revenue, rent, delisting (§5) |
| **Per-person:** his baseline T_j (median and MAD per feature), his budget baseline b̄^p_j (64), the relationship ledger (credited intake history, the mimic trader's openness state) | per person | nightly |

**The instantaneous state** is about 33 k continuous dimensions, plus the store. Its structure:
- a population of 64 recurrent agents;
- a 256-dimensional price field;
- a wealth distribution over the population;
- a mirrored economy for the partner.

### 1.4 One tick (100 ms)

**The tick runs in seven steps:**
1. **Perceive.**
   - His features are normalised by his own T_j.
   - His face is mapped into the agent's own control coordinates by the own-body inverse (§3.1).
   - His voice frames are **masked while the agent speaks and for 300 ms after**: their valuations are set to −∞.
   - Goods tokens are formed.
2. **Read him.** Inverse clearing updates (ĥ^p, b̂^p, π̂^p) (§3).
3. **Market 1, perception.**
   - Buyers buy percept and partner-economy goods with budgets b.
   - Each buyer updates h_i ← h_i + MLP_1([h_i; y_i; r_i]).
4. **Market 2, memory.**
   - A **broker** retrieves 124 listings by maximum inner product with the budget-weighted mean query Σ_i b_i q_i / Σ b. This is the only pooled read, and it is budget-weighted, so a zero-budget buyer does not steer it.
   - The market clears and the buyers update.
5. **Market 3, action.**
   - Buyers buy motor, floor and draft goods.
   - The floor good clears jointly with the partner economy's floor demand.
6. **Act.**
   - Face controls: c_t = Π_box(c_{t−1} + Σ_i Σ_{j∈motor} x_ij u_ij), then the innate second-order muscle filter runs at 30 Hz.
   - Voice targets are produced in the same way.
   - The onset, backchannel and laugh hazards are learned readouts of the floor and voice allocations and of π_floor.
7. **Settle.**
   - Traders' forecasts are scored. Wealth updates multiplicatively, with a fixed-share floor:
     w_k ← (1−α) w_k e^{−η L_k} / Σ_m w_m e^{−η L_m} · W + α W/45.
   - Here L_k is trader k's forecast loss on the **exogenous residual** of the next tick's features. That is the features minus what the forward self-effect model predicts from the agent's own acts: the "no insider trading" rule (§4.5).
   - The aggregate forecast f̄ = Σ_k (w_k/W) f_k is the market's prediction (prediction-market aggregation by Kelly bettors).
   - Deficits update (§4). The buyer recurrence closes: h_{i,t+1} = (1 − g_i) ∘ h_i + g_i ∘ tanh(W[h_i; Σ_markets y_i; r_i; b_i]), with g_i ∈ (0,1).
   - A new listing is written to the store every 2 s (§5).

Each trader forecasts from **what it bought**: f_k = F_k(h_k), with h_k built from its purchased percepts and memories. **Information is purchased under a budget**, so rich traders see more. The fixed-share floor and a wealth tax keep the rich-get-richer loop bounded (§5.3).

### 1.5 What is innate and what is learned

**Innate (forms, physical limits, reflexes):**
- the goods inventory and the motor goods' supplies (rate limits) and box limits (range);
- the muscle filter;
- the number of buyers and their roles: needs, reflexes, mimic, traders;
- the need dynamics (leak λ_i, intake gain κ_i, D = δ²/2);
- the reflex buyers' budgets and valuations;
- the seed terms of the need valuations;
- the echo mask and the presence gate;
- CLEARING's form.

**Learned on Seamless (§7):**
- all valuation, use and supply networks;
- the buyer cells and MLPs;
- the traders' forecast heads;
- the brokers;
- the readouts (hazards, voice);
- the amortised inverse-clearing encoder;
- the mimic trader's budget and tariffs;
- the own-body face inverse (§3.1, from avatar renders: the agent's own body, not Seamless).

**Learned by living (§5):**
- trader wealth;
- the memory store and its wealth;
- per-person baselines and ledgers;
- nightly updates of all slow weights.

---

## §2. Emotion as regions and trajectories of the market

**Nothing here is named.** The candidate quantities are **derived**. Each is a function of the market state; none is set.

| Derived quantity | Definition | Why it is affect-like |
|---|---|---|
| **Net income of the need sector** | ν_t = −Σ_i dD_i(δ_i)/dt | the rate of drive reduction (Keramati; Tschantz's −dF/dt). Positive when relief outpaces the leak |
| **Market tension** | A_t = ‖g(π_{t−1})‖, the excess demand at last tick's prices, before re-clearing; also ‖π_t − π_{t−1}‖ | how much the internal economy must reprice per tick: the rate of change |
| **Breadth** | H_t = entropy of the spending distribution e_ij / Σe | scarcity concentrates spending; abundance spreads it |
| **Who is in charge** | the shares of spending by need, reflex, mimic and trader sectors, and the wealth distribution w/W | the composition of the governing coalition |
| **Thrift** | Σ r_i / Σ b_i | the share of purchasing power withheld because nothing is worth it |

**A structural prediction, not a rule.** When the need sector is rich (deficits high) and contests a few goods, prices rise, breadth falls and the poorer traders are **crowded out** of perception and memory. Narrowed selection under pressure follows from the budget constraint. When credited intake outpaces the leak, budgets shrink, prices fall, and many traders can afford many percepts and memories, so breadth rises. That is a broaden-under-abundance effect, derived from the market and not written in. Both are testable on the state (§9).

**Regions.** Categories are **metastable market regimes**: regions of z_t = [π_t; w/W; sector shares; savings rates] in which the dynamics linger.

**How the regimes are found** (no labels):
- **(i) Slow points of the tick map.** With inputs frozen at typical values, solve for slow points: minimise ‖F(x) − x‖², as in Sussillo and Barak, and Smith–Linderman–Sussillo's JSLDS. Then linearise to read time constants.
- **(ii) A sticky HDP-HMM** on z_t over held-out Seamless runs. Report the number of regimes, their dwell times and the transition graph.
- **(iii) The latent-EBM categorisation metric** of Pang and Wu, used only as a homogeneity score in evaluation.

**How the regimes are shown to be affective** (evaluation only; no label ever trains anything):
- **(a)** On Seamless, regime occupancy predicts the person's own expression dynamics and the partner's next responses beyond a capacity-matched GRU. Seamless's per-frame arousal and valence (Meta's internal tool) are used **only as an outside probe**, against a shuffled-regime null.
- **(b)** Live, occupancy depends on the need deficits δ beyond a shuffled-bias null (the IS-9 criterion, kept).
- **(c)** Clamping a regime's prices, by planting excess supply or demand, moves face, voice and timing in the direction the regime predicts. This is a causal steering test.

**Valence and arousal are read out afterwards**, never set:
- valence ≈ ν_t;
- arousal ≈ A_t and price volatility.

Claude names regimes only indirectly, through the retrieved episodes it sees (§6.4).

---

## §3. Reading the partner through the agent's own body

There are **two own bodies**: the motor body (face, voice) and the motive body (the demand system). He is read through both.

### 3.1 The motor body: his expression in the agent's own control coordinates

**The face.**
- The agent's avatar Ren(c) is rendered and read by the same face reader R used on him, giving R(Ren(c)).
- An amortised inverse G⁻¹: R-features → c is trained **only on the agent's own renders**: random and Seamless-like control trajectories, millions of frames.
- His face enters as ĉ^p = G⁻¹(R(his frame)), in the agent's own controls.
- What the avatar cannot show, the inverse cannot see. That is the readable-range limit, carried from IS-9: today it is mostly a mouth-smile read.

**The voice.**
- Kokoro renders the agent's own prosody targets. A prosody reader reads them back, and an inverse is learned from the agent's own voice.
- His prosody, normalised by his T_j (F0 in semitones relative to his long-run median; energy relative to his median and MAD), maps into the agent's own voice-target coordinates.

**The per-person baseline.** Every partner feature is relative to **his** long-run baseline T_j: the population prior for his first 30 minutes, then his own median and MAD, consolidated nightly.

### 3.2 The motive body: inverse clearing

**He is modelled as a second Bazaar, E_p.** It uses **the same weights**: the same buyer cells, valuations and use maps. Only its states ĥ^p and budgets b̂^p are his. Each tick:
- **Forward.** Run E_p's three markets with (ĥ^p, b̂^p). The goods are his percepts, which are the agent's motor outputs as he would see them, plus his memory and his motor goods. This predicts his motor allocation, hence his expression ô^p = R_self(X̂^p_motor).
- **Invert.** Take 2–3 gradient steps on b̂^p and ĥ^p (§0.7) to reduce the error between ô^p and his observed (ĉ^p, prosody, VAD), with priors:
  - his budgets near his **own baseline** b̄^p_j;
  - his states near the amortised encoder's guess.

**The result is revealed preference through the agent's own demand system.**
- His face is read as **the budgets that would make my economy produce that face**.
- There is no classifier. The inferred quantities live in the agent's coordinates: budgets of **its** buyer slots, prices of **its** goods.

**The structure stays shared.** E_p's buyer slots are the agent's slots. So "his bond-sector budget" means **the budget his face reveals for what, in the agent, is the bond sector**. That is Kilner, Friston and Frith's "no separate inverse model", carried to the motive level.

### 3.3 Partner-dependent quality (Rychlowska)

**Inverse clearing attributes his expression to his buyers.**
- A smile from his relief-display reflex reads differently from the same mouth movement bought by his mimic trader (a returned smile) or by a forecasting-trader sector (social routine).
- Because the attribution runs through the agent's own body, **blocking the agent's own body**, by ablating E_p's motor path, should erase that distinction. That is a testable analogue of Rychlowska 2014's result.

### 3.4 Identifiability

**From his motor allocation alone:**
- budgets are identified up to buyers whose demand vectors over the observable goods are collinear;
- with the readable-range limit, the observable goods today are mostly the mouth, plus gaze, head, prosody and timing.

**Priors carry the rest:**
- the baseline b̄^p_j;
- temporal continuity of b̂^p through ĥ^p's dynamics.

**Claims are equivalence-class claims**, i.e. invariant up to:
- buyer permutations within a sector;
- joint money scaling. This one is **fixed by ρ**: the outside option anchors the unit of money, which is an advantage of quasi-linear markets.

### 3.5 Mirroring as arbitrage, and the dyadic floor

**The mimic trader** is one buyer in the agent's action market.
- **Its valuations** are his inferred prices minus a tariff: ℓ_mj = π̂^p_j − t_j(context).
- **Its use vectors** follow his inferred displacement on control j, times a learned gain g_j ∈ [−1, 1]. The gain is sign-flippable per channel, as Q18 asks.
- **Its budget** b_m = softplus(f(relationship ledger, context, h)) is learned.

**What it does.**
- When a channel is expensive in his economy (he is using it hard) and cheap in the agent's, the mimic buys it and the agent's face moves like his. **Mirroring is arbitrage**, so it emerges and is not a target.
- The **law of one price** says unrestricted trade equalises prices. Tariffs and the mimic's limited budget keep the economies partly apart, which gives moderate synchrony (Feldman 2020: about 30 % matching in healthy dyads, hypersynchrony a risk). Nothing bounds it on purpose; copying is not prevented.
- Tariffs and budget are learned on Seamless from the person's own next behaviour.

**The floor is a dyadic good.**
- It has supply 1 and is cleared **jointly** by the agent's buyers and E_p's buyers (with b̂^p). VAP's p_now and p_future enter E_p as percepts that shape his floor demand.
- **The floor price** π_floor is a shared variable of the dyad: high when both want to speak, low in comfortable silence.
- The agent's onset hazard reads its own floor allocation and π_floor. A **backchannel** is buying the cheap backchannel slot while he holds the floor.

---

## §4. Needs as structure, and satiation as a property of the market

### 4.1 What a need is here

A need is not a gauge. It is:
- **(i)** a deficit stock δ_i outside the market;
- **(ii)** a **purchasing power** flow b_i = D_i(δ_i) split over 4 heads;
- **(iii)** four buyer agents with recurrent states (4 × 256), learned valuation fields over the 256 goods and use maps, i.e. a **demand system**;
- **(iv)** its effect on everything else, which exists **only** through the prices it moves (§1.2).

The need's "shape" is that demand system. What the bond sector wants (attention to him, the floor yielded, warm-display motor goods, memories of episodes with credited intake, warmer drafts) is a learned field over goods. Its **strength** is money. Its **satiation** is the absence of money.

### 4.2 Deficit dynamics, and what pays the bond need

**The deficit** (per tick Δ):

δ_{i,t+1} = clip(δ_{i,t} + λ_i Δ − κ_i ι_{i,t} Δ, 0, 1).

**Bond intake ι_b, credited only on the ledger:**

ι_b,t = π^pres_t · [ w_rel · b̂^p_relief,t + w_seek · Σ_{i∈bond(p)} Σ_{j∈A_t} ê^p_ij,t ]₊.

- **A_t** is the set of goods in his economy that the agent supplies: the agent's face, voice, words and utterance as his percepts.
- **b̂^p_relief** is his inferred relief-display reflex budget. It is what the agent's own body does when its bond need is relieved, seen in him: the IS-9 definition, kept.
- **The second term** is his inferred **bond-sector spending on the agent**: his revealed willingness to pay for the agent, by the sector that, in the agent, is the bond sector. Hostile or vigilant attention is spent by his safety sector, so it does not count. That is quality, not count (Lee, Chen and Tye; Matthews and Tye).
- **π^pres** is the presence gate (carried from IS-9). A face is detected with landmark-motion variance above the noise floor in the last 2 s, or there is voice activity in the last 5 s. **Voice frames are masked during own speech + 300 ms.**
- **w_rel and w_seek are innate.**

**The other needs:**
- **Safety:** income from the transient detector and from forecast surprise on threat-relevant percepts; intake from calm, predictable periods.
- **Rest:** income from own speaking load; intake from listening and silence.
- **Novelty:** income from low aggregate learning progress; intake from **wealth turnover in settlement**, i.e. learning progress.

The forms are innate; the constants are innate or learned by living. They are not identifiable from Seamless.

**The seed valuations (innate).** The bond heads get a seed term in ℓ:
- positive on gaze-to-him, on yielding the floor when he wants it, and on the relief-display motor goods;
- positive on memory listings whose stored credited intake is high.

The learned part of the bond valuations (§5.1) is trained to predict **capped relief**: the target is min(κ_b ι_b Δ over the next 2 s, δ_b) per unit of good. That is valuation by expected drive reduction of a satiable need, as L25 narrowed permits, bounded by δ_b.

### 4.3 Satiation (the carried constraints, by argument)

**(iv) The pull fades to exactly zero.**
- At δ_b = 0, b_b = D(0) = 0 for all four bond heads.
- By D3 and the inter-buyer rule, the bond heads then contribute nothing to Φ in any of the three markets. So:
  - all prices and all other buyers' allocations are independent of the bond heads' states;
  - their outputs are 0;
  - the memory broker, being budget-weighted, ignores them.
- The bond sector's effect on every output (face, voice, timing, memory, drafts) is **exactly 0**.
- Near zero it is O(δ_b²), since D′(0) = 0.
- There is no push below the setpoint: δ is clipped at 0, and surplus intake is not credited (next item).
- **The bond sector's relief does affect behaviour**, through the relief-display **reflex** buyer (budget [−dD_b/dt]₊). That buyer is zero at the floor, because there D cannot fall.

**(ii) The rate identity: spending cannot exceed income.**
- Summing the deficit dynamics:
  δ_{b,T} − δ_{b,0} = λ_b T − κ_b Σ_t ι_b,t Δ + C⁻ − C⁺,
  where C⁻ ≥ 0 is the intake lost at the floor (uncredited surplus) and C⁺ ≥ 0 the leak lost at the ceiling.
- So the **credited** intake rate over any long window is ≤ λ_b/κ_b + δ_{b,0}/(κ_b T). That is a property of the agent's body (its leak), **not of how easily he smiles**. A very warm partner fills the deficit sooner, and then the money is gone.
- **In market terms:** the bond sector's lifetime purchasing power is ∫ D(δ_b) dt, which is bounded by the leak's supply of deficit. It cannot be borrowed against: there is no credit market for need buyers.

**(i) The value ceiling.**
- Per tick, the bond sector's total influence is its spending, ≤ b_b = D(δ_b).
- Its willingness to pay for any good is the learned capped-relief prediction, ≤ δ_b by construction of the target.
- So no valuation the bond sector holds can exceed its current deficit, and the discounted sum of its spending is ≤ Σ γ^t D(δ_t). That is Laurençon's corollary (value ≤ current drive) in budget form.
- **Nothing in the design is a value function over his expressions.** The market maximises each buyer's quasi-linear surplus **within its budget** (the Eisenberg–Gale form), which is bounded.

**(iii) The estimator is not gameable: what keeps the money honest.** This is the open hard part, as for every candidate. The defences are structural:
- **(a) Attribution through the shared economy.**
  - His returned smile is explained in E_p by **his mimic trader** (arbitrage on the agent's own display) or by reflexes. Those are not bond-sector spending, so they are not credited.
  - Because E_p uses the agent's own structure, including the agent's own mimicry, the agent's model of him already contains "he smiles back because I smiled". The economics name is **no seigniorage**: the agent cannot mint the money that pays its own need.
- **(b) Exogenous residual.** The forward self-effect model, which predicts his features from the agent's own acts over the last 1 s, is subtracted before inverse clearing for the intake computation.
- **(c) The per-person baseline.** The b̂^p prior is his own long-run mean.

**Stated residues:**
- genuine warmth within 1 s of an agent act is partly discounted;
- replays, video calls in view, third parties and photos (the motion term mostly closes photos) can feed the bond need. This is carried from IS-9, true of any design without a contingency test;
- whether the attribution separates mimicry from bond spending on real data is **open** (§10). An IS-9-style dither instrument can be added to calibrate (b).

### 4.4 Principle 6, checked

**No learned component has his expressions as target or sample weight:**
- the traders' targets are **forecasts** (scored on the exogenous residual);
- behaviour is trained on Seamless by the person's own next-behaviour likelihood;
- the bond valuations are trained on **capped relief**, which is a function of the agent's deficit and goes to 0 at satiation.

**Nothing is an unbounded function** of his predicted expressions or engagement.

### 4.5 Performative forecasting, and the no-insider-trading rule

**The risk.** Traders are paid for prediction, and wealth confers purchasing power over motor goods. A trader whose motor purchases make his next face predictable could get rich: selection for self-fulfilling acts, a dark-room or manipulation risk. It is not a maximisation of his expressions, but it is a pressure on them.

**The rule.** Settlement scores only the **exogenous residual** (§1.4 step 7). Outcomes caused by the agent's own acts are not paid out to anyone.

**Whether this closes the loop on real data is open.** The forward self-effect model must be good, and the instrument of §4.3 (b) helps.

---

## §5. Learning by living: built into the core

### 5.1 Online (in conversation, every tick)

1. **Prices** re-clear. This is state, not learning, but it gives the fast reorganisation.
2. **Trader wealth: multiplicative settlement with fixed share.**
   - This is Bayesian-mixture tracking: Kelly bettors in a prediction market converge to the Bayes mixture, and fixed share tracks switching experts.
   - Within minutes of a new partner, wealth flows to the traders that forecast **him**. So the governing coalition, which perceives, remembers and moves the face, changes **without a gradient step**.
   - The fixed-share regret bound, cited from memory: against the best sequence of experts with k switches, it is ≲ (k+1) ln N + T·H(k/T). It is the formal "tracks a changing partner" guarantee.
3. **The memory market:**
   - **Listing:** every 2 s, the current situation becomes a listing. Its key is from the budget-weighted query; its value is [buyer-state summary; percept summary; Δδ; credited intake; b̂^p summary; snippet id]. Its initial wealth is w₀ ∝ 1 + ‖Δδ‖ + |ν|: listings made at moments of drive change start richer.
   - **Revenue:** when bought, a listing earns its sale revenue.
   - **Rent:** listing wealth decays at an age-dependent rate, c/(1 + age/a₀). Seasoned listings pay less rent, which gives power-law survival (wealth ∝ age^{−c·a₀} for a listing never bought again).
   - **Delisting:** a listing below a floor is delisted, i.e. evicted.
   - **Capacity is managed by the economy:** memories that keep being used, or were made at strong moments, survive. Unused ones go bankrupt.
4. **Per-person, slowly within the session:**
   - his T_j (a running median and MAD with a long window);
   - b̄^p_j (an EMA of his inferred budgets);
   - the relationship ledger (credited intake rate, the mimic's openness inputs).
5. **Bond valuations, fast part.** A small delta-rule fast weight F_b (256 × 256 per bond head) is added to the bond heads' query. It is trained online on the **capped-relief** target only. Decay α < 1 and unit keys give a Frobenius contraction (Gated DeltaNet's bound).

### 5.2 Nightly (consolidation and replay, on the Mac, features only; Principle 7)

1. **Replay.**
   - The day's feature streams are replayed through the full model.
   - The slow weights train with the Seamless losses (§7) on a mixture: the day's data and r_n of stored Seamless features (a fixed 3–5 GB subset on disk), plus a reservoir of past days.
   - r_n follows Shin's mixing rule (1/n gives joint training on everything lived).
2. **Capital-weighted anchoring (EWC by wealth).**
   - Each trader's parameters are anchored to their previous night's values with strength ∝ its **long-run wealth** (an EMA over weeks).
   - Established "firms" that have predicted well for a long time change slowly. Poor or new traders are plastic.
   - The accumulated anchor decays (EWC with decay), so it does not freeze.
3. **Market entry and exit** (continual backprop by bankruptcy).
   - A trader whose wealth stayed at the fixed-share floor for more than D days is **re-founded**: re-initialised as a noisy copy of a rich trader, or from its Seamless-pretrained values.
   - Dead buyers (saving everything for more than D days) get their ρ reset.
   - This is Dohare's utility-based reinitialisation, with **wealth as the utility**.
4. **Mergers.**
   - Listings with near-duplicate keys merge: wealth is pooled, and values are averaged with weight ∝ wealth.
   - Rarely, cross-day abstraction listings are created from clusters (semantic memory as a holding company).
5. **Per-person consolidation:**
   - T_j and b̄^p_j;
   - the ledger;
   - a person code for the mimic's budget network.

### 5.3 Stability against forgetting over weeks to months (the argument)

- **Most fast adaptation is reallocation, not overwriting.** A new partner or a new mood shifts **wealth** among 45 traders and **revenue** among listings. Parameters of traders out of favour are untouched online, and protected nightly by low gradient share (they buy little, so their forecasts matter little in the loss). When an old situation returns, the fixed-share floor guarantees its traders regain wealth within about ln(45/α)/edge ticks. That is the formal sense in which they were not forgotten.
- **Slow weights** change only nightly. Replay of Seamless and past days, plus capital-weighted anchoring, protect them, and anchors decay so nothing freezes. Layer norm in all buyer MLPs and re-founding guard against loss of plasticity (Lyle; Dohare).
- **Memories** survive in proportion to use and to the drive change at encoding, with power-law tails from age-dependent rent. The store is bounded at 10⁵ listings by delisting.
- **The regime claimed** is the **stationary** regime (Benna–Fusi; Kaplanis): constant plasticity in wealth and memory, bounded state, power-law forgetting of the unrevisited. It is **not** point convergence. The closed-loop limit is at best a chain-transitive set (Borkar), because the partner responds to the agent.

### 5.4 Boundedness of the closed loop (short)

Every input to every buyer cell is bounded:
- allocations ≤ supplies;
- savings ≤ budgets ≤ max(D) or W;
- prices ≤ ε + B/s_min (D2);
- listings bounded by normalisation.

The cell is a convex combination with g ∈ (0, 1), so a box containing tanh's range is invariant (the CfC argument). Fast weights are contracted, wealth is conserved, and deficits are clipped. **Hence the whole state stays in a compact set for any input.**

---

## §6. Outputs

### 6.1 The face

- c_t = Π_box(c_{t−1} + Σ_i Σ_{j∈motor} x_ij u_ij). By construction, |Δc_j| ≤ s_j, the innate rate limit, and the box is the innate range.
- An innate second-order muscle filter interpolates to 30 Hz.
- **Physical limits are supplies.** The body's limits sit inside the operation, not after it.
- **Innate reflexes** (startle → orienting, relief → satiety display) are buyers with innate valuations. They compete in the same market, so a strong startle crowds out ongoing expression, as it should.

### 6.2 The voice (prosody targets for Kokoro)

**Per utterance chunk:**
- speed, pitch shift, energy, pause scale and F0 range are the time-averaged allocation-weighted uses of the voice goods over the planning window (the 500 ms before the chunk starts);
- **laugh, breath and backchannel tokens** come from learned hazards on their goods' allocations.

### 6.3 Timing

**The onset hazard:**

h_t = σ(β₀ + β₁ log(x_self,floor + ε) − β₂ π_floor + βᵀ pool(h)).

The β are learned by likelihood of the person's own onsets on Seamless, with VAP inputs as percepts. Backchannel and laugh hazards are analogous. The VAP-based turn model stays as a percept source, not as the policy.

### 6.4 Claude, with no numbers or words about the state

- **Drafts market.** When the agent takes the floor, Claude's K ≤ 4 drafts (or forks) enter as goods: their e64 embedding plus Kokoro's planned prosody. The draft with the highest clearing **revenue** is spoken. That is ≤ log K nats per choice.
  - The bond sector's money tilts this choice only while it has a deficit. At satiation the choice is made by the traders and the other needs.
- **Snippet market.** The top-revenue memory listings of the last market carry **snippet ids**: what was said in those episodes, from the transcript. The top 2 are inserted into Claude's context as plain quotations ("Earlier, he said: …"). There are no state words or numbers.
  - Need-keyed recall happens because needs have money, not because a retrieval rule mentions needs.
- **Timing of Claude.** The market's floor allocation decides when a draft is requested. Claude never drives frames, and the fast loop never waits for it.

---

## §7. Training specification

### 7.1 Data

**Seamless Interaction, all of it:** 4,065 h, 64,739 interactions, 4,284 people. Each participant is "self" once and "partner" once, so there are **about 293 M self-ticks per epoch** at 10 Hz.

**Per tick:**
- the face: the 137-d Imitator code plus 24-d FAU, bridged to the live reader's space (below);
- prosody features from 48 kHz audio (F0, energy, voicing, spectral tilt, per person-normalised);
- VAD;
- transcripts embedded to e64 per utterance;
- VAP outputs from the released MaAI model run offline;
- the role (speaking/listening).

**The bridge from Seamless's face codes to the live reader.**
- The live reader R (the engine's blendshape reader) cannot be run on Imitator codes.
- On a **600 h subset**, download the video, run R at 10 Hz (about 43 M frames, ~12 GPU-h), then fit a map from Imitator + FAU to R-features (a small MLP; held-out R² reported).
- Apply that map to the full corpus.
- **Open:** whether the bridge's fidelity is enough for the upper face.

**The own-body inverse G⁻¹.**
- Render 2–4 M avatar frames from random and Seamless-like control trajectories on the cloud GPU (Gaussian-splat rendering is fast), read them with R, and train G⁻¹.
- About 10 GPU-h.

### 7.2 Architecture and sizes

| Part | Parameters |
|---|---|
| Goods encoders (by type) and supply heads | 2 M |
| Buyer embeddings (64), buyer cell (shared, 256 → 256 gated) | 1 M |
| Buyer MLPs, 3 markets × (256 → 1024 → 256), shared plus a FiLM by buyer embedding | 2.4 M |
| CLEARING projections, 3 markets × (W_Q, W_K, use maps, budget and ρ heads) | 1.2 M |
| Trader forecast heads, 45 × (256 → 512 → 320) | 13 M |
| Brokers and listing encoders | 1 M |
| Readouts (hazards, voice), the mimic network, the seed-valuation slots | 1 M |
| Amortised inverse-clearing encoder (a 4-layer causal transformer over his features, 256-wide) | 4 M |
| Own-body inverse G⁻¹ (face) and voice inverse | 6 M |
| **Total** | **≈ 32 M** (E_p shares all weights) |

### 7.3 Losses (no labels; no target is his expressions to maximise)

1. **L_self: own next behaviour.**
   - The likelihood of the person's own next face controls, prosody and VAD (1, 5 and 20 ticks ahead) from the **action market's allocation** through the readouts.
   - Onset, backchannel and laugh hazards by point-process likelihood.
   - This teaches the motor demand system as human behaviour.
2. **L_world: the traders' forecasts.**
   - Each trader's log-score on both people's next features: the exogenous residual, with the self-effect model trained jointly.
   - SPR-style multi-step latent prediction, with a cosine loss to an EMA target on future buyer-state summaries.
   - Wealth evolves by settlement during training too, run on the sequence as it will run live. This trains traders to specialise.
3. **L_read: theory-of-mind consistency.** Both participants are simulated, so person B's own economy (run as "self" on B's full inputs) gives budgets b^B. A's partner economy infers b̂^p about B from what A observes. The loss pulls them together:
   ‖log b̂^p − sg(log b^B)‖² + ‖ĥ^p − sg(h^B)‖²_cos.
   The inferred mind is the same network's own mind for the other person. In addition, the reconstruction loss of inverse clearing (§0.7) trains the amortised encoder.
4. **L_floor:** VAP-style 256-state future cross-entropy for **both** speakers, from the jointly cleared floor market and the hazards.
5. **Regularisers:**
   - spending entropy;
   - a wealth tax (L2 on w/W − 1/45);
   - an anti-hoarding penalty on savings rates near 1;
   - τ annealing from 1 to 0.05.

**Need slots on Seamless.** Seamless has no needs. On Seamless, the 16 need-buyer slots get **latent budgets**, inferred per person per tick by the same inverse clearing, with the **innate seed valuations** active. The slots therefore learn whatever need-like latent drives best explain people's behaviour **consistent with the seeds**. Live, their budgets are replaced by D_i(δ_i). This tie is the least identifiable part of the design (§10).

### 7.4 Compute

**FLOPs per self-tick (forward):**
- own economy ≈ 160 M MAC;
- partner economy ≈ 160 M;
- encoder ≈ 20 M;
- so ≈ 0.68 GFLOP. With the backward pass, ≈ 2 GFLOP per self-tick.

**Per epoch:**
- 293 M × 2 GFLOP ≈ 5.9 × 10¹⁷ FLOP.
- The recurrence is nonlinear (the market at t depends on the buyer states at t−1), so training is sequential in time. It uses truncated BPTT chunks of 64 ticks (6.4 s) with a carried state, and batches of about 4,096 sequences.
- At about 15 % of A100 bf16 peak (47 TFLOPS effective), that is **≈ 3.5 A100-h per epoch**.

**The main run:**
- 5 epochs ≈ **18–25 A100-h**, about $32–45 at $1.79/h. On an 8×A100 node, that is about 3 h of wall clock.
- Add data preparation: download, prosody, e64, VAP offline, and the bridge, about 20–40 GPU-h plus CPU, **$40–80**.
- Add G⁻¹, about $18.
- Data movement (≈ 3 TB of audio and features, plus ≈ 4 TB of video for the bridge) is **the largest cost item**, as the cost note warns. Allow $50–150 depending on provider egress and storage.
- **Main run total: about $150–300.**

**A sweep** of 12 configurations (τ floor; N and M; tariffs on or off; the inter-buyer rule on or off as an ablation; trader count), each 1 epoch on 30 % of the data (≈ 1.1 A100-h), costs **≈ 13 A100-h ≈ $25**, plus a few full-length checks. **About $60–100 in all.**

**The risk to budget:**
- implicit differentiation through 3 nested equilibria per tick, inside a recurrence, may converge slowly;
- the fallback is unrolled tâtonnement (k = 3) in early training;
- allow 2× on the main run.

---

## §8. Inference specification (M1 Pro, 16 GB)

**Parameters:** ≈ 32 M, about 64 MB in fp16.

**State:**
- ≈ 33 k floats live;
- memory store ≤ 10⁵ × 516 fp16 ≈ 100 MB;
- per-person tables, small.

**Memory: < 0.5 GB in all**, well within the ~3 GB budget.

**Per tick (100 ms):**

| Step | GFLOP |
|---|---|
| Own economy, 3 markets | 0.32 |
| Partner forward | 0.32 |
| Inverse clearing, 2 refinement steps (forward and backward through E_p's motor path) | ≈ 1.8 |
| Broker MIPS over 10⁵ × 256 | 0.05 |
| Newton (Woodbury), 1–2 steps × 3 markets × 2 economies | < 0.02 |
| **Total** | **≈ 2.5** |

**Timing estimate:** ≈ 25 GFLOP/s at 10 Hz. On the M1 Pro's GPU under MLX with fused kernels, batch-1 efficiency is perhaps 5–10 % of about 4.5 TFLOPS fp16, so **≈ 6–12 ms per tick**. Kernel-launch overhead (about 300 small kernels per tick) may add 3–6 ms. **Estimate: 10–20 ms per tick**, leaving headroom at 10 Hz.

**Must be measured:**
- ms per tick, p50 and p95, on CPU and on MLX GPU;
- Newton iteration counts from a warm start under live input jumps (turn changes, startles);
- inverse-clearing convergence per tick (the error after 2 steps);
- memory-store growth over a week;
- whether the 30 Hz muscle filter stays smooth when allocations jump.

---

## §9. Evaluation (kept as information for after the operator's choice)

**Published protocols, used as published:**
- **Full-Duplex-Bench v1 and v1.5:**
  - pause handling (TOR ↓);
  - backchannel (TOR, Freq, JSD over 200 ms windows);
  - smooth turn-taking (TOR ↑, latency);
  - user interruption;
  - v1.5 overlap handling.
  The whole stack is run as published.
- **VAP evaluation:**
  - SHIFT/HOLD balanced accuracy;
  - SHIFT prediction;
  - backchannel prediction;
  - SHORT/LONG.
  Run on the published test sets and on Seamless test (splits_v3), against the released VAP. **Benchmarks are a floor only.**
- **Listener-response and backchannel protocols** from the backchannel note, as published (timing F1 within 500 ms; the backchannel-count metrics).
- **Continual learning:**
  - the GEM score matrix R_{i,j} with ACC, BWT and FWT (the frozen Seamless-pretrained model is the FWT baseline);
  - De Lange's continual evaluation (min-ACC, WC-ACC, WF, WP), to catch stability gaps at each new partner;
  - CLEAR's next-session score as the headline "lived" number.

**Long-horizon tests from Seamless sessions in sequence:**
- **The data.** Pairs that recur for up to 12 sessions, and people with 1–7.5 h, are played in several orders. Compressed time is used, with a consolidation night between days, and the reports say so.
- **Planted change probes:**
  - a partner whose baseline shifts;
  - a partner swapped mid-sequence and returned later, a test of the fixed-share recovery time;
  - a partner whose smiles are made contingent on the agent's smiles (a mirrored-smile plant), a test that credited intake does not rise.

**Market-specific tests** (each a prediction from the equations):
- **(a) Exact satiation.** With δ_b = 0, every output is bit-identical when the bond heads' states are randomised (D3).
- **(b) Crowding out.** Raising one need's budget lowers others' allocations of the contested goods and **raises allocation entropy elsewhere** when it falls.
- **(c) Breadth under abundance.** Allocation entropy rises with net income ν on Seamless and live.
- **(d) Revealed-preference reading.** On Seamless, b̂^p about B (from A's view) predicts B's next behaviour beyond A's raw features; ablating the agent's own motor path (G⁻¹ replaced by a direct regression) removes that gain.
- **(e) The mimic.** Synchrony fraction against Feldman's ranges; tariffs ablated (free trade) should give hypersynchrony.
- **(f) The key ablation: CLEARING → attention** (s → ∞: prices fixed at ε, no scarcity, budget-scaled softmax with a sink). Predictions:
  - loss of crowding out, abstention-frees-resources and the dyadic floor price;
  - worse onset likelihood in overlap;
  - no difference in quiet listening.
- **Principle 5 ablations,** each predicted from the equations:
  - remove settlement (fixed equal wealth): no fast adaptation to a new partner, and FWT unchanged but next-session score lower;
  - remove rent (no memory economy): store saturation and retrieval of stale listings;
  - remove E_p (read him by regression): loss of the quality distinction (§3.3).

**M6 harness.**
- n_t = [π_t (all goods, 3 markets, PCA to the slot width); w/W; sector spending shares; savings rate; ν_t; A_t], run causally on factual inputs, centred per person without leakage as M6 specifies.
- S2's need-conditioned selection maps onto the percept market directly: the query is formed from budgets.

---

## §10. What the design cannot express, and what is open

### Cannot express (as specified)

1. **Complementarity within a tick.** A buyer's utility is additive over goods within one CLEARING call. "Raise the cheeks **only with** the lip pull" (a Duchenne-like conjunction) cannot be a single buyer's preference in one market. It appears only through use vectors that move several controls at once, or across the three markets in sequence. Bundle goods or Leontief/CES utilities would fix this. They have convex programs (Eisenberg–Gale for homogeneous utilities), but they change the solver.
2. **Non-rival goods are forced to be rival.** Attention to his face is not really used up when one buyer looks. Learned supplies model limited attention well, but a state in which **everything** attends to one percept at once is priced out unless its supply is learned to be large.
3. **No planning beyond savings.** Traders carry savings across ticks. Need buyers cannot (their budget is a per-tick flow), so a need cannot "save up" to act later. There is no explicit multi-step value; foresight lives only in the traders' forecasts and in learned valuations.
4. **No credit, no debt, no contracts.** The bond sector cannot borrow against expected warmth. There is no representation of a promise or an obligation over time between the agent and him, beyond the relationship ledger's statistics. Commitment and repair as economic contracts are absent. A bargaining market (Nash bargaining over the floor) is a natural extension, not specified.
5. **Monetary unit only via ρ.** All buyers share one money, so incommensurable demands (a need that refuses to trade off against another) cannot be expressed except by extreme valuations.
6. **The readable range.** Through G⁻¹, his face is read only on what the avatar can show (mostly a mouth smile today). The motive-level read inherits that limit.
7. **Words below Claude** enter only as e64 percept goods and drafts. There is no appraisal of meaning inside the market beyond what e64 carries.
8. **Third parties and replays** can feed the bond need (carried limit).

### Open parts (said plainly; the design goes on regardless)

- **O1. Training dynamics.** Implicit differentiation through three equilibria per tick, inside a nonlinear recurrence, at the scale of all Seamless, is untried. The fallback is unrolled tâtonnement. Whether τ annealing and Woodbury solves stay stable at bf16 is unknown.
- **O2. Inverse-clearing identifiability on real faces,** given the readable range and the Imitator→R bridge. How much of b̂^p is prior is open.
- **O3. Attribution as the anti-gaming defence (C3 iii).** Whether E_p really assigns returned smiles to its mimic trader, rather than to its bond sector, on real data is open. The dither instrument is the backup.
- **O4. The need-slot bridge.** That latent budgets on Seamless, plus innate seeds, make the need slots mean "need" live is an assumption, and the least identifiable part.
- **O5. The no-insider-trading rule** depends on the forward self-effect model. Performative forecasting (§4.5) may leak through its errors.
- **O6. Wealth dynamics.** Whether 45 traders specialise (by partner, by role, by phase of the conversation) or collapse to a few is unknown. Fixed share and tax are the knobs.
- **O7. Regimes as affect.** Whether market regimes are affective is an empirical question, settled only by §2's tests.
- **O8. The live tracking error** of 1–2 Newton steps from a warm start under abrupt input changes. I have an argument (a strictly convex potential that moves smoothly), not a measurement.
- **O9. Supplies of learned goods** trade off against valuations (only s_j·p_j is pinned). An equivalence class to fix by a normalisation convention.
- **O10. Economics citations** are from memory (header) and must be read in the original before hand-off.
- **O11. Costs.** Data movement dominates. The M1 latency is an estimate (§8).
