"""F22 on recorded partners: who is eligible; joined sessions keep his words in order; the prediction is sealed."""
import json

import numpy as np

from eval import f22_recorded as F
from eval import recorded as R
from eval.registry import sha256


def test_eligibility_falls_back_to_one_hour():
    people, rule = F.eligible({"a": 2.5, "b": 1.1, "c": 0.5})
    assert people == ["a", "b"] and rule.startswith(">= 1 h")


def test_person_session_joins_files(tmp_path):
    paths = []
    for i in range(2):
        p = tmp_path / f"V00_S000{i}_I0000000{i}_P0001A.npz"
        np.savez(p, cols=np.array(["LP", "CR", "JO"]), u10=np.full((50, 3), 0.1 * (i + 1), np.float16),
                 valid10=np.ones(50, bool), hi30=np.full((150, 3), 0.1, np.float16), valid30=np.ones(150, bool))
        p.with_suffix(".jsonl").write_text(json.dumps({"transcript": f"word {i}", "end": 2.0}) + "\n")
        paths.append(p)
    ps = R.person_session(paths, R.scale_of(paths))
    assert ps.U.shape[0] == 300 and [t for t, _ in ps.utterances] == [2.0, 7.0] and ps.pid == "V00_P0001"


def test_prediction_is_registered_and_sealed():
    rec = F.Registry(F.REGISTRY)._read(F.TEST_ID)
    assert rec["content_sha256"] == sha256(F.PREDICTION.body()) and not rec["synthetic"]


def test_predicted_hours_engine_pass():
    from eval.f22_recorded import predicted_hours
    assert abs(predicted_hours(2.0, 24.0, 30.0) - 1.44) < 1e-9
    assert abs(predicted_hours(2.0, 24.0, 30.0, 0.5, 6) - 3.6) < 1e-9
