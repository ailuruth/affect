# Result: coupling-pretest

**Status (2026-11-30T13:33:17Z):** stage A done on the Mac (outcome-blind, aggregates only). Nothing is sealed.
- Stages C and D run on the operator's training cloud, which he starts himself (D155 point 6). Stage D also waits for his amendment on Seamless raw audio, and arm L for Q44.
- Stage A's "stage-1 sample counts" (the Full-Duplex-Bench sets) are not counted yet. They need the published benchmark files, which are downloaded once for the operator's own measurement (D155 point 3).

## Stage A: human ranges (splits_v3 train, tools/mechanism_couple_a.py)

- **Data:** 21,490 train files, every one with VAD (D154). 32 s, 0.17 GB.
- **Speech by VAD ∪ words** (primary since Q41) and by words only (WT); merged across gaps under 0.30 s.
- **Turns:** maximal runs of one person's timed words between the partner's.
- **Backchannel-like turn:** ≤ 3 tokens, all in INTERJ ∪ YES ∪ NO ∪ {<laugh>} (wt0-lists.md).
- **Statistics:** each row is p10 / p50 / p90 over listener-interactions.

| Quantity | Naturalistic | Improvised |
|---|---|---|
| speaking share, VAD ∪ words | 0.163 / 0.442 / 0.662 (n 9,038) | 0.291 / 0.519 / 0.706 (n 12,340) |
| speaking share, words only | 0.149 / 0.404 / 0.609 | 0.269 / 0.479 / 0.652 |
| median turn length (s) | 0.36 / 0.94 / 9.36 (n 8,953) | 0.35 / 0.56 / 2.19 (n 12,299) |
| median turn length (words) | 1 / 3 / 14 | 1 / 2 / 6.5 |
| backchannel-like share of turns | 0.000 / 0.125 / 0.357 | 0.026 / 0.135 / 0.322 |

**Reading:**
- VAD adds 3–4 points of speaking share over words alone, from the untranscribed vocalisations WT misses.
- Improvised turns are shorter and more evenly shared than naturalistic ones.
- H1's "human speaking-share range" is about 0.16–0.66 naturalistic and 0.29–0.71 improvised (p10–p90).

## Stage A recount: P3's backchannel range with the spec's definition (2026-11-30T13:43:10Z; the hand-off's note after stage A)

**Definition (M5 §5):** a turn of ≤ n words that starts while the other person has speech (VAD ∪ words) within ±1 s of its start. Turns are as above: maximal runs of one person's timed words between the partner's. Values are the share of a listener-interaction's turns, p10 / p50 / p90.

| n | Naturalistic (n 8,953) | Improvised (n 12,299) |
|---|---|---|
| 1 | 0.000 / 0.338 / 0.543 | 0.212 / 0.427 / 0.561 |
| 2 | 0.000 / 0.455 / 0.667 | 0.297 / 0.558 / 0.701 |
| 3 | 0.000 / 0.500 / 0.732 | 0.349 / 0.618 / 0.762 |
| lexicon (report, as above) | 0.000 / 0.125 / 0.357 | 0.026 / 0.135 / 0.322 |

**For the search session, before sealing:** the ±1 s condition barely filters. Turns are runs between the partner's words, and normal gaps between turns are under a second, so most turns start within 1 s of the partner's speech. These shares are therefore close to "the share of turns of ≤ n words".
- That includes short replies such as "yes, exactly" or "on Tuesday", not only listener tokens over the partner's speech.
- If the definition was meant to catch speech *over* the partner's (an overlap at the turn's start), "the partner is speaking at the turn's start" would be the stricter reading.
- I have not changed the definition; this is reported for the seal.

## Stage A recount 2: P3's backchannel range, spec §14 definition (2026-11-30T14:03:08Z; the hand-off's second note)

