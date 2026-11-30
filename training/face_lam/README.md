# The agent's face: reconstruction on a GPU (D164)

LAM's reconstruction and its ARKit export need CUDA (diff-gaussian-rasterization, nvdiffrast, simple-knn, xformers)
and Blender with the FBX SDK. This Mac has none of them, so this one step runs on a Linux GPU machine the operator
sets up. Everything else (rendering, animation, the engine) runs on the Mac.

**What goes up:** `front.png` only: the frontal crop of the approved reference (assets/face-reference/front.png on
the Mac; the operator's own picture, never in git). Nothing of the engine, no recordings, no Seamless data.

**What comes back:** one avatar zip (skin.glb, offset.ply, animation.glb, vertex_order.json) and two preview images.

## Steps

1. A Linux machine with an NVIDIA GPU (any with ≥ 16 GB; LAM reconstructs in about 1.4 s on an A100), CUDA 12.1,
   Python 3.10, about 20 GB of disk.
2. Copy `setup.sh`, `lam_export.py` and `front.png` into one folder there, then:
   ```bash
   bash setup.sh
   cd LAM && PYTHONPATH=$PWD python ../lam_export.py --image ../front.png --out ../export
   ```
3. Copy `export/front.zip` (and the previews, to look at) back to the Mac, and install it there with
   `uv run python -m tools.install_avatar path/to/front.zip` (it checks the zip, locks its hash and makes it the page's avatar).
4. Delete the machine, or at least `front.png` and `export/` on it.

`lam_export.py` makes the release's own calls in the release's order (app_lam.py's UI path, without the UI).

**Run by the operator on 2026-12-01 (it worked), with three fixes now folded in:**
- the driver needs `PYTHONPATH` set to the LAM checkout;
- the sample motion "nice" does not exist at commit 33957364, so "GEM" is the default (it only sets the preview's cameras);
- Blender 4.0.2 needs `libxrender1 libxi6 libxkbcommon0 libsm6 libgl1 libxfixes3 libxxf86vm1 libegl1` (setup.sh installs them).

Install the result on the Mac with `uv run python -m tools.install_avatar ~/Downloads/front.zip`.
