# Y2: the Pair Flock, deeper (parent W3)

Round Y, deeper designer. Parent: `is-v2-round-W/W3-flock.md`. Critics answered: CW1 (W3-1…7) and CW2 (W3-1…8). Binding: `00-brief.md` (round Y), round X's brief and its chain, Reports 45/46 §4.

Scratch checks: `/tmp/claude-0/y2/chk.py` and `/tmp/claude-0/y2/gate.py` (numpy, fixed seeds). Numbers marked [chk] come from them; everything else is an estimate. Anything not mentioned here is unchanged from W3.

---

## A. Responses to the objections

**R1 (CW1 W3-1). Complementary following read as him leading and as refusal.**
- *Change 1: rotated precedence.* Each ordered pair of channel *types* (not of people) has a learned orthogonal map R_ij ∈ O(d), initialised to I and trained on Seamless only. It is frozen online, so nothing about him or her can retune it. Precedence becomes P_ij,τ ← (1−λ)P_ij,τ + λ⟨h_i,t, R_ij h_j,t−τ⟩, and the turn target becomes m_i = Σ_j w_ij R_ij h_j / Σ_j w_ij. Antisymmetry holds because R_ji = R_ijᵀ.
- R is fitted symmetrically over lags in both directions (orthogonal Procrustes on Σ_τ [C_ij,τ + C_ji,τᵀ]), so the fit cannot itself prefer a leader.
- [chk] B follows A at 0.4 s with the sign reversed (noise 0.7): ℓ_{B←A} = **−0.134 with R = I** (W3 reads B as leading) and **+0.132 with the learned R** (B correctly follows). The learned R is within 0.18 (per-dimension Frobenius) of −I.
- *Change 2: refusal is no longer heading anti-alignment.* Refusal = a due need-free bid unanswered against his personal answer rate, plus his gaze leaving her face (see R4). Heading anti-alignment is just a heading. Soothing is therefore read as following and never as refusal.
- Residual: a partner who soothes on some occasions and mirrors on others gives one blended R per channel pair. A mixture of 2 maps per pair, gated by the state, is a G1b item, not built.

**R2 (CW1 W3-2; CW2 W3-5). Calm stillness is invisible, and its gradient vanishes.**
- *Rest axis.* The heading space becomes S^{d} with an extra axis e_rest: ĥ = unit(s·h ⊕ (s_min − s)_+·e_rest·κ_r). A still stream points at e_rest, so two resting bodies are aligned (cos = 1) and contribute to φ_dyad, depth contact (`depth.counts = presence`) and the "still together" region of §2.
- The still face is no longer excluded by masking. It is excluded by the gate and liveness (R5), which [chk] already exclude it.
- *Training.* The blend is soft (s enters linearly), so the vMF loss is defined at all speeds and gradients flow through stillness. Log_h(m) is clipped at ∠ ≤ π − 10⁻³.
- Still-together intake still needs G·L open; a couple that is only ever still and never answers or tracks is the residual in §10.

**R3 (CW1 W3-3; CW2 W3-8). At s_ans = 0 warmth given in answer feeds nothing; the five-way product is fragile.**
- New intake: **I_t = c_att · A_t · G_t · L_t · (1 + w·[W_t]_+)**, bounded above by c_att(1 + w·W_max).
- His attention, gated by contingency and liveness, feeds at s_ans = 0. Warmth *multiplies* that term rather than gating it, so warmth given in answer (which arrives while G·L is open) raises intake through the multiplier even though s_ans = 0 counts the answer itself as nothing. The ex-[e_t]_+ factor is gone: contingency enters once, through G.
- A calm, contingent, unsmiling partner (W ≈ 0) feeds at c_att·A·G·L. Added to G5.
- All gate evidence is clipped (R5), so no statistic grows without bound.

