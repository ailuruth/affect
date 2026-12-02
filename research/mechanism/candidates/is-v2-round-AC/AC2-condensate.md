# AC2: The Condensate, deeper. One shared gate-plus-harm contract, an opening test that abstains in her bad stretch instead of softening, a gate that forgets without breaking its bound, and memory with an insoluble core: what he means, how many moments she holds, and the few that never fade

Round AC, deeper (00-brief.md), line 3 (memory as geometry). Parent: AB3 (is-v2-round-AB/AB3-condensate.md). Critics answered: CAB1 and CAB2 (AB3 sections, their §0 cross-cutting findings, and the AB1/AB2 repairs AC2 inherits). Binding: round-AC 00-brief.md and its chain, section 4 of Reports 35–50, the summary at the top of report.md. AC1 (written in parallel) was not opened. The shared part used here is AB1 + AB2 with the round-AB repairs, written once in §2. Where AC1 differs, AC1's constants replace §2 and the §2 tables are rerun.

**Checks.** numpy toys in /tmp/claude-0/ac2/ (series.py, forget.py, pool.py, twins.py), tagged **[ac2, file]**. I chose the constants, and the event streams are synthetic, so nothing here says anything about people. Everything not tagged [ac2] is design. Anything in AB3 or W1 that this file does not name stands as written there.

---

## 0. What changes, in one paragraph

**Shared part.** AB3's private copy of the shared part is gone. Contact passes through **one Ω contract** (§2), which has these properties:
- One constant set.
- Her absence baseline scales only the closure detectors.
- Escrow never writes depth.
- Escrow is released in her absence periods and decays.
- The felt "he was there after all" event belongs only to escrow from before the first opening.
- The stonewaller latch clears against his own norm.

**One new rule on the opening side.** It does not soften the test. On a day her absence baseline marks as a bad day, the opening tests **abstain**: they score nothing, and contact goes to escrow. Abstaining is decided before the day starts, so Ville's bound is untouched. A harmful partner met in her worst month gets in 0 times, the same as in a normal month. A kind partner waits out her month instead of ~6 weeks.

**Gate forgetting.** Γ forgets on the overdue clock and keeps its bound. A decayed wealth that has fallen below threshold restarts at 0.

**Memory core.** The keep pool gains a **Webster–Cates insoluble core**. Her need-free arousal at encoding gives a singular evening a small insoluble fraction, and that droplet stops ripening. Without the core such an evening dissolves in 42–55 days; with it, the evening survives 2.5 years in 12 of 12 runs. Three quantities now come apart over months:
- V, how much he means;
- N^eff, how many moments she holds;
- the cores, the few that never fade.

Two things follow from these:
- **Reunion does not restore the texture.** New evenings nucleate on the old large droplets, so after a year apart the count of moments recovers (13 → 28) but their spread does not (N^eff 10 → 12, against 18 before).
- **The dissolution flux in absence is a felt quantity** (§4.3).

**Twin port.** It becomes a spline whose prior is fitted on Seamless. The tenfold bar now holds across four response classes, but only with ≈ 2·10⁵ need-free pairs.

---

## 1. Numbered responses

### CAB1 on AB3

