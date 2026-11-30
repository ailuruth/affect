# Measurement M6: does the engine's own partner-free state predict how a listener's uptake varies within a session, and does need-conditioned attention add? (version 1, 2026-12-01)

**Status.** Version 1. It applies fixes 4 and 9–12 of candidates/critique-cascade-round-2.md, which the critic made the conditions for this hand-off. It goes to a spot-check, then to hand-off.

**Purpose.** The decisive measurement for cascade candidate A′ (candidates/cascade-round-2.md). It is reading B's condition 1: is there a measured, within-person, partner-free residual of a listener's move onsets that the **engine's** state predicts? It also gives the novelty test for A′: does a query formed from the engine's needs beat a learned constant query over the same partner tokens?

**What it tests, honestly stated.**
- It tests the engine's **day-1** state. The build core's population maps are run causally on each recorded listener's **factual** inputs and acts. A recorded listener has no shadow, and her acts were influenced by her partner's face. The own-history baseline absorbs that, and the reading is stated.
- **No per-person learning** by the engine is involved.

## 1. Units and outcomes

**Data.**
- Seamless splits_v3, naturalistic and improvised, reported separately. Naturalistic decides.
- Speech by VAD ∪ words (D154, after-q41.md).

**Clock.** 100-ms frames on the turn model's grid.

**Outcomes:** two per-modality onset processes (critique fix 1, applied at the outcome level).
- **(V)** Onsets of her voice activity. The mark is the log duration of the segment, modelled as a conditional Gaussian. There is no class cutoff.
- **(F)** Onsets of a face-channel excursion. These are defined by a learned changepoint model fitted on train listening frames: a two-state HMM per channel group on the rank-normal signal. The onset is the frame where the excursion state's posterior first exceeds 0.5. That constant is declared a learning-bias constant and swept in {0.3, 0.5, 0.7}.
  - The mark is the group's peak excursion, modelled as a conditional Gaussian.
  - The channel groups are the six of M3, with head and gaze as 1–4 Hz power (partner-specificity v4.2).

**At risk.** A modality is not at risk while it is in a segment or excursion. Each modality has its own risk set, so a face move and a vocal move can co-occur.

## 2. Inputs

