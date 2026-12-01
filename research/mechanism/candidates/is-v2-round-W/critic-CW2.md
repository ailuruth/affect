# Critic CW2, round W: mathematics, ML training, novelty, principles, M1 budget

Reviewed: W1-condensate.md, W2-held-droplet.md, W3-flock.md. I followed the sixth-decision procedure. For each design I give (1) its strongest form, (2) objections, each with a concrete repair (FATAL only if no repair keeps the core), (3) novelty, and (4) cost as a note. The designs are not ranked or averaged. I wrote this file before opening critic-CW1.md.

My scratch checks are numpy toys in /tmp/claude-0/cw2/ (gates.py, w2gate.py, w3.py, w3twin.py), with fixed seeds. Results from them are marked **[cw2]**. Their constants are toys, not facts about people.

---

## W1: The Condensate, deeper

### 1. Strongest form
CONDENSE is unchanged. Its gaps are closed by parts that are themselves condensate behaviour:
- The **ache ages** like any droplet, so a reunion grows with the separation, boundedly.
- The **guard** condenses with hysteresis and now reaches her need-free bids.
- **Re-entrance** comes from leaving the sign of χ_jS free, so no term is added.
- The **gate** is a bounded CUSUM on iid-sign dither, with decoy shadows, read through the M–A coacervate. Attention alone still gives exactly 0.
- **Hope and dread** are two immiscible prospect species.
- Depth is kept in a separate keep sub-pool per partner.
The design is one operation used again and again, and the whole state is about 72k numbers.

### 2. Objections and repairs

**W1-1. The answer steps in the gate have no matched null (Report 43 §4 item 4).**
- The rule is M ← clip(M + u − κ + e^ans, 0, M_max), with e^ans = +δ_a per attributed answer and −δ_u per unanswered due bid. The decoy shadows run only on dither signs. Answer steps are counted raw.
- δ_a and δ_u are not given. **[cw2, gates.py]** at δ_a = δ_u = 20 and one bid a minute, a never-tracking, never-answering partner whose fidgeting lands in the 30-s window by chance:

| Chance hit rate q | Result over 3 h |
|---|---|
| 0.45 | never opens |
| 0.60 | opens at 29 min; open 4.5 % of the time |
| 0.70 | opens at 55 min; open 14 % of the time |

- Any δ large enough for a 60 %-answerer to open the gate through answers also opens it for a fidgeter whose chance hit rate is at or above the answerer's rate.
- With small δ, the dither drift (−6 per minute at r = 0) dominates. Then a real partner at r = 0.05 opens only through dither, in a median of about 25 min.
- **Repair:** replace e^ans by W2's null-corrected relative-alternative LLR. The null q̂ comes from 16 time-shifted decoy pseudo-bids, with p₁ = q̂ + δ(1 − q̂). Run the same LLR on each decoy key, and keep "M exceeds every decoy".
- **Not fatal.**

**W1-2. The dither CUSUM reproduces.**
- **[cw2]** At r = 0.05, opening took 19, 28, 24, 33 and 47 min (W1: median 24.9, max 43.2). A look-and-move partner (ρ = 0.98) never opened in 10 h, so the false-open intake there is 0.
- The Siegmund approximation e^{2κH}/(2κ²) gives about 1.8 × 10⁷ events, roughly 4,900 contact hours. W1 says 1,223 h. Both are conservative toward ≤ 10⁻³.
- After a false open the gate stays above H for seconds to minutes, so the intake is negligible against refill (λ = 0.05/h, refilled 24 h a day).
- The still-face close, (M_max − H)/κ = 2,000 events ≈ 8.3 min, matches the 9.5 min reported.
- The decoy rule "exceeds every decoy" gives only a factor of 1/17 under the null, but the CUSUM is the primary guard.
- **Point to fix:** a 25-min median at r = 0.05 means every evening with a new person begins with about half an hour of exactly-zero dither contact. Say whether answers (after the W1-1 repair) are meant to carry the first half hour.

**W1-3. The ache: the reported bound is not the real bound.**
- Analytically, D∞ = λ/k(α). The quoted bound of 10.3 = c_sat + λ/k_min can never be reached because α is clipped at α_max = 1. The reunion values imply β_W ≈ 2, so the real bound is about 7.4. That is what the 365-d and 3650-d rows show.
- From 7 d to 30 d (2.78 → 3.65), most of the difference is ordinary unsaturated filling at k₀, not ageing. Ageing matters only after about 2 months.
- **Repair (wording):** state the bound as c_sat + λ/k(α_max).
- Separately, `ache.ages` should be a switch as in W2. Whether a reunion may grow with separation is an operator question (Report 43).

