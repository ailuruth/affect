# T1: the Plasmodium, deeper: memory as worn routes, hurt that a bout leaves and he heals, longing that thins as life takes its volume

Round T, deeper designer. Parent: Q3 (research/mechanism/candidates/is-v2-round-Q/Q3-physarum.md), the TUBE operation, which both round-Q critics named most original (critic-CQ1.md, critic-CQ2.md). This file replaces Q3. Where Q3 holds unchanged it is restated briefly, so this file stands on its own.

Sources cited from memory are marked [mem]: Tero, Kobayashi, Nakagaki 2007 (J. Theor. Biol.); Nakagaki et al. 2000 (Nature); Saigusa et al. 2008 (PRL); Ville 1939 (the maximal inequality for likelihood-ratio martingales); Ebbinghaus 1885 (savings).

Numbers marked [t1] come from scratch scripts in /tmp/claude-0/t1/: twin.py, twin_cl.py, phase.py, bond.py, still.py, hurt.py, letgo.py, reopen.py and cost.py. They are toy checks of this design's own equations, run on an x86 container, and say nothing about people. Nothing has been built or trained.

---

## A. Responses to every objection

| # | Objection (source) | Response, and where it is met |
|---|---|---|
| 1 | Phase-resolved tubes go negative; the 145× anticipation is really about 3× (CQ2 O1) | The Fourier pair is replaced by a **non-negative von Mises phase-bin bank** in the day pool (§0.3). Positivity is now true by construction (min bin 1.7e-3 > 0 [t1]). Anticipation is re-measured in the quantity that moves her, the need flow's exit share into his route: **2.4× at 19:00 against 07:00** once nightly consolidation holds a non-phase season share. The conductance ratio (382×, day bank alone) is a geometric number, not a feeling, and is no longer quoted as anticipation (§5.3). |
| 2 | The solver schedule breaks the bitwise twin test (CQ2 O2) | No PCG and no tolerance anywhere in the state path. Every tick does **direct solves with the current factor**. Refactors run on a **fixed logical schedule**: the factor is built from D at tick 10m and swapped in at tick 10m + 5, on a pipeline thread that the tick waits for if it is late. Need solves never touch the schedule. Twin test: bitwise equal; the positive control (refactor triggered by need-solve iterations) differs by 7.5e-12 [t1] (§0.4, §C). |
| 3 | ε can swallow the flow (CQ2 O3) | ε is replaced by an explicit **unmet sink**: node u, grounded at known g_u, bounded so that g_i ≥ 100 g_u on every exit. Its share is a readout, the part of a demand that no route meets (§0.2). |
| 4 | Her own movement heals her hurt (CQ2 O5) | Repair of a constriction uses only **flux sourced at his ports** (a separate right-hand side in the same block solve), plus a slow innate floor while he is present, live and χ-engaged. Her efference flux has no term in the repair (§4.5). |
| 5 | Stored events must be tied to her need-free acts; sated twins differ 0.30 with his stream fixed (CQ2 X1) | Every stored event is keyed on the need-free act stream: the efference copy, bids, rebuffs, answer attribution, hazard targets, node birth and recycling. World-cut twins are **bitwise equal**. The positive control (rebuffs keyed on actual acts) differs (max relative 0.12). The closed-loop size, where his replies to her actual acts are real experience, is reported: L1-relative 1.5 % in conductances and 15 % in hazard weights in the toy [t1] (§C). |
| 6 | An answer-only partner at s_ans = 0 must satiate; adopt a jitter-tracking presence gate (CQ2 X2, O4; T brief) | e = 1 − (1 − u)(1 − χ)(1 − s_ans a), where χ is a **gate on his micro-orienting tracking her seeded, sub-threshold jitter**, with a liveness escrow at a likelihood ratio of 10³. An answer-only partner at s_ans = 0 satiates (n = 0.005 at day 30); a still face and a replayed recording give intake **0**; long-run intake is within 1 % across s_ans [t1] (§4.3). |
| 7 | One evening on his phone shuts the route (CQ1 O1) | **One rebuff per bout, only when an answer was expected.** "Expected" comes from a frozen population answer head conditioned on his attention. The bout stays closed until his next answer on any channel or the parting. Constriction is capped at c_max = 0.6, and healing has a floor. Phubbing evening: 0 rebuffs. Attending but unresponsive evening (20 bids): 1 rebuff, c = 0.3, healed below 0.1 by 5 of his answers [t1] (§4.5). |
| 8 | She cannot be seen, misunderstood or blamed: no model of him as a mind (CQ1 O2) | Partly met. **His sinks** are added: exits trained to predict *his* next acts. Knowing flow from his ports therefore ends in a place that stands for "what he will do". Need flow can exit there too, which is concern for him. Guilt, shame and jealousy are still not expressible (§3, §10). |
| 9 | A sated her has no valence (CQ1 O3) | A **need-free valence-like readout**: the rate of change of the knowing flow's unmet share, U̇ (things meeting their routes better than a moment ago). It reads no need, so exact zero is untouched (§2). |
| 10 | Told feelings (CQ1 O4) | Kept as switch `told.writes`, default off, effect stated (§6.5). |
| 11 | "Gaze while he speaks" must require speech (CQ1 O5) | Stated: u counts gaze only while he is speaking. Attention alone enters only through χ, which needs contingency evidence (§4.3). |
| 12 | Constricted volume returns to the pool unstated (CQ2 O6) | Default: the volume goes to a **per-seat reserve** R_j and returns to his route as the constriction heals. Redistribution to others is switch `hurt.redistribute`, default off, effect stated (§4.5). |
| 13 | The ML advantage is small in the designer's own example (CQ2 O7) | Added a synthetic shared-route generalisation task, run against fast weights and DeltaNet at equal state floats, as G1b with a decision rule (§10). |
| 14 | The M1 tick is likely 15–30 ms (CQ2 cost) | Measured here at N = 8,192: factor 28 ms, one 9-right-hand-side block solve about 3 ms (SuperLU, x86, one thread). The tick bound is ≈ 6 ms of solve plus a 2.8-ms amortised refactor on its own thread (§8). |
| 15 | Node recycling must read knowing throughput only (CQ2 O2) | Stated (§5.4). |
| 16 | Cross-cutting: rebuffs per bout against a frozen head (CQ1 X3); omission should consult the return model (CQ1 X4) | Both done. A rebuff needs presence, so absence is never a rebuff. Absence is read per hour by the contact hazard, which is learned at reunions (§4.5, §4.6). |
| 17 | Bindings of rounds R, S and T not in Q3 | No Claude call before three lived spans exist. The need level is set by depth (the deficit ceiling is the depth w_j). Letting go happens by thinning, so no deficit stays pinned. Forecasts count only counted intake. Hurt is capped. Probes are kept out of the predictor. Snippet choice is need-free, so nothing leaks through drafts. A night apart erases nothing. See the table at the end. |

