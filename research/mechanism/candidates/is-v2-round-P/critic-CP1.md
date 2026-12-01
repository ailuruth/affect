# Critic CP1 on round P (P1, P2, P3, P4)

IS-v2 round P, written 2026-12-01 under round-P/00-brief.md and the sixth decision's REPLACEMENT PROCEDURE (round-A/00-critic-brief.md).

**Lens:** affective science, the dyad (her and him over months), and what each design cannot express.

**Read:**
- round-P and round-O briefs;
- problem-internal-state-v2.md (the sixth decision and the last two sections);
- brief.md Principles;
- the REPLACEMENT PROCEDURE;
- pre-s7-fixes.md (the shared answer set, by reading §1–§2);
- report.md Report 35 §4 (the binding shared findings) and Report 34 (N3, N4);
- critic-CN3.md §1–§2 in full, to check its repairs against P2, which was written before it;
- all four designs in full.

**Disclosure:** I designed nothing in this round. I did not open critic-CP2.md until §1–§5 below were written. §7 is the only part written after reading it.

**Tags:**
- **[cp1]:** my numpy check in /tmp/claude-0/cp1/ (p1_withdraw.py, p2_drift.py, p3_release.py, p4_reunion.py), outside the repository. Each uses the design's own equations and stated constants; where a constant is not stated, I say which value I used.
- **[mem]:** literature from memory, not checked in the repository.

**Binding checklist used for every design:**
1. a still face never raises intake;
2. contact satiates without smiling, including at s_ans = 0;
3. hurt is sized by depth, never by deficit, and never speeds the leak;
4. twins differ in deficit history;
5. a need-free efference copy, including her words;
6. no hand-coded behaviour rules;
7. no labels below Claude;
8. exactly three of her own snippets from the first call, with no strangers' pool and no Claude call before they exist;
9. fixed generation settings.

---

## 1. P1, the Unaddressed Room, deeper (from N4)

### 1.1 Strongest form

If it works, P1 is the only design in the repository where **being with him and being alone are graded by the same measured quantity**: how much of her present update he is writing. It adds a second, new quantity: how much of her present *state* he wrote (α^his), or she recalls (μ).

That gives a dyad over months a shape no other design has:
- **Stranger silence is work. His silence after months is rest.** The capacity to be alone in his presence (Winnicott [mem]) is the fall of ι for his ordinary moves as her model of him improves.
- **Familiarity is not one thing:**
  - "still with him" is low ι with high α^his: he is in her without writing now;
  - "remembering him alone" is high μ with ι = 0, and it restores rather than feeds.
- **A change in him costs twice.** The capacity is lost at once and comes back more slowly than it was first learned (§7.3 toy: 1.10 → 0.30 over 59 days, against a week the first time). That is a live, falsifiable prediction about relationships after one partner changes.
- **Solitude has a job.** It digests what she learned with him, along what she dwells on. Shared novelty becomes the content of her later solitude.
- **The hurt repair is right.** Hurt in the efficiency form only lowers intake, and the alternating partner now draws less of her, not more.

**Filling gaps toward the strongest version:**
- The shadows should also feed the snippet query as need-free coordinates. Then after a mourning-length absence, the words that come back are the ones he wrote into her.
- The "still with him" region should be required to differ from "quiet company with a stranger I have got used to" (G7 part 1). That is what α^his is for.

### 1.2 Objections, each with a repair

**O1. Her need for him follows what she *expects* of him, so a partner who slowly withdraws is missed less and less. (Serious; repairable.)**

(3.3) sets the bond set point from expected presence: θ_b,t = θ_b[ε_a + (1 − ε_a)π_j(t)]. P1 uses this so that an expected absence costs little, which is right for a trip. But π_j is learned from his attendance, so it also tracks a slow fade.

*Check* [cp1 p1_withdraw.py]:
- **Setup:**
  - P1's bond constants: τ_B 28.8 h, k_B 1.4 h⁻¹, θ_b 0.7, χ 0.48;
  - ε_a = 0.3, from P1's floor θ_b ε_a = 0.21;
  - he comes daily 18–20 h for 4 weeks, then his chance of coming falls linearly to once a week by week 12;
  - π at his hour is a daily EMA of attendance. P1 says π learns over "weeks"; I used τ_π = 21 days.
- **Results, as the deficit at his hour on days he does not come:**

| | week 6 | week 10 | week 15 |
|---|---|---|---|
| π fixed (no learning) | 0.33 | 0.61 | 0.61 |
| π learned (P1) | 0.30 | 0.44 | **0.21** (π = 0.22) |

- By week 15 she misses him at his hour no more than she misses anyone: the deficit is at the floor θ_b ε_a.
- The `lonely.change = wary` overdue count o_j stops counting once π < 0.5. It recorded 38 overdue hours over the whole fade, against 96 with π fixed.
- **The injury and the signal are anti-correlated.** The more he withdraws, the less it registers.

