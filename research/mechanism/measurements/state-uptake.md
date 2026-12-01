# Measurement M6: does the engine's own state predict how a listener's uptake varies within a session, and does need-conditioned attention add? (version 2.1, 2026-12-01)

**Status.** Version 2.1 applies the re-check of version 2 (§11). Version 2 applied the spot-check of version 1 (§10), and version 1 applied fixes 4 and 9–12 of candidates/critique-cascade-round-2.md. **Handed off** as to-test/state-uptake.md.

**Purpose.** The decisive measurement for cascade candidate A′ (candidates/cascade-round-2.md), and reading B's condition 1. It asks two things:
- whether the **engine's** state predicts a within-person residual of a listener's move onsets, beyond her partner's content, his features, her own history and time in the session;
- whether a query formed from the engine's needs **selects** among the partner's contributions better than a learned constant query does, beyond scalar uptake. That is A′'s novelty.

**What it tests, honestly stated.**
- **n_t is the engine's day-1 state,** run causally on each recorded listener's factual inputs and acts, with his face inputs held at his neutral (§2).
- **It is not a K3 shadow.** A recorded listener has no shadow. Her acts were influenced by her partner's face, which the own-history baseline absorbs.
- **No per-person learning** by the engine is involved.

## 1. Outcomes, units and the likelihood

**Data and clock.**
- Seamless splits_v3, naturalistic (deciding) and improvised (a replication).
- Speech by VAD ∪ words (D154).
- 100-ms frames.

**Two onset processes, each its own binary discrete-time hazard.** V and F may start in the same frame.

**(V) Voice onsets.** The first frame of her VAD ∪ words speech after at least 1 frame without it.
- **Mark:** log duration of the segment, by a conditional Gaussian.

**(F) Face onsets.** From a learned changepoint model, fully specified:
- **The model:** per channel group, a two-state Gaussian HMM on that group's rank-normal signal. The six groups are those of M3: smile; brow; lids; head pitch and yaw as 1–4 Hz log power; gaze as the deviation norm.
- **Fitting:** rank-normalised per person over her listening frames, which are frames with no VAD ∪ words speech of hers, with a 0.5-s margin. The HMM is fitted on train, in fold.
- **The excursion state** is the state with the larger variance. That is the general learning bias declared for "excursion"; no state is hand-chosen by content.
- **The posterior** is filtered, forward only, so it is causal.
- **The onset** is the first frame where any group's excursion posterior crosses θ_F from below.
- **The mark** is the peak excursion over the triggering group's next 2 s, with the group's identity as a categorical mark.
- **θ_F:** the primary value is **0.5**, with {0.3, 0.7} reported.

**At risk.** A process is not at risk while inside its own segment or excursion. Its at-risk state ends when the triggering group's posterior falls below θ_F.

**Likelihood.** The sum of V's and F's Bernoulli hazard log-likelihoods over at-risk frames, plus the mark likelihoods.

**Primary readout.** Held-out log-likelihood **per onset event** (nats per event), summed over V and F. V and F are also reported separately.

## 2. Inputs

| Input | What | Type |
|---|---|---|
| z_{t−1} | frozen turn-model frame features, **lagged one frame** so no in-frame audio predicts the onset. From MaAI `en_kyoto` (CPC). "Never saw Seamless" is to be verified from its model card or paper and cited in the seal; its loader's "not updated from initial value" warnings (research/build/timing-model.md) are recorded. Stored on the Mac only (**operator decision, §8**) | population context; hears both people's raw audio, so it also carries his prosody |
| τ_t | elapsed time in the interaction, and the interaction's position in the session if available, as cubic splines | time |
| h_t | her own history: V and F onsets and marks over the last 60 s **and** a slow summary over the whole interaction so far (counts in 60–300 s and > 300 s) | own |
| c_t | his content: e64 of his last 16 speech segments within 30 s, with their end times | T |
| f_t | his features for the same segments: his voice numbers (F0, energy, D95) and his face-group excursion posteriors | F |
| ℓ_t | the build core's word-derived quantities: L_d's inputs, and q̂, **pinned in the seal to the F24.v2 fit's form** (D160). **Refitted in fold** | T (population-fitted) |
| n_t | **the engine's state:** B_T and B_F, run causally on her factual inputs (his words from Seamless **transcripts** through the STT normaliser, his timing, her factual acts up to frame t−1), with **his face inputs held at his neutral b_id**. Day-1 population maps (Λ, the gate, L_d, q̂ reader), **all refitted in fold**. **Centred per person, without leakage:** for each scored block, her mean n is computed on her **other** blocks (as the intercept is) and subtracted. People with a single interaction are scored with the population intercept and the population mean of n, and reported separately. Any q̂-derived terms are removed from n_t (they are in ℓ_t) | engine |