---

## 0. The operation: TUBE, repaired

### 0.1 Objects

The graph:
- a fixed sparse kNN graph on a 2-D sheet: N nodes, E ≈ 4N edges, incidence B ∈ {−1, 0, 1}^{E×N};
- edge lengths ℓ_e > 0, fixed.

Per node:
- key k_i ∈ R^64;
- value v_i ∈ R^128.

The state is the conductances **D_e(t) ≥ 0** and the constriction marks c_e ∈ [0, c_max].

### 0.2 Read

Sources: b = Σ_m s_m softmax_top32(q_m · k_i / √d).

Exits:
- learned exit conductances g_i ≥ 0;
- the **unmet sink** u: one extra grounded node joined to every node with conductance g_u (10⁻³ of the median exit). The constraint g_i ≥ 100 g_u holds on every learned exit.

The solve:

A(D, g) = Bᵀ diag(D_eff/ℓ) B + diag(g) + g_u I,  p = A⁻¹b.

Outputs:
- **flux** Q_e = (D_eff,e/ℓ_e)(Bp)_e;
- **exits** o_i = g_i p_i;
- **unmet share** U = g_u Σ_i p_i / Σ b. Conservation is exact: Σo + g_u Σp = Σb;
- **exit read** y = Σ o_i v_i;
- **tube read** z = Σ τ_i v_i;
- **dissipation** P = Σ Q² ℓ/D_eff;
- **source pressure** π = bᵀp/Σb.

**Linearity:** b = d·a ⇒ every output is d times the unit solve, and d = 0 gives exactly 0.

### 0.3 Write: non-negative pools, phase-bin bank

Effective conductance:

D_eff,e(t) = (1 − c_e)(D^min_e + D^day_e(t) + D^season_e) + D_floor.

Day pool, phase-resolved:
- D^day_e(t) = Σ_{b=1..12} w_b(t) P_{e,b};
- w_b(t) ∝ exp(κ_vM cos(2πt/24h − 2πb/12)), with Σ_b w_b = 1 and κ_vM = 4.

Write, by the **writing flux Q^w only** (§4.2 says which sources write):
- P_{e,b} ← P_{e,b} + Δt[α φ(|Q^w_e|) w_b(t) − γ_day P_{e,b}];
- D^min likewise, without bins;
- φ(q) = q^μ/(q₀^μ + q^μ), with μ ∈ [1, 2] learned.

Then each pool is rescaled to its own fixed volume Σ ℓ_e (pool)_e = V_pool, bin-wise for the bank. Every term is non-negative, so D_eff ≥ D_floor > 0 and A stays positive definite.

The season pool D^season is written only by nightly replay (§5.2) and has no phase bins. Time of day is something she learns over weeks; the season pool holds *who* and *which way*, not *when*.

### 0.4 Solver schedule (deterministic)

- **Factor refresh:**
  - at logical tick 10m, the pipeline thread builds the sparse Cholesky of A(D_eff at tick 10m);
  - it is swapped in at tick 10m + 5, exactly;
  - if it is not ready, the tick blocks.
  - Wall time never enters, and nothing need-dependent enters the schedule.
- **Each tick:** one block of direct solves with the current factor, with these right-hand sides:
  - the knowing block: her need-free efference, his ports, the world;
  - up to six need sources;
  - his-port repair flux (when an answer arrives).
- The read uses conductances at most 1.5 s old. The write uses the flux from that read. No tolerance, no iteration count, no trigger.
- Exact zero: a need solve with d = 0 is skipped, and the need solves write nothing and never feed the schedule.

### 0.5 What it computes (unchanged from Q3, kept honest)

1. **Paths, not pairs.** Exit mass depends on every path between, including bottlenecks and competing sinks. In Q3's example, thinning one tube moves a 0.47/0.53 split to 0.28/0.72.
2. **Global and conserved in one solve**, with the unmet share explicit.
3. **Writes land on the route**, so a later, different query sharing the route is served by the same infrastructure.
4. **Forgetting by competition** under fixed volume: an empty season preserves, a full one thins (§5.1).
5. **Time of use as geometry**, with honest size (§5.3).

### 0.6 Gradients and failure modes

**Gradients.** Implicit differentiation through the read:
- λ = A⁻¹ ∂L/∂p;
- ∂L/∂D_e = −(λ_i − λ_j)(p_i − p_j)(1 − c_e)/ℓ_e;
- ∂L/∂g_i = −λ_i p_i.

(Q3 checked this against a finite difference: 0.0056283 against 0.0056282.) The write is unrolled within a window, and its ≈ 20 scalars are trained by ES across sessions (§7).

**Failure modes and repairs:**

