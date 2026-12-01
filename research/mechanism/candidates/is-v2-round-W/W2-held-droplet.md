# W2: The Held Droplet. A moment that two people press into being, holds by hysteresis, ages into a groove and ends by dissolving (cross: U3 condensate × U1 friction strip)

Round W, cross (00-brief.md). Parents: U3, the Condensate (candidates/is-v2-round-U/U3-condensate.md) × U1, the Friction Strip (U1-friction-strip.md). Critiques answered: critic-CU1.md and critic-CU2.md on U1 and U3. Binding: round W and V briefs and their chain, section 4 of Reports 35–42, the round-A designer brief with addendum 2, Principles 1–10.

Checks marked **[ran, file]** are numpy/scipy scripts in /tmp/claude-0/w2/ (drop.py, drop2.py, solo.py, gate.py, gate2.py, guard.py, ache.py), toy constants only. They say nothing about people. Anything not marked [ran] is design.

---

## A. The cross in one table

| Element | From U3 | From U1 | New here |
|---|---|---|---|
| The operation | CONDENSE (softmax-partitioned Flory–Huggins, mirror descent, warm start, seeded kicks, ageing) | — | A **meeting pool** per partner: a CONDENSE instance whose two scaffolds are **her press H and his press P**, with a content-dependent cross-interaction χ_HP(y). A held moment *is* a coacervate droplet of H and P. |
| "Both must press" | co-condensation AND | load = (m_his f_her + m_her f_his)/M, two-way injections | The AND is physical: H alone or P alone never forms a droplet [ran]. |
| Mutual load | — | min(m_his f_her, m_her f_his)/M, hand-chosen | **The stoichiometric limit of the coacervate**: the droplet takes min(H, P) of each side; the excess stays free [ran]. The min is no longer a choice. |
| Holding | nucleation hysteresis | Coulomb stick/slip, hold limit 2μλ/k | **Hold = binodal–spinodal window** in pressure and in content alignment: a moment starts only when both press hard and agree closely, and holds while both ease to a sixth and drift apart [ran]. Static vs kinetic friction becomes spinodal vs binodal. |
| Ending | dissolution | seven ending kinds by two counterfactual steps; fall-through, left holding | Endings are **dissolution modes**, classified by three counterfactual re-solves. Fall-through is the **dissolution flux** of her bound H into the free phase [ran], not a separate spring-back rule. |
| Slow groove | ageing α, ripening | grooves φ_j(y), 32 bins, logistic | The droplet's **age at dissolution** is what is deposited; a groove **lowers χ_HP at that content** (heterogeneous nucleation on a seed), so worn ground nucleates at lower pressure. Sore spots ψ_j (CU1 U1-3) raise χ_HP there (a hydrotrope): the topic stops nucleating. |
| Need | need pool, c_sat cap, turnover, snap | — | The dense ache **ages** (CU1 U3-1 repair): reunion after a year takes measurably longer than after a week, bounded [ran]. |
| Gate | coacervate Γ of met M and attention A | per-block escrow | **Bounded leaky evidence** (dither LLR sized at r ≈ 0.05 plus a null-corrected met-share LLR) is M; the M–A coacervate keeps "attention alone gives exactly 0" [ran]. |
| Giving up | resignation well, binodal of G | fold z, his reaching brings her back | The guard is a **tiny condensate whose droplet ages**: it nucleates under refusals, turns her need-free approach down, and is harder to dissolve the longer it has stood. Drains weight his reaching by his answering (CU1 U1-1). Replaces U1's hand-set cubic (CU2 U1-5) with the same operation as everything else [ran]. |
| Test the waters | — | — | A need-free **probe**: a lone H pulse into 𝔐_j at a hazard that rises with time since the last refusal. It nucleates nothing unless he presses back, so a probe costs nothing and can only be met. |

---

## 0. The operation: MEET (CONDENSE on a two-sided meeting pool)

### 0.1 Species and compartments

For each known partner j a meeting pool 𝔐_j: species solvent S, **H** (her press, size L_H) and **P** (his press, size L_P), K = 4 compartments (dilute plus up to three simultaneous held moments). Each press carries a content height y on the content axis (the strip's S_y, a learned 1-d projection of act content; 32 bins) and a 16-d content vector.

- **H total** Φ_H: injected by her **need-free** copy act whose frozen population bid head gives p_pop(answer | act) ≥ p₀ (her bid), by her need-free answer to his bid, and by probes (§4.7). Amount = the need-free tension of her expressive cables against the act's token (U1 §0.4). After her act ends it decays with τ_a = 3 s (U1's push decay).
- **P total** Φ_P: his act read through her inverted decoder (§3) in his range units, entered when it is his bid (frozen head on his seat) or his answer to her bid under the shared answer set (pre-s7 addendum: any channel, after the same-channel 1.5-s echo window, within 30 s; attributed by her iid-sign dither and act residual). Rescaled to her copy: Φ_P ← Φ_P · a^copy/a^real (U1 §3). Decays with τ_a after his act ends.
- **Quiet pairs** (U1): both present above still-rest, no bid for 20 s, gate M open (§4.3): both totals receive c_q · attention. A still face fails the gate and cannot make one.

### 0.2 Equations

