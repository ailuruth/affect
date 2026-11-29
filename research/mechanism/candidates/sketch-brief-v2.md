# Brief for an independent mechanism sketch, version 2 (repository /home/user/affect)

You are one of several independent designers. You do not see the others' work. Invent ONE candidate core mechanism for an emotion engine, from your assigned lens, and write it to the file named in your task.

## The goal (binding; read /home/user/affect/brief.md, Principles and Long-term goal)
A genuinely new core mechanism, on the level of what attention and the Transformer were when they appeared, at the centre of the engine, where:
- emotion emerges as structure in a rich learned state (no emotion labels, classifiers or named emotion variables anywhere below Claude; innate is only a body to regulate, reflexes, newborn muscle patterns, the per-expression copy ceilings and general learning biases);
- that same state drives the agent's face, voice, and how Claude (a frozen LM reached only through a Claude Code subscription: text in, text out, forkable sessions, several drafts; never the state as numbers or words in its prompt) thinks and speaks;
- the agent reads the other person through its own body;
- it learns by living with one person, a few hours a day, from little data (it may also learn offline from ~20,000 recorded strangers' conversations in Meta's Seamless Interaction: 17 facial action units, head pose and gaze at 10 Hz, laugh channels at 30 Hz, transcripts; no audio features, no emotion labels used; mostly single-session pairs).
No hand-coded behaviour rules anywhere, Claude's instructions included (research/questions.md Q29 and its 2026-11-28 extension). Nothing rewards the user's smiles, attention or time (Principle 6).

## Givens (not where novelty is sought)
The per-expression gain bound and the safety net downstream (research/foundations/conjecture-five-passes.md): any core needs it; treat it as a layer. The current build core is research/foundations/design-cayley-ledger.md (§0, §1, §2.1–2.4, §2.12–2.14): typed state (T: words, turns, own body; F: his face/voice), capped routes to the face, a shadow run with his face set to neutral and a ledger.

## Novelty test (binding)
A mechanism built from existing parts counts as new only if it shows a capability the existing methods cannot, stated concretely and checkably, as attention and the Transformer were built from existing parts. Record the closest prior work, READ IN THE ORIGINAL (arxiv.org is reachable via WebFetch), and exactly which capability is new. A new key space, naming, or time scales on an existing mechanism is not new (Q9). Be honest: if your idea reduces to an existing method, say so in the file and say what, if anything, survives.

## What has already failed or been ruled out (read before inventing)
- research/mechanism/candidates/dyadic-map-memory.md with its two critiques and lessons L1–L8 at the end (TEM-style map memory: a recombination; replaying the agent's own past displays is a cross-session copy route; nothing memory-derived may reach any gate or gain; no write weight may read his face; draft scoring may read only the agent's own predicted body change).
- research/foundations/designs.md (ten earlier designs and twelve sketches, all recombinations; each table row says why).
- research/mechanism/index.md: the syntheses after each reading group (LM coupling; body as field; correspondence between bodies; cognitive maps; algebra of event-driven state; human order effects; relational tensor state). Key findings: human affect composes affinely around per-partner expectations (prediction errors with forgetting, time scales seconds to hours, no demonstrated hysteresis in daily life); structured algebras and tensor states add inspectability and sample efficiency, not capability; any relational map in the agent's own body coordinates has the identity (copying) as its default; black-box LM coupling is selection (≤ log K nats per resampled block) and context composition, which may reach Claude only as a task-vector-like label.
- Known failures of existing systems: research/foundations/known-failures.md (rows 1–15; e.g. row 7: no causal link between language and face).


## Added in version 2 (2026-11-29), after three dropped candidates
- Read the lessons L1–L20 at the ends of dyadic-map-memory.md, character-reading.md and concern-attention.md in research/mechanism/candidates/, and the critiques next to each. Your sketch must not repeat those failures.
- **Ground up (L20).** All three dropped candidates were plug-ins to the build core and inherited its internals that already read his face (𝓜's predictions, the care need, the gates). Define your own state and your own typing of what may read what. You may keep the given safety layer (per-expression bound, safety net) downstream and the build core's sensors and outputs, nothing else by default.
- **Novelty under two readings** (research/mechanism/report.md, Report 3): A, no existing mechanism anywhere shows the capability in an equivalent problem; B, no method used for this problem (affective agents, listener and dyadic face models, emotion engines, the build core) shows it, and it answers a bottleneck measured here. Give your own verdict under both.
- **A measured bottleneck (L19).** Name the documented failure it answers (research/foundations/known-failures.md rows, research/mechanism/notes/mac-m3-measured-dyad-facts.md, or a primary source) with numbers; if none exists, propose the first measurement on Seamless that would establish it, with controls standing for existing methods.

## What the file must contain (research/mechanism/candidates/sketch-<lens>.md)
1. Plain-language intuition (one paragraph).
2. The exact object: spaces, variables with domains, update equations or operators, objective. Precise enough to build.
3. The one concrete capability it has that existing methods (name them) cannot have, with the argument why they cannot (a structural reason, not "nobody tried").
4. Closest prior work read in the original (cite sections), and the honest reduction attempt.
5. How it drives face, voice and Claude, how it reads the other, how it learns from little data — briefly, behind the existing interfaces.
6. A test on held-out Seamless data that judges internal state (steering, lesions, coupling beyond surrogates; not surface face-matching), with a prediction and what would count as failure.
7. Weak points, including copy routes and rule violations you can see.
Keep it under about 2,500 words. Write ONLY your one file. No git, no other edits, no downloads of data or models.
