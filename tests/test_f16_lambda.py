"""F16's readout: winced-minus-rest difference of Λ_V with a listener bootstrap interval; the wince window."""
import numpy as np

from eval import f16_lambda as F


def test_difference_and_interval():
    rng = np.random.default_rng(1)
    who = np.repeat(np.arange(40), 50)
    wince = rng.random(2000) < 0.1
    pred = rng.normal(0, 0.01, 2000) + 0.02 * wince
    d = F.difference(pred, wince, who, boot=300)
    assert d["diff_lo95"] > 0 and abs(d["diff"] - 0.02) < 0.005
    d0 = F.difference(rng.normal(0, 0.01, 2000), wince, who, boot=300)
    assert d0["diff_lo95"] < 0 < d0["diff_hi95"]


def test_wince_window():
    v = np.zeros(200)
    v[105:150] = 0.5                       # 10.5-15 s
    ok = np.ones(200, bool)
    assert F.winced(v, ok, 10.0) is True and F.winced(v, ok, 0.0) is False and F.winced(v, ok, 17.0) is None


def test_prediction_is_registered_and_sealed():
    reg = F.Registry(F.REGISTRY)
    rec = reg._read(F.TEST_ID)                       # refuses a file that does not match its own hash
    assert rec["content_sha256"] == F.registry_sha(F.PREDICTION) and not rec["synthetic"]
    assert any(x["event"] == "register" and x["test_id"] == F.TEST_ID for x in reg.verify_log())


def test_round_two_is_a_new_id_with_the_same_criterion_and_says_it_is_not_blind():
    assert F.PREDICTION_V2.test_id.endswith("v2") and F.PREDICTION_V2.criterion == F.PREDICTION.criterion
    assert "not a blind test" in F.PREDICTION_V2.statement
