"""engine/output/lipsync: the learned mouth keeps only mouth and jaw channels, matches the viseme track's frame count,
and the blend is the per-channel maximum (the rig's merge rule). Runs the real model on a synthetic voiced sound."""
import numpy as np
import pytest

pytest.importorskip("callable_lipsync")

from engine.boundary.face_map import ARKIT_52
from engine.output import lipsync as L
from engine.output.visemes import track

FS = 24000


def _voice(seconds=2.0):
    t = np.arange(int(seconds * FS)) / FS
    syll = (np.sin(2 * np.pi * 3.0 * t) > 0).astype(np.float32)            # three syllables a second
    f0 = 180 + 20 * np.sin(2 * np.pi * 0.5 * t)
    x = sum(np.sin(2 * np.pi * k * np.cumsum(f0) / FS) / k for k in range(1, 12))
    return (0.2 * syll * x).astype(np.float32)


def test_mask_and_shape():
    a = _voice()
    lt = L.learned(a, FS)
    assert lt.shape == (int(np.ceil(len(a) / FS * 30)), len(ARKIT_52))
    off = [i for i, n in enumerate(ARKIT_52) if n not in L.MOUTH]
    assert np.all(lt[:, off] == 0)
    assert not any(n.startswith(("mouthSmile", "eye", "brow", "cheek")) for n in L.MOUTH)
    assert lt.max() <= 1.0 and lt[:, ARKIT_52.index("jawOpen")].max() > 0.0


def test_modes():
    a = _voice()
    phones = [("hɛloʊ", 0.1, 0.6), ("wɝld", 0.8, 1.5)]
    dur = len(a) / FS
    v = L.mouth(phones, a, FS, "viseme")
    assert np.array_equal(v, track(phones, dur))
    lt = L.mouth(phones, a, FS, "learned")
    b = L.mouth(phones, a, FS, "blend")
    n = min(len(v), len(lt))
    assert np.allclose(b[:n], np.maximum(v[:n], lt[:n]))
    assert np.array_equal(L.mouth([], a, FS, "blend"), lt)               # no phonemes (Ming): the learned mouth
    with pytest.raises(ValueError):
        L.mouth(phones, a, FS, "other")
