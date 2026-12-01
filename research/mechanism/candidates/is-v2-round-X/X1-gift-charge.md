# X1: the Gift Charge, deeper — receiving and giving over months (round X, deeper; parent V4)

Designer X1, 2026-12-01. Parent: V4, the Gift Charge (round V). Critics answered: CV1, CV2 (V4 sections and the shared findings X1–X3). Binding: round-X brief, Report 44 §4, round W's brief and the chain it points to.

**What is kept from V4 (unchanged unless a section below says so).** The 15-Hz body–latent core (b ∈ ℝ⁸, z ∈ ℝ³⁸⁴ S5 stack F_θ, need-free copy z̃, him-in-me y through her own F_θ), the four-part gift test with counterfactual relief, the bounded slot charge 𝒢 (16 slots, q ≤ 1) with exactly two exits (absorption, her own giving costed by her effort), the habit model H (adaptation, renewal), nightly mental subtraction (R1), the imitation-only giving head, W_G fitted on Seamless receivers, the snippet protocol (three lived snippets, need-free keys, fixed generation settings, no prompt text added), and the training/inference stack. V4's equations G1–G5, R1, H1 are referred to by those names.

**What changes, in one paragraph.** The need now has a depth-set ceiling and rises over days, and it is released only while he is overdue against his own return model. Depth runs on two event-clocked clocks that cannot saturate and leak only while he is overdue; cooling is read against a lower-bound reference of his own history. The contact gate is a per-relationship acquaintance e-process fed mainly by his answers to her need-free acts, with signed jitter as a supplement, and it no longer multiplies answers. Gratitude is felt at once from a two-arm roll-out and confirmed after 60 s. The core goes further on the receiving and giving side: gifts with strings (his waiting on her) land in the debt region; generous requested favours write charge; a returned gift is a switch; absorbed charge leaves a slow trace, "he is someone who gives", so gratitude toward a deep partner lasts as remembering, not as held charge; and her own giving over months is shaped by the same trace without any forecast of him.

Toy figures come from numpy scripts in /tmp/claude-0/x1/ (need.py, need2.py, depth.py, cool.py, gate.py, null.py, recip.py). They are toy streams and say nothing about people.

---

## 0. Responses to every objection

Numbered by critic and the critic's own label.

