"""A patched copy of LAM's released WebGL renderer (npm gaussian-splat-renderer-for-lam 0.0.9-alpha.1, MIT) for the
native UIKA path (operator decision "the face is built with UIKA", item 5; research/build/face-avatar.md). Three exact
replacements, each required to match exactly once; the released file is never changed:
  1. the FLAME mode can be chosen by the caller (options.useFlame); as released it is fixed off by a module constant;
  2. the joint-weight texture is sized to the avatar (2 texels per Gaussian; as released 512 x 512, <= 131,072);
  3. the blendshape texture is sized to the avatar (Gaussians x (targets + 1) texels; as released 4096 x 2048);
  4. the FLAME-mode joint matrices are read at texel centres: as released, getBoneMatrix samples each matrix's row at
     its lower edge (row / height), where nearest sampling can return the row below (a joint reading its
     predecessor's matrix); the 4 texels of a row are likewise sampled at their centres.
Writes gaussian-splat-renderer-for-lam.flame.module.js beside the release and prints both hashes for models.lock.
    uv run python -m tools.face.patch_lam_renderer
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

DIR = Path.home() / "affect-models" / "lam_webrender_0.0.9a1"
SRC = DIR / "gaussian-splat-renderer-for-lam.module.js"
DST = DIR / "gaussian-splat-renderer-for-lam.flame.module.js"

PATCHES = [
    ("""                if (charactorConfig.useFlame) {
                    renderer.useFlame = (charactorConfig.useFlame == "false") ? false : true;
                }""",
     """                if (charactorConfig.useFlame) {
                    renderer.useFlame = (charactorConfig.useFlame == "false") ? false : true;
                }
                if (options && options.useFlame !== undefined) {   // affect patch 1: the caller chooses the FLAME mode
                    renderer.useFlame = !!options.useFlame;
                }"""),
    ("""        const boneWeightTextureSize = new Vector2(512, 512);""",
     """        const boneWeightTextureSize = new Vector2(512, Math.max(512, Math.ceil(pointNum * 2 / 512)));   // affect patch 2"""),
    ("""        const flameModelTexSize = new Vector2(4096, 2048);

        var shapedMesh = flameModel.geometry.attributes.position.array;
        var shapedMeshArray = [];//Array.from(shapedMesh);
        let pointNum = shapedMesh.length / 3;

        let bsLength = flameModel.geometry.morphAttributes.position.length;
""",
     """        var shapedMesh = flameModel.geometry.attributes.position.array;
        var shapedMeshArray = [];//Array.from(shapedMesh);
        let pointNum = shapedMesh.length / 3;

        let bsLength = flameModel.geometry.morphAttributes.position.length;
        const flameModelTexSize = new Vector2(4096, Math.max(2048, Math.ceil(pointNum * (bsLength + 1) / 4096)));   // affect patch 3
"""),
]


PATCHES.append((
    """            samplerUV.y = float(floor(d)) / boneTextureSize.y;//5
            samplerUV.x = fract(d);
""",
    """            samplerUV.y = (float(floor(d)) + 0.5) / boneTextureSize.y;   // affect patch 4: texel centres
            samplerUV.x = fract(d) + 0.5 / boneTextureSize.x;
"""))


def patch(src: str) -> str:
    for old, new in PATCHES:
        n = src.count(old)
        if n != 1:
            raise SystemExit(f"patch target found {n} times, expected once: {old.strip()[:80]!r}")
        src = src.replace(old, new)
    return src


def main() -> int:
    raw = SRC.read_bytes()
    out = patch(raw.decode("utf-8")).encode("utf-8")
    DST.write_bytes(out)
    print(json.dumps({"released": hashlib.sha256(raw).hexdigest(), "patched": str(DST),
                      "patched_sha256": hashlib.sha256(out).hexdigest()}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
