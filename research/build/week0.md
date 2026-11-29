# Week-0 measurements (M1)

Written by `tools/week0/` on the operator's Mac (spec §6 row M1 and its branch table; research/build/handoff.md).
Each row is one measurement and the branch its threshold selects, mechanically (tools/week0/thresholds.py, numbers
from INNATE `m1_thresholds`). Only numbers and branch names are recorded.

| UTC | check | outcome | selects | measured | load | note |
|---|---|---|---|---|---|---|
| 2026-11-29T14:23:47Z | env_check | pass | ready for M1 | `{"free_gb": 55.23, "need": "models", "platform": "darwin", "python": "3.13.18", "spare_above_floor_gb": 5.8, "uv": true, "xcode_tools": true}` | - | macOS 27.2.1; Apple M1 Pro; arm64 |
| 2026-11-29T14:31:07Z | claude_compaction | branch | detection only (spec §1.8) | `{"found": false}` | - |  |
| 2026-11-29T14:31:53Z | claude_resume | pass | resume of the canonical transcript | `{"ok": 20, "runs": 20}` | - |  |
| 2026-11-29T14:32:37Z | claude_thinking | pass | no thinking at effort low | `{"mean_thinking_tokens": 0.0, "runs": 20, "runs_with_thinking": 0}` | - |  |
| 2026-11-29T14:32:51Z | download_models | pass | models in models.lock | `{"files_expected": 5, "files_hashed": 5, "spare_above_floor_gb": 1.14}` | - | 30 files hashed |
| 2026-11-29T14:33:33Z | claude_latency | fail | reported to the operator: a slower agent | `{"p90_s": 3.853}` | - | first adapter: timed from process spawn, not from a warm fork (superseded, D110) |
| 2026-11-29T14:34:25Z | claude_tokens | branch | window shortened until tokens per call <= 4,000 | `{"tokens": 5646.0}` | - | window 4000 tokens; p90 of 20 calls; first adapter: window filled at 0.75 words per token, about 30 % more text than the engine sends (superseded, D110) |
| 2026-11-29T14:39:35Z | claude_latency | fail | reported to the operator: a slower agent | `{"p90_s": 3.379}` | - | warm fork: message written after 5 s idle, to the first sentence end |
| 2026-11-29T14:40:33Z | claude_tokens | branch | window shortened until tokens per call <= 4,000 | `{"tokens": 4793.4}` | - | window 4000 tokens (engine's own count); p90 of 20 calls |
| 2026-11-29T14:41:52Z | claude_tokens | branch | context window 3,200 tokens (shortened) | `{"tokens": 3768.6, "window": 3200}` | - | window 3200 tokens (engine's own count); p90 of 20 calls; recorded first as "pass, 4,000" by a label that ignored the window, corrected (D110) |
| 2026-11-29T14:45:59Z | sandbox | pass | sandbox-exec with config/sandbox.sb | `{"connections": 0}` | core under sandbox-exec | 10 probes to huggingface.co, 0 not blocked (control connected); 0 non-loopback sockets |
