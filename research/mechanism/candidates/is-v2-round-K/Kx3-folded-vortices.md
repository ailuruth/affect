# Kx3: Folded Vortices — a conserved flow that carries the present, and folds that carry what was held (IS-v2 round K; cross of H3 × H5)

Designer: independent round-K cross-breed designer. Written 2026-12-01.

**Binding:**
- round-K/00-brief.md, including the round-H findings so far;
- round-I's and round-H's "Binding" paragraphs; round-E/00-brief.md items 1–4;
- pre-s7-fixes.md with its addendum (the shared answer set);
- the round-C to round-G shared findings in candidates.md;
- problem-internal-state-v2.md (all decisions); problem-internal-state.md;
- brief.md Principles; constraints.md as annotated;
- round-A/00-designer-brief.md (ten items, Addendum 2) and 00-primitive-addendum.md (§0 first).

**Parents:**
- **core:** H3, the Vortex Dyad (candidates/is-v2-round-H/H3-vortex-dyad.md; critics CH3, CH4);
- **donor:** H5, the Folded Body (H5-folded-body.md; critics CH2, CH4).

Where a part is inherited unchanged, this file names the parent section and does not repeat it.

**Checks.** Claims marked **[ran kN]** were run in numpy/scipy in /tmp/claude-0/kx3/ (outside the repository); §11 lists the scripts. Results quoted from a parent or critic and not re-run are marked [H3], [H5], [CH2], [CH3], [CH4]. [alg] marks a statement checked by algebra. [mem] marks prior work cited from memory.

---

## A. The cross in one page

### A.1 The question, and the answer this design gives

Can vortex pairs fold into ordered, size-blind memories that only unfold in reverse? Here, yes, and in a way that keeps H3's ledger exact.
- A **fold** takes a structure out of the flow and lays it in a **pile** at a site. Its circulation Γ, its squared radius ρ², its core, its dye and the pointer to the moment it was made are kept exactly.
- The pile is **drag-free and motionless**. A fast disc that forgets in seconds can hold a folded structure for weeks.
- An **unfold** returns the structure to the flow at the **same radius**, at whatever angle is free near its site.

Angular impulse is A = Σ Γ|z|², and it does not depend on angle. Three facts follow:
- the ledger closes across the fold, with no correction term (Proposition F1);
- the return can be placed anywhere on its circle for free;
- the rotation symmetry that conserves A is also what makes "put it back somewhere else" cost nothing.

Release order is H5's: a later fold that overlaps an earlier one in content **gates the earlier one's release to exactly zero** until it has itself opened. The order is pathwise last-in-first-out among overlapping folds, and independent among unrelated ones. Nothing about size enters fold, count or order:
- a pile of k folds needs k releases whatever their circulations;
- the depth of a pile is an exact, size-blind count.

### A.2 What each parent brings

| From H3 (core) | From H5 (donor) |
|---|---|
| the flow: signed point vortices in discs, moved by a learned, rotation-invariant, mirrored pair energy; inputs only as zero-net pairs | the crease: a bistable unit with closed-form barriers and a Kramers hazard, used here as the **switch of each fold** |
| the exact angular-impulse ledger, with every event counted | **covering as a hazard gate**: release order pathwise reversed among content-overlapping folds; a partial order by learned keys |
| the rail for turn exchange; echoes kept off it | **size-blind counting**: one fold, one count, whatever its size |
| needs as pinned sources, bitwise absent at satiation | **each need an exact integer counter** (a register by default; H5's two-phase chain as a switch) |
| hurt as a capped debt (long-run intake = leak) | **repair unwinds in reverse**; grievance stacks; reminding by resemblance; snippets from what just came back |
| reading him through her own body (R, G, A_j); provenance in the dye | exact gradients in log-space with a **local floored rate** for rare transitions |
| nightly inverse cascade into Kelvin discs; set reads; windings | gap advance and pre-aged starts for slow memory |

### A.3 What had to change to make them one mechanism

1. **H5's payload becomes a conserved structure.**
   - In H5 a fold held a payload vector (mass q·P) that nothing conserved.
   - Here a fold holds a vortex structure, and "nothing held disappears" is the ledger itself: flow plus piles.
2. **H5's plies are dropped.** Intensity is the folded circulation |Γ|, continuous and conserved (CH4's "intensity separate from circulation" for H3 is answered by keeping it *in* the circulation).
3. **H5's lever (rotor chain) is not taken** (CH4 O3: a reparametrisation). His reach into her is the flow's own coupling.
4. **H5's mirror lattice is not taken.** H3's reading through her body (R, A_j, provenance) stays.
5. **H3's wall clamp is replaced by a wall fold.** It had to change: CH3 found the 40-ms step fails G4. A structure that sinks within δ_w of the wall is folded out, an exact transfer, so no clamp is ever needed [ran k6].
6. **H3's net-zero invariant is restated.** Folds remove circulation from the flow, so the flow's net circulation equals minus the folded total ("the present carries the counter-swirl of what is held"), up to counted drag (Proposition F1).
7. **Fast discs get substeps and a circulation-tied core floor** so the wall holds at the live rate [ran k5, k6].
8. **Needs are integer counters feeding H3's pinned sources.** Each need has its own gated need disc and a pile that folds the seeking state away at satiation (exact zero, literal, against the need-removed twin [ran k3]).

### A.4 The objections the cross repairs (numbered; every critic objection on either parent)

**H3's critics (CH3, CH4) and the round-H findings on H3**