**Declared constants.** The ones that matter have a reported sweep; the rest are fixed and declared:

| Constant | Primary | Sweep |
|---|---|---|
| segments | 16 | {8, 32} |
| window | 30 s | {15 s, 60 s} |
| own-history window | 60 s | {30 s, 120 s} |
| θ_F | 0.5 | {0.3, 0.7} |
| C3 block length | 60 s | {30 s, 120 s} |
| e64 PCA width | 64 (D126) | – |
| listening-frame margin | 0.5 s | – |
| mark window | 2 s | – |
| voice-onset gap | 1 frame | – |
| slow own-history bins | 60–300 s, > 300 s | – |
| elapsed-time splines | 4 knots, at train-side quantiles of interaction time | – |
| 1–4 Hz power | causal 2-s window | – |

## 3. Arms (nested; the parameters are matched where stated)

**Every arm** has:
- the population hazards on z_{t−1};
- τ_t;
- per-person intercepts, handled as in §5.

| Arm | Contents | Role |
|---|---|---|
| **A0** | population + τ_t + h_t | population, time, own history |
| **A1** | A0 + c_t (by attention with a learned constant query) + ℓ_t | content-matched baseline |
| **A2** | A1 + f_t | + his features. A2 − A1 is the partner-driven part beyond content, an underestimate because z also carries his prosody; stated |
| **S1** | A2 + n_t, linear per process | **the engine's state, scalar uptake** |
| **C1** | S1 + attention over his speech-segment tokens, with a **learned constant query** | the attention control |
| **S2** | S1 + the same attention, with the query **formed from n_t**; values and key dimensions matched to C1 | **need-conditioned selection** |
| **C2** | A2 + a GRU of n_t's width, trained end to end on the **same inputs the engine reads**: Seamless transcripts through the normaliser, his timing, her factual acts. It reads no z, no f and no face | capacity control for S1 |
| **C3** | S1 with n_t replaced by a **block permutation** of n_t: blocks of 60 s permuted within the interaction, with no wrap-around and τ_t kept true | the time-structure control |

**Tokens.** The tokens are his **speech segments** only. A face excursion of his with no speech segment creates no token. That is a declared data-type guard.

## 4. Contrasts and pass rules

| Contrast | Question | Pass | Null | Otherwise |
|---|---|---|---|---|
| **Q3a = S1 − A2** | does the engine's state predict the within-person residual? | lower bound > m, **and** S1 − C3 lower bound > 0, **and** S1 − C2 lower bound > −m/2 (non-inferior to the capacity control) | upper bound < m | "real but small" if lower bound > 0 and upper bound < m; else inconclusive |
| **Q3b = S2 − C1** | does a need-formed query select better than a constant query, beyond scalar uptake? | lower bound > m_b | upper bound < m_b | as Q3a |
| **R1** (report) | S1 − C2 | – | – | "the engine's state is no better than a learned summary of its inputs" if the upper bound < 0 |

## 5. Statistics, pre-registered

**Cross-fit and leakage.**
- The decision is a sealed 5-fold person-disjoint cross-fit on splits_v3 train (D154).
- **Every interaction of a held-out person is excluded from the training folds, in both roles.**
- Every fitted part is refitted in fold: the population heads, the HMM, the e64 PCA, the day-1 maps, ℓ_t, the attention, and C2.

