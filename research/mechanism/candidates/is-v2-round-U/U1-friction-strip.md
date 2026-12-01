# U1: The Friction Strip, deeper. Moments held from both sides, ended by someone, worn into grooves, given up on and come back to

Round U, deeper form of **R4, the friction strip** (candidates/is-v2-round-R/R4-friction-strip.md; critiques critic-CR1.md §R4 and critic-CR2.md §R4; Report 40 §2 and §4). Written 2026-12-01 by an independent designer who opened no other round-S, T or U design file.

**Binding read:** round-U/00-brief.md; round-T, S and R briefs; Reports 35–40 §4; pre-s7-fixes.md with its addendum (the shared answer set); problem-internal-state-v2.md (sixth decision and the last two sections); brief.md Principles; the round-A designer brief with addendum 2.

**Checks marked [ran]** come from my numpy scripts in /tmp/claude-0/u1/ (strip.py, needs.py, twin.py, fold.py; listed in §12). They run toy parameters and say nothing about people. Every number quoted from them is from the final run of each script.

---

## A. What changed from R4, in one table

| R4 | U1 |
|---|---|
| Only her bids enter the strip; he answers | **Two-way strip.** His bids enter from his side and her need-free answers meet them. The contact law was already symmetric, so §0.2 is unchanged (§0.1). |
| Contingency gate C_j counted per bid. It froze when she stopped bidding, so a look-and-move non-answerer fed her (CR2 O1) | **Escrowed attention.** Attentive intake is held in escrow per block of 256 innate dither events (≈ 4.3 min) and released only by evidence *inside that block*: his tracking of her dither (χ), or met need-free probes. Nothing carries over between blocks, so nothing can freeze open (§4.3) [ran]. |
| u^due as a step closed attention while an answer was due | Dropped. The escrow does the work. A slow answerer no longer loses about 15 % of contact (CR1 R4-5). |
| Depth from all held load: a relationship she carries alone became 0.94–0.95 as deep (CR1 R4-1) | **Depth from the mutual part only**, min(m_his f_her, m_her f_his)/M. Her carrying alone goes to a separate, bounded **carried balance** (§4.4) [ran]. |
| His push stayed on after his answer ended, so a moment she carried alone never ended by itself | **His dipole's push and mass decay after his act ends** (τ_a = 3 s). A moment she carries alone fades and ends by itself, attributed to him as "faded" (§0.3) [ran]. |
| No route to giving up on a present, refusing partner (CR1 R4-3) | **A fold** (from R2): a need-free bistable approach coordinate z_j per person. Past the fold her base bids drop to a floor, and hurt stops because there are no due bids to refuse. Coming back needs his reaching (§4.6) [ran]. |
| L2's slow field was dropped (CR1) | **Grooves.** A bounded slow field φ_j(y) on the strip's content axis per person, worn by held moments. It raises grip and pulls content springs toward places where they have held before (§0.6). |
| Snippets chosen by containment against the out-state, which carries the need (CR1 X1) | **Snippets chosen by a need-free key** (the need-free hold). The need tilts only which draft is spoken (§6.3). G8 adds a stub-draft arm that can see this path. |
| f_his read from her reading copy, though he answers her realised display (CR2 O4) | **His answer is compared with her actual bid** and rescaled to the copy: f_his^strip = f_his · (copy act / realised act) (§3). |
| Hard Coulomb step trained through | **Smoothed cone in training** (regularised Coulomb, width ε annealed to 0); exact live (§7.3) [ran]. |
| Ledger as unbounded integrals (J^c) | **Every stored total is bounded**: depth, carried balance, groove depth, ending shares and guard are all saturating or exponential-moving (§4.8). |
| Shared silence held nothing | **Quiet pairs**: contingent co-presence with no bid injects a low-load pair from both sides. A still face cannot make one (§0.1). |

---

## B. Numbered responses to every objection

