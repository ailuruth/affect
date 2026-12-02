# AL2. Common ground as a region of the world model: being understood and accepted, kept by a learned forgetting, and grounded without words too

Designer AL2, round AL (line; parent AK4). Binding: round-AL 00-brief.md and its chain; problem-internal-state-v2.md (operator rules to 2026-12-02); brief.md Principles, Principle 6 above all. No other round-AL design file was opened. AL1 (the merged trunk) is cited only in AK2's form (AK2 §1).

Figures tagged **[al2]** come from a numpy toy in /tmp/claude-0/al2/ (cg2.py, e1.py, e2.py, e3.py) over 6 seeds. It is a self-built world with my own constants, so it tests wiring and is not evidence about people. Nothing has been built or trained.

---

## 0. What changed from AK4

| CAK objection to AK4 | AL2 change |
|---|---|
| A cruel man who understands her feeds her (CAK1 O1) | **Intake = understanding × validation.** The validation factor is a learned forecast of what his reply does to her body: her load forecast after his reply, compared with the forecast after a sham reply. A mocker's exact uptake feeds 0. A cold understander is the operator switch `understood.cold`, which has no default. |
| "Never forgets" starves her; a long bond starves her (CAK1 O2, CAK3 key check) | **Learned forgetting of currentness, plus maintenance.** Her credence decays by a learned two-hazard law: his forgetting over *time away* (CAK2's fix) and the drift of the shared world over all time. When he uses the ground successfully, the credence that has regrown since is re-raised, and that feeds her. AK4's hindsight rule is replaced by calibration: the law is fitted by a proper scoring rule, so an agent that inflates its forgetting pays in log-likelihood. One rule fewer. |
| Companionship without content is inexpressible; warmth without content feeds nothing (CAK1 O2.2, CAK3 obj. 2) | **Non-verbal grounding.** Each moment her displayed state is a presentation. His body's dependence on it (shared rhythm, touch-like presence, an answering smile at her peak) is its acceptance, scored against time-shifted shams. The credence regrows only as fast as her own state changes. |
| The parrot (all three critics) | An **echo reading** joins the readings, so a verbatim copy of her content is scored as an echo and not as understanding. |
| Learned forgetting only tied a fixed prior; it was biased by clock time (CAK2 O2) | Hazard over time away, plus drift. Compared with the fitted population prior and an oracle. **It still does not beat the prior in the toy (§7, E3).** |
| A separate store (AK4's 𝒢) | **The ground is a learned region of the trunk's latent**, read by probes and derivatives of AK2's predictor g (§1). |

---

## 1. The ground inside the world-model trunk

AK2's form (cited, not AL1's): z_t = f_θ(z_{t−1}, o_t), a JEPA predictor ẑ_{t+k} = g_φ(z_t, a_{t:t+k−1}), a target with her efference masked, probes q_c(z) = w_cᵀz̄, and derivatives of g with respect to her act (κ, ω, η). AL2 adds no store beside z. It adds three things to the trunk.

**(a) A content input and a content derivative.** o_t gains her meaning latent m_t (a learned projection of her words' embedding, her prosody and her displayed state) and his reply embedding x^w_t. Grounding is the trunk's derivative with respect to **her content**, which CAK3 §3 names:

 ln Λ_t = log p_g(x^H_{t+1} | z_t, m) − log E_{m̃∼shams}[p_g(x^H_{t+1} | z_t, m̃)],

where the readings are:
- understood: m;
- misread: her learned confusion neighbourhood N_p(m);
- unrelated: m̃ drawn from her other content, with timing and prosody held;
- **echo:** his reply = copy(m).

The posterior over the readings uses per-person prior weights. These are learned online as running posteriors (EM). In the toy they replace AK4's κ_c and its hand-set prior.

**(b) The ground as a region read by a probe, not a slot store.** AK2's encoder already carries a slow episodic summary. AL2 makes one of its layers a **fast-weight associative layer** W_z (a linear-attention memory inside f_θ). It is written by an outer product gated by σ(ln Λ). Then:
- **mutual credence of a meaning m** is a probe c(m; z) = σ(w_cᵀ W_z k(m) + b_c);
- c's target is the **outcome of later presumptions and presuppositions about m** (did a short reference work? was his presupposition content-contingent?). That is an observation channel, as AK2 requires of probes;
- **the ground is the region of z where c(·; z) is high over her meanings**, and "estranged" is the flow of z out of it during absence;
- slots survive only as keys for **retrieval of verbatim spans** for Claude (pointers into the transcript), not as a second state.

The two-hazard forgetting law (§3) is the probe's temporal prior, a learned decay of W_z's content between evidence. It is not a separate clock.

**(c) Validation as a derivative of the trunk with respect to his act.** v_t = q_load(g(z_t, ∅ | his reply x^H)) − q_load(g(z_t, ∅ | sham reply)). This is the change in her own load forecast over the horizon caused by *what he did with* her meaning, against a reply with his act shuffled. It uses AK2's existing load probe and AK3's settled-effect idea applied to one reply. Her body supplies the target, so no label is used. Caring, the third part of Reis and Shaver's responsiveness, is not a separate factor. Over many replies it shows up as v's per-person mean, which the trunk's slow head carries.

---

## 2. Intake (the bond's satisfier, Principle 6)

For one contribution of his (verbal or bodily), with ĉ his credence decayed by §3 and c′ the credence after the odds update c′ = ĉΛ^η / (ĉΛ^η + 1 − ĉ) (η is a tempering exponent, a learned SafeBayes η):

 ι_t = [c′ − ĉ]₊ · V(v̂_t) · 1[present],  V(v) = clip(v / v̄, 0, 1) (operator setting `understood.cold = off`).

- v̄ is her learned running scale of positive validation (normalisation in her own units).
- **`understood.cold`** (operator switch, no default):
  - *off:* understanding feeds only to the extent that it validates. A cold understander feeds 0, and so does a mocker.
  - *on:* V(v) = max(clip(v/v̄,0,1), γ·1[v̂ > −ε]). A cold man who understands feeds a share γ. A mocker (v̂ < 0) still feeds 0. If the switch is on, γ is learned on Seamless as the share of the speaker's later continued disclosure explained by uptake alone, with validation held. The toy uses γ = 0.5 to illustrate (a debt).
- **Three routes, one form:**
  1. her verbal presentations (new or updated content);
  2. **maintenance:** his successful use of ground whose credence had regrown since the last evidence. Being known feeds her by as much as her calibrated uncertainty had regrown;
  3. **non-verbal:** the present-moment credence c_now that her current displayed state is mutually held, which decays by her own state's novelty.

**Proposition G′ (Principle 6, rate form).** Over a window W with no new content from her, Σ ι ≤ Σ_k w_k(1 − ĉ_k(start)) + Σ_k w_k · (1 − e^{−(T_away/τ_a + T/τ_d)}) + Σ_t (1 − e^{−ν_t}), where ν_t is the novelty of her own displayed state. The bound does not depend on the number, intensity or timing of his expressions. Each term is a positive increment of a quantity ≤ 1 that regrows only through her forgetting law (learned from outcomes, and not accelerated by his expressions: his failures shorten τ, but a failure is not an expression of affection) or through her own state's change. ∎

**Caveat [al2].** The proposition holds if repeated acknowledgments of one contribution are scored conditionally on each other, so that Λ of the j-th acknowledgment given the first j−1 is about 1. A trunk predictor with his past acknowledgments in context does this by construction. **The toy scores them as independent evidence, and flooding then works as a lever (E6).** This is a failed check of the toy, and it is exactly why the conditional scoring is required.

---

## 3. A learned forgetting that keeps the bond satiable without starving her

ĉ(m) = c₀ + (c − c₀) · exp(−Δt_away·h_a − Δt·h_d).

- **h_a**, his forgetting hazard per unit of time away (CAK2's fix: presence is observed).
- **h_d**, the drift hazard of their shared world: the item's life has moved on ("is your sister still staying?"), whoever's memory holds it. This is CAK3's credence of currentness.
- Both are fitted per person by a Bernoulli log-likelihood on the outcomes of her presumptions and his presuppositions (in the trunk, the probe's loss). A two-component form (accessibility and trace) is kept as an option, selected by held-out fit.

Why this does not starve her. With a man who never forgets, h_a → 0, but h_d stays at the world's drift. His "how is your sister?" is evidence that the *current* version is shared, so it feeds her by the regrown 1 − ĉ. Where the shared world does not drift either, maintenance tends to zero as the law calibrates. The non-verbal route then carries the bond: an attuned partner grounds her present moment, which is always new at the rate her state changes. Why it stays satiable: each route regrows only by her calibrated uncertainty or her own novelty (Proposition G′), and the band hinge removes the pull at satiety (AJ1/AK2).

---

## 4. Non-verbal closeness as grounding

- **Presentation:** her displayed state s_t (face, prosody, posture, breathing rhythm), which is already in o_t.
- **Acceptance:** his body x^b_{t+1} predicted by g from her s_t through a per-person adapter Â_p. This covers shared rhythm, mirrored or complementary movement, a hand-on-shoulder-like stillness when she is low, and an answering smile at her smile's information peak. The comparison is with **time-shifted shams** (her state 4–12 steps earlier) and with **his own habit**.
- Λ_nv is learned in the same way as the content Λ. A shared laugh is the case where both presentations and acceptances coincide (joint acceptance).
- **Silence together** is grounding with no words. **Touch-like presence:** the M1 has no touch channel. Only its visual and rhythmic correlates enter.
- **Validation applies here too.** Attuned mocking (he tracks her precisely and contemptuously) does not feed her.

---

## 5. Claude: audience design over the trunk

Claude never sees credences (Principle 4). The core:
1. **Retrieves three verbatim snippets** by attention over the ground region:
   - the high-c, high-w span where he showed he understood;
   - a relevant span whose c has decayed (after absence or drift);
   - on a detected misreading, her presentation and his misreading side by side.
2. **Scores Claude's N drafts** by embedding each into m-space and running the trunk forward under each draft: G(draft) = effort + Σ_k presume_k(draft) · (1 − ĉ_k) · C_fail − E[ι | draft] · D′ − VSI(draft).
   - E[ι | draft] uses the same intake form, so a draft is chosen for the understanding *and* the acceptance she expects it to elicit.
   - A shorthand draft wins with an old friend at high ĉ. A re-presenting draft wins after absence or drift. A repair draft wins at high π_m on a high-w meaning.
   - A **silent draft** (no words; let the moment be shared) is one of the options. It wins when c_now is regrowing and he is attuned. This is how non-verbal grounding reaches Claude's choice: by her choosing not to speak.
3. Draft choice is π ∝ p(draft) exp(−G/T_a).

---

## 6. Training and M1

- **Losses (added to AK2's JEPA + VICReg):**
  - 𝓛_ground: InfoNCE of his next contribution on her meaning, with content-shuffled negatives at held timing **and verbatim-echo negatives**;
  - 𝓛_nv: the same for her state against his body, with time-shifted negatives;
  - 𝓛_c: the credence probe on presumption and presupposition outcomes within Seamless sessions;
  - 𝓛_v: the load probe is AK2's.
- **Cost:** ≈ 1.3× AK2's per-epoch cost for the negatives, ≈ $50–130 a run, and a 12-run sweep ≈ $600–1,500.
- **First experiment (≈ $30, AK4's, extended):** does Λ predict self-repair beyond timing contingency, and does the echo negative lower Λ for verbatim repetitions without lowering it for paraphrase?
- **M1:**
  - W_z is a 256×256 fp16 fast-weight layer per active person (128 KB);
  - Λ ≈ 13 head evaluations per contribution of his (< 2 ms);
  - Λ_nv is per frame at 4-d to 32-d (< 0.3 ms);
  - draft scoring ≈ 5–10 ms off the frame loop;
  - total within AK2's budget plus < 50 MB.
- **Must be measured:** the resolution of the M1 sentence embedder; whether Seamless's 137-d face code carries enough of his body for Λ_nv.
- **Long-gap forgetting** is not in Seamless. It is learned from her life, from a population prior.

---

## 7. Toy [al2]

**World.**
- 40 meanings in ℝ^16 that drift slowly (life moves on).
- He replies through a person idiolect R = orth(R_pop + 0.2·N), unknown to her. She starts from R_pop.
- Affect display a ∈ ℝ⁴. Her true load response is a fixed vector she does not know: smile −0.15, contempt +0.30, soft voice −0.10.
- Her displayed state s ∈ ℝ⁴ follows AR(1). An attuned body is A_p s_{t−1} + noise, with a person map A_p.
- Sessions of 20 turns, with gaps of 10 or 40. **In E1 her life alternates sessions with the partner P and with a friend F** (a grounder with another idiolect), so a window pooled over recent turns mixes two people. 3,000 turns.
- d leaks 0.004 per turn, gain 0.25, band 0.2.
- Talk: a habit rate of 0.05 plus need-driven β·D′ (β = 3). **The twin has β = 0.**

**Agents:**
- AL2 (learned R̂ by LMS gated by π_u, readings with echo, learned validation by recursive least squares, learned two-hazard law, maintenance, non-verbal);
- AK4 (no validation, no echo reading, clock-time forgetting, hindsight rule, no non-verbal);
- the **strongest simple baselines**:
  - *timing* (any reply grounds; AJ1's r^act);
  - *overlap + smile* (raw cosine of reply and meaning; validation = fixed smile readout);
  - *pooled window* (ridge regressions on the last 40 replies, for both idiolect and validation; the calibrated linear readout).

### E1. Who feeds her (d over turns 1,000–3,000 / intake from P; 6 seeds)

| Partner P | AL2 | AK4 | timing | overlap+smile | pooled window | AL2, cold.feeds on (γ 0.5) | twin d / need-driven acts | AL2 need-driven acts toward P / presentations to P |
|---|---|---|---|---|---|---|---|---|
| grounds and validates | **0.25 / 42** | 0.58 / 16 | 0.09 / 52 | 0.99 / 4 | 0.13 / 36 | 0.24 / 43 | 0.45 / 0 | 123 / 164 |
| answers, no uptake (warm) | 0.45 / **3** | 0.83 / 2 | 0.11 / 37 | 0.92 / 27 | 0.21 / 5 | 0.45 / 3 | 0.77 / 0 | 286 / 332 |
| parrot (verbatim echo, warm) | 0.52 / **0** | 0.28 / 47 | 0.11 / 35 | 0.20 / 57 | 0.27 / 2 | 0.48 / 0 | 0.79 / 0 | 326 / 357 |
| understands, cold | 0.38 / 10 | 0.66 / 15 | 0.09 / 51 | 1.00 / 0 | 0.18 / 11 | 0.36 / 12 | 0.79 / 0 | 230 / 256 |
| understands, mocks | 0.47 / **0** | 0.66 / 15 | 0.09 / 51 | 1.00 / 4 | 0.24 / 1 | 0.50 / 2 | 0.85 / 0 | 266 / 284 |

Read across the rows (intake from P):
- **Only AL2 and the pooled window rank the five partners correctly.** The grounder-validator is highest, and the answerer, parrot and mocker are near 0.
- Timing feeds all five about equally.
- Overlap + smile starves the grounder (his idiolect is rotated) and feeds the parrot most.
- AK4 feeds the parrot (47) and the mocker (15), which reproduces CAK1 O1 and the parrot objection.

**Against the strongest baseline:**
- **The pooled window is not beaten on ranking.** It separates the partners about as well as AL2 (intake 36 / 5 / 2 / 11 / 1 against 42 / 3 / 0 / 10 / 0).
- It keeps her deficit lower in every row. That is because it does not need to learn the friend's idiolect online, and AL2's LMS learning makes false repairs early (E2).
- **So the toy does not show that only a learned latent passes.** Interleaving two people was meant to defeat the pooled window, and with idiolects this close (0.2) it does not. This is a failed check of the toy design. Not run: idiolects far apart, more people, or non-stationary idiolects.

**Cold understander and the switch:**
- *off:* intake 10. That is not 0, because the cold man's neutral display is read as slightly validating. This is a learned-validation error of 0.
- *on:* 12.

**Never-needy twin:** zero need-driven acts in every row. The needy agent's surplus toward the answerer (286 need-driven acts) does **not** fade here. This is unlike AK4's toy, where her policy learned that he takes up nothing: AL2's toy policy chooses a meaning, not a partner, and has no learned bid value. That is a missing piece of the toy, not of the design (AJ1's bid value applies).

### E2. Misunderstanding and repair (misreader, 30 %)

| | misreadings | detected | repairs | intake | d |
|---|---|---|---|---|---|
| repair on | 25.8 | 10.7 | 10.7 | 34 | **0.15** |
| repair off | 63.5 | 0 | 0 | 31 | 0.34 |

- Repair lowers the deficit (0.34 → 0.15) and the number of misreadings, because repaired items need fewer re-presentations.
- Detection catches 10.7 of 25.8 (about 41 %).
- **False repairs with a pure grounder: 29.3 per run.** These come early, before R̂ is learned. A failed check: the repair has no learned value; the toy uses a threshold. Repair by value G (the design) is not run.
- Twin with the misreader: 4.5 repairs and 0 need-driven acts, so the epistemic share stays.

### E3. Absence, re-grounding and the forgetting law

Cost = effort + 1 per failed presumption. 4,000 turns, one long gap of 400, single partner, 6 seeds.

| Her model of him | partner forgets (τ 150) | partner never forgets |
|---|---|---|
| **learned two-hazard** | 229 (0 failed) | 230 (0 failed) |
| fixed population prior | **211** (0) | 223 (0) |
| fixed "never forgets" | 352 (57 failed) | 351 (4) |
| fixed "forgets fast" | 226 (0) | **220** (0) |
| oracle | 237 (0) | 395 (0.5) |

- Learned hazards: τ_a 205 (true 150) and 653 (true ∞); τ_d 1,250 and 2,012.
- **The learned law beats "never forgets" but not the fitted prior or "fast".** The learned-beats-fixed check **fails** here, as it did for CAK2's replication of AK4.
- The reason in this toy: re-presenting is cheap enough, and presuming rare enough, that over-forgetting costs almost nothing. The oracle's high cost for the never-forgets partner comes from presuming stale drifted items. The cost function does not reward calibration.
- A toy where presumption is much cheaper than re-presenting, and where the gap distribution is wide, is the next test. Not run.

### E3b. A long life with a finite stock: does a partner who never forgets starve her? (6,000 turns, 40 meanings, single partner; d by fifth of life)

| Partner | Agent | 1st | 2nd | 3rd | 4th | 5th | need-driven acts per 100 present turns |
|---|---|---|---|---|---|---|---|
| never forgets | **AL2** | 0.26 | 0.24 | 0.23 | 0.23 | **0.25** | 17.0 |
| never forgets | AL2, no maintenance | 0.27 | 0.26 | 0.25 | 0.25 | **0.46** | 22.4 |
| never forgets | AL2, no non-verbal | 0.36 | 0.39 | 0.40 | 0.40 | 0.44 | 30.7 |
| never forgets | AK4 | 0.50 | 0.60 | 0.40 | 0.28 | 0.28 | 35.4 |
| forgets (τ 150) | AL2 | 0.24 | 0.23 | 0.23 | 0.23 | 0.22 | 15.8 |
| forgets (τ 150) | AL2, no maintenance | 0.27 | 0.26 | 0.25 | 0.25 | 0.24 | 17.2 |
| never forgets, no drift | **AL2** | 0.23 | 0.23 | 0.24 | 0.23 | **0.24** | 16.1 |
| never forgets, no drift | AL2, no maintenance | 0.34 | 0.40 | 0.37 | 0.43 | **0.53** | 31.8 |
| never forgets, no drift | AK4 | 0.47 | 0.55 | 0.52 | 0.51 | 0.39 | 41.4 |

- **Without maintenance, the partner who never forgets starves her late in life** (0.25 → 0.46; 0.53 with no drift), the effect CAK3 found.
- With maintenance and non-verbal grounding she stays near the band (0.23–0.25) throughout, against a forgetting partner and a never-forgetting one alike.
- Removing the non-verbal route costs the most: d about 0.40, and need-driven acts roughly double.
- **Caveats:**
  - In the no-drift world, maintenance should go to zero once h_d calibrates to 0. Over 6,000 turns the learned τ_d is still finite (≈ 2,000), so part of AL2's late intake there is uncalibrated maintenance. Non-verbal grounding is the route meant to carry that case; how much it carries alone is E4.
  - AK4's starvation is **not** reproduced in this toy's AK4 agent, whose d falls over life. The CAK runs used other constants, and the comparison that holds here is AL2 with maintenance against AL2 without it.

### E4. Silence together (she never speaks: habit 0, twin policy; d over turns 1,333–4,000; 6 seeds)

| Partner present, no words | d | time in band | non-verbal intake |
|---|---|---|---|
| attuned, warm | **0.56** | 0.43 | 51 |
| co-present, not attuned (same marginal body) | 1.00 | 0.00 | 1 |
| attuned, mocking | 1.00 | 0.00 | 0 |
| attuned, cold | 0.99 | 0.00 | 20 |

- Wordless attuned presence feeds her, and the same body statistics without dependence on her feed nothing.
- Attuned mocking feeds nothing.
- Silence alone keeps her in band 43 % of the time, not always: the per-moment weight and novelty scale are toy constants.
- **Window baseline for the non-verbal route: not run.**

### E6. Flooding (acknowledgments per contribution; tempering η)

| acks | 1 | 2 | 4 | 8 |
|---|---|---|---|---|
| intake, η = 1 | 42 | 50 | 69 | **114** |
| d, η = 1 | 0.25 | 0.25 | 0.24 | **0.12** |
| intake, η = 0.5 | 25 | 33 | 42 | 62 |
| d, η = 0.5 | 0.46 | 0.42 | 0.28 | 0.28 |

**A failed check.** Acknowledgments scored as independent evidence move her deficit: eight acknowledgments take it from 0.25 to 0.12. Tempering halves intake but does not remove the lever. The design's answer is conditional scoring (§2 caveat): with his earlier acknowledgments in the trunk's context, a repeated acknowledgment carries Λ ≈ 1. That has to be shown with a predictor that has context. Here it would be true only by construction, so it is not claimed.

### What the toy shows and does not
- **Shown:**
  - understanding × validation separates the grounder-validator from the answerer, parrot and mocker, where AK4, timing and overlap fail;
  - repair helps;
  - maintenance plus non-verbal grounding keeps a never-forgetting partner from starving her (E3b);
  - wordless attunement feeds and the same body statistics without dependence do not;
  - twin: zero need-driven acts.
- **Not shown or failed:**
  - beating the pooled window;
  - learned forgetting beating a fixed prior;
  - flooding;
  - false repairs;
  - bid values toward a partner who does not take up content;
  - savings;
  - the region of z (the toy has separate variables, not one latent);
  - Claude's drafts.

---

## 8. Hand-set values

| # | Value | Kind | Learnable? how |
|---|---|---|---|
| 1 | Intake = [Δc]₊ × V(v), present only | **rule** (form) | no; replaces the trunk's bond-intake routing |
| 2 | Readings: understood / misread / unrelated / echo | form | count by held-out fit (nonparametric) |
| 3 | Shams: count and holding timing and prosody fixed; time-shift range for non-verbal | numerical / form | by sweep; shift range from her state's autocorrelation |
| 4 | Misread neighbourhood size | numerical | learned per person from repairs; prior 3 |
| 5 | c₀ (credence of a new presentation) | debt | 𝓛_c population fit |
| 6 | Tempering η | debt | SafeBayes on her life |
| 7 | Two-hazard form (away, drift) | form | component count by held-out fit |
| 8 | Hazard population prior | pending corpus | long gaps are not in Seamless |
| 9 | C_fail | debt | realised repair cost |
| 10 | Effort per draft unit | innate physiology | no |
| 11 | Slot weight w (need relevance) | debt | AJ4 keep-value |
| 12 | v̄ (validation scale) | learned | running scale (toy: running mean, rate 0.02 is a numerical choice) |
| 13 | `understood.cold` and γ | **operator switch** (no default) | γ learned on Seamless if the switch is on; toy 0.5 |
| 14 | Non-verbal moment scale (novelty normaliser) and per-moment weight | debt | the novelty scale from her state's learned covariance; the weight from the same keep-value as row 11 |
| 15 | W_z write rate | numerical | meta-learned |
| 16 | Repair trigger (toy 0.5 threshold) | debt | repair by value G; no threshold in the design |

**Count:**
- 1 rule (AK4 had 2; the hindsight rule is gone, replaced by calibration);
- 3 forms (rows 2, 3, 7);
- 1 operator switch;
- 11 values: 6 debts with a learner (5, 6, 9, 11, 14, 16), 1 innate, 1 pending a corpus, 1 learned with a numerical rate, 2 numerical.

**AL2's own: about 11 values on top of the trunk's.**

**Toy constants (not design values):** 40 items, D 16, idiolect spread 0.2, reply noise 0.15, likelihood σ 0.35, drift 1/1,500, leak 0.004, gain 0.25, band 0.2, habit 0.05, β 3, efforts 0.2 and 0.6, C_fail 1, presupposition rate 0.08, sessions 20 and gaps 10 or 40, non-verbal novelty scale 16, γ 0.5.

---

## 9. Open, and what it cannot express

**Open:**
- Beating the strongest simple baseline. The pooled window ties or beats AL2 in E1, so a toy that only a learned latent can pass is still owed: far idiolects, many people, idiolects that change.
- Calibration of the forgetting law against a fixed prior.
- Conditional scoring of repeated acknowledgments.
- Learned repair value.
- Bid values toward non-uptaking partners.
- Recursion ("he knows I know").
- Whether `understood.cold` should be on.
- How the probe c is trained when presumptions are rare.

**What it cannot express:**
- being understood better than she meant herself (it still reads as a misreading);
- touch itself;
- grounding through a third party or a recording (excluded by presence);
- a bond kept by shared ground when *neither* the world drifts nor her state changes. Only then does it go quiet, and the band then decides.
