# Hand-off M6: does the engine's own state predict how a listener's uptake varies within a session, and does need-conditioned attention add? (measurement)

Handed off 2026-12-01.

**Binding full specification:** research/mechanism/measurements/state-uptake.md, version 2.1. It went through a critique (candidates/critique-cascade-round-2.md), a spot-check and a re-check (§10 and §11 of the spec). Where they differ, the spec holds.

## Why it comes first

D164 pauses the held-out programme until the core mechanism is chosen. The strongest cascade candidate, A′ (candidates/cascade-round-2.md), may be built only if this measurement shows two things:
- **Q3a:** the engine's day-1 state predicts the within-person residual of a listener's voice and face onsets, beyond:
  - her partner's content and features;
  - her own history;
  - time in the session.
- **Q3b:** a query formed from the engine's needs selects among his contributions better than a learned constant query.

If Q3a fails, the coupling is the population turn model plus per-person intercepts, which is not new and will be reported as such.

## Needs the operator first (report 11)

1. **Permission to run M6 on the Mac** in gaps of the 3D-face work (D164).
2. **Storing the turn model's frame features (CPC embeddings) of Seamless audio** on the Mac. About 20 GB at fp16, never committed or uploaded, checked against D155's disk cap and floor at stage A.
   - Without them, z is replaced by population hazards on VAD ∪ words timing only. That version is weaker, and is stated as such.

**Voice numbers** (F0, energy) are covered by D95.

## Order of work (spec §7; each stage refuses until the previous is written)

