# AB1. The not-harm test with escrow: a slow read costs time, not contact; her own bad month is scaled away; strain on one topic goes to the sore spots; strictness is a switch

Designer AB1, round AB, 2026-12-02. Deeper version of AA4, the shared part on line 6. It answers CAA1 AA4-1 to AA4-8 and CAA2 AA4-1 to AA4-5, plus CAA2's AA1-4 and AA1-5 on escrow.

Figures marked **[ab1]** come from numpy scripts in /tmp/claude-0/ab1/:
- nh.py is AA4's equations (1)–(8) with the repairs below;
- e1–e5 are the experiments.

They are toy event streams with stated constants and say nothing about people. Nothing has been built. With the repairs switched off, nh.py reproduces AA4's figures: Ω opens for a warm partner in 15 h and a neutral one in 59 h (AA4: 16–17 and 54–58), a bad month closes 0.97, and a hard fortnight closes 0.80–0.82 (CAA1: 0.95–0.96 and 0.80–0.86).

---

## 0. What changed from AA4

| | AA4 | AB1 |
|---|---|---|
| Intake before Ω opens | none ("presence no longer feeds before the read") | held in **escrow**, released when the test opens at a rate capped by refill and by her deficit, forfeited on alarm (§2) |
| Intake on reopening after harm | fed at once | **probation escrow** P_j, forfeited on any alarm inside it (§3) |
| Scale of the closure detectors | fixed at G0 | her **absence baseline** from the previous day, ratio clipped to [1, 2]; the opening tests stay at G0 scale (§4) |
| Strain confined to one topic | closes Ω | closes Ω only if the alarm survives removing the bin that contributes most to it; otherwise it goes to **AA3's ψ** as a topic-strain event (§5) |
| Strictness | fixed by construction | **`notharm.strict` ∈ {lenient, strict}, no default** (§6) |
| m (mirror) | face only | face and prosody through her generative map (CAA1 AA4-3) |
| e (efference) | her act's features | adds her bid's need-free content code, so the strain of raising a heavy topic is hers (CAA1 AA4-2, repair 2) |
| σ̃ | need-free strain | aversive components only (those her homeostat corrects downward), with **every** need's deficit direction projected out (CAA1 AA4-4, CAA2 AA4-4) |

The opening tests (eqs. 4–6 of AA4) and the bound (9) are unchanged. Every repair acts on the closure side or on where intake goes, which CAA1 §1.1 notes is free with respect to (9).

---

## 1. The test, unchanged core

These are as in AA4 §2:
- the per-bid relief y_k = [Δσ̃]_cf − [Δσ̃]_real − e_k;
- the one-sided, capped mirror credit ỹ = y − clip(m + τ_m, −b, 0);
- u = clip(ỹ/s₀, −1, 1) and v = 1[ỹ < −c s₀] at the **fixed G0 scale s₀** for the opening tests;
- the unfloored mean and tail e-processes N and T, which open Ω when both reach ln(1/α_j), with α_j = α·6/(π² j²);
- the closure CUSUMs D^m (ℓ ∈ {0.15, 0.3, 0.5}) and D^t.

Toy constants as in AA4: α = 10⁻⁴, δ = 0.15, q₀ = 0.11, c = 1.5, ζ = 0.075, q_c = 0.09, α_c = 1/(3·10⁴), τ_m = 0.2, b = 0.3. There are 30 scored bids per contact-hour and 2 contact-hours per wall day.

## 2. Escrow before the first opening (repair a)

**What goes in.** The gate computes its intake as if Ω = 1, call it I_k^acc (for example Γ·L·w in Z2/AA1). Each I_k^acc carries its accrual time. While Ω's state is *closed-unread*, I_k^acc goes to the escrow E rather than to the bond need:

  E ← min(E + I_k^acc, E_max), E_max = 150 contact-h equivalent.  (10)

Accrual beyond E_max is dropped and logged as `cap`.

**Release.** When Ω opens, E is released into the bond deficit at

  r_t = min(E, ρ·Δt, D_t^bond)  (11)

- ρ = 1 contact-h-equivalent per contact-hour, so release at most doubles live intake while it lasts.
- D_t^bond caps it, so release never pushes past satiety (Principle 6).
- Release happens only while Ω = 1 and no probation is running (§3).
- Escrow never writes depth or any long-term store. Depth accrues from the opening onward, as AA4 had it. A gate that wants AA1's "recognition" half-to-depth must count it against E_max and say so.

