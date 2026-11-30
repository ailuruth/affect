"""F24 (q̂) readouts: a calibrated predictor stays inside its bins; a miscalibrated one does not; registered."""
import numpy as np

from eval import f24_qhat as F
from eval.registry import sha256


def test_reliability():
    rng = np.random.default_rng(0)
    p = rng.beta(1, 20, 40000)
    y = (rng.random(40000) < p).astype(float)
    good = F.reliability(p, y)
    assert good["bins_outside"] <= 1 and good["ece"] < F.reliability(np.full(len(y), y.mean()), y)["ece"]
    assert F.reliability(np.clip(p * 3, 0, 1), y)["bins_outside"] >= 5


def test_prediction_is_registered_and_sealed():
    rec = F.Registry(F.REGISTRY)._read(F.TEST_ID)
    assert rec["content_sha256"] == sha256(F.PREDICTION.body()) and not rec["synthetic"]
