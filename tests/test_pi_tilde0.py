"""Pi~0, the innate ridge inverse of Pi0 (design r5 §2.6): the design's day-1 readings, and masking by leaving
channels out. The face is read as the agent's own state that would have produced it."""
import numpy as np

from engine.config.channels import TABLE
from engine.routes.free_display import read_vat


def _face(**kw):
    x = np.zeros(len(TABLE.codes))
    for k, v in kw.items():
        x[TABLE.index(k)] = v
    return x


def test_the_design_day1_face_reads_v():
    """design r5 §2.6: a face of BI 0.5, LD 0.4, CHR 0.3 reads V 1.0 on day 1."""
    v, a, t = read_vat(_face(BI=0.5, LD=0.4, CHR=0.3))
    assert v > 0.95 and a < 0.2


def test_lp_cr_read_no_v_and_rest_reads_nothing():
    assert read_vat(_face(LP=0.6, CR=0.5))[0] < 0.05
    assert np.allclose(read_vat(_face()), 0.0)


def test_masking_leaves_channels_out():
    keep = [i for i, c in enumerate(TABLE.codes) if c not in ("LP", "CR", "BU_L")]
    x = _face(BI=0.5, LD=0.4, LP=0.9)
    assert read_vat(x[keep], keep)[0] > 0.9
