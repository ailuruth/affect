# Hand-off M1: does a person's face before speaking foretell what they then say? (measurement)

Handed off 2026-11-30, under the operator's answer C2 (report 4: measurement hand-offs allowed, critiqued like candidates).
- **Binding full specification:** research/mechanism/measurements/face-foretells-words.md, version 2. It was critiqued in research/mechanism/measurements/critique-face-foretells-words.md, and all twelve fixes were applied.
- **This file** restates what to build, what to run, the sealed predictions and what counts as failure, with the changes the split move requires (D139).
- **Where they differ, this file holds.**



## Q41 answered (D154, 2026-11-30): VAD with words is primary

The operator allowed the VAD files (timing numbers only) and accepted "train decides, test replicates". What that changes for this hand-off is in measurements/after-q41.md. In short: VAD with words is primary, WT is reported beside it, and a per-stratum VAD crosstalk check runs first (> 10 % → WT primary there). Any request in this file to amend A13 is moot.

## Blocked at step 1 by A13 (2026-11-30): what changes

The Mac rightly refused to amend A13 from a hand-off (results/face-foretells-words.md; Q41). This hand-off's request to amend A13 is **withdrawn**; the VAD question is the operator's (Q41).
- **Now:** run step WT0 of measurements/word-timing-fallback.md (amendment WT, version 2): outcome-blind train counts with speech timing from the transcripts' word times. It needs no new data and no rule change.
- **Lists and the JawDrop rule** the specs left open (asked for by the partial WT0, 09:24Z) are in measurements/wt0-lists.md; sealed with the predictions.
- **If Q41 is "keep A13":** run this hand-off under amendment WT (its §6 lists the changes for this hand-off).
- **If Q41 is "allow VAD":** run as handed off, with WT reported beside it.
- Amendment WT was spot-checked independently and version 2 applies all 8 fixes; under WT, the bound variants of its §3 are part of the pass condition.

## Why

Known-failures row 7: words and face come from separate systems. It is documented only qualitatively. Any core in which the agent's face previews its own coming words, as in the readiness preview that survived candidate 4, presupposes that people's faces carry information about their next utterance's content beyond the conversation so far. Under the operator's reading B of the novelty test, a measured bottleneck is the first condition for any such mechanism. This measures whether the human basis exists, and how large it is.

This is a measurement of people. It is **not** a criterion for ranking cores (Q15), and the fitted scorer is never loaded by the engine.

## What to build (offline only; no engine switch)

| # | Step | Details |
|---|---|---|
| 0 | Split | **splits_v3** (D139), the pipeline's split. Every count and estimate in the spec that assumed splits_v2's 41 test people is redone on v3's 50. |
| 1 | VAD transfer and the A13 amendment | Transfer the per-file VAD streams (about 23 MB for all files; a voice-timing number, permitted by D95). Amend spec.md row A13 ("VAD … never opened"), the loader's ALLOW_FIELDS and A13's test. Record this as a decision. One amendment also serves the two other measurement specs, which are not handed off yet. |
| 2 | Local text model | Pin an open-weights *base* model of 3–4 B parameters at 4-bit through MLX in models.lock (A17; download allowed by D97 item 4). Offline after download, with prefix caching. Claude is never used for this: transcripts must not leave the Mac, and the CLI gives no log-probabilities. |
| 3 | Outcome-blind counts on train people, before sealing | Eligible onsets per person-conversation under the unit rules of spec §2. Draft-candidate feasibility (rejection-sampling acceptance). Near-in-time face-swap coverage. Interactions dropped by the per-interaction timing check. Seal K = 8 and the candidate rule from these counts. If fewer than about 2,500 test onsets would remain, say so before sealing. |
| 4 | Units, faces, candidates, scorer, face-free arm, set-free cross-check, text-model ladder, partner-face control | Exactly as spec §2–§3. |

## Sealed predictions (register in eval/registry.py as `M.face_words.<id>.v1` before any test-side readout)

Exactly the table of spec §5, with these readouts:
- **P0, gate:** the window after onset.
- **P1:** the head-cue sensitivity check.
- **G:** the guard-band rule.
- **S1:** net gain over the text model and the near-in-time face swap, primary analysis.
  - Pass: lower bound > 0.
  - No preview: upper bound < 0.02 bits per onset.
- **S2:** the same on the polarity-removed subset.
  - Pass: lower bound ≥ 0.10 bits per onset.
  - Rejected: upper bound < 0.10.
- **S2r:** robustness of S2 (naturalistic, prompt-disjoint, articulators dropped).
- **S3:** 1 Hz over 10 Hz.
- **S4a:** echo intensity.
- **S4b, C1:** reports.

Bootstrap over people, 2,000 resamples, seed 0. The naturalistic stratum decides where it disagrees with the improvised one.

**The cloud session's predicted values** (separate from the thresholds): S1 about 0.02–0.08 bits; S2 about 0.01–0.05 bits, so S2 is expected to be **rejected**.

## What counts as failure, and what each outcome tells the search

| Outcome | Meaning for the search |
|---|---|
| P0 fails | Instrument broken. Fix it under a new id; nothing is concluded. |
| S1 null (P0 and P1 pass) | No population-decodable preview of content beyond text. The readiness-preview direction is dropped. |
| S1 passes, S2 rejected | Information beyond text exists but is below 0.10 bits per onset. No core is built on a face-previews-words bottleneck. |
| S2 passes and S2r holds | The human precondition holds (an upper bound on a plan preview). The cloud session designs a face–words mechanism against it, under reading B. |
| S3 fails | Any face–words channel must read the face at 10 Hz. |
| S4a: mimicry commits | Reported to the operator: excluding the echo from a face–words channel would cost real information. |

## Rules

- **Labels:** the A13 denylist stays in force for emotion fields; no sentiment or emotion model runs on the text.
- **Data on the Mac:** scripts print and write only aggregates. No transcript text, utterances, embeddings or per-onset rows go to git or into the session's output.
- **Split discipline:** sealed before any test-side readout; test read once.
- **Budget** (research/machine.md): peak memory ≤ 6 GB; disk about 2.5 GB (model) + 23 MB (VAD) + under 1 GB (features); about 8 h, to be measured first on 20 train conversations.

## Where to write the result

research/mechanism/results/face-foretells-words.md: each readout with its interval, the counts from step 3, the seal timestamp and hash, and exactly where it failed if it did.
