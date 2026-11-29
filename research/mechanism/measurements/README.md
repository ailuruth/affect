# Measurement specs (prepared, not handed off)

Measurements of open questions about people that decide between designs whatever happens to one candidate. Each is written in the hand-off format (what to build, test, sealed prediction, failure), critiqued like a candidate, and **held here** until the operator answers report 4's question (C1: only surviving candidates go to the Mac; C2: measurement hand-offs allowed). Nothing in this folder is in to-test/.

| Spec | Question | Status |
|---|---|---|
| [face-foretells-words.md](face-foretells-words.md) | Do a person's own face and head before they speak foretell what they then say, beyond a strong text model, polarity cues and matched distractors? | version 2: all 12 fixes of the [critique](critique-face-foretells-words.md) applied (local-model drafts as candidates, ≥ 3.3 s silence with VAD, context in the face model, pinned local 3–4B base model, positive controls P0/P1, sealed predictions with intervals and inconclusive zones, rules, budget); held for C1/C2 |
| [partner-specificity-source.md](partner-specificity-source.md) | Is a listener's response specific to the partner (offset vs contingent), and do his words and turn times or his face carry it? (informs constraints.md open problem 2) | version 2: the critique's checklist applied (Social Relations Model relationship component on S/W/O/X/N pair-pairs; strata; sealed train cross-fit as primary, test as replication; gates G1–G3; Q3 on the off-diagonal difference); a second critique and an SRM reading step owed before any hand-off; held for C1/C2 |