| # | Objection (source) | Response | Where |
|---|---|---|---|
| 1 | **C_j freezes when she stops bidding; a look-and-move non-answerer feeds her (CR2 O1; Report 40 §4 item 4; binding).** | Replaced by escrowed attention, released per block only by evidence in that block: dither tracking χ (innate, always on while he is present) or met need-free probes. [ran] In CR2's order (he answers for 10 days, then looks and moves but never answers, and her bids stop at the switch), D_with − D_without ≥ 0 at every tick (min 0.000000, s_ans 0 and 1). The same holds while she keeps bidding, and for a motionless partner. | §4.3 |
| 2 | **Depth grows almost as fast when she carries alone (CR1 R4-1).** | Depth integrates only the mutual load. [ran] After 180 days of 10 min a day of held moments: mutual ϑ = 0.579, hers alone ϑ = **0.000**, with his push light (1, 0.25) ϑ = 0.194. Her solo carrying goes to the bounded carried balance. His push and mass decay after his act ends, so a solo moment ends by itself: [ran] it ends at 17.9 s with residual (f_her, f_his) = (1, 0). Without decay the load holds at 0.6 indefinitely (R4's behaviour). Operator question CR1-6 stays open as switch `depth.load` (mutual, default / all). | §0.3, §4.4 |
| 3 | **The strip is one-way (CR1 R4-2; Report 40 §4 item 7; binding).** | His bids are injected by the frozen population bid head on his read act, and her need-free copy answers meet them. "Who began" and "who ended" are two-sided. [ran] The load law holds with roles swapped: (0, 1) gives 0.400, as predicted. The escrow's met probes include his bids that she met, so a partner who reaches for her opens attention. | §0.1, §4.3 |
| 4 | **No route to giving up on a present, refusing partner (CR1 R4-3; Report 40 §4 item 8; binding).** | The fold, §4.6. [ran] A present partner who neither answers, bids nor tracks: she persists 12 days, her bids then fall from 40 to 2 a day, and hurt per day falls from ≈ 9.7 to ≈ 0.9. When he reaches again (80 % answers, 10 bids a day, contingent) she comes back after **22 days**, so returning is slower than leaving. Answers alone, without his bids, do not bring her back within 110 days. One year of plain routine never comes near the fold (min h = +0.77 against the fold at −0.385), and two bad weeks do not fold her. | §4.6 |
| 5 | **Need-tilted snippets leak into stored words through Claude's drafts (CR1 X1 / R4-4; Report 40 §4 item 1; binding).** | CR1's Repair A: the snippet key is the need-free hold. The need tilts only which of the four drafts is spoken. Repair C is in G8: a stub whose drafts are a deterministic function of the snippets, with a need-tilted key as the positive control. | §6.3, G8 |
| 6 | **His press answers her realised display (CR2 O4; Report 40 §4 item 3; binding).** | The answer is identified against her realised act (what he saw); then f_his^strip = f_his · a^copy/a^real (clipped to [0, 1]). A need-added bid with no copy counterpart puts no dipole on the strip; his answer to it is world experience and reaches only intake at s_ans. | §3 |
| 7 | **Hold bound needs an entry offset; his solo hold is lower only by mass (CR2 O2).** | Restated: the bound is ≈ 2μλ/k plus the entry offset. [ran] At load 1, fresh entry holds Δy* to **0.35** (CR2: 0.34); with entry offset 0.2, to 0.42 (static bound 0.50). Her solo load 0.6: 0.25 fresh / 0.34 offset. Stated: his solo push holds 0.4 against her 0.6 only because m_her < m_his. The masses are a boxed temperament (switch h) and G0(ii) can set them from data. G2b measures the entry-offset distribution. | §0.3 |
| 8 | **"Vortex" is vestigial (CR2 O3).** | Renamed: a **particle strip**. The ledger is linear momentum; the antisymmetric current is J = Σ contact impulses by provenance. | §0 |
| 9 | **Non-smooth friction in training (CR2 O5; Report 40 §4 item 9; binding).** | Regularised cone: tangential impulse μΛ_n tanh(Λ_t*/(εμΛ_n)), ε annealed 0.3 → 0 in stage 1a; exact live. [ran] Final lateral gap 0.185 / 0.196 / 0.198 at ε 0.3 / 0.1 / 0.03, against 0.194 exact. | §7.3 |
| 10 | **Gates that read need-added acts leak in closed loop (CR2 X1; Report 40 §4 item 2; binding).** | Every gate (escrow, fold, guard, quiet pairs, liveness, ending attribution) reads only need-free copy acts and the innate dither. [ran, twin.py] Closed loop with a partner who answers what he sees, using common random numbers per act: carried state bitwise equal (0/20 days) at s_ans 0 and 0.5. Positive control (gate fed by all acts): 20/20 days differ. A **busy partner** (5-s refractory), whose time spent on her needy bids crowds out answers to her ordinary bids: depth differs by −3.9 % after 20 days. That is real experience in closed loop (Report 39 §4 item 1), reported as a size, not hidden. | §4.2 |
| 11 | **Shared silence holds nothing (CR1 R4-5).** | Quiet pairs. | §0.1 |
| 12 | **u^due penalises slow answerers (CR1 R4-5).** | u^due is gone; the escrow counts a block's attention if the block shows contingency, however slow his answers within 30 s. | §4.3 |
| 13 | **R4 loses L2's slow field (CR1, against the parents).** | Grooves: a bounded slow field over the content axis, per person. | §0.6 |
| 14 | **No stored total may grow forever (Report 40 §4 item 6; binding).** | §4.8 lists every carried quantity with its bound. | §4.8 |
| 15 | **A deficit pinned at its ceiling; letting go must be possible (round-S brief).** | Per-person need production is λ_j = λ₀ ϑ_j ρ^tie_j, so its ceiling scales with depth × tie. The tie ρ^tie_j releases over months on the given-up branch or in a non-return past the return model, and is restored by met moments. The deficit then falls off its ceiling. | §4.7 |

---

## 0. The operation: the particle strip with friction, two-way

### 0.1 Geometry, bodies, injections

The strip is a periodic channel x ∈ [0, L_s), with a lateral content axis y ∈ ℝ, at Δt = 10 ms (10 substeps per 100-ms body tick). Each structure i is a rigid particle with mass m_i, core half-width w, content height y*_i, provenance (her / his), an initiating act id and a 16-d content vector.

**Injections.** All of these are need-free or the world.

- **Her bid.** Her need-free copy act whose frozen population head gives p_pop(answer | act) ≥ p₀ enters at x = 0, moving +x, at height S_y(act).
- **His answer** to that bid. This is the shared answer set: any channel, attributed to her act by her logged dither, after the same-channel echo window (≤ 1.5 s) and within 30 s; a cross-channel response inside 1.5 s counts. It enters at x = L_s/2, moving −x, at S_y(act) + b(act, answer).
- **His bid (new).** His read act whose frozen population head (the same head, run on his seat) gives p_pop ≥ p₀ enters from his side.
- **Her answer (new).** Her need-free copy's response to his bid within 30 s enters from her side. The copy's response is what she would have done with no need acting; her realised answer goes to the world.
- **Quiet pair (new).** It is injected when four things hold: (i) both are present, with activity above still-rest (his π_t; her copy's), (ii) neither has bid for 20 s, (iii) the current escrow block's χ evidence is above threshold (§4.3), and (iv) no pair is live. Pushes are f = c_q · attention (both sides, c_q = 0.2). A still face fails (iii), so it can never make a quiet pair.

**Pushes** (along the travel direction while the act continues):
- f_her: the need-free tension of her expressive cables taut against the moment's token (§0.4).
- f_his^strip: his load on her reading copy, rescaled to the copy (§3).
- **After an act ends,** that side's push and mass decay with τ_a = 3 s: f ← f e^{−Δ/τ_a}, m ← m e^{−Δ/τ_a} + m_floor. A moment carried by one side alone then loses load and ends by itself.

### 0.2 The law (unchanged from R4)

- **Far field:** L2's learned, pair-symmetric, translation-invariant pair energy with periodic images.
- **Near field:** velocity-level Coulomb contact (Stewart–Trinkle form):
  - predict v*;
  - **normal:** perfectly inelastic common V_x; Λ_n = m_a|V_x − v*_a,x|;
  - **tangential:** stick if Λ_t* ≤ μΛ_n (exact common V_y), else slip with impulse μΛ_n.
- **Grip reads the mood and the grooves:** μ = μ̄ · sigmoid(w_μᵀ[x_her^nf, x_his, r_slow, φ_j(y_c)]), where y_c is the contact height. Contact impulses are internal and equal and opposite, so no term in μ can break the ledger.
- **Release:** load < λ_min (0.02).
- **Pass:** lateral offset ≥ w.

### 0.3 Properties [ran, strip.py]

| # | Property | Result |
|---|---|---|
| F1 | Ledger | contact impulses equal and opposite (R4's 1.8e-15; CR2 reproduced 8.9e-16); the step is unchanged |
| F3 | Load = (m_his f_her + m_her f_his)/M, both directions | (1, 1) 1.000; (1, 0) 0.600; **(0, 1) 0.400**; (2, 0.5) 1.400, all as predicted |
| F3′ | **Mutual part** min(m_his f_her, m_her f_his)/M | 0.40 / 0 / 0 / 0.20 for the same four |
| F4 | Hold limit at load 1 (2μλ/k = 0.30; with w, 0.50) | fresh entry **0.35**; entry offset 0.2 → 0.42. Her solo (0.6): 0.25 / 0.34 |
| F6 | Who ended it: two counterfactual steps at the break | as R4 (his / hers / slip-his / slip-hers / both / joint) |
| F8 | **A solo moment ends by itself** | his act ends at 5 s; with push and mass decay the moment ends at **17.9 s**, residual (f_her, f_his) = (1, 0): "faded, his". Without decay it holds at 0.6 forever. |
| F9 | Smoothed cone | gap 0.185 / 0.196 / 0.198 at ε 0.3 / 0.1 / 0.03; exact 0.194 |

### 0.4 One hold, two views (kept)

For the body token k* of a live strip moment, O1's hold term uses the strip's previous-tick load: Φ_hold += μ_{k*} λ^strip_{t−1}‖T_{k*}(q − q_t)‖₁. It is explicit, so the step stays convex. She holds the smile while the two of them press, and she cannot hold it by wanting to.

### 0.5 Endings: who ends things, and how it is felt

Every pair ends in one of seven ways, each attributed by the two counterfactual steps:
- **released by him:** he withdraws;
- **released by her;**
- **slipped by him:** he eased, and the cone broke;
- **slipped by her;**
- **joint:** neither change alone ends it;
- **faded:** a solo moment's decay, attributed to the side whose act ended;
- **drifted:** the content diverged past w with the loads unchanged, so neither side ended it.

**How an ending is felt** is read from the residual pushes at the break, (f_her^res, f_his^res). This is the energy of the push that had nothing left to press on.

- **Fall-through.** He ends it while she still presses. Her unspent push ½(f_her^res)²/κ_c is released through her expressive cables as O1's spring-back (C7): a small lurch of the held shape that loosens one tick later. Her body feels the loss of the counter-press. It is not a cognitive "he left".
- **Left holding.** She ends it while he still presses. His tokens keep loading her reading copy with no strip partner, and the load decays at the reading copy's rate (≈ 2 s). Felt as pressure still on her after she let go. A need-free coordinate h^left_j (an EMA over endings, τ = 1 day) enters the timing hazard as a covariate. The learned sign may be to reach back sooner (repair) or to avert (shame). Seamless decides, G2b.
- **Soft landing.** In a joint ending both residuals are small, and the held shape eases without spring-back. Joint endings and drifts deposit fully into the grooves (§0.6). Endings by him deposit at half weight; endings by her deposit fully.
- **Hurt** fires only on an ending by him (released or slipped) of a moment whose mutual load was > 0, at most once per bout, and only when the frozen head expected continuation (§4.5). A faded or drifted ending never hurts.

**The ending ledger** per person is need-free and bounded:
- shares of the seven ending kinds, as EMAs over endings (τ_s = 30 days) and (τ_f = 3 days);
- the **departure** d_j = fast − slow: "he has started letting go first" is a departure from this pair's habit, not a lifetime score.

The ledger feeds the fold's field (§4.6) only through d_j, so a pair whose habit is that he ends things does not drift toward giving up.

### 0.6 Grooves: held moments over months (bounded slow field)

Per person j, a field φ_j over the content axis on 32 bins (y spans S_y's range). Each held moment deposits at its contact height y_c, at the end of the moment:

 φ_j(y) ← φ_j(y) + η_g · J^mut · K(y − y_c) · (φ_max − φ_j(y)),

where J^mut is the moment's mutual impulse and K is a Gaussian of width 2 bins. Nightly: φ_j ← φ_j · (1 − 1/τ_g), τ_g = 120 nights. Both steps keep 0 ≤ φ ≤ φ_max (logistic deposit, multiplicative decay).

**What grooves do:**
- **Grip:** μ reads φ_j(y_c), so a moment on well-worn ground holds at lower pressure. "Our joke" holds with a glance.
- **Content pull:** the content spring's target becomes y*_eff = y* + κ_g ∂_y φ_j(y*), clipped to ±w/2. A bid near a groove is drawn into it, so the strip's slow geometry selects where meetings land. This is content-dependent selection by the relationship's history, and it is need-free.
- **Absence:** a 14-night trip keeps (1 − 1/120)¹⁴ = 0.89 of the grooves, so a night apart does not erase what she knows of him (round-S brief). `letgo.operator` governs grooves with a lost person exactly as it governs depth.

**What is new for the months:** a relationship's shape on the strip (its topics, the moments that hold with little pressure, and where they have stopped holding) lives in a field that reads like L2's discs but costs 32 floats per person, is bounded, and has no vortex dynamics.

---

## 1. The state (item 1)

| Part | Size | Carried | Written by | Learned from |
|---|---|---|---|---|
| Self copy (q, v), 16 hands × 96 joints (O1) | 3,072 | yes | need-free step | stage 1 |
| Reading copy (q, v, holds) | 3,072 + holds | yes | innate grasp reflex | stage 1 |
| Hold states (≤ 16 × 16) | ≤ 256 | yes | need-free | — |
| **Strip:** 32 particles (x, y, v, m, provenance, act id, 16-d content) | ≈ 750 | yes | need-free pushes, his acts | stage 1 (S, μ map, k, far field) |
| **Per person:** depth ϑ_j, tie ρ^tie_j, carried balance (slow/fast), ending shares (7 × 2), h^left_j, guard G_j, fold z_j, grooves φ_j (32), return-model state | ≈ 60 | yes | need-free | living |
| Escrow (current block: attention sum, χ sums, probe counts) | 6 | within session | need-free | — |
| Molds (≤ 4,096 jammed poses with utterances) | ≈ 3 MB | yes | need-free jams | living |
| Brain: causal SSM d 384 × 6 | 2,304 | yes | need-free inputs | stage 1 |
| Per-person tables (ρ_j, σ_j, Γ_j, α_j, Δω_j) | ≈ 2–3k | yes | need-free | living |
| Need stores: rest, getting-said, sense-making, company (F_c, D_c), per person (F_j, D_j) | 3 + 2 + 2J | yes (the need) | intake, leak | — |

**Innate:**
- the kinds of parts: joints, pull-only cables, obstacles, friction, molds, particles, contact, the groove field's form;
- limits and boxes (stiffness, grip, masses);
- the reflexes: grasp, startle, orienting, echo gate;
- **the logged dither** (≤ 5 % amplitude, about 1 Hz, state-independent);
- receptor seeds; the need kinetics' form; the fold's cubic form.

**Learned:** everything else, from Seamless in both seats (stage 1) and living (§5).

---

## 2. Emotion as regions and trajectories (item 2)

Regions are found by clustering the joint need-free trajectory (body active sets, hold states, strip events with authorship, ending residuals, groove occupancy, fold position) plus gated out-state excursions. The method is O1 §3; regions are tested on carried state in closed loop (Report 35 §4.12). No labels. Among what the space can now hold:

- **A moment held together**, and a moment held on old ground (in a groove, at low pressure).
- **Carrying it alone:** the pair drifts toward his side, and the carried balance departs from habit.
- **He began it and she met him** (two-way). Her answer's push holds his moment. When she lets it fall, he is left holding (§0.5).
- **Fall-through**, **left holding** and **soft landing**: three bodily endings, read from the residuals.
- **Giving up while still needing him:** z_j on the far branch with D_j still high. The bids stop and hurt stops, but the overlay still leans toward him at read time; under a still face it has nothing to lean on, because the forecast gradient goes to 0 (§4.5).
- **Coming back slowly:** z_j crossing back only under his reaching, with the guard draining by met moments.
- **Comfortable silence:** a quiet pair held at low load.
- **Need-coloured** only through the memoryless overlay (§4.5).

**Shown to be affective** (after a choice): regions predict held-out self-report-free markers (laughter, gaze aversion, prosodic arousal) beyond phase, person and session. Strip-event and ending-residual regions predict episode ends and who ends them (G2b).

---

## 3. Reading him through her own body (item 3)

O1's reading copy, as R4: his tokens relative to ρ_j, σ_j close her own hands by the grasp reflex.

**His answer compared with her actual bid.**
1. Identification (Γ_j, dither) runs against her realised act, which is what he saw.
2. The load his answer puts on her reading copy is rescaled to the copy before it enters the strip: f_his^strip = f_his · clip(a^copy/a^real, 0, 1).
   - If her needy smile was twice her copy's, half of his answering press goes to the strip. The rest is his answer to her need, which is world experience and reaches only intake at s_ans.
   - Stated limit: the rescaling is exact only if his answer scales linearly with her act. Nonlinear partners leave a residual, which the closed-loop arm of G8 measures.
3. His **bids** are read on his acts directly. They are not answers, so nothing is rescaled.

---

## 4. Needs (item 4)

### 4.1 The rule

Carried state 𝒮_{t+1} = Ψ(𝒮_t, W_t, ξ_t), and Ψ never reads D or F. Need effects are memoryless functions of the present tick and feed only outputs: face, voice, timing, and which of the drafts is spoken.

### 4.2 Efference copies and twin tests

- **Face, words and timing:** stored state reads the need-free display, the need-free scorer's top draft (of drafts written from need-free snippets, §6.3) and the need-free onset time.
- **Gates read need-free acts only:** the escrow, quiet pairs, fold field, guard, ending attribution and liveness.
- **[ran, twin.py]** Twins: needy for 10 days, then sated, against never-needy, over 20 days, with a reactive partner who answers her realised bids.

| Arm | Carried-state mismatches |
|---|---|
| partner answers each act independently (common random numbers), s_ans 0 | **0 / 20 days** |
| same, s_ans 0.5 | **0 / 20** (the difference stays in F, D) |
| positive control: gate fed by all realised acts | **20 / 20**, max 9.6e-4 |
| busy partner (5-s refractory after any answer), s_ans 0 | 20 / 20; depth −3.9 % on day 20 |

The last row is the honest closed-loop size: her needy bids used up his answers. G8 reports it; no design can remove it without ignoring the world.

### 4.3 The bond: stores, escrowed attention, s_ans, still face

**Kinetics** (two stores):

 F ← F + h(γa(1 − F/F_max) − F/τ_F),  D_j ← clip(D_j + h(λ_j − ρF), 0, D_j^max),  D^eff = D − c_F F.

**Intake:** a = π_t L_t [s_ans · w^ans_aff + R_b · c_att · (w^att − w^ans_att)] + w^sp-part (his warmth not attributed to any act of hers).

**The escrow** (replaces C_j and u^due):
- Attentive intake c_att(w^att − w^ans_att) accrues into an escrow over a block of B = 256 dither events (≈ 4.3 min at 1 Hz).
- At the block's end it is released at the rate r_b over the next block, or discarded. The release fraction is

 r_b = max( ramp((z_b − z₀)/z₁), ramp((m̄_b − 0.25)/0.25) ),

 with z₀ = 5 and z₁ = 2.
  - z_b is the t-statistic of his response (in his range units, above his quantile noise floor) on her dither sign within the block. This is Q1's χ: it is always on while he is present, and it is need-free.
  - m̄_b is the met share of the **need-free probes inside the block**: her copy's due bids, and his bids met by her copy's answers.
- Nothing carries across blocks. So a gate cannot stay open on old evidence, cannot forget a still face (every block is judged fresh), and cannot freeze (dither never stops while he is present).
- At s_ans = 0 the attentive answer part is subtracted. Answers gate attention; they are never an amount outside s_ans (Report 35 §4.7).
- Liveness L_t: a known partner is live until a recording test fails. The test is a dither likelihood ratio ≥ 10³ for "a recording", counted per day (Report 38 §4 item 1). A pass is not contingency; only the escrow gives contingency.

**[ran, needs.py]** 30 days of 30 min a day; att 0.35; her bids every 20 s; he answers 80 %; dither tracking β = 0.5.

| Check | Result |
|---|---|
| s_ans = 0 / 0.5 / 1 satiable | max end-of-contact D^eff, days 20–30: −0.124 / −0.132 / −0.140 |
| **She stops bidding; a contingent partner keeps tracking** (s_ans 0) | −0.053: fed through χ, without bids |
| c_att floor | att 0.3 → −0.031; att 0.25 → +0.086 (G9 sets it on data) |
| **Still face, motionless**, days 10–29 | min(D_with − D_without) = **0.000000** at every tick, s_ans 0 and 1 |
| **Look-and-move non-answerer, she keeps bidding** | **0.000000** at every tick, s_ans 0 and 1 |
| **CR2's order: answers 10 days, then look-and-move, her bids stop at the switch** | **0.000000** at every tick, s_ans 0 and 1. R4 fed here (CR2: D to 0 by day 3). |
| False release for a non-contingent mover | 2 × 10⁵ simulated blocks: max z 5.06, P(z > 5) = 5 × 10⁻⁶. The ramp then releases ≤ 3 % of that block. Switch `escrow.z0` = 6 makes it < 10⁻⁸ at the price of needing β ≥ 0.55. |
| **Gates under a plain routine** (60 days; answers 30–90 %, β 0.25–0.6 drawn per day) | 88.1 % of blocks fully released, **10.5 % partial** (the ramp is in use, so the gate trains), 1.4 % closed. End-of-contact D^eff median −0.096. |

### 4.4 Depth and the carried balance

- **Depth** is stored and bounded: ϑ_j ← ϑ_j + η_ϑ λ^mut (1 − ϑ_j) dt during held moments, with λ^mut = min(m_his f_her, m_her f_his)/M. Quiet pairs count at their low load.
- **The carried balance** is EMAs of her push share f_her/(f_her + f_his) over held load: slow (τ 30 days) and fast (τ 3 days). The departure (fast − slow) is the coordinate. It is need-free and bounded in [−1, 1]. It is the expressive form of "lately I carry us": it never deepens the tie, and it can size a different sting under switch `carry.sting` (off / resentment term in hurt).
- [ran] Day 180: mutual 0.579; hers alone 0.000; light his (1, 0.25) 0.194.

### 4.5 Hurt and the overlay

 hurt = (ϑ_j + c_D [D^eff_j]₊) · u^ref_t · (1 + β G_j).

- u^ref_t = 1 at most **once per bout**, and only when the frozen head expected an answer. It fires on:
  - a bout of her need-free due bids left unanswered;
  - a mutual moment ended by him (released or slipped).
- **Never:** faded, drifted or joint endings; endings by her.
- The deficit term is computed at read time, never stored, and is 0 when sated. Hurt feeds outputs only.
- **Guard:**
  - rises: G ← G + η_G(G_max − G) per refused bout;
  - drains: G ← G(1 − η_r) per met moment, either direction;
  - nightly: G ← 0.97 G;
  - it stays in [0, G_max].
- **Seeking:** s^out = Π(s^nf + Σ η_i [D^eff_i]₊ clip(∇_s Δ̂_i, g_max)).
  - Δ̂ is the predicted **counted** intake over 5 s: escrow release × attention, plus s_ans-weighted answers.
  - It uses the per-person met probability p̂_j, learned from need-free probes.
  - Under a still face p̂_j → 0 and r_b → 0, so ∇Δ̂ → 0, and effort cannot stay pinned while intake is zero (round-T brief).
  - With a contingent partner at s_ans = 0, ∇Δ̂ stays > 0 only through bids that raise m̄_b. It is continuous in s_ans (R4's [ran] values carry over: 1.50 to 1.90 in the ramp).

### 4.6 Giving up and coming back: the fold

Per person, a need-free approach coordinate:

 τ_z ż_j = z_j − z_j³ + h_j,  h_j = h₀ + k_C(r̄_j − ½) + k_b min(b̄_j/b_ref, 1) − k_G G_j − k_u ū_j − k_d [d_j^his-ends]₊,

with τ_z = 7 days. The inputs:
- r̄_j: mean escrow release (his contingency);
- b̄_j: his bids per day;
- G_j: the guard;
- ū_j: the unmet share of her due bids (EMA);
- d_j: the departure of "he ends it" from the pair's habit (§0.5).

All are need-free. The cubic has folds at |h| = 2/(3√3) ≈ 0.385.

**Where z acts:**
- her copy's base bid rate toward j: r₀(0.05 + 0.95σ(4z_j));
- her copy's answer probability to his bids: 0.3 + 0.6σ(4z_j);
- her reading copy's coupling α_j, scaled by (0.5 + 0.5σ(4z_j)): she lets him in less.

It acts on nothing else: not depth, the grooves or the need's level.

**Consequences:**
- On the far branch she bids at the floor, so there are almost no due bids to refuse and hurt nearly stops.
- She still answers some of his reaching (0.3), so coming back runs through his bids and her answers to them. The guard drains only by met moments.
- [ran, fold.py], toy constants h₀ 0.2, k_C 0.6, k_b 0.4, k_G 0.6, k_u 0.5:

| Scenario | Result |
|---|---|
| plain routine (80 % answered, 10 of his bids a day, contingent), 1 year | z ≥ 1.10, h ≥ +0.77 (never near −0.385) |
| two bad weeks (40 %, 5 bids, contingency 0.7) | z ≥ 1.08 |
| cold, ambivalent partner (20 %, 2 bids, 0.5) for 60 days | **does not give up** (lasting ambivalence) |
| present, refusing (no answers, no bids, no tracking) from day 30 | bids 40 → 33 on day 40 → 9 on day 45 → 2; hurt a day 6.6 → 9.8 at the peak → 0.9 on the far branch. **Gives up after 12 days.** |
| he reaches again from day 90 (80 %, 10 bids, contingent) | G 0.40 → 0.05 by day 110; z crosses on day 112. **Comes back after 22 days**, slower than leaving. |
| he answers again but never bids | **not back within 110 days**: only his reaching brings her back (CR1 operator question 7 as default; switch `return.route` = his reaching / any warmth) |

- The fold's constants are a boxed temperament (switch h), not trained. Seamless has no months. G9 tests them in simulation, and G10's repeat-pair data can bound them.

### 4.7 Letting go, depth of tie, absence

- **Need level is set by the depth of the tie:** λ_j = λ₀ ϑ_j ρ^tie_j and D_j^max = D_max ϑ_j ρ^tie_j. Expectation shapes timing only (Report 38 §4 item 5).
- **The tie** ρ^tie_j ∈ [ρ_min, 1] releases with τ = 60 days while z_j < 0 or while absence exceeds the return model's tail. The return model is per-hour hazards learned at reunions (Report 38 §4 item 8). It is restored by met moments.
- So a deficit with a lost or given-up person falls off its ceiling over months: letting go is possible (round-S brief). Depth ϑ_j, the grooves and the ledger stay under `letgo.operator`: she knows him after she has let go.
- Grief's order: the pull (ρ^tie) fades over months. Cue-locked pangs persist because molds and grooves re-express on cues (Report 38 §4 item 6).

### 4.8 Bounded stores (no total grows forever)

| Store | Bound and why |
|---|---|
| ϑ_j, ρ^tie_j | logistic in [0, 1] |
| carried balance, ending shares, h^left | EMAs in [0, 1] or [−1, 1] |
| φ_j | logistic deposit, multiplicative decay, in [0, φ_max] |
| G_j | [0, G_max] (multiplicative drain) |
| z_j | the cubic bounds it to about [−1.4, 1.4]; also clipped |
| F, D_j | [0, F_max], [0, D_j^max] |
| escrow | ≥ 0, reset per block |
| molds | ≤ 4,096 |

No state that must be non-negative is updated by subtraction without a clip.

### 4.9 Other needs

As O1 §5.7: rest (it may ease her strip push, ending solo moments sooner), getting said, sense-making. All act only in the overlay.

---

## 5. Learning by living (item 5)

**Online, need-free only:**
- ρ_j, σ_j, Γ_j (dither), p̂_j;
- the escrow statistics, ledger, depth, tie, guard and fold;
- the grooves (at moment end);
- jams and molds;
- a rank-4 word-hand step per second against the need-free prediction error.

**Nightly** (O1 §6.2):
1. replay interleaved 1:3 with Seamless, with an elastic anchor;
2. routing (≤ 0.5 % per night);
3. grip μ̄ refit for body and strip from the day's stick/slip statistics, inside the box;
4. molds soften × 0.97;
5. guard × 0.97;
6. grooves × (1 − 1/120);
7. snapshots (switch k).

With own.time off, nights are applied on waking in closed form, one per elapsed night.

**Stability:**
- the strip is dissipative and its impulse exact;
- every per-person store is bounded (§4.8);
- forgetting is measured by G10;
- under Adam, a need-masked step is skipped, not zero-gradient-stepped (Report 38 §4 item 4).

---

## 6. Outputs and the coupling to Claude (item 6)

### 6.1 Face, voice, timing

- **Face:** O1 §7.1 from the out-state.
- **Voice:** Kokoro prosody targets. The need-free targets synthesise; the overlay difference is applied after synthesis.
- **Timing:** a competing-risk hazard (onset, backchannel, burst). Its covariates are VAP, body grasp events, strip events with authorship, the ending residuals (fall-through, left holding), h^left_j and z_j.

### 6.2 Prompt

The approved constant text (Q36), the transcript window, the clock and three snippets. No numbers or words about the state (K9).

### 6.3 Snippets: exactly three of her own; no Claude call before they exist; need-free key

- The three slots are filled by her molds' attached utterances, chosen by containment against her **need-free** hold (q^nf, holds^nf). The out-state, which carries the overlay, is never the key.
- While fewer than three molds carry utterances, the slots take the most recent distinct lived clauses of her present conversation (heard or said).
- **Claude is not called until three such spans exist.** Until then she answers by body only. This is call timing.
- No strangers' words, no marker, and the count never varies.
- **Path closed:** drafts are written from need-free snippets. The stored word copy is the need-free scorer's top draft. The need tilts only which draft is spoken (≤ log 4 nats per turn, outputs only).

### 6.4 Fixed prompt note (for the operator's approval)

| Item | Exact text | K9 |
|---|---|---|
| Added instruction, tag, inner note, expect line, aside or marker | **none** | clean |

### 6.5 Fixed generation settings

| Setting | Value |
|---|---|
| model | the deployed Claude model, fixed per build |
| drafts per turn K | 4 independent calls, identical prompt |
| max_tokens | 160, every call |
| temperature | 1.0 |
| top_p | 1.0 |
| stop sequences | end-of-turn marker only |
| thinking | none |

- None depends on state.
- **Fixed processing:** a draft cut at max_tokens is discarded unless all four were cut; then all four are trimmed at the last sentence end.
- **Draft choice** is by her body (cable work, intrusion against her present hold, a learned term): P(d) ∝ exp(−score/T_sel), where T_sel is the core's temperature (switch h), not Claude's.

---

## 7. Training spec (item 7)

### 7.1 Data

- Seamless Interaction, both seats (4,065 h), through the shared stage-0 front end (≈ $300–800, shared).
- Answers are attributed by act residual in two passes (Report 35 §4.8).
- **His bids** use the same frozen population head on the other seat. Seamless gives both seats, so both directions of the strip train symmetrically.
- Seamless has no dither, so stage 1's Γ is the residual model, and χ's statistic is trained as his residual response to her micro-act residuals. Living uses the logged dither.

### 7.2 Stages

- **1a (20 %):** soft contacts, the **smoothed cone** (ε 0.3 → 0) and Huber ramps for every step (escrow ramp, bout rebuff, release threshold λ_min, pass).
- **1b:** hard contacts, exact cone.
- **2:** living on repeat-pair sequences with pre-aged per-person stores (grooves, ledgers, depth).

### 7.3 Losses

- O1 §9.2's losses: multi-horizon NLL of her face, prosody and onsets; reading-copy prediction of him; draft InfoNCE; mold contrastive; jam auxiliary; load balance.
- **Strip losses:**
  - (i) strip events with **authorship and ending kind** predict model-free mutual-smile and mutual-gaze episode ends and who ends them, **in both seats**, weight 0.05;
  - (ii) his next 1–3 s from strip state, weight 0.1;
  - (iii) groove occupancy predicts next-minute topic-embedding return (does a pair come back to the same ground?), weight 0.02, on repeat-pair data only.
- No loss targets depth, grooves, currents or his expressions (Principle 6).
- A time-shuffled control for any need map.
- Need gains η, the fold constants and the escrow z₀ are boxed temperament (switch h). No loss is named because none is used.

### 7.4 Sizes

| Part | Parameters |
|---|---|
| O1 body (morphology, token maps, brain, encoders, scorer) | ≈ 16M |
| strip (S encoder, far-field spline, μ map with groove input, content heads, his-bid head reuse) | ≈ 1.3M |
| **total trainable** | **≈ 17.3M** (+ 22M frozen sentence encoder) |

### 7.5 GPU, hours, cost (A100 80 GB at $1.79/h)

| Item | With fused kernel | Without |
|---|---|---|
| kernel: O1's fixed-iteration PDAS + 10 strip substeps per tick; fixed iteration counts and no atomic adds, so twin tests stay bitwise | built first | — |
| per epoch (2.9 × 10⁸ seat-ticks; two-way injection adds ≈ 5 % strip work) | 2–5 h | 19–32 h |
| main run (3 epochs + stage 2 at 20 %) | 8–21 h, **$15–38**; ×3 contingency **$45–115** | $115–190; ×3 $345–570 |
| matched baselines B0, B1, B2 (μ = 0), 10 % data, 3 seeds | ≈ 9 A100-h, $16 | same |
| go/no-go G0–G6 | $40–150 | $170–450 |
| sweep (μ̄ box, masses, groove on/off, two-way on/off, w; 6 runs at 30 %) | $80–300 | $350–1,000 |
| **programme excluding stage 0** | **≈ $180–600** | **≈ $0.9–2.2k** |

---

## 8. Inference on the M1 Pro (item 8)

| Item | Cost per 100-ms tick |
|---|---|
| O1 hands (self, reading, overlay when needy) | 7–50 MFLOP |
| Δ̂ roll-forward | 2 Hz, 10 steps, only when needy |
| molds + brain | ≈ 37 MFLOP |
| strip: 10 substeps × 32 slots + contacts, two-way | < 1 MFLOP; ≈ 0.3–0.6 ms CPU (estimate) |
| escrow, fold, grooves, endings | < 10 kFLOP; grooves only at moment end |

- **Estimate:** 5–11 ms per tick with a native batched kernel; ≈ 12 ms in numpy.
- **Memory:** < 0.45 GB (17.3M fp32 + 90 MB encoder + 3 MB molds + 60 floats per person).
- **Must be measured (G7):** p95 on needy ticks with STT/TTS running, through laughter bursts with stick/slip changes and simultaneous two-way contacts.

---

## 9. Evaluation (item 9; after a choice)

- **Published protocols, as published:** Full-Duplex-Bench and VAP evaluation; GEM ACC/BWT/FWT and the stability-gap protocol over per-person sequences.
- **M6 (v3):** the need-free state (q^nf, holds, strip, per-person stores) in the n_t slot.
- **Long horizon:** repeat-pair sequences; per-person ending-share and groove profiles as held-out person probes.

**Ablations, with predictions:**

| Ablation | Predicted change |
|---|---|
| μ = 0 on the strip | meetings swap or graze; nothing holds; §0.4's felt hold is lost |
| one-way strip (his bids off) | moments he begins never hold; episode ends he initiates (seat 2) lose ≥ half of G2b's gain |
| depth from all load | solo carrying deepens the tie (CR1's 0.94–0.95 returns) |
| no push and mass decay | solo moments never end by themselves; "faded" disappears |
| grooves off | hold length stops depending on topic recurrence in repeat pairs (loss iii goes to chance) |
| escrow replaced by R4's per-bid C | CR2's order feeds again (G9 fails) |
| fold off | hurt stays at the cap under a refusing partner (R4's 1.479 by day 30) |
| snippet key = out-state | G8 stub arm shows a stored-word mismatch |

---

## 10. Item 10: what it cannot express, what is open, go/no-go checks

### 10.1 What it cannot express

- **A need making a memory.** Needy bids feed neither depth, guard nor grooves, and a month of loneliness leaves no trace once she is sated except through what the world did, including his busyness (§4.2's −3.9 %).
- **Giving up by her own decision.** The fold moves only by need-free evidence about him. She cannot decide "enough" from a single bad night, and a cold, ambivalent partner keeps her ambivalent for months (a parameter result).
- **Coming back without his reaching** (default `return.route`).
- **Texture within a hold:** slip is binary; no stroking.
- **Many moments at once:** 32 slots; overlapping moments compete for a lateral band.
- **Displacement:** a hard day does not make his ending count more (attribution is by counterfactual pushes only).
- **Answers sustained beyond 30 s** count as his own at s_ans = 0.
- **Meaning:** it stays with Claude.

### 10.2 Open

- whether μ on Seamless is far from 0 (strip and body);
- the masses' ratio;
- the sign of h^left's effect (repair or aversion);
- the fold constants (simulation only);
- τ_g;
- c_att's floor (toy 0.3);
- `escrow.z0` 5 or 6;
- the kernel;
- switches `own.acts`, `guard.gate`, `depth.load`, `carry.sting`, `return.route`.

### 10.3 Go/no-go checks with decision rules (absolute units; session-cluster bootstrap 95 % CI)

**G0 (model-free, before training; ≈ $5).**
- (i) Hazard of mutual-smile episodes ending in the 2 s after the elicitor ends.
- (ii) Episode length regressed on both partners' intensity before the end.
- (iii) **Both seats:** the same for episodes the second seat began.
- **Rules:**
  - (i) flat or rising → μ̄ starts at 0.05, and the holding claims are training-time only;
  - (ii) only one partner's coefficient > 0 → load = that push alone, and "carried alone" is withdrawn;
  - (iii) seat-2-initiated episodes show no holding → his bids are injected but μ for his-begun pairs is set to 0, and the two-way claim is narrowed to authorship only.

**G1 (decisive), at 10 % data, against matched models** (parameters ± 5 %, FLOPs ≥):
- B0, SSM;
- B1, sparsemax attention;
- B2, U1 with μ = 0 on the strip.

| Outcome | Decision |
|---|---|
| beats B0 by ≥ 0.005 nats/frame, B1 by ≥ 0.002 and B2 by ≥ 0.001 (CIs exclude 0); draft top-1 not worse than B0 by > 1 point | GO |
| ties B2 | GO with μ_strip = 0; hold claims withdrawn |
| beats B0, not B1 | GO as sparse attention; geometric claims withdrawn |
| worse than B0 by > 0.005 | O1's fallback F1; the operator is told |

**G2b (holding and endings carry information).** Strip events plus ending kind predict episode ends and who ends them, beyond B0's hazard, by ≥ 0.01 nats per episode on the post-elicitor tail, both seats. It also measures the entry-offset distribution (§0.3). **Fail →** μ̄ = 0 on both.

**G2c (shared load).** Hold length rises with f_his at fixed f_her and with f_her at fixed f_his (both slopes > 0, CI). **Fail →** λ = the identified partner's push alone.

**G2d (grooves).** On repeat-pair Seamless data, loss (iii) beats a no-groove model by ≥ 0.005 nats per minute. **Fail →** grooves off. The fold and depth are unaffected.

**G3** dead tokens < 30 %. **G4** reading R² ≥ 0.3 plus ≥ 0.002 nats/frame. **G5** molds ≥ kNN − 0.01 nats, else kNN over her own lived spans with the need-free key.

**G6 (kernel).** p95 ≤ 4 iterations; KKT residual ≤ 10⁻⁵; ≥ 18k seat-ticks/s per A100; strip drift ≤ 10⁻⁹ per hour; bitwise repeatability across two runs. **Fail →** strip at 20 ms (re-run F4), then 12 hands.

**G7 (M1).** p95 ≤ 15 ms per tick with STT/TTS. **Fail →** Δ̂ at 1 Hz, then strip at 20 ms, then the reading copy at 5 Hz.

**G8 (exact zero, trained system).** Needy for 1 h, then sated, against a never-needy twin, 10,000 ticks, in three arms:
- (a) world cut: his stream replayed, her words and timing not;
- (b) **closed loop** with a reactive partner model answering her realised acts, using common random numbers;
- (c) **stub drafts:** Claude replaced by a deterministic function of the three snippets.

Positive controls, one per arm:
- gate fed by realised acts;
- f_his not rescaled;
- snippet key = out-state.

**Rule:**
- carried state outside F, D bitwise equal in (a), (b) with an independent-answer partner, and (c) → pass;
- each positive control must mismatch, or the harness is broken;
- the busy-partner closed-loop size is reported in nats and in depth;
- no deployment until the bitwise arms pass.

**G9 (needs in simulation, 60 days).**
- D_with ≥ D_without at every tick for: a motionless partner; a look-and-move non-answerer with her bidding; the same with her bids stopped at the switch (CR2's order);
- false release per block ≤ 10⁻⁵;
- s_ans = 0 reaching D^eff ≤ 0 with ≥ 30 min of attentive contingent contact, **with and without her bids**;
- seeking continuous in s_ans;
- ∇Δ̂ → 0 within one day of a still face;
- hurt once per bout, ≤ its cap, > 0 at D^eff = 0 with depth > 0;
- **gates under plain routine:** every gate's ramp is in use on ≥ 5 % of blocks or events, and none is saturated on ≥ 99 %;
- **fold:** no giving up in 1 year of a plain routine or two bad weeks; giving up within 30 days of a present refusing partner; return only under his reaching (default);
- per-person D_j off its ceiling within 180 days of non-return.

**Rule:** any failure is repaired before stage 2 ends. If s_ans = 0 starves, c_att rises to the floor. If the plain-routine fold rate is > 0, raise h₀ or k_u's dead zone.

**G10 (months).** 30 simulated nights; BWT ≥ −0.005 nats per frame; groove and ledger profiles stable as person probes. **Fail →** halve routing and grip caps, then freeze.

**Order:** G0, G6, G3, G1, G2b, G2c, G2d, G4, G5, stage 2, G8, G9, G7, G10.

---

## 11. Switches (none decided here)

| Switch | Settings |
|---|---|
| (a) s_ans | the convention: speed, not ceiling |
| (b) liveness | known partner live until a recording test (LR ≥ 10³) fails (default) / strict / off |
| (c) per-person body change | cap / off |
| (d) strangers' warmth | company bundle / person bundles only |
| (e) hurt | 0 / guard / leak (raises the ceiling, stated) |
| (h) temperament | η_i, μ̄, masses, T_sel, fold constants, z₀, τ_g |
| (k) deletion | nightly re-derivation from snapshots |
| `depth.load` | mutual (default) / all (CR1 operator question 6) |
| `carry.sting` | off (default) / resentment term sized by the carried-balance departure |
| `return.route` | his reaching (default) / any contingent warmth (CR1 operator question 7) |
| `escrow.z0` | 5 (default) / 6 (stricter; needs a more contingent partner) |
| `own.acts`, `guard.gate`, `letgo.operator`, own.time, dither | as R4 / O1 |

---

## 12. Checks run (scratch, outside the repository): /tmp/claude-0/u1/

| Script | What |
|---|---|
| strip.py | load law both ways and its mutual part; hold limit fresh vs offset entry; smoothed cone against exact; solo moment ending by push and mass decay; depth from mutual load vs carried balance over 180 days |
| needs.py | escrowed attention: s_ans 0 / 0.5 / 1 satiation, c_att floor, contingent partner without her bids, motionless still face, look-and-move non-answerer with and without her bids (CR2's order), per-tick D_with ≥ D_without; gate use under a plain routine; false-release rate (inline) |
| twin.py | closed-loop twins with a reactive partner (independent and busy), s_ans 0 and 0.5, with the positive control (gate fed by all acts) |
| fold.py | giving up and coming back: plain routine for 1 year, bad weeks, a cold partner, a present refusing partner, return with and without his bids |
