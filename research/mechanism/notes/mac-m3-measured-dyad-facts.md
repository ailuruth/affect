# Measured facts about the recorded conversations, from the Mac's M3 work (collected 2026-11-29)

Not a literature note: a summary, for design, of what the Mac session has measured on Seamless Interaction so far. Sources in the repository: research/build/m3-pilot.md (D117), research/build/m3-events.md (D127), DECISIONS.md D118, D129, research/questions.md Report 23. All numbers are partial (the transfer was about half done) and come from train-side people only; nothing here was measured on test people.

## What the data are
- 22,624 planned files (train 20,356: 11,028 improvised, 9,328 naturalistic; val 1,394; test 874). Kept per person: 17 facial action units, head pose (pitch, yaw, roll), gaze (2 columns), as 10-Hz block means; lip pull, cheek raise and jaw drop at 30 Hz; the released transcript. No audio features (D118 transfers movement streams only). 86 released files were empty.
- Conversations: the event table counts 4,462 complete conversations with about 273,700 utterances, about 61 utterances per conversation.

## Event rates (movement and words only, on the agent's own scale; D127)
- Laughs: about 2.3–2.5 per conversation.
- Utterances followed by the speaker looking strained ("trouble"): 4–5 per 100 (instrument read as the window mean; the choice was made after seeing the maximum's rate, and the file says so).
- Utterances followed by the listener's need signal: about 2 per 100.
- Laughs at misfortune: about 200 in 4,462 conversations; sentence-final laughs about 2,700.
- These rates moved by orders of magnitude with the choice of spread estimator before D127; they are plausible, not validated.

## Coupling between the two faces (D129)
- Minute-scale co-variation of a listener's channel with the speaker's channel, pooled over 5,565 train conversations (27,294 one-minute blocks): **only 6 face pairs reach |ρ| ≥ 0.2, all positive, all in the smile group** (lip pull–dimpler 0.32, lip pull–lip funneler 0.23, cheek raise–lip pull 0.22, each in both directions). No other face pair reaches 0.2.

## Face and speech (pilot, 0.98 h)
- Jaw drop follows the person's own speech most (r 0.27); inner brow raise 0.17, lip pucker 0.16. So own articulation dominates the face's movement while speaking (relevant to any reader of a speaker's face: articulation is the confound; critique of candidate 2, finding on T1).
- Head: nods (pitch power ×1.97) around own yes-type words, shakes (yaw ×4.15) around no-type words.
- Gaze is almost uncorrelated with head rotation.

## What this implies for candidate design
1. Cross-person face coupling at the minute scale is weak and confined to smiles. A core whose capability rests on rich face-to-face coupling has little to work with in these data; most of what links two people here runs through words and turns.
2. Rare events are rare: a 4-minute stranger conversation holds about 2 laughs and 2–3 "trouble" moments. Any mechanism that must learn person-specific structure from events has a handful of events per conversation (lesson L14).
3. The speaking face is dominated by articulation; the listening face is the cleaner window on a person's state.

## Correction (2026-11-29, from the critique of measurement spec 2)
- "Mostly single-session pairs" (used in the sketch briefs and earlier candidate files) is wrong. A Seamless V00 session is one pair doing a median of 9 interactions on different prompts, about 30 minutes together. Naturalistic participants also meet up to 10 different partners across sessions (a partial round-robin), so the Social Relations Model's relationship component (what a pair shares beyond each person's effects) is estimable. Naturalistic interactions average about 208 s.
- On the test side (splits_v2), 149 of 170 naturalistic interactions are between familiar partners; only about 21 (about 4 people) are between strangers. The improvised test side is mostly 5 repeat actor pairs (194 of 267 interactions).
- D134: words predict a listener's face change with R² 0.0017 (r about 0.04, about 10 SE on about 56,000 utterances): tiny but real.

## Caution on D134 (2026-11-30, from the critique of the history-bottleneck spec)
D134's Λ target subtracts the 5 s before an utterance began. Segments average about 3.4 s, so that baseline overlaps the listener's response window to the previous segments, and part of D134's R² 0.0017 may be mechanical (a reader of recent words predicts the baseline). The critic estimates the effect at about 0.0005–0.0009. This is a note for the Mac session, not a finding: it has not been measured.

## Update (2026-11-30, Report 24, D136, D137)
- A listener laughs within 0.3–2.0 s of an utterance at a base rate of about 1.4 %. The build core's q̂, a monotone additive logistic over five transcript inputs, is barely better than that base rate on held-aside train listeners.
- Two predictions were sealed before held-out people reached the Mac: Λ ranks wince-inducing utterances higher, and q̂ is calibrated on new people.
- The transfer stalled for about 4.5 h after a network outage and was restarted; no data were lost.
- Design reading: words alone carry little of a listener's moment-to-moment face (Λ) or laughter (q̂). This fits the measurement specs' expectation of small effects and the lessons common to them (measurements/README.md).

## First held-out results and a split change (2026-11-30, D139–D141)
- **F16 (Λ ranks wince-answered utterances higher) passed** on held-out people: difference 0.00052, interval [0.00017, 0.00108]. Real, and tiny.
- **F24 (q̂ calibrated on new people) failed:** 6 of 10 reliability bins outside their intervals. Test listeners laugh less than train listeners (1.04 % vs 1.43 %), and q̂ barely ranks. q̂ is installed disabled (= 0).
- **The pipeline moved to splits_v3** (D76): one person can carry several IDs, and under v2, 2 people sat on both sides. v3 has 50 test people (v2: 41, of whom only 9 had at least 1 h). Round 2 on v3 is a replication, not blind. The operator is asked to confirm in Q40.
- **F22 on recorded partners** (does the safety net hold an injected delayed copy below each limit, on real held-out people) is sealed blind. It runs once the v3 test side and refits are in.
- **For the measurement specs:** their critiques' counts assumed splits_v2. The test-side numbers (41 people, the partner-graph estimates) must be recounted on v3 before any sealing.
