# Measurement spec: does his earlier conversation predict a silent listener's response beyond what the core already reads? (version 2.1)

Status: **version 2.1, all 18 fixes of critique-history-bottleneck.md §7 applied** (2026-11-30), then the spot-check's (spot-check-history-bottleneck.md) six new defects and five gaps fixed. Adjusted for splits_v3 (D139, D144). **Handed off** as to-test/history-bottleneck.md.

## 1. Why it matters, and what the core already reads

- **Candidate 3 rested on an unmeasured claim.** Concern attention (dropped) claimed that reading only the last utterance is a bottleneck. Its novelty critic found the claim asserted, not measured (L19). Under the operator's reading B, a measured bottleneck is the first condition for any content-history mechanism.
- **What the core reads at an utterance end** (design-cayley-ledger.md §2.1, §2.8; r7 rule 12). This corrects version 1, which said the core reads only his last utterance:

| Core reader | Word inputs |
|---|---|
| gate g | Λ_V of his last utterance, as delivered so far; Λ_V of the agent's **own** last utterance; 𝒟_p(N_L) |
| L_d | the population reader's (V, A, T) of his last utterance; Λ of his words; time since his utterance ended and since the session started |
| q̂ | his last two turns and the agent's last turn (disabled since F24 failed, D139) |
| hurt latch | h ← max(h, v_w), τ 10 min: word-driven V carried over earlier utterances |
| 𝓜 (planned, unbuilt) | every utterance's embedding, LRU moduli 1 s – 2 min; feeds draft scoring, not the face |

- **The question.** Does a reader that sees *his* earlier words in this interaction predict the listener's silent-listening response better than the core's own reading (last utterances, timers, the hurt latch) **plus the last few segments**?
- **Horizon.** Interaction order within a session is not released, so "history" is at most one interaction: about 208 s naturalistic and 281 s improvised. Every conclusion below holds within one interaction of about 3.5–4.7 min. Longer horizons are unmeasured by this spec.
- **What it decides.** Whether any core needs content-history machinery for the face within an interaction (constraints.md open item 3).

## 2. Units, history and target

**Segmentation.** A unit is a transcript segment end. The step-A count states which segmentation the core's Λ is applied to at runtime (the recogniser's utterance or the turn so far). If it is the turn so far, every "last utterance" below means the turn so far, and earlier segments of the same turn are recent context, not history.

**Unit rule (unit exclusion).** The end of each segment u_n of the speaker (him) such that:
- the listener is not speaking at end(u_n);
- there is no listener VAD speech and no listener word on [end(u_n), end(u_n) + 5.5 s);
- at least 2 s of listening-only frames lie in the baseline window (below).

Units are reported by type: continuation (he goes on), turn-taking, pre-silence. The estimand is the **silent-listening** response; selection on her silence affects both arms equally, so it is not a leak, but it is named in every outcome row.

**Primary units:** at least 60 s of interaction elapsed (all units are a sensitivity).

