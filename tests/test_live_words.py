"""Live words (engine/boundary/asr/live.py) with a fake Kyutai feed: 80-ms frames of 1920 samples, words joined from
pieces and reported once with their audio time; the last word flushed at close."""
import time

import numpy as np

from engine.boundary.asr.live import LiveWords


def test_frames_words_and_times():
    seen_lengths = []
    script = {3: ["▁hel", "lo"], 5: ["▁there"], 9: ["▁heron"]}
    n = {"i": 0}

    def feed(frame):
        seen_lengths.append(len(frame))
        out = script.get(n["i"], [])
        n["i"] += 1
        return out
    got = []
    lw = LiveWords(feed, on_word=lambda w, ta, td: got.append((w, round(ta, 2))), clock=time.monotonic)
    audio = np.zeros(16000, dtype=np.float32)                  # 1 s in 20-ms chunks
    for k in range(50):
        lw.push(audio[k * 320:(k + 1) * 320], t_end=10.0 + (k + 1) * 0.02)
    time.sleep(0.2)
    lw.close()
    assert set(seen_lengths) == {1920} and len(seen_lengths) == 12
    assert got == [("hello", 10.32), ("there", 10.48), ("heron", 10.8)]


def test_kyutai_live_words_on_synthesised_speech(tmp_path):
    import shutil
    import subprocess
    import wave

    import pytest
    from engine.boundary.asr.kyutai import MODEL_DIR
    if not (MODEL_DIR / "config.json").is_file() or shutil.which("say") is None:
        pytest.skip("Kyutai is downloaded at M1; speech is synthesised with macOS say")
    pytest.importorskip("moshi_mlx")
    from engine.boundary.asr.kyutai import Kyutai
    aiff, wav = tmp_path / "s.aiff", tmp_path / "s.wav"
    subprocess.run(["say", "-o", str(aiff), "The heron stood very still in the shallow river."], check=True)
    subprocess.run(["afconvert", "-f", "WAVE", "-d", "LEI16@16000", str(aiff), str(wav)], check=True)
    with wave.open(str(wav)) as f:
        x = np.frombuffer(f.readframes(f.getnframes()), dtype="<i2").astype(np.float32) / 32768.0
    x = np.concatenate([x, np.zeros(32000, np.float32)])        # 2 s of silence lets the last words out
    lw = LiveWords(Kyutai().session(2000))
    for k in range(len(x) // 320):
        lw.push(x[k * 320:(k + 1) * 320], t_end=(k + 1) * 0.02)
    lw.close()
    text = " ".join(w for w, _, _ in lw.words).lower()
    assert "still" in text and "river" in text          # the live path delivers the sentence
