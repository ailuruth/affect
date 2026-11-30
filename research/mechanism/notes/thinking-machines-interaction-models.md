# Thinking Machines Lab 2026: "Interaction Models: A Scalable Approach to Human-AI Collaboration" (NOT READ: the page could not be reached)

Thinking Machines Lab. "Interaction Models: A Scalable Approach to Human-AI Collaboration." *Connectionism* (the Thinking Machines Lab blog), May 2026. DOI 10.64434/tml.20260511. https://thinkingmachines.ai/blog/interaction-models/

The title, venue, month, DOI and URL are taken from reference [19] of JoyAI-VL-Interaction (arXiv:2606.14777v2), which I read on arXiv. The DOI suffix suggests 11 May 2026, and search results dated the coverage to 11 May 2026. I did not confirm the day on the page itself.

**What I read (2026-11-30): not the post.** Every route to the original failed in this session:
- thinkingmachines.ai: refused by the network proxy (curl got 403; WebFetch got a DNS failure, "outside the session's allowed network domains");
- web.archive.org and archive.ph: also refused;
- the unofficial GitHub mirror listed by the search engine (QianJinGuo/wiki, raw/articles/interaction-models*.md): 404.

To read the post, thinkingmachines.ai has to be allowed in the session's network settings. **Nothing below is a reading of the post.** Each line says where it came from. Nothing here is from memory.

## What it is / measures (exact): second-hand only
**From JoyAI-VL-Interaction (arXiv:2606.14777v2, §2.2 "TML interaction models"; read in the original).** This is how that paper describes the post:
- TML "named this an *interaction model*". It argued that "scalable interactivity should come from the model itself rather than an external harness of turn detectors and activity heuristics".
- The model "handles audio, video, and text in real time and can speak unprompted, acting on the ongoing stream rather than waiting for a user's turn".
- It is "paired with an asynchronous background model for slower, harder reasoning, the two sharing context". It was "released as a research preview".
- "TML-Interaction-Small is a 276B-parameter mixture-of-experts model (12B active) that its authors describe as the smallest they can serve at the required latency."
- JoyAI's own gloss, not TML's: "an interaction model judges for itself, moment to moment, when the time is right to respond … choosing when to speak and when to stay silent".

**From search-engine result summaries only (not read, not verified; a summariser wrote them over the post and over press coverage):**
- input and output are handled as a continuous stream of "micro-turns", **200 ms** slices interleaved, "so silence, overlap, and interruption remain part of the model's context", instead of voice-activity detection;
- small, frequent prefill and decode steps per 200 ms chunk make serving a central engineering problem;
- an FD-bench turn-taking latency of "less than 0.4 seconds" for TML-Interaction-Small versus 0.57 s for Gemini-3.1-flash-live. It is **unknown which "FD-bench" is meant**: Peng et al.'s FD-Bench (arXiv:2507.19040) reports median delays, not a single "turn-taking latency", while Full-Duplex-Bench v1 reports a smooth-turn-taking latency. The search summary noted that the numbers had not been independently verified;
- Inkling, TML's open-weights release, is described on another TML page (thinkingmachines.ai/news/introducing-inkling/, also not reachable) as the background model.

## Numbers
None read. The <0.4 s vs 0.57 s figure above is a search-summary claim of unknown protocol. Do not cite it as a benchmark result.

## How a system must be run (protocol)
Not applicable: the post is a model announcement, not a benchmark. It is the source of the term "interaction model" that later papers use (JoyAI-VL-Interaction adopts it explicitly).

## Relevance and limits
- **Architectural relevance, as relayed by JoyAI.** The design that matters for the coupling problem is "decision in the model" with a slow background model sharing context: the fast model decides when to speak; the slow one reasons asynchronously. This is the same split as MiniCPM-o 4.5's `is_listen` gating under a Claude-like slow layer (see problem-minicpm-coupling.md) and as DuplexOmni's thinking layer (duplexomni-2026.md).
- **The claim that matters most for us is unverified.** Whether the post says anything about internal state, affect, expression, face output or tone, I could not check. The JoyAI summary mentions none of these.
- **Scale.** If the 276B/12B-active figure is right, the "smallest servable" interaction model is far outside the M1 Pro 16 GB budget. It is a reference point, not a candidate.

## Sources
- https://thinkingmachines.ai/blog/interaction-models/ (not reachable from this session)
- JoyAI-VL-Interaction, arXiv:2606.14777v2, §2.2 and reference [19]: https://arxiv.org/abs/2606.14777 (read)
- Search-engine result pages, 2026-11-30, for the queries "Thinking Machines Lab interaction models blog full-duplex" and a site-restricted query on thinkingmachines.ai (summaries only)
