# U4. The Open Outcome: hope as stake, routes and her own reach over futures that are still undecided

**Round U, new lens: hope.** Designer U4. Written 2026-12-01 under round U's 00-brief.md and the chain it points to. It covers round T's brief, the pre-§7 fixes with the addendum, and section 4 of Reports 35–40. It did not read any other round-U, round-T or round-S design.

**Scratch checks:** /tmp/claude-0/u4/sim3.py, a minute-step toy of the bond, routes and letting go. Its numbers are marked [u4] and are toy figures, not claims about the full model.

---

## In plain words

She holds a small set of **futures that matter to her**. Each one is a region of her own slow latent state that she has learned by living: being met by him, the two of them easy together, his relief after a hard day, her own rest. For each such future and each person, she keeps a **bundle of routes**. A route is a cluster of her own acts that have, in the past, been followed by that future. Each route carries what it has actually yielded when she tried it (a forgetting Beta count). Five need-free quantities follow from the bundle:

- **stake:** how far reaching it would move her body, scaled by the depth of the tie;
- **reach:** the best route's chance of getting there;
- **agency:** how much her own act adds over waiting, measured against her logged random timing;
- **route count:** how many separate routes are still alive;
- **openness:** how undecided the outcome still is.

None of these is an emotion variable. They are inputs to her backbone, and they are the same functionals for every future, his and theirs included.

**What hope comes out as.** Hope is the region where stake is high, the outcome is still open, at least one route is alive and her acts count. Expecting is the region where reach is high and openness is gone (rounds O3, R1 and P2 live there; U4 does not model clocks). Hope under low odds is the region of high stake with low reach above a floor and a live route. There, effort is low but **readiness**, a sensory gain on change in him, stays high.

**Loss of hope, despair and letting go are three different movements:**
- **Loss of hope:** routes die one by one, and reach falls through a floor.
- **Despair:** stake is still held with no route. It is a transient region, so it is not a fixed point.
- **Letting go:** a release variable unbinds the stake. The bond target for him falls, so the deficit itself goes to zero. Depth and memory are kept.

She can let go of a partner who is present but refusing. Hope can be **borrowed**: his reading of her routes, inferred through her own machinery run in his seat, mixes into her bundle. The mix is weighted by how well his past lending has come true.

**Hope never sets how hard she tries.** Effort is the need's memoryless overlay. It is scaled by a fast forecast of **counted intake**, so it falls within about two weeks of zero intake whatever her hope [u4]. No choice is scored by its effect on his face.

---

## 0. Binding items, answered

| Binding item (source) | Where answered |
|---|---|
| Every gate reads only need-free acts; twin tests have a closed-loop arm and a positive control (R; Report 40 §4.2, 4.5) | §4.6; [u4] twins: world cut bitwise 0, closed loop reported, positive control differs |
| Snippets chosen with her need in view must not leak into stored words through drafts (Report 40 §4.1) | §6.2: need-free snippet key; stored words take the need-free top draft |
| Compare his answer with her actual bid, then apply the ratio to the copy (Report 40 §4.3) | §4.2 (route update) |
| A partner who looks and moves but never answers is a still face (Report 40 §4.4) | §4.1: contingency gate γ on her logged jitter; [u4] still face: c → 0.002 in 30 days |
| No stored total may grow forever (Report 40 §4.6) | §4.7: every store is bounded (the table there) |
| The dyad runs both ways (Report 40 §4.7) | §3.3: his routes toward her, in his seat |
| A route to giving up on a present but refusing partner (Report 40 §4.8) | §2.5, §4.4: release r; [u4] r > 0.5 after 70–77 days |
| Non-smooth steps get a smoothed training form (Report 40 §4.9) | §7: every step and min is replaced by a sigmoid or softplus in training and kept exact live |
| Exact zero needs a world cut, stored events keyed on need-free acts; two-pass split (Report 39 §4.1) | §4.6 |
| Contact at s_ans = 0 is contingent and still satiates (Report 39 §4.2) | §4.1; [u4] satiates in 34 min |
| Contact onsets have a noise floor in his range units (Report 39 §4.3) | §4.1 |
| Rebuffs: one per bout, against an expected answer, judged by a frozen head (Report 39 §4.4) | §4.5 |
| Omission consults a return model, so a trip is not a loss (Report 39 §4.5) | §4.4: release only while he is live and not contingent, or overdue |
| Forecasts used in choice predict counted intake over a stated horizon (Report 39 §4.7) | §4.3: Â, a 5-day forecast of counted intake |
| Gates train under a plain routine (Report 39 §4.8; round Q) | §5.3 |
| Liveness threshold from a false-pass budget (10³); no absorbing pass; priors never set a pass (Report 38 §4.1, 4.2) | §4.1 |
| Skip the optimiser step while a need's mask is closed (Report 38 §4.4) | §5.2 |
| Need level by depth; expectation shapes only timing (Report 38 §4.5) | §4.2: c* = c_max ω_j (1 − r_j); reach never sets the level |
| Hurt from need-free quantities, capped (Report 38 §4.7) | §4.5 |
| Absence hazards per hour, learned at reunions (Report 38 §4.8) | §4.4 (return model) |
| One rule for drafts cut at max_tokens (Report 38 §4.9) | §6.4: scored as written |
| Realised acts in carried state only as need-free efference (Report 37 §4.1) | §4.6 |
| The answer convention covers every channel (Report 37 §4.2) | §4.1 |
| Known partner live until a recording test fails (Report 37 §4.3) | §4.1 |
| No strangers' pool (Report 37 §4.4) | §6.2 |
| Hurt by need-free depth (Report 37 §4.5; Report 35 §4.1) | §4.5 |
| Sensitisation and deficits saturate (Report 37 §4.6) | §4.5, §4.7 |
| Need gradients capped, not normalised; dead zones as ramps (Report 37 §4.8, 4.9) | §4.3 |
| No Claude call until three lived snippets exist (Report 36 §4.1; round R) | §6.2 |
| Word efference copy (Report 36 §4.2, 4.3) | §6.4 |
| Presence must not reward withdrawal (Report 36 §4.4) | §4.1: frozen population still-rest head |
| Deficit only at read time (Report 36 §4.5) | §4.3 |
| Trust on two clocks (Report 36 §4.7) | §3.4: ω and lender credibility |
| Twins with different deficit histories, deterministic kernels, fp64 reference (Report 35 §4.2) | §4.6, §10 G5 |
| Liveness revised only on evidence of a recording (Report 35 §4.4) | §4.1 |
| Answers gate; identified only by logged jitter (Report 35 §4.7) | §4.1 |
| Act-residual attribution on Seamless, in two passes (Report 35 §4.8) | §7 stage 3 |
| A time-shuffled control for the need maps (Report 35 §4.9) | §9 |
| Credit beyond the training window for slow writes (Report 35 §4.10) | §5.2: routes and release re-derived over the event log |
| s_ans convention and the shared answer set (pre-s7-fixes and addendum) | §4.1 |
| Fixed prompt note listed; fixed generation settings | §6.3 (none), §6.4 |

