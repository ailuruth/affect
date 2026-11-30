# Result: face-foretells-words (status, 2026-11-30T09:04:35Z)

**Not run yet. Waiting on the operator (research/questions.md Q41).**

- **Where it stopped:** step 1 (face-foretells-words) / stage A (history-bottleneck). Both need the dataset's VAD files. Spec row A13 ("VAD and the denylist names never opened") forbids opening them, and the loader refuses them.
- **The conflict:** the hand-off says D95 permits VAD as a voice-timing number. A13 was written with D95 in view and names VAD explicitly. A hand-off under research/mechanism/ cannot amend a safety assertion, so the amendment was put to the operator as Q41 rather than made.
- **Nothing has been fitted, counted or sealed** for this measurement. No `M.*` prediction is registered.

**If the operator allows VAD:** amend A13, the loader's ALLOW_FIELDS and A13's test (one amendment for all three measurement specs); transfer VAD; then run as handed off.

**If the operator keeps A13:** the measurement stays blocked at step 1. Reworking its onset and silence definitions around the transcripts' word timings is for the search session.