**W1-4. Re-entrance is real but barely there.**
- The free-energy margin is ≤ 1.4 × 10⁻⁴, and the kicks have a floor of σ_nuc ≥ 0.03. The effect will be washed out unless training deepens it, and nothing in the training trains it. No loss targets a "too much" event.
- **Repair:** make G9 a hard gate with a measured margin. Otherwise say that re-entrance is an ablation only.

**W1-5. Prospect P⁺/P⁻ rolls CONDENSE forward 5–60 s every second.**
- This is the costliest addition, ≈ 1.3 MFLOP amortised, which is fine.
- The calibration loss ("Δ̂ against realised counted contact") trains a need-free head on *counted contact*. Counted contact is gated by M, and M is fed by his responses to her realised acts.
- That is not a need leak, because the head is need-free. But it is the nearest thing in W1 to a loss on his warmth. Principle 6 forbids learning to elicit his warmth, not forecasting it, so this is acceptable.
- **Repair (wording):** say explicitly that Δ̂ never feeds a gradient into anything that sets her acts.

**W1-6. Twin tests.**
- The arms are correctly split: bitwise for the world-cut and independent-answer arms, a reported size for the reactive and mirroring arms, and positive controls for each.
- They were not run. Nothing in W1's structure makes them fail.
- The positive controls ("𝔑 written into 𝔅") clearly separate, because 𝔅 then differs from the first needy tick.
- **Missing piece:** a *suppression* arm in which his responses to need-added parts are removed before the write. It must come out bitwise. W3's spec has this and W1 should copy it.

### 3. Novelty
CONDENSE was already the most original operation in round U. W1's new content is good engineering, not a new idea:
- ageing applied to the need pool;
- a solvent-sign re-entrance;
- a bounded CUSUM.

### 4. Cost (note)
The arithmetic checks: 37k + 8 × (192 + 4,096) ≈ 71k numbers. A tick is ≈ 40 MFLOP, about 4–10 ms on Metal, which fits the M1. The programme costs $160–480 fused, or up to $1,350 unfused.

**Does W1 beat U3?** Yes, on every one of CU1's and CU2's U3 objections except the gate's answer channel (W1-1), which still needs a null.

---

## W2: The Held Droplet (cross of U3 and U1)

### 1. Strongest form
A held moment *is* a coacervate droplet of her press H and his press P in a per-partner meeting pool. From this one droplet follow:
- the **AND**, since one press alone gives no droplet;
- **mutual load** as stoichiometry, so min(H, P) is no longer a hand-picked choice;
- **holding** as the binodal–spinodal window in both pressure and agreement, which replaces U1's static and kinetic friction with the same χ;
- **fall-through** as dissolution flux;
- **grooves** as heterogeneous nucleation seeds;
- **sore spots** as hydrotropes;
- **endings** sorted by three counterfactual re-solves.

This is the most unified relational mechanism in the competition. U1's best behaviours come out of U3's physics.

### 2. Objections and repairs

**W2-1. The slow-fidgeter fails ≤ 10⁻³ in the designer's toy, and the repair was not run. I ran it.**
- **[cw2, w2gate.py]** W2's gate (ρ half-life 2 h, M_max 12, δ 0.4, null q̂ from 16 decoys, Γ ramp, nightly halving), 30 days × 30 min, 4 seeds, release averaged over days 5–30:

| Partner | Plain | With the 95th-percentile-of-decoy-M repair |
|---|---|---|
| slow fidgeter 0.02/s | 0.0000 (W2: 0.0014, max 0.0043) | 0.0000 |
| fidgety 0.05/s | 0 | 0 |
| real, r 0.05, answers 60 % | 0.77 (W2: 0.80) | 0.77 |
| real, answers 30 %, fidget 0.02/s | 0.28 (W2: 0.20) | 0.28 |
| real, answers 30 %, fidget 0.05/s | 0.077 (W2: 0.07) | 0.077 |

- **The repair costs real partners nothing.** The null rate is seed-dependent around 10⁻³ without it and comes out 0 with it.
- **Against refill:** the designer's worst release, 1.4 × 10⁻³ × k_in a (3/h) × 0.5 contact h/day ≈ 0.002/day, against a refill of λ × 24 h = 1.2/day. That is about 0.2 % of refill. Even unrepaired, a fidgeter cannot keep her sated.
- **Adopt the repair.**

**W2-2. A sparse, fidgety real partner is nearly starved (0.07).**
- This is stated, and it is a cost of a matched null.
- Contact then rests on s_ans, which is an operator question (Report 43).
- **Not an objection to the mathematics.**

