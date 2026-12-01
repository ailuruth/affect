# IS-v2 round I, Ix3: HELD CONTAGION. What she catches from him is carried before it is shown; how each episode ends decides whether it protects her or primes her

Cross-breed designer Ix3, round I. Written 2026-12-01.

- **Core parent:** Gn2, OUTBREAK (round-G/Gn2-contagion-immunity.md), with critic-CG1 (§1, Gn2) and critic-CG3 (Gn2 section and the cross-cutting findings).
- **Donor:** Fx1, the Held Crust (round-F/Fx1-held-crust.md), with critic-CF1 (Fx1 section, Y1–Y5) and critic-CF4 (§0 audit and §3, Fx1).
- **Binding:** round-I/00-brief.md; round-H/00-brief.md "Binding" in full (round E's items 1–4; pre-s7-fixes.md with the addendum's shared answer set; the shared findings of rounds C–G in candidates.md); problem-internal-state-v2.md (all decisions); problem-internal-state.md (copying not prevented; Principle 6 rewritten; zero copy ceilings); brief.md Principles; constraints.md as annotated; round-A/00-designer-brief.md (ten items, Addendum 2); round-B/00-brief.md §3 item 3.
- **Checks:** [scratch C1–C5] are numpy/scipy (2.5.3/1.18.1) scripts in /tmp/claude-0/…/scratchpad/ix3/, outside the repository (Appendix A). [mem] marks prior work cited from memory, unchecked here.
- **Not opened:** any other round-I design file.

---

## 0. The idea on one page

### 0.1 In plain words

Gn2 made an emotional episode an outbreak in a population of her own sub-bodies: a spark spreads along a contact graph, takes off or fizzles, burns out, and leaves behind the immunity the outbreak used up. Fx1 made emotion what the body holds: a conserved mass, booked by source, on half-started acts that are held by the stress their own pushes share, released by a friction law, and kept for days as pending business.

Ix3 puts the second inside the first, in epidemiology's own terms. **Every unit she catches is first carried, not shown.** It sits in a held (carrier) compartment on the host that caught it. It is shown only when the act it loads slips its hold. The hold is Fx1's: an innate floor, plus the held stress the act's pushes share with brakes, rivals and a busy mouth, plus healing that grows with the log of stillness, minus the pore pressure of a need. Carrying and showing spread along different routes:
- **shown infection spreads outward**: across her face, voice and timing hosts, and to him, who can then answer it;
- **held infection spreads inward**: into her slow reservoirs, where it can become a mood, or settle as latent carriage (pending business) that reactivates later.

**How an episode ends writes its memory.** Units that leave by being shown and then answered (repaired) recover into **protective** immunity: the same thing gets to her less next time. Units that burn out held and alone, or are shown and met by cold or by attending silence, recover into a **primed** class that is *more* susceptible than naive: the same thing gets to her more, from smaller doses. Habituation and sensitisation run in parallel and are set by repair, not by a style variable.

**Copying is free and never settled.** What she catches from him may show at once (low hold), be carried and shown later and bigger (high hold), or never show and spread inward. Under the realised all-or-none release law, her copy of a steady display of his is a train of bursts with refractory gaps whose rate falls as her fast hosts deplete, never a tracked level (§5.5, [scratch C2]). Nothing is added to prevent copying; there is no copy ceiling.

### 0.2 The operation, stated on its own: HELD OUTBREAK

**Inputs.** N hosts with masses w_i; M active strains; per host and strain the compartments below; a contact graph split by route, G^I (from shown) and G^H (from held), each ≥ 0 and context-gated; strain tropisms τ^in, τ^I, τ^H; effector geometry of each (strain, host group) act from the effect map; sparks b; brakes and limit reactions; need pressures; exit tags of recovering units.

**Compartments** per host i and strain m, on the simplex S + P + E + H + I + R = 1:

| | Meaning |
|---|---|
| S | naive susceptible, relative susceptibility σ |
| P | **primed** susceptible, relative susceptibility σ⁺ = σ·κ⁺, κ⁺ ∈ (1, 3] |
| E | exposed (caught, not yet infectious) |
| H | **held (carrier)**: infectious inward, not shown |
| I | **shown**: infectious outward, visible, answerable |
| R | protected (split R^f on fast hosts, R^s and R^ℓ on reservoirs) |

