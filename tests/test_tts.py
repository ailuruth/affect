"""The agent's speech (engine/output/tts.py, prosody.py): R11 stripping, the S50 reply limit, and the WORLD
re-rendering moving pitch level, rate and loudness by the stated amounts on a constructed voiced signal."""
import numpy as np
import pytest

from engine.output import tts


def test_r11_strips_fillers_and_laughter_keeping_sentence_ends():
    assert tts.strip_r11("Haha, um, that sounds lovely. Hmm, really?") == "that sounds lovely. really?"
    assert tts.strip_r11("It was fine, haha.") == "It was fine."


def test_s50_reply_limit():
    assert tts.limit_reply("One. Two? Three.") == "One. Two?"
    assert len(tts.limit_reply("word " * 100 + ".").split()) == 60


def _voice(seconds=1.5, f0=200.0, fs=24000):
    t = np.arange(int(seconds * fs)) / fs
    x = sum(np.sin(2 * np.pi * f0 * k * t) / k for k in range(1, 12)) * 0.05
    return x.astype(np.float64)


@pytest.fixture(scope="module")
def prosody():
    pytest.importorskip("pyworld")
    from engine.output import prosody as P
    return P


def test_level_rate_and_loudness_move_as_stated(prosody):
    fs = 24000
    x = _voice()
    scale = {"f0_median": 200.0, "f0_spread": 0.15, "rms": float(np.sqrt(np.mean(x ** 2)))}
    base, f_base = prosody.render(x, fs, scale, {})
    up, _ = prosody.render(x, fs, scale, {"F0": 0.05})
    slow, f_slow = prosody.render(x, fs, scale, {"RT": -0.05})
    loud, _ = prosody.render(x, fs, scale, {"EN": 0.05})

    def med_f0(y):
        f0, _, _ = prosody.analyse(y.astype(np.float64), fs)
        return float(np.median(f0[f0 > 0]))
    k = 2.0 * 0.15
    assert med_f0(up) / med_f0(base) == pytest.approx(np.exp(0.05 * k), rel=0.02)
    assert f_base == 1.0 and f_slow > 1.0 and len(slow) > len(base)
    rms = lambda y: float(np.sqrt(np.mean(y.astype(float) ** 2)))  # noqa: E731
    assert rms(loud) / rms(base) == pytest.approx(np.exp(0.05 * 2.0 * 0.15), rel=0.02)


def test_question_template_ends_higher_than_the_statement(prosody):
    q, s = prosody.template("question", 100), prosody.template("statement", 100)
    assert q[-1] > q[60] and s[-1] < s[0]


@pytest.mark.skipif(not (tts.MODEL_DIR / "kokoro-v1_0.pth").is_file(), reason="Kokoro is downloaded on the Mac")
def test_af_bella_speaks_and_reports_word_times():
    pytest.importorskip("kokoro")
    sp = tts.Speech()
    r = sp.speak("Hello there, how was your walk?")
    assert r["fs"] == 24000 and len(r["audio"]) > 24000 and r["templates"] == ["question"]
    ends = [t for _, t in r["words"]]
    assert [w for w, _ in r["words"]] == ["Hello", "there", "how", "was", "your", "walk"]
    assert ends == sorted(ends) and ends[-1] <= len(r["audio"]) / r["fs"]


def test_a9_phrase_check_passes_a_correct_render_and_catches_a_lost_target(prosody):
    fs = 24000
    x = _voice(1.0)
    t = np.arange(len(x)) / fs
    x = x * (1 + 0.3 * np.sin(2 * np.pi * 2 * t))            # some movement for a range
    scale = {"f0_median": 200.0, "f0_spread": 0.15, "rms": float(np.sqrt(np.mean(x ** 2)))}
    y, _ = prosody.render(x, fs, scale, {"F0": 0.05, "FR": 0.1, "EN": 0.05, "RT": -0.05}, "question")
    info = dict(prosody.render.last)
    assert prosody.check_a9_phrase(y, fs, info) == []
    lost = dict(info, level=info["level"] + 0.05)              # a target the contour did not get
    assert any("level of the contour" in v for v in prosody.check_a9_phrase(y, fs, lost))
    quiet = dict(info, rms_target=info["rms_target"] * 1.2)
    assert any("energy" in v for v in prosody.check_a9_phrase(y, fs, quiet))
