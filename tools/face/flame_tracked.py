"""The tracker's own FLAME parameters per frame, from INSTA's layout (FateAvatar/data/insta/<subject>/flame/):
exp [100], jaw and eyes as 6D rotations (pytorch3d's convention: the first two rows of the matrix), eyelids [2].
Returned as the page's drive vector per frame: 100 expression coefficients, then jaw, left eye and right eye as
axis-angle (the joint order fate_export.py writes: eyes[6:12] drives joint 3, eyes[0:6] joint 4)."""
from __future__ import annotations

from pathlib import Path

import numpy as np


def rot6d_to_matrix(d6: np.ndarray) -> np.ndarray:
    a1, a2 = d6[:3], d6[3:6]
    b1 = a1 / np.linalg.norm(a1)
    b2 = a2 - np.dot(b1, a2) * b1
    b2 = b2 / np.linalg.norm(b2)
    return np.stack([b1, b2, np.cross(b1, b2)])          # rows, as pytorch3d's rotation_6d_to_matrix


def axis_angle(R: np.ndarray) -> np.ndarray:
    from scipy.spatial.transform import Rotation
    return Rotation.from_matrix(R).as_rotvec()


def frame_vector(flame_dir: Path, stem: str) -> np.ndarray:
    """[109]: exp (100), jaw (3), eye joint 3 (3), eye joint 4 (3)."""
    read = lambda k: np.loadtxt(flame_dir / k / f"{stem}.txt", dtype=np.float64).reshape(-1)    # noqa: E731
    exp, jaw, eyes = read("exp"), read("jaw"), read("eyes")
    return np.concatenate([exp[:100], axis_angle(rot6d_to_matrix(jaw)),
                           axis_angle(rot6d_to_matrix(eyes[6:12])), axis_angle(rot6d_to_matrix(eyes[0:6]))])