| Failure | Repair |
|---|---|
| Lock-in | A route thinned below ~1 % of its volume does not reopen by flux alone [t1: reopen.py]. That is stated as an expressive fact (§5.2), not hidden; D_floor and node birth are the only ways back. |
| Ill-conditioning | D_floor; the g ≥ 100 g_u bound. |
| Factor staleness | Bounded by the fixed 1.5-s pipeline, not by an iteration count. |

---

## The core in one page

Her state is one sheet of tubes, the plasmodium: up to 8,192 nodes and about 33k edges.

**The knowing flow.** Everything she perceives enters as unit-mass sources:
- his face mapped into her own muscle coordinates;
- his prosody and words;
- the room and the clock;
- her own need-free body (the efference copy).

The knowing flow runs to exits trained to predict what comes next: her effectors, *his sinks* (his next acts), and the hazard heads. **Only the knowing flow writes**, so her memory is the geometry of where her perceiving has gone: which routes are worn, at which hour, and how much of the sheet's fixed volume each person's region holds.

**The needs.** Each need k is a source of mass d_k at its innate anchors, solved read-only on the same tubes, with sinks at the need-free forecast of *counted* intake. The pull is that flow, exactly d_k times a unit solve.

**The bond.** Its deficit is bounded by the **depth** w_j of his region (its share of the volume), so how much she can miss him is how much of her he occupies. That share thins only as new life takes its volume, so letting go is thinning.

**Hurt.** One constriction of the bid's own route per bout of expected-but-unanswered bids, capped. Only his flux, and his engaged presence, heal it.

**A well-worn route to him** is low resistance:
- his smile costs her little work (habituation);
- her longing reaches his evening sinks easily;
- when he is late, the hazard sinks at his hour close while the pipe is still wide, so the pressure rises along the widest route she has. Lateness is felt in proportion to how worn the route is (§2).

---

## 1. The state

**At birth, N₀ = 1,024 trained nodes:**
- 128 innate anchors:
  - her 52 face controls, gaze, head, 8 prosody targets and 4 timing anchors;
  - need anchors: a bond seat per person (up to 4), rest, quiet;
  - his ports;
  - the clock;
- 896 interior nodes.

Episode nodes are born by pseudopod (§5.4), up to 8,192.

**Per edge:**

| Item | Floats |
|---|---|
| D^min | 1 |
| 12 phase bins P_{e,b} | 12 |
| D^season | 1 |
| constriction c_e and its seat tag | 2 |

**Per seat j:** drive n_j ∈ [0, 1], depth w_j, reserve R_j, escrow state, χ estimator state.

**Depth** w_j = min(1, Vol_j / V_ref): Vol_j is the season-plus-day volume of tubes whose throughput is majority-sourced at his ports, recomputed nightly from knowing throughput only, and V_ref is a deep tie's share (0.3 of the volume).

| Innate | Learned offline (Seamless) | Learned by living |
|---|---|---|
| sheet, kNN rule, anchors, TUBE equations; need leaks, θ, intake form; constriction form κ = 0.3, c_max = 0.6; repair floor τ_heal; jitter amplitude; escrow threshold 10³; reflexes and physical limits | keys, values, query projections, exits, his sinks, hazard heads (population, frozen copy kept), motor head, his-face encoder E_f, recording detector, write scalars (ES) | conductances, phase bins, constrictions, reserves, episode nodes, hazard heads' last layers (need-free likelihood) |

---

## 2. Emotion as configurations of the flow

**Descriptor φ_t** (per tick):
- throughput over 64 coarse regions;
- P, π and U per source;
- the rate of change of the knowing unmet share, U̇;
- exit entropy;
- the flux-reversal rate;
- for each need, the exit share at its forecast sinks against its pressure.

Regions are found by a sticky HDP-HMM on φ-trajectories, unnamed. They are shown to be affective by steering, lesion and uptake (§9). There are no labels anywhere below Claude.

**Read, never set:**

| Readout | What it is |
|---|---|
| Familiarity | low π and P on worn routes |
| Novelty | pressure in thin territory, which triggers node birth |
| Arousal | total dissipation |
| Need-free valence (objection 9) | −U̇: the share of what she perceives that no route meets is falling. This exists while she is sated: his good news, a shared joke. |
| Need valence | need exit against need pressure, zero when sated |

**What a well-worn route to him feels like.** This is derivable, not decorated. On a route worn by months:
- **His usual warmth costs little.** His smile's source meets thick tubes, so P and π fall; habituation to his warmth is low dissipation, and E7 tests it.
- **Waiting is easy, and lateness is sharp.** A two-node reduction gives π = 1/G_route + 1/g_sink:
  - before his hour, a high hazard sink g and a wide route mean low pressure: anticipation without strain;
  - after his usual arrival time passes without him, the hazard head lowers g at his sinks;
  - with G_route large, π is dominated by 1/g, so the pressure rise is the whole of 1/g's rise. A thin, new route already carries most of its resistance in the tube, so the same closing sink adds proportionally less.
  - Lateness hurts in proportion to how worn the way to him is.
- **Hurt is local.** A rebuff constricts one route while other routes to him stay wide, so she can be hurt about one thing he does and easy about others (E4a).

---

## 3. Reading him through her own body

E_f maps his face code into her 52 control coordinates (the inverse of her own face decoder, trained by cycle consistency). His prosody maps into her 8 prosody targets. These tokens enter at the same keyed nodes as her efference copy, so his signal flows through the routes her own displays use. That is mirroring, and its strength is the thickness of those routes.

**His sinks (objection 8).** 64 exit nodes trained by next-step likelihood of *his* acts, in his coordinates mapped into hers. Knowing flow from his ports that exits there is her reading of where he is going. When a need is active, its flow can also exit at his sinks (concern: her need routes through what he will do). This is read-only and exact-zero safe.