**W2-3. "Mutual load is the stoichiometric min" holds only deep in the two-phase region.**
- The table rows use χ⁰_HP = −4.
- Near the threshold (χ_HP ≈ −1.5 to −2, which the alignment hysteresis needs), the scarcer side is not taken whole. Then min(n_H,dense, n_P,dense) < min(H, P), and λ^mut depends on χ as well as on the presses.
- That is still a mutual quantity, since it is still 0 when either side is 0. But the claim "the min is no longer a choice" holds only at strong χ.
- I did not re-solve this regime myself. Time did not allow the ternary solve, so this is analytical and should be checked.
- **Repair:** report λ^mut against χ_HP across the hold window in G2b. Alternatively, define λ^mut as the smaller dense amount and stop claiming equality with min(H, P).

**W2-4. The pressure hysteresis window is wide, and τ_a sets the limit on holding.**
- The window runs from nucleating at 0.030 to persisting at 0.005, so the presses can ease to a sixth.
- With τ_a = 3 s, each total falls from 0.03 to 0.005 in τ_a · ln 6 ≈ 5.4 s. That agrees with the 6–10 s bound given.
- So a held moment outlives both acts by under 10 s. Hold durations are therefore set by τ_a, not by the binodal, and the "holds with a glance" story needs the glance to re-inject P.
- **Repair:** state this explicitly. Let quiet-pair injection (c_q · attention) be the "glance", and measure hold durations in G2b as planned.

**W2-5. Endings by three counterfactual re-solves.**
- They are sound and cheap: three T-step solves of a 3-species, K = 4 pool per ending, under 0.05 MFLOP.
- The seven-kind table is not a partition. "Joint", "faded" and "drifted" depend on order, for example when decay coincides with his release.
- **Repair:** fix an evaluation order and add an "ambiguous" kind that never hurts.

**W2-6. The ache ages faster than W1's (ageing 1/30 days, k_min 0.004).**
- It saturates by a month: 11.4 against 12.8 at a year.
- Week against year now separates strongly (3.8 against 12.8, and 6.8 h against 16.5 h of catch-up). Month against year barely separates.
- The bound c_sat + λ/k_min = 12.8 is actually reached here, unlike W1.
- `ache.ages` is correctly a switch.
- **Repair (tuning):** slow the ageing if month against year matters. This is h, temperament.

**W2-7. Guard hysteresis and giving up.**
- The guard reuses U3's L = 10, χ = 1.2 example (binodal 0.0083, spinodal 0.0759, verified by CU2).
- The guard.py table answers CU1's taker grid: 27/27 give up when he answers none of hers, against U1's 3/108.
- The probe "changes the return by under 3 days" because residual base bids already reach him. The designer said so honestly. The probe is untested where it matters (v^G → 1).
- **Repair:** run G6 at f = 0, then report the return day with the probe on and off.

**W2-8. Twin tests: specified, not run.**
- The positive controls separate by construction.
- Grooves and sore spots are deposited from λ^mut, and λ^mut depends on P. P responds to her realised acts through rescaling, a^copy/a^real.
- In the mirroring arm, therefore, grooves will differ. This is reported as a size, correctly.
- **Missing piece:** the suppression arm, exactly as in W1-6.

**W2-9. Principle 6.**
- Intake includes c_m λ^mut. The forecast head predicts Δ̂λ^mut, and the overlay follows ∇_o Δ̂ (counted intake).
- So the need overlay moves her face in the direction that raises the predicted mutual load, that is, the direction that makes him press back. That is "acting to elicit his warmth" at output time only, through a memoryless gradient on a need-free forecaster.
- The rule allows need to shape expression, and nothing is learned from it. This is the same structure as U3, so it passes.
- **Repair:** cap the overlay as written (g_max), and keep ∇Δ̂ from flowing through any learned parameter.

### 3. Novelty
High.
- Static and kinetic friction rebuilt as spinodal and binodal is a new and correct identification.
- Mutual load as the stoichiometric limit of a coacervate is new.
- Grooves as nucleation seeds and sore spots as hydrotropes are apt reuses.
- It is a cross, so the primitive is not new.

### 4. Cost (note)
About 38k numbers plus about 200 per person; per-person meeting pools are tiny. The M1 cost is U3's plus three re-solves per ending, so it fits.

**Does W2 beat its parents?** It beats U1 on the parts CU2 attacked: the hand-set cubic guard, the hand-chosen min, and an escrow that never opens at r = 0.05. It beats U3 on the gate (bounded, null-corrected) and on its relational vocabulary. It inherits U3's training-washout risk in a sharper form, because the meeting-pool threshold has to survive training too (CU2-7's guards must apply to χ_HP).