**Per-person intercepts for held-out people.** Each held-out person's interactions are split into blocks. The intercept is estimated on her other blocks, and scored on the held-out block (leave-one-block-out within person, blocks of whole interactions). So "within-person" is enforced, and n_t's centring is consistent with it.

**Minimal effects, from stage A, named in the seal.**
- **m:** the shift in log-hazard that moves a person's **within-interaction** voice-onset rate by **10 % of the train-side within-person p10–p90 range** of interaction-level onset rates. Its nats-per-event value is computed by gate G1.
- **m_b:** the shift that moves **the share of her onsets that follow his most recent segment rather than an earlier one** by 10 % of its train-side within-person p10–p90 range across interactions.
- **Both values are fixed before the seal.** They are converted to nats per event in the **stage-B pilot**, by planting into a 10 % train subset, and written into the seal. Gate G1 then checks recovery at those sealed values.

**Gate G1 (known truth, planted into real trajectories).**
- **Into a fitted A2 model's simulated onsets,** plant effects driven by the **real, centred n_t trajectories**, scaled to m (for Q3a) and m_b (for Q3b; an attention effect through a fixed query direction), and 0.
- The simulator reuses the real z, τ, h, c, f and n, so the inputs are consistent.
- **Pass:** bias within ±20 %, and 95 % coverage in ≥ 90 % of 200 replicates. The MDE80 is written.
- A null is reported only where MDE80 ≤ the minimal effect.

**Gate G2 (pipeline).** A0 beats the population model without h_t on held-out log-likelihood (lower bound > 0).

**Pilot power, outcome-blind.** Before sealing, G1's MDE80 is estimated on a 10 % train subset with **planted effects only**, so no real arm is compared. That sets whether Q3a and Q3b are decidable. If either MDE80 exceeds its minimal effect, that row is declared "undecidable in these data" in the seal.

**Intervals and multiplicity.**
- A person-cluster bootstrap: 2,000 resamples, seed 0.
- Holm across Q3a and Q3b, applied as **interval levels**: each row's one-sided interval is widened to its Holm-adjusted level.
- Every other readout is a report.

**The cloud session's predicted values (pass, null or "real but small"):**

| Row | Prediction |
|---|---|
| Q3a | real but small |
| Q3b | null, or undecidable by design |
| R1 | the engine's state is not better than C2 |

## 6. What each outcome decides (every case covered)