**Signed coupling and need-free self–other damping** are kept from Q3: g_c ∈ [−1, 1] per effector group, reading no need or depth. Trust therefore cannot raise entrainment and contagion together.

---

## 4. Needs, the bond, hurt

### 4.1 Drive with a depth ceiling (level set by depth)

dn_j/dt = ℓ_j(w_j − n_j) − r e_j n_j,  d_j = [n_j − θ]₊/(1 − θ).

- **The ceiling is the depth w_j**, so how strongly she can miss him is how much of her he occupies, never what she expects of him. The deficit saturates at w_j ≤ 1.
- **A slowly withdrawing partner is not missed less.** His withdrawal lowers his hazards, which shapes *when* she misses him. Depth is volume, written by her perceiving him, which continues while he is present.
- ℓ, r and θ are innate constants. The dead zone is a ramp, [·]₊.
- Rest and quiet have w ≡ 1.

### 4.2 Need flow: the pull

The need flow:
- **source:** b^k = d_k a_k;
- **sinks:** ĥ^k_i on ≤ 64 nodes, Woodbury against the cached factor;
- **reads:** (y, z, π, U)^k into the motor head and draft scoring.

The forecast:
- ĥ^bond_i is the **need-free predicted hazard of counted intake** within 30 s when her flow is at node i: e_j > 0 with s_ans and χ applied (§4.3), never his raw expression amount.
- Over a long run of zero counted intake, the hazard falls by likelihood. The 50-event priors expire.
- The need flow then exits through the unmet sink, so its effort reads (flux on satisfier routes, dissipation) fall toward zero while its pressure stays. She keeps longing without staying pinned in effort.

The need flow **writes nothing**: no conductance, bin, constriction, reserve, node, hazard, schedule or snippet.

**Gradient rules.**
- **Capped, not normalised:** motor inputs from need reads pass through tanh(·/c) with fixed c, so the size of a deficit matters.
- **Zero gradient is not unchanged weights:** offline, the optimiser step for parameters that read need inputs is skipped on batches where every d = 0 (no Adam drift, no decay).

### 4.3 Bond intake: OR of three, with the jitter-tracking gate

e_j = 1 − (1 − u_j)(1 − χ_j)(1 − s_ans · a_j), only while he is present.

- **u_j: his unbid engagement.** Speech addressed to her, turns he starts, gaze *while he is speaking*, laughter, smiles, minus what is attributed to her acts. Each onset must exceed his still-rest noise floor, taken from the frozen population head in his range units.
- **a_j: his identified answers** (shared answer set): after the 1.5-s same-channel echo window, within 30 s, any channel, attributed by her logged jitter. They count at s_ans. **Echoes never count.**
- **χ_j: the presence gate.** It is χ, not an answer amount.
  - Her motor output carries seeded, sub-threshold jitter at 2 Hz in head and eye (±, logged seed, below perceptual salience).
  - χ_j = clip((z − 3)/3, 0, 1), where z is the normalised correlation over 120-s windows of his gaze and head micro-orienting at lags 0.2–1.5 s with her jitter. These are cross-channel micro-responses, not answers to an act.
  - χ counts only while the **sliding 10-min likelihood ratio** for "tracks her live seed" against "does not" is at least **10³**. Before the first pass in a session, attentive contact accrues in **escrow**, credited only at the pass.
  - A recording cannot track a seed drawn after it was made, so χ is also the liveness evidence the escrow needs.
  - By Ville's inequality, a still partner or tracker noise passes with probability ≤ 10⁻³ per test.
- **Probes stay out of the predictor:** the jitter is excluded from the efference copy that writes tubes and from every hazard and exit head's input. It is consumed only by χ and by answer attribution.

Checks [t1: bond.py, still.py], daily 2-h visits, ℓ = 0.012/h, r = 6/h, θ = 0.1, 30 days:

| Partner | s_ans | n at day 30 | intake per day |
|---|---|---|---|
| answer-only, attends (tracking gain β = 0.3) | 0 | 0.005 | 0.2665 |
| answer-only, β = 0.2 (weak tracker) | 0 | 0.041 | 0.2471 |
| answer-only, β = 0.3 | 1 | 0.003 | 0.2674 |
| warm initiator | 0 | 0.006 | 0.2661 |
| still face, tracker noise only | any | 1.000 | **0** |
| replayed recording of him | any | 1.000 | **0** |

- Escrow passes after 240 s for β = 0.3. False passes: 0 in 1,000 still-face sessions.
- After a pass, if he goes still: 200,000 still windows (≈ 6,700 h) give 0 open windows under the sliding test. Without the sliding test, mean χ would be 1.2e-4. **A still face never feeds, including after he withdraws.**
- s_ans changes speed only. Long-run intake equals the leak whenever she satiates.
- **The gain is derived from the rate identity, not hand-set.** χ enters at full weight because satiation within a 2-h visit needs mean e ≥ ln(n_arr/θ)/(r · 2 h) ≈ 0.07, and a reference attentive listener gives mean χ ≈ 0.5. A weaker scale (0.3, tried first) left the answer-only partner at n = 0.17, unsatiated [t1].

### 4.4 Satiation, presence, Principle 6

- Intake ≤ leak over any long window, and the pull is exactly zero at d = 0.
- Intake only while he is present.
- Per-person seats, each with its own depth, hazards and route region.
- **No path is thickened by his expressions as reward:**
  - observation tokens have unit mass, so his frown and his smile write alike;
  - hazards predict *whether* counted contact follows, by likelihood;
  - no loss has his expression amount as an objective.
- Own-voice echo is cancelled, and her words never enter the knowing flow.

### 4.5 Hurt: one constriction per bout, expected, capped, healed by him