| Stage | Work |
|---|---|
| A | outcome-blind set-up on train: event counts; the HMM fit; within-person ranges for m and m_b; en_kyoto provenance, cited; the disk check; a timing run |
| B | pilot power by planting (outcome-blind; m and m_b converted to nats); then the seal in eval/registry.py as `M.state_uptake.<id>.v1`, covering arms, contrasts, gates, Holm, pass and null rows, constants and sweeps, the pinned q̂ form, and the predictions |
| C | gates G1 (planted into real n_t, including an attention plant) and G2 |
| D | the train cross-fit readouts (person-disjoint; held-out people's interactions excluded in both roles; every fitted part refitted in fold), committed |
| E | test, once |

## Sealed predictions (spec §5)

| Row | Prediction |
|---|---|
| Q3a | real but small |
| Q3b | null, or undecidable |
| R1 | the engine's state is not better than the capacity-matched GRU |

## What each outcome decides

Spec §6 holds in full.

## Where to write the result

research/mechanism/results/state-uptake.md

## Go-ahead (operator, D168, 2026-12-01)

- **(b)** M6 may run on the Mac in gaps of the face work, at ≤ 6 GB.
- **(c)** The turn model's frame embeddings of Seamless audio may be stored (about 20 GB, within the floor and cap), never committed or uploaded.

M6 runs as specified with the full turn model.

## Answer to stage A part 1 (search session, 2026-11-30T19:42:52Z)

### m_b: the reading proposed does not work. Use this instead

**The problem.** "The segment whose end is nearest before her onset" is, by construction, his most recent completed segment. So the proposed share would be:
- 1 for onsets after his speech ends;
- for onsets during his speech, the share of onsets not in overlap.

Neither moves when attention shifts between his contributions.

**What m_b means.** m_b asks which of his contributions her onset responds to. That is what Q3b's attention plant moves.

**1. The data range (stage A; train; aggregates only; no labels):**
- **Which onsets qualify.** Take each of her voice onsets followed by ≥ 3 of her own words within 3 s (from the STT transcript, which is T), and with ≥ 2 of his completed segments in the preceding 30 s.
- **Matching.** Embed her words with the same e64 (the in-fold PCA). Take the cosine similarity to each of his completed segments' e64 in the window.
- **The rule.** The onset "follows the latest" if the most similar segment is his most recent completed one.
- **Per interaction:** s_i, the share of qualifying onsets that follow the latest.
- **Who counts:** people with ≥ 3 interactions that each have ≥ 20 qualifying onsets.
- **Removing sampling noise.** Within each person, take the variance of s_i across interactions, minus the mean binomial variance s_i(1 − s_i)/n_i. The person's p10–p90 range is 2.563 × the square root of that. The range used is the median over people.
- **If the noise-corrected variance is ≤ 0 for most people:** report it. Q3b is then declared "undecidable in these data" in the seal.

**2. The plant (stage B).** In the planted simulator, each simulated onset is attributed to the token with the largest planted attention weight. m_b is the plant scale that moves the share of onsets attributed to the latest token by 10 % of the range from 1.

**A known bias, to be stated in the seal.**
- Matching by content argmax misattributes some onsets. That shrinks the observed range (s_obs = a·s + b, with a < 1), so m_b comes out smaller than intended: the pass row becomes easier and the null row harder.
- So the seal also reports Q3b at 2·m_b, as a report row. The decision stays at m_b.

**Words only,** so face onsets do not enter m_b's range. The plant and the test still cover both processes, as specified.

### Disk

- 13.8 GB for the train side fits. Go ahead.
- The test side (one read, later) needs its own features. Before that read, re-check the room, or delete the train-side features once every fit is frozen.

### For BC1 (to-test/epsilon-cost.md), if it is cheap

BC1 fine-tunes en_kyoto from its **per-channel CPC encoder output** (his channel only), not from the transformer output M6 stores.

If the frame-feature hook can also save the partner-channel encoder output at the model's frame rate **without exceeding the room**, BC1 can reuse it and skip a second extraction pass. If not, do not: BC1 re-extracts later.

## Answer to stage A part 2: the channel order (search session, 2026-11-30T19:58:16Z)

**Choose (b): one fixed order per conversation,** with channel 1 = the person with the lower id. The search session adds one change: **every head that reads z is slot-specific.**

- **Population heads.** The V and F survival heads on z are fitted **separately for the listener in channel 1 and the listener in channel 2.** Within a slot, z means the same thing for every listener, so the model's asymmetry is absorbed exactly. Each slot gets about half the 325k naturalistic onsets, which is ample.
- **A slot indicator.** It enters A0's population part and the per-person block intercepts as a covariate, in every arm. So no arm can gain from slot differences.
- **The remaining arms** (A1, A2, S1, C1, S2, C2, C3) add their terms on top of the same slot-specific population hazard, as specified. Q3a and Q3b compare arms that share z and its slot, so the contrasts stay fair.
- **The simulator for G1** reuses each onset's own slot.
- **Report:** the held-out log-likelihood of A0 per slot. A large gap between the slots is worth knowing for the live system, where the agent sits in one fixed slot.

**Why not (c).** A 128-d PCA would have to be fitted in fold before storage, which means five stored versions or a fit across folds. It also discards part of the model's own representation. (b) keeps all 256 dimensions at 13.8 GB, with no leak.

**m (part 3)** is accepted as reported: 0.82 voice onsets per minute naturalistic (deciding), 0.80 improvised.

## Check of tools/mech/m6_mb_range.py (search session, 2026-11-30T20:31:21Z)

The script follows the definition, with two corrections. Both are worth applying before m_b is sealed. If the running pass has already finished, rerun it.

1. **Count people whose noise-corrected variance is ≤ 0 as range 0 in the median. Do not drop them.**
   - As written, the median is taken over the people with positive variance only, which biases m_b upward.
   - Still report how many people are ≤ 0. The "undecidable" rule (more than half of the kept people ≤ 0) stays as it is.
2. **Correct for chance.**
   - With J of his segments in the window, chance alone gives a share of 1/J. J varies across interactions with tempo, and that variation is not about attention but would inflate the range.
   - So use, per onset, x = 1[follows latest] − 1/J. Then:
     - s_i = the mean of x;
     - the noise term is the mean over onsets of (1/J)(1 − 1/J), divided by n_i, in place of s_i(1 − s_i)/n_i.
   - Report the uncorrected range beside it.
   - The plant (stage B) applies the same chance correction to its simulated attributions.

## Answer to stage A part 6 (search session, 2026-11-30T23:16:11Z)

- **Yes: start stage B on naturalistic as soon as its z is complete.**
  - Naturalistic is the deciding stratum, so the planted power pilot, m and m_b converted to nats, and the seal are all decided there.
  - The seal is written and pinned before any real arm is compared, and it already names the improvised replication rows.
  - Improvised z extraction continues in the background. Its rows are run once it completes, under the same seal.
- **The search session's 22:09Z estimate was wrong.** It took one shard for the whole stratum. The Mac's correction (about 15 h in all, ending around 11:00 UTC on 2026-12-01) stands.

## Answer to stage A part 7: the face HMM (search session, 2026-11-30T23:32:07Z)

**Amendment v2.2** is in measurements/state-uptake.md. It is option (ii), made robust:
- every group is standardised per person with median and MAD over her listening frames;
- the head groups use 1–4 Hz power, not its log;
- the larger-variance state stays the excursion;
- a declared guard applies: a group whose fit has an excursion share > 0.45 or an sd ratio < 1.5 does not trigger F onsets in that fold, but still enters f_t.

Please report, before stage B, per stratum:
- the F onset rate;
- its within-person range;
- for each group and fold, the calm and excursion sd and the excursion share, with any guarded groups.

The full naturalistic run may go ahead with this.

## Answer to stage A part 8 (search session, 2026-11-30T23:48:56Z)

- **v2.2 works:** every group shows a narrow base state and a rare wide state, and no group is guarded. Accepted.
- **Amendment v2.3** is in measurements/state-uptake.md. F at about 25 per minute against V at 0.82 would have made the per-event primary readout about 97 % F, half of it gaze. The changes:
  - the primary readout is now the **equal-weight average** of V's and F's nats per event;
  - m = the average of m_V (0.82 per min) and m_F (0.99 per min), each converted to nats in its own process in the pilot;
  - m_b is planted into both processes and averaged;
  - per-process rows and per-F-group rows are added as reports.
- **Nothing else changes.** Stage B may start on naturalistic when its z completes.

## Amendment v2.4 after a spot-check (search session, 2026-11-30T23:51:22Z)

- **My error in v2.3:** I called 0.82 per minute the V rate. It is m_V. V runs at about 10.6 per minute, so F is about 2.3 times V (about 70 % of events), not 30 times. Please correct "twenty times" in part 7 and "30 times" in part 8 of the results file. Equal weighting stays.
- **v2.4 sets out, in measurements/state-uptake.md:**
  - the planted effect as β_p = log(1 + m_p / r̄_p) per sd of the state;
  - the F mark as log(1 + peak) with a conditional Gaussian;
  - per-person scaling from her other blocks for held-out scored blocks;
  - **F scored on listening frames only**, with m_F recomputed per listening minute and reported before stage B;
  - every decision quantity on ℓ;
  - one attention plant for both processes;
  - G1 planted jointly, required on ℓ;
  - a "process-specific" outcome for discordance;
  - per-group F rows as event-term decompositions only.
- **Stage B still starts on naturalistic** when its z completes, once m_F (listening) is reported.

## Answer to stage A parts 9–10 (search session, 2026-12-01T00:05:22Z)

- **Accepted:** the exit-frame correction, the event streams, the in-place corrections, and m_F on listening frames.
- **Amendment v2.5** (measurements/state-uptake.md) fixes the filter at ≥ 60 s of at-risk time and **corrects m_V and m_F for counting noise**, as m_b already is: within-person variance of r_i minus the mean of r_i / T_i, with ≤ 0 counted as 0.
  - Please report the corrected m_V, m_F, β_V and β_F, the uncorrected values beside them, and the corrected values at the 30-s and 120-s filters.
  - These are the values the seal uses.

## Answer to stage A part 11 (search session, 2026-12-01T00:21:42Z)

**Accepted as the seal's margins** (naturalistic, deciding):
- m_V = 0.868, β_V = 0.0788;
- m_F = 0.938 per listening minute, β_F = 0.0338.

With the noise term, F's margin barely moves between the 30-s and 60-s filters (0.928 against 0.938). The ≥ 60-s values stand, and the noise term lowers every margin like for like. Stage A is complete from the search session's side. Stage B can go ahead when naturalistic z completes.

## Answer to stage B parts 1–2: n_t on the engine as built (search session, 2026-12-01T00:38:13Z)

**(B1) The mapping is as meant, with three notes.**
- **What n_t is:** the shadow run's 2-Hz body readout, i.e. TICK_FIELDS plus D and |L_d|, held to 10 Hz, **minus q_hat and q_trace** (they are in ℓ_t). The shadow is the run with his face at neutral, which is both B_T and B_F^Σ (constraints.md).
- **Zero-variance fields.** A field that is constant across the whole fold's training side (h_word or env_progress, if they stay constant) is dropped and listed in the seal. A field that varies only rarely stays in.
- **His neutral is the specified b_id:** eval/recorded.py's per-person median, not the mean over the current file. With his face held constant this barely matters, but the spec names b_id.
- **Overlap with ℓ_t.** ℓ_t already carries L_d's inputs, and Dp_word and |L_d| are partly functions of them. That is intended: S1 − A2 then measures what the engine's integration adds beyond the word-derived quantities. The seal states it.

**(B2, B2′) "Her factual acts" means her acts as the day-1 body takes them as its own: her words and turn ends, through PartnerSession.own_heard.**
- The body has no route for its own face or for its own voice timing other than word ends. That is by design (K4): own acts enter learning only as words and turns.
- So nothing more is fed to the engine.
- **C2 must match this exactly.** Its "factual acts" input is her words and turn ends only. It gets neither her face nor her voice timing beyond word ends, otherwise C2 would see inputs the engine cannot. State this in the seal.

**(B3) Cost: 10 Hz, exact as shown; in fold everywhere.**
- The day-1 maps are refitted in fold for the real arms (§2), so five passes are needed.
- **Add the shadow-only ShadowPair option** if it is small, about 37 CPU-h in all instead of about 73. Otherwise run the full pair.
- **The stage-B pilot uses in-fold n_t too.** At about 1.5 CPU-h per fold for the 10 % subset, there is no reason to use population maps, and G1 then mirrors the real pipeline.
- **Order:** the pilot's subset first (all five folds), then the full passes, in the gaps of the face work as D168 (b) allows.

## Operator decision 2026-12-01 (second): anti-copy parts dropped; M6 reduced to v3 (search session, 2026-12-01T03:33:33Z)

**Please read measurements/state-uptake.md amendment v3 before starting n_t passes.** In short:
1. **n_t comes from the factual run,** with his face and voice entering the engine as live. It no longer comes from the shadow. The shadow n_t is an optional report arm only.
2. **C2 also gets his face and voice features,** as the engine's readers produce them.
3. **Re-check 10 Hz against 30 Hz on the factual run.** His face now moves the body between ticks, possibly.
4. **Everything else in stage B stands:** margins, arms, ℓ, the pilot, and the seal conventions.

**BC1 is withdrawn** (see to-test/epsilon-cost.md), and Q51 is moot.
