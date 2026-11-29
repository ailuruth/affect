"""Recorded partners: a reduced file becomes a 30-Hz PartnerSession on the agent's scale; head and gaze held at
baseline; invalid frames read baseline; words normalised at their end times. Constructed file."""
import json

import numpy as np

from engine.config.channels import TABLE
from eval import recorded as R


def _file(tmp_path, T10=100):
    cols = np.array(["LP", "CR", "JO", "BI", "HP"])
    rng = np.random.default_rng(0)
    u10 = np.abs(rng.standard_normal((T10, 5))).astype(np.float16) * 0.2
    v10 = np.ones(T10, bool)
    v10[10:20] = False
    hi30 = np.abs(rng.standard_normal((T10 * 3, 3))).astype(np.float16) * 0.2
    v30 = np.repeat(v10, 3)
    p = tmp_path / "V00_S0001_I00000001_P0001A.npz"
    np.savez(p, cols=cols, u10=u10, valid10=v10, hi30=hi30, valid30=v30)
    p.with_suffix(".jsonl").write_text(json.dumps({"transcript": "Um, I went to the river.", "end": 3.2}) + "\n")
    return p


def test_partner_session(tmp_path):
    p = _file(tmp_path)
    ps = R.partner_session(p, R.scale_of([p]))
    assert ps.fs == 30.0 and ps.U.shape == (300, len(TABLE.codes))
    assert not ps.U[:, TABLE.index("HP")].any()                       # head held at baseline
    assert not ps.U[30:60, TABLE.index("LP")].any()                    # invalid frames
    assert ps.U[:, TABLE.index("LP")].max() > 0 and ps.U.min() >= -1 and ps.U.max() <= 1
    assert ps.utterances == ((3.2, "i went to the river"),) and ps.pid == "V00_P0001A"