| Outcome | Design action |
|---|---|
| G1 or G2 fails, or a row is undecidable | Fix, or record as undecidable; nothing concluded on that row |
| Q3a or Q3b inconclusive (including Q3a's lower bound > m while its C3 or C2 condition fails) | Nothing concluded on that row. A failed C3 condition is reported as "time structure, not state"; a failed C2 condition as R1 |
| Q3a null | The engine's day-1 state does not predict within-person uptake at this grain. A′ is not built. Timing is the population model plus per-person intercepts (not new; reported). The state reaches timing only through innate settings |
| Q3a real but small | As null for A′ (no measured bottleneck worth a mechanism), with the size recorded. A per-process scalar uptake may be added as a component, if the operator wants it |
| Q3a passes, Q3b null or real but small | A scalar per-process uptake from the state is a **component**. A′'s selection is not built |
| Q3a passes, Q3b passes | A′ has its measured bottleneck. It is built with the critique's fixes 1–3 and 5–8, then tested against these arms at matched parameters, with its own hand-off |
| Q3b passes, Q3a not | Selection matters without a scalar effect. A′'s selection part is built alone and tested; reported as unexpected |
| R1: S1 below C2 | The engine's state is a weaker summary of its inputs than a learned one. Reported to the operator as a finding about the build core's state, before any coupling is built on it |

## 7. What to build, in what order (each stage refuses until the previous is written)

| Stage | Work |
|---|---|
| A | Outcome-blind set-up on train: event counts per process and stratum; the HMM fit; within-person rate ranges for m and m_b; the en_kyoto provenance; the disk check (§8); a timing run |
| B | Pilot power by planting (outcome-blind); then the seal: arms, contrasts, m, m_b, gates, Holm, pass and null rows, constants and sweeps, predictions |
| C | Gates G1 and G2 |
| D | Train cross-fit readouts, committed |
| E | Test, once |

## 8. Data, needing the operator (put to him in report.md; the build session adds it to questions.md)

- **Storing the turn model's frame features** (CPC embeddings) of Seamless audio on the Mac.
  - **Size:** about 20 GB at fp16, under the ignored research/data/, never committed and never uploaded.
  - **Disk check:** stage A checks that this fits D155's 40-GB engine cap with the 26-GB free floor kept. If not, features are stored at reduced width (a PCA fitted in fold) or for a subset, as stated.
  - **Why it needs him:** these are embeddings of other people's voices, beyond D95's voice numbers.
  - **If he declines:** z is replaced by population hazards on VAD ∪ words timing only. Stated as weaker.
- **Voice numbers** (F0, energy) for both people: D95, file by file.
- **No cloud upload is needed.** M6 runs on the Mac.

## 9. Rules

- **Labels:** none. Onsets come from VAD ∪ words and a learned changepoint model; marks are continuous or the group's identity; no classes.
- **Q15:** a measurement of people. Nothing fitted here is loaded by the engine.
- **Budget:** within machine.md. The time is stated after the timing run.

**Where to write the result:** research/mechanism/results/state-uptake.md.

## 10. Map of the spot-check's fixes (version 1 → 2)

| Fix | Where |
|---|---|
| 1. Contrasts rebased: S1 = A2 + n; C1 = S1 + constant query; S2 = S1 + need query; elapsed-time splines; n centred per person; block-permuted C3 with no wrap; z lagged one frame; slow own-history summary | §2, §3, §4 |
| 2. n_t defined (B_T and B_F with his face at neutral, factual acts, no shadow claim); C2 on Seamless transcripts | §2, §3, intro |
| 3. Two binary hazards; the HMM fully specified; held-out intercepts by within-person blocks; primary constants declared with sweeps | §1, §2, §5 |
| 4. Day-1 maps, L_d and q̂ refitted in fold; held-out dyads excluded in both roles; en_kyoto provenance to be cited | §2, §5, §7 |
| 5. m and m_b from stated within-person train ranges; G1 planted into real n_t with an attention plant; pilot power; Holm as interval levels; rows cover every case, including the prediction | §4, §5, §6 |
| 6. The operator question, with the disk check: in report.md and §8 (the search session cannot edit questions.md) | §8 |

## 11. Map of the re-check's fixes (version 2 → 2.1)

| Fix | Where |
|---|---|
| m_b's quantity defined; m and m_b converted to nats in the stage-B pilot and sealed | §5 |
| Centring mean of n on the person's non-scored blocks; a rule for people with a single interaction | §2 |
| §6 row for inconclusive outcomes | §6 |
| q̂ pinned to the F24.v2 fit's form; the remaining constants declared, with sweeps for the ones that matter | §2 |
| "u−1" corrected to frame t−1 | §2 |

## Amendment v2.2: the face-onset HMM's input transform (2026-11-30T23:32:07Z; before any outcome is compared)

**Why.** Stage A part 7, on a 40-person pilot, found the following:
- the rank-normal transform makes each group exactly Gaussian;
- a two-state Gaussian HMM on Gaussian data then splits it into equal-variance halves;
- so "the state with the larger variance" picks a half, not an excursion: about 16 "onsets" per minute, three groups taking their **low** half.

The spec's own intent (§1: "excursion") was lost through the transform, not through the data. Per-person standardisation in the pilot restored a narrow calm state and a rare wide state for smile, brow, lids and gaze.

**The change (replaces "rank-normalised per person" in §1):**

1. **Robust per-person standardisation for every group:** (x − median) / (1.4826 · MAD), both taken over her listening frames.
   - Robust, so that her excursions do not set her own scale.
   - Fitted per person on her listening frames; nothing outside her own data, so no fold issue.
2. **Head pitch and yaw:** 1–4 Hz **power** (not log power), then the same robust standardisation. A nod is a heavy-tailed burst of power, and the log removed that tail.
3. **Unchanged:**
   - the larger-variance state is the excursion (the declared learning bias);
   - θ_F, onsets, marks, the at-risk rule, the folds.
4. **A declared guard against a group with no excursion,** fixed now before the full run. For each group, per fold, the training-side fit is reported as calm sd, excursion sd and excursion share. A group whose fit has **an excursion share > 0.45 or an sd ratio (excursion / calm) < 1.5** is reported, and **does not trigger F onsets** in that fold. Its posterior still enters f_t as a feature.
   - Reason: such a fit is a regime split, the failure this amendment repairs, and not an excursion.
   - The threshold is declared here, once. It is not tuned on any outcome.
5. **Reported before stage B:**
   - the F onset rate per minute after the change, per stratum;
   - its within-person p10–p90 range, by the same method as m.

   The F process enters M6's tests as specified. If the planted pilot (stage B) shows F rows are undecidable, the seal says so.

**What this does not change:** nothing involving V, m, m_b, the arms, or the contrasts.

**Lesson (README lesson 10):** a transform that makes a signal Gaussian removes the very structure a two-state mixture is meant to find. Specify the mixture on a scale where the event of interest is in the tail.

## Amendment v2.3: the primary readout weights V and F equally (2026-11-30T23:48:56Z; before the seal and before any arm is compared)

**Why.** Under v2.2, stage A part 8 measured:
- F onsets at about 25 per minute (naturalistic 24.8, improvised 22.9), about half of them short gaze shifts;
- **[corrected in v2.4: the next line confused V's margin with V's rate. V onsets run at about 10.6 per minute, so F is about 2.3 times V and about 70 % of events, not 97 %.]**
- V onsets at 0.82 per minute.

The primary readout as written ("nats per onset event, summed over V and F") would therefore be about 97 % F, and half of that gaze. Meanwhile m was defined on V. Q3a and Q3b would in effect test gaze timing, at a margin set for voice. Neither was intended.

**The change (replaces §1's primary readout and §5's margin conversion):**

1. **The primary readout:** the **equal-weight process average**,
   ℓ = ½ (held-out nats per V event) + ½ (held-out nats per F event).
   Each process is scored on its own events, and each process counts once.
2. **Margins in that metric:**
   - **m_V** = 0.82 V onsets per minute (stage A part 3);
   - **m_F** = 0.99 F onsets per minute, 10 % of the within-person range of F rates, by the same method (part 8). Improvised: 0.80 and 1.04.
   - In the stage-B pilot, each is converted to nats per event by planting into its own process.
   - **m = ½ (m_V in nats) + ½ (m_F in nats).**
   - m_b is planted into both processes the same way, then averaged.
3. **The decision rows** Q3a and Q3b use ℓ and these margins. The Holm family stays at two.
4. **New report rows (not decision rows):**
   - Q3a and Q3b per process (V; F), each at its own margin;
   - for F, per triggering group (the categorical mark: gaze, brow, head pitch, head yaw, lids, smile), as nats per event of that group.

   So it is visible whether an F effect is gaze alone.
5. **Unchanged:**
   - the F definition (v2.2);
   - θ_F;
   - the arms, controls, gates and bootstrap.

   G1's plants go into **both** processes, at their own margins, and G1 must pass for ℓ and for each process row that is reported as decided.

**Lesson (README lesson 11):** when processes with very different rates share a likelihood, a per-event sum is decided by the fastest process. Weight processes, not events, and set each margin on the process it is applied to.

## Amendment v2.4: corrections and clarifications to v2.2–v2.3, after a spot-check (2026-11-30T23:51:22Z; still before the seal and before any arm is fitted)

**1. The V rate (a correction).**
- v2.3 called 0.82 per minute "the V rate". It is **m_V**, V's margin.
- **The V rate is about 10.6 onsets per minute** (325,081 onsets over 30,780 min; median 10.81 across interactions).
- So F (24.8 per min) is about **2.3 times** V and about **70 %** of events, not 97 %. The per-event sum would still have been decided mostly by F, half of it gaze, so v2.3's equal weighting stands.
- **Like-for-like:** each margin is 10 % of its own process's within-person range. That is about 7.7 % of V's mean rate and 4 % of F's. The difference reflects the data and is reported, not equalised.

**2. How a margin in onsets per minute becomes a planted effect.** n_t is centred, so a plant barely moves interaction-level rates. The plant is therefore defined on the instantaneous rate:
- the planted log-hazard term is β_p · ñ_t, with ñ_t the in-fold standardised (unit sd within person) projection used by the planting gate;
- β_p = log(1 + m_p / r̄_p), where r̄_p is the stratum's mean rate of process p;
- naturalistic: β_V = log(1 + 0.82/10.6) ≈ 0.074; β_F = log(1 + m_F/r̄_F), using the listening-based values of item 5;
- **in words:** a one-sd change in the engine's state moves the onset rate by the margin, at the mean rate;
- the stage-B pilot converts each β_p into nats per event of its own process.

**3. The F mark.** The mark is **log(1 + peak excursion)** over the triggering group's next 2 s, in robust-standardised units, with a conditional Gaussian (as V's log duration), together with the group as a categorical mark. Without the log, F's nats would hinge on a few extreme values (excursion sds up to about 124).

