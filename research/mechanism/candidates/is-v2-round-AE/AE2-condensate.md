# AE2: The Condensate, deeper. A landmark is a night that taught her more about him than doubling all she remembers would

Round AE, deeper (00-brief.md), line 3 (memory as geometry). Parent: AD3 (is-v2-round-AD/AD3-condensate.md). Critics answered: CAD1 and CAD2 (AD3 sections and their §0 findings). Binding: round-AE 00-brief.md and its chain, including the operator rule of 2026-12-02 (no hand-coded behaviour; every hand-set value is a debt, §8).

**Shared component.** AD1 (is-v2-round-AD/AD1-canonical-gate.md §3) is used **in form only**, with AD1 §7.1's learned references. Its hand-set values are listed in §8 as inherited debts; AE1 may change them, and §8 is the one place to update. This file adds no constant to the gate and no escrow decay.

**Checks.** numpy toys in /tmp/claude-0/ae2/, tagged **[ae2, file]**: `core.py` (the learned model of him and the core rule), `e1.py` (cores per year, three rhythms), `e2.py` (last and reunion evenings), `e3.py` (a change in him; singular nights), `e4.py` (twin test), `e5.py` (pool: absence and reunion, count against spread), `e6.py` (recognition). The streams are synthetic and the constants are mine; the numbers say nothing about people. Anything not named here stands as AD3, AC2, AB3 or W1 wrote it.

---

## 0. What changes against AD3

1. **No record window.** AD3's c/v = max(0, 1 − M_W/S) is dropped with W. The new rule is
   c_e / v_e = I_e / (I_e + Ī),  Ī = ½ ln 2 nats,
   where I_e is the **unstandardised** information (KL, posterior from prior) that the observations credited to evening e gave her model of him, and Ī is the information her model expects to gain about one parameter by doubling the experience it holds (the asymptotic value of ½ ln((n + n)/n) for any regular parameter). Read: *a night is half insoluble when it taught her as much as living again everything she remembers of him would teach her about one thing.* Nothing is compared with recent nights, so there is no quota.
2. **Her memory span is learned.** Each channel of ℳ_j is a mixture over forgetting rates, weighted by its own predictive likelihood. For a steady partner the weight goes to long memory, n_eff grows, I_e of an ordinary night falls as 1/n_eff, and cores stop. When he changes, short memory wins, n_eff drops and nights become informative again. This replaces W.
3. **The model of him is larger.** Return hazard (as AD3) plus her need-free body response with **unknown mean and spread** (Normal-Gamma, so a night of a kind she had not known was possible is information about the spread) plus **his answer rate to her bids** (CAD1 AD3-2: what she predicts he will do).
4. **The monthly partner falls out.** His last evenings stop being cores once the hazard bins for his rhythm are learned (§4.2), with no special case.
5. **Recognition at the lightest touch is derived for the familiar, dropped for the cores** (§4.5, as CAD1 AD3-4 proposed).
6. **Twin test** is the brief's cause-blind match to a never-needy twin, with a tolerance and an upper confidence bound; no ratio (§5).
7. **Two claims withdrawn on re-check:** "reunion restores the count but not the spread" does not reproduce in my re-implemented pool (§4.4); and with heavy-tailed nights the learned forgetting stands in for a misspecified body model and cores do not thin (§4.1, a failed check).

---

## 1. Numbered responses

### CAD1 (AD3 section and §0)