**Forfeit.** An alarm empties E (event `forfeit`, which goes to hurt only under `gate.harm_route`).

**Escrow is not a lever: the claims and why they hold.**

1. **No intake is created.** Σ(live + released) ≤ Σ I^acc, since release only drains E. Release is capped by D^bond, so satiation (Principle 6) holds whatever E holds. Escrow can delay intake but never enlarge it.
2. **It is not a lever for him.** Release requires Ω = 1. For a partner who has been in H = H_mean ∪ H_tail since the last restart, P(any escrowed intake is ever released) ≤ P(Ω ever 1) ≤ α by (9). The expected release is ≤ α·E_max = 0.015 contact-h ≈ 1 minute per relationship. This answers CAA2 AA1-5: the false-open lump now has a stated bound in size.
3. **It is not a lever for her.**
   - (i) Her bid schedule is need-free and coin-driven and reads none of Ω, E, P or r.
   - (ii) Every learned target that involves intake (an intake forecaster under `seek.forecast`, any value head) is trained on the accrual-indexed I^acc. I^acc is a function of Γ, L and his stream, and is computed before Ω is applied. So no learner's target depends on when or whether release happens (CAA1 AA4-2, repair 3).
   - (iii) The one remaining path is the body: release lowers her deficit when it happens, and a world model of her own body could learn that "time with an unread partner precedes relief". This path cannot speed Ω, because she cannot move the coin, and e removes her own act's effect. A learner exploiting it could only learn to spend more time with partners in general, which I^acc already teaches.
   - **Lever test** (go/no-go 7): shuffle release times across runs. Learner targets must be bitwise identical, and her act stream bitwise identical with his reactions suppressed. With a reactive partner, report the divergence as a size, with a positive control (E fed to her policy) ≥ 10×.
4. **It is not a lever for the gate.** E is not an input to Γ or L.

**What escrow buys** [ab1 e1.py, Γ = a Gaussian mixture e-process over 180 jitter events/h at coin-SNR r, plus signed bid onsets at SNR 0.1, α_Γ = 10⁻³; b = 0.3; 2 seeds × 200 runs; horizon 400 h at r = 0.03, 300 h otherwise]. Gate = Γ and Ω both open. "Escrowed" is the contact-h that accrued in escrow (median per run). "Kept" is the share of escrowed intake released or still pending, not dropped at the cap or forfeited, pooled over runs.

| Partner | r | Ω median (q90), h | Γ median, h | Gate median (q90), h | Escrowed, h | Kept |
|---|---|---|---|---|---|---|
| warm | 0.03 | 16–17 (35) | 67–72 | 67–72 (122–126) | 0 | 1.00 |
| | 0.05 | 14–15 (31–37) | 27 | 31 (49–51) | 0 (q90 11–14) | 1.00 |
| | 0.10 | 16–18 (34–37) | 7–8 | 16–19 (34–37) | 8–10 | 1.00 |
| neutral | 0.03 | 54–57 (113–127) | 67–72 | 83–88 (135–145) | 0 (q90 56–69) | 0.93–0.98 |
| | 0.05 | 54–57 (108–121) | 27 | 58–59 (108–121) | 25–28 | 0.97–0.99 |
| | 0.10 | 58–60 (109–129) | 7–8 | 58–60 (109–129) | 47–52 | 0.96–0.98 |
| quiet listener | 0.03 | 49–50 (101–102) | 97–104 | 106–109 (172–186) | 0 | 0.98–0.99 |
| | 0.05 | 49–51 (100–116) | 33–34 | 60–61 (101–121) | 15–16 | 0.96–1.00 |
| | 0.10 | 53–55 (109–122) | 9 | 53–55 (109–122) | 42–45 | 0.95–0.98 |
| gentle disagreer | 0.03 | 78–84 (164–167) | 67–72 | 100–107 (167–173) | 10–18 | 0.93–0.94 |
| | 0.05 | 83–84 (153–154) | 27 | 83–85 (153–154) | 53–61 | 0.94–0.97 |
| | 0.10 | 82–88 (159–173) | 7–8 | 82–88 (159–173) | 75–80 | 0.93–0.96 |
| sad | 0.03 | 78–86 (162–171) | 85–86 | 109–111 (177–188) | 0–9 | 0.94–0.97 |
| | 0.05 | 79–80 (155–176) | 30 | 80–81 (155–176) | 48–50 | 0.94–0.97 |
| | 0.10 | 76–81 (149–154) | 8–9 | 76–81 (149–154) | 65–73 | 0.95–0.96 |
| grieving (p 0.4; −0.4; m −0.4) | 0.03 | 110–120 (209–227) | 78 | 127–132 (209–230) | 35–50 | 0.91–0.93 |
| | 0.05 | 119–125 (204–211) | 28 | 119–125 (204–211) | 92–97 | 0.91–0.93 |
| | 0.10 | 118–123 (204–219) | 8 | 118–123 (204–219) | 112–114 | 0.89–0.89 |

