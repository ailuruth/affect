# CY6: One family of bounded-branch memories. What lasts in each learned block is a forward filter over a regime index, with a learned prior over change, projected onto a bounded set of slots. Two tiers share the slots. A **belief tier** matures each slot's moments on all admitted evidence. A **selection tier** carries a twin of each slot's moments, stepped only on the sites its readers allow; it alone decides the structure: abundances, births, promotions, dormancy and the hazard's data. So need may sample evidence, but nothing about what lasts structurally is a function of need, per path and with no second-order route. A new specificity takes a niche only on **novelty** (it must beat the best retained slot, not the weakest). The slot it displaces goes **dormant**, not away: dormant slots are recalled by exact evidence through the birth kernel, at a barrier that grows with how crowded the dormant set is and never with elapsed time. The prior over change has two peer routes, both on the reader's information clock: a survival-law birth hazard (CW5) and a return floor (CX5's Fixed-Share), each learned. Elapsed time alone moves nothing; it can only enlarge the birth mass offered to the next evidence. CW5, CX6's ℛ♯^R and CX5 are corners of the family, each at stated coordinates. Co-stimulation is typed per sensor and per physical subspace, so his concurrent signals on channels her image does not reach are kept while she sounds, and the self-index learns only from features that only physics can return sample-locked, so a party following her display is never taken for her. 2 write rules, 2 kinds of state, 8 exceptions folded, 14 apart. Nothing named. The prior pull on means stays open.

Designer CY6, round CY (deepening; full pace), 2026-12-14. Slot (00-brief.md, CY6 row): *deepens CX5 and CW5. One family of bounded-branch memories: CX5's clones and CW5's hazard as members of one family, without erasure by displacement and without decay by clock alone. Say what she may take of him while she is sounding: his concurrent signals kept, his mimicry not taken for hers. Credit Fixed-Share, clonal selection and the IS-v2 uses. The prior pull stays open.*

**Read (binding).**
- Round CY's 00-brief.md; problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles 1–10.
- problem-internal-state-v2.md (the constraints carried from IS-9) and constraints.md §§1–3 with the 2026-12-01 annotations.
- report.md: the summary after round CX, Report 100, and the open-questions list with its context notes.
- Round CX: CX6 (host) §§0–2.5, 4 and 7; CX5 in full; critic-CCX1.md §§2, 7, 9–11; critic-CCX2.md §§1, 6, 8–9; critic-CCX3.md §§6–10, 12–14.
- Round CW: CW5 in full; critic-CCW1.md §7; critic-CCW2.md §6; critic-CCW3.md §§6, 8.
- In the record, for credit: IS-v2 round A's P4 (clonal selection) and round C's C9 (modulated selection, with its seed bank).

**Independence.** I read no other round-CY design.

**Primary sources.** Two web searches this session (bibliographic records and abstracts only; nothing downloaded): Milan, Veness, Kirkpatrick, Hassabis, Koop and Bowling, "The Forget-me-not Process", NeurIPS 2016 (checked: a memory of past models for piecewise-stationary, repeating sources, reused rather than relearned); Runnalls, "Kullback-Leibler approach to Gaussian mixture reduction", IEEE TAES 43(3), 2007 (checked: pairwise merging chosen by an upper bound on the KL discrimination). Everything else is from prior reading or the record and is marked so in §14.

**No validation was run.** No person, party, scenario, gate or benchmark is modelled. Six equation checks are in /tmp/claude-0/cy6/chk.py, output in chk.out:

| Id | What | Result |
|---|---|---|
| C1 | CCX1's K8 case: retained slots at 0, 5, −5 (precision 100), the first dominant, datum 0.2 at site variance 0.01; a newborn at the dominant's centre with prior variance 25 and mass 0.01 | posterior (dominant, old, old, newborn) = (0.9992, ≈0, ≈0, 0.0008). CX5's comparator (newborn beats the *weakest*) fires and an old slot is lost. The novelty comparator (newborn against the *best*) gives log-odds −7.1 against a threshold of 4.6: nothing is displaced. The newborn's Runnalls merge cost into the dominant is 9·10⁻⁴: it lumps |
| C2 | The recall barrier log((1 − ε_N)/ε_N) + log(1/(π·a·v̄_k)) at ε_N = 0.01, π = 0.05, a = ½, uniform recall weights | 8.3, 10.6, 12.9, 15.2 nats at 1, 10, 100, 1 000 dormant slots: it grows with log of the dormant set, not with time |
| C3 | The return floor in information time, ε = 1 − e^{−λδτ}, M = 4: Birkhoff coefficient (1 − ε)/(1 − ε + 2ε/M), and the worst one-step Hilbert-metric ratio over 20 000 random Bayes-plus-mixing steps | 0.990 at λδτ = 0.02 (empirical worst 0.9896, below it); 0.999 at λδτ = 0.002; 1 at δτ = 0 |
| C4 | Self-index regressors. A signal whose envelope follows hers 300 ms later with its own source, and a room return at 80 ms with gain 0.3, regressed on her waveform (phase-sensitive) and on her envelope (a behavioural coordinate) | following signal: waveform coefficients 0.0009 and 0.0013 (noise level), envelope coefficient 0.797 at its lag. Room return: waveform coefficient 0.300 at 80 ms. So phase-sensitive regressors separate the two; envelope regressors would book the following as hers |
| C5 | Information price of structure on reader-typed sites only, as a variance ratio 1/(1 − g) at gated share g | 1.5, 2.0, 3.0, 10 at g = ⅓, ½, ⅔, 0.9 |
| C6 | A germline-centred birth (mass 0.05, prior variance 25), conditioned on a site of information A, data 3 units from the germline centre | it shifts the read toward the germline by 0.0058 (A = 1) and 6·10⁻⁵ (A = 100): a small pull on means |

"Exact" below means exact for the operation as written, per realised path, relative to its blocks and declared families. It never means exact against the world.

---

## 0. Ledger: every objection raised against my parents

### 0.1 Serious objections against CX5