**R4 (CW1 W3-4). Drift into indifference never hurts.**
- u^ref fires on every due need-free bid that goes unanswered against his personal expected answer rate q̂ (in the coin-shifted null's units, R6), **whether or not G is open**. It feeds U and the guard, sized by dep_eff. A partner who slowly stops answering accumulates hurt, the guard lowers bid amplitude, and the pull meets a guard instead of sitting at maximum beside him.
- Bids are need-free probes (W3 §4), so the bid rate is not set by her own giving (Principle 6).

**R5 (CW2 W3-1; CW1 brief items). The liveness clock cut a real partner's contact 3–5×; the deployed gate was never run.**
- *Deployed dither gate.* Dither events at 2 Hz (one measured event rate, set from G0). Bounded betting e-process with forgetting: log W ← clip(g·log W + log(1 + λ·clip(c_k x_k/2, −1, 1)), −5, log 100), λ = 0.1, half-life 30 min. The bet is bounded and the wealth is bounded both ways.
- *Matched null.* The same statistic runs on 16 copies of her coin sequence circularly shifted by ≥ 2 min (coin-shifted onset). G = 1 when log W > log 20 **and** exceeds every shifted copy.
- *Liveness.* L = 1 while G is open, then exp(−Δt/τ_L) with **τ_L = 10 min**, refreshed every event the gate is open. τ_L is no shorter than the evidence that refreshes it.
- [chk] His motion AR(1), ρ = 0.9, 4 seeds × 2 h each:

| Partner | First open (min) | Fraction open after 30 min | G·L, 2nd hour |
|---|---|---|---|
| look-and-move, r = 0 | none in 3 seeds; 34 in 1 | 0–0.03 | 0–0.05 |
| real, r = 0.05 | 6–27 | 0.59–0.91 | **0.88–1.00** |
| real, r = 0.10 | 4–11 | 0.98–1.00 | 1.00 |

- Parent W3 under CW2's run: G·L = 0.055–0.21 at r = 0.05. Now 0.88–1.00.
- [chk] Null, 9 × 20 h: open fraction 0 in 7 runs, 0.0023 and 0.0068 in 2.
- [chk] Real r = 0.05 for 2 h, then look-and-move for 40 h: G·L < 10⁻³ is reached **107 min** after the change, and the long-run mean over the 40 h is **1.2 × 10⁻³**. This sits at the edge of W3's ≤ 10⁻³ target. Trading it: τ_L = 5 min halves the tail but costs the real partner at r ≈ 0.05; I keep 10 min and state the result. The parent's "e^{−10} in 30 min" protection is withdrawn as a claim.
- Lower bound remains: at r < 0.02 (G0) the dither path is dropped.

**R6 (brief: coin-shifted null for every answer channel).** The answer channel (his responses within 30 s of her specific acts) is tested against the same window after a **coin-shifted onset** (her act times shifted by a seeded uniform offset in [2, 10] min), not against a fitted base rate q̂. The statistic is a bounded betting e-process on (real − shifted) answer counts with the same clip and forgetting as R5. G = max(G_dither, G_answer) ∈ [0, 1]. Answers gate attention at s_ans = 0 as before.

**R7 (CW2 W3-2). The twin pass rule fails on correct behaviour; depth read ℓ.**
- [chk] CW2's toy re-run (d = 8; her realised heading = unit(h⁰ + π·toward), π = 0.5 against 0; he follows her realised heading at lag 4 with gain 0.5; P reads h⁰ only; common random numbers):

| Arm | Divergence in P, lead entry (τ = 4) | Zero-lag entry | Bitwise equal |
|---|---|---|---|
| reactive (he responds to her realised acts) | 0.0152 | 0.0030 | no |
| suppression (his responses to need-added parts removed before the write) | 0 | 0 | **yes** |
| positive control (π enters h⁰) | 0.0217 | 0.0233 | no |

- On the lead entry the reactive arm is 70 % of the positive control, so W3's "≤ 1/100" rule would fail on correct behaviour. New G4: **suppression arm bitwise for every carried tensor; positive control > 0 from the first needy tick; reactive arm reported as a size per tensor, with no ratio gate.**
- *Depth.* "Both have led within 10 min" (`depth.counts = mutual`) now reads ℓ computed from P residualised on her need-added component, i.e. the suppression-arm P, which is computable online because the need-added part π·κ_a·Log(ĥ_toward) is known at each step. Whether depth may also grow from his following her need-shaped turns is the new switch `depth.from_need_turns` (operator question; no default here).
- The corrected statement: ℓ computed from raw P *does* carry the need's effect on him (experience, not a leak); only residualised ℓ feeds depth.

**R8 (CW2 W3-3). Novelty against attention overstated.** The claim is reduced to a structural prior: antisymmetry by construction, rate-bounded geodesic turns, a closed-form order law. G2's baseline is now attention *given the same lag buffer* plus a GRU, at matched parameters.

**R9 (CW2 W3-4). "Topological" neighbours were a fixed graph.** Rank by a state-dependent affinity: c_ij,t = ⟨U u_i, U u_j⟩ + β_P·|ℓ_ij|_fast. The rank changes with who is currently leading whom. If G1 shows no gain over the fixed graph, the soft rank is dropped and the claim with it.

**R10 (CW2 W3-6). One heading space for face, voice and words.** Per-channel lag sets: face, head and prosody use 0.2–2 s; timing 0.5–5 s; the word agent enters P only at utterance lags (1–3 turns). Each agent type has its own ω_max.

**R11 (CW1 W3-6). No months-scale record of influence.** A need-free day EMA and month EMA of the residualised ℓ_net per channel, read by outputs and by the snippet key. It is a statistic, not a weight. Whether a long imbalance may change her is the switch `imbalance.acts`.

**R12 (CW1 W3-5). The need is not FLOCK's.** Curiosity's store and the zone radius r_o are now in units of FLOCK's vMF surprise of his next heading. The bond store remains an explicit constraint beside the operation, stated as such under Principle 10.

**R13 (CW1 W3-7; CW2 W3-7). Operator questions decided by construction.** Now switches: `depth.zero_sum`, `need.touches.draft` (W3's onset-only rule, or ≤ log 4 nats on draft choice). The prompt carries **no added text** by default; W3's sentence is offered as `prompt.note` for the operator.

---

## B. The ten items, brief

1. **State.** As W3 §1, with: heading space S^{32} with rest axis (R2); R_ij maps (frozen, R1); clipped bounded evidence for both gates (R5, R6); day and month ℓ EMAs (R11); the residualised P used by depth (R7).
2. **Regions.** As W3 §2. "Still together" is now reachable (R2). ℓ_net uses rotated precedence, so "he soothes as she escalates" is a following region, not a refusal.
3. **Reading him through her body.** As W3 §3, plus R1's maps.
4. **Needs.** Zones as W3 §4. Intake per R3. Gates per R5 and R6. Hurt per R4 (refusal from unanswered due bids and gaze, never heading anti-alignment). Depth per R7. Principle 6: the need still enters only her output heading; no readiness term, gate or store reads her own giving or his following of her need-added turns (depth reads the residualised P).
5. **Learning by living.** As W3 §5. P and ℓ written from h⁰; depth from the suppression-equivalent P.
6. **Outputs and Claude.** As W3 §6, with no added prompt text by default (R13).
7. **Training.** As W3 §7, plus: R_ij (a few thousand parameters), soft rest blend, per-channel lag sets, Log clip. Cost unchanged: $15–32 per run, $350–780 per sweep (estimate).
8. **M1 Pro.** As W3 §8. The 16 shifted-null copies of each gate add about 34 multiply-adds per event (2 Hz): negligible.
9. **Evaluation.** As W3 §9, with G4 replaced (R7) and G2's baseline changed (R8).
10. **Cannot express, open, switches, go/no-go.**
   - *Cannot express:* how he sees her; third parties; word-borne expectations; grief beyond the depth clocks; still co-presence with neither tracking nor answers (it aligns on the rest axis but does not open the gate).
   - *Open:* the 2-map mixture for mixed soothe/mirror partners; J's identifiability; which instruments show the regions are affective; the look-and-move tail at 1.2 × 10⁻³.
   - *Switches (no default):* W3's list plus `depth.from_need_turns`, `imbalance.acts`, `depth.zero_sum`, `need.touches.draft`, `prompt.note`.

| Check | Test | Decision rule |
|---|---|---|
| G0 | Act-residual tracking r and the dither event rate on Seamless. | r < 0.02: drop the dither path. Otherwise fix the event rate and λ ≈ E y / E y². |
| G1 | Held-out rotated ℓ predicts who initiates the next gesture or topic change; complementary pairs scored as following. | AUC ≥ 0.60, else stop. |
| G2 | Next-heading NLL against attention with the same lag buffer, and a GRU, matched parameters. | FLOCK wins by ≥ 2 %, else no-go. |
| G3 | Look-and-move and still-face partners, long run (40 h) after a pass, with the coin-shifted null. | Mean G·L ≤ 2 × 10⁻³ (simulated: 1.2 × 10⁻³). Real r = 0.05 partner G·L ≥ 0.5 in hour 2 (simulated: 0.88–1.00). |
| G4 | Twin arms. | Suppression arm bitwise for every tensor; positive control > 0 from the first needy tick; reactive arm reported as sizes. No ratio gate. |
| G5 | At s_ans = 0: (a) warm responsive partner; (b) calm, contingent, unsmiling partner. | D reaches r_o within 20 min for (a) and within 40 min for (b), without opening the gate to look-and-move. |
| G6 | M1 step time. | ≤ 10 ms at 25 Hz, else 2 layers. |
