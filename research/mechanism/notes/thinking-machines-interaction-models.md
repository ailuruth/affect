# Thinking Machines Lab 2026: "Interaction Models: A Scalable Approach to Human-AI Collaboration" (read in the original, 2026-12-01)

Thinking Machines Lab. "Interaction Models: A Scalable Approach to Human-AI Collaboration." *Thinking Machines Lab: Connectionism*, 11 May 2026. DOI 10.64434/tml.20260511. https://thinkingmachines.ai/blog/interaction-models/

**What I read:** the post itself, fetched on 2026-12-01T02:02:21Z, once the environment allowed thinkingmachines.ai. Its text was read in full; the embedded videos and figures were not watched. The earlier stub was second-hand (via JoyAI-VL-Interaction) and is replaced by this note. Where the stub's second-hand claims differ from the post, this note follows the post.

## What it is (exact, from the post)

- **A research-preview "interaction model"** that "continuously take[s] in audio, video, and text, and think[s], respond[s], and act[s] in real time". It is **trained from scratch**.
- **Time-aligned micro-turns:** the model interleaves processing **200 ms of input** with generating **200 ms of output**. Both are streams, "so silence, overlap, and interruption remain part of the model's context". There are no turn boundaries and no harness. The post argues (citing "the bitter lesson") that VAD-based turn harnesses "are meaningfully less intelligent than the model itself" and will be outpaced.
- **Encoder-free early fusion:**
  - audio in as dMel through a light embedding layer;
  - images as 40×40 patches through an hMLP;
  - audio out through a flow head;
  - all co-trained from scratch with the transformer. No Whisper-like encoder and no separate TTS.
- **Two models sharing context:**
  - the interaction model stays present;
  - it delegates harder work to an **asynchronous background model**, sending "the full conversation", not a query;
  - it interleaves results "at a moment appropriate to what the user is currently doing".
  - The post cites Qwen-omni, KAME and MoshiRAG as prior work.
- **Capabilities claimed:**
  - implicit dialog management (it "tracks implicitly whether the speaker is thinking, yielding, self-correcting, or inviting a response");
  - verbal and visual interjections;
  - simultaneous speech;
  - time awareness;
  - concurrent tool calls.
- **Size:** TML-Interaction-Small is a **276B-parameter MoE with 12B active**. "Our larger pretrained models are currently too slow to serve in this setting."
- **Serving:**
  - streaming sessions that append 200-ms chunks to a persistent GPU sequence, upstreamed to SGLang;
  - latency-shaped kernels (gather + gemv for MoE);
  - bitwise trainer–sampler alignment through batch-invariant kernels.

## Numbers (from the post's table; all theirs, not reproduced)

**Streaming:**

| Metric | TML-Interaction-Small | Comparisons |
|---|---|---|
| **FD-bench v1 turn-taking latency** | **0.40 s** | GPT-realtime-2.0 (minimal) 1.18; GPT-realtime-1.5 0.59; Gemini-3.1-flash-live (minimal) 0.57; Qwen 3.5 Omni-plus-realtime 2.14; GPT-realtime-2.0 (xhigh) 1.63; Gemini (high) 0.94 |
| FD-bench v1.5 average | 77.8 | the others 39.0–54.3 |
| FD-bench v3 response quality / pass@1 (audio + tools) | 82.8 / 68.0 | with the background agent enabled |

**Turn-based:** Audio MultiChallenge APR 43.4; BigBench Audio 75.7 (96.5 with the background agent); IFEval (VoiceBench) 82.1; IFEval (text) 89.7; HarmBench refusal 99.0.

**Their own internal benchmarks** (LLM-judged; meaning and timing must both be right):

| Benchmark | TML | GPT-realtime-2.0 (minimal) |
|---|---|---|
| TimeSpeak | 64.7 | 4.3 |
| CueSpeak | 81.7 | 2.9 |

**Adapted visual-proactivity tasks:** RepCount-A 35.4; ProactiveVideoQA PAUC 33.5 (silence alone scores 25.0); Charades mIoU 32.4.

**Which "FD-bench".** The v1.5 scenarios the post lists ("user interruption, user backchannel, talking to others, and background speech") are Full-Duplex-Bench v1.5's. So the "FD-bench v1/v1.5/v3" here is **Full-Duplex-Bench** (Lin et al.), not Peng et al.'s FD-Bench (arXiv:2507.19040). The 0.40 s is Full-Duplex-Bench v1's turn-taking latency. This corrects the stub's open question. The stub's search-summary figure "< 0.4 s vs 0.57 s" matches the table: 0.40 against Gemini-minimal's 0.57.

## What it does not say

- **Nothing about** internal state, affect, emotion, expression, a face, tone control, or the user's face as input to anything beyond scene understanding.
- **No ablation** of the micro-turn design against a harness at matched scale, and no turn-taking-specific training detail (data, losses).
- **Benchmarks are run on their own model;** the baselines are cited from Scale AI and Artificial Analysis where marked.

## Relevance to the cascaded coupling (problem-cascaded-coupling.md)

1. **A reference point for the evaluation, not a candidate.**
   - 276B/12B-active is far beyond the M1 Pro budget.
   - But its Full-Duplex-Bench v1 latency gives anchors for the operator's required published protocol: **0.40 s** (TML), **0.57 s** (Gemini-3.1-flash-live, minimal) and **1.18 s** (GPT-realtime-2.0, minimal).
   - The ε_T = 0 end of BC1 (words only, about 0.6–0.75 s of STT lag before any decision) sits at or behind Gemini-minimal **before** adding the decision delay.
   - That puts a published number on the cost the operator asked about (D168 d). It is added to BC1's hand-off as context.
2. **It argues against exactly the structure we must use.** The operator's structure is a cascade with a learned turn model (VAP) because the Mac cannot run a duplex model (D-2026-12-01). The post's claim is that harness components are "less intelligent than the model itself".
   - Our turn model is learned, not VAD, but it is a separate component.
   - So the strongest version of their argument applies: a separate turn model sees audio and timing, not meaning.
   - A′'s attention over his contributions' **content** (e64 tokens) is one way of giving the timing decision access to meaning inside the cascade. M6's Q3b tests whether that helps.
3. **The fast/slow split matches ours** (fast–slow note; Claude as the slow layer). Their delegation sends "the full conversation" and integrates results "at a moment appropriate to what the user is currently doing". That is the same problem as when a Claude draft is voiced. In A′ that timing is the competing-risk hazard's turn-start move.
4. **Time awareness** ("a direct sense of elapsed time") is a capability they had to train. In our cascade it is free: τ_t, and the engine's clocks.

## Sources

- https://thinkingmachines.ai/blog/interaction-models/ (read 2026-12-01)
- JoyAI-VL-Interaction (arXiv:2606.14777v2), §2.2, for the second-hand description used in the earlier stub