**4. Per-person scale, made consistent with held-out scoring.**
- For a held-out person's scored block, the median and MAD are computed on **her other blocks** (leave-one-block-out), as n_t's centring is.
- For training-side people, they use all of their listening frames, as before.
- The F outcome stays a property of her data alone. Nothing here is loaded at runtime (Q15).

**5. F is scored on listening frames only.**
- F's at-risk set is her **listening frames** (no speech of hers by VAD ∪ words, with a 0.5-s margin): the frames the HMM and its scaling were fitted on.
- About 55 % of F onsets in part 8 fell outside listening, mostly in her own speech, where speech itself moves her head, gaze, lids and lips. Those onsets partly re-encode V, so they are excluded.
- **m_F is recomputed** on this basis, by the same method as m (rate per listening minute; 10 % of the within-person p10–p90 range), and reported before stage B.

**6. Rules on ℓ, stated in full.**
- **Every decision quantity uses ℓ:** Q3a, the S1 − C3 condition (lower bound > 0), the S1 − C2 condition (lower bound > −m/2 with the averaged m), R1, Q3b, and the 2·m_b report row.
- **m_b into F.** There is **one** attention plant through a fixed query direction, acting on both processes' hazards at the **same** plant scale. That scale is set so that the plant moves V's chance-corrected attribution share by m_b (V, worded onsets, where m_b was measured). F onsets need no J ≥ 2 or chance correction, because the plant is defined in the simulator, not on F's content. m_b in nats is the ℓ-weighted average of the two processes' nats under that plant.
- **G1.** Each planted effect (m for Q3a, m_b for Q3b, 0) is planted into **V and F jointly**, as in the real arms. G1's pass (bias within ±20 %, coverage ≥ 90 % of 200) is required on **ℓ**. Bias and coverage on each process alone are reported.
- **Single-process discordance (§6).**
  - An effect in one process alone must reach about twice that process's own margin to pass on ℓ.
  - If ℓ is null or inconclusive while one process row's lower bound exceeds that process's margin (at the Holm level of the two-row family), the outcome is reported as **"process-specific: V only" or "process-specific: F only"**. It is not a pass.
  - **Design action:** A′ is not built as specified. A process-restricted A′ (moves of that process only) may be proposed and would need its own sealed test on new data (the improvised stratum's replication rows do not count as new).

**7. Per-group F rows.** F is one hazard ("any group crosses"), so its survival frames cannot be split by group. The per-group report rows contain only **the event-frame and mark log-likelihood terms of onsets triggered by each group**. They are a decomposition of event terms, labelled as such, not per-group hazards.

**Lesson (README lesson 12):** check every rate a margin is compared with against its source before writing an amendment. A margin read as a rate inflated a ratio fifteenfold.

## Amendment v2.5: m_V and m_F corrected for counting noise; the interaction filter fixed (2026-12-01T00:05:22Z; before the seal)

**Why.** Stage A part 10 found that m_F depends on the listening-time filter: 1.30 at ≥ 30 s, 1.14 at ≥ 60 s, 0.79 at ≥ 120 s per listening minute.
- Short interactions have noisy onset rates, and that noise widens the within-person range.
- m_b was already corrected for its sampling noise (the binomial term). m_V and m_F were not.
- m is meant to measure real within-person variation of the rate, not counting noise.

**The change (for both m_V and m_F):**
1. **The interaction filter is fixed at ≥ 60 s** of the process's at-risk time: all minutes for V, listening minutes for F.
2. **Noise correction, by the same logic as m_b.** For each person, take the variance of her interaction-level rates r_i, minus the mean Poisson term r_i / T_i, where T_i is the at-risk minutes. The person's p10–p90 range is 2.563 × √(corrected variance), and a corrected variance ≤ 0 counts as 0. The median over people gives the range, and 10 % of it is the margin.
3. **β_p = log(1 + m_p / r̄_p)** as in v2.4, with the corrected m_p.
4. **Reported beside it:**
   - the uncorrected values, i.e. part 3's m_V = 0.82 and part 10's m_F = 1.14;
   - the corrected values at the 30-s and 120-s filters, which should now move much less;
   - the share of people at 0.

**A known limit.** Onsets cluster, so their counting noise is larger than Poisson. The correction is therefore partial, and m stays somewhat inflated, which makes passing harder and the null easier. Stated in the seal.

## Amendment v3: M6 reduced after the operator's decision of 2026-12-01 (2026-12-01T03:33:33Z; problem-internal-state.md)

The operator dropped every anti-copy requirement and rewrote Principle 6: his affiliative signals may satisfy a bond need and be learned from.

**What was anti-copy in M6, and what happens to it:**

| Part | Was | Now |
|---|---|---|
| n_t from the **shadow** run (his face held at neutral) | the partner-free learning sector (K3, K4) | **withdrawn as the definition.** n_t is the **factual** run's body readout, with his face and voice entering the engine as they do live. The shadow-run n_t becomes an **optional report arm** (S1-shadow), run only if the full ShadowPair is run anyway |
| C2's inputs ("the same inputs the engine reads": transcripts, timing, her acts) | matched to the partner-free engine | **extended to match:** C2 also gets his face and voice features as the engine's readers produce them, so it stays a capacity control for the same inputs |
| Tokens are his speech segments only ("a declared data-type guard") | partly a typing guard | **kept** as a design choice of the attention arms (C1/S2), not a guard. Face-only tokens can be a later variant |
| f_t in A2 (his features) | baseline content | **unchanged** |

**What remains of M6:** everything else. That is:
- the two onset processes and the equal-weight readout ℓ;
- the margins m and m_b and their noise corrections;
- the arms A0–S2 and the controls C1–C3;
- the gates, the planting pilot, the person-cluster statistics and the seal.

**Its question narrows to:** does the **current build's** engine state, moved by his words, his face and his voice as it is live, predict within-person variation in a listener's onsets beyond the population turn model, content, his features and her own history (Q3a)? And does a state-formed query select among his contributions better than a constant one (Q3b)?

**What M6 is now for:**
- **(i)** a measured baseline for the present state, against which the redesigned internal state (the operator's point 3) is later compared on the same harness;
- **(ii)** the harness itself.

A pass or a null on the present state does not decide the redesign. The redesign's own state takes the n_t slot in a later run under the same seal conventions.

**Cost and 10 Hz.** Part 2 showed that 10 Hz is exact **with his face at neutral**. With his face entering the factual run, the readers' frame rate may matter. Check 10 Hz against 30 Hz on the factual run before choosing.
