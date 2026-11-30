"""web/uika_joints.js (the page's port of UIKA's joint transforms) against the verified Python reference
(tools/face/uika_anim.py), through node. With the UIKA export present, the full chain (the port's joint matrices and
the renderer's FLAME-mode sum) is also checked against UIKA's own test vectors."""
import json
import shutil
import subprocess
from pathlib import Path

import numpy as np
import pytest

from tools.face import uika_anim as UA

ROOT = Path(__file__).resolve().parents[1]
HER = Path.home() / "affect-models" / "avatars" / "her_uika" / "her"
NODE = shutil.which("node")
pytestmark = pytest.mark.skipif(NODE is None, reason="node is not installed")


def js_transforms(poses, J, parents) -> np.ndarray:
    src = (f"import {{ rigidTransforms }} from '{(ROOT / 'web' / 'uika_joints.js').as_uri()}';\n"
           f"const r = rigidTransforms({json.dumps(poses)}, {json.dumps(J)}, {json.dumps(parents)});\n"
           "console.log(JSON.stringify(Array.from(r)));")
    out = subprocess.run([NODE, "--input-type=module", "-e", src], capture_output=True, text=True, check=True)
    return np.array(json.loads(out.stdout)).reshape(-1, 4, 4).transpose(0, 2, 1)     # column-major -> row-major


def test_matches_python_reference_on_random_poses():
    rng = np.random.default_rng(0)
    parents = [-1, 0, 1, 1, 1]
    for _ in range(3):
        poses = rng.normal(0, 0.3, (5, 3))
        J = rng.normal(0, 0.05, (5, 3))
        ref = UA.rigid_transforms(UA.rodrigues(poses), J, np.array(parents))
        np.testing.assert_allclose(js_transforms(poses.tolist(), J.tolist(), parents), ref, atol=1e-6)


@pytest.mark.skipif(not (HER / "testvectors.npz").exists(), reason="the UIKA export is not on this machine")
def test_full_chain_matches_uika_test_vectors():
    d = np.load(HER / "avatar.npz", allow_pickle=False)
    t = np.load(HER / "testvectors.npz", allow_pickle=False)
    idx = t["idx"]
    for f in ("f0", "f1", "f2"):
        e = t[f"{f}_expr"].reshape(-1).astype(np.float64)
        eyes = t[f"{f}_eyes_pose"].reshape(2, 3)
        poses = [t[f"{f}_rotation"].reshape(3), t[f"{f}_neck_pose"].reshape(3), t[f"{f}_jaw_pose"].reshape(3),
                 eyes[0], eyes[1]]
        J = d["J_rest"].astype(np.float64) + d["J_expr_dirs"].astype(np.float64) @ e
        A = js_transforms([np.asarray(p, float).tolist() for p in poses], J.tolist(), d["parents"].astype(int).tolist())
        x = d["xyz"][idx].astype(np.float64) + d["expr_dirs"][idx].astype(np.float64) @ e    # the blendshape sum
        W = d["lbs_weights"][idx].astype(np.float64)
        W = np.where((W > 0) & (W > W.min(1, keepdims=True)), W, 0)   # the shader drops the smallest weight
        v = np.einsum("nk,kij,nj->ni", W, A, np.c_[x, np.ones(len(x))])[:, :3] + t[f"{f}_translation"].reshape(1, 3)
        err = np.abs(v - t[f"{f}_animated"]).max()
        assert err < 1e-5, (f, err)