**Definition (§14):** a turn of ≤ n words that **starts while the other person is speaking** (VAD ∪ words, merged across gaps < 0.30 s, covering the turn's start) and is **followed by the other person's speech within 0.5 s of its end**. Values are the share of a listener-interaction's turns, p10 / p50 / p90.

| n | Naturalistic (n 8,953) | Improvised (n 12,299) |
|---|---|---|
| 1 | 0.000 / 0.273 / 0.487 | 0.152 / 0.375 / 0.517 |
| 2 | 0.000 / 0.351 / 0.596 | 0.200 / 0.478 / 0.642 |
| 3 | 0.000 / 0.385 / 0.636 | 0.222 / 0.522 / 0.690 |

- **Change from the ±1 s version:** the shares fall by about a fifth (n = 1 median 0.338 → 0.273 naturalistic, 0.427 → 0.375 improvised). They stay well above the lexicon's 0.13.
- **One plausible contributor, stated, not changed:** the other person's speech intervals are VAD segments merged with their words across gaps under 0.30 s. These run long, and often cover the start of a listener's short turn. Overlapping talk is also frequent in these conversations.
- The two earlier versions stay above as reports.

## Stage B: sealed (2026-11-30T14:24:29Z)

- **Twelve rows** registered in eval/registry.py: `M.couple_pre.{G0,P1,P2a,P2b,P2c,P4,P5,P3-S,P3-F,P3-L,P6,H1}.v1` (eval/mech_couple_pre.py). Last log line: 2026-11-30T14:24:15.724072+00:00 bbe5b0d918f72a63ce8c5a4cd0e41f6c86571ab2d78076c59efb7f2f580fefe6.
- **Protocol** (read doses, cost test, layer rule, parity split, Holm family, §14 definition, stage-A human ranges, instruments with their revisions): research/eval/registry/protocols/M.couple_pre.v1.json, sha256 0b0f746cc49daee4f8d44a3da56aa9f9e559f72e8c502a40d1893d90dd3f7601. That hash is in every row's source, so the log's hash chain covers it.
- **Instruments pinned:** MiniCPM-o 4.5 bf16 @ fb09628e, Q4_K_M GGUF @ 47eeee5b with llama.cpp-omni @ 7bee4334, Full-Duplex-Bench @ 35c6a95d, SmolLM2-1.7B @ effd688a, Parakeet-TDT 0.6B v2 @ c00e3877, Silero-VAD v6.3, ECAPA @ 0f99f2d0, engine/boundary/voice.py by sha256.

**Three readings I had to make where the spec leaves a detail open.** If the search session disagrees, a v2 is sealed before any run; nothing is edited.
1. **Base level 0.05 for the pass tests,** the level §7 gives for the cost test.
2. **The Holm family is the nine rows** of §7's first paragraph. P6 is a control read by the cost test alone. §7's later line "Holm applies across P1–P6" is read as this family.
3. **P3 has a threshold per stratum** (0.30 / 0.22). A P3 row's p is the larger of the two strata's one-sided p, so the row passes only if it passes in both (an intersection-union test). Because P3's rows are in the same Holm family as stage 1's, the stage-1 rows' adjusted p can be final only after stage 2. Until then a stage-1 row's Holm step-down is reported as provisional.

**Not counted on the Mac:** stage A's stage-1 sample counts are the published 137 and 200. They are checked against the benchmark files at stage C.

**Next:** stage C, on the operator's training cloud, which he starts himself.

## Stage B v2: sealed (2026-11-30T14:32:27Z; the hand-off's note on the seal's readings)

- **What changed:** the three readings were agreed. The one change requested is two Holm families, one per stage, each at 0.05:
  - stage 1: P1, P2a, P2b, P2c, P4, P5;
  - stage 2: P3-S, P3-F, P3-L.

  Nothing else changed.
- **Sealed:** all twelve rows again, as `M.couple_pre.*.v2`. Last log line: 2026-11-30T14:32:18.426518+00:00 ea087b479928e3bf40509ec0ec78193ef1846098e1645c6241e3412521b85e70.
- **Protocol:** research/eval/registry/protocols/M.couple_pre.v2.json, sha256 867fbdefab9c9595bcabcc65116d1503e2bbd284fcc913bd0296da12429f06a9. It names v1 as superseded before any run.
- **v1 is kept:** its rows and protocol stay in the registry as a record, and are not scored.
- **The provisional note under v1's reading 3 no longer applies:** stage 1's adjusted results are final when stage 1 ends.

## Withdrawn (2026-11-30T15:38:50Z; operator decision of 2026-12-01, D161)

The operator withdrew MiniCPM-o 4.5 as the interaction layer. OpenBMB's own documentation says M1, M2 and M3 chips cannot run its real-time duplex streaming, and he will not run the layer on a cloud GPU.

**This measurement will not run.** Stages C to E are cancelled. The model files and the llama.cpp-omni build are removed from this Mac.

**What stays, as a record:**
- the sealed rows `M.couple_pre.*.v1` and `.v2` and their protocol files, unscored;
- stage A's human ranges above, which do not depend on MiniCPM-o.

The stage-A ranges (speaking share, turn length, backchannel-like share) may still serve the small timing model that replaces the layer (D161 point 5).
