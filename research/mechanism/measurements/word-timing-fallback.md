# Amendment WT: speech timing from the transcripts' word times, so the three measurements need no VAD files (version 2, 2026-11-30)

Version 1 was spot-checked by an independent reviewer: "ready after 8 fixes" (§8 maps them). Version 2 applies all eight. It is renamed from "W" to **WT**, because partner-specificity already uses "W" for its within-conversation pair group.

## Why

The Mac stopped both hand-offs at their first step (results/face-foretells-words.md, results/history-bottleneck.md):
- Each asked for the dataset's VAD files.
- Spec row A13 says "VAD … never opened", and the engine's loader refuses them.
- The hand-offs read D95 as permitting VAD and asked the Mac to amend A13.
- A hand-off cannot loosen a safety assertion, so the Mac rightly put the question to the operator as Q41.

**Lesson L28.** A hand-off may not presume a change to:
- a build-spec safety row;
- an operator decision;
- the loader's allow or deny lists.

If a measurement needs such a change, the hand-off states it as a question for the operator and gives a variant that runs without it. Before any hand-off, its inputs are checked against spec.md's A rows and §3.1, not only against DECISIONS.

**This amendment is that variant.** Every speech and silence interval comes from the transcripts, which the engine's loader already reads. It applies to three specs: face-foretells-words, history-bottleneck and partner-specificity-source. Q41 only decides which variant is primary:

| Q41 answer | Primary | Reported beside it |
|---|---|---|
| **Keep A13** | WT | WT's bound variants (§3); the audio check (§4) if it can be run |
| **Allow VAD** | the specs as handed off (VAD *and* words) | WT |

**Before Q41 is answered,** the Mac may run step WT0 (§5): outcome-blind train counts that need nothing new. Nothing is sealed or fitted before the answer.

## 1. Rules

- **Path:** WT runs only through `engine/dyads/loader.py`, whose allow list has no VAD. research/harness/loader.py and research/harness/fetch.py allow-list `metadata/vad` and are not used.
- **Nothing to git:** WT's per-person intervals, per-unit flags and any loudness arrays are per-unit data. They live under ~/affect-models or the ignored research/data/. Only aggregate counts and readouts are written or printed.
- **No labels:**
  - no `emotion_*` field and no classifier;
  - lexicons are fixed lists;
  - laugh onsets are the existing face instrument (engine/dyads/laughs.py `laugh_onsets`, D127).

## 2. Definitions under WT

**What the transcripts give.** Segments `{"words": [{"word", "start", "end", "score"}, …], "start", "end", "transcript"}`, with times in seconds from the start of the interaction. The word times come from a forced alignment of each participant's own channel. What they miss:
- untranscribed vocalisations: laughter, breaths, closed-mouth "mm";
- dropped fillers: a turn-initial "um" is often omitted;
- **lexical backchannels said over the partner's speech** ("yeah", "right"), which recognisers often delete. That is exactly the listener-unit case;
- untimed words (numerals, for example).

**Speech intervals of a person.** The union of:
- every timed word, including any timed non-speech token, padded by p_w on each side;
- for each segment with any untimed word, the whole segment [start, end];
- gaps shorter than 0.30 s merged.

Low-score words count as speech. Every choice errs toward more speech.

**Guard and margins**, derived in WT0 on train, outcome-blind (§5):
- **g_on** (lead before speech): the 90th percentile, over turn-taking onsets on train, of how far the JawDrop rise leads the first timed word. The rise is the same fixed-threshold JawDrop rise the face spec's timing check uses. Clipped to [0.3, 1.0] s.
- **g_off** (trail after speech): the 90th percentile of how far the JawDrop fall trails the last timed word of a turn. Clipped to [0.3, 1.0] s.
- **p_w** = 0.10 s. It is reported, not tuned.
- **Defaults** if WT0 has not run when the operator answers: g_on = 0.5 s, g_off = 0.8 s.
- **Why these are outcome-blind:**
  - they use the face's articulation timing over all onsets;
  - none of the specs' readouts or reader comparisons enters;
  - for face-foretells-words, the outcome is word content, which never enters.

