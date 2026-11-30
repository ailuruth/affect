# Amendment W: speech timing from the transcripts' word times, so the three measurements need no VAD files (version 1, 2026-11-30)

## Why

The Mac stopped both hand-offs at their first step (results/face-foretells-words.md, results/history-bottleneck.md). Each asked for the dataset's VAD files to be opened. Spec row A13 says "VAD … never opened", and the loader refuses them. The hand-offs read D95 as permitting VAD, and asked the Mac to amend A13. A hand-off cannot loosen a safety assertion, so the Mac rightly put it to the operator as Q41.

**Lesson L28:**
- A hand-off may not presume a change to a build-spec safety row (A1–A…), an operator decision, or the loader's allow and deny lists.
- If a measurement needs one, the hand-off says so as a question for the operator, and also gives a variant that runs without it.
- Before any hand-off, check its inputs against spec.md §A rows, not only against the DECISIONS entries.

**This amendment is that variant.** It defines every speech and silence interval from the transcripts, which the loader already reads. It applies to all three measurement specs:
- face-foretells-words;
- history-bottleneck;
- partner-specificity-source.

Q41 then only decides which variant is primary:

| Q41 answer | Primary | Sensitivity |
|---|---|---|
| **Keep A13** | this amendment (W) | the audio check of §4 |
| **Allow VAD** | the specs as handed off (VAD *and* words) | W, reported beside it |

**Until Q41 is answered, the Mac may run W's outcome-blind counts (§5 step W0), which need nothing new.** Nothing is sealed or fitted until the answer.

## 1. What the transcripts give

- Each line is a segment: `{"words": [{"word", "start", "end", "score"}, …], "start", "end", "transcript"}`, with times in seconds from the start of the interaction (research/seamless-interaction.md).
- Word times come from a forced alignment of each participant's own channel.
- **What they miss:**
  - untranscribed vocalisations (laughter, breaths, some non-lexical backchannels such as a closed-mouth "mm");
  - fillers the recogniser dropped;
  - words left without times (numerals, for example).

## 2. Definitions under W

**Speech intervals of a person.** The union of:
- every timed word, padded by 0.10 s on each side;
- for each segment with any untimed word, the whole segment [start, end] (conservative: the segment counts as speech);
- gaps shorter than 0.30 s between these intervals are merged.

Low-score words count as speech. Speech is never dropped for low confidence, because dropping it would admit vocalising frames into silence.

**Silence of a person.** The complement of their speech intervals. Every margin in the specs is kept, and widened as below.

**Speaking onset** (face-foretells-words). The start of the first timed word of a turn-taking reply, after at least 3.3 s of the person's silence under W.
- **Guard band:** the pre-onset window ends at −0.5 s, not −0.3 s, because an untranscribed filler or in-breath can precede the first timed word.
- **Rule G (§5 of that spec)** becomes a test of −0.5 s against −0.8 s.
- **The per-interaction timing check is kept.** It compares the median lag between word start and the JawDrop rise; |median| > 0.3 s drops the interaction. It now also guards W's alignment quality, per interaction, never per onset.

**Listener silence** (history-bottleneck and partner-specificity units). The windows of each spec remain as stated, with "no VAD speech and no word" read as "no W speech". The spec's 0.5-s margin before any listener speech becomes **0.8 s**.

**Turns and continuation.** These are unchanged: they already come from word times (`voice_features.turn_gap_s`).

## 3. What W cannot remove, and how each spec bounds it

The risk is a "silent" listener or a "silent" pre-onset window that in fact holds an untranscribed vocalisation, mainly laughter and closed-mouth backchannels. Its effect on the face target is articulation-like movement (jaw, lips, cheeks), which history or face readers could then predict.

- **The bias is the same across arms.** Both arms of every comparison use the same units, so a contaminated unit adds noise and a shared offset, not a difference between readers. The exception is any reader whose input predicts the vocalisation itself. For example, his joke predicts her laugh, which W fails to exclude. That reader then gains through her undetected laugh.
- **Bound: an articulator-dropped target.** Each spec reports its primary readout with the articulators dropped. The jaw and lip AUs are dropped (JawDrop, LipsParts, LowerLipDepressor, LipStretcher, LipFunneler, LipPuckerer, LipTightener, LipPressor, LipSuck, ChinRaiser).
  - face-foretells-words already has this variant in S2r;
  - history-bottleneck adds it to its robustness row R. The masked V of Λ already excludes LP, CR and BU, the laugh channels;
  - partner-specificity adds it as a robustness report.
- **A result that holds only with the articulators** is reported as "possibly carried by untranscribed vocalisation under W".
- **Laughter specifically:** units whose window overlaps the partner-laugh or own-laugh signal the pipeline already computes (f_laugh, from face) are **not** excluded. That would select on the outcome. Their share is reported.

## 4. The audio check (sensitivity, small, already permitted)

A13 itself allows audio files reduced, file by file, to voice numbers and then deleted (D95: pitch, loudness and timing as numbers). So W's miss rate can be measured without the VAD files. On a fixed random set of 200 train interactions, the Mac:
- fetches each participant's audio channel;
- reduces it to 10-Hz RMS loudness in dB;
- deletes the audio.

**Readout:** among frames W calls silent for a person, the share where that person's own-channel loudness is at least 6 dB above both:
- their own median loudness in W-silent frames;
- the partner's channel at the same frame, to rule out bleed.

Reported overall and inside the specs' unit windows.

- **If the share inside unit windows is ≤ 10 %:** W stands as primary.
- **If it is > 10 %:** each spec's primary readout is also reported on the subset of units in those 200 interactions that the loudness check calls clean. Each spec states this as "W contaminated at x %".

**The check is optional** if the transfer is impractical:
- audio is the largest stream;
- 200 interactions is about 400 channel files;
- the Mac states its size before fetching.

## 5. Order of work

- **W0 (now, outcome-blind, train only, no new data):** counts under W for each spec:
  - onsets;
  - silent-listener units by type;
  - units per person;
  - the share of segments with untimed words;
  - the share of interactions dropped by the timing check.

  These replace the VAD-based counts each spec's step A asks for.
- **W1 (after Q41):** the audio check of §4, if Q41 is "keep" or the operator wants it either way.
- **Then each spec as handed off,** with W's definitions where Q41 says.

## 6. What changes in each hand-off

| Hand-off | Changes under W |
|---|---|
| to-test/face-foretells-words.md | step 1: no VAD, no A13 amendment; silence, onset and the guard band per §2; rule G compares −0.5 s with −0.8 s; S2r's articulator-dropped arm is also reported for S1 |
| to-test/history-bottleneck.md | stage A: no VAD; listener silence per §2 with a 0.8-s margin; the articulator-dropped target is added to row R; crosstalk counts are replaced by the share of segments with untimed words |
| partner-specificity-source (not yet handed off) | face unit per §2; articulator-dropped report; its hand-off will be written with W from the start |
