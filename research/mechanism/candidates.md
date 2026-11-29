# Mechanism candidates

One line per candidate: idea, novelty verdict, main weakness, status (drafted, critiqued, handed off, tested, dropped). Started 2026-11-29T16:43:54Z.

| Candidate | Idea | Novelty verdict | Main weakness | Status |
|---|---|---|---|---|
| [Dyadic map memory](candidates/dyadic-map-memory.md) | the central state is a position on a conversation map moved only by events (words, turns, own acts; map learned on recorded dyads), with a memory binding at each position the agent's own body and face, his read face and the verbatim words; read out by "what was here last time"; gives one-shot, route-general anticipation of this person, a context-split reading of his face in own-body coordinates, and the same map choosing what Claude sees and which draft it says | critics: recombination; default = cumulative-content key (RoPE-Mixed/CoPE), free variant = TEM-t; one-shot state recall = Ritter 2018; capability test fails | r(y) is a held delayed-copy route (2.4 c at gain 0.9); his face moves position; T1 broken by the integrator | dropped (lessons L1–L8 in the file) |