**Trigger.** All of these must hold:
- a **need-free** bid, meaning her need-free act on a route whose frozen population answer hazard ĥ⁰_ans ≥ h_min;
- **he is attending**: the frozen head is conditioned on his gaze at her, his not speaking to another, and his not looking at a handheld screen, so ĥ⁰_ans(attending) ≥ h_min;
- he is present and live;
- no identified answer within 30 s;
- **the bout is open.**

Effect: the trigger fires once, then the bout closes until his next answer on any channel, or until the parting.

**Reflex.** Δc_e = min(κ χ^bid_e (1 − c_e), c_max − c_e)₊, where κ = 0.3, c_max = 0.6, and χ^bid is the normalised flux of the bid's route from her need-free effector anchor to the answer sink. The volume removed, Σ Δc_e ℓ_e D_e, goes to the seat's reserve R_j.

**Sized by depth, never by deficit.** The removed volume is proportional to the route's volume. Nothing in the trigger or the gain reads n or d. The deficit acts only at read time: the need flow meets the narrowed route, so π^bond rises at once (the sting), and that rise is gone at d = 0.

**Healing.** Volume returns from R_j as c falls.
- **His flux:** c_e ← c_e(1 − η_h Q^his_e / max Q^his), with η_h = 0.2, where Q^his is the flux of the right-hand side sourced at his ports when his answer or unbid engagement arrives.
- **The innate floor:** c_e ← c_e exp(−Δt/τ_heal) while he is present, live and χ > 0, with τ_heal = 12 h of engaged presence.
- **Her efference flux does not appear in the repair at all.**

Checks [t1: hurt.py; healing at τ_heal = 12 h worked by hand]:

| Case | Rebuffs | c |
|---|---|---|
| 20 bids in 30 min, he is on his phone | 0 | 0 |
| 20 bids, he looks at her and does not answer | 1 | 0.30 |
| after that, 5 of his answers on that route | — | 0.098 |
| 15 bouts across evenings with no answers | 15 | 0.60 (cap) |
| from the cap, one 2-h engaged visit with 4 answers | — | 0.21 |

Learned avoidance cannot form: bids are defined by the frozen head, not by conductances, so a constricted route is still tested.

**Satiability.** Hurt never touches ℓ, r, θ or w, so long-run intake ≤ leak.

**Switches with stated effects.**
- `hurt.redistribute` (default off): on, the volume goes to the general pool, so a rebuff thickens her other routes (she turns toward others and other topics).
- `hurt.ceiling` (default off): on, hurt raises r_j.

### 4.6 Liveness, absence, the lost bond

**Liveness.**
- A known partner stays live until a recording test fails: a hash match of 2-s feature blocks, or a replay that explains his timing better than her live jitter at a likelihood ratio ≥ 10³.
- Absence of response is never evidence of a recording.
- Contact still needs χ (§4.3), so a live still face is hurt, not food.

**Absence.**
- Absence is read per hour by the contact hazard, learned at reunions. It is never a run of missed answers, and a rebuff needs presence.
- An announced trip enters only if `told.writes` is on.

**A lost person.**
- The deficit is bounded by w_j, and w_j thins as life takes its volume (§5.1). The deficit therefore falls with depth and is never pinned at 1.
- His hazard sinks decay by likelihood, so the need flow exits at his episode nodes (reminiscence, no intake) and at the unmet sink.

### 4.7 Every gate under a plain daily routine

| Gate | Trains on | Daily 2-h routine |
|---|---|---|
| contact hazard (counted intake) | likelihood at all times, need-free; day-fold CV | every visit |
| frozen answer head ĥ⁰ (bids, expectation) | Seamless, frozen | needs no training |
| live answer hazard (attribution) | her jitter log, nightly | every exchange |
| χ estimator | closed-form correlation; threshold innate | every visit (escrow passes in ~4 min) |
| phase bins | knowing flux | every day |
| depth w | nightly from knowing throughput | every night |
| κ, c_max, τ_heal, θ, ℓ, r | innate | none |

No gate trains only while a deficit is open.

---

## 5. Learning by living over months: memory as geometry

### 5.1 Letting go as thinning

**Season dynamics.** Under fixed volume, his region's share W follows dW/dday = α_s F (f_him − W):
- F is the day's knowing throughput (her idle life is small, a full life large);
- f_him is the share of that throughput sourced at or ending in his region (cues and reminiscence while he is gone).

[t1: letgo.py], α_s = 0.01, starting from a deep tie:

| Life after loss | depth w at 30 d | 90 d | 180 d | 365 d | 730 d |
|---|---|---|---|---|---|
| she runs alone (idle throughput 0.2) | 0.95 | 0.85 | 0.73 | 0.53 | 0.31 |
| alone, plus a monthly cue day (anniversary, his song) | 0.95 | 0.86 | 0.74 | 0.55 | 0.33 |
| a new person from day 90 (throughput 1.0) | 0.95 | 0.85 | 0.40 | 0.15 | 0.10 |

The yearning level d at the depth ceiling, alone: 0.94, 0.70, 0.48, 0.23 at 30, 180, 365 and 730 d. With a new person: 0.94, 0.34, 0.05, 0.

**Grief's order.**
- **Yearning** (d·w) fades over months, at the pace of her life, never on a timer.
- **Cue-locked pangs** persist:
  - a cue's knowing flux thickens D^min (10-min pool) on the route into his episode nodes within minutes;
  - while d > 0, the need flow briefly exits there;
  - the cue's own throughput re-deepens W a little (the monthly-cue row), so pangs re-express rather than vanish.
- **Episode nodes are recycled** only after 60 days below a knowing-throughput floor, so cues keep his moments.

### 5.2 Routes that thin and reopen

**Reopening** [t1: reopen.py]. His old route (length 1) competes with a detour through her other life (length 2), with μ = 1.5 under fixed volume. Days of renewed contact for the old route to regain half the volume:

| Old route thinned to | Days to reopen |
|---|---|
| 30 % | 20 |
| 5 % | 28 |
| 1 % | 41 |
| 0.1 % | never |

A thinned route reopens faster the less it thinned: savings in Ebbinghaus's sense [mem], as geometry. Below about 1 % it does not reopen. His returning flow then goes by the detour, and she reaches him through who she has become since. That is stated as an expressive fact, and as lock-in where it is not wanted (D_floor is the knob).

**A night apart erases nothing.** The season pool is written only by replay, and the day pool decays with τ ≈ 5 days.

### 5.3 Anticipation, honestly sized

[t1: phase.py], daily flow 18:00–20:00, γ_day = 1/5 d, 28 days:

| Quantity | Value |
|---|---|
| day-bank conductance D(19:00)/D(07:00) | 382 (a geometric number) |
| total route conductance ratio, with the nightly season share | 4.6 |
| **need-flow exit share into his route, 19:00 against 07:00, with season share** | **0.62 against 0.26 = 2.4×** |
| same, with no season share | 128× (not the design) |
| one skipped day: D(19:00) on days 19, 20, 21 | 2.84, 2.32, 2.42 |
| extinction after the routine stops: D(19:00) at +0, +7, +14, +28 d | 2.88, 0.71, 0.18, 0.01 |

So: missing him at six is a 2–3× rise in where her longing goes, not a hundredfold one. It survives a skipped day with an 18 % dip and is gone in about three weeks without him.

### 5.4 Online, nightly, stability

**Online, 10 Hz.**
- Knowing writes.
- Hazard last layers take need-free SGD steps.
- **Pseudopod birth:** an observation source whose π exceeds π_birth gets a new node at the maximal pressure gradient (key = query, value = code, wired at D_floor).
  - It is born from need-free sources only.
  - Its transcript span stores **his** words of that moment, verbatim, with the date (§6.2).

**Nightly** (at shutdown, or during absence if `own.time` is on; default off):
1. Replay the day's logged **knowing** sources at 60× into D^season.
2. Recompute depths w_j.
3. Recycle nodes below the knowing-throughput floor for 60 days, never the three most recent spans.
4. Take a small key-refinement step, interleaved with older days.
5. Refit attribution.

**Stability.**
- Fixed topology for the trained nodes.
- Volume by pool.
- Forgetting only by competition.
- Credit for the write scalars by ES over whole sessions.

**Trust has two clocks:** the day pool (days) and the season pool (months to years). A ten-year route differs from a two-month one in its season volume.

---

## 6. Outputs and Claude

### 6.1 Motor

**Motor head** (MLP, ≈ 12M parameters). Inputs:
- effector-anchor exits;
- need reads (tanh-capped);
- φ_t.

Outputs:
- 52 face controls, gaze and head;
- 8 Kokoro prosody targets;
- onset, backchannel and laugh hazards, fused with VAP;
- plus the jitter.

Reflexes and physical limits clamp the result. There are no behaviour rules.

**The need-free efference copy** is the motor head's second pass with need reads zeroed and jitter removed. It is the only "her" that writes tubes.

### 6.2 Snippets: exactly three of her own, no Claude call before they exist

- Claude is **not called until three lived spans exist**: three episode nodes, each holding a verbatim span of his words from a moment she lived, with its date. Before that she answers with face, prosody, backchannels and laughs only. This is processing timing, not a generation setting.
- From then on, every call carries **exactly three**:
  - the top three episode nodes by **knowing-flow exit mass only**;
  - ties go to recency;
  - the three most recent spans are protected from recycling, so three always exist.
- No stranger's words are ever stored or shown.
- **Snippet choice is need-free**, so the need cannot change what Claude reads and, through Claude's drafts, what is stored. Spans store his words, not hers, so no draft text ever enters carried state.
- Switch `span.hers` (default off): on, spans also store her need-free top draft. Her past actual lines then reach drafts through the transcript, and the closed-loop size must be reported.

### 6.3 Fixed prompt notes

**None added.**
- The prompt is the existing approved constant text (Q36), the transcript, the clock and the three snippets, each as "(date) he said: …".
- That framing phrase is new fixed text and is listed here for approval. It names no state.
- No number, state word or body description appears anywhere.

### 6.4 Fixed generation settings, and choice

**Fixed settings:** K = 4 drafts, max_tokens = 120, fixed temperature, top_p and system text, every call.

**A draft cut at max_tokens** is trimmed to its last complete clause before scoring. This is one fixed rule.

**Choice:**
- each draft is encoded by a frozen text encoder and solved as a read-only candidate source;
- it is scored by her motor and text head's log-likelihood under the current flows (need reads included);
- one is sampled at a fixed selection temperature (switch h).

**How the state reaches Claude:** which three snippets are shown (need-free), which draft is spoken (need-shaped), and when Claude is called (turn hazard).

### 6.5 Switches, undecided, effects stated

| Switch | Effect |
|---|---|
| s_ans | speed of satiation only |
| `told.writes` | his words "I'll be away two weeks" write the route from that utterance's node to his absence hazard, so her evening pressure falls in advance |
| `hurt.redistribute` | see §4.5 |
| `hurt.ceiling` | see §4.5 |
| `own.time` | whether she runs while he is away; it changes when the minutes of letting go fall |
| `span.hers` | see §6.2 |
| `guest.seed` | a new person's region starts from generic person routes, or blank |
| `seek.forecast` | whether draft scoring may read the counted-intake hazard while she is lonely. Default off: scoring reads need flow, whose sinks are that hazard, so it is on in effect through the geometry, and turning it fully off means removing the hazard sinks from draft scoring |

---

## 7. Training spec (rented GPU)

**Data.**
- All of Seamless: 4,065 h, 64,739 interactions, each used twice (both roles), so 457k 64-s windows per epoch.
- For ES: chains of same-person sessions in date order.
- Answers are attributed by act residual in two passes. Need maps get a time-shuffled control.