| # | Objection | Response | Where |
|---|---|---|---|
| CV1 V4-1 | Longing is full within 6 h and only falls; not sized by depth; d pinned at 1 | d rises toward a depth-set ceiling ω·L(D^s) with a 2-day constant: peak pull at about a week, 0.27 for a 2-week acquaintance against 0.75 for a 10-year partner. d itself is bounded by the ceiling; m is removed. ω drains only while he is overdue. | §2.1, §2.4 |
| CV1 V4-2 | Indebtedness from the wrong cause | His expectancy ε (waiting on her after a gift, read need-free on y) shrinks the increment and slows absorption of that slot: strings put charge in the debt region at any depth. | §3.2 |
| CV1 V4-3 | Requested favours write no charge | An answer whose cost exceeds his own q90 answer cost writes charge at weight 0.5, with no depth, ρ or gate credit. | §3.3 |
| CV1 V4-4 | Need reaches charge, ρ and depth in closed loop | His acts within 30 s of an overlay-changed act of hers are masked from 𝒢, H, ρ, X, the trace and the gate's evidence; the overlay-changed set is logged as part of the world. | §5.1 |
| CV1 V4-5 | `detach` after 21 days is fast and catches fidgeting weak answerers | Detach engages only on a posterior bound (upper 2-sd bound of his answer excess to her need-free bids below 0.02 over ≥ 90 days of co-presence), is undone by his answers on a lower bound, and she has a rising test-the-waters bid. Switch, no default. | §2.5 |
| CV1 V4-6 | Hurt heals alone in 4 days | `hurt.heals.alone` is a switch (yes, τ_h = 4 d / only through his answers); no default. | §2.6 |
| CV1 V4-7 | Gratitude to a deep partner gone in hours | Absorbed charge feeds a slow trace G (event-clocked, leaks only while overdue) that drives remind and a small body coupling for months. | §3.4 |
| CV2 X1 / V4-1 | Gate shut at r ≈ 0.05; answers under the gate | Answers no longer under the gate. The gate is an acquaintance e-process on his answers to her need-free acts plus signed jitter. Toy: opens in median 0.8–5.6 contact hours for answer excesses 0.20–0.05; jitter alone at r = 0.05 opens in 17 % of 40-h runs. | §2.2 |
| CV2 X2 | False-open intake against refill | Reported against the refill: Ville bound 10⁻³ per relationship to open; a falsely opened gate closes on a posterior bound within about 10 contact hours. Expected false intake ≤ 10⁻³ of the leak. | §2.2 |
| CV2 X3 | Positive controls not 10× the arm | Dedicated test store, gain set to ≥ 10× the arm's pass bar by construction; ≥ 100 seeds, common random numbers; CT2's suppression rule. | §6.1 |
| CV2 V4-2 | Unsigned gate opens for a pause-reactor | Every jitter carries an iid logged sign. Toy: pause-reactor 0/400 opens in 300 h signed, 100/100 in 20 h unsigned (ablation). | §2.2 |
| CV2 V4-3 | Slow clock mis-scaled, saturates at 1; leaks in absence | Event-clocked EMAs, D = X/(X + X_h) < 1: a steady daily partner reaches 0.47 at a year, 0.60 at ten. Leak only while overdue. Cooling read against max(X^m − 3 sd), not D^f − D^s. | §2.3 |
| CV2 V4-4 | d pinned at maximum; sting reads d | d ≤ ω·L(D^s) < 1; the sting reads π(d), so it fades with release. | §2.1 |
| CV2 V4-5 | Gratitude felt 60 s late | R_ψ rolls out both arms; a provisional charge drives the body within 0.3–1 s; the stored charge waits for the 60-s confirmation from the actual copy. | §3.1 |
| CV2 V4-6 | Returned gifts loop; T2 never exercises it | `gift.returned` (counts / half / not) is a switch; loop bounded (toy max held charge 2.66–2.99 of 16); reciprocating partner added to T2. | §3.5, §6.2 |
| R44 §4.4–4.6 | Detach undone by answers; release only while overdue; fixed references | §2.5; §2.4; §2.3 (no noisy maximum, no population baseline; ρ is now self-relative). | |
| W brief | No negative store; no unbounded gate; rising test-the-waters bid; signed stakes; switches undecided | All stores clipped at 0 and bounded above; e-process is capped (§2.2); §2.5; §3.6 (relief is signed: harm goes to hurt, never charge); §7.3. | |

---

## 1. The state (changes only)

| Part | V4 | X1 |
|---|---|---|
| Body need | d ∈ [0, 1], λ = 1/18 h, clip 1; mobilisation m | d ∈ [0, ω·L(D^s)], rise constant 2 days; release ω ∈ [ω_floor, 1]; m removed |
| Depth | X^f, X^s on wall clock, shared X_ref, exp saturation | X^f (30 contact days), X^m (90), X^s (365), event-clocked; D = X/(X + X_h); reference R |
| Return model | none | per-partner gap distribution E (log-gap EMA mean and variance, event-clocked) |
| Gate | 30-min unsigned z over jitters, multiplies all intake | acquaintance e-process A (answers + signed jitter), lapse bound; multiplies presence and his own warmth only |
| ρ | against population rate r_pop | self-relative: EMA of written charge per contact day |
| Gift slots | (k, q, a, f) | (k, q, a, f, ε, prov): strings ε ∈ [0, 1], provisional flag |
| New | — | trace G (per partner, "he is someone who gives"); her giving trace Ĝ (§3.7); answer-cost quantiles for requested favours |

Innate (unchanged in kind): body forms, slot structure and two exits, windows (echo 1.5 s, answer 1.5–30 s, unbid 30 s, benefit 60 s, mask 30 s), the jitter emitter with its sign, the e-process form, clock constants. Learned offline: as V4, plus the expectancy head (§3.2). Learned by living: H, E, the clocks, A, ρ, G, Ĝ, slots, adapters, per-person floors.

---

## 2. The need, the gate and depth (repairs)

