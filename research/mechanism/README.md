# The mechanism search (research/mechanism/)

## Pace and commits (operator, 2027-01-01; binding, replaces every earlier pace)

- **One small piece a day, at 14:00 KST:** one design or one critique, done by the coordinating session itself, without subagents.
- **Then exactly one commit a day, directly on `main`.** No commits in between, no work on other branches. Whatever belongs to the day (the piece, the log, the report) goes into that one commit.
- **Design only, as before:** no code, no simulations, no experiments on real data. All design decisions of the operator stand (problem-core-operation.md).

Started 2026-11-29T16:43:54Z. A cloud session invents candidate core mechanisms; the session on the operator's Mac builds and tests them on real data. This folder is the only place the cloud session writes.

- **notes/**: one note per primary source read, and **index.md** with one line each.
- **candidates/<name>.md**: a candidate: plain-language intuition, the exact object, the argument for its properties, the new capability against the current core (research/foundations/design-cayley-ledger.md) and the closest prior work read in the original, how it fits behind the existing interfaces, weak points; then critiques and answers.
- **candidates.md**: one line per candidate (idea, novelty verdict, main weakness, status: drafted, critiqued, handed off, tested, dropped).
- **to-test/<name>.md**: a hand-off to the Mac: what to build, which switch, which internal-state test on held-out Seamless data, the sealed prediction, and what counts as failure. The cloud session does not build or run experiments.
- **results/**: written by the Mac. Each new file is read at the next tick and the candidate revised or dropped.
- **report.md**: short plain-language reports, newest at the top.
- **constraints.md**: the constraint set K1–K16 consolidated from lessons L1–L24 and the binding rules; every candidate is checked against it before critique.
- **problem-cascaded-coupling.md**: the operator's decision of 2026-12-01 (MiniCPM-o withdrawn; cascaded structure: Kyutai STT, Claude, Kokoro, the engine, a small turn-taking model); binding. problem-minicpm-coupling.md is withdrawn and kept as a record.
- **design-responses.md**: what the search will design for each measurement outcome, fixed before any result.
- **novelty-analysis.md**: why every candidate has failed reading A of the novelty test, and what a workable test could be (for the operator's answer to report 3).
- **log.md**: one line per tick (time, step, what changed), so the search can be resumed after the container is reclaimed.

Givens, not places to look for novelty: the per-expression gain bound and the safety net (research/foundations/conjecture-five-passes.md). Binding: brief.md Principles and Long-term goal; research/questions.md operator answers (Q17 as relaxed by Q19, Q18, Q29 and its extension: no hand-coded behaviour rules anywhere, Claude's instructions included).

Novelty test used here: a mechanism built from existing parts counts as new if it shows a capability the existing methods cannot, stated concretely; each candidate records its closest prior work, read in the original, and exactly which capability is new.

**Operator answers of 2026-11-30 (recorded 2026-11-30T08:51:59Z):**
- **Report 3, reading B.** The capability test compares with the methods used for *this* problem: affective agents, listener and dyadic face models, emotion engines, the build core. Three conditions apply (novelty-analysis.md §3): a bottleneck measured here, a mechanism whose reason to exist is that bottleneck, and a measured gain on held-out data against those methods, judged on internal state. Critics give verdicts under B from now on.
- **Report 4, C2.** Measurement hand-offs are allowed, critiqued like candidates (measurements/ → to-test/).
- **Report 6, D1 for now.** His face and his replies are never learned from or aimed at (constraints.md K4, K4b). This is to be revisited after the first measurements. *Replaced on 2026-12-29: see problem-core-operation.md, last section.*

Commits (operator, 2026-11-30, recorded in research/questions.md; replaces every earlier note): author and committer ailuruth <65430552+ailuruth@users.noreply.github.com> (this repository's git user.name and user.email are set to it). Every commit message ends with exactly one trailer and no other attribution:

    Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
