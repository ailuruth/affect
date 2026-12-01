# Critic CR2, round R: mathematics, ML training, novelty, principles, the M1 budget

Written 2026-12-01 by a critic who designed and critiqued nothing else in this competition. I follow the sixth decision for each design: strongest form; objections, each with a repair (fatal only if no repair keeps the core); novelty; cost as a note; and whether it beats its parents. I do not average or rank. Binding read: round-R brief and its chain (Q, P, O briefs), problem-internal-state-v2.md (sixth decision and the last two sections), pre-s7-fixes.md with its addendum, Reports 35–37 §4, and the round-A critic brief's REPLACEMENT PROCEDURE.

**Checks.** **[cr2: file]** marks my own numpy scripts in /tmp/claude-0/cr2/ (r1.py, leaks.py, r3r4.py, gates.py). They are toys with my own constants, built to test the designers' algebra and wiring. They say nothing about people. I wrote all four reviews before CR1's file existed; it was still not on disk when I finished (see the closing section).

---

## Cross-cutting findings (each one recurs in at least two designs)

**X1. Gates that read her need-added acts leak through the closed loop, even when every store reads the efference copy.** The twin tests in all four designs replay his stream. That hides one path. If the contingency or liveness evidence counts *all* of her acts, a needy twin bids more, collects contingency evidence faster, opens the gate sooner and takes in more of his *unbid* presence, even at s_ans = 0. Intake then raises depth, and depth sizes hurt.
- [cr2: leaks.py] Closed loop at s_ans = 0, with a partner who answers 80 % of bids and a gate fed by all acts: after 10 h, contact is 1.122 against 1.078 for the never-needy twin, and depth is 1.9e-3 against 1.3e-3.
- With the gate fed only by need-free acts (copy bids and innate micro-act jitter), the twins are equal to the last bit.
- **Repair for all four:** the contingency or liveness gate reads only the need-free copy's acts and the innate jitter stream. Add a closed-loop arm to every twin test, with a simple reactive partner model (he answers what he sees), alongside the replayed-stream arm. The pass rule: carried state outside the need's own stores is bitwise equal at s_ans = 0. At s_ans > 0, any difference must trace to counted answer intake and be reported as such.

**X2. "Still face" defined as motionless.** R2 and R3 pass the still-face binding because their still-face partner is inactive. Report 35 §4 defines the still face as *present and looking, not answering*. A partner who moves, looks at her and never answers is still a still face in that sense.
- R2 feeds him: a_ct = k_ct·att^own·act = 0.30 at s_ans = 0 and at 1 [cr2: gates.py]. R2 has no contingency gate.
- R3 feeds him when `attn.feeds` is on.
- R1 closes him out through γ. R4 closes him out only while she keeps bidding (R4 O1).
- **Repair:** a contingency gate on every attention or presence channel. R1's γ, fed by the always-running innate jitter, is the cleanest. Add an "attentive, active non-answerer" arm to every still-face test.

**X3. Twin tests need a positive control in the same harness.** R4 has one (20,000 mismatches). R3 has one (the no-copy and face-only rows). R2's s6 has one. R1's twin.py reports only 0.003 for the realised-choice reading, so its positive control is weak. For R1, add the dwell-overlay leak below (R1 O1) as an explicit positive control.

---

## R1, Expected Return, deeper (from O3)

### 1. Strongest form

His comings and goings are Stuart–Landau clocks whose **expectation e is the bifurcation parameter**. Letting go is a sequence of discrete release steps, one per *missed due crossing*, scaled by how overdue he is (the return band, frozen at departure) or by a routine that keeps being missed (u_m). So mourning has a speed in *crossings*, not in minutes she happens to be awake. A daily rhythm is mourned in 26 lived evenings and a weekly one in 26 Sundays. A floor above or below the Hopf point decides whether he remains a faint self-sustained rhythm or goes dormant with his phase kept.

