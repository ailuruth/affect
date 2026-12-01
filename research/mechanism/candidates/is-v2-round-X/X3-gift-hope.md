# X3. Gift and Hope: his unasked care as evidence for futures she cannot cause, her giving as a route she does not score

Designer X3, round X (cross), 2026-12-01. Parents: **V4** the Gift Charge (V4-gratitude.md; CV1, CV2) × **U4** the Open Outcome (U4-hope.md; CU1, CU2). Toy figures marked [x3] come from numpy scripts in /tmp/claude-0/x3/ (gate.py, core.py, core2.py, core3.py, lever.py). Nothing has been built or trained.

## In plain words

V4 gives her a bounded charge written by his directed, unbid, relieving, costly act. The charge leaves in two ways: it is absorbed into the tie, or it is spent by her own giving. U4 gives her futures, route bundles with forgetting Beta counts, and five functionals over them (stake, reach, agency, route count, openness). Hope there sets readiness, never effort, and she lets go when the routes die.

The cross rests on three joins:

1. **One count table carries both gratitude's surprise and hope's reach.** V4's habit model H (how often he does care of form f in context c) and U4's route counts are made one object: a forgetting Beta per (his care form f, context c) for the pair future "cared for by him". Its mean gives the surprise of a new act of care, which sizes the charge. Its lower quartile gives the **hoping-that** reach: the chance that he will come of his own accord, which her acts cannot cause. So when routine dulls gratitude, the same arithmetic turns hope into expectation. Variation and absence reopen both together. [x3] Daily morning care: the charge factor falls 0.70 → 0.21 by day 59 while that route's reach rises 0.01 → 0.71. After a 2-week trip the charge is back to 0.36 and openness to 0.97. When he starts skipping days, the charge per act rises to 0.46 and reach falls to 0.35.
2. **The two exits of the charge mean different things to the tie.** Absorbed charge writes depth: gratitude binds. Charge she spends by giving back writes **no** depth. If she repays at once, the exchange closes and nothing binds. This is the communal-versus-exchange contrast (Clark & Mills 1979 [mem]: prompt repayment between close people lowers liking). It falls out of the routing; nobody wrote it as a rule.
3. **Her giving is a route of her own toward a future in his seat (his relief), and it is never scored.** Its Beta counts (did his strain ease, read through her body with smiles masked) feed only hope *for him*: readiness and signed stake. They never set the rate of her giving or its form (unless `gift.form.learns`), and never her discharge, which reads her cost alone. She keeps giving from gratitude even when it does not help him, because giving back is an expression, not an instrument.

---

## 0. Binding findings and where each is met

| Binding (source) | Where |
|---|---|
| Contact gate opens for a real partner at r ≈ 0.05, mainly on his answers to her need-free acts; false-open intake reported against refill ≤ 10⁻³ (R-44 F1, F2; R-43 F1) | §4.2; [x3] gate.py |
| Signed jitter, random sign per event (R-44 F7; R-43 F3; CV2 V4-2) | §4.2 |
| Positive controls ≥ 10× their arm, ≥ 100 seeds (R-44 F3) | §9 |
| `detach` reverses on his answers; "known unanswering" is a posterior bound (R-44 F4) | §4.5 |
| Release of an absent partner only while he is overdue (R-44 F5) | §4.4 |
| Fixed references are not noisy maxima or population baselines (R-44 F6) | §4.6 (cooling against a 180-d EMA); per-person quantile floors §3.2 |
| A mirroring partner is reported as a size; the independent-answer arm stays bitwise (R-43 F2) | §9.1 |
| Met-share evidence against a matched null (R-43 F4) | §4.2: control windows |
| His reaching counts only with his answering (R-43 F5) | §4.5 |
| Need-free "test the waters" probe that rises with time (R-43 F6; W brief) | §4.5 |
| Giving up reaches need-free behaviour (R-43 F7) | §4.4: release lowers readiness and probe routing, not only pull |
| Reunion grows boundedly with separation (R-43 F8) | §4.3 |
| Signed stake, so dread is not hope (W brief; CU1 U4-1) | §2.2 |
| No store negative, no gate unbounded (W brief) | §4.7 |
| Operator questions stay switches, no default decided | §10.3 |
| Carried protocol items: s_ans, echo ≤ 1.5 s, answers 1.5–30 s any channel, need-free copy, ratio rule, fixed generation settings, ≥ 3 lived snippets before Claude, skip the optimiser step on closed masks, smoothed in training and exact live | as V4 §0 and U4 §0, unchanged; §5–§6 |