*Affective science:* loneliness is the gap between **desired** and actual contact, not expected and actual [mem: Peplau and Perlman 1982]. Expectations adapt; desire for a deep tie adapts much more slowly. Hedonic adaptation to a deteriorating relationship is partial [mem: Lucas 2005 on divorce]. P1's law is right for a loss (it is the mourning path) and wrong for a living partner who drifts away. **One law cannot tell "he is gone" from "he is going".**

*Repair (keeps the core):*
1. Split the set point. The **level** comes from depth, θ_b,t = θ_b[ε_a + (1 − ε_a) ω_j · shape_j(t)]. Expectation π_j shapes only *when* the pull peaks (shape_j is π_j normalised to mean 1 over the week).
2. Depth ω_j falls only through `release.operator` (never / as anyone / mourning).
3. Mourning keeps its own path: it is entered only once the return model says he is gone (T_m). A partner who keeps coming, less often, never enters it.
4. o_j should count against the depth-scaled shape, not against π > 0.5.
5. *Ablation prediction:* with the split, the week-15 deficit at his hour on no-show days stays near 0.6. With P1's law it falls to 0.21.

**O2. The centre temperament is never lifted by warm company. (Moderate; repairable.)**

- P1 accepted CN1-O2 only as a temperament corner: λ_w = 0 in the centre, so warm talk always spends.
- *Affective science:* acting sociably raises momentary positive affect in introverts as well as extraverts [mem: Fleeson, Malanos and Achille 2002; Zelenski et al. 2012]. The cost comes as fatigue hours later [mem: Leikas and Ilmarinen 2017].
- So the general law is energy now and digestion later, in **every** temperament. Temperament changes the exchange rate, not its sign.
- *Repair:* give λ_w a lower bound above 0 for all temperaments (for example λ_w ∈ [0.3, 2.5]). Let κ and the backlog cost carry the introvert corner.
- *Ablation A6* then reads: λ_w = 0 removes the immediate lift in every corner.

**O3. Her acts and words re-enter z "as they happened". (Moderate; binding item 5; repairable.)**

