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

## WT0, with the lists and the JawDrop rule (2026-11-30T09:45:27Z; measurements/wt0-lists.md; outcome-blind, splits_v3 train, aggregates only)

Run by tools/mechanism_wt0b.py on the 17,848 splits_v3 train files present: 8,739 conversations, 17,478 person-interactions. 107 s, 3.1 GB. The v3 transfer is still running, so counts will rise a little. Nothing is fitted or sealed.

**JawDrop rule.** 30 Hz (the reduced hi30 stream), on each person's own scale. θ_J's "WT-silent frames" are read as frames outside the WT speech intervals, with no guard, because the guards are what this derives. This is my reading; say if another was meant.

| Count | Value |
|---|---|
| person-interactions with **no usable threshold** (silent and speech medians < 0.05 apart) | **10,920 of 17,478 (62.5 %)** |
| onsets with a rise / "no rise" | 235,677 / 42,160 |
| turn ends with a fall / "no fall" | 231,727 / 45,108 |
| median lead (word start − rise) | −0.074 s: the median rise comes *after* the first word starts |
| median trail (fall − word end) | −0.098 s |
| **g_on** (90th percentile of the lead, clipped to [0.3, 1.0]) | **0.635 s** |
| **g_off** (90th percentile of the trail, clipped) | **0.647 s** |
| interactions dropped by the timing check | 310 |

**Turns and types.** A turn is a maximal run of one person's timed words between the partner's. A reply onset is every turn except the conversation's first words.

| Count | Value |
|---|---|
| reply onsets | 824,595 |
| backchannel turns (≤ 3 tokens, all in INTERJ ∪ YES ∪ NO ∪ {<laugh>}) | 130,464 (15.8 %) |

**face-foretells-words units** (with the derived g_on and g_off; filters: turn-taking reply, ≥ 3.3 s of WT silence before the padded start, timing check, window [−3.0, −g_on) at least 80 % valid):

| Count | Naturalistic | Improvised |
|---|---|---|
| silent turn-taking replies | 36,270 | 64,109 |
| units after the timing check and window validity | 30,586 | 53,641 |

- **Opening class:** other 79.3 %, yes 12.3 %, backchannel 6.5 %, no 1.9 %, laugh 0.02 %.
- **Polarity-removed share** (words 1–3 hit POLARITY): 24.1 %.
- **A face-laugh onset in the window:** 0.66 % of units.
- **Projected test units** (scaled by files, 970 / 17,848): **4,578**, above the ~2,500 floor; **3,476** in the polarity-removed subset.

**history-bottleneck units under WT** (his turn end; no listener WT speech on [end, end + 5.0 s + g_on); the listener silent from g_off before the end):

| Count | Value |
|---|---|
| units | 11,591 |
| with ≥ 60 s elapsed | 10,241 |
| with ≥ 180 s elapsed | 6,071 |

**For the search session:**
- **62.5 % of person-interactions have no usable JawDrop threshold.** g_on and g_off come from the other 37.5 %, and the timing check can only judge those.
- **The median jaw rise follows the first word's start** (−0.07 s), not the 0.1–0.3 s lead the rule anticipated.
- **Not counted yet:** history-bottleneck's H4 return-unit counts at candidate θ (e64 similarity). Content words need STOP, which the tool does not hold yet. Both are a next step.

**Operator, 2026-11-30 (Q41, D154):**
- VAD files allowed, as timing numbers only (A13 amended; the loader validates every row as start and end numbers). The VAD transfer started at 2026-11-30T12:11:47Z. Under amendment WT, **VAD with words is now primary**, with WT reported beside it.
- "Train decides, test replicates" is accepted for the mechanism measurements, with predictions sealed before any run.

## VAD crosstalk check (2026-11-30T15:23:03Z; measurements/after-q41.md §1; outcome-blind, splits_v3 train, aggregates only)

**What it measures:** the share of the partner's timed-word time during which the listener's VAD is on while the listener has no timed word. Every train listener-interaction is counted, with all 21,490 files having VAD; the grid is 10 ms. Word intervals carry the WT padding (tools/mechanism_wt0.py), on both sides.

| Stratum | Pooled share | Per listener-interaction p50 / p90 | Partner word hours | Listener-interactions |
|---|---|---|---|---|
| naturalistic | 0.019 | 0.013 / 0.043 | 196.6 | 8,953 |
| improvised | 0.024 | 0.021 / 0.047 | 461.2 | 12,299 |

**Decision by the rule (> 10 % → WT primary):** neither stratum falls back. **VAD with words is primary in both strata**, with WT reported beside it, and WT's bound variants become reports. tools/mechanism_crosstalk.py.

## Units recounted with VAD as primary (2026-11-30T15:37:37Z; after-q41.md §2; outcome-blind, splits_v3 train, aggregates only)

**Definitions (tools/mechanism_vad_units.py):**
- **Unit:** a turn-taking reply that is not a backchannel turn (wt0-lists.md §2).
- **Onset:** its first word's start. It is moved back to the start of a VAD segment that covers that start, or that ends within the 0.5-s VAD margin before it.
- **Silence:** ≥ 3.3 s before the onset with neither VAD speech nor a timed word of the person.
- **Window:** [−3.0, −0.3) s, at least 80 % valid.
- **Not applied:** the JawDrop timing check. Under WT it dropped 310 of 17,478 person-interactions.

**Counts:** all 21,490 train files, 68 s, 0.16 GB.

| Count | Naturalistic | Improvised |
|---|---|---|
| silent turn-taking replies | 50,388 | 138,035 |
| units after window validity | 42,837 | 113,820 |

**Projected test units** (scaled by files, 970 / 21,490): **7,071**, above the ~2,500 floor.

**Why this exceeds the WT count** (84,227 on 17,848 files): WT's silence rule adds the word padding and g_off (about 0.75 s) to the 3.3 s, and its window ends at −g_on (0.635 s) rather than −0.3 s.