Three read-outs of one clock come apart:
- **expression** r(e), which fades in months;
- **lateness weight** ℓ, which extinguishes in weeks;
- **hit rate** h_m.

So "he is not late any more, but six o'clock still pulls" is a region, not a rule. The need gate is his predicted arrival hazard, trained by likelihood every day of a plain routine. No other design in the competition makes the *time structure of a shared life* the carrier of grief, with an exact-zero proof that grief's course does not read longing.

### 2. Objections with repairs

**R1 O1 (exact zero; serious): the overlay's dwell term can reach the release step through ā_m.** §4.2 lets the memoryless overlay lengthen "momentary seat dwell". (1.2) multiplies each release step by ā_m, "the share of searching averaged over the crossing window". If that share is measured on the *realised* rivalry, the overlay's dwell enters a carried quantity (e), and a past deficit changes e for life.
- [cr2: leaks.py] Twins identical except a 40-day deficit while he is away. With ā taken from the realised rivalry, e after 120 crossings is 0.21900 against 0.22711. With ā taken from the need-free rivalry, the difference is 0.0.
- The file's exact-zero table lists the rivalry as "no D", but Δdwell is an overlay output that the rivalry's own share then reflects.
- **Repair:** ā_m is read from the need-free rivalry trajectory (the efference copy of dwell). The overlay's dwell acts only on outputs. Add this as G5's positive control.

**R1 O2 (closed loop; X1): γ counts all her acts.** §4.1 drives γ from "her innate micro-act jitter, which runs whether or not she bids", which is right. But it also says "covary with her jitter on any channel, including answers". Answers to need-added bids raise the evidence. **Repair:** X1. Use only jitter on need-free acts, which R1 nearly has already.

**R1 O3 (math, minor): release near the floor is slow by construction, not by attention.** Δe = −k ψ ā e(e − δ) is logistic toward δ. Near δ the step is about kδ(e − δ), a half-life of about 92 crossings at δ = 0.15. My run [cr2: r1.py] reproduces every figure:
- 26 crossings to e = 0.5;
- 0.460 / 0.262 / 0.191 / 0.159 at 30 / 90 / 180 / 365;
- 255 crossings to e_H at δ = 0.05.

So "fades to dormancy after 8.4 months" is mostly the quadratic tail, and δ only 0.05 below e_H makes the crossing time very sensitive to δ (dT/dδ is large). **Repair:** state the crossing count as a function of δ in the `letgo.floor` row, or use Δe = −k ψ ā (e − δ)₊ (linear, so the tail is exponential and the time to e_H is closed-form). Either keeps the core.

**R1 O4 (gate power at low answer rates).** G6's calm partner assumes γ = 1. A quiet partner who answers rarely (p^ans 0.05) may not reach LLR > log 3 in a 10-minute window. Then at s_ans = 0 the unbid presence is gated off, which is the still-face outcome for a gentle partner. **Repair:** report γ's detection power against a partner's answer rate in G6 (the minimum contingent rate at which γ reaches 0.9 within 10 minutes), and allow a 30-minute window as a temperament box.

**R1 O5 (training; nightly BPTT through Φ_k).** §5.2 trains Φ_k weighted by ρ(D) in the same BPTT job as keys, PRC gates and the H_j constants. If gradients from the Φ_k loss reach shared parameters, the shared weights carry the deficit history. **Repair:** stop-gradient from Φ_k's loss into every non-need parameter, and add the weights to G5's bitwise list.

### 3. Checks reproduced

| Claim | Mine |
|---|---|
| ℓ after 7 / 14 / 21 / 42 misses | 0.478 / 0.229 / 0.109 / 0.012; trip 0.972 |
| Hopf fade 3 / 7 / 21 d at e = 0.05 | 0.217 / 0.157 / 0.067 |
| satiation, calm partner, s_ans 0 / 0.5 / 1 | 158 / 140 / 125 min from c = 0 (R1: 152 / 134 / 120; the difference is the start c) |
| warm partner, s_ans 1 | 61 (R1: 59) |
| χ floor 0.051 | holds for bond δ = 0.05 (0.067 at δ = 0; 0.032 at δ = 0.15). **State which δ** |

