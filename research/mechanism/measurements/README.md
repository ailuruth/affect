# Measurement specs (prepared, not handed off)

Measurements of open questions about people that decide between designs whatever happens to one candidate. Each is written in the hand-off format (what to build, test, sealed prediction, failure), critiqued like a candidate, and **held here** until the operator answers report 4's question (C1: only surviving candidates go to the Mac; C2: measurement hand-offs allowed). Nothing in this folder is in to-test/.

| Spec | Question | Status |
|---|---|---|
| [face-foretells-words.md](face-foretells-words.md) | Do a person's own face and head before they speak foretell what they then say, beyond a strong text model, polarity cues and matched distractors? | version 2: all 12 fixes of the [critique](critique-face-foretells-words.md) applied (local-model drafts as candidates, ≥ 3.3 s silence with VAD, context in the face model, pinned local 3–4B base model, positive controls P0/P1, sealed predictions with intervals and inconclusive zones, rules, budget); held for C1/C2 |
| [partner-specificity-source.md](partner-specificity-source.md) | Does a listener become partner-specific within one conversation, and is it carried by the partner's words or his face? (informs constraints.md open problem 2: becoming specific to a person when only his words may teach) | draft, to be critiqued |
