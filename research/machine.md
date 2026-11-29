# This Mac (generic description)

Re-measured on the operator's Mac at M1, 2026-11-29T14:15:17Z, from macOS itself (`system_profiler
SPHardwareDataType`, `sysctl`, `sw_vers`, `df -h .`). No serial number or hardware identifier is recorded here.

| Item | Value |
|---|---|
| Machine | MacBook Pro (MacBookPro18,1), Apple M1 Pro |
| CPU | 10 cores: 8 performance, 2 efficiency |
| GPU | 16 cores (M1 Pro) |
| Unified memory | 16 GB |
| macOS | 27.2.1 (Darwin 27.2.0) |
| Disk (volume holding the repository) | 460 GiB total, 51.5 GiB free (11.2 %) |
| Disk limits (operator, 2026-11-30) | at least **26 GiB always free**; the engine's own files at most **about 40 GB** |
| Room at 2026-11-29T16:36:24Z | 47.0 GiB free, so **22.4 GB usable** above the floor; the engine's files use 3.4 GB |
| Python | uv 0.13.9 (Homebrew); project Python 3.13.18 (uv-managed) |
| Xcode command line tools | installed (`/Library/Developer/CommandLineTools`) |
| Claude Code CLI | installed (`~/.local/bin/claude`) |
| Power at measurement | on battery |

## Budget rules (operator notes Q10, Q11, the M1 instruction, and the answer of 2026-11-30)

- **Disk.** The operator replaced the 10 % floor with a fixed one on 2026-11-30: always keep at least 26 GB free on
  this Mac, and the engine may use up to about 40 GB.
  - Both are read the stricter way: the floor is 26 GiB (the unit `df -h` shows), and the engine's cap is 40 × 10⁹
    bytes.
  - The engine's files are what lies in ~/affect-models, ~/affect-store, ~/.affect-week0 and research/data/.
  - Every download, fit and nightly replay checks `engine/config/disk.py` `room_bytes` first, the smaller of the two
    rooms (INNATE `disk_budget`).
- **Memory.** 16 GB unified memory, and the operator uses this Mac for other work. Plan peak use at **≤ 6 GB** per
  run, with no run approaching 16 GB.
- **Run time and download size.** No approval is needed (operator, Q10 and the M1 instruction). Each plan still states
  disk, peak memory and expected run time.
