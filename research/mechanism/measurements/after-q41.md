# What the operator's answer to Q41 changes for the four hand-offs (2026-11-30)

**The answer (D154):**
- the voice-activity files are opened, as timing numbers only: A13 is amended, and the loader validates every row as {start, end} numbers;
- **"train decides, test replicates" is accepted** for the mechanism measurements, with predictions sealed before any run.

The second item settles the departure every spec stated for the operator to overrule. It is now his standing choice, and no spec needs to repeat the caveat.

## 1. The rule for every hand-off

**VAD with words is primary; WT is reported beside it** (word-timing-fallback.md, first table).
- "Speech" means VAD speech **or** a timed word, with each spec's VAD margins: 0.5 s unless the spec says otherwise.
- WT's derived guards (g_on = 0.635 s, g_off = 0.647 s) apply only to the WT variant.

**One check first: VAD crosstalk, per spec, outcome-blind on train.**
- Measure the share of the partner's timed-word time during which the listener's VAD is on while she has no timed word.
- **If it exceeds 10 % in a stratum,** that stratum uses WT as primary for that spec, decided before sealing. This is the partner spec's §8 rule, now applied to all four.
- **The reason:** a VAD channel that picks up the other person turns "silent listening" into mutual pauses.

**WT's bound variants under VAD-primary:**
- the laugh-excluded condition, the articulator-dropped arms and the first-token latency variant become **reports**, not pass conditions (word-timing-fallback.md §3 applies them as conditions only under WT);
- VAD hears vocal laughs and closed-mouth backchannels, so the risk they addressed is much smaller;
- exception: if a stratum falls back to WT by the crosstalk rule, the bounds are pass conditions there again.

## 2. Per hand-off

| Hand-off | Changes |
|---|---|
| M1 face-foretells-words | As originally handed off: silence ≥ 3.3 s by VAD and words; window [−3.0, −0.3) s; rule G compares −0.3 s with −0.5 s. The WT counts (wt0-lists.md §6) stay as the WT variant's. Its test-onset count must be redone under VAD, against the ~2,500 floor, before sealing |
| M2 history-bottleneck | §2's VAD form: no listener VAD speech or word on [end(u_n), end(u_n) + 5.5 s), and listener silence by VAD and words for 0.5 s before end(u_n). The crosstalk count replaces transcript bleed as the stage-A check. The unit count is redone under VAD (the WT count was 47,297 naturalistic) |
| M3 partner-specificity | §3's VAD form ([end, end + 4.5 s); baseline frames 0.5 s from any listener speech). The laugh-excluded condition becomes a report. The selection SRM's vocalisation rate uses VAD, and loses the "transcribed" label. UB_L's latency is the gap to her first VAD onset or word. Stage A's graph and pair counts are unchanged; only unit yields are recounted |
| M4 learning-by-living | Reply definition with VAD: the partner's turn end is the end of his VAD speech or last word, followed by ≥ 1.0 s with neither; his reply onset is his first VAD onset or word in [e − 1.0 s, e + 5.0 s). Backchannel turns are still excluded by wt0-lists.md §2, on his words. The WT bound variants become reports. The JawDrop check still only excludes |

## 3. Nothing else changes

- The specs, their gates, their seals and their predictions stand.
- Every seal still precedes any fit on real targets.
- The test side of each is one replication, now by the operator's choice.