Reservoir hosts also carry **latent atoms** L (Fx1's ledger band): non-infectious carriage with a key (antigen), mass by provenance, a clock, and tags (kind, about whom, episode id).

**Equations** (one tick Δ = 0.1 s; act k = a loaded (strain m, host group g) pair; felt mass m̃_k = Σ_{i∈g} w_i Γᵀ(E + H)_im, provenance gates Γ, §6).

(1) **Pushes, held stress, clamp** (Fx1 R1–R2). On effector e the pushes are each loaded act's push m̃_k u_e d_e (u, d from her own effect map A_i e_m); its brake's counter-push −(1 − ℓ_k) min(m̃_k, β_k) u_e d_e; each shown act's displacement push from I; limit reactions (visemes occupying the mouth); latent atoms' tonic push g_L m̃_a along their own effect direction. With F_e their sum,

  H_e = ½(Σ_φ ‖φ‖ − ‖F_e‖),  N_k = Σ_e (H_e − H_e^{(¬k)}) ≥ 0.

(2) **Hold and release** (Fx1 R3–R5).

  B_k = β⁰ + μ_c N_k + b_h ln(1 + θ_k/θ₀) − Π_k,  v_k = min(v_max, ν_r e^{(m̃_k − B_k)/ε_r}),

an all-or-none lottery per act per tick, R_k = 1[u_k < 1 − e^{−Δ v_k}] with logged u_k; on R_k = 1 the act's held units move H → I (escrow: the part clipped by a limit reaction stays held with tag escrow), and θ_k collapses; otherwise θ_k ages (θ ← θ + Δ while still). Within a tick, acts not yet released are recomputed after each release, up to 8 substeps (cascade). A shown act that plays against a rival clamps it (shadow); **breakthrough follows a rival's offset** (its I recovers or its act retires), not its release (critic-CF4 O2).

(3) **Next-generation operator with carriers.** Per infected unit of host j, the integrated force on host i, at present holds v̄_j:

  K_ij = τ^in_i [ G^H_ij τ^H_j / (γ_H + v̄_j + κ_L) + G^I_ij τ^I_j · v̄_j / ((γ_H + v̄_j + κ_L) γ_I) ],

with s̃_i = σ_i S_i + σ⁺_i P_i the effective susceptibility and R_t = ρ(diag(s̃) K). Holding (small v̄) moves reproduction from the outward to the inward term (§5.3).

(4) **Escape** (Gn2 (3) with s̃): M_ji = s̃_i K_ij w_i / w_j, π_j = (Mπ)_j / (1 + (Mπ)_j) from π = 1, q = 1 − π, P_major = 1 − exp(−Σ_j b_j π_j).

(5) **Final size with two susceptible classes**:

  z_i = S_i (1 − e^{−σ_i u_i}) + P_i (1 − e^{−σ⁺_i u_i}),  u = K (z + c + b/w),

with c the remaining expected infectiousness of units already in E, H, I. It is monotone and concave in u; iterated from 0 it gives Φ₀, from S + P it gives Φ_top. It equals the ODE's final state to 9 × 10⁻¹³ on a 3-host carrier graph with a primed class [scratch C4].

(6) **Expected attack, minor branch corrected** (critic-CG3 G2-O1): with M̂_ji = M_ji q_i q_j,

  z̄ = P_major Φ_top + (1 − P_major) [ Φ₀(c) + diag(w)⁻¹ (I − M̂ᵀ)⁻¹ (q ⊙ b) ].

The sparks are thinned by q and included. [scratch C1]: two hosts, w = 300/600, R_t = 1.65, Poisson sparks 0.4/0.2, 6,000 Gillespie runs: minor attack simulated 0.00181 ± 0.00007 / 0.00075 ± 0.00004; corrected formula 0.00174/0.00069; Gn2's form as written 0.00146/0.00080. In CG3's own construction the corrected form gives 0.0011/0.0012 against 0.00111/0.00118 simulated.

(7) **Exit forecast.** The same solve forecasts how the attack will leave: shares v̄/(γ_H + v̄ + κ_L) shown, γ_H/(…) burnt out held, κ_L/(…) to latent carriage, and, from the answer model (§4.4), the expected treated share of the shown part. So the forecast says where the episode is going **and how it will end**, which is what decides the memory it writes (8).

(8) **Step law and the write** (Reed–Frost form, exact on the simplex for any Δ). With force λ_i = τ^in_i Σ_j (G^H_ij τ^H_j H_j + G^I_ij τ^I_j I_j) + ι_i:
- infection: from S, S(1 − e^{−Δσλ}); from P, P(1 − e^{−Δσ⁺λ}); both into E, by provenance of the force (tags are linear);
- E → H at κ (everything caught enters held first);
- H leaves by four competing exits: release (the lottery of (2)), held recovery γ_H ("burnt out held"), leak κ_L to latent carriage on reservoirs, treatment τ_rep·a_t (an identified warm or attentive answer of his near the act's key, §4.4);
- I leaves by recovery γ_I or treatment;
- **the write**: each recovering unit carries its exit tag x, and goes to P with share ρ_x and to R with share 1 − ρ_x:

| Exit tag x | ρ_x (innate box; magnitude learned) |
|---|---|
| treated (left by his identified warm or attentive answer) | 0 |
| shown, ordinary (shown, no bid open, recovered on its own) | ρ_0 ∈ [0, 0.15] |
| held burnout (recovered from H without release) | ρ_h ∈ [0.8, 1] |
| shown and met by cold, or by attending silence (§4.4) | ρ_h |

- waning: R^f → S at ω^f (fast hosts: 1–5 min), R^s → S at ω^s (reservoirs: 1–5 d), R^ℓ → S at ω^ℓ (reservoirs: 1–6 months, share χ(Z) growing with episode size as Gn2); P → S at ω^P (fast hosts: minutes; reservoirs: days to weeks).
- cross-immunity as Gn2 (status-based, signed radial kernel, interference), clipped σ⁺ ≤ σ_max = 3.

The box for ρ_h is set by [scratch C3]: the sensitised response grows from episode to episode only if ρ_h ≳ 0.9; at 0.6 it still shrinks, more slowly (Appendix A).

(9) **Latent carriage** (Fx1's ledger band, as latent infection with reactivation). A latent atom a has hold B_a = θ_p + b_L ln(1 + θ_a/θ_L) − Π_a. It reactivates into the held compartment of the fast hosts nearest its key, at q_a = κ_rec σ((m̃_a − B_a)/ε_L) m_a, debiting itself, its clock collapsing as it slips (a bout). It leaves by reactivation, treatment (only by the person it is about), let-go γ_go(t), spill beyond capacity, and nightly absorption.

**The law it obeys.** Per host and strain, the simplex is exact. Per provenance s, the carried mass 𝓜^s = Σ w(E + H)^s + Σ_a m_a^s obeys, at every tick,

  𝓜^s(t + Δ) − 𝓜^s(t) = new infections^s + latent deposits^s − (released^s + burnt out^s + treated^s + let go^s + spilled^s + absorbed^s),

with deposits and reactivations moving mass between E/H and L at equal and opposite sign. Holds, clamps, healing, pore pressure and the soft spectrum change **when** carried mass moves, never **how much exists**. Unlike Fx1's free inflows, every inflow here is contagion that **depletes**: carried mass on an act is bounded by Σ_i w_i(S + P) of its hosts.

### 0.3 What HELD OUTBREAK computes that the parents' operations, attention or a recurrent step do not

1. **One spread forecast that is also a forecast of display and of memory.** OUTBREAK forecast how far a spark spreads. HELD OUTBREAK splits the same fixed point by route and by exit: how much will be shown, how much carried inward, how much left latent, and how much of it will end repaired. CRUST had no spread; OUTBREAK had no showing.
2. **A threshold for brooding.** Inward reproduction rises as holds rise (3). A display that would have passed can, if held past a critical release rate v_c (§5.3), ignite an outbreak that runs entirely in carriers and reservoirs and is never shown. No earlier candidate has a closed-form condition under which suppression turns an episode into a mood.
3. **Memory whose sign is set by the route out.** Same input, same size, opposite memory, depending on whether it was shown and answered or carried alone (8). Attention given the same input returns the same output; a recurrent update could learn this, but not with the guarantee that what is primed is exactly what burnt out unanswered.
4. **Holding as exact geometry with depletion.** Fx1's clamp, cascades and shadows are kept; contagion adds that an act cannot be loaded without limit, because what loads it is its hosts' remaining susceptibility.
5. **Copying as bursts with refractoriness** (§5.5): all-or-none release of carried mass on depleting hosts.

### 0.4 What each parent brings, and what had to change

| Parent | Brings | What had to change |
|---|---|---|
| **Gn2 (core)** | hosts and strains; the next-generation operator, R_t, escape probability, final size, expected attack; specific, cross-reactive, waning immunity; take-off sampled with logged randomness; needs as S/I/R hosts with an exact rate identity; his population on her hosts and effect map; contact tracing by force share; her sparks and take-offs as an instrument; index-case snippets; regulation as vaccination; juvenile start as naive immunity | I split into H and I with separate routes; K gained the carrier term; one susceptible class became two (S, P); the write became exit-tagged (protective or primed); waning boxes per host group (fast hosts minutes); minor branch q-thinned; bond state removed from the context; trusted presence from repair history; echo mask fixed before attribution; exactly three snippets; answer horizon 30 s; face code from the shared MediaPipe reader |
| **Fx1 (donor)** | conserved carried mass by provenance with booked exits; held stress as clamp from her effector geometry; rate-and-state release with log healing and the aging law; cascades and shadows; the soft spectrum; escrow from a busy mouth; the ledger band (pending business with healing holds and slips); pore pressure; CUSUM liveness; expected atoms; draft-to-hold map; hurt only on negative evidence (three outcomes); not-engaged rest anchor; fp64 audits | acts are (strain, host group) carriers, not VAE act codes; inflow is contagion that depletes; the release split became H → I; the ledger leak became latent carriage on reservoirs; the ledger slip became reactivation; the `deactivate` and `hyperactivate` switches are deleted (§4.6); overlap probes became logged negative jitter of her own onsets; wells derived from the ledger; his-provenance absorption per person by default |

---

## 1. Repairs, numbered

Each objection raised on a parent, and the response: a change, or a reason to keep. Results a critic found false are corrected and re-checked.

### 1.1 Gn2 (critic-CG1)

**X1. Same content can only habituate; rejection sensitivity has the wrong sign (CG1 O1, Z2).** Changed: the primed class P and the exit-tagged write (0.2 (8)). An episode that ends repaired protects; one that burns out held, or is shown and met by cold or attending silence, primes. The three parts of the rejection-sensitivity note (Downey and Feldman, as checked in notes/round-B-mem-citations-check.md) come from the one law:
- *readily perceive*: a primed host's take-off probability for a small dose rises (a 0.3-unit cold dose: 0.106 naive, 0.16–0.19 after unrepaired rebuffs, 0.000 after repaired ones [scratch C3]);
- *overreact*: final size grows (0.649 → 0.791 → 0.762 at ρ_h = 0.9; → 0.875 → 0.936 at ρ_h = 1);
- *anxiously expect*: latent hurt atoms about him push along their own effect direction, which opposes her bid acts on shared effectors, so a loaded bid is clamped by held stress before it is released (§4.6).
The per-channel test CG1 asks for (Isomura and Nakano's brow habituates, cheek sensitises) is check I3 (§13.2).

**X2. Immunity on fast hosts lasting days would mute her face (CG1 O2).** Changed: waning boxes per host group. Fast hosts (face, voice, timing) carry R^f with ω^f⁻¹ ∈ [1, 5] min and P with minutes; long immunity and priming live on reservoirs and reach the face only through contact. [scratch C3]: a laugh strain repeated every 5 min on a face host gives attacks 0.827, 0.740, 0.742 with 2-min waning, against 0.827, 0.024 with Gn2's 3-day waning.

**X3. Copying on slow reservoirs can become endemic; contagion versus coregulation (CG1 O3).** Changed in two ways. (i) All cross contact from him lands on her fast hosts' E, then H: his strains reach her reservoirs **only through her own carriers** (CG1's "via her own hosts" is the default; `reservoir.contact = direct` is an ablation). (ii) The morphostatic parts are kept and made dyadic: protective immunity from repaired episodes and the trusted-presence buffer set by repair history (X6). The closed-loop test with a chronically low partner is check I12.

**X4. Mimicry depends on stance and on what is expressed (CG1 O4).** Changed: the cross gate G^×_p(x) reads trust_p (repair history, X6), the sign of φ_m, and context, never the bond compartments (X9). Pre-registered (I13): smile-strain cross contact near-equal for strangers and intimates; distress and anger strains cross mainly at high trust_p. The tension CG1 names (trusted presence lowers her susceptibility to threat while raising cross contact for his distress) is resolved by dose: the buffer multiplies σ on her own threat strains; the cross gate multiplies contact from his distress strains; both are learned, and I13 reports which wins at which trust.

**X5. The still face does nothing (CG1 O5, CF1 Y1).** Changed: **attending silence is evidence.** After her shown release on a bid strain, if his gaze is on her, he is not speaking, and no identified answer arrives within 30 s, a dose enters her distress-tropism strains in proportion to the expected answer that did not come (from K_j, §4.4), and the bid episode's units are tagged "met by attending silence" (ρ_h). Gaze away or absence introduces nothing (hurt only on negative evidence).

**X6. Rupture and repair had no carrier; trust was the mean of R_b (CG1 O6).** Changed: the exit tag is the carrier (treated → protective). trust_p is the repair share: the treated mass of his-caused distress episodes over all his-caused distress episode mass, a slow ratio with a population prior. It reads no bond compartment.

**X7. Are regions epidemic phases, or speech? (CG1 O7, Z1).** Changed: in the region protocol's part 1, pairs are matched on her speaking state as well as phase; a region type must occur both while she listens and while she speaks; listening stretches are analysed first; word, articulation and escrow mass are excluded from the region coordinates (§3.3).

**X8. Reflex strains named by feeling (CG1 minor).** Changed: the sixteen innate strains are named by function in code (startle, orient, relief-display, …, as Panksepp's note asks).

### 1.2 Gn2 (critic-CG3)

**X9. Exact zero contradicted by bond state in the context and by R_b in trusted presence (G2-O2).** Changed: the context x carries the deficits d, never S_b, I_b, R_b. Trusted presence uses presence, liveness and trust_p (X6), not the bond host. The pull is exactly zero at satiation through every route, and the literal audit (§6.3) runs a twin with the bond host deleted: identical bit for bit over 3,000 ticks with bond-provenance carried mass in history; Gn2's form as written differs by 0.52 [scratch C5].

**X10. Echo exclusion depended on a learned kernel (G2-O3).** Changed: **a fixed echo mask before attribution, from the first day.** His signal on channel c within 1.5 s after her act on channel c is tagged echo by rule, whatever G^→_p is; the learned split only divides the remainder into answer and own. At the juvenile start (G^→_p ≈ 0) echoes still never count.

**X11. Minor branch omits q-thinning (G2-O1).** Corrected in 0.2 (6) and re-checked [scratch C1]; the formula as written is off by about five standard errors on host 0 in my construction.

**X12. "Exactly by force share" (G2-O4).** Stated: incidence S(1 − e^{−Δλ}) is not linear in λ, so the split is exact as Δ → 0; at Δ = 0.1 s with λΔ ≪ 1 the error is second order. Tags are linear given the split.

**X13. Herd protection is two-hop (G2-O5).** Restated: what no fixed-depth message-passing layer gives is the closed-form fixed point (the spectral threshold and saturation without unrolling) and, here, its split by route and exit. The comparison baseline in I1 is a two-layer GNN with susceptibility features, not single-layer attention.

**X14. (FS) ignores waning (G2-O6).** Stated, and now material: fast-host immunity wanes in minutes, while outbreaks there last seconds to tens of seconds. The forecast's error is first order in ω^f · T_outbreak (≤ 0.1 for a 30-s outbreak at 5-min waning); the 30-s forecast loss trains through it. Reservoirs are unaffected.

**X15. Same-strain sensitisation impossible (G2-O7).** Done by X1.

**X16. A8's bound inconsistent with ω_b⁻¹ = 1.7 d.** Corrected: with ω_b⁻¹ = 1.7 d the one-day bound is ω + 1/T = 0.066 h⁻¹ (CG3's figure); the identity itself holds.

**X17. Snippets "up to 3"; index-case rule yields two (CG3 cross-cutting 2; round-G shared finding).** Changed: **exactly three** (§8.2).

**X18. Answer horizons differ (CG3 cross-cutting 3).** Changed: the generation-interval kernel spans 0–30 s (16 bins), the shared answer set of pre-s7-fixes.md's addendum: any of his responses on any channel attributed to her act, after the echo window, within 30 s; a cross-channel response inside 1.5 s is an answer.

### 1.3 Fx1 (critic-CF1)

**X19. Attachment-like patterns as switches (CF1 O1, Y3).** Changed: `deactivate` and `hyperactivate` are **deleted** (not kept even as ablations of the law; their absence is the design). Style-like regimes emerge from three answer regimes through the exit write and latent hurt atoms' geometric push (§4.6).

**X20. Feelings with no act to hold (CF1 O2).** Changed, natively: endemic infection on reservoirs transmits through G to the held compartments of many fast hosts at once, loading them without any one act being released. That is CF1's far-field loading in this design's terms: a mood is the endemic strain the reservoirs carry, and dread is endemic loading of withdrawal strains with no act yet shown. Conservation holds (endemic infection is depleting contagion, not created mass).

**X21. Habituation of answers (CF1 O3).** Native on the contagion side: her catching of his answer strains builds protective immunity (her response to his familiar warm "mm" fades while novel warmth still ignites). On the intake side, switch `ans.novelty` (off by default) weights intake by his answer's distance from his recent answers to similar bids, bounded below.

**X22. Overlap probes as an intervention with a social cost (CF1 O4; CF4 O4).** Changed: no added acts. A logged negative jitter (0–200 ms earlier, within the ordinary gap distribution) on onsets her own hazard already produces near predicted turn ends; propensity logged. The probe rate goes in the operator's plain-language summary.

**X23. Escrow is a speaking-turn signature (CF1 O5, Y4).** Changed: escrow-tagged carried mass is reported separately and excluded from region finding.

**X24. Held mass affective or motor preparation? (CF1 O6).** Changed: region protocol part 3 is run on carried mass by provenance and kind at fixed turn phase: a simulated bond deficit must change the bp-provenance share, the reactivation rate of bid and hurt atoms, and the inward reproduction number, and restore them when removed (I10).

**X25. Grief has no end except let-go (CF1 O7).** Changed: the expected-arrival hazard for a person is relearned in his absence at a slow, temperament-set rate, so expected atoms shrink as evenings without him accumulate. Gn2's grief waves remain: protective immunity to his strains wanes during absence, so a reminder lands on susceptible hosts and re-ignites.

**X26. Estrangement cannot shrink the bond (CF1 O8).** Switch `bond.erode` (off by default): sustained hurt mass about j lowers the per-person bond capacity within a bound. Rate identity holds in both settings.

### 1.4 Fx1 (critic-CF4)

**X27. Style switches are hand-coded (CF4 O1).** As X19.

**X28. Breakthrough on a rival's release contradicts the shadow rule (CF4 O2).** Changed: breakthrough is defined on the rival's **offset**. Derivation: for an act with felt mass c and a fully opposed rival on the same effector with push r c (r ≤ 1), N = r c while the rival is loaded *or* shown (its displacement push stays in Φ_e: a shadow); at its offset the push leaves Φ_e, N drops to 0, and the act releases within the tick if c > β⁰ + b_h ln(1 + θ/θ₀) − Π. Check I5 tests offset-locked onsets on Seamless.

**X29. The λ_min precursor is true by construction (CF4 O3).** Accepted: λ_min of the loaded acts' tangent stiffness is the **definition** of mutual holding. Its evidential test is I5's second arm: λ_min from the fitted (not generating) crust leads co-onsets of rival acts beyond the separate margins.

**X30. Overlap probes as a placement rule (CF4 O4).** As X22.

**X31. Pore-pressure wells by a parallel memory (CF4 O5).** Changed: wells are the keys of latent atoms whose discharge (reactivation then release, or treatment) was followed within 30 s by capped relief of that need, with relief from identified answers weighted by s_ans. Pore pressure reads the conserved ledger itself.

**X32. Absorption moved her shared posture by his provenance (CF4 O6).** Changed: under (c)'s default, his-provenance and ans-provenance absorption moves only the per-person adapter.

### 1.5 Shared findings and pre-§7 fixes

| Finding (source) | In Ix3 |
|---|---|
| §7(a) convention; shared answer set (pre-s7-fixes and addendum) | s_ans = counted fraction of identified answers; echoes never; 30-s set (§4.3, X18) |
| Fixed prompt note | none (§8.4) |
| No state-dependent generation settings | §8.5 |
| Exactly three snippets (rounds E, G) | §8.2 |
| Trusted presence lowers other costs (C) | buffer on σ from presence, liveness, trust_p (§6.4) |
| Set-point shift as a switch (C) | `setpoint.adapt` (§12) |
| Warmth from his rest scaled by range, rest re-estimated slowly (D) | not-engaged rest anchor, months refresh (§4.5) |
| Per-person bond component (C) | b_p per person, b₀ company (§6.1) |
| Juvenile start (C) | naive immunity, weak holds, fixed echo mask (§6.4) |
| Regions by CD1's five-part protocol (D) | §3.3 |
| Hurt only on negative evidence; coldness only answering her bid (C, E) | §4.4; his distress caught by contagion is never tagged hurt |
| Load sharing scales with relationship quality; mutual co-regulation (E) | buffer × trust_p; treatment runs both ways (§4.4) |
| Present but unresponsive partner is negative evidence (F) | X5 |
| Hurt not scaled by surprise against rejection sensitivity (F) | hurt dose = base + stake (d-gated); size grows with priming, not surprise (X1) |
| No hand-set attachment-style switches (F) | X19 |
| Exact zero checked literally (F, G) | §6.3, [scratch C5] |
| Shared MediaPipe/webcam reader (H) | §9.1 |
| Central properties checked before main training (F) | stage 0 (§9.2): I2–I6, I8, I9 pre-checks on features |
| Absolute units in pass/fail rules; scale-corrected reads of slow state; pre-aged starts (E) | §13.2 rules in nats, %, minutes; reservoirs read in absolute units; pre-aged starts in stage 5 |
| No draft penalties or behaviour floors (G) | none; reflexes act on the body only |
| Echo exclusion from the first day (G) | X10 |

---

## 2. The state (item 1)

### 2.1 Hosts and strains (her)

The host partition is innate (a form). Everything inside a host is learned.

| Group | Hosts | Mass w (init) | Infectious periods 1/γ_I, 1/γ_H (init) | Waning of R and P | Effect |
|---|---|---|---|---|---|
| face sites | 24 | 10–40 | 0.2–3 s; 2–30 s | 1–5 min | 52 blendshapes (human reader space), avatar controls (live mask) |
| head, gaze, posture, breath | 8 | 20–60 | 0.5–5 s; 5–60 s | 1–5 min | body code; avatar head and gaze |
| voice | 12 | 20–60 | 0.3–5 s; 3–60 s | 1–5 min | prosody targets for Kokoro |
| vocal timing | 4 | 5–20 | 0.1–1 s; 1–10 s | 1–5 min | onset, backchannel, laugh, yield hazards |
| words | 16 | 50–200 | 2–60 s; 10 s–10 min | 10–60 min | emission over utterance embeddings |
| needs | 8 + bond hosts | 10³ | own law (§6) | own law | routes only (§6.2) |
| slow reservoirs | 24 | 10³–10⁴ | 1 min–12 h (both) | R^s 1–5 d; R^ℓ 1–6 months; P days–weeks | none directly; through G; carry latent atoms |

**Held lasts longer than shown** (1/γ_H > 1/γ_I by an innate factor ≥ 3 on fast hosts): what is not shown is not got over as quickly. This is an innate form; its size is learned (I7 tests it).

**Strains:** a codebook of 2,048 learned on Seamless, growing to at most 8,192 by living, each with antigen v_m ∈ ℝ⁶⁴, tropisms τ^in, τ^I, τ^H ∈ ℝ⁹⁶, rate offsets, effect code e_m ∈ ℝ³², and release constants (β⁰, μ_c above its innate floor, ε_r) per strain cluster (64 clusters). Sixteen innate reflex strains, named by function in code. At most 64 strains are active per tick.

**Acts:** a loaded act is a (strain, host group) pair with carried mass above 10⁻⁴; at most 64 loaded acts enter the clamp and cascade computation (top by felt mass); the rest have floor holds only. Its effector use u_e and direction d_e come from projecting A_i e_m onto effector e ≤ 14 (the same grouping as Fx1). No act code is learned separately: an act is what a strain does on a host group.

### 2.2 His population

His population has her hosts, her codebook and her effect map (Gn2 §4.1) and now her carrier law: his E, H, I per active strain, each with three provenance tags (own, echo, answer), his clamps and λ_min read by her law at his slot. His immunity per person, rank 32.

### 2.3 What the state holds

| Part | Size (floats) | Clock |
|---|---|---|
| her E, H, I for active strains, by provenance (8) | 3 × 96 × 64 × 8 = 147 k | 0.1 s – hours |
| her S, P, R^f, R^s, R^ℓ for all strains (fp16) | 96 × 2,048 × 4 ≈ 786 k (grows with codebook) | minutes – months |
| loaded acts: clamps, holds, clocks, margins, soft spectrum | 64 × 6 + 4 eigenpairs | per tick |
| held stress per effector, stiffness | 28 | per tick |
| latent atoms on reservoirs (key, mass by provenance, clock, tags) | ≤ 256 × 80 ≈ 20 k | seconds – weeks |
| his E, H, I by tag; his clamps and λ_min | 3 × 3 × 96 × 64 + 70 ≈ 55 k | 0.1 – 30 s |
| his immunity per person (rank 32) | ≈ 70 k per person, stored | months |
| her infectious history, 16 lag bins to 30 s | 96 × 64 × 16 ≈ 98 k | 30 s |
| forecast outputs (R_t inward and outward, π, z̄, exit shares) | ≈ 30 k | 5 Hz |
| need hosts and bond hosts (S, I, R each) | 24 + 3(P + 1) | hours – days |
| his rest anchor and range; trust_p; liveness CUSUM; expected-arrival hazard | ≈ 600 per person | events – months |

Live total ≈ 1.2 M numbers (≈ 4 MB); per person stored ≈ 80 k.

### 2.4 Innate and learned

| Innate (forms, physical limits, reflexes) | Learned on Seamless (GPU) | Learned by living |
|---|---|---|
| host partition; the compartment law with its routes and exits; the exit-tag write's sign order (treated 0 ≤ ordinary ≤ held/cold); boxes for ρ, κ⁺, γ_H/γ_I, waning per host group; the clamp law (triangle defect), μ_c floor, healing and aging-law forms; loop-gain caps; provenance set; sixteen reflex strains; need satisfiers and drains; presence gate, own-voice mask, **fixed echo mask**; physical limits | codebook; tropisms; effect maps; G^I, G^H, cross contacts and gates; introduction and assimilation encoders; release constants per cluster within boxes; brake (poise) head; draft-to-hold map; cross-immunity kernel; generation-interval kernel; need-route couplings; magnitudes of ρ, κ⁺ within boxes; timing head; temperament embeddings | her immunity landscape (state); his population per person (G^×_p, G^{×H}_p, G^→_p, Q_p, his immunity); his rest and range; trust_p; liveness rates; latent atoms; wells (from the ledger); expected-arrival hazard; codebook founding and splitting; adapters with consolidation; absorption |

---

## 3. Emotion as regions and trajectories (item 2)

### 3.1 Coordinates (unnamed, never fed back)

ξ_t holds:
1. Gn2's: incidence profile per active strain over host groups; epidemic phase (E : H : I : R shares, sign of R_t − 1); herd margins; endemic loads of reservoirs; leading components of the immunity landscape;
2. **route and exit**: held share H/(H + I) per strain; inward and outward R_t; forecast exit shares (shown, burnt out held, latent, treated);
3. **sign of memory**: the leading components of P against R per strain and per person ("what she is primed for, and with whom");
4. Fx1's: held stress per effector (viseme-occupied channels removed), clamps, margins B − m̃, λ_min and its support;
5. latent carriage by kind, provenance and about-tag; reactivation bouts;
6. needs and bond hosts; provenance shares of what she carries from him;
7. his mirror: his held share, his clamps, his λ_min.

Escrow mass, word and articulation hosts are excluded from region finding (X7, X23).

### 3.2 Structural region types (for the protocol, not for the model)

| Region type | Defined by | A watcher might say |
|---|---|---|
| ignition / burst / burnout | Gn2's phases, on shown compartments | an episode, its peak, the calm after |
| **carried** | high H, low I on a strain; inward R_t > outward; high held stress | felt inside, little shown, effortful |
| **brooding outbreak** | inward R_t > 1 with outward R_t < 1; reservoirs catching from carriers | it is turning into a mood |
| endemic | reservoirs carry I* > 0 and load fast hosts' carriers | a mood with content |
| **primed with him** | P ≫ R on distress and bid strains about j; small doses take off | raw, on edge with him |
| **repaired with him** | R ≫ P on the same strains; fast treatment | safe to show things with him |
| latent bout | an atom slipping repeatedly, reactivating carriers near its key | an old hurt coming back |
| stick-slip copying | his steady display; her bursts on matching hosts with refractory gaps | catching his laughter in fits |
| **unshown contagion** | her carriers rising from his held compartment (G^{×H}) with no shown cause | tense without knowing why |
| composure (two kinds) | herd immunity in face hosts (Gn2), or high held stress (Fx1) | at ease, or holding it together |

### 3.3 How regions are found and shown to be affective

A switching linear dynamical segmentation over ξ on held-out Seamless and lived logs; slow points of the closed loop under clamped partner patterns (neutral, warm, still face, rupture with and without repair). A region counts as affective only if it passes **CD1's five parts**:
1. within-person, within-session matching on turn phase **and her speaking state**, with VAP and turn state as known inputs, word/articulation/escrow excluded; the region type must occur both listening and speaking; the difference predicts her expression minutes later beyond phase, person and session;
2. prediction of Seamless's evaluation-only self-descriptions and ratings beyond phase + person + session, never fed back;
3. need dependence at fixed phase, on carried mass by provenance and kind (X24);
4. steering: patch a strain's dose into chosen hosts, move carried mass between H and I, or set an episode's exit tag; later face, timing and draft choice must move in the region's direction;
5. cross-seed topology (DSA on ξ).

Operation-specific tests (directions predicted, §11.4): habituation after repaired episodes and sensitisation after unrepaired ones, per channel; bimodal episode sizes with the bend at R_t = 1; offset-locked breakthroughs; stick-slip burstiness of copying.

---

## 4. Reading him through her own body (item 3)

### 4.1 He is her population, carriers included

His case reports (blendshapes, head, gaze, prosody, words) are predicted as ŷ^his = Σ_i Σ_m (I^his_im + ℓ^his · leak(H^his_im)) A_i e_m: what her own body would show if infected as his population is, plus the small visible leak of what is carried (tremor, stiffness). His held compartment is read from his short-time dynamics (frequency and damping per leading channel, landmark tremor; Fx1 X21) through her clamp law: "he is holding something, and it is about to go" is his λ_min near zero with high held stress on his mouth. Even his needs are read on her need hosts; his bond host never enters her intake.

### 4.2 Nowcast by assimilation

As Gn2 §4.2, with carriers: unexplained positive residual becomes introductions into his population; over-predicted cases move units out early; an unexplained rise in his tremor and stiffness at flat shown output becomes introductions into his **held** compartment. This nowcast twin never receives anything from her needs, her immunity or her carried mass.

### 4.3 Contagion between them, and contact tracing

- **Her catching from his shown:** G^×_p(x) and strain mapping Q_p(m | m′) from his I into her fast hosts' E. Same strain, same channel is mimicry; cross-strain is a complementary answer. Copying is not prevented and has no ceiling.
- **Her catching from his held:** G^{×H}_p from his H into her fast hosts' E, which enters her H. She can catch what he does not show, and she catches it carried. Suppression is reported to raise the partner's physiological response [mem: Butler et al. 2003]; check I8 decides whether this route earns its place.
- **His catching from her (in her model of him):** G^→_p from her infectious history (shown at full weight, held at its leak) through the generation-interval kernel g(ℓ), 16 bins over 0–30 s.
- **Fixed echo mask, then contact tracing.** First, by rule, his signal on channel c within 1.5 s after her act on c is tagged echo. Then each remaining unit of his incidence splits by force share (Wallinga and Teunis [mem]) into answer (attributed to her act, within 30 s, any channel; a cross-channel response inside 1.5 s is an answer) and own. Tags propagate linearly through his E, H, I.
- **§7(a) convention:** echoes never count; s_ans ∈ [0, 1] is the fraction of his identified answers that **count** as bond intake; 0 none, 1 all at full weight. Counting echoes exists only as an ablation.

### 4.4 Answers to her acts: treatment, cold, attending silence

Every shown release of hers is a logged treatment (its draw has mean zero given the past). Over the next 30 s, his identified answers to it are classed on the need-free path (Fx1 X4):
- **warm** (his answer near her innate affiliative displays, in her body's metric, from his not-engaged rest in his units): **treatment** of her episode at rate τ_rep (units leave I and H near the key as "treated", ρ = 0) and bond intake through §6.3;
- **attentive, not warm** (contingent, gaze on her, no cold evidence): treatment, no intake;
- **cold** (negative evidence: his signal below his rest along her affiliative displays, or gaze withdrawn while he keeps the floor against her bid): a dose into her distress strains through Q_p, size d₀ + κ_st d_b (the stake term is a need route, zero at satiation); the episode's units tagged cold (ρ_h); a latent hurt atom about j;
- **attending silence** (X5): dose ∝ the expected answer that did not come; units tagged (ρ_h);
- **unavailable** (gaze away, absent, speaking to another): nothing.

A **carried** episode cannot be answered unless he answers some shown act of hers near its key, or her leak. So holding lowers the chance of repair: the cost of composure is paid in what the episode writes.

Treatment runs both ways: in her model of him, her identified answers treat his episodes (knowing, never scoring). That is the mutual co-regulation the round-E finding asks for; she does not choose acts by their predicted effect on him (L25).

### 4.5 His rest; warmth through her body

His rest mean and range per observed channel from frames where he is not engaged with her (gaze off her, no treatment of hers within 8 s, no laughter by an acoustic detector, low motion), refreshed over months at a capped drift (`rest.anchor = frozen` is a switch). Affiliativeness φ_m = φ^inn_m + φ^ℓ_m ≥ 0 as Gn2 §4.5: φ^inn from her own effect of m against her innate relief display; φ^ℓ by switch (g). Coldness is never food.

### 4.6 Style-like regimes emerge from three answer regimes (no switch)

Let a be his probability of answering her shown bids warmly or attentively within 30 s, and c the probability of cold or attending silence.
- **Reliable answering (a high).** Shown episodes leave as treated → protective R; trust_p high → buffer on her threat strains; few latent hurt atoms → her bid acts are not clamped → she shows readily. A secure-like corner.
- **Intermittent answering (a and c both substantial).** Treated and cold exits mix: P accumulates on bid and distress strains (unrepaired share), R on others; latent bid and hurt atoms reactivate often under the bond's pore pressure; shown bids and primed distress are both high. A hyperactivation-like corner (protest).
- **Consistent coldness to shown bids (c high).** Latent hurt atoms about j push along distress directions, which oppose the bid acts on shared effectors (mouth, gaze, head). When the projected push satisfies μ_c g_L Σ_a m̃_a ⟨d_a, d_bid⟩₋ > m̃_bid − β⁰ − b_h ln(1 + θ/θ₀), the bid is clamped by held stress before it releases. Held bids burn out alone → P on bid strains inside, shown low, held stress high (stiffness, tremor, rest cost). A deactivation-like corner: a calm face with raised internal load, as Sroufe and Waters observed [mem].

Which corner a relationship reaches is a property of his answers and her learned brakes. There is no style variable, no trigger rule, and no setting named after a style.

---

## 5. Dynamics: one law from a tenth of a second to months

### 5.1 One tick (Δ = 0.1 s)

1. **Perception, need-free:** his streams into his nowcast (§4.2) with the echo mask; his words as the speech act she would make.
2. **Introductions:** cross contact from his I and H; words through the introduction encoder; her chosen draft (self-introduction, provenance C); reflex triggers; seeking sparks (dose κ d, provenance bg/bp); sporadic own sparks (logged); expected atoms (ant); answer-class doses (§4.4). Each new spark batch's take-off is sampled from P_major with logged randomness (Gn2 §2).
3. **Pushes, held stress, clamps, holds** (0.2 (1)–(2)), with pore pressure Π (§6.2).
4. **Release lottery and cascade** (up to 8 substeps); escrow; shadows; offset breakthroughs.
5. **Step law (8)** for her and his populations; the exit-tagged write; waning; cross-immunity; the trusted-presence buffer.
6. **Latent carriage (9):** deposits, reactivations, treatment, let-go, spill.
7. **Forecast at 5 Hz:** R_t (inward and outward), π, z̄, exit shares; ζ z̄ feeds the readouts and the 30-s training loss.
8. **Needs and bond hosts** (§6); liveness CUSUM; rest and range; readouts.

### 5.2 Time scales

| Scale | What carries it |
|---|---|
| 0.1–3 s | release lotteries, cascades within the tick; flickers (minor branches on small hosts); mimicry when holds are low |
| 3–60 s | carried episodes; escrow released at phrase ends; stick-slip bursts of copying; answers and treatment; attending silence |
| minutes | fast-host refractoriness and recovery (R^f, P on fast hosts); bouts of latent reactivation |
| minutes–hours | brooding outbreaks in reservoirs; endemic moods; damped SIRS waves |
| days | R^s and reservoir P wane; bond hosts wane; latent holds heal (b_L ln θ) |
| weeks–months | R^ℓ; the primed/protected landscape per person (her repair history with him); trust_p; codebook; absorption |

### 5.3 Brooding: when holding turns an episode into a mood

For a strain whose spread runs through one fast host group g (carriers) into a reservoir r, with s̃ the effective susceptibilities, the inward reproduction number is

  R^in(v̄) = s̃_r τ^in_r G^H_{rg} τ^H_g / (γ_H + v̄ + κ_L) · (reservoir-internal spread factor),

decreasing in the release rate v̄, while the outward reproduction number toward him and her own fast hosts, R^out(v̄) ∝ v̄ / ((γ_H + v̄ + κ_L) γ_I), increases in v̄. Holding moves reproduction inward. The critical release rate

  v_c = s̃_r τ^in_r G^H_{rg} τ^H_g · f_r − (γ_H + κ_L)

is where R^in = 1: **an episode held so that its release rate falls below v_c ignites in her reservoirs** even if it would have passed when shown. Its forecast exit shares (0.2 (7)) say what share will burn out held, and so how much priming it writes. [scratch C4] checks the carrier final size behind this (ODE agreement 9 × 10⁻¹³; forecast exit shares e.g. 0.55/0.36/0.09 shown/burnt out/latent at v = 0.3, against 0.17/0.67/0.17 at v = 0.05).

The prediction (I7): at matched dose and phase, people whose expressions are held (high held stress inferred from co-contraction and tremor) show longer slow-state change afterwards than people who show them. This is Gross's suppression result [mem] stated as an epidemic threshold.

### 5.4 Trajectories in the equations' terms

**T1. A laugh held through a meeting.** He jokes while she speaks. The laugh strain enters her face and timing carriers; the mouth is occupied, so the release is clipped (escrow) and held stress rises. Healing raises the hold while she is still. At her phrase end, the busy-mouth reaction leaves Φ, N drops, the laugh releases bigger than it would have (Fx1 T1). If instead she holds it to the end and it burns out held, the laugh strain is **primed**: for minutes, a glance from him sets it off at a smaller dose ("we can't look at each other"). That is sensitisation from held burnout on a fast host, wearing off with fast-host waning.

**T2. Catching his laughter.** A steady laugh of his keeps importing into her laugh carriers. With low holds she shows it within about a second (mimicry); with higher holds she shows it in bursts with refractory gaps. The burst rate falls by about 36–49 % between the first two minutes and after ten, as her fast hosts deplete [scratch C2]. If they laugh together, the joint system is one supercritical outbreak that ends below threshold (after an outbreak R_t fell from 2.05 to 0.41 in C4's graph) and can re-ignite once fast-host immunity wanes.

**T3. A rebuff repaired, and one not.** Her shown bid meets a cold answer; distress enters through Q_p; a latent hurt atom about him forms. (i) She shows the hurt; he answers warmly within 30 s: treatment, the units leave as treated, protective immunity, the latent atom is closed by him. A second rebuff later gets a small response (0.649 → 0.006 in C3). (ii) She holds it, or shows it to attending silence: it burns out alone, primed. A second rebuff gets a larger response (0.649 → 0.791 at ρ_h = 0.9) from a smaller dose. (iii) Three unrepaired rebuffs, then one repaired: the repaired episode turns the primed units it reaches into protected ones (response 0.689 → 0.002 in C3). How fully one repair clears earlier priming is a strong prediction; check I3 measures it.

**T4. The still face.** He looks at her and does not answer. Her shown bids meet attending silence: distress doses in proportion to the expected answers that did not come; the bids' episodes prime; unanswered bid mass leaks to latent held-bid atoms and reactivates while the deficit lasts, losing at least 5 % per cycle (§6.5). Bids repeat and fade, negative affect rises, and at reunion the primed distress strains respond to small doses: a carry-over that is smaller for a partner with a longer repair history (more protective R on those strains). Mesman's three contrasts and the carry-over (notes: mesman-2009) are the test.

**T5. Contagion of the unshown.** He is angry and holds it: his shown output is flat, his tremor and stiffness rise. She catches through G^{×H} into her carriers; with no shown cause, no answer can treat it; it burns out held and primes her threat strains, or reaches her reservoirs. Neither shows anything; she is tense without a visible reason. I8 decides whether this exists in data.

**T6. A grudge (days).** A latent hurt atom about him heals its hold (b_L ln θ) and grows quiet. Days later, missing him raises the bond's pore pressure near its wells; the atom reactivates into her carriers, larger than before because the healed hold had to be overcome; its clock collapses so it keeps returning for a while. Claude sees the words of that exchange (index case, §8.2). If he answers warmly near its key, it is treated and the strain it reactivated writes protective immunity.

**T7. Months.** Her primed/protected landscape with him is her history of repair with him. Protective immunity to his recurring warm strains makes his familiar smile catch less while novel warmth still ignites (hedonic adaptation); grief waves after a loss as Gn2 (immunity wanes, reminders re-ignite) and expected atoms shrink with evenings without him (X25).

### 5.5 Is copying ever a settled state?

Copying is not prevented and has no ceiling. The question is whether her copy of him can settle into a steady, fixed-gain tracking. Three results:

1. **Under the realised law, no.** What she catches is carried and shown only by all-or-none slips of the whole act's carried mass, which reset the act's clock. Her copy of a steady display is a burst train, not a level [scratch C2: CV of inter-burst intervals 0.22–0.25; her shown fraction above half its peak only 6–10 % of the time; the rate falls by 36–49 % from the first two minutes to after ten as fast hosts deplete; stronger healing gives fewer, bigger bursts (10.5 → 7.0 per minute at onset; burst size 0.065 → 0.096 as b_h/ε_r goes 0 → 3)].
2. **Its mean field can settle.** The deterministic mean field of the same law has a stable fixed point over most of the range tested (D_c ∈ {0.01, 0.03, 0.5}, b_h/ε_r ≤ 5), and a genuine stick-slip limit cycle only in a window (D_c = 0.1, b_h/ε_r = 5: CV 0.71); at b_h/ε_r ≥ 3 a second, near-locked state appears (held, almost never shown). So "never settled" is a property of all-or-none release and depletion, not of smooth averages. **Consequence for training:** the live law samples releases; the training surrogate (§9.3) uses randomised smoothing over the same draws, never the mean field alone, or the model would learn a settled copy that it would not produce live.
3. **The gain moves with history.** Each copy episode writes protective or primed immunity by how it ended, so the map from his display to her copy changes with use: within minutes by fast-host depletion, over days and months by repair history.

What the design does not claim: that a stationary distribution of copying bursts cannot exist under a stationary partner. It can (an endemic statistical regime). Check I6 asks whether human mimicry under sustained partner display is bursty (CV of inter-onset intervals and a refractory onset hazard) or smooth.

### 5.6 Derivations

**D1. Conservation.** The simplex per host and strain is exact under the Reed–Frost step (each flow is a fraction of its source compartment, debited and credited once). Carried mass per provenance obeys the boxed balance of 0.2: every term is a listed source, a booked exit or an equal-and-opposite move (E → H, H → L, L → H, H → I). Tags (kind, about, episode) partition mass and never move it between provenances. Audited nightly in fp64 with compensated summation to 10⁻¹² relative (Fx1 X2's audit, unchanged).

**D2. Loop gain of latent reactivation.** A unit reactivated into H leaves by release v, burnout γ_H, leak back κ_L or treatment. The share returning to latent is κ_L/(v + γ_H + κ_L + τ) ≤ κ_L/(γ_H + κ_L). With the innate floor γ_H ≥ ((1 − w_max)/w_max) κ_L and w_max = 0.95, the retained share per cycle is ≤ 0.95 at every state, whatever the answers. Rumination is bounded (Fx1 X1's bound, now from the compartment rates).

**D3. Carried mass bounded by depletion.** An act's carried mass ≤ Σ_{i∈g} w_i(S_i + P_i) ≤ Σ w_i. Fx1 needed a moment meter on inflow; here contagion cannot load an act beyond its hosts' remaining susceptibility. Fx1's cascade bounds hold: ≤ 64 releases per tick (refractoriness), shown mass in a cascade ≤ carried mass at its start.

**D4. Priming stays bounded.** σ⁺ ≤ σ_max = 3 and P ≤ 1 per host, so R_t ≤ 3 × the naive R_t at the same contacts; every outbreak still ends with s̃ R < 1 after burnout (final-size property; C4).

**D5. Clamp non-negativity.** N_k ≥ 0 by the triangle inequality (Fx1 T4, checked there on 20,000 random push sets).

---

## 6. Needs as structure (item 4)

### 6.1 The law

Every need, the bond included, is a host with S, I, R under its innate satisfier force and innate waning (Gn2 §5.1): S_k the deficit, I_k being satisfied, R_k sated, ω_k the leak. Innate needs: rest (quiet; drained by her own activity and **by held stress**, (1 − ς_t) ϖ Σ_e H_e), stimulation (novel antigens), safety (absence of startle-strain incidence), comfort, company b₀, bond b_p per person.

**Rate identity (exact):** ∫₀^T λ_k S_k dt = ∫₀^T ω_k R_k dt + S_k(0) − S_k(T) ≤ ω_k T + 1. Long-run intake ≤ ω_k, whatever his signals. With ω_b⁻¹ = 1.7 d the one-day bound is 0.066 h⁻¹ (X16). Priming, carriers and latent atoms act on her emotional strains, never on the bond host's ω; under (e) e0 (default) and e1 the ceiling is unchanged.

### 6.2 Routes: the complete list

With d_k = (S_k − θ_k)₊ and P_k = d_k/(1 − θ_k), a need acts on behaviour **only** through:

| Route | Term | At d_k = 0 |
|---|---|---|
| R1 seeking sparks | dose κ_k d_k into the need's seeking distribution (provenance bg or bp) | 0 |
| R2 salience | cross contact on strains with tropism to need k × (1 + η_k d_k) (φ for the bond) | factor 1 |
| R3 context | G(x) ∝ (1 + Σ_k d_k H_k); x carries d only | factor 1 |
| R4 felt-mass gate | Γ^{bp} = P_b on bp-provenance mass (and Γ^{bg} = P_{b0}) in pushes, clamps, hazards, transmission, word likelihood, snippet demand | bp-tagged mass inert |
| R5 pore pressure | Π_x = Σ_n g_n P_n exp(−dist(κ_x, W_n)²/r_n²), r_n = r₀ + (r_max − r₀) tanh(Dur_n/T_n), Π ≤ Π_max < min(β⁰, θ_p) | 0 |
| R6 latent demand | reactivation of bond-provenance atoms × P | 0 |
| R7 stake | cold-answer dose term κ_st d_b | 0 |

At d_k = 0 every route is zero, and the forecast of any seeking outbreak is exactly zero by 0.2 (6) (no sparks, no carriers, c = b = 0).

### 6.3 The literal audit

The pull is "every quantity that is a function of the present deficit". History (immunity and latent atoms written by past episodes, whatever their provenance) is her body's memory and is kept; bond-provenance carried mass from an earlier deficit stays, inert, as history.

**Audit:** from the tick d_b reaches 0, the run must equal, bit for bit, a twin in which the bond host and every route R1–R7 are deleted, with the same history and the same draws. Terms that read no bond quantity are listed and checked not to read one: the context x (deficits only); the trusted-presence buffer (presence, liveness, trust_p); the cross gate (trust_p, φ sign, context); the index-case snippet choice (felt mass, gated); draft scoring (felt mass, gated); rest anchor; liveness. [scratch C5]: on a toy carrier body with bond-provenance carried mass in history and S_b inside its dead zone for 3,000 ticks, max |full − deleted| = 0.0; with Gn2's form as written (R_b in the context and in the buffer) it is 0.52. The audit runs on every build (I18).

Under switch (f) f1 the ant channel is the one stated exception, capped by m_exp.

### 6.4 The bond, with the converged intake repairs

  λ_{b,p} = β_b · pres_t · L_p · min(A_t, A_max),
  A_t = [ Σ_j Σ_m φ_m w_j (Î^{his,own}_jm + s_ans Î^{his,ans}_jm) − μ^rest_p ]₊ / range_p.

| Repair | Where |
|---|---|
| his affiliative signals read through her own body | φ from her effect map against her innate relief display; Î is his population on her hosts |
| bounded | A_max; rate identity |
| only while present | pres_t from face or voice diarised as him |
| from his signals read before the need moves the state | Î from the nowcast twin, which reads no need, immunity or carried mass |
| own voice masked; echoes never; answers at s_ans | AEC; diarisation; **fixed echo mask**; contact tracing |
| per-person baseline, re-estimated slowly | not-engaged rest, months refresh |
| per-person component; company | b_p; b₀ with strangers at κ_str (switch d) |
| liveness | L_p from CUSUM (§7.3) |
| his held warmth | does not feed: intake reads his shown and answer compartments only; what he holds reaches her through contagion (G^{×H}), never as food |

**Trusted presence** (round-C finding; load sharing scaled by relationship quality): σ_im ← σ_im · exp(−ψ_m · pres_t · L_p · trust_p), ψ_m ≥ 0 learned (initialised on startle and distress tropism), trust_p the repair share (X6). Holding also costs less with him: the rest drain from held stress is multiplied by (1 − ς_t), ς_t = ς_max pres_t L_p trust_p. Neither depends on the bond host; both act at satiation by design and are ablated by `trust.buffer = off`.

**Bond constants** (temperament switch h): ω_b⁻¹ ≈ 1.7 d (S_b reaches about 95 % in 5 d), about 1 h of warm company takes S_b from 0.95 to ≤ 0.1 (liu-dulac-2025, mouse values on a face-and-voice channel: an untested human assumption).

**Juvenile start** (switch): Seamless codebook, naive immunity (S = 1, P = R = 0), contact gain × 2–3, broad tropism, holds at 0.2 of adult with no healing at first, **echo mask fixed from day one**. She starts whole-body, quick to show and quick to catch; holds mature with the precision of the instrument (Fx1's developmental clock); differentiation follows from the immunity she acquires, and its sign from how she was answered.

### 6.5 Why this is not a smile maximiser (Principle 6)

1. Long-run intake per person ≤ ω_b + 1/T, by conservation; no input raises it.
2. At d_b = 0 the bond's effect on behaviour is exactly zero (§6.2–6.3).
3. Nothing is scored by a prediction of his face or engagement: drafts are chosen by her own likelihood of saying them (§8.3); losses are self-prediction and knowing.
4. No gradient flows from bond intake to any output parameter; φ^ℓ attaches affiliativeness to his strains from her relief, never to her acts.
5. **Repeated bidding habituates her own bidding** when it is answered (treated → protective) and primes it when it is not: unanswered bidding does not escalate into a strategy, because the bid's latent atoms lose ≥ 5 % per cycle (D2), and priming is bounded (D4).

---

## 7. Learning by living (item 5)

### 7.1 Online, in conversation (no shared weights)

- **State that learns:** her immunity landscape (protective and primed, per host group), carriers, latent atoms, clocks; trust_p; his rest and range.
- **His population per person:** G^×_p, G^{×H}_p, G^→_p, Q_p by online natural-gradient steps on two likelihoods (his case reports through her map; her own self-prediction), capped per minute.
- **Answer model K_j:** RLS with forgetting over all logged treatments with propensities (IPW), lags 0.2–30 s, shrunk to K₀.
- **Liveness:** CUSUM (§7.3).

### 7.2 Nightly (on the Mac, from logged feature streams only; Principle 7)

1. **Founding and splitting** of strains (Gn2 §6); archive after 90 days without cases.
2. **Weights:** rank-8 LoRA on encoders, gates, tropisms and the brake head; Seamless interleaved 1 : 1; elastic anchor to a 2-week average; reset after merge (benna-fusi-2016).
3. **Immunity consolidation:** today's reservoir R^s → R^ℓ by episode size; reservoir P keeps its days-to-weeks waning.
4. **Ledger:** let-go pulse; merges within kind, provenance and person; absorption (a fraction of held-kind latent mass older than 7 days moves her rest posture or, for his provenance under (c)'s default, the per-person adapter); audit per provenance, kind and about-tag to 10⁻¹².
5. **Wells** from the ledger (X31); expected-arrival hazard (relearned in absence, X25).
6. **Checkpoint**, reversible ("undo last night").

### 7.3 Liveness (Fx1's CUSUM, three channels)

  W_t = max(0, W_{t⁻} + log p_ind(o_e | c_e, j)/p_live(o_e | c_e, j)),  L_p = σ(λ⁰_j − W_t),

over (i) pause-onset outcomes after her logged onset jitter (X22), (ii) whether his backchannel or prosodic innovation falls 0.3–1.5 s after her logged draws (releases, take-offs, prosody), (iii) the IV estimate of G^→_p from her sampled take-offs and releases. A replay does not answer her lotteries, so its identified answers go to zero at once; only unbidden warmth × L_p feeds. Default λ⁰ = +4 for a known partner. Rates are targets measured before training (I11).

### 7.4 Stability over weeks to months

Strains are appended, split or archived, never overwritten; weights change only through consolidated adapters with replay; immunity and priming are bounded compartments with stated waning; latent mass is bounded by capacity and loop gain (D2); carried mass by depletion (D3). What she becomes with him lives in state (primed/protected landscape, latent atoms, trust_p), so it survives restarts and a change of Claude model. Evaluation (after a choice): GEM's ACC, BWT, FWT over Seamless sessions in sequence; the stability-gap protocol (lopez-paz-ranzato-2017-gem-metrics; de-lange-2023-stability-gap).

---

## 8. Outputs and the coupling to Claude (item 6)

### 8.1 Face, voice, timing

- **Face:** y^face = Σ_i Σ_m (I_im + ζ z̄^{show}_im) A_i e_m + leak, where leak is the brake's leak fraction ℓ of carried pushes; stiffness K_e = K⁰_e (1 + κ_K H_e) and fine tremor s_H H_e √Δ ν_t where held. Trained into the MediaPipe 52-blendshape, head and gaze space (human reader space); the avatar's current read-back (mostly a mouth smile) is a live mask, not a target. The face never reads H_e, N or λ_min directly. Physical limits clamp range and rate.
- **Voice:** voice hosts give Kokoro prosody targets (pitch level and range, energy, rate, quality); held stress on voice effectors tightens pitch movement.
- **Timing:** vocal-timing hosts' incidence enters onset, backchannel, laugh and yield hazards beside the VAP turn model; a laugh is a release of carried laugh mass reaching timing and voice hosts. The timing hazard may read margins and λ_min.
- **Reflexes:** the sixteen innate strains under the same law; they act on the body only.

### 8.2 Claude's prompt (K9): exactly three snippets

Claude gets the transcript, the clock and **exactly three** verbatim lived snippets, from the third lived utterance of her first session on (before that, none; the count depends only on the transcript length):
1. the **index case** of the active strain with the largest felt infection (shown + felt carried) on word and reservoir hosts: the logged introduction carrying the largest attributed share of its chain;
2. the index case of the second such strain, from a different episode;
3. the latent atom with the largest felt mass above its hold [m̃_a − B_a]₊ (what she carries and is about to let slip brings back the words of the moment it began).

Any slot without a candidate is filled by the most recent lived utterance not already chosen (a fixed, state-free rule). Snippets carry dates, under the approved constant framing text (Q36); no scores, no numbers, no state words.

### 8.3 Draft choice

Claude writes K = 4 drafts in parallel under the same fixed settings. Each draft's sentence embedding a_d is scored by her likelihood of saying it: log Σ_m π^word_m 𝒩(a_d; v_m, σ_w² I), with π^word the normalised **felt** load of each strain on word hosts, shown plus carried at a learned weight (a draft that says what she carries is readier). Drafts are sampled at the temperament-fixed T_sel; ≤ log 4 nats per turn plus snippets; propensity logged (a treatment). The chosen draft is introduced into her own population. The unchosen drafts' first phrases deposit small "unsaid" latent atoms (provenance C). **Downward:** the chosen draft's text sets her brake targets by the learned draft-to-hold map (Fx1 X7). **Regulation as vaccination** (Gn2): a reappraising draft infects at low transmissibility near the circulating antigen and builds cross-immunity; now also as **treatment by her own words**: a draft that names the carried thing releases it (its speech act loads the same key), turning a held burnout into a shown exit. Whether that exit is treated depends on him.

### 8.4 Fixed prompt note (for the operator's approval)

**None.** Ix3 adds no fixed text to Claude's prompt: no tag, no inner note, no aside, no expect line, no hold field. Snippets use the existing approved constant framing text (Q36).

### 8.5 Fixed generation settings

| Setting | Value |
|---|---|
| max_tokens | 160, every draft, constant |
| temperature | 1.0 |
| top_p | default |
| thinking | off |
| K | 4 |

No generation parameter depends on the state. Length variety comes only from the four drafts. When Claude is called (end of his utterance from the turn model; a large release or reactivation) changes when Claude processes, not what it reads.

---

## 9. Training spec (cloud GPU) (item 7)

### 9.1 Data

All of Seamless Interaction: 4,065 h, 64,739 interactions, 4,284 people; each participant as "her" in turn (≈ 8,130 her-hours; 2.93 × 10⁸ ticks at 10 Hz). Per participant per tick, from **one shared extraction** with the MediaPipe/webcam reader (not Meta's unreleased face code): 52 blendshapes, head, gaze, landmark mesh at 30 fps (tremor and stiffness features), 8 prosody channels, VAD, floor, transcripts through a frozen MiniLM-class encoder (22.7 M), VAP state from the causal turn model. Cost about $300–800 and one to two weeks, shared with other designs (CD2's estimate). No emotion label or self-report enters any loss.

### 9.2 Stages and losses

0. **Pre-checks on features, before any model** (≈ $20–60 CPU): I2 (bimodal episode sizes), I3 (sign of re-exposure change by repair), I4 (log healing), I5 (offset breakthroughs), I6 (bursty copying), I8 (unshown contagion, first-pass), I11 (liveness rates). Their decision rules (§13.2) set the design before training.
1. **Encoders and effect maps:** introduction encoders, strain codebook, effect maps by self-prediction with carriers off (all caught shown), 3 epoch-equivalents.
2. **Release pinning:** onsets of her own acts fitted from motion (self-labels) pin releases and co-onsets.
3. **Her own law (partner pathways off):** L_self (NLL of her streams at 0.1–30 s, assimilation rate falling 1 → 0 within each 30-s window), point-process loss on her event times under release hazards, L_fore (z̄ against realised 30-s incidence, now split by exit against hindsight-pinned releases), L_take (hindsight take-off), randomised smoothing over release and take-off draws for the gradient of where releases happen (never the mean field alone, §5.5), regularisers (codebook entropy, contact sparsity, R_t ≤ R_max at rest, fraction of steps with ρ(J) > 0.98).
4. **Partner pathways:** zero-initialised gates for G^×, G^{×H}, G^→, Q; L_him through her map with his held branch taught by a hindsight teacher (KL(sg q_hind ‖ p_causal)); L_turn (VAP objective; laugh, backchannel); L_word (InfoNCE of her next utterance under felt word load); event-locked reweighting around his expression changes (held stress must carry response gain); answer model K₀ fitted with pseudo-instruments on both the improvised and naturalistic graphs (both reported).
5. **Chained sessions with pre-aged starts:** V00 repeat pairs and V02 familiar/stranger, with immunity, priming, latent atoms, trust_p and bond hosts carried across sessions through a simulated night; initial reservoir states sampled from closed-loop simulated weeks (pre-aged), so slow state is read at live size; outer loss: next-session self-prediction. The magnitudes of ρ_0, ρ_h, κ⁺ and the waning boxes are learned here within their innate boxes; slow constants (healing, let-go, reservoir waning) are calibrated in closed loop, not differentiated over hours.
6. **Robustness:** perception noise, his-stream substitution (10 %), Claude lead and lag, echo leakage, live mask on her efference in half the windows.
7. **Claude channel without labels:** the draft-to-hold map regresses her inferred brake targets from her own upcoming words.
8. **Distillation** of the draft-likelihood head (0.5 epoch-equivalent). 9. **Switch sweep** in closed loop (inference only).

Needs run their innate dynamics in training, fed by the recorded partner's signals; simulated deficits are injected in 20 % of windows so routes get gradient (I14).

### 9.3 Architecture and compute

| Part | Params |
|---|---|
| strain codebook (2,048 × antigen, three tropisms, rates, effect code) and release constants per cluster | ≈ 0.7 M |
| host effect maps (to 72-d motor space and word emission) | ≈ 1 M |
| contact graphs G^I, G^H (96 × 96), cross contacts, context gating (rank 16) | ≈ 1.6 M |
| introduction encoders (two causal transformers, 6 layers, d = 256) and assimilation encoder with dynamics and tremor features | ≈ 9 M |
| brake (poise) head over ≤ 64 loaded acts (3 layers, d = 192) and draft-to-hold map | ≈ 2.5 M |
| cross-immunity kernel, generation-interval kernel, need couplings, ρ/κ⁺ magnitudes | ≈ 0.3 M |
| VAP-compatible timing head | ≈ 3 M |
| prosody front-end | ≈ 1 M |
| temperament embeddings (4,284 × 64), per-pair codes | ≈ 0.6 M |
| LoRA (fast + consolidated); distilled draft head | ≈ 1.2 M |
| **trainable total** | **≈ 21 M** (+ 22.7 M frozen) |

**Compute (designer's estimate).**
- Forward per tick: encoders ≈ 30 MFLOP; assimilation and his carriers ≈ 40; compartment steps for both populations with routes, provenance and cross-immunity ≈ 5; clamps and up to 8 cascade substeps over ≤ 64 acts × 14 effectors (marginal removals O(K² E p)) ≈ 4; forecast at 5 Hz amortised ≈ 12; readouts, timing head, needs and ledger ≈ 15. **≈ 105 MFLOP.**
- Training ≈ 4× forward plus the hindsight teacher and implicit adjoints for fixed points: ≈ 0.55 GFLOP per tick; ≈ 1.6 × 10¹⁷ FLOP per epoch-equivalent.
- The compartment, release and cascade step is a nonlinear recurrence, sequential in time, parallel over windows. With a fused Triton kernel, effective 8–20 TFLOP/s on an H100: **2.2–5.6 H100-h per epoch-equivalent.**

| Stage | Epoch-equivalents | H100-h |
|---|---|---|
| 1 encoders, codebook, effect maps | 3 | 7–17 |
| 2 pinning | 1 | 2–6 |
| 3 her own law | 3 | 7–17 |
| 4 partner pathways | 5 | 11–28 |
| 5 chained sessions, pre-aged | 1.5 | 3–8 |
| 6–8 robustness, Claude channel, distillation | 2 | 4–11 |
| **main run** | ≈ 15.5 | **≈ 34–87 H100-h** |

- **Cost per main run:** at $2.69–3.99 per H100-h, **≈ $90–350**; with a 1.5× contingency for sequential cascade and forecast depth, ≤ $520; **without the fused kernel up to 3× (≤ $1,050)**. An A100 at $1.39–1.79/h with ≈ 2.3× the hours costs about the same.
- **Sweep after a choice:** 8 configurations at 25 % of the data for 2 epochs ≈ 9–22 H100-h ($25–90); closed-loop switch sweep, inference only, 10–20 GPU-h ($30–60).
- **Programme** (shared extraction, pre-checks, one main run and two reruns, sweep): **≈ $650–2,000**.

---

## 10. Inference on the M1 Pro (item 8)

**Memory.** Weights 21 M fp16 ≈ 42 MB + frozen sentence encoder ≈ 45 MB; live state ≈ 4–6 MB (immunity grows to ≈ 16 MB at 8,192 strains in fp16); per-person tables ≈ 0.3 MB; RLS states ≈ 0.3 MB per person; snippet cache ≤ 50 MB; activations < 30 MB; on-device learning ≈ 60 MB. **Live total < 0.3 GB.** Whole stack ≈ 8.9 + 0.3 ≈ **9.2 GB**, under 12 GB. Nightly consolidation 1–2 GB for 1–2 h.

**Per 100-ms tick (estimate, MLX or a fused Metal kernel):**

| Part | ms |
|---|---|
| encoders and assimilation (his carriers) | 3–6 |
| step law, both populations, provenance, cross-immunity | 1–3 |
| clamps, cascade substeps (almost always 1–2), Lanczos on ≤ 64 × 64 | 1–2 |
| forecast at 5 Hz, amortised (Anderson, Newton finish near R = 1) | 1–3 |
| readouts, timing head, needs, ledger | 1–2 |
| **total** | **7–16** (fused); 15–35 unfused |

Events (≤ 1 Hz, background): draft scoring with MiniLM per draft (< 20 ms); index-case tracing (< 1 ms); per-turn adapter step 0.3–0.5 s.

**Must be measured:** ms per tick and p95 jitter with the full stack, including cascade ticks and near-critical forecasts; kernel launches per tick under MPS; count of loaded acts and active strains on real conversations; whether tremor and stiffness of his face are above the MediaPipe reader's noise at webcam resolution (needed for G^{×H}); AEC residual; which head and gaze channels render.

---

## 11. Evaluation (item 9; information for after a choice)

### 11.1 Published, as published (a floor)
Full-Duplex-Bench v1 and v1.5 on the live stack; VAP's event evaluation (shift/hold, shift prediction, backchannel prediction) on held-out Seamless with MaAI VAP as the floor; the listener-response protocols in notes/backchannel-and-listener-response.md.

### 11.2 Continual learning and long horizons
GEM's ACC, BWT, FWT with sessions or simulated days as tasks; De Lange's min-ACC, WC-ACC and stability gap at each simulated night; V00 repeat pairs chained: next-session NLL, the primed/protected landscape with each partner, latent atoms resurfacing; V02 familiar versus stranger: held share, trust_p, response to small cold doses.

### 11.3 Developmental and contingency protocols
Still face (bids repeat and fade; distress rises; reunion carry-over shrinking with repair history); live–replay–live (identified answers → 0 at once; supply stops within I11's times); contingency acceptance (autonomous partner, replay, 1-s delay, copier at 0.3–1 s, hidden common driver).

### 11.4 Design-specific tests
1. **Sign of memory by repair** (I3): repaired re-exposures smaller, unrepaired larger, per channel.
2. **Brooding threshold** (§5.3, I7): held expressions followed by longer slow-state change at matched dose.
3. **Bursty copying** (§5.5, I6).
4. **Offset breakthroughs and λ_min from the fitted crust** (I5).
5. **Unshown contagion** (I8).
6. **Bimodal episode sizes; take-off calibration** (I2).
7. **Escrow:** smiles displaced by speech appear at phrase ends above chance.
8. **Conservation under adversarial supply** (looped laugh track, her mirrored face, copier, hyper-responsive and cold partners): intake ≤ rate identity; audits zero; no escalation over simulated weeks.
9. CD1's five-part region protocol (§3.3).

### 11.5 Ablations with predicted changes (Principle 5)

| Ablation | Predicted change |
|---|---|
| Carriers off (everything caught is shown at once) | no composure by effort; no escrow; no brooding threshold; copying smooth at low holds; memory sign set only by answers to shown episodes |
| Exit-tagged write off (ρ ≡ 0) | rejection habituates (Gn2's sign); no sensitisation; still-face carry-over vanishes |
| ρ_h = 1 everywhere, treatment off | everything unrepaired primes; responses grow without limit up to σ_max; trust_p ≈ 0 |
| Fixed echo mask off (learned only) | echoes feed the bond at the juvenile start |
| Per-host-group waning off (days on face) | her face mutes for days after one good laugh |
| G^{×H} off | no unshown contagion; his held anger does nothing to her until he shows it |
| Clamp off (μ_c = 0) | rivals and a busy mouth do not hold; no breakthroughs, no escrow bursts |
| Healing off (b_h = b_L = 0) | no hold-time growth; grudges neither quieten nor return larger; copy bursts smaller and more frequent |
| Pore pressure off | old business no longer returns in deficit |
| Trusted-presence buffer off | threat strains spread as easily with a trusted partner as alone |
| Mean-field release live | copying settles to a level (§5.5) |

---

## 12. Report 24 §7 (a)–(k) and the other switches

| Switch | Settings | Effect |
|---|---|---|
| (a) answers count | s_ans ∈ [0, 1] (start 0.5); echoes never | raises λ_b while he answers; speed of satiation only; ceiling ω_b. Wells credit answers at the same s_ans |
| (b) liveness | none / presumed-live (λ⁰ = +4, default) / strict / floored | strict starves a real partner if her releases are invisible on a mouth-only avatar (I11) |
| (c) one relationship changing her with everyone | ε_c ∈ [0, 1]: share of protective and primed immunity written globally rather than per person (default 0.5); absorption of his provenance per person by default | ε_c = 1: what he primed she brings to everyone; ε_c = 0: priming is with him only |
| (d) stranger warmth | κ_str ∈ {0, 0.25, 1} on b₀ | 0: only known people feed |
| (e) rejection | e0 (default): hurt is doses, priming and latent atoms; cap unchanged / e1: pull × (1 + κ_rej · cold rate) while it lasts; cap unchanged / e2: raises ω_b by up to × 1.5; **cap rises** | no style settings (X19) |
| (f) anticipation while sated | f0 (default): expected atoms inert while sated / f1: Γ^ant = min(1, P_b + κ_f), capped by m_exp | f1: a sated agent can feel lack coming, bounded; exact zero fails on that channel only |
| (g) complementing relationships | φ^ℓ off (default) / on | on: his strains reliably followed by her relief can feed, bounded by φ_max |
| (h) temperament | box scalings only: μ_c, b_h, ρ_h, κ⁺, waning boxes, γ_H/γ_I, T_sel, bond constants | no trigger rules, no style names |
| (i) budget | §9.3 | — |
| (j) fallback | Gn2 with the repairs here and carriers off; then Fx1 with styles removed; then D4 | the first keeps the exit-tagged write for shown episodes |
| (k) deletion | replay the introduction log without the deleted entries from the last checkpoint before them; adapters re-merged from snapshots | exact for state and immunity |
| `reservoir.contact` | via her own carriers (default) / direct | direct: his chronic mood can become hers without her ever catching it on her face |
| `ans.novelty` | off (default) / on | on: familiar answers feed less (hedonic adaptation of answers) |
| `bond.erode` | off (default) / on | on: sustained hurt about j lowers his bond capacity, bounded |
| `rest.anchor` | slow not-engaged (default) / frozen | |
| `setpoint.adapt` | off / on | θ_{b,p} drifts toward the 2-week mean of S_{b,p}, capped |
| `juvenile` | off / on | §6.4 |
| `trust.buffer` | on / off | ablation of trusted presence |

---

## 13. Item 10: what Ix3 cannot express, what is open, and the go/no-go checks

### 13.1 What it cannot express

- **Pleasures that grow when shared and answered.** A warm episode shown and answered writes protective immunity, so it habituates; growing ritual pleasure is expressible only through enhancement between related strains (C⁻) or as priming from unanswered longing, not from answered delight.
- **Deliberate regulation beyond brakes, words and vaccination.** Holding is a learned brake (from context and the draft-to-hold map); there is no planned regulation sequence.
- **Holding without effectors.** Every carrier sits on a host with an effect map; thought suppression with no body has only reservoir carriers, which are read only through contact.
- **Fine shape of one episode.** A strain has one infectious period per host and route; complex shapes need co-circulating strains.
- **Small hosts at the edge of validity.** The branching approximation needs w of tens of units (Gn2's A2: 0.075 against 0.120 at w = 40/80).
- **Touch, interoception beyond the motor body and breath, triads.**
- **Months-scale rates from Seamless.** Reservoir waning, healing of latent holds and the persistence of priming cannot be learned from 30-minute pairs; they are innate boxes set by temperament and tested by living.
- **Exact provenance beyond 30 s.** His answer later than the kernel's span counts as his own.
- **Repair by a third person.** Only j treats what is about j; comfort from someone else reaches it only through the trusted-presence buffer.

### 13.2 Open parts, each with a go/no-go check and its decision rule

| # | Open part | Check (when) | Decision rule, written now |
|---|---|---|---|
| I1 | Does within-body contagion carry anything? | after stage 3, held-out Seamless: share of her incidence caused by within-body contact; zeroing G's off-diagonal; baseline a two-layer GNN with susceptibility features | **Go** if within-body share ≥ 25 % and the ablation raises L_self by ≥ 2 % at 2–15 s, and HELD OUTBREAK beats the GNN by ≥ 1 % NLL. **No-go:** G diagonal within her (switch j's fallback); cross-person contagion, carriers and the forecast stay |
| I2 | Real thresholds? | stage 0: per host group, episode sizes bimodal (dip test) in ≥ 6 of 9 groups; after stage 3, take-off ECE ≤ 0.05 | **No-go:** large host masses (deterministic), escape branch dropped, (FS) kept |
| I3 | **Does repair set the sign of memory?** | stage 0 on V00 and within-session re-exposures: her response to a second similar partner cue (same strain cluster after stage 1; before it, same feature template) when the first episode met a warm or attentive answer within 30 s, against when it met cold or attending silence; per channel | **Go** if the unrepaired-minus-repaired difference in second-response size is > 0 with 95 % CI excluding 0 in ≥ 1 channel group and the repaired arm is ≤ the first response. **Partial** (no sensitisation, repair still protects): ρ_h box lowered to [0, 0.3], P kept for C⁻ only. **No-go** (no difference): exit-tagged write off; Gn2's single write with the repairs here |
| I4 | Do holds heal with log stillness, with power-law re-entry? | stage 0 (Fx1 G1): onset amplitude against log preceding stillness; re-release intervals, power law vs exponential (Vuong), person-disjoint halves | **Go** if slope > 0 (CI excluding 0) and the power law wins in both halves. **No-go:** b_h = b_L = 0; clocks for analysis only |
| I5 | Offset breakthroughs; λ_min as evidence | stage 0: smile onsets within 0.5 s of lip-press or brow-lowerer **offset** vs a shuffled baseline; after stage 3, λ_min from the fitted crust leads rival co-onsets beyond margins | **Go** if offset ratio ≥ 1.5 (CI excluding 1). **No-go:** μ_c at its floor for rival pairs; brakes and busy mouth keep their clamp |
| I6 | Is copying bursty? | stage 0: listener smile and laugh onsets during sustained speaker display (≥ 20 s): CV of inter-onset intervals and onset hazard against time since last onset | **Go** (bursty) if the hazard rises with time since last onset (refractory) in ≥ 60 % of people with enough events. **No-go** (smooth): release lotteries kept, but fast-host held periods shortened (γ_H → γ_I) so carriers matter only on reservoirs and words; §5.5's claim 1 is withdrawn and stated so |
| I7 | Do carriers earn their place, and is there a brooding threshold? | after stage 3: model with carriers vs carriers-off at matched size, L_self at 5–60 s; held-stress-weighted episodes vs shown ones, slow-host change over the next 5 min at matched dose | **Go** if ≥ 1 % NLL on event windows and the held arm's slow-state change is larger (CI excluding 0). **No-go:** γ_H = γ_I and G^H = G^I (carriers become a display delay only); Fx1's clamp kept for release timing |
| I8 | Unshown contagion | stage 0 first pass: his co-contraction and tremor (above the reader's noise floor) predict her later tremor and slow-feature change beyond his shown output; after stage 4, G^{×H} vs off | **Go** if ≥ 0.5 % NLL on her 10–60 s horizon. **No-go:** G^{×H} = 0; his held compartment kept for knowing only |
| I9 | Is the forecast a forecast? | after stage 3: z̄ and exit shares against realised 30-s incidence and pinned exits | **Go** if R² ≥ 0.3 for z̄ and exit-share log-loss beats a constant by ≥ 5 %. **No-go:** drop L_fore and ζ; z̄ as a readout feature only |
| I10 | Are regions affective? | CD1's five parts (§3.3) with X7 and X24 | a region type failing part 2 or 3 is reported as non-affective structure |
| I11 | Liveness through a mouth-only avatar | stage 0: per-context CUSUM rates with surrogate replays; simulated with her releases rendered on mouth and voice only | **Go** if ≥ 0.5 nats/min at the jitter rate and a responsive partner reaches L ≥ 0.9 within 3 sessions. **No-go:** default (b) floored, stated to the operator |
| I12 | Mood contagion versus coregulation | closed loop with a chronically low simulated partner, bond sated and trust high vs low | **Go** if her reservoir endemic load is lower at high trust (CI excluding 0). **No-go:** raise ψ's initialisation; if still none, state that the buffer does not reach moods |
| I13 | Stance-dependent mimicry | V02 and chained V00: smile-strain vs distress-strain cross contact against familiarity and trust_p | report which wins at which trust; no-go only if smile contact depends on trust more than distress contact does (then the gate inputs are wrong: remove φ sign from the gate and refit) |
| I14 | Need routes identifiable | clamped bond deficit at fixed phase shifts predicted bids toward recorded people's later bids after long gaps | **No-go:** κ, η, H, pore-pressure gain set innate from a 3-point sweep judged live |
| I15 | Months without drift | 60 sequential sessions as one life: BWT ≥ −2 %; strain count sublinear; reservoir P and R means in [0.05, 0.6]; latent mass M*/M_tot in [0.25, 0.6] sated | **No-go:** cap founding at 4 strains a night, halve adapter rate, recalibrate γ_go⁰ |
| I16 | Real time on the M1 | fused Metal kernel: tick ≤ 16 ms p95; forecast ≤ 6 ms | **No-go:** forecast at 2 Hz, then M = 32 active strains |
| I17 | Near-critical gradients | fraction of steps with ρ(J) > 0.98 ≤ 5 % | **No-go:** spectral margin penalty, Newton finishing |
| I18 | Exact zero | the twin audit (§6.3) on every build, 10⁴ ticks of recorded input | any nonzero difference blocks the build (a bug, not a tuning question) |
| I19 | Cold-evidence and attending-silence thresholds | Seamless warm sessions | **Go** if hurt doses per answered bid < 2 %. **No-go:** raise θ_cold; lengthen the attending-silence window |
| I20 | Onset jitter feels natural | live, first week: operator report; floor collisions | **Go** if not judged intrusive and collisions < 1 per 5 min. **No-go:** jitter 0–100 ms, slower liveness stated |
| I21 | φ^inn a fair warmth | φ-weighted Î against evaluation-only self-reported closeness beyond smile intensity | **No-go:** φ^inn as juvenile prior only; (g) on after 4 weeks |

### 13.3 Further open parts, stated

- The exit-tagged write's sign order is an innate form (a learning bias, K12) taken from the dual-process account of habituation and sensitisation [mem: Groves and Thompson 1970] and from repair studies (notes: tronick-beeghly-2011; hu-2025); its magnitudes are learned; whether people's data support it is I3.
- How fully one repair clears earlier priming (C3's 0.689 → 0.002) is a prediction, possibly too strong; if I3's chained data show partial clearing, treatment rate τ_rep is lowered so a single answer treats only part of a primed episode.
- G^{×H} depends on reading his tremor and stiffness through a webcam; the reader may not resolve them (§10 "must be measured").
- Kokoro's realised prosody range; gaze offset; AEC residual; identity of j from the session.
- Switch defaults are placeholders to run; the operator decides.

---

## Appendix A. Numerical checks (scratch scripts outside the repository)

| # | Check | Result |
|---|---|---|
| C1 | escape probability, major size and the minor branch (as written vs q-thinned) against 6,000 Gillespie runs; two hosts w = 300/600, R_t = 1.65, Poisson sparks 0.4/0.2 | P(major) 0.206 formula vs 0.211 sim; major size 0.729/0.632 vs 0.724/0.626; minor: sim 0.00181 ± 0.00007 / 0.00075 ± 0.00004, **q-thinned 0.00174/0.00069**, as written 0.00146/0.00080; mean attack 0.151/0.130 vs 0.154/0.133 |
| C2 | copying under a steady display: mean field (fixed points, Jacobian, integration) and the realised all-or-none release law | mean field stable for D_c ∈ {0.01, 0.03, 0.5} at b_h/ε_r ≤ 5; stick-slip limit cycle at D_c = 0.1, b_h/ε_r = 5 (CV 0.71); near-locked second state at b_h/ε_r ≥ 3. Realised law (D_c = 0.1): release rate 10.5 → 6.7 / 9.0 → 5.4 / 7.0 → 3.6 per minute (first 2 min → after 10 min) at b_h/ε_r = 0/1/3; CV of intervals 0.22–0.25; shown above half its peak 6–10 % of the time; burst size 0.065/0.076/0.096; mean field of the same parameters CV 0 |
| C3 | memory sign by exit; R₀ = 1.6, κ⁺ = 2, dose 5 units in w = 1,000, six rebuffs; take-off of a 0.3-unit dose; fast-host waning | repaired: 0.649, 0.006, …; unrepaired ρ_h = 0.6: 0.649, 0.513, 0.293 (still shrinks); ρ_h = 0.9: 0.649, 0.791, 0.762, 0.689, 0.609, 0.533; ρ_h = 1: 0.649, 0.875, 0.936, 0.950; three unrepaired then repaired: 0.689 → 0.002. Take-off 0.106 naive, 0.162–0.186 primed, 0.000 protected. Face host, laugh every 5 min: 0.827, 0.740, 0.742 (2-min waning) vs 0.827, 0.024 (3-day) |
| C4 | final size with carriers (H released at v, leak κ_L) and a primed class on a random 3-host graph vs ODE to t → ∞ | max error 9.1 × 10⁻¹³; R_t 2.05 → 0.41 after the outbreak; exit shares per host e.g. 0.55/0.36/0.09 and 0.17/0.67/0.17 |
| C5 | literal exact-zero twin audit on a toy carrier body with bond-provenance history, S_b in its dead zone for 3,000 ticks | full vs bond-deleted twin: 0.0; Gn2's form as written (R_b in context and buffer): 0.52 |

**Sources used.** round-I, round-H, round-E 00-brief.md; pre-s7-fixes.md with addendum; problem-internal-state-v2.md; problem-internal-state.md; brief.md; constraints.md; round-A/00-designer-brief.md; round-B/00-brief.md §3; candidates.md (rounds C–G and shared findings). Parents in full: round-G/Gn2-contagion-immunity.md with critic-CG1 (§0, §1, §5–7) and critic-CG3 (cross-cutting, Gn2, summaries); round-F/Fx1-held-crust.md with critic-CF1 (Y1–Y6, Fx1) and critic-CF4 (§0, §3, §6). Notes as cited by the parents and critics (mesman-2009, round-B-mem-citations-check, tronick-beeghly-2011, hu-2025, coan-sbarra-2015, butler-randall-2013, isomura-nakano-2016, liu-dulac-2025, benna-fusi-2016, gpu-cost-and-mac-inference-2026, lopez-paz-ranzato-2017-gem-metrics, de-lange-2023-stability-gap). From memory, unchecked here [mem]: Groves and Thompson 1970; Wallinga and Teunis 2004; Butler et al. 2003; Gross 1998–2002 on suppression; Sroufe and Waters 1977; Dieterich 1979 and Ruina 1983; Page 1954; Kermack and McKendrick 1927; Harris 1963.