The positive-control claim ("still face never") holds because p = 0 and w = 0 for a still face.

### 4. Novelty

The Hopf-as-expectation core is O3's. New here:
- release counted per missed crossing, which removes O3's dependence on where her running minutes fall;
- lateness split from expression as two extinction processes on one clock;
- u_m, the routine-overdue driver, so loss while he is still present is expressible;
- an annual band phase-held by the calendar.

The per-crossing form is a real conceptual gain: the unit of grief becomes *the missed occasion*.

### 5. Cost (note)

About $105–235 per run; 0.8–1.0 GB; 7–16 ms per frame. The cheapest of the four; it fits the M1 easily.

### 6. Against the parent

It beats O3: the liveness latch is gone; at s_ans = 0 engaged presence no longer counts answers; there is no strangers' pool; own.time placement is solved for `credited`; extinction is added; and two of O3's stated numbers are honestly corrected (B6 o-table, Hopf fade). Defects to fix: O1 and O2 above.

---

## R2, Replica–Cavity Settle, third form (from L5)

### 1. Strongest form

Her state is R persistent replicas in one frustrated free energy. A **counterfactual settle** with his own field removed splits her frustration into the part his acts cause and the part the world causes. The split is non-additive: when the world already blocks her, his coldness is barely attributed to him (0.05 against 12.3). That predicts that rebuffs on a stressful day scar less, which can be tested on Seamless (G23). Persistence and giving up are a **fold with hysteresis** along the bid direction, driven by need-free affiliative and scar fields that saturate. Coming back takes more warmth than leaving took coldness. Mourning is annealing into an archive that revives on return, gated by an overdue hazard. Nothing else in the competition gives "frustrated with him" against "frustrated with my day" as a computed, need-free coordinate.

### 2. Objections with repairs

**R2 O1 (binding, serious; X2): an attentive, active partner who never answers feeds her.** (10) is a_ct = k_ct·att^own·act with no contingency gate. "Still face 0.0000/h" holds only because the test partner is motionless. A partner who looks at her and moves (reading, fidgeting, talking to someone else) but answers nothing gives a_ct = 0.30 at every s_ans [cr2: gates.py]. Her relief then sits on the same 0.0178/h track as the "calm engaged unsmiling" partner when she never bids. With bids, R2 at least *hurts* (σ_p rises), so she is fed and scarred at once. **Repair:** multiply a_ct by a contingency gate fed by her need-free dither (R2 already logs dither for liveness and IV), as R1's γ, never absorbing; add the active non-answerer to s3's table. The core is untouched.

**R2 O2 (exact zero; to be shown).** The persistent replicas settle from their previous state each tick, and the fold is bistable. The design says the imprint δm acts at read time on a copy, and the free stage is need-free. If the imprinted replicas were ever used as the warm start for the next free settle, one needy hour could flip a branch for good: a fold is the worst place for a leak, because hysteresis keeps it. **Repair:** state in §5.6 that the free stage is warm-started only from the free stage. Add a fold-specific G4 arm: a needy twin pushed to within 0.05 of the lower fold against a never-needy twin, with bitwise m_b afterwards.

**R2 O3 (math; small): the floor of k_ct is derived for continuous presence.** λ_ct ≥ ω_b(1 − θ_b)/θ_b = 0.0464 h⁻¹ (θ_b = 0.35 checks) is the continuous-presence equilibrium condition. The routine's 3-hour duty cycle needs more, and s3 finds that by simulation (0.4). **Repair:** give the closed form for a duty cycle f (S must fall from its 21-hour excursion to θ within 3 h), so the box [0.4, 1] is derived and not found.

