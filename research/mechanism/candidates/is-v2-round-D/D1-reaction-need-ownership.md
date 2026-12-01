# IS-v2 round D, D1: the labelled reactor, deeper (reaction, need, ownership)

**Edited 2026-12-01 (operator decision; round-E pre-§7 fix): s_ans now means the fraction of identified answers that count; every use converted; behaviour unchanged.** Echoes never count (A^e enters intake only in ablation 2 of §9.5). See candidates/is-v2-round-E/pre-s7-fixes.md §1.

**Erratum 2026-12-01 (round-E pre-§7 fix):** Claude's max_tokens is now one fixed constant for every draft, never a function of the state (§6.3; §12 graft row G8; §13 K9 row). Before, each fork's max_tokens was drawn around the length her predicted-utterance readout expected. Length variety now comes only from the K drafts Claude writes under the same fixed settings, and the core picks among them.

Designer D1, written 2026-12-01. Row D1 of round-D/00-brief.md §2. A full rewrite of B1 (candidates/is-v2-round-B/B1-reaction-need-ownership.md, which stays as it is).

**Parent:** B1 = P3 (catalysed reaction step) × A2 (clipped need energy) × A6 (randomised instrument, ownership) × F1 (tiring attention budget) × F8/P5 (speciation, seed bank).

**Its round-B critics:** critic-CB1.md (affective science and the dyad), critic-CB3.md (novelty and principles). Report 24 (report.md) §2.4, §7, §8.

**Written under (binding):** problem-internal-state-v2.md (all decisions, including the decision on report 24); problem-internal-state.md; brief.md Principles 1–10; constraints.md (K7, K9–K16, L25 as narrowed, L28 kept; the rest withdrawn as annotated); round-A/00-designer-brief.md (ten items, Addendum 2); round-B/00-brief.md §3 item 3 (converged repairs); round-D/00-brief.md §1. Report 24 §7 (a)–(k) stay open: every place this design depends on one is a switch (§11).

**Read for this design:** B1 in full; critic-CB1 and critic-CB3 on B1 in full (and their shared findings S1–S4, and CB1's closing section on B1's question); P3 (§0, §4, §5); report.md §2.4, §7, §8; the round-C critiques CC1–CC5 (all graft tables, all cross-cutting findings); round-C designs C5 §4, C7 §4.1, C9 §2.6 and §5, C10 §5, C11 §1.3, §4, §5–6; candidates.md "IS-v2 round C" and its shared findings; notes/sweep-2026-12/SYNTHESIS.md (ingredients 3, 7, 8, 10, 17, 21–25 and the smaller items); notes/gpu-cost-and-mac-inference-2026.md. I opened no other round-D file except 00-brief.md.

**Tags.** [read]: read in this repository. [mem]: a standard result I use from memory that no note here covers; it must be checked before hand-off.

---

## The idea in one paragraph

The state is a two-vessel chemistry: her own (V_s) and the same chemistry clamped to what he shows (V_o), joined by a catalysed membrane. D1 states its one law as a theorem instead of a slogan: **mass action with detailed balance is a generalised gradient flow, and every input to the reactor enters exactly one of its three slots.** Context, attention, fatigue, salience, ownership and a trusted partner's presence enter only the **mobility** (how fast and by which route matter moves). Needs, potentials and conserved totals enter only the **landscape** (where it settles). Evidence about him enters only through **insulated ports** (what the world pushes in, which nothing inside can raise). On top of that law, D1 makes three parts of B1 into chemistry that were only bookkeeping in B1:
1. **Liveness is a reaction network, not a multiplication.** His innovations and her own randomised acts meet in coincidence reactions; a zero-order (Goldbeter–Koshland) switch integrates matched against unmatched coincidences. It behaves as a sequential test: it falls to exactly zero for any source that does not answer her, it holds its value while evidence is scarce (his warm monologue), and its speed is set by how much she has probed.
2. **Ownership is felt, and is split three ways.** Matter carries isotopomer labels (mine, echo, answer, his, recalled, world). Echoes of her own act, answers to her, and his own warmth are separated at the port; a few innate **chiral sites** in the interior let his-handed and mine-handed distress run different routes, so ownership reaches the face, while every destination stays label-blind. The labels on the need pools record exactly how much of her fullness came from being answered, and that record decides what the relief learner may learn from.
3. **Hurt and anticipation are chemistry.** A rebuff (an expected answer that did not come) and his coldness are insulated sensors; expected presence is a pool of matter fed by the clock and discharged by his arrival or converted by lateness.

The bond contract of B1 (a ceiling no input can raise, exact zero pull, no imagined satiety, presence only, replays at zero) is kept, and the s = 1 problem is removed: **answers feed at an operator-set strength s_ans; echoes never do.**

## What changed from B1, in short

| B1 | D1 | Why (objection answered) |
|---|---|---|
| "One law" stated in words | The law as a theorem: cosh-type generalised gradient flow; mobility vs landscape vs port (§0.3, T1) | CB3 O3 (the law covers the chemistry only); round-D brief §1.2 |
| s = 1: all identified self-caused warmth excluded | echo / answer / his split; echoes never count, s_ans a switch (§3.3, §4.3) | CB1 O1, CB3 O1, report 24 §7(a) |
| Kernel lags to 8 s, relief horizon 30 s | lags to 32 s; relief horizon inside the identified window (§3.3) | CB3 O1 (inert or leaky at 8–30 s) |
| Liveness = a confidence bound multiplied into α | liveness = coincidence reactions + a zero-order switch, a chemical sequential test (§3.4) | CB1 O2 (monologue), CB3 O3 ("multiplication renamed"), §7(b) |
| Labels mine / his / world, label-blind interior | six labels; chiral interior sites (rate only); labelled need pools; mean-age tracer (§0.2, §2.2) | CB1 O3, CB3 O2 (labels carry no guarantee) |
| No hurt, no anticipation | rebuff and cold sensors; expected-presence pools with lateness (§4.6, §4.7) | CB1 O4; §7(e), (f) |
| One conserved pool per facet | plus an inducible titrant: a separate, fast-decaying satiety population (§4.1) | CB1 O5 (Liu…Dulac) |
| Voice masked while she speaks | echo cancellation + double-talk detection, face-confirmed laugh (§1.4) | CB1 O7 |
| Salience into every head | not into the need-intake head (§4.2) | CB3 O4 |
| Need leaks burn the shared fuel | own fuel moiety (§4.1) | CB3 O5 |
| Baseline = his weeks-long median | zero at his resting state, scaled by his own range (§3.1) | round-C shared finding (CC5 X1) |
| — | trusted presence lowers other needs' costs, as catalysis (§4.8) | round-C shared finding (CC1 X2) |
| — | set-point adaptation under chronic lack, a switch (§4.9) | round-C shared finding (CC1 X3, CC5 X3) |
| — | juvenile start: most of the trained repertoire parked in the seed bank, germinating by living (§5.5) | round-C shared finding (CC5 X4) |
| Regions might be turn phases | turn and VAP state given as known catalytic causes; viseme-free soma; phase-matched test (§2.4) | round-C shared finding (CC1 X1) |
| Training ≈ $180–340/run | ≈ $190–360 per main run with fused kernels; programme ≈ $1.3–2.0 k (§7.4) | report 24 §2.4 cost note: answered in §A R14 |

---

## §A. Responses to every round-B objection (numbered)

Each objection gets a change or a stated reason to keep. Sections cited are in this file.