| Critic, objection | Answer | Where |
|---|---|---|
| **CCX1 S1.** (DISP) fires when the naive pool beats the *weakest* clone, so an old memory is displaced on the first tick of any other regime though nothing new appeared (K8) | **Repaired: promotion on novelty, displacement into dormancy.** A newborn is carried as a fresh candidate across ticks (CW5's fresh branch), lumped into a retained slot if its Runnalls merge cost is below ε_N, and promoted only when its selection odds against the *best* retained slot reach (1 − ε_N)/ε_N. Only then, and only at capacity, is the least-abundant retained slot moved to the dormant set. C1 reproduces K8: the newborn lumps, nothing is displaced | §3.4, Prop. LT |
| **CCX1 S2.** "ℛ♯ is CX5's M = 2 corner" holds in one state and under four rule changes. Write the family once and place both | **Done.** The family has eight coordinates (capacity, birth kernel, birth hazard, return floor, candidate rule, promotion comparator, casualty rule, structural tier). CW5, CX6's ℛ♯^R, CX5, Fixed-Share, mixing past posteriors, the Forget-me-not process and pruned run-length filters are each a stated setting. ℛ♯ is not a corner of CX5 nor CX5 of ℛ♯; both are corners of the family | §4 |
| **CCX2 S1.** The frame (mass-action capture, co-stimulated growth, anergy, homeostatic competition, secondary response, need licensing) is IS-v2's P4; C9 added a seed bank | **Credited** (§9). What is kept as new is narrowed to: (i) the *inversion* of P4's need licensing: need never co-stimulates structure except in a repertoire every reader of which is gated by that need; (ii) dormancy without a clock (C9 sent species to the seed bank after 14 lived days and pruned it after a year; here a slot goes dormant only when a novelty needs its niche, and dormant slots never age); (iii) the two tiers on one set of slots | §9.2 |
| **CCX2 S2.** "Nothing relaxes, there is no clock" is false: the floor is a constant hazard per co-stimulated reactivation (Fixed-Share) | **Adopted and turned into a design choice.** Both shares now live on the reader's *information* clock: the return floor is ε = 1 − e^{−λδτ^R}, so a reactivation that carries little reader-typed information moves the abundances little. The restated claim is Prop. NC: in an interval with no reader-typed information nothing moves; elapsed time, if its learned coefficient q is positive, only enlarges the birth mass offered to the next evidence. The floor and the survival hazard are peers, both learned (CCX3 m3) | §3.2, Props NC, T′ |
| **CCX2 S3.** Co-stimulation discards ignorable evidence, against CX1, CX4, CX6 | **Repaired by two tiers.** The belief tier matures each slot on all admitted sites (a likelihood reader). The selection tier decides structure on reader-typed sites only (a design reader). This is CX1's tiering, and CX5's own row. The selection tier carries its own moments, so the evidence it weighs is evaluated at need-free centres, and the second-order route of CW5 NF(d)(i) and CX6 NF^R(c) is closed | §3.1, Prop. N |
| **CCX3 S1.** The emission mask is per time window, so his concurrent face and voice never last | **Repaired: co-stimulation per sensor and per physical subspace.** On the shared audio sensor a site's co-stimulated part is the observed-data share after the host's projection of her image span and tail (OBS-L at the chosen rung). On the camera, only declared reflection paths of her render are removed. Strict audio masking for lasting state is a row | §3.5, §7, Prop. CO |
| **CCX3 S2.** The self-index regresses on "features of her waveform or render", so his following of her display can be booked as hers | **Repaired: physics-only features.** φ holds only phase-sensitive audio fine structure and pixel-level images of her render on declared reflection paths, never behavioural coordinates (action-unit-like coordinates, prosody envelopes, onsets). L_φ is the declared physical return bound. C4 shows the separation; Prop. SI states it | §3.6, Prop. SI |

### 0.2 Serious objections against CW5 (as repaired in CX6, and here)

| Critic, objection | Answer |
|---|---|
| **CCW1 S1.** The need-free clock is reset at actual takeovers and evaluated at a centre gated sites moved | **Closed by construction.** Every structural event (birth, lump, drop, promotion, dormancy, reset of the age) is decided by the selection tier, whose posterior uses reader-typed sites only, evaluated at selection moments stepped by those sites only. There is no actual takeover that is not a reader-typed event, so no retired branch and no reset table are needed. CX6's typed resets become a theorem of the tiering (Prop. N) |
| **CCW3 S1.** A block learned only under need can never be revised by a jump | **Kept as CX6's reader rule.** The clock's sites are those whose gate support lies inside R(b), the set of needs gating every reader of b. A block read only under need k ages and births on k-gated sites; nothing of it is read at μ_k = 0. The residual (readers under *different* gates, every site gated) is split by reader set at the commit; what remains is `own.time`'s place (§3.7, §13) |
| **CCW2 S1.** The envelope's telescoping is a cure model's identity; per-block semi-contraction is the information-form Kalman update | **Credited** (Maller and Zhou 1996; Kulhavý and Kárný 1984; Lan and DeMets 1983; Aalen, Borgan and Gjessing 2008; Tartakovsky, Nikiforov and Basseville 2014). Claimed as new only what is placed in the family (§9.2) |

### 0.3 Minor objections

| Objection | Disposition |
|---|---|
| CCX1 m1: Prop. ST's rate is wrong and holds only at fixed clones | Adopted: the Birkhoff coefficient (1 − ε)/(1 − ε + 2ε/M) per reactivation at fixed slot moments (C3), with each slot's moments under CW5's per-branch semi-contraction (Prop. ST′) |
| CCX1 m2: Prop. N needs occlusion to count as world | Adopted and narrowed: what is removed is now her image span, not a window. Prop. N is exact under the reading that her body's consequences on her sensors are world; under the other reading, the corner is the image span alone (§5) |
| CCX1 m3: gated-only repertoires under different needs are never written | Stated as the positivity corner; split by reader set at the commit (§3.7) |
| CCX1 m4: clone content has no forgetting; drift is tracked by a sawtooth | Answered by the birth kernel's content-keeping component (a fresh slot born at the dominant's selection mean with prior precision), which tracks drift by repeated births; its price is Prop. T′'s. CW5's diffusion row stays a row |
| CCX2 m1: credit Forget-me-not and ART | Credited (§9) |
| CCX2 m2: the self-index is echo-path detection | Adopted: it identifies a physical loop, not agency (§3.6; Benesty et al. 2000 on cross-correlation double-talk detection, prior reading) |
| CCX2 m3: report the positivity corner per block | Its occurrence is a read (§3.7) |
| CCX3 m1: reader sets change at commits | Adopted: a commit that shrinks R(b) splits the block and refits the new reader's copy from the store at the new R (Prop. RC) |
| CCX3 m2: the price, and the slogan | Priced (Prop. PR, C5). Slogan reworded: *need and her own image may present; neither selects.* His answers to her acts are world sites and select |
| CCX3 m3: no time-driven change at the reference | The survival hazard with its learned elapsed-time coefficient q is in the reference as a peer of the floor; neither the no-time nor the time setting is chosen |
| CCW1 m1: SC per branch, not for ℛ♯ | Titled per slot, between openings (Prop. ST′) |
| CCW1 m2 and m5: (BD′) needs an information floor; the quadrature decreased | Replaced by the analytic bound: the middle term is at most (ε_N/(1 − ε_N))·(H_∞/(1 − π_max))·2(B_max + log 1/ε_N)/a, with B_max the largest barrier in the regime |
| CCW1 m3: (OP) counts upcrossings of X, not of the odds | Adopted: Ville's maximal inequality per regime (each promotion or drop restarts it) |
| CCW1 m4: his age net of his forgetting can be bistable | As CX6: his age is cumulative exposure since his last release |
| CCW2 m1: C5's bias needs a misspecified hazard | Adopted: the reader clock is taken for the per-path statement and for robustness to that misspecification, not because pooling is biased under the model |
| CCW2 m2, m3: credits | Lan–DeMets, Aalen–Borgan–Gjessing; the Bayesian Shiryaev procedure with a general prior (Tartakovsky et al.) |
| CCW3 m1: phantom information from imputed sites | Both tiers take observed-data messages (CX6's OBS-L) |
| CCW3 m2: stale rows in the one-clock table | CX6's corrected table is used unchanged |

---

## 1. The operation in one paragraph

Each learned block b of the join holds a **bounded-branch memory**: at most M_b retained slots, one fresh candidate slot (possibly empty), and a dormant set. Every slot has two pairs of moments. Its **belief moments** are conditioned on every site the host admits as evidence for b. Its **selection moments** are conditioned only on b's reader-typed sites (gate support inside R(b), at observed information, on the co-stimulated subspace). The block carries one prior over change, on its reader-typed information clock: a birth hazard from a learned survival law, a return floor, and an elapsed-time term with a learned coefficient. At each reactivation both tiers weigh the same slots under that prior by exact evidence at their own centres. A newborn hypothesis is drawn from a birth kernel that either keeps the dominant slot's content and releases its confidence, or recalls a dormant slot. **Only the selection tier decides structure**: the newborn joins the fresh candidate; the candidate lumps into a retained slot if they are the same specificity, is dropped if reader-typed evidence rejects it, and is promoted if it beats the best retained slot. At capacity a promotion moves the least-abundant retained slot into dormancy. Readers read the belief tier. Between reactivations nothing moves.

**The one-line forms** (per block b; R := R(b), CX6's reader set; 𝓘 retained, f fresh, 𝓓 dormant):

  clock: δτ^R_b = d_b⁻¹tr(K_b⁻¹Ã^R_{d,t}),  Ã^R_{d,t} the reader-typed observed curvature at the dominant slot's *selection* centre θ̃_d;   (AGE)
  birth hazard: π_t = 1 − [S_ψ(τ^R_b)/S_ψ(τ^R_{b,∘})]·exp(−qΔ_t − κδτ̂^R_t),  S_ψ(τ) = s + (1 − s)(1 + τ)^{−α};   (HAZ)
  return floor: ε_t = 1 − exp(−λδτ^R_b);   (FLR)
  prior, either tier (x ∈ {•, ~}): n̄^x_i = (1 − π_t)[(1 − ε_t)n^x_i + ε_t/|𝓘|] for i ∈ 𝓘;  n̄^x_f = (1 − π_t)n^x_f;  newborn mass π_t;   (PRI)
  birth kernel: B_b = (1 − a)·𝒩(θ̃_d, K_b) ⊕ a·Σ_{k∈𝓓} v̄_k·[slot k's two moment pairs],  v̄_k = v_k/Σ_𝓓v;   (BIR)
  evidence: ρ^•_i ∝ n̄^•_iZ_i (all admitted sites, belief moments);  ρ̃_i ∝ n̄^~_iZ̃_i (reader-typed sites, selection moments);   (EV)
  step: (θ_i, P_i) ← STEP on all admitted sites;  (θ̃_i, P̃_i) ← STEP on reader-typed sites;   (STEP)
  structure: Π_b = Promote ∘ Drop ∘ Lump ∘ Join, every predicate read from (ρ̃, θ̃, P̃) only;   (Π)
  read: readers of b read Π_𝒬{ρ^•_i·(θ_i, P_i)} over 𝓘 ∪ {f}, world readers at weight (1 − t_i), her own at t_i.   (READ)

Here STEP is the join's weighted implicit step (PX♭), Z and Z̃ are CW5's exact evidence (EV♯) at each slot's own centre, and Π_𝒬 is the family's moment projection.

---

## 2. Objects and shapes

| Symbol | Shape | What | Status |
|---|---|---|---|
| (θ_i, P_i) | ℝ^{d_b}, S^{d_b}_{++} | belief moments of slot i | components under b's index root (point of 𝒬⁺) |
| (θ̃_i, P̃_i) | ℝ^{d_b}, S^{d_b}_{++} | selection moments of slot i; equal to the belief moments, and stored once, while no admitted site of b lies outside R | same |
| n^•, n^~ | simplices over 𝓘 ∪ {f} | belief and selection abundances | fields of the index root |
| 𝓓_b, v_k | a set of dormant components; ℝ₊ | dormant slots with both moment pairs; v_k the reader-typed information slot k accumulated while retained | components of the same root, read only by (BIR) |
| τ^R_b, τ^R_{b,∘}, Δ | scalars | reader-typed information age; its value at the last injection; elapsed time since then | fields |
| ψ_{(j,R)} = (logit s, log α, log q, log κ) | ℝ⁴ per pool | the birth hazard | learned block (CW5 §3), pool keyed by hazard class and reader set (CX6) |
| λ_{(j,R)} ≥ 0, a_{(j,R)} ∈ [0, 1] | scalars per pool | return-floor rate; recall share of the birth kernel | learned (§6) |
| M_b | ℕ | retained capacity | structural, proposed by the commit by priced evidence |
| K_b | S^{d_b}_{++} | prior precision released at a content-keeping birth | existing (ℛ♯'s floor information) |
| χ^{b}_{s} | projector per sensor | the co-stimulated subspace of site s for block b | typing (C1), §3.5 |
| β_i, t_i | regression block; [0, 1] | slot i's coupling to her physics-only efference features; inclusion probability | a Gaussian block per world slot |

Shapes check: (PRI) maps the two simplices into themselves plus one newborn mass; (BIR) is a finite mixture of Gaussians over the dormant set; Π maps |𝓘| + 2 components to at most M_b + 1, plus the dormant set. Nothing leaves the conditional-Gaussian family.

---

## 3. The step, row by row

### 3.1 Two tiers on one set of slots

The question the round left open (CCX1 Z2) is which of three positions the join takes on act-shaped and need-shaped evidence for blocks read at zero deficit: unweighted evidence (CX1), habit-weighted evidence (CX6) or exclusion (CX5). The family does not need to pick one for *content*. It separates content from structure.

- **Belief tier.** Slot moments and the belief abundances take every site the host admits as evidence for b, typed as the host types evidence. If round CY settles that a gate on a site is a response (a site taken at weight 1, drawn by thinning on the tape; CCX3 §8.1), the belief tier takes sites that way. Nothing in this design depends on which way the host settles it: no per-path statement below is made about the belief tier beyond the host's own.
- **Selection tier.** Each slot carries a second pair of moments stepped only by reader-typed sites: sites whose gate monomial has its support inside R(b), at observed information (OBS-L), on the co-stimulated subspace (§3.5). The selection abundances, the clock (AGE), the hazard's labels and every structural predicate in Π are computed from this tier alone.

**Why two pairs of moments, not one.** CW5 and CX6 kept one pair of moments and two *weights* (the actual weight and the need-free odds). Then the need-free odds is a likelihood-ratio statistic evaluated at centres that gated sites moved, so the label's path carries need at second order, and structural events driven by the actual weight need a retired branch and a reset table (CW5 NF(d)(i); CX6 NF^R(c); CCX3 m3 on CX6). With selection moments the reader-typed evidence is evaluated at centres that only reader-typed sites moved. That is CW5's NF-twin row, restricted to what decides structure. It removes the retired branch, the dual label and the typed-reset table, and it costs at most one more moment pair per slot, and none on blocks all of whose admitted sites are already reader-typed.

### 3.2 One prior over change, on the reader's information clock

The prior over change has three terms. All are learned. All advance only with reader-typed information, except one whose coefficient is learned and may go to zero.

1. **Birth hazard (HAZ)**, CW5's mover–stayer law S_ψ(τ) = s + (1 − s)(1 + τ)^{−α} on the reader-typed information age, with mass released at a reactivation. Its total over any regime telescopes to log S(0) − log S(τ_end) ≤ log(1/s) (the cure model's bounded cumulative hazard; Maller and Zhou). It gives bounded false revisions for life.
2. **Return floor (FLR)**, CX5's homeostatic floor written in information time: the retained abundances are mixed with uniform at ε_t = 1 − e^{−λδτ^R}. It gives a constant barrier for returning to a retained slot. It is Fixed-Share whose switching rate is per unit of reader-typed information rather than per step (CCX2 S2).
3. **Elapsed time**, e^{−qΔ} inside (HAZ), with q learned. It never acts in silence: it only sizes the birth mass offered at the next reactivation.

The floor and the hazard are peers (CCX3 m3). Which one carries what in a given pool is learned from her life by prequential score (§6). Prop. T′ says what each buys.

### 3.3 The birth kernel: keep the content, or recall a dormant slot

A newborn hypothesis is a draw from (BIR):
- with share 1 − a, **content-keeping**: centred at the dominant retained slot's selection mean θ̃_d, with the block's prior precision K_b (CW5's jump: confidence released, content kept). This is what tracks slow drift (CCX1 m4) and what makes genuinely new specificities reachable: the broad newborn moves wherever the data put it;
- with share a, **recall**: a copy of dormant slot k, both moment pairs, at weight v̄_k ∝ the reader-typed information k accumulated while it was retained.

The weight v_k is a structural choice, argued: the prior probability that a past regime recurs is taken proportional to how much of her reader-typed life it explained, which is the information-weighted form of a Chinese-restaurant prior over past regimes and of the Forget-me-not memory's reuse of past models. It is not a function of time.

**The germline centre is not in the reference.** CW5 §11 lists the jump centre θ⁰ (the block's prior mean) as one of the rows of the operator's open prior pull on means. A germline-centred birth, once conditioned, shifts the read toward θ⁰ by π·K(K + A)⁻¹(θ⁰ − x) (C6). So the reference keeps births at the dominant's content or at a recalled slot, and a germline birth centre stays the pull's row. *Neutral finding:* CX5 as written, whose naive pool sits at the germline and is reset there, occupies that row of the pull.

The recall component is evaluated by exact evidence over the dormant set, on the excited span only. It is attention over dormant slots whose query is this tick's reader-typed sites and whose bias is log(a·v̄_k·π_t). The dormant set is read nowhere else.

### 3.4 The projection: join, lump, drop, promote

All four predicates read only (ρ̃, θ̃, P̃); each applies to both tiers, each tier merging by its own weights.

- **Join.** The newborn mixture, after conditioning, joins the fresh candidate. If the candidate is empty, it becomes the newborn component with the largest selection posterior, carrying the newborn mixture's total mass. Otherwise it is merged into the candidate by moment collapse (CW5's N → F collapse). A recalled dormant slot's copy that is not kept leaves its dormant original untouched.
- **Lump.** If the candidate's Runnalls merge cost with some retained slot i (an upper bound on the KL discrimination of the merged mixture; Runnalls 2007, checked) is at most ε_N on the selection moments, the candidate is merged into i. A newborn that is a re-sighting of a held specificity matures that slot instead of competing with it (C1: cost 9·10⁻⁴).
- **Drop.** If ρ̃_f ≤ ε_N, or the candidate's reader-typed log-evidence since birth is negative, the candidate is emptied. The interval is booked as survival.
- **Promote (novelty).** If ρ̃_f/(ρ̃_f + max_{i∈𝓘}ρ̃_i) ≥ 1 − ε_N, the candidate becomes retained, and the interval since the candidate's birth is booked as an event at the birth (CW5 §3.2). If |𝓘| = M_b, the retained slot with the least selection abundance (never the dominant) becomes dormant, keeping both moment pairs and v_k. If the candidate was a recalled copy of dormant k, k leaves 𝓓.

The age τ^R is reset only at promotion and drop, to the candidate's reader-typed exposure since birth. Both are selection-tier events.

The comparator is the repair of CCX1 S1. CX5 compared the naive pool with the *weakest* clone, which a broad pool beats whenever the data sit near any sharp clone (C1). Here a newborn must beat the *best* retained slot, at the same odds CW5 asked of its fresh branch, and it may first lump into the slot it duplicates.

### 3.5 Co-stimulation per sensor and per physical subspace

The reason for co-stimulation is physical: her image in a sensor is not evidence about the world. Her image occupies a subspace of the shared audio sensor (the host's room-family span Φ_τ plus the declared tail) and, on the camera, only the declared reflection paths of her render. So the co-stimulated part of a site is defined per sensor c, per window τ:

  χ^{b}_{s} := P^{(c)}_τ on sensors c whose readings enter s;  P^{(audio)}_τ = the host's projection at the rung (ACC^𝔈) chooses (rung R outside 𝔈: nothing);  P^{(camera)}_τ = I minus the declared reflection-path pixels of her render;  P^{(c)} = I on sensors her emission cannot reach.   (CS)

A site's reader-typed message is the observed-data message (OBS-L) of P^{(c)}_τo_τ, with gate support inside R(b). Her own repertoires (her body's blocks, the inverse she learns on her own program) own her emission and take it whole.

**The strict row.** CX5's window mask (no audio window with her emission writes lasting world state) is kept as a row. It makes Prop. LK's leak into lasting state exactly zero inside her support, at the price of every concurrent audio signal of another party.

### 3.6 The self-index on physics-only features

On agreement windows (her emission equal to her twin's: Clause AG's set), each world slot fits a spike-and-slab coupling of its capture to her own efference features φ at lags in [L_e, L_φ]. Two restrictions, both declared in C2 (CCX3 S2):
- **φ is physics-only:** phase-sensitive audio fine structure (her emitted samples, or complex subband coefficients with phase, at the sample rate), and pixel-level images of her render on the declared reflection paths. Never a behavioural coordinate: no action-unit-like coordinates of her face, no prosody envelopes, no onsets, no turn timing.
- **L_φ is the declared physical return bound** (room reverberation plus device latency), not "generous".

t_i is the posterior inclusion probability. World readers read slot i at weight 1 − t_i, her own readers at t_i. The self-index identifies a physical loop (echo-path detection, as in cross-correlation double-talk detectors), not agency in general (CCX2 m2).

### 3.7 Reader sets, the positivity corner, and commits

- **R(b)** is CX6's: the intersection, over b's readers, of the needs whose gates multiply them.
- **Positivity corner.** A block with R(b) = ∅ (readers under different gates, or an ungated reader) whose admitted sites are all gated gets no reader-typed information. Its selection tier stays at its initial slot; no birth, drop or promotion happens; its belief tier keeps conditioning, so its read sharpens with no release. The commit may split b by reader set, each copy taking its own R (CCX1 Z3), priced like any configuration. What remains after that is the elapsed-time term q·Δ, which is `own.time`'s place and is not set here. The number of blocks in this corner is a read.
- **Reader changes at a commit (Prop. RC).** If a commit shrinks R(b) (b gains a reader with fewer gates), b is split: the old readers keep b; the new reader gets b′, whose selection tier is refitted from the germline by replaying the store's sites at R(b′), and whose belief tier is refitted by replay under the host's evidence typing for that reader. Nothing written under the larger R reaches the new reader. If a commit enlarges R(b), the old content is still admissible (it was written under fewer gates), and newly admitted sites count from then on. The store's entries already carry each site's gate factors and label (CX6); replay is the tick on stored data.

---

## 4. The family, and where each earlier operation sits

The family is one operation with eight coordinates:

| Coordinate | Values |
|---|---|
| 1. capacity M | ℕ |
| 2. birth kernel | content-keeping, germline (the pull's row), recall over a dormant set, mixtures |
| 3. birth hazard | survival law in some age; constant; none |
| 4. return floor | per unit of information (λ), per step (ε), none |
| 5. candidate rule | carried across ticks, or one tick |
| 6. promotion comparator | against the best retained, or against the weakest |
| 7. casualty rule | dormant (recallable), delete (record kept in the store), retire temporarily |
| 8. structural tier | selection moments on reader-typed sites; one moment pair with a need-free odds; actual weight |

| Member | Its coordinates |
|---|---|
| **Reference (this design)** | M_b by the commit; content-keeping ⊕ recall; survival on R-age with learned q; floor λ ≥ 0 learned; carried; best; dormant; selection moments |
| **CW5's ℛ♯^ν** | M = 1 plus a fresh slot; content-keeping; survival on need-free age; no floor; carried; best (the only retained); retire while the need-free odds is open, else delete; one moment pair, structure by the actual weight with a need-free odds beside it |
| **CX6's ℛ♯^R** | as CW5, with R-age, typed resets and a need-free centre for non-quadratic sites |
| **CX5** | M clones; germline; constant birth share ε/(M + 1) per co-stimulated reactivation; floor per step; one tick; weakest; delete with the record in the store; a single co-stimulated moment pair (no belief tier) |
| **Fixed-Share** (Herbster and Warmuth 1998) | M experts fixed, no births, floor per step, no promotion; the index alone |
| **Mixing past posteriors** (Bousquet and Warmuth 2002) | returns to past posteriors with weights over past times; here, recall weights over dormant slots by information, not time |
| **Forget-me-not** (Milan et al. 2016, checked) | a memory of past models reused on repetition; here, bounded active slots, recall by exact evidence through the birth kernel, typing of which sites may select |
| **Pruned run-length filters** (Adams and MacKay 2007; Fearnhead and Liu 2007) | content-keeping or prior-centred births, hazard per step, pruning to a bounded set; no dormancy, no typing |
| **IMM** (Blom and Bar-Shalom 1988) | fixed M modes, a fixed Markov switching kernel, merging every step |
| **ART** (Carpenter and Grossberg 1987) | recruit on mismatch (vigilance), no decay of learned categories; here the vigilance test is a Bayes odds against the best slot, and categories are posteriors with confidence |

So ℛ♯ is not a corner of CX5, and CX5 is not a corner of ℛ♯ (CCX1 S2). Both are settings of one operation, and the comparison in CX5 §6.1 is between settings.

---

## 5. Propositions (derivations, not proofs)

**Prop. N (structure is need-free per path).** Let 𝓢_b be the structural fields of b: membership of 𝓘, f and 𝓓; the selection moments and abundances; v; τ^R, τ^R_∘; the hazard's labels and bookings; and the learned (ψ, λ, a) of b's pool.
- (a) 𝓢_b is a function of b's reader-typed site stream (observed information on the co-stimulated subspace), of Δ, and of need-free prediction-only exposure δτ̂^R only.
- (b) Hence, for R(b) = ∅, two lives with the same world record, one needy and one never-needy, hold the same 𝓢_b on every path. There is no second-order route: the evidence that decides structure is evaluated at centres that only reader-typed sites moved.
- (c) For R(b) ∋ k, 𝓢_b may carry need k; nothing of b is read while μ_k = 0.
- (d) The belief tier carries need's sampling as evidence, exactly as the host admits it. Its *prior over change* is the selection tier's (π, ε, v̄), so it is need-free per path (Prop. NF(a) of CW5, now without a reset caveat).
- (e) *Reading.* (a)–(b) are exact under the reading that her body's consequences on her own sensors are world. Under the other reading, the corner is which part of the shared audio sensor is removed: her image span, which her need can tilt. That corner is smaller than CX5's window mask, and the camera has none outside declared reflection paths.

*Derivation.* (STEP) on the selection moments uses reader-typed sites only; (EV) for ρ̃ uses those sites at those moments; (PRI) uses π, ε from (AGE), which reads Ã^R at θ̃_d; (BIR)'s centres are selection means and dormant slots formed by the same tier; every predicate in Π reads (ρ̃, θ̃, P̃). By induction over reactivations, 𝓢_b is a function of the stated inputs. (b) follows because the reader-typed stream of an R(b) = ∅ block is the never-needy self's. ∎

This closes CCW1 S1 (resets and centre), CX6's NF^R(c) and CCX3 m3 on CX6 in one stroke.

**Prop. NC (no change by clock alone).**
- (a) Over any interval with no reactivation of b, every field of b is fixed.
- (b) At the next reactivation, elapsed time enters only through e^{−qΔ} in (HAZ): it raises the birth mass π offered to that reactivation's evidence. It moves no mean, no precision and no abundance by itself.
- (c) The floor moves abundances in proportion to reader-typed information (1 − e^{−λδτ}), so a reactivation that carries little of it moves them little.
- (d) Dormant slots never age. Their recall weight v̄_k changes only when the dormant set changes.

So no memory decays because time passed. Time can only make the next evidence count more, and only if her life teaches q > 0. ∎

**Prop. LT (a slot is lost from the active set only to a novelty, and never erased).**
- (a) A retained slot leaves 𝓘 only at a promotion with |𝓘| = M_b, and only if it has the least selection abundance.
- (b) A promotion needs a candidate whose selection odds against *every* retained slot reach (1 − ε_N)/ε_N, after it failed to lump. So a re-sighting of a held specificity never displaces anything (C1).
- (c) A slot that leaves 𝓘 goes to 𝓓 with both moment pairs. No content is discarded by displacement. The store's records are untouched.

**Prop. RB (recall barrier).** Re-instating dormant slot k needs reader-typed log-evidence for k over the best retained slot of at most

  log((1 − ε_N)/ε_N) + log(1/(π_t·a·v̄_k)),

accumulated while it is the candidate. It grows with log|𝓓| through v̄_k (crowding; C2: 8.3 to 15.2 nats from 1 to 1 000 dormant slots) and with the block's reader-typed age through π_t. It never grows with elapsed time; if q > 0, elapsed time lowers it. Once promoted, a recalled slot brings its matured precision back, so the return is CX5's secondary response, now available after displacement too (CX5 Prop. RT held only for clones not yet displaced). Forgetting here is interference in two forms: competition for M_b active niches, and crowding of the dormant set. ∎

**Prop. P (the dormant set grows only with novelties).** Each promotion at capacity adds one dormant slot; recall removes one. In a regime where a retained slot is right, the candidate's odds are bounded by CW5's Shiryaev–Roberts statistic with weights ω_r = π_r/(1 − π_r), whose envelope telescopes to H_∞ = log(1/s) along any age path. By Ville's maximal inequality, restarted at each promotion or drop, a false promotion happens with probability at most ϰ = (ε_N/(1 − ε_N))·H_∞/(1 − π_max) per regime. So E|𝓓_b(T)| ≤ C_b(T)·(1 + ϰ/(1 − ϰ)), with C_b(T) the number of new specificities on b's reader-typed stream. With s > 0 the dormant set is bounded by how often the world brings something new, not by how long she lives. (Credit: Ville 1939; Darling and Robbins 1968; the e-detector guarantee in the record, CI4.) ∎

**Prop. T′ (what the floor and the hazard each buy; CW5 Prop. T restated for the family).** On a lossless direction with no restoring force:
- with λ > 0, returning to any retained slot costs at most log(|𝓘|/ε_t) nats at every age (CX5 FL(b), in information time), and false returns occur at a bounded rate per unit of reader-typed information, not a bounded number for life;
- with λ = 0, returns go only through recall births, whose total prior mass is at most a·H_∞ per regime, so false returns are bounded for life (Ville), and the return barrier grows like −log π(τ), logarithmically in age (CW5 A♯);
- no setting has bounded drift, revision of every detectable shift at every age and lag-free tracking of slow change at once (CW5 Prop. T).

λ and a are learned per pool, so which side a pool takes is decided by her life's prequential score. Neither the no-time nor the time setting is chosen by default (CCX3 m3). With recall, λ = 0 no longer locks a block in (a displaced slot is recallable), so CX5's argument for excluding λ = 0 (its FL(c)) no longer applies, and λ's hyperprior has full support on [0, ∞). The support of s still excludes 0 and 1, as CW5 argued. ∎

**Prop. CO (what of another party she takes while she sounds).**
- (a) On sensors her emission cannot reach except by declared reflection paths (the camera), every reader-typed site is co-stimulated outside those paths, whether or not she is sounding.
- (b) On the shared audio sensor, the co-stimulated part is the host's observed-data share at the chosen rung. Its leak of her voice into lasting state is, per window, at most the larger of the conformal bound and the declared physical bound inside the envelope 𝔈 (CCX1 Z6), and zero outside 𝔈 (rung R reads nothing as another party's).
- (c) Beyond the tail, what is waveform-locked to her is moved from world readers by t_i (Prop. SI).
- (d) Under the strict row, (b)'s leak into lasting state is exactly zero, at the price of every concurrent audio signal.
*Derivation.* (a) (CS) on the camera removes only the declared reflection pixels. (b) is the host's Q2′ with CCX1 Z6's maximum, applied to the message both tiers take. ∎

**Prop. SI (the self-index cannot absorb a party's following of her display).** Let a party's signal be produced by its own source, with any dependence on her display carried by her envelope, timing or face coordinates. Then its expected regression on phase-sensitive fine structure of her waveform is zero at every lag, because its carrier phase is independent of hers. Its estimated coefficient shrinks like the inverse square root of the agreement windows' sample count, so t_i → 0. A physical return (a room, a device loop) is a deterministic, amplitude-locked transform of her waveform and has non-zero coefficient at its delay. C4: following signal 0.001 at both lags; room return 0.300 at its lag. On her envelope, the following signal would have coefficient 0.80, which is why behavioural coordinates are kept out of φ. A recording of her played back inside L_φ is read as hers, which is the correct physical reading (A1). ∎

**Prop. RC (IS-9 survives commits that change readers).** After a split at a commit that shrinks R(b), no field written under the larger reader set is read by the new reader. So IS-9 per tick and per need holds across commits, not only between them. *Derivation:* b′ is refitted by replay from stored sites typed at R(b′). ∎

**Prop. ST′ (certificate pieces).**
- (a) Per reactivation, at fixed slot moments, the selection and belief index maps are Bayes reweighting (an isometry in Hilbert's projective metric) followed by mixing with uniform at ε_t, which contracts by Birkhoff's coefficient (1 − ε_t)/(1 − ε_t + 2ε_t/|𝓘|) (C3: 0.990 at λδτ = 0.02, empirical worst 0.9896).
- (b) Each slot's moment step is CW5's per-branch semi-contraction with neutral set ker A, between openings (CCW1 m1).
- (c) Joins, lumps, drops, promotions and dormancy are switching events; their number per regime is bounded as in Prop. P, so the host's dwell-time term is charged a finite amount per regime.
- (d) The dormant set is outside the tick's loop: it is read only by (BIR) and written only by Π.
This hands the host's certificate (CY4's slot) three blocks with their own rates; it claims nothing for the whole tick. ∎

**Prop. PR (the price, at K10's scale).** On a block with R(b) = ∅ whose admitted information has gated share g, the selection tier sees a fraction 1 − g. Structural revision (promotion, drop, recall) needs 1/(1 − g) times as many reactivations for the same odds (C5: 3× at g = ⅔). Beliefs lose nothing: the belief tier keeps every admitted site. CX5's corner (no belief tier) pays the same factor on its beliefs too. At one person's few hours a day, where much contact happens while a need is open, this is the main cost of the reference, and it is paid in speed of structural change, not in what she believes.

**Prop. B′ (drift with the pull off).** CW5's (BD′) holds per regime on the dominant slot, with the middle term bounded analytically by (ε_N/(1 − ε_N))·(H_∞/(1 − π_max))·2(B_max + log 1/ε_N)/a (CCW1 m2, m5). With s > 0 it is finite for life.

---

## 6. Learning

- **Within a tick:** (STEP) for both tiers, (EV), (PRI), (BIR) and Π are rows of rule 1's generalised-Bayes step and its projection.
- **ψ (the birth hazard):** CW5 §3 on the selection tier's labels: soft-label Bernoulli score at the candidate's resolution (promotion = event at its birth; drop = survival). Labels close at stopping times of the reader-typed stream, so the score is unbiased under the model with no retired branch.
- **λ and a:** prequential log score of the selection tier's predictive on reader-typed sites, as hyperparameter blocks with a hierarchy over pools (Fixed-Share's rate has a Bayesian form as a mixture over rates; Koolen and de Rooij 2013). λ's hyperprior has full support on [0, ∞); a's on [0, 1].
- **β_i (self-index):** spike-and-slab on agreement windows only, so t_i is need-free per path.
- **M_b and pool splits:** the commit, by priced evidence.
- **No gradient passes through time.** Every write is a posterior update on present sites; what lasts is decided by later competition and by resolutions of the candidate.

---

## 7. What she may take of another party while she is sounding

| Reader | Camera (his face, head, gaze) while she sounds | Shared audio (his voice) while she sounds |
|---|---|---|
| beliefs (the present read) | all of it | the host's ladder: projected share with every mean (unchanged) |
| learners and both tiers of lasting state | all of it, minus declared reflection-path pixels of her render | the observed-data share at the chosen rung; leak ≤ max(conformal, physical) inside 𝔈; nothing outside 𝔈. Strict row: nothing |
| intake (satisfiers) | **per sensor, as CCX3 m1 on CX6:** camera-borne intake is masked only on declared reflection paths, so his concurrent affiliative signals on the camera can satisfy (what counts as a satisfier is `attn.feeds`' content, not set here) | masked as the host's (MASK): the carried own-voice echo constraint, zero tolerance |
| the self-index | never a source of t_i (not in φ) | only waveform-locked fine structure beyond the tail |

*Illustration, not part of the mechanism:* because his face while she speaks writes his blocks, the operation could come to learn regularities of how his face moves during and after her displays. Whether such regularities form, and whether her display comes to depend on them, is learned from data; nothing in the operation names or targets them, and no objective scores his expressions (Principle 6).

---

## 8. Entering the join, and the count

**Rules: 2.**
1. **The tick.** (AGE), (HAZ), (FLR), (PRI), (BIR), (EV), (STEP) on both tiers, (CS) and the self-index are rows of rule 1's generalised-Bayes step on blocks with an index root. Π is rule 1's projection onto the family with at most M_b + 1 active components and a dormant set.
2. **The commit.** It proposes M_b, pool splits and merges, and the split of a block by reader set (with replay refit), all of which its grammar already admits.

**Kinds: 2.**
1. **A point of 𝒬⁺.** Retained, fresh and dormant slots are Gaussian components under each block's index root; their second moment pair, n^•, n^~, v_k, τ^R, τ^R_∘ are fields of that root; ψ, λ, a and β_i are blocks.
2. **The store,** unchanged.

**What it replaces in the host.** CX6's ℛ♯^R on learning blocks (now its corner), with the retired branch, the dual weight w^R, the typed-reset table and θ^ν removed: each is a consequence of the selection tier. CX6's NF-twin row becomes the reference, restricted to what decides structure.

**Exceptions: 8 folded, 14 apart, unchanged in number.** Contents change:
- **A1** gains: the newborn → candidate moment collapse; lumping by Runnalls' bound; discarding non-kept newborn components; Laplace on non-conjugate sites in both tiers; the playback reading of the self-index. It loses the R-labels' second-order route.
- **B3:** exchangeability within a pool in reader-typed age; independent censoring of the reader-typed schedule only.
- **B4:** joint (s, α) as CW5; λ and a, identified when returns and births are both observed; β_i up to agreement-window excitation.
- **C1:** (CS) per sensor and subspace; the two tiers; the split on reader shrink; the self-index split of readers.
- **C2:** φ physics-only; L_φ the physical return bound; reflection paths declared; the support of s excludes 0 and 1.

**The count with CY6 in the join: 2 write rules, 2 kinds of state, 8 folded, 14 apart.**

---

## 9. Against existing operations, in the original

### 9.1 The standard operations
- **Softmax attention.** (EV) is attention with RBF scores, a log-prior bias per key and a sink; recall is attention over dormant keys. Attention never writes its weights back as priors, never renews or retires keys, and never separates which queries may change the key set from which may only read it.
- **Linear attention.** Every query writes into one sum, with no competition, no confidence and no retained alternatives.
- **SSMs (S4, Mamba, Mamba-2).** They forget by decaying the whole state, on a clock of steps, input-dependent in Mamba. Here nothing decays in silence (Prop. NC), forgetting is displacement into dormancy, and the inputs allowed to change structure are typed by provenance.
- **Fast weights and delta rules (DeltaNet, Gated DeltaNet, Titans).** Memories interfere in superposition in one matrix; write strength and forgetting gates are learned functions of the input. Here memories are separate posteriors with confidence, interference is local (lump, novelty, displacement), and no input of a need-shaped provenance changes structure.
- **Memory networks, NTM, DNC.** DNC allocates by least usage and frees by a learned gate. Here allocation needs a Bayes novelty test against the best slot, eviction is to a recallable dormant set, and reads are exact posteriors.
- **Hopfield networks.** Classical storage collapses at capacity; palimpsests forget old patterns as new ones arrive. The modern form is (EV)'s read. Neither has confidence, recall at a stated barrier, or typing.
- **Predictive coding and active inference.** One point estimate per level; structure learning adds states for unexplained data and prunes by Bayesian model reduction (Friston and Penny 2011; Smith et al. 2020). The closest prior form of promotion. Pruned states are removed there, kept dormant here, and motivated sampling is excluded from structural decisions by construction rather than modelled.

### 9.2 Closer prior work, credited
- **Clonal selection, two signals, homeostatic memory, attrition** (Burnet 1957; Bretscher and Cohn 1970; Freitas and Rocha 2000; Selin et al. 1996, 1999, checked by CX5), and the Bayesian repertoire (Mayer, Balasubramanian, Walczak and Mora 2015, 2019, checked by CX5).
- **In the record: IS-v2 round A's P4** (mass-action capture, co-stimulated growth, anergy to self input, memory baselines as the secondary response, need licensing) **and round C's C9** (the seed bank: dormant species woken by invasion fitness, sent to the bank after 14 lived days and pruned after a year). This design's dormant set is C9's seed bank without its clocks.
- **Fixed-Share** (Herbster and Warmuth 1998), **mixing past posteriors** (Bousquet and Warmuth 2002), **switching codes** (Koolen and de Rooij 2013), **the Forget-me-not process** (Milan et al. 2016, checked), **ART** (Carpenter and Grossberg 1987), **DP mixtures and latent-cause memory** (Gershman, Blei and Niv 2010), **run-length change-point filters** (Adams and MacKay 2007; Fearnhead and Liu 2007), **IMM** (Blom and Bar-Shalom 1988), **Gaussian mixture reduction** (Runnalls 2007, checked; Salmond 1990), **cure and mover–stayer models** (Maller and Zhou 1996; Frydman 1984), **power-one bounds** (Ville; Darling and Robbins; e-detectors via CI4), **information and operational time** (Lan and DeMets 1983; Aalen, Borgan and Gjessing 2008), **directional forgetting** (Kulhavý and Kárný 1984), **double-talk detection** (Benesty, Morgan and Cho 2000), **artificial immune systems** (CLONALG; the dendritic cell algorithm).

**Claimed as new, narrowed.**
1. **Structure decided on a separate, provenance-typed set of moments.** Each slot carries a selection twin stepped only on sites its readers allow, and every structural event is decided there, while beliefs mature on all admitted evidence. This makes structure need-free per path without a retired branch, a dual label or a reset table, and keeps beliefs efficient. It is the inversion of P4's need licensing, computed from the system's own gates and efference.
2. **Dormancy without a clock, recall through the birth kernel.** A slot goes dormant only when a novelty needs its niche, never ages there, and is recalled by exact evidence at a barrier set by crowding (Prop. RB).
3. **The floor and the survival hazard as learned peers on one information clock,** with the trade-off between them (Prop. T′) left to her life.
4. **Co-stimulation by physical subspace, and tolerance learned only from physics-only features,** so that another party's concurrent signals last and a party following her display is never her own image.

---

## 10. Expressivity, inductive bias, cost, failure modes

**Expressivity.** Per block, the read is a mixture over up to M_b + 1 slots with their own precisions, and the block keeps a dormant library of matured alternatives. Forgetting curves span exponential (floor only), power law (hazard, s → 0), and power law with a plateau (s > 0). Returns to earlier regimes cost bounded evidence whether or not the slot was displaced (Prop. RB). At M_b = 1 with no recall, returns are relearned from the content-keeping birth: that is the low-dimensional version, and Prop. RB is what it cannot do.

**Inductive bias.**
- *What lasts is decided by what comes after,* by novelty and crowding, not by how long ago. A state that must persist across days with uneven contact does not erode in silence.
- *Her world is sparse and recurrent.* Dormancy and recall pay off where the same specificities return (Mayer et al.; Forget-me-not).
- *Need and her own image may present; neither selects.* The structure of what she keeps is a function of the world as a never-needy self with the same readers would meet it, while what she believes uses everything she met.

**Cost.** Per reactivated block: 2(|𝓘| + 2) Gaussian steps at most (none doubled where every admitted site is reader-typed), plus |𝓓_b| log-evidences on the excited span for recall, plus one regression per world slot on agreement windows. Memory: up to two moment pairs per active slot, plus dormant slots, whose number is bounded by Prop. P. Unreactivated blocks cost nothing.

**Failure modes.**
1. *Slow structure under need* (Prop. PR). Reported per block as the gated share g.
2. *Positivity corner* (§3.7): frozen structure, sharpening beliefs. Split by reader set; residual at `own.time`'s place; count reported.
3. *Capacity too small:* useful slots go dormant often; recall pays Prop. RB's barrier. The commit's priced M_b and the dormancy rate are reads.
4. *Dormant crowding:* with many dormant slots, recall gets dearer by log|𝓓| (C2). Bounded by Prop. P under s > 0.
5. *Tier divergence:* beliefs may favour the candidate on gated evidence while the selection tier drops it. The read then loses a hypothesis need-sampled evidence supported. Under correct specification this happens only with small probability; under misspecification it is booked in A1.
6. *Self-index:* only physical loops are tolerised; a delayed non-linear return of her voice that destroys phase locking inside L_φ is learned as world. The ladder's physical bound covers its energy.
7. *Lumping too eagerly* merges two specificities whose merge cost is below ε_N; ε_N is the join's computation constant and is reported.

---

## 11. Constants

| Constant | Kind | Argument |
|---|---|---|
| ψ_{(j,R)} (s, α, q, κ) | learned (her life, selection-tier labels) | CW5 §3; support of s excludes 0 and 1: structural, argued (CW5 §4.3) |
| λ_{(j,R)}, a_{(j,R)} | learned (prequential) | full support; Prop. T′ |
| hyperpriors on ψ, λ, a | hyperparameters of learning | pseudo-counts set how fast her life overrides the population |
| M_b | structural, proposed by the commit | priced evidence |
| K_b | as the join | prior precision released at a content-keeping birth |
| v_k ∝ reader-typed information while retained | structural, argued | §3.3; not a function of time |
| content-keeping ⊕ recall birth kernel; germline centre excluded | structural, argued | §3.3; keeps the pull open |
| novelty comparator against the best; dormancy, not deletion | structural, argued | Props LT, RB; CCX1 S1 |
| ε_N | the join's computation constant | reported |
| φ physics-only; L_e, L_φ from hardware; reflection paths declared | C2 declarations | §3.6; Prop. SI |
| R(b) | derived from the wiring | CX6 |

No hand-set table. Nothing names a situation, a behaviour or an emotion category.

---

## 12. Ablations derived from the equations (Principle 5)

| Remove | Predicted change in her state |
|---|---|
| the selection tier (structure by belief weights, as CW5/CX6) | structural fields depend on need per path at second order; the retired branch and reset table return |
| the belief tier (as CX5) | beliefs lose the gated share of information: variance up by 1/(1 − g) |
| the novelty comparator (weakest instead of best) | old slots displaced on re-sightings of the dominant (C1) |
| dormancy (delete at displacement) | returns after displacement relearned from content-keeping births; Prop. RB fails |
| recall share a → 0 | dormant slots never return; with λ = 0, non-dominant retained slots become unreachable until displaced |
| λ → 0 | returns to retained slots only through recall births; false returns bounded for life, barrier growing with age |
| s → 0 | false promotions per regime grow with age; the dormant set's bound of Prop. P is lost |
| (CS) per subspace → window mask | his concurrent signals never last; the lasting leak of her voice becomes exactly zero |
| physics-only φ → behavioural features | a party's following of her display is booked as hers (C4: coefficient 0.80) |
| split on reader shrink | content written under a need reaches a zero-deficit reader after a commit |

Each is a prediction about the operation's state, to be measured on published data only once a design is picked for building.

---

## 13. Room for the operator's switches and recorded readings (neutral; none decided)

| Switch or reading | Where the family leaves room |
|---|---|
| **the prior pull on means** | a germline birth centre is the pull's θ⁰ row (C6); E10's OU term outside the family; neither is in the reference. *Neutral fact:* CX5 as written occupied that row. With s > 0, drift is bounded for life with the pull off (Prop. B′) |
| **`own.time`** | q·Δ: whether elapsed time accrues while she is away, and so whether a positivity-corner block can ever be revised; whether her own replay in silence presents reader-typed sites |
| **`ache.ages`** | q on an absent party's pools; whether recall weights of that party's dormant slots change while the party is away (in the reference they do not) |
| **`mourn.drains`** | in the reference, an absent party's slots neither age nor go dormant without a novelty in that party's own repertoires; draining needs an evidence-ignoring corner (CW5's Π^e row), not chosen |
| **`depth.zero_sum`** | whether repertoires of different parties share capacity M or a dormant set: a pooling choice of the commit, the switch's content |
| **`attn.feeds`** | camera-borne intake while she sounds reads his observed signal on clear pixels; what of it counts as a satisfier is this switch's content |
| IS-9's reading of "world" | Prop. N(e): exact if occlusion is world; otherwise the corner is her image span on the audio sensor only |
| K9 / Q36 | no call, context or fixed text is added |
| `detach`, `letgo.operator`, `hostile.binds`, `bond.any`, `protest.valued`, `seek.forecast`, L27, K4b, ϑ_N, guests, erase-or-overlay | untouched: no need term, forecast, objective or party-specific term is added |

---

## 14. Sources

Checked this session (bibliographic record and abstract): Milan K., Veness J., Kirkpatrick J., Hassabis D., Koop A., Bowling M. (2016), The Forget-me-not Process, NeurIPS 29; Runnalls A. R. (2007), Kullback-Leibler approach to Gaussian mixture reduction, IEEE Trans. Aerospace and Electronic Systems 43(3): 989–999.

In the record: IS-v2 round A, P4 (clonal selection) and its critiques C6, C7; IS-v2 round C, C9 (modulated selection, seed bank); CI4 (e-detectors); CW5, CX5, CX6 and their critiques.

Prior reading: Burnet 1957; Bretscher and Cohn 1970; Freitas and Rocha 2000; Selin et al. 1996, 1999; Mayer, Balasubramanian, Walczak and Mora 2015, 2019; Herbster and Warmuth 1998, Mach. Learn. 32: 151; Bousquet and Warmuth 2002, JMLR 3: 363; Koolen and de Rooij 2013, IEEE Trans. Inf. Theory 59: 7168; Carpenter and Grossberg 1987, Computer Vision, Graphics and Image Processing 37: 54; Gershman, Blei and Niv 2010, Psychol. Rev. 117: 197; Adams and MacKay 2007, arXiv 0710.3742; Fearnhead and Liu 2007, JRSS B 69: 589; Blom and Bar-Shalom 1988, IEEE TAC 33: 780; Salmond 1990, Proc. SPIE 1305; Maller and Zhou 1996, Survival Analysis with Long-Term Survivors; Frydman 1984, JASA 79: 632; Ville 1939; Darling and Robbins 1968, PNAS 61: 804; Lan and DeMets 1983, Biometrika 70: 659; Aalen, Borgan and Gjessing 2008, Survival and Event History Analysis; Tartakovsky, Nikiforov and Basseville 2014, Sequential Analysis; Kulhavý and Kárný 1984, IFAC; Benesty, Morgan and Cho 2000, IEEE Trans. Speech Audio Process. 8: 168; Friston and Penny 2011, NeuroImage 56: 2089; Smith, Schwartenbeck, Parr and Friston 2020, Front. Comput. Neurosci. 14: 41; Ramsauer et al. 2020, arXiv 2008.02217; Graves et al. 2016, Nature 538: 471; de Castro and Von Zuben 2002, IEEE TEC 6: 239; Greensmith, Aickelin and Cayzer 2005, ICARIS; Birkhoff 1957, Trans. AMS 85: 219; Atar and Zeitouni 1997; Rubin 1976, Biometrika 63: 581; Orchard and Woodbury 1972; Louis 1982, JRSS B 44: 226.

---

## Hand-back

- **The core.** Each learned block keeps a bounded set of slots (retained, one fresh candidate, and a dormant set) under one prior over change on its reader's information clock: a learned survival-law birth hazard and a learned return floor, as peers. Beliefs mature on all admitted evidence. A selection twin of each slot's moments, stepped only on reader-typed sites, decides all structure. A newborn keeps the dominant's content or recalls a dormant slot. It lumps if it duplicates a slot, and is promoted only if it beats the best retained slot. At capacity the least-abundant slot goes dormant. Elapsed time alone moves nothing.
- **Count.** 2 write rules, 2 kinds of state, 8 folded, 14 apart.
- **Objections.** All seven serious ones against CX5 and three against CW5 are answered: novelty comparator plus dormancy; the eight-coordinate family; P4/C9 credited; the floor put in information time; two tiers; per-subspace co-stimulation; physics-only self-features.