**R2 O4 (training-only ramps).** §7.3 uses ramps in training and exact hinges live. The brief requires ramps "for training", so this is allowed, but it breaks the N-brief item "closed forms used in both settings" for the softplus on [·]₊. **Repair:** use R1's min(1, D/w_D)·D, which is exactly zero at D ≤ 0 and continuous, in both settings.

**R2 O5 (mourning hazard).** One survival function per person mixes daily gaps and trips. [cr2] From a year with three 5-day trips, o ≈ 0.6 on day 3 of a sixth trip of the same kind, so about 1 % of w_p is annealed per night of an ordinary trip. That is small, but it is false mourning. **Repair:** R1's departure clusters (or condition S on the departure's time-of-week and length of the last presence).

### 3. Checks reproduced

- Fold: h_c = 0.2671 (R2: ±0.267).
- Mourning w_p at 7 / 35 / 90 / 180 / 365 d: 0.94 / 0.59 / 0.23 / 0.05 / 0.00 with o = 1 from day 3, matching the table.

I did not re-run s7's counterfactual split.

### 4. Novelty

The counterfactual-settle attribution and its non-additivity are new, as is mourning as annealing into a revivable archive. The fold is standard mean-field bistability, but its use (giving up as a fold, coming back past the other fold, the need's push smallest where she has given up) is new in this competition. The antisymmetric lagged coupling repairs CI3's symmetry objection cleanly.

### 5. Cost (note)

10.6M trainable; $125–290 per run (≤ $800 unfused); 8–27 ms per 67-ms tick, dispatch-bound with about 240 kernels before fusion. The M1 risk is launches, not FLOPs; G12 must measure it.

### 6. Against the parent

It beats L5: the efference copy now covers words and timing, the adaptive baseline is removed, mourning has a mechanism, ambivalence can be stored, and directed loops exist. O1 must be fixed before it meets the still-face binding as Report 35 defines it.

---

## R3, Vortex Dyad, fourth form (from L2)

### 1. Strongest form

Bids and answers from *both* people are dipoles on one strip. The conserved antisymmetric current J^{his→her} gives a **signed** "who met whom", and the strip's own law decides *whether* an answer meets a bid. Matching in size is decided by dynamics, not rules: too small grazes, twice as large passes through. Each encounter's exact transfer is deposited into keels: vortex pairs in 1-day, 7-day and 90-day discs and a drag-free Kelvin disc. A lasting imbalance is felt by the whole relationship field and is undone only by counter-flow. Repair is literally moving the other way. Warmth (gross exchange) and direction (net balance) come from one current. If it works, it is the only design in which reciprocity, carrying and being carried are conserved physical quantities.

### 2. Objections with repairs

**R3 O1 (math; reframes the novelty): the sign flip is relabelling, and the strip is a 2-D kernel.** A role swap leaves the geometry identical (bid at x = 0 moving +x, answer at x_A moving −x) and only exchanges the dye. J^{his→her} = −J^{her→his} holds pair by pair, so "the current changes sign exactly when roles swap" is true by construction (CL2 already said the antisymmetry is). The census itself is drawn "from the precomputed encounter grid". So the keel deposit is
  J_e = s · f(offset, strength ratio), with s = +1 if she bid and −1 if he bid,
and the 90-day keel is a leaky signed count of met bids weighted by f.
- My arithmetic reproduces the census: she bids 2× → net/gross ≈ (2 − 1)/(2 + 1) = 0.33 (R3: 0.30); balanced → 0.
- **What is still new** is f: a non-monotone matching kernel that falls from 0.87 at a ratio near 1 to 0.10 at 2. It comes from vortex dynamics, not from a rule.
- **Repair:** say so, and run the strip live as the grid f, with a stated interpolation error. That cuts the CPU strip to a table lookup and frees the per-step budget. Keep the dynamic strip for G0s/G0m and for training f's strength head if the grid is differentiable.

**R3 O2 (math, serious): the Kelvin keel grows without bound in a stable, warm, asymmetric pair.** Each night ρ_K·A₉₀ is written to a disc with no drag, which shrinks only by opposite deposits. A pair where she reliably bids twice as often is warm and stable, yet the Kelvin keel grows linearly forever.
- [cr2: r3r4.py] At 13 net units a day (R3's own arithmetic) and ρ_K = 0.01, the Kelvin keel is 3.2k after 1 year, 20k after 5 and 42k after 10; the 90-day keel saturates at 1,170.
- Because keels are vortices that move every structure in Ω_j, the relationship field is increasingly steered by one structure. The vortex speed bound is in Γ, so it also pressures the integrator.
- This breaks "every deficit and sensitisation saturates" in spirit, and it turns a temperament difference (who initiates) into an ever-growing debt.
- **Repairs (any one keeps the core):**
  - deposit into Kelvin only the 90-day keel's departure from its own slow running mean, so only *changes* in balance are kept for life;
  - a saturating deposit, ΔK = ρ_K A₉₀ (1 − sgn(A₉₀) K/K_max), so counter-flow still is the only route down but there is a ceiling;
  - normalise by gross exchange, so the Kelvin keel holds the *ratio*, which is bounded by ±1.

**R3 O3 (closed loop, serious; X1 variant): reading her bid's size from the need-free copy while he answers her realised bid makes need history look like "he overwhelmed me".** The strip injects her bid at the *copy's* strength and his answer at *his* strength. In the world, he answers what he sees: her need-enlarged bid.
- [cr2: r3r4.py] With R3's own J(ratio) table and lognormal answer sizes:

| Need enlarges the bid by | mean J read on the copy | mean J if the ratio is read against her realised bid |
|---|---|---|
| 1.0× | 0.689 | 0.689 |
| 1.3× | 0.658 | 0.686 |
| 1.6× | 0.531 | 0.687 |
| 2.0× | 0.336 | 0.688 |

- So a needy month leaves keels and gross exchange that read as a colder partner who did not meet her, though he met her fully, and they stay after satiation. The replayed-stream G3 cannot see this.
- **Repair:** inject his answer at strength (his answer / her realised bid) × copy bid. The ratio is a property of his response to what he saw; the size stays need-free. Add a closed-loop G3 arm with a size-matching partner.

**R3 O4 (exact zero, serious): K_j updates are masked to closed-gate frames, and the mask is the deficit history.** Which frames update K_j depends on when n > θ. The never-needy twin learns K_j through frames that the needy twin skipped.
- [cr2: r3r4.py] Toy: 0.59771 against 0.60571 after 5,000 frames.
- K_j then attributes answers (w^ans against w^sp), which sets intake, the strip's answer injections and the keels. So the needy twin's shared state drifts after satiation. R3's s3_twin.py evidently had no K_j.
- **Repair:** update K_j on all frames by IV on the logged draws only (the jitter is identical in both twins and independent of the need). Do not regress on acts. Put K_j in G3's bitwise list explicitly. The same applies to "adapters: L_int × (n − θ)₊ mask" if those adapters are read while sated.

**R3 O5 (X2): `attn.feeds = on` feeds an attentive, active non-answerer.** **Repair:** gate att^unbid by a contingency gate as in R1. With that gate, `attn.feeds` is an honest operator switch and no longer also a still-face hole.

### 3. Cost arithmetic (the brief asked: "$730–1,200 per run is high, check it")

The arithmetic is internally right:
- 6.1 GFLOP per step × 7.3e8 steps = 4.45e18 FLOP per epoch → 49.5 H100-h at 25 TFLOP/s;
- 210 H100-h × $2.69–3.99 = $565–838; $730–1,200 with restarts.

The risk is the 25 TFLOP/s assumption for a fused pairwise E₁ kernel with 4 implicit iterations and adjoints. At R3's own 10 TFLOP/s fallback a run costs $1.0–1.45k. The design is high because the discs (14M pair evaluations, 1.7 GFLOP per frame), not the strip, dominate.

Ways down that keep the core:
- N_S = 192, which scales pair work by 0.56;
- 5 % subsample for epoch 1, as R1 does;
- the strip as a grid (O1);
- bf16 far field with an fp32 near field.

Together these give about 130 H100-h, or $340–510 per run, before restarts. On the M1: 1.7 GFLOP per 40 ms ≈ 43 GFLOP/s, so 6–14 ms is plausible if fused. Launch count is the risk, and G-K is the right gate.

### 4. Novelty

New:
- the two-way strip with a signed balance (honestly: a signed, matching-weighted count);
- *size-matching decided by dynamics*;
- keels as vortices felt by the field;
- repair as counter-flow annihilation.

Borrowed: the field, the ledger and Kirchhoff dynamics from L2. The idea that a debt is undone only by moving the other way is new as a mechanism.

### 5. Against the parent

It beats L2 on every CL2/CL3 objection: a full efference copy with 0/2,400 differing steps, the frozen bid head, hurt out of the leak, s_ans reach of 3.9×, and corrected bounds. O2–O4 are new defects introduced by the keels and the copy. Each has a repair.

---

## R4, The Friction Strip (O1 × L2)

### 1. Strongest form

A met bid is not a collision but a **held moment**: two dipoles in contact under Coulomb friction with an exact stick region. The normal load is the **mutual pressure** λ = (m_his f_her + m_her f_his)/M. Either side can carry the moment alone, at a fraction of the load set by the other's mass. It holds while content mismatch Δy* < w + 2μλ/k: content and pressure trade off in one inequality. Who ended it is computed by two counterfactual steps. The same load is the grip of her face's hold on the moment's token, so her smile holds while the two of them press and loosens one tick after he slips. Depth is the saturating integral of held load. The whole strip costs under 1 MFLOP per tick. If it works, "we held that moment together", "I carried it alone" and "he let go first" become exact outputs of a conservative law, read on her body. Nothing else in the competition gives the *duration and authorship of a shared moment* this way.

### 2. Objections with repairs

**R4 O1 (binding, serious): the contingency gate C_j freezes when she stops bidding, so an attentive, active non-answerer feeds her if her need-free bids stop before C has fallen.** C_j counts per bid, "so it cannot forget him". It also cannot *learn* that he went still if she makes no need-free due bids. Need-added bids do not count, because the strip reads the copy. R4's own test lowered C during ten days of bids before she stopped.
- [cr2: gates.py] Positive control: he answers for 30 minutes, then turns into an attentive, active non-answerer. While she keeps bidding, C = 0 and D rises (0.69 → 1.08 over 5 days). If her need-free bidding stops at the switch, C stays at 1, and D reaches 0 by day 3 and stays there.
- So "a still face never feeds, including after she stops bidding" fails in this order of events.
- **Repair (keeps the core):** let C_j also fall toward 0 with presence time that carries no met event (half-life of a few minutes), so it never rises without a met bid. Or drive it from R1's always-on innate jitter (his covariance with her micro-acts) rather than from bids alone. Falling toward "not contingent" is the safe direction: it never forgets a still face.

**R4 O2 (math; the hold bound is reached only with a pre-existing offset).** The static bound reproduces [cr2: r3r4.py]:
- loads 1.000 / 0.600 / 1.400 for (1, 1) / (1, 0) / (2, 0.5);
- 0.400 for (0, 1). So his solo push holds less than hers because she is lighter, which is mass-set, not chosen. **State it.**
- The momentum error of the contact step is 8.9e-16.

But from a fresh contact at zero lateral offset, my toy holds Δy* only up to 0.34 at load 1 (bound 0.50) and 0.25 at 0.6 (bound 0.38). The "+w" part needs the pair to have entered already offset. R4's 0.88–0.93 must come from a different entry. **Repair:** report the bound as 2μλ/k + (entry offset) and make G2b measure the entry-offset distribution on data, since it decides how much mismatch a moment tolerates.

**R4 O3 (math; the "vortex" is vestigial).** Dipoles are rigid Newtonian particles with mass 2πd² and pair forces. The conserved ledger is ordinary linear momentum (pairwise equal and opposite contact and far-field forces), not Kirchhoff impulse. That is fine and cheaper, but "part of L2's exact antisymmetric current" overstates the link. **Repair:** name it a particle strip and keep the antisymmetric current as J = Σ contact impulses by provenance, which R4's F1 already shows is exact.

**R4 O4 (closed loop; X1).** f_his is the load his tokens put on her reading copy. That is need-free on her side, but he answers her *realised* display (R3 O3's mechanism). If her needy display is bigger and he presses harder, the held load and depth rise from her need history. **Repair:** as R3 O3: scale f_his by (copy act / realised act) for the strip, and add a closed-loop twin arm.

**R4 O5 (ML).** The friction step is non-smooth (stick/slip switching). Learning μ's sigmoid weights and S through it gives zero or ill-defined gradients at the cone boundary. **Repair:** a smoothed cone in training (a regularised Coulomb law with width annealed to 0), exact live. That is the "ramps for training" rule applied to friction.

### 3. Checks reproduced

| Claim | Mine |
|---|---|
| load formula, impulse conservation | reproduced (above) |
| hold limit | static bound reproduced; fresh-entry limit lower (O2) |
| still face with continued bidding | reproduced |
| still face after bidding stops early | **fails** (O1) |
| twin test | 0 SHA-1 mismatches against 20,000 in the positive control; not re-run, but the harness is the right one |

### 4. Novelty

A shared moment as one frictional object held by two pushes, with exact stick, authorship of the ending by counterfactual steps, and the same load as the grip of her facial hold. Its parts are borrowed (Coulomb contact from robotics, O1's grasp body, L2's strip), but the whole is new, and the hold criterion trading content against pressure is a genuinely new idea about attunement.

### 5. Cost (note)

Under 1 MFLOP per tick for the strip. The run is O1's (A100, cheap); the discs, about 200 H100-h, are dropped. It fits the M1 easily.

### 6. Against the parents

It beats L2 for this purpose: L2's met moment lasted 1.5 s, it had no debt, and it costs a fraction. It beats O1: a shared moment is two-body, not a one-sided counterfactual. It inherits O1's need-free body. O1 above must be repaired.

---

## Fatal objections

**None.** Every objection above has a repair that keeps the design's core.

## Most original (one)

**R4, the Friction Strip:** a shared moment held by mutual pressure under Coulomb friction, whose duration, carrier and ender are exact outputs, and whose load is the grip of her own facial hold. R1's per-crossing release is the deepest repair of the round, and R3's dynamics-decided size-matching is a close second for originality.

## Key repairs, in short

- **R1:** ā from the need-free rivalry; γ only from need-free jitter.
- **R2:** a contingency gate on contact.
- **R3:** a bounded Kelvin keel; answers injected as a ratio to her realised bid; K_j by IV on all frames; the strip as a grid.
- **R4:** C_j that decays without met events; a smoothed cone in training.
- **All:** a closed-loop twin arm and an "attentive, active non-answerer" still-face arm.

## Operator questions

- Is a present, looking, *moving* partner who never answers a still face that must never feed (R2, R3 with `attn.feeds`, R4 after bidding stops)?
- May a lasting imbalance of who met whom be kept for life without bound (R3's Kelvin keel), or only its changes?
- Should mourning's speed count missed occasions she slept through (R1's `own.time.release = credited`)?

---

## Closing: agreement and disagreement with CR1

critic-CR1.md was not on disk when this file was finished, so there is no comparison. A later reader should check:
- whether CR1 treats the active non-answerer (X2) as a still face;
- whether CR1 sees R3's Kelvin growth as expressive (a lifelong debt) rather than a defect.