**Silence of a person.** Outside their speech intervals, and at least g_on before the start and g_off after the end of any interval.

**Per spec:**

| Spec | Under WT |
|---|---|
| face-foretells-words | **Onset:** the start of the first timed word of a turn-taking reply. **Silence:** at least 3.3 s of the person's WT silence before the *padded* start of that word. **Window:** ends at −g_on, not −0.3 s. **Rule G:** tests −g_on against −(g_on + 0.3 s): within 1 SE keeps −g_on; otherwise S1 and S2 use −(g_on + 0.3 s). **Near-in-time swap windows:** use WT silence too. **Per-interaction timing check:** kept as written; it now also guards alignment quality, per interaction, never per onset. |
| history-bottleneck | **Unit rule:** no listener WT speech on [end(u_n), end(u_n) + 5.0 s + g_on), and the listener has not spoken within g_off before end(u_n). With the defaults this is [end, end + 5.5 s) plus the trailing guard. **Baseline listening-only frames:** exclude g_on before and g_off after any listener speech. |
| partner-specificity-source | **Face unit:** at least 3.7 s of listener WT silence, with g_on before any listener onset and g_off after her last speech. **Baseline:** its ±0.5 s becomes −g_on / +g_off. **Latency units** now measure the gap to her **first transcribed word**, and are reported as such. |

**Turns and continuation:** unchanged; they already come from word times (`voice_features.turn_gap_s`).

## 3. What WT cannot remove: the bias per spec, and the bound for each

The risk is that a "silent" window holds an undetected vocalisation. It is **not** the same across arms in general (version 1 was wrong here). Per spec:

**face-foretells-words: a filler leak favours the face arm.**
- A dropped turn-initial "um" or in-breath can come more than g_on before the first timed word.
- It signals hesitation, so it predicts content. Only the face arm sees it.
- The near-in-time swap windows are listening windows, so they do not cancel it. Net gain is biased upward.
- **Bound, part of the decision under WT:**
  - S1 passes only if it also passes with the articulator set dropped. This is the set S2r already uses: JO, PUK, FUN, LS, LPR, LRO, CHR, from AU_MAP.
  - S2's pass needs S2r, unchanged.
- **Laughs:**
  - Here the face is the input, not the outcome, so excluding onsets whose window holds the person's own laugh onset is legitimate. It is a sensitivity: a laugh before "haha, yes" is real information.
  - It is reported, not required.

**history-bottleneck: readers that predict her undetected vocalisation gain.**
- His joke predicts her laugh, which WT may miss.
- The primary masked V already excludes LP, CR and BU, the laugh channels. But laughter also moves LT and the head.
- **Bounds:** two variants are added to robustness row R, which already requires all ≥ m. A history pass under WT needs both:
  - **articulator-dropped V:** Π̃₀ with the articulator set masked the way LP, CR and BU are, refitted in fold;
  - **laugh-excluded:** units within ±2 s of either person's laugh onset dropped.