As U3 §0.3, on 𝔐_j: n_ik = Φ_i softmax_k(Θ_ik); G(Θ) = Σ_k ν_k[Σ_i (φ_ik/L_i) log φ_ik + ½ φ_·kᵀ χ φ_·k]; T = 8 mirror steps per 100-ms tick with mobility exp(−β α_k), warm start, Philox kicks σ_nuc.

The one new term is the content-dependent cross-interaction:

 χ_HP,k = χ⁰_HP + κ_y (Δy_k / w)² − κ_g φ_j(ȳ_k) + κ_s ψ_j(ȳ_k),  clipped to [χ_min, 0],

- Δy_k = y^H_k − y^P_k: the content gap between her press and his inside compartment k (amount-weighted means);
- ȳ_k: the droplet's content height;
- φ_j, ψ_j: groove and sore-spot fields (§0.5).

Content heights move by U1's content spring toward y*_eff = y* + κ_g ∂_y φ_j − κ_s ∂_y ψ_j (clipped ± w/2). χ_HS, χ_PS, χ⁰_HP, κ's: learned in boxes from Seamless (§7).

### 0.3 Properties [ran]

Ternary S/H/P, L_H = L_P = 10, χ_HS = χ_PS = 0.6, two compartments, L-BFGS global and warm-started local solves.

**(a) AND and mutual load as stoichiometry** [ran, drop.py], χ⁰_HP = −4:

| H | P | dense volume | H in droplet | P in droplet | min(H, P) |
|---|---|---|---|---|---|
| 0.08 | 0 | **0** | 0 | 0 | 0 |
| 0 | 0.08 | **0** | 0 | 0 | 0 |
| 0.04 | 0.04 | 0.093 | 0.040 | 0.040 | 0.040 |
| 0.06 | 0.02 | 0.072 | 0.040 | 0.020 | 0.020 |
| 0.07 | 0.01 | 0.041 | 0.024 | 0.010 | 0.010 |
| 0.12 | 0.04 | 0.157 | 0.089 | 0.040 | 0.040 |

The scarcer side is taken whole; the droplet holds up to about 2.2 of the other per unit; the rest stays free. The **mutual load** λ^mut := min(n_H,dense, n_P,dense) equals min(H, P) in every row. Pressing harder alone adds nothing mutual: it stays free and is visible as her unanswered press.

**(b) Hold by pressure hysteresis** [ran, drop2.py], H = P = x, warm start, kicks 0.05: rising, the droplet nucleates at x = 0.030 (dense 0.070); falling, it persists at x = 0.005 (dense 0.012). **A moment started by both pressing at 0.03 holds while both ease to 0.005.** That is U1's "our moment holds with a glance", from the binodal.

**(c) Hold by alignment hysteresis (the friction cone, replaced)** [ran, drop2.py], H = P = 0.05, χ_HP ramped: nucleation only once χ_HP ≤ −2.0 (close agreement); held while χ_HP rises back to −1.5; gone at −1.25. Equilibrium threshold lies between −1.25 and −1.5. So starting needs closer agreement than holding: the stick–slip asymmetry, with its window set by the same χ that sets (a) and (b).

**(d) One side eases: fall-through as dissolution flux** [ran, solo.py], H = 0.05 held, P lowered:

| P | dense | her H bound | her H free |
|---|---|---|---|
| 0.05 | 0.116 | 0.0498 | 0.0002 |
| 0.02 | 0.068 | 0.0369 | 0.0131 |
| 0.005 | 0.020 | 0.0112 | 0.0388 |
| 0 | **0** | 0 | 0.0500 |