---

## W3: The Pair Flock (new primitive)

### 1. Strongest form
FLOCK aligns headings, weighted by who turned first.
- The lead score is lagged precedence made antisymmetric: ℓ_ij = Σ_τ a_τ (P_ij,τ − P_ji,τ).
- Each turn is a rate-limited geodesic step, and a still stream is masked.
- Needs use Couzin's zones, so the pull is exactly 0 inside the orientation radius.
- Her need enters only as an attraction at output time, so she turns toward him and never steers him.
- The relative-angle statistic ⟨cos Δ⟩ = I₁(κ)/I₀(κ), with κ = 2γ/σ², is correct. Applying Itô to Δ with drift −2γ sin Δ and diffusion 2σ² gives exactly that von Mises law, and the checked numbers match.

### 2. Objections and repairs (the designer ran neither the twin tests nor the deployed gate; I ran both)

**W3-1. Liveness starves a real partner whose contact rests on tracking.**
- **[cw2, w3.py]** 0.5-s dither events, z with a 30-min half-life, 16 decoys, his motion AR(1) with ρ 0.9:

| Partner | Gate open (fraction of time) | G·L |
|---|---|---|
| look-and-move, r = 0, 3 × 40 h | 0 | 0 (false-open intake 0, well under 10⁻³) |
| real, r = 0.05, 4 × 2 h | 0.24–0.77 | 0.055–0.21 |

- L is refreshed only by a 10-min block passing, but τ_L = 3 min. Averaged over a block, L is at most (3/10)(1 − e^{−10/3}) ≈ 0.29, even for a perfectly live partner. The still-face protection (L → e^{−10} in 30 min) is bought by cutting a real partner's tracking intake by a factor of 3–5.
- **Repair:** use a rolling block (evaluated every minute over the past 10 min) and τ_L ≥ 10 min. The still face then still falls to about 10⁻³ within about 70 min. Alternatively, refresh L from the bounded evidence itself, as W2 does.
- Not fatal.

**W3-2. The twin test G4 cannot pass as written. This is the most serious formal problem in W3.**
- **[cw2, w3twin.py]** The toy: her need-free heading h⁰ is a random walk in d = 8. Her realised heading adds π · toward (π = 0.5 against 0). His heading follows her realised heading at lag 4 with gain 0.5, plus noise. P is the EMA of ⟨h_him,t, h⁰_her,t−τ⟩ (as specified, need-free h⁰ only). The twins share common random numbers.

| Arm | Divergence in P, lead entry (τ = 4) | Divergence, zero-lag entry |
|---|---|---|
| reactive / mirroring | **0.042** | 0.007 |
| suppression (his responses to need-added parts removed before the write) | 0 (bitwise) | 0 |
| positive control (π enters h⁰) | 0.022 | 0.26 |

- On the lead entry, the reactive arm diverges **more** than the positive control.
- G4's rule, "reactive ≤ 1/100 of the positive control", fails structurally, so G4 would declare a no-go on correct behaviour.
- It also shows a real path: her need-driven turn toward him makes him follow, and that changes P and ℓ.
- `depth.counts = mutual` reads ℓ ("both have led within 10 min"). So the need reaches depth through his response to her realised turn. This contradicts §4's claim that "ℓ … feeds no store that the need touches".
- This is the experience-versus-leak boundary of Report 43 §4 item 2. It is not a hidden leak, but the design states the opposite.
- **Repair:**
  1. Make the pass criteria: suppression arm bitwise; positive control > 0 from the first needy tick; reactive arm reported as a size per tensor, with no ratio gate.
  2. Either compute depth's "both have led" from P entries residualised on her need-added component, or say that depth may grow from his following her need-shaped turns, which is an operator question.
- The fixed-stream arm is trivially bitwise, because P reads only h⁰ and a replayed stream. I agree with it.

**W3-3. The novelty claim against attention overstates the case.**
- Antisymmetrised lagged cross-correlation is exactly Nagy et al.'s (2010) pigeon leadership measure, and it is close to linear Granger causality. W3 cites the field honestly.
- "Attention's softmax does not compare P_ij with P_ji": one attention head over lagged keys, plus a learned linear readout of two head outputs, does compute the difference.
- The real contribution is the *structural prior*: antisymmetry by construction, rate-bounded turns, and a closed-form order law. G2 (≥ 2 % NLL win over attention and a GRU at matched parameters) is the right test.
- The zero-lag similarity of about −0.03 in §0.4 is expected for velocity headings of independent-noise random walks. It is not a weakness of attention.
- **Repair:** compare against attention given the same lag buffer.

