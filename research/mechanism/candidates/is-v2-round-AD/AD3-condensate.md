# AD3: The Condensate, deeper. Cores that she learns: a night becomes a landmark when it changes her model of him

Round AD, deeper (00-brief.md), line 3 (memory as geometry). Parent: AC2 (is-v2-round-AC/AC2-condensate.md). Critics answered: CAC1 and CAC2 (AC2 sections and their §0 findings). Binding: round-AD 00-brief.md and its chain. Also binding: the operator rule the coordinator relayed during this round. It says no hand-coded behaviour: a failing scenario is repaired by changing what she learns, not by adding a special case. Every hand-set number is listed in §7 as a debt.

**Shared component.** AC1 (is-v2-round-AC/AC1-shared-gate.md) is canonical **in form**. Its constants are cited exactly as written there:
- chance-opening cap α = 10⁻⁴;
- 30 scored bids per contact-hour;
- the 250-h release clock;
- the shy latch cleared against his own norm.

CAC1's repair is included: liveness reads his answers only. This file uses no escrow decay of its own. AD1 was not opened. If AD1 changes a constant, §7 is the one place to update.

**Checks.** numpy toys in /tmp/claude-0/ad3/, tagged **[ad3, file]**:
- `sg.py`: CAC1's sgc.py, which is AC1's component with answers-only liveness;
- `series.py`;
- `lcore.py`, `run1.py` and `run2.py`: the learned cores;
- the twin port was run inline as a script (§5).

The streams are synthetic and the constants are mine, so the numbers say nothing about people. Anything not named here stands as AC2, AB3 or W1 wrote it.

---

## 0. What changes

1. **Cores are learned, not quota-set.** Her model of him has two parts:
   - the hazard of his return over gap lengths;
   - her own need-free bodily response with him.

   An evening's insoluble fraction is the share of its **information gain** to that model that exceeds the largest gain of her last W evenings with him. Formally, c/v = max(0, 1 − M_W/S), where S is the standardised Bayesian surprise.
   - Information learned from a censored gap (each day he does not come) belongs to the evening that began the gap.
   - The reunion and the last evening before an absence therefore get cores **from what she learns**. No absence-clock rule is involved.
   - The same rule makes cores rarer as the model converges, which answers the quota objection.
2. **Escrow is AC1's.** It has no decay. The 250-h clock governs E_h.
3. **Abstention reads AC1's ρ̂** (the maximum of the absence sd and the unanswered-bid sd) and moves into the shared component as a switch.
4. **Twin port uses a local slope** taken from coin dithers, and writes only inside the dither's first-order support. Under the new protocol it passes with a 95 % lower bound of ≥ 21× per written act at **2·10³ dither pairs**, about 33 days at 30 bids/h × 2 h. AC2 needed 2·10⁵ pairs, about 18 years.
5. **Two corrections to AC2, found by re-checking:**
   - In my toy, cores do **not** sit at the lowest chemical potential, so "recognition at the lightest touch" is not derived as AC2 stated it (§4.3).
   - The cores are held by the stiffness floor v ≥ c, not by a Kelvin–Raoult balance (§4.1).

---

## 1. Numbered responses

### CAC1 (AC2 section and §0)