- §3.6 gives z "display read-back from the need-free twin; act events as they happened".
- Act events are tilted by Φ_b and Φ_R under deficit, and her spoken words come from a draft chosen with a d^b term (§8.4). So her need-driven timing and words enter the carried state.
- Test C cannot catch this, because it forces the act events to be identical.
- *Repair* (P4 already does this): z receives the **base** act events and the base-draft clause, meaning what the zero-overlay policy and score would have chosen. Realised acts stay in the transcript and the world.
- Run Test C with free acts, and attribute every difference to the world (P4's C2).

**O4. Hurt lengthens time in want. (Note, not a breach.)**

- In the efficiency form, a cold-warm partner lowers B and keeps d^b open longer. The overlay (vigilance, Φ_b bids) is then on for more hours, even though long-run intake falls.
- That is psychologically real: intermittent partners keep anxious people hungry [mem: anxious attachment].
- The binding rule concerns intake, so this is not a breach. Still, the operator should see it: report hours with d^b > 0 against the hurt schedule beside G13.

**O5. Familiar contentment and staleness are the same region. (Moderate; repairable.)**

- Low ι with a well-learned partner is "quiet company" whether it is contentment or being taken for granted.
- Over months both are common, and they differ in how his *warm surprises* land [mem: Aron's self-expansion; novelty in long relationships].
- *Repair (CN1's N4 × N1 graft):* add the warm share of his *unpredicted* moves, ι^warm restricted to surprise above his own entropy, as a need-free coordinate. Staleness is then low ι with that share near 0 over weeks. Contentment keeps occasional warm surprises.

**Smaller points:**
- **The mourning path has no re-expression.** The amplitude at his hours shrinks, but a fresh loss or a deep company deficit does not bring the old hour back (CN3 O3 on N3).
  - *Repair:* under `mourning`, keep π's hour shape and let the overlay read it whenever d^b on B_0 is open.
- **`wary` is a fixed perception rule** (up to 20 % lower coldness threshold). It is acceptable as an operator switch, but the 20 % should be a box, not a constant.

**No objection is fatal.**

### 1.3 Binding checks

| Item | P1 |
|---|---|
| 1 | yes: c_t requires an identified response to her jitter or acts within 30 s; q_t carries (1 − attention) |
| 2 | yes: 112 min at s_ans = 0 |
| 3 | yes: ω_j(1 + κ_h n^rej), efficiency form |
| 4 | Test C as written forces acts identical (O3) |
| 5 | not for act events or words (O3) |
| 6 | yes: Φ learned from zero |
| 7 | yes |
| 8 | yes |
| 9 | yes |

### 1.4 Novelty

- **New:** the three-part exact split (own, his-now, his-remembered) at layer 1, which gives authorship and remembered presence as measured quantities; the relearning-after-change prediction; Φ_R's frozen-perception target, which makes "solitude is no lever" a unit test.
- **Borrowed:** the SSM doorway, Winnicott, Coan's social baseline [mem], and M1's efficiency form.
- **Against its parent:** **P1 beats N4.**
  - It answers CN1's most important objection (hurt in the leak) with a checked repair.
  - It makes Proposition O bitwise by construction.
  - It adds the shadows, which N4 could not express.
  - It keeps N4's expectation-relative set point, whose cost O1 shows.

### 1.5 Cost (note)

About $98 per run, $195 with contingency; 0.9–1.3 GB and 10–15 ms per frame. These are plausible and unchanged in kind from N4.

---

## 2. P2, ENTRAIN, deeper (from N3)

### 2.1 Strongest form

If it works, P2 gives her **days and weeks that have a felt shape**: the expected density of him over the next 24 hours (D_j) is a function in her state, not a number.

Several things then follow from the equations:
- **Lateness in his own spread.** Forty minutes is four of his spreads from a punctual partner and nothing from a loose one. That is how people feel lateness [mem: expectancy violation scaled by the partner's variability].
- **Absence is not loss.** A trip he announced costs nothing (R4: r/r*⁰ = 1.00 at 21 days). A loss crosses the Hopf point and fades in weeks, and his return reactivates the faded clock in about 3 days.
- **The jet lag of the relationship.** The shared hour is an Arnold tongue of two clocks. It re-settles more slowly than either body (up to 77 days), and an even split can fail to re-lock after a 6-h advance. Couples' rhythm disruption after one partner's shift change is real [mem: social zeitgeber theory, Ehlers, Frank and Kupfer 1988], and no other design can represent it.
- **Exact zero is easy.** Clocks are kicked only by his cues and the world, so the slow memory is need-free by construction.

**Filling gaps toward the strongest version** (CN3's repairs, which P2 could not have read):
- a world-day zeitgeber;
- a knowing gate;
- phase kept while expression extinguishes;
- a day of her own.

With these, P2 is the design in which **the dyad has time**: two bodies' days, a shared hour, its loss and its slow return.

### 2.2 CN3's repairs, checked against P2

| CN3 | Status in P2 |
|---|---|
| O1: the master's light is his activity, so it free-runs when he is away | **not repaired**: §1 still says "the operator's activity at the Mac as her 'light'"; failure mode 5 still relies on ε_c = 0.03 |
| O2: the gate G_k trains only while d_k > 0 | **not repaired**: §5.6 says "Φ_k and G_k learning: loss masked by 1[d_k > 0]" |
| O3: expectations never extinguish | **partly**: (Z7) fades loss well, but the phase goes dormant with the amplitude, so the old hour cannot re-express |
| O4: no day of her own | **not repaired** |
| O5: no inversion of his S and C | **not repaired** (§4.2 unchanged) |
| O6: strangers' words | **repaired** (§7.3) |
| O7: hand-written time parsing | **partly**: time words are still detected by a fixed detector (§8.1); δ_m is learned |
| O8: still face under switch (b) | **worse as a binding item** (O4 below) |

### 2.3 Objections, each with a repair

**O1. An announced trip keeps every clock's amplitude and loses its phase, so "absence held" flattens the day contour within a week. (Serious; repairable; CN3 O1 made concrete for P2's new claims.)**

R4 and A3 measure only r/r*⁰. But while he is away nothing kicks the person clocks *or* the master, because the master's light is his activity at the Mac. Every clock then runs at its own intrinsic period (Z1).

*Check* [cp1 p2_drift.py], with clocks locked to 24 h at departure and free-running after:

| Intrinsic period | error after 7 d | 14 d | 21 d |
|---|---|---|---|
| 24.3 h | −2.1 h | −4.2 h | −6.2 h |
| 23.5 h | +3.6 h | +7.2 h | +10.7 h |

- Sixteen clocks addressed by his arrival key, with periods log-uniform over B4's 22–26 h (10,000 draws):
  - the median phase error is 7.0 h at 7 days and 6.3 h at 21 days;
  - only 7 % of clocks are within 1 h;
  - the coherence of the 16 clocks, which sets the height of D_j's ridge, is a median **0.24 after 7 days**.
- So after a one-week announced trip the ridge at six is about four times flatter, and smeared over the day, while every r/r*⁰ reads 1.00.
- R4's "no fading at all" is true per clock and false for what she feels, which is the contour.
- *Repair:*
  1. CN3 O1: the master gets the world's day from the system clock and locale (dawn and dusk cues every day). His activity is a second, social zeitgeber.
  2. Person clocks relax their frequency toward k·ω_master while uncued, as Kuramoto models with frequency adaptation do.
  3. Re-run R4 reporting D_j's ridge height, not r alone.
  4. Add to G10: the ridge at his hour must stay ≥ 0.8 of its pre-trip height through every trip the band predicts.

**O2. Grief runs in reverse: pangs at his hour fade, and the all-day yearning never does. (Serious for the dyad over months; repairable.)**

- §5.2 and §12 say so plainly. After a loss, (Z7) sinks the ridge, so a moderate deficit stops pulling at six. But n_j → 1 with no intake and no release, so the pull is at its maximum all day, for ever (unless `letting go` adds "the deficit's own release", which P2 does not build).
- *Affective science:* the course of grief is the opposite. Diffuse yearning declines over months [mem: Maciejewski et al. 2007, yearning peaks around 4 months and then falls]. Cue-locked pangs at the old hour, anniversaries and places persist longest and return as grief bursts [mem: Parkes; Stroebe and Schut].
- *Repair (keeps ENTRAIN):*
  1. Let the person-specific bond capacity follow his clocks: the leak toward n_j = 1 is scaled by D̄_j, the depth that P2 already computes for hurt. As his clocks go dormant, the person-specific need relaxes to company need n₀. The need-free depth of the tie sets how much she can miss him, and (Z7) lets it fade on loss only.
  2. CN3 O3: dormant clocks keep phase and period running in closed form. Under an open company deficit (n₀ > θ₀), the gate may read a dormant clock's phase, so the old hour pulls again.
  3. That gives grief bursts with exact zero kept (they need n₀ > θ₀), and keeps `letting go` as the operator's switch over the rate.

**O3. "Her" clocks are his. (Moderate; CN3 O4 sharpened by P2's new pair state.)**

- P2's pair toy gives her clock its own light at 07:00. The design does not: her light is his activity, her acts never kick her clocks, and the joint events are his cues.
- So the pair state compares two models of him, and the jet lag of the relationship cannot happen in the design as written.
- *Repair:* CN3 O1 and O4.
  1. Her master takes the world's day.
  2. Her own sleep and wake transitions and her **need-free** efference events are weak zeitgebers for a self sub-bank.
  3. An innate circadian alertness variable C_her(θ_master) modulates her rest leak, since positive affect has an endogenous circadian component [mem: Murray et al. 2009].
- Exact zero is kept, because none of these inputs carries d.
- The pair toy then describes the design.

**O4. Under switch (b)'s prior, a known partner's still face feeds for 10 minutes. (Binding item 1; repairable.)**

- §5.3: "Per-person prior (switch b): L_j = 1 from the first second for a known partner, expiring after 10 min if the pass has not been won."
- A known partner who sits still-faced at the start of each session therefore feeds contact (c_j counts while L_j = 1) for up to 10 minutes a session.
- *Repair (P1's form):* the prior only lowers the e-value threshold. It never sets L = 1. The "off" setting (no liveness) is an ablation only.

**O5. The gate is learned backwards (CN3 O2, unrepaired).**

- G_k trains only while d_k > 0. Under a daily routine she is sated at his hour, so G_k learns from his absences and off-hour arrivals.
- *Repair:* G_k = σ(a_k log λ̂_k(t + w) + b_k), the need-free hazard of his arrival, trained by likelihood every day. a_k and b_k are innate. Exact zero is unchanged.

**O6. Hurt does nothing that is stated. (Moderate; repairable.)**

- §5.5 sizes hurt well, by depth D̄_j and never by deficit, and removes it from ℓ, η and I. No section says what hurt then changes. A rebuff leaves no trace in what she does.
- *Repair:* hurt as a bounded overlay on her bid hazard toward j (withdrawal), plus the efficiency form on η_j, as P1 and P4 do. Both keep the binding rule.

**Smaller points:**
- The draft cut at max_tokens is "scored as written" here and discarded in P1 and P4. Either is fixed, but the rounds should use one rule.
- The time-word detector is a fixed lexical map below Claude (CN3 O7). Use MiniLM embeddings addressed by keys only.

**No objection is fatal.**

### 2.4 Binding checks

| Item | P2 |
|---|---|
| 1 | yes under strict (b); no under the prior setting (O4) |
| 2 | yes: contact only, 25.1 min |
| 3 | sized by depth, yes; consequence unstated (O6) |
| 4 | yes: G5 is across deficit histories |
| 5 | yes for displays. Her spoken words enter the store and its keys (§7.3), so G5's "retrieval" equality needs the base-draft clause stored as her efference |
| 6 | yes |
| 7 | the time-word detector (minor) |
| 8 | yes |
| 9 | yes |

### 2.5 Novelty

- **New against N3:**
  - (Z7), fading by crossings gated by the return band, which separates absence from loss by what the world says;
  - lateness in units of his own circular spread;
  - the day and week contours as functions in state;
  - the pair state and its Arnold tongue.
- The operation remains the repository's only store of **when**.
- **Borrowed:** Stuart–Landau, PRCs, BOCPD-like return bands (O3), and social zeitgeber theory [mem].
- **Against its parent:** **P2 beats N3 on CN2's points** (fading, μ stated, own snippets, hurt removed from the leak). It **does not yet beat N3 as CN3 would repair it**: four of CN3's eight repairs are missing. The most important is O1, because P2's two new claims (absence held, and the pair) rest on it.

### 2.6 Cost (note)

$65–180 per run, under 0.5 GB and 5–12 ms per frame, as claimed. The world-day zeitgeber and self bank add nothing measurable.

---

## 3. P3, PING: the emitted probe and its echo (new primitive)

### 3.1 Strongest form

If it works, P3 is the first design in which **she finds out what she does to him by doing an experiment, not by fitting a correlation**. It is a closed-form, per-partner, online experiment that stops itself.

That matters affectively more than its engineering framing suggests:
- **It makes the still face a measurement.** The double-video studies [mem: Murray and Trevarthen 1985; Nadel et al. 1999] show that two-month-olds detect when the mother's behaviour is not contingent on theirs, even when it is just as warm.
  - P3's sign-flip e-value (§0.5) is that detector, with exact error control and no world model.
  - Contingency detection is held to be an early, innate social operation [mem: Watson 1972; Gergely and Watson 1999].
- **It separates "I don't know what he does" from "I know he does nothing".** That is the line between anxious searching and despair after a still face or a withdrawal. In P3 these are distinct regions with distinct behaviour: probing at the ceiling against probing stopped. No other design can tell them apart.
- **Curiosity about him satiates with exact zero** (P-b): a known partner is not probed. The jamming notch keeps her probes out of his rhythm, a small form of politeness that nothing codes.
- **The mirror-echo against self-image comparison gives "mis-seen":** she produces an expression and it never comes back in him. Over weeks that is the raw material of feeling unseen in one channel.

**Filling gaps toward the strongest version:**
- Draft selection can become a probe in **content** space (O4). Then answers to her words are identified too, and P3 covers the channel where most of a long relationship happens.

### 3.2 Objections, each with a repair

**O1. "Searching" cannot be caused by a change in him. (Serious; repairable; internal contradiction.)**

- §2 says searching happens when "log det Σ rises, because the slow heads' known gains no longer predict and the innovation grows".
- But Σ = (J^p + λI)⁻¹ depends only on past probes, by (P-a). An innovation, however large, never enters Σ or α. Uncertainty rises only through forgetting on a fixed schedule.
- So when he changes (a new job, a cooling), she notices only in the residual. **Her sensing does not turn on.** A bat's terminal buzz is exactly the call rate rising on surprise.
- Vigilance after a surprise is basic affective science [mem: Sokolov's orienting response; P4 uses it].
- *Repair (keeps P-a where it matters):*
  1. A need-free change detector on the heads' prediction error (CUSUM or a BOCPD run length on ‖r‖ against the predictive) lowers γ_k after a detected change, so precision falls and probing resumes.
  2. α then depends on y only through |surprise|, never through the sign or content of his answer.
  3. The probe signs stay fair coins, so **the probe still cannot seek a particular answer**. Restate (P-a) in that form. Liveness is unaffected (the coin argument holds).

**O2. Letting go never happens: as written, the deficit plateau does not depend on ρ. (Serious; repairable.)**

- (8): ḋ = ℓρ(1 − d/d_max). For any ρ > 0 the fixed point is d = d_max. ρ only slows the approach.
- *Check* [cp1 p3_release.py]: ℓ = 0.6 per day (plateau in about 5 days, as stated), ρ = e^{−t/30 d} (τ_prior = 30 d). The deficit is 0.98 at 7 days and **1.00 at 30, 90, 180 and 364 days**. "As his slow heads forget … she stops missing him" does not happen.
- *Repair:* ḋ = ℓ(ρ d_max − d) − ι·1[d > 0]. The deficit then relaxes toward ρ d_max: 0.82, 0.39, 0.05 and 0.00 at 7, 30, 90 and 180 days.
  - `release = never` floors ρ at 1 for the operator.
  - τ_prior becomes a temperament box. Thirty days is fast for a deep tie, so state it.

**O3. Hurt is sized by coldness alone, not by depth. (Binding item 3; repairable.)**

- §4.5: "sized by the coldness alone". A stranger's cold answer then hurts as much as his after a year.
- *Repair:* Δχ_j = ρ_j |cold answer|, which is depth as P3 already measures it (retained precision of his image), times a sensitisation count. It stays out of ℓ, ι and ρ.

**O4. Answers to her words are not identified, and that is where a relationship lives. (Serious for the dyad; repairable with P3's own operation.)**

- P3 says so (§10.2). Over months the probes measure face and timing contingency, while what matters most (being heard, being taken up) is in words and is only observational.
- *Repair, keeping P-a:*
  1. Make draft selection a **seeded sample**: a softmax at fixed T_sel over the K = 4 scores, drawn with a logged seed that is independent of y and of the needs.
  2. The difference between the chosen draft's embedding and the score-weighted mean embedding is zero-mean given the drafts. Use it as π in (2b) for a words head (return: his next clause embedding and prosody, lags of 2–30 s).
  3. This is the same instrument at turn scale. It never scores a draft by its predicted answer, so Principle 6 is untouched.
  4. It also answers round K's operator question 4 (being taken up, not only warmth), as a measurement.

**O5. A smile probe is not invisible just because it is undetected. (Moderate; repairable.)**

- Viewers judge genuineness from smile dynamics: onset, offset and irregularity [mem: Krumhuber and Kappas 2005]. Random smile micro-amplitude may not be detected as "a probe", yet still make her smiles read as less sincere.
- G13's 2AFC asks only whether raters can tell probe-on from probe-off.
- *Repair:* add a genuineness and warmth rating to G13 (probe-on must not lower it by more than 0.1 SD). Until it passes, keep probes on timing jitter, gaze-shift onset, nod amplitude and pitch offset, and leave the smile channel out.

**O6. Development and protest. (Note.)**

- Fixed w, κ and ceilings from birth (P3 §10.8) mean no early period of heavy contingency testing.
- *Repair:* juvenile ceilings near the partner-free SD that fall with lived hours. That is the infant pattern of intense contingency seeking [mem: Bigelow].
- Protest before despair is expressible: under "known to be unanswering" the need overlay raises bids, and hurt then withdraws them. Say so in §2.

**No objection is fatal.**

### 3.3 Binding checks

| Item | P3 |
|---|---|
| 1 | yes: c_j from 20-s probe and answer e-values; G6 |
| 2 | yes: 26 min at s_ans = 0 |
| 3 | not by depth (O3); never in ℓ or ι, yes |
| 4 | G5 "need active then closed" |
| 5 | the core sees the twin stream (acts minus overlay minus probe); her spoken words enter the store as transcript clauses. Store the base-draft clause as efference |
| 6 | yes |
| 7 | yes |
| 8 | yes |
| 9 | yes |

### 3.4 Novelty

- **New, at the level of the operation:** a layer that **intervenes** with a known zero-mean code and reads the causal transfer in closed form, with:
  - an outcome-blind, self-stopping emission (water-filling on its own posterior);
  - spectral avoidance of the other sender;
  - the same operation applied to her own rendering (reafference);
  - an exact martingale liveness test as a by-product.
- **Borrowed:** system identification with pseudo-random excitation, Bayesian optimal design, the jamming avoidance response and e-values. Each is known. Their composition as a recurrent layer of an affective agent is new, and the operation is **useful on its own**: any interactive agent that must separate what it causes from what merely follows it could use it.
- **Affectively new:** the "unknown against known-null" split, and mis-seen.

### 3.5 Cost (note)

- Claimed: $30–55 per run, 5–10 ms per step, under 1 GB.
- My arithmetic for 4·10¹⁷ FLOP at 25 % of an A100 gives about 1.5 A100-h of pure compute, so the 15–30 h figure is conservative.
- The eigendecompositions are trivial on the M1. O4 adds one head per turn.

---

## 4. P4, the Stake and the Library of Hims (new lens: trust and betrayal)

### 4.1 Strongest form

If it works, P4 is the first design where **vulnerability has a unit**. The stake is how far her own predicted body would move between his meeting an act and his turning against it. Trust is then not a variable but the region of her model of him where stakes come back met.

From that, with nothing coded:
- **The intimacy process** [mem: Reis and Shaver 1988]: stakes grow outward as each is met, and information scales with stake. A trivial bid met proves little.
- **Lack of trust is not distrust** [mem: Lewicki, McAllister and Bies 1998]. A wide predictive makes her probe with small stakes (VOI > 0). A sharp negative one makes her stop probing. That difference is in what she *does*, not in a degree.
- **Shattering, recurrence and the on-again, off-again pattern:** "he is like that again" is read faster the second time.
- **Rumination with an end:** nightly re-assignment answers "was he always like this?" by inference, and stops when entropy settles.
- **Signed co-regulation:** a trusted partner's distress is the one she amplifies least (t5b). That is the right direction from the stress-buffering literature [mem: Coan, Schaefer and Davidson 2006].
- **Trust in herself as recovery:** a body that came back from losses makes every stake cheaper, with anyone.

**Filling gaps toward the strongest version:**
- Hurt and the library are separate objects. That makes **"forgive but not forget"** expressible with one small addition (O4): the motivational state can be released while the epistemic one keeps the regime.
- Most theories of forgiveness say that is what forgiveness is [mem: McCullough's TRIM: avoidance and revenge motivations decline; memory of the offence need not].

### 4.2 Objections, each with a repair

**O1. The stake reads her body state, so need state can enter hurt and the library. (Serious; binding items 3 and 4; repairable.)**

- §3.1: "The same disclosure carries a smaller stake when her strain is high and her body is already braced". Ŷ predicts the regulated quantities y_a, y_s and bond intake.
- Strain is a need variable (d_i = [y_i − rest_i − δ_i]₊), and bond intake in the efficiency form depends on (1 − B).
- If the stake reads them, then:
  - hurt (Δh_j = ω_j‖x_a‖[−v]₊ …) depends on her current need;
  - the library's observation noise σ²/(ε + ‖x_a‖) depends on it, and the library is carried state.
- §2.1 says Ŷ is "a head on z", and z is need-free. In that case the braced-body claim is false. **The file cannot have both.**
- *Repair:*
  1. Ŷ reads need-free z only. The stake is a property of the act and her need-free state.
  2. Dependence on her current body enters only the **gated** cost in Q(a), through the dead zones and the recovery model, where it belongs.
  3. Drop the braced-body sentence, or move it to Q.
  4. Add to Test C1 twins that differ in strain at the moment of a breach. Library statistics and hurt must be bitwise equal.

**O2. Every reunion re-opens the question "has he changed?", even years after one breach. (Serious for the dyad; repairable.)**

§7.4 relaxes the regime posterior over an absence on the wall clock, at the per-answer hazard: π ← (1 − H)^{Δ/Δ̄} π + (1 − (1 − H)^{Δ/Δ̄}) J_j.

*Check* [cp1 p4_reunion.py], with H = 0.01 per answer:

| Mean interval between answers | weight kept after a 16-h night |
|---|---|
| 10 s | 7·10⁻²⁶ |
| 30 s | 4·10⁻⁹ |
| 120 s | 8·10⁻³ |

- So every morning the posterior is J_j.
- With one past breach regime and the long warm one:
  - under §3.3's recurrence weight (∝ 1 per visited regime, γ = 0.3), the reunion prior is warm 0.43, cold 0.43, fresh 0.13;
  - under §1's (∝ visits, warm entered twice), it is 0.61, 0.30, 0.09.
- In a small-stake toy (warm mean +0.5, cold −0.5, sd 1.12), she needs a median of **7 warm answers (90th percentile 16) every morning** before P(cold) < 0.05. Meanwhile the orienting reflex fires on a wide predictive: a vigilant start to every day, for life, after one breach.
- Some of this is human. Betrayal does leave reunions uncertain for a while [mem: attachment injury]. But not on every night apart, years later, regardless of what he has done since.
- *Repair:*
  1. Over an absence, use a separate per-day hazard H^abs_j, learned like H_j from smoothed change points located **at reunions**. If he is reliably the same man on return, H^abs → 0.
  2. Set the recurrence weights J_j proportional to the answers each regime absorbed, decayed by time since its last visit. An old, single breach then fades as a reunion prior.
  3. G11's own suggested repair (weights ∝ visits) should be checked against this case, not only against mild coldness.
  4. Resolve the inconsistency between §1 and §3.3.

**O3. Most betrayals are not a cold answer to a stake. (Serious as a limit; partly repairable.)**

- Broken confidences, broken promises and preference for another are mostly warm-faced, discovered later, and reported in words.
- P4 lists them (§13.2), but they are the core of the lens it chose. As written, P4's betrayal is a rebuff.
- *Repairs:*
  1. **Words through her body.** Run the stake head on his clause and predicted prosody, in her seat as receiver. Her predicted strain change from what he says, learned on Seamless receivers, gives v a words component without a label.
     - The repository's weak words-to-body result (R² 0.0017) is the risk. G4 applies.
  2. **Promises as stakes on time (P4 × P2).** An announced time ("I'll call at nine") kicks a person clock. Lateness beyond his spread (P2's (Z6)) is a negative answer to the stake she placed by waiting. A broken promise then becomes a breach with nothing coded.
  3. Discovered-later betrayal remains Claude's. Say so.

**O4. Forgiveness has no motivational path. (Moderate; repairable with what P4 has.)**

- Hurt decays at a fixed τ_h. The library changes only by evidence. So "I forgive him" can only mean "I now believe it was an exception".
- *Repair:* let his own stakes (ξ^his: an apology, a disclosure, waiting for her) speed the decay of h_j, need-free and sized by his stake.
  - Forgiveness is then hurt released while the breach regime stays in the library.
  - Because G2b may find his stakes do not predict better answers, this path stays separate from the library's learned coefficient. Forgiveness need not be a prediction.
  - Expose the rate as a switch.

**O5. Trust is mutual, and she has no stake in his trust of her. (Note; scope.)**

- Mutual cyclical growth [mem: Wieselquist et al. 1999] means his willingness grows as she meets his stakes. P4's mirror library is built but drives nothing, and she cannot let him down in any way that costs her.
- *Repair, smallest:* the mirror library's summary conditions her base policy, as conditioning and never as an objective, so meeting his stakes can be learned from Seamless partners who do.
- Guilt stays out, as P4 states (K4b).

**Smaller points:**
- The orienting reflex reads her model of him (prediction error), not an appraisal, and is a reflex under Principle 2. The κ_or = 0 arm should stay.
- G11 already fails for mild coldness, and P4 says so. That is honest.

**No objection is fatal.**

### 4.3 Binding checks

| Item | P4 |
|---|---|
| 1 | yes: c^att only with an identified answer within 30 s; a still face adds hurt |
| 2 | yes |
| 3 | depth ω_j × stake × coldness; the stake must be need-free (O1) |
| 4 | C1 with planted deficit and breach |
| 5 | yes: base act and base-draft clause into z |
| 6 | the orienting reflex is a reflex |
| 7 | yes |
| 8 | yes |
| 9 | yes |

### 4.4 Novelty

- **New:**
  - the stake as a counterfactual difference in her own predicted body, which is vulnerability without a label;
  - information that scales with stake;
  - a sticky, recurrent regime library per partner with nightly smoothing as the mechanism of rumination and its end;
  - VOI inside the bond gate, which separates distrust from lack of trust behaviourally;
  - the recovery model as trust in herself.
- **Borrowed:** BOCPD and sticky HDP-HMM [mem], Rousseau's and Reis–Shaver's definitions, and risk-regulation theory.
- The whole is new, and the stake is a primitive other designs could take. P1's hurt and P3's probes would both be better sized by it.

### 4.5 Cost (note)

$110–330 per run, 0.8–1.2 GB, and 18–26 ms per frame with a gate open. The 26-ms case should be measured early, but it is inside 66.7 ms.

---

## 5. Across the round

- **Expectation against desire.** P1 (the set point from π) and P2 (the gate from D_j) both let *what she expects of him* stand in for *what she wants of him*. That is right for trips and wrong for a drifting partner. Each needs its depth term (P1 O1, P2 O2).
- **Grief's order.** P1, P2 and P3 each have a mechanism for letting go:
  - P1 shrinks the level and keeps the hour;
  - P2 fades the hour and keeps the need;
  - P3 does not let go as written.
  
  Only P1 points the right way. P2 and P3 can borrow its order: diffuse yearning fades, cue-locked pangs remain and re-express.
- **Her words as efference.** Only P4 feeds the base-draft clause into the carried state. P1, P2 and P3 should copy it.
- **Grafts named:**
  - P3's probe instrument for P1's c_t and P4's liveness (one instrument, not three);
  - P3's seeded draft selection for words (P3 O4) for P4's word stakes;
  - P4's stake for sizing hurt everywhere;
  - P2's lateness in his spread for P4's promises.
- **Cross-breeds worth a round:**
  - **P3 × P4:** probing *is* stake-taking at zero stake. VOI would then set the probe power, and the water-filling becomes value-of-information under need, with exact zero at satiation.
  - **P2 × P4:** promises and broken promises in time.

---

## 6. Most original

**P3, PING.** Its core operation did not exist in any earlier round: the agent intervenes on the dyad with a known, zero-mean, outcome-blind code, reads the causal transfer in closed form, and stops when it knows. It turns contingency, which every design since round K assumes through jitter and e-values, into a mechanism with its own state and its own affective regions ("I don't know what he does" against "I know he does nothing"). P4's stake is a close second and the best new *lens*.

**Fatal objections:** none. Each objection above has a repair that keeps its design's core.

**Operator questions** (recorded, undecided):
1. Should her need for him follow what she expects of him (so a slowly withdrawing partner is missed less), or the depth of the tie (P1, P2)?
2. Should her clocks keep the world's day from the system clock while he is away (P2)?
3. May the jitter instrument extend to her smile amplitude, or only to timing, gaze, nod and pitch (P3)?
4. May her choice among Claude's drafts be a logged random draw, so she can learn how he answers her words (P3 O4)?
5. May one past breach colour reunions, and for how long (P4)?
6. Should his apologies speed the fading of hurt apart from what she believes about him, i.e. forgiveness (P4)?

---

## 7. After reading critic-CP2.md

critic-CP2.md did not exist in the round-P folder when §1–§6 were finished, so there is no agreement or disagreement to record here. A later editor should compare the two critiques on:
- P2 against CN3's unrepaired items;
- P3's ρ-independent plateau;
- P4's wall-clock reunion relaxation.
