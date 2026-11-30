# The agent's 3D face (D164)

Started 2026-11-30T16:41:05Z. Operator decision of 2026-12-01: a photoreal, animatable 3D head from the two reference images (assets/face-reference/, never in git), by a published one-shot method used as released. It renders live in the browser page, driven by the engine's RenderFrame.

## The references (looked at, 2026-11-30T16:41:05Z)

- Two AI-generated images of the same young woman: long platinum-blonde hair, light eyes, hoop earrings, dark and warm light.
- **Image 1:** a three-quarter view, smiling, with a fringe and straight hair. It is the better input for a one-shot method: near-frontal, face large.
- **Image 2:** a full-body seated view, face small, hair wavy.
- **Excluded:** the uniform, tie, robe and crest, and the other people in both images. The face is cropped from the subject only.
- **To be judged on the result:** both faces read young, and the school setting adds to that. A one-shot method reproduces the face it is given; it does not age it. Whether the avatar clearly reads as an adult woman (required) is judged on the rendered screenshots. If it does not, a reference that reads older is the operator's to supply.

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
