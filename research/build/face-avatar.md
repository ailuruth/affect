# The agent's 3D face (D164)

Started 2026-11-30T16:41:05Z. Operator decision of 2026-12-01: a photoreal, animatable 3D head from the two reference images (assets/face-reference/, never in git), by a published one-shot method used as released. It renders live in the browser page, driven by the engine's RenderFrame.

## The references (looked at, 2026-11-30T16:41:05Z)

- Two AI-generated images of the same young woman: long platinum-blonde hair, light eyes, hoop earrings, dark and warm light.
- **Image 1:** a three-quarter view, smiling, with a fringe and straight hair. It is the better input for a one-shot method: near-frontal, face large.
- **Image 2:** a full-body seated view, face small, hair wavy.
- **Excluded:** the uniform, tie, robe and crest, and the other people in both images. The face is cropped from the subject only.
- **To be judged on the result:** both faces read young, and the school setting adds to that. A one-shot method reproduces the face it is given; it does not age it. Whether the avatar clearly reads as an adult woman (required) is judged on the rendered screenshots. If it does not, a reference that reads older is the operator's to supply.

## Where the references come from (operator's link, 2026-11-30T16:41:59Z): held, Q46

The operator's link (t-stock.tistory.com/10) shows where the images come from: frames from AI fan videos of "Draconia Malfoy", a gender-swapped Draco Malfoy, by a creator called Foyege. The post says the series is an unofficial fan work and the rights stay with that creator.

**Held:** reconstruction from these images, for three reasons:
- the character is a school student in the source story, while the avatar must read as an adult woman;
- it is another creator's design and a franchise character;
- a real actor's likeness cannot be ruled out.

**Q46** asks the operator for an original adult reference or a licensed one. The pipeline is built and measured on LAM's own example faces meanwhile.

## LAM (first candidate), as released

| Item | Fact |
|---|---|
| Code | github.com/aigc3d/LAM (Apache-2.0, SIGGRAPH 2025, Tongyi Lab); weights 3DAIGC/LAM-20K (VFHQ + NeRSemble) |
| Reconstruction | one forward pass, 1.4 s on an A100; install scripts for CUDA 11.8 / 12.1 (Linux, Windows) |
| Animation and rendering | FLAME-driven Gaussian head; 562 fps on an A100, 110+ fps on a phone |
| Browser renderer | github.com/aigc3d/LAM_WebRender (MIT), npm `gaussian-splat-renderer-for-lam`: WebGL Gaussian splatting of a LAM avatar zip, driven by **ARKit blendshapes** (the same as LAM_Audio2Expression's output) |
| ARKit drive | LAM's own export (tools/AVATAR_EXPORT_GUIDE.md: FBX SDK + Blender ≥ 4 + the authors' chat-avatar template) turns the FLAME avatar into the ARKit-driven zip. The ARKit-to-FLAME mapping is therefore the authors' own, published with the release |

**Fit with the requirements:** the engine's RenderFrame is already 52 ARKit blendshapes plus head pose, eyes and blink. The released WebGL renderer takes ARKit blendshapes, so no mapping of our own is needed if the export runs.

**Open:** whether reconstruction and export run on this Mac (no CUDA). The renderer's API for head pose and gaze. Its fps, latency and memory here.

## Plan

1. Survey the newer one-shot methods named by the operator (OMG-Avatar 2603.01506, MeshLAM 2604.22865, 2601.12770) and any other with released code: licence, weights, a real-time renderer, and the expression space.
2. LAM on this Mac: try reconstruction and export on CPU/MPS. If they need CUDA, write the cloud steps for the operator's GPU (reconstruction only; the avatar zip comes back to this Mac).
3. Renderer in web/: replace the canvas placeholder with the WebGL Gaussian renderer, driven by RenderFrame.
4. Measure fps, engine-to-display latency, memory in the joint load run, and own-face tracking (FaceLandmarker on the canvas against commanded blendshapes).
5. Screenshots (neutral and a few expressions, outside git) for the operator.

## Survey of the newer one-shot methods (2026-11-30T16:45:35Z)

From each paper, its project page and its repository.

| Method | Code / weights / licence | Representation | Drive | Render time | Quality vs LAM (the paper's own table) |
|---|---|---|---|---|---|
| **LAM** (2502.17796, SIGGRAPH 2025, Tongyi Lab) | **released**: code Apache-2.0, weights 3DAIGC/LAM-20K, **WebGL renderer MIT** (npm) | ~20K Gaussians on FLAME | FLAME; the authors' export makes it **ARKit-driven** | splatting only; 562.9 fps A100, 110+ fps on a phone (README) | — |
| **OMG-Avatar** (2603.01506, CVPR 2026, Tongyi Lab) | code and checkpoint (Google Drive); **no licence**, academic-only disclaimer | multi-LOD Gaussians on FLAME, head and shoulders | FLAME (GAGAvatar tracker) | splatting **plus a UNet refiner at render time**; 86 fps A100, 126 fps RTX 4090 | VFHQ: PSNR 22.72 vs 22.65, LPIPS 0.091 vs 0.109 |
| **MeshLAM** (2604.22865, CVPR 2026, Tongyi Lab) | **not released** (the page links LAM's repository, which has no MeshLAM code) | textured FLAME mesh, 1024² UV, hair and neck deformation | FLAME | mesh rasterisation; optional UNet | VFHQ: CSIM 0.948 vs 0.879; LPIPS 0.061 vs 0.077 |
| **360° UV-Gaussian** (2601.12770, ECCV 2026, HKUST) | **not released** ("preparing the release", 2026-07-03) | ~78K Gaussians from UV maps, full head and hair | FLAME | splatting; 246 fps RTX 3090 | VFHQ: PSNR 23.24 vs 21.67 |

**Choice, by what can be measured: LAM.**
- It is the only one whose code, weights and real-time browser renderer are all released under licences that allow this use.
- It is the only one with a published ARKit drive, matching the engine's RenderFrame without a mapping of our own.
- OMG-Avatar cannot be used: it has no licence, and its render path needs a neural network in the loop, which a browser at 30 fps on this M1 is unlikely to carry.
- MeshLAM and the 360° method are reported better than LAM in their own papers, but cannot be run.

They are re-checked if their code is released.
