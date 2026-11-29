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
| 10 % floor | 46.0 GiB must stay free, so **about 5.4 GiB is usable** |
| Python | uv 0.13.9 (Homebrew); project Python 3.13.18 (uv-managed) |
| Xcode command line tools | installed (`/Library/Developer/CommandLineTools`) |
| Claude Code CLI | installed (`~/.local/bin/claude`) |
| Power at measurement | on battery |

## Budget rules (operator notes Q10, Q11 and the M1 instruction)

- **Disk.** Keep at least 10 % of the disk free (Q11). Re-check `df -h .` before every download. At this
  measurement only about 5.4 GiB sits above the floor. That covers the engine extras and the four M1 models
  (≈ 2.7 GB), with little left over. The Seamless reduction for M3 keeps about 1.5 GB, and each file passes through
  before it is reduced, so it does not fit next to the models unless space is freed. This is put to the operator in
  research/questions.md.
- **Memory.** 16 GB unified memory, and the operator uses this Mac for other work. Plan peak use at **≤ 6 GB** per
  run, with no run approaching 16 GB.
- **Run time and download size.** No approval is needed (operator, Q10 and the M1 instruction). Each plan still states
  disk, peak memory and expected run time.
