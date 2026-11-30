# Result: history-bottleneck (status, 2026-11-30T09:04:35Z)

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

## WT0: H4 return-unit counts at candidate θ (2026-11-30T09:55:57Z; outcome-blind, splits_v3 train, aggregates only)

Run by tools/mechanism_wt0_h4.py on 17,994 splits_v3 train files. 546 s, 1.0 GB.

**Definitions used:**
- History units as in the WT0 above, with g_on 0.635 s and g_off 0.647 s. A unit's utterance is his turn: a maximal run of his timed words.
- **Eligible:** at least 4 content words (STOP = the NLTK 3.8 list, held verbatim, 179 words) and not GREET_CLOSE.
- **Return at θ:** an earlier eligible turn of his in the same interaction, ending at least 180 s before, with e64 cosine ≥ θ.
- **Has a match:** also an earlier eligible turn under 180 s back with cosine ≥ θ.
- **e64:** the projection now on this Mac, fitted on splits_v2 (D134). The splits_v3 projection comes with the M3 pipeline, and these counts can be redone with it.

| θ | return units | of them with a match |
|---|---|---|
| 0.5 | 343 | 229 |
| 0.6 | 107 | 53 |
| 0.7 | 30 | 7 |
| 0.8 | 4 | 0 |
| 0.9 | 0 | 0 |

- **Units:** 11,378 history units, of which 4,349 (38 %) are eligible.
- **For the seal:** returns are rare. Only θ ≈ 0.5 leaves a few hundred train units with matches, so H4's MDE80 will be large at any θ. "His earlier words return" within one interaction is uncommon in this dataset, with turns ≥ 3 min apart.

## WT0 redone with the spec's unit (2026-11-30T10:06:39Z; wt0-lists.md §6; outcome-blind, splits_v3 train, aggregates only)

Run by tools/mechanism_wt0_hist2.py on 18,415 splits_v3 train files. 524 s, 1.0 GB. The two counts above used his turn ends, which is only the pre-silence type; they are superseded by this.

**Unit:** the end of each of his transcript segments (every JSONL line), such that:
- the listener is not speaking at the end;
- there is no listener WT speech on [end, end + 5.0 s + g_on);
- there is no listener speech within g_off before the end;
- at least 2 s of listening-only frames lie in [start − 5 s, start). Listening-only means clear of her WT intervals widened by g_on before and g_off after.

**Type,** by the next timed word after the end: his within the 1-s turn gap (continuation), hers (turn-taking), otherwise pre-silence.

| Units | Naturalistic | Improvised |
|---|---|---|
| all | 47,297 | 43,857 |
| — continuation | 31,796 | 31,751 |
| — pre-silence | 14,242 | 11,457 |
| — turn-taking | 1,259 | 649 |
| **≥ 60 s elapsed (primary)** | **32,285** | 33,442 |
| — continuation | 21,403 | 24,114 |
| — pre-silence | 10,015 | 8,857 |
| — turn-taking | 867 | 471 |
| eligible for H4 (≥ 4 content words, not GREET_CLOSE) | 23,534 | 20,223 |

**Before sealing, as §6 asks:** the primary set has **32,285 naturalistic train units, under the ~40,000** at which P1's MDE80 is expected to stay ≤ m. The spec's inconclusive-by-design branch is therefore likely to apply. The v3 transfer is about 60 % through its train side here, so the final count will be higher. It is recounted once the transfer is complete.

**H4 on these units** (e64 from the splits_v2 projection; both strata pooled; overlap = the closest far pair's content-word sets share ≥ 2 words):

| θ | return units | with a match | overlap ≥ 2 | overlap share |
|---|---|---|---|---|
| 0.5 | 1,519 | 1,129 | 360 | 0.237 |
| 0.6 | 541 | 314 | 187 | 0.346 |
| 0.7 | 120 | 40 | 62 | **0.517** |
| 0.8 | 11 | 1 | 7 | 0.636 |

By §6's rule (the smallest θ at which at least half the pairs overlap by ≥ 2 content words), **θ = 0.7**. That leaves 120 return units on this partial train side, 40 with a match, so H4 will be reported with a large MDE80.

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

## Units recounted with VAD as primary (2026-11-30T15:37:37Z; after-q41.md §2; the crosstalk count replaces transcript bleed; outcome-blind, splits_v3 train, aggregates only)

**Unit** (the spec's unit, as in tools/mechanism_wt0_hist2.py, in §2's VAD form): the end e of each of his transcript segments, such that:
- the listener has no VAD speech or word on [e − 0.5 s, e + 5.5 s);
- at least 2 s of listening-only time lie in [start − 5 s, start), clear of her VAD and words widened by 0.5 s.

**Type:** set by the next speech after e. His word within 1 s makes a continuation; her word or VAD onset first makes it turn-taking; otherwise it is pre-silence. All 21,490 train files, 153 s, 0.16 GB (tools/mechanism_vad_units.py).

| Units | Naturalistic | Improvised |
|---|---|---|
| all | 49,014 | 54,782 |
| — continuation / pre-silence / turn-taking | 32,989 / 14,728 / 1,297 | 40,486 / 13,601 / 695 |
| **≥ 60 s elapsed (primary)** | **33,311** | 42,109 |
| — continuation / pre-silence / turn-taking | 22,141 / 10,279 / 891 | 31,008 / 10,587 / 514 |

**Against the WT count** (47,297 naturalistic on 18,415 files): about the same once scaled to the full train side.

**For the seal:** the primary naturalistic set is still **under the ~40,000** at which P1's MDE80 stays ≤ m. The spec's inconclusive-by-design branch is likely to apply.

**Not redone:** H4's e64 counts. They need the v3 projection.