**Target.**
- **Primary:** the listener's masked V on the agent's scale (Λ_V's own target, D134), averaged over listening-only frames in [end(u_n) + 0.5 s, end(u_n) + 5.0 s), minus the listener's listening-only mean over [start(u_n) − 5 s, start(u_n)).
- **Reports:** masked A and T; L_d's channels BI, BO, LD, LP, CR, one ridge each; the smile group LP + CR. The six partner-spec groups are dropped.
- **Shape.** Report the share of exactly-zero targets and the kurtosis. **Rank-normal sensitivity** (average ranks for ties): a gain that holds in R² but not in rank form is reported as "carried by rare large responses".
- **Log-likelihood** is dropped. A variance head (does history predict how reactive she is now) is listed as a future question, not measured here.

**Non-overlapping baseline (sensitivity).** The listener's listening-only median over the interaction so far, excluding the 10 s before start(u_n). If H1's pass status differs between the two baselines, H1 is reported as "baseline-sensitive".

**History sets.** Only utterances whose last word ends before end(u_n):
- **S**, his earlier utterances: primary for every H;
- **O**, her own earlier utterances: the own-words route, a report;
- **B**, both: the total, a report.

**His in-window words.** Every reader, R0 included, gets the e64 of his words ended by end(u_n) + 2.5 s, causally, in a separate slot (per-frame form as a sensitivity). At runtime the core reads his words as delivered, so the words she hears during the window are the core's input, not history.

**Strata.** Naturalistic decides; improvised is a replication. **Prompt-disjoint scoring:** primary held-out units are those whose prompt hash does not occur in the training fold. Prompt-shared units are a sensitivity.

**Text.** e64 (D126) and the Λ / population-reader outputs only. Non-speech tokens in the transcripts (laughter marks and the like) are counted in step A and stripped before any embedding: a laughter token in her own history would be a face label by another name.

## 3. Readers (all ridge or small fixed-architecture models; person-disjoint folds)

**Baselines (the core and recent context).**

| Reader | Inputs | Stands for |
|---|---|---|
| R0_D134 | e64 of his last utterance (+ in-window words) | D134's Λ; comparison only |
| R0_core | e64 of his last utterance and of her own last utterance; L_d's turn-event timers; in-window words | the core's last-utterance reading |
| R0_latch | R0_core + max over his earlier utterances of (−Λ_V(u_i))₊·e^(−Δt/10 min) | the hurt latch's form (h ← max(h, v_w), v_w a one-sided hurt score): what the core already carries forward |
| **R_rec** | R0_latch + Λ-projected and e64 inputs of every earlier segment ending within the 10 s before start(u_n), and the earlier segments of the current turn | **recent context: the reference for every history gain** |

**History readers.** Primary history input is the **Λ-projected** form of each earlier utterance: Λ's 3-d readout and the population reader's 3-d output. The e64-width form (values e64, projected to rank 8) is secondary and answers "does history carry content beyond Λ's projection".

| Reader | Over R_rec, adds | Notes |
|---|---|---|
| R1_latch | per Λ output and per sign, max over earlier utterances of (±Λ(u_i))₊·e^(−Δt/τ), τ ∈ {20 s, 1 min, 3 min} | K5's form (the hurt latch's form, both signs) |
| R1_mean | the time-weighted mean Σ w_i Λ(u_i) / Σ w_i at the same τ, plus the interaction-to-date mean | rate-free magnitude |
| R1_sum | the summed exponential trace | reported only: an accumulator K5 forbids in T |
| R_bag | the unweighted mean of history | nested in R2 at the zero query |
| R2 | one-layer attention: query W_q e(u_n), rank 4; keys e64; values Λ-projected; logits + a learned slope on log Δt + a speaker bit; W_q, the slope and the speaker bit all initialised at 0 | content-addressed; nests R_bag at initialisation |
| R2′ | R1 (the better K5 form) + R2's attention | nested model for H3 |
| R3 | R2 restricted to utterances at least 3 min earlier | for H4 only |
| R_lru | a small LRU over (Λ-projected, speaker, timing), moduli 1 s – 2 min | the 𝓜 stand-in; report, not decision |

R0+ (his face during the segment) is dropped: it is F-typed and could never support a T-only design consequence.

**Controls.**

