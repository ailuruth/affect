"""F15 readouts: the trouble-to-ordinary ratio and the rank correlation; the prediction is sealed."""
import numpy as np

from eval import f15_gate as F
from eval.registry import sha256


def test_readouts():
    rng = np.random.default_rng(0)
    n = 2000
    who = np.repeat(np.arange(40), n // 40)
    laugh = rng.random(n) < 0.4
    trouble = laugh & (rng.random(n) < 0.2)
    g = np.where(trouble, 0.2, 0.8) + 0.01 * rng.random(n)
    ratio = g + 0.005 * rng.standard_normal(n)          # noise below g's own spread, so the ranks follow g
    r = F.readouts(g, ratio, laugh, trouble, who, boot=200)
    assert r["trouble_to_ordinary"] < 0.3 and r["spearman"] > 0.5 and r["n_trouble_laughs"] == int(trouble.sum())


def test_prediction_is_registered_and_sealed():
    rec = F.Registry(F.REGISTRY)._read(F.TEST_ID)
    assert rec["content_sha256"] == sha256(F.PREDICTION.body()) and not rec["synthetic"]
