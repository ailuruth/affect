# Live system measures: latency, real-time factor, memory on the M1 Pro 16 GB

Written 2026-12-01 by the evaluation session, ahead of any design. Labels as in evaluation.md: **Standard** (used as published), **Adapted** (changed, precedent cited or "none found"), **Provisional** (the project's own measure; never carries a stage claim alone).

**Status: ready to run on the Mac** (runner below). No accepted benchmark scores the *whole* live stack of a cascaded talking-face agent, so the measures here are provisional instruments with published reference values beside them. The two places where a published benchmark measures latency as published are Full-Duplex-Bench's latency metrics (turn-taking.md, run on its own stimuli) and the human turn-timing distribution (Stivers et al. 2009) used as a reference, not a threshold.

## What the operator fixed (binding)

| Limit | Source |
|---|---|
| Everything that runs during a conversation runs on this M1 Pro with 16 GB; no cloud GPU live | D161 |
| Whole live stack ≤ 12 GB peak physical footprint | D155 point 3, D161, D164 point 4 |
| Disk within the 40-GB cap and the 26-GB floor | D155 point 3 |
| Report first-response latency, turn-taking latency, backchannel behaviour, CPU/GPU load, a sustained run on battery and on mains | D155 point 3 (kept for the timing model by D161 point 6) |
| Face ≥ 30 fps, engine-to-display ≤ 60 ms | D164 point 4 |

## The measures

### LS-1. Peak memory of the whole stack (provisional instrument; the cap is the operator's)
- **Quantity:** the physical footprint (macOS `proc_pid_rusage` RUSAGE_INFO_V2 `phys_footprint`, the number Activity Monitor and `footprint` report) of every process of the live session and its children, summed once a second; peak and median over the run. RSS is not used: it leaves out GPU buffers that MLX allocates (D111).
- **Instrument:** tools/week0/memory.py (`tree_footprint_kb`), sampled by tools/joint_memory.py; Chrome's process tree for the page by tools/face_check.py. The sum of the two peaks is an upper bound; a single joint sampler over both trees is the exact figure.
- **Also logged:** `sysctl vm.swapusage` before and after (the 2026-11-30 run left 7.2 GB of swap used and 34 % free memory, research/build/timing-model.md), and power source (`pmset -g batt`).
- **Reference so far** (research/build/timing-model.md, 2026-11-30): stack 6.68 GB + Chrome with her face 2.22 GB ≤ 8.90 GB.
- **Fails:** peak > 12 GB.

### LS-2. Real-time factor of each streaming component (standard definition; provisional thresholds)
- **Definition:** RTF = compute time / duration of the media processed; a streaming component keeps up only if, under the arrival-order queue (each frame arrives at (i+1)·period and is processed after the previous one finishes), the backlog does not grow. The queue is `tools/week0/measure.py::realtime_finish`. Mean RTF < 1 is necessary, not sufficient: the per-frame p95/p99 and the queue's final backlog are reported with it.
- **Components:** Kyutai streaming STT, the timing model (MaAI; tools/timing_measure.py, CPU, synthetic two-channel audio), Kokoro TTS (time to synthesise / audio duration), the engine's 30-Hz tick (check 7, fast_tick) and 2-Hz tick (check 8, slow_tick), the face tracker (FaceLandmarker p99, check tracker), and the internal-state model once one exists (its per-step compute at its own rate).
- **Measured under full load** (the load session running), as the week-0 checks already do.
- **Fails:** any component's queue backlog grows over the run.

### LS-3. Latencies
| Id | Interval | Instrument | Reference |
|---|---|---|---|
| LS-3a | user's end of speech → agent's first audible response (speech or backchannel) | Full-Duplex-Bench's latency metric, on its own stimuli, as published (turn-taking.md); live, the same definition on a loopback recording | human floor-transfer offsets: mode 0–200 ms, overall mean +208 ms, median +100 ms (Stivers et al. 2009, research/stivers-2009-turn-taking-universals.md; that note's numbers came through a summarising fetch and per-language Tables S3–S4 are unread, so they are re-read in the original before any comparison is reported) |
| LS-3b | camera frame → the agent's face reacting on screen (capture-to-photon) | tools/week0/echo_rig.py on a 240-fps rig video (check 2) | spec threshold p99 ≤ 90 ms (tools/week0/thresholds.py), the project's own |
| LS-3c | engine RenderFrame → drawn frame | tools/face_check.py | ≤ 60 ms (D164); measured 18.0 / 28.0 ms p50 / p99 (D170) |
| LS-3d | the agent's voice onset vs its mouth onset (audio-video sync of its own face) | a loopback capture of the page with audio; offset between the first viseme frame and the audio onset | ITU-R BT.1359-1 (1998) detectability and acceptability limits and EBU R37 (2007) tolerance: **unread in the primary source** (itu.int and tech.ebu.ch are outside this cloud session's network; research/eval/questions.md QE-8). Figures quoted by secondary sources (+45/−125 ms detectability, +90/−185 ms acceptability, audio-leads positive) are not used until read |
| LS-3e | first-response latency of Claude (spawn → first sentence) | tools/week0/claude_checks.py latency (p90) | the project's own |

- Every latency is reported as a distribution (p50, p95, p99, max), never only a mean.
- One-way telephony delay guidance (ITU-T G.114) is the usual reference for conversational delay; it is **unread** here for the same network reason and is not quoted.

### LS-4. Sustained run, on battery and on mains (provisional)
- 60 minutes of the load session with all components, once on mains and once on battery.
- Logged: LS-1 memory each second; each component's per-frame compute (LS-2) in 5-minute bins, so thermal throttling shows as drift; battery percentage start and end; one `powermetrics` CPU/GPU power sample every 5 minutes (needs sudo, so it is optional and asked of the operator).
- **Fails:** any LS-2 component falls behind real time in any 5-minute bin, or LS-1 exceeds 12 GB.

### LS-5. Disk
- `df` of the data volume before and after; the engine's models folder size. Fails outside the 40-GB cap or under the 26-GB floor.

## Runner

```bash
python3 research/eval/bench/bench.py live selfcheck
```

```bash
python3 research/eval/bench/bench.py live score --system . --seconds 600 --with-face
```

- `selfcheck` is an instrument check: a child process allocates and touches 1.0 GB, and the project's footprint sampler must read it within 5 %.
- `score` starts the load session with every live component, the memory sampler beside it, optionally the page check and one powermetrics sample, and writes a JSON record under ~/affect-eval/results/live/.
- LS-3a comes from the Full-Duplex-Bench runner; LS-3b from the echo rig; LS-4 is `score --seconds 3600`, run once on mains and once on battery.
- **Runs on:** the Mac only. **Cost:** nothing beyond Claude calls made by the pool during LS-3a/LS-3e (the pool is idle in `score`).

## Not used
- **MLPerf Client / MLPerf Inference:** they benchmark fixed reference models (LLM token throughput, vision models), not this stack; they say nothing about a 30-Hz face or a turn-taking loop.
- **Mean-only latency figures** from papers (e.g. a system's quoted "200 ms"): a design reference at most, never a yardstick.