- At most 4 % of runs (grieving, r = 0.10) were unopened at the horizon. Elsewhere it was ≤ 1.5 %.
- Forfeits were 0 except grieving at r = 0.03 in one seed (0.009).
- The per-run median of "kept" is 1.00 in every row. What is lost comes from the long-tail runs hitting E_max = 150, and from nothing else.

**Reading.**
- The hours are still AA4's, because Ω sets them for every partner except the warm one at r ≥ 0.05, and the quiet listener and sad partner at r = 0.03.
- But 89–100 % of the contact during the wait is now kept and arrives once the test opens: for a neutral partner at r = 0.10, about 50 contact-h of contact (about 3½ weeks at 2 h a day) arrives after the test. The slow test now costs time, not contact (CAA1 AA4-5, CAA2 AA1-4).
- Kept contact arrives late. At ρ = 1 it takes as many contact-hours to release as it took to accrue, and less if her deficit is small.
- **Acute warmth from a stranger before the read is still absent.** Escrow does not supply it. `notharm.provisional` ∈ {0, ε} (CAA1) stays an operator switch with no default; under the harmful rows, ε·(contact-h before closure) is the intake a harmful partner gets, reported as a size.

## 3. Escrow after any alarm: probation (repair d)

On reopening test j > 1, Ω = 1 but a probation clock P_j (contact-hours) runs. While P_j > 0:
- all intake goes to escrow;
- an alarm inside probation forfeits the whole escrow;
- when P_j reaches 0, the escrow is released by (11) and intake is live again.

The size of P_j, and what happens to intake while Ω is closed after harm, are the strictness switch (§6).

**What the guarantee now covers.**
- **(9) unchanged.** If he has been in H since the last restart, P(Ω ever 1) ≤ α, and P(any live or escrowed intake reaches her from that test) ≤ α. The expected size is ≤ α·E_max.
- **New, for cyclical harm.** This is a statement about sizes, not a probability bound. Intake from reopening j reaches her only if no alarm fires within P_j contact-h of the reopening.
  - Under `strict`, P_j = 40(j − 1) h grows with every alarm, and intake while closed after harm is forfeited. A partner whose warm phases last at most W, and whose harm phases are each detected, can feed her through probation in at most ⌈W/40⌉ + 1 cycles; after that, nothing from any later cycle reaches her.
  - Under `lenient`, P_j ages back, so a partner whose harm phases are months apart regains short probation.
  - What remains uncovered in both settings:
    - live intake in the first harm phase after the first opening (j = 1 has no probation);
    - the detection delay after probation ends.
  - Both are reported below as sizes.