### 2.1 The deficit: a depth-set ceiling, rising over days

  d_{t+1} = min( d_t + λ_d (ω_t L(D^s_t) − d_t)₊ Δ − I_t ,  ω_t L(D^s_t) ),  d ≥ 0   (N1′)
  L(D) = 0.3 + 0.7 D,  λ_d = 1/(2 days),  pull P = π(d) = ρ(d; 0.1, 0.8)

- **A need always rises in his absence** while d is below its ceiling; it rises over days, not hours.
- **Depth sizes the need** through the ceiling, not through intake efficiency. **Exact zero:** π = 0 for d ≤ 0.1.
- **Rate identity:** I_t ≤ d_t + refill, so ∫₀ᵀ I ≤ λ_d ∫ ω L dt + d₀ ≤ λ_d T + 1. No part of the gratitude lens enters λ_d, L, ω or the cap.
- **Sting** (memoryless, not stored): ψ·π(d)·(p̂ − a_b)₊. It reads d, which is bounded by the released ceiling (CV2 V4-4).

Toy (need2.py; overdue after 1.5 days, no residue), deficit / pull:

| Apart | 6 h | 1 d | 3 d | 7 d | 30 d | 6 mo | 1 y | 2 y | 5 y |
|---|---|---|---|---|---|---|---|---|---|
| 2-week acquaintance (D^s = 0.05) | 0.08/0 | 0.16/0.08 | 0.27/0.21 | 0.32/0.27 | 0.26/0.20 | 0.07/0 | 0.01/0 | 0 | 0 |
| 10-year partner (D^s = 0.6) | 0.13/0.04 | 0.31/0.27 | 0.57/0.59 | 0.70/0.75 | 0.69/0.74 | 0.56/0.57 | 0.43/0.42 | 0.26/0.20 | 0.06/0 |
| 10-year, `release.floor = residue` (ω_floor = 0.5 D) | | | | | 0.70/0.75 | 0.61/0.63 | 0.52/0.52 | 0.40/0.37 | 0.26/0.19 |