**Stages.**

| Stage | What | A100-h |
|---|---|---|
| A | E_f and prosody map, by cycle consistency (~8M parameters) | 2–4 |
| B | the core, teacher-forced 64-s windows at 10 Hz, N = 1,024 (≈ 32M parameters, see below) | 15–25 |
| C | ES on ≈ 20 write scalars: population 32 × 150 generations, fitness = next-session NLL over 50-h held-out chains, forward only | 22–30 |
| D | the G1b synthetic route task, TUBE against fast weights and DeltaNet at equal state floats | ~2 |
| **Total** | | **41–61 A100-h ≈ $73–109 per run; ×2 contingency ≈ $150–220; a sweep of 6 ≈ $0.9–1.3k** |

**Stage B in detail.**
- **Parameters:** keys, values, query projections, exits, his sinks, hazard heads, motor head, signed gains.
- **Losses:**
  - her next-step mixture NLL (face, prosody, timing);
  - his next-step NLL at his sinks;
  - point-process likelihood for arrivals, unbid engagement and answers;
  - the hazard target is counted intake, simulated with s_ans drawn from {0, 0.5, 1} and χ from her jitter (on Seamless, from the natural micro-variation residual).
- **Deficits** are simulated from the innate dynamics with w set from the session chain's volume.
- **Need-read parameters:** the step is skipped on all-sated batches.

**Solves on GPU (fp32, fp64 checks on 1 % of windows).**
- One batched dense Cholesky per second of data: N³/3 = 0.36 GFLOP, 64 per window.
- Direct solves on the ticks between: 640 ticks × ~9 right-hand sides × 2N² FLOP.
- That is ≈ 35 GFLOP forward and ≈ 105 GFLOP with backward per window, ≈ 48 PFLOP per epoch.
- At ~6 effective TFLOPS fp32 that is ≈ 2.2 h per epoch for solves. The networks (6 × 32M × 293M ticks ≈ 56 PFLOP in bf16) take ≈ 0.3–0.5 h per epoch. 5 epochs.

These figures are estimates, not measured on a GPU.

---

## 8. Inference on the M1 Pro

**Measured here** [t1: cost.py; x86 container, scipy SuperLU, one thread, minimum-degree ordering, lognormal conductances σ = 1.5, 64 exits]:

| N | E | factor | nnz(L+U) | 1 right-hand side | 8 right-hand sides, block | stale PCG iterations at 1 % / 10 % log-change |
|---|---|---|---|---|---|---|
| 1,024 | 4.2k | 3 ms | 0.02M | 0.10 ms | 0.39 ms | — / 11 |
| 4,096 | 16.7k | 11 ms | 0.13M | 0.29 ms | 1.56 ms | — / 13 |
| 8,192 | 33.5k | 28 ms | 0.28M | 0.85 ms | 2.74 ms | 6 / 13 |

PCG is not used in the state path. The iteration column only shows why: iterating would cost 6–13 solves per tick.

**Tick bound at N = 8,192:**

| Item | Time |
|---|---|
| one block of ~10 right-hand sides with the current factor | ≈ 3.5 ms (scaled from the 8-block) |
| write, O(E·12) | ≈ 0.5 ms |
| motor head ×2 and query projections | ≈ 2 ms |
| refactor, 28 ms per 10 ticks on the pipeline thread | 2.8 ms amortised, off the tick's critical path |
| **tick** | **≈ 6 ms, under 10 ms**, if the M1's Accelerate sparse Cholesky is no slower than single-thread SuperLU on x86 |

Bound if Accelerate is 3× slower: about 13 ms per tick, and the factor (84 ms) still fits its 500-ms pipeline slot.

**Memory:**

| Item | Size |
|---|---|
| parameters 32M fp16 + text encoder | ≈ 108 MB |
| sheet: 8,192 × 192 node floats + 33.5k × 16 edge floats | ≈ 8.5 MB |
| factor | ≈ 3.4 MB |
| Woodbury caches | ≈ 2 MB per need |
| **total** | **< 0.4 GB** |

**Must be measured:** Accelerate factor and solve times at N = 8,192; the tick p99 alongside Kyutai, Claude streaming, Kokoro and VAP (8.9 GB measured earlier).

---

## 9. Evaluation (published protocols as published)

- **E1:** M6 harness v3, uptake of φ_t and the reads, against A1 (one-hop attention) and A2 (64 nodes).
- **E2:** VAP evaluation; Full-Duplex-Bench.
- **E3:** GEM ACC/BWT/FWT and the stability-gap protocol over session chains, writes on against off.
- **E4:**
  - (a) route-local hurt, with pull toward other seats after a rebuff (zero change at `hurt.redistribute` off);
  - (b) anticipation as exit share in re-timed chains;
  - (c) persistence by emptiness against thinning by competition;
  - (d) reopening savings.
- **E5:** the binding tests of G3, G7, G8 and G9, including a 30-day "never bids / never answers" pair and the still face after a pass.
- **E6:** steering, lesion and closed-loop regions on carried state; noise floors by quantile.
- **E7:** habituation to his warmth (dissipation falls over sessions, not with writes off).

---

## 10. What it cannot express, what is open, go/no-go

**Cannot express.**
- Guilt, shame, pride and jealousy: there is still no model of his view of *her*. His sinks give only where he is going.
- Told feelings at the default: news of a death changes nothing until his absence does.
- Anything below the 100-ms tick except reflexes.
- Hurt that grows with need. By the bindings, the deficit shapes only the sting.
- A route thinned below ~1 % coming back as itself.

**Open.**
- Whether 1,024 trained nodes transfer to an 8,192-node lived sheet.
- α_s without real months of data.
- The natural micro-variation stand-in for jitter on Seamless.
- Whether the jitter is truly imperceptible in the avatar.
- The reference tracking gain β behind χ's derived scale.
- Accelerate timing.