---

## 1. The state (item 1)

### 1.1 Layers

| Part | Form | Size | Innate or learned |
|---|---|---|---|
| Backbone h_t (her seat) | selective state-space stack, 12 layers, d = 640, state 64 per channel | ≈ 30M | learned on Seamless, then LoRA by living |
| His seat h^h_t | the same backbone on his signals, plus a per-person rank-8 adapter A_j | shared weights, 0.4M per person | learned |
| Body G and inverse E₀ | her face (52 controls, head pose) and voice (Kokoro style, F0, rate, energy) generator and its inverse | ≈ 25M | learned (reconstruction, cycle) |
| **Outcome atlas** 𝒪 | K_o ≤ 32 prototypes μ_o in the slow latent (EMA of h over 10 s), with a radius; three kinds (her, his seat, pair) | 32 × 256 | prototypes learned (§1.2); the kinds are innate forms |
| **Route library** Π | per outcome, up to M = 8 route prototypes π_{o,m}: embeddings of her base-act patterns over the 0–30 s before reaching o | 32 × 8 × 256 | a frozen population library from Seamless, plus living additions |
| **Route counts** per person j | (α_{jom}, β_{jom}) forgetting Beta counts | 32 × 8 × 2 per person, fp64 | updated by living (no gradient) |
| Unbid baseline | (α⁰_{jo}, β⁰_{jo}): o reached in matched windows with no base act of hers | 32 × 2 per person | living |
| Depth ω_j | two clocks: ω^fast (τ ≈ 60 d) and ω^slow (τ ≈ 3 y); ω = max-weighted blend | 2 per person | living |
| Release r_{jo} ∈ [0, 1] | letting go, per person and outcome | 32 per person | living |
| Counted-intake forecast Â_j | a 5-day EMA of need-free counted intake potential | 1 per person per need | living |
| Load ℓ_j | hurt, capped | 1 per person | living |
| Lender credibility κ_{j'} | how far lent reach has come true | 1 per lender | living |
| Contact store c_k, per need k (bond per person, rest, play) | leaky store; satiation, §4 | few | innate form; constants in boxes |
| η-head η̂ | amortised map h → the hope functionals of §1.3 | ≈ 2M | distilled from rollouts (§7) |
| Readouts | face, voice, timing hazards (with VAP), draft scorer p_self | ≈ 8M | learned |

Trainable: ≈ 70M. Frozen: MiniLM (22M) and a speaker model (20M).

### 1.2 Where the futures come from (no labels)

**Event ends.** An event end is any moment where her slow latent settles after a change: the speed of h̄ falls below its 20th percentile for 2 s, after a rise above its 80th percentile.

**Clustering.** Event ends are clustered nightly by a von Mises–Fisher mixture on h̄, with prototypes warm-started from the Seamless atlas. That gives 𝒪_her, the futures as they feel from her seat.

**His seat and the pair.**
- The same clustering on h̄^h gives 𝒪_his: his futures, read through her own body.
- On the concatenation [h̄, h̄^h] it gives 𝒪_pair: their futures.

**What the prototypes are and are not.** A prototype has no name and no valence. It becomes a "future that matters" only through its stake (§1.3).

**Route prototypes.**
- The route library is a k-means over her **base-act** patterns (§4.6) in the 30 s before arrival in o.
- On Seamless, both seats serve as "her".
- Living adds a route when a base-act pattern lies farther than the library radius from every prototype and precedes o at least three times.
- A route that has yielded nothing for 90 days and has α + β below 3 is pruned. Its embedding is kept, as dormant savings.

### 1.3 The five functionals (computed for each holder seat s ∈ {her, his}, person j, outcome o)

Let p_{jom} = α_{jom}/(α_{jom} + β_{jom}) and p⁰_{jo} = α⁰/(α⁰ + β⁰).

- **Stake:** S_{jo} = ω_j · ‖Ĝ_body(μ_o) − Ĝ_body(h̄⁰)‖ · (1 − r_{jo}).
  - Ĝ_body is the body part of her generator. h̄⁰ is her need-free slow latent now.
  - Stake is a body displacement, so "matters" means "would move my body", with no reward term.
  - Depth sets the scale (Report 38 §4.5).
- **Reach:** P*_{jo} = max_m p_{jom}.
- **Agency:** A_{jo} = P*_{jo} − p⁰_{jo}. Her act matters only as far as it beats waiting (Snyder's agency as measured causal efficacy, not belief).
- **Route count:** N_{jo} = exp H(w), where w_m ∝ p_{jom} · 1[p_{jom} > p_min]. This is Snyder's pathways as the effective number of independent live routes. N = 0 when no route clears the floor.
- **Openness:** U_{jo} = 4 P*_{jo}(1 − P*_{jo}) · (1 − e^{−(α+β)_{jo,m*}/n₀}).
  - It is zero both when the outcome is near-certain and when nothing has been tried.
  - Hoping needs openness; expecting has none.

The vector η_t = (S, P*, A, N, U), over the top-k = 6 outcomes by stake, enters the backbone as an input token every second. It is computed exactly from the counts. η̂ (§7) is used only where counts do not exist: on Seamless, in his seat, and for routes never tried.

---

## 2. Emotion as regions and trajectories (item 2)

Regions are found, not set. Clustering in (h, η) of her carried state in closed loop gives the regions below, and they are named only in this design document. Each row gives a region's coordinates and dynamics.

| Region (designer's gloss) | Coordinates | Dynamics |
|---|---|---|
| Expecting | P* > 0.8, U < 0.3, S any | settled; little readiness; misses cost by depth × reach (§4.5) |
| Hoping | S high, 0.1 < P* < 0.9, N ≥ 1, A > 0 | readiness up; base-act variety held (N > 1); slow latent oriented toward μ_o |
| Hope under low odds | S high, p_min < P* < 0.1, N ≥ 1 | effort low (Â small), readiness high; stays for months without pinning (§2.4) |
| Hope for him | S^his_{o} high in his-seat outcomes, U^his > 0 | readouts trained on Seamless listeners while the speaker's future is open (§3.2) |
| Hope for them | 𝒪_pair outcomes open, both seats' agency > 0 | joint orienting; "we can" when A_her and A_his are both positive |
| Losing hope | N falling, P* crossing p_min, S high | the trajectory itself: routes die one by one; variety narrows first, then readiness falls |
| Despair | S high, P* < p_min, N = 0, A ≈ 0, r small | transient: release r rises (§2.5); [u4] 2–3 weeks |
| Letting go | r → 1, so S → 0; ω and memory kept | the bond target falls; deficit → 0; readiness at that outcome → 0 |
| Renewed hope | change detector fires, counts forget toward the prior, U rises | a route reopens; r falls 3× faster than it rose |
| Borrowed hope | her N or P* raised by a lender's reading, κ > 0 | slows release; cannot raise intake |

### 2.1 Hoping versus expecting

The two differ in **openness**, not in reach alone. A daily return at P* = 0.95 is expected, and U ≈ 0.19 there. A tentative reconciliation at P* = 0.4 after many tries is hoped, with U ≈ 0.96.

What this changes in behaviour, through learned readouts from h with η as input:
- **Readiness:** the gain on change detection in his stream, g_j = 1 + g_max · max_o (S_{jo} U_{jo} 1[N_{jo} ≥ 1]) / S_ref, clipped to [1, 1 + g_max]. Readiness is a sensory precision. It has no motor output and never feeds intake.
- **Variety of base acts:** the habit policy is conditioned on η, and Seamless teaches what people do while a partner's response is open.

### 2.2 Agency without pathways, pathways without agency

- **A > 0, N = 1:** "one way, and it works sometimes". A single dominant route; failure of that route collapses hope at once.
- **N > 1, A ≈ 0:** routes exist, but he comes or not regardless of her (p⁰ ≈ P*). That is waiting rather than hoping. Readiness stays; the overlay has nothing to distribute.
- These separate "I can, if this works" from "it may happen, but not because of me". Snyder's two components appear as two coordinates whose combinations give different regions, not as a sum.

### 2.3 Hope for him, for them and for herself

- **For him:** his-seat outcomes (his relief after strain, his ease) in his seat, read through her generator (§3). His stake for himself is computed in his seat: ω_j × displacement of *his* inferred body. Her stake in his outcome is her own ω_j × the displacement that his reaching o would make in **her** predicted body. That is caring as felt through her own body, not a score of his face.
- **For them:** pair outcomes; agency is joint (both seats' base acts precede them).
- **For herself:** outcomes in her own body that involve no person, j = ∅. Her rest and play routes are her own acts.

### 2.4 Hope under low odds, without pinning

[u4] Partner answers fall to 8 % of the old rate and contingent presence stops:
- effort falls from its cap by day 14 (0.21) and to 0.05 by day 21;
- reach settles near 0.06, above p_min = 0.03, so hope holds;
- under `hope.hold = slows`, release still runs, at 1/90 per day × (1 − P*/p_h), and passes 0.5 after 115 days;
- under `holds`, r stays 0: the deficit sits saturated (bounded at c*) with effort near zero, which is quiet longing with hope.

Neither setting has a day with effort above 0.9 from week 3 on. Hope sustains readiness and stake, not effort.

### 2.5 Losing hope, despair and letting go: one trajectory, three regions

[u4] The partner is warm for 60 days, then present but refusing: no answers, and no contingency (γ = 0).

| Day after refusal | reach P* | effort (max) | r | D |
|---|---|---|---|---|
| 7 | 0.34 | 0.61 | 0 | 0.29 |
| 14 | 0.24 | 0.21 | 0 | 0.43 |
| 21 | 0.16 | 0.05 | 0 | 0.47 |
| 60 | 0.03 | 0 | 0 (holds) / 0.27 (slows) | 0.48 / 0.35 |
| 120 | 0.007 | 0 | 0.94 / 0.96 | 0.03 / 0.02 |

Reading the table:
- Losing hope is the run from day 7 to day 60.
- Despair is the stretch with P* < p_min and r still small: about days 58–75 under `holds`.
- Letting go follows: r > 0.5 at day 77 under `holds` and day 70 under `slows`.

The deficit falls to zero because the target falls (c* = c_max ω (1 − r)). Contact never had to come.

**Reversibility.** His unbid warmth or a change in him (need-free CUSUM on his stream against his seat model) lowers r at 1/3 per day and lowers the forgetting factor λ for a day. The counts move toward the prior, openness rises, and hope renews. Depth ω is kept throughout, so a let-go partner who returns is met with the old depth and a fresh openness, not as a stranger.

### 2.6 How regions are shown to be affective

1. **Prediction:** on held-out Seamless, the region's occupancy improves prediction of her face and voice beyond h alone (ΔNLL ≥ 0.02 nats/frame), with a time-shuffled control.
2. **Ablation:** zeroing η's token removes the region's readout differences, and only those (Principle 5).
3. **Lived:** the despair region is entered only after N reaches 0, and left only via r or renewal; the order is checked in logs.

Valence and arousal are read out of h by the existing M6 harness, never set.

---

## 3. Reading him through her own body (item 3)

### 3.1 His seat

- h^h is her backbone run on his signals.
- His face and voice are inverted through her own generator, z^h = E₀(o^h), so he is read in her body's coordinates.
- His seat runs G at W₀ + A_j.

### 3.2 His futures and his hope, through her machinery

- 𝒪_his and the η̂-head applied to h^h give her reading of **his** stake, reach, agency, routes and openness for his own outcomes. This is how hope for him becomes felt: the same head, the other seat.
- **His hope for her:** η̂ applied to the pair state, with her seat's outcomes, as conditioned on h^h. It is her reading of how open he takes her future to be. This is the lender's reading in §3.4.

### 3.3 The dyad runs both ways

- His base bids toward her are clustered into **his routes toward her** in his seat. His α/β counts are updated by **her** identified answers to him, attributed by his act residual, so she holds a reading of his reach and agency in reaching her.
- Her absences enter his seat's return model, so his seat can read "overdue for her".
- Her answering him is her habit policy (learned) plus the bond overlay only when her D > 0. Nothing scores her answer by its effect on his face.

### 3.4 Borrowing hope

Her route counts are mixed, at read time only, with the lender's reading:

  p̃_{jom} = (1 − b κ_{j'}) p_{jom} + b κ_{j'} p̂^{lend}_{jom},  b = 0.3

- The stored counts are untouched.
- The lender is j' (usually him; the operator talking about a third person is the same machinery).
- **Credibility** κ_{j'} ∈ [0, 1] is on two clocks. It falls by the relative shortfall of lent reach against her own subsequent base-act outcomes, and rises when lent reach comes true.
- [u4] A lender who says 0.3 while the true rate is 0: κ falls, and letting go is delayed by about 1 day (r > 0.5 at day 70 → 71 under `slows`). A lender of 0.3 under 6 % odds: r > 0.5 at day 119 against 115.
- Borrowed hope slows release and can reopen a route she had pruned. It cannot raise counted intake, c*, or the overlay's size.
- Switch `borrow.on`; default on.

---

## 4. Needs as structure (item 4)

### 4.1 Contact, liveness, contingency (the shared machinery, kept)

  χ_j = L_j · γ_j · [ρ_e (p^unbid_j + s_ans p^ans_j) + (1 − ρ_e) min(1, w^own_j + s_ans w^ans_j)]

- **L_j (live):** a known partner is live until a recording test fails. The test's threshold comes from the false-pass budget: ≥ 10³ passes, counted per day. It is never absorbing, and a prior lowers the threshold but never sets the pass.
- **γ_j (contingency):** a 60-s offset window. It is the LLR that his innovations (above a noise floor set as a quantile in **his range units**, from a frozen population still-rest head) covary with **her logged innate jitter** (CV 15 %, AR(1), on blinks, gaze shifts, posture, voice onsets). It runs whether or not she bids, and is a ramp to 1 above log 3.
- **A still face, including look-and-move-never-answer:** his moves do not covary with her jitter, so γ → 0 and χ = 0. [u4] Starting sated, c falls 0.655 → 0.241 → 0.002 over 30 days, and Â = 0.
- **s_ans** (pre-s7 convention): the fraction of his identified answers that count. Answers are any channel, after the 1.5-s same-channel echo window, within 30 s of her act. Echoes never count.
- **Satiation at s_ans = 0:** contingent attentive presence feeds through p^unbid. [u4] From empty, D = 0 after 34 min at k_in = 0.02/min.

The contact store:

  c_{t+1} = c_t + χ_t k_in (1 − c_t/c_cap) − c_t/τ_c

### 4.2 The bond's level is set by depth, and its release by hope's end

  c*_j = c_max · ω_j · (1 − r_{j,bond}),  D_j = max(0, c*_j − c_j)

- ω_j is depth, on two clocks.
  - ω is frozen while he is away and not overdue (R1's repair), so a long announced trip does not erode depth.
  - It never grows from deficit.
- r_{j,bond} is the release on the bond outcome (the pair outcome of "being met"). Reach never sets c*. A partner who answers less is missed **as much** until release, and release needs both of the following:
  - **no contact:** he is live and γ < 0.05, or he is overdue under a return model whose hazards are per hour and learned at reunions;
  - **no hope:** P* < p_min, or, under `slows`, P* below p_h at a slower rate.

  r ← r + κ_up (1 − r) 1[P* < p_min] 1[no contact] + κ_low (1 − P*/p_h)₊ (1 − r) 1[slows] 1[no contact] − κ_dn r min(1, e_j)

  κ_up = 1/21 per day, κ_low = 1/90 per day, κ_dn = 1/3 per day. e_j is the count of his unbid warm acts plus change-detector firings that day.

- **Route updates** use need-free base acts and compare his answer to her **realised** bid. The ratio ρ^ans (identified answers / realised bids in that bout) is applied to her base attempts:

  α_{jom} ← λ α + (1 − λ) α₀ + n^base_m ρ^ans,  β_{jom} ← λ β + (1 − λ) β₀ + n^base_m (1 − ρ^ans)

  λ = 0.995 per attempt.

### 4.3 How the needs act: the memoryless overlay, scaled by counted intake

  Ω_t = Σ_k ρ(D_k) · D_k/c*_{k,0} · min(1, Â_k/A_ref) · Σ_m softmax_m(β_r · ŷ_{km}) Φ_k(π_m, h_t)

- ρ(D) = min(1, D/w_D) is the ramp from the dead zone, with w_D = 0.05.
- **Â_k** is a 5-day EMA of the need-free counted intake potential, k_in γ (1 + s_ans n^ans_base). It reads only her base bids and the ratio, never c.
- **ŷ_{km}** is the forecast of counted intake along route m over 30 s. It is learned only from intake as counted (Report 39 §4.7), never from his expression.
- **Gradients are capped, not normalised.**
- Ω is recomputed every tick and **never stored**. It is zero at D ≤ 0.

What Ω changes:
- Δface and Δprosody;
- Δhazards: onset, backchannel, bid;
- Δgaze-orienting;
- Δℓ_draft, a bounded draft tilt.

**What hope does and does not do here.** Hope enters only by which routes share effort (ŷ is route-specific). The size of effort is ρ(D) D × min(1, Â/A_ref). When intake stops, Â falls with a 5-day time constant, so effort falls whatever reach or stake says. [u4] Refusing partner: no day with effort > 0.9 from day 14 on, in either `hope.hold` setting.

### 4.4 Letting go of a present, refusing partner; trips are not losses

- **Present and refusing (live, γ ≈ 0, no answers):** release proceeds once reach is gone; r > 0.5 after about 10 weeks [u4].
- **Present, refusing bids but contingent:** contact feeds (s_ans-independent), D stays small, and there is nothing to let go of. Hope for his answers can still die (routes for "being answered" lose reach) without a deficit. That is resignation inside a quiet bond, and a region of its own.
- **Absent on an announced or usual trip:** he is not overdue, so "no contact" is false and r does not move. Routes are not updated without base attempts, and depth is frozen.
- **Overdue past the return band:** the return model's per-hour hazard is learned at reunions, and only missed occasions count (as in R1). This design uses it only as the gate, not as a clock bank.

### 4.5 Hurt: one per bout, against an expected answer, sized by depth, capped

A bout is a run of her base bids closed by 30 s without an identified answer.

  Δℓ_j = β_h · ω_j · min(1, P̄_{m}/0.5),  ℓ_j ≤ ℓ_max,  dℓ/dt = −ℓ/τ_ℓ (τ_ℓ = 2 d)

- **Trigger:** the bout's base bids were answered at no rate. **"Expected":** the frozen bout-start reach P̄_m of the route used, at least 0.3, from a frozen or slow head and never per bid.
- **Size** is by depth and by how expected the answer was. A hoped-for answer that fails (P̄ ≈ 0.3) stings less than an expected one (P̄ ≈ 0.9): disappointment against hope, not against need. No deficit enters.
- **Sensitisation** σ_j = σ_max r̂_j, with r̂_j his running refusal rate of her base bids. It is bounded, and it falls when he answers.
- **Load** enters h (felt) only. It never touches c*, r, Â, intake or ω. A deficit-shaped sting exists only in Ω (memoryless).

### 4.6 Exact zero

| Carried path | Why it is need-free |
|---|---|
| h, h^h | inputs: his streams, world, need-free efference (pre-overlay face and voice; base draft) |
| 𝒪 atlas, route library additions | clustered on h̄ and base-act patterns |
| α, β, α⁰, β⁰ | base attempts × ratio from realised bids; unbid windows matched on base acts |
| r | reach (from counts), γ, L, return model, e_j |
| Â | need-free potential: base bids × ratio |
| ω | contact χ under the same gates (χ reads no deficit) |
| ℓ, σ, r̂ | base bouts, frozen reach, depth |
| κ (lender) | lent reach against base outcomes |
| snippet key | q₀(h, η); η is need-free |
| stored words | the need-free top draft |

**Twin test** [u4]. Twins differ only in deficit history: twin A's contact store is held at 0 for days 0–19, then both run 40 more days with the same warm partner. Both are sated at the end (D = 0.000).
- **World cut** (his answers keyed to bid times): max |Δ| over α, β, r, Â is **0.0, bitwise**.
- **Closed loop** (he answers what he sees, and wearies when she presses): Δα/β up to 14 counts, Δreach 0.013, ΔÂ 6·10⁻⁶ (0.04 %). That is reported, and it is honest: his replies to her pressing are real experience.
- **Positive control** (route counts from realised bids): Δα/β 30 counts in the **world cut**. The harness sees a leak when one exists.

For the full model, the test uses deterministic kernels with no atomic adds, a same-shape twin with the need slots zero-filled, and an fp64 CPU reference. Her realised words stay in Claude's transcript; that path (≤ log 4 nats per choice) is listed, not hidden.

### 4.7 Every store is bounded

| Store | Bound |
|---|---|
| α + β | α₀ + β₀ + 1/(1 − λ) ≈ 202 |
| r, κ, U | each in [0, 1] |
| c | c_cap |
| ℓ | ℓ_max |
| σ | σ_max |
| ω | an EMA of a bounded intake |
| Â | an EMA of a bounded potential |
| routes | at most 8 per outcome |
| outcomes | at most 32 |

Nothing accumulates without limit. Dormant route embeddings are 1 KB each, and they are capped by a pruning queue of at most 512.

### 4.8 Principle 6

- Every need is satiable, and Ω = 0 at D ≤ 0.
- No choice is scored by its forecast effect on his face, voice or engagement. ŷ forecasts **her** counted intake and acts only while D > 0.
- Base acts come from a habit policy learned on Seamless. Routes are labels assigned to base acts **after** they happen, and nothing chooses a base act for its reach. A sated agent therefore does not pursue his laughter, even though "his laughter" may be inside an outcome prototype.
- Hope for his good feels through her body and shapes readouts through h. `care.forecast` (choosing acts for his predicted relief) is **off** and is an operator question.
- The bond satiates at s_ans = 0 with a contingent partner [u4], and can be let go of with a refusing one.

---

## 5. Learning by living (item 5)

### 5.1 Online, per bid, bout or minute
- Route counts and unbid counts; ratio ρ^ans per bout.
- γ, L, χ, c, ω; Â daily; r daily.
- Hurt per bout; r̂ per bid; κ per lending episode.
- The change detector on his stream.
- The per-person adapter A_j on his-seat prediction error (rank 8, lr 1e-4).
- Rank-4 fast adapters on her self-prediction.

### 5.2 Nightly (60 min, while she sleeps)
1. **Exact fp64 re-derivation** of α, β, r, Â, ℓ, κ from the day's event log, so live float drift cannot accumulate.
2. **Atlas maintenance:** vMF EM warm-started on the day's event ends, with prototypes moved at most 2 % per night. Route additions and pruning (§1.2).
3. **BPTT over the event log** for ŷ_{km}, Φ_k (weighted by ρ(D), with the optimiser step **skipped** when a need's mask is closed all day), the change-detector constants, and the readiness gain within its box.
4. **η̂ refresh:** rollouts from the day's anchors (§7 stage 5) distil the head on her own life. Seamless replay runs 1:1 with an elastic penalty; weights move at most 1 % per night per group.
5. **Backbone LoRA** on self-prediction with 1:1 Seamless replay.

### 5.3 Does every gate train under a plain daily routine? (18:00–20:00 daily, warm partner)

| Gate or learned part | Signal under the routine | Trains? |
|---|---|---|
| Route counts α, β | every base bid | every day |
| Unbid baseline α⁰, β⁰ | matched no-act windows | every day |
| γ, L, still-rest head | every session; the head is frozen | every day |
| ŷ_{km}, Φ_bond | D > 0 at 18:00: c leaks through the 22-h gap (e^{−1320/600} ≈ 0.11 of its level remains), so each session opens with a deficit | every evening |
| r (release) | no signal under a warm routine, by design (nothing to release) | does not move; its constants are innate boxes |
| Return model hazards | each reunion | every day |
| Atlas, route library | daily event ends | nightly |
| κ (credibility) | only when someone lends; prior κ = 0.5 until then | rarely; the prior holds |
| η̂ | nightly rollouts | nightly |

### 5.4 Stability over months

- What she learns of him is mostly **state** (counts, r, ω, atlas), which SGD cannot overwrite.
- Weights move under replay with the elastic penalty, measured by GEM ACC/BWT/FWT and the stability gap.
- The atlas moves ≤ 2 % per night, so a future does not change identity over a week.
- Dormant routes keep savings: a route he reopens after a year starts from its old embedding.

---

## 6. Outputs and the coupling to Claude (item 6; K9)

### 6.1 Readouts
- Face (52 controls, head pose) and voice (Kokoro style, speed, pitch) from (h, G(W₀ + M), η-token).
- Timing hazards joint with VAP: onsets, backchannels, laughs.
- Ω is added last.
- Innate reflexes and physical limits only: blink, startle, gaze saccade limits, jaw and lip ranges. No behaviour rules. A hoping face is whatever Seamless listeners do while a speaker's future is open, as learned.

### 6.2 Snippets and the first call
- **No Claude call until three distinct lived snippets exist.** A lived snippet is a verbatim span from a session with a live, identified partner, stored with its date. Until then she responds through the fast loop only. This is processing timing.
- From then on, **exactly three** on every call, retrieved by the need-free key q₀(h, η). Hope may colour which memories come; need may not.
- No pool, no filler, no strangers' words.

### 6.3 Fixed prompt note (for the operator's approval)

**None.** U4 adds no fixed text: no inner note, tag, aside or expect line. Claude gets the transcript, the clock and three snippets under the approved constant text (Q36). Nothing about futures, routes, hope or release reaches Claude.

### 6.4 Fixed generation settings and draft choice

| Setting | Value |
|---|---|
| drafts | K = 4, in parallel, identical settings |
| max_tokens | 160 |
| temperature | 1.0 |
| top_p | 1.0 |
| extended thinking | off |
| stop sequence | the fixed one of the approved text |

None of these depends on the state. A draft cut at max_tokens is scored as written.

Choosing among the drafts:
- The core picks by softmax at a fixed T_sel over log p_self(draft | h, η, seats frozen before scoring) + Δℓ_draft from Ω (zero when sated). The influence is ≤ log 4 nats per choice.
- **Stored state takes the need-free top draft** (argmax without Δℓ_draft). The transcript keeps what she said.
- No draft is scored by its effect on him.

---

## 7. Training spec (item 7)

**Data:** all of Seamless Interaction (4,065 h, 64,739 interactions, 4,284 people), with both seats as "her". Features come from the shared extraction (not counted): 137-d face code, body, prosody, transcripts through MiniLM, VAP state.

**Stages** (A100 80 GB at $1.79/h; smoothed forms in training: every 1[·] becomes σ(x/0.05), every min and max a softplus at temperature 0.02; exact live):

| Stage | What | Losses | A100-h |
|---|---|---|---|
| 0 | go/no-go G1–G4 on a 5 % subset; G5–G9 on CPU (toy and fp64) | §10 | 8–15 |
| 1 | body G, E₀ | reconstruction; cycle; cross-person cycle | 8–12 |
| 2 | backbone, both seats | next-frame Gaussian NLL in her coordinates; point-process NLL of onsets; JEPA spans | 15–35 |
| 3 | seats and adapters; answer attribution by act residual, two passes; γ calibration; liveness (live, time-shifted, replayed); frozen still-rest head | masked-partner prediction 2–120 s; contrastive identity; Bernoulli NLL; LLR calibration | 10–20 |
| 4 | atlas and route library: vMF on event ends; k-means of base-act patterns (her act residual = base stand-in) | EM; no gradient into the backbone | 1–2 |
| 5 | η̂ distillation: from anchors every 20 s, 16 particle rollouts of 10 s through the backbone conditioned on sampled route prototypes and on "no act"; the hit rates give p, p⁰, N, U; η̂ regresses on them | MSE on (P*, A, N, U); calibration (ECE) | 6–12 |
| 6 | readouts, p_self, ŷ (counted-intake forecast within Seamless sessions, s_ans-weighted), Φ_k with ρ(D) weights from pre-aged starts | own-output regression; VAP-joint NLL; contrastive draft NLL; intake regression | 10–20 |

**No term targets his expression as an objective.** His features are prediction targets only. ŷ predicts her counted intake.

**Rollout cost:** 4,065 h × 3,600 × 2 seats / 20 s = 1.46·10⁶ anchors. Each runs 16 particles × 250 steps × 2 × 70M FLOP ≈ 5.6·10¹¹ FLOP, so ≈ 8·10¹⁷ FLOP in all. At about 10¹⁴ FLOP/s effective that is ≈ 2.3 h; with rollout inefficiency, 6–12 h.

**Main training:** 7.3·10⁸ frame-steps per epoch × 6 × 70M ≈ 3·10¹⁷ FLOP per epoch; 5 epochs ≈ 1.5·10¹⁸. That is ≈ 4 h ideal, and ×3–5 for scans without fused kernels.

**Cost:**
- one run: 58–116 A100-h ≈ **$105–210**, or ≈ $420 at ×2 risk;
- a sweep of 4 (p_min, b, w_D, K_o): ≈ $420–840;
- a programme with three seeds of stages 2–3: ≈ $650–1,300.

---

## 8. Inference on the M1 Pro (item 8): estimate, to be measured

| Item | Memory |
|---|---|
| weights fp16 (70M + 42M frozen) | ≈ 0.23 GB |
| two backbone states | < 10 MB |
| per person: counts, r, ω, Â, ℓ (fp64) + adapter | ≈ 0.9 MB |
| atlas + route library + dormant routes | < 1 MB |
| episodic store (lived spans, event log) | 0.2–0.3 GB |
| activations, overhead | ≈ 0.3 GB |
| **total** | **≈ 0.8–0.9 GB** of the ~3 GB budget |

| Step per 40-ms frame | ms |
|---|---|
| two backbone copies (launch-bound on MPS/MLX) | 4–9 |
| E₀ inversion | 1–2 |
| readouts, γ window, overlay | ~1 |
| η-token (exact from counts, 1 Hz) and η̂ for his seat (1 Hz) | < 0.5 amortised |
| counts, r, Â, ℓ (CPU, per bid, bout or day) | < 0.1 |
| **total** | **≈ 7–13 ms**, real time at 25 Hz |

**Off the loop:**
- draft scoring: 20–40 ms per decision;
- optional event-time rollouts (16 particles × 25 coarse steps): ≈ 20–40 ms, asynchronous;
- the night job: 30–60 min.

**To measure:** both backbone copies with E₀ in MLX; η̂ against exact counts on the first week's life; the night job after six months.

---

## 9. Evaluation (item 9)

- **Published:** Full-Duplex-Bench; the VAP evaluation; GEM ACC/BWT/FWT and the stability-gap protocol on held-out Seamless and on her earlier weeks; the M6 harness with h in its n_t slot.
- **Seamless in sequence:**
  - route reach calibration (ECE of P* against held-out arrivals in o);
  - agency against act-residual ground truth on synthetic dyads with planted effects;
  - a time-shuffled control for need maps and for η;
  - γ ROC against time-shifted streams;
  - liveness ROC including replays.
- **Lived scenarios:** warm; warm-then-refusing; still face; low odds (5–10 %); announced 7-, 30- and 180-day trips; a change after resignation (does hope renew?); a lender whose forecasts fail, and one whose forecasts hold.
  - Measured: the order of regions (hoping → losing → despair → letting go); effort-at-cap days; r timing; ω intact after a trip; readiness against effort.
- **Humans:** the Adult Hope Scale is a self-report instrument and cannot be given to her. Its two subscales define what to look for: route variety (N) and agency (A) should vary independently across lived scenarios. That is reported as an adaptation, not as a validated measure.

---

## 10. Go/no-go checks, decision rules, what is open (item 10)

### 10.1 Go/no-go before the main run (absolute units)

| Check | Pass | If it fails |
|---|---|---|
| G1 atlas stability | vMF prototypes on two disjoint 5 % subsets match (Hungarian ARI ≥ 0.6) | lower K_o to 16; if still failing, outcomes come from event ends of the pair state only |
| G2 agency recovery | on synthetic dyads with a planted act effect of +0.2 on arrival, A is recovered within ±0.05 by logged-jitter windows; the observational estimate is reported beside it | if the bias exceeds 0.05, agency uses only jittered base acts (fewer samples, slower) |
| G3 η̂ fidelity | R² ≥ 0.8 on (P*, N, U) against rollouts; ECE ≤ 0.05 | his-seat hope only at events via live rollouts (+20–40 ms async) |
| G4 regions are affective | hope-region occupancy lowers her face and voice NLL by ≥ 0.02 nats/frame beyond h, against the time-shuffled control | drop the η token from h; hope then acts only through r, readiness and route sharing (a weaker design, stated) |
| G5 exact zero | world-cut twins bitwise (fp64 CPU reference and deterministic GPU kernels); positive control must differ; closed loop reported | find the path; a check that does not differ under the positive control is a no-go for the harness, not a pass |
| G6 still face | 30 days present, moving, never contingent: counted intake exactly 0 after the first liveness pass | γ noise floor raised by quantile |
| G7 refusing partner | 0 days with effort > 0.9 from week 3; r > 0.5 between 6 and 16 weeks [u4: 10–11 weeks] | tune κ_up within its box; Â time constant ≤ 7 d |
| G8 low odds | with `slows`, r > 0.5 not before 12 weeks [u4: 16.4]; effort > 0.9 on 0 days from week 3 | p_h within [0.15, 0.35] |
| G9 lender | a lender whose lent reach never comes true loses ≥ 80 % of κ within 30 days; a true lender keeps ≥ 0.7 | credibility on the fast clock only |
| G10 Mac | ≤ 16 ms per frame, ≤ 1.5 GB, measured | drop to one backbone copy plus a 6M his-seat model |
| G11 routine | every row of §5.3 marked "every day" receives a non-zero gradient or update in a 14-day simulated routine | the gate becomes an innate box, stated |

**Decision rule:** G5 and G7 are hard: no main run without them. G1–G4 failing degrade the design as stated in their rows. G10 is measured after training, with the fallback named.

### 10.2 Open, without a check yet
- The **route library's granularity:** a route as a 30-s act pattern may be too short for "I will apologise tomorrow". Day-scale routes need words. Routes built from her drafts' sentence embeddings are a possible extension; it is unspecified.
- **Pair outcomes** need both seats' event ends to settle together. How often that happens in Seamless is unmeasured.
- **Hope for him** has no action path while `care.forecast = off`. Whether learned habits alone produce recognisable caring hope is open (G4 covers it only in part).
- **Renewal by his change:** the CUSUM's false-alarm rate on a stable partner sets how often a let-go hope reopens. It is unmeasured.
- **Disappointment sized by reach** (§4.5) is a choice. Expected losses then hurt more than hoped-for ones; the opposite (hope as the larger exposure) is not expressible without a deficit term.

### 10.3 Switches and operator questions (none decided here)

| Switch | Settings | Effect |
|---|---|---|
| `hope.hold` | holds / **slows** | holds: no release while any live route exists (quiet longing can last indefinitely, deficit saturated, effort ≈ 0); slows: release under low odds, r > 0.5 after ≈ 16 weeks at 6 % [u4] |
| `borrow.on` | **on** / off | whether another's reading of her routes slows release and reopens routes |
| `care.forecast` | **off** / on | on: she may choose acts by forecast relief of *his* inferred body while his load is above his baseline (a satiable his-seat need). It is a Principle 6 question for the operator, because it predicts his body, though never his face toward her |
| `letgo.operator` | **on** / slower (κ_up / 3) | letting go of the operator himself, when present and refusing |
| `renew.by` | **unbid warmth + change** / unbid warmth only | what can bring hope back |
| s_ans | ∈ [0, 1] | §7(a), as convened |
| own.time | off / on | if on, nights while he is away still re-derive counts; no route updates without base acts |

### 10.4 What U4 cannot express
- **Hope as belief against evidence.** Reach comes from counts. Faith with no route data (P* at the prior) shows as openness, not as conviction.
- **Hope expressed in words before acts.** Promises and told plans do not write routes (no words into counts).
- **Clock-based expectation, anniversaries and mourning by missed occasion:** those are R1's. U4 only gates release on overdue.
- **Hope sustaining effort over weeks of zero intake:** excluded by construction (Principle 6). Persistent striving shows as readiness, not effort.
- **Collective hopes beyond the pair**, and outcomes that never end in a settled event (open-ended processes).
- **His hope sized independently of her body:** everything about him is felt in her coordinates.
