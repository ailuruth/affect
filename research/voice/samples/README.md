# Listening samples

The WAVs and `listen.html` stay on this Mac (research/voice/.gitignore). Open `listen.html` in a browser to hear every candidate side by side.

Each candidate speaks the same four lines (research/voice/harness/texts.py `STYLES`):

| file | line |
|---|---|
| `neutral.wav` | "The next train leaves at half past nine, so there's still a little time." |
| `warm.wav` | "I'm really glad you came back today. I was hoping you would." |
| `laughing.wav` | "Oh no, you didn't! That's the funniest thing I've heard all week." |
| `tired.wav` | "It's been such a long day. I think I just need to sit quietly for a while." |

**Voice identity.** Every candidate clones the af_bella reference (Kokoro's own rendering of research/voice/harness/texts.py `REFERENCE`, ~/affect-models/voice/ref/af_bella_ref.wav), except Qwen3-TTS VoiceDesign and Maya1, which design her voice from a description, and Orpheus, which uses its preset voice "tara". Qwen3 designs her voice from a text description of her face's apparent age and manner (research/voice/harness/adapters/_mlx.py `DESC`). No real person's voice is cloned.

**Tags and directions.** A candidate may add its own documented tags, captions or directions to a line, never other words. Each adapter in research/voice/harness/adapters/ shows exactly what it added.

**Folders.** One per candidate: `vui`, `ming3`, `ming3_ref`, `maya1`, `breeze`, `higgs3`, `omnivoice`, `orpheus`, `dia`, `chatterbox_turbo`, `zonos3`, `qwen3_design`, `kokoro`, `chatterbox`.

**To regenerate:**
1. `python3 tools/voice/bench.py <adapter> --py <env python> --modes samples` writes ~/affect-models/voice/out/<adapter>/.
2. Copy the four WAVs here.
3. `python3 tools/voice/listen_page.py` rebuilds the page.
