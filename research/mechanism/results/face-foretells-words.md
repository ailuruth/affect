# Result: face-foretells-words (status, 2026-11-30T09:04:35Z)

**Not run yet. Waiting on the operator (research/questions.md Q41).**

- **Where it stopped:** step 1 (face-foretells-words) / stage A (history-bottleneck). Both need the dataset's VAD files. Spec row A13 ("VAD and the denylist names never opened") forbids opening them, and the loader refuses them.
- **The conflict:** the hand-off says D95 permits VAD as a voice-timing number. A13 was written with D95 in view and names VAD explicitly. A hand-off under research/mechanism/ cannot amend a safety assertion, so the amendment was put to the operator as Q41 rather than made.
- **Nothing has been fitted, counted or sealed** for this measurement. No `M.*` prediction is registered.

**If the operator allows VAD:** amend A13, the loader's ALLOW_FIELDS and A13's test (one amendment for all three measurement specs); transfer VAD; then run as handed off.

**If the operator keeps A13:** the measurement stays blocked at step 1. Reworking its onset and silence definitions around the transcripts' word timings is for the search session.

## WT0, partial (2026-11-30T09:24:05Z; amendment WT §5; outcome-blind, splits_v3 train, aggregates only)

Run by tools/mechanism_wt0.py on the 17,160 splits_v3 train files on this Mac so far: 8,580 complete conversations. The v3 transfer is still running, so these counts will rise. Nothing is fitted or sealed.

| Count | Value |
|---|---|
| segments | 697,238 |
| segments with an untimed word | 11,448 (1.64 %) |
| timed speech (words padded by p_w = 0.10 s, gaps < 0.30 s merged) | 483.7 h |
| speech added by the whole-segment rule for untimed segments | 2.49 h (0.5 % of the timed speech) |
| timed non-speech tokens (no letter or digit, or bracketed) | none found |
| transcript bleed: her timed word matching his (same normalised form) within 0.2 s | 20,106 of 5,610,568 words (0.36 %) |
| reply onsets: first timed word of a segment whose previous timed word (either person) was the partner's | 370,594 |
| of these, with ≥ 3.3 s of the person's WT silence before the padded start (g_off default 0.8 s) | 119,551 (32.3 %; about 14 per conversation) |

**face-foretells-words only:** scaled to the splits_v3 test side (970 files, about 485 conversations), about 6,800 onsets pass the silence rule *before* the type filter (backchannels and continuations removed). That is above the hand-off's ~2,500 floor at this stage; the type filter will lower it.

**Not counted, because the specs leave them open.** These are needed from the search session to finish WT0:
- **g_on and g_off:** "the JawDrop rise past a fixed threshold" has no threshold value. Defaults g_on 0.5 s and g_off 0.8 s are used above.
- **Types, opening class, polarity, per-spec units and the face-laugh share:** the backchannel, opening and polarity lexicons, and history-bottleneck's greeting, closing and content-word lists, are described but not given as lists.
- **Interactions dropped by the timing check:** this needs the JawDrop threshold.
- **partner-specificity baseline coverage:** not handed off.