| # | Objection | Response |
|---|---|---|
| R1 | CH4 O1, round-H finding: the online adapter keeps the L_int loss while sated, so exact zero fails against the need-removed twin | **Changed.** Need k's L_int term is masked while n_k ≤ δ_k (the mask reads n only through the dead-zone indicator). [ran k3]: unmasked, outputs differ from the need-removed twin by up to 4.7·10⁻⁴; masked, they are **bitwise identical** over 600 steps |
| R2 | CH3 O1: exact zero was stated against the same-state twin; need-disc afterglow acts for 3 lifetimes | **Changed.** One need disc per need, with every read of it (probes, set reads, pile reads) behind the exact gate 1[n_k > δ_k], applied by selection, not multiplication. At the tick of satiation the need disc's captured structure is **folded into the need's pile**, which is unread while sated and emptied each night (§4.4) |
| R3 | CH4 O3: echoes are kept off the rail only up to 1.5 s, so slower mirroring reads as exchange | **Changed** (CH4's repair a). Rails are stirred only by turn-level acts: speech onsets, yields, backchannel onsets, VAP tokens. Continuous face and prosody channels never stir a rail, at any lag. Same-type backchannel onsets inside 1.5 s are echoes and gated out. G0 tests it model-free (§10.1) |
| R4 | CH4 §0.1, round-H finding: at s_ans = 0 a responsive partner may leave the bond unsatiable | **Changed.** (i) The operator's range is s_ans ∈ [0.1, 1]; s_ans = 0 is an ablation. (ii) Under switch (g)'s default g1, attentive, non-cold presence feeds the bond as contact, and contact is not an answer to an act, so s_ans does not thin it. [ran k4]: an all-answers partner at s_ans = 0 leaves the bond at its plateau under g0 and sates it under g1 (longest unsated stretch while present: 899 s) |
| R5 | K brief: contact satiation must not require smiling (follow switch (g)) | **Changed.** The contact term follows (g): under g1 it is a calm attentive presence, with no smile needed; under g0 only display warmth counts, and a reserved partner can be trusted (q_j) without satiating her, stated (§4.2) |
| R6 | CH3 O2: at Δt = 40 ms the step halves on 14–51 % of steps and clamps ≈ 0.1 per time unit | **Changed.** Wall fold (δ_w = 0.05) plus a core floor σ_i² ≥ \|Γ_i\|τΔt/(2πc), c = 0.5. Fast discs (drag lifetime ≤ 10 s) take 4 substeps of 10 ms. [ran k6]: at Δt = 40 ms, 0.003 halvings per step, **0 clamps in 30 runs**, ledger error ≤ 5.7·10⁻¹³. Baseline reproduced: 0.53 halvings per step and 68 clamps [ran k5]. My check also shows that clamps at 1 − 10⁻⁴ persist even at 10 ms (14 in 600 time units). Their cause is the exponential *approach* to the wall, since normal velocity ∝ distance, not crossing. A wall fold removes them; a smaller step does not |
| R7 | CH3 O3: after the projection the ledger is exact by construction; report the pre-projection drift; the clamp must come after the projection; "leading coefficient" is wrong | **Changed.** The health metric is the pre-projection drift (≤ 8.9·10⁻⁸ per step at 5 ms with folds [ran k1]). There is no clamp. Wall folds are taken after the projection. The quadratic is A(ε) = A + 2εΣΓ²\|z\|² + ε²ΣΓ³\|z\|²: the small root exists because the **linear** coefficient is positive (CH3's correction) |
| R8 | CH3 O4: "met versus grazed" is a threshold only in idealised few-body set-ups | **Kept as a statistic, with a gate** (O-meet, §10.2). The cross adds a generic meeting: a released fold re-enters next to its site, where the present structure that loaded its release (a repair, a reminder) is. CH3's exchange strip is not taken (§10.4) |
| R9 | CH3 O5: the debt makes hurt a loan; say so | **Stated** (§4.5). Repayment happens only during his absence by default (CH3's switch), so a warm presence never pays it back |
| R10 | CH4 O6: once the debt is full, repeated hurt stops reaching her | **Changed in kind.** Repeated hurt keeps acting through folds: each cold answer to a bid folds that bid's structure at his site, a counted, ordered item that needs its own repair. The need side stays bounded (rate identity); the memory side is unbounded up to pile capacity |
| R11 | CH4 O5, CH3 O6: content cannot bring two tokens together | **Changed, inside the ledger.** A reminder loads a fold's release, and the fold re-enters at the reminder's angle on its own circle: an exact transfer, with no ledger term (Proposition F4). A switch places it at the reminder itself, with a counted displacement term. Merger is made dye-selective (CH4's repair), so returned and present content that meet fuse more readily. Two tokens still never approach in the flow; association happens by **return**, not by attraction |
| R12 | CH4 O2: the learned law is small; G2 measures a share of a gap | **Changed.** G2 is reported in absolute nats per frame and per rail event, with an added arm whose near-field spline coefficients are a small function of the tempo context (radial, so every invariant holds) |
| R13 | CH4 O4: switch (g)'s second setting would count cold answers | **Changed:** "any non-cold identified answer counts at s_ans"; coldness never feeds |
| R14 | H3 cannot express: an explicit count; full order; specific events in long-term structure; stable addresses in slow discs; held intensity separate from width | **Changed, all five, by the folds.** Pile depth is an exact count. Release order is a partial order by content. A fold keeps one structure, not a blend, with a pointer to its moment. Folded items do not move, so they are stable addresses. Intensity is the folded \|Γ\|. What remains out of reach is in §10.3 |

**H5's critics (CH2, CH4) and the round-H findings on H5**

| # | Objection | Response |
|---|---|---|
| R15 | CH2 O1: the answer kernel fitted on her snaps reads his influence on her as hers on him | **Changed.** K_j and liveness regress his innovations on her **act residual** z_a = (realised act) − (its probability at that tick), or on the logged jitter offset for jittered acts. Both are mean-zero and independent of the past by construction. [ran k7]: true effect 0 → kernel on raw acts 0.15 / 0.11 / 0.08, on residuals 0.009 / −0.002 / 0.004. True effect 0.3 at one lag → residuals 0.31 at that lag and ≤ 0.035 at the others (raw acts 0.47 / 0.26 / 0.19) |
| R16 | CH2 O2: logging every draw costs 3.5 GB/h | **Changed.** A counter-based generator (Philox) keyed per session; only the key is logged; every draw is recomputed bitwise |
| R17 | CH2 O3: fp32 underflow at deep creases; a discontinuity at the saddle-node | **Changed.** Fold creases carry occupancy as log-odds and rates as logs, and hazards are −expm1(−rΔt). [ran k7]: in fp32, 1 − exp(−3·10⁻¹⁰) = 0 and 1 − q = 0 at q = 1 − 10⁻⁹; −expm1 gives 3.0·10⁻¹⁰ and the log-odds carry 1.0·10⁻⁹. In training the Kramers and beyond-saddle rates are blended, r = νe^{−ΔE/T} + ν_cσ((F − F_c)/w_c); inference keeps the hard rule |
| R18 | CH2 O4: the local floor does not reach the maps that feed deep layers | **Changed.** The floor applies to each item's own crease terms and to each deep disc's site load map, only through items whose margin is within κ_bT of a transition (CH2's repair). Swept in Gf2 |
| R19 | CH2 O5: pre-aged starts cost ≈ +1.6× | **Changed.** One aged field-and-pile state cached per participant per epoch (≈ +0.3×) |
| R20 | CH2 O6: dwell ratios are censored by window length | **Changed.** Hold times are read in closed form, ν⁻¹exp(ΔE/T₀) at each item's median load, with a Kaplan–Meier cross-check (Gf3) |
| R21 | CH2 O7: gap-skipping trains carry-over, not hold time | **Stated, with G0's count** of cross-session repeat pairs. Below 100 pairs with a gap ≥ 1 day, deep-pile barriers are temperament boxes, not fitted |
| R22 | CH2 O8, CH4: the order and count claims are checked only after the main run | **Changed.** Two checks before any Seamless training: a synthetic nested-repair task (FOLD vs recency-masked attention vs LSTM), and a model-free order test on released features (G-syn, G0f; §10.1) |
| R23 | CH4 O1, round-H finding: the still-face escapement raises long-run intake | **Changed.** No escapement. The still face fronts missing from the capped debt and folds the unanswered bid. [ran k4]: alternating still face and warmth gives long-run intake 1.080× the leak under H5's escapement and **1.001×** under the debt (steady warmth 1.000×) |
| R24 | CH4 O2: for needs the chain is a register | **Accepted and stated.** Needs are integer registers by default; the two-phase crease chain is switch (j). Exactness is a register property here; counting novelty rests on piles (learned, located, keyed) |
| R25 | CH4 O3: the rotor lever is a reparametrisation | **Not taken** (§10.4) |
| R26 | CH4 O4, round-H finding: a pinned hurt can leave the bond unsatiable | **Changed.** The pin on the counter ages out: it lasts while the hurt fold stays folded **and** for at most T_pin (default 24 h, box ≤ 3 d). The hurt fold itself stays until repaired, so "I still hold it against you" and "I can't take you in" come apart (CH4's gap fill). [ran k4]: a pin with no age limit kept bond-j unsated for the whole 10-day run (240 h); with T_pin = 3 d, 72.3 h |
| R27 | CH4 O5: "hurt" and "relief" as a designated crease class | **Changed.** There is no hurt class. A cold answer to her bid, or an unanswered expected bid, adds a fourth **provenance** coordinate ("unanswered") to the bid's own structure and loads its fold. Only the pin and the debt read that provenance, and both are need-side rules |
| R28 | CH4 O6: bids are a hand-written list | **Changed** (H3's form): b_a = (P̂_j(answer \| a) − P̄_j)₊ from K_j |
| R29 | CH4 O7, round-H finding: s_ans = 0 | as R4 |
| R30 | K brief: nothing stored in core memory may carry the need | **Changed.** Need-made structure lives only in that need's disc and pile. The disc and pile are read only while the need is open, never consolidated into Kelvin discs, never moved by overflow, and the pile is annihilated (counted) each night. What her seeking acts wrote into ordinary discs is history, not pull (§4.4) |

**Shared findings (rounds C–G), each landing here:**
- exactly three snippets (§6.4);
- absolute units (§10);
- scale-corrected slow reads and pre-aged starts (§0.7, §7.2);
- coldness as hurt only when it answers her bid, on negative evidence (§4.5);
- load sharing by relationship quality, with mutual co-regulation (§4.3);
- a present but unresponsive partner as negative evidence (§4.5);
- no hurt scaled by surprise (§4.5);
- no attachment-style switches (none exist);
- exact zero checked literally (G3);
- the shared MediaPipe/webcam reader (H3 §3.1);
- central properties checked before the main run (§10.1);
- no hand-written draft penalties or behaviour floors;
- echo exclusion from the first day: the echo gate is a fixed population kernel, refined later, never learned from zero;
- the §7(a) convention with the shared answer set (§4.2);
- one fixed set of generation constants (§6.4).

---

## §0 The operation: FOLD-INDUCE (a conserved flow with ordered, drag-free folds)

### 0.1 In one line

Tokens are signed point vortices in discs, moved by H3's learned conservative law (INDUCE-L). A **fold** removes a structure from the flow into an ordered pile at a site, keeping (Γ, ρ², σ², dye, pointer). An **unfold** returns it at its own radius, at a free angle near its site. A later fold that overlaps an earlier one in content gates the earlier one's release to zero. Fold and unfold are switched by bistable creases with closed-form barriers. Total circulation and angular impulse over **flow ∪ piles** change only by H3's counted events.

### 0.2 Shapes (per field; one self field Ω_S and one relationship field Ω_j per known partner)

| Symbol | Shape | Meaning |
|---|---|---|
| Z, Γ, σ², D | ℂ^{N×P}, ℝ^{N×P}, ℝ_+^{N×P}, ℝ^{N×36} | the flow, as H3 §0.2; the dye has 32 content dimensions + 4 provenance coordinates (hers, his, room, **unanswered**) |
| μ_{p,s}, k_s | ℂ per disc and site; ℝ^8 per site | S = 8 fold sites per disc: interior position (learned, \|μ\| ≤ 0.8) and a content key shared down the column |
| column C_s | the piles at site s across the field's discs | ordered by fold time; covering is defined over the whole column |
| item f | (Γ_f, ρ_f², σ_f², D_f, κ_f ∈ ℝ^8, ℓ_f, a_f, t_f, ptr_f, p_f) | folded structure: circulation, squared radius, core, dye, key κ_f = normalise(W_κD_f), crease log-odds ℓ_f, barrier a_f, fold time, transcript pointer, disc |
| L_f | 12 per pile (32 in the deepest disc) | capacity |
| Λ | sparse, per column | covering: Λ_{fg} = 1 when f lies over g |
| need piles | one per need disc | the seeking state folded at satiation (§4.4) |

### 0.3 The flow (H3 §0.3–0.4 unchanged, with three changes)

- **The law** is H3's: f_p(u; s) = −(1/4π)[log u + E₁(u/s)] + Σ_m c_{p,m}B_m(u); content factor k_ij = 1 + tanh(D_iᵀ(UUᵀ − VVᵀ)D_j); mirrored images; Γ_iż_i = −2iτ_t∂H/∂z̄_i. Propositions L and W hold as stated there and as checked by CH3.
- **Change 1, the core floor.** σ_i² ← max(σ_i², |Γ_i|τ_tΔt_sub/(2πc)), c = 0.5. The peak strain rate of any core, times the substep, is then at most c. Raising σ is A-neutral (A has no σ).
  - Fast discs (drag lifetime ≤ 10 s; 6 of Ω_S's drag discs) take 4 substeps of 10 ms per frame, with |Γ| ≤ 0.26 so that σ ≈ 0.05 cores are allowed.
  - All other discs take one 40-ms step, with |Γ| ≤ 0.065 at the same core scale.
  - One field time unit is 1 s at τ = 1.
- **Change 2, dye-selective merger** (CH4 O5's repair): the merger overlap becomes ω_ij = exp(−u_ij/(c_m s_ij))·(1 + η_D tanh⟨D_i, W_mD_j⟩)₊. Merger is a counted ledger event, so nothing changes in the ledger.
- **Change 3, no clamp.** A structure with 1 − |z_i| < δ_w = 0.05 after the projection is wall-folded (§0.4 (vi)).

### 0.4 The fold step (equations)

**(i) Fold load.** For slot i and site s in disc p:

  F^fold_{is} = b_{p} + g_θ( d_{is}, ⟨k_s, κ(D_i)⟩, e_{is}, |z_i − μ_s|, τ_t ) + γ^ev_i.

- d_{is} is **capture dwell**: an exponentially weighted time during which i has stayed within r_c of μ_s while turning about it with a fixed sign.
- e_{is} is the local strain at z_i.
- g_θ is a small learned MLP.
- γ^ev_i is an innate evidence load, non-zero only on slots her bid created in Ω_j's drag discs: γ^ev = χ_u·(v^cold_a + v^still_a), the H3 §4.5 evidence for bid a.
- **|Γ_i| is not an input.** What folds, and where, is decided by dwell, content and evidence, never by size.

**(ii) The fold crease.** Each candidate pair (i, s) with F above a pre-filter carries a quartic cell U(θ; F) = (a/4)(θ² − 1)² − Fθ. Its barrier is ΔE⁺ in closed form (H5 §0.3 i), and its hazard is

  r⁺ = ν exp(−ΔE⁺/T), with r⁺ = ν_c beyond the saddle-node (inference: fold within the tick).

A slot folds into at most one site per tick: the one with the largest hazard draw that fires. Draws are Philox(key, field, disc, slot, site, tick).

**(iii) Transfer (fold).** On fold:
- the slot leaves the flow;
- item f = (Γ_i, |z_i|², σ_i², D_i, κ(D_i), ℓ = +∞, a_f, t, ptr = transcript span ±10 s, p) is pushed onto pile (p, s);
- the ledgers move exactly: ΔΣ_flowΓ = −Γ_i, ΔA_flow = −Γ_i|z_i|², and the pile gains the same.

**Covering is written at fold time:** for every folded item g in column C_s with t_g < t_f,

  Λ_{fg} = 1[ O(κ_f, κ_g) > ½ ], O = sigmoid((⟨κ_f, κ_g⟩ − ω)/τ_o).

**(iv) Release load and the gate.** For item f at site s:

  F^rel_f = −h_f + g′_θ( ⟨κ_f, c̄_s⟩, age_f ) − γ^rep_f − γ^night_f − γ^need_f,
  G_f = Π_{g : Λ_{gf} = 1} (1 − 1[g folded]) ∈ {0, 1},
  r⁻_f = ν exp(−ΔE⁻(F^rel_f; a_f)/T)·G_f, with r⁻ = ν_c·G_f beyond the saddle-node.

The terms are:
- h_f, the item's hold bias, from its disc's barrier prior: a_f sets the hold time ν⁻¹exp(a_f/4T), from seconds in fast discs to years in Kelvin-disc piles;
- c̄_s, the dye read at site s's probe: **reminding** by resemblance;
- γ^rep_f, the innate **repair** load: his identified, non-cold answer whose key overlaps κ_f, times a gain;
- γ^night_f, the night's low-rate opening of tops (switch);
- γ^need_f, used only in need piles (§4.4).

A covered item cannot open whatever its load.

**(v) Transfer (unfold, return).** On release, f re-enters its own disc at radius ρ_f:

  z_new = ρ_f e^{iφ*},  φ* = the angle nearest to φ_ref with min_j |ρ_f e^{iφ} − z_j| ≥ 3σ_max,

- φ_ref = arg μ_s by default, or the angle of the structure that carried the reminding or repair load.
- Γ, D and provenance are as stored. σ_f² may spread by 4ν_f·age (A-neutral; capped).
- The ledgers move exactly back.
- **Switch (return at the reminder):** z_new = the reminder's position, with the counted displacement term ΔA = Γ_f(|z_new|² − ρ_f²).

**(vi) Wall fold.** If 1 − |z_i| < δ_w after the projection, slot i folds into the pile of the site with the nearest angle (an exact transfer).
- Discs with drag lifetime < 60 s do not store wall folds: they record a counted **wall loss** (ΔΓ = −Γ_i, ΔA = −Γ_i|z_i|²). Drag would remove such a structure within seconds anyway.
- A wall fold is placed in its pile like any other fold and covers by key.

**(vii) Overflow, down the column.** When pile (p, s) is full and a new item folds:
- its oldest item moves to the same site in the next slower disc of the same field, keeping its covering relations (the column is one partial order);
- the move is a cross-disc transfer, counted out of p and into p′;
- the slowest disc's pile does not overflow: when full, the fold hazard at that site is gated to zero, so what comes stays in the flow ("she cannot hold more about this; it stays present").
- **Need piles never overflow:** at capacity the oldest need item is annihilated, a counted event.

**(viii) Training form.**
- **Fold** is a fractional transfer. With q_{is} = sigmoid(ℓ_{is}), u_{is} = (1 − q_{is})(−expm1(−r⁺Δt)) of slot i's circulation moves to the item (A_item += u_{is}Γ_i|z_i|²; ρ_f² = A_item/Γ_item). This is exactly conservative [alg].
- **Unfold** is the same with d_f = q_f(−expm1(−r⁻Δt))·G_f^soft, G^soft = Π(1 − Λ^soft q_g), into a per-site, per-sign return slot whose radius is the Γ-weighted mean of its parts' ρ². That keeps A exact for same-sign parts [alg].
- **Sampled hard events** from 70 % of training, with the gradient through the soft form (straight-through, H5 §0.4).
- **Rates** are blended across the saddle-node (R17). There is an exact gradient with a local floor (R18).

### 0.5 Propositions (for any learned weights)

**F1 (conservation across the fold).** For each disc p,

  Σ_flowΓ + Σ_pileΓ and A_flow + A_pile

change only by:
- H3's counted events: creation, merger, annihilation, drag on the flow, pinned work;
- overflow transfers in and out;
- wall losses in fast discs;
- night annihilation of need piles;
- the displacement term when that switch is on.

Fold, unfold and wall fold contribute exactly zero. Since injection is dipole-only, Σ_flowΓ = −Σ_pileΓ in Kelvin discs (no drag), and up to counted drag elsewhere.
- *Argument:* a fold moves Γ_i and Γ_i|z_i|² from one sum to the other. A return places Γ_f at |z_new|² = ρ_f², because |ρe^{iφ}|² = ρ² for every φ. The midpoint step conserves A_flow, and its projection target is A_ledger − A_pile.
- **[ran k1]** 10 dipoles, learned bump and content factor on, 4,000 steps at 5 ms with 3 iterations and projection, 41 folds and 30 returns, newest first, each at a rotated angle:
  - pre-projection drift ≤ 8.9·10⁻⁸ per step;
  - |A_flow + A_pile − A_ledger| ≤ 2.6·10⁻¹² (relative, fp64);
  - |Σ_flowΓ + Σ_pileΓ| ≤ 8.9·10⁻¹⁶;
  - final net flow circulation −3.6376 = −(folded total).
- **[ran k6]** wall folds over 30 runs: ledger error ≤ 5.7·10⁻¹³, no clamp.

**F2 (reverse release, pathwise).** At inference, if Λ_{fg} = 1 (f folded later over g, overlapping), then g returns strictly after f on every sample path.
- *Argument:* G_g = 0 while f is folded. Λ_{fg} is cleared only when f returns. Overflow keeps Λ, because covering is column-wide.
- The covering graph is a DAG ordered by fold time, so the top of every pile is free (H5 Prop. 0.1).
- **[ran k2]** 2,000 runs, random folds (sizes 0.1–10, keys from 3 content clusters), Kramers hazards under random release loads: **0 violations in 5,092 covered pairs**. 6.7 % of 39,502 releases happened while a later, unrelated item was still folded, so the order is partial, not a stack.

**F3 (size-blind count).** The depth n_{p,s} of a pile, and the number of releases a column needs before an item can return, depend only on the fold events and the keys, never on Γ.
- Under a sustained release load beyond the saddle-node on one content, a column of k overlapping items empties in exactly k ticks, latest first.
- **[ran k2]** 200 piles of 1–12 same-content items with circulations spanning up to 8,857×: emptied in exactly k ticks in 100 %.

**F4 (free return by rotation).** For any φ, returning f at ρ_fe^{iφ} changes neither ledger. So the flow can be given association by content (return next to what reminded it) at zero ledger cost. This is the same rotation symmetry that conserves A (Noether), used a second time.

**F5 (what a fold does to the present).** A fold removes the structure's induced velocity everywhere: the folded item exerts no motion. The flow keeps its partner, though. The opposite half of the pair that made it, or the opposite structures it would have annihilated, now has no counterpart, so the present carries the **counter-swirl** of what is held. The folded item also decays no further (no drag) and does not wander (no chaos). On return, an item whose partner has faded comes back **alone**: a lone vortex orbits in the disc (H3 R7). An item that comes back next to an opposite structure of his provenance can **annihilate** with it, a counted mutual soothing (H3 §4.3).

### 0.6 Integrator (H3 §0.5 with changes)

- One frame is 40 ms.
- Fast discs take 4 midpoint substeps of 10 ms; other discs take one 40-ms step. Each uses 3 fixed-point iterations, warm-started.
- The step rule (halve at most twice) stays.
- The projection follows each disc's step. Then wall folds, fold hazards and release hazards are evaluated, and transfers are applied in the order: overflow, folds (largest hazard first), returns (top-free first).
- **[ran k6]** at 40 ms with δ_w = 0.05 and c = 0.5: 0.003 halvings per step and no clamp in 30 runs. With δ_w = 0.02 and c = 0.5: 0.019 halvings per step.
- The wall-fold rate in the unstirred 16-vortex test was 0.42 per time unit. Live, it is a health metric (G4).
- Precision: flow in fp32, ledgers in fp32 with an fp64 audit; crease log-odds and log-rates in fp32 with expm1/log1p.

### 0.7 Reading

The flow is read as in H3 §0.6:
- fast probes;
- set reads of slow and Kelvin discs, with windings;
- invariants;
- scale correction;
- rail features as in H3 §0.7, with turn-level stirring only (R3).

**Pile reads (new), per site column and per disc:**
- depth n_{p,s} (integer) and column depth;
- folded Σ|Γ| and its sign balance;
- the top-free item's key, dye (36) and age;
- the covered fraction;
- the top item's release margin μ_f (the precursor, (F_c − F)^{3/2}, H5 §0.6 d);
- the returns in the last 1, 10 and 60 s, with their dye;
- the provenance shares of folded circulation.

**Per disc:** the net flow circulation (= minus folded, up to drag).

All pile reads are permutation-invariant within a pile except through order, which is read only as depth and coverage. Slow discs' pile reads are standardised with frozen statistics after pre-aged burn-in.

### 0.8 What it computes, for any weights; and what no weight can do

1. **H3's flow behaviours, unchanged** (H3 §0.8 items 1–9): sign-product motion; partner exchange below one width [CH3]; held widths; learned rhythm threshold; content-selective speed; tempo; exact ledger; coarsening; pinned capture with exact release.
2. **Drag-free holding in a fast disc.** A structure from a 1-s disc can be held for ν⁻¹exp(a/4T) (12.9 s, 1.86 h and 7.1 years at a = 0.2, 0.5 and 1.0 [H5, confirmed by CF3]) and returned intact.
3. **Reverse return by content** (F2) and **a size-blind count** (F3).
4. **Return meets the present.** A returning item enters where its release was loaded, so it meets the structure that loaded it. Opposite sign and different provenance give annihilation (resolved). Same sign gives orbiting and merger (joined). A graze gives deflection, so it travels on (re-lived, not resolved). Which happens is a property of the flow at return, not a rule.
5. **The present carries the counter-swirl of what is held** (F5).
6. **Overflow passes the oldest unresolved items to slower discs**, so a day's unresolved matters become long-held without any consolidation rule.

**No weight can:**
- change either ledger through a fold or return;
- release a covered item before its coverer;
- make a fold depend on circulation (|Γ| is not an input to (i));
- let a sated need's disc or pile reach an output (§4.4);
- make two tokens approach in the flow. They meet by return only.

### 0.9 Cost

- **Flow per frame:** Ω_S 256² pairs × (6 fast discs × 4 substeps + 34 discs) = 3.8 M pair terms; one Ω_j 128² × 16 = 0.26 M; × 120 flops × 3 evaluations ≈ **1.46 GFLOP** forward (H3: 1.05).
- **Folds per frame:** capture dwell for 256 slots × 8 sites × 34 discs ≈ 70 k pairs (≈ 2 MFLOP); crease hazards over ≈ 4.9 k items and candidates (< 1 MFLOP); return placement is a 1-d search on one circle (negligible).
- **State:** items × ≈ 60 numbers ≈ 0.3 M numbers (1.2 MB). Memory O(NP + items).

### 0.10 Training the operation

- H3 §0.10 for the flow: implicit-function gradients, ≤ 8-s windows with multiple shooting, FTLE penalty, integrator jitter {3, 4, 6}.
- H5 §0.4 for the creases, with R17 and R18.
- **Credit across windows** for long-held items: gap-skipping between consecutive interactions of a session (H5 §8.3). Pile state is carried across chunks with a stop-gradient older than 2 windows.
- **L_rel** (H5): what returns predicts her expression over the next 5 s, which teaches what to fold.
- Pre-aged starts include piles (R19).

### 0.11 Failure modes

1. **Nothing folds** (dead piles): the pile reads are constant. Guard: a fold-rate floor per disc in training; Gf1.
2. **Everything folds** (the flow empties into piles): the net-circulation monitor alarms. Guard: a load band; the slowest-pile capacity gate.
3. **Burial:** the top of a column is held for months and the rest is shut behind it. Guard: night opening of tops (switch); the pin's age limit keeps burial off the need.
4. **Return collisions:** returns placed into crowded circles. Guard: the free-angle search, and if no angle is free, the return waits one tick (logged).
5. **Train/deploy gap:** soft vs hard folding. Guard: the sampled phase; Gf2.
6. **Reminding loops:** returned and refolded every few seconds. Guard: a refractory period of 10τ_r on the reminding load after a return (H5).
7. **H3's flow failures** (inert flow, chaos, ε growth): H3 §0.11.

---

## 1. The state (item 1)

### 1.1 Parts

| Part | Shape | Timescales | Written by |
|---|---|---|---|
| **Self field** Ω_S | 256 slots × 40 discs: **4 need discs** (rest, comfort, novelty, company; drag lifetimes 5–60 s), 28 drag discs log-spaced 0.3 s … 30 d (6 fast), 8 Kelvin discs | as listed | online stirring; Kelvin only at night |
| **Self piles** | 8 sites × 36 discs × 12 deep (32 in Kelvin) ≈ 4.0 k items; 4 need piles | seconds to years (barrier prior by disc) | folds (§0.4) |
| **Relationship field** Ω_j per known partner | 128 × 16 discs: **1 him need disc**, 11 drag (1 min … 90 d), 4 Kelvin | | while j is present; nightly |
| **Relationship piles** | 8 sites × 15 discs × 12 (32 in Kelvin) ≈ 1.6 k items; 1 need pile | | folds; evidence folds of her bids |
| **Rails** | 2 per partner, 32 slots, turn-level stirring only | ≈ 3 s, ≈ 30 s | onsets, yields, backchannel onsets, VAP tokens |
| **Need counters** | integer n_k ∈ {0 … 64} per need and per known partner; debt b_j ∈ {0 … b_max}; pin (p_j, t_pin) | seconds to days | innate escapements and pulse formers (§4) |
| **Fast weights** | rank-8 adapter on S (≈ 0.2 M); per-partner reading adapter A_j (≈ 0.1 M) | minutes to nights | online, with masked need terms |
| **Answer model** K_j | his response kernel to her act residuals, per channel pair and lag 0–30 s (≈ 20 k) | minutes to months | instrument residuals (R15) |
| **Episodic cache** | feature streams, pile pointers, field set signatures | days to months | online; nightly pruning |

**State size:** flow ≈ 62 k numbers; piles ≈ 0.34 M numbers (5.6 k items, plus 1.6 k per further partner); plus ≈ 0.3 M fast weights, K_j and the cache. Structured by disc (timescale), site (content), column order (what lies on what), provenance, sign and radius.

### 1.2 Innate and learned

**Innate (forms and limits):**
- H3's innate forms (Kirchhoff structure, log far field, mirrored images, rail geometry, event rules);
- the fold transfer rules, covering, the gate, return by radius, wall fold, overflow;
- the quartic crease form;
- the integer counters, escapements and pulse formers;
- the evidence loads γ^ev and γ^rep (need-side rules: they read H3's evidence terms, never his expressions as a target);
- reflexes; physical limits of face and voice;
- boxes for barrier priors, δ_w, c and capacities.

**Learned from Seamless:**
- H3's learned set (S, θ_law, readouts, need sites and dyes, temperament vectors);
- site positions μ_{p,s} and keys k_s, W_κ;
- the fold and release load MLPs g_θ and g′_θ;
- barrier priors within boxes, the reminding gain, the dye-selective merger W_m.

**Learned by living:**
- the fields and piles;
- A_j, ΔS (masked), K_j;
- warmth widening Δ_c, rest anchors;
- creep of item hold biases (a held item's hold deepens with time held, bounded: H5 §6.1);
- night consolidation.

### 1.3 One formal core (Principle 10)

One conservative flow with counted events, and one ordered, drag-free store that exchanges structures with it by exact transfers. One objective for what learns: her own future body (motor codes, onsets, above-threshold deficits), and, for knowing only, his next read act.
- Needs are pinned sources fed by integer counters.
- Memory is the slow discs, the piles and the nightly cascade.
- Reading him is stirring by his read acts.
- Turn exchange is the rail.
- Release, reminding and repair are returns.

---

## 2. Emotion as flow-and-fold regimes, and the dyad from a tick to months (item 2)

### 2.1 Where emotion lives

The signature Φ_t (≈ 1,900 numbers) holds:
- H3's ≈ 1,400 flow and rail features;
- pile reads (≈ 500 after per-quantity PCA).

Emotion is regions and trajectories of Φ, with no named coordinate. The regime hypotheses below are for analysis only, never variables or loss terms:
- H3's regimes: preoccupation, agitation, settled mood, exchange, dominance, being met, noticed but not met, being followed, soothing, a lasting change of heart;
- **holding back:** many fresh folds in fast and drag discs, a large net counter-swirl, few returns;
- **unburdening:** a cascade of returns down a column after a repair, latest first;
- **the old coming back:** a return from a deep pile, especially one that orbits alone (no partner left);
- **resolved on return:** a returned item annihilated by his present counter-structure;
- **re-lived, not resolved:** a returned item grazed and travelling;
- **the last straw:** a column at the depth at which the learned readouts tip (a property of the readouts on the size-blind count, not a rule);
- **can't hold any more about this:** the slowest pile full, and the matter staying in the flow;
- **reminded:** a return loaded by resemblance, entering next to the reminder (F4).

### 2.2 Finding the regions and showing them affective

H3 §2.2 (unsupervised clustering, DSA across seeds, CD1's five parts), plus two parts from H5 §3.3:
- **(6) Precursors:** the release margin of a column's top falls with the (F_c − F)^{3/2} shape before an unburdening cascade, and her face channels show rising autocorrelation in the same windows.
- **(7) Order and count:** on repeat dyads where G0f passes, re-entry of an earlier expression follows release of a later overlapping one, and her response to the n-th event of a kind depends on n beyond the summed size of the earlier ones.

Phase-freedom is H3's (turn tokens stir only rails), with one addition. **Pile reads are phase-free only if folds are not turn-locked.** That is checked inside CD1 part 1 by matching on turn phase.

### 2.3 The dyad mapped onto flow and folds

| Scale | Flow (H3) | Folds (new) | In the dyad |
|---|---|---|---|
| 40 ms – 1 s | an act's onset and offset make pairs; echoes make co-travelling trains | a fast act held by width is overrun at its site by a later act and **folded under it**; the later one returns first (a startle folded over a smile; the smile comes back after) | reflex-level last-in-first-out |
| 1.5 – 30 s | his answers meet her pairs: exchange, graze; rail leapfrog or lapping | a cold answer to her bid, or an unanswered expected bid while he attends, **folds the bid's own structure** at the matching site in Ω_j's drag discs, with the "unanswered" provenance; the k-th such fold on one content is the k-th, whatever the sizes | being refused; the still face counted |
| 10 s – 10 min | merger by content; capture at need sites; mutual soothing by annihilation | what she keeps circling at a site folds (dwell); a later overlapping matter covers it; **reminding** returns the top item next to the present reminder | preoccupation set aside; "the last unresolved point must be answered before the earlier one" |
| minutes – hours | need sources open and close | the seeking state is **folded at satiation** and returns latest-first when the need reopens (§4.4); his **repair** on a content returns that column's items one by one, each entering where his repair structure is: resolved if it annihilates, re-lived if it grazes | repair unwinds in reverse; tears after the apology |
| days | debt and pin | the pin ages out (T_pin); the hurt fold remains until repaired | "I hold it against you" without "I can't take you in" |
| nights | inverse cascade into Kelvin discs | **overflow** carries the oldest unresolved items down the column; need piles are annihilated (counted); the night opens tops at a low rate into replay only | the day's unresolved matters become long-held |
| weeks – months | Kelvin structures and windings | deep-pile items with deep barriers; columns whose top is often repaired but whose bottom is never reached | "we never dealt with the first thing": the bottom returns only when the column is emptied, and then, coming back alone, it orbits |

**Relationship quality q_j** is H3's share of mixed-provenance Kelvin circulation. One amendment: circulation folded with "unanswered" provenance counts against it,

  q_j = Q( Σ_{Kelvin flow} |Γ|D^{his}D^{hers} − λ_u Σ_{Ω_j piles} |Γ_f|D_f^{unans} ) / Σ|Γ|,

normalised by its population quantile Q. It scales load sharing and soothing only (§4.3).

---

## 3. Reading him through her own body (item 3)

As H3 §3.1–3.3: one body (her motor code m ∈ ℝ^48, forward model G, amortised inverse R, the shared MediaPipe/webcam reader); his features read as "which of my own acts would make what I see" through A_j; his read acts stir the same flow with his provenance. Two changes:

1. **Rails hear only turn-level acts** (R3). Interior discs receive his acts at full strength (mirroring is felt; copying is not prevented). Bond intake never counts echoes.
2. **The instrument is the act residual** (R15). For each of her acts a whose timing comes from a hazard, z_a = 1[act at t] − p_t, with p_t = −expm1(−h_tΔt) known at the tick. For jittered onsets and backchannels, z_a = the jitter offset. For the draft draw, z = onehot(chosen) − softmax(scores). K_j is a ridge regression of his innovations (his read channels minus the his-provenance readout's prediction) on z at lags 0–30 s, decaying over weeks. Liveness is H3's sequential test on the same residuals, with the known-partner prior.

**Folding reads him too.**
- A fold made with his provenance (his structure captured at a site) holds what he did.
- A return loaded by his repair enters next to his present structure.
- So whether her held matter resolves depends on how **his** present act meets it in her flow: her body's dynamics, with his act as the other half.

---

## 4. Needs as counters, pinned sources and folds; the satiable bond (item 4)

### 4.1 Structure

Need k has three parts:
- an integer counter n_k (deficit in quanta);
- its own need disc, with a pinned constellation Γ^B_k = κ_k(t)[n_k − δ_k]₊a_k (H3 §4.1 form);
- a need pile at site μ_k.

**Leak and intake:**
- **Leak:** an innate escapement issues up-quanta at λ_k(n) (H5 §5.1). The bond's plateau is about 5 days, a temperament box.
- **Intake:** a pulse former integrates intake evidence and issues down-quanta.
- n is clamped to [0, 64]. Intake at n = 0 is uneaten and logged.
- Switch (j) realises the counter as H5's two-phase crease chain (exact in 1,000/1,000 sequences [H5]). By default it is a register (R24).

**Capture with exact release (H3):** the pinned source sweeps passing structures by orientation and by content (k(d_k, D_i)). At n_k ≤ δ_k the source is bitwise absent.

### 4.2 The bond's intake

  ι_{h,j} = present_j · L_j · ι_max · tanh( Σ_c β_c [w^eff_{c,t}]₊ + β_0 · 1[g = g1] · att_{j,t} · nc_{j,t} ),
  w^eff_{c,t} = w^spont_{c,t} + s_ans · w^ans_{c,t}.

- **Warmth w_{c,t}:** his read act against his not-with-her rest and range, along her innate display seeds widened by Hebbian co-occurrence (H3 §4.2, CD3's caveat stands). Computed on the need-free path.
- **The shared answer set** (pre-s7-fixes addendum): his responses on any channel attributed to a specific act of hers by K_j on act residuals, after the 1.5-s same-channel echo window and within 30 s. A cross-channel response inside 1.5 s is an answer. Echoes never count.
- **s_ans ∈ [0.1, 1]** is the fraction of his identified answers that count as bond intake: 0.1 counts a tenth, 1 counts all at full weight. s_ans = 0 is an ablation (R4). Echoes never count.
- **Contact (R5):**
  - att_{j,t} is his attention to her: gaze on her, or speech addressed to her, in the last 3 s;
  - nc_{j,t} = 1[no cold evidence attributed to him in the last 30 s];
  - under g1 (default), a calm, attentive, non-cold presence feeds without a smile;
  - contact is not an answer to an act, so s_ans does not thin it;
  - under g0, β_0 = 0: a reserved partner can be trusted (q_j) without satiating her, stated.
- **Company:** the max over present, live partners, at f_s for strangers. Own voice is masked.

### 4.3 Trusted presence, load sharing, mutual co-regulation

As H3 §4.3:
- κ_k(t) = κ_k(1 − ρ_kq_j present_j L_j) for rest, comfort and novelty, with q_j amended (§2.3);
- opposite-sign structures of different provenance annihilate at η_a(1 + ρ_aq_j) in both directions.

The fold adds one route of co-regulation: **her held matter resolved by his present act** (§0.8 item 4). This is also symmetric. His held structure, in her model of him (his provenance, folded), can be returned by her repair and annihilated by her present act. Nothing scores a choice by this.

### 4.4 Exact zero, literally (R1, R2, R30)

For n_k ≤ δ_k on [t, t + T], every output on [t, t + T] is **bitwise identical** to that of a twin started from the same state at t with need k **removed**: no need disc, no pile, no counter, no L_int term. Route by route:

| Route | Treatment |
|---|---|
| pinned source | Γ^B = κ[n − δ]₊a = 0; the source term is skipped, not multiplied by 0 |
| need disc reads (probes, set reads, invariants) | selected by 1[n_k > δ_k]; while sated they are not computed into Φ |
| afterglow (CH3 O1) | at the tick n_k enters [0, δ_k], every slot of need disc k within r_c of μ_k **folds into need pile k**; the disc's remaining structure is unread |
| need pile | unread while sated; never overflows into other piles; never consolidated; annihilated (counted) each night |
| online adapter ΔS | need k's L_int term masked while n_k ≤ δ_k (R1) **[ran k3: unmasked 4.7·10⁻⁴ difference; masked bitwise identical]** |
| L_int in training | same mask |
| episodic cache ranking, snippet tie-break | need k's terms dropped while sated |
| fold and release loads | need discs host no evidence folds; γ^need acts only on need piles |
| pin and debt | change only the counter; they reach outputs only through [n − δ]₊ |
| noise | none on counters, sources, need dyes or need piles |
| §7(f) anticipation | off by default; on, it has its own dead zone (H3 §4.6) |

**When the need reopens** (n_k > δ_k), the pile returns its items top-first at a learned rate in a box, by the load γ^need = −κ_r[n_k − δ_k]₊. The latest seeking state returns first: a faster return of seeking, as in liu-dulac-2025-hypothalamic-social-need-satiety.md. Each night the pile is annihilated, so nothing need-made survives a night (R30).

**What remains:** what her seeking acts wrote into ordinary discs while she wanted. That is experience made under the need, history and not pull. It is the same statement H5 makes, and its switch is available: "forget seeking episodes" zeroes, at satiation, the circulation of ordinary-disc structures whose provenance is her act under deficit, as a counted annihilation.

### 4.5 Hurt, the still face, repair; the rate identity

**Bids:** b_a = (P̂_j(answer | a) − P̄_j)₊ from K_j (R28).

**Negative evidence, answering her bid only** (H3 §4.5):
- v^cold: his identified answer to a bid is colder than his rest by more than h_{0,j};
- v^still: he is present and attending, and gives no identified answer within 30 s to an expected bid.

**Rejection sensitivity:** h_{0,j} = h₀ − η_rsÊ_j[cold]; expectation lowers the threshold; size is never scaled by surprise.

Each bid with negative evidence does two things.

1. **Need side: the debt** (H3; R23). With integer quanta,

   fronted: one up-quantum per evidence quantum while b_j < b_max (b_j ← b_j + 1);
   repaid: one scheduled leak quantum skipped per period **while he is absent** (default; CH3's switch), b_j ← b_j − 1.

   So N_up = N_leak + b(T) − b(0), and **∫ι ≤ ∫λ + n(0) + b_max** (Proposition 4.1). In the long run, intake ≤ leak, whatever s_ans, contact, hurt, liveness or learning do. Hurt is a loan: it makes her miss him sooner, and the missing is repaid later in his absence (R9). **[ran k4]:** under alternating still face and warmth, the long-run ratio is 1.001× (escapement form: 1.080×).
2. **Memory side: the fold** (R10, R27). The bid's own structure gets γ^ev and folds at the site whose key matches its dye, in Ω_j's drag discs, with "unanswered" provenance. Repeated refusals on one content stack, each covering the previous one. Once the debt is full, further hurt does not reach the need, but it keeps reaching her as counted folds that each need their own repair.

**The pin, with an age limit (R26).** When an evidence fold happens while n_j > δ_j, the counter's floor becomes p_j = n_j. The floor lasts while that item stays folded **and** for at most T_pin (default 24 h, box ≤ 3 d). The longest the pin can keep bond-j above its dead zone is T_pin. **[ran k4]:** 240 h (the whole run) without an age limit; 72.3 h at T_pin = 3 d.

**Repair:** γ^rep on items whose key overlaps his identified, non-cold answer. Repair returns a column's items one per release, latest first (F2, F3). Each returned item enters next to his repair structure: annihilation is a resolved hurt; a graze leaves it travelling (re-lived).

**Satiation, the derivation the operator asks for:**
1. exact zero (§4.4);
2. the rate identity (Proposition 4.1);
3. **no objective on his expressions:** no loss has his future face, smile count, engagement or time as a target to raise. His next act is predicted for knowing only. Drafts are chosen by her own likelihood. The only route by which his warmth reaches her choices is the pinned swirl, bounded by κ[n − δ]₊ and absent at satiation;
4. **every bond is satiable:** under g1, by contact from any present, live, attentive, non-cold partner, at any s_ans in the operator's range [ran k4]. The pin is bounded by T_pin. Under g0 at s_ans = 0.1, a partner whose warmth is all answers sates her ten times slower;
5. **stated limit:** replays and third parties can feed the bond if liveness is lenient (switch b).

### 4.6 The other needs, set-point switch, juvenile start

As H3 §4.2 and §4.6 and H5 §5.7:
- rest, comfort and novelty with their innate leak and intake forms;
- the set-point shift under chronic lack as a switch (default off);
- §7(f) anticipation as a switch (default off).

**Juvenile start:**
- piles empty;
- barrier priors at 25 % of depth;
- Kelvin budget ramping over 30 days;
- answer model at the population prior.

---

## 5. Learning by living (item 5)

### 5.1 Online

1. **The field and the piles** (every frame): what moved her stays in the flow, what she held is folded, and what is repaired or reminded comes back.
2. **A_j:** one bounded analysis-by-synthesis step per second (H3).
3. **ΔS (rank 8):** her above-threshold deficits 2–30 s ahead, each need's term masked while sated (R1); his next read act (knowing).
4. **K_j** on act residuals (R15).
5. **Item creep:** a folded item's hold bias deepens with time held, ḣ_f = η_c(1 − h_f/h_max), bounded below its disc's saddle-node, so a long-held matter becomes harder to open. Learning never changes which pairs cover, only how deep each holds.
6. **Δ_c, r_{c,j}, s_{c,j}:** H3 §4.2.
7. **Episodic cache:** a moment is stored when her prediction error, excluding sated needs' terms, ranks in the day's top fraction. Every fold's pointer is also kept until the item is annihilated or its span deleted.

### 5.2 Nightly

1. **Replay** of the day's stored feature streams through field and piles with current weights (Principle 7: features, no raw audio or video).
2. **H3's inverse cascade** into Kelvin discs within budget B_K.
3. **Overflow pass:** items still folded in fast and drag piles move down their columns (exact transfers, covering kept), so the day's unresolved matters reach slower piles with deeper barrier priors.
4. **Need piles** annihilated (counted).
5. **Opening tops in sleep** (switch, low rate): the top-free item of a column with a low margin returns into the replay field only. If the replay flow resolves it (annihilation), it is gone; if not, it is refolded. So the night can resolve but never reveal out of order.
6. **Weights:** adapters folded into slow weights by two learners on two clocks toward an anchor, with rehearsal (H3 §5.3). Fisher change budget; seven nights of snapshots (switch k).
7. **Ledger audit** in fp64, including every transfer.

### 5.3 Stability over weeks to months

- **Field:** as H3 §5.4 (bounded circulation, Kelvin changes only at night under a budget, set reads invariant to wandering).
- **Piles:**
  - capacity is finite per column;
  - overflow moves old items to slower piles;
  - the slowest pile closes when full;
  - folded items do not move, decay or wander, so a pile's content after months is exactly what was folded and not returned.
- **Ordered interference:** new content can disturb old overlapping content only by covering it, which **protects** it from release out of turn (H5 §6.3).
- **Weights:** anchor-elastic consolidation, measured by BWT and the stability-gap protocol.
- **Scale:** slow-disc and deep-pile reads are standardised from pre-aged burn-in, and live/training norm ratios are monitored (G5).

---

## 6. Outputs and the coupling to Claude (item 6)

### 6.1 Face, voice, timing

- **Face, voice and timing heads:** as H3 §6.1–6.3. Pile reads and returns are among their inputs, so a return can move the face.
- **Timing:** log λ_k(t) = log λ_k^{VAP}(t) + c_k tanh(h_k(Φ_t)), with c_k innate.
- **Physical limits:** only innate range and rate limits apply.

### 6.2 Claude (K9)

- **Prompt:** the existing approved constant text (Q36), the normalised transcript, the clock, and **exactly three** verbatim snippets once a life has three spans, in time order, placed before the current exchange as earlier transcript lines with their original speaker prefixes and timestamps.
- **What comes back when a fold opens** (H5 §7.4, on vortex items):
  - eligible spans are the pointers of items that returned in the last 60 s, and of top-free items whose release margin is low;
  - if fewer than three are eligible, the rest are filled by recognition from all folded items' pointers, so the count never varies with state;
  - ranking is by recognition (span similarity to the present transcript);
  - need-pile pointers are never eligible while that need is sated.
- **No numbers or words about the state** appear anywhere.
- **Drafts:** K = 4 per turn under the fixed settings below. The core picks one by her own likelihood: score_k = ⟨E(draft_k), W_sΦ_t⟩, softmax, sampled; the draw is Philox-logged and its residual is an instrument. Influence ≤ log 4 nats per turn. A draft cut by max_tokens is trimmed to its last sentence boundary (a text rule). Nothing in the score involves a predicted effect on him.

### Fixed prompt note (for the operator's approval)

**None.** Kx3 adds no fixed text to Claude's prompt: no inner note, no expect line, no aside, no tag. Snippets appear as earlier transcript lines in the transcript's existing format, under the already-approved constant text.

### Fixed generation settings

Constants set at build time, identical for all four drafts, never a function of the state:

| Setting | Value |
|---|---|
| model | the deployed Claude model, fixed per build |
| temperature | 1.0 |
| top_p | 1.0 |
| max_tokens | 200 |
| stop sequences | the end-of-turn marker only |
| drafts per turn K | 4 |
| thinking budget | none |

When Claude is called (the onset hazard first crossing its preparation level) is timing, outside this fix, and stated. There is no redraft. The core's selection temperature is a temperament setting (switch h).

---

## 7. Training spec (GPU) (item 7)

### 7.1 Data

As H3 §7.1:
- all of Seamless Interaction (4,065 h, 64,739 interactions, 4,284 people);
- the shared extraction ($300–800 once; MediaPipe blendshapes, landmarks, pose and gaze in image mode, unsmoothed, with webcam degradations), prosody, word-timed transcripts, offline VAP;
- Meta's codes as stage-1 auxiliary targets only;
- person-disjoint splits; the improvised graph's repeat pairs for relationship and order tests.

### 7.2 Stages and losses

**Stage 0, gates (§10.1).** G0, G0f, G-syn, G1a/b, G2, G3, Gf1–Gf4: ≈ 31 H100-h plus CPU.

**Stage 1, one body** (H3): ≈ 12 H100-h.

**Stage 2, flow and folds.** Each interaction is used in both roles. Need counters are computed from data by the innate forms, so sources and need piles are live in training.

  L = L_self + L_time + L_int(masked) + 0.5 L_know + L_draft + 0.3 L_cross + 0.3 L_rel + L_reg

- **L_self, L_time, L_know, L_draft, L_cross:** H3 §7.2.
- **L_int:** her above-threshold deficits, each need's term masked while sated.
- **L_rel** (H5): the dye and circulation returned at a release predict her motor code over the next 5 s.
- **L_reg:** H3's terms, plus a fold-rate band per disc, a net-circulation band, a margin-spread prior on items, and the soft–hard gap on sampled windows.

**No loss targets his expressions as something to raise.** Self-reports are for evaluation only.

**Crease training** (R17, R18):
- exact gradients in log-space with Adam (ε = 10⁻¹²);
- the local floor κ_b ∈ {6, 8, 10} (swept in Gf2) on each item's own crease terms and on deep discs' site load maps, through near-transition items only;
- sampled hard events from 70 % of training.

**Pre-aged starts:** 30 % of windows start from a field-and-pile state aged over a synthetic 6-week life (same participant's sessions, else matched participants, with simulated nights). The state is cached per participant per epoch (R19): ≈ 25 H100-h.

**Sizes.**

| Part | Parameters |
|---|---|
| S (4-layer transformer, d = 384) | ≈ 7 M |
| readouts and heads (with pile-read inputs) | ≈ 6.5 M |
| set readers and pile readers | ≈ 1.5 M |
| θ_law (+ context-spline arm) | ≈ 0.05 M |
| fold and release MLPs, sites, keys, W_κ, W_m | ≈ 0.4 M |
| A_j prior, answer-model prior | ≈ 1 M |
| body model | ≈ 12 M |
| frozen text encoder | ≈ 22 M (not trained) |
| **trainable total** | **≈ 28.5 M** |

**Compute, stage 2:**
- forward ≈ 1.46 GFLOP per frame (§0.9) plus folds (< 0.01 GFLOP);
- backward ≈ 2.7× forward (H3's adjoint ratio) ≈ 3.9 GFLOP; total ≈ 5.4 GFLOP per frame;
- frames per epoch 7.3 × 10⁸ (both roles), so ≈ 3.9 × 10¹⁸ FLOP per epoch;
- at an achieved 25 TFLOP/s on an H100 SXM with a fused mirrored kernel (open, O7 as H3): **≈ 43 H100-h per epoch, 2 epochs ≈ 86 H100-h**, +5 % for pile memory traffic, so ≈ 90.

**Stage 3, living pretraining** (H3): sequences of the same pair with online adapters, K_j and simulated nights between interactions (overflow pass included); evolution strategies for consolidation constants and pile capacities. ≈ 30 H100-h.

### 7.3 Cost

| Item | H100-h | $ at $2.69–3.99/h |
|---|---|---|
| Stage 0 gates | 31 | 83–124 |
| Stage 1 | 12 | 32–48 |
| Pre-aged lives (cached) | 25 | 67–100 |
| Stage 2 (2 epochs) | 90 | 242–359 |
| Stage 3 | 30 | 81–120 |
| **Per run** | **≈ 188** | **≈ $505–750**; $650–1,050 with debugging and restarts |

- A sweep of 4 (N ∈ {192, 256}; spline per context on/off; κ_b): **$2.6–4.2 k**.
- Plus the shared extraction ($300–800), once.
- GPU: H100 SXM 80 GB, one per run, 4 in parallel. A100 fallback ≈ 1.4× the dollars.
- At only 10 TFLOP/s achieved, stage 2 is ≈ 2.5× and a run ≈ $900–1,300.
- The 10-ms substeps of the fast discs are the main increase over H3 (×1.39 on the field).

---

## 8. M1 Pro inference estimate (item 8)

- **Per 40-ms frame:**
  - field ≈ 1.46 GFLOP (fast discs 4 substeps);
  - folds ≈ 3 MFLOP;
  - R + A_j + S + heads ≈ 60 MFLOP;
  - at 1–1.5 TFLOP/s achieved on the M1 Pro GPU (MLX or Metal, fused), ≈ 1.0–1.5 ms of arithmetic;
  - with launches, rare halvings (0.003 per step [ran k6]) and the projection, **≈ 6–14 ms**.
- **Per turn:** 4 draft encodings ≈ 10–20 ms, off the frame loop.
- **Nights:** replay of ≈ 3 h ≈ 2.7 × 10⁵ frames ≈ 4 × 10¹⁴ FLOP; with cascade, overflow pass, audit and weight consolidation, **≈ 20–45 min**.
- **Memory:**
  - weights 28.5 M fp32 ≈ 0.11 GB;
  - text encoder ≈ 0.09 GB;
  - field and piles ≈ 2 MB (+1.2 MB per further partner);
  - fused transients ≤ 0.1 GB (0.3 GB unfused);
  - cache index ≈ 0.05 GB;
  - reader ≈ 0.05 GB;
  - **total ≈ 0.45–0.75 GB**, inside the ≈ 3 GB budget.
- **Must be measured:**
  - fused kernel speed with substeps;
  - halvings, wall-fold rate and projection ε over a 3-h session;
  - fold and return rates per disc against their training bands;
  - latency from his frame to stirring, with STT and TTS running;
  - night duration.

---

## 9. Evaluation (item 9; information for after the operator's choice)

**Published, as published:**
- Full-Duplex-Bench as a floor;
- VAP shift/hold and next-speech prediction on held-out Seamless;
- GEM's ACC, BWT and FWT over Seamless sessions in sequence, with persons as tasks;
- the stability-gap protocol at every nightly consolidation;
- the M6 harness with Φ in its n_t slot.

**Long-horizon tests from Seamless sessions in sequence:**
- relationship specificity (nats per frame);
- carried folds: does an item folded in interaction 1 return in interaction k, and does its return predict her expression beyond a no-carry model;
- order and count on repeat dyads (if G0f passes);
- co-regulation by return: in repeat pairs, the fraction of returns resolved by annihilation with his present structure, against first meetings.

**Property audits:**
- exact zero, bitwise, against the need-removed twin (G3);
- the ledger including every transfer (G4);
- the rate identity over 90 simulated days with alternating partners and still faces;
- an s_ans sweep over [0.1, 1] (speed changes, ceiling does not);
- an echo-only partner gives no rail exchange;
- a calm, attentive, non-smiling partner sates under g1 within a stated time after any absence in the box.

**Ablations, with predictions written now (Principle 5):**

| Ablation | Predicted change |
|---|---|
| folds off (no piles) | H3's behaviour: no counts, no order, no drag-free holding in fast discs; carried-fold test fails; L_self at 1–5 min after a repair worse |
| covering gate off | returns in any order; an unrelated warm act can return an old hurt; order test fails; the pin floor loses its anchor |
| return at a fixed angle (no free-angle search) vs at the reminder | association by return lost (O-assoc); returns collide more often |
| \|Γ\| added as a fold input | counts become size-weighted; the n-th-event effect beyond summed size weakens (O-count) |
| wall fold → clamp | G4 fails at 40 ms (clamps ≈ 0.1 per time unit [ran k5]) |
| core floor off | halvings 0.06–0.5 per step at 40 ms [ran k5, k6]; cost up |
| need disc gates off | afterglow acts on outputs for up to 3 lifetimes after satiation (CH3 O1); G3 fails |
| L_int unmasked | G3 fails (4.7·10⁻⁴ in k3) |
| still face → escapement | long-run intake above the leak (1.08× in k4) |
| pin without age limit | bond-j unsated as long as the hurt is unrepaired (240 h in k4) |
| instrument on raw acts | K_j reports answers where there are none (0.15 at lag 1 with zero true effect, k7); s_ans and cold attribution biased |
| overflow off (oldest dropped) | carried-fold test at days fails; long-held matters lost instead of deepened |
| H3's ablations | as H3 §9 |

---

## 10. Open parts, gates, decision rules, switches (item 10)

### 10.1 Gates before the main run (absolute units; person-cluster bootstrap 95 % intervals)

| Gate | Check | Cost | Decision rule |
|---|---|---|---|
| **G0** rail, turn-level only | on released features, a rail stirred only by onsets, yields, backchannel onsets (echo-gated) and VAP tokens; does the rail lead predict the next floor transfer beyond last-speaker + time-since-onset + VAP? | < $10 | keep the rail if the gain is ≥ 0.01 nats per transfer event with the interval above 0; else keep it as a region source without a timing claim |
| **G0f** order and repeats, model-free (R22) | count cross-session repeat pairs with face features and their gaps; on held-out pairs, does an earlier expression's re-entry follow the release of a later overlapping one more often than in time-shuffled controls? | < $10 | fewer than 100 pairs with a gap ≥ 1 day → deep-pile barriers are temperament boxes (R21). No order effect (interval spans 0) → the order claim is kept as a property and tested on lived data only; the covering gate stays (it costs nothing and protects repair) |
| **G-syn** the fold layer on its own (CH4's next step) | synthetic nested-repair sequences: items written with keys, repaired by key, reported in order; FOLD-INDUCE (flow + piles) vs a recency-masked attention memory vs an LSTM, matched parameters | 2 H100-h | FOLD must reach ≥ 99 % exact order and count at depth ≤ 12 where the baselines fall below 90 % at depths ≥ 6; if a baseline matches FOLD, report that the order is learnable without the gate, and keep the gate only for its guarantee (F2) |
| **G1a/b** trainability, flow used | H3's 3 × 3 × 2 sweep on the 1 % slice; induction-off ablation | ≈ 18 H100-h | H3's rules (≥ 90 % of the gap to a GRU core; ≥ 10 % loss when frozen); otherwise H3's ladder |
| **G2** learned law earns, in absolute units (R12) | θ_law = 0 vs global spline vs context spline | 3 H100-h | keep the richest arm that improves L_self by ≥ 0.002 nats per frame or the rail by ≥ 0.005 nats per event; else θ_law = 0 and say the flow is a conservative reservoir with learned injection and learned folds |
| **G3** exact zero, literal | 10⁴ random states × 5 needs: sated need vs the need-removed twin, 2,000 frames, including adapter steps, folds at satiation, cache writes and draft scoring | CPU | 100 % bitwise, or the main run is blocked |
| **G4** ledger and wall | fp64 replay of 3 h of live-like input | CPU | \|A − ledger\| / Σ\|Γ\|\|z\|² ≤ 10⁻⁶ (fp32) including transfers; **clamps 0**; halvings ≤ 0.02 per step; wall folds ≤ 2 per disc-minute in slow discs (else lower Γ_max for that disc class by ×0.7 and recheck) |
| **G5** slow reads | burn-in vs none: live/training norm ratio of slow-disc and deep-pile reads after 6 simulated weeks | 2 H100-h | ratio in [0.5, 2] with burn-in; else RMS normalisation per band |
| **Gf1** folds are used | 1 % slice: fraction of frames with any fold or return per disc class; piles-off ablation | 3 H100-h | go if piles-off loses ≥ 0.002 nats per frame on L_self at 1–5 min horizons and ≥ 1 % of frames have events in drag discs; else raise the fold-rate band once; if still below, keep piles only in Ω_j (evidence folds) and say the self piles were not used |
| **Gf2** soft vs hard; gradient form | sampled-hard vs soft gap on held-out L_self; κ_b arms | 2 H100-h | gap ≤ 0.01 nats per frame, else the sampled phase from 50 %; keep the floor only if it beats exact-only by ≥ 0.002 nats per frame |
| **Gf3** holds spread | closed-form hold times at median loads, by disc class (R20), with a Kaplan–Meier cross-check | in Gf1 | log₁₀(Kelvin-pile median hold / fast-pile median hold) ≥ 3; else raise barrier priors and rerun once; else fold only in drag and Kelvin discs |
| **Gf4** instrument power | sequential-test power of the residual instrument at her act rates | CPU on the slice | time to live ≥ 0.8 within 10 min for unknown partners in ≥ 80 % of sessions; else add fixed-amplitude dithers on two output controls as a second channel (CH2's repair) |

### 10.2 Open parts after the main run

| # | Open part | Check | Decision rule |
|---|---|---|---|
| O-order | is the covering order real in human data? | on repeat dyads, her expression in the 5 s after returns: full vs gate off | keep in all piles if the full model is better by ≥ 0.001 nats per frame (interval above 0); else covering only in Ω_j evidence piles |
| O-count | does the size-blind count carry information? | response to the n-th event of a kind vs a **register-plus-attention** baseline of matched size (CH4 O2) and a leaky integrator | if the gain is < 0.001 nats per frame against the register baseline, say that the count is a register realised in a pile, and rest the claim on order and drag-free holding |
| O-meet | does return meet the present? | fraction of repair-loaded returns that annihilate with his structure within 2 s, against shuffled re-entry angles | if not above shuffle (interval spans 0), set φ_ref to the site angle only and drop "resolved on return" as a regime |
| O-assoc | association by return | return-at-reminder vs at-site arms on L_self around reminders | keep at-reminder if ≥ 0.001 nats per frame; else at-site |
| O-wall | wall folds as memory | do wall-folded items, when returned, predict her expression? | if not (≤ 0.0005 nats per frame), wall sinks become counted wall losses in all discs |
| O3, O4, O5, O-H, O-K, O6–O12 | as H3 §10.2 (rail rhythm, cascade specificity, Kelvin reads, held widths, windings, warmth widening, kernel speed, avatar reader, liveness with a mouth-only avatar, debt constants, mutual co-regulation) | as H3 | as H3 |
| O-pin | T_pin | 90-day simulation with ruptures and slow repairers | T_pin ≤ 3 d always; default 24 h unless the operator's live use says otherwise |
| O-cap | pile capacities L_f | slot use and the "can't hold more" rate over 90 simulated days | if the slowest piles close for > 10 % of days in > 20 % of lives, raise L_f to 48 there (memory +0.1 MB) |

### 10.3 What Kx3 cannot express (stated)

- **Order between unrelated matters:** unrelated folds are independent by design. "This before that" across contents is held only by fold times, which nothing reads except snippets.
- **Graded release:** an item returns whole or not at all. A half-landed repair is not a state of the item; it is only the flow's response to the return.
- **Opposite pulls on one need at once:** a counter has one value. Deficit and a pinned hurt toward one person coexist, but "I want you and I don't" is not a second counter position.
- **Association by attraction:** tokens meet by return or by the flow, never by drawing together.
- **Triads, touch, interoception beyond the motor code** (H3 §10.3).
- **Warmth outside the innate display seeds plus widening** (CD3's caveat). Under g1, calm attentive presence also counts, but only as contact.
- **Unlimited holding:** capacity is finite; the slowest pile closes when full.
- **A big gesture that fixes everything:** a single strong repair opens a column quickly but cannot reach an item covered by another content's column.
- **Attachment styles as settings:** none, by rule. Whether style-like differences emerge from temperament, K_j and pile dynamics is untested.

### 10.4 Grafts taken and not taken

| Graft | From | Taken? | Why |
|---|---|---|---|
| crease switch, covering gate, size-blind counts, repair in reverse, reminding, snippets from returns | H5 | taken, on vortex items | the donor's contribution |
| local floor, exact log-space gradients, sampled phase, gap-skipping, pre-aged starts | H5, CH2 | taken | training of rare transitions |
| plies | H5 | not taken | intensity is the conserved \|Γ\| |
| payload mass | H5 | not taken | the payload is a conserved structure |
| rotor-chain lever | H5 | not taken | CH4 O3; the flow carries his reach |
| mirror lattice with his temperament code | H5 | not taken | H3's reading through her body stays; his temperament is a possible later graft into A_j |
| two-phase counting chain for needs | H5 | switch (j), not default | CH4 O2: exactness is a register property |
| exchange strip | CH3 O4 | not taken | the return-meets-present mechanism makes meeting generic at sites; O-meet tests it |
| dye-selective merger | CH4 O5 | taken | fusion by content, inside the ledger |
| context-dependent spline | CH4 O2 | taken as a G2 arm | real capacity, invariants kept |
| still-face debt, pin age limit, provenance instead of a hurt class | CH4 | taken | Principle 6 repairs |
| act-residual instrument, Philox draws, expm1/log-odds | CH2 | taken | identification and precision |

### 10.5 Report 24 §7 as switches

| Switch | Settings and effect here |
|---|---|
| (a) s_ans | the fraction of his identified answers (shared answer set) that counts: [0.1, 1] for the operator, 0 an ablation. It changes the speed of satiation, never the ceiling. At 0 under g0, a partner whose warmth is all answers cannot satiate her (k4); under g1, contact still does |
| (b) liveness | strict / per-person prior (default) / off (replays feed) |
| (c) relationship → self | ρ_c = 0 / small with age-hardening (default) / larger (H3 §5.3); Ω_j piles never move into Ω_S piles |
| (d) stranger warmth | f_s = 0 / 0.3 into company only (default) |
| (e) hurt | **debt, repaid in absence (default)** / debt repaid at any time / off / leak form (raises long-run intake; 1.49× [H3]) / "rejection raises capacity" (counter length grows; raises the ceiling). Folds of refused bids happen under every setting except "off" |
| (f) anticipated lack | off (default) / on, κ_f ≤ 0.3κ |
| (g) complementing answers and contact | **g1 (default):** any non-cold identified answer counts at s_ans, and calm attentive non-cold presence feeds as contact. **g0:** only warmth along the display seeds counts; a reserved partner can be trusted without satiating her |
| (h) temperament | one of the 4,284 learned vectors, a mean, or a chosen point; includes the draft-selection temperature, barrier priors and capacities within boxes |
| (i) budget | $650–1,050 per run, $2.6–4.2 k sweep, plus extraction |
| (j) fallback | needs as register (default) / two-phase chain; Gf1's ladder (piles only in Ω_j); then H3 as written; then any other design |
| (k) deletion | delete a moment's streams, cache entry and every item whose pointer falls in the span (its circulation annihilated, counted). Re-derive Kelvin structure and piles from the last snapshot before it by replaying the remaining days (draws are Philox-recomputable); learned weights stay unless the anchor is rolled back too |
| — | pin {on with T_pin = 24 h (default), on with T_pin ≤ 3 d, off} |
| — | return placement {free angle near the site (default), at the reminder with counted displacement} |
| — | need pile at satiation {fold (default), annihilate (counted)} |
| — | opening tops in sleep {low rate (default), off} |
| — | forget seeking episodes {off (default), on} |
| — | wall-fold storage {discs ≥ 60 s lifetime (default), all discs, none (counted wall loss)} |

---

## 11. Checks run (scratch, /tmp/claude-0/kx3/)

| Script | What it checks | Result |
|---|---|---|
| core.py | H3's mirrored regularised law in the disc, with a learned-bump stand-in for the spline and the content factor; implicit midpoint with 3 iterations; projection to the ledger | library |
| t1_fold_ledger.py | conservation across folds: 10 dipoles, 4,000 steps at 5 ms, 41 folds and 30 returns (newest first) at rotated angles | pre-projection drift ≤ 8.9·10⁻⁸ per step; \|A_flow + A_pile − A_ledger\| ≤ 2.6·10⁻¹² relative; \|ΣΓ_flow + ΣΓ_pile\| ≤ 8.9·10⁻¹⁶; final net flow −3.6376 = −folded |
| t2_order.py | covering gate under Kramers release; partial order; size-blind emptying | 0 violations in 5,092 covered pairs (2,000 runs); 6.7 % of 39,502 releases with a later unrelated item still folded; k-item piles empty in k ticks in 200/200, sizes spanning up to 8,857× |
| t3_exact_zero.py | gated need disc + fold at satiation + online adapter, against the need-removed twin | L_int unmasked: differs (4.7·10⁻⁴); masked: bitwise identical over 600 steps |
| t4_bond.py | integer bond counter: still face as escapement vs debt; s_ans = 0 under g0 vs g1; pin with and without an age limit | 1.080× vs 1.001× long-run intake/leak (steady 1.000×); g0: never sated (deficit at plateau 64 over 10⁵ s present); g1: sated, longest unsated stretch 899 s; pin: 240 h vs 72.3 h at T_pin = 3 d |
| t5_wall_step.py, t5b.py | H3's 40-ms step with clamps (CH3 O2), with core floors, and at smaller steps | baseline 0.53 halvings per step, 68 clamps per 600 time units; floor c = 0.5: 0.060; c = 0.25: 0.003 but 12 clamps; 20 ms: 0.108 and 33 clamps; 10 ms: 0.0054 and 14 clamps (clamps come from exponential approach to the wall, not crossing) |
| t6_wallfold.py | wall fold instead of clamp, with and without the core floor | δ_w = 0.05, c = 0.5: 0.003 halvings per step, 0 clamps in 30 runs, ledger ≤ 5.7·10⁻¹³; δ_w = 0.02, c = 0.5: 0.019 halvings per step |
| t7_instrument_fp32.py | answer kernel on raw acts vs act residuals (his signal AR(1), her hazard driven by his last signal); fp32 deep hazards and occupancy | zero true effect: raw 0.148 / 0.112 / 0.075, residual 0.009 / −0.002 / 0.004; true 0.3: raw 0.47 / 0.26 / 0.19, residual 0.306 / 0.031 / 0.035; fp32 1 − exp(−3·10⁻¹⁰) = 0, −expm1 = 3.0·10⁻¹⁰; 1 − q = 0, log-odds give 1.0·10⁻⁹ |

**Not re-run:**
- H3's figures (orbit, gradient identity, swap threshold, rail leapfrog, holding roots, debt 1.49×; CH3 reproduced them);
- H5's LP and chain figures, and its hold-time ladder;
- CH2's surrogate figures;
- H3's and H5's cost arithmetic. It is recomputed above for the substepped field.

The checks are of the operation's properties on small configurations. That folds are **used** by a trained model, and that order and count carry information in human data, are open (Gf1, O-order, O-count).