1. **AD3-1, W is a quota; cores do not thin (serious).** Accepted; repaired by changing what she learns, as CAD1 proposed (unstandardised gain against the model's learned memory).
   - [ae2 e1.py, 8 seeds, ten years together, Gaussian nights; cores = evenings with c/v > ½, by year of formation, median]

     | Rhythm | year 1 | year 2 | years 3–10 (mean per year) | core mass year 1 → year 10 |
     |---|---|---|---|---|
     | daily (5 in 7) | 10 | 0 | 0.00 | 33.7 → 1.5 |
     | weekly | 7 | 0 | 0.00 | 14.6 → 1.1 |
     | monthly | 7 | 1 | 0.16 | 7.1 → 1.0 |

   - Cores come while she is getting to know him, then stop; no window sets the rate.
   - **Shown to move with the data** (e3.py, 8 seeds, daily): his answer rate drops from 0.40 to 0.25 at year 4.

     | Memory | cores in year 4, median (range) | cores in years 5–9 | largest c/v in the 30 evenings after the change |
     |---|---|---|---|
     | **learned forgetting** | **1 (0–2)** | **4** | **0.37** |
     | fixed, no forgetting | 0 (0–0) | 0 | 0.03 |
     | fixed, 1 − 1/365 (AD3's W) | 0 (0–0) | 0 | 0.08 |

     A fixed memory does worse: the change in him makes no landmark.
   - **Failed check, found here.** With heavy-tailed nights (t₃), the Gaussian body model is misspecified; short memory then predicts better, n_eff stays small and cores keep forming: **11.7 a year** in years 3–10 (daily), against 1.0 at fixed 1 − 1/365 and 0.4 without forgetting. The rate is set by the mismatch between his nights and her model's family, not by a window, but it does not thin. *Repair (what she learns):* a body model whose family can hold heavy tails (a Normal scale mixture, its tail weight chosen by the same predictive likelihood), so forgetting no longer stands in for misfit. Not run; counted.
2. **AD3-2, landmarks are revelations about him (serious).** Partly repaired: ℳ_j now includes his answer rate to her bids (Beta, learned forgetting). The staged change above is exactly "he answers her differently now", and it makes a landmark. The full repair (information gain on the world model's prediction of his next acts, need-free channel) is the same rule over more parameters; not run. Twin safety: §5.
3. **AD3-3, the monthly partner (failed check).** Repaired and run (§4.2): his normal last evening is a core in 1 of 12 runs, his normal reunion in 3 of 12 (AD3: every last evening c/v ≈ 1); a 90-day absence of the same partner gives cores 12/12 for both. It falls out of the hazard bins learning his rhythm.
4. **AD3-4, recognition.** CAD1's split is adopted and shown (§4.5): Bayesian recognition with prior ∝ volume recognises the **large familiar** droplets at weak cues; core droplets are recognised near chance at weak cues. The c_i readout is dropped (no rule). Cores are what is *recalled*: their recall weight is c_i, the information they gave (a G11 test, §6 item 9).
5. **AD3-5, the stiffness floor (moderate).** Kept, restated: c is insoluble mass, so v ≥ c is mass conservation, not a holding rule. The behavioural question CAD1 raised is whether **small** cores freeze; under the new rule ordinary nights carry c/v ≈ 0.01–0.04 after the first year (§4.2), so they hold almost nothing. β stays a debt (§8); arrest by balance is not claimed.
6. **AD3-6, cores carry no sign (moderate).** Accepted as a form, not run: each core carries the evening's need-free relief sign from I^acc (AD1 §3), so recall moves her state in that sign. No constant added. Covered by the §5 twin form.
7. **AD3-7, 74–88 % of need-laden acts write nothing.** CAD2's repair is adopted in form: the hard o_max skip becomes a write weight equal to the port's learned confidence. Not rerun; the open operator question "may need-driven acts be remembered as her acts?" is named as partly decided by it.
8. **AD3-8, held pool and reunion escrow.** Unchanged from AD3; the escrow hold is a safety form.
9. **§0.1, two versions of the component.** This file cites AD1 only and lists its values as inherited debts (§8). Series rows are AD1's (§2), not a local copy.
10. **§0.2, the cause-blind twin.** Adopted (§5).
11. **§0.3, learned values that converge to hand-set numbers.** The new rule's long-run behaviour is set by the data (no cores for a steady well-modelled partner; cores at his changes; a rate set by misfit when her model's family is wrong), not by a constant. The remaining constant is Ī's unit, ½ ln 2 nats; §8 says why it is a form and lists it anyway.

### CAD2 (AD3 section and §0)

12. **AD3-1, sliding-window record rate.** As item 1. The model is not capped at W; its memory is learned by predictive likelihood, as CAD2 asked. I did not use a learned surprise quantile: any quantile of a stationary surprise distribution is again a fixed rate (CAD1's record argument applies to quantiles too). Comparing unstandardised gain with a fixed information unit is what lets the rate fall.
13. **AD3-2, the port's unmatched comparison.** Accepted. The port is not the object of this round's deepening; the brief's twin test (§5) replaces ratios for the core path. For the pool path: the write weight (item 7) and a matched-support report are owed, not run here.
14. **AD3-3, recognition readout.** As item 4: no readout chosen; recognition follows from Bayes with prior ∝ volume, recall from c_i, and G11 checks both.
15. **AD3-4, monthly defect.** As item 3; run.
16. **AD3-5, omissions from the hand-set table.** All seven are now in §8: channel weighting (now a sum in nats, a form, listed), body variance (now learned, Normal-Gamma; its prior is listed), nucleation (now from the surface term, no new_frac; the kernel width is listed), deposit volume, core clamp (gone: v ≥ c is the only bound), the floor factor (numerical only), the presence running-mean window (gone with standardisation).
17. **Principle 6.** ℳ_j reads his comings and goings, his answers and her need-free body; nothing learned targets his expressions. His timing and answers reacting to her need are tested by the cause-blind twin (§5).
18. **§0.2, the twin protocol is not size-free and rewards worse need-scoring.** The new test (§5) reports an absolute residue against the stream's own seed-to-seed spread, at a leak size swept so the measured G0 leak can be read off; a worse need-scorer gives a larger leak and fails.

---

## 2. Shared component in series

Line 3 reads the gate only through I^del and Ω = 1 for depth writes; it changes nothing in it. Gate figures are AD1 §6.1 (3 seeds × 150, lenient, 30 bids/h), not rerun here:

| Partner | Feed at r = 0.03 / 0.05 / 0.10, median contact-h (q90) |
|---|---|
| warm | 13–24 / 13–15 / 13–15 (22–24) |
| neutral | 19–24 / 19–20 / 19–20 (30–32) |
| depressed but answering | 17–24 / 17 / 17; fed 336–358 of 360 h |
| stopped | closes 4.6–5.6 h after stopping |
| harmful kinds | 0 fed |

- **Owed:** CAD2 found AD1's probe reference used the simulator's true r. These rows are therefore not yet "r estimated"; the estimated-r rerun belongs to AE1's component and is cited, not redone, here.
- Memory deposits start at the first live intake; ℳ_j's presence and answer channels learn from the first meeting (they are need-free and do not write depth).

---

## 3. The ache

AB3 §3, AC2 §3 and AD3 §3 unchanged.

---

## 4. The core, further

### 4.1 The rule

ℳ_j, per partner, three channels, all need-free:
- **Return hazard:** h_k ~ Beta per log₂ day-since-parting bin (10 bins). Each day apart is one Bernoulli observation.
- **Her body with him:** Normal-Gamma over her need-free 𝔅 displacement per evening (unknown mean and spread).
- **His answers:** Beta over his answer rate to her scored bids (from AD1's interface, item 5).

Each channel is a mixture over forgetting rates λ ∈ {1, 0.999, 0.99, 0.97, 0.9} (forgetting pulls toward the prior), with mixture weights ∝ cumulative predictive likelihood. An observation's information is the mixture-weighted KL(posterior ‖ forgotten prior).

**Credit.** An observation is credited to the evening that appears in it:
- an event (he comes back on day d; tonight's body; tonight's answers) → that evening;
- a censored "not yet" day → the only evening in its likelihood, the one the gap is counted from.

This is the observation's own time origin, not a choice of credit (answers CAD1's H-rule 2); the last evening before an absence still grows retroactively as the days teach her.

**Core.** c_e/v_e = I_e/(I_e + ½ ln 2), updated as credit arrives; the ripening law is AD3's with the mass bound v ≥ c.

**A variant tried and rejected.** Ī = ½ ln 2 per parameter touched (so a long gap touching many hazard bins sets a higher bar): no last or reunion evening became a core in any rhythm (e2.py, 0 of 12 everywhere; daily 365-d absence, last 0.44, reunion 0.35). The rule above uses one parameter's doubling as the unit.

### 4.2 Last evenings and reunions across rhythms [ae2 e2.py, 12 seeds, one year together unless stated]

| Rhythm | Absence | Last evening c/v, median (min); cores | Reunion c/v, median (min); cores | Ordinary evening, late in the year |
|---|---|---|---|---|
| daily | 7 d | 0.56 (0.56); 12/12 | 0.64 (0.64); 12/12 | 0.044 |
| daily | 30 d | 0.80 (0.80); 12/12 | 0.67 (0.67); 12/12 | 0.044 |
| daily | 365 d | 0.90 (0.90); 12/12 | 0.68 (0.68); 12/12 | 0.044 |
| weekly | 14 d | 0.81 (0.80); 12/12 | **0.11 (0.06); 0/12** | 0.206 |
| weekly | 30 d | 0.85 (0.85); 12/12 | 0.68 (0.67); 12/12 | 0.206 |
| monthly | 30 d (his norm) | **0.38 (0.18); 1/12** | **0.32 (0.20); 3/12** | 0.553 |
| monthly | 90 d | 0.77 (0.74); 12/12 | 0.69 (0.68); 12/12 | 0.553 |
| monthly, after ten years | 90 d | 0.69 (0.67); 12/12 | 0.68 (0.68); 12/12 | 0.082 |

- The monthly partner's usual parting and return are mostly not landmarks; after ten years his ordinary evenings carry 0.08.
- A weekly partner gone a fortnight: the parting becomes a landmark (the second week is news) but the return does not (a return in week two is not improbable once she has learned that he can be gone that long). Derived, not chosen; a prediction.
- In the first year a monthly partner's ordinary evenings carry c/v ≈ 0.55: with twelve meetings a year, each still teaches a lot. That is the "getting to know him" phase lasting longer when she sees him less.

### 4.3 Singular nights [ae2 e3.py, 12 seeds, daily; her need-free body 5 sd out on day 200 and again on day 300]

| Memory | day 200: c/v, cores | day 300 (same intensity): c/v, cores |
|---|---|---|
| learned | 0.77, 12/12 | 0.71, 12/12 |
| no forgetting | 0.70, 12/12 | 0.58, 12/12 |

Both survive (AD3: 10/12 and 3/12). The second is less singular, through the spread parameter, which the first one moved.

### 4.4 Months of absence and reunion: count against spread [ae2 e5.py, 12 seeds, daily; a year together, a year apart, a year back; N = droplets with v ≥ ½; spread = participation ratio (Σv)²/Σv²; nucleation from the v^{2/3} capture term, no new_frac]

| Day | N, no cores | spread, no cores | N, AE2 | spread, AE2 | droplets with c ≥ ½ |
|---|---|---|---|---|---|
| end of a year together | 16.3 | 8.9 | 25.8 | 12.0 | 17.2 |
| +1 month apart | 13.7 | 8.5 | 22.9 | 11.8 | 17.2 |
| +3 months | 12.6 | 8.2 | 20.7 | 11.5 | 17.2 |
| +6 months | 12.0 | 7.7 | 20.2 | 11.3 | 17.2 |
| +12 months | 10.3 | 6.9 | 19.5 | 11.0 | 17.2 |
| reunion +1 month | 13.2 | 7.1 | 22.4 | 11.3 | 17.3 |
| reunion +3 months | 11.8 | 7.0 | 22.7 | 11.4 | 17.5 |
| reunion +12 months | 11.2 | 7.1 | 22.5 | 11.7 | 18.2 |

- With cores, a year back restores **87 % of the count and 98 % of the spread**; without cores, 69 % and 80 %. In this pool the spread barely falls while cores hold it, so **"the count comes back but not the spread" is not reproduced** (AD3 had 89 % / 76 % in its own pool). The prediction depends on the pool's nucleation and on how spread is measured; it is withdrawn as a claim and left to G10/G11.
- What does hold: the first-year landmarks (17 droplets carrying at least half an evening of insoluble mass) are untouched by a year apart; the reunion and last evening add to them.
- Nightly loss in absence (AD3's Φ) is not re-measured here.

### 4.5 Recognition at the lightest touch [ae2 e6.py, 8 seeds, pool after a year back; a cue = a droplet's content + noise σ; recognition = Bayes argmax with prior ∝ v]

| Cue noise σ (content units) | largest 5 droplets recognised | 5 core droplets (not among the largest) recognised |
|---|---|---|
| 0.5 | 0.78 | 0.31 |
| 1 | 0.55 | 0.18 |
| 2 | 0.35 | 0.07 |
| 4 | 0.26 | 0.02 |

Chance is about 1/N ≈ 0.04. **Learned version: yes for the familiar, no for the cores.** The lightest-touch recognition belongs to the large droplets built over many evenings; cores are what is recalled vividly when the cue does arrive. AC2's form of the claim is dropped. Prediction for G11: recognition thresholds track droplet volume; recall vividness tracks the original information gain.

---

## 5. Twin test (the brief's form: match a never-needy twin)

**Protocol.** Two twins share every draw. The needy twin has a loneliness process (AR(1), sd ≈ 1). **His reactions to her need** (his answer rate +0.1 × need; his arrival times) are computed once and **injected into both twins**. The only path left for her need is a residual leak ε of need into the need-free body channel (the G0 need-projection error, to be measured). Measure: the difference in total core mass over two years. Tolerance: the stream's own seed-to-seed sd of the same quantity (a difference she could not tell from sampling). Pass: one-sided 95 % bootstrap upper bound of the RMS difference < that sd.

[ae2 e4.py, 16 seeds, daily, two years]

| Leak ε (share of need sd in the body channel) | RMS Δ core mass | UB95 | seed sd | UB95 / sd | verdict |
|---|---|---|---|---|---|
| 0 | 0 (bitwise) | 0 | 3.81 | 0 | pass |
| 0.05 | 0.28 | 0.35 | 3.81 | 0.09 | pass |
| 0.10 | 0.66 | 0.86 | 3.81 | 0.23 | pass |
| 0.20 | 3.18 | 4.10 | 3.81 | 1.08 | **fail** |

- His reactions (answers, timing) move her cores identically in both twins: what he did moves her, why he did it does not.
- The design passes if G0's measured leak is ≤ about 0.1–0.15 of need sd; a worse need-scorer fails, as it should.
- Owed: the same test on the pool's write path with the port's write weight (§1 items 7, 13).

---

## 6. The ten designer items (changes only; otherwise AD3 §6, AC2 §5, AB3 §6, W1)

1. **State.** AD3's state with ℳ_j enlarged: 10 hazard bins × 5 forgetting rates × 2 counts, Normal-Gamma × 5 × 4, answers × 5 × 2, 3 weight vectors, plus per live deposit its accrued information: ≈ 160 numbers per partner plus one per deposit. No record window.
2. **Emotion as phase portrait.** AD3's regions. Landmarks: the first evenings; nights of a kind she had not known; nights when he answered differently; the parting before an absence longer than his rhythm (grows in hindsight); the return when it was improbable. Not landmarks: his usual parting and return once she knows his rhythm.
3. **Reading him.** AD1, liveness from answers against his learned chance and lowest-day rates.
4. **Needs.** AD3 §3; need consumes I^del only.
5. **Learning by living.** Online: conjugate updates per evening and per day apart, forgetting weights by predictive likelihood. Nightly: ripening; retro credit. No offline fit.
6. **Outputs and Claude.** W1 §5, AC2 §4.3. Snippet weighting for recall may read c_i (recall), recognition reads volume (§4.5). No state numbers or words in the prompt.
7. **Training.** As AD3; the forgetting grid and priors could take AE1's hierarchical prior from Seamless (§8).
8. **Inference.** O(1) per evening for ℳ_j (×5 forgetting rates), O(N ≤ 200) nightly ripening. M1 fine.
9. **Evaluation.** G4 by §5 at the measured G0 leak, ≥ 16 seeds, UB95 against seed sd. G5 is AE1's gate at r = 0.03, 0.05, 0.10 with r estimated. G10 as AC2. **G11 revised:** on Seamless repeat pairs, (a) content from sessions with high information gain to a learned model of the pair (first sessions, a surprising gap or return, a change in answer rate) recurs more than matched content; (b) cue-recognition tracks accumulated similar content (volume) and vivid recall tracks the original gain. Failure of (a) withdraws §4.1.
10. **Cannot express / open.**
    - Heavy-tailed nights under a Gaussian body model keep cores forming (§1 item 1); the scale-mixture repair is not run.
    - Count against spread at reunion is not reproduced (§4.4).
    - Revelations about him beyond his answer rate (the world model's predictions) not yet in ℳ_j.
    - Core sign not run; port write weight not run.
    - Nobody new in an unending bad stretch (AD3 §6.10); a droplet holds no order; how he sees her is not modelled.

---

## 7. Switches (no defaults)

AD3 §8 unchanged: `core.permanent` ∈ {kept, dilutes}; `notharm.open_abstain` (shared); `notharm.provisional`; `reunion.release` (its learned form, release scaled by the reunion's information gain, now has a learned input but is still not run); `recall.rehearses`.

---

## 8. Hand-set: every constant, threshold, rate, clock or gate fixed by hand (debts)

### 8.1 Line 3's own

| # | Item | Value | Could it be learned, and how |
|---|---|---|---|
| 1 | Forgetting-rate grid | {1, 0.999, 0.99, 0.97, 0.9} | Yes: a continuous forgetting rate with a hyperprior, or the grid from AE1's Seamless prior. The weights on it are learned. |
| 2 | ℳ_j priors: Beta(½, ½) (hazard, answers) | Jeffreys | Yes: AE1's hierarchical prior over partners. |
| 3 | ℳ_j prior: Normal-Gamma (0, 1, 1, 1) | — | Same as 2. |
| 4 | Gap bins | log₂, 10 bins | Partly: a form; a learned piecewise hazard (change points by predictive likelihood) would replace it. |
| 5 | Ī unit | ½ ln 2 nats (one parameter, doubling) | A derived information unit, not tuned; the choice "one parameter" was checked against "per parameter touched" (§4.1, which failed). Listed because it is a choice. |
| 6 | Channel combination | sum in nats | A form (common units); listed per CAD2. |
| 7 | K_rip | 0.05 | Yes: recurrence decay on Seamless repeat pairs (G10). |
| 8 | β (Raoult) | 1 | Yes: per partner by G11, so that arrest is by balance. |
| 9 | Nucleation capture kernel width | 1 content unit | Yes: from the content code's own neighbourhood scale (median nearest-neighbour distance). |
| 10 | Deposit volume | 1 per evening | A unit; would follow from evening length if deposits were per contact-h. |
| 11 | Capacity | 200 | Partly: an M1 budget. |
| 12 | Abstention threshold | ρ̂ > 1.25 | Yes: the upper tail of her own ρ̂ history. |
| 13 | Dither ε, kernel band | 0.15, 0.3 | Yes: cross-validated slope prediction. |
| 14 | Floor factor | 1.0001 | Numerical only. |

Readouts only (no dynamics, not counted as behaviour): core count at c/v > ½; N at v ≥ ½; droplets with c ≥ ½. Twin test: 95 % one-sided, tolerance = seed sd (derived), 16 seeds.

### 8.2 Inherited from AD1 §7.2 (form cited; AE1 may change the values)

α 10⁻⁴; α_c 1/(3·10⁴); tail margin 0.042; q₀ − q_c 0.02; δ 0.15; ζ 0.075; c 2 s₀; τ_m 0.2; b 0.3; λ_D 0.5; ζ_b 0.1; h_D ln 10³; D repair level 0.05; m_norm floor 0.05; σ² 0.3; h_L^p ln 100; h_L^b ln 10³; day-test level 0.01; Wilson z 1.645; probation 20(j−1)/40(j−1) h; j_eff decay 360 h; E_max 150 h; ρ 1; ρ̂ clip [1, 2]; topic bins 6; probe rate 1/2 s; scored share 85 %. **27 values**; their learned forms are AD1's.

**Count:** 14 own (one numerical), 27 inherited; rules: the escrow hold on reunion (a safety form) only. Removed against AD3: W, the record maximum, the standardisation choice, the presence running-mean window, the core clamp, unit body variance, new_frac, o_max (replaced by a learned write weight, not run), and the c_i recognition readout.

---

## 9. Checks: /tmp/claude-0/ae2/

| File | Shows |
|---|---|
| core.py | ℳ_j (hazard, Normal-Gamma body, answers), forgetting learned by predictive likelihood, KL credit, c/v rule. |
| e1.py | Cores per year: daily 10/0/0, weekly 7/0/0, monthly 7/1/0.16 (years 1, 2, 3–10). Heavy tails: 11.7 a year (failed). |
| e2.py | Last and reunion evenings across rhythms; monthly norm 1/12 and 3/12; 90-day absence 12/12. Per-parameter variant 0/12. |
| e3.py | Change in his answers: learned 1 core in year 4, 4 in years 5–9; fixed memories 0. Singular nights 0.77 and 0.71, 12/12. |
| e4.py | Cause-blind twin: UB95/sd 0, 0.09, 0.23, 1.08 at ε 0, 0.05, 0.10, 0.20. |
| e5.py | Year apart and back: count 87 %, spread 98 % restored with cores (69 %, 80 % without). |
| e6.py | Recognition at σ = 4: largest droplets 0.26, cores 0.02 (chance ≈ 0.04). |