| Input | What | Type |
|---|---|---|
| z_t | frozen turn-model frame features, from MaAI `en_kyoto` (CPC, never saw Seamless) on the dyad's stereo audio, read once per file on the Mac. Only the features are stored, under research/data/ (**needs the operator, §7**) | population context (hears both people's raw audio) |
| h_t | her own history: her voice and face onsets over the last 60 s | own |
| c_t | his content: e64 of his last 16 utterance segments within 30 s, with their end times | T |
| f_t | his features: his voice numbers (F0, energy, from D95's reduction) and his face-group excursions, for the same segments | F |
| ℓ_t | the build core's word-derived quantities on his utterances: L_d's inputs and q̂ | T (population-fitted) |
| n_t | **the engine's partner-free state:** B_T and the shadow-free parts of B_F, run causally on her factual inputs. Words from STT normalisation; her acts to u−1. Day-1 population maps; no per-person learning | engine |

**What n_t does not contain.** n_t must not contain q̂ or other fitted laugh predictors. If B_T reads q̂, those terms are removed from n_t and appear only in ℓ_t, so they are not credited to the state (fix 10).

## 3. Arms (discrete-time survival likelihood with a multinomial logit across "no onset / V / F" per frame, plus the mark likelihoods)

**Every arm** has:
- per-person intercepts, centred;
- the population survival heads on z_t.

| Arm | Adds | Role |
|---|---|---|
| **A0** | h_t (60 s) | population + own history |
| **A1** | A0 + c_t (by attention with a learned constant query) + ℓ_t | **content-matched baseline** (fix 9) |
| **A2** | A1 + f_t | + his face and voice features. The partner-driven split is A2 − A1 |
| **S1** | A2 + n_t, as a per-modality linear term (scalar uptake) | the engine's state, scalar |
| **S2** | A2 + attention over the c_t/f_t tokens with the query formed from n_t | **need-conditioned attention** |
| **C1** | S2 with the query replaced by a learned constant, same parameter count | **constant-query attention: the novelty test** (fix 9) |
| **C2** | A2 + a GRU of the same width as n_t, trained end to end on the same inputs the engine reads (his words and timing, her acts) | **capacity control:** if C2 ≥ S1, the claim "the engine's state" fails (fix 9) |
| **C3** | S1 with n_t replaced by n_t′ from another time in the same session (a cyclic shift of ≥ 60 s) | **time-shuffled control** (fix 9) |

**Hyperparameters:** tuned on inner folds, with equal trials per arm.

**F-typed tokens.** The F features of his tokens enter only from A2 on.

**F-created tokens and S2.** A face excursion of his that is not attached to a speech segment would create a token purely from F features. Such tokens are excluded from S2 and C1's token set, so the attention contrast is over his speech-segment tokens (fix 6, applied to the measurement).

## 4. Readouts

- **Primary:** held-out log-likelihood per onset event (nats per event), on the sealed 5-fold **person-disjoint cross-fit on train** (D154's standing choice), for each contrast:
  - **Q3a: S1 − A2.** Does the engine's state predict the within-person residual beyond content, his features and her own history?
  - **Q3b: S2 − C1.** Does the need-query beat a constant query over the same tokens? **This decides A′'s novelty.**
- **Controls, all required for Q3a's reading:**
  - S1 − C3, the shuffle, must be positive;
  - S1 ≥ C2, the capacity control, must hold. Otherwise Q3a is read as "a learned summary of the same inputs, not the engine's state".
- **Secondary:**
  - the mark likelihoods;
  - per-person rate and timing distributions (Jensen–Shannon against held-out people);
  - V and F separately;
  - the improvised stratum.
- **Test side,** read once: the same contrasts, as a replication.

## 5. Statistics, pre-registered (fix 11)

**Minimal effect, defined behaviourally and then converted.**
- m is the effect that shifts a person's voice-onset rate by **10 % of the human inter-person p10–p90 range**, from M5's stage-A ranges, which are kept.
- It is converted into nats per event by planting it (gate G1) before any real arm is fitted.

**Gate G1 (known truth).**
- A synthetic state signal with a known effect of size m, and of 0, is planted into simulated onsets from the fitted A2 model on train.
- Each arm's procedure must:
  - recover it with bias within ±20 %;
  - give 95 % coverage in ≥ 90 % of 200 replicates.
- The MDE80 is written.
- **Q3a and Q3b are reported as null only where MDE80 ≤ m.** Otherwise they are "inconclusive by design".

**Gate G2 (pipeline).** A0's held-out log-likelihood must beat the population model without own history (lower bound > 0).

**Intervals.** A person-cluster bootstrap: 2,000 resamples, seed 0, 95 % percentile.

**Multiplicity.**
- Holm across Q3a and Q3b, the two primary rows, separately per stratum, naturalistic deciding.
- Secondary rows are reports.

**Pass rules:**
- **Q3a passes** if the lower bound > m, S1 − C3 has a lower bound > 0, and S1 ≥ C2 at the point estimate.
- **Q3b passes** if the lower bound > m/2.

**Predicted values (the cloud session's):** fixed with the seal. The current expectation:
- Q3a: real but small, with a lower bound > 0 and below m;
- Q3b: null or inconclusive.

## 6. What each outcome decides

| Outcome | Design action |
|---|---|
| G1 or G2 fails | Fix; nothing concluded |
| Q3a null (MDE80 ≤ m) | The engine's day-1 state does not predict within-person uptake at this grain. A′ is not built. The coupling is the population turn model plus per-person intercepts (not new; reported as such), and the state reaches timing only through innate settings |
| Q3a passes, Q3b null | A per-modality scalar uptake from the state is a **component**. A′'s attention is not built |
| Q3a and Q3b pass | A′ has its measured bottleneck. It is built with the critique's fixes 1–3 and 5–8, then tested against all arms here at matched parameters, with its own hand-off |
| C2 ≥ S1 | Whatever predicts is a learned summary of the inputs, not the engine's state. The engine's state needs redesign before any coupling claim |

## 7. What to build, in what order; data; rules

| Stage | Work |
|---|---|
| A | Counts and outcome-blind set-up on train: event counts per modality and stratum; the HMM changepoint fit (onset definition only, outcome-blind to every arm); units per person; the timing run |
| B | Seal: arms, contrasts, m's definition, gates, Holm, pass rules, constants and their sweeps |
| C | G1 and G2 |
| D | Train cross-fit readouts, committed |
| E | Test, once |

**Data, needing the operator.**
- **Storing the turn model's frame features** of Seamless audio on the Mac (about 20 GB at fp16, under research/data/, never committed). These are CPC embeddings of other people's voices. That goes beyond D95's "voice numbers" (pitch, loudness, timing), so it needs his decision. **No cloud upload is needed:** M6 runs on the Mac. If he declines, z_t is replaced by voice-activity-only population heads (VAD ∪ words). The test is then weaker, and stated so.
- **Her and his voice numbers** (F0, energy): D95, file by file.

**Rules.**
- **Labels:** none. Onsets come from VAD ∪ words and a learned changepoint model, with no classes.
- **Fold discipline:** every fitted part (the turn heads, the HMM, the e64 PCA, the attention, C2) is fitted in fold.
- **Q15:** a measurement of people. Nothing fitted here is loaded by the engine.
- **Budget:** on the Mac, within machine.md. The time is stated after the timing run.

**Where to write the result:** research/mechanism/results/state-uptake.md.
