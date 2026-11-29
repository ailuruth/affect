# M3 pilot: what the released Seamless streams are (written 2026-11-29T17:17:28Z)

20 files (10 naturalistic pairs, people of the train side of splits_v2), 0.98 h. Numbers only; the files stay on this Mac (research/data/, git-ignored).

## 1. FAUValue columns against his own speech (word times)

| rank | column | README name at that index | r with speech |
|---|---|---|---|
| 1 | 20 | JawDrop | 0.271 |
| 2 | 0 | InnerBrowRaiser | 0.168 |
| 3 | 14 | LipPuckerer | 0.159 |
| 4 | 1 | OuterBrowRaiser | 0.133 |
| 5 | 22 | JawSideways | 0.122 |
| 6 | 16 | LipFunneler | 0.075 |

Columns 12 and 19 identical in 20 of 20 files.

## 2. Transcripts

Share of segments with punctuation: 0.98.

## 3. Head: 1-4 Hz power per axis, ±1 s around his own yes-type and no-type words

Each value is the axis's 1-4 Hz power around those words divided by its own mean power over the file (1 = no change).

| stream | axis | yes words / baseline | no words / baseline |
|---|---|---|---|
| alignment_head_rotation | 0 | 1.97 | 2.07 |
| alignment_head_rotation | 1 | 0.84 | 4.15 |
| alignment_head_rotation | 2 | 1.07 | 2.21 |
| head_encodings | 0 | 1.65 | 1.65 |
| head_encodings | 1 | 0.90 | 3.59 |
| head_encodings | 2 | 1.24 | 1.75 |

Words counted: 124 yes-type, 11 no-type.

## 4. Gaze (gaze_encodings)

1st-99th percentile per column, mean over files: [[-1.274, -0.552], [0.822, 0.16]].
Mean correlation with alignment_head_rotation axes (rows gaze 0, 1; 19 files with no constant column): [[-0.01, -0.12, -0.12], [-0.13, 0.09, -0.09]].

## What this decides (D117, 2026-11-29T17:18:03Z)

- **Head pose:** `movement/alignment_head_rotation`.
  - Columns: pitch (axis 0, which rises with his own yes-type words: nods), yaw (axis 1, which rises only with no-type words: shakes) and roll (axis 2).
  - Units look like radians.
  - Signs are not yet confirmed against the operator's tracker; that is checked before any transfer to the agent's own head.
  - `movement/head_encodings` follows the same axes on another scale. It is documented as a "neural encoding" of head position and rotation, so it is not used.
- **Gaze:** `movement/gaze_encodings` (two columns, almost uncorrelated with head rotation; column 0 spans the wider range). It is documented as an encoding of gaze direction; which column is horizontal is still to be confirmed.
- **FAUValue:** column 20 (JawDrop in the README's list) follows speech most closely, which supports the README's name order. Columns 12 and 19 are identical in every file; 19 is dropped, as in the harness.
- **Transcripts:** punctuated, so the question form (qform) can read them.
- **Limits:** 11 no-type words only; one pilot. Documentation sources: the Seamless Interaction README and dataset card (no units or axes are documented there).
