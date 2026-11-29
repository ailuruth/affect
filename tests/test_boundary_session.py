"""The M2 boundary session (engine/boundary/session.py) into a real store in a temporary folder: features only, A12
clean, his face through P0 and P, the burst channels from the voice. Constructed signals; not evidence."""
import numpy as np
import pytest

pytest.importorskip("pyworld")
from engine.boundary import face_map as FM  # noqa: E402
from engine.boundary.session import Recorder  # noqa: E402
from engine.config.channels import TABLE  # noqa: E402
from engine.config.operator import SWITCHES  # noqa: E402
from engine.memory.store import Store, check_a12  # noqa: E402

RATE = 16000


def _bs(**kw):
    b = np.zeros(52)
    for k, v in kw.items():
        b[FM.ARKIT_52.index(k)] = v
    return b.tolist()


def _laugh(seconds, seed=0):
    t = np.arange(int(seconds * RATE)) / RATE
    x = sum(np.sin(2 * np.pi * 220 * k * t) / k for k in range(1, 6)) * (0.5 + 0.5 * np.sin(2 * np.pi * 5 * t)) ** 2
    return (0.1 * x + 0.0005 * np.random.default_rng(seed).standard_normal(len(t))).astype(np.float32)


def test_session_writes_features_only_and_a12_is_clean(tmp_path):
    store = Store(tmp_path / "store", switches=SWITCHES)
    w = store.open_session("s1", "operator", 0.0)
    rec = Recorder(w, t0=0.0)
    eye = np.eye(4).T.reshape(-1).tolist()
    silence = np.zeros(4 * RATE, dtype=np.float32)
    audio = np.concatenate([silence, _laugh(4.0), silence])
    for k in range(12 * 30):                                   # 12 s of face at 30 Hz: smiling from 4 s to 8 s
        t = k / 30.0
        smile = 0.8 if 4.0 <= t < 8.0 else 0.0
        rec.on_frame({"tag": "his", "present": True, "bs": _bs(mouthSmileLeft=smile, mouthSmileRight=smile),
                      "M": eye}, t=t)
    for i in range(len(audio) // 320):                          # 20-ms frames
        rec.on_audio((np.clip(audio[i * 320:(i + 1) * 320], -1, 1) * 32767).astype("<i2").tobytes(),
                     t=(i + 1) * 0.02)
    rec.flush(now=12.0)
    w.close(12.0)
    assert check_a12(tmp_path / "store") == []
    r = store.sessions()[0]
    u = np.asarray(r.array("u"), dtype=float)
    assert u.shape == (360, 33) and rec.rows["voice_phrase"] == 24 and rec.rows["breath"] == 120
    lp, bu_l = u[:, TABLE.index("LP")], u[:, TABLE.index("BU_L")]
    assert lp[150:230].min() > 0.7 and lp[:110].max() == 0.0
    # the ring holds the last 30 s, so the whole clip is inside it at the single flush
    assert bu_l[150:230].mean() > 0.05 > bu_l[:100].mean()
    assert not any(p.suffix in (".wav", ".pcm") for p in (tmp_path / "store").rglob("*"))