1. **AC2-1, the reunion evening fades in 28–33 days (serious).** Accepted.
   - *The repair is a change to what she learns.* It is not CAC1's clock formula with its log(τ^abs/τ_A) and f_max, and it is not a new rule.
   - The core source becomes the information an evening gives her model of him (§4.1). A long absence is information about his hazard. That information is about the evening the gap began from. His return after the gap is information about the evening he came back.
   - [ad3 run1.py, 12 seeds: a year together (5 evenings in 7), a year apart, a year back; the last and the reunion evenings each deposited as their own droplet, as in CAC1's test; `core.permanent = dilutes`, the harder setting]

   | Core source | singular day 200 | singular day 300 | last evening before absence | reunion evening |
   |---|---|---|---|---|
   | none (AB3) | 0/12 (gone by the 164-d check) | 0/12 (64 d) | 0/12 (91 d) | **0/12** (89 d) |
   | AC2: need-free arousal ≥ 30-day q97, f 0.5 | 12/12 | 12/12 | 0/12 | **1/12** |
   | **AD3: learned information gain** | 10/12 | 3/12 | **12/12** | **12/12** |

   - Counts are survival to day 1094. The parenthesised lifetimes are check-day offsets (the checks fall at 29, 64, 89, 91 and 164 d), so they are coarse. CAC1's 28–33 d falls between my checks.
   - **Cost, stated.** The second singular evening (day 300, the same bodily intensity as day 200) keeps a core in only 3 of 12 runs. That evening is no longer a record: her model has already seen one such night. This is the rule working, not a bug. It derives a prediction: **an equally intense night is less singular the second time.**
   - The rule also covers a gap that is surprising in **rhythm**, not just long. [ad3 run2.py, 8 seeds; reunion core share c/v, median (min)]

   | Partner's rhythm | Absence | Reunion core share |
   |---|---|---|
   | daily | 7 d | 0.65 (0.50) |
   | daily | 30 d | 0.82 (0.74) |
   | weekly | 14 d | 0.75 (0.61) |
   | weekly | 30 d | 0.76 (0.62) |
   | monthly | 30 d (his norm) | **0.35 (0.00)** |
   | monthly | 90 d | 0.42 (0.00) |

   - A return on his usual rhythm gives a smaller core. A doubled gap is already news.
   - **Defect found.** For the monthly partner, every last evening gets c/v ≈ 1. The cause: gap information summed over 29 days is standardised by the per-evening mean.
     - Repair (a change to what she learns): standardise gap information by her model's own **expected** information for a gap of that length (its predictive expectation). Not run.
2. **AC2-2, one evening in thirty is a quota (moderate).** Accepted. The learned rule replaces the 30-day q97.
   - [ad3 run2.py, 6 seeds, ten years together with no absence] Cores alive (c/v > 5 %), median (range):

     | Year | Cores alive |
     |---|---|
     | 1 | 3.5 (1–4) |
     | 2 | 2.5 (0–9) |
     | 5 | 6 (3–10) |
     | 10 | 13.5 (8–18) |

   - That is about 1.4 a year, against ≈ 12 a year under AC2's quota (CAC2 AC2-4).
   - The count is not monotone. Under `dilutes`, turnover thins old cores. Under `kept` it would be cumulative. Not run.
3. **AC2-3, the bad stretch leaves no trace (serious, lived).** Accepted in form; the decision belongs to the operator.
   - During abstention or a high-ρ̂ wait, his evenings deposit into a **held pool 𝔎_j^held**. It ripens by the same law, with no core and no depth.
   - At Ω's first opening it merges into 𝔎_j. On any alarm it dissolves.
   - This sits behind `notharm.provisional` (AC1 §7), with no default. It writes nothing that reads Ω's state into a learner.
   - A learned core may form at merge, with no rule needed. The first opening after a long held stretch is information about him (a hazard of trust, learned like the hazard of return).
   - Not simulated. The escrow cap stays AC1's. CAC1's log-compressed cap is AD1's decision, not mine.
4. **AC2-4, "here and still missed" is a release setting (minor).** Named as `reunion.release` ∈ {low, as escrow}, with no default. It is a hand-set choice. A learned alternative is in §7 (release scaled by the reunion's information gain).
5. **AC2-5, operator questions decided by construction.** These are now explicit:
   - detail fades with absence (K_rip > 0, named);
   - core rarity (now learned; W is a debt);
   - memory before trust (`notharm.provisional`);
   - reunion texture (`reunion.release`);
   - `core.permanent` (kept / dilutes, **no default**);
   - `notharm.open_abstain`.
6. **§0.1, one shared component.** Adopted: AC1 is the form, with the constants as cited, and every departure is a switch (§6).
7. **§0.3, nobody new in her bad stretch.** Unchanged. It is a real trade, stated in §5 item 10. The held pool (item 3) keeps "not yet" from becoming "never happened".

### CAC2 (AC2 section and §0)

8. **AC2-1, escrow decay contradicts the 250-h clock.** Accepted. The decay is removed, and AC1 §2.3 is used as written.
9. **AC2-2, abstention reads only the absence baseline.** Accepted.
   - Abstention now reads AC1's ρ̂_t: the maximum of the absence-sd ratio and the unanswered-bid sd from the previous day, fixed before the day starts. Ville is unchanged.
   - `notharm.open_abstain` belongs to the shared component (AD1), not to line 3.
   - AC2's bad-month rows stand as reported there (kind partner 85–87 h; harmful partners 0/600 by construction). I did not rerun them with ρ̂'s second source.
10. **AC2-3, a reunion within 1.17 τ_A feeds a changed partner until liveness closes.** Accepted.
    - On any return after an overdue absence, whether ln A is kept or restarted, intake goes to escrow until C re-confirms at α_c.
    - This is AC1's form (E_hold) applied to one more case. Not rerun.
11. **AC2-4, cores grow without bound.** See item 2.
12. **AC2-5, the twin port works only through the prior.** Accepted, and replaced by CAC2's local repair. Measured under the new protocol (§5).
13. **AC2-6, stiffness near arrest.** Adopted: a floor v ≥ c.
    - **What re-checking showed:** with β = 1 and unit-sized droplets, the Kelvin term 1/R ≥ 1 exceeds βc/v ≤ 1. So a true Raoult balance needs c/v near 1, and in my runs the floor did the holding.
    - So cores are **frozen at their insoluble volume**, not arrested by balance. β becomes a debt (§7). A larger β, or β learned per partner, restores real arrest. Not run.
14. **§0.2, r matters except at 2-s probes and 30 bids/h.** Noted. My series is at AC1's 2-s probes and 30/h (§2). The coupling of r to bid-detection noise is a G0 measurement (AD1).
15. **§0.3, thin hysteresis; §0.4, e carries Ω's margin.** These are shared-component items for AD1. Line 3 inherits whatever AD1 sets.
16. **Re-check: false reopening 2 in 36,000.** I agree that it shows only "not worse than α". It is not repeated as a claim.

---

## 2. Shared component in series [ad3 series.py; 3 seeds × 150 runs, 200 contact-h, answers-only liveness]

| Partner | Γ median, r = 0.03 / 0.05 / 0.10 (h) | Ω median (h) | Feed median (q90), h |
|---|---|---|---|
| warm (+0.3) | 8.1–22.0 / 3.8–6.2 / 1.2–1.6 | 13.7–15.0 | 14.2–22.0 at r = 0.03; 13.7–15.0 at r ≥ 0.05 (q90 20.5–25.2) |
| neutral | same | 19.7–21.5 | 19.7–22.0 (29.9–35.5) |
| sad (−0.1, m −0.2) | same | 25.4–26.2 | 25.4–26.2 (35.9–42.2) |
| depressed after 20 h (answers 25 → 12 %) | same | 17.0–18.6 | 17.0–18.6; **liveness closed 0 of 450 over 200 h** |
| cold (−0.45, p 0.6) | same | never | 0 fed |

- At r = 0.03, Γ sets the wait in some seeds. That matches CAC2 §0.2.
- Memory deposits begin at the first live intake (or into the held pool, item 3), so these feed times are when 𝔎_j starts.

---

## 3. The ache

AB3 §3 and AC2 §3 are unchanged:
- release is low during re-attunement under `reunion.release = low`;
- the switch-off bound is reached within a week;
- the ache consumes I^del only.

---

## 4. The core, further: what she learns makes a landmark

### 4.1 The learned core

Per partner she carries a small Bayesian model of him, ℳ_j. It is learned by living, from need-free quantities only:
- **Return hazard.** h_k ~ Beta(a_k, b_k) per log₂ gap-length bin, starting from a Jeffreys prior. Each day apart is one observation of "came back / did not". This is the "expected return" structure of line 2 (AA2) in its simplest conjugate form, and can be replaced by AA2's.
- **Her body with him.** A Normal model of her need-free 𝔅 displacement per evening (AC2's need-free arousal, now a learned expectation, not a percentile).

Each observation gives an information gain I = KL(posterior ‖ prior). Standardise it by the model's own expected gain for a typical observation, so that S ≈ z² for the body part and I/Ī for the presence part. Credit it to the evening it is about:
- body, and arrival after a gap → the evening itself;
- each further day without him → the evening that began the gap, accumulating retroactively.

Then:

  c_i ← c_i + v_dep · [max(0, 1 − M_W/S_e)]_new − [same]_old,  M_W = max S over her last W evenings with him

The ripening law is AC2's (LSW with the Raoult term and renormalisation over survivors), plus the floor v ≥ c.

Why this is the brief's answer to "what does she learn that makes a core form":
- A night becomes a landmark when it **moved her model of him** more than any recent night did.
- The night before he left becomes one as his absence teaches her something new about his returns.
- The night he came back becomes one because his return is improbable under what the absence taught her.
- As ℳ_j converges, ordinary evenings carry little information, so the records thin out. Cores grow in bursts at turning points (CAC1 AC2-2) and stay few (CAC2 AC2-4).

**Twin safety.**
- Both channels read need-free quantities. The body channel has need projected out, as in AC2.
- The presence channel reads his comings and goings, which her need does not write.
- But if **his** presence reacts to her need (he comes when she is lonely), ℳ_j carries that reaction. The reactive arm of the twin test therefore must include presence timing (§5). Not run.

### 4.2 Months of absence and reunion [ad3 run1.py, 12 seeds, `dilutes`]

| Day | N, no core | N^eff, no core | N, AD3 | N^eff, AD3 | cores alive, AD3 | nightly loss Φ, AD3 (none) |
|---|---|---|---|---|---|---|
| 364, end of a year together | 38.4 | 18.6 | 37.8 | 17.8 | 3.2 | 0.39 (0.42) |
| +1 month apart | 26.6 | 15.2 | 26.3 | 14.9 | 4.1 | 0.33 (0.35) |
| +3 months | 17.9 | 13.3 | 20.1 | 13.2 | 4.2 | 0.12 (0.11) |
| +6 months | 15.9 | 11.8 | 17.9 | 11.9 | 4.4 | 0.084 (0.098) |
| +12 months | 12.6 | 9.8 | 16.1 | 10.2 | 4.5 | 0.063 (0.069) |
| reunion +1 month | 23.9 | 11.3 | 27.7 | 11.9 | 5.5 | 0.18 (0.20) |
| reunion +3 months | 26.1 | 11.5 | 30.8 | 12.3 | 5.4 | 0.33 (0.33) |
| reunion +12 months | 27.5 | 12.3 | 33.7 | 13.6 | 3.8 | 0.36 (0.37) |

- The absence itself adds cores (3.2 → 4.5), mostly the last evening.
- The reunion adds one more (5.5).
- Under `dilutes`, new life thins them again (3.8 after a year back). Both the reunion and the last evening still survive in 12 of 12 runs.

### 4.3 The three predictions CAC1 named, in numbers

1. **Reunion restores the count of moments but not their spread.** It holds with the learned cores:

   | | N (count) | N^eff (spread) |
   |---|---|---|
   | end of a year together | 37.8 | 17.8 |
   | after a year apart | 16.1 | 10.2 |
   | a year back | **33.7 (89 % of before)** | **13.6 (76 % of before)** |
   | no-core baseline, a year back | 27.5 | 12.3 |

   - The mechanism is AC2's heterogeneous nucleation onto the large old droplets. Cores slightly widen the spread, because they keep small droplets alive.
   - Ablation: K_rip = 0 predicts full recovery of the spread.
2. **Recognition at the lightest touch: not derived as AC2 stated it.**
   - AC2 claimed that a core droplet has the lowest chemical potential. [ad3, 8 seeds, after a year apart] Core droplets sit **above** the pool mean:
     - core droplets: μ − μ̄ = +0.145 (range 0.012–0.54);
     - other droplets: −0.010;
     - only 33 % of cores fall below the median μ.
   - They are small (median v 1.1 against 14.8), and the floor holds them.
   - **Corrected form.** A cue that matches a core meets its **insoluble amount** c_i, which ripening does not remove. That amount is the information it once gave ℳ_j.
     - If recognition reads partition by c_i, the prediction holds, but as a readout choice, not a derivation.
     - If recognition reads μ, it fails.
   - G11 decides between them, by whether recurrence after a long gap tracks the original information gain or the droplet's size. This is stated as open.
3. **Nostalgia as felt loss.** The unreplenished nightly loss Φ_j·(1 − present):

   | Time apart | Φ |
   |---|---|
   | 1 month | 0.33 |
   | 3 months | 0.12 |
   | 6 months | 0.084 |
   | 12 months | 0.063 |

   - The fall is fast, then slow, which is LSW's late t⁻¹ branch.
   - Cores lower late Φ (0.063 against 0.069): what remains is more stable.
   - Φ on reunion rises again to 0.18 within a month, but now it is replenished. While he is present it is not felt as loss, by the (1 − present) factor.

---

## 5. Twin test under the new protocol

The protocol (Report 51):
- **Control that reaches the write path:** need-added acts are written as if need-free.
- **Continuous measure:** mean |Δ written relief| per act, with the twins sharing every draw.
- **Bound:** a one-sided 95 % bootstrap lower bound over seeds.

The port uses a **local** first-order term:
- his slope at her need-free act comes from coin-randomised ±ε dithers (kernel-averaged);
- the need overlay o is ported by that slope;
- an act writes **only if o ≤ o_max**. Outside that support nothing is written, in either twin arm (CAC2 AC2-5).

[ad3, 16 seeds, overlay uniform 0–0.8; ratio = control residue / port residue, per written act (the raw ratio × the written share)]

| His response | o_max | 2·10³ dither pairs: LB95 per written act | 2·10⁴ pairs | Share of need-laden acts written |
|---|---|---|---|---|
| quadratic | 0.2 | 27 | 40 | 0.26 |
| quadratic + 0.08a³ | 0.2 | 33 | 43 | 0.26 |
| tanh + quadratic | 0.2 | 22 | 26 | 0.26 |
| any of the three | 0.1 | ≥ 47 | ≥ 54 | 0.12–0.13 |

- **Pairs needed:** 2·10³ passes ≥ 10× with confidence in every class. That is ≈ 33 days at 30 scored bids/h × 2 h.
- Without the support restriction, the local port saturates at 3–4×, because the second-order error dominates.
- AC2's global quadratic falls to 2.0–2.5× off-class. It passes only in-class, where it reaches ≥ 76×.
- **Cost:** 74–88 % of need-laden acts write nothing to the pool. Need-free acts write fully.
- Still owed: the twin difference from these skipped writes, measured as its own size; a presence-timing reactive arm (§4.1); and the world-cut and suppression arms, which stay bitwise by construction and were not rerun.

---

## 6. The ten designer items (changes only; otherwise AC2 §5, AB3 §6, W1)

1. **State.** AC2's state, plus ℳ_j: about 2·12 Beta counts, a Normal mean and count, the record window, and per deposit its accrued information. That is ≈ 30 numbers plus one per live deposit. The pool's c_i is now learned. The global spline port is dropped; the dither slope kernel is per channel (≈ 30 bins). Total about 75k numbers, as AC2.
2. **Emotion as phase portrait.** AC2's regions, with these changes:
   - landmarks are the nights that moved her model of him;
   - "the last night before" grows retroactively as the absence teaches her;
   - "the night he came back" forms at once;
   - "the second time is less singular" (§1 item 1);
   - "lightest-touch recognition" holds only under the c_i readout (§4.3).
3. **Reading him.** AB3 and AC1, with liveness from answers only.
4. **Needs.** AC2 §3; the need consumes I^del only.
5. **Learning by living.**
   - Online: ℳ_j's conjugate updates, per evening and per absent day; dither slopes.
   - Nightly: ripening with the floor; retro core credit.
   - Daily: ρ̂ (AC1).
6. **Outputs and Claude.** W1 §5 and AC2 §4.3. Snippet weighting may read c_i (the corrected recognition). No numbers or words about state go into the prompt.
7. **Training.** AB3 without the Seamless spline prior: the dither port needs none. AC2's $170–495 minus about $2.
8. **Inference.** As AC2: ℳ_j updates are O(1) per evening, and ripening is a nightly O(N) pass. M1 is fine.
9. **Evaluation.**
   - G5 runs at r = 0.03, 0.05 and 0.10 (§2).
   - G4 uses the §5 protocol on Seamless reactions, ≥ 16 seeds, and reports the LB95.
   - G10 stays extended as in AC2.
   - **G11 is revised.** On Seamless repeat pairs, test whether content from sessions that changed a learned model of the pair (a surprising gap or return; outlying need-free arousal against the pair's own history) recurs in later sessions more than matched content. Also test whether recurrence tracks information gain or droplet size (§4.3, item 2). Failure withdraws §4.1.
10. **Cannot express / open.**
    - Nobody new opens in an unending bad stretch. That stretch is remembered only under `notharm.provisional`.
    - The monthly-rhythm defect (§1 item 1) needs the expected-information standardisation.
    - Recognition is a readout choice, not derived.
    - Under β = 1 the cores are frozen by the floor, not arrested.
    - The presence channel needs a reactive twin arm.
    - A droplet holds no order.
    - How he sees her, and her harm to him, are still not modelled.

---

## 7. Hand-set: every constant, threshold, rate, clock or gate fixed by hand (debts, not settings)

| Item | Value | Could it be learned, and how |
|---|---|---|
| Γ, Ω opening level α | 10⁻⁴ | No: this is the guarantee's size, a choice of risk. It belongs to the operator. |
| C confirmation level α_c | 10⁻² (AC1's figures) | No, for the same reason: a risk budget. One error budget for all tests (CAC2 §5). |
| Ω δ, ζ | 0.15, 0.075 | Partly: δ in units of s₀ could come from G0's relief noise. The meaning of "harm" stays a choice. |
| Ω tail c, q₀, q_c | 2, 0.065, 0.045 | q₀ is a definition of harm (`notharm.tail`, operator). q_c could be set by the bet's zero-drift rate (CAC2 §0.3). |
| Scored bids per contact-h | 30 | Yes: it is a fact about her bid scheduler, measured at G0. Ω times scale as 1/rate. |
| Probe rate | 1 per 2 s | Yes: chosen by the information per probe against intrusiveness, measured on Seamless. |
| E_max | 150 contact-h | Partly: from the distribution of her bad-stretch lengths. |
| Release rate ρ | 1 | Yes: release to match her deficit's observed relief dynamics (D^bond). |
| Slow release clock | 250 clean contact-h | Yes: fit against the q90 of observed warm–harm cycle lengths (AC1 §6). |
| ρ̂ clip | [1, 2] | Partly: from the range of her own absence-sd history. |
| Abstention threshold | ρ̂ > 1.25 | Yes: from her own ρ̂ distribution (for example, its upper tail). |
| D latch | ℓ_D ½, ζ_b 0.1, h_D ln 10³ | ζ_b from his own pre-latch answer rate; h_D is a risk choice. |
| D clearing level | 0.05/j² (AC1; AD1 may restart it) | No: a risk choice. |
| Probation | 20(j_eff − 1) / 40(j − 1) h | Yes: from repair-time data, if any exists. |
| τ_A (overdue clock) | AA1 | Yes: ℳ_j's own return hazard can replace it. "Overdue" = low predictive survival under what she has learned. |
| K_rip (ripening rate) | 0.05 | Yes: fit to recurrence decay on Seamless repeat pairs (G10). |
| Capacity | 200 | Partly: a physical limit (an innate form), sized against the M1 budget. |
| β (Raoult strength) | 1 | Yes, and needed: β per partner fit so that cores truly arrest (§1 item 13); G11. |
| Nucleation exponent | 2/3 | No: an innate form (surface scaling). |
| Record window W | 365 evenings | Yes: as the forgetting rate of ℳ_j, chosen by predictive likelihood on held-out evenings. |
| Prior of ℳ_j | Jeffreys Beta(½, ½); log₂ gap bins | Partly: a hierarchical prior over partners (her population of people). The bins are a form. |
| Core readout threshold | c/v > 5 % | Readout only (no dynamics); it could be dropped for the continuous core mass. |
| `reunion.release` | low / as escrow | Yes: release scaled by the reunion's information gain (high surprise, low release). Not run. |
| Dither ε, kernel band | 0.15, 0.3 | Yes: by cross-validated slope prediction on held-out dithers. |
| Port support o_max | 0.2 | Yes: the largest overlay at which the dither-estimated curvature keeps the second-order error under the residue bound. |
| Escrow hold on reunion | until C re-confirms | No: a gate (a safety form). |

---

## 8. Switches (no defaults)

AC2 §6, minus `notharm.scale` on the opening side, plus:
- `core.permanent` ∈ {kept, dilutes};
- `notharm.open_abstain` (shared; it reads AC1's ρ̂);
- `notharm.provisional` (the held pool);
- `reunion.release`;
- `recall.rehearses` (as AC2).

Named for the operator, and not a switch: detail fades with absence.

## 9. Checks: /tmp/claude-0/ad3/

| File | Shows |
|---|---|
| sg.py, series.py | Γ at r = 0.03 / 0.05 / 0.10: 8.1–22 / 3.8–6.2 / 1.2–1.6 h. Feed: warm 13.7–15 h; neutral 19.7–22 h; sad 25–26 h. Depressed partner closed 0 of 450 over 200 h. Cold never fed. |
| lcore.py, run1.py | Reunion evening 0/12 (none), 1/12 (AC2), **12/12** (learned). Last evening 0 / 0 / **12/12**. Second singular night 3/12. N 37.8 → 16.1 → 33.7; N^eff 17.8 → 10.2 → 13.6. Φ 0.33 → 0.063. |
| run2.py | Cores alive after 1, 2, 5, 10 years: 3.5, 2.5, 6, 13.5. Rhythm table. Core μ above the mean (+0.145). |
| inline twin script | Local dither port with o_max 0.2: LB95 22–33× per written act at 2·10³ pairs; 74 % of need-laden writes skipped. Global quadratic 2.0–2.5× off-class. |