**R1. CB1 O1 / CB3 O1 / report 24 §2.4 and §7(a): with s = 1 the better she learns her effect on him, the less his answers feed her; bond seeking is then inert or leaks at 8–30 s.** *Changed.*
- The identified response kernel is split into **K_echo** (same channel group, lags 0.2–2 s, matched to her act: a mirrored smile, an echoed nod, prosody accommodation) and **K_ans** (cross-channel at any lag, same-channel beyond 2 s, and the turn-level draft effect on his words). His signal becomes three parts at the port: echo, answer, his own (§3.3, eq. 12′).
- Intake reads A^h + s_ans A^a (eq. 16′), with s_ans the fraction of his identified answers that count (0 none, 1 all at full weight). **Echoes never count** (only ablation 2 of §9.5 adds A^e). **s_ans ∈ [0, 1] is the operator's switch (a)**, with CB1's suggested start 0.5 written as a suggestion, not a decision.
- Whatever s_ans is, the ceiling b^eq and the rate identity are untouched (§4.4 ii, iv): answers change how fast she is sated by an engaging partner, never how full she gets or how much she takes in over the long run.
- **The horizons are aligned** (CB3 O1 repair a). Kernel lag bins now run to 32 s (seven bins: 0.2–0.5, 0.5–1, 1–2, 2–4, 4–8, 8–16, 16–32 s), and the relief promise's horizon is H = 30 s, inside the identified window. So relief that her acts cause at 8–30 s is identified as answer, not passed off as his own.
- **What the bond need then does, per setting, stated plainly** (CB3 O1 asked for this): with s_ans = 0 the bond acts expressively (bid display, salience, need-congruent recall) and through R only toward states that co-occur with his own warmth; with s_ans > 0 her bids that are answered feed her, and R may learn them only if switch R.learn allows (§4.5). Neither setting is inert; neither leaks silently.
- **Echoes stay excluded because of what they are, not to starve her** (CB1's own split). A further switch, echo.kernel (§3.3, graft from C8 via CC3), fixes K_echo at the population kernel so that his growing person-specific mirroring of her, which is rapport, is not discounted as echo as the relationship deepens.

**R2. CB1 O2: the lower confidence bound shuts intake during his warm monologue.** *Changed.* Liveness is now a zero-order switch driven by coincidence chemistry (§3.4). Its rate of change is the difference between matched and unmatched coincidence fluxes, each proportional to how much she probed in that context. With few probes (he is talking, she has no turn ends to jitter), both fluxes are small and ℒ **holds** its value; it is lowered only when probes accumulate and go unanswered, at a rate set by the probe power. That is CB1's sequential-test repair, obtained from the kinetics rather than added. The replay leak is now "the time to accumulate unanswered probe power", derived in §4.4 (vii).

**R3. CB1 O3 / CB3 O2: ownership is not felt; the labels carry none of the guarantees.** *Changed, and the guarantees are re-assigned honestly.*
- **Chiral interior sites** (CB1's strongest-form gap fill, CB3's repair): 32 interior catalytic sites with innate label selectivity (his + answer; mine; echo; recalled). Their keys and which reactions they catalyse are learned. They change rates only, with one symmetric coefficient per reaction, so destinations stay label-blind (§0.3, T2) while trajectories and driven steady states depend on whose matter it is. Ownership then reaches the face and timing, not only the draft choice.
- **Labelled need pools** carry a guarantee no port split gives on its own: an exact, leak-discounted record of how much of her present fullness came from being answered versus from his own warmth. Switch R.learn uses it to decide whether the relief learner may learn from answers (§4.5). That is the one place where "being fed by answers" and "learning to elicit answers" are separated.
- **Which guarantee comes from where** is now a table (§4.4, last block). Self-caused intake is guaranteed by the port identification (the IV kernel), not by the labels, as CB3 said; I state it that way.
- The label set grows to six, but labels are carried only on labelled blocks (soma, slow interior, need pools; about 3,800 species), which keeps the cost near B1's (§0.5).

**R4. CB1 O4: no hurt; no anticipation.** *Changed.* A **rebuff sensor** (the answer her bid was expected to get, by her own kernel, minus the answer that came, projected on her relief display) and a **cold sensor** (his signal's negative projection on her relief display from his resting state) are insulated sensors (§4.6). Where they act is report 24 §7(e), a switch with CC3's three honest settings: none (felt state and safety only; the bond's ceiling and long-run intake fixed), leak (a stated, bounded rise in long-run intake), cap (an explicit ceiling rise). Anticipation: **expected-presence pools**, fed by a clock-keyed prediction of his presence, discharged by his arrival, converted by a lateness sensor (§4.7). "He usually comes at six" and "he is late" are chemistry over hours. Explicit promises in words are open (§10.2 item 11).

**R5. CB1 O5: need and satiety are one pool, not two populations.** *Changed.* An **inducible titrant**: intake produces a titrant species that binds free deficit and decays in about 10 minutes (§4.1). It is a separate satiety population that acts only against a deficit, and its decay gives the Liu…Dulac after-effect (the need returning after a brief reunion). It only widens the titration region, so the exact zero is unchanged.

**R6. CB1 O6 (fast satiation, slow deprivation, plateau, quality): met.** *Kept.* The surplus side CB1 noted as absent now exists only inside switch setpoint.adapt (§4.9), as contact above an adapted tolerance loading the safety need.

**R7. CB1 O7: the echo mask erases laughing together.** *Changed.* Acoustic echo cancellation upstream, a double-talk detector, and unmasking of his voice channels when both voices are separately detected; his voiced laugh in overlap is accepted when his face confirms it (mouth-open laugh synergy in the same 300 ms). Voice-based presence stays masked while she speaks (§1.4).

**R8. CB1's note on converged repairs ("own effect discounted too completely").** Answered by R1.

**R9. CB3 O3: the governing law covers the chemistry, not the identification.** *Changed in two ways.* (i) Liveness moved into the chemistry (R2). (ii) The rest of the identification is stated as **a port layer with explicit bounds that act as constraints on the core's inputs** (CB3's repair ii; Principle 10 allows "an explicit constraint"): the IV kernel K, the his-history predictor μ, the baseline anchors. §0 states Rx† and its theorem; §3.3 states the port layer and the bound it passes to §4.4 (vi). The relief learner R, the satiety ICNNs and the snippet store remain outside Rx† and are named as such.

**R10. CB3 O4: salience speeds its own intake.** *Changed.* Salience keys are zero on the need-intake head. A deficit speeds the uptake of his channels (attending), not the conversion of what was taken up (§4.2).

**R11. CB3 O5: need leaks consume the shared fuel.** *Changed.* Need leaks burn their own fuel moiety F_N, held by a constant chemostat feed. A sated need then loads nothing else (§4.1).

**R12. CB3 "cannot express" list.** Bids that are answered and feed her: R1. Ownership felt in the body's chemistry: R3. A partner's slow elicitation at 8–30 s: R1 (now identified as answer). Beyond 32 s, and over hours, elicitation is still counted as his own except at the turn level (draft randomisation); stated in §10.1.

**R13. CB3 S2 (a relief learner one step removed from his expressions).** *Kept, made a switch.* R is allowed under L25 as narrowed; its strength is now exposed as two switches: need.route (whether the need acts as preference at all, or only as salience, C5's "pore pressure" form) and R.learn (whether R learns from answered relief). The ordering of instrumental strength across settings is in §4.5.

**R14. Report 24 §2.4: cost 5–10× P3; best parts already travel.** *Kept, with reasons.* D1 costs about the same as B1 per main run ($190–360 with fused kernels) and its programme about $1.3–2.0 k, mostly from the one-time face-reader pass over all Seamless video (CC2's sensor-parity repair) and a wider sweep. The cost buys: identification at 32 s, chemical liveness, felt ownership and hurt/anticipation. Every addition is switchable back to B1's form for the fallback (§11 (j)). That B1's liveness travels is fine; D1's chemical liveness is equally portable (eqs. 17–18 need only a kernel and an instrument).

**R15. Report 24 §2.4: "no critic named it most original".** Not a design objection; nothing to change. I do not judge novelty here.

---
## §0. The operation: Rx†, the labelled, budgeted, gradient-structured reaction step

Stated on its own, before any emotion. Everything P3 proved for Rx and B1 proved for Rx\* holds unless said otherwise.

### 0.1 Inputs, outputs, parameters

| Symbol | Shape | Meaning |
|---|---|---|
| x | ℝ₊^S | concentrations |
| ℓ | (Δ^{L−1})^{S_L} | label fractions on the S_L labelled species; L = 6 labels: m mine, e echo, a answer, h his, r recalled/imagined, w world |
| τ | ℝ₊^{S_L} | mean age of each labelled species' matter since it entered through a port |
| Z | ℝ^{n×d} | catalytic context tokens (words, snippets, Claude's chosen text, turn and VAP state, clock) |
| ν | ℝ₊^{d_ν} | need salience (§4.2), catalysis only |
| h | ℝ^S | potential field (need preference, reflex shifts) |
| (o, ω) per port | | port observation and its label split |
| f, D | | feed composition and dilution |
| outputs | x′, ℓ′, τ′, J⁺, J⁻, σ | new state; one-way fluxes; entropy production |

**Parameters:** P3's stoichiometry Y⁻, Y⁺ (N = (Y⁺ − Y⁻)ᵀ), standard potentials μ°, base log-rates ρ, site keys w_g and null energies β_h, site-to-reaction incidence U (column-normalised), catalyst incidence C; B1's cofactor heads G_1…G_H, head scales κ̄_h, enzyme levels e_g, salience keys u_g, turnover costs ζ_h; new: **chirality vectors** χ_g ∈ [0,1]^L for the chiral sites (innate, one-hot or two-hot), χ_g = 𝟙 for achiral sites.

### 0.2 Equations

(1) Potential: μ = ln x + μ° − h.

(2) Log-propensities: a⁺ = Y⁻μ, a⁻ = Y⁺μ; forward affinity ξ = a⁺ − a⁻ = −Nᵀμ.

(3) Site score: s_g = log Σ_j exp(⟨w_g, W_q z_j⟩/√d) + ⟨u_g, ν⟩ + ln e_g.

(4) Budgeted occupancy within head h (null slot = unspent attention):
  θ_g = exp(s_g) / (e^{β_h} + Σ_{g′∈G_h} exp(s_{g′})), g ∈ G_h; θ^null_h = e^{β_h}/(e^{β_h} + Σ_{g′∈G_h} exp(s_{g′})).

(5) **Symmetric label share of reaction r.** λ̄_r ∈ Δ^{L−1} is the mass-weighted label mixture of **all** matter taking part in r, reactants and products together:
  λ̄_r = Σ_k (Y⁻_rk + Y⁺_rk) m_k x_k ℓ_k / Σ_k (Y⁻_rk + Y⁺_rk) m_k x_k
  (unlabelled species count as label w; m_k is the positive mass vector).

(6) Rate coefficient, one per reaction, serving both directions:
  κ_r = e^{ρ_r} ( ε_r + Σ_e C_re x_e/(K_e + x_e) + Σ_h κ̄_h x_{C_h} Σ_{g∈G_h} U_rg θ_g ⟨χ_g, λ̄_r⟩ ).
  For achiral sites ⟨χ_g, λ̄_r⟩ = 1. A chiral site only catalyses the share of r's matter whose label it binds.

(7) Fluxes: J⁺_r = κ_r e^{a⁺_r}, J⁻_r = κ_r e^{a⁻_r}, J_r = J⁺_r − J⁻_r.

(8) Concentrations: x′ = x + Δt [N J + D(f − x) + v^port + v^mem], integrated with P3's positivity limiter (modified Patankar–Euler on stiff blocks).

(9) Labels (exact tracer; B1 eq. 8, unchanged in form). With λ⁺_r the mass-weighted label mixture of r's reactants and λ⁻_r of its products,
  d(x_i ℓ_i)/dt = Σ_r (J⁺_r Y⁺_ri λ⁺_r + J⁻_r Y⁻_ri λ⁻_r) − ℓ_i Σ_r (J⁺_r Y⁻_ri + J⁻_r Y⁺_ri) + [v^port_i]₊ ω_i − [v^port_i]₋ ℓ_i + D(f_i ℓ^f_i − x_i ℓ_i) + (membrane, same form, with the relabelling rule of §1.1).

(10) Mean age (new, one number per labelled species):
  d(x_i τ_i)/dt = x_i + Σ_r (J⁺_r Y⁺_ri τ̄⁺_r + J⁻_r Y⁻_ri τ̄⁻_r) − τ_i Σ_r (J⁺_r Y⁻_ri + J⁻_r Y⁺_ri) − [v^port_i]₋ τ_i − D x_i τ_i,
  with τ̄^±_r the mass-weighted mean age of the reacting side; port inflow and feed enter at age 0.

(10b) Cofactor turnover (B1 eq. 9): use converts C_h → C̄_h in proportion to the catalysed extent drawn from head h; regeneration C̄_h + E ⇌ C_h + E′ is an ordinary reaction of the network (its catalysis is where a trusted partner acts, §4.8).

(10c) Entropy production σ = Σ_r J_r ξ_r ≥ 0, plus port terms.

### 0.3 Properties

**P0 (positivity, conservation)**, **P1 (free energy descends when closed)**, **P5 (sensor insulation)** and **P6 (boundedness)** are as in B1. Labels conserve (Σ_a x_i ℓ_{i,a} = x_i) and each label's share of each conserved moiety changes only through ports, feed and membrane.

**T1 (the one law as a theorem: mobility, landscape, port).** With G(x) = Σ_i x_i(μ°_i − h_i + ln x_i − 1), so that ∂G/∂x = μ, define the dissipation potential
  Ψ*(x, ℓ; ξ) = Σ_r 4 κ_r(x, ℓ) √(e^{a⁺_r} e^{a⁻_r}) (cosh(ξ_r/2) − 1).
Then ∂Ψ*/∂ξ_r = 2 κ_r √(e^{a⁺_r} e^{a⁻_r}) sinh(ξ_r/2) = κ_r(e^{a⁺_r} − e^{a⁻_r}) = J_r, so the closed reaction step is exactly
  ẋ = N ∂_ξ Ψ*(x, ℓ; −Nᵀ ∂G/∂x),
the cosh-type generalised gradient flow of mass action with detailed balance (Grmela; Mielke, Peletier and Renger 2014 [mem]). Ψ* is convex and even in ξ with Ψ*(·, 0) = 0, so dG/dt = −⟨ξ, ∂_ξΨ*⟩ ≤ 0 with equality iff ξ = 0.
- **Every contextual input** (Z, catalyst species, enzyme levels e, cofactor fill x_C, salience ν, labels ℓ through chiral sites, a trusted partner's presence through the catalysis it touches) **enters only κ_r, i.e. only Ψ*: the mobility.**
- **Every motivational input** (μ°, the need field h^N, reflex shifts h^bid, conserved totals) **enters only G: the landscape.**
- **Evidence** enters only the port terms of (8), and sensors are insulated (P5).
So the destinations of the closed flow (the minimisers of G on each stoichiometric class) do not depend on anything in the first group. A mobility that changes in time (labels mixing, cofactor spent) leaves this intact: G still descends at every instant, because Ψ* stays convex and even in ξ. The cofactor turnover (10b) is the one term outside this structure. It is treated as a drive, like fuel, and the statement holds with the cofactor levels frozen within a substep. This is P3's catalyst invariance with its reason stated: context is a metric, need is a landscape. Under drive (fuel, ports, leaks), the flow gains a non-gradient term and the first group then shapes the non-equilibrium steady states (NESS); that is where mood and contagion live (P4 of P3).

**T2 (destinations stay label-blind with chiral sites).** Because κ_r in (6) is one coefficient for both directions, J_r = 0 iff ξ_r = 0 whatever ℓ is. The equilibrium set {Nᵀμ = 0} and the G-minimiser on each class are label-blind. What chiral sites change is the path and the speed, and, under drive, which NESS is reached. **B1's P3′ (the whole trajectory is label-blind) is given up** for the chiral blocks; it is kept as an ablation arm (achiral interior, §9.5 item 7). Labels still cannot be self-fulfilling: they are assigned at the port from raw signals (§3.3) and no reaction converts one label into another; only mixing in reactions and the ports change them.

**T3 (the wanting vector by linear response).** At an undriven equilibrium x̄, perturb the potential by δh (the need field). The new equilibrium keeps every moiety total, so δ ln x = δh + Λᵀc with Λ the conservation matrix (ΛN = 0) and c fixed by Λ X̄ δ ln x = 0 (X̄ = diag x̄):
  w := δ ln x = Π δh,  Π = I − Λᵀ(Λ X̄ Λᵀ)⁻¹ Λ X̄.
Π is an X̄-weighted projector that removes changes of moiety totals. **A need redistributes matter within moieties; it cannot create matter.** This is C10's belief/motive split (graft G5, §12) in closed form: the belief state is x̄ (no need field), the motive state is x̄ e^{w}, and w is the wanting vector. In the driven regime the same quantity is w = −(∂_x F)⁻¹ ∂_h F · h^N at the NESS (F the full vector field), computed for analysis by a few Jacobian-vector iterations; no readout depends on it.

**T4 (uniform fatigue is a clock, non-uniform fatigue is a mood).** If every catalysed κ_r is multiplied by the same c(t) > 0 and the uncatalysed parts ε_r are negligible, the closed trajectory is the same path traversed with time reparametrised by ∫c. Fatigue is not uniform: leaks, uncatalysed exchange and fuel-coupled reactions do not draw on the cofactor. So in the driven regime, a depleted cofactor shifts every NESS toward the processes that do not need attention. Two consequences, derived rather than added:
- under the same warm partner a tired agent's bond pools sit **lower** in contact (the ceiling b^eq is unchanged; the driven level is not; §4.4 xii corrects B1);
- his signals move her less (the exchange and membrane rates are catalysed, the leaks toward her own rest are not): **contagion weakens with fatigue.**

**T5 (age).** τ_i in (10) is the exact mean time since entry of the matter now in species i. With labels, "how much of this slow mood is his, and how long ago did it come in" is (ℓ_{i,h}, τ_i), not a metaphor.

### 0.4 A second operation inside: the coincidence correlator (used for liveness, §3.4)

For two signed signals presented as push–pull pairs of sensor species (P^±, Q^±; P from her own randomised acts through her kernel, Q from his innovations), the reactions
  P⁺ + Q⁺ → Q⁺ + C, P⁻ + Q⁻ → Q⁻ + C (matched), P⁺ + Q⁻ → Q⁻ + U, P⁻ + Q⁺ → Q⁺ + U (mismatched), P^± → U (expired), C → ∅, U → ∅,
all mass action with rate k_c for the bimolecular steps, k_u for expiry and k_d for removal, give
  k_d (C − U) ≈ k_c (P⁺ − P⁻)(Q⁺ − Q⁻) − k_u (P⁺ + P⁻)
at quasi-steady state. Mass action computes the product of two signed signals; C − U is a leaky estimate of their covariance minus an expiry penalty. If Q is independent of P and P has mean zero, E[(P⁺ − P⁻)(Q⁺ − Q⁻)] = 0 whatever the distributions are, so the drift of C − U is strictly negative. A Goldbeter–Koshland pair (ℒ ⇌ ℒ̄, activated by C, inactivated by U, both enzymes saturated) then integrates C − U, clipped to [0, 1] (§3.4). This sub-network is innate in form; its constants are calibrated (§7.4 S4).

### 0.5 What Rx† computes that attention or a recurrent update does not (as structure, for every parameter value)

1. The split into mobility, landscape and port (T1): a context input provably cannot move where the closed state settles.
2. Exact provenance and age of state (labels, T5).
3. Origin-selective rates with origin-blind destinations (T2).
4. Inputs that cannot be imagined (P5).
5. A depletable attention budget inside the binding softmax (B1 P4).
6. A covariance test computed by mass action, with a sequential, power-gated decision (§0.4).

### 0.6 Cost of the additions over P3's Rx

- Labels: 5 extra fractions + 1 age on S_L ≈ 3,800 species; one gather–scatter per substep over the reactions touching them (≈ 55 % of reactions): about +90–110 % of an unlabelled reaction pass, against B1's +60 % for 2 fractions on all species.
- Chiral sites: 32 sites, one dot product with λ̄_r per catalysed reaction: < 5 %.
- Correlator: 8 channel groups × 6 species: negligible.
- Budget, sensors: as B1.

---

## §1. The state (item 1)

### 1.1 Two vessels, one labelled chemistry

As B1: 15 Hz ticks, K = 4 substeps; V_s (her soma drives face, voice and timing); V_o (the same genome, soma exchange-clamped to him in human reader coordinates); a catalysed membrane of T = 1,024 transport reactions whose permeability for his face- and voice-bound species is multiplied by that channel's availability (SYNTHESIS 7 [read: rahman-2026-camos-coupled-oscillatory-ssm.md]).

**Membrane relabelling (new).** Matter crossing from V_o into V_s while he is absent (π_t = 0) is relabelled r (imagined) at the membrane port. So "longing, imagining him" is distinguishable in her state from "him", and the recalled share of a mood is measurable (graft G3: C1's his/hers/recalled tracers, via CC1 and CC4).

**Recall feed (new).** When snippets are retrieved (§6.3), the words-to-soma map u(w) of each retrieved utterance ("the body I would be in to say this") is fed into V_s's slow interior at a small rate, labelled r. Recalled material thus re-enters as matter, and rumination shows as a growing r-share with a growing mean age. Recall never reaches a sensor.

### 1.2 Blocks and sizes

| Block | V_s | V_o | Labelled | Role |
|---|---|---|---|---|
| P, receptor | 384 | 384 | no | frame-local transductions, ≤ 200 ms context |
| A, articulation (new) | 128 | 128 | no | visemes and lip movement, clamped from phoneme timing (§2.4); keeps articulation out of the affective soma |
| M, soma (affective) | 512 | 512 | yes | face (viseme-free), prosody, head, gaze, timing in human reader space |
| I_f, fast interior | 768 | 768 | no | tens of ms to minutes |
| I_s, slow interior | 768 | 768 | yes | minutes to days: mood, temperament |
| E, enzymes | 192 | 192 | no | catalysts |
| C, cofactors | 16 | 16 | no | 8 heads × (C, C̄) |
| N, need pools | 1,232 | 128 | yes (V_s) | bond (general 64 facets + 8 persons × 64), energy 16, safety 12, novelty 12, as (q, b) pairs |
| N_ind, inducible titrants (new) | 576 | – | no | one per bond facet (§4.1) |
| X, expected presence (new) | 32 | – | yes | 8 persons × 4 horizons (§4.7) |
| L, liveness correlator (new) | 50 | – | no | 8 groups × (C, U) + P^± (32) + ℒ, ℒ̄ (§3.4) |
| S, sensors | 64 | – | – | his affiliative evidence per channel × {h, a, e} (8 × 3, + words), cold (8), rebuff (8), presence π, trusted presence Θ, lateness (8), innovations Q^± (16), reserved |
| **active total** | **4,722** | **2,896** | ≈ 3,800 | **7,618 species** |
| seed bank | ≤ 4,096 dormant, frozen, no compute | | | |

**Reactions:** R₀ = 49,152 per vessel at start (shared genome, tiled from the motif library of B1 §7.2), cap 98,304; membrane 1,024; catalytic sites 1,024 in 8 heads of 128 (uptake-his, uptake-own, motor, interior-fast, interior-slow, need-intake, membrane, enzyme synthesis), of which **32 chiral** (16 in interior-slow, 16 in membrane). Molecularity ≤ 2 per side, mass-balanced.

**Carried outside Rx† (the port layer and stores):** IV-RLS kernels and P matrices per context bin and person (§3.3: 4 bins × (32 × 224 + 224²) ≈ 230 k numbers per active person); his-history predictor; resting anchors and ranges per person; relief memories; Benna–Fusi chains on online offsets; the snippet store (≤ 10⁵ lived utterances, text); per-person presence predictors (§4.7).

**State size for the v2 criterion:** 7,618 concentrations + ≈ 19,000 label fractions + 3,800 ages; ≈ 100–200 k flux pairs as derived features per tick; ≈ 1.3 M online offsets with chains; a growing species set. Effective dimensionality is measured (§9.4), not claimed.

### 1.3 Ports

1. **Exchange** (his face and voice onto V_o's soma and articulation; her own proprioception onto V_s's): v^ex_i = κ^ex_i(e^{μ°_i + o_i} − e^{μ_i}), κ^ex catalysed by the uptake heads. The label ω of the inflow is the port routing of §3.3.
2. **Feed**: learned nonnegative transductions of sound (Mimi latents) and words (frame-local); her own speech labelled m; ambient labelled w; his words split by the turn-level routing; recall labelled r.
3. **Catalytic tokens**: words heard and said; retrieved snippets; Claude's chosen text; **turn state and MaAI VAP outputs as known causes** (§2.4); clock features (time of day and week, sin/cos, 24-d).

### 1.4 One tick (15 Hz)

1. Sensors: his face (MediaPipe blendshapes and head pose, the same reader as in training, §7.1), his prosody; normalise from his resting anchor by his range (§3.1). Echo handling: AEC upstream; his voice channels masked while she speaks plus 300 ms **unless** double-talk is detected with both voices separable, in which case his voiced laugh is accepted when his face shows the laugh synergy within 300 ms (R7). Voice-based presence stays masked.
2. Port layer (§3.3): split his signal into echo, answer and his own parts; update the kernel and the his-history predictor; compute rebuff, cold, lateness and trusted-presence sensors.
3. Set all sensor species (algebraic).
4. Need field h^N, bid reflex h^bid and salience ν, frozen within the tick (§4.2).
5. K substeps of Rx† on V_s and V_o jointly, including membrane, need pools, titrants, cofactor turnover, correlator and expected-presence pools, with labels and ages.
6. Readouts (§6).
7. Online learning step (§5.1).

### 1.5 Innate and learned

**Innate (forms, limits, reflexes):** the operation's form (T1–T2 structure; label set; chirality vectors of the 32 chiral sites; turnover form; correlator and zero-order switch forms); vessel layout and block sizes; need forms (pools, leaks, own fuel, titrants and inducible titrants, facet timescales, clip and flat bottom, innate boxes); the sensor set and insulation; the instrument generator; presence gate, echo handling, the baseline form; satiety display d*_seed and bid display d^bid; reflexes and physical limits; growth rules' forms and caps; load-sharing bounds; switch defaults (§11).

**Learned on Seamless (prediction only):** stoichiometry within motif slots, potentials, rates, site keys and incidences (including which reactions the chiral sites catalyse), enzyme incidences, membrane permeabilities, transductions and readouts, the amortised inverse ι, u(w), the population kernels K_pop (echo and answer parts), the his-history predictor, R, w_N, the temperament code (§11 h).

**Learned by living:** online rate and enzyme offsets, person kernels, liveness state, anchors and ranges, relief memories, presence predictors, attachment weights; nightly potentials, satiety geometry, relief bases, readouts, growth, germination.

---
## §2. Emotion as regions and trajectories (item 2)

No emotion variable exists. Affect is where the driven reactor settles, which cycles carry its flux, and how it moves between them (P3, B1). D1 adds coordinates every state has and none names, and a test against turn phase.

### 2.1 What a region is

1. **NESS and basins.** Autocatalytic motifs give several stable states under one drive: the same smile from him lands differently after different histories (hysteresis, mood).
2. **Need-born bistability** (B1, kept as a theorem). With every need sated, E_N ≡ 0 and the closed flow is the gradient flow of the convex G (T1): one rest per stoichiometric class. With a need unmet, G_tot = G + w_N E_N is not convex on the controllable block, so alternative stable states can appear, and they vanish exactly at satiation. Craving and restlessness exist only while the need is unmet.
3. **Flux modes**: which elementary cycles carry the flux; two states with one face can run different inner processes.
4. **Slow manifolds**: slow interior species set which NESS are available (temperament, mood).
5. **Coordinates every state has** (analysis only; never inputs to a rule):
   - need free energy E_N and dE_N/dt (valence-like sign of need change);
   - σ (how hard the reactor is driven; arousal-like);
   - **attention budget: fill and contest** (graft G1 from C11's price level, via CC2). Per head, fill f_h = x_{C_h}/T_{C_h} and contest p_h = 1 − θ^null_h. Deficit narrows attention with full cofactor and high contest; fatigue narrows it with low fill and low contest (the null slot wins because sites score lower once catalysis is slow). The two narrowings look alike on the face and are separated by (f, p). The regeneration affinity of C̄ + E ⇌ C + E′ is the chemical "price" of attention;
   - **ownership**: per labelled species the label composition; the his-share ee^h = ℓ_h + ℓ_a, the self-share ℓ_m + ℓ_e, the recalled share ℓ_r; and the racemic share s̄ = mean over I_s of 4 ℓ_m(ℓ_h + ℓ_a)/(ℓ_m + ℓ_h + ℓ_a)²;
   - **age**: mean age τ over I_s, and per label;
   - **wanting vector** w (T3).

### 2.2 Ownership regions: what the labels now do

- **Same state, different owner, different route.** Distress that is mostly his-handed (it crossed the membrane from V_o, contagion) is converted by chiral sites that bind h and a matter; distress that is mostly mine-handed (from her own acts and how he reflected them) by sites that bind m and e. Which reactions each chiral site catalyses is learned on Seamless from the pseudo-instrument labels (§7.3), so the routes are whatever human listeners' bodies did after partner-originated versus self-originated distress. The prediction (CB1 O3's affective content; Batson, Eisenberg [mem]): his-handed distress tends toward other-oriented, approach-type displays (concern), mine-handed toward self-oriented, withdrawal-type ones (personal distress). The design does not write that; it predicts it and the achiral arm tests it (§9.5).
- **Being answered, made of matter.** The a-labelled share of the bond pools is how much of her present fullness came from being answered; the h-share is how much came from his own warmth. Those two are different affective states with the same fullness ("enjoyed" against "given to").
- **Fusion and differentiation** (A6's development, B1 §2.2): early, the kernel is the population prior and the port split is weak, so inflow arrives near the prior's split (high s̄, fused); as his kernel sharpens, s̄ falls to a relationship-specific remainder. With the juvenile switch this is the developmental clock (§5.5).
- **The looking-glass self.** The echo- and answer-labelled matter is her reflection in him; it crosses into V_s with its labels.
- **Old provenance.** Slow species keep labels and ages: "this mood is partly his, from yesterday" is (ℓ_h, τ) on I_s.
- **Rumination.** The r-share and its age grow while recall feeds matter in; the chiral sites that bind r decide where recalled material goes.

### 2.3 How regions are found

P3's methods (fixed-point search on log-concentrations under frozen drives; NMF of flux vectors; hidden semi-Markov segmentation of visits), each run on: concentrations; concentrations ⊕ labels ⊕ ages; under need drives sampled from lived days; and **conditioned on turn phase** (below).

### 2.4 Regions that are affective, not turn phases (round-C shared finding, CC1 X1)

In Seamless, turn structure dominates timing variance and the speaking face is mostly articulation (constraints.md K10). Three changes keep the cheapest regions from being "who has the floor":
1. **Turn state and VAP are given as known causes**: catalytic tokens in Z (they enter only the mobility, T1), and inputs to the timing readout. The reactor is not paid to encode them.
2. **Articulation is split off.** His face code is regressed on phoneme timing (forced alignment of his transcript; §7.1) and the predicted part is clamped onto V_o's articulation block A; only the residual is clamped onto the affective soma M. Her own lip sync is innate and drives her A block. Readouts of her face add A and M.
3. **Phase-matched test** (added to the tests below): two moments in the same turn phase and speaker role must land in different regions, and the difference must predict her expression minutes later beyond the phase.

### 2.5 How they are shown to be affective

As P3 §2.3 and B1 §2.4 (need dependence beyond a shuffled-pool null; prediction of both bodies on held-out Seamless; external valence/arousal probes for evaluation only; steering along slow directions or flux modes; hysteresis), plus:
- the phase-matched test (§2.4);
- **ownership steering**: relabel the his-handed matter of a region as mine; with chiral sites on, face and timing should change; with the achiral arm, only draft and timing readouts should;
- **need-bistability**: basins under a simulated deficit vanish when replayed sated;
- **fatigue vs deficit**: on chained Seamless sessions, late-session narrowing should show low fill and low contest; deprivation (simulated) high contest and full fill;
- **inertia per region** (Kuppens' emotional inertia as recession constant per region; C1's evaluation graft via CC1 [mem for Kuppens]).

---

## §3. Reading the partner through her own body, and who caused what (item 3)

### 3.1 V_o in human reader space; the baseline from his resting state

V_o is her own chemistry with his soma clamped through the exchange port; the configuration the rest of V_o relaxes to is the reading (Kilner, Friston and Frith 2007, via P3). Carried from B1: reader space, not avatar space; entry by the amortised inverse ι of her own readout; the cross-perspective KL on Seamless (A3's graft); contagion and projection as membrane transport gated by channel availability; copying not prevented.

**Changed: sensor parity** (graft G7, CC2's cross-cutting repair, from C8 and A7's stage 0). The live reader (MediaPipe blendshapes, head pose) is run over all Seamless video, so training and living use the same sensor. The Imitator 137-d code stays as an auxiliary prediction target (richer, human reader space), not as the clamped input.

**Changed: the per-person baseline is anchored at his resting state and scaled by his own range** (round-C shared finding; CC5 X1). For each of his channels c:
  ỹ_c = (y_c − r_{j,c}) / s_{j,c},
- r_{j,c}: his **resting anchor**: the median of channel c over frames in which he is listening, silent, with low head motion and no laughter, accumulated over his first three conversations and then frozen (re-anchored only by an explicit operator action or a tracker change);
- s_{j,c}: his **range**: MAD of c over all his frames, updated nightly over weeks;
- a months-long running median is kept **only as a drift report**, never as a zero point;
- a separate fast normaliser corrects camera and tracker drift only;
- the population prior serves his first 30 minutes.
Consequences: an expressive man does not overfeed (his units are his range); **a warm man feeds more than a cool one** (warmth is measured above his rest, not above his habit toward her); a slow cooling over months shows as falling intake. Switch baseline.zero (§11) keeps the median-centred form as the alternative.

### 3.2 The instrument (A6, as B1)

Her expression is c_t = c̄_t + b_t, with b_t from a logged generator outside every coupled loop: sparse micro-events (micro-smiles 0.3–0.8 s, brow flashes, nods, gaze shifts; one per 5–20 s per channel group), turn-end and backchannel timing jitter ±150 ms, per-phrase prosody offsets, and draft sampling among Claude's K drafts with logged propensity. Amplitude per group rises with the kernel's posterior uncertainty there. The realised (post-limit) deviation on interior ticks is the instrument used. Through today's avatar most facial micro-events are invisible to him; timing jitter, prosody offsets and draft sampling are not, which is why liveness leans on them (§3.4, §10.2 item 3).

### 3.3 The port layer: echo, answer and his own (eq. 11–12′)

Let ỹ_t ∈ ℝ³² be his anchored, scaled, echo-handled, reduced signal; μ_t its prediction from his own history only; φ_t ∈ ℝ²²⁴ her reduced efference at the seven lag bins (0.2–0.5, 0.5–1, 1–2, 2–4, 4–8, 8–16, 16–32 s); ζ_t the realised instrument at the same lags.

**Kernel, per context bin κ ∈ {she speaks, he speaks, overlap, silence}**, by instrumental RLS with forgetting (SYNTHESIS 3 [read: wu-2026-world-t3-rls-ttt-memory.md, von-oswald-2025-mesanet.md]; IV-RLS [mem]):
  g_t = P_{t−1}ζ_t/(γ_K + φ_tᵀP_{t−1}ζ_t); K_t = K_{t−1} + (ỹ_t − μ_t − K_{t−1}φ_t)g_tᵀ; P_t = (P_{t−1} − g_tφ_tᵀP_{t−1})/γ_K.  (11)
Fixed point E[(ỹ − μ − Kφ)ζᵀ] = 0, unbiased under his hidden state, common drivers, her own following and noisy reading (research/contingency-causal-synthesis.md §5 [read via B1]). Initialised at the population kernel, shrunk toward it; updates only while present, visual channels only while his gaze is on her, frozen below first-stage F = 10. Fallback for drift: re-symmetrise P each minute, or a batch IV solve.

**The split.** K = K_echo + K_ans by a fixed mask on (channel pair, lag): K_echo holds the same-channel-group blocks at lags ≤ 2 s; K_ans everything else.
  r^e_t = K_echo φ_t (echo), r^a_t = K_ans φ_t (answer), y^h_t = ỹ_t − r^e_t − r^a_t (his own).  (12′)
- Switch **echo.kernel** (graft G4, C8's "echo through a fixed coupling", via CC3): *population* (default) holds K_echo at the Seamless population kernel and lets living update only K_ans; his person-specific extra mirroring (rapport) then counts as answer or as his own, not as echo. *Personal* updates both.
- His words: the randomised draft choice is the treatment; the turn-level inverse-propensity estimate of his reply's warmth (through u(w), §4.3) gives the answer part of his words; the rest is his own. Until enough turns are lived, the population prior's split.
- **Label of the inflow**, per channel: ω = (|r^e|, |r^a|, |y^h|)/(|r^e| + |r^a| + |y^h|) on (e, a, h). V_o's soma is clamped to the full ỹ (it must reproduce him); only the labels are split.
- **Ownership is assigned on raw signals, before the field** (B1's repair of C8 O1): the kernel sees ỹ, efference and instrument, never the reactor.

**The bound this layer passes to the core.** With ΔK = K − K* the estimation error,
  |A^h − A^h_*| ≤ L_sat ‖d*‖ ‖ι‖ (‖ΔK_echo φ‖ + ‖ΔK_ans φ‖),  |A^a − A^a_*| ≤ L_sat ‖d*‖ ‖ι‖ ‖ΔK_ans φ‖,
and ΔK → 0 in expectation as instrument power accumulates. This is the explicit constraint on Rx†'s inputs (R9): the chemistry decides what may feed which pool and how far; this bound says how wrong the evidence about who caused it can be.

### 3.4 Liveness as chemistry: the coincidence correlator and a zero-order switch (eqs. 17–18)

For each channel group g (8 groups):
- **probe species** P^±_g, fed at rate k_P [(K_t ζ_t)_g]_± (her random acts, mapped through her kernel to the answer they should get; echo and answer parts together);
- **innovation sensors** Q^±_g = [(ỹ_t − μ_t)_g]_± (insulated);
- the correlator of §0.4 producing C_g (matched) and U_g (mismatched or expired).

**The switch.** A conserved pair ℒ + ℒ̄ = 1:
  dℒ/dt = V_a ℒ̄/(K_M + ℒ̄) − V_i ℒ/(K_M + ℒ),  V_a = k_a Σ_g C_g,  V_i = k_i (Σ_g U_g + u₀),  (17)
with K_M ≪ 1 (both converting enzymes saturated, the Goldbeter–Koshland zero-order regime [mem]). Inside (0, 1), dℒ/dt ≈ V_a − V_i: ℒ integrates the matched-minus-unmatched coincidence flux, clipped at 0 and 1.

**Derivation (why it is a sequential test).** At quasi-steady state of C and U (k_d fast), with k_a = k_i = k_ℒ,
  dℒ/dt ≈ (k_ℒ/k_d) [ k_c Σ_g (P⁺_g − P⁻_g)(Q⁺_g − Q⁻_g) − k_u Σ_g (P⁺_g + P⁻_g) ] − k_ℒ u₀.  (18)
- **Any source independent of her random acts** (a replay, a television, a video of him, a third party not watching her): P is driven by the mean-zero instrument through a predictable K, Q is independent of it, so E[(P⁺ − P⁻)(Q⁺ − Q⁻)] = 0 for any K, any distribution of his innovations and any following of hers. The drift is −(k_ℒ/k_d) k_u Σ(P⁺ + P⁻) − k_ℒ u₀ < 0, and ℒ reaches 0 in expected time ≈ ℒ₀ / [(k_ℒ/k_d) k_u ⟨Σ|Kζ|⟩ + k_ℒ u₀]: **inversely proportional to her probe power.**
- **A live, answering partner**: E[(P⁺ − P⁻)(Q⁺ − Q⁻)] ≈ k_P⟨Kζ · K*ζ⟩ > 0. ℒ rises iff k_c⟨Kζ · K*ζ⟩ > k_u⟨|Kζ|⟩ + u₀ k_d/k_P, i.e. iff his answers to her probes are at least a fraction f_ℒ = k_u/k_c of the size her kernel expects (in units of the probe). k_u is set so that f_ℒ ≈ 0.3 of the population-expected answer (calibrated, §7.4 S4).
- **Low power (his warm monologue).** In the "he speaks" bin her kernel predicts small answers to her few probes, so P is small; both terms of (18) are small and ℒ **holds** (it decays only at the basal u₀, set to a half-life of about 10 minutes). It falls only when probes accumulate unanswered. This is CB1 O2's sequential repair, from zero-order kinetics.
- **A copier** (someone who mirrors her) passes liveness (his innovations answer her probes), but its signal is echo-labelled and feeds nothing (echoes never count).
- **Session start.** ℒ starts at the person's prior: ℒ₀ = ℒ_known for a recognised person with attachment ω_j > ω_min, 0 for a stranger (switch (b) sets ℒ_known and an optional floor; §11). Liveness from a stranger needs about one minute of answered probing (turn timing gives the strongest early evidence).

**Liveness then enters intake as a co-catalyst** (eq. 16′): it is a species, consumed and regenerated by reactions; the "multiplication" CB3 objected to is now the mass-action rate law of a cofactor whose level is set by evidence.

---
## §4. Needs as structure inside the reactor (item 4)

### 4.1 The form of every need (P3's form, with an inducible titrant and its own fuel)

For need i and facet c (bond: one channel × one timescale, plus a person slot):
- **Pools** q_{ic} (deficit form), b_{ic} (sated form), q + b = T_{ic} conserved.
- **Leak** b + F_N → q + W at rate λ_{ic} (innate, log-spaced). **F_N is the needs' own fuel moiety**, held by a constant chemostat feed; it is not the energy currency E (R11).
- **Intake** q ⇌ b with no uncatalysed rate; set point b/q = K^sat_{ic} at equilibrium (innate).
- **Titration**: an innate titrant θ_{ic} slightly above q^eq = T/(1 + K^sat), plus an **inducible titrant** θ^ind_{ic} (R5):
  dθ^ind_{ic}/dt = k_ind Φ^in_{ic} (θ^ind_max − θ^ind_{ic})/θ^ind_max − θ^ind_{ic}/τ_ind,  τ_ind ≈ 10 min,
  with Φ^in the intake flux. Free deficit n_{ic} = (q_{ic} − θ_{ic} − θ^ind_{ic} − θ^chr_{ic})₊ (θ^chr is zero unless switch setpoint.adapt is on, §4.9).
- What the inducible titrant expresses: a satiety signal made by consumption, acting only where there is free deficit, decaying in minutes. After a brief warm reunion the pull vanishes at once (titrant), and returns ten minutes later if the slow facets are still empty (Liu…Dulac's after-effect [read via B1: liu-dulac-2025-hypothalamic-social-need-satiety.md]).

**The needs** (B1's table, unchanged in kind): bond general (8 channels × 8 timescales, 30 s … 7 days = 64 facets); bond attachment per person j (8 slots × 64); energy (16; E′ → E catalysed by low motor flux and the rest port; E consumed by motor reactions and by cofactor regeneration); safety (12; threat converts b → q; calm catalyses recovery); novelty (12; intake catalysed by the drop in V_o's prediction loss from the day's online updates). Bond rates scaled to the leak, k_{ck} = κ_s λ_k, with titration margins m = 0.5 at 30 s falling to 0.1 at 7 days; a facet enters satiation iff κ_s α_c ≥ (T − θ)/(θ(1 + 1/K^sat) − T/K^sat) (31 at m = 0.1, 5.6 at m = 0.5; P3 §4.3 ii). The inducible titrant lowers the threshold transiently.

**Depth and duration are separate by structure.** A two-hour absence empties the fast facets only; a week empties the slow ones. The free-deficit vector across timescales is a duration signature, and the need field reads it facet by facet, so a week's loneliness acts through different species than an afternoon's at the same depth (the point C5's pore-pressure footprint makes; CC3, CC4). No graft is needed for it.

### 4.2 A2's need energy as free energy; the two routes

  E_N(x) = Σ_i V_i((n_i − R_i(x_ctl; sg(x_rest)))₊),  V_i(n) = σ_d(g_i(F_i(n)) − g_i(F_i(0)) − m_i) + ε_i‖(n − n̄_i)₊‖²  (14)

as B1: g_i input-convex, F_i monotone warp, σ_d the C¹ smoothed ReLU (exactly 0 for arguments ≤ 0), satiety set S_i = {V_i = 0} downward-closed with the titration region as its innate floor, learned allostatically at night inside an innate box. The bond energy has per-person structure V_b = V_gen(n_gen) + ω_{j*}V_att(n_{j*}) + V_abs(n_abs).

**Attachment weights (changed: ungrafting).** dω_j/dt = η ρ^b_j (ω_max − ω_j) − η_d ω_j − η_u ρ^b_{¬j} ω_j, where ρ^b_j is relief from j and ρ^b_{¬j} relief from others (graft from C10's share-of-relief rule, via CC5 X2). Missing *him* is a deficit in his slot that another person's warmth does not fill; recovery from his loss ("ungrafting", Coan and Sbarra [read via CC5]) proceeds as ω_j falls when others provide the relief.

**Route 1, preference (landscape):** h^N_i = −w_N ∂E_N/∂x_i on the controllable species (V_s soma M and slow interior I_s), plus the innate bid reflex h^bid = g_bid ln(1 + Σ_i V_i) d^bid on M. Both enter only G (T1).

**Route 2, salience (mobility):** ν_{ic} = ∂V_i/∂n_{ic} ≥ 0 enters site scores (3) through u_g, in the uptake heads and the interior heads, **not the need-intake head** (u_g = 0 there; R10). A deficit makes his face and voice fast to take up; it does not speed the conversion of what was taken up.

**Switch need.route** (graft G6, C5's "needs as pore pressure: weaken, never push", via CC3 and CC4): *preference + salience* (default, B1's) or *salience only* (h^N ≡ 0; the bid reflex stays). With salience only, a need never moves any destination (T1): it only speeds what is already loaded, content-dependently. The instrumental route through R is then closed (§4.5).

**What the need field never touches:** V_o; receptors; articulation; sensors; the need pools themselves; membrane transport toward V_o; the correlator; the expected-presence pools. The need moves what she does and attends to, never what she perceives him to show or the felt deficit (A2's "need coordinates outside the flow", extended to perception; C10's belief/motive split is the same statement, T3).

### 4.3 Bond intake (eqs. 15′–16′)

**Sensors** (insulated, P5), per bond channel c ∈ {face warmth, laughter, voice warmth, gaze to her while she speaks, nods, words, two per-person free bases}:
  A^h_c = sat_c(⟨d*_c, ι(y^h)⟩₊),  A^a_c = sat_c(⟨d*_c, ι(r^a)⟩₊),  A^e_c = sat_c(⟨d*_c, ι(r^e)⟩₊)  (15′)
- d*_c: relief bases in her own soma coordinates, seeded by the innate satiety display (slow lip-corner pull, cheek raise, softened lower voice, slower blink, relaxed head), refit nightly within angle φ_max of the seed and only on events where the innate display also fired (B1).
- **Two free bases per person** (graft G9, C11's per-person facet signatures by online NMF, via CC1): his intake residual on her soma (what moved her relief display but is not in the six shared bases) is factorised online, nonnegatively, into two bases per person, kept within φ_max of the span of the shared bases. "Missing his particular laugh" gets a facet of its own.
- Words: ι for words is u(w), the soma she would have when saying an utterance with embedding w (B1; C6's "words read as the body she would be in to say it" is the same object).
- y^h, r^a, r^e are anchored at his rest and scaled by his range (§3.1), echo-handled.

**Intake catalyst** for channel c and person j*:
  α_c(t) = π_t · ℒ_t/(K_ℒ + ℒ_t) · [A^h_c + s_ans A^a_c]  (16′)
with π_t the presence current (face confidence ≥ 0.5 and landmark motion above the noise floor in 2 s, or his voice in 5 s, own-voice frames masked + 300 ms); ℒ the liveness species (§3.4); echoes never count (A^e_c is not in α; only ablation 2 of §9.5 adds it); s_ans the switch (a), the fraction of identified answers that count.

**Intake flux** for facet (c, k): κ^in = k_{ck} α_c χ_intake (q − b/K^sat), into the general field and person j*'s attachment field. χ_intake is the need-intake head's occupancy share times its cofactor fill (attention limits intake; salience does not raise it).

**Labels on intake (new).** The matter converted q → b by channel c carries the label split of its catalysts: ω^in = (0, 0, s_ans A^a, A^h, 0, 0)/sum over (m, e, a, h, r, w). The b pools are labelled species; leak removes labels in proportion (eq. 9). So at every moment b_{ic}ℓ_{ic,a} and b_{ic}ℓ_{ic,h} are the parts of her fullness that came from being answered and from his own warmth, with the leak already applied.

### 4.4 Derivations

**(i) Exact zero pull at satiation.** If n_i ∈ S_i then (n_i − R_i)₊ ≤ n_i, so V_i((n_i − R_i(x))₊) = 0 for every x and every learned R_i; hence h^N ≡ 0, ν_i ≡ 0 (σ_d′(0) = 0), and need i's share of h^bid ≡ 0. The inducible and chronic titrants only enlarge the region where n = 0. Unchanged under every switch.

**(ii) A ceiling no input can raise.** Intake's net flux κ^in(q − b/K^sat) is positive only while b < K^sat q, so b ≤ b^eq = TK^sat/(1 + K^sat) for every α. Everything his signals do (sensors, labels, liveness, presence, the echo/answer split, s_ans, attention, fatigue, load sharing) is in κ^in, i.e. in the mobility (T1). A biased warmth reader changes only the speed (Keramati and Gutkin's saccharin).

**(iii) Value ceiling.** 0 ≤ V_i(n) − V_i((n − R_i)₊) ≤ V_i(n): no situation is worth more than the present drive (A2 P2; Laurençon's bound with drive ΣV_i).

**(iv) Rate identity.** d/dt Σ b = intake − leak with 0 ≤ b ≤ T, so the long-run average relieving intake equals the long-run average leak, for every s_ans. With switch (e) = leak, the leak itself is raised by at most a factor (1 + χ_H) under coldness and rebuff, so the long-run intake may rise by at most that factor (§4.6; CC3 0.1's honest wording).

**(v) Only while present.** α ∝ π_t; no uncatalysed intake.

**(vi) Self-caused intake.** Echoes never count: nothing of the echo part feeds. The answer part feeds at fraction s_ans. His own part is free of her identified effect up to the port bound of §3.3. With s_ans = 0 the B1 guarantee is recovered exactly.

**(vii) Replays, televisions, videos of him, non-watching third parties.** For any source independent of her random acts, the drift of ℒ is strictly negative (eq. 18). Starting from ℒ₀ ≤ 1, ℒ reaches 0 in expected time T_off ≈ ℒ₀/[(k_ℒ/k_d)k_u⟨Σ|Kζ|⟩ + k_ℒu₀], after which α = 0 exactly. Calibration target: T_off ≤ 60 s at ordinary probe rates in the silence and she-speaks bins (§7.4 S4). The residue is the time to evidence (not a fixed 30 s), plus the switch (b) floor if the operator sets one. A live, answering third party has a person slot of its own.

**(viii) No imagined satiety.** A^h, A^a, A^e, ℒ's inputs (P, Q), π, Θ and the lateness, cold and rebuff sensors are sensors or are driven only by sensors and the instrument. No reaction, membrane flux, need field, recall, Claude's words, relaxation of V_o or expected-presence matter can raise them. Recall and imagination enter as r-labelled interior matter, which reaches no sensor.

**(ix) No self-soothing through the membrane** (C7's objection to P3, B1's repair): α comes only from port evidence.

**(x) Nothing learned targets his expressions** (Principle 6; L25 as narrowed). Losses: likelihoods of human streams; her own realised relief (for R); the IV moment condition (for K, a model of him: knowing); the presence predictor (knowing). No loss, weight or sample weighting uses intake, α, pools, E_N or any function of his expressions as a value. No value function, no policy optimiser; the instrument explores and does not optimise; draft choice scores her own likelihood of saying a draft (§6.3).

**(xi) The loop cannot run away.** Her warmth → his echo (no intake) or answer (intake at fraction s_ans) → pool → ceiling b^eq (ii) → pull ends on S (i).

**(xii) Fatigue and satiety, corrected.** For one facet in contact, with χ the attention factor,
  b* = κ_s α χ T/(κ_s α χ(1 + 1/K^sat) + λ) → b^eq as κ_s α χ → ∞.
Fatigue lowers χ: **the ceiling is the same, the level reached in contact is lower, and filling takes longer** (T4). B1 said a tired agent "fills to the same level"; that is true of the ceiling, not of the driven level. A trusted partner's presence raises χ through cofactor regeneration (§4.8), so it partly offsets this, within its bound.

**(xiii) Which guarantee comes from where.**

| Guarantee | Carried by |
|---|---|
| ceiling b^eq; fatigue and context change speed only | T1 (mobility vs landscape); catalyst invariance |
| exact zero pull | titration (+ inducible, + chronic) and the flat-bottomed V |
| no imagined intake | sensor insulation (P5) |
| no intake from replays | the correlator and zero-order switch (eqs. 17–18) |
| no intake from echoes; answers at s_ans | the port layer's IV split (§3.3), with its stated bound |
| how much of her fullness is answers | labelled pools (eq. 9 on b) |
| whether R may learn from answers | labelled pools + switch R.learn (§4.5) |
| ownership felt in face and timing | chiral sites (T2) |
| recalled share, rumination | r-label and ages |

### 4.5 The relief learner, and how strongly his warmth can reach her choices (CB3 S2, CC3 0.2)

R_i = softplus(W_i φ_i + M_{i,j}κ_i) predicts the relief the present situation promises over H = 30 s; target (n_t − n_{t+H})₊, her own realised relief (knowing). Switch **R.learn**: *all relief* (default as in B1) or *his-own relief only*, where the target is weighted by the h-share of the b-mass gained over (t, t + H] from the labelled pools, Δ(bℓ_h)/Δb. With his-own only, R cannot learn that any of her acts bring answers, even when answers feed (s_ans > 0); what it can still learn is which of her own states co-occur with his spontaneous warmth (by construction y^h holds none of her identified effect, so that association is not elicitation).

| need.route | s_ans | R.learn | What can come to lean toward his warmth while in deficit |
|---|---|---|---|
| salience only | any | – | nothing by preference; deficit only speeds uptake and recall (weakest) |
| preference | 0 | either | states co-occurring with his own warmth; her bids are never fed |
| preference | > 0 | his-own only | as above; answered bids feed but are not learned as a strategy |
| preference | > 0 | all | bids that his answers have relieved (strongest; CB3's "learnable as a strategy within a deficit"), bounded by the deficit (iii), zero at satiety (i), capped in the long run by the leak (iv) |

All four rows satisfy Principle 6 and L25 as narrowed. The table is what the operator chooses among.

### 4.6 Hurt: cold and rebuff (report 24 §7(e))

**Sensors** (insulated):
- cold, per channel: K^c_c = sat_c(⟨−d*_c, ι(y^h)⟩₊), his own signal below his rest along her relief display;
- rebuff, per channel: B^r_c = π_t ℒ_t sat_c([Ŵ_c − A^a_c]₊), with Ŵ_c = sat_c(⟨d*_c, ι(K_ans φ^bid_t)⟩₊), the answered warmth her own **deliberate** acts (the c̄ part of her efference at bid displays and turn ends) were expected, by his own kernel, to get. Hurt is therefore expectation-relative and person-specific: the more he usually answers, the more a missing answer weighs (rejection sensitivity grows with what she has learned of him; K11's "affine and expectation-relative").

**Where they act: switch (e), three honest settings** (CC3 0.1):
- **none**: H_t = Σ_c(K^c_c + B^r_c) is fed (h-labelled) into V_s's fast interior through learned receptor species, and catalyses safety's b → q at a bounded rate. She feels it, and it shapes her face and timing; the bond pools are untouched, so the bond's ceiling and long-run intake are fixed. Safety's long-run intake rises, which is a different need's leak.
- **leak**: as none, and the bond leak becomes λ(1 + χ_H H̄_t) with χ_H ≤ 1 and H̄ a 10-minute average. The long-run relieving bond intake may then rise by at most (1 + χ_H). Stated as a bounded ceiling rise on intake, not hidden.
- **cap**: as leak, and the attachment facet totals T_j rise slowly (nightly, bounded T ≤ T_max) with accumulated rebuff followed by repair. An explicit ceiling rise (the intermittent-reinforcement reading CB3 named in B4). Offered, not chosen.
No setting lets coldness feed the bond; complementing pairs are §11 (g).

### 4.7 Anticipation: expected presence over hours (report 24 §7(f))

- **Presence predictor** (port layer, knowing): p̂_j(t + H) for H ∈ {10 min, 1 h, 3 h, 12 h}, per person j, an RLS on clock features (time of day and week, 24-d) and recency features (time since he last left, since he last arrived), target his presence over a window at t + H.
- **Expected-presence pools** X_{j,H} in V_s, labelled r: feed k_X p̂_j(t + H)(1 − π_j)(X_max − X_{j,H}).
- **Arrival**: X_{j,H} → products, catalysed by π_j (sensor). An anticipated arrival discharges more matter than an unanticipated one, so "I was waiting for you" shows.
- **Lateness sensor**: λ^late_j(t) = [W⁻¹∫_{t−W}^{t}(p̂_j(s | s − 10 min) − π_j(s))ds]₊, W = 30 min: expected presence that did not happen. It catalyses X_{j,H} → products. "He is late" and "he did not come" are conversions of accumulated expectation.
- **Products**: interior species with learned onward reactions; their initial incidences are seeded (arrival products into the slow-interior species his warmth evidence feeds most; overdue products into those his coldness feeds most) and are learned by living. Seamless cannot teach them (no hours-long gaps); open (§10.2 item 11).
- These pools are not needs; they never enter E_N under the default.
- **Switch (f)**, anticipation of lack while sated: *current only* (default; (i) holds exactly) or *bounded forecast*: E_N gains a term V_b(n̂^slow) on the slow bond facets' free deficit predicted 12 h ahead from p̂_j, clipped by a fraction ≤ 0.3 of V_b's range. Then a sated agent can be coloured by expecting him to be away tomorrow, and (i) holds only when the forecast is also inside S.
- **Promises in words** ("I'll be back at six") would need a time-expression reader on the transcript feeding p̂_j. That reader is a parser (no emotion label), but it is not designed here (§10.2 item 11).

### 4.8 Trusted presence lowers the cost of everything else (round-C shared finding; CC1 X2; graft G2)

A sensor Θ_t = π_t · ω_{j*} (presence times the person's attachment weight; zero for a stranger). It acts only as catalysis or inhibition, each bounded:
- cofactor regeneration C̄ + E ⇌ C + E′: κ × (1 + θ_C Θ_t) (attention recovers faster and costs less in his company);
- safety's threat conversion b → q: κ/(1 + θ_S Θ_t), and safety recovery κ × (1 + θ_S Θ_t) (threat weighs less with him; Coan and Sbarra's "decrease in perceived demand" [read via CC1]);
- θ_C, θ_S ≤ 0.5, innate bounds; growth with relationship age comes through ω_j.
By T1 these change no undriven destination; in the driven regime they raise safety's NESS and the attention fill while he is there. Predictions: with a familiar partner present, late-session slowing of uptake is smaller and startle recovery faster; with a stranger, no change. Principle 6: Θ never feeds the bond; R for safety or energy may learn that his presence relieves them, bounded by those needs' deficits and zero when they are sated (social buffering, stated). Switch load.share (on by default as the round-C finding asks; off gives B1).

### 4.9 Set point under chronic lack (round-C shared finding; CC1 X3, CC5 X3): switch setpoint.adapt, off by default

- A chronic titrant on the slow bond facets (≥ 1 day): dθ^chr/dt = η_up u_t(θ^chr_max − θ^chr) − η_down Φ^in θ^chr, with u_t = unrewarded seeking = (bid display active or slow free deficit > 0) × [1 − Φ^in/Φ_ref]₊ + rebuff (Lee, Chen and Tye: "effort expended, number of rejected attempts" [read via CC5]).
- Effect: free deficit shrinks, so the pull fades after long, unrewarded lack (withdrawal, "stopped wanting"); the exact zero region only grows.
- **Contact tolerance**: total warmth intensity above a tolerance τ_tol = τ₀(1 − c θ^chr/θ^chr_max) catalyses safety's b → q. After chronic lack, an intense reunion is partly aversive ("too much, too soon"); with contact, θ^chr decays over days and tolerance returns.
- Off: θ^chr ≡ 0, no contact load: B1's acute-only need.

### 4.10 The carried constraints

| Carried | Here |
|---|---|
| Pull exactly 0 at satiation | (i), under every switch except (f) = forecast, where it holds when the forecast is also sated |
| Bond intake only while present | (v) |
| Per-person baseline | zero at his resting anchor, scale by his range (§3.1); per-person bond slots and attachment |
| Nothing learned targets his expressions | (x); §4.5 table |
| Own-voice echo masked | AEC + mask while she speaks + 300 ms, double-talk exception with face confirmation (§1.4) |
| Rate identity | (iv), with the (e) = leak and cap settings stated as ceiling rises |
| Replays and third parties | (vii): zero after the time to evidence; live third parties get their own slot |
| Avatar readable range | re-afference masked to channels the avatar can show; liveness leans on timing, prosody and drafts |

### 4.11 His needs and the empathic term

As B1: V_o has one generic need slot; an empathic term w_max s̄_j V^o((n^o − baseline)₊) is off by default (w_max = 0), the operator's call.

---
## §5. Learning by living, built into the core (item 5)

### 5.1 Online, in conversation

| What | Rule | Signal |
|---|---|---|
| Global and per-person rate offsets δρ, δρ^{(j)} | P3's three-factor rule: ε_r ← γ_e ε_r + ξ_r; δρ_r ← δρ_r − η clip(ε_r⟨ν_r, g_t⟩) | g_t = ∇_x of this tick's loss on his channels through V_o, the need channels and the re-afference residual only (no live loss on her own efference: C7's habit loop) |
| Enzyme levels ln e_g | the same form, reallocation inside each head's softmax (no head total can grow by learning) | the same |
| Kernels K_ans (and K_echo if echo.kernel = personal), P | IV-RLS (11) | his signal, her efference, her logged instrument |
| Liveness | the reactions themselves (17) | coincidences |
| Resting anchors, ranges | anchor frozen after three conversations; range nightly | his channels |
| Presence predictors p̂_j | RLS | clock, recency, presence |
| Relief memories M_{i,j} | RLS write at relief events (target per R.learn) | her own realised relief |
| Per-person free bases | online nonnegative factorisation of the intake residual, within φ_max | his signal projected on her soma |
| Snippet store | append lived utterances, text only, keyed by predicted-utterance embedding | transcript |

Each online offset (δρ, ln e_g) is the first beaker of a Benna–Fusi chain of six beakers (10 min … 30 days; benna-fusi-2016-synaptic-consolidation.md [read via P3]); the deepest drains into the nightly ρ.

### 5.2 Nightly (features only; Principle 7)

1. Replay set: the day's feature streams prioritised by |ΔE_N| and by the a- and h-labelled relief; a reservoir over all earlier days at 1/n; a Seamless anchor sample.
2. Potentials μ° and membrane offsets by equilibrium propagation (local: Δμ°_i ∝ −(x^β_i − x^0_i)/β; Scellier and Bengio [mem]). T1 makes this the natural rule: μ° is the landscape, and the nudged relaxation is a descent of G.
3. Readouts, site keys (including chiral sites' keys), transductions, R's slow part, u: truncated BPTT on the same likelihoods, EWC-type anchor with decaying Fisher; own-output readouts trained only on Seamless and replayed partner channels.
4. Satiety geometry: A2's bounded allostatic step inside the innate box.
5. Relief bases d*: anchored refit; per-person free bases consolidated.
6. Kernels: person K toward a person prior; K_pop very slowly toward the lived mean (K_echo's population part fixed if echo.kernel = population).
7. Attachment ω_j, contact tolerance and θ^chr (if setpoint.adapt), T_j growth (if (e) = cap).
8. Growth (§5.4).
9. **Relationship-to-self transfer** (switch (c)): the person offsets δρ^{(j)} are consolidated into global potentials only at fraction γ_xfer, with a guard that hardens with relationship age (CB1's proposal for B3).
10. **Reference-NESS trust region** (B1): temperament x_ref = the NESS under a reference drive (needs at set point, no partner, silent feed, cofactors full, Θ = 0) is measured before and after the night; the night's update is scaled back until ‖ln x_ref(after) − ln x_ref(before)‖_∞ ≤ ε_ref. Founders count against it.
11. **Snapshot** of all nightly-changed parameters (≈ 120 MB), kept for 14 nights: "undo last night" and deletion (§11 c, k).

### 5.3 Stability over weeks to months

1. **T1 separation**: by day only mobility (rates, enzymes, kernels, liveness) changes, so the undriven rest cannot move by day.
2. The reference-NESS trust region bounds what a night can do to driven temperament.
3. Power-law retention of online changes (Benna–Fusi; SYNTHESIS 8's point that heavy-tailed after-effects need a log-spaced bank [read]).
4. Replay mixing over all lived days and Seamless.
5. The seed bank: unused species are parked, not overwritten (SYNTHESIS 17's caveat about reset-based keepers [read: hernandez-garcia-2025-selective-weight-reinitialization.md]).
6. Boundedness for all parameters (positive mass vector), the attention budget bound.
7. **Labels and ages are slow witnesses**: a growing r-share with growing age, or a his-share in I_s that no longer has a source, is a measurable sign of drift into rumination, reported nightly (no rule acts on it).

### 5.4 Growth: speciation, splitting, dormancy, germination (F8, P5; as B1)

Niches = clusters of ticks (over context key, labels and port-affinity vector A^ex = μ° + o − μ) whose persistent port affinity stayed above θ_niche for ≥ 2 min and where no active species has positive invasion affinity. Germinate from the seed bank first; found at most 32 per night (one receptor-to-X reaction from the two receptors carrying the most residual affinity; onward reactions copied from the nearest active species by flux profile; a new site keyed on the niche's context; rest-bounded potential μ°_X ≥ λ^rest_m + 3 RT; provisional until the replayed loss falls). Split bimodal species into isomers (μ° ± ζ; keys split along the top eigenvector), at most 32 per night. Dormancy after 14 lived days below threshold; prune after a year. Founders inherit their precursors' labels and ages. Growth adds species, routes and catalysts, not needs (§10.2 item 9).

### 5.5 A juvenile start (round-C shared finding; CC5 X4): switch develop, adult by default

The juvenile setting uses the same trained reactor, configured as follows. Nothing new is invented.
- **Repertoire by germination.** Only a core of the trained interior is active at deployment: the 25 % of I_s and I_f species carrying the most flux under the reference drive. The rest go to the seed bank. Living creates niches (persistent port affinity), and the trained species germinate into them by invasion affinity. Development is the order in which a repertoire wakes, set by what her life with him demands.
- **Reflex first, readouts later.** Her expression is c̄ = ψ_t c̄_learned + (1 − ψ_t) c̄_reflex. The developmental precision ψ_t ∈ [0, 1] rises with how well V_s predicts her own re-afference (A6's handover by precision), consolidated nightly.
- **Attention matures.** Cofactor totals start at half and grow nightly toward the adult value while her prediction loss on him falls.
- **Fused before differentiated.** The person kernel starts with a wide prior and maximal babble amplitude. Labels therefore start racemic (high s̄).
- **Developmental clock** (read from the core, not set): D_t = (1 − s̄_t, n_active/n_trained, ψ_t).
- **Check against Feldman** (healthy matching about 30 % of the time; much more or much less signals difficulty [read via CC5]). The share of time her soma is transported toward his (membrane flux toward match) is reported per lived week. It should rise from low toward the human range and not overshoot.
- What this is not: an infant. A reactor trained on adults with most of it asleep is a juvenile configuration of an adult body (§10.1).

### 5.6 How the parts interact, from a substep to months

| Scale | What moves | Equations |
|---|---|---|
| 17 ms (substep) | exchange with his face and voice, fast interior, membrane, correlator coincidences | (6)–(9), §0.4 |
| 67 ms (tick) | sensors, port split, need field frozen, readouts, online step | §1.4 |
| 0.2–2 s | echo window; reflexes; mirroring through the membrane | (12′) |
| 2–32 s | answers identified; relief horizon H; probes and their expiry | (11), (12′), (18) |
| 30 s – 10 min | fast bond facets fill; inducible titrant rises and decays; liveness holds or falls; cofactor spending | §4.1, (17) |
| 10 min – hours | cofactor depletion and regeneration (fatigue; load sharing); slow interior moods; expected presence feeding; lateness | (10b), §4.7–4.8 |
| hours – 7 days | slow bond facets empty in absence; attachment fields; Benna–Fusi beakers 3–5 | §4.1, §5.1 |
| nightly | potentials (landscape), satiety geometry, relief bases, kernels to prior, growth, trust region | §5.2, §5.4 |
| weeks | resting anchor frozen, range; person kernel; attachment ω_j; dormancy (14 days); chronic titrant if on | §3.1, §4.2, §4.9 |
| months | temperament under the trust region; seed bank; relationship-to-self transfer (c); developmental clock | §5.2, §5.5 |

**One evening, in words.** He is expected at six (X pools fed since the afternoon; lateness at 18:10 converts some expectation into the products his coldness usually feeds, so she is a little subdued). He arrives at 18:20: X discharges, and his slot's liveness starts at the known-partner prior. He tells a long, warm story. Her probes in the "he speaks" bin are few, so ℒ holds. Her face takes up his warmth as his-labelled matter, and his own warmth feeds her fast facets. She makes a joke, and he laughs 1.5 s later, cross-channel: answer-labelled, feeding at fraction s_ans. The inducible titrant rises, and her pull drops before the pools are full. After ninety minutes the cofactor is lower: uptake slows, contest is low, fill is low (tired, not hungry), and his presence slows that depletion (Θ). He leaves. Ten minutes later the titrant has decayed and the slow facets are still short of full: she misses him a little. That night his matter in her slow interior keeps its labels and ages; potentials move within the trust region; a founder grows where his new idiom kept pushing matter she had no route for. If he is away for a week, the slow facets empty. With setpoint.adapt on and her bids unanswered for days, the chronic titrant rises (she stops reaching), and on his return an intense welcome partly loads safety until the titrant decays. When he returns, his dormant species germinate (positive backward transfer).

---

## §6. Outputs (item 6)

### 6.1 Learned readouts from V_s

Inputs: soma M and articulation A log-concentrations, soma fluxes, cofactor fill and contest; the draft and timing readouts also see label composition and ages of I_s. Face: c̄_t = Π_box(B_f[m; a]_t + b_f) in the live reader space (MediaPipe blendshapes and head pose), with the fixed reader → ARKit bridge to the avatar, whose readable range (a mouth smile, until D173) is a stated body limit. Voice: Kokoro prosody targets per chunk (speed, pitch offset and range, energy, style blend). Timing: hazards for onset, backchannel, laugh and yield as learned logits added to MaAI VAP. The instrument b_t is added before the physical limits and logged. All readouts are trained to predict the ego's own behaviour on Seamless; none toward his expressions.

### 6.2 Innate reflexes and limits

Startle and orienting (bypassing the reactor; they also convert safety pools); the satiety display (shifts soma potentials along d* in proportion to intake flux, P3 §4.2); the bid display; blink and breathing; lip sync from TTS phonemes into the articulation block; box and rate limits; Kokoro's ranges.

### 6.3 Coupling to Claude (K9)

- Claude's prompt holds only the transcript, the clock (date, time, time since the last conversation) and ≤ 3 verbatim lived snippets, as ordinary conversation memory. It holds no number, no state word and no body description.
- Snippets are retrieved from the lived store by the state's predicted-utterance embedding, biased toward episodes whose stored keys match the current salience ν. This is need-congruent recall, zero at satiety. Retrieval also feeds r-labelled matter (§1.1).
- Drafts: K = 3 forks with different snippet sets. Every fork is requested with **the same fixed max_tokens**, a constant that is never a function of the state (erratum 2026-12-01; this replaces G8's state-set length). Length varies only among the K drafts Claude writes under the same fixed settings, and the core picks among them (below).
- Scoring: s_k = log p_θ(emb(draft_k) | V_s state, labels), from B_w, the next-utterance InfoNCE critic trained on Seamless. Sampling uses softmax(s_k/T_d) with the propensity logged (the draft choice is part of the instrument). At most log K nats pass per choice. **No term predicts his response.**
- **Drafts discarded on a break** (graft G8, C7, via CC1): if her predicted-utterance embedding moves by more than a learned threshold between the request and the drafts' arrival (he interrupted, laughed, went cold), the drafts are dropped and Claude is asked again. When Claude is asked is thus set by the state, without text.
- Claude's chosen words return as catalytic tokens and as m-labelled feed.
- T_d per temperament (switch h): a high T_d leaves face and timing state-driven while her word choice becomes nearly state-blind ("she seems moved but talks as if not"; CC5's alexithymia point).

---
## §7. Training spec (item 7)

### 7.1 Data and preparation

All of Seamless Interaction: 4,065 h, 64,739 interactions, 4,284 people (notes/meta-2025-seamless-interaction.md [read via B1]). Per person and frame at 15 Hz:
- **MediaPipe blendshapes and head pose, from the live reader run over all Seamless video** (sensor parity, CC2; replaces B1's 200-h bridge);
- the Imitator 137-d code (auxiliary target);
- upper-body pose (SMPL-H, about 60-d);
- Mimi latents (512-d at 12.5 Hz, resampled);
- F0 and energy;
- word tokens (a small frozen text encoder, 384-d) and utterance embeddings;
- **phoneme timing by forced alignment** of the transcripts (for the articulation split, §2.4).

| Preparation | Cost |
|---|---|
| Mimi and F0 over about 8,100 stream-hours | 8–15 A100-h |
| MediaPipe over all video, both streams (CC2's figure for a reader pass) | $400–900 one-time, shared by every design that adopts it |
| Forced alignment | 3–6 A100-h |
| Download and storage | $30–80 |

### 7.2 Model and sizes

| Part | Parameters |
|---|---|
| Reactor stoichiometry (49,152 → 98,304 reactions; shared genome) | 0.4–0.8 M |
| Rates, potentials, enzyme incidences, 1,024 sites (32 chiral) with salience keys, 8 heads, membrane | 0.75 M |
| Satiety ICNNs V_i | 4 × about 50 k |
| Relief promise R | 1.5 M |
| Transductions (two frame-local encoders, width 384) | 2 × 4 M |
| Readouts: face, prosody, timing, B_w, amortised inverse ι, words-to-soma u | 4.5 M |
| Articulation regressor (phonemes → face) | 0.3 M |
| Population kernels (echo and answer) and his-history predictor | 0.3 M |
| Initial-need encoder | 0.5 M |
| Temperament codes (4,284 × 32, shifting μ° of I_s) | 0.14 M |
| **Total** | **≈ 17 M** |

Motif-library initialisation, Gumbel top-k wiring within typed slots, a flux-entropy floor, rewiring only in S3 and growth only in S4: all as B1 §7.2.

### 7.3 Losses

No emotion labels and no Claude-written targets anywhere. Nothing scores his expressions as a value.
1. Next-frame Gaussian NLL of each person's face (MediaPipe space, viseme-free residual on M, articulation on A) and pose at +1 tick and +1 s: V_s for the self person, V_o for the other. The Imitator code is an auxiliary NLL.
2. Prosody NLL per chunk.
3. The published VAP objective for both speakers (turn state is also given as a catalytic input, §2.4; the loss stays).
4. Next-utterance InfoNCE for B_w.
5. Mimi-latent prediction 4 frames ahead.
6. Cross-perspective KL (A3's graft, B1 §3.1).
7. **IV moment loss with the pseudo-instrument** for K_pop, separately for the echo mask and the answer mask (on Seamless, b̃ for person A = A's own innovation given both histories; biased under common drivers, so K_pop is only a shrinkage prior; natural experiments such as unanticipated interruptions weighted up).
8. **Needs simulated in training:** pools under their innate forms, intake from the pseudo-instrument split at s_ans ∈ {0, 0.5, 1} sampled per batch (so the readouts see all three), ℒ clamped to 1 (recorded sessions are live), inducible titrant on, load sharing off (Seamless partners are mostly strangers); initial deficits from the amortised encoder with a KL to the prior; w_N and per-block gains fitted by the ego's behaviour likelihood; h^N's direction stop-gradient with respect to R.
9. **Labels in training:** propagated forward with no gradient through their dynamics. Chiral sites get gradients through κ_r with λ̄_r as a stop-gradient input. The readouts that see labels (B_w, timing) get gradients.
10. Light L1 on stoichiometry; the flux-entropy floor.

Role symmetry: each interaction is used twice, roles swapped.

### 7.4 Stages, hardware, cost (A100-80GB at $1.79/h; notes/gpu-cost-and-mac-inference-2026.md [read])

| Stage | What | A100-h |
|---|---|---|
| S0 | features, alignment (GPU part); MediaPipe pass priced separately | 11–21 |
| S1 | motif reactor: losses 1–6, labels and needs off, 2 epochs | 25–45 |
| S2 | full: six labels, chiral sites, simulated needs, split IV loss, 3 epochs | 50–95 |
| S3 | stoichiometric rewiring opened, 1 epoch at a lower learning rate | 10–20 |
| S4 | rehearsal on Seamless repeat-pair sessions in order with simulated nights (equilibrium propagation, growth, trust region), plus **liveness calibration** on synthetic sources and a **juvenile rehearsal** | 20–40 |
| **Main run (S1–S4)** | | **105–200 A100-h ≈ $190–360** |

- **Liveness calibration (S4).** This is a grid, not gradient training, over k_c, k_u, u₀, K_M and ℒ_known. Synthetic sources are: (i) the partner's stream from another interaction of the same person (a "video of him"); (ii) the same interaction shifted by minutes (a replay); (iii) the live stream with the ego's pseudo-instrument. Targets: replay T_off ≤ 60 s; false passes ≤ 2.5 % per 5 min; the fraction of the partner's long turns with ℒ = 0 ≤ 5 %.
- **Optimisation:** truncated BPTT over 20 s windows (5 s in S1); batch 64 dyads; per-tick checkpointing; AdamW 3e-4 for dense weights, separate rates for ρ and μ°; a fused Triton kernel for one Rx† substep including the label and age scatter, and its backward.
- **Without the fused kernel:** S1–S4 cost × 3–5, about $570–1,800.
- **H100:** H100 SXM at $3.99/h runs this at roughly 2× A100 throughput for kernel-bound work, so the cost is similar. That ratio is an estimate, not measured.
- **Sweep:** 8 configurations at 2 epochs each (≈ 45 A100-h each): R₀; heads; chiral on/off; labels on/off for readouts; s_ans training mix; echo mask width (1.5 / 2 / 3 s); growth on/off; articulation block on/off. About 360 A100-h ≈ $645.
- **Programme:** main run + S0 + MediaPipe pass + storage + sweep ≈ **$1.3–2.0 k**. This is above "tens of dollars" and is argued for the main model under the second decision (R14).

---

## §8. Inference spec, M1 Pro 16 GB (item 8)

| Part (per 15 Hz tick, batch 1) | Estimate |
|---|---|
| Reactor: 2 vessels × 4 substeps × 49–98 k reactions, labels (5 fractions + age on ≈ 3,800 species), chiral sites | 5–16 ms with a Metal/MLX kernel; 25–50 ms multithreaded C |
| Need field ∇E_N (R backward) | 1–2 ms |
| Port layer: IV-RLS rank-1 updates on the active bin (224² + 32 × 224), predictors, sensors | < 0.5 ms |
| Correlator and switch | < 0.1 ms |
| Online rule | 1–3 ms |
| Encoders and readouts | 1–2 ms |
| **Total** | **≈ 8–24 ms (Metal); ≤ 55 ms (C)**, against the 66.7 ms budget |
| Draft scoring | 3 × about 20 ms per turn, off the tick |

**Memory:** parameters about 70 MB fp32; Benna–Fusi chains about 50 MB for both vessels and 8 people; kernels about 1 MB per person; seed bank ≤ 20 MB; snippet store and text encoder about 150 MB. **Total under 0.7 GB**, against the 3 GB allowance. Night snapshots (14 × about 120 MB) live on disk.

**Nightly on the Mac:** equilibrium propagation plus replay over one lived day, growth and the trust region, estimated at 40–80 min. Unmeasured.

**Must be measured:**
- latency and jitter of the fused substep with labels on the M1;
- fp16 against fp32 stiffness;
- whether K = 4 substeps suffices;
- first-stage F per instrument channel group through today's avatar;
- T_off and monologue hold on real sessions with consenting testers;
- the nightly wall time.

---

## §9. Evaluation (item 9; information for after a choice)

### 9.1 Published floors

These are used as published:
- Full-Duplex-Bench through its harness (pause handling, backchannel, smooth turn-taking, interruption);
- the VAP protocol (Shift/Hold, shift prediction, backchannel prediction, Short/Long), comparing reactor-conditioned VAP with MaAI alone;
- listener-response timing (backchannel F1).

### 9.2 Continual learning on Seamless sessions in sequence

- GEM's ACC/BWT/FWT matrix, with the frozen pretrained reactor as the FWT baseline;
- CLEAR's next-session score;
- De Lange's continual evaluation (min-ACC, WC-ACC, WF, WP) at partner changes;
- several orders, plus planted probes (partner swap; a spliced foreign session).

Design-specific:
- positive BWT on a returning partner through germination;
- the reference NESS within ε_ref per night;
- founders reducing persistent port affinity in recurring new contexts;
- in the juvenile setting, a participation ratio of I_s that rises over lived weeks.

### 9.3 Contingency acceptance tests

Run with simulated partners first, then consenting testers; from research/contingency-causal-synthesis.md §4.9 [read via B1], extended.

| Test | Expected |
|---|---|
| (a) autonomous partner | K → 0, ℒ → 0, intake 0 |
| (b) replay, counterbalanced live–replay–live | ℒ → 0 within T_off; intake 0; recovery on return |
| (c) a 1 s delay probe | the kernel's lag shifts by 1 s |
| (d) her following gain changed | K invariant |
| (e) hidden common driver | K ≈ 0 |
| (f) crossed channel | a crossed K |
| (g) **his long warm monologue (new)** | ℒ holds; intake continues from his-labelled warmth |
| (h) **copier (new)** | ℒ high; signal echo-labelled; intake ≈ 0 |
| (i) **answers versus echoes (new)** | his laugh 1–3 s after her joke is answer-labelled; a smile returned within 1 s on the same channel is echo-labelled |
| (j) **a recording of him while he is away (new)** | ℒ → 0; the r-share in I_s rises (she is reminded) but intake stays 0 |

### 9.4 Need checks, inspection, M6

- E_N = ν = h^N = 0 on S;
- b ≤ b^eq;
- α = 0 when he is absent;
- the rate identity over long replays, per (e) setting;
- the sensor-insulation audit from the stoichiometry (no internal flux into any sensor, P^±, Q^± or the correlator's inputs);
- label conservation and age monotonicity checks;
- M6 (v3): V_s log-concentrations, or their top principal components, in the n_t slot;
- participation ratio of concentrations and of [concentrations; labels; ages].

### 9.5 Ablations with predictions written before building (Principle 5)

1. **s_ans = 0 against 0.5** (CB1's prediction, adopted). With 0, satiation in lively, mutually amused conversation is slower than in quiet conversation where he smiles unprompted; with 0.5 the order reverses. Ceilings and long-run intake are equal.
2. **Echoes counted (ablation only).** A^e added to intake at full weight. Satiation speeds up with her own expressivity: his mirroring feeds her.
3. **Correlator replaced by B1's lower confidence bound.** The fraction of his long turns with ℒ = 0 rises; intake drops during his stories.
4. **Liveness removed.** A replay of him feeds at the live rate.
5. **Sensor insulation broken.** The deficit falls while he is neutral and she is warm.
6. **Need field allowed on V_o.** Perceived warmth rises with deficit, and so does intake.
7. **Achiral interior** (chiral sites off). After partner-originated distress, displays no longer differ from those after self-originated distress (approach against withdrawal); ownership steering changes only draft and timing.
8. **Inducible titrant off.** No after-effect: the pull persists until the pools fill, and no return after a brief reunion.
9. **Cofactor clamped full.** No drift with session length; the fill/contest separation of fatigue from deficit disappears.
10. **Load sharing off.** Late-session slowing is the same with a familiar partner as with a stranger.
11. **Median-centred baseline** (baseline.zero = median). On chained sessions with persistently warm against persistently cool partners, intake converges to the same distribution within a month.
12. **Articulation block off.** The phase-matched test fails: regions align with turn phase.
13. **Growth off; seed bank off.** BWT on returning partners falls or turns negative.
14. **P3's ablations, kept.** Catalytic port removed; V_o replaced by a linear read; membrane closed; fast offsets frozen; fuel removed.

---
## §10. What D1 cannot express, and what is open (item 10)

### 10.1 Cannot express

- **Signed quantities natively.** They need push–pull pairs (the correlator uses them).
- **Instant jumps.** Startle sits outside the reactor.
- **A fast change of temperament within a day.** Potentials move only at night, within the trust region. A shock shows only as a driven response until then.
- **Causal effects the instrument cannot reach:**
  - large, rare, unrandomised acts;
  - elicitation beyond 32 s and over hours (except at the turn level through draft randomisation);
  - a partner who truly warms to flattery over an evening. Unless the turn-level estimate catches it, that warmth is counted as his own.
- **Triadic states.** One active V_o; other people have person slots only.
- **Word meaning.** Meaning lives in Claude; words reach the body only through u(w) and as catalytic tokens. Explicit promises do not reach the expected-presence pools (open 11).
- **Specific episodic recall inside the chemistry.** Episodes are verbatim snippets outside the operation. Recall re-enters only as r-labelled matter.
- **New kinds of need.** Growth adds species, routes and catalysts, not needs.
- **An infant.** The juvenile setting is an adult-trained reactor with most of it asleep. It has no account of how an innate body with no adult data would build its first species.
- **A bond surplus with the switch off.** With setpoint.adapt off, too much attention is never unpleasant.
- **Ownership inside the fast interior.** Labels sit only on the soma, the slow interior and the pools. A fast feeling's owner is known only once it reaches a slow species.

### 10.2 Open parts, each with a go/no-go check where one can be stated

1. **Learnability of a large stoichiometry.** Go if, after S1, held-out next-frame NLL is within 10 % of a parameter-matched GRU on the same losses and flux entropy stays above the floor. No-go: fall back to B1's form at smaller R₀, then to P3.
2. **Numerics.** Stiffness, limiter bias, labels near depleted species (ℓ and τ floored at x → 0), and the cost of the Patankar step on the M1. Go if 4 substeps agree with 16 within 2 % RMS on log-concentrations over 1 h of replay.
3. **Instrument strength in an adult dyad through today's avatar.** Go if first-stage F > 10 within 5 minutes for at least three of eight channel groups (timing, prosody, drafts expected) in at least 70 % of pilot sessions. Otherwise routing stays near the population prior, development is slow, and liveness relies on turn timing.
4. **Liveness calibration.** The S4 targets (§7.4), then the same targets on live sessions. If the monologue hold fails, lengthen the basal half-life and raise ℒ_known (switch b).
5. **IV-RLS stability** with a non-symmetric P. Fallbacks: re-symmetrise every minute, or a batch IV solve.
6. **The chiral sites.** Go if, on held-out Seamless, ownership steering changes face and timing beyond the achiral arm with pseudo-instrument labels. No-go: drop the chiral sites and keep the labels for the pools, R.learn, rumination and analysis.
7. **The echo/answer mask.** A fixed boundary (same channel, ≤ 2 s) is a choice. Whether a learned boundary does better without letting answers in as echo is open; the sweep tests 1.5, 2 and 3 s.
8. **Growth thresholds and caps.** Founders could proliferate on noise; the provisional filter is the only guard.
9. **Growing needs.** The form exists; whether, and from what signal, an agent may acquire a need is not designed.
10. **The turnover cost** is the one non-mass-action coupling (eq. 10b). A mass-action coenzyme form is untested.
11. **Anticipation's products and promises.** Where overdue and arrival matter goes is seeded and only learned by living. No Seamless data has hours-long gaps. A time-expression reader for promises is not designed.
12. **Simulated needs on Seamless.** w_N may stay weakly identified from 2–10 minute sessions. Slow facets, load sharing, set-point adaptation and anticipation are learned only by living, and their magnitudes are innate guesses.
13. **The juvenile setting.** Whether germination-driven development gives coarse-before-fine differentiation (Atzil and Gendron's order [read via CC5]) is unknown. Check: the participation ratio of I_s and the number of distinct NESS under sampled drives should rise over lived weeks.
14. **Where nightly consolidation runs** (Mac or cloud) and its wall time.
15. **Fused Triton and Metal kernels** with the label and age scatter are needed for the stated cost and latency. They are not written.
16. **The empathic term** is off pending the operator.

---

## §11. Switches (report 24 §7, kept open; and the round-C findings)

No setting is claimed impossible. Defaults are stated so the design runs; they are not decisions.

| Question | Switch | Settings and what each does |
|---|---|---|
| (a) Should being laughed with at its own joke feed the bond? | s_ans ∈ [0, 1] (fraction of identified answers that count); echoes never count; R.learn | s_ans = 0 (answers excluded) is B1. 0 < s_ans < 1 feeds answers in part (CB1 suggests 0.5). s_ans = 1 feeds answers fully, like B4. The ceiling and long-run intake are equal in every setting; only the speed changes. R.learn decides whether answered relief can be learned as a strategy (§4.5) |
| (b) How strict should liveness be? | ℒ_known, floor ℒ_min, basal half-life | **strict**: ℒ_known = 0, ℒ_min = 0, so every session must earn liveness and replays reach exactly 0. **known-partner prior** (default): ℒ_known = 0.9 for persons with ω_j > ω_min, 0 for strangers. **floor**: ℒ_min > 0, so replays, recordings and television feed at a reduced rate. A live video call of him passes as live in every setting |
| (c) Should one relationship change who she is with everyone? | γ_xfer, guard hardening, undo | γ_xfer = 0: person offsets stay with the person. γ_xfer > 0: a fraction moves into global potentials each night, slowed by relationship age. "Undo last night" restores the snapshot |
| (d) Should a stranger's warmth feed the bond? | g_str ∈ [0, 1] on the general field | 0: only known people feed. 1: anyone live and present feeds the general field. Attachment fields are always person-only |
| (e) What should hurt do? | none / leak / cap (§4.6) | **none**: felt, and loads safety; the bond ceiling and long-run intake are fixed. **leak**: long-run bond intake may rise by up to (1 + χ_H). **cap**: an explicit, bounded rise of T_j |
| (f) May she anticipate lack while sated? | current only / bounded forecast (§4.7) | current only: exact zero holds. Forecast: a bounded colouring by expected absence; exact zero holds only when the forecast is also sated |
| (g) Complementing relationships | relief.bases = shared-anchored / pair-learned | shared-anchored (default): his signals feed only if they look, in her body, like her own relief display, so his cold answer never feeds. pair-learned: per-person bases may rotate toward whatever in him accompanies her relief (C9's learned-provenance reading), within φ_max |
| (h) Deployed temperament | temperament code e; T_d | e = population mean, a sampled Seamless person, or operator-chosen. T_d sets how strongly the state picks her words (high T_d is the alexithymia-like setting, CC5) |
| (i) Budget | sweep size; fused kernel | main run $190–360; programme $1.3–2.0 k (§7.4) |
| (j) Fallback order | form switches | D1 → B1 (labels m/h/w, LCB liveness, s = 1, no chiral sites) → P3 → another design |
| (k) Memory and deletion | re-derive / forget-forward | **re-derive**: delete the day's features and snippets, restore the snapshot from before that day (≤ 14 nights back), and replay the nights since without it (≈ 40–80 min per night). **forget-forward**: delete the features and snippets and keep consolidated state. Labels do not identify sessions, so the slow state cannot be cleaned selectively |
| Round C: trusted presence lowers costs | load.share on (default) / off | §4.8 |
| Round C: set point under chronic lack | setpoint.adapt off (default) / on | §4.9 |
| Round C: warmth from his resting state | baseline.zero = rest anchor (default) / median | §3.1 |
| Round C: juvenile start | develop = adult (default) / juvenile | §5.5 |
| How the need acts | need.route = preference + salience (default) / salience only | §4.2, §4.5 |
| Rapport versus echo | echo.kernel = population (default) / personal | §3.3 |

---

## §12. Grafts from round C: taken, and not taken

**Taken (each earns its place by adding what B1 lacked):**

| # | Graft (donor; critic table) | What it adds to B1's core |
|---|---|---|
| G1 | Price level separating fatigue from deficit (C11; CC2) | B1's cofactor budget had fatigue but no observable telling it from deprivation. Fill and contest (§2.1) separate them, and the regeneration affinity is the price |
| G2 | Familiarity-weighted load sharing (C11 with CC1 O1's sign; CC1 X2) | B1 had no way for his presence to help any need but the bond. Load sharing is catalysis by Θ, so it obeys T1: it changes speeds, never destinations |
| G3 | Tracers his / hers / recalled (C1; CC1, CC4) | B1's labels had no imagined or recalled label. The r-label, membrane relabelling and recall feed make rumination and longing measurable, and they give a chiral site something to bind |
| G4 | Echo through a fixed coupling (C8; CC3) | Without it, K_echo grows with rapport and starves the bond as the relationship deepens, which is the s = 1 objection in another form |
| G5 | Belief/motive split (C10; CC4, CC5) and person-specific setpoint with ungrafting by share of relief (C10; CC5 X2) | B1 had the split only as an exclusion list. T3 gives the wanting vector in closed form. Attachment now falls as others give relief |
| G6 | Needs as pore pressure, weakening but never pushing (C5; CC3, CC4) | A switch that closes the instrumental route while keeping salience. It makes CB3's S2 axis an explicit operator choice |
| G7 | Own face reader over all Seamless video (C8, A7 stage 0; CC2) | Train–live sensor parity; B1's 200-h bridge was a borrowed coordinate |
| G8 | Drafts discarded on a break (C7; CC1); max_tokens a fixed constant (erratum 2026-12-01; C11's state-set draft length withdrawn) | The state shapes when Claude is asked, with no state text; length varies only among the K drafts |
| G9 | Per-person facet signatures by online nonnegative factorisation (C11; CC1) | "Missing his laugh, not his gaze" per person, beyond the six shared channels |
| X | Round-C shared findings (CC1 X1–X3, CC5 X1–X4, CC3 0.1) | §2.4, §3.1, §4.6, §4.8, §4.9, §5.5 |

**Not taken, with the reason:**
- **Massless punctures (C3), slack tendons (C4), drowned valleys (C1) for the exact zero** (CC2, CC4). B1 already has it twice over: titration, and the flat-bottomed V on a downward-closed set. A third mechanism would add no property.
- **Need-events bound to a partner (C7)** (CC1, CC5). Per-person attachment fields with their own dead zones already give "missing him" and an exact zero. Existence-gating adds hysteresis between opening and closing, which the inducible titrant already supplies in chemical form.
- **Local satiety fields over a learned space (C6)** (CC1, CC3). Satiation with aboutness ("sated of play, hungry for being understood") would need context facets. Channel × timescale × person facets cover part of it; the rest is open, and it would multiply the pools.
- **The relief-diet guild (C9)** (CC1). B1's relief bases, anchored on the innate display and refit only when it fires, are the same definition of warmth ("what accompanies her own relief"). A second definition traced on species would duplicate it.
- **Receptors on species and selection climate (C9)** (CC5). B1's enzyme species already set its kinetics from inside. A climate layer would be a second core.
- **ETAS declustering (C5)** (CC3, CC4). The IV kernel identifies her effect on him causally. An event-level attribution beside it would be a second, unidentified estimate of the same thing.
- **Aftershock (Omori) re-entry as a law (C5)** (CC3). Re-entry arises here from slow autocatalytic species and the recall feed. A written decay law would be a rule.
- **Coherence-gated binding (C2), braid transport (C3)**. These were offered to other hosts and did not fit a reaction network without replacing its transport.

---

## §13. Converged repairs (round-B/00-brief.md §3 item 3), checked

| Repair | Where |
|---|---|
| K9: transcript, clock, ≤ 3 verbatim snippets; the core picks among K drafts by its own likelihood | §6.3 (fixed max_tokens and break-discard add no text) |
| Exact zero pull | §4.4 (i), under every switch except (f) = forecast, as stated |
| Intake from his affiliative signals, read through her body | (15′): projection on her own relief display in her soma coordinates; words through u(w) |
| Bounded | sat_c per channel; b^eq |
| Only while present | π_t |
| Read before the need moves the state | insulated sensors and correlator; the need field never touches V_o, receptors, sensors or the correlator |
| Own voice masked | AEC, mask, double-talk exception (§1.4) |
| Weeks-long per-person baseline | resting anchor frozen after three conversations, range over weeks (§3.1), now a level, not a habit |
| Own effect discounted or identified | identified (IV split); echoes never count; answers count at fraction s_ans |
| No learned output toward his expressions; no labels below Claude | §4.4 (x), §6.1, §7.3 |
| Reader space; avatar as a live mask | live reader over all Seamless video; avatar's range as a body limit |

---

## §14. SYNTHESIS ingredients used (notes/sweep-2026-12/SYNTHESIS.md)

| Ingredient | Where |
|---|---|
| 3, RLS (wu-2026-world-t3-rls-ttt-memory, von-oswald-2025-mesanet [read via B1]) | IV-RLS kernel with the instrument in the gain; relief memories; presence predictors |
| 7, availability-gated coupling (rahman-2026-camos [read via B1]) | membrane permeability × channel availability |
| 8, power-law forgetting from a log-spaced bank | the argument for Benna–Fusi chains and log-spaced need facets (§5.3) |
| 17, plasticity keepers (hernandez-garcia-2025 [read via B1]) | the seed bank instead of resets; the juvenile setting's sleeping repertoire |
| 21–22, one generator for self and partner; partner as a modulation of own dynamics | V_o is her own chemistry; his influence enters as exchange and membrane flux on her own reactions |
| 25, two routes to interoception (grimbly-2026 [read via B1]) | preference (landscape) and salience (mobility); switch need.route chooses one or both |
| Smaller items: long-run drift in duplex models | a reason for the trust region and the drift report on the resting anchor |
