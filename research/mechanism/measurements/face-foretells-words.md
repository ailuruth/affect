# Measurement spec: does a person's face before speaking foretell what they then say? (draft)

Status: **draft, prepared, not handed off** (2026-11-29). Held until the operator answers report 4 (C1/C2), and to be critiqued first.

Origin: candidate 4's measurement M (candidates/face-led-speech.md §6), rewritten with every correction of its failures critique (candidates/critique-face-led-speech-failures.md §4.4, items 1–9). The novelty critique (candidates/critique-face-led-speech-novelty.md) found that nothing on Seamless has measured this for content. Berner et al. 2026 measured only timing and utterance length, with about one point of balanced-accuracy gain from faces. Holler 2022 and Trujillo & Holler 2021 report pre-onset gaze and kinematics that differ by social action.

## Why it matters, whatever happens to candidate 4

Any core in which the agent's face and its own words come from one state (known-failures row 7) presupposes that, in people, the face before speaking carries information about what will be said, beyond what the conversation so far predicts. If it does not, the face can only follow words or a shared low-dimensional state. If it does, by how much and on which channels sets how rich the face–words link can be (constraints.md, K9 and open item 4).

## What to build (offline only; no engine switch)

1. **Turn-initial onsets.** Utterances by person p that start a turn after the partner spoke, with at least 1.5 s of p's own silence before. Silence comes from word times with margins, or from the VAD stream (a voice-timing number, covered by D95, about 1 KB per file).
   - Guard band: exclude [−0.3, 0) s before onset.
   - Drop interactions where the onset disagrees with JawDrop's rise by more than 0.3 s.
2. **Faces.** p's 17 AUs (column 19 dropped), head pose and gaze over [−3.0, −0.3) s, each on p's own session scale, at 10 Hz. Also, as the runtime-channel version, the same window low-passed to 1 Hz and sampled at 1 Hz.
3. **Text model (the baseline).** The strongest local text model available on the Mac. It gives log p(utterance | transcript so far) for each candidate. q_pop is reported as well, as a weaker baseline.
4. **Face model.** p(face window | utterance embedding e, transcript X): a small conditional density model, fitted on train people.
5. **Score.** For each onset, the candidate set is the true utterance plus 7 distractors. The face's contribution to choosing the true one is the gain log p(face | e, X) − log p(face | X), added to the text model's log-probability with one weight fitted on validation people. Report calibrated bits per onset over the text model alone.
6. **Distractors**, matched to the true utterance:
   - the same type (turn-taking reply, not backchannel or continuation);
   - length within ±30 % in words;
   - the same opening-word class (yes/no/backchannel/laugh/other);
   - from the same person within ±60 s;
   - topic cosine to the true utterance in a fixed band;
   - deduplicated.

## Tests and controls

- **Primary.** Gain in bits per onset over the text model, on held-out (test-split) people, with a person-level bootstrap.
- **Polarity control.** The same, with utterances whose first three words contain yes/no/backchannel tokens removed, and separately with head channels dropped.
- **Surrogates:**
  - the face window from another of p's onsets within ±30 s (not in the candidate set);
  - one far in time;
  - a within-class shuffle of candidate embeddings that keeps the face–onset alignment;
  - the scripted-prompt hash as a covariate, plus a prompt-disjoint split as sensitivity.
- **Runtime channel.** The primary test scored on the 1-Hz, 10-s version.
- **Mimicry** (replaces candidate 4's M3):
  - (a) does the listener's echo intensity (the interaction of partner and listener faces on the smile pairs) predict the reply beyond the other components?
  - (b) the gain from the raw face against the gain from the face residualised on the partner's face (linear at lags 0–3 s; nonlinear at lags to 10 s as sensitivity).
- **Fit-time report.** The face model's pooled correlation with the partner's face through his words.

## Sealed predictions (to be fixed and timestamped before the run)

- **S1.** Primary gain > 0 at the person-level lower bound.
- **S2.** Gain beyond the polarity control ≥ 0.10 bits per onset at the person-level lower bound. This is the pre-registered effect size that would justify a core whose face previews its own words.
- **S3.** The runtime-channel gain ≥ half of the 10-Hz gain.
- **S4.** Mimicry: the raw-face gain exceeds the residualised gain by < 25 %. That is, what people commit to with their face is mostly not their echo of the partner.

## What counts as failure, and what each outcome means

| Outcome | Meaning |
|---|---|
| S1 fails | The pre-speech face carries nothing about content beyond text. Face–words designs reduce to common cause, and the face can only follow words. |
| S1 holds, S2 fails | The preview is polarity and type (yes/no, backchannels), a few hundredths of a bit; not enough to build a core on. |
| S3 fails | The information lives in sub-second movements; any design must read the face at 10 Hz, not 1 Hz. |
| S4 fails | People's commitments partly run through their echo of the partner. Excluding the echo from a face–words channel would remove real information, so the safety design must decide. |

## Budget

Fitting the face model and scoring about 26,000 test utterances (a few thousand eligible onsets) fits in memory on the Mac. Run time is dominated by the local text model's scoring of 8 candidates per onset.