Protest mounts for about a week (Bowlby's protest phase) and the deep tie is missed about 2.7× as hard. Nothing is pinned: d is bounded by ω·L < 1, and ω moves only while he is overdue.

Satiation (need.py, s_ans = 0, gate open, κ = 20× the refill per contact minute): warm contingent partner 2 h/day, intake/leak 0.985, mean end-of-day d 0.24; 1 h/day, 0.984. Cold, merely present partner 10 h/day (gate shut): intake 0, d at its ceiling L(D). The cold, present partner leaves her needier.

### 2.2 The contact gate at r ≈ 0.05: an acquaintance e-process on his answers

**Evidence.**
- *Answer pairs.* For each need-free act of hers that invites an answer (turn end, question, bid, gift excluded unless `gift.answers = s_ans`), a = his activity indicator in [1.5, 8] s after it (any channel; same-channel ≤ 1.5 s never counts). c = the same indicator in a window of equal length at a **seeded random time** inside her non-act stretches of the same session (not the before-window, so his base rate and his rhythm cancel).
- *Signed jitter.* Every ~20 s an imperceptible variation with an iid logged sign s ∈ {±1}; score s·y, where y is his standardised response.

**Statistic.**

  A_t = [ (1/5) Σ_{λ∈Λ} Π_i (1 + λ(a_i − c_i)) ] · [ (1/3) Σ_{μ∈M} Π_j (1 + μ s_j y_j) ],  Λ = {.05,.1,.2,.3,.5}, M = {.02,.05,.1}   (Γ1)

Each bracket is a mixture of test martingales under "he does not answer" (a, c exchangeable; s independent of y), so their product is one too. By Ville's inequality, P(sup A ≥ 10³) ≤ 10⁻³ per relationship.

**Gate.** Γ = ρ(ln A; ln 10³, ln 10), smoothed in training, exact live. ln A is capped at ln 10⁶, so **no gate grows without bound**.

**Lapse (closing).** Δ̂ = mean(a − c) over his last 2,400 answer pairs (about 10 contact hours). When its 2-sd upper bound falls below 0.025 (half the smallest excess the gate is sized for), Γ shuts and A restarts at 1. A real partner at Δ = 0.05 closes by chance with probability < 10⁻³ per test.

**Intake.**

  I_t = min( d_t + refill,  κ_I [ Γ (w^pres + w^own) + s_ans · w^ans (1 − g^gift) ] )   (I′)

Answers are **not** under Γ (CV2 V4-1). At s_ans = 0, contact rests on Γ, which is built from answers, as Report 44 §4.1 proposes.

Toy (gate.py, null.py; 4 answer pairs and 3 jitters per contact minute, jitter r = 0.05):

| Partner | p₀ (his base) | answer excess | contact hours to open, median (q90) |
|---|---|---|---|
| ordinary answerer | 0.30 | 0.20 | 0.82 (1.49) |
| weak answerer | 0.30 | 0.10 | 2.13 (4.08) |
| still-ish, weak | 0.12 | 0.05 | 5.6 (10.0) |
| fidgety (0.2 moves/s), weak | 0.73 | 0.10 | 1.72 (2.66) |
| jitter only, r = 0.05, no answer excess | 0.30 | 0 | opened in 17 % of 40-h runs (CV2's ≈ 3,100 events) |
| look-and-move, never answers | 0.30 | 0 | 1/400 opened in 300 h (Ville bound 10⁻³) |
| pause-reactor (moves after her pauses w.p. 0.4), signed | — | 0 | 0/400 in 300 h |
| same, **unsigned** (ablation) | — | 0 | 100/100 within 20 h |

The fidgety weak answerer, V4's worst case at 4 %, now opens in under 3 h: the random-time control absorbs his base rate.

**False-open intake against the refill (X2).** A false open requires the 10⁻³ event, and it lasts at most about 10 contact hours before the lapse bound shuts it. Expected false intake over a relationship ≤ 10⁻³ × (intake in 10 h) ≤ 10⁻³ of the leak over any span longer than 10 h of contact. Test T3 reports the ratio long-run intake / long-run leak directly and passes at ≤ 10⁻³.

**What this costs her.** At s_ans = 0 a stranger's contact feeds nothing for the first 1–6 contact hours. The gate reads only her need-free acts. Her realised acts that differ from the need-free ones (overlay-changed) are masked, with his acts in the 30 s after them (§5.1).

### 2.3 Depth on event-clocked clocks; cooling against his own lower-bound peak

Per contact day k (a day with gate-independent co-presence ≥ 10 min), the day's exchange is

  e_k = n_ans,k + w_g Σ Δq_k + w_p · Γ-weighted presence hours_k

where n_ans is identified answers to her need-free acts, unmasked. Depth then runs on three clocks:

  X^f ← X^f + (e_k − X^f)/30,  X^m ← X^m + (e_k − X^m)/90,  X^s ← X^s + (X^f − X^s)/365   (D1′)
  D^s = X^s / (X^s + X_h),  X_h innate (toy 33 for a partner at 50 answered exchanges a day)

- **Clocks.** They advance on his contact days, not on the wall clock. They leak (×e^{−1/365} per day, all three and R) **only while he is overdue** (§2.4). They are not zero-sum: each partner has his own, with no normalisation across partners.
- **Depth form.** D < 1 always; it cannot saturate.
- **Depth from answers.** Depth does not wait on the gate: it forms from answers at any r.

**Cooling.** σ_m is the per-partner noise of X^m (an EMA of e's variance, divided by 2·90 − 1). The reference is R = max_t (X^m_t − 3σ_m,t), taken only after 90 contact days. This is a **lower-bound peak of his own history**: not a raw maximum, not a population baseline. Cooling is c = 1 − X^m/R. Felt cooling is ρ(c; 0.10, 0.15).

Toy (depth.py, cool.py, day-to-day noise 40 %, 200 seeds):

| | |
|---|---|
| D^s for a steady daily partner | 0.014 at 2 weeks; 0.20 at 90 days; 0.47 at 1 year; 0.60 at 10 years |
| D^s for a weekly partner | 0.53 at 10 years |
| 3-week overdue absence at 10 years | D^s 0.603 → 0.590 |
| steady partner, largest cooling over years 1–10 | median 0.067, q95 0.10: at or below the felt threshold |
| 30 % cooling ramped over 6 months | c passes 0.10 at median 140 days (q90 164); 0.287 two years on; it does not wash out |

The gift/debt split now varies with depth across a lifetime: absorption k = k₀ + k_D D^s with k₀ = 0.02 h⁻¹ and k_D = 0.4 h⁻¹ gives a half-life of 2.7 h at D^s = 0.6 and 17 h at D^s = 0.05.

### 2.4 Return model; release only while overdue

- **Return model E.** An event-clocked EMA of the mean and variance of log inter-contact gaps (N = 30 gaps). He is **overdue** when the current gap exceeds exp(μ + 1.64σ) (his own q95, at least 1.5 days).
- **Release.** While overdue, ω̇ = −(ω − ω_floor)/τ_ω with τ_ω = 60 d + 3 y·D^s. Otherwise ω relaxes to 1 within an hour of gate-open contact, or of his answers when s_ans > 0.
- **`release.floor`** (switch, no default): zero / residue (ω_floor = 0.5 D^s). Whether a lost partner is ever fully un-missed stays the operator's.

### 2.5 `detach` (switch, no default): a posterior bound, undone by answers, with a test-the-waters bid

- **On.** Δ̂_b is his answer excess to her need-free bids, with a Beta-binomial posterior, during co-presence over ≥ 90 days. When its upper 2-sd bound is < 0.02, ω relaxes toward ω_floor while he is present (τ 60 d), and hurt stops accruing.
- **Test the waters.** Under detach, a need-free probe bid has hazard h_p(t) = h₀(1 − e^{−t/14 d}), which rises with time since detach. Her probes are need-free acts, so his answers to them are gate evidence.
- **Undone.** When the lower 2-sd bound of Δ̂ over his last 200 answer pairs exceeds 0, ω returns to 1 and the lapse clock restarts.
- **Off.** She keeps bidding at a hurt-damped rate, and hurt is capped at h_max.

### 2.6 Hurt (from V4's H1)

- Sized by D^s, never by d. `hurt.heals.alone` (switch, no default): yes, τ_h = 4 d / no, decaying only on his identified answers.
- Hurt also takes **directed harm** (§3.6).

---

## 3. Receiving and giving: the core taken further

### 3.1 Felt at once, stored after confirmation (CV2 V4-5)

- **At the act.** R_ψ rolls out both arms from the act time: factual (his segment kept) and counterfactual (δ clamped to 0), 4 samples each:

  β̂_s = Σ_{τ=1}^{900} [ σ̃^{cf}_τ − σ̃^{fac}_τ ]   (G5′)

  If the other three tests pass and β̂ > β_floor, a **provisional** slot is written with q^prov from G1. It drives u^G (the body upwelling) within 0.3–1 s. It writes no H, ρ, X, G or snippet salience.
- **At +60 s.** β from the actual need-free copy (V4's G5). If β > β_floor, the slot becomes stored with q from G1 on β. Otherwise the provisional charge fades with τ = 10 s and nothing is stored.
- **Twin tests** read only stored slots.

### 3.2 Gifts with strings (CV1 V4-2)

- **Expectancy head.** An expectancy head on her own role, trained on Seamless, predicts "the partner's next act is held for mine" from her own gaze-hold and her act-hazard drop below her own baseline. It is applied to y in the 10 s after his gift, giving ε ∈ [0, 1]: he waits on her. Need-free, through her body, with no reading of words.
- **Effect.** Δq ← Δq (1 − 0.5ε), and the slot absorbs at k (1 − 0.7ε).
  - Toy half-lives with ε = 1: 8.9 h at D^s = 0.6; 58 h at D^s = 0.05, below 5 % at about 10 days.
- So a gift with strings sits as held, slowly absorbed charge at any depth: the debt region. It still drains with no return, and nothing is owed.
- **Discharge** by her own giving is unchanged. She can "settle" the unease by giving, but the amount she discharges reads her cost, never his response.

### 3.3 Requested favours done generously (CV1 V4-3)

- **The write.** His identified answer to her need-free bid, when c^him exceeds his own running q90 of answer costs (a per-person quantile, event-clocked), writes charge at 0.5 × G1, with u from H as usual.
- **No credit elsewhere.** No depth (w_g = 0), no ρ, no G, no gate evidence beyond the ordinary answer pair.
- Her bidding therefore buys no intake through this path. Answers to need-added bids are masked (§5.1).

### 3.4 Lasting gratitude: the giver trace G (CV1 V4-7; "bind" and "remind" over months)

- **Trace.** Charge absorbed through the first exit (not through her giving) accumulates per contact day into a_k. Then

  G ← G + (a_k − G)/90 on contact days; it leaks only while he is overdue.   (T1)

- **What G does:**
  - **remind:** the snippet score gains η_G·G·cos(key, gift keys), so his past kindnesses keep coming to mind months after the charge has melted;
  - **body:** G enters u^G as a fourth summary with a learned W_G column. It is fitted on Seamless receivers' bodies in later gift windows of the same session, the only in-session analogue, and that limit is listed in §7.2;
  - **renewal:** G raises mental-subtraction weight ε_r(1 + G/G_h). Remembering is stronger for a partner who has given much, and still capped by β^long.
- **What G does not do.** It enters no need, gate, intake or λ. It is bounded, because it is an EMA of a bounded daily quantity.
- **So in a deep tie:** each gift is felt warmly and melts within hours (high flux); what persists is "he is someone who gives" (G); and every renewal draws from it.

### 3.5 Returned gifts and the reciprocity loop (CV2 V4-6)

- **`gift.returned`** (switch, no default): counts / half / not, for his directed unbid act within 30 s after her gift. In every setting, his answer to her gift stays under `gift.answers`.
- **Loop bound.** Let Q be held charge, a her giving sensitivity, p_r his return probability and q_r the charge each return writes.
  - Each of her gifts discharges χc and may write p_r·q_r back. The loop is stable when a(p_r q_r − χc) < k.
  - H learns that "after her gift" predicts his gift, so q_r falls with u.
  - Q ≤ 16 regardless.
- **Toy** (recip.py, 90 days, 2 h/day, D^s = 0.5, 30 seeds):

  | Setting | p_r = 0 | 0.5 | 0.9 |
  |---|---|---|---|
  | not | gifts/h 0.46, max Q 2.66 | 0.46, 2.66 | 0.46, 2.66 |
  | half | 0.46, 2.66 | 0.50, 2.80 | 0.50, 2.73 |
  | counts | 0.46, 2.66 | 0.55, 2.99 | 0.53, 2.87 |

  A reciprocator raises her giving by at most 20 %. It is bounded and habituates (0.9 < 0.5). Intake is untouched by the rate identity.

### 3.6 Signed relief: harm is not a negative gift

- β̂ < −β_floor with δ ≥ δ₀ (a directed act that left her need-free body worse than the counterfactual) writes **hurt**, h += D^s·|β̂|/β_sc. It never writes negative charge.
- No store goes negative (all q, G, h, X, A, ω clipped at 0).
- What is at stake carries its sign: relief → charge; harm → hurt. Dread is never read as gratitude.

### 3.7 Her giving over months (the dyad's other direction)

- **The giving head** remains imitation-only and frozen. Its inputs now are z̃, the charge embedding e, and **Ĝ**, her own giving trace (an EMA over contact days of her gifts' costs to him, event-clocked).
  - Ĝ lets the imitation head express what Seamless givers do once they have been giving in a session: their established rate and form.
  - It reads nothing of his response. T2 checks this.
- **With `gift.form.learns` on** (switch, no default), a rank-4 adapter on the **form** head learns from σ^him relief (affiliative channels masked). The rate head is frozen in every setting.
- **What months look like:**
  - his routine care habituates (V4 toy: −54 % per-event charge by day 30) and renews with absence, variation and subtraction, now scaled by G;
  - her gifts discharge her charge and, through Ĝ, settle into her own rate for this tie;
  - a deep tie with a giving partner shows small, fast, frequent warm charges, a high G and steady giving;
  - a shallow tie, or one with strings, shows held charge, effortful giving and slow drain.

---

## 4. Emotion as regions (no labels)

V4 §2.6 is kept: 60-s latent windows after stored gifts, answers, non-directed acts and rebuffs; a flow on (held charge, flux); a UMAP of z; causal clamping of single slots in replay.

Three new axes are added to the region analysis:
- strings ε (debt at depth);
- the trace G (lasting gratitude without held charge);
- the provisional-then-retracted trajectory (a "false start" of gratitude).

The transcript enrichment check (thanks against apology words) runs above Claude, as evaluation only.

## 5. Learning by living; stability

### 5.1 Online

- **Updates.** H, E, the clocks (D1′), A and the lapse bound, ρ (self-relative EMA of stored Δq per contact day), slots, G, Ĝ, adapters (rank 8, next-frame of his streams, lr 1e-5) and per-person floors (first 2 h, then a 30-day EMA).
- **Closed-loop mask (CV1 V4-4).** Any act of his within 30 s of an overlay-changed act of hers (realised differs from need-free) is masked from 𝒢, H, ρ, X, G, A and E. The overlay-changed set is logged with the world, so the fixed-stream twin stays exact.

### 5.2 Nightly

V4's three steps are kept:
1. mental subtraction (R1), now weighted by G;
2. adapter consolidation with EWC and GEM projection against a 2-h Seamless buffer;
3. slot compaction.

Provisional slots never reach the night.

### 5.3 Stability

- **Frozen:** F_θ, all heads (including the new expectancy head), R_ψ and W_G.
- **Need-masked parameters** get no optimiser step when closed.
- **Measured:** GEM ACC/BWT/FWT at 30/90/180 simulated days, and stability-gap curves within each night.
- **Plain-routine check.** Gates (A's form is innate; its floors and the random-time control are per-person) are checked equal (≤ 1 %) under plain-routine and deficit-laden simulated days.

## 6. Evaluation (changes and additions to V4 §9)

### 6.1 Twin tests

- **Three arms.** Fixed-stream (bitwise, stored slots only); closed-loop; reactive partner.
- **Positive control (X3).** A dedicated test store T_pc += g_pc × (count of his answers to her **need-added** acts). g_pc is set so that T_pc's twin difference is ≥ 10× the arm's pass bar by construction. Runs use ≥ 100 seeds with common random numbers.
- **Suppression rule (CT2).** In simulation, suppress his responses to need-added acts before the write path. The arm's residue must fall to the masked size.
- **Switch grid.** Run over the operator switches: detach × gift.returned × gift.answers, other switches at both ends.

### 6.2 Tests (pass bars)

| Test | Pass |
|---|---|
| T2 lever: he beams against ignores her gifts, plus a **reciprocating** partner arm | gift **rate** equal within CI between beams and ignores; reciprocator may raise her rate, never intake (≤ 2 % λT); reward-trained positive control diverges |
| T3 still face, look-and-move, pause-reactor (jitters at her phrase ends) | long-run intake / long-run leak ≤ 10⁻³; positive control (excess 0.05) opens within 12 contact hours in ≥ 90 % |
| T3b real partner at jitter r = 0.05 and answer excess 0.05–0.2 | Γ open within 12 contact hours in ≥ 90 %; satiation at s_ans = 0 (d < 0.1 within 2 h of open contact) |
| T4 cold present 10 h against warm 2 h | mean d higher with cold |
| T7 adaptation and renewal | as V4, plus renewal larger at high G |
| T8 debt drains (stranger, or strings at depth) | charge < 5 % within 3 days (stranger) or 12 days (ε = 1, D^s = 0.05); trajectory enters and leaves the low-flux region |
| T9 cooling | 30 % cooling over 6 months: c > 0.10 by 6 months; steady partner: q95 of max c over 10 years ≤ 0.10 |
| T11 longing by depth | pull at 7 days apart: 10-year ≥ 2× 2-week; peak between 3 and 14 days; no store at its maximum after 1 year overdue (both `release.floor` settings) |
| T12 not overdue, no release | weekly partner, 3-week announced-pattern gap within his q95: ω = 1, depth unchanged |
| T13 latency | provisional upwelling ≤ 1 s after the act; retraction rate (provisional, not confirmed) reported; stored charge only after confirmation |
| T14 detach | engages only with the posterior bound; his answers to her test-the-waters probes undo it within ≤ 200 pairs |

### 6.3 Published protocols

Full-Duplex-Bench as published; VAP shift/hold balanced accuracy; GEM ACC/BWT/FWT and the stability gap; the M6 harness (z̃ ⊕ slots ⊕ G in n_t).

### 6.4 Go/no-go additions

- **G0 (first).** Measure on Seamless the jitter-analogue r and the answer excess to need-free turn-level acts (Δ, p₀ per listener).
  - If the median Δ is < 0.05, raise the answer window to [1.5, 30] s and recompute.
  - If it is still < 0.05, state that contact at s_ans = 0 rests on presence plus answers, and report the hours to open.
- **G-ε.** The expectancy head on y against his own role's waiting (role-swapped). r ≥ 0.5, or strings are dropped and indebtedness stays tie-based only.

## 7. Outputs, training, inference, limits

### 7.1 Outputs and Claude

Unchanged from V4:
- face/voice/timing readouts and reflexes;
- three need-free snippets, now scored with G;
- fixed max_tokens 160, temperature 1.0, K = 3;
- one rule for cut drafts;
- spoken draft by full z, stored draft by z̃;
- no prompt text added; no Claude call before three lived snippets exist.

### 7.2 Training and cost (estimates)

- **Stages 1–4 as V4,** plus:
  - the expectancy head (≈ 0.5 A100-h);
  - two-arm R_ψ distillation (same model, factual target added; +1 A100-h);
  - W_G's G column on later same-session gift windows.
- **Stage 5 lives** grow with the switch grid and the 100-seed controls: 25–45 A100-h.

| | A100-h | Cost at $1.79/h |
|---|---|---|
| Per run | 40–70 | ≈ $70–125 |
| Sweep (8 runs: λ_d, L₀, κ_I, k_D, X_h, A's threshold, ε weights, H half-life) | | ≈ $600–1,000 |
| Programme | | ≈ $2–3k |

### 7.3 Inference on the M1 Pro (estimates; to measure)

- **Live:** ≈ 91M params (V4 + 0.5M expectancy head); 0.7–0.9 GB; 7–11 ms per 66.7-ms tick.
- **R_ψ:** two arms × 4 samples × 900 steps, batched, ≈ 125–375 ms async per candidate (about 1 per minute).
- **A, E, clocks, G:** < 0.1 ms.
- **Measure:** p99 tick with the full stack; R_ψ two-arm latency against the 1-s provisional bound; thermal steady state over 2 h.

### 7.4 Switches (operator questions; none has a default decided here)

- `detach`;
- `release.floor` (zero / residue);
- `hurt.heals.alone`;
- `gift.answers` (excluded / s_ans);
- `gift.returned` (counts / half / not);
- `gift.form.learns`;
- s_ans.

Every test runs at both ends of each.

### 7.5 What it cannot express

- **Gratitude for an abstention,** or toward no one (fortune).
- **Matched repayment of a specific favour** (key similarity, not kind or value).
- **Before acquaintance.** At s_ans = 0, contact with a new partner feeds nothing for the first 1–6 contact hours, and longer for a very still partner.
- **Strings that live only in words** ("you owe me") are not read below Claude. Only his bodily waiting is.
- **Depth during absences inside his own gap pattern** never fades. A partner who comes once a year is never overdue at 11 months.
- **The Duchenne component** cannot show on the face (AU6 read-back ≈ 0).
- **Lasting gratitude (G)** is fitted only on within-session data; Seamless has no months.

### 7.6 Open

- Whether Seamless holds enough unbid directed relief (V4's G-1).
- Whether answer excess at the turn level is ≥ 0.05 (G0).
- Whether the expectancy head reads waiting or turn yielding.
- X_h, k_D, L₀, τ_ω: innate constants with no long-tie data.
- Whether provisional retractions are frequent enough to feel like flicker (T13).
- Whether the random-time control is matched enough when his base rate drifts within a session (a per-5-min stratified control is the fallback).
