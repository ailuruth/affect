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

## The released WebGL renderer, read (2026-11-30T16:47:26Z)

Local copy, outside git: ~/affect-models/runtime/face/webrender, at LAM_WebRender 12174e94, with npm `gaussian-splat-renderer-for-lam` 0.0.9-alpha.1 (MIT).

**How it is driven:**
- Per animation frame, the renderer calls `getExpressionData()` and expects `{ARKit name: weight}`.
- The weights go to the Gaussian avatar (`splatMesh.bsWeight`) and to the skinned mesh's morph targets.

**The avatar zip** (the authors' sample p2-1, used only to build and measure the pipeline):
- `skin.glb`: a skinned mesh with 262 joints (head, neckUpper, neckLower, lEye, rEye, the jaw and lids) and **51 morph targets: all 52 ARKit names except tongueOut**;
- `offset.ply`: the Gaussians;
- `vertex_order.json`;
- `animation.glb`: canned clips (hello, idle, speak 1–4, think).

**Two things the engine replaces (Q29: no hand-written behaviour anywhere):**
- **The canned animation manager.** By chat state (Idle, Listening, Thinking, Responding), it plays the authors' clips through a mixer and rescales expressions by a per-avatar motion config. It stays off. Every motion comes from the engine's RenderFrame.
- **Head pose and gaze.** The renderer takes neither as a parameter; the bones do. RenderFrame's head pose goes to `neckLower`, `neckUpper` and `head`, and the eyes to `lEye` and `rEye`. How the pose is split across the three neck and head bones is innate boundary code, stated and listed in INNATE.lock when written.

**Next:**
- A page module that loads the renderer from the local runtime folder and an avatar zip from assets/ (both outside git), fed from RenderFrame;
- then fps, latency, memory and own-face tracking on the sample avatar.

## First live run in the page (2026-11-30T16:57:21Z; LAM's sample avatar, not the agent's)

**Plumbing:**
- The renderer module and the avatar zip are served from ~/affect-models (models.lock, A17: lam_webrender_0.0.9a1/, avatars/).
- web/face_lam.js drives the renderer from RenderFrame; the page falls back to the grey placeholder if it fails.
- The page's CSP gains `blob:` for connect and worker: the renderer unpacks the zip into blob: URLs and sorts in a blob: worker.
- The own-face tracker reads a 2D copy of each rendered frame, because WebGL clears its buffer once a frame is shown.

| Measure | Result |
|---|---|
| WebGL | ANGLE Metal on the M1 Pro (headless Chrome uses the GPU) |
| Frame rate | **57–60 fps** (callback rate, display-capped) |
| Own-face tracker on the rendered face | face found in **10 of 10** frames |
| Tracker read-back, each target commanded at 1.0 | blink 0.65; smile 0.09; inner brow 0.02; jaw open 0.01; frown 0.00 |

**What the screenshots show** (tools/face_check.py; images in assets/screens/, never in git):
- the blink renders clearly;
- the smile is faint, and the brows barely move;
- **jaw open and frown at 1.0 break the mouth** into a pale blob, with stray Gaussians around the head;
- **head pitch and yaw have no visible effect.** The bone rotations do not yet reach the Gaussians: the splat shader skins from a bone texture that is not updated after my rotations.

**Reading:**
- The weak read-back mostly matches what renders.
- The sample avatar is small in its frame (about 100 px of face in 512). That also lowers the tracker's sensitivity.
- Full-strength targets are beyond what the engine normally commands, but the mouth failure needs checking at engine-range values.

**Next:**
- make head pose reach the Gaussians (update the skeleton's bone texture after posing);
- frame the face larger;
- measure the read-back across a range of strengths, not only 1.0.

## The approved reference and the reconstruction step (2026-11-30T16:59:09Z)

- **Accepted reference:** REF.png, saved by the operator (assets/face-reference/, never in git). It is a six-view sheet of an original-looking young woman in a plain white top, with long blonde hair and a fringe, light eyes and oval hoop earrings. There is no franchise element and no other person. The operator says it is free to use.
- **Input:** the frontal panel, cropped as front.png.
- **Where reconstruction runs:** LAM's reconstruction and ARKit export need CUDA (diff-gaussian-rasterization, nvdiffrast, simple-knn, xformers) and Blender with the FBX SDK. They run on a GPU machine the operator sets up.
- **The job:** training/face_lam/ holds setup.sh (the release pinned at 33957364, with its weights, assets and export tools) and lam_export.py (the release's own UI-path calls, without the UI). It has not been run here, because the Mac has no CUDA. Q47 asks the operator to run it.
- **After it comes back:** the zip is hashed into models.lock, and the page renders it (AFFECT_AVATAR).

## Head pose, framing and the own-face read-back (2026-11-30T17:05:28Z; LAM's sample avatar)

- **Head pose now reaches the Gaussians.** The bones are looked up through the skinned mesh's skeleton; viewer.avatarMesh is the mesh, and its bones are not its children. RenderFrame's pitch, yaw and roll are shared over neckLower, neckUpper and head by **face_head_split** (0.2 / 0.3 / 0.5). It is a new innate entry (category body) in INNATE.lock, and a test keeps web/face_lam.js equal to it. Signs match the placeholder: positive yaw turns the face to the viewer's right, positive pitch nods it down.
- **Framing:** the camera looks at the head bone from 0.55 units in front, so the head fills the view. This is presentation, not behaviour.

**Own-face read-back** (tools/face_check.py: the page's tracker on the canvas the own-face loop reads, 5 reads per setting; the face is found in every read):

| Target(s) | 0.25 | 0.5 | 0.75 | 1.0 |
|---|---|---|---|---|
| eyeBlink L+R | 0.23 | 0.39 | 0.54 | 0.56 |
| mouthPucker | 0.05 | 0.56 | 0.92 | 0.98 |
| mouthSmile L+R | 0.01 | 0.02 | 0.08 | 0.20 |
| browInnerUp | 0.05 | 0.05 | 0.06 | 0.07 |
| jawOpen | 0.05 | 0.01 | 0.01 | 0.00 |
| mouthFrown L+R | 0.02 | 0.05 | 0.01 | 0.00 |
| browDown L+R, eyeWide L+R, cheekSquint L+R | ≤ 0.02 at every level | | | |

| Head commanded (pitch, yaw) | Tracker's yaw | Tracker's pitch |
|---|---|---|
| (0, 0) | −0.01 | −0.04 |
| (0, +0.2) / (0, −0.2) / (0, +0.4) | +0.19 / −0.21 / +0.37 | about −0.05 |
| (+0.2, 0) / (−0.2, 0) | 0.00 / +0.03 | +0.17 / −0.13 |

**Reading:**
- Head pose tracks closely (yaw within 0.03 rad; pitch with a −0.04 offset).
- Blink and pucker track. The smile is weak.
- **Jaw opening, frown, brow lowering, eye widening and cheek squint barely show, or don't render.** At full strength the jaw breaks the mouth into a pale blob: LAM has no mouth interior.
- This is the authors' sample avatar, through their ARKit template. Her avatar goes through the same template, so these limits are expected to carry over, and are re-measured on it.
- If they hold, the engine's own-face reading (P3) would see only part of its face. That is a fact for the operator and the search session, not something to hand-tune here.

## Latency, frame rate, memory, and the closed loop (2026-11-30T17:14:52Z; LAM's sample avatar)

**Latency.** RenderHub stamps each frame with t_sent (this Mac's one clock); the page records arrival and the end of the first draw that uses the frame. Measured with tools/render_loop_check.py: the engine pushing RenderFrames at 30 Hz to the page in headless Chrome on the Metal GPU.

| Measure | p50 / p95 / p99 |
|---|---|
| engine → page (WebSocket) | 0.3 / 1.4 / 1.7 ms |
| page → frame drawn | 9.8 / 16.5 / 17.0 ms |
| **engine → frame drawn** | **10.0 / 17.9 / 18.5 ms** |

The display adds at most one refresh (16.7 ms at 60 Hz) to reach the screen, so the worst case is about 35 ms, **inside the ≤ 60 ms budget**.

**Frame rate:** 60 fps, display-capped.

**Memory:** Chrome's whole process tree (renderer, GPU process, the face, the 10-Hz own-face tracker) peaks at **1.34 GB**. With the joint stack's 7.50 GB peak (timing-model.md: engine, both recognisers, Kokoro, MaAI and the Claude pool), the total is **about 8.8 GB, under the 12-GB cap**.

**Closed loop through the engine's channels** (render_loop_check: channel → rig → face → tracker → P₀), mean own reading after the first 0.5 s:

| Phase | LP read | JO read |
|---|---|---|
| neutral | 0.001 | 0.011 |
| LP 0.8 | **0.172** | 0.007 |
| JO 0.8 | 0.000 | **0.71** |
| no frames (watchdog to rest) | 0.001 | 0.011 |

- **JO reads back well through the channel path:** the rig drives several ARKit targets for JO, not jawOpen alone.
- **LP (lip-corner pull) reads at about a fifth** of what is commanded, consistent with the weak smile above.

## Correction (2026-11-30T17:32:35Z): the broken mouth was my bug, not LAM's

**The bug.** The renderer applies its per-avatar motion config in place, every frame, on the object the expression callback returns: `value × scale + offset`, with jawOpen × 1.2, frowns × 1.3 and mouthShrugUpper × 0.1. web/face_lam.js returned the same object until the next RenderFrame. The scaling therefore compounded frame after frame:
- jawOpen and the frowns grew without bound and blew the lower face apart, at any non-zero value;
- blink and pucker (× 1.0) were untouched, which is why they looked right.

**Found by comparison.** The release's own demo (vite, unmodified, same Chrome and GPU) rendered the same avatar and expression data cleanly. Removing my head posing, my framing, my canvas copy and the canned clip one at a time did not help. The WebGL errors ("too many errors" from the GPU sort's transform feedback) appear in the release's demo too, and are not the cause.

**The fix:** a fresh object every frame. **Superseded:** the earlier lines in this file saying the jaw breaks the mouth because LAM has no mouth interior.

**Own-face read-back after the fix** (same procedure as above):

| Target(s) | 0.25 | 0.5 | 0.75 | 1.0 |
|---|---|---|---|---|
| jawOpen | 0.21 | 0.54 | 0.72 | 0.65 |
| eyeBlink L+R | 0.23 | 0.39 | 0.54 | 0.56 |
| mouthPucker | 0.04 | 0.56 | 0.92 | 0.98 |
| mouthSmile L+R | 0.01 | 0.02 | 0.08 | 0.20 |
| browInnerUp | 0.04 | 0.05 | 0.06 | 0.07 |
| mouthFrown L+R, browDown L+R, eyeWide L+R, cheekSquint L+R | ≤ 0.02 at every level | | | |

- **Head pose:** unchanged; it tracks.
- **Closed loop through the channels:** unchanged. JO 0.8 reads 0.71, LP 0.8 reads 0.17. Engine → drawn is 9.8 / 18.1 / 18.9 ms.

**What renders now:** every target renders cleanly (screenshots in assets/screens/, not in git). The jaw opens with a dark mouth opening, and the smile, frown and brow raise are visible.

**What remains:** the tracker hardly registers frowns, lowered brows, widened eyes, cheek squint and smiles on this avatar. Its blendshapes for them are small. It is re-measured on her avatar.

## The ARKit-to-FLAME mapping, listed (2026-11-30T17:33:36Z)

The operator asked that the mapping be stated with its source and listed in INNATE.lock. With LAM it is entirely the authors' own, and is adopted unchanged. INNATE.lock entry **face_arkit_to_flame** (category body) records it:
- **the rig:** aigc3d/LAM at 33957364, assets/sample_oac/template_file.fbx. The authors' export (tools/generateARKITGLBWithBlender.py) bakes it into each avatar's skin.glb as 51 ARKit morph targets: all but tongueOut.
- **the renderer's per-target scale:** gaussian-splat-renderer-for-lam 0.0.9-alpha.1 (hash-locked in models.lock). jawOpen × 1.2; mouthClose × 0.2; mouthLowerDown L/R × 0.7; mouthShrugUpper × 0.1; 17 other mouth targets × 1.3; everything else × 1.0, with all offsets 0.

The head-pose split over the neck bones (face_head_split) is the one mapping that is ours; it is listed too.

## Her avatar, live (2026-11-30T18:08:43Z)

**The export.** The operator ran training/face_lam on his GPU machine with the frontal crop of REF.png. It worked after three fixes, now folded into training/face_lam:
- PYTHONPATH set to the LAM checkout;
- the sample motion "GEM", because "nice" is absent at 33957364;
- Blender's system libraries.

**Installed** with tools/install_avatar.py:
- ~/affect-models/avatars/front.zip, sha256 214f43c6… in models.lock;
- engine/config/avatar.txt names it, so the page serves it by default.

**Contents:**
- her own Gaussians and vertex order (they differ from the sample's);
- skin.glb from the authors' ARKit template;
- the template's animation.glb (identical to the sample's, never played).

| Measure | Her avatar | The sample |
|---|---|---|
| frame rate | 60 fps | 60 fps |
| engine → drawn, p50 / p95 / p99 | 10.2 / 17.6 / 18.2 ms | 9.8 / 18.1 / 18.9 ms |
| Chrome process tree (face and own-face tracker), peak | 1.35 GB | 1.34 GB |
| whole stack with the face (joint run 7.50 GB + Chrome) | about 8.9 GB (cap 12) | — |
| own-face tracker finds the face | 5 of 5 reads at every setting | same |

**Own-face read-back on her avatar:**

| Target(s) | 0.25 | 0.5 | 0.75 | 1.0 |
|---|---|---|---|---|
| jawOpen | 0.26 | 0.60 | 0.78 | 0.83 |
| browInnerUp | 0.57 | 0.69 | 0.76 | 0.84 |
| mouthPucker | 0.03 | 0.35 | 0.88 | 0.98 |
| eyeBlink L+R | 0.17 | 0.33 | 0.48 | 0.44 |
| mouthSmile L+R | 0.03 | 0.10 | 0.26 | 0.36 |
| mouthFrown L+R | 0.00 | 0.00 | 0.02 | 0.04 |
| browDown L+R, eyeWide L+R, cheekSquint L+R | ≤ 0.04 at every level | | | |

| Head commanded (pitch, yaw) | Tracker's yaw | Tracker's pitch |
|---|---|---|
| (0, 0) | −0.03 | −0.02 |
| (0, +0.2) / (0, −0.2) / (0, +0.4) | +0.18 / −0.21 / +0.32 | −0.04 to −0.05 |
| (+0.2, 0) / (−0.2, 0) | 0.00 / +0.02 | +0.20 / −0.17 |

**Closed loop through the engine's channels** (render_loop_check):

| Phase | LP read | JO read |
|---|---|---|
| neutral | 0.007 | 0.005 |
| LP 0.8 | **0.33** (sample 0.17) | 0.008 |
| JO 0.8 | 0.000 | **0.80** |
| no frames (watchdog to rest) | 0.006 | 0.005 |

**What the screenshots show** (assets/screens/her_face_sheet.png, never in git):
- **Expressions:** neutral, smile, jaw open, brows up, blink and frown all render cleanly.
- **Hair:** it moves with the head on nods and turns.
- **The strongest combined pose** (yaw −0.4, pitch −0.25, roll 0.1) distorts the lower face somewhat, and the hair below the shoulders shears against the static bust.
- **The bust** fades out below the hair, with no shoulders, as LAM's output does.
- **The reference's edges:** red and yellow halos left by its background removal show as a fringe along the hair. A cleaner cut-out of the reference would remove them.

**Adult appearance:** she reads as a young woman. Whether she clearly reads as an adult, as D164 requires, is the operator's judgment on the screenshots.

**Still weak in the own-face reading** (P3): frowns, brow lowering, eye widening and cheek squint barely register on her avatar too. The template's targets for them are small.

## CAP4D, checked (2026-11-30T18:14:41Z)

The operator's newest face instruction (2026-12-01): CAP4D with many reference images. Q49 records it as far as this session has it.

| Item | Fact |
|---|---|
| Paper | CAP4D: Creating Animatable 4D Portrait Avatars with Morphable Multi-View Diffusion Models (Taubner et al., CVPR 2025 oral; University of Toronto, Vector, LG) |
| Code | github.com/felixtaubner/cap4d, HEAD 1f25e997 (2026-03-24); **licence CC BY-NC 4.0** |
| Weights | Hugging Face ftaubner/cap4d @ 7b31efff: cap4d_mmdm_100k.ckpt, **3.6 GB** (licence "other") |
| FLAME | **needs a FLAME account** (FLAME2023): scripts/download_flame.sh reads FLAME_USERNAME and FLAME_PWD |
| Tracking of custom images | Pixel3DMM (separate install by script, "prone to errors"; no licence file found). FlowFace, which the MMDM was trained with, is "coming soon", and Pixel3DMM is stated to give slightly worse results |
| Pipeline | track the references → the MMDM generates many views (ControlNet-based; "takes hours, ... ideally > 64 GB" RAM; uses all visible GPUs) → fit a GaussianAvatars avatar → animate from FLAME sequences |
| Requirements | torch, pytorch3d (CUDA, from source), gsplat, xformers, triton, decord, pytorch-lightning |
| Output | a GaussianAvatars-style avatar (Gaussians on FLAME triangles), and exported animation .ply files for the Brush web viewer: pre-rendered sequences, not live-driven |

**The gap with the live face.** The page renders LAM's ARKit-driven zip live from RenderFrame (60 fps, 18 ms p99). A CAP4D avatar is FLAME-driven, with Gaussians bound to triangles, and no ARKit export. Two routes; Q49(c) asks the operator:
1. **Recommended: CAP4D's generated views fit to LAM's format.** CAP4D's MMDM output (many consistent views and expressions of her, from all references) becomes the training set for the per-identity LAM fit planned on 2026-12-01: shared FLAME shape, then Gaussian offsets, colours and opacities with GaussianAvatars' losses, then the authors' ARKit export. The live renderer and its measurements stay.
2. **CAP4D's own avatar, live:** a FLAME-driven Gaussian renderer in the browser plus a published ARKit-to-FLAME expression mapping. Both are new; speed and memory are unmeasured.

**Reference cleaning:** tools/face/clean_reference.py is written but not yet run, because the run was stopped when the instruction changed. It splits REF.png, re-mattes with BiRefNet through rembg (MIT), recovers edge colours with pymatting (Germer et al. 2020), and composites on white. The fringe's cause is found: REF.png keeps saturated red and yellow under nearly transparent pixels (alpha 1–3), and the export's .convert('RGB') dropped the alpha.

## REF.png cleaned into six views (2026-11-30T18:29:45Z)

**How:** tools/face/clean_reference.py, in its own environment (~/affect-models/runtime/matting, 1.3 GB with BiRefNet); 2.8 min, 4.4 GB peak.

**Output:** assets/face-reference/clean/ (never in git), with per view:
- the head-and-shoulders crop, 512 × 512 on white;
- its mask;
- the full view and its alpha, for the long-hair stage.

The contact sheet is assets/face-reference/clean_views_sheet.png.

**The method, as released:**
1. Composite over grey with REF's own alpha.
2. Re-matte with BiRefNet (rembg 2.0.88 'birefnet-portrait', MIT).
3. Recover edge colours with pymatting 1.1.16's estimate_foreground_ml (Germer et al. 2020).
4. Composite on white.

**Fringe** (saturated red or yellow pixels):

| View (panel position) | REF as the export saw it (alpha dropped) | After cleaning, whole view | On the silhouette band (±6 px) |
|---|---|---|---|
| front | 2,329 | 84 | 0 |
| three_quarter_right | 3,840 | 108 | 0 |
| profile_right | 2,615 | 13 | 5 |
| three_quarter_left | 3,858 | 91 | 0 |
| profile_left | 4,481 | 10 | 4 |
| look_back | 4,414 | 21 | 0 |

- **What remains is the lips,** not fringe. Away from the silhouette, the pixels sit at mouth height. The few on the band are in the two profiles, where the lips are on the silhouette.
- **Panel names are positions.** Both "profile" panels face the viewer's right: the set has one side profile, from two angles, and none of her other side.

## UIKA, checked (2026-11-30T18:35:03Z; the operator's change of method, Q49 answers)

| Item | Fact |
|---|---|
| Paper | UIKA: Fast Universal Head Avatar from Pose-Free Images (Wu et al., CVPR 2026 Highlight; Nanjing University and Ant Group) |
| Code | github.com/ant-research/UIKA @ c539f41d (2026-05-29), **MIT**; CUDA 11.8, torch 2.3.0, xformers 0.0.26 |
| Weights | HF Yuukki/UIKA: uika.safetensors (~4.6 GB, sha256 a1d7f56e…) for inference; fuvt_15k.safetensors (~1.4 GB) for training only |
| Not redistributed | flame2023.pkl and FLAME_masks.pkl (FLAME login); DINOv3 ViT-B/16 and ViT-L/16 (gated, Meta licence). Q50 tells the operator where each goes |
| Inference | `python -m uika.launch infer.uika --config configs/infer_uika.yaml inference.image_input=<image or folder> inference.motion_dir=<motion with transforms.json>`; its own head detection (vgg_heads_l) and matting (stylematte); PNG alpha ignored |
| Output of the public script | RGBA frames, a video and metadata. The Gaussians themselves are internal (cano_gs_lst, GaussianModel.save_ply as in LAM) |

**Representation:** UIKA is built on LAM's code (FlameHeadSubdivided, the lbs_weight_20k export, cano_gs_lst, save_ply with offset2xyz). Its Gaussians, however, come from **384 × 384 UV attribute maps**. Each is deformed by FLAME's skinning, interpolated at its own UV point (UVFlameHead).

**Does it drive the current renderer directly? No.** LAM's WebGL renderer skins and morphs Gaussian *i* with vertex *i* of the ARKit-rigged skin.glb. It needs exactly one Gaussian per vertex of the 20K subdivided FLAME in LAM's order (vertex_order.json). UIKA's Gaussian count and placement follow the UV map, not that topology.

**Conversion, as the operator chose (Q49 c): keep the renderer.**
1. Export UIKA's canonical Gaussians.
2. Run the authors' ARKit export (LAM's Blender template) on the same FLAME shape, to get the template's rig.
3. Build a skin.glb whose vertices are UIKA's Gaussians. Each gets the template's skin weights and ARKit morph deltas, interpolated barycentrically at its point on the FLAME surface.
4. Write offset.ply and vertex_order.json to match.

This keeps the renderer, the ARKit drive and the live measurements. It needs UIKA's UV-to-surface mapping, which UVFlameHead holds; that is the next step. The fallback is CAP4D.

## The references screened by identity, and selected (2026-11-30T18:37:20Z)

**Method:** tools/face/arcface_screen.py. InsightFace buffalo_l as released (RetinaFace detection and alignment, ArcFace R50 on WebFace600K; models for non-commercial research, acceptable here, Q49 a). Cosine similarity to views/front_neutral; the detector's yaw estimate is reported beside it. **All 29 images** (23 views and REF's 6 cleaned views) have a face.

| Group | ArcFace cosine to front_neutral |
|---|---|
| REF front (cleaned) | **0.844** (the new views and REF are one identity) |
| frontal expressions (ah, bigsmile, ee, frown, laugh, oo, sad, smile, surprise), up15, down15 | 0.549–0.723 |
| about −26° to −46° (left15/30/45/60, left30_smile, REF three-quarters and look-back) | 0.505–0.654 |
| about +38° to +51° (right15/30/45/60) | 0.437–0.587 |
| about +74° profiles (left90, right90, REF profiles) | 0.333–0.398 |

**Identity outliers:** none. The statistical rule (below median − 3 MAD, 0.393) flags only 74° profiles. Their lower cosine is the drop ArcFace shows for any face in profile, so they are kept, one per side.

**Measured yaw against the names:**
- left90 and right90 are both +73.7°, the same side; both REF profiles are +74° and +76° as well.
- right15, right30 and right45 measure 38°, 42° and 43°.
- left15 is −32°.
- No view shows her other side beyond −46° (left60).

**Selection** (assets/face-reference/selection.json and selected/, never in git): **25 images**, from −46° to +76° plus 9 frontal expressions. Dropped:
- left90 (same side as right90);
- right15 and right45 (near-duplicates of right30, which scores higher);
- REF's profile_left (a duplicate of profile_right).

Nothing is mirrored, so no fabricated view of her other side is added.

## The UIKA → LAM-format converter: design from the two codebases (2026-11-30T18:38:36Z)

**What LAM's renderer needs** (measured on the sample zip):
- skin.glb: one triangle mesh of **20,018 vertices**, with JOINTS_0 and WEIGHTS_0 on the authors' skeleton, and **51 ARKit morph targets**;
- offset.ply: one Gaussian per vertex. xyz is the Gaussian's **offset from its vertex** (save_ply with offset2xyz; up to 15 cm, the hair), colours are plain RGB in [0, 1] (rgb2sh off), plus opacity, log-scale and rotation;
- vertex_order.json: a permutation from Gaussian to vertex.

The renderer reads the Gaussian count from skin.glb's vertex count and skins and morphs Gaussian *i* with vertex *i*.

**What UIKA gives** (c539f41d):
- canonical Gaussians from 384 × 384 UV maps, with `xyz` and `offset` (restrict_offset);
- **FLAME betas are 0 at inference** (runners/infer/motion.py), so the identity is carried by the offsets on the **mean** FLAME surface;
- each Gaussian's base point on that surface is xyz − offset.

**Conversion** (CPU, after UIKA inference on the GPU machine):
1. **The rig:** run the authors' ARKit export (LAM's generateARKITGLBWithBlender with template_file.fbx) on the FLAME mesh with **betas = 0**. This gives the template's skin weights and 51 morph targets on the mean surface.
2. **Per UIKA Gaussian:** find the closest point on that mesh to its base point, then barycentrically interpolate the joints and weights (top 4) and the 51 morph deltas.
   - **Check:** the base points must lie on the mesh. The distances are reported, and the job stops if the median exceeds 1 mm, which would mean the canonical frames differ.
3. **Write** a skin.glb with one vertex per Gaussian (triangle mode with degenerate triangles, so three.js still builds a SkinnedMesh; it is invisible in the renderer), the same skeleton, the interpolated weights and morph targets. Write offset.ply from UIKA's offset, RGB, opacity, scale and rotation, and an identity vertex_order.json.
4. **Test before it reaches the GPU job:** on this Mac, by converting LAM's own sample through the same code path (Gaussians resampled onto the surface). The page must render it as it renders the original.

## The converter, built and tested (2026-11-30T18:52:01Z)

**tools/face/uika_to_lam.py:**
- reads the template's skin.glb, including its sparse morph targets;
- finds each Gaussian's closest point on the template's triangles (Ericson's closest-point regions);
- interpolates the joints and weights (top 4) and the 51 ARKit deltas;
- writes a skin.glb with one vertex per Gaussian: degenerate triangles, the same skeleton, sparse targets, 32-bit indices above 65,535 vertices;
- writes offset.ply relative to the new vertices, an identity vertex_order.json, and the template's animation.glb.

**The renderer pairs Gaussian *i* with vertex *i*.** In the ARKit path it never reads vertex_order.json (replaceIndexes is false), so the identity order is correct.

**Exact round-trip test** on her installed avatar: absolute positions rebuilt as vertex + offset, then converted with her own skin.glb as the template.

| Check | Result |
|---|---|
| alignment (base point to template surface) | 0.0 mm median and p99 |
| vertex positions | within 0.06 mm |
| morph deltas off by > 0.1 mm | **3 of 20,018** Gaussians, all at eye height (left blink / look-out / jawOpen), where upper and lower lid vertices nearly touch and the closest-point search can take the other lid |
| rendered poses (17, incl. jaw, smile, blink, head turns), converted vs original | **pixel-identical**: PSNR 65–107 dB, max difference 1–2 of 255 |

**Watch on the UIKA avatar:** a Gaussian between nearly touching lids or lips may take the other lid's rig. It would show as tearing at blinks or a closed mouth opening. The renders are checked for it.

The test zip is removed and not locked. Tests: tests/test_uika_to_lam.py (the closest-point regions, the skin mix).

## Renderer fixes, part 1: rotation limit, framing, backdrop (2026-11-30T19:18:53Z)

**The head's rotation range.**
- **What the rig can command:** each head channel clipped to [−1, 1] times the innate face_map_spans, so **pitch ±30°, yaw ±45°, roll ±30°**.
- **What the engine actually produces today** (6 train conversations, 34,860 frames, about 19 min, all fitted parts installed): pitch −0.45° to +0.67°, **yaw 0°**, roll −0.14° to +0.08°.
- **The limit:** web/face_lam.js clamps the head to the rig's range (HEAD_LIMIT_DEG; a test keeps it equal to face_map_spans), so a livelier engine later stays inside what the rig was built for.
- **Shearing:** the hair shear seen at the strongest test pose (yaw −23°, pitch −14°) lies inside that range.

**Framing:**
- **A portrait lens:** field of view 18° from further back, at the same framing as 0.45 units at the renderer's own field of view. The close, wide-angle camera had widened her face, part of what the operator saw as wider and rounder.
- **The head fills the view.**

**Backdrop:**
- a soft, warm, dark studio gradient behind a transparent canvas (renderer alpha 0);
- the same gradient is painted under each frame copied for the own-face tracker.

**Unchanged:** 60 fps; engine → drawn 10.2 / 18.1 / 19.4 ms at p50 / p95 / p99; closed loop LP 0.8 → 0.30, JO 0.8 → 0.75.

**Still to do:**
- remove the specks;
- the expression strength, calibrated per avatar on her UIKA avatar once it is installed.

## Speck removal on the current avatar: stood down after two failed attempts (2026-11-30T19:28:40Z)

tools/face/despeckle.py applies statistical outlier removal (Rusu et al. 2008) to colour (CIELAB distance to the median of the k = 16 nearest Gaussians, flagged above mean + n σ), and hides flagged Gaussians (opacity logit −20).

| Attempt | Flagged | Effect (rendered neutral, against the original) |
|---|---|---|
| whole head, 3 σ, restricted to chroma above the 99th percentile | 58 | **no visible change** (0 pixels): those Gaussians are nearly transparent (opacity about 0.1), not the visible specks |
| hair-edge region only (\|x\| > 7 cm or offset > 5 cm), 2 σ | 368 | **removed her earring** (dark metal is a colour outlier among blonde hair) and **left the red specks** at the top-left and down the right hair edge |

**Learned:**
- The visible red and yellow specks are not separable from real fine features (the earring, lash and lip edges) by local colour statistics on this avatar.
- Unconditioned colour-outlier removal is unsafe on faces: it takes jewellery and edges first.

**Stood down for front.zip.** The UIKA avatar is built from the cleaned references (fringe on the silhouette: 0 pixels per view) with UIKA's own matting, so it should not carry these specks. It is checked when it arrives, and the tool is kept for that check.

## Her UIKA avatar, live (2026-11-30T20:28:46Z; D170)

**The export.** The operator's RunPod session (A40) ran UIKA on the vR input set and exported its full animatable avatar (her_uika.zip, unpacked to assets/uika_her/, never in git):
- **avatar.npz:** 133,541 Gaussians, with xyz, offset, rotation, scaling, opacity and RGB; per-Gaussian FLAME expression directions (100) and skinning weights (5 joints); and the surface binding `pix_to_v_idx` (base-FLAME vertex indices, 1–5020) with `pix_bary`;
- canonical.ply, test vectors for three FLAME poses, an orbit preview, and compare6.jpg (six input-set variants; vR is the exported one).

**Conversion by topology** (tools/face/uika_to_lam.py --avatar-npz):
- **The mapping is the identity.** The LAM rig's first 5,023 vertices are FLAME's own, in FLAME's order. Mapped with the identity, UIKA's surface points land within **1.49 mm p50 and 2.74 mm p90** of her LAM rig; both permutations of vertex_order.json are off by 11–12 cm.
- **Exact rig, no search.** Each Gaussian takes the rig (skin weights, the authors' 51 ARKit deltas) at its own triangle and barycentric point. There is no closest-point search, so no eyelid or lip ambiguity.
- **The frames** differ by a fixed translation, (0.000, 1.671, 0.041) m, the same for both LAM avatars.
- **The template** is her LAM rig (front.zip), the closer shape (1.5 mm against the sample's 3.1).
- **Output:** her_uika_lam.zip, 27.6 MB, sha256 50fdb3f6… in models.lock; the page's default avatar.

**Render** (assets/screens/uika_face_sheet.png): the expressions (smile, jaw open with the mouth interior, brows, blink, frown), the nod and the turns render cleanly, with hair intact and no specks.

| Measure | UIKA avatar | LAM avatar (front.zip) |
|---|---|---|
| frame rate | 60 fps | 60 fps |
| engine → drawn, p50 / p95 / p99 | 18.0 / 25.8 / 28.0 ms (with M6's 3 background processes running) | 10.2 / 17.6 / 18.2 ms |
| Chrome process tree, peak | 2.39 GB (total with the stack about 9.9 GB, cap 12) | 1.35 GB |
| read-back at 1.0: smile / inner brow / brow down / jaw / blink / pucker | 0.52 / 0.59 / **0.39** / 0.89 / 0.60 / 0.96 | 0.36 / 0.84 / 0.01 / 0.83 / 0.44 / 0.98 |
| read-back at 1.0: frown / eye wide / cheek squint | 0.06 / 0.03 / 0.00 | 0.04 / 0.04 / 0.00 |
| closed loop: LP 0.8 / JO 0.8 read | **0.49** / 0.78 | 0.33 / 0.80 |
| head yaw ±0.2, +0.4 / pitch ±0.2 read | +0.21, −0.17, +0.40 / +0.17, −0.21 | +0.18, −0.21, +0.32 / +0.20, −0.17 |

**Open:**
- the likeness metrics against REF (ArcFace CSIM, and PSNR, SSIM and LPIPS on held-out views), for both avatars;
- the operator's judgement that she clearly reads as an adult (D164);
- frowns, eye widening and cheek squint still barely register in the own-face reading.

## Likeness: identity similarity (CSIM) of both avatars to the references (2026-11-30T20:36:52Z)

**Method:**
- **Metric:** ArcFace cosine between a render and a reference, the CSIM of the avatar literature, with InsightFace buffalo_l as released.
- **Renders:** tools/face/render_views.py, the live page, neutral expression, yaws −45° to +45° (the rig's limit).
- **Scoring:** tools/face/likeness_csim.py. For each reference, the render whose own detected yaw is closest is used, so the sign convention is settled by measurement.

| REF view (its measured yaw) | LAM avatar (front.zip, one image) | UIKA avatar (her_uika_lam.zip, 25 images) |
|---|---|---|
| front (−1°) | **0.528** | 0.424 |
| three-quarter (−26°) | 0.310 | **0.473** |
| three-quarter (−34°) | 0.358 | **0.446** |
| look-back (−38°) | 0.234 | **0.323** |
| profile (+74°)* | 0.036 | **0.309** |
| profile (+76°)* | −0.100 | **0.253** |
| **mean, REF's 6 views** | 0.228 | **0.371** |
| **mean, the 25 selected references** | 0.284 | **0.348** |

\* Rendered at the rig's limit (detected 44–51°), about 25° short of the reference.

**Reading:**
- The LAM avatar matches only the front view, its own single input, and loses identity away from it.
- The UIKA avatar holds identity across angles.
- For scale: REF's front against views/front_neutral, two photos of the same person, scores 0.844 (the reference screening). A rendered avatar against photos scores lower for both avatars.

**Not done on the Mac:** PSNR, SSIM and LPIPS on held-out views. They need renders matched to each view's camera and expression (FLAME tracking on a GPU: training/face_uika run.sh, step 4).

## The operator's decision of 2026-12-01 "the face is built with UIKA": a UIKA-native renderer path (2026-11-30T20:45:58Z)

**The decision** (top of research/questions.md):
- Q50 is answered.
- The chosen input set is **REF's five cleaned views** (compare6 row 4).
- The avatar is moved to ~/affect-models/avatars/her_uika/ (done).
- **Build next:** a renderer path in the page for this avatar that is **bary-bound and FLAME-driven, not LAM's skin.glb format**, driven by RenderFrame through an ARKit-to-FLAME mapping. Verify it against testvectors.npz, then measure and post screenshots. Keep front.zip as the fallback.

**How this relates to D170.** D170, the previous tick, converted this same export into LAM's skin.glb format, animated by the LAM authors' ARKit rig. It is live and measured. It is not what this decision specifies (UIKA's own expression model), so it stays only as an interim alternative.

**Step 1, done.** tools/face/uika_anim.py re-implements UIKA's animation in numpy: x = xyz + expr_dirs·expr; J = J_rest + J_expr_dirs·expr; FLAME LBS over global, neck, jaw and the two eyes; + translation. **It matches UIKA's own animated positions in testvectors.npz to ≤ 2.7 µm** (p99 ≤ 1.1 µm, over 3 frames and 4,096 Gaussians each): float tolerance, given the float16 expression directions. tests/test_uika_anim.py checks it wherever the export is present.

**Next:**
1. **The ARKit-to-FLAME mapping.** Derived from the LAM authors' published ARKit template, fitted at the Gaussians' own surface points: each ARKit target's deltas against UIKA's expression directions, with the jaw and eye targets as joint rotations. It is stated and listed in INNATE.lock.
2. **The page renderer for this format.** The expression directions and skinning go into the GPU vertex stage, verified against the numpy reference.

## The ARKit-to-FLAME mapping, first fit (2026-11-30T20:57:22Z)

**Tool:** tools/face/arkit_to_flame.py fits each of the LAM authors' 51 ARKit targets to UIKA's own model:
- **Where:** at the 133,541 Gaussians' surface points, using the export's exact binding.
- **Fitted against:** UIKA's 100 per-Gaussian expression directions, plus jaw and eye rotations, linearised through UIKA's skinning weights.
- **Method:** least squares, with a ridge prior on the expression coefficients.
- **Output:** the mapping (52 × 109), stored beside the avatar outside git, because it derives from FLAME 2023.

**Fit quality** (relative residual, the share of each target's displacement UIKA's model cannot reproduce):

| group | median | range |
|---|---|---|
| jaw (open, forward, sideways, close) | 0.23 | 0.21–0.39 |
| mouth (22 targets) | 0.39 | 0.27–0.54 |
| cheek and nose | 0.47 | 0.34–0.64 |
| blink, squint, wide | 0.57 | 0.55–0.61 |
| brows | 0.57 | 0.54–0.70 |
| eye look | 0.63 | 0.55–0.79 |

jawOpen comes out as a 20.6° jaw rotation, stable across every prior strength.

**The prior is a free choice, and it matters:**

| ridge (× mean diagonal) | median residual | max coefficient, median target / worst target | jawOpen expression L2 |
|---|---|---|---|
| 1e-6 | 0.478 | 2.61 / 14.4 | 47.5 |
| 1e-4 | 0.537 | 1.39 / 10.0 | 32.5 |
| 1e-3 | 0.653 | 0.64 / 4.6 | 15.4 |
| 1e-2 | 0.798 | 0.26 / 1.9 | 4.9 |
| 3e-2 | 0.851 | 0.14 / 1.0 | 2.4 |

**Reading:** FLAME's 100 learned expressions cannot hold LAM's sculpted ARKit targets at full strength while staying in FLAME's usual range of coefficients (about ±3 standard deviations). The poorly held targets are the brows, eyelids and gaze, which are exactly the ones the own-face reader already found weak.

**No strength is chosen here.** Choosing one by eye would be a hand-set rule.

**First step next tick:** look for a published ARKit-to-FLAME mapping.
- **Lead:** B2F (arXiv 2511.13988) converts ARKit to FLAME with "the ARKit-to-FLAME transformation matrix released in [LZB24]". This is probably EMAGE / BEAT2 (Liu, Zhu, Becherini et al., CVPR 2024), going by the authors' initials.
- **If it is public and licensed for this use:** take it as published. It comes with its own expression range, from a published dataset.
- **If not:** keep this fit, with the prior fixed by a stated rule: the strength at which the largest coefficient stays within FLAME's ±3 standard deviations. The rule goes into INNATE.lock, and both fits are compared by the own-face reader once the native renderer runs.

## A published ARKit-to-FLAME mapping, checked (2026-11-30T21:07:59Z)

**What is published:**
- **Source:** EMAGE / BEAT2's "ARKit2FLAME" (PantoMatrix; huggingface.co/datasets/haiyangliu0/BEAT2_Tools; Apache-2.0, ungated). This is the "[LZB24]" that B2F cites.
- **mat_final.npy** (sha256 f055de09…): 51 ARKit weights → 100 FLAME expressions + 3 jaw-pose values.
- **ARkit_FLAME.zip** (sha256 28e79b50…): their 51 ARKit shapes on FLAME's 5,023-vertex mesh (OBJ only, no code).
- **Stored in** ~/affect-models/third_party/beat2_arkit_flame/, outside git.

**The matrix as released does not fit UIKA's basis:**
- **Test:** each row pushed through UIKA's own animation, against its ARKit shape (rows matched to shapes by the best one-to-one assignment, at 8,000 Gaussians).
- **Result:** median relative residual 1.31, worse than no movement.
- **Why:** the length is right (ratio 1.01) but the direction is wrong (cosine 0.18 median). The matrix's coefficients refer to another FLAME expression basis, very likely FLAME 2020 (BEAT2 is from December 2023). UIKA uses FLAME 2023.

**Their shapes as a second template.** tools/face/arkit_to_flame.py now reads either template. Fitted residuals, median over each group:

| template, ridge | all | jaw | mouth | brows | blink | gaze | max coefficient (worst target) |
|---|---|---|---|---|---|---|---|
| LAM, 1e-6 | 0.48 | 0.23 | 0.39 | 0.57 | 0.57 | 0.63 | 14.4 |
| BEAT2, 1e-6 | 0.44 | 0.24 | 0.36 | 0.57 | 0.57 | 0.75 | 9.8 |
| LAM, 1e-3 | 0.65 | 0.35 | 0.61 | 0.72 | 0.82 | 0.76 | 4.6 |
| BEAT2, 1e-3 | 0.64 | 0.36 | 0.55 | 0.72 | 0.82 | 0.88 | 3.5 |

**Reading:** two independent templates agree, so the limit is UIKA's FLAME 2023 expression space, not the mapping. It holds the jaw and mouth, but brows, eyelids and gaze only about half or less: FLAME's expression space barely models blinks.

**Next:** the choice of path goes to the operator as Q52. Until then, by its stated default, the native renderer is built with the option (c) residual switchable.

## The native path: the live renderer already has a FLAME mode (2026-11-30T21:16:57Z)

**What the renderer offers.** gaussian-splat-renderer-for-lam 0.0.9-alpha.1, the page's renderer, has a second path besides ARKit:
- **Switch:** `useFlame`.
- **Loader:** `loadFlameModel` reads skin.glb (per-Gaussian expression blendshapes as morph targets), lbs_weight_20k.json (5 FLAME joint weights per Gaussian), bone_tree.json (joint positions) and flame_params.json (expr, rotation, neck_pose, jaw_pose, eyes_pose).
- **GPU work:** the blendshapes are summed and the Gaussians skinned over the 5 FLAME joints. These are UIKA's own operations, with no closest-point search and no ARKit rig.

**What blocks it, as released:**
1. **The switch is unreachable:** it is a module-private `charactorConfig.useFlame`, hard-set to "false".
2. **The blendshape texture is too small:** a fixed 4096 × 2048 texels. 133,541 Gaussians × (targets + 1) must fit, so at most 61 targets.
3. **The joint-weight texture is too small:** a fixed 512 × 512 at 2 texels per Gaussian, so at most 131,072 Gaussians.
4. **Joints and pivots stay at rest:** joints are fixed at bone_tree's rest positions and the bind inverses at rest, so UIKA's joint shift with expression (J_expr_dirs) is missing.
5. **The smallest joint weight is dropped** (`> minWeight`). Measured against UIKA's test vectors: ≤ 2 µm, negligible. Kept as is.

**Design:**
- **Patched copy of the renderer (MIT),** under its own name. The diff and sha go into models.lock; the released file stays untouched. The patch sets:
  - the FLAME switch from a renderer option;
  - the blendshape texture height from the data (4096 × ⌈N·(k+1)/4096⌉);
  - the joint-weight texture from N.
- **Blendshapes:** 51, one per ARKit target, D_k = expr_dirs · M[k, :100]. This avoids 100 FLAME targets: 13.5 M texels, about 1 GB of load-time arrays in Chrome, against the 12 GB cap. Under Q52 (c), D_k also gets the template residual R_k. The same export, with a switch.
- **Joint matrices** come from the page's own code, not the renderer's skeleton: a JS port of tools/face/uika_anim.rigid_transforms.
  - **Inputs:** J = J_rest + J_expr_dirs · (M a); the jaw rotation Σ a_k M[k, 100:103]; the eyes, likewise, plus the engine's gaze; global and neck from the head pose, with the existing 0.2 / 0.3 / 0.5 split.
  - **Output:** written into the renderer's bone texture each frame.
  - This keeps the joint shift with expression and the exact FLAME pivots.
- **Verification:** the JS joint matrices, plus the shader's sum written out in JS on the same textures, against testvectors.npz for 4,096 Gaussians, using a 100-target export of just those Gaussians (it fits the texture).

**Next tick:** the exporter (tools/face/uika_to_flame_zip.py) and the patch.

## The native path: exporter, renderer patch, joint port verified (2026-11-30T21:29:19Z)

**tools/face/patch_lam_renderer.py:** a patched copy of the released renderer (released sha 7eb00f12…, patched 425b86e1…). Three exact replacements, each required to match once:
- the FLAME mode chosen by the caller;
- the joint-weight texture sized to N;
- the blendshape texture sized to N × (targets + 1).

**tools/face/uika_to_flame_zip.py:** exports the avatar in the renderer's FLAME-mode format, plus a drive sidecar for the page.
- **Blendshapes:** 51 ARKit-composed ones per Gaussian:
  - path (a): D_k = expr_dirs · M[k];
  - path (c), --residual: the template target, minus its linearised jaw and eye part.
- **The prior, by the stated rule:** the smallest ridge keeping every expression coefficient within ±3 SD. Found by bisection: ridge 3.35e-3, fit residual median 0.73.
- **Outputs:** her_uika_flame.zip (98.6 MB) and her_uika_flame_c.zip (100 MB), each with a .drive.json, under assets/uika_her/, outside git. Peak memory to build: 1.4 GB.

**web/uika_joints.js:** the page's port of UIKA's joint transforms. tests/test_uika_joints.py checks it through node:
- **Against the Python reference:** random poses, ≤ 1e-6.
- **The full chain against UIKA's own test vectors:** the port's joint matrices, plus the renderer's FLAME-mode sum (shader formula, including its smallest-weight drop), give **< 10 µm** on 3 frames × 4,096 Gaussians.

**Next:** the page's FLAME mode (server routes for the patched renderer and the drive sidecar, sidecar install), then fps, delay, memory, read-back and screenshots, for (a) and (c) against D170.

## The native path runs in the page; three defects before it can go live (2026-11-30T21:32:32Z)

**What is wired** (page FLAME mode):
- The server serves the patched renderer and the avatar's drive sidecar, both in models.lock.
- tools/install_avatar.py installs the sidecar with the zip.
- web/face_lam.js loads the patched renderer when a sidecar exists. It then replaces the renderer's per-frame FLAME update (a replay of flame_params.json) with the engine's frame: blendshape weights by ARKit name, and joint matrices from web/uika_joints.js, using the head turn split FLAME_HEAD_SPLIT (HEAD_SPLIT regrouped: root 0.5, neck 0.5).

**First run, path (a), her_uika_flame.zip** (assets/screens/uika_flame_a_sheet.png):
- Her face, the head turns and nods, jaw opening and smile all render through UIKA's own model.
- **As the fit predicted under the ±3 SD prior:** the blink and brow movements are barely visible, the jaw opening and smile muted.
- Chrome process tree, peak: 1.83 GB.

**Defects:**
1. **A greyish patch in the hair on her right side,** in every frame including neutral. D170 renders the same Gaussians cleanly in ARKit mode, so the cause is in the FLAME mode.
2. **WebGL errors:** "too many errors" in the patched renderer, plus 256 readback performance warnings. The errors themselves are not yet captured.
3. **The page's frame counter reads about 100 fps:** the FLAME update runs twice per drawn frame, so the counter double-counts. The real rate is not yet measured.
4. **At the most extreme pose** (turn −0.4 with chin up), the area under the jaw smears.

**Live default: D170 (her_uika_lam.zip)** until these are fixed and the native path is measured (read-back, delay) against it. avatar.txt reset; her_uika_flame.zip and her_uika_flame_c.zip stay installed.

## Native path measured: (a), (c) and D170 side by side (2026-11-30T21:43:11Z)

**Corrections to the previous entry:**
- **The "hair patch" was not a defect.** The FLAME mode's neutral frame matches D170's: mean difference 1.4 of 255 in that region, over 8 repeated renders and in the face check's own frame. The greyish strands are the hair's own texture, present in D170 too. Shrinking to the 300-pixel sheet made them look like a patch.
- **The WebGL errors are older than the patch.** The released renderer gives the same "too many errors" and 256 readback warnings in ARKit mode on D170, so they are the renderer's own and the same for every avatar. Not yet traced.
- **Frame counter fixed.** It now counts drawn frames in both modes (web/face_lam.js).
- **Loop check numbers re-measured.** tools/render_loop_check.py runs its own server, which reads the avatar at import. The numbers below were re-measured with AFFECT_AVATAR set in its own environment.

| | (a) UIKA only | (c) UIKA + template residual | D170 (LAM rig on UIKA's Gaussians) |
|---|---|---|---|
| frame rate (drawn) | 60 | 60 | 60 |
| engine → drawn, p50 / p95 / p99 ms | 18.0 / 25.8 / 28.3 | 18.3 / 26.1 / 27.8 | 17.4 / 26.1 / 27.7 |
| Chrome process tree, peak | 1.89 GB | 1.93 GB | 2.33 GB |
| read-back at 1.0: smile / jaw / inner brow / blink | 0.15 / 0.57 / 0.23 / 0.16 | 0.54 / 0.63 / 0.61 / 0.60 | 0.52 / 0.89 / 0.59 / 0.60 |
| read-back at 1.0: brow down / pucker | 0.21 / 0.61 | 0.37 / 0.97 | 0.39 / 0.96 |
| closed loop: LP 0.8 / JO 0.8 read | 0.13 / 0.48 | 0.51 / 0.59 | 0.49 / 0.78 |

**Reading** (assets/screens/uika_paths_compare.png):
- **(a)** is what UIKA's model can do on its own at FLAME's usual range: no visible blink, faint brows, little mouth opening.
- **(c)** equals D170 on smile, brows, blink and pucker, through UIKA's own model.
- **The jaw opens less in (c):** 0.63 against 0.89 read-back, and the mouth stays nearly closed at 0.4. Two known contributors:
  - in ARKit mode the renderer applies the LAM authors' per-avatar motion config (jaw ×1.2, mouth targets ×1.3); the FLAME mode applies none;
  - UIKA's jaw opening is a rotation of the jaw joint (20.6° per unit) with UIKA's own skinning weights, where LAM's is a sculpted shape.
- **Live default stays D170** until Q52 is answered. The numbers are added to Q52.

## Path (c) reduces to path (b); the mouth band explained (2026-11-30T21:53:22Z)

**Clean experiment** (tools/face/render_views.py now takes --bs and --query, and captures in the same session that sets the frame), jawOpen 0.8:
- **(c) with the jaw rotation zeroed** (?nojawrot, diagnosis only): the mouth closes smoothly. That is the template minus its rotation part, as built.
- **Full (c):** the jaw rotates and the chin drops, but a pale band smears across the open mouth.
- **D170:** a clean, dark mouth interior.

**Retraction:** the previous run's "full (c) looks the same as with the rotation zeroed" came from a stale screenshot. That face check had timed out, and its pose file was from an earlier run.

**Why (c) is (b):** by construction, the template residual makes each target's total linear motion equal to the template's, whatever UIKA's expression model carries. The difference left is the jaw and eye rotation, applied through UIKA's skinning weights.

**CPU emulation of the FLAME shader on the installed (c) zip**, against D170 at jawOpen 0.8:
- where the template moves the mouth (16,283 Gaussians): within 2.6 mm at the median;
- elsewhere, up to 54 mm, at Gaussians UIKA weights to the jaw but the template keeps still. The rotated residual cancels only to first order there, and those Gaussians smear across the mouth.

**Q52 corrected:** the real choice is (a), UIKA's own expression model, or (b), the template (D170). Recommendation now (b).

**Renderer patch 4** (getBoneMatrix samples at texel centres) is kept as a sampling correction. It was not shown to change any image.

## The renderer's "too many errors" traced: no WebGL error is ever raised (2026-11-30T22:07:00Z)

**Method:** a diagnosis-only wrapper (web/face_lam.js, `?glerr`) calls getError after every WebGL2 call the page makes and records the first errors, with the call and its stack. It is read back by tools/face_check.py and tools/face/render_views.py.

**Result:** over a full face check (load, 3 s live, every pose, the read-back), on the live avatar D170, **getError returned no error after any call.** Chrome still printed its "too many errors" line, attributed to a call made through the wrapper.

**Reading:**
- That line is Chrome's cap on WebGL console messages. The cap counts warnings, which never set an error state.
- The rendering does not run in a WebGL error state. There is no functional defect to fix.
- The 256 "READ-usage buffer" lines are performance warnings about the GPU sort's readback buffer, not errors.
- Closed as no defect. `?glerr` stays as a diagnosis tool.

## The long-hair GPU job, packaged (Q53 option b, by its default; 2026-11-30T22:26:34Z)

**Method:** LHM++ (Qiu et al.; github.com/aigc3d/LHM-plusplus @ 906b5d9f, Apache-2.0).
- **Model:** LHMPP-700M-PixelShuffle, the release's default. It is one of the two models whose Gaussians the release exports as a standard 3DGS .ply (scripts/inference/to_gs_ply.py). Weights: ModelScope Damo_XR_Lab/LHMPP-700M-PixelShuffle, 5.2 GB, Apache-2.0 (not yet on Hugging Face).
- **Prior bundle:** Damo_XR_Lab/LHMPP-Prior, 7.7 GB. It redistributes MPI's SMPL-X, SMPL and FLAME, which keep their non-commercial research licences. It also holds a flame_arkit_bs.npy, worth a look for Q52.

**Package:**
- **Scripts:** training/face_lhm/ (README, setup.sh, run.sh); inputs packed by tools/face/pack_lhm_job.sh.
- **Upload file:** assets/face_lhm_upload.tar.gz, 1.4 MB: REF's five cleaned full views and the scripts, nothing else.
- **setup.sh:** the README's install, in its order, at the pinned commit; 35–50 min, 12.9 GB of weights.
- **run.sh:** one command, about 2 min, run.log, ALL_DONE. It writes her canonical T-pose Gaussians (and a posed check) as her_lhm.tar.gz.

**GPU:** one Ampere or Hopper GPU with ≥ 16 GB. The release states 8 GB for 8 views.

**Not yet run anywhere.** The install lines follow the release's README, so the first run may need fixes, as LAM's did.

**On the Mac afterwards** (next): tools/face/lhm_layer.py.
1. Align LHM++'s head to UIKA's Gaussians: similarity fit on the head region.
2. Keep what lies below UIKA's coverage: hair below the shoulders, shoulders, top of the T-shirt.
3. Attach it to UIKA's root joint and add it to the avatar.
4. Measure fps, memory, and the likeness, as published, for REF's views.

## Correction: the published ARKit templates are one template (2026-11-30T22:35:20Z)

**What was checked:** LHM++'s prior bundle holds human_model_files/flame_assets/flame_arkit_bs.npy (ModelScope Damo_XR_Lab/LHMPP-Prior, sha256 33f4b588…, stored in ~/affect-models/third_party/, outside git). It is 52 ARKit vertex-delta shapes on FLAME's 5,023 vertices.
- **Against the LAM template (front.zip's first 5,023 rig vertices):** matched cosine median 1.000, the same ARKit order, length ratio 1.00.
- **Against BEAT2's ARkit_FLAME OBJ shapes:** matched cosine median 1.000.
- The minimum per-target cosines (0.33 and 0.13) are a few targets that differ, not the bulk.

**Correction:** the entry "A published ARKit-to-FLAME mapping, checked" called the LAM and BEAT2 templates "two independent templates" whose agreement located the limit in UIKA's model. They are the same set of shapes, so their agreement adds nothing.

**What stands:** the fit residuals themselves. FLAME 2023's expression space holds that template's jaw and mouth, but blinks, brows and gaze only about halfway or less.

Q52 carries the correction.

## The Mac half of the long-hair path, ready before the GPU result (2026-11-30T22:57:13Z)

**tools/face/lhm_layer.py** takes LHM++'s canonical T-pose 3DGS .ply and the live avatar zip, and:
1. **Aligns:** a coarse start from LHM++'s top region, then a trimmed similarity ICP (Umeyama) onto the avatar's Gaussians.
2. **Keeps** only what the avatar lacks: LHM++'s Gaussians farther than 10 mm from every avatar Gaussian, and below the avatar's eye line, so never a second face.
3. **Appends** them to the zip on their own vertices: no expression motion, skinned like the nearest avatar Gaussian, colours converted from spherical-harmonic coefficients to the renderer's RGB.

**Tests:** tests/test_lhm_layer.py checks that Umeyama recovers a known similarity exactly, and that on synthetic clouds the alignment lands within 1 cm and keeps more than 80 % of the extra part and under 5 % of the duplicates.

**End to end on her real avatar, with a synthetic LHM++ result** (her own Gaussians plus a 15-cm hair curtain made from her lowest side hair, in a frame scaled by 1/0.9 and shifted by 1.2 m):
- **Alignment:** 1.42 mm trimmed residual, 0.6° rotation, scale 0.884 against the true 0.9. That is 2 % short, most likely because the curtain sits inside the fitted region.
- **Kept:** 63,759 of the curtain's 74,355; the rest lay within 10 mm of her hair.
- **Render:** the layer renders and turns with her.

**Not a likeness result:** the curtain is a test pattern. The real hair comes from the GPU job.

**To check when the real result arrives:**
- the scale against REF's measured proportions;
- the camera framing (FRAME_DIST): framed on her head, long hair falls mostly out of view;
- the seam where her UIKA hair ends.

## Her face from a video (D173): stage 1, the frame filter (2026-12-01T07:02:34Z)

**tools/face/video_filter.py** scores each frame of the operator's clip with ArcFace (InsightFace buffalo_l, as released) against REF's six cleaned views, and keeps the spans that stay the same person.

**The same-person threshold is derived, not chosen.** τ = 0.56: the lowest best-over-REF cosine among the 25 reference images the operator accepted (D167). A kept frame is therefore at least as close to REF as every reference he has already accepted.
- For scale: REF's own views score 0.42–0.73 against each other.
- The report always shows 0.44, 0.50 and 0.62 beside it.

**Spans:** runs of same-person frames, gaps up to 0.2 s bridged, at least 1 s long. Dropped frames are never repaired. Output: report.json (per-frame scores, yaw, the spans, the sensitivity) and the kept frames as PNG, the tracker's input.

**Checked on a synthetic clip** (170 frames at 25 fps):
- **The clip:** her references for frames 0–49; another identity (LAM's released sample avatar, rendered) for 50–89; a blank for 90–119; her again for 120–169.
- **Result:** spans 0–49 and 120–169, exactly. The other identity and the blank are rejected, identically at every τ from 0.44 to 0.62.
- **Tests:** tests/test_video_filter.py.

**Next:** the choice of tracker and training method by published metrics (a research pass is under way), then the GPU package.

## Her video avatar: the method, by published metrics (D174; 2026-12-01T07:07:30Z)

**FATE** (zjwfufu/FateAvatar, MIT).

**Benchmarks:**
- **NeRSemble mono-FLAME-avatar benchmark, v1:**
  - unseen viewpoints: FATE 19.107 / 0.820 / 0.220, CSIM 0.770; FlashAvatar 16.300 / 0.731 / 0.386, CSIM 0.304;
  - train viewpoints: FATE 23.741 / 0.853 / 0.135, CSIM 0.899;
  - GaussianAvatars is not listed;
  - above FATE: RGBAvatar (an MLP maps parameters to blendshape weights) and CAP4D (19.767 / 0.821 / 0.185 / 0.793).
- **FATE paper Table 1** (overall): FATE 28.37 / 0.9439 / 0.0586, FlashAvatar 27.41 / 0.9322 / 0.0603, GaussianAvatars 26.20 / 0.9343 / 0.0804. FATE leads on every dataset in PSNR.

**Renderer fit:**
- **FATE:** Gaussians are barycentric on FLAME triangles with a learned normal offset, learned expression blendshapes (delta_shapedirs, linear), pose correctives and delta_vertex. No network at inference. The rotation follows the triangle frame and the scale the face's scale ratio.
- **FlashAvatar:** an MLP every frame (6 × 256).
- **GaussianAvatars:** triangle frames with rotation and scale per frame, nonlinear in expression.

**The conversion to the page:**
- **Each Gaussian's expression direction:** the barycentric mix of its triangle's vertices' FLAME shapedirs plus FATE's learned delta_shapedirs. This is exact.
- **The binding:** the export's triangle and barycentric point, which gives pix_to_v_idx and pix_bary as in the UIKA export. FATE uses FLAME 2020, the same 5,023 vertices in FLAME's order, so the D170 topology converter applies directly.
- **Approximated, and reported against FATE's own renders:** the normal offset's turning, the pose correctives, and the frozen rotation and scale.

**The pipeline, for the package:**
1. the frame filter (tools/face/video_filter.py);
2. INSTA preprocessing (MICA identity, then metrical-tracker), as released;
3. FATE's train_mono_avatar;
4. train_generate_pseudo with SphereHead (Q55; one flag);
5. train_full_avatar;
6. an export to avatar.npz with test vectors, as for UIKA.

**Stated costs:** FATE about 1.0 h on INSTA on one A6000; completion about 15 min. Its repository is tested on RTX 3090/3080/V100, so ≥ 24 GB will do, and an A40 (48 GB) is fine.

## Her video-avatar GPU job, packaged (D173/D174; 2026-12-01T07:35:54Z)

**training/face_fate/:** README, setup.sh, run.sh and fate_export.py. tools/face/pack_fate_job.sh packs them with the frame filter and REF's six cleaned views into assets/face_fate_upload.tar.gz (1.6 MB). The operator adds his clip as inputs/video.mp4.

**Pinned commits:** MICA af22e7a, metrical-tracker c2a5172, INSTA 3982701, FATE d6fefa7. Each runs in the conda environment its repository ships.

**Guards for what the code reading found:**
- FATE's environment pins no CUDA build, so torch 1.12.1 is pinned to cu116, with nvcc 11.6 and gcc 11 in the environment.
- diff-gaussian-rasterization's missing `#include <cstdint>` is added.
- metrical-tracker's install.sh has a bare "username and password input" line, so its steps are run directly, non-interactively.
- INSTA's generate.sh hard-codes /home/$USER/miniconda3, so it is pointed at the machine's conda.
- FATE's transforms patch is applied as its maintainer gave it (issue #4): params = exp, shape, eyes, jaw, eyelids.
- FATE reads RGBA images only; INSTA's postprocess writes them.
- The test frames are 10 % (≥ 10), not the default 350.
- The tracker's frames are renumbered 00000..N-1 from the longest same-person span.

**The export** (fate_export.py) re-implements FATE's Gaussian position from the checkpoint's own tensors (flame + delta_* blendshapes, the triangle binding and the normal offset; FATE's eye order) and writes the UIKA export's keys:
- the expression directions by central differences: exact for the barycentric part, linear for the normal offset;
- test vectors from FATE's full nonlinear formula on 3 tracked frames.

The Mac's check against them (tools/face/uika_anim.py) then measures what the page's format leaves out: FATE's pose correctives, the normal offset's nonlinearity, and the per-frame rotation and scale.

**Tests on this Mac:** tests/test_fate_export.py, on a synthetic FLAME:
- skinning returns the template when there is no pose;
- the expression directions equal the barycentric shapedirs exactly when the offset is zero;
- the jaw moves only the jaw-weighted vertices.

**Not run anywhere.** The first GPU run may need fixes, as LAM's did.

**Expected:** setup 60–90 min. Run 2–3.5 h: tracker 20–60 min; FATE about 1 h, plus completion. One GPU with ≥ 24 GB.


**Removed (2026-12-02T03:20:14Z, D188):** the LHM long-hair job (training/face_lhm/, tools/face/pack_lhm_job.sh, tools/face/lhm_layer.py and its test). The operator kept FATE's own hair (Q53 (a)); the job was built from the old references, which are no longer used. The notes above are kept as history; the files are in git history.