**partner-specificity-source: undetected laughs that differ by partner inflate the dyad component, and favour the F key over the T key.**
- The articulator bound does nothing here: the six target groups and the F key already exclude the articulators.
- **Bound:** its existing laugh-excluded sensitivity (windows within ±2 s of either person's laugh onset) becomes **required** for the F-versus-T readouts and for the dyad-component pass. A pass that does not hold laugh-excluded is reported as "possibly carried by undetected laughter under WT".

**General rule.** Under WT, each spec's bound variant is part of its pass condition, whether or not the audio check runs.

## 4. The audio check (optional; it estimates how much WT misses)

**Run it only if all hold. Otherwise it is dropped, and §3's bound rule carries the decision alone.**
- A per-file, per-participant audio URL exists in the S3 layout. Check by HEAD request, without download.
- Fetching it is within A13's existing audio provision, by the Mac's own reading of A13. A13 foresees audio file names fixed after the pilot; the search session cannot decide this.
- Audio is not only in HF tars. Those bundle other people's audio or video, which would break "file by file" and "video never read".

**Reducer.** Only the spec's own §1.2.4 functions (spec.md §3.1): EN, and its energy flag, at 9 dB above a 10th-percentile floor over 30 s. The audio is deleted file by file. No new reducer.

**Sample.**
- 200 train interactions.
- Seed 0, with the naturalistic share equal to that stratum's train share.
- Both are sealed before any fetch.
- The Mac states the transfer size first.

**Bleed.**
- Per interaction, estimate the leakage of his channel into hers. Regress her EN on his over frames where only he speaks under WT.
- Her flag then uses the residual.
- Frames where both channels are loud after leakage removal are counted as **unmeasured**, not as clean.

**Readout, by unit.** A unit is flagged if her own-channel flag (after leakage) is on for at least 0.2 s contiguous inside the unit's silent window. Reported:
- shares of flagged and of unmeasured units;
- by spec, unit type and stratum.

**Decision.** The subset is too small to re-estimate any readout, so the check does not re-score anything.
- **Flagged share > 10 %** for a spec: that spec's result is labelled "WT contaminated at x %". The §3 bound variants become the reported headline, not only a condition.
- **Otherwise:** the primary stands, with the bound as a condition.

## 5. Order of work

**WT0 (now; outcome-blind, train only, no new data).** For each spec:
- onsets, units by type and stratum, units per person;
- the share of segments with untimed words, and the extra speech time added by the whole-segment rule;
- timed non-speech tokens: their types and counts;
- the distributions giving g_on and g_off;
- the share of units with a face-laugh onset in the window;
- the share of interactions dropped by the timing check;
- **transcript bleed:** her words that match his within 0.2 s at overlapping times. This replaces the "VAD crosstalk" count;
- partner-specificity: baseline coverage (at least 5 s);
- face-foretells-words: the projected test-onset count under WT, against the hand-off's ~2,500 floor. If it falls below, say so before sealing.

**WT1 (after Q41):** the audio check of §4, if its conditions hold.

**Then each spec as handed off,** with WT's definitions and bounds where Q41 says.

## 6. What changes in each hand-off

| Hand-off | Under WT |
|---|---|
| to-test/face-foretells-words.md | Step 1: no VAD and no A13 amendment. Onset, silence, window and swap windows per §2; rule G per §2; S1 needs its articulator-dropped arm (§3). WT0's test-onset projection is checked against the 2,500 floor before sealing. |
| to-test/history-bottleneck.md | Stage A: no VAD. Units and baseline per §2; the crosstalk count becomes transcript bleed; row R gains the articulator-dropped V and the laugh-excluded variant (§3). |
| partner-specificity-source (not yet handed off) | Face unit, baseline and latency per §2; laugh-excluded required (§3). Its hand-off will be written with WT from the start. |

## 7. What a WT result can and cannot say

- **A pass that survives its bound** is real at the population level. Its size may still be biased by what the bound does not catch: lexical backchannels the recogniser deleted, on channels the bound keeps.
- **A null under WT** is a null for transcribed speech timing. Undetected vocalisation adds noise, which biases toward the null, so a WT null is weaker than a VAD null. It is labelled so.

## 8. Spot-check map (version 1 → 2)

| Fix | Where |
|---|---|
| 1 "same across arms" rewritten: filler leak (face-foretells-words), dyad/F-key bias (partner-specificity) | §3 |
| 2 bound per spec: AU_MAP codes; laugh-excluded required for partner-specificity | §3 |
| 3 margin after her speech ends; baseline margins settled | §2 (g_off; per-spec table) |
| 4 guard and margins derived in WT0 | §2, §5 |
| 5 audio check rebuilt: §1.2.4 reducer, leakage-calibrated bleed, unit shares, decision tied to bound variants, source verified first or dropped | §4 |
| 6 nothing to git; engine-loader-only path | §1 |
| 7 crosstalk count fixed; missing WT0 counts added | §5 |
| 8 renamed W → WT | title |
