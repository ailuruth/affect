# Week-0 measurements (M1)

Written by `tools/week0/` on the operator's Mac (spec §6 row M1 and its branch table; research/build/handoff.md).
Each row is one measurement and the branch its threshold selects, mechanically (tools/week0/thresholds.py, numbers
from INNATE `m1_thresholds`). Only numbers and branch names are recorded.

| UTC | check | outcome | selects | measured | load | note |
|---|---|---|---|---|---|---|
| 2026-11-29T14:23:47Z | env_check | pass | ready for M1 | `{"free_gb": 55.23, "need": "models", "platform": "darwin", "python": "3.13.18", "spare_above_floor_gb": 5.8, "uv": true, "xcode_tools": true}` | - | macOS 27.2.1; Apple M1 Pro; arm64 |
