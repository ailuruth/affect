"""The dyad sign prior: within-conversation co-variation of 1-min blocks, pooled; sign kept at |rho| >= 0.2 on face
pairs only; who is more expressive overall sets nothing. Constructed signals."""
import numpy as np

from engine.config.channels import TABLE
from engine.dyads import fit_signs as F


def test_a_shared_slow_drive_gives_a_positive_sign_and_offsets_do_not():
    rng = np.random.default_rng(0)
    pairs = []
    for c in range(40):
        T = 6000                                              # 10 min at 10 Hz
        drive = np.repeat(rng.standard_normal(T // 600), 600)  # a slow shared drive, one value per minute
        a = rng.standard_normal((T, 3)) * 0.1 + 5.0 * c       # person a: very different overall level
        b = rng.standard_normal((T, 3)) * 0.1
        a[:, 0] += drive
        b[:, 1] += drive                                      # a's LP moves with b's CR, minute by minute
        pairs.append((a, np.ones(T, bool), b, np.ones(T, bool)))
    cols = ["LP", "CR", "BI"]
    rho, n = F.fit(pairs, cols)
    D = F.sign_table(rho, cols)
    assert D[TABLE.index("LP"), TABLE.index("CR")] == 1.0 and D[TABLE.index("CR"), TABLE.index("LP")] == 1.0
    assert D[TABLE.index("BI"), TABLE.index("LP")] == 0.0 and n == 40 * 10 * 2


def test_only_face_pairs_and_no_diagonal():
    rho = np.full((2, 2), 0.9)
    D = F.sign_table(rho, ["LP", "HP"])
    assert not D.any()