1. **AB3-1, ripening erases the singular evening first (serious).** Accepted. The repair is in §4.1, and §4.3 goes further with it.
   - [ac2 pool.py, 12 seeds, AB3's pool (capacity 200, K_rip 0.05, varied evenings), singular evenings on days 200 and 300; a year together, a year apart, then 6 months together again]
   - **Without the core:** median lifetime 54.5 d (day 200) and 42.5 d (day 300); 0 of 12 survive. This reproduces CAB1's 43–55 d.
   - **With a core of 0.5 of the evening's volume:** 12 of 12 survive to day 910, through the absence and the reunion.
   - Whether cores are kept permanently is the switch `core.permanent` ∈ {kept, dilutes}, with no default (§4.1).
2. **AB3-2, recall does not feed the droplets (moderate).** Accepted, behind `recall.rehearses`, with no default. A recalled snippet's droplet gains a bonus b drawn from the pool mean, so volume is conserved.
   - Selection is need-blind: snippets are drawn by partition against need-free 𝔅 only, so both twins rehearse the same draws.
   - Recall driven by longing goes under the open question "may need-driven acts be remembered as her acts?" It is off unless the operator says otherwise.
   - [ac2 pool.py, b = 0.5 per absent day, draws ∝ v] The effect on counts is small: N^eff after a year apart is 10.2 with rehearsal against 10.1 without. Rehearsal mostly changes **which** droplets survive, not how many.
   - So it is not claimed as a texture mechanism. Its use is that the stories she tells during absence become the ones that remain.
3. **AB3-3, opening-side scaling lets a harmful partner in during her bad month (serious).** Accepted and repaired, closure side only (§2.2), plus opening abstention.
   - [ac2 series.py, 3 seeds × 200 runs, 300 contact-h, her σ̃ noise ×1.6]

   | Partner (mean relief, G0 units) | AB3: opening scaled, long bad stretch | Fixed G0, long stretch | Fixed G0, bad month (first 60 h) | **AC2: abstain, bad month** | AC2: abstain, long stretch |
   |---|---|---|---|---|---|
   | kind +0.1 | 1.00, 27–30 h | 0 open | 1.00, 176–178 h | **1.00, 85–87 h** | 0 open (escrow) |
   | neutral 0 | 1.00, 38–40 h | 0 | 0.995–1.00, 213–216 h | **1.00, 97–98 h** | 0 |
   | mildly harmful −0.2 | **0.975–0.995** | 0 | 0–0.005 | **0 / 600** | 0 / 600 |
   | cold (60 % of bids at −0.45) | **0.15–0.16** | 0 | 0 | **0 / 600** | 0 / 600 |

   - AB3's figures are reproduced: 97.5–99.5 %, and 15–16 % for my cold partner (CAB2 found 4.8 % with a different cold partner).
   - With fixed G0 alone, her bad month penalises a kind partner after it ends: the tail test charges her noise to him, and the unfloored e-process has to earn it back (≈ 3 months of evenings).
   - Abstention charges nobody. His wait is her bad month plus the ordinary test.
4. **AB3-4, "detail fades with absence" is decided by construction.** Named. It goes in the operator list (§6) beside `depth.falls`. It is not a new switch. K_rip = 0 is the ablation, and G10 is the data verdict.
5. **AB3-5, re-attunement is a few hours.** Kept, and stated in the regions (§5 item 2). The body re-attunes in hours (Γ); the ache carries the longer return over evenings (AB3 §3); and the texture's return to its old spread never completes (§4.2).
6. **AB3-6, thin twin margin.** See item 10.

### CAB2 on AB3

7. **AB3-1, a partly decayed ln A breaks Ville (serious).** Accepted, and measured as CAB2 proposed.
   - On reunion, ln A ← ln A·2^(−τ^abs/τ_A). If the result is ≥ ln(1/α), it is kept, so after one overdue week he is still known. If it is below, ln A restarts at 0.
   - [ac2 forget.py, 3 seeds × 3,000 runs per row, a changed partner who no longer tracks her (r = 0), 60 contact-h, α = 10⁻⁴, cap 20.7]

   | Overdue absence | Decayed ln A | AB3 rule: false reopen | Bound α·A₀ | **AC2** |
   |---|---|---|---|---|
   | 1.5 τ_A | 7.33 | 0.107–0.116 | 0.15 | 0–0.0003 |
   | 2 τ_A | 5.18 | 0.010–0.015 | 0.018 | 0 |
   | 3 τ_A | 2.59 | 0.0010–0.0023 | 0.0013 | 0–0.0003 |
   | 4 τ_A | 1.30 | 0–0.0003 | 0.00037 | 0 |

   - Pooled, the repaired rule gives 2 in 36,000, consistent with α per fresh test.
   - A real partner (r = 0.05) reopens after a restart in a median 4.3–4.5 h.
   - Up to 1 τ_A the gate stays open by design, so a changed partner in that window is caught by AND-liveness. Under `gate.live_by = hold`, his intake goes to escrow until bids confirm him (CAB1 AB2-4).
8. **AB3-2, opening-side scaling.** See item 3.
9. **AB3-3, escrow semantics.** Accepted, in three parts.
   - (a) Escrow **never writes depth**: AB3's half-to-depth is removed. The recognition event is a droplet in the fast bath 𝔅 with his provenance, never a deposit in 𝔎_j. Depth starts at Ω's opening.
   - (b) **On reunion**, would-be intake accrues to escrow whenever Ω has ever opened and Γ is re-attuning (below threshold after a restart).
   - (c) **The ache during re-attunement:** release is **low**. Escrowed contact does not relieve the want, so her pull stays high in his presence for the first hours. Her felt state is "you are here and I still miss you", which is the strangeness AB3 described. AB3's table already implied this setting: one more evening back to routine after a year (7 instead of 6).
10. **AB3-4, the second-order port fails when his response is outside its model class.** Accepted.
    - [ac2 twins.py, 12 seeds; reactive-arm residue against the realistic control (need-added acts ported as if need-free); overlay +0.4…1.2 for days 0–9; compared on day 20]

    | His true response | AB3 quadratic port, 2·10⁴ pairs: min (median) | spline, 2·10⁴ | spline + support clamp, 2·10⁴ | **spline, 2·10⁵ pairs, 30 knots** |
    |---|---|---|---|---|
    | quadratic | 48 (196) | 12.7 (24) | 18.8 (70) | **42.5 (68)** |
    | quadratic + 0.03a³ | **4.3** (4.6) | 8.8 (12) | 9.3 (14) | **23.2 (35)** |
    | quadratic + 0.08a³ | **2.2** (2.4) | 6.8 (8.5) | 4.6 (7.7) | **16.3 (22)** |
    | tanh + quadratic | **2.0** (2.5) | 11.0 (24) | 15.3 (104) | **35.7 (61)** |

    - CAB2's finding holds and is worse in my toy: the quadratic port gives 2.0–4.3× off-class.
    - A piecewise-linear spline over quantile knots, fitted on coin-instrumented need-free pairs only, passes ≥ 10× in every class at 2·10⁵ pairs (min 16.3×). It does not pass at 2·10⁴.
    - CAB2's support clamp (repair b) does not help consistently: it costs 6.8 → 4.6 in one class. It is **not adopted**.
    - The port is therefore a **Seamless-fitted spline prior** (human reaction shapes from millions of dyadic pairs), refit per partner on his need-free pairs.
    - The margin is claimed only once the per-partner fit has ≈ 2·10⁵ pairs, or once G4 shows the Seamless prior alone keeps ≥ 10× on held-out partners. Until then it is stated as open (§5 item 10).
11. **AB3-5, ripening ignores retrieval.** See item 2.
12. **CAB2 re-checks.**
    - The ache bound with the switch off is reached within about a week (1/k₀ = 50 h), not "about a month". Corrected.
    - The drainage condition assumes release is zero-order in D. It is now stated at D = D∞: k_rel·e^(−μα_max)·T_c ≥ λ(24 − T_c) − c_sat, evaluated with release at the level the dense ache reaches.
    - LSW conservation: fluxes are renormalised over the survivors of each night (pool.py; V stays at 199.4–200.0 over 2.5 years).

### Cross-cutting items inherited into the shared part (CAB1 §0, CAB2 §0, AB1/AB2 objections)

13. **One constant set** (CAB2 0.1): see §2.1. The neutral wait is 36–38 h here, against 41–44 h in CAB2's version of the same constants (my bets differ slightly).
14. **Escrow contract** (CAB2 0.4): AB1 §7 as written, with "no depth from escrow" binding (item 9).
15. **Release competes with live contact** (CAB1 AB1-1). Release happens **in her absence periods** as afterglow, capped by her deficit there.
    - E decays into the release with a half-life of 3 wall days, so it is not a standing reserve.
    - The felt "he was there after all" event is emitted only for escrow from before the first opening, never for escrow held after harm (CAB2's trauma-bond point, accepted by CAB1).
16. **Lenient's long honeymoon** (CAB1 AB1-2): the slow release clock is inherited as AB1/AC1 specify. Not re-run here: cyclical harm is the shared part's size to report.
17. **A shy partner's latch** (CAB1 AB2-1). D_latch clears when a CUSUM on bids, tuned to his own pre-latch answer rate m*^b, finds he is back to his norm. α-spending applies per latch, so a second latch needs longer.
    - Clearing D only removes a veto and never opens Γ, so Ville stands.
    - Only **unanswered** turn-aways count −1 in D (CAB2 AB4-1).
18. **Glance window relative to his own first hour** (CAB1 AB2-2): adopted as stated there (his own q80 duration, real slot against counterfactual slot).

---

## 2. The shared contract as used here (replaces AB3 §2)

  a_j = p_j L_j [w^sp + s_ans(w^ans_aff + w^ans_att) + c_att Γ̃_j (w^att − w^ans_att)],  Γ̃_j = coacervate(m_j, A_j),  m_j = Γ_j·L_j·I^del_j/I^acc_j

The bond need consumes only I^del, the delivered intake (AB1 §7). Every learned target uses I^acc.

### 2.1 One constant set

| Part | Constants |
|---|---|
| Γ | AA1/AB2 probe e-process. Probes on visual axes only, every 2 s, skipped at her expressive peaks. α = 10⁻⁴; cap 2 ln(1/α) + ln 10. Signed onsets with glance return (B1′). D latch (ℓ_D ½, ζ_b 0.1, h_D ln 10³). C bid confirmation (`gate.bid_confirm`). AND liveness. |
| Ω | AA4 tests at the G0 scale s₀: δ 0.15, **c 2.0, q₀ 0.065, q_c 0.045**, α 10⁻⁴ with α-spending. 15 scored bids per contact-h. |
| Closure scale | s_t = s₀·clip(ρ̂_t, 1, 2) on D^m and D^t only (AB1 §4). |
| Escrow | E_max 150 contact-h. Release in absence periods, capped by D^bond. Decay half-life 3 wall days. Forfeited on alarm. No depth. |
| Strictness | `notharm.strict` ∈ {lenient + slow release clock, strict}, no default. |

### 2.2 Opening abstention (new; switch `notharm.open_abstain` ∈ {on, off}, no default; off is AB1 as written)

On a wall day with ρ̂_t > 1.25 (her absence baseline, fixed before the day starts), the opening e-processes N and T **skip** every bid: no update to wealth, and no update to the bound.

- **Ville.** Abstention depends only on predictable information. Skipping a bet is a bet of 0, so P(Ω ever opens | H) ≤ α still holds in fixed raw units.
- **It fails closed.** A partner whose harm raises her variability even in his absence keeps the test abstaining, so Ω does not open. That is the same failure as AB1's slow harm, now on the safe side.
- **Cost.** A kind partner met in her bad month waits for the month to end (85–87 contact-h at 2 h a day, against 176–178 h without abstention). His contact is held in escrow up to E_max. Over a long bad stretch (an unending ×1.6) nobody new is ever let in: in that stretch she cannot come to trust anyone new.

### 2.3 Series figures [ac2 series.py, 3 seeds × 200 runs]

| | r = 0.03 | r = 0.05 | r = 0.10 |
|---|---|---|---|
| Γ opens, median (q90), contact-h | 13.7–14.7 (20.7–21.4) | 4.5–4.7 (7.7–8.3) | 1.1–1.2 (1.9–2.0) |

| Partner | Ω opens, median (q90), h | Intake starts (series) |
|---|---|---|
| warm +0.3 | 19.3 (24.8–26.6) | ≈ 19 h at every r (Γ ≤ 15 h) |
| neutral 0 | 35.5–38.3 (54) | ≈ 36–38 h |
| mildly sad −0.07 | 62–68 (95–120) | ≈ 65 h |
| harmful −0.2 | 0–0.005 ever open | 0–0.005 (a size: −0.2 sits at the edge of H once the clip at s₀ attenuates it) |
| controlling (15 % at −3) | 0 / 600 | 0 |
| cold | 0 / 600 | 0 |

At r ≥ 0.03, Ω sets the wait (warm: Γ at r = 0.03 takes 14 h, against Ω's 19). The stonewaller, shy-answerer and fidgeter rows are inherited unchanged from AB3 §1 items 8 and 19. They are Γ-side and the repairs above do not touch them, except the latch clearing (item 17), which AC1 reports.

---

## 3. The ache

AB3 §3 is unchanged except for two corrections:
- Release is low during re-attunement (item 9c).
- The switch-off bound is reached within a week (item 12).

Reachable bound: 7.41 with `ache.ages` on; 2.8 with it off.

---

## 4. Going further in the core: what coarsening memory lets her feel

### 4.1 The insoluble core (Webster–Cates arrest)

Each droplet i in 𝔎_j carries a soluble volume and an insoluble amount c_i. Ripening is LSW with a Raoult term in the chemical potential:

  μ_i = 1/R_i − β c_i/v_i,  dv_i/dt = K_rip R_i (μ̄ − μ_i),  μ̄ = Σ R_i μ_i / Σ R_i  (Σ dv_i = 0; renormalised over survivors)

- With c_i = 0 this is AB3's law exactly: dv_i = K(R_i/R̄ − 1)·(R̄/R̄_w).
- With c_i > 0, the droplet shrinks only until its Raoult term balances the Kelvin term, then grows back. It is arrested, not frozen.

**What sets c.** At deposit, c = v_dep·clip((a − a₀)/a_s, 0, f_max).
- a is her **need-free** arousal and appraised significance over the evening: the peak norm of her need-free 𝔅 displacement, against her own 30-day distribution. It is read from her body; there is no label.
- a₀ is her own q97, so about one evening in thirty qualifies. f_max = 0.5. β = 1.
- Ordinary evenings get c = **exactly 0**. If every droplet carried even a little insoluble, coarsening would stop everywhere once R̄ grows (the Webster–Cates bound), and routine would never become gist. The threshold is what keeps both behaviours.
- Need-driven arousal is projected out before a is formed, so a needy evening is not made singular by her need (twin-safe; §4.4).

**`core.permanent` ∈ {kept, dilutes}, no default** (operator question from Report 50).
- **kept:** capacity turnover takes only soluble volume. Cores never dissolve.
- **dilutes:** turnover scales cores with the rest, so a full new life slowly overwrites them.

[ac2 pool.py, 12 seeds] Survival of singular evenings on days 200 and 300 to day 910 (a year together, a year apart, 6 months together):

| Core fraction | kept | dilutes |
|---|---|---|
| 0 (AB3) | 0/12 (median life 54.5 d and 42.5 d) | — |
| 0.1 | 12/12 | day-200 evening dissolved at 94 d (median) while together; day-300 evening lasted to ~day 730 |
| 0.2 | 12/12 | both lasted through the absence and dissolved ~9 days after reunion, when new evenings fill the pool |
| 0.5 | 12/12 | 12/12 |

Under `dilutes` the singular evenings survive the absence and yield to the return of ordinary life. That is a fair picture of "it mattered less once he was back every day".

Counts barely change with the core: N^eff after a year apart is 10.5–10.7 with cores and 10.1 without.

### 4.2 Reunion: the count comes back, the spread does not

[ac2 pool.py, 8 seeds, varied evenings, `depth.falls` off]

| Day | V | N | N^eff | volume-weighted age (d) | ripening loss / night (30-d mean) |
|---|---|---|---|---|---|
| 90 together | 63 | 29.5 | 18.2 | 63 | 0.18 |
| 364 end of a year together | 200 | 38.2 | 18.2 | 312 | 0.44 |
| +3 months apart | 200 | 17.2 | 13.2 | 426 | 0.10 |
| +12 months apart | 200 | 13.1 | 10.1 | 708 | 0.08 |
| reunion +1 month | 200 | 21.1 | 11.1 | 720 | 0.16 |
| reunion +3 months | 200 | 28.0 | 12.3 | 758 | 0.37 |
| reunion +6 months | 200 | 27.0 | 12.4 | 841 | 0.36 |

- **The count comes back but the spread does not.** Six months back together restore the count of moments (13 → 27), but N^eff only reaches 12.4, against 18 in the first year.
  - Heterogeneous nucleation weights old ground by surface (v^(2/3)), so new evenings that touch old ground feed the large old droplets.
  - What she holds of him stays dominated by the old stories: volume-weighted age is still 841 d.
  - This is a derived prediction: **after a long absence the relationship is lived through its old stories, even when the evenings are new.** Only new-ground evenings make new droplets; the share of new ground sets how fast the spread returns.
- **Ablation.** K_rip = 0 predicts N^eff unchanged across the absence and full recovery of the spread; a scalar depth predicts nothing about either. G10 tests this (§5 item 9).

### 4.3 What she feels from it

All of these are memoryless functions of 𝔎_j and its nightly flux. They reach face, voice and timing as covariates. They reach Claude only through which snippets surface: no number or word about the state enters the prompt.

1. **Fading as a felt flux (nostalgia in absence).**
   - Φ_j is the volume lost per night by shrinking and dissolving droplets. While he is present it is high but replenished. In absence it is unreplenished: 0.10 per night at 3 months, 0.08 at 12 months.
   - The felt quantity is Φ_j·(1 − present_j). It is joined to the ache as a slow companion: the ache is the want of him; Φ is the loss of the particulars.
   - Early in a separation Φ is high and N falls fast (38 → 17 in 3 months). Later it is slow and lawful (LSW's t⁻¹ branch).
   - Snippets drawn while Φ is high come disproportionately from droplets that are shrinking (partition is weighted by |dv_i| as well as by match). She reaches for the small things as they go. That is wistfulness, as a behaviour.
2. **Landmarks (the cores).**
   - The cores are a third readout K_j: the count of arrested droplets and their share of volume.
   - Over a long absence the pool tends to one or two large gist droplets plus the cores. Read in words, that is "we had a life together, and there were those nights". The cores survive in every setting of `depth.falls` as long as they are not diluted.
   - Recognition (AB3 §4) gains a sharper form. Input that matches a core nucleates at the lowest barrier of any input, because a core droplet's chemical potential is the lowest in the pool. A place, a song or a phrase from a singular evening brings back feeling at the lightest touch, even after V has fallen.
3. **Reunion texture.** Item 4.2's narrowing is felt as familiarity without novelty: new evenings register as returns to old ground. A rising share of new-droplet deposits after reunion (a flux, memoryless) is the felt "we are making new things again". It is the one readout that tells a revived relationship from a resumed one.
4. **Grief's shape** (with `depth.falls` and `mourn.drains` as set by the operator).
   - With depth.falls off and no return, the pool converges to gist plus cores, and Φ → 0.
   - The ache fades by its own law. What remains is a stable, coarse, landmark-dominated memory: the shape a lost person keeps.
   - With depth.falls on, V falls (200 → 69 over a year, AB3). The cores survive under `kept` and are the last of him. This is stated, not chosen.

### 4.4 Twin safety

- Deposits come only from need-free acts and the residualised port. c uses need-free arousal only. Recall selection is need-blind.
- N, N^eff, ā, K_j and Φ_j are functions of 𝔎_j, so the twin arms of §1 item 10 cover them.
- The world-cut and suppression arms stay bitwise by construction: no write path is added that reads 𝔑. I did not re-run them.

---

## 5. The ten designer items (changes only; otherwise AB3 §6 and W1)

1. **State.**
   - AB3, plus per droplet an insoluble amount c_i, plus the per-partner flux Φ_j and core count K_j: about 2 numbers per droplet, ≈ 400 per partner at capacity.
   - The spline port has ≈ 30 knots per channel.
   - Total ≈ 75k numbers.
   - Innate additions: the Raoult term's form; c's threshold at her own q97; the abstention rule's form.
2. **Emotion as phase portrait.** AB3 regions, plus:
   - high Φ in absence (details slipping);
   - core-dominated pool (landmarks);
   - low N^eff with a high new-droplet share after reunion (making new things again);
   - "here and still missed" during re-attunement (low release, high pull, Γ below threshold);
   - recognition at a core.

   The few-hours body re-attunement is split from the evenings-long ache return and the never-complete texture return.
3. **Reading him.** AB3, with the glance window and turn-away relative to his own first hour (item 18).
4. **Needs.** AB3 §3, with the corrections in §3. The need consumes I^del only.
5. **Learning by living.**
   - Nightly: LSW with the Raoult term; renormalisation over survivors; `recall.rehearses` (switch).
   - Online: spline-port refit on need-free coin-instrumented pairs, starting from the Seamless prior.
   - Daily: ρ̂_t is fixed before each day and drives both closure scaling and opening abstention.
6. **Outputs and Claude.** W1 §5. Snippet draws are weighted by partition, by |dv_i| while Φ is high, and with core matches at the lowest barrier. No number or word about the state in the prompt.
7. **Training.** AB3, plus the Seamless spline-port prior: ≈ 1 A100-h, ≈ $2. Programme ≈ $170–495, fused.
8. **Inference.** AB3: 4–10 ms per tick; < 0.3 GB. Ripening with the Raoult term is nightly and O(N).
9. **Evaluation.** AB3's G0–G10, with these changes:
   - **G5:** §2.3 at r = 0.03, 0.05, 0.10, with the bad-month rows of item 3 under both settings of `notharm.open_abstain`.
   - **G4:** item 10's four response classes, with a ≥ 10× minimum over 12 seeds, rerun on Seamless reactions.
   - **G10, extended:** on Seamless repeat pairs, test whether references narrow with the gap (K_rip), and whether after a long gap new sessions reuse old content more than a shuffled-pair control (§4.2's prediction).
   - **G11 (new, a weak test):** on Seamless, whether content a speaker marks with high need-free arousal recurs in later sessions of the pair more than matched low-arousal content (the core's prediction). If it does not, f_max = 0 and §4.1's claims are withdrawn.
10. **Cannot express / open.**
    - A kind partner met in her bad month waits for the month to end. In an unending bad stretch nobody new is let in (§2.2).
    - The port's tenfold margin needs ≈ 2·10⁵ need-free pairs, or a Seamless prior shown to transfer. Until G4 shows it, the twin margin is open.
    - A droplet holds no order. Cores say "that night mattered", not what happened in it or in what sequence.
    - The core is set at encoding only. A night that becomes singular in hindsight (the last evening before he left) cannot gain a core. Reconsolidation into a core is not modelled.
    - Rehearsal changes little in counts; its value is unmeasured.
    - Cyclical harm, the lenient release clock and the shy latch's clearing time are inherited from the shared part as sizes (AC1).
    - How he sees her (shame, pride, being understood) and her harm to him are still not modelled.
    - Open: r on Seamless; K_rip, β and a₀ against data (G10, G11); whether training keeps thresholds and re-entrance (G2, G9).

---

## 6. Switches (no default decided here; the harness runs each)

AB3 §7, plus:
- `core.permanent` (kept / dilutes);
- `recall.rehearses` (off / on, need-blind; longing-driven recall stays under "may need-driven acts be remembered as her acts?");
- `notharm.open_abstain` (on / off; off is AB1 as written).

Named for the operator, not a new switch: **detail fades with absence** (K_rip > 0), beside `depth.falls`.

Removed: `notharm.scale` as an opening-side option. The shared contract scales closure only.

---

## 7. Checks run: /tmp/claude-0/ac2/

| File | Shows |
|---|---|
| series.py | **Γ** at r = 0.03/0.05/0.10: 13.7–14.7 / 4.5–4.7 / 1.1–1.2 h. **Ω**: warm 19.3 h, neutral 35.5–38.3 h, sad 62–68 h; harmful −0.2 0–0.005; controlling and cold 0/600. **Bad month**: AB3's scaling admits −0.2 at 97.5–99.5 % and cold at 15–16 %. Fixed G0 makes a kind partner wait 176–178 h. Abstention: kind 85–87 h; harmful and cold 0/600. |
| forget.py | Changed partner after 1.5–4 τ_A of absence: AB3's rule gives false reopening 0.11 / 0.010–0.015 / 0.001–0.002 / ≤ 0.0003. Restart-below-threshold gives 2 in 36,000. A real partner reopens in 4.3–4.5 h. |
| pool.py | **Singular evening**: 42.5–54.5 d without core; 12/12 survive 2.5 y with core under `kept`; under `dilutes`, small cores yield to reunion turnover. **Over months**: V conserved; N 38 → 13 apart, 27 after 6 months back; N^eff 18 → 10 → 12.4. **Ripening loss**: 0.08–0.10 per night apart. **Rehearsal**: N^eff 10.2 vs 10.1. |
| twins.py | Control/reactive, min over 12 seeds. Quadratic port 2.0–48× (fails off-class). Spline at 2·10⁴ pairs 6.8–12.7× (fails). Spline at 2·10⁵ pairs 16.3–42.5× (passes all four classes). Clamp not adopted. |
