"""Voice features (engine/boundary/voice.py): mechanics on constructed signals and on speech synthesised locally
with macOS `say` (never a recording of anyone). Not evidence about his voice."""
import shutil
import subprocess
import tempfile
import wave
from pathlib import Path

import numpy as np
import pytest

pytest.importorskip("pyworld")
from engine.boundary import voice  # noqa: E402

RATE = 16000


def _tone(seconds, f0=220.0, am_hz=None, seed=0):
    t = np.arange(int(seconds * RATE)) / RATE
    x = sum(np.sin(2 * np.pi * f0 * k * t) / k for k in range(1, 6))
    if am_hz:
        x = x * (0.5 + 0.5 * np.sin(2 * np.pi * am_hz * t)) ** 2
    rng = np.random.default_rng(seed)
    pad = np.zeros(RATE)
    return np.concatenate([pad, 0.1 * x, pad]) + 0.0005 * rng.standard_normal(2 * RATE + len(t))


def test_four_to_six_hertz_modulation_raises_r_and_a_steady_tone_does_not():
    fr_am = voice.frames(_tone(3.0, am_hz=5.0))
    fr_st = voice.frames(_tone(3.0))
    mid = slice(int(1.5 / 0.01), int(3.5 / 0.01))
    assert np.median(fr_am["r"][mid]) > 0.5 > 0.2 > np.median(fr_st["r"][mid])


def test_f0_of_a_tone_and_vad_on_it_only():
    fr = voice.frames(_tone(2.0, f0=200.0))
    st = fr["f0_semitones"][fr["vad"]]
    assert abs(np.nanmedian(st) - 12 * np.log2(2.0)) < 0.5            # 200 Hz = 12 semitones over 100 Hz
    assert not fr["vad"][: int(0.8 / 0.01)].any() and fr["vad"][int(1.5 / 0.01)]


def test_burst_split_matches_the_design_example():
    """design r5 §2.2: the critic's crying partner (BU 0.4, r 0.15, q 0.6, BI 0.8, LD 0.6) gives BU_L 0.00."""
    bu_l, bu_s = voice.burst_split(0.4, 0.15, 0.6, 0.8, 0.6)
    assert float(bu_l) == 0.0 and float(bu_s) == pytest.approx(0.4)
    bu_l, _ = voice.burst_split(0.5, 0.8, 0.1, 0.0, 0.0)
    assert float(bu_l) == pytest.approx(0.5 * 0.8 * 0.9)


@pytest.mark.skipif(shutil.which("say") is None, reason="macOS speech synthesis only")
def test_synthesised_speech_gives_plausible_phrases():
    with tempfile.TemporaryDirectory() as d:
        aiff, wav = Path(d) / "s.aiff", Path(d) / "s.wav"
        text = "The old railway line runs along the valley. It was built by hand, a long time ago."
        subprocess.run(["say", "-o", str(aiff), text], check=True)
        subprocess.run(["afconvert", "-f", "WAVE", "-d", f"LEI16@{RATE}", str(aiff), str(wav)], check=True)
        with wave.open(str(wav)) as w:
            x = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(float) / 32768.0
    ph = voice.phrases(voice.frames(x))
    assert 1 <= len(ph) <= 6
    f0 = np.nanmedian([p["features"][0] for p in ph])
    rt = np.nanmedian([p["features"][3] for p in ph])
    assert -10 < f0 < 25 and 1.5 < rt < 9.0                            # 56-420 Hz; a speaking syllable rate
    assert voice.to_rate(np.ones(100)).shape == (30,)