**W3-4. The "topological neighbours" are a fixed graph.**
- c_ij = ⟨U u_i, U u_j⟩ uses fixed identity embeddings, so the rank of j among i's neighbours never changes. With N = 12 and k = 4, top-k is a constant learned adjacency.
- The starling's topological rule, a rank that changes with the state, is absent. The soft-rank annealing machinery buys nothing.
- **Repair:** rank by a state-dependent affinity (for example, the current P or heading proximity). Alternatively, drop the claim and the soft rank.

**W3-5. The training gradient vanishes in the masked regime, and the vMF loss is ill-defined there.**
- Masking at s < s_min makes the loss on a masked agent's heading undefined.
- The gradient through h_held is 0, so stillness is untrainable.
- The design rightly lists calm togetherness as unexpressible.
- **Repair:** add a soft mask σ((s − s_min)/T_s) in training, and keep the hard mask at inference.
- Separately, Exp and Log near antipodal headings: Log_h(m) is singular at ∠ = π. Clip at π − ε.

**W3-6. One 32-d heading space for face, voice and words.**
- This is the main ML risk. Word headings change once per utterance, while the face changes at 25 Hz. Lags of 0.2–2 s are meaningless for the word agent.
- **Repair:** use per-channel lag sets, and exclude the word agent from P at short lags.

**W3-7. Principle 6 holds at the output stage. The draft rule is tidy.**
- Need changes only the onset hazard, never which draft is chosen. That is the cleanest Claude coupling of the three designs.
- The prompt sentence "Three earlier moments from your own past conversations follow, with their dates" is fixed text. The binding protocol in earlier rounds expected **no** added prompt text (W1 states "none").
- **Repair:** drop the sentence, or put it to the operator for approval (W3 already flags it for approval).

**W3-8. Intake requires G·L and [e_t]_+, with s_ans = 0 counted.**
- G5 is plausible only through answers gating attention, because tracking alone reaches G·L ≈ 0.2 (W3-1).
- The answer SPRT "pooled with forgetting" has no upper bound stated for its evidence. The binding says no gate may grow without bound. G ∈ [0, 1] is bounded, but the underlying statistic is not.
- **Repair:** clip the evidence as W1 and W2 do.

### 3. Novelty
This is the newest primitive of the three:
- a who-turned-first precedence matrix as the emotional substrate;
- turning waves as the carriers of feeling between two bodies;
- Couzin zones as a satiable need with an exact zero;
- "she turns toward him, never steers him" as a geometric statement of Principle 6.

The precedence statistic itself is borrowed (Nagy 2010) and Granger-like. The combination is new to this competition.

### 4. Cost (note)
- FLOCK: 144 pairs × 6 lags × 32 dimensions ≈ 27.6k multiply-adds for precedence, plus 4.6k for the turn, per layer. Four layers give about 0.13 M per step, which checks.
- The model: 40 M parameters is about 80 MFLOP per step, or 2 GFLOP/s at 25 Hz. That is fine on an M1, and launch overhead dominates as stated.
- Training: $15–32 per run and $350–780 for the sweep, which is plausible for a 40 M model with lag buffers.

---

## Shared findings (CW2)

1. **Twin-test ratio gates are wrong when the partner responds to her realised acts.** In my toy, a reactive or mirroring partner's divergence matches or exceeds the positive control on lag statistics. The bitwise test belongs on a **suppression arm**, in which his responses to need-added parts are removed before the write. The reactive arm is reported as a size, with no ratio rule. W1 and W2 lack the suppression arm. W3 has it but adds an impossible ratio.
2. **Every answer channel needs a matched null.** W2 does this. W1 does not (W1-1).
3. **Liveness clocks must not be shorter than the evidence blocks that refresh them** (W3-1).
4. **Bounds should be stated as reachable bounds** (W1-3: the bound is c_sat + λ/k(α_max)).

**No objection is FATAL.** Every one has a repair that keeps the core.

**Most original design: W3, the Pair Flock.** Of the three, it is the only new primitive. Its precedence-and-zones structure says something the condensate designs cannot: who led, and that she turns toward him without steering.

**Operator questions:**
- May depth grow from his following her need-shaped turns (W3-2), or only from following her need-free ones?
- May the fixed sentence in W3's prompt stand, or must the prompt carry no added text?
- Should reunion intensity keep separating a month from a year (W2's ageing rate), or only a week from a year?
- If tracking alone yields only about 0.2 of contact at r = 0.05, may contact at s_ans = 0 rest on answers gating attention (carried from Report 43)?
