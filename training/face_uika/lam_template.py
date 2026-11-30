"""The ARKit rig template for the converter (D167): the LAM authors' own export, run on the mean FLAME head (betas = 0),
which is the canonical surface UIKA's Gaussians sit on. Run inside the LAM checkout (PYTHONPATH set to it), after its
setup (training/face_lam/setup.sh). Uses only the release's own parts:
  - FlameHeadSubdivided with the arguments LAM's renderer passes it (lam/models/rendering/gs_renderer.py) and the flags
    of configs/inference/lam-20k-8gpu.yaml (subdivide 1; no teeth, teeth blendshapes or oral mesh);
  - save_shaped_mesh with zero shape (the mesh app_lam exports, here for the mean head);
  - tools/generateARKITGLBWithBlender.generate_glb with assets/sample_oac/template_file.fbx (the authors' ARKit rig);
  - assets/sample_oac/animation.glb (the release's clip file; the Mac's page never plays it).
Writes <out>/template.zip (template/skin.glb, template/animation.glb).
    PYTHONPATH=$PWD python ../lam_template.py --out ../out/template --blender ./thirdparties/blender/blender
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
import zipfile
from pathlib import Path


def main() -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--out", type=Path, required=True)
    a.add_argument("--blender", type=Path, default=Path("./thirdparties/blender/blender"))
    a.add_argument("--human-model-path", default="./model_zoo/human_parametric_models")
    x = a.parse_args()
    import torch
    from lam.models.rendering.flame_model.flame import FlameHeadSubdivided
    from tools.generateARKITGLBWithBlender import generate_glb
    hp = x.human_model_path
    flame = FlameHeadSubdivided(
        300, 100, add_teeth=False, add_shoulder=False,
        flame_model_path=f"{hp}/flame_assets/flame/flame2023.pkl",
        flame_lmk_embedding_path=f"{hp}/flame_assets/flame/landmark_embedding_with_eyes.npy",
        flame_template_mesh_path=f"{hp}/flame_assets/flame/head_template_mesh.obj",
        flame_parts_path=f"{hp}/flame_assets/flame/FLAME_masks.pkl",
        subdivide_num=1, teeth_bs_flag=False, oral_mesh_flag=False)
    work = x.out / "work"
    work.mkdir(parents=True, exist_ok=True)
    mesh = flame.save_shaped_mesh(torch.zeros(1, 300), fd=str(work))
    generate_glb(input_mesh=Path(mesh), template_fbx=Path("./assets/sample_oac/template_file.fbx"),
                 output_glb=work / "skin.glb", blender_exec=x.blender)
    shutil.copy("./assets/sample_oac/animation.glb", work / "animation.glb")
    z = x.out / "template.zip"
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as f:
        f.writestr("template/", b"")
        f.write(work / "skin.glb", "template/skin.glb")
        f.write(work / "animation.glb", "template/animation.glb")
    info = {"template": str(z), "mesh_vertices": int(flame.v_template_up.shape[0])}
    print("LAM_TEMPLATE", json.dumps(info))
    return 0


if __name__ == "__main__":
    sys.exit(main())