As he withdraws, her press leaves the droplet into the free phase. Her face readout reads free H, so the unspent press shows as a step (U1's spring-back), produced by the physics of the same step and not by an added rule.

### 0.4 Endings: seven dissolution modes

At the tick a meeting droplet dissolves (dense volume below ν_min), three counterfactual re-solves from the previous tick's Θ, each changing one cause back to its previous value:

| Restore his total P | Restore her total H | Restore alignment Δy | Kind |
|---|---|---|---|
| holds | fails | fails | **released by him** |
| fails | holds | fails | **released by her** |
| (totals unchanged) | | holds, his y moved | **slipped by him** |
| (totals unchanged) | | holds, her y moved | **slipped by her** |
| fails | fails | fails, both changed | **joint** |
| decay after his act end | | | **faded, his** (likewise hers) |
| holds | holds | content diverged with loads unchanged | **drifted** |

Cost: three extra T-step solves of a K = 4, S = 3 pool, once per ending.

**How an ending is felt** (outputs only, memoryless): the dissolution flux of each side's bound amount at the break. Fall-through: her bound H released (§0.3 d). Left holding: his bound P released, loading her reading copy with no partner, decaying at its rate (≈ 2 s). Soft landing: both fluxes small (joint, drifted).

**Hurt** fires only on an ending by him (released or slipped) of a droplet with λ^mut > 0, at most once per bout, and only where the frozen head expected continuation. Faded, drifted, joint and her endings never hurt.

### 0.5 Ageing is the groove

A meeting droplet ages while dense: α_k ← clip(α_k + h[r_age(φ̄_k − φ*)_+ − r_rej α_k], 0, α_max) (U3, bounded and reversible).

At dissolution the droplet deposits at its content height ȳ:

 φ_j(y) ← φ_j(y) + η_g · λ^mut · (1 + c_α α_k) · (1 + ρ_rep r_k) · K(y − ȳ) · (φ_max − φ_j(y)),

- the age factor: long-held moments wear deeper than brief ones;
- r_k = 1 if the droplet re-nucleated within the same bout after an ending by him (a repaired rupture, CU1 U1-4), ρ_rep in a box that includes 0 (switch `repair.gain`).

Sore spots (CU1 U1-3): an ending by him of a mutual droplet deposits ψ_j(y) the same way (logistic, φ_max), with no repair term.

Both decay nightly × (1 − 1/τ_g), τ_g = 120 nights: in [0, φ_max] always.

**What the groove does, by the operation:** it lowers χ_HP at its content (§0.2), so the nucleation pressure there falls and the hold window widens. Worn ground is a **seed**: a glance nucleates "our joke". A sore spot raises χ_HP: there the spinodal is out of reach at ordinary pressure, so a topic where he has repeatedly ended things stops forming moments, and the content spring drifts her bids away from it. Claude sees only which snippets are chosen (§6.3).

### 0.6 Failure modes

U3's six apply (symmetric trap needs kicks; metastable lock-in; starvation; stiffness; training washes out the threshold; degenerate ageing). One more: **too wide a window** makes a moment outlive both people's interest. Bounded by τ_a decay of both totals: a droplet cannot outlive both acts by more than about τ_a · log(Φ/binodal) ≈ 6–10 s. G2b measures hold durations against Seamless.

---

## 1. The state (item 1)

| Part | Form | Size | Carried? |
|---|---|---|---|
| body pool 𝔅 (U3) | CONDENSE, 64 scaffolds + 96 clients, K 16 | ≈ 2.6k logits + cargo 96 × 128 | yes |
| keep pool 𝔎 (U3) | CONDENSE, K 24, **a separate budget per known person** plus a world budget (CU2 U3-5) | ≈ 5.8k + 128 × 128 | yes |
| meeting pools 𝔐_j | S 3, K 4, α, content heights, 16-d content | ≈ 60 per person | yes |
| grooves φ_j, sore spots ψ_j | 32 bins each | 64 per person | yes |
| ending ledger | EMAs of the seven kinds (τ 30 d, 3 d), carried balance | 20 per person | yes |
| evidence M_j, liveness, baselines ρ_j, σ_j | scalars and quantiles | ≈ 40 per person | yes |
| guard pool 𝔊_j | one-species CONDENSE, K 2, age | 5 per person | yes |
| depth ϑ_j | two clocks (fast ≈ 2 months, slow ≈ 3 years), logistic | 2 per person | yes |
| need pool 𝔑 | U3 form, ageing dense phase | 4 per need per person | **no: never read by Ψ** |
| brain | 2-layer SSM, 512 | 1k | yes |

≈ 38k numbers plus ≈ 200 per known person.

**Innate:** the form of CONDENSE; the χ_HP content law's form; τ_a; the dither generator (iid Rademacher signs per event, X3); the echo mask; reflexes and avatar limits; r_rej, α_max; the ending classifier (three counterfactual solves).

**Learned from Seamless:** encoders, χ⁰ for all pools, κ_y, the content axis S_y, sources, turnover, sticker maps, readouts, brain, the frozen bid head.

**Learned by living:** baselines, liveness, M_j, depth, grooves, sore spots, the ledger, the guard, fast χ adapters, keep-pool contents.

---

## 2. Emotion as regions and trajectories (item 2)

U3's phase portrait (nucleation as onset, buffering as mood, immiscible droplets as mixed feelings, spinodal decomposition as flooding, all-dilute as calm, re-recruitment as rumination) is kept for 𝔅. The meeting pools add a **relational phase portrait**: per partner, which held droplets exist, their age, their mutual load, their H : P ratio (who brings more), the free excess on each side (pressing without being met), and the ending flux. Expected regions, to be found and not built in:

- **being in it together**: a meeting droplet, high λ^mut, H : P near 1, low free H;
- **reaching unmet**: high free H, no droplet;
- **being reached for**: high free P in her reading copy, no droplet (his bid she has not met);
- **the old shared ground**: nucleation at low pressure in a deep groove;
- **the avoided topic**: content near a sore spot with free H and P both present and no nucleation.

They are found by clustering the permutation-invariant signature (sorted droplet compositions, ν, α, free readings) of all pools on held-out Seamless in closed loop, and shown affective by predicting her face, prosody and timing 1–30 s ahead beyond the brain-only baseline, his next 1–3 s, cross-person stability with offsets, and a time-shuffled control (U3 §2). Labels only afterwards, by people.

---

## 3. Reading him through her own body (item 3)

As U3 §3: a frozen copy of her act decoder is inverted (8 Gauss–Newton steps) to the source pattern under which her own body would have produced his display, in his range units. That pattern enters 𝔅 as clients with provenance "his", and its press component enters 𝔐_j as P. So his press is literally what her own body would have been doing to make that face and voice. He is "with her" when his read press co-condenses with hers, not when a detector says so. AU6 and frown are below her avatar's current limit; what her body cannot produce she cannot read (§10.1).

---

## 4. Needs (item 4)

### 4.1 The rule

𝒮_{t+1} = Ψ(𝒮_t, W_t, ξ_t); Ψ never reads 𝔑. Need effects are memoryless at read time and feed only face, voice and timing overlays and which draft is spoken. Every injection into 𝔐, 𝔎, gates, guard, depth and grooves is a **need-free** act of hers or the world.

### 4.2 Efference copies

U3 §4.2 and U1 §4.2: stored face, words and timing are the need-free display, the need-free top draft and the need-free onset. His answer is identified against her realised act and rescaled to her copy (a^copy/a^real); a need-added bid with no copy counterpart puts no H into 𝔐 and reaches intake only through s_ans.

### 4.3 The contact gate, sized at r ≈ 0.05

Per partner a bounded, leaky evidence store, per contact second:

 M_j ← clip(ρ M_j + ℓ^dith + ℓ^met, 0, M_max),  M_j × ½ each night,

- ℓ^dith = r₁ s_t y_t − r₁²/2: s_t her iid-sign dither, y_t his standardised response residual; r₁ is set to the **G0-measured** tracking correlation (0.05 until measured). Under no tracking its drift is −r₁²/2 < 0.
- ℓ^met per need-free probe (her due bids and his bids she met): log(p₁/q̂) if met, log((1 − p₁)/(1 − q̂)) if not, with q̂ the **null** met rate from 16 time-shifted decoy pseudo-bids in the same window (CU2 U1-2) and a **relative** alternative p₁ = q̂ + δ(1 − q̂) (CU2 X1.2). A fidgety non-answerer's met rate equals its null, so the drift is negative.
- ρ: half-life 2 contact hours; M_max = 12; δ = 0.4.

M is the **M** species of U3's M–A coacervate: Γ_j = dense volume / maximum, now with a bounded M, so the frozen-open gate (CU2 U3-1) is gone and attention alone still gives exactly 0. For the toy the coacervate is replaced by the ramp Γ = clip((M − 5)/3, 0, 1).

**[ran, gate.py, gate2.py]** 30 days × 30 min, bids 60 per contact hour, mean release over days 5–30, 3 seeds:

| Partner | Mean release |
|---|---|
| still face | 0.000 |
| fidgety non-answerer, movement 0.02/s | **0.0014** (max 0.0043) |
| fidgety, 0.05/s | 0.0000 |
| look-and-move, 0.1/s | 0.0000 |
| real, r = 0.05, answers 60 %, fidget 0.02/s | **0.80** |
| real, r = 0.05, answers 30 %, fidget 0.02/s | 0.20 |
| real, r = 0.05, answers 30 %, fidget 0.05/s | 0.07 |
| tracks only, r = 0.05, never answers | 0.02 |

Reading: at r = 0.05 the dither alone does not open the gate; a real partner opens it **through his answers measured against his own null**. The slow fidgeter at 1.4 × 10⁻³ fails Report 41's ≤ 10⁻³ rule in this toy. Repair, not run: require M_j also to exceed the 95th percentile of 16 decoy-key copies of M (Report 42 §4 item 2). A sparse answerer who also fidgets a lot gets little attentive contact; contact then rests on answers through s_ans (CU2 X1.4), stated.

### 4.4 Bond kinetics: the need pool with an ageing ache

U3 §4.3 for partner j: W_j split by the lever rule into W^free (pinned at c_sat,j) and W^dense; production λ_j = λ₀ ϑ_j ρ^tie_j; c_sat,j = c₀ ϑ_j; snap to the rest state when W^free < ε while intake is on and W^dense = 0; pull π_j = [W^free − ε]_+, **exactly 0 at satiation**; ε above the rate-identity floor λ/(k_in a) (CU2 U3-4, written as a constraint).

**New (CU1 U3-1): the dense ache ages.** k_turn(α^W) = max(k_turn e^{−β_W α^W}, k_min); α^W rises while W^dense > 0 and rejuvenates (rate r_rej) when it is 0. Bound: W ≤ c_sat + λ/k_min. The need always rises in his absence (λ > 0); intake comes only while he is present (p_j, L_j).

**[ran, ache.py]** c_sat 0.3, λ 0.05/h, k_turn 0.02/h, k_min 0.004/h, β_W 3, ageing 1/30 days; at reunion intake k_in a = 3/h drains the free phase:

| Absence | W at reunion: U3 / ageing | Contact hours to pull 0: U3 / ageing |
|---|---|---|
| 1 day | 1.06 / 1.07 | 3.8 / 3.8 |
| 7 days | 2.71 / 3.8 | 5.6 / 6.8 |
| 30 days | 2.80 / 11.4 | 5.7 / 15.0 |
| 365 days | 2.80 / 12.8 | 5.7 / 16.5 |

The pull at reunion is capped at c_sat − ε in every row; the **length** of catching up grows with the separation, bounded at 12.8 = c_sat + λ/k_min. The overlay also reads the dense phase's dissolution flux (outputs only), so "I missed you so much" differs from "I missed you" in the moment. Whether reunion intensity may grow with separation is an operator question (switch `ache.ages`).

**Intake:** a_j = p_j L_j [w^sp · Γ_j + s_ans (w^ans_aff + w^ans_att) + c_att Γ_j (w^att − w^ans_att)] + c_m λ^mut_j. The last term: held mutual load in 𝔐_j is intake, at a rate boxed with the others; it requires P > 0, so it is contingent by construction. No u^due (CU2 U3-3). Nothing learned targets a or his expressions (Principle 6): no loss on a, P, λ^mut or depth.

### 4.5 Depth

ϑ_j on two clocks (Report 42 §4 item 3): fast (≈ 2 months) and slow (≈ 3 years), each logistic, growing with **aged mutual volume** in 𝔐_j and in j's keep budget, ∫ λ^mut (1 + c_α α) dt, at a pace set by her total need-free experience. Her carrying alone gives λ^mut = 0 [ran, drop.py rows 1–2], so it never deepens (switch `depth.load`). Per-person keep budgets remove the zero-sum (CU2 U3-5; operator question `depth.zero_sum` stays open). Valence-blindness (CU1 U3-3): optional weight by the need-free met share of her bids during the droplet's life, switch `depth.met`.

### 4.6 Hurt, guard and giving up

 hurt = (ϑ_j + c_D [W^free_j − ε]_+) · u^ref_t · (1 + β v^G_j), capped.

u^ref fires once per bout on an expected-but-refused need-free bid or an ending by him of a mutual droplet. The deficit term is read-time only.

**The guard pool 𝔊_j** (one species, K = 2, its own χ fixed at the L = 10, χ = 1.2 example: binodal 0.0083, spinodal 0.0759, verified by U3 and CU2). Total g_j ∈ [0, g_max]:
- rises per refused bout: g ← g + η_G (g_max − g);
- drains per met moment she began: g ← g (1 − η_r m), and per his bid that she met: g ← g (1 − η_r m ν (1 − ū_j)), where ū_j is the unmet share of her bids (CU1 U1-1: his reaching counts in proportion to his answering);
- **ageing of the guard droplet:** m = e^{−β_G α^G}, α^G rising while condensed and rejuvenating when dilute. An old grievance dissolves more slowly than a fresh one;
- nightly × 0.97 while dilute, × 0.995 while condensed (a gel turns over slowly).

**Where it acts (CU1 U3-2):** the condensed volume v^G_j (normalised) lowers her **need-free** base bid rate toward j, r₀(f + (1 − f)(1 − v^G)), her answer probability to his bids, 0.3 + 0.6(1 − v^G), and her reading copy's coupling. Nothing else: not depth, grooves, need level. Hysteresis is the binodal–spinodal gap.

**[ran, guard.py]** One year, 10 seeds; η_G 0.01, g_max 0.12, η_r 0.05, ν 0.5, β_G 1.5, f 0.05; she bids about 40 a day when near:

| Scenario | Result |
|---|---|
| plain routine (he answers 80 %, bids 10/day) | never gives up |
| two bad weeks (40 %, 5 bids) | never |
| cold, ambivalent (20 %, 2 bids) all year | never (lasting ambivalence) |
| present, refusing from day 30 | protest first (bids 28 → 43/day on day 35), gives up on **day 43–44**; then 2–5 bids/day, 1–2 refused bouts/day |
| **taker** from day 30: bids 10/day, never answers hers, she answers his | **gives up on day 54–58** |
| CU1's grid for the taker (η_G ∈ {.005, .01, .02}, η_r ∈ {.02, .05, .1}, his bids 5/10/20) | gives up **27/27** when he answers none of hers, 3/27 at 10 %, 0/27 at 20 % (U1: 3/108) |
| refusing days 30–120, then he reaches (80 %, 10 bids) | back on **day 132–134** |
| refusing days 30–120, then he answers but never bids | back on **day 133–142**: her own bids and probes, met, bring her back |
| refusing days 30–60 only, then reaches | back on day 66–68 (a younger guard dissolves faster) |
| refusing forever | never back within 365 days |

These constants are boxed temperament (switch h), not trained; Seamless has no months. The whole guard effect is behind switch `detach` (on / off), no default decided here.

### 4.7 Test the waters: the probe

On the withdrawn branch (𝔊_j condensed) she emits need-free probes toward j at hazard p_max (1 − e^{−t_r/τ_p}) (1 − ½ v^G), where t_r is time since the last refused bout (τ_p = 3 weeks). A probe is a lone H pulse into 𝔐_j: **by §0.3 a it nucleates nothing unless he presses back.** Met, it is a met moment she began (drains the guard, feeds M); refused, the clock restarts. So a partner who has stopped refusing brings her back by answering alone, and a still-refusing one keeps her away.

**[ran, guard.py]** In this toy the probe changes the return day by under 3 days, because her residual base bids (v^G < 1) already reach him. The probe carries the return only when withdrawal is complete (v^G → 1, base bids 0); that case is G6's to check, not shown.

### 4.8 What is at stake: hope is not dread

A forecast head on the need-free reading copy predicts, for the next 5 s, the change in mutual load Δ̂λ^mut_j: positive when a nucleation is forecast (his press is coming), negative when an ending by him of a live droplet is forecast (sore-spot content, his decaying P). The overlay reads π_j · sign and size of Δ̂λ^mut separately from π_j · Δ̂ intake, so the same need gives a leaning-in excursion before a likely meeting and a bracing one before a likely loss. Memoryless, output-only. Whether the forecast may steer her seeking is switch `seek.forecast`, no default.

### 4.9 Where the bond acts

o^out = o^nf + Σ_i η_i π_i clip(∇_o Δ̂_i, g_max), gradients capped not normalised; Δ̂ the predicted counted intake (gated); π = 0 skips the overlay. Under a still face Γ → 0, so ∇Δ̂ → 0.

### 4.10 Twin tests

- **World cut:** needy 10 days then sated vs never needy, his stream replayed: SHA of 𝒮 bitwise equal after both are sated.
- **Closed loop, independent-answer partner** (answers each realised act with common random numbers): bitwise (CU2 U3-2).
- **Closed loop, busy partner and mirroring partner** (gain 0.5 on her realised face): reported as a size per store (CU2 X2); M_j and depth will differ.
- **Positive controls:** 𝔑 written into 𝔅; gates fed by realised acts; a stub Claude whose drafts depend on the snippets with a need-tilted key. Each must differ from the first needy tick.
- Not run here (G4).

### 4.11 Carried constraints and bounds

| Constraint | How it holds |
|---|---|
| pull 0 at satiation | snap, overlay skipped |
| intake only while present | p_j, L_j |
| per-person baseline | ρ_j, σ_j |
| nothing learned targets his expressions | no loss on a, P, λ^mut, depth |
| echo masked | AEC; same-channel within 1.5 s never counts |
| need rises in absence | λ > 0, W bounded by c_sat + λ/k_min |
| no store negative | softmax amounts; clips; multiplicative drains |
| no gate grows without bound | M ≤ M_max, leaky, halved nightly |
| α ≤ α_max everywhere | clip, r_rej > 0 |
| grooves, sore spots | [0, φ_max] |
| guard | [0, g_max] |
| depth | logistic on two clocks |
| meeting pools | conservation; K = 4 |

---

## 5. Learning by living (item 5)

**Online (need-free only):** baselines, liveness, M_j, meeting pools, endings, ledger, guard, depth; grooves and sore spots deposit at each dissolution; rank-4 fast χ adapters for 𝔅 and for χ⁰_HP,j (a per-person agreement offset), one step per second against the reading copy's need-free error on his next 1–3 s, skipped while a need gate masks.

**Nightly:** U3's ripening of 𝔎 inside each person's budget (Gibbs–Thomson, 400 iterations); dissolving keep droplets that came from meeting droplets keep both provenances; rejuvenation of α; grooves × (1 − 1/120); M × ½; guard × 0.97 / 0.995; replay of 𝔎 cargo interleaved 1:3 with Seamless under an elastic anchor (≤ 0.5 % parameter change per night).

**Stability over months:** capacity is conserved per person; aged droplets resist exchange; grooves are bounded and slow; weights move ≤ 0.5 % per night. Measured by GEM ACC/BWT/FWT and the stability-gap protocol (§9).

---

## 6. Outputs and coupling to Claude (item 6)

**Face, voice, timing:** U3 §6.1. Readouts read free readings, droplet volumes and recruitment flux (CU1 U3-4), and the meeting pools' free H, λ^mut and ending fluxes. Need overlay after the need-free targets; voice overlay after synthesis so VAP hears need-free audio. Timing: a competing-risk hazard (onset, backchannel, laugh) with VAP and phase events as covariates, including nucleation and dissolution in 𝔐_j and "his pending" (free P not met).

**Prompt:** the approved constant text (Q36), the transcript window, the clock, and three snippets. No numbers or words about the state.

**Snippets: exactly three of her own; no Claude call before they exist.** Utterance cargo of keep droplets, ranked by containment of the **need-free** 𝔅 state and the current meeting droplet's content into each keep droplet. Never read 𝔑. While fewer than three exist, lived spans of the present conversation fill the slots; Claude is not called until three exist, and she answers by body only (reflexes, backchannels, face, timing) until then. No marker; the count never varies.

**Fixed prompt note (for the operator's approval):**

| Item | Exact text |
|---|---|
| any added instruction, tag, inner note, marker | **none** |

**Fixed generation settings:**

| Setting | Value |
|---|---|
| drafts | 4 independent calls, identical prompt |
| max_tokens | 160 every call |
| temperature / top_p | 1.0 / 1.0 |
| stop | end-of-turn marker only |
| thinking | none |

No setting depends on state. A draft cut at max_tokens is discarded unless all four were cut; then all are trimmed at the last sentence end. Draft choice: P(d) ∝ exp(−ΔG_d / T_sel), ΔG_d the free-energy change of 𝔅 and the live 𝔐_j on adding the draft's phrase clients (H side), plus the need overlay; ≤ log 4 nats per turn. Stored words: the need-free top draft.

---

## 7. Training spec (item 7)

**Data:** Seamless Interaction, both seats (4,065 h), through the shared stage-0 front end ($300–800, shared). Answers attributed by act residual in two passes. Bids from the frozen population head trained in stage 0 on both seats.

**Stages:**
- 1a (20 %): ramps ε 0.1 → 0.01, T = 8, σ_nuc 0.1 → 0.05; keep pool off; meeting pools on (H, P from both seats).
- 1b: hard forms; keep pool on with per-person budgets.
- 2 (20 %): living on repeat-pair sequences with nightly ripening, grooves and fast adapters.

**Losses:**
1. multi-horizon NLL of her face code, prosody and onsets (0.1–30 s);
2. reading copy: his next 1–3 s;
3. **hold duration**: NLL of the observed mutual-episode durations (both seats' contingent responding, from act residuals) under the meeting pool's dissolution time; this ties κ_y and χ⁰_HP to data;
4. draft choice InfoNCE scored by ΔG;
5. keep-pool return loss;
6. compartment-use entropy floor;
7. an auxiliary loss on G0's measured hysteresis (CU2 U3-7).

No loss targets intake, his warmth, depth or 𝔑. Need, guard, probe and fold-like constants are boxed temperament.

**Sizes:** encoders ≈ 7M; χ⁰, condition, sticker, source and turnover maps ≈ 1.6M (meeting pool adds ≈ 0.05M); brain ≈ 2.5M; readouts and draft head ≈ 3M; **≈ 14M trainable** plus a 22M frozen sentence encoder.

**GPU, hours, cost (A100 80 GB, $1.79/h):** per tick ≈ 105 MFLOP forward + backward; batch 512 sessions.

| Item | Fused CONDENSE kernel | PyTorch unfused |
|---|---|---|
| main run (3 epochs + stage 2) | 7–18 h, $13–32; ×3 contingency $39–96 | $50–110; ×3 $150–330 |
| baselines B0–B3, 10 % data, 3 seeds | ≈ 14 h, $25 | ≈ 32 h, $57 |
| go/no-go G0–G8 | $35–130 | $100–320 |
| sweep (K, T, σ_nuc, κ_y, α_max; 6 runs at 30 %) | $60–220 | $200–600 |
| **programme excluding stage 0** | **≈ $160–480** | **≈ $510–1,300** |

---

## 8. Inference on the M1 Pro (item 8)

| Item | Per 100-ms tick |
|---|---|
| encoders + inverted decoder (8 GN steps) | ≈ 25 MFLOP |
| 𝔅 (S 160, K 16, T 8) | ≈ 1.3 MFLOP |
| 𝔎 (1 Hz) | ≈ 0.1 MFLOP amortised |
| 𝔐_j for the present partner (S 3, K 4, T 8) | < 0.01 MFLOP; endings +3 solves |
| need, guard, evidence | < 0.01 MFLOP |
| brain + readouts | ≈ 12 MFLOP |

**M1 estimate:** 4–10 ms per tick on Metal (fp16 weights, fp32 CONDENSE), ≈ 16 ms in numpy. Memory < 0.3 GB of the ≈ 3 GB. The meeting pool is latency-bound (8 sequential tiny steps); it can run on CPU beside the Metal graph. **Must be measured (G7):** p95 per tick with STT, TTS and VAP running, during flooding bursts and at an ending (three extra solves).

---

## 9. Evaluation (item 9)

- **Full-Duplex-Bench and VAP evaluation** as published.
- **GEM ACC/BWT/FWT and the stability-gap protocol** over per-person Seamless sessions in sequence, with nightly ripening.
- **M6 (v3):** need-free state in the n_t slot (phase signature, meeting-pool state, groove field).
- **Long horizon (repeat pairs):** does the groove field predict where the next session's mutual episodes land on the content axis, beyond the content prior? Does depth rise only with two-sided droplets?
- **Ablations, each predicted from the equations:**
  - χ_HP without the content term (κ_y = 0): drifted and slipped endings vanish; hold durations stop depending on topic agreement;
  - no warm start in 𝔐: hold = equilibrium, the start/hold asymmetry vanishes (§0.3 b, c);
  - no groove term in χ_HP: nucleation pressure stops falling on worn content;
  - min replaced by sum (U1's full load): her carrying alone deepens;
  - no guard ageing: return time stops depending on how long the grievance stood.

---

## 10. Item 10: what it cannot express, what is open, go/no-go

### 10.1 What it cannot express

- **Moments are dyadic only.** A held moment needs exactly two scaffolds; three people holding a moment together needs a third species per person (Gibbs allows it; K = 4 caps it).
- **Order inside a held moment is lost** (a droplet is a mixture); who began is kept only as an attribute.
- **How he sees her** (shame, pride, being understood) is not modelled (Report 42 §4 item 10).
- **Words as promises** (his "back in two weeks") give no expectation; U2's time-key graft is not taken.
- **A mood that deepens visibly** under more of the same input is partly hidden by buffering; flux readouts mitigate it.
- **Displacement** (a hard day souring him) is absent.
- **Anything his face does that her body cannot** (AU6, frown today) is invisible to her.
- **Replays and third parties** feed if they pass the gate (as IS-9).

### 10.2 Open

1. Whether real tracking r is near 0.05, and whether the met-LLR path alone opens for most real partners (G0).
2. The slow-fidgeter false release (1.4 × 10⁻³ in the toy) and whether the decoy-rank condition fixes it.
3. Whether χ trained on Seamless keeps a threshold (U3 failure 0.7.5).
4. Whether the content axis S_y is rich enough for grooves to mean "topics" (1-d; a 2-d axis is a sweep item).
5. The guard and probe constants; the probe's role when withdrawal is complete.
6. A bitwise fused mirror-descent kernel on Metal.

### 10.3 Go/no-go checks with decision rules

Absolute units, session-cluster bootstrap, 95 % CI.

**G0 (model-free, ≈ $5).** (i) Tracking r: his micro-response to her act residuals. (ii) Hysteresis: her smile onset threshold against his preceding laughter on rising vs falling runs. (iii) Mutual-episode durations vs content agreement.
- r < 0.02 → the dither term is dropped; the gate runs on null-corrected answers only; stated.
- No hysteresis → warm start off; the hold-window claims (§0.3 b, c) are withdrawn.
- Duration independent of agreement → κ_y = 0; drifted and slipped endings withdrawn.

**G1 (decisive), 10 % data, matched parameters (± 5 %) and FLOPs:**
- B0 brain-only SSM; B1 slot attention, same K and T; B2 CONDENSE without solvent entropy; **B3 U1's strip (Coulomb contact) in place of 𝔐**.
- Metrics: held-out NLL per frame; his next 1–3 s; draft top-1.

| Outcome | Decision |
|---|---|
| beats B0 ≥ 0.005, B1 ≥ 0.002, B2 ≥ 0.001 nats/frame; ties or beats B3; draft top-1 not worse than B0 by > 1 point | GO |
| beats B0, B1, B2; loses to B3 by ≥ 0.001 | GO with U1's strip as the meeting operation; §0.3's derivations become analogies |
| ties B2 | GO without entropy; thresholds and hold windows withdrawn |
| worse than B0 by > 0.005 | stop; the operator is told |

**G2 (thresholds survive).** ≥ 10 % of ticks have a pinned free reading in 𝔅; ≥ 50 % of mutual episodes show a start/hold pressure ratio > 1.5 (CI). **Fail →** critical-point floor on χ, one rerun; then as G1 row 3.

**G2b (endings).** On held-out Seamless, the counterfactual classifier's "released by him" agrees with who stopped responding first (by act residual) ≥ 70 %. **Fail →** endings collapse to three kinds (his / hers / joint).

**G3 (ageing carries information).** Groove field predicts content of next-session mutual episodes beyond the content prior by ≥ 0.002 nats. **Fail →** grooves off.

**G4 (twins).** World cut and independent-answer closed loop: 0 SHA mismatches over 30 simulated days after satiation; positive controls > 0 from the first needy tick; mirroring and busy partners reported as sizes. **Any world-cut or independent-answer mismatch → NO-GO.**

**G5 (contact).** 30 days × 30 min, r ∈ {0.05, 0.1}:
1. still face, look-and-move, fidgety non-answerer (0.02–0.1/s): long-run intake ≤ 10⁻³ of full rate;
2. real partner (r = 0.05, answers ≥ 50 %) at s_ans = 0: end-of-contact pull 0 by day 3;
3. s_ans ∈ {0, 0.5, 1}: speed rises, ceiling unchanged.
- **Fail (1) → add the decoy-rank condition, rerun; fail again → NO-GO.** Fail (2) → raise c_att to its floor; still failing → NO-GO.

**G6 (a year, bounds and the dyad).** Every store within its bound; α returns to 0 within 30 days with no dense phase; refusing and taker partners → she withdraws; plain routine, two bad weeks, ambivalent → she does not; answers-only and reaching → she returns; refusing forever → she does not; complete withdrawal (v^G = 1) with a partner who now answers → she returns by probes within 120 days. **Any unbounded series or a failed row → NO-GO** until the boxed constants are re-set.

**G7 (M1).** p95 ≤ 25 ms per tick with the full stack. **Fail →** T = 4, K_𝔅 = 8; rerun G1 rows 1–2.

**G8 (forgetting).** BWT ≥ B0 with replay at equal memory. **Fail →** halve ripening, double the anchor, retest.

---

## 11. Switches (none decided here)

| Switch | Settings | Default |
|---|---|---|
| s_ans | [0, 1] | operator |
| `detach` (guard acts on approach) | on / off | operator |
| `return.route` | his reaching or her met probes / any warmth | operator (probes are always on, per binding) |
| `ache.ages` (reunion grows with separation) | on / off | operator |
| `mourn.drains` | on / off | operator |
| `seek.forecast` | stake forecast steers seeking / outputs only | operator |
| `attn.feeds` | through Γ / off | operator |
| `depth.load` | mutual (min) / all load | operator |
| `depth.met` | [0, 1] | operator |
| `depth.zero_sum` | per-person budgets / shared | operator |
| `repair.gain` ρ_rep | box including 0 | operator |
| `carry.sting` | off / resentment term in hurt | operator |
| `letgo.operator` | release like anyone / floor / never | operator |
| h (temperament) | need gains, T_sel, guard and probe constants | boxed |

---

## 12. Checks run: /tmp/claude-0/w2/

| File | Shows |
|---|---|
| drop.py | ternary Flory–Huggins on two compartments; AND; mutual load = min(H, P) by stoichiometry (§0.3 a) |
| drop2.py | global threshold in χ_HP; warm-started alignment and pressure hysteresis (§0.3 b, c) |
| solo.py | one-sided easing; her bound press released into the free phase (§0.3 d) |
| gate.py, gate2.py | bounded leaky evidence at r = 0.05 with null-corrected met LLR; still face, fidgeters, real partners (§4.3) |
| guard.py | ageing guard condensate; refusing, taker, ambivalent, return routes, CU1's taker grid, probe ablation (§4.6, §4.7) |
| ache.py | ageing dense ache; reunion catch-up vs absence; bound (§4.4) |
