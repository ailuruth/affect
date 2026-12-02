# Where the build stands (2026-12-02; the build loop is stopped until the desktop arrives)

**Read this first when the build loop restarts.** Then read DECISIONS.md from D186 on, and research/questions.md from the top.

## Paused, by the operator's decision (D189)

- **The build loop is stopped.** Its 10-minute cron job was cancelled on 2026-12-02. The operator restarts it when the home desktop arrives: RTX PRO 4000 Blackwell (24 GB), 64 GB RAM, 2 TB SSD.
- **On restart, start with research/build/face-desktop-plan.md §5** (the first steps), then research/build/desktop-budget.md.

## What is live on the Mac now (leave as is until the desktop)

**The page:**
- Her FATE face, build (d): FLAME mode with her own ARKit-to-FLAME mapping (D187). It is `her_fate_flame_d.zip`, named in engine/config/avatar.txt.
- **No further work on it** (D189).
- Served by `engine.boundary.server` on port 8764 (log at ~/affect-models/logs/server.log).

**The voice:** Ming-3.0 (af_bella clone), plus Kokoro for mouth timing. These belong to the voice session: engine/voice, research/voice, ~/affect-models/voice.

**The live audio chain (D181):** Chrome's AEC, then the engine's AEC3, Kyutai STT, the backchannel detector and the MaAI turn-taking model, used as published (D183). Then the barge-in gate, pause and resume, and the learned mouth.

**Memory:** the whole live stack peaks at ≤ 11.71 GB of the Mac's 12-GB cap, measured concurrently with the FATE page (D187).

**The Mac's limits stay in force:** live stack ≤ 12 GB, ≥ 26 GB of disk free, engine files ≤ 40 GB.

## The face decision (Q63, closed by D189)

- **The target:** a 2D neural talking head on the desktop.
  - **Main candidate:** Ditto, on its TensorRT online path, with the engines and the 3-D grid-sample plugin rebuilt for Blackwell.
  - **Alternative:** LivePortrait.
  - **No cloud GPU.**
- **The evidence:** Q63, research/face2d/, and assets/screens/face2d/compare/index.html (local).
- **The environments are kept** for the restart: ~/affect-models/face2d/ (Ditto, LivePortrait, the MLX port, the SyncNet eval; MuseTalk did not fit and could go). Free disk was 34–35 GB.

## Other sessions

- **The mechanism search** continues in its own session (research/mechanism/; round AG at the stop). The held-out test programme stays paused until the core mechanism is chosen.
- **research/mechanism/to-test/:** no hand-off was waiting for the build at the stop. BC1 (epsilon-cost) was dropped; IS-9 was superseded.

## To confirm with the operator at restart

- **Principle 7 on the desktop.** It reads "features only on this Mac". With the live stack on the desktop, the user's features would be computed there, on the LAN. Proposed reading: "features stay on the home machines (Mac and desktop), LAN only; nothing leaves automatically".
- **The desktop's operating system** (Ubuntu 24.04, or Windows with WSL2), and the desktop budget's proposed limits (desktop-budget.md).
- **Ming-3.0 on CUDA:** its PyTorch release replaces the Mac's MLX build. That is the voice session's call.