| Control | Definition | Removes |
|---|---|---|
| C1s (primary) | R2 with history from a same-session interaction of the same listener and partner, with a different prompt hash; history length and elapsed time matched by truncation (shorter donors give their longest prefix; counted). Interaction order is not released, so the donor may come later in the session: it is then her later state, which is symmetric | this conversation's content; keeps person and partner style |
| C1p (sensitivity) | as C1s, donor from another session with another partner | content and partner |
| C2 | R2 with the **timestamps** permuted among the earlier utterances of the same set (set, content and count kept) | order and recency |
| C3 | timing only, in two forms: ridge on rate-free timing features (speaker sequence, segment lengths, gaps, overlaps, time since each), and R2's architecture with keys and values replaced by those timing vectors. The rule (the higher inner-fold gain over R_rec) is sealed; the choice is made in step C | phase and tempo without content |
| C_prompt | R_rec + the prompt embedding (mean e64 of that prompt's interactions in the training fold, other people only). Defined only on **prompt-shared** held-out units, and scored there | prompt identification |
| C0 (null calibration) | each reader class with history from an unrelated interaction (another listener, partner and prompt), at matched length | estimates each class's overfitting bias |

If a prompt recurs within a session, those donors leave C1s; the count is reported.

**Fitting.**
- **Frozen fits are refitted in fold.** Λ (D134), the population reader (D140) and L_d's features (D142) were fitted on the whole train side, with nearly this target. Inside each outer fold they are refitted on the four training folds only, and every Λ-projected input, latch, R_rec input and P1's planted term uses the in-fold fit. The frozen D134 Λ is scored once as a reference only.
- **Selection rules are sealed; choices are made on inner folds.** H1's "best of" reader and H3's "better K5 form" are each the one with the higher inner-fold gain over R_rec; the outer-fold estimate of the chosen one is the readout, and all are reported.
- Tuning: inner person-disjoint folds on train, the same number of trials per reader. Val is a check, not the tuner.
- Attention and LRU: 5 seeds, early stopping on the inner fold, the median seed reported.
- Report v (the overfitting cost) for each reader class from C0.
- Attention is computed per interaction with a causal mask; histories are never materialised per unit.

## 4. Where it is decided: a sealed train cross-fit

On the test side the effect sought cannot be decided (critique Finding 14, at about 4,500–10,500 units; v3's 50 test people change this only slightly; step A recounts). So:
- **The decider is a sealed 5-fold person-disjoint cross-fit on the splits_v3 train people**, naturalistic stratum. Each fold's readers are fitted on the other four, and held-out squared errors are pooled. This is partner-specificity version 3's design.
- **The test side is read once, as a replication**, with its expected inconclusiveness and its SE sealed. This departs from "test decides"; **the operator may overrule**, in which case the test side decides and most rows below will read "inconclusive by design".
- **Minimal effect.** m = 0.3 × R²(R_rec), on the naturalistic train cross-fit and the primary unit set (§5), computed before any history reader is fitted.
- **Bootstrap.** 95 % percentile pigeonhole bootstrap over people (people appear as listener and speaker in the same conversations), 2,000 resamples, seed 0. Per-person sufficient statistics of the held-out squared errors, so a replicate is a reweighting, not a refit.

## 5. Sealed predictions (register in eval/registry.py as `M.history.<id>.v1` before any history reader is fitted on any side)

**Primary analysis:** naturalistic train cross-fit; target masked V; history set S; Λ-projected history; units with ≥ 60 s elapsed; prompt-disjoint held-out units; unit-exclusion silence by VAD and words; the overlapping baseline.

| Id | Readout | Pass | Null / fail | Otherwise |
|---|---|---|---|---|
| **P0′** (gate) | R_rec's R² over a constant, and R0_core's | lower bound > 0 | the instrument cannot see words; nothing below is scored | – |
| **G0** (gate) | C0's held-out gain over R_rec, per reader class | interval contains 0 and \|point\| < 1 SE | overfitting bias: refit with stronger shrinkage under a new id | – |
| **P1** (gate) | planted effects (an S-history Λ_V term at lag 30–120 s; a return term) at 0, m/2, m, 2m, through the full procedure | bias within ±20 % at m; coverage ≥ 90 % at 0 and m; MDE80 written | that reader class is uncalibrated; its H rows are not scored | – |
| **H0** (report) | R0_core − R0_D134; R0_latch − R0_core; R_rec − R0_latch; the frozen D134 Λ's score | – | – | "own words and timers", "latch" and "recent context" gains with intervals |
| **H1** | best of (R1_latch, R1_mean, R2) − R_rec | lower bound > m/2 and point ≥ m | upper bound < m (negligible) | "real but small" if lower bound > 0 and upper bound < m; else inconclusive. A null is reported only where MDE80 ≤ m; otherwise "inconclusive by design" |
| **H2** (if H1 is not null) | R2 − C1s and R2 − C3 | both lower bounds > 0 | either upper bound < m | inconclusive |
| **H2p** (report) | on **prompt-shared** units: C_prompt − R_rec against H1's readout recomputed there | – | – | "prompt-identifiable" if C_prompt − R_rec exceeds half of H1's point on those units |
| **H1u** (report) | H1 by unit type (continuation, turn-taking, pre-silence) | – | – | where any gain sits |
| **H3** (if H1 passes) | R2′ − R1 (the better K5 form) | lower bound > 0 | upper bound < m: traces suffice | inconclusive |
| **H3o** (report) | R2 − C2 | – | – | order and recency |
| **H4** (report, train) | (R3 − R_rec) on return units minus (R3 − R_rec) on matched units (an equally close earlier utterance under 3 min back, same elapsed time). Return: cosine ≥ θ in e64 between utterances with ≥ 4 content words, greetings and closings excluded by a fixed lexicon; θ fixed on outcome-blind train counts | – | – | reported with its MDE80; no decision |
| **OWN** (report) | gains of history sets O and B over R_rec | – | – | the own-words route, beside S |
| **LRU** (report) | R_lru − R_rec | – | – | the 𝓜 stand-in |
| **R** (robustness, if H1 or H3 passes) | the point under: the non-overlapping baseline; e64-width history; all units; prompt-shared units; improvised; the rank-normal target; R1_sum in place of the K5 forms | all ≥ m | "pass, not robust", naming which | – |
| **T** (test, once) | H1–H3 on the 50 test people | – | – | expected inconclusive, SE sealed |

**The cloud session's predicted values** (separate from the thresholds; to be re-sealed as intervals after step A's counts):
- H0: R0_core − R0_D134 positive (her own last words); R_rec − R0_latch positive and of the order of R0_D134's own R²; the latch gain near 0;
- H1 over R_rec: in [−0.0002, 0.0006], so "null" or "real but small";
- H2: what gain there is, carried mostly by prompt and style (C1s, C_prompt);
- H3: null or inconclusive;
- OWN > S.

That is, the author expects no case for content-history machinery within one interaction beyond the core's latch.

## 6. What each outcome decides

Every row is about the **silent-listening** response, his earlier words **within one interaction of about 3.5–4.7 min**, and population-level readers.

| Outcome | Meaning | Design consequence |
|---|---|---|
| P0′, G0 or P1 fails | The instrument cannot see words, is biased, or is uncalibrated | Fix; new id; nothing concluded |
| H0 positive, H1 null | What carries over is the last few segments | A two- or three-utterance reader extends Λ; no history machinery within an interaction |
| H1 null, MDE80 ≤ m | No population-decodable gain from his earlier words within one recorded interaction, for a silent listener's masked V, at this grain, for one-layer population readers | The last-utterance readers are not a bottleneck within about 4 min. Longer horizons and LM-scale history encoders are unmeasured |
| H1 real but small | Measurable, below what changes a design | As null, with the size recorded |
| H1 passes, H2 fails | History helps through phase, tempo or style | Timing and person structure in K5-compliant form suffice; T1's tempo limits apply |
| H2p prompt-identifiable | History helps by identifying a recurring prompt | No consequence for open conversation |
| H2 passes, H3 null | This conversation's content helps, and latch or mean traces of Λ's few numbers capture it | Λ-output latches over earlier utterances (the hurt latch's form, extended to A and T) are enough |
| Only R1_sum helps | History helps through a rate code | T forbids it (K5); recorded, no design |
| H3 passes, robust | Content-addressed attention over his earlier words adds beyond traces, recent context and prompt, in naturalistic pairs | A content-history mechanism has a measured bottleneck within about 4 min (reading B's condition 1) |
| e64-width ≫ Λ-projected | History carries content Λ's numbers discard | The bottleneck is the projection, not the horizon |
| OWN ≫ S | Her own words predict her state more than his history does | Concerns rule 12's own-words route, not the reading of his words |
| Baseline-sensitive | The gain depends on the overlapping baseline | Treated as the Finding 3 artefact; no design |
| Pass, not robust | A passing row falls below m under one of R's variations | Recorded with which; no design until a re-test |
| Improvised contradicts naturalistic | The scenario drives it | Naturalistic stands |
| Test inconclusive (expected) or contradicting | – | Recorded; the train decision stands unless the operator overrules |

## 7. What to build, in what order (the runner refuses each stage before the previous one is written)

- **(A) Amendment and counts, outcome-blind, on train.**
  - The A13 amendment and the VAD transfer: one amendment for all three measurement specs, already requested by to-test/face-foretells-words.md step 1 (D95 is the data-use basis; the changes are research/build/spec.md row A13, `ALLOW_FIELDS` in engine/dyads/loader.py and A13's test).
  - Counts: the runtime segmentation; unit yields by type; VAD crosstalk; prompt-disjoint shares; prompt recurrence within sessions; units after 60 s and after 180 s; units per person; non-speech tokens; return-unit counts at candidate θ; C1s donor availability; all on splits_v3.
- **(B) Seal** m's definition, θ, the C3 form choice rule, the predictions and the predicted intervals, from the counts.
- **(C) Gates** P0′, G0, P1 on the train cross-fit.
- **(D) Train cross-fit readouts** H0–H4, OWN, LRU, R.
- **(E) Test, once.**

## 8. Rules and budget

- **Labels.** No `emotion_*` field (A13, D70); no sentiment or emotion model; e64 and MiniLM only. Lexicons (greetings, closings, content words) are fixed lists, never a classifier.
- **Data stays on the Mac.** Per-unit e64, histories and predictions live under ~/affect-models or the ignored research/data/, never in git. The runner prints only aggregates. No transcript text goes to the Claude route. Fitted readers stay local (as D134).
- **Q15.** A measurement of people, not a ranking of cores. A history reader fitted to listeners' faces is a listener-face predictor, the pattern the brief rejects as a display generator; its result is a precondition for a design class, never a criterion, and no reader is loaded by the engine.
- **Literature (in the seal).** The sealed entry states, before any fit, what LM-Listener (Ng 2023: speaker text history up to 480 tokens plus the listener's own motion) and ECHO report about history length, as read or not read. One-layer attention is far weaker than either: a null bounds this reader class only.
- **Split discipline.** Sealed before any history reader is fitted on any side. The 50 test people are the ones F16, F22 and the other M3 tests read (D139–D143), and round 2 on v3 is already a replication; no choice here depends on those results. The seal states which of them have been scored.
- **Budget.** Attention per interaction with a causal mask; memory within machine.md's 6 GB. About 15 readers × 5 folds × 5 seeds × tuning trials is hundreds to thousands of fits: the time is restated after a timing run on 20 train interactions.

## 9. Spot-check map (critique §7 → where applied)

| Fix | Applied in |
|---|---|
| 1 counts first | §7 (A), §5 predicted values re-sealed after counts |
| 2 R0_core, R0_D134, R0_latch; §1 corrected | §1 table, §3 baselines, §5 H0 |
| 3 history sets S, O, B | §2, §5 OWN, §6 |
| 4 R_rec; non-overlapping baseline; causal cut | §2, §3, §5 R, §6 baseline-sensitive |
| 5 in-window words; segmentation; by type | §2, §5 H1u |
| 6 R2 query and recency; C2 timestamps; R_bag | §3 |
| 7 C1s, C1p; C3 both forms; C0 | §3 controls, §5 G0 |
| 8 C_prompt; prompt-disjoint; naturalistic decides | §2, §3, §5 H2p |
| 9 horizon; τ {20 s, 1 min, 3 min} + mean; ≥ 60 s | §1, §3, §2 |
| 10 unit rule; baseline minimum; estimand; P0 replaced | §2, §5 P0′ |
| 11 target; shape; rank-normal; groups and log-likelihood dropped | §2 |
| 12 Λ-projected primary; low rank; inner folds; seeds; nested H3; v | §3, §5 H3 |
| 13 R0+ dropped; R_lru; null bounded | §3, §6, §8 |
| 14 H4 difference-in-differences, content-word filter | §5 H4 |
| 15 train cross-fit; m; MDE80; pigeonhole bootstrap; test as replication | §4, §5 P1, T |
| 16 gates and conditioned predictions; intervals | §5 |
| 17 K5 forms R1_latch, R1_mean; outcome rows added | §3, §6 |
| 18 rules additions; build section | §2 (non-speech), §7, §8 |