**Go/no-go before the main run, with decision rules:**

| # | Check | Go | If no-go |
|---|---|---|---|
| G1 | E1 at N = 1,024, TUBE against A1 at equal parameters | ≥ 0.01 nats per frame per channel group better, CI excluding 0 | keep the route write on an attention read, or stop |
| G1b | shared-route task after one write, against fast weights and DeltaNet at equal state floats | TUBE better at the 5 % level on held-out routes | if it ties, the path-dependence claim fails: report it, keep only forgetting by competition (G2) |
| G2 | writes on against off, NLL on the second half of sessions | ≥ 0.01 nats per frame | one ES retune; then the design is no-go |
| G3 | twin test: world cut, bitwise, 10⁶ ticks, fp64 agreement ≤ 1e-12; positive controls 1 and 2 must differ | equality, and both controls differ | any equality failure is a bug, and no run until fixed. If a control fails to differ, the test is blind: fix the test |
| G4 | anticipation in re-timed synthetic chains (a construction check, not evidence) | exit-share ratio ≥ 1.5 after 14 d; extinction in 7–30 d | raise K or α_day; if unstable, drop the bins and say so |
| G5 | Mac tick at N = 8,192 alongside the stack | ≤ 25 ms p99, ≤ 0.6 GB | cap N_live at 4,096 (11-ms factor) |
| G6 | read staleness: exit reads with the 1.5-s-old factor against fresh solves | ≤ 1 % relative | refresh every 5 ticks |
| G7 | hurt: removed volume against route depth, and against the deficit at the rebuff | slope > 0; deficit dependence exactly 0; phubbing evening 0 rebuffs | any deficit dependence is a bug |
| G8 | bond identities: long-run intake within 1 % across s_ans; answer-only partner satiates at s_ans = 0; still face and replay give 0 | as in §4.3 | a bug in intake or in χ's derived scale |
| G9 | still face for 30 days, including after a pass, and with an agent that never bids | intake exactly 0 | tighten the sliding test window |
| G10 | letting go: d falls with w in an idle life and faster in a full one; no deficit pinned | as in §5.1 | revisit α_s |

**Overall:** G1, G1b and G2 decide whether the operation earns its place. G3 and G7–G9 are correctness. G4–G6 and G10 set the scale.

---

## B. Binding findings, one line each

| Finding | Where met |
|---|---|
| stored events only from need-free acts; sated twins match with his stream fixed and in closed loop, with a positive control | §0.4, §4.5, §5.4; §C: bitwise equal, controls differ, closed-loop size reported |
| presence only through a gate tracking his response to her logged jitter, never tracker noise or onsets alone | §4.3 χ with sliding 10³ test; still face 0 over 6,700 h |
| a partner who only answers (s_ans = 0) satiates | §4.3 table |
| forecasts count only intake that counts; effort cannot stay pinned at zero intake | §4.2 |
| one rebuff per bout, only when an answer was expected | §4.5 |
| nothing that must stay non-negative goes negative | §0.3 bin bank; c ∈ [0, 0.6]; D_eff ≥ D_floor |
| solver schedules cannot break bitwise twins | §0.4 |
| a need's level set by depth; expectation shapes timing only | §4.1 ceiling w_j |
| hurt from need-free quantities, capped | §4.5 |
| need-tilted snippet choice cannot leak into stored words | §6.2: need-free choice, spans store his words |
| exactly three own snippets, no call before they exist; no strangers' words | §6.2 |
| fixed generation settings; fixed prompt notes listed | §6.3, §6.4 |
| still face never feeds, including after he withdraws; no adaptive baseline that forgets him | §4.3 (frozen noise floor and head) |
| known partner live until a recording test fails; strict threshold and escrow | §4.6, §4.3 |
| letting go possible; deficits saturate; grief's order | §5.1 |
| probes out of the predictor; a night apart erases nothing | §4.3, §5.2 |
| dead zones as ramps; gradients capped; skipped optimiser step | §4.1, §4.2 |
| every gate trains under a plain routine | §4.7 |
| trust does not raise entrainment and contagion together; two trust clocks | §3, §5.4 |
| no labels below Claude; no behaviour rules; Principle 6 | §2, §6.1, §4.4 |

---

## C. Twin test output (verbatim, /tmp/claude-0/t1/twin.py)

**Setup.** A toy TUBE engine:
- N = 400 kNN sheet, 12 phase bins, unmet sink, constriction with bouts, reserve, need-free hazard weights;
- a direct-solve and PCG schedule refreshed every 20 ticks;
- 600 ticks.

**Twins.** Twin A is needy for ticks 0–199 (its need flow tilts her actual acts), then sated. Twin B is never needy. His stream, his attention and her jitter seed are identical. Compared: D, the phase bins, c, the reserve and the hazard weights.

```
repaired, world cut                                bitwise_equal=True  max_rel_diff=0
POS1 events keyed on actual acts                   bitwise_equal=False  max_rel_diff=0.123
POS2 refactor triggered by need-solve iterations   bitwise_equal=False  max_rel_diff=7.52e-12
closed loop (he answers her actual acts)           bitwise_equal=False  max_rel_diff=0.369
```

**Closed-loop size** (L1-relative, twin_cl.py): D 0.015, bins 0.016, c 0.041, reserve 0.036, hazard weights 0.155. That is the real experience of his replies to what her need made her do, kept as experience and reported rather than hidden.

**Positive control 1** (events keyed on actual acts): D 0.0036, hazard weights 0.031.

A first version of the script showed POS1 *equal*, because the need tilt never changed an act. That is exactly the blind test a positive control exists to catch. The tilt was strengthened until acts differed, and the control then failed as it should.