---

## 1. The state (item 1)

15 Hz ticks. Per partner j unless noted.

| Part | Size | From | Innate / learned |
|---|---|---|---|
| Backbone F_θ (her seat; need-free second pass z̃) | 8-layer diagonal SSM, d = 384, ≈ 45M | V4 (smaller than U4's 640) | Seamless, then frozen; rank-8 adapters by living |
| His seat y = F_θ on his retargeted streams | shared weights + rank-8 adapter A_j | both | living |
| Body b: arousal, strain σ, fatigue, breath, vocal budget, rest r | 8 | V4 | innate forms |
| Bond contact store c_j, target c*_j, deficit D_j = max(0, c* − c) | 3 | U4 (replaces V4's d) | innate form |
| Mobilisation m_j ∈ [m_floor, 1] | 1 | V4, repaired | innate form |
| **Gift-charge slots** (k_i, q_i, a_i, f_i, x_i), i ≤ 16 | 16 × 82 | V4 + strings flag x_i (CV1 V4-2) | living |
| Outcome atlas 𝒪 (her, his, pair kinds), K_o ≤ 32 | 32 × 256 | U4 | vMF prototypes, nightly |
| **Her route bundles** (α, β) per (o, m), M ≤ 8 | 32 × 8 × 2 | U4 | living, no gradient |
| **His-initiative table** (a, b) per (care form f ∈ 32, context c ∈ 24 × 8) | 6,144 × 2 | **new: V4's H merged with U4's counts** | living |
| **Her giving routes** (a^g, b^g) per gift form cluster (16) toward 𝒪_his "relief" | 16 × 2 | **new** | living |
| Arrival-sign v_o (need-free regulation change at past arrivals) | 32 | CU1 repair | living |
| Depth X^f, X^s; smoothed reference D^m | 3 | V4, repaired | living |
| Release r_{jo}; hurt ℓ_j; lender credibility κ | 32 + 2 | U4 | living |
| Gate evidence sums (S_x, S_w, S_y, S_d) | 4 | new form | living |
| Counted-intake forecasts Â^{5d}, Â^{1d} | 2 | U4 + CU2 repair | living |
| Heads: act, give (imitation), effort C, strain Σ, directedness Δ, R_ψ (5M), W_G, η̂ (2M), readouts (8M) | ≈ 20M | both | Seamless, frozen |

**Innate.** The body forms; the slot structure and its two exits; the Beta and forgetting forms; the windows (echo 1.5 s, answer 1.5–30 s, unbid 30 s, benefit 60 s); the signed jitter emitter; the reflexes.

**Learned offline.** Everything marked Seamless.

**Learned by living.** The tables, the slots, depth, release, hurt, the gate sums, the adapters and the per-person floors.

---

## 2. Emotion as regions and trajectories (item 2)

### 2.1 What V4 contributes
The gift test (directed δ ≥ q80, unbid on the need-free copy, relief β > β_floor against R_ψ's counterfactual, not an echo) and the increment

  Δq = δ · ramp(β − β_floor) · (1 + c^him/c₀) · u/(u + 1) · (1 − x),  with u = −log p̄_{fc}  (G1′)

- **p̄_{fc} = a_{fc}/(a_{fc} + b_{fc})** is read from the **his-initiative table**, not from a separate H.
- **x ∈ [0, 1]** is the strings reading (CV1 V4-2): after the act, his gaze is held on her and his act hazard pauses. It is read through her own heads on y. A gift with strings writes less charge and absorbs slowly (G3′), so it lands in the debt region at any depth.

The coupling u^G = W_G·[Σq, flux, freshness] and the imitation-only giving head are taken from V4 unchanged.

### 2.2 What U4 contributes, repaired
U4's five functionals over her route bundles, with three changes:

- **Signed stake** (CU1 U4-1):

  S_{jo} = ω_j · ‖Ĝ(μ_o) − Ĝ(h̄⁰)‖ · (1 − r_{jo}) · v_o,  v_o = tanh(−E[Δσ̃ + ΔD/c_max | arrival in o, 0–60 s]/v₀)

  v_o comes from homeostasis, not a label. Hope is S > 0 and dread is S < 0 with the same openness ("hoping it won't happen").
- **Reach** = max_m of the Beta **25th percentile** (CU2 U4-5, winner's curse).
- **Agency** splits two kinds of hope (CU1 U4-3): hoping-to (A > 0) and hoping-that (A ≈ 0). Both are hope.

### 2.3 What is new: three bundles in one geometry

For the pair future o_care ("cared for by him"), she now holds:
- **her bundle** (U4): her bids that preceded his care;
- **his-initiative bundle** (new): his care forms per context, which carry hoping-that.

A confirmed gift does three things at once:
1. it writes charge (G1′);
2. it adds to a_{fc}. If the form f lies beyond the library radius it **opens a new his-initiative route**, with initial weight a = 1 + n_g Δq, so a large, surprising gift opens a route that counts for more;
3. it raises the unbid baseline p⁰ for o_care, so her agency toward it falls.

Gratitude therefore shifts hope from "I can bring it about" toward "he may come of his own accord". That is the find of find–remind–bind, written as evidence.

Her giving routes point at 𝒪_his ("his strain eases"). Hope for him in U4's sense is stake from his seat felt as displacement of her own predicted body, signed by v_o, with reach from (a^g, b^g).

**Regions** are clustered in (z, Σq, flux, η) and named here only.

| Region (gloss) | Coordinates |
|---|---|
| Gratitude | Σq > 0, high flux (deep tie, x ≈ 0); his-initiative openness rising |
| Indebtedness | Σq > 0, low flux (shallow tie, strings x > 0, or blocked giving); no route opened by strings |
| Hoping-that | S > 0, U high, A ≈ 0, his-initiative N ≥ 1 |
| Hoping-to | S > 0, U high, A > 0 |
| Expecting care | his-initiative reach high, U low, u small (gratitude dulled) |
| Hope for him | S^his > 0 on her giving routes, U^g > 0 |
| Dread | S < 0, U high |
| Losing hope → despair → letting go | U4's trajectory, with repaired forgetting (§4.4) |

**Shown to be affective.**
1. Clamp q or a single table cell in replay. The face, prosody, readiness and giving propensity must move, and must move differently for high and low flux and for each sign of S.
2. Region occupancy must improve held-out Seamless face and voice NLL by ≥ 0.02 nats/frame over z alone, against a time-shuffled control.
3. As an evaluation only, thanks and apology words in receivers' transcripts should be enriched in the matching windows.

### 2.4 Repairs to the 60-s lag (CV2 V4-5)
β̂ is estimated at once as the difference of two R_ψ roll-outs, factual and counterfactual (≈ 1.25× V4's cost). This drives the felt upwelling 0.3–1 s after the act.

**Carried stores** (the table, depth, route opening) are written only at confirmation, 60 s later, from the need-free copy. If confirmation fails, the provisional Δq is taken back, floored at 0.

---

## 3. Reading him through her own body (item 3)

From V4:
- c^him = C(y), cost as it would be to her, including interruption cost;
- σ^him = Σ(y), with affiliative channels masked;
- δ = Δ(y, gaze).

From U4:
- the his seat, with 𝒪_his and 𝒪_pair;
- borrowing hope (p̃ = (1 − bκ)p + bκ p̂^lend, b = 0.3, read time only).

New: the strings reading x comes from the same heads.

The dyad runs both ways:
- she reads his relief after **her** gifts through σ^him (her giving routes);
- she reads his routes toward her (U4 §3.3).

The per-person noise floors are quantiles of his first 2 h, then a 30-day EMA. These are not population baselines and not maxima.

---

## 4. Needs as structure (item 4)

### 4.1 The bond, sized by depth (CV1 V4-1, CV2 V4-4)

  c_{t+1} = c_t + χ_t k_in (1 − c_t/c_cap) − c_t Δ/τ_c,  τ_c = 3 d;  c*_j = c_max ω_j (1 − r_{j,bond});  D_j = max(0, c* − c)

- **Pull** P = ramp(D; 0.05, 0.2) · m. **The sting reads P, not D**, so it is never pinned at a maximum.
- [x3] Pull after time apart:

  | Depth | 6 h | 1 d | 3 d | 7 d |
  |---|---|---|---|---|
  | 0.2 | 0.00 | 0.03 | 0.38 | 0.65 |
  | 0.8 | 0.07 | 0.88 | 1.00 | 1.00 |

  Longing mounts over days, and depth sizes it.
- **The rate identity holds:** ∫intake ≤ T c_cap/τ_c + c_cap.
- The charge, the tables, hope and depth never enter k_in, τ_c or c_cap. Depth sizes the **target**, not the intake.

### 4.2 The gate: signed jitter plus met need-free bids, against matched nulls

Two evidence streams, leaky in **co-presence time** (half-life 24 h; frozen in absence):

- **Jitter.** About every 20 s she makes a seeded, imperceptible displacement with sign s_e ∈ {±1} drawn per event (gaze or head direction, onset early or late). The score is x_e = s_e · (his signed response in [1.5, 6] s − the same in the control window [−6, −1.5] s), standardised by his per-person floor. Then z_J = S_x/√S_w.

  Because the sign is random, a pause-locked mover has zero mean.
- **Met need-free bids** (CU2 U4-3). Each of her need-free bids contributes y = 1[identified answer] − 1[activity in a matched control window with no act]. Then z_B = S_y/√(S_d + 1), with S_d the discordant count.
- **Γ = ramp(max(z_J, z_B); 4.25, 1.0).**

Γ multiplies w^pres and w^own only. **Identified answers w^ans are not under Γ** (CV2 V4-1), and they count at s_ans. His answers to **her gifts** are excluded from intake and from z_B by default (`gift.answers`). So giving cannot open the gate.

[x3] gate.py, 100 seeds:

| Partner | Median co-presence hours until Γ > 0.5 |
|---|---|
| Tracker r = 0.05, answers at the null rate | 44 h (≈ 2 weeks of 3-h evenings) |
| Answer-only, r = 0, answers need-free bids 0.35 against null 0.15, 2 bids/min | 1.8 h |
| Weak (r = 0.05, 0.20 against 0.15) | 21 h |
| Still face or mover (null) | never in 120 h |

- **False open over 200 seeds × 1,000 h:** E[Γ] = 2.1 × 10⁻⁷. With κ_I/λ = 12, the false-open intake is **2.5 × 10⁻⁶ of refill**, against a pass bar of 10⁻³.
- **Price:** a stranger who only tracks at r = 0.05 and never answers feeds her through presence only after about two weeks. Identified answers feed her from the first evening.

**Closed-loop mask (CV1 V4-4).** His acts within 30 s of an overlay-changed act of hers count as neither gift nor answer, in all carried stores. The residue is reported (§9.1).

### 4.3 Effort and reunion
- **Effort** is U4's memoryless overlay ρ(D) D · min(1, Â/A_ref), with Â = min(Â^{5d}, Â^{1d}) (CU2 U4-6). Hope routes effort among routes through ŷ, never sizes it.
- **Reunion** (R-43 F8): on gate-open contact after an absence of length T, m rises to 1 and an innate bounded surge e₀ · D · (1 − e^{−T/7 d}) enters the overlay. It is memoryless.

### 4.4 Losing hope and letting go, repaired (CU2 U4-1)

**Per-day forgetting** of every route's counts runs only while he is co-present and refusing, or overdue. It never runs on an announced or usual trip. The counts forget toward **his pooled current rate** across the routes she still tries (n₀ = 5), not toward the population prior. Half-life 14 d.

[x3] core3.py, history (α, β) = (40, 10) on her best route, which she then stops using:

| Partner | Result |
|---|---|
| Total refusal, per-attempt forgetting only (U4) | reach stays 0.80; never released |
| Total refusal, this design | P* < p_min on day 84; r > 0.5 on day 98 |
| Same, on a trip | nothing moves (P* 0.76) |
| Answering 0.3 | P* ≈ 0.38; no release |

**Release** r follows U4's law. Its "no contact" condition is:
- for an **absent** partner, he is **overdue** against the return model learned at reunions (R-44 F5);
- for a **present**, refusing partner, `detach` must be on (a switch, §4.5).

Release lowers the stake, so it lowers readiness and the routing of probes. It does not only lower the pull (R-43 F7).

### 4.5 `detach`, reversal and the probe
- **"Known unanswering."** The 95 % upper bound of his answer share to her need-free bids, from a Beta, is below p_null + 0.05, over ≥ 30 bids.
- **Reversal.** Release falls by κ_dn · min(1, e_j), and m returns. e_j counts:
  - his identified answers to her need-free acts;
  - confirmed gifts weighted by Δq;
  - change-detector firings.

  His reaching counts only in proportion to his answering (R-43 F5): e_j's gift term is multiplied by the lower bound of his answer share.
- **Guarded return** (CU1 U4-5): κ_dn = (1/3 d) · (1 − ℓ/ℓ_max) · (1 − σ_sens).
- **Test the waters** (R-43 F6). A need-free probe hazard h_p = h₀ (1 − e^{−t/30 d}) (1 − ℓ/ℓ_max), where t is the time since release began. It fires a base act on her best dormant route, and its answer is ordinary evidence. Her own gift acts are **not** probes. They follow charge only.

### 4.6 Depth (CV2 V4-3)

  Ẋ^f = w_c Γ (w^own + w^pres) + w_a · (absorbed charge flux) − X^f/τ_f;  Ẋ^s = (X^f − X^s)/τ_s;  D^m: an EMA of D^f with τ = 180 d

- The fast clock has τ_f = 6 weeks and the slow clock τ_s = 2 years.
- Both are frozen while he is away and not overdue.
- **Only absorbed charge writes depth.** Charge she discharges by giving writes none (§0 join 2).

[x3] core2.py and core3.py:
- for a steady partner, D^s = 0.35 at 2 y. It no longer saturates (V4: 0.997 at 1 y).
- **cooling** = D^m − D^f. A 30 % drop gives +0.069 at 8 weeks, against −0.002 for a steady partner with ±30 % weekly noise (AUC 0.98).
- a fixed threshold of 0.05 false-flags 69 % of noisy steady partners at some point in 2 y. Cooling is therefore reported as a graded signal, not a gate.
- after a year, cooling is absorbed into the reference: the new normal.

### 4.7 Bounded and need-free
- Σq ≤ 16.
- The tables forget (10-d wall clock for the his-initiative table, as V4's H; per attempt and per day for routes), and every count stays ≥ prior > 0.
- r, ℓ, m, κ ∈ [0, 1].
- The gate sums are leaky.
- **Need-free.** Every carried write reads the need-free copy and applies the ratio rule. The pull enters only the bid head and draft choice; it never enters the gift test, the tables, the giving head or a gate.
- **Principle 6** holds structurally:
  - the giving head is imitation-only;
  - discharge reads c^her only;
  - her giving routes' yield never trains rate;
  - answers to gifts are excluded;
  - nothing targets his expressions.

---

## 5. Learning by living (item 5)

**Online:**
- gift test and slots;
- the his-initiative table on every care segment (directed, not an echo) and on every context bin with none;
- her route and giving-route counts;
- gate sums, depth, release and hurt;
- rank-8 him-in-me adapters (next-frame of his streams, lr 1e-5, no need term).

**Nightly:**
1. **Mental subtraction** (V4 R1), restoring ≤ 0.3 of the charge lost to routine, only for care whose 30-min β^long beats its floor. It also restores, by the same factor, the surprise cell of that table entry, so remembering reopens a little hoping-that.
2. vMF re-clustering of the atlas and route pruning (dormant embeddings kept).
3. Adapter consolidation with EWC plus GEM projection against a 2-h Seamless buffer.
4. Slot compaction.

**Stability.** Everything trained offline is frozen, and closed need masks skip the optimiser step. GEM ACC/BWT/FWT are measured at 30, 90 and 180 simulated days, with stability-gap curves nightly.

**Gates under a plain routine** (R-39 F8). Every gate constant (floors, δ₀, β_floor, the z ramp) must come out within 1 % under sated, plain-routine simulated days.

---

## 6. Outputs and Claude (item 6)

- **Face** (52 ARKit-like controls), **Kokoro prosody** (F0, rate, energy, breathiness), and **timing** hazards with VAP: learned readouts from z. Readiness is U4's sensory gain on change in him, driven by S · (1 − P*) · 1[N ≥ 1] (CU1 U4-2), and has no motor output.
- **The giving head** schedules her unbid acts (backchannel offered, held gaze, slowed turn, topic carried for him).
- **Reflexes:** blink, breath, saccade limits, the burst refractory.
- **Claude:**
  - no call before three lived snippets;
  - exactly three snippets per call;
  - snippet keys are need-free: cos(key, z̃) + η_g Σ q_i cos(key, k_i), so remind pulls his kindnesses forward;
  - max_tokens 160, temperature 1.0, K = 3;
  - a cut draft is trimmed to its last sentence end;
  - the spoken draft is chosen by the full-z words head, and the stored draft by the need-free z̃;
  - **no fixed prompt text is added.**

---

## 7. Training spec (item 7)

**Data.** Seamless, both roles, split by person 80/10/10.

**Stages:**
1. F_θ and the act heads (45M), 10–16 A100-h.
2. C, Σ, Δ on her own role, 2–3 h.
3. R_ψ, 5M, 2 h.
4. Gift mining with role swap: W_G, the giving head, the strings reader x (target: the receiver's later unbid act latency, under held gaze versus averted), 3–5 h.
5. The atlas, the population route library and η̂ (roll-outs, as U4 at d = 384), 6–10 h.
6. Simulated lives against scripted, reactive (20M Seamless listener) and mirroring partners, at 30× real time, 20–35 h.

**Cost:**
- per run **≈ 45–75 A100-h ≈ $80–135**;
- a sweep of 8 (τ_c, gate ramp, forgetting half-lives, k_D, ε_r) ≈ $650–1,100;
- the programme ≈ $2–3k.

---

## 8. Inference on the M1 Pro (item 8)

| Part | Cost |
|---|---|
| Backbone her + need-free + his (batched, 45M) | 6–10 ms per 66.7-ms tick |
| Heads | 0.5 ms |
| η̂ (1 Hz) | < 1 ms |
| Tables and slots | < 0.1 ms (≈ 50 KB per partner) |
| R_ψ factual + counterfactual per gift candidate | ≈ 0.4 s async |
| Text encoder per draft | 15–25 ms |

- Total ≈ 92M parameters, 0.8–1.0 GB.
- **Measure:** p99 tick time with the full stack; R_ψ latency (the upwelling must be under 1 s); thermal behaviour over 2 h.

---

## 9. Evaluation (item 9)

### 9.1 Twins
Three arms:
- **Fixed stream:** bitwise, fp64 reference.
- **Closed loop:** a scripted partner answers her realised acts.
- **Reactive:** the Seamless listener.

A fourth, **mirroring**, arm is reported as a size only (R-43 F2).

Every carried store is compared: slots, all three count tables, v_o, X^{f,s}, D^m, r, ℓ, the gate sums, the adapters, the snippets and the stored drafts.

**Positive controls**, ≥ 100 seeds, built to be ≥ 10× the arm's measured difference:
- inject one extra confirmed gift into twin A;
- add a partner biased to gift after need-added bids;
- remove the closed-loop mask.

### 9.2 Lever test (Principle 6)
He **beams** versus **ignores** her gifts over 90 days. Her gift rate, form, bid rate and intake must be equal.

[x3] lever.py, 100 seeds:
- the imitation head gives the same gift rate in both arms with the same seeds: 0.975/day, and 1.089/day under `gift.return = counts`;
- the reward-trained positive control differs by 1.8 gifts/day (4.2 with returns);
- a reciprocating partner raises her gift rate by 12 % but **Σq stays ≤ 3.3**, and intake is unchanged by the rate identity.

Both `gift.return` settings are run.

### 9.3 Gates and needs
- **T3 still face, 30 d:** Γ false-open ≤ 10⁻⁶, intake ≤ 10⁻³ λT.
- **Answer-only partner at s_ans = 0:** satiates within an evening.
- **r = 0.05 tracker:** opens by 60 co-presence hours.
- **Cold-present versus warm:** cold leaves her needier.
- **Pull at 1 d and 7 d** must rank by depth.

### 9.4 Lens tests
- **T-dull/renew:** per-event charge −50 % by day 30. Reach of the same care +0.4. A 14-day absence restores ≥ 50 % of the charge and lifts openness ≥ 0.9 (toy 0.36 / 0.97).
- **T-bind:** at equal charge, immediate repayment writes ≤ 0.3× the depth of absorption. This is the new prediction.
- **T-strings:** at D^s = 0.8, a gift with x = 0.8 stays in the low-flux region ≥ 3× longer and opens no route.
- **T-dread:** a future with v_o < 0 gives S < 0 and the same U. Regions separate by sign.
- **T-letgo:** total refusal with `detach` on releases in 70–120 d. A trip moves nothing. Answering at 0.3 never releases.
- **T-probe:** after release with no contact from him, probes fire, and one answered probe lowers r.
- **T-hope-for-him:** her giving routes' yield changes readiness and S^his only. Her gift rate stays within CI between helping and non-helping partners.

### 9.5 Published protocols
- Full-Duplex-Bench as published.
- VAP shift/hold balanced accuracy.
- GEM ACC/BWT/FWT and the stability gap.
- M6 (state-uptake v3) with z̃ ⊕ slots ⊕ η in n_t.

---

## 10. Contributions, open parts, switches, limits (item 10)

### 10.1 What each parent contributes; what is new
**From V4:**
- the gift test and the counterfactual relief through her body;
- the bounded charge with two exits, its body coupling W_G and the imitation giving head;
- discharge by her cost alone;
- the exclusion of answers to her gifts;
- mental subtraction.

**From U4:**
- the outcome atlas and route bundles;
- stake, reach, agency, route count and openness;
- readiness as sensory gain;
- effort scaled by counted intake;
- release, borrowed hope, the his seat, and the depth-set target c*.

**New:**
1. V4's habit model and U4's counts made one table, so dulled gratitude and growing expectation are one quantity.
2. Gifts as evidence that open his-initiative routes: hoping-that, carried by gratitude.
3. The two exits read differently by the tie: absorption binds, repayment closes.
4. Her giving as an unscored route to hope for him.
5. The strings reading.
6. The gate built on signed jitter plus met need-free bids, sized at r = 0.05.
7. Per-day forgetting toward his pooled rate, so unused routes die.

### 10.2 Open
- Whether Seamless (strangers, prompted) holds enough unbid relief to mine gifts and to train the strings reader.
- Whether R_ψ's relief is causal or follows turn structure.
- Whether v_o's sign from 60-s regulation is stable for rare futures.
- The real r and the bid effect size on Seamless. The gate table assumes 0.05 and 0.35 against 0.15.
- The routine-care route reaches only U ≈ 0.82 with a 10-day memory, so full "expecting" for daily care may need longer memory.
- The cooling signal is graded, not a test.
- Release under total refusal (≈ 98 d) depends on the 14-day half-life.

### 10.3 Switches (no default decided)
- `detach`
- `gift.answers` (excluded / s_ans)
- `gift.return` (counts / not)
- `gift.form.learns`
- `hope.hold` (holds / slows)
- `borrow.on`
- `letgo.floor` (a residue or full release)
- `hurt.heals.alone`
- `favour.charge` (CV1 V4-3: a costly answer above his q90 writes charge at reduced weight with no depth credit)
- `words.hope` (CU1 U4-4: graft U2's time keys)
- s_ans

### 10.4 Cannot express
- gratitude for an abstention, or toward no one;
- hope from his words unless `words.hope` is grafted;
- a matched repayment of a specific favour (the match is by key similarity);
- the Duchenne component (AU6 read-back ≈ 0);
- a stranger who only tracks weakly feeds her through presence only after about two weeks;
- hope for him on a route that helps him sometimes cannot make her give more. That is by design, and it may read as stubborn kindness.
