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


def test_round_two_is_a_new_id_with_the_same_criterion_and_says_it_is_not_blind():
    assert F.PREDICTION_V2.test_id.endswith("v2") and F.PREDICTION_V2.criterion == F.PREDICTION.criterion
    assert "not a blind test" in F.PREDICTION_V2.statement