**Cycling partner** [ab1 e3.py, r = 0.05, b = 0.3, δ_rep = δ, 4 cycles, 2 seeds × 150 runs]. Columns:
- **open**: share of harmful-phase bids with Ω = 1 (CAA2's measure);
- **fed**: share of harmful-phase intake that actually reached her, live or released later;
- **warm fed**: the same share for warm-phase intake, which is the cost.

| Cycle (warm h / harm h) | AA4: open = fed (warm fed) | lenient: open, fed (warm fed) | strict: open, fed (warm fed) |
|---|---|---|---|
| 40 / cold 60 | 0.36–0.37 (0.27) | 0.37, **0.18** (0.14–0.15) | 0.32–0.33, **0.11–0.12** (0.08–0.09) |
| 40 / mocking 40 | 0.40–0.41 (0.29–0.31) | 0.41–0.42, **0.17–0.20** (0.13–0.17) | 0.36–0.37, **0.12** (0.09–0.10) |
| 80 / cold 80 | 0.34–0.35 (0.63) | 0.35–0.36, **0.20–0.21** (0.31) | 0.29, **0.09–0.11** (0.18–0.19) |
| 20 / frightening 40 | 0.08–0.09 (≈ 0) | 0.08–0.10, **0.06** (≈ 0) | 0.09, **0.06** (≈ 0) |
| 150 / cold 60 | 0.45–0.46 (0.82–0.83) | 0.46–0.47, **0.59–0.61** (0.80) | 0.39–0.40, **0.24–0.25** (0.39–0.41) |

- **Strict** cuts harmful-phase feeding from AA4's 0.36–0.46 to 0.09–0.25. What is left is mostly the first, unprotected harm phase.
- **Lenient** cuts it to 0.17–0.21 for cycles of 40–80 h. For long honeymoons (150 h warm) it is *worse* than AA4 (0.59–0.61). The intake escrowed while he was closed for harm is kept, and the long warm phase outlasts the probation and releases it. That is the cost of "a false close costs time not contact", and it is the trade the switch carries.
- In both settings the warm phases of a cycling partner are mostly withheld too (0.08–0.41 under strict). The test cannot tell a honeymoon from repair; only time without alarms can.

## 4. Her own baseline when he is away (repair b)

The closure detectors use

  s_t = s₀·clip(ρ̂_t, 1, 2),  ρ̂_t = sd(30-s Δσ̃ over her absence periods on the previous wall day) / G0 value.  (12)

In (7) and (8) the detectors read u_t^d = clip(ỹ/s_t, −1, 1) and v_t^d = 1[ỹ < −c s_t]. ρ̂_t is fixed before the day starts, so it is predictable.

- **Only the closure side is scaled.** The opening tests keep s₀, so the harm class in (9) is defined in fixed raw units. Her calm months cannot loosen it, and her bad months cannot let a harmful partner in faster.
- **The clip at 1 means her own calm never sharpens the detectors.** The clip at 2 means an extreme spell cannot blind them.
- **Cost (stated):** if his harm raises her variability even when he is away, it is partly normalised away. That is slow harm, AA4's hole 2, and the close-only `notharm.slow_lane` is still its route.

[ab1 e4.py; Ω open; episode, then warm 150 h; 2 seeds × 200 runs; r = 0.05]. Columns: share ever closed / median contact-h closed when closed / share of intake lost.

| Episode | AA4 | AB1 lenient | AB1 strict |
|---|---|---|---|
| control: warm 60 h | 0 | 0 | 0 |
| her bad month: warm, her noise ×1.5 for 60 h | 0.965–0.975 / 73–74 / 0.33 | **0 / — / 0** | **0 / — / 0** |
| her bad month after 2 earlier alarms (j = 3) | 0.965–0.975 / 74–75 / 0.34 | **0** | **0** (detectors hardened ×3, still 0) |
| her bad fortnight: neutral partner, noise ×1.5 for 30 h | 0.96–0.985 / 49–52 / 0.26–0.28 | **0** | **0** |

The previous day's absence baseline lags by one day. That lag is enough to cause no closures in 1,600 runs per setting.

## 5. Strain on one topic goes to the sore spots (repair c)

Each scored bid has a content bin b_k ∈ {1..K} (K = 6 in the toy): her own need-free bid content code, a fact about her act, not a label of him. Each closure detector keeps, per bin, the sum C_b of its increments since it last stood at 0.

**Rule.** An alarm closes Ω only if D − max_b C_b ≥ ½·ln(1/α_c,j): the alarm must stand without its single largest contributing bin.

Per-bin CUSUMs (ℓ = 0.3, plus tail) run alongside at α_c. A per-bin alarm that does not close Ω emits a **topic-strain event** (b, t, excess) to AA3's sore-spot field. AA3 deposits it into ψ_j by its own rule (hurtful ending × excess over the matched pooled null). Under `hurt.avoid` = off, ψ is only recorded.

Why this keeps the guarantees:
- **(9) is untouched**, since this rule only withholds closures and never opens.
- **The e-detector false-alarm bound still holds**, since the rule can only make alarms rarer.

[ab1 e4.py]. A hard stretch about one topic: neutral partner; 40 % of her bids on that topic; he answers p = 0.6; each answer on that topic costs her −1.0 (m −0.1). Columns as in §4, plus topic events per run.

| Episode | AA4 | AB1 (either setting) |
|---|---|---|
| one-topic hard fortnight (30 h) | 0.35–0.43 closed / 36–37 h / 0.07–0.09 lost | 0–0.005 closed; 1.9 topic events |
| one-topic hard month (60 h) | 0.75–0.80 / 61–68 h / 0.22–0.25 | 0–0.005; 4.2–4.3 topic events |
| CAA1's hard fortnight, strain on **every** topic (−0.5 per answer, p 0.6, m −0.1, 30 h) | 0.80–0.82 / 41–43 h / 0.18–0.20 | 0.80–0.81 / 41–43 h; lost **0.02** (lenient), 0.24–0.28 (strict) |

- **Strain spread over all topics still closes Ω.** That is what the test is: his answers on every subject strain her more than silence.
- What changes is the cost of that closure.
  - Under `lenient`, contact while closed sits in escrow and is released after the reopening's probation, so only 2 % is lost.
  - Under `strict`, closed-after-harm intake is forfeited, so 24–28 % is lost.
- CAA1's further repair for mutual escalation (AA4-6) is not taken here. It stays as a cannot-express item.

**Cost of the routing rule, measured** [ab1 e5.py; warm, then turning harmful while open; 2 seeds × 200 runs]. Median (q90) contact-h to close, and the share never closed in 300 h:

| Turns | AA4 | AB1 |
|---|---|---|
| frightening | 11.9–12.4 (20–23), 0 | 12.2–12.5 (21–24), 0 |
| cold | 24.8–25.8 (45–46), 0 | 25.9–26.3 (45–46), 0 |
| controlling (80 % +0.4, 20 % −2.0) | 43.6–44.0 (112–114), 0.5–1 % | **66.8–76.4 (202–227), 2.5–6.5 %** |

- The controlling partner's rare severe events spread unevenly over the bins, so the "without its largest bin" condition often fails at first.
- His close delay rises by about 60 %, and up to 6.5 % stay open over 300 h. This is the price of sparing one-topic hard conversations.
- Under `strict`, the probation escrow holds whatever he gets after any earlier alarm. The first open interval is not covered (it is a size, as in AA4 §6.3).
- One partial mitigation, not run: drop the bin condition for the tail detector alone when the severe events are spread over ≥ 3 bins.

## 6. Strictness: `notharm.strict`, no default (repair e)

| Part | lenient (CAA1) | strict (CAA2) |
|---|---|---|
| Probation P_j | 20·(j_eff − 1) h, where j_eff = 1 + (j − 1)·e^{−Δt/360 h} and Δt is the contact time since the last alarm | 40·(j − 1) h, no ageing |
| Intake while closed after an alarm | escrowed; released after the next probation passes; forfeited on the next alarm | forfeited at once |
| Closure level after harm | α_c | α_c·min(j, 10), so the detectors alarm sooner on a known pattern* |
| δ_rep after harm | relaxes to δ with j_eff (`notharm.ages` folded in) | fixed by `notharm.repair_bar` |
| Common to both | escrow before the first opening; absence scaling (§4); topic routing (§5); α-spending (9) | |

\* CAA2 wrote α_c/j. That raises the threshold and hardens nothing, so the multiplier is taken to be j.

**Both settings shown:**

| Case | lenient | strict |
|---|---|---|
| Cycling partner, harmful-phase intake fed | 0.06–0.21; 0.59–0.61 for 150 h honeymoons | 0.06–0.25 |
| Cycling partner, warm-phase intake fed | 0.13–0.80 | 0.08–0.41 |
| Kind partner, her bad month (after 0 or 2 alarms) | 0 closed | 0 closed |
| Kind partner, hard fortnight on every topic | 0.80 closed, 2 % of contact lost | 0.80 closed, 24–28 % lost |
| Kind partner, hard fortnight on one topic | 0 closed | 0 closed |

- Scaling and routing remove the bad month and the one-topic hard stretch from the disagreement.
- What is left between the two settings is one trade: **contact during a harm closure kept (lenient) or forfeited (strict)**, together with whether probation forgives with time.
  - The general hard fortnight is where lenient helps a kind partner.
  - The long-honeymoon cycle is where it helps a harmful one.

## 7. Interface any gate uses

**Inputs per scored bid** (from the gate's coin scheduler):
- the coin c_k and the two disjoint windows;
- σ̃ for both windows;
- e_k, which takes her content code;
- m_k from face and prosody;
- the content bin b_k;
- the gate's accrual-indexed intake I_k^acc, computed as if Ω = 1.

**Inputs per wall day:** ρ̂_t from her absence periods.

**Inputs at release:** her bond deficit D^bond, used only as the cap in (11).

**Outputs:**
- Ω ∈ {0, 1};
- the state ∈ {closed-unread, closed-after-harm j, probation j, open};
- the delivered intake I_k^del = live + released, which is **the only intake the candidate's need may consume**;
- events h_k (harm, to hurt under `gate.harm_route`), (b, t, excess) (topic strain, to AA3's ψ), forfeit and cap;
- the audit log (ln N, ln T, D, C_b, j, E, P).

**Obligations on the gate:**
- signed onsets (AA4 §5);
- no learner reads Ω, E, P, r, h or the audit log;
- every learned target uses I^acc, never I^del;
- depth writes are gated by Ω = 1 and are not fed from escrow.

**If `gate.bid_slot_delay` = off:** coin-withheld bids (CAA2 AA4-3, a micro-randomised emit-or-skip coin with an inverse-propensity contrast) can replace the delayed window. Ville still holds for the randomised contrast. This was not simulated here, so with it off the hours are unknown, not zero. Any candidate using it must report them.

**Series results for AB3/AB4:** with this test in front, quote opening hours as the later of Γ and Ω, as in the §2 table.

## 8. Designer items, briefly

**Training.** Nothing new is learned beyond AA4's:
- e, about 10³ parameters, now with the content code as input;
- m adds prosody through the existing generative map;
- ρ̂ is a running variance.

The cost is under $1.

**M1.** About 15 + 4K + 4 floats per partner (K = 6 gives about 45), about 60 flops per bid, plus one variance per day. This is negligible.

**Item 10: what it cannot express.** AA4's list stands:
- one scalar per bid;
- single-act harm;
- agency;
- harm delayed past 30 s.

These are added:
- **Coercive control** that calms her in the moment while isolating her over weeks (CAA1 AA4-8). It is the main real-world case that is invisible here; `notharm.slow_lane` is its only route.
- **Harm on one topic** by an opened partner never closes Ω. It becomes a sore spot (by design).
- **Slow harm that raises her variance when he is away** is partly normalised by (12).
- **Her harm to him, and mutual escalation** (CAA1 AA4-6).
- **A honeymoon versus a real repair**: only time without alarms tells them apart.
- **No acute warmth from a stranger before the read** unless `notharm.provisional` is set.

**Go/no-go checks.** AA4's 1–7 stand, with these changes:
1. need-blindness is now tested across **all** needs' deficits, not only D;
2. §6 is reported at 0.5×, 1× and 2× the measured relief noise (CAA2 AA4-5). That was not run here; hours scale roughly with noise²;
3. the lever test includes shuffled release times (§2);
4. **scale check:** on her own logged sessions, the detectors' false-alarm rate in her high-variance days must be within 2× of her ordinary days;
5. **routing check:** per-bin topic events must predict next-session per-bin hurtful endings (AA3's h̄_j(y)) better than the pooled rate.

**Published data.** As AA4: none contains a harmful partner and the agent's own σ̃, so the harm side stays untested until a candidate is built.

## 9. Operator switches (no defaults)

- **New:** `notharm.strict` (§6).
- **Unchanged:** `hostile.binds`, `notharm.delta`, `notharm.mirror_cap`, `notharm.repair_bar` (strict only), `notharm.tail`, `notharm.slow_lane`, `notharm.provisional`, `gate.harm_route`, `gate.bid_slot_delay`.
- **Fixed constants, stated, not switches:** E_max = 150 contact-h, ρ = 1, the scale clip [1, 2], and the ageing constant of 360 contact-h.
