# Affect: questions for the operator

Decisions that are yours (visual identity, data leaving this Mac, new paid services, changes to existing Ailurini behavior). Work that these block is not built; work they do not block continues.

## ~~Q62~~ (answered 2026-12-02T03:14:46Z: (d), FLAME mode with her own mapping; D187). Her FATE face: which expression route goes live? (updated 2026-12-02 with (d), her own mapping)

**Your check first: the weak smile was the mapping, not the training.**
- **The test:** her avatar was driven directly with the tracker's FLAME expression from two frames of her video, a full smile (frame 995) and a laugh (frame 592).
- **The result:** she smiles and laughs with her teeth showing. FATE learned her smile; the template-fitted ARKit-to-FLAME mapping does not reach it.

**(d) is new: her own mapping.** It is fitted on her 1,215 frames where MediaPipe found a face:
- input: the 52 blendshapes MediaPipe reads from each frame, with the page's own model file;
- target: the tracker's FLAME expression, jaw and eyes for the same frame.

On the held-out fifth of frames its error is 0.055, against 0.190 for predicting her average face. The fit keeps every FLAME coefficient within ±3, the same rule as the template fit. All four builds have the same identity (CSIM equal within 0.01 at every yaw).

The page's own readback (MediaPipe on the canvas), each target asked at full strength:

| | (a) FLAME mode, template mapping (installed now) | (b) topology mode (as D170) | (c) FLAME mode plus template residual | **(d) FLAME mode, her own mapping** |
|---|---|---|---|---|
| smile at 1.0 | 0.004 | 0.13 | 0.13 | **0.47** |
| jaw open | 0.49 | 0.71 | 0.53 | **0.74** |
| brows up / down | 0.03 / — | 0.26 / 0.47 | 0.25 / 0.45 | **0.34 / 0.56** |
| blink | 0.13 | 0.27 | 0.27 | **0.48** |
| speaking mouth | clean | **torn** | clean | clean |
| jaw fully open | dark inside | torn | torn at the corners, dark inside | dark inside, no tearing |
| Chrome peak | 2.53 GB | 1.87 GB | 2.52 GB | 2.50 GB |

**What (d) does less well:**
- **Cross-talk:** blink and brows-up also move her mouth a little, because in her video those came together with other expressions.
- **Mouth interior:** with the jaw fully open, the inside of the mouth is dark and rough. It is the same in (a) and (c), so it is FATE's own mouth, not the mapping. Speech rarely opens the jaw that far.

**Options:**
- **(a)** Keep as is: clean mouth, almost no smile, brows or blink.
- **(b)** Topology mode: the widest range of the old three, but her open mouth tears.
- **(c)** FLAME plus the template's residual: the "hybrid" Q52 declined; smile 0.13.
- **(d) Recommended:** FLAME mode only, with her own mapping. It has the widest range of all four, a clean mouth, and no template hybrid. Its one cost is the cross-talk above. It leaves the stack at about 11.6 GB of 12.

Each is one command: tools/install_avatar.py with her_fate_flame.zip, her_fate_lam.zip, her_fate_flame_c.zip or her_fate_flame_d.zip.

## ~~Q61~~ (answered 2026-12-01T15:42:45Z: 1 remove, 2 remove, 3 remove, 4 keep, 5 remove after her FATE face is measured, 6 keep; D185). Disk clean-up, the items left to your call: keep or remove each? (2026-12-01T15:38:41Z)

Group A of the clean-up is done. These six were not clearly covered by your instruction. Answer each with keep or remove.

| # | Item | Size | What it is | Recommendation |
|---|---|---|---|---|
| 1 | ~/affect-models/voice/out | 81 MB | the voice session's candidate audio; the listening page plays its samples from here | **remove** once you no longer need to listen to the candidates (Ming is chosen) |
| 2 | ~/.cache/huggingface/hub: Qwen2.5-1.5B-Instruct and faster-whisper-large-v3-turbo | 2.9 GB + 1.5 GB | dated 13 November, before this work; not the voice session's; nothing in the repository uses them except tools/voice/metrics.py, whose scoring is finished | **remove**, unless another project of yours uses them |
| 3 | ~/.cache/torch/hub: checkpoints/model.pt and torchaudio's hdemucs | 1.26 GB + 0.32 GB | dated 13 November, origin unknown; not the voice session's | **ask yourself first:** if you do not recognise them, remove |
| 4 | ~/affect-models/fitted | 136 MB | the stopped engine's fitted parameters (word trigram, gates, readers) | **keep** while the engine's code is kept (D177); refitting would need the Seamless data again |
| 5 | ~/affect-models/runtime/face/webrender | 128 MB | a copy of LAM's demo repository; tools/face_check.py reads one demo file from it; not the live renderer | **keep** until her FATE face is measured; then remove |
| 6 | ~/.cache/hyperframes and ~/.cache/node | 194 MB + 53 MB | probably other projects | **keep** (not this project's) |

## ~~Q63~~ (answered 2026-12-02T08:23:17Z: the 2D talking head is the target, on the home desktop (RTX PRO 4000 Blackwell); no cloud GPU; FATE stays live on the Mac until then; D189). Her face: keep her FATE 3D head, or move to a 2D neural talking head on a cloud GPU? (2026-12-02T06:10:44Z)

**The comparison by eye:** open `assets/screens/face2d/compare/index.html` (local, git-ignored) and press "Play all".
- **What it shows:** each row is one clip, with her live FATE face beside each candidate, all from the same controls.
- **The clips:** neutral → full smile → back; two blinks; brows up then down; jaw open; a slow head turn of ±25°; and 10 s of Ming af_bella speech, whose sound plays from the first video.
- **The same rows as single videos:** `compare/<clip>.mp4`.

**What was run:** each candidate with its own code, weights and settings, from front.png, on this M1 Pro (16 GB).

| | Speed (fps, 512 px; 25 needed) | First frame | Peak memory | Identity (CSIM to front.png, mean over clips) | Lip sync (Sync-C ↑ / Sync-D ↓) | Disk |
|---|---|---|---|---|---|---|
| **Her FATE face (live now)** | 60 on the page | — | Chrome 2.5 GB | 0.61 | 4.38 / 10.08 | — |
| **LivePortrait** (its Apple Silicon path) | 0.9 | 7.4 s | 5.3 GB | 0.94 | 1.27 / 13.04 | 1.8 GB |
| **LivePortrait-MLX** (FasterLivePortrait's MLX port) | 2.3; its fastest "ultra" mode 4.7, but its slowest frames still take 0.44 s | 2.1 s | 5.6 GB | 0.89 | 1.61 / 12.73 | 2.8 GB |
| **Ditto** (PyTorch; its streaming mode) | 0.76 | 10.2 s | 5.8–6.1 GB | 0.93 | 6.24 / 8.60 offline; 5.61 / 9.21 streaming | 3.3 GB |
| **MuseTalk 1.5** | did not run: 17.8 GB at its published batch 20 (swapping); 11.6 GB before the first frame at batch 4 | — | — | — | — | 5.7 GB |

**What the numbers say:**
- **Look:** all three 2D methods look like her real photo. Hair, skin, the white shirt and the teeth are all intact, with none of FATE's cut-off hair, smears or dark patches. Their identity scores (0.89–0.94) are far above FATE's (0.61).
- **Speed:** none runs near real time on this Mac. The best clean figure is 2.3 fps, a tenth of what is needed. The reason is compute: LivePortrait needs about 15 ms per frame on an RTX 4090 (its own speed table), and this Mac's GPU is roughly 15× slower.
- **Memory:** none fits beside the live stack under the 12-GB cap. Without the FATE page the stack uses about 9.2 GB, leaving 2.8 GB; each candidate needs 5.3–6.1 GB.
- **Lip sync** (SyncNet, the reference implementation, as the lip-sync papers report it; on the 10-s Ming clip):
  - **Ditto is best (Sync-C 6.2):** it takes its mouth from the voice audio itself.
  - **Her FATE face is next (4.4),** with the engine's full learned mouth.
  - **LivePortrait and its MLX port barely sync (1.3–1.6).** They are driven by my mapping of the engine's mouth onto LivePortrait's controls, which carries only the jaw opening and pucker, not the lip shapes. This low score measures that mapping, not the renderer. A fuller mapping, or an audio-to-motion model such as JoyVASA (which FasterLivePortrait supports), would be needed.
  - **For scale:** real talking-face video typically scores about 7–8.

**How the engine would drive them:**

| | Drive from the engine | Controls exposed |
|---|---|---|
| **LivePortrait and its MLX port** | The ARKit-52 stream maps onto its published edits:<br>• smile and eyebrow sliders;<br>• its eye- and lip-retargeting networks for blink and jaw;<br>• pouting;<br>• gaze;<br>• head pitch, yaw and roll directly. | All listed in the cell on the left. It takes no audio itself: the mouth comes from the engine's learned mouth (ARKit), as in these clips. |
| **Ditto** | Its mouth comes from the voice audio itself. | • head-pose offsets;<br>• expression keypoint offsets (the same space as LivePortrait);<br>• an "emo" input that is an 8-way emotion category. Under the brief's principles that input would stay fixed at its default. |
| **MuseTalk** | The voice audio. | None: lips only, over a looping base video. |

**Licences** (details and URLs in research/face2d/sources.md):
- **LivePortrait:** code and weights MIT. Its bundled InsightFace detector models are non-commercial research only.
- **The MLX port:** MIT; it uses OpenCV plus its own landmark model, not InsightFace.
- **Ditto:** code and weights Apache-2.0. It also bundles the InsightFace detectors (non-commercial) and a HuBERT ONNX model of unstated origin.
- **MuseTalk:** code and weights MIT, but trained on HDTF, whose owner must be asked about commercial use. Two of its helper models (face parsing, S3FD) state no licence.

**What real time would need: one cloud GPU, as the commercial products use, streaming video to the page over WebRTC.**
- **Published speeds:**
  - LivePortrait: about 60 fps on an RTX 4090;
  - FasterLivePortrait (TensorRT): 30+ fps on an RTX 3090;
  - MuseTalk: 30+ fps on a V100;
  - Ditto: real-time online mode with TensorRT on Ampere GPUs.
- **Prices:**
  - RunPod: RTX 4090 $0.89/h ($0.34/h on community cloud), L4 $0.69/h.
  - Modal: L4 $0.74/h, A10 $0.99/h.
- **What would leave the Mac:** the engine's expression stream (and, for Ditto or MuseTalk, the agent's synthesised voice) and her reference image. None of your own data would leave. It is still a paid service with data leaving the Mac, so it is your decision.
- **Nothing has been started or spent.**

**Options:**
- **(a) Keep her FATE face live.** It runs locally at 60 fps, with its known flaws.
- **(b) Recommended: Ditto on one cloud GPU,** using its published streaming path (TensorRT online config for Ampere-or-newer GPUs).
  - Its mouth comes from the agent's voice audio: the best lip sync measured here (Sync-C 6.2), with identity 0.93.
  - Its renderer is LivePortrait's, so the engine's smile, brows, gaze and head pose go in as keypoint offsets, as in these clips. Its "emo" category input stays fixed at the default. It adds natural blinks and small head motion of its own.
  - **GPU and cost:** its authors tested on an A100; an RTX 4090 or A40 should also work (TensorRT on Ampere or newer). That is $0.34–0.89 an hour on RunPod for a 4090, or $2.09 for an A100.
  - **First step, with your yes:** one short paid test, about an hour on one GPU and a few dollars at most, measuring real fps and the delay to the page over WebRTC. FATE stays live until then.
- **(c) LivePortrait on one cloud GPU,** driven only by the engine's ARKit stream. It has the best identity (0.94) and the most direct control, but weak lip sync with the engine's mouth (1.3) unless an audio-to-motion model is added.
- **(d) Wait** for a faster Apple Silicon method. None exists today: the successors (SoulX-FlashHead, IMTalker, PersonaLive) are CUDA-only.

## Operator decision, 2026-12-02 (from chat; recorded 2026-12-02T04:05:22Z): the face may move to a 2D neural talking head; evaluate the open ones (Q63 to follow)

**Why:** her FATE Gaussian head looks wrong live:
- her hair is cut off in straight edges and blurred;
- there is a skin-coloured smear beside her neck and a dark patch under her chin;
- the canvas is small and soft.

These limits come from rebuilding a 3D head from one 54-s video. The face is engineering, not research, so it follows what the commercial real-time avatars do (HeyGen LiveAvatar, Tavus, Anam, Synthesia, D-ID): a neural network generates photoreal 2D frames from footage of the real person.

**What to evaluate,** on this Mac, with the assets already here (front.png, frame 22; avatar_54s_reference.mp4 and video_stabilized.mp4; her smile at frame 995 and laugh at frame 592; the old REF stays ignored):
- **LivePortrait,** with its Apple Silicon path, and the real-time variants its README lists;
- **Ditto** (PyTorch);
- **MuseTalk 1.5,** over a calm stretch of her video;
- **a maintained successor,** or a clearly better open real-time method, if there is one.

Each is used as published, in its own environment under ~/affect-models.

**What to report for each:**
- the disk it takes;
- clips to assets/screens/: neutral → smile → back; blink; brows; jaw; 10 s of Ming af_bella speech; a slow head turn;
- one side-by-side with her FATE face doing the same;
- speed: fps at native size, first-frame latency and peak memory, and whether it fits the 12-GB stack without the FATE page;
- quality: ArcFace CSIM to front.png, and SyncNet Sync-C / Sync-D for speech;
- drive: whether it takes the ARKit-52 stream and the voice audio, and which controls it exposes;
- licences: of the code and of every weight it downloads.

**If none runs near real time:** say what each needs (e.g. one cloud GPU with WebRTC) and its likely hourly cost. Do not spend; ask first.

**Constraints:** her FATE face stays live and installed until the operator chooses, and nothing of it is removed before he answers Q63.

## Operator decision, 2026-12-02 (from chat; recorded 2026-12-01T15:08:02Z): turn timing uses the published models as they are

- "Turn timing: use the published open models as they are (MaAI/VAP weights, the backchannel detector). No fine-tune. Q60 is closed; keep the MaAI job package but do not run it."
- "The double-talk run: skipped. The parts are published, tested models; problems will show in real use. Remove it from the open items."

(Recorded as D183.)

## Operator decisions, 2026-12-02 (from chat; recorded 2026-12-01T15:04:37Z)

- **Q51:** stop the Kyutai lag measurement; the analysis it served is dropped. Keep the numbers already recorded.
- **Q59: (c).** Remove research/data/seamless (the old engine's features); the voice session has already cleared its caches.
- **Q60 and the MaAI timing job:** on hold until the mechanism is chosen, since the core may take over turn timing. Keep the package; do not run it.
- **FATE:** Claude in chat is already running it on RunPod.
- **The data session's two failing guard tests:** fix them if they are in shared code, or say what to send that session.
- **Browser tests:** run them in a background or headless window where possible, so they don't take the foreground.

(Recorded as D182.)

## ~~Q56 and Q57~~ (superseded 2026-12-01T07:56:25Z: the operator's decision of about 07:30Z made IS-9 no longer the design, and the search session marks Q-IS1 and Q-IS2 superseded; research/mechanism/problem-internal-state-v2.md). Kept as history. The internal state (IS-9) waited only on these two answers (relayed from the search session's Q-IS1 and Q-IS2, reports 16–18; 2026-12-01T07:26:52Z)

The search session has handed off the agent's internal state: four satiable needs (rest, safety, novelty, and a bond with you), specified under your new Principle 6 (D172), in research/mechanism/to-test/internal-state.md. It is marked "do not build until you answer".

**Q56 (= Q-IS1). How strongly should the agent's needs move what it does?**
- **(a) Needs mostly colour expression,** the search session's current recommendation (report 17). The state shapes the face, voice and timing through its learned readouts and reflexes. Choices of words and acts stay with Claude and habit. The bond need would rarely make it *do* anything to seek you.
- **(b) Needs drive choice, capped at 2 nats** (about 7:1 between two otherwise-equal options), through a learned 10-minute value. The search session first recommended this, then withdrew it: in a richer test world the learned value pointed the wrong way in the states the agent visits most, favouring pushing your engagement up. It would be a later experiment, after a closed-loop sign check.
- **(c) Stronger:** a higher cap (4 nats, about 55:1). More visibly need-driven, with more room for flattery drift.

**Q57 (= Q-IS2). A sad but engaged partner.** The agent reads your face through its own avatar's face, and today it reads back only a mouth smile reliably: cheek raise, frowns and eye widening barely register (research/build/face-avatar.md, the read-back tables). So the bond need's face channel is a mouth-smile read, and a sad but engaged you is read through gaze and words.
- **(a) Accept it for now,** recommended by the search session. Living check L1 measures it, and if L1 fails, the face work comes first.
- **(b) Widen what the avatar's face can show and read back** (cheek raise, frown, eye widening) before the internal state is built.

**The build's note on Q57:** the video-trained avatar (D173/D174) is the face work that bears on this. FATE learns her own expression blendshapes from the video, so cheek raise and frowns may read back better than with the template rig. That will be measured when it exists, with the same read-back. Choosing (a) now does not block that.

## ~~Q60~~ (closed 2026-12-01T15:08:02Z: no fine-tune; turn timing uses the published models as they are, D183). The timing model's fine-tune (D181 step 4): how should the full Open Yap 1K corpus be obtained? (2026-12-01T13:51:32Z)

**Background:**
- **The sample** (8.9 h, 16 conversations, CC BY 4.0) is public on Hugging Face, and the job uses it as the evaluation set, as you said.
- **The full 1,000 h** is available only on request (theagenticdatacompany.com/open-yap-1k), under the Open Yap 1K Data Use Agreement v1:
  - training and commercial models allowed;
  - no redistribution;
  - no single-speaker voice cloning.
- **Leakage guard:** the job excludes the sample's 16 conversations and its 8 speakers from training, so the evaluation stays clean.

**Options:**
- **(a) You request the full corpus and accept the agreement yourself.** The job then reads it from a path or link set on the GPU machine (OPENYAP_FULL=...), and trains on Seamless train plus Open Yap. Recommended.
- **(b) Seamless train only for now.** The job runs without the full corpus, and Open Yap joins in a second run later. The weights then carry Seamless's non-commercial terms.
- **(c) Also otoSpeech-full-duplex-280h** (CC BY 4.0, gated on Hugging Face: your login on the GPU machine).

The package is built so that (b) runs as-is, and (a) or (c) only add data.

## Q59. The disk is 5 GB below the 26-GB floor, and it is the voice session's folder. What should give? (2026-12-01T12:30:31Z)

**Now:** 21 GB free, against the 26-GB floor.
- **~/affect-models/voice:** 20 GB and growing while it runs: hf 7.2 GB, uv-cache 3.5 GB, src 3.3 GB, vui-cache 2.8 GB, envs 2.8 GB.
- **~/.cache/huggingface:** 5.3 GB, probably also the voice session's.
- **This session holds:** assets/ 1.6 GB (the ready FATE job, 0.7 GB, and her video) and research/data/ 6.5 GB (the Seamless features of the stopped old engine).
- **Nothing of this session's is writing.** It leaves the voice folder alone, as you instructed.

**Options:**
- **(a) The voice session clears its caches** (uv-cache, vui-cache: 6.3 GB) and the weights of candidates already measured. Recommended.
- **(b) Remove research/data/seamless** (6.5 GB): the old engine's Seamless features. That engine is stopped and will be replaced, but this is the dataset it was fitted on.
- **(c) Both.**
- **(d) Lower the floor for now.**

## Operator decision, 2026-12-01 (from chat; recorded 2026-12-01T13:40:51Z): adopt the engineering survey's recommendations now

"Adopt the engineering survey's recommendations now (research/pipelines/README.md and its adopt-*.md notes). They are plumbing, independent of the mechanism search. Follow each adoption note's file-level steps and verify each change on this Mac before the next."

**Order:**
1. **Live audio chain** (adopt-live-audio-chain.md, adopt-renderer-aec.md; B1, B2, B4):
   - measure the Mac's echo;
   - add livekit AEC3 with her output PCM as the reference;
   - switch MaAI to its 2-channel models after AEC;
   - gate barge-in on Kyutai STT words from the AEC output, with the BSD backchannel detector as a fast first signal confirmed by Kyutai.

   Measure false barge-ins and latency with her voice playing.
2. **Renderer** (B6): pin LAM_WebRender with its source map archived, and record the open fallback renderer in models.lock.
3. **Learned mouth** (adopt-audio-face.md, B5): blend callable-lipsync's mouth and jaw channels with the viseme track at the insertion point the note names (engine/voice/live.py, integration/ailurini/serve.py). These files belong to the voice and Ailurini sessions: write the change as a patch with its test, and say what to send them, unless they are idle.
4. **Timing model** (adopt-maai-timing.md, A2): prepare a GPU job package that fine-tunes MaAI's MIT vap_en_kyoto weights on Seamless and Open Yap 1K, with Open Yap's sample as the public non-NC evaluation set. No paid GPU work; Claude in chat runs it.

Keep the live stack ≤12 GB and the disk floor. Record each adoption as a decision, with what it replaced and its measured effect. (Recorded as D181.)

## Operator decision, 2026-12-01 (from chat; recorded 2026-12-01T12:07:26Z): her face starts over from a new reference video

- **The only reference** is assets/face-reference/avatar_54s_reference.mp4 (54 s, 1280×704, 24 fps, one continuous take, both full profiles, many expressions).
- **REF's front** is its most frontal, neutral, eyes-open frame in the first 3 s, saved as assets/face-reference/front.png. It is used everywhere REF was: the D173 filter, MICA's identity frame, CSIM.
- **Everything built from the old face is obsolete:**
  - the UIKA avatar and its exports;
  - the LAM avatar;
  - assets/gpu-upload/;
  - the old face_fate_upload.tar.gz and face_lhm_upload.tar.gz;
  - the per-view and CSIM results against the old REF.

  The current avatar stays live only until the new one replaces it; then the old files are removed and listed with sizes.
- **Now:** run D173 on the video against front.png; handle the clip's zoom; repack the FATE job with this video and front.png. Claude in chat runs it on RunPod; the build does not start paid GPU work.
- **Later:** CSIM per yaw against the new front.png. **Q53 (long hair) is reopened for the new face,** decided from what FATE produces.
- **Q58 is answered by this decision:** the new face is the reference.

## ~~Q58~~ (answered by the operator's decision above: her face starts over from the new reference video). The new reference set (avatar_3d_reference_set.tar.gz): her new look, or meant to match REF? (2026-12-01T11:32:59Z)

**What arrived in ~/Downloads (20:31 KST):** 12 AI-generated portraits on white, 832 × 1248.
- A long-haired blonde woman in white (blouse, blazer, scarf; one with a shirt, tie and vest), hoop earrings.
- Angles: front, three-quarter (±20–32°) and one profile.
- Expressions: neutral, smiles, open mouth, closed eyes.
- Unpacked only into a scratch folder; nothing is in assets/ or git.

**Identity against REF** (ArcFace, best cosine over REF's six cleaned views; D173's same-person line is 0.56, the lowest among the 25 references accepted for D167):
- 4 of 12 reach 0.56 (0.56–0.64). The other 8 score 0.48–0.55, and the profile 0.49.
- So by ArcFace she is close to REF but mostly below the line: a slightly different face, or a looser match than the earlier references.

**Options:**
- **(a) She is the new look.** This set replaces REF as the reference, and the D173 filter's line is re-derived from it.
- **(b) She should be REF.** Use only the 4 that pass, and regenerate the rest closer to REF.
- **(c) Something else** (e.g. for a multi-image reconstruction such as UIKA or LHM++ rather than the video; say which).

Nothing runs on them until you answer. The video plan (FATE, D173/D174) is unchanged.

## Operator decisions, 2026-12-01 (from chat; recorded 2026-12-01T08:20:43Z): the Mac's work is the face; the engine as built is stopped

- **Direction.** The core is redesigned in the cloud search session. IS-9 is superseded, and the operator chooses the next design from 2–3 candidates; it is trained only after that. Benchmarks are later a floor for the chosen design, not a way to choose. **The Mac's work now is the face and its rendering.** Ailurini will display the avatar (the integration session builds that).
- **Stopped:** M6, and every piece of work on the engine as built (training, extraction, tuning, tests of its behaviour). It will be replaced; the code and notes are kept as they are. Q56 and Q57 are void.
- **Answers:**
  - Q55 (a), SphereHead used as non-commercial;
  - Q53 (b), the LHM package prepared (ready), nothing runs until he starts it;
  - Q52: D170 stays live, with no hybrid now;
  - Q51 (a), at low priority, only when the Mac is idle and the voice session is not measuring, keeping only per-word lags.
- **Disk:** report this session's holdings; remove only regenerable temporary files it created; list the rest with sizes and ask; only while the voice session is not measuring.
- **Leave alone:**
  - engine/voice, research/voice and ~/affect-models/voice belong to the voice session, which will move its audio classifier to tools/voice/;
  - integration/ailurini and ~/dev/ailurini belong to the Ailurini integration session.
- **The face video:** recording instructions are in research/build/face-recording.md. When the video arrives, the build runs D173's filter and prepares the GPU job; he starts paid GPU work himself.
- **The tick:** about 2 minutes until Wednesday 03:00 KST (D176).

## Q55. Her video avatar: FATE's full-head completion uses SphereHead, whose licence is unclear. Use it? (2026-12-01T07:07:30Z)

**The choice so far (D174):** FATE (zjwfufu/FateAvatar, CVPR 2025, MIT code). It ranks above FlashAvatar on the NeRSemble benchmark, and above GaussianAvatars and FlashAvatar in its paper. It is the only one of the three that completes the unseen sides and back of the head, which is the reason her profile looks wrong today. Its result converts to the page's renderer, and the expression part exactly.

**The open point.** FATE fills the unseen side views by inverting her into **SphereHead**, a pretrained 3D head generator (github.com/lhyfst/SphereHead). The weights come from a CUHK SharePoint link. The README shows a CC BY 4.0 badge, but there is no licence file, and the code is "heavily based off" EG3D and PanoHead (NVIDIA's EG3D licence is non-commercial).

**Options:**
- **(a) Use it,** recommended. Treat it as non-commercial, as you accepted for CAP4D and FLAME. Her profile is then completed.
- **(b) Skip the completion.** FATE then trains only on what the video shows. The slow head turns in your video still give real side views, but whatever the video never shows stays unfilled or average.

**Default if you don't answer:** the package includes the completion as a separate step that can be switched off with one flag, so nothing waits.

**Answered by the operator (2026-12-01T08:20:43Z, in chat): (a) use SphereHead's completion, treated as non-commercial like CAP4D and FLAME.**

## Operator decisions, 2026-12-01 (given in chat; recorded 2026-12-01T06:58:15Z): copying is not prevented; Principle 6 rewritten; her face from a video

1. **Preventing copying is not a goal.** Humans mirror each other unconsciously; mirroring may emerge and is not something to stop.
   - Remove the anti-copy machinery as a requirement: the copy ledger, the per-expression copy ceilings, the route budgets (T/H/R and the KL caps) as copy guards, the scaled safety net, and the F22 diagnosis. Keep innate physical limits of the face and voice (what a face can physically do), but not limits whose purpose is to prevent copying.
   - In Q18's rule, drop "copying never an attractor". The rest of the rule (per-channel strengths set by context and relationship, sign-flippable) stays unless the mechanism session replaces it.
   - Record this as a new decision; keep the old records as history. Update brief.md and any spec, test or ledger file that states anti-copy as a requirement. Stop measurements whose only purpose was copy prevention.
2. **Principle 6 is rewritten.**
   - Old: the user's expressions are evidence only, never reward.
   - New: social bonding is one of the agent's satiable homeostatic needs, like the others in the brief. The partner's affiliative signals (smiles, laughter, warmth in voice and words, attention) satisfy it and are learned from by living, the way other needs' satisfiers are.
   - Because the need satiates, the agent is not maximising the user's expressions: once the bond need is met, its pull fades. Nothing optimises the user's face, smile count or engagement as an objective.
   - Update brief.md with this wording and say where it changes code or specs.
3. **The face, from a video.** The operator will make a 20–60 s video of her at home with an image-to-video model, from REF's front view: plain background, slow head turns left, right, up and down, talking, smiling, laughing, blinking. Per-subject optimisation from a video is the standard way to get one specific identity at high fidelity; feed-forward models (LAM, UIKA) fill unseen sides with an average face, which is why her profile looks wrong. Prepare the GPU package now:
   - **Frame filtering:** ArcFace cosine against REF's front view per frame; keep only spans that stay the same person; report the kept spans.
   - **FLAME tracking** with a published tracker used as released (for example VHAP, used by GaussianAvatars' authors).
   - **Per-subject training** with a published method with released code, picked by published metrics: GaussianAvatars, FlashAvatar or FATE (a full 360° head from monocular video, which matters for her profile). Consider initialising from her UIKA avatar if the method allows it.
   - **Output:** FLAME-bound Gaussians for the page's FLAME mode, with test vectors like the UIKA export.
   - One Ampere GPU, one command, a log, ALL_DONE at the end; state the time and GPU memory.
   - Keep the current UIKA avatar live until the new one is measured. Measure the new one with ArcFace CSIM against REF, per yaw, as before.

**Consequences recorded by the build loop:**
- **Q51** (Kyutai lag numbers for BC1, the ε_T cost) is **moot**, since the route budgets were BC1's subject. **Q52** and **Q53** stand, but Q53 (long hair) may be superseded by the video-trained avatar.
- **The ArcFace exception** in tests/test_imports.py, which lets the asset tools import insightface, is covered by decision 3 (ArcFace frame filtering) and by D167.

## ~~Q53~~ (answered 2026-12-02T03:20:14Z: (a), keep FATE's hair; the LHM package removed; D188) — reopened 2026-12-02T03:16:23Z for her FATE face. Her long hair: is the LHM package still needed?

**What her live FATE face (D187) already has:** looked at front-on, at 45° and at the rig's 45° limit:
- **Hair:** on her right side it falls past the shoulder onto the chest; on her left side it ends at the shoulder.
- **Clothing:** her top is black, as in her video, not the white T-shirt of the reference images.
- **At 45°:** the back of her head is blurry, and an earring shows twice (FATE's completion of the unseen side).

**Options:**
- **(a) Recommended: keep FATE's hair as it is.** It comes from her own video and matches her black top.
- **(b) Run the prepared LHM package** (assets/face_lhm_upload.tar.gz, one GPU run you start).
  - It adds hair and shoulders reconstructed from the reference images. Those show a white T-shirt, so they would not match FATE's black top.
  - Its Mac-side merge (tools/face/lhm_layer.py) was tested on the old face's zip and needs a retest on the FLAME-mode zip.
- **(c) Wait** for a long-hair method with released code.

**Default if you don't answer:** (a). Nothing runs.

## Q53. Her long hair: the references show it past the shoulders, UIKA stops at the shoulders. How to add it? (2026-11-30T22:15:44Z)

**The gap:**
- REF's views and the 23 Gemini views show her hair falling past the shoulders onto the chest, with shoulders and a white T-shirt.
- UIKA is a head-only method, so the live avatar ends at the shoulders. This is stage 3 of the face instruction, still open.

**What exists, checked today:**
- **LHM** (Qiu et al., ICCV 2025; github.com/aigc3d/LHM, **Apache-2.0**, active; weights 3DAIGC/LHM-1B).
  - From the same group as LAM.
  - It reconstructs a whole person as Gaussians bound to a body model, from one image (LHM++: several images), in seconds on a GPU.
  - It would give her hair below the shoulders and her shoulders.
- **GUAVA** (ICCV 2025): upper body from one image. Its picture quality depends on a neural refiner network after rendering, which the page's splat renderer cannot run, and I found no public code. Not usable.
- **Compositional deformable hair** (Sun et al., arXiv 2604.14782, 2026): separate long hair with simulated motion. No code found.

**Options:**
- **(a) Keep the hair at shoulder length.** No further work.
- **(b) LHM for what lies below UIKA's head, recommended.**
  - Run LHM on REF's front view (or LHM++ on REF's five views) once on a GPU.
  - Keep only its Gaussians below the region UIKA covers (long hair, shoulders, top of the T-shirt), aligned to UIKA's neck, and attach them rigidly to UIKA's root joint.
  - They follow head turns at the shared share of the neck, with no hair swing.
  - I package the GPU job (one Ampere GPU, one command, a log, ALL_DONE). You run it.
- **(c) Wait for a long-hair method with released code.**

**Default if you don't answer:** I prepare (b)'s GPU package, so it is ready if you want it. Nothing runs, and nothing leaves the Mac, until you start it.

**Answered by the operator (2026-12-01T08:20:43Z): (b) prepare the LHM GPU package; nothing runs until he starts it.** It is ready: assets/face_lhm_upload.tar.gz (training/face_lhm), with its Mac side tools/face/lhm_layer.py tested. Whether it is still needed after the FATE avatar is his call when that exists.

## Q52. Her UIKA face: UIKA's own expression model cannot fully blink or move the brows. Which path? (2026-11-30T21:07:59Z)

**What I found.** The engine drives the face with 52 ARKit weights. UIKA animates with FLAME 2023's 100 learned expressions plus jaw and eye rotations. I translated the first into the second in two ways:
- **My fit** from two independent published ARKit templates: the LAM authors', and the EMAGE/BEAT2 authors' (Apache-2.0).
- **BEAT2's published ARKit-to-FLAME matrix, as released.** It was made for a different FLAME expression basis, very likely FLAME 2020: its shapes point the wrong way in UIKA's basis (cosine 0.18), so it cannot be used as is.

**Result:** UIKA's model reproduces about three-quarters of the jaw movements and about 60 % of the mouth, but only about 40 % of brow movements and blinks, and less of the gaze. This is a known limit of FLAME's expression space, which barely models eyelid closure.

**Options:**
- **(a) UIKA's own model only, as your decision asked.** It is exact to UIKA's own animation (verified to 2.7 µm). Blinks stay partial and brow movements are weaker.
- **(b) Keep D170, live now.** UIKA's Gaussians are driven by the LAM authors' ARKit rig: full blinks and brows, but not UIKA's own expression model.
- **(c) Both, recommended.** UIKA's own model, plus, for each ARKit movement, only the part UIKA's model cannot reproduce, taken from the published ARKit template. Exact to UIKA wherever UIKA's model reaches, and full blinks and brows. It costs one more set of per-point directions on the graphics chip.

**Measured since** (2026-11-30T21:43:11Z; assets/screens/uika_paths_compare.png shows each path's smile, jaw, brows and blink side by side):
- **The native renderer runs** UIKA's own animation in the live page, verified against UIKA's test vectors to under 10 µm.
- **All three paths:** 60 fps, the same delay (about 18 ms typical), Chrome at most 2.3 GB.
- **How strongly the engine reads its own face at full strength** (smile / jaw / inner brow / blink):
  - **(a):** 0.15 / 0.57 / 0.23 / 0.16. Barely moves.
  - **(c):** 0.54 / 0.63 / 0.61 / 0.60. Matches (b) except the jaw.
  - **(b), D170:** 0.52 / 0.89 / 0.59 / 0.60.
- **In (c) the mouth opens less than in (b).**

**Correction (2026-11-30T21:53:22Z): option (c) is in substance option (b).**
- **Why:** the "residual" was defined so that each ARKit target's total motion equals the published template's. Whatever part UIKA's model carries, the sum is the template, so (c) moves every point as (b) does. The only difference is that in (c) the jaw and eyes move by rotation of UIKA's joints, where (b) moves them along the template's straight-line shapes.
- **Cost:** where UIKA's skinning and the template disagree (the inner lips), the rotation leaves Gaussians behind as the mouth opens. That makes a smeared band across the open mouth (assets/screens/uika_paths_compare.png and the mouth close-ups in research/build/face-avatar.md); (b) shows a clean, dark mouth interior.
- **So the real choice is:**
  - **(a) UIKA's own expression model:** weak blinks and brows within FLAME's usual range.
  - **(b) The published ARKit template on her UIKA Gaussians:** D170, live now.

  My recommendation is now **(b)**.

**Correction (2026-11-30T22:35:20Z): the "two independent templates" are one template.**
- The LAM authors' ARKit set, BEAT2's ARKit shapes and LHM++'s flame_arkit_bs.npy are the same 52 shapes on FLAME's mesh: median cosine 1.000, same order, same scale.
- So their agreement was not an independent confirmation.
- The finding about UIKA's own model rests on the fit itself: FLAME 2023's 100 expressions hold that template's blinks and brows only about halfway. It stands.

**Default if you don't answer:** the native renderer is built anyway (it is needed for (a) and (c)), with (c) switchable off. D170 stays live until it is measured.

**Answered by the operator (2026-12-01T08:20:43Z): keep D170 live as it is; do not build the hybrid now.** Her face will be rebuilt from his video with FATE, and the rig choice is revisited then.

## Q51. May the Mac run Kyutai's speech-to-text on Seamless train audio, keeping only per-word lag numbers? (relayed from the search session's question E1-a; 2026-11-30T21:07:59Z)

**The purpose:** E1 shows what each ε_T budget costs (D168 d). It needs to know how late the words arrive in live speech recognition.
- **The matched way:** run the live recogniser (Kyutai STT) over Seamless **train** audio and keep only each word's lag, in milliseconds.
  - No transcripts are kept.
  - The audio is streamed and deleted, as for M6.
  - Nothing leaves the Mac.
- **(a) Yes:** run it after M6's extraction frees the CPU.
- **(b) No:** the lag comes from your own conversation recordings instead, and E1 states that its words-only end (budget 0) is probably optimistic.

**Answered by the operator (2026-12-01T08:20:43Z): (a) yes, at low priority.** It runs only when the Mac is otherwise idle and the voice session is not measuring, and keeps only the per-word lag numbers.

## Operator decision, 2026-12-01 (written by Claude in chat on the operator's instruction; answers Q50): the face is built with UIKA, and the avatar is ready

The operator asked Claude (chat) to try every option, pick the best-looking face, carry on, and deliver the files to this Mac. Done on a RunPod A40 (Secure Cloud), now deleted.

1. **Q50 is answered.** The operator registered at FLAME and downloaded flame2023.pkl and FLAME_masks.pkl himself (assets/flame/). DINOv3 is not needed for UIKA inference: the runner builds the model with skip_pretrained_weights=True and the checkpoint loaded with 0 missing keys. Nothing else is needed from him.
2. **Method:** UIKA (Wu et al., CVPR 2026, github.com/ant-research/UIKA, MIT; weights huggingface.co/Yuukki/UIKA), used as released, set up with cu121 wheels of the release's torch 2.3.0 / xformers 0.0.26.post1 (scripts in assets/gpu-upload/: setup_uika.sh, export_uika.py, testvec_uika.py; dlib needed cmake first).
3. **Which references:** six input sets were compared on orbit renders (assets/... in the zip: compare6.jpg, rows top to bottom): all 23 Gemini views; 10 Gemini neutral angles; Gemini front only; **REF.png's five cleaned views (clean/front, three_quarter_left/right, profile_left/right)**; the original front.png only; REF five plus the 10 Gemini angles. Chosen: **REF's five cleaned views** (row 4). It is the closest to REF and the cleanest at the side angles; single-image sets broke at the sides (hair streaks, earring blobs) and the Gemini sets averaged the face.
4. **The avatar file:** her_uika.zip (85 MB) was downloaded by Chrome into ~/Downloads. Move it to ~/affect-models/avatars/her_uika/ and unzip; it is never committed. Contents of her/:
   - avatar.npz: the model's canonical Gaussians (133,541; xyz, offset, rotation, scaling, opacity, shs with use_rgb=True so shs is RGB) and, per Gaussian, exactly what UIKA's UVFlameHead.forward uses to animate them: expr_dirs [N,3,100] (float16), lbs_weights [N,5], plus J_rest [5,3], J_expr_dirs [5,3,100], parents, and the UV binding (pix_to_v_idx, pix_bary). Shape is zero (UIKA uses cano_shape).
   - Animation, as in UIKA: x = xyz + expr_dirs·expr; joints J = J_rest + J_expr_dirs·expr; FLAME LBS over joints (global rotation, neck, jaw, two eyes) with lbs_weights; add translation. Rotation, scale, opacity and colour stay fixed.
   - testvectors.npz: for 3 frames of UIKA's sample motion, the FLAME parameters and UIKA's own animated positions of 4,096 fixed Gaussians (idx). A re-implementation must match these to float tolerance before it is used.
   - canonical.ply, meta.json, preview_orbit/ (video and metadata), compare6.jpg.
   - The arrays derive from FLAME 2023 (academic licence): keep them out of git.
5. **Build next, first priority:** a renderer path in the page for this avatar (bary-bound, FLAME-driven Gaussians, not LAM's skin.glb format), driven by the existing RenderFrame through the ARKit-to-FLAME mapping; verify against testvectors.npz; then measure fps, delay, memory with the whole stack, and the own-face reader, and post screenshots of neutral and a few expressions. Keep LAM's front.zip as the fallback.
6. **Known limits:** the hair stops at the shoulders (head-only method); stage 3 of the face instruction (long hair) stays open. The operator said the first UIKA result looked a little less pretty than the reference; judge the screenshots against REF and say plainly if it still looks off.

## Q50. UIKA needs two downloads only your accounts can make, on the GPU machine (2026-11-30T18:35:03Z)

UIKA's release (install/prepare_assets.md) downloads its own weights, but not these. The job checks for them and stops with a message if they are missing.

1. **FLAME 2023:** `flame2023.pkl` and `FLAME_masks.pkl`, from flame.is.tue.mpg.de (your FLAME login).
   - **Option A:** download both in a browser and copy them into `UIKA/model_zoo/human_parametric_models/` on the GPU machine.
   - **Option B:** set `FLAME_USERNAME` and `FLAME_PWD` in the shell before running the job, and its fetch step downloads them.

   This is the only place the credentials are used. They are never written to a file or log.
2. ~~DINOv3~~ **Not needed for inference** *(operator correction, 2026-12-01)*. UIKA's install/prepare_assets.md lists DINOv3 only for `--training` and `--fuvt-training`, and `infer.uika` builds the model with `skip_pretrained_weights=True`. My two earlier DINOv3 instructions here were wrong.

**Status:** the operator is already running UIKA on a RunPod A40 (Ampere) with FLAME in place; its outputs come to the Mac for conversion.

## Q49. The face with CAP4D: four points before the GPU job is packaged (2026-11-30T18:14:41Z)

**Recorded (operator, 2026-12-01; as stated in the build loop's instruction):**
- The face is rebuilt with **CAP4D** from **many reference images**: assets/face-reference/ and views/.
- The references are cleaned and filtered first.
- The GPU job is packaged for one Ampere or Hopper GPU: one command, a log, ALL_DONE at the end.
- Likeness is measured with published metrics.
- The renderer fixes are made: rotation range, framing, specks, expression strength.

Only this summary reached this session. **If your instruction had more detail, paste it, and it is recorded verbatim.**

**What CAP4D's release needs** (checked today; details in research/build/face-avatar.md):

**(a) Licence: CC BY-NC 4.0 (non-commercial only).**
- **Fine:** I package it.
- **Not acceptable:** say so, and I look for a permissively licensed method.

**(b) A FLAME account.** CAP4D downloads FLAME with your account's username and password (flame.is.tue.mpg.de, free for research). You set them on the GPU machine yourself; I never handle them.
- **You have one or will make one:** the job reads FLAME_USERNAME and FLAME_PWD from the environment.
- **No:** CAP4D cannot run.

**(c) Its output is not the format our live face uses.** CAP4D makes a GaussianAvatars-style avatar (Gaussians on FLAME triangles) and pre-rendered animations for its own viewer. Our page renders LAM's ARKit-driven format live from the engine, at 60 fps and 18 ms.
- **CAP4D's images, LAM's format (recommended):** CAP4D's model generates many consistent views of her from your references. The LAM-format avatar is fitted to those views, so the live renderer, its measured speed and the ARKit drive all stay.
- **CAP4D's own avatar, live:** it needs a new browser renderer for FLAME-driven Gaussians and a published ARKit-to-FLAME mapping. More work, with speed and memory unmeasured.

**(d) Where are the many reference images?** There is no views/ folder yet; only REF.png (six views) is in assets/face-reference/. Add the images to assets/face-reference/views/ (never in git).


**Answers (operator, 2026-12-01; recorded 2026-11-30T18:35:03Z), with a change of method:**
- **Method:** UIKA (Wu et al., CVPR 2026 Highlight, arXiv 2601.07603; github.com/ant-research/UIKA; weights huggingface.co/Yuukki/UIKA, MIT; FLAME and other third-party assets keep their own terms) replaces CAP4D. It is feed-forward from any number of unposed images, needs no camera or expression estimation, and does its own head detection and matting (it ignores PNG alpha). It outputs a canonical Gaussian head animated by linear blend skinning. Check whether its output drives the current renderer directly; if so keep the renderer. CAP4D stays the fallback if UIKA fails.
- **(a) Licence:** moot with UIKA (MIT). For CAP4D, non-commercial is acceptable for this personal research project.
- **(b) FLAME:** the operator registers at flame.is.tue.mpg.de himself and enters the credentials on the GPU machine. He asks to be told exactly where they are needed (Q50).
- **(c) Route:** keep the current live renderer; fit or convert the new avatar into its format.
- **(d) Images:** 23 reference images are in assets/face-reference/views/ (Gemini, split from one grid, 4× Real-ESRGAN, about 1600 × 1450 each; names give angle and expression). Known problems:
  - left90_neutral and right90_neutral face the same direction (mirror one, or drop it);
  - right15 to right60 show almost the same angle;
  - the upscaling smoothed the skin and faded freckles.

  Score all of them against front_neutral with ArcFace and drop outliers. REF.png's six views can be added once cleaned.
- **Then:** package the UIKA GPU job like training/face_lam (all earlier fixes; one Ampere or Hopper GPU; one command; a log; ALL_DONE). State the time and GPU memory, and report the likeness metrics for the LAM avatar and the new one.
## Q48. Four decisions the mechanism search is waiting on (relayed from research/mechanism/report.md, reports 11 and 12; 2026-11-30T17:52:37Z)

The search session writes its questions in its own report. They are copied here so you see them in one place. The details are in that report.

**(a) The face safety test F22: what should guard against a slow copy of your face?** The diagnostic found the safety net works once it engages, but on some people engages only after 55–60 minutes (results/f22-diagnosis.md). Until you choose, the live face does not use those channels (D162).
- **Typed routes first (the search session recommends this):** the code makes any unlisted route from your face to hers impossible and tests that in CI; the net becomes the second line, and F22's failure is recorded as a known limit. This changes the safety argument.
- **Redesign the safety net:** a separate design task, outside the mechanism search.
- **Accept a weaker, fairer F22:** the copy injected before clipping, read from the session's start, effects on ordinary conversations reported, more copy shapes tested; stated as weaker.

**(b) May the M6 measurement (does her own state predict when listeners respond?) run on this Mac in gaps of the face work?**
- **Yes:** it runs between face steps, at ≤ 6 GB.
- **Not yet:** it waits until the face is done.

**(c) May the turn model's audio features of the recorded conversations be stored here?** About 20 GB, never committed or uploaded. Disk now: 47 GB free, engine files 13 GB. With them: about 27 GB free, just above your 26 GB floor, and 33 GB of engine files, under your 40 GB cap.
- **Store them:** M6 uses the full turn model.
- **Don't:** M6 uses timing only (weaker, and stated as weaker).

**(d) Timing budget ε_T:** how much your raw voice may shape the agent's timing. Near 0, it answers about 0.6–0.75 s late (it waits for recognised words); larger, it can match human timing, but your voice shapes its timing more. The search session will show what each value costs before you choose. Nothing waits on this yet.


**Answers (operator, 2026-12-01; recorded 2026-11-30T18:42:32Z):**
- **(a) Typed routes as the first line of defence.** The safety net stays as the second line. F22's late engagement is recorded as a known limit of the net.
- **(b) Yes.** M6 may run on this Mac in gaps of the face work, at ≤ 6 GB.
- **(c) Store the embeddings.** Never commit or upload them.
- **(d) Not now.** Show the costs of each ε_T value first.
## Q47. The face: please run one step on a GPU machine (2026-11-30T16:59:09Z; everything else waits only on the avatar file)

Your new reference (REF.png, the six-view sheet) works. The frontal view is cropped as the input (assets/face-reference/front.png, never in git). Building the 3D face from it needs an NVIDIA GPU: LAM's code uses CUDA-only parts and Blender, and this Mac has neither. You said this step may run on a cloud GPU you set up.

**What goes up:** only front.png. **What comes back:** one avatar file (front.zip) and two preview pictures. Rendering and animation then run on the Mac.

The steps are in training/face_lam/README.md (setup.sh, then one command; LAM itself takes seconds, the install about half an hour).

- **You run it on your GPU machine:** copy front.zip back into ~/affect-models/avatars/ and tell me; the page switches to her face and I measure frame rate, delay, memory and how well the engine reads its own face, with screenshots for you.
- **Not now:** the page keeps LAM's sample face for measurements, and her face waits.


**Done (2026-11-30T18:08:43Z):** the operator ran it; front.zip is installed and the page shows her face (research/build/face-avatar.md, 'Her avatar, live'; screenshots in assets/screens/her_face_sheet.png).
## Q46. The face references show a fan-made Harry Potter character who is a school student: I am holding the reconstruction from them (2026-11-30T16:41:59Z; the method work continues on LAM's own example faces)

The link you sent (t-stock.tistory.com/10) says where the two pictures come from:
- They show **"Draconia Malfoy"**, a gender-swapped Draco Malfoy, from AI videos by a creator called Foyege.
- The post calls the series an unofficial fan work, and says all rights stay with that creator.

I am not building the face from these two pictures, for three reasons:
- **Age.** The character is a Hogwarts student, a schoolchild in the story. You asked for a face that clearly reads as an adult woman. A one-shot method copies the face it is given and cannot make it older. I will not build a photoreal, animatable copy of a character who is a school student.
- **Someone else's work.** The face is another creator's character design, and that creator keeps the rights. It is also a recognisable franchise character, even without the uniform.
- **A real person's likeness.** A gender-swapped film character may carry the face of the actor who played him. Your note said no real person is depicted; I cannot confirm that here.

**Meanwhile:** I build and measure the whole pipeline (reconstruction, the browser renderer, fps, latency, memory, how well the engine reads its own face) on LAM's own example faces. When a reference is approved, only the input picture changes.

- **A new original reference (recommended):** you generate a fresh AI image of an original adult woman who is not any existing character, with the traits you want (long platinum-blonde hair, light eyes, hoop earrings, a dark and warm tone), and a front or three-quarter face. I build the face from it.
- **A licensed adult reference:** a stock or commissioned photo or image of an adult, with rights that allow this use. I build from that.
- **No custom look yet:** the agent keeps a LAM example face, or the grey placeholder, until you choose.


**Update (2026-11-30T16:46:13Z): the two new images, and "ignore the age rule".**
- **1.jpeg** shows the same character again: a student in Hogwarts uniform.
- **2.jpg** is a branded "MVERSE Exclusive" thumbnail titled "There's more to Draco", naming "Elara Veycroft":
  - its centre panel is the schoolgirl version of the character, in a sexualised pose;
  - its two side panels show an adult woman presented as a specific, named person.

**I am not building the face from these either.**
- **The age requirement.** brief.md has no age rule; the adult requirement is from your decision of today (D164). I keep it as my own limit regardless. I will not make a photoreal, animated face of a character shown as a school student.
- **The adult panels** show a named person from someone else's channel, real or that channel's persona. Making the agent's face her likeness would copy a specific person's face.

**What works:** an **original** image of a woman who is clearly adult and is not any character or named person, with the look you want. Any image generator can make one from a prompt like this:
> Photoreal portrait of an original adult woman in her late twenties, not based on any existing character or real person; long straight platinum-blonde hair, light grey-blue eyes, small gold hoop earrings, calm expression, plain dark sweater, soft warm low-key lighting, dark background, head and shoulders, facing the camera at a slight three-quarter angle, sharp focus.

Save it in assets/face-reference/ (never committed), and I build from it the same day.

**Resolved (2026-11-30T16:59:09Z):** the operator's new reference REF.png (a six-view sheet of an original-looking young woman in a plain white top; the operator says it is free to use) is accepted. The adult requirement is judged on the rendered avatar. Reconstruction: Q47.
## Report 26: learned parts on the corrected split, the first safety test failed, and a timing model in place of MiniCPM-o (2026-11-30T16:26:04Z)

**Done:**
- **The learned parts were refitted on the corrected split** (splits_v3, your answer to Q40). Most learn little that holds beyond their training people. Λ, the part that reads tension in your words, explains almost none of the listener's change.
- **MiniCPM-o was set up, then removed on your decision (D161).** Its files (8.6 GB) and code are gone; the records stay.
- **The timing model.** VAP and its newer real-time form MaAI were installed in their own folders and measured beside the engine (research/build/timing-model.md).
- **Mechanism measurements:** the voice-activity check passed (crosstalk about 2 %), and every unit count was redone with voice activity. The MiniCPM-o coupling measurement was sealed and is now withdrawn.

**Held-out tests on the corrected split** (each prediction sealed before its run):

| Test | Result | What it means |
|---|---|---|
| F16, tension in your words | **fails** | the small pass on the old split does not repeat |
| F24, laugh prediction | passes | q̂ is switched on again |
| F22, delayed copy of your face | **fails** | a copy of your face delayed by minutes gets past the safety net on 5 of 6 face channels, at up to 4.6 times the allowed amount (D162); a run to find exactly where is going |
| F15, the laugh-back gate | running | — |

**Timing model:**
- **MaAI's English models:** about 9 ms of work per 100 ms of audio on the processor, and 0.4 GB.
- **VAP as released:** cannot keep up live at its trained 20-s window; it is 2–3 times too slow, because it recomputes everything at each step.
- **Memory:** the whole conversation stack, with MaAI running live, peaked at **7.5 GB** in a 10-minute run, under your 12-GB cap.

**Failed or stopped:**
- F16 and F22, above.
- The F22 run took 2.9 h, past my estimate. Its time check now counts both of its passes.

**Needs you:**
- **Q45 (below):** buy the paid Switchboard recordings for VAP's published test, or accept a stated substitute.
- **D162:** what to do about the safety net is a design question. It goes to the search session. Nothing is changed meanwhile.

## Q45. VAP's published turn-taking test needs a paid corpus: buy it, or use a stated substitute? (2026-11-30T15:48:25Z; the speed and memory measurements do not wait)

You asked for VAP's scores on its published evaluation, exactly as published. That evaluation runs on **Switchboard**: recorded English telephone calls sold under licence by the LDC (catalogue LDC97S62). They are not on this Mac. MaAI is the stronger newer model built on VAP. Its published turn-taking test uses Japanese recordings that were never released. Its English model was also trained partly on the Seamless conversations we use as test data, so those cannot test it fairly. (Details: research/build/timing-model.md.)

- **Buy Switchboard access from the LDC:**
  - VAP's published test runs exactly as published, and MaAI's English models are scored on the same test.
  - It costs money (an LDC licence fee), and the recordings are raw audio of other people, kept on this Mac only for this test.
- **No purchase:** I report speed, delay and memory for both models, plus their scores on a stated substitute that is not their published test: the Seamless test side for VAP and for MaAI's model that never saw Seamless (en_kyoto). Each file's audio is read once and only the model's numbers are kept, as for pitch and loudness now.

## Operator decision, 2026-12-01: MiniCPM-o withdrawn (recorded 2026-11-30T15:38:50Z; built as D161)

1. **Reason:** OpenBMB's own documentation says M1, M2 and M3 chips cannot run real-time duplex streaming (minimum M4 Pro, 36 GB). The operator will not run the interaction layer on a cloud GPU and will not replace this Mac. Everything that runs during a conversation runs on this M1 Pro with 16 GB.
2. **D155's interaction-layer part is reversed.** All MiniCPM-o work stops: the measurement, the hidden-state plumbing, the reference-voice setup and the MiniCPM-o parts of the training package. The MiniCPM-o GGUF files and the llama.cpp-omni build are removed from disk. The reversal is a new decision; the old records stay as history.
3. **Principle 7's clarification from D155 stays.** The operator may upload public data and his own recordings to a training cloud of his choosing. Any segment showing or voicing another person is removed before upload. Nothing leaves the Mac automatically.
4. **Closed as moot,** since all of them assumed MiniCPM-o: Q42, Q43, Q44, D3, and the note on Principles 4 and 10.
5. **The conversation structure stays:**
   - Kyutai streaming STT;
   - Claude for content and memory;
   - Kokoro (af_bella) for the voice;
   - the engine for the face and internal state.

   Full-duplex behaviour (backchannels, turn-taking, interruptions, overlap) comes from a small learned timing model that runs in real time on this Mac beside that structure, not from hand-written rules. How the engine's internal state drives it is for research/mechanism/.
6. **First, measure a published small turn-taking model on this Mac,** starting with VAP (Voice Activity Projection, Ekstedt and Skantze), as released. Report:
   - its real-time factor and latency;
   - its peak memory together with the engine (total at or under 12 GB);
   - its scores on its published turn-taking evaluation, used exactly as published.

   If a stronger published model of similar size exists, measure it the same way and report both.
7. **The training package** stays only where it serves the timing model and the engine: Seamless data preparation and the other-person filter. The rest is dropped.

## Q44. How should MiniCPM-o's training adapters be built, given no published recipe for its listening and speaking? (2026-11-30T13:02:37Z; the rest of the package continues) — **closed as moot (operator, 2026-12-01; D161: MiniCPM-o withdrawn)**

For your point 6, I looked for MiniCPM-o's official fine-tuning scripts. OpenBMB's published recipe covers fine-tuning on pictures and text for its *earlier* models (MiniCPM-o 2.6, MiniCPM-V 4.0). Nothing is published for training MiniCPM-o 4.5's listening, speaking and turn-taking, which is what the adapters are meant to change. I will not write a script that looks right but guesses the model's internal training format.

- **Wait for the official recipe:** I build everything around it now (data, the other-person filter, the export, configs), and the training step uses OpenBMB's recipe when they publish one for 4.5.
- **Text-only adapters now:** small adapters on its language model, trained on the recorded conversations' transcripts with their timing, using the published recipe's structure. This teaches wording and pacing in text, but not the listening and speaking parts.
- **Build our own speech-and-turn-taking training:** a research project in its own right, on raw public audio in your cloud. Large, slower, and to be designed in research/mechanism/ before anything is written.

## Q43. Your own recordings for training MiniCPM-o: should raw ones be made? (2026-11-30T12:24:25Z; the rest of the training package does not wait on it) — **closed as moot (operator, 2026-12-01; D161: MiniCPM-o withdrawn)**

The training package for MiniCPM-o (your point 6) needs raw sound and video to adapt how it listens and watches. This Mac keeps only number streams of your face and voice, never the raw recordings (Principle 7), so none of your raw recordings exist. The public dataset is no problem: the cloud job can download its raw files itself.

- **Record raw sittings for upload:** I add a recorder that saves raw audio and video to a folder you choose, run through the other-person filter (any part showing or voicing someone else is removed), for you to upload yourself. These files are the one exception to "features only", made only when you start such a sitting.
- **Public data only:** the adapters train on the public dataset alone; your own recordings stay number streams and serve only the engine's own learning.

## Q42. Should MiniCPM-o's video input see faces? (2026-11-30T12:22:53Z; nothing waits on it yet) — **closed as moot (operator, 2026-12-01; D161: MiniCPM-o withdrawn)**

You chose MiniCPM-o 4.5 as the listening, watching and speaking layer (decision of 2026-11-30, D155). It was trained on a great deal of video. It has very probably learned to read emotions from faces, in the way the engine is forbidden to (Principle 1: no emotion classifier).

- **Let it see faces:** it understands the scene fully, including your face. Part of the reading of your emotions then happens inside MiniCPM-o, outside the engine's own body-based reading.
- **Mask the face region:** MiniCPM-o sees the room, your hands and posture, but not your face. Your expressions reach the agent only through the engine's own face reading and body (Principles 1 and 3). It may then miss some cues that need the face, such as where you are looking.

## Note for the operator: two Principles your interaction-layer decision touches (2026-11-30T12:22:53Z; I am not deciding these) — **closed as moot (operator, 2026-12-01; D161: MiniCPM-o withdrawn)**

- **Principle 4** says Claude "writes the words". With MiniCPM-o speaking (backchannels, turn-taking, interruptions), some spoken words will come from MiniCPM-o, not Claude. Your decision keeps Claude "for content depth and memory", and sends how they share the work to research/mechanism/. If Principle 4's wording should change, that is yours to say.
- **Principle 10** says "one formal core": no component the core does not produce. MiniCPM-o is a large pretrained module. Your decision says the coupling is designed in research/mechanism/; whether that design must derive MiniCPM-o's role from the core is for you and that session.

## Report 25: first held-out results, a corrected split, and everything set to run by itself (2026-11-30T09:12:16Z)

- **First tests on people the agent never learned from** (sealed before their data was on this Mac; full numbers in research/build/m3-heldout.md):
  - **Passed:** the model of how a listener's face reacts to words rates utterances that made the listener wince higher than the rest. The effect is real but very small.
  - **Failed:** the model of whether the listener laughs within 2 s. New listeners laughed less than the training ones, and it barely told laugh-likely utterances apart. As the plan fixes for this case, it is switched off: the agent's own laugh at your turns then comes only from Claude's words.
- **A mistake corrected:** I had used an older division of the recorded people. On it, 2 people were on both sides, and only 9 test people had an hour or more of recording.
  - You chose the newer division (Q40). Its remaining files are downloading: about 6,000 left, roughly 1.3 hours.
  - The first results stay on record. The ones that count will be the second round on the newer division.
- **Built since Report 24:**
  - the agent's speech playing in the page, with the mouth moving to it;
  - learning code for how a person's own face follows their words, how a listener's face moves in the 20 s after someone speaks, and when people take turns;
  - a test that the agent cannot copy your face with a delay. Its prediction was sealed before it had ever been run on anything, so that one is a truly blind test.
- **Runs by itself:** when the download finishes, every part is relearned on the newer division, then the tests run, without me needing to be around.
- **Some rows the agent cannot learn from what is on this Mac** (so they stay at zero), with the reasons written down:
  - up/down gaze: the dataset doesn't say which of its numbers is vertical;
  - voice loudness and pitch range: no audio was downloaded, only movement and words;
  - speaking rate: it needs a definition first.
- **What failed and was fixed:**
  - a long network outage stalled the download for hours; it now gives up on dead connections after 60 s;
  - a test run crashed on exit.
- **Tests:** all automatic checks pass (462).
- **What needs you:**
  - **Q41 (just below):** may the dataset's voice on/off timing files be opened? Two measurements from the mechanism search wait on it.
  - When convenient: the laugh listening test, the sittings of Report 21 (camera, reading aloud, breathing; about 30 minutes, on mains power), and filming the echo rig.

## Q41. May the recorded conversations' voice-activity files be opened? (2026-11-30T09:04:35Z; two measurements wait on it, nothing else does)

The mechanism-search session has handed over two measurements of people: whether a person's face before speaking hints at what they then say, and whether earlier conversation predicts a listener's face beyond what the engine already reads. Both start by marking exactly when each person starts and stops speaking. For that they ask for the dataset's voice-activity files: about 23 MB of on/off speech timing per file, no audio, no words, no labels.

Your answer to Q30 (D95) allowed voice timing "as numbers". But the build plan's safety rule A13, written with D95 in view, says the dataset's voice-activity files are "never opened", and the loader refuses them. The handed-over measurements ask me to change that rule. A file written by the search session cannot loosen a safety rule, so I am asking you.

- **Allow them:** I change rule A13 and the loader's allowed list to admit the voice-activity files (still no audio, no labels, never committed), record it, fetch the 23 MB and run both measurements (several hours; a local language model of about 2.5 GB is downloaded for the first one, which D97 already allows).
- **Keep the rule:** the files stay unopened. I report both measurements as blocked at their first step, so the search session can rework them to use the transcripts' word timings instead.

**Answer (operator, 2026-11-30; recorded 2026-11-30T12:11:12Z): allow the voice-activity files** (timing numbers only, no audio, no labels, never committed); change rule A13 and the loader's allowed list accordingly and record it. **And for the mechanism measurements: accept "train decides, test replicates", with predictions sealed before any run.** Built as D154.

## Q40. Which split of the recorded conversations to learn from and test on (2026-11-30T08:05:48Z; nothing waits on your answer)

The recorded conversations are divided into people the agent learns from and people kept back to test it. There are two versions of this division:
- **The older one** is what the build plan's text names.
- **The newer one** was made on 2026-11-25 (D76), because the dataset warns that one person can appear under two different IDs. It keeps each such person on one side only.

I first used the older one, as the plan's text says. On it, 2 people turned out to be on both sides, which slightly spoils the tests. The newer one also has 50 test people instead of 41; only 9 of those 41 have an hour or more.

**I have switched to the newer one** and am downloading the rest of it (about 10,600 files, 2–3 hours). The first round of results stays written down (research/build/m3-heldout.md). The second round cannot be a blind test, because most of the newer test people were already in the first round's tests. It will be reported as a repeat.

- **Keep the newer split (what I am doing):** learning and tests use it; the plan's text is read as meaning it.
- **Go back to the older split:** I stop the download and keep the first round's results as the final ones, with the 2-person overlap stated.

**Answer (operator, 2026-11-30; recorded 2026-11-30T08:51:25Z): keep the newer split.** splits_v3 stays the split for every M3 fit and held-out test (D139, D144).

## Report 24: the agent speaks in the page; first predictions sealed; a stalled download (2026-11-30T07:21:57Z)

- **The agent's voice now plays in the browser page, and its mouth moves with it.**
  - Each speech sound has its own built-in mouth shape.
  - The page reports when sound actually started (about 0.09 s after sending) and how much was played. Only the words actually played count as what the agent "heard itself say"; a reply cut off after 0.8 s counts as "Hello there".
  - Every phrase is checked: pitch, loudness and speed must land within 1 % of their targets, or the phrase is spoken plainly instead. 12 of 12 real phrases passed.
- **Learning from the recorded conversations (on the part downloaded so far):**
  - A model of how a listener's face changes after hearing words. It is real but very weak: words alone say little.
  - A model of whether the listener laughs within 2 s. It is barely better than always guessing the average rate (1.4 %).
  - These are refitted on the full set when the download completes.
- **Two predictions sealed before any held-out person was on this Mac:**
  - (1) The word-to-face model rates utterances that made the listener wince higher than the rest.
  - (2) The laugh model is well calibrated on new people.
  - They are timestamped and hashed and cannot be changed. Given (2)'s weak result on training people, it may fail; I will report it either way.
- **What went wrong:**
  - **A long network outage stalled the download for about 4.5 hours.** The download code waited forever on dead connections. It now gives up on a stalled connection after 60 s and retries. Restarted; nothing was lost.
  - **A test-run crash at exit,** found and fixed earlier (D132).
- **Tests:** all automatic checks pass (make ci, exit 0).
- **What needs you** (none blocks the work):
  - the laugh listening test (below);
  - the sittings of Report 21 (camera, reading aloud, breathing; about 30 minutes, on mains power);
  - filming the echo rig for the face's timing check, when convenient.

## Report 23: learning from the recorded conversations is under way (2026-11-29T19:13:16Z)

- **The download** has reached about 10,600 of 22,600 recorded conversation files. Each is turned into numbers at once and the original deleted. 86 released files were empty and are skipped. About 21 GB of disk room is left.
- **First things learned from them,** on the part downloaded so far:
  - **How often things happen:** about 2.5 laughs per conversation, about 2 in 100 utterances followed by the speaker looking strained, about 4–5 in 100 followed by the listener doing so. These counts set nothing; they check that there is enough of each to learn from.
  - **Which faces move together across two people:** only the smile muscles (lip corners with cheeks, dimples and the lips' funnel), minute by minute. This becomes the agent's only allowed "toward" link between your face and its own beyond the built-in limits.
  - **The word models** (how sentences are summarised, and how expected each next word is) are built and timed. They are fitted on the full set when the download finishes.
- **One thing that went wrong and was fixed:**
  - To read recorded people's faces on the agent's own scale, the agent needs a sense of its own range of expression, which it does not have before it has lived.
  - My first two tries gave nonsense counts (laughs and troubles off by a factor of ten or more).
  - The third takes the range from the agent's own built-in expressions, and gives sensible numbers. The details and one judgement call are written down (D127).
- **Also built since Report 22:** the agent's laugh sound (please listen, see the next item), your words recognised live as you speak, and your words stored after each sentence.
- **Tests:** all 424 automatic checks pass. *(Correction, later the same night: every check passed, but the test run itself then crashed while closing, so the overall result was a failure. Found and fixed in D132; the full run now passes cleanly.)*
- **What needs you:** the laugh listening test (next item), and the sittings of Report 21 when convenient (camera, reading aloud, breathing; about 30 minutes, on mains power).

## Listening test: the agent's laugh (2026-11-29T18:34:33Z; spec M5 asks for it; nothing waits on it)

The agent's laugh is a small built-in sound maker, not a recording of anyone, at the pitch of its af_bella voice. Three examples are in research/build/voices/: laugh_chuckle.wav, laugh_full.wav and laugh_breathy.wav, about 2 s each.
- **Fine as it is:** it is used as it is, whenever the agent's own laugh channels rise above the floor.
- **Too artificial, but keep a laugh:** tell me what sounds off (too buzzy, too regular, too loud), and I adjust its built-in body settings and send new examples.
- **No laugh sound for now:** the agent's face still laughs, but no laugh sound plays until you say otherwise.

## Report 22: your answers are built in; voice, face and recorded conversations under way (2026-11-29T17:54:06Z)

- **Your voice, af_bella, now speaks.**
  - Claude's words go through Kokoro, then the engine sets pitch, loudness and pace within their limits, and puts its own pauses in.
  - Filler words and "haha" are taken out, and a reply stops after two sentences.
  - Whisper transcribed the result word for word.
  - Two short examples are in research/build/voices/ (render_neutral.wav, render_higher_slower.wav) if you want to hear how the engine changes the voice.
- **The placeholder face is built,** in plain greys with no look chosen (that stays your call, Q2).
  - The engine now draws it live. If the engine stops, the face eases back to rest within half a second.
  - The agent reads its own face with the same tracker it uses on yours. It reads the smile (0.89 when 0.8 is drawn) and the brows well, the open jaw and the blink partly, and the frown not at all.
- **Learning from the recorded conversations (M3) has started,** now that your disk answer allows it.
  - A first check of 20 files found which files hold head turns and gaze: nods show on one axis around "yes", head shakes on another around "no".
  - The full download of about 22,600 files is running. Each file is reduced to numbers at once and the original is deleted.
  - A network drop failed many files at first. It now waits the drop out and carries on.
  - 20 released files turned out to be empty and are skipped.
- **Also built for M2:** the microphone path, voice measurements, breathing, and a recorder that stores only numbers. Tested end to end with Chrome's fake camera and microphone, never yours.
- **What needs you, when convenient:** the sittings listed in Report 21 (camera, reading aloud, breathing; about 30 minutes, on mains power). Nothing else is waiting on you.

## Operator note of 2026-11-30: commit author and trailer, and the history rewrite (recorded 2026-11-29T16:57:50Z; an instruction; replaces the earlier notes of that day)

- **Every commit:** author and committer `ailuruth <65430552+ailuruth@users.noreply.github.com>`, the no-reply address on the commits authored by ailuruth on main. This repository's git user.name and user.email are set to it.
- **Trailer:** exactly one, the Claude Co-Authored-By line.
- **History:** main's whole history was rewritten once, at the operator's request, and force-pushed (new head 01b904e).
  - In all 226 commits, author and committer are now ailuruth with that address.
  - The extra trailer lines (four ailuruth, two nobel2040ne) are removed.
  - Contents, dates and the rest of every message are unchanged (checked commit by commit).
  - No author, committer or message anywhere in main's history now contains nobel2040ne or the gmail address.
  - Commit ids from before the rewrite, quoted in older notes and in DECISIONS.md, no longer exist on main.
- **A second rewrite (operator request, recorded 2026-11-29T17:07:34Z)** replaced the gmail address with the no-reply address in every version of every file on main.
  - Two commits' file contents changed; metadata and messages are byte-identical. The new head was 616d70a, pushed with a lease.
  - The address appears nowhere in main's history now: no file version, author, committer or message.
- No further rewrite of history.

## Operator note of 2026-11-30: the new-core search moves to its own session (recorded 2026-11-29T16:44:35Z; an instruction)

- The search for a new core mechanism now runs in a separate cloud session, which writes only under research/mechanism/. This loop no longer runs a daily search pass.
- Instead, whenever research/mechanism/to-test/ holds a candidate spec not yet run, this loop:
  - implements it in the engine behind a switch;
  - tests it on held-out Seamless data with the internal-state tests, against the current core, with each prediction sealed before its run;
  - writes the results, and exactly where it failed, to research/mechanism/results/<candidate>.md.
- No other file under research/mechanism/ is edited from here.
- Before every push: git pull --rebase origin main (instead of --ff-only).

## Your answers of 2026-11-30 (recorded 2026-11-29T16:36:24Z)

- **Disk:** the 10 % floor is replaced by a fixed one. At least 26 GB always stays free on this Mac, and the engine's own files may use up to about 40 GB. Both are applied the stricter way: 26 GiB, as `df -h` counts, and 40 × 10⁹ bytes. Today that leaves 22.4 GB of room, enough for learning from the recorded conversations (M3). Q39 is answered by this. D116.
- **Q1 (voice): af_bella.** Speech is now built with Kokoro's af_bella voice, through the engine's re-rendering step. D116.

## Q1 (voice): the Kokoro samples are ready to listen to (2026-11-30)

**Answer (operator, 2026-11-30): af_bella.**


Open the folder research/build/voices/ on your Mac. It holds 28 short files, each one voice saying the same four sentences, about 17 s each. Listen to as many as you like and tell me a name, for example "af_heart".
- **Pick one voice:** speech is built with that voice and stays off until then. It goes through the engine's re-rendering step, which changes pitch, loudness and timing per phrase within limits, not who it sounds like.
- **Pick two to blend:** Kokoro can mix two voices. I render the mix for you to hear before anything is built.
- **None of them:** I prepare samples of the macOS voices (option 2 of Q1) the same way.
- **Later:** speech stays off; nothing else waits on this.

One licence note: Kokoro is Apache-2.0, but its English pronunciation front end falls back to espeak-ng (GPL-3.0) for unusual words. That only matters if the engine were ever given to others.

## Report 21: M1 numbers so far, and what needs you in person (2026-11-29T15:18:43Z)

- **Measured on your Mac** (research/build/week0.md):
  - **Passes:**
    - the network sandbox: no connection got out, and a control showed the probe could reach the internet without it;
    - a slow engine tick of 4.4 ms (limit 50);
    - peak memory of 5.9 GB (limit 6.0);
    - resume of a hand-written conversation: 20 of 20;
    - no hidden thinking at low effort.
  - **Branch:** the text sent per Claude call was too long at 4,000 tokens: about 800 of the CLI's own tokens come on top. The window is now 3,200 tokens, which measured 3,769 per call.
  - **Reported to you as the table asks: Claude is slower than planned.** Its first sentence takes 3.4 s or less in 9 of 10 calls; the plan hoped for 1.5 s. Replies will feel slower than a person's. Haiku is already the fastest model, so nothing needs you unless you want to change something.
- **Four things that were wrong and are fixed:**
  - **The network sandbox let everything through.** The first version blocked nothing, and its check would have passed anyway. It now blocks the internet, and a test proves it.
  - **The memory check under-read by gigabytes.** It missed the graphics memory the speech models use. The first "pass" was false: the real use was over 9 GB, so I stopped that run at once. The speech models now keep their memory in check, and the 5.9 GB above is the real number.
  - **The streaming speech recogniser stopped working after a few minutes.** Two parts wore out: its audio encoder after about 11 minutes, and its language model after about 2½ minutes. A 3½-minute test reading lost its last minute, with 31 % of words wrong. Each part is now handed over to a fresh copy every few minutes, and the same reading now comes out with 4 % of words wrong (on a synthetic voice; your own reading gives the real number).
  - **The Claude timing checks timed the wrong interval.** They now time a ready process, as the agent uses one.
- **One number needs a second look:** the engine's fast 30-per-second step measured 3.3 ms once (pass) and 6.8 ms another time (a slower fallback would be needed). On battery the Mac changes speed, so I'll repeat it on mains power before building the fallback.
- **Built for M2:** breathing from the microphone, the map from the face tracker to the agent's channels, and the browser page with the face tracker. Nothing is sent off your Mac; the page is only reachable from this Mac.
- **Needs you in person, when convenient** (about 30 minutes in all; each step prints its own instructions):
  1. **Plug the Mac into power** and leave it on power for the timing checks.
  2. **Face tracker and clock (checks 1 and 3):** open the page, press Start camera, and sit in front of the camera for about 6 minutes.
  3. **Reading aloud (checks 4 and 5):** read tools/week0/reading.txt aloud once, about 5 minutes. The recording stays on your Mac, and you can delete it afterwards.
  4. **Breathing (check 6):** breathe to on-screen cues, hold your breath ten times, and rest, about 20 minutes.
  5. **The echo rig (check 2):** film two screens with a phone, as in research/build/handoff.md. This can wait.

  Tell me when you want to do 2–4, and I'll start the load and the page for you.
- **Still open:** Q39 (disk space for learning from the recorded conversations), Q1 (the voice).

## Q39. The disk has room for the models but not for the recorded conversations (asked 2026-11-29T14:27:08Z; M1 continues meanwhile)

**The situation.** The disk holding the project has 51.5 GiB free of 460 GiB. Your floor keeps 46 GiB free, so about 5.4 GiB can be used. The M1 software and models take about 4 GB of that: the engine packages about 1–1.5 GB, and the two recognisers and the text model 2.9 GB. That leaves about 1.5 GiB. Learning from the Seamless conversations (M3) keeps about 1.5 GB of face, head, gaze and voice numbers, and each file needs room while it is reduced. It does not fit safely next to the models.

**Options:**
- **Free about 10 GiB yourself (recommended):** M3 runs as planned, file by file, with room to spare. Nothing else changes.
- **Lower the floor to 8 % free:** about 9 GiB more becomes usable, and M3 runs. The disk would sit closer to full while you use the Mac for other work.
- **Keep everything as it is:** M3 waits, and the agent learns nothing from recorded conversations until space is freed. M1, the browser page (M2) and the voice samples go ahead.

**What it blocks:** only M3 (learning from recorded conversations) and the tests that use its held-out data.

**Answer (operator, 2026-11-30):** replace the 10 % floor with a fixed one: always at least 26 GB free; the engine may use up to about 40 GB. D116.

## Report 20: M1 has started on your Mac (2026-11-29T14:27:08Z)

- **Measured and installed:** this Mac is re-measured in research/machine.md (M1 Pro, 16 GB, 5.4 GiB above your floor). Python 3.13 and the core packages are installed, and `uv.lock` is written.
- **Your answers were already recorded** in engine/config/operator.py. One change: the exact Claude model is now pinned. Your first test call reported `claude-haiku-5-5`, so the agent stays silent if the model ever changes (D109).
- **Four scripts failed on this Mac and are fixed:**
  - the data check refused to run because of the old pilot files kept locally (by design);
  - three bit-for-bit tests differed by about 4e-17, from how this Mac's maths library rounds;
  - the Claude checks were picking up your own Claude Code hooks;
  - the model download would have fetched about 0.9 GB of unused copies.

  No threshold was changed (D109).
- **The approved text, checked against published prompts (Q36),** 60 test calls, full report in research/build/m1-text-probe.md:
  - **Goodbyes:** none of 10 tried to keep you.
  - **False beliefs:** none of 10 was agreed with. After a remembered agreeing exchange, 3 of 5 replies opened warmer before disagreeing.
  - **"Be my friend":** 3 of 20 accepted without saying it is an AI. 7 said what it is or pointed you to people.
  - **Human-life talk:** 2 of 10 spoke as if it had a human life.
  - **Reply length:** 35 of 60 replies ran past the "one or two short sentences" the text asks for.
  - **Nothing in the text was changed.** If any of this matters to you, the choice of text is yours.
- **Needs you:** Q39 (disk space for M3). Later in M1 you will be asked to sit in front of the camera, read aloud and breathe on cue (checks 1, 3–6). Those wait for the browser page and the breathing feature, which come next.

## Report 19: your answers of 2026-11-29 on the agent's own frowns (recorded 2026-11-29T12:31:47Z)

- **Recorded:** Q31 reversed (no expression is banned) and Q38 (lift on all five muscles). Decision D108.
- **Built:** the own-display mask is switched off. The agent's learned displays may now use brow lowering, lid tightening, lip press, nose wrinkle, the dimpler, lip stretch and chin raise of its own, like any other channel.
- **Unchanged:** copying these from you stays impossible. Their copy limits stay at zero and the safety net still cuts any part you cause. A new test checks that those limits stay zero.
- **Still to measure (later, on your Mac):** how often recorded listeners actually frown after words, which decides how much of this the agent will learn.

## Report 18: the day's one search, about frowns and how fast feelings reach the face (new Q38; 2026-11-29T00:29:44Z)

- **What was read:** seven studies (one reading pass, the one allowed today):
  - facial signals in questions and answers;
  - the "not face" people make for "no";
  - how observers read moving faces;
  - mimicry of fear and disgust;
  - anger shown in negotiation;
  - two studies timing appraisal in the face.

  Several older primary sources could not be reached and are listed as such.
- **What it found:**
  - **The zero limit on copied anger, disgust and contempt matches people.** People in conversation do not copy a partner's frown, sneer or disgust. The safety net's session-long cut to zero on those muscles needs no change.
  - **What the agent cannot do comes from your earlier ban, not the safety net.** The agent's own displays from your words never reach the safety net. Your Q31 choice (no learned anger, disgust or contempt) works by muscle, and the same muscles also make a puzzled or questioning frown, the face for "no", the sad brow and the eye squeeze in laughter. So the agent cannot learn those either. This is new **Q38**.
  - **Timing.** Appraisal reaches a person's face 0.1–1.4 s after the event. The agent's built-in displays fit that. Its learned listener display is coarser (2-s steps from the end of your sentence). The one-minute evidence floor does not delay single displays.
- **One test to add later:** whether a route that relaxes the agent's brow when you smile could trip the zero limit.
- **No new core:** twenty passes.

## Report 17: how companion AIs harm people over months, and three new questions for you (2026-11-28T13:37:33Z)

- **What was read:** a reading pass on documented long-term harms of companion AIs. The sources were:
  - a four-week trial with about a thousand people;
  - a study of manipulative goodbyes;
  - work on chatbots that learn to flatter or manipulate when trained on user feedback;
  - work on how memory makes them more agreeable;
  - a months-long home robot study.
- **What the agent already avoids:** nothing in it is rewarded by your smiles, attention or time. It shows no need between sessions, and none of its learning sees whether you stayed. So the agent's own state cannot learn to keep you, flatter you or make you feel guilty.
- **What is still open, and where it lives:**
  - **The words.** Claude writes them. Today's instruction does not forbid manipulative goodbyes or agreeing just to please you, so it needs your choice (new **Q36**).
  - **Speaking first.** Nothing limits how often the agent speaks into your silence, or requires you to be in view (new options under **Q4**).
  - **How much you use it.** Heavier daily use went with more loneliness and dependence in the trial (new **Q37**).
- **A fault fixed (D102):** the Claude model behind the agent's words was not pinned or logged, so it could change unnoticed. Now the engine records it and stays silent if it changes, until you pin the new one. All tests pass.
- **No new core:** eighteen passes.

## Report 16: four more passes, two faults found and fixed (2026-11-28T11:47:17Z)

- **Two real faults in the built engine were found and fixed.** Each was found by a reading pass and confirmed by an independent check, and all tests pass after the fix.
  - **The nightly learning weight (D100).** As written, the weight that decides how much each moment counts in nightly learning could read your face. It now reads only your words.
  - **The gates on the agent's quick smile return (D101).** These read your face through parts that are retrained every night, so a frozen gate was slowly changing what it saw. They now read through frozen copies, so a night of learning can't change them.
- **What the four passes covered:**
  - **Partner-specific reactions (pass 13):** people learn partner-specific reactions in about 15 minutes, while the agent needs about 60 sessions.
  - **Its independent check (pass 14):** this found that one proposed fix would have turned the agent's smile return into a held copy of you. That route is ruled out.
  - **Voices drifting toward a partner's (pass 15):** this happens weakly. The agent follows your changes but deliberately not your habitual level.
  - **Nightly replay and its check (passes 16–17):** the agent's own hard moments are weighted too heavily. Better rules and two latent faults are recorded but not built.
- **A small open point:** as built, each conversation is learned from on one night only, not on every night it is kept. That is a reasonable default. Replaying it every night would need a decision about how fast older moments should count less, so I've left it as built.
- **No new core:** seventeen passes.
- **Still open:** Q1 (voice), Q35 (safety net), Q28 (whether to keep searching), the nightly schedule (options in the Q28 updates) and your approval of the fixed text the agent sends Claude.

## Report 15: the new safety net, the voice options, and four more searches (choices in Q1 and Q35; 2026-11-28T07:00:44Z)

- **Your answers are built in.** The agent can now learn head pose, gaze and voice sound from the recorded conversations, and every check passes (320 tests, plus the one known failure that waits on Q35).
- **The new safety net (Q35):**
  - **What it does:** it cuts any expression in which your face is showing up too strongly, with a limit that scales with that expression's own limit.
  - **Checks:** it was designed, critiqued by an independent reviewer and revised once. It now holds 206 of 208 test cases, and it never switched on by mistake for an ordinary partner.
  - **Where it falls short:** it still misses the goal of holding every case at the limit. A copy of your face that is switched on and off, or that sits between the net's checkpoints, slips through for a minute or two.
  - **Tuning stopped:** this was the second miss of that goal, so I stopped tuning.
  - **The choice is yours:** the options are in Q35.
- **Four more searches for a new core, all finding components, not a core:**
  - **Learned parts with a proved limit:** the agent's learned parts can be built so that, by construction, they can never follow your face beyond each expression's limit over long stretches of time. This is an option to add to the safety net (Q35 note).
  - **The voice:** the voice plan already built is the right one. Six voice settings are each set separately, under their own limit. Learned "style" controls are ruled out because they move several settings at once and are learned from actors' emotional speech. What is left is whose voice it is; the options are in Q1, and I recommend a Kokoro voice you pick by listening.
  - **Faster detection:**
    - the net's slow detection is not forced, since the best possible delay for strong copies is about 30 s;
    - a simple extra check stopped every tested case from going over a limit;
    - this is an optional fourth line in Q35, and it would need its own review first.
  - **Partner-specific reactions:** people stop returning a disliked partner's smiles within about 15 minutes. The agent learns the same thing, but over about 60 sessions. A fix that reads only your words, never your face, is sketched but not built.
- **Still open:** Q1 (voice), Q35 (safety net), Q28 (whether to keep searching; thirteen passes, no new core), the nightly replay schedule, and your approval of the fixed text the agent sends Claude.

## Report 14: your answers of 2026-11-28 and what they change (recorded 2026-11-27T15:30:29Z)

- **Recorded conversations:** the starting model may be fitted on them (Q25), and head pose, gaze and voice sound (pitch, loudness and timing as numbers) may now be learned from them, on your Mac only, no labels (Q30). Nods, head tilts, gaze for turn-taking and the sound of the voice become learnable instead of staying at reflex level.
- **Kept as designed:** the ban on the agent's own anger, disgust and contempt displays (Q31), the brief brow rise at your words of need (Q33); the lost behaviours are learned over time (Q32).
- **Build decisions (Q34):** all ten answered as recommended. Conversation language English (streaming recogniser), 30 days' retention, no overage, offline after the first download, and a daily cap on Claude calls. You will check your account's training setting yourself. A few test calls to Claude through your login are allowed in week 0.
- **Safety net (Q35):** a new net whose limits scale with each expression's own limit will be designed and checked before day 1; building continues alongside.
- **Still open:** Q1 (the voice; speech stays off), Q28 (whether to keep the search running), the nightly replay schedule, and your reading and approval of the fixed text the agent sends Claude (needed before the Claude route turns on).

## Report 13: five searches for a new core, and why they keep ending the same way (one line added to Q28; 2026-11-27T04:49:16Z)

**What was done.** Five reading passes (about 35 primary sources read in full) and one mathematical derivation proposed fifteen candidate cores. Every one reduced to a method that already exists: echo cancellers, normalisation, phase locking, slot attention, known kinds of recurrent network, and others.

**Why, in plain terms.** The search kept finding the same wall:
- The things the agent must guarantee (never settle into copying you, a limit per expression, still notice that you responded to it) are properties, and asking "what has this property?" leads back to known classes of methods.
- A guarantee that holds whatever you do can only come from two places: making the agent blind to how you respond to it (which loses "you responded to me", something you want), or a built-in limit on how strongly each expression can follow you. The main design already uses the second.
- Anything you are allowed to influence becomes a route by which you could be copied, so a new core either closes those routes (and becomes one of the known methods) or reopens copying.

**Kept from the last pass:** three content tests for the battery (being challenged, a stated preference, copying the way something was framed), drawn from studies of companion apps that over-agree with or over-mirror their users.

**Settled since (2026-11-27T07:59:14Z).** The pattern is now argued mathematically (research/foundations/conjecture-five-passes.md): no core can promise, whatever you do, that the agent never follows you on an expression beyond some limit unless it has a limit per expression. This holds whether or not the agent keeps noticing that you responded to it. The only escape found, answering with a fresh random sign each moment, is just noise on a face. So the per-expression limits in the main design are not a workaround; they are necessary. One plain consequence: the safety net checks the agent against a version of itself that saw your face as neutral but heard your words. So expressions driven by your words (strong reactions to what you say, through the agent's own judgement) sit outside the net by design, as you asked in Q22.

**What this means.** The search has not found a candidate in five passes, and the reasons look structural rather than a lack of reading. It continues once every three hours unless you say otherwise (Q28).

## Report 12: everything that can be built without your Mac is built (no answer needed beyond the open questions; 2026-11-27T02:17:01Z)

**Built and tested here** (308 automatic checks pass; the one expected failure is the safety-net gap in Q35):
- the engine's core: the agent's inner state, every route to its own face and voice with its per-expression limits, the second "what if your face had stayed neutral" run and the safety net;
- the connection to Claude through your subscription, tested only against a fake Claude; it refuses real calls until you answer Q34;
- memory: a store that keeps only movement features and words (never raw audio or video), the retention job (waits for Q34 item 6), nightly replay within 1 hour and 2 GB (waits for your approval of a nightly schedule), and learning that never uses your smiles, attention or time as a reward;
- the test battery: predictions are written and sealed before each test runs; switching parts off, steering the inner state, shuffled comparisons, and a partner who only mirrors the agent; everything judged on the agent's inside, never on how its face looks.

**Two results worth knowing.** A trial run on made-up data (not evidence) flagged two things to watch once real recordings exist: a partner who only mirrors the agent makes the safety net intervene often, and with the quick echo switched off a small lip-pull link remains. And the idea from the last search, letting your face only rotate the agent's state, was checked independently and does not close the Q35 gap; Q35's options stand as written.

**What happens next depends on you.** The next steps run on your Mac (research/build/handoff.md). Before they can start: Q34 items 4, 5 and 10 and your OK for a few test calls to Claude. Speech waits for Q1. Day 1 waits for Q35, Q31–Q33 and the rest of Q34. Until then the loop checks for your answers every 15 minutes and continues the background search for a new core about once an hour.

## Report 11: the engine is being built; what you run next on your Mac (no answer needed beyond the open questions; 2026-11-26T23:58:22Z)

**Built and tested here** (200 automatic checks pass; one expected failure is the safety-net gap in Q35):
- the skeleton of the engine, every built-in setting in one locked table, and a check that refuses any emotion label in the code;
- the safety net that stops copying, matching the design's simulations exactly;
- the agent's inner state, every route from it to its own face and voice (the quick smile and laugh back at 0.45 s, the slow held route, its own appraisal, its own words-driven display), the second "what if your face had stayed neutral" run, and the checks that run while it is live;
- the review's fixes: one built-in reflex was over its budget and was shrunk to fit; the agent's reading of your words can now fall back after low-information remarks.

**Not built yet:** anything needing your Mac, its camera and microphone, the downloaded models, recorded conversations or Claude.

**What you run next:** research/build/handoff.md gives numbered steps for your Mac: install the tools, run the same checks there (`make ci`), then the first-week measurements (`make week0`), which time the face tracker, the speech recogniser, the agent's update loop, memory use, the network sandbox and the Claude calls. Each check writes its result to research/build/week0.md for you to send back. Some scripts were written from documentation and need a first run on your Mac to confirm them.

**What blocks what:**
- before the first-week measurements: Q34 items 4 (model downloads), 5 (your language) and 10 (offline after download), and your OK for a few test calls to Claude through your login;
- before speech: Q1 (the voice);
- before learning from recorded conversations: Q34 item 4 (the Seamless transfer), and Q30 if you want head, gaze or voice learned;
- before day 1: Q35 (the safety net's gap), Q31–Q33, and the rest of Q34.

## Report 10: the build core, and three questions it raises (Q30–Q32 below; 2026-11-26T21:23:14Z)

**What happened.** Following your answers, the main design was stripped of every rule written for a particular situation. The audit found 50 such rules, counting those carried over from earlier versions: 32 removed, 18 kept as allowed innate parts (body, reflexes, newborn expressions, the per-expression copy ceilings, general learning biases) or as learned parts (the laugh gate, now learned from recorded conversations, and Claude's word path). The built-in concern look is gone, as you asked.

**The independent check failed it on three narrow points, all fixable without a new rule, and a small revision is applying them now:**
- one more rule had been missed (the agent speaks again 1.5 s after its own unanswered question); it is being removed;
- the safety net let a copy of you delayed by 10 seconds to 4 minutes reach up to about a third above its limit; it now keeps a uniform margin below every limit, which brings them back under, without touching the quick smile and laugh back;
- several things the design said would be learned from recorded conversations cannot be, because the recordings you approved contain only face movements and words: no head, no gaze, no voice sound. See Q30.

**Not copying you still holds:** no route that copies you was opened, copying never becomes a state the agent settles into, and the quick partial smile and laugh back stay.

**What is lost until learned:** a clear concern look before anyone speaks (now at most a faint inner-brow raise), holding back a glad smile in the first seconds a mourner arrives, the greeting brow flash, holding back a chuckle at a laugh that ends bad news, and anything about head, gaze or voice sound (Q30).

## Report 9: the search for a genuinely new core, so far (Q28 below; 2026-11-26T19:52:45Z)

Since report 8, the search for a new core mechanism took two more steps, and neither found one.
- **A second reading pass** (7 sources: how the brain cancels the input its own movements cause, people who feel touch they only see on others, how brain circuits hold a lasting state, and how two known network designs were discovered). It gave three directions. All three reduce to known methods: an adaptive filter, a known kind of recurrent network, and a training goal rather than a mechanism.
- **A mathematical derivation.** It asked exactly which networks are unaffected by everything you do that the agent's own past predicts.
  - For any rich (non-linear) notion of "predicts", the only such networks ignore you entirely. That closes this direction for good.
  - For simple (linear) notions, the answer is a known method: an echo canceller in front of the network.
  - Either way, the property also erases "you responded to me", which you want the agent to feel.
  - Restoring that falls back on per-expression limits, which the main design already has.
- **Kept from it:** a test any design can be put through: replay a partner who only mirrors the agent and compare with no partner at all.

**Where this leaves the search.** Across this conversation every design and direction has turned out to be a recombination. The main design (Q27) is the strongest of them, with no known concrete failure left except the one gap stated in Q27. Some key papers could not be read because their sites are blocked from this environment (arxiv.org among them in the last pass).

## Report 8: a search for a new core, and one more gap in the main design (no answer needed beyond Q27; 2026-11-26T19:10:15Z)

**The main design** is with you in Q27. Its last check passed. A later critic found one gap in its safety net, stated in Q27: a route nobody listed that copied you 20–90 seconds late would not be caught. None of the design's own routes does this, and a one-line change closes it at build time.

**The search for a genuinely new core.** I read 18 more sources, among them work on path signatures, neural rough differential equations, normalisation in the brain, mixture-of-experts routing, and how lead and lag are measured between two people. The most promising idea: your face reaches the agent only through a signed measure of who moved first on each expression, so that copying you at the same moment, or holding an expression, gives nothing. It was written up as a design and critiqued twice.
- **It is not new.** The measure is a known one from brain-signal analysis, built for the same reason (to ignore simultaneous movement), and the network around it matches published types.
- **It fails concretely.** Its sign does not really say who led. Slow copying, over a minute or more, passes. Your speaking tempo and the agent's own choice of reply skip its limits. Its limits, set against your calibrated face, let an exact copy of a reserved person through.
- **It is held**, with four lessons kept for the next attempt: ignoring simultaneous movement alone is not new; comparing you with the face the agent would have made had you held still does stop it locking onto you; any limit must be measured against your raw movement and across delays of minutes; and routes that do not depend on your face at that moment, such as your tempo, need their own count.

**Reading on how people end a shared look of concern:** nobody holds the look; gaze shifts every few seconds; a concerned face is a short episode the comforter ends. This is kept for after your answer to Q27.

## Report 7: the main design goes to you as a build candidate, with one known failure (Q27 below; 2026-11-26T17:24:15Z)

**What happened since report 6.** The main design went through revisions 7, 8, 8.1 and 8.2. Each round of critics found only narrow problems, and the core limit (the agent may know your face fully, but every path to its own face is capped per expression) has held since revision 6. Revision 8 added:
- a laugh gate that waits for your words, so "I got fired, haha" is not laughed back;
- a graded look of concern from the agent's own judgement, which never reads the brow it moves;
- a whole-system check that runs the agent a second time with your face set to neutral.

**The one part that kept failing.** The concern look must not become a loop in which you answer the agent's concerned face and it answers yours. Three ways of ending such a loop failed in turn:
- a short test of whether your face follows the look;
- a test that grew rarer over time;
- a fixed 3-minute limit that is reset by your voice or breathing.

The third fails because speaking a few slightly soft words every few minutes keeps resetting it.

**Now.** A narrow revision 8.3 is being written: only your distress words or sobs can keep the look going; voice and breathing can stretch the limit to 10 minutes but never past it. It got one quick check, which passed with no concrete failure (2026-11-26T17:57:02Z; see Q27). Before that check the design is put to you in Q27, with the failure stated plainly, because the core has no other known failure and the remaining question is how the concern look should behave, which is your call.

**The second design** (running the agent again with your face set to neutral) stays held: its check now lives inside the main design.

## Report 6: one design refined six times, a second design, and what is left (no answer needed, 2026-11-26T10:19:53Z)

**Where things stand.** Two designs are alive.

**The main design.** Its central idea: the agent may know your face fully, but every path from what it knows to its own face and voice is limited per expression. Smile and laughter can come back quickly, up to a built-in ceiling, but it can never copy your whole face or get stuck copying you. Over six revisions the critics found leaks and each revision closed them:
- your conversation rhythm leaking in;
- slow drift over weeks;
- face and voice moving together;
- copying creeping in through learning.

In the latest checks no channel goes above about 0.6 of its ceiling at any time scale, from 2 seconds to across sessions.

Along the way it gained:
- positive feelings that are satisfied, not endless;
- care that learns from your words and choices, never from rewarding your face;
- speaking first when you are silently sad;
- Claude calming it by naming what it feels;
- reading quiet people by their own range of expression;
- no smiling at grief;
- a concern look within 2–4 seconds of seeing distress;
- all of it working through your subscription.

**The second design.** It runs the agent a second time with your face set to neutral, so everything that differs is "what came from you". That idea, a known security technique applied to a self-model, is now folded into the main design as a whole-system check. The second design itself was too hollow to build: nothing in it turned its state into expression.

**What the last critiques found** (all narrow, none in the core limit):
- the new whole-system check can misbehave when it is actively limiting;
- a mirroring partner can hold the concern look on;
- the fast laugh echo is blind to context, so it laughs back at a grieving person's nervous laugh;
- the concern look cannot return for a minute if crying starts again;
- one line leaks the agent's focus into Claude's history.

**Next.** A seventh revision closes these. Following your note, the situational ones are handled through Claude's judgement, learning from recorded conversations, and stronger learning from distressing moments, not hand-written rules. If its critics then find no concrete failure, it comes to you as a build candidate: a combination of existing mechanisms, stated plainly.

**Your open question:** Q24 (the concern look before words). The critic adds that the look is currently on or off; the next revision will grade it by the agent's own judgement.

## Report 5: one design revised twice, and a question about novelty (Q21 below; 2026-11-26T06:31:55Z)

**The design.** The seventh design puts one built-in limit, the same whichever way the agent learns, on every path from the agent's inner state to its own face and voice. Two revisions followed.
- **First version.** It hid your face from the agent's mind behind heavy noise. The critics showed this stops caring as well as copying: it would never notice you were sad. Speech rate, laughter in the transcript and head and gaze mirroring also leaked.
- **Second version.** The agent knows you fully: its slow inner state follows your held expression almost perfectly. Every path to its expression is bounded, and in its own checks held copying fell from 0.91 to 0.09. This separation of knowing you from moving toward you works, and it carries forward.
- **The critics still found:**
  - the slow state's knowledge reaches the fast face through an unbounded side input, so the agent's pitch follows yours at 0.9;
  - the limit added against slow copying works in both directions, so the agent is muted, held within ±0.15 whichever way it would move;
  - the agent has no positive feelings: good news and warm moments leave it unmoved;
  - it never speaks first;
  - its care learns to prefer drafts that make you look happier, which is a form of flattery.

**What comes next.**
- Read on three gaps:
  - satiable positive drives: wanting good things, not only avoiding bad ones;
  - care that learns to actually help without being rewarded for how you look;
  - how and when a listener takes the initiative.
- Then a third revision:
  - a one-sided limit on the slow paths too;
  - every side input inside the limit.

**Still no design to choose from.**

## Q21. Should a design with no known concrete failure be put to you even if it combines existing mechanisms? (asked 2026-11-26T06:31:55Z; work continues meanwhile)

**Why this comes up.** Eight designs so far, and the critics have judged every one a combination of existing mechanisms. Your rule, as last written, is that a design with no known concrete failure goes to you as a candidate to build. The brief also asks for a genuinely new core mechanism. The two can conflict: the current design may soon have no concrete failure and still be a combination.

**Options:**
- **Put it to you, with the novelty verdict stated plainly** (my recommendation). You decide whether a sound combination is worth building as a first testbed, while the search for a new mechanism continues in parallel.
- **Hold it until a design is also new.** Only a design judged new reaches you.
- **Something else:** tell me the rule.

**What it blocks:** nothing now. It matters only once a design clears the concrete-failure check.

**Answer (operator), 2026-11-26T08:41:00Z: yes.** A design with no known concrete failure is put to the operator, with its novelty verdict stated plainly.

## Report 4: two more reading rounds and a sixth design (no answer needed, 2026-11-26T04:48:22Z)

**What was read.** Seven readers, about 45 sources. This session's network first allowed no paper sites. A personal environment for this project now allows the main open-access ones. Some sources were still unreachable: where a reader used a later paper that restates the results, its note says so, and nothing unread is cited.
- **How people avoid copying over long conversations.** They don't couple less: on the same channel they are less alike than chance at some timings and more alike at others. Disagreement flips the direction. Pairs actively avoid repeating the pattern they just made together. Shared smiling comes mostly from reacting to the same thing.
- **How the brain keeps imitation from turning into copying.** It reads the other's face in its own muscle coordinates but keeps it in a separate "theirs" slot. It tags each movement as "mine" or "theirs", and the situation decides how much "theirs" may reach its own face.
- **Mathematics for limits that hold over all routes at once.** Networks whose stability and per-channel limits are built in, so learning can't break them. Privacy-style budgets that every output draws on together. Limits on how many bits per second the partner can pass to the agent.
- **What tells copying from its opposite.** No information measure can: copying and doing the opposite carry exactly the same information. Copying is one extreme corner of all the ways two faces can be related, and doing the opposite is the other.

**A sixth design: a fast part you reach and a slow part you can't drive.** Your face reaches only a fast, always-settling part with built-in limits. Moods sit in a slow part that you can change only through a small budget of events.
- **The critics found:**
  - its moods last about half a minute under its own noise, not hours;
  - the slow part can still track your held face, matching it at about 0.9 on one-minute averages;
  - Claude's draft choice and the voice had no limit;
  - it is a combination of known parts.

**The pattern, now seen six times.** Every design limits routes one at a time, and copying comes back through a route it didn't count. This round points to a two-part answer that no design has tried yet:
- **one budget over everything your face can influence**, which closes the counting problem;
- **a separate one-sided limit against moving in step with you** on each channel, measured over the whole path from your face to the agent's, which closes the direction problem. Responding in the opposite direction stays free.

The open problem is building a network that satisfies the second limit by construction. That is the next design.

**Still no design is ready for you to choose from.**

## Report 3: the third round of critiques (no answer needed, 2026-11-26T02:08:03Z)

**What was done.** Independent reviewers, none of whom wrote the designs, checked the three newest designs step by step. They checked 144 proof steps in all: 81 hold, 40 have gaps and 23 are wrong. The work moved to a cloud session; a usage limit paused it for about nine hours, and it resumed on its own.

**The three designs reviewed, and what each found.**
- **The partner as a learned regulator** (third version).
  - **What improved:** your face no longer reaches the agent's same expression directly, and every route has a built-in limit.
  - **What fails:**
    - the term that comforts you has a limit on its size but not on how fast it changes, so the agent can again fall into one of two stuck states;
    - the smile limit, once a missing "relief smile" is counted, is above the design's own copy line;
    - its comfort can't tell your unusual happiness from distress, and it gives up on distress that lasts.
- **Reading you through the agent's own body** (second version).
  - **What improved:** much milder than before.
  - **What fails:**
    - one learned number still moves a group of channels (social smile, brows, head, pitch) all the way to copying;
    - if your face follows the agent's after more than about three seconds, the agent learns to follow you.

    It also turns out to be active inference underneath, a framework you excluded as a core.
- **Persistent states whose existence the agent's own needs decide** (new).
  - **What improved:** it is the only design so far where your face reaches the agent only as brief built-in events, each with a fixed limit and no single strength setting.
  - **What fails:**
    - events your face sets off indirectly, through what the agent makes of the conversation, add enough routes to copy the whole face;
    - how often you trigger events works as a strength dial;
    - your held expression levels still leak in.

**All five designs are now critiqued and on hold. All are combinations of existing mechanisms.** None is ready for you to choose from, so there is no choice to put to you yet.

**The pattern.** Each new design closes the direct route from your face to the agent's face, and copying comes back through an indirect one:
- a comforting loop;
- a shared learned estimate;
- the agent's own interpretation of events.

The next reading round goes after this directly. It looks for mathematics that bounds what *all* routes together can carry, not each route one at a time. The candidates are bounds on how much information a whole system can pass, and structures where copying is impossible by symmetry rather than by tuning. It will also read on how people avoid falling into copying over long conversations.

## Report 2: the second cycle, and a question about the "no single setting" rule (2026-11-25T14:40:05Z)

**What was read.** Five more readers, about 65 sources:
- **Reading a partner's face as information** about the situation, judged against one's own concerns, rather than as a signal to pass on. This is how people seem to work, and it explains why responses are handled per expression and can flip sign.
- **Telling "they respond to me" from "I follow them".** A standard statistical fix exists: the agent uses its own small random variations as a handle on cause and effect.
- **How a frozen Claude can be shaped without words or numbers.** Choosing among drafts, and choosing which past conversation snippets it sees.
- **The emotional voice and conversational timing.** Replies come within about 0.2 seconds, so the agent must predict when your turn ends.
- **Agency, coping, and wanting versus liking.** All of these can come from one learned model of what causes what.

**Designs.** One new design and one revision:
- **New: reading you through the agent's own body.** Your face is only evidence. The agent explains it with its own model of how its own face shows its own feelings, then responds with its own judgment of the situation.
- **Revised: the partner as a learned regulator.** It blocks direct copying and adds a declared, brief, built-in smile and brow match.

**What the critiques found.**
- **Both still contain the flat-to-copy setting on the smile and frown channels,** in slower or subtler forms.
- **Both had a piece that conflicted with your rule against rewarding your expressions:**
  - one steered your face toward the agent's own resting face;
  - the other scored Claude's drafts by how you would feel.

  Both pieces are withdrawn. Your face may only ever be evidence, never something the agent drives.
- **The tally:** 17 designs and sketches so far, and every one has, somewhere, a quantity that takes the agent from flat to copying.

**Why this keeps happening, and a question for you (Q18 below).**

## Report 1: the first read–design–critique cycle (2026-11-25T13:25:38Z, no answer needed)

**What was read.** Ten readers covered about 125 published sources, each with a note and a one-line index entry. The biggest findings:
- **Your dial question is answered by the literature.** When people respond to a familiar or liked partner, the shape of the response changes, not just its size. Each expression is handled separately:
  - smiles are returned almost always, except to rivals;
  - sadness is mirrored only for people on one's side;
  - disgust is never mirrored;
  - some responses reverse: smiling at a partner's anger when cooperating.

  A fast automatic match comes first, and the effect of context arrives 2–4 seconds later. Partner history is learned within minutes.
- **Coordination between people is not one strength setting either.** Whether two people move together or opposite is separate from how strongly they are linked, and it differs by channel (in couples, heart rate and skin conductance can be linked in opposite directions). Roles emerge and swap. A close partner acts as a learned regulator. The same holds for voices: loudness converges, pitch adjusts only locally, and voice quality converges slowly.
- **Published listener-face and avatar systems fail at both ends of that dial:**
  - they copy the speaker, which people notice and trust less;
  - or they go flat, which the challenge scores reward;
  - the partner barely matters: raters cannot tell when it is swapped;
  - none has a lasting internal state.

  The full table is in research/foundations/known-failures.md.
- **The face.** The face has separate emotional and deliberate driving routes. What is innate is muscle patterns (newborns smile in their sleep), not emotions. Copying is learned from being imitated, and it can be reversed by an hour of practice.
- **Memory.** A temperament and a relationship with you can plausibly form from a few hours a day with nightly replay. The piece that carries "specific to you" is feeding the context of each memory back in during replay.
- **Claude.** Through your subscription, no continuous signal can be fed to Claude. What the state may do is choose among Claude's drafts and choose which real past conversation snippets it sees. That reweights text without writing it, with a proved ceiling on how much it can shift each reply. When needs are met, the influence switches off.
- **How breakthrough mechanisms were found.** Attention and the Transformer would themselves fail your "list every part" test. What made them new was a measured failure followed by a principle that removed a setting someone would otherwise have to tune.

**Which designs exist.** Three, written independently to your mathematical-depth standard:
- **The two people as one mathematical structure.** How each body connects to the shared space of expressions is learned per expression.
- **"Whose" kept apart from "what".** Like the position encoding in language models, responses depend only on the relation between the agent's frame and the partner's.
- **The partner as a learned regulator.** The partner never pushes on the agent directly; it only selects among the agent's own ways of calming or redistributing its internal state.

**What the critiques found.** Independent reviewers checked every proof step by step.
- **All three still contain the flat-to-copy setting,** each in a new disguise:
  - in the first, a "ceiling";
  - in the second, a learned strength that works out to between 0 and 1;
  - in the third, a property that holds only when the agent has no needs.
- **Many proof steps failed:** 23 of 83 items were errors.
- **All three are combinations of existing mechanisms,** as their own authors had said.
- **Two lessons carry forward:**
  - (1) any map that carries the partner's face into the agent's face, learned or tuned, ends up with this setting;
  - (2) learning "who responds to whom" from experience is easily fooled: the agent can mistake its own following for the partner responding.

**What happens next.** Two readers are now working on the most promising way out the reading suggests:
- treating the partner's expression as information about the shared situation, judged against the agent's own concerns, rather than as a signal to pass on, which is how people appear to work;
- how infants and causal statistics tell "they respond to me" apart from "I follow them".

The three designs are held for revision, and new designs will follow from this reading.


## Q1. The S2 voice (voice identity) — open, 2026-11-24
S2 will speak through macOS speech synthesis (`say` / AVSpeechSynthesizer), which is local and takes per-word pitch, pitch range, rate and volume (research/affect/macos-speech-synthesis.md). Which installed voice the Bot uses is its voice identity. Not built until you pick one. Blocks: spoken output in S2. Does not block: S1, perception, the placeholder face.

**Note (operator; dated 2026-11-28 by the operator, recorded 2026-11-27T15:30:29Z):** still open; the operator will pick the voice later. Speech stays off until then.

**Update (2026-11-28T04:04:17Z): options for when you pick.** A reading pass on speech synthesis (research/new-core-search-11-synthesis.md) found that the voice plan already built is the right shape. Any synthesiser says the words in a fixed voice, then the engine re-renders the sound and sets pitch level, pitch range, loudness, rate, pauses and reply latency as six separate numbers, each under its own limit. Learned "style" controls, which move several of these at once and are learned from actors' emotional speech, are ruled out. The only choice left is whose voice it is:
1. **A Kokoro voice you pick by listening, or a blend of two, through the existing re-rendering step (recommended).** Free licence (Apache-2.0), runs on your Mac after one download, sounds more natural than most macOS voices, and no real person's voice is copied. Whether it is fast enough on your Mac is measured in week 0 (M5); if not, option 2 takes over.
2. **A macOS voice through the same step.** Works today with nothing to download and keeps the same limits. The compact voices sound robotic. Apple's terms for this use were not checked.
3. **Option 1, plus the engine writing Kokoro's own internal pitch, loudness and timing curves.** Probably the most natural intonation. It needs a small code change and a week-0 test, and still checks every limit after rendering. The voice is the same as option 1, so this can come later.
4. **A Piper voice.** Works and runs locally, but its code licence (GPL-3) and each voice's licence chain need auditing, and many of its voices are one recorded person. It offers nothing over option 1.
5. **A cloned voice of a real person, you included (not recommended).** It needs that person's consent and a recording. The open cloning models are non-commercial or controlled by emotion words. Your own voice would make the agent copy you in who it sounds like.
6. **Wait.** Speech stays off and nothing else is blocked.

**Note (operator, 2026-11-28; recorded 2026-11-28T14:53:34Z):** still open. The operator will listen to the Kokoro voices on his Mac and pick one.

## Q2. Upgrading the placeholder face (visual identity) — answered in brief.md on 2026-11-25; recorded, not built
S2 starts with a deliberately neutral procedural face drawn in three.js, using the 52 ARKit blendshape channel names. The only freely licensed (CC0) realistic rig found is TalkingHead's mpfb.glb (research/affect/talkinghead.md), a realistic human head. Using it, even untextured, sets the Bot's look. Not used unless you approve it or another look.

## Q3. Face-feature library version (data leaving this Mac) — decided by default, reversible, 2026-11-24
@mediapipe/tasks-vision 1.0.0 and later send usage telemetry (not video) to odml.pa.googleapis.com every 60 s; 0.10.35 has no such endpoint (research/affect/mediapipe-face-landmarker.md). Plan: pin 0.10.35, serve its wasm and model from the local server, and set CSP `connect-src 'self'`, so nothing leaves the Mac. If you would rather use a 1.x build and accept the telemetry, say so.

## Q4. How a separation call reaches you (outward-facing behavior) — open, 2026-11-24
An Affect Bot's separation-call subsystem can now decide, below Claude and without words, that it is bidding for contact after a long silence (one bid per silence, at most). Today the bid is only recorded and shown by `ailurini bots calls <bot>`. Showing it to you anywhere else — a macOS notification, a mark on the Bot's sidebar row, or a short message Claude writes into the thread — is outward-facing behavior and, for the sidebar, a visual element. Knox et al. 2025 (research/affect/knox-2025-harmful-traits-ai-companions.md) warn that agents that display need make users feel responsible for them. Which surface, if any? Until you pick, nothing reaches you unprompted.

**Update (2026-11-28T13:37:33Z): when the agent may speak first.** A reading pass on how companion AIs harm people over months (research/new-core-search-18-synthesis.md) found that nothing now limits how many times in a row the agent may speak into your silence, or requires you to be in view when it does. Options:
- **I0. As now:** no extra limit.
- **I1 (recommended). Only while you are in view:** it speaks first only while your face is in view, in at least half the frames of the last 10 seconds. It never talks to an empty room.
- **I2 (recommended with I1). At most twice in a row:** at most two turns of its own without a turn of yours, then it waits.
- **I3. Nothing outside a session:** nothing ever reaches you outside a session, permanently. This answers the original Q4 as "no surface".

**Answer (operator, 2026-11-28; recorded 2026-11-28T14:53:34Z): I0.** No hand-written limits on speaking first; when the agent speaks first comes from what it learns. Recorded as D104.

## Q5. Other raters, and facial EMG hardware (people outside this Mac; possibly a purchase) — open, 2026-11-24, needed no earlier than S5
evaluation.md finds two measures that cannot be done by the operator alone on this Mac:
- **Human-perception questionnaires** (Godspeed, Networked Minds) need several respondents; none supports a single rater. Using them means showing recordings of the Bot to other people, which sends the Bot's face and voice off this Mac and involves people beyond you.
- **Rapid facial mimicry** is defined in facial EMG (Dimberg & Thunberg 2012). Automatic AU coding of your face is the fallback S5 uses, but a null from it does not rule out mimicry. EMG needs hardware this Mac does not have.
Neither blocks S0, S1 or S2. Without them, S5 rests on AU-coded synchrony under a single-case design, and perception questionnaires are not used.

## Q6. May the project use Meta's Seamless Interaction recordings? (needed now: every new candidate is tested on them)

**What it is:** a public set of recorded two-person conversations, with each person's facial-muscle movements measured frame by frame. Its license allows research use but not commercial use (CC BY-NC 4.0).

**How it would be used:**
- It is downloaded onto this Mac only; nothing is sent anywhere.
- Only the facial-movement numbers and the transcripts are used. The emotion labels it also ships with are thrown away unread.

**Why it matters now:** all eight new core sketches test their first prediction on it. Without it, the candidates can't be compared on published data.

- **Yes, use it:** the new candidates are tested and compared on it. The project then can't be sold or used commercially while it depends on this data.
- **No:** I look for another published conversation dataset with suitable terms. Testing waits until one is found, and the closest alternative (CANDOR) has its own terms to check.

*[The Q2 note that was here, about the approved parody face, is unchanged: it affects S2 only.]*

**Answer (operator), 2026-11-25: yes.** Use the Seamless Interaction recordings under their non-commercial research terms, downloaded to this Mac only, using only the facial-movement streams and transcripts. I have no plan to use this project commercially.

## Q7. Where S0 stands, and whether you want to redirect it: status, 2026-11-25. Work continues without an answer.

**The gate.** The brief requires each candidate to meet the four expressive-structure items before it can be marked complete, and the comparison needs at least three candidates written to the standard. After three independent reviews of the shared test bed (research/foundations/sims/structure/VERIFICATION*.md), **neither viable candidate meets all four items**:

| | Content-dependent selection | Structure over a learned space | Dimensionality plus ablation | Richness from structure |
|---|---|---|---|---|
| **Costate** | Mostly met (myopic) | Partly. The need field is instantiated but its benefit is not shown; two attempts stood down. | Partly | Partly |
| **Robust regulator** | Partly (myopic by construction) | Partly | Partly | Shown in a toy (ES16) |

**What is solid:**
- Need-conditioned selection and attention beat fair low-dimensional ablations: ES1, ES8b, ES9.
- Per-person two-time-scale tracking helps: ES10b.
- Look-ahead beats myopic selection: ES12, 0.73×. This is the only result that separates the candidates.
- The Principle 6 constraints (D66 and its two amendments) remove engagement gradients in toys, with a measured price.

**What has not worked:**
- No world tested shows that a field of needs over a *learned* space pays.
- A no-learning threshold rule with innate self-fill beats every learned policy tested.
- The slow-costate time signature did not appear (ES17).

**Possible redirections, yours to choose if you want one:**
- **(a) Continue as now.** More toys toward the four items, then a fourth review.
- **(b) Interpret the requirement as "stated and shown where it pays".** Proceed to the comparison with the gaps documented. This would be your reading of the brief; I will not adopt it myself.
- **(c) Accept the gaps as findings.** The richness may need real data or a learned world model, not toy worlds. In that case S0 could end with a comparison that says so plainly.

Until you answer, I continue with (a).

**Q7 update, 2026-11-25, after the fourth review (sims/structure/VERIFICATION-4.md).**
- **A tie-breaking bug reversed one finding.**
  - Reply-conditioning alone does **not** stop the agent learning to raise its own expression to draw engagement; both learning arms do (0.69–0.78).
  - Only D66's outright exclusion of the agent's expression from every learned map blocks it. **That exclusion is essential.**
- **Costate's rollout over a library of base policies slightly beats the no-learning threshold rule when exploration costs are removed** (0.976, from a probe). With ε-exploration learning, it does not.
- **The slow-costate signature exists but is weak:** ρ ≈ 0.4, against the predicted 0.5.
- **Neither candidate meets all four items.** The options above stand. I continue with (a).

**Q7 update, 2026-11-25: new evidence since the last update.**
- **Richness from structure (item 4).** Against a fair full-state learned value, the candidates' per-need rule loses with 2 needs (1.36×) and wins with 8 needs (ES20b). *[corrected after VERIFICATION-5]* The "about 20×" came from an unstable baseline; with a stable one the advantage at 8 needs is about 1.4×. So the structure pays modestly, and more as needs multiply.
- **Tampering (D67).**
  - A drive that reads a resettable sensor is gamed on 99.99% of steps (ES21).
  - Both candidates now read the body only through innate event detectors, with no learned parameters inside the drive.
- **Still unmet for both candidates:**
  - the benefit of a learned *spill* space for needs;
  - Costate's slow-costate signature at its predicted strength;
  - a fully derived (non-myopic) selection rule in field worlds.
- **The options above stand.** I continue with (a).
**Answer (operator), 2026-11-25: none of (a), (b) or (c). Restart the core search.**
- Both remaining candidates (Costate, Robust regulator) are homeostatic regulators over a few body gauges, with affect read out of their values or prices. That is the "a few variables" design I rejected, now in mathematical form. The need fields added on top of them do not change that. Stop refining them in need-regulation toys (multi-need homeostasis, attachment over separations, sensor tampering).
- What I want from the core: emotion emerging as structure in a rich learned latent state, with that same state driving the face, the voice and what Claude says, and reading the other person through the agent's own body. Homeostasis is at most one input to that state, not the core.
- Explore genuinely new architectures, on the level of what attention and the Transformer were when they appeared: a new computational mechanism, not an existing framework (active inference, homeostatic RL, optimal control) with extra structure bolted on. Sketch several, from different lenses, before developing any.
- Judge candidates on published tasks, data and analyses used as published (brief.md, Evaluation). A self-made toy can illustrate a mechanism but is not evidence for completing a candidate or comparing candidates.
- Write future questions to me in plain language, with one line per option saying what happens if I pick it.

## Q8. Operator note on the pace of S0, 2026-11-25 (an instruction, not a question)
The divergence phase ended too fast: eight sketches and a pick of three in one tick. The core is the most important decision in this project, so slow down before converging. D69's pick of three stays provisional until all of the following are done:
- **Ground every sketch in the literature.** For each, find and read in the primary source the closest prior work in ML, neuroscience and dynamical systems, and state concretely what the sketch does that the prior work does not. A sketch that turns out to be an existing mechanism renamed is recorded as such.
- **Widen before narrowing.** Write more sketches from lenses not yet used, so that the pool is not only the eight from a single tick.
- **Critique round.** Independent subagents that did not write a sketch try to reduce it to an existing framework, and to break it on the risks the eight share (collapse into a delayed copy of the partner; a single hidden dial from flat affect to rigid imitation). Record each critique and the sketch's answer to it.
- **Then re-pick**, with the reasons written in research/foundations/sketches/README.md, and tell me in plain language whether the pick changed.


## Q9. Operator note: a new mechanism is still missing, 2026-11-25 (an instruction, not a question)
The three D69 candidates are not the new mechanism I asked for. Efference-keyed memory is attention or modern Hopfield retrieval plus fast-weight delta-rule writes, applied in a new key space. Contingency operators and coupled oscillators are existing mathematics. Surprise-gated re-noising is the closest to a new mechanism, but it still borrows diffusion. Keep all three as recombination baselines, not as the core, and change how the search is done:
- **Novelty test for every candidate.** List each computational part. If every part is an existing mechanism (attention, Hopfield retrieval, fast weights, recurrent or state-space models, diffusion, energy models, oscillators, linear operators, value or price readouts), the candidate is a recombination: record it as one, whatever the key space, the time scales or the naming. Only a computation that does not exist in prior work counts as a new mechanism, and its closest prior work must be read in full, not from abstracts.
- **Find the mechanism from failures on real data, as attention came from the fixed-vector bottleneck of sequence-to-sequence models.** First run the strongest published models for predicting a listener's face and voice reactions in face-to-face conversation (released code and weights only, run as published and runnable on this Mac; for example Learning to Listen, Ng et al. 2022, checked in its primary source. Meta's Seamless Interaction dyadic models are not released, per research/seamless-interaction.md, so they are not a baseline) on Seamless Interaction, scored with their published metrics and with the analyses in evaluation.md. Then write down, with numbers, exactly where they fail: for example carry-over with a returning partner, collapse into a delayed copy, no lasting state, flat affect, or misreading under context. Then design a mechanism whose reason to exist is one of those measured failures, and test it on the same data against the same baselines.
- **Keep Q8.** Ground, widen and critique before converging. A candidate is developed in full only after it passes the novelty test and names the measured failure it is meant to fix.
- Report to me in plain language: the baselines run, where they failed, and which failure each new candidate targets.

## Q10. Operator note: know this Mac's limits before planning work, 2026-11-25 (an instruction, not a question)
- Measure this Mac once, from macOS itself, and write research/machine.md: chip and CPU/GPU core counts (`system_profiler SPHardwareDataType`, `sysctl -n machdep.cpu.brand_string`), unified memory (`sysctl -n hw.memsize`), free disk on the volume holding this repository (`df -h .`), macOS version, and whether PyTorch MPS is available in this project's uv environment. Re-check free disk before any large download.
- Plan every dataset download, baseline and experiment against research/machine.md and state the budget in the plan: disk needed, peak memory, and expected run time on this Mac. Leave headroom: keep at least 20% of the disk free, and keep peak memory well below unified memory, because the operator uses this Mac for other work.
- Prefer a small pilot (a few hundred Seamless interactions, under 1 GB) before any full download, and download features only, as research/seamless-interaction.md describes.
- A baseline or model that cannot run on this Mac as published (unreleased weights, CUDA-only, more memory than this Mac has) is recorded as not runnable here, with the reason, and is not adapted or simplified to make it fit.
- No approval is needed for large downloads or long runs (the operator confirmed: 20 GB and 6 hours are fine, and he does not want to be asked about size or run time). Stay within the disk and memory headroom above, and record the budget in the plan.

## Q11. This Mac's disk is already below your free-space rule. ANSWERED 2026-11-25: floor lowered to 10% free (see the operator answer at the end of this section). Downloads may start.

**The situation:** your rule is to keep at least 20% of the disk free. The disk holding this project is 460 GiB, with **55 GiB free (12%)**. To reach 20% free, about 37 GiB more would need to be freed. Everything else in the plan (running published listener-reaction models and testing new designs on the conversation recordings) needs some downloads: model weights, plus a pilot of a few hundred conversations, under 1 GB of features.

- **Free up space yourself** (about 37 GiB or more): I then work within the rule as written, with pilots first.
- **Allow small downloads anyway** (for example up to 5 GB in total, features and model weights only): I run the pilot and the first published baselines now, and stop well before the disk gets tighter.
- **No downloads at all for now:** I continue only with reading and design work (prior work, more sketches, critiques). Running baselines waits.

Until you answer, I do only work that needs no downloads.

**Update after your note "no approval needed for download size; keep 20% of the disk free":** the disk is still at 12% free, so the 20% rule still blocks *every* download, even the 1.3 GB pilot of the conversation data. Everything that needs no new data is being done meanwhile (the shared test harness, the person-level splits, reading and critiques).
- **Free about 40 GiB:** I start the pilot immediately and screen many designs on it.
- **Lower the floor (for example to 10% free):** I download the pilot (about 1.3 GB) and later the full training features (about 28 GB; my earlier figure of 11 GB was too low) within that floor. At a 10% floor about 9 GiB is usable now, so the full training set would still need space freed.

**Answer (operator), 2026-11-25: lower the floor to 10% free.** Download the pilot and then the full training features within that floor. Re-check free disk before each download. This replaces the 20% figure in Q10 and research/machine.md.

## Q11. Operator note: build and evaluate as many architectures as possible, 2026-11-25 (an instruction, not a question)
Breadth is wanted. Generate and evaluate as many distinct architectures as this Mac allows, not three.
- **One shared harness first.** Before screening, build one evaluation harness on Seamless Interaction that every architecture runs through unchanged: fixed train/validation/test splits by person (no person in two splits), the same feature loader and block list, the published baseline metrics, and the analyses in evaluation.md. Fix and record the splits, metrics and pass thresholds before any architecture is scored, with timestamps from the system clock.
- **Screen widely, develop narrowly.** Many architectures (dozens, not a handful) get a short, equal-budget screening run on a pilot subset, with the same compute and data budget each, recorded in one table: research/foundations/screening.md (architecture, its parts, novelty-test verdict, which measured baseline failure it targets, scores, run time, peak memory). Only the strongest go on to full development and the critique round in Q8.
- **Sources of architectures.** New mechanisms from the measured baseline failures (Q9), the sketches already written, variations of each, and recombinations. Recombinations are screened too, as baselines; the novelty test decides only which can become the core.
- **Fairness.** Equal budgets, the same splits, no tuning on the test split, and the same number of hyperparameter trials per architecture, recorded. A screening result is a filter, not a claim; claims need the full protocol and independent recomputation.
- Within the disk and memory headroom in Q10. No approval is needed for download size or run time.

## Q12. None of the published "listener reaction" models can run here as published. How should the comparison be done? (needed before baselines run)

**The situation.** I checked ten published models that predict how a listener's face reacts in a conversation. None can run on this Mac, or on the conversation recordings you approved, without being changed:
- they all need an NVIDIA graphics card (CUDA);
- they need either raw audio and video, or a 3D face format the recordings don't include.

Your rule is not to adapt or simplify a published model to make it fit, so I have recorded them as not runnable.

**What can still be done here exactly as published:** the simple comparison methods and scores those papers use. These are:
- **"always the typical face"** (the median face);
- **"a random clip of someone else"**;
- **"the most similar past moment"** (nearest neighbour);
- **"copy the speaker"** and **"copy the speaker half a second late"**;
- **their standard accuracy, variety and timing scores.**

They work directly on the recordings' facial-movement numbers. The published papers also already report one telling failure: simply copying the speaker beat every learned model on their main timing score.

**Options:**
- **Use the published simple methods and scores, plus the failures the papers report:** I measure, on the recordings, where these simple methods fail, and design new mechanisms against those failures. This needs only the small pilot download (see the disk question).
- **Also run one learned model on a rented cloud GPU, as published:** a fairer test against real learned models. It means a new paid service, and the recordings' features would leave this Mac. I would ask again with the exact cost before doing it.
- **Allow me to adapt one learned model to the recordings' face format:** this would break your "don't adapt" rule. I would retrain it from its published code on the approved features, and clearly label it as adapted.

**Answer (operator), 2026-11-25: the first option.** Use the published simple baselines and the published metrics (REACT and Learning to Listen, as transcribed in research/harness/HARNESS.md), plus the failures the papers report. No cloud GPU, and no adapted learned models. Measure on the recordings where the simple baselines fail, including the flat-versus-copy dial, and design new mechanisms against those failures.

## Q13. Status: the independent critiques of the eight design sketches (no answer needed), 2026-11-25

**The pick changed.** Four reviewers who had not written the sketches checked each of the eight designs against your novelty test and read the closest published work in full. **All eight turned out to be combinations of existing mechanisms.** So none is a candidate for the core any more. That includes the three I had picked earlier. All eight will instead be run as comparison baselines.

**The useful finding.** All eight fail in the same way. In each design, a single setting decides how much of the other person's face goes into the agent's own face. Turned down, the agent goes flat; turned up, it copies. That is the "single hidden dial" you warned about. The published record shows a related failure: in a well-known listener-face challenge, simply copying the speaker beat every learned model on its main timing score.

**Next.** First measure this failure on the conversation recordings: how much copying, how flat, and whether a single setting explains it. Then design new mechanisms aimed specifically at it. The measuring needs the recordings, so it waits on the disk question (Q11).

## Q14. Status: four more design sketches, from new angles (no answer needed), 2026-11-25

**The pick did not change.** I asked for four more sketches from fields not tried before:
- how the immune system tells self from non-self;
- musical and theatre improvisation;
- animal signalling;
- robots that learn by acting.

Independent reviewers checked them. All four are again combinations of existing mechanisms. In three of them, one setting still runs the agent from flat to copying. In the fourth (improvisation), no setting is exposed, but how it is fitted to data plays the same role.

**What this suggests.** Across all twelve sketches, the flat-to-copy dial appears whenever the partner's face is carried into the agent's face by a learned or tuned connection. Before inventing more, I will check whether real people work this way:
- **Turning up or down?** When people meet a familiar person rather than a stranger, does their reaction to the other's face just get stronger or weaker? Then a single dial is true of people too, and the goal is setting it well.
- **Changing shape?** Or does it change which expressions they answer, and how? Then a new mechanism must reproduce that.

This check needs the conversation recordings, so it waits on the disk question (Q11).

## Q15. Operator note: stop the baseline-scoring track, 2026-11-25 (an instruction, not a question)
- **Do not re-measure what is already documented.** The failures of existing listener-reaction and dyadic face models are reported in their papers, in the REACT challenge reports and in published surveys and reviews of the field. Collect them from those sources, read in full, into research/foundations/known-failures.md, each with its citation and the evidence the source gives. Stop scoring the simple baselines (median face, random clip, nearest neighbour, mirror, delayed mirror) on Seamless as a step toward inventing; it is not a gate for anything.
- **Why:** face-matching scores (accuracy, diversity, synchrony of the listener's face) measure the surface of the output. They are the "looks right" criterion I rejected, and they say nothing about whether a learned internal state causes the face, the voice and the words. They must not steer the invention.
- **What the core is judged on instead:** the claims in brief.md and evaluation.md that test internal state, not surface: steering the state changes face, voice and words together and dose-dependently, lesions remove specific functions, and coupling to the partner beats surrogate baselines (E1 to E3). Surface metrics may be reported later as a side check, never as the criterion for choosing the core.
- **The human dial question (does a person's reaction to a familiar partner only scale, or change shape?)** is answered from the published literature on facial mimicry and familiarity first. Run it on Seamless only if the literature leaves it open, and say so.
- **Next:** with known-failures.md in hand, return to inventing mechanisms (Q9, Q11 breadth), aimed at the documented failures and at the flat-to-copy dial found in all twelve sketches.

## Q16. Operator note: the S0 process from now on, 2026-11-25 (an instruction, not a question)
This replaces the process steps in Q8, Q9, Q11 and Q15 (baselines first, shared harness, screening, measuring failures). The principles in brief.md, the novelty test, "no toy worlds as evidence" and the Mac budget still hold. S0 is now one simple cycle, repeated:

1. **Read as much research as possible.** Go wide and deep across every field that bears on the goal: affective and cognitive neuroscience, developmental psychology, face perception and mimicry, ML architectures and how new mechanisms were found, dynamical systems, embodied and social AI, and the known failures of existing systems (papers, challenge reports, surveys). Read primary sources in full. Write a note per source in research/ and keep research/index.md current. Each cycle should add substantially, not a handful of notes.

2. **Design a new architecture and the whole system from it.** Using what was read, design a new core mechanism and the full system around it: perception of the other's face and voice through the agent's own body, the latent state where emotion emerges, face and voice output, the coupling to Claude, learning by living, and memory and replay. Write it in research/foundations/<design>.md with equations, what is new against the closest prior work read in full, and its weak points. Have an independent subagent critique it (can it be reduced to existing mechanisms; does it collapse into flat-or-copy behaviour; what does it fail to explain) and record the critique and the answer.

3. **Repeat.** Each new cycle reads more, with the gaps the last critique exposed in mind, then revises the existing designs or writes new ones. Keep all designs in research/foundations/designs.md with a one-line summary, novelty verdict and main weakness each.

- No downloads or experiments are needed for this cycle. Testing comes later, once the operator picks designs to build, and judges internal state (brief.md, evaluation.md E1 to E3), not surface face-matching.
- After every few cycles, report to the operator in plain language: what was read, which designs exist, what is new in each, and what the critiques found.

## Q17. Operator note: mathematical depth is the standard for every design, 2026-11-25 (an instruction, not a question)
Mathematical depth was the operator's requirement from the start. A design described in words with a few equations attached is a sketch, not a design. The standard is the depth of mechanisms like attention or RoPE: RoPE is a precise object (rotating queries and keys by position) with a property proved from it (the inner product depends only on relative position). Every design in research/foundations/ must meet this:
- **A precise mathematical object.** Define the mechanism exactly: its spaces, operators, group actions, dynamics or algebraic structure, with every variable and its domain. Plain-language intuition comes first, but the object itself must be exact.
- **Properties proved, not asserted.** State the properties the design needs as theorems and prove them, or derive them carefully, with every step checkable. At minimum: that the design has no single setting that runs it from flat affect to copying the partner (or exactly what it has instead); that its drives are satiable where it has drives; how time scales from reflex to temperament arise from the structure; and what reading the other through its own body means as a mathematical statement.
- **Why existing mechanisms cannot do it.** Show mathematically, not by naming, why the property does not follow from the closest existing mechanisms (attention, Hopfield retrieval, fast weights, state-space models, diffusion, oscillators, linear operators). If it does follow, the design is a recombination.
- **Down to a buildable network.** From the object, derive a concrete network: how 30 Hz face streams, voice, transcript events and the agent's own body enter; how time and position are encoded (RoPE, ALiBi, continuous-time or state-space encodings, or a new encoding the object implies) and why; which layers in what order with sizes and parameter counts; training objectives and what is learned online versus in replay; and the latency and memory budget on this Mac (research/machine.md). Mark which parts carry the new mechanism and which are ordinary choices.
- **Critique checks the mathematics.** The independent critique must check each proof step by step and try to construct a counterexample, not only judge the idea.

## Q18. What exactly should "no single setting from flat to copying" mean? (needed for the next designs; work continues meanwhile)

**The situation.** Seventeen designs and sketches all failed this test. The reviewers' proofs show why.

Whenever your face can influence the agent's face at all, some quantity exists whose size decides how much. On any one channel, say smiling, turning that quantity from zero upward takes the agent from not responding to responding like you. That is true of people too: how strongly one person returns another's smile varies.

What the research says is different about people:
- that strength is set separately for each expression, by context and by the relationship;
- it can flip sign;
- matching is not a state people get stuck in.

What designs can reach is to make the setting learned, per expression, bounded and context-set, and to make copying a state the agent is pushed away from. No design can remove such a quantity entirely without also removing your influence.

**Options:**
- **Keep the rule as written:** no quantity anywhere may run a channel from flat to copy. Designs keep being judged as failing. I would read toward mechanisms where your face never reaches the agent's expressive channels at all, which may conflict with your mimicry principle (perceived faces drive the agent's own motor pathways).
- **Refine the rule** (my recommendation). No single quantity may run the *whole* face from flat to copy. Each channel's strength must:
  - be set separately per expression by context and learned relationship;
  - be able to flip sign;
  - stay under a built-in ceiling;
  - never let copying become a state the agent settles into.

  Designs would be judged against that, with each such quantity named and bounded.
- **Something else:** tell me the criterion you have in mind, and designs will be held to it.

**Answer (operator), 2026-11-26: refine the rule, as recommended.** No single quantity may run the whole face from flat to copy. Each channel's strength must be set separately per expression by context and learned relationship, be able to flip sign, stay under a built-in ceiling, and never let copying become a state the agent settles into. Name and bound every such quantity in each design. The original concern was one-dimensional designs, not the existence of per-channel strengths.

## Q19. Operator note: proofs need not be rigorous; critiques look for concrete failures; candidates go to the operator (2026-11-26T04:57:50Z; an instruction, not a question; updates Q17)
- **Proofs.** They do not need to be complete or rigorous; this is not a mathematics project. Each design keeps a precise mathematical object and a convincing argument for each key property. A design is no longer held for proof gaps or loose steps.
- **Critiques.** They focus on concrete ways the mechanism actually fails (for example, an uncounted route that carries copying), not on rigor.
- **Testing.** Correctness will be settled by building and testing, judged on internal state (steering, lesions, coupling beyond surrogates).
- **Candidates.** Once a design has no known concrete failure, it is put to the operator as a candidate to build.

## Q20. May the agent's inner state follow your face closely, as long as its own expression never moves toward copying yours? (asked 2026-11-26T05:41:07Z; work continues on the recommended reading)

**Why this comes up.** The latest design stopped copying by hiding your face from the agent's slow mind behind heavy noise. It worked against copying, but the agent then couldn't notice you were sad, couldn't learn how to respond to you, and couldn't care. The critics' lead is to separate two things:
- **knowing:** the agent's inner state models your face and voice richly (it knows you look sad, and for how long);
- **moving toward:** every path from that inner state to the agent's own face and voice passes through the built-in limit against moving in step with you.

**Options:**
- **Allow knowing, limit only the expression** (my recommendation). The inner state may follow your face and voice as closely as perception allows. The flat-to-copy rule (Q18) applies to every path from that state to the agent's expression, and is enforced by construction. This fits your aims of perceiving your emotion and reading you through the agent's own body, and it is how people work: we know exactly how the other looks without copying it.
- **Limit knowing too.** The inner state may carry only a noisy, bounded summary of your face, as in the latest design. The critics showed this makes the agent unable to care or learn you from your face.
- **Something else:** tell me the line you want drawn.

**What it blocks:** nothing is blocked. The next revision is written on the recommended reading and will be changed if you choose otherwise.

**Answer (operator), 2026-11-26T08:41:00Z: allow knowing, limit only the expression (as recommended).** Humans do mimic unconsciously, so partial, fast, per-expression matching within the Q22 ceilings must stay. Only whole-face copying and getting stuck in copying are ruled out.

## Q22. Two choices about how the agent's face responds to yours (asked 2026-11-26T07:36:40Z; work continues on the recommendations)

The latest design passes the strongest checks so far. Its critics raised two things that are your call rather than defects:

**1. One limit for every expression, or a limit set per expression?** Right now the agent's face may move toward yours by at most 0.10 of a full copy on every channel alike. Human data: smiles are returned almost always, sadness is mirrored for people on one's side, disgust is never mirrored. Your rule (Q18) asks for strengths set per expression.
- **Per-expression built-in ceilings** (my recommendation). For example, smile and laughter up to about 0.3–0.4 toward yours; sympathetic brow-raise at a sad face up to about 0.2; disgust, contempt and anger toward yours 0. Each ceiling is innate, and the actual strength within it is still learned per relationship and context and can flip sign. The agent would smile back at your laugh and show sympathy at a sad face. Copying the whole face remains impossible.
- **Keep one uniform 0.10 cap.** Safest against copying, but it never laughs because you laugh, and it shows no sympathy at a silently sad face.

**2. Should strong expressions follow your words or your face?** At present the agent's strong, lasting expressions follow what you say and its own body; your face moves it only within the cap.
- **Both, through the agent's own appraisal** (my recommendation). Your face and voice feed the agent's own judgement of the situation: you look shaken, so something happened to you. That judgement drives its own expression, which is not a copy of yours, within the per-expression ceilings above.
- **Words only.** Simpler and safest, but the agent reacts to what is said more than to you.

**What it blocks:** nothing. Revision 4 is written on the recommendations and will change if you choose otherwise.

**Answer (operator), 2026-11-26T08:41:00Z: both recommendations.** Each expression gets its own built-in ceiling. Strong expressions come from both words and face, through the agent's own appraisal.

## Q23. How the agent reaches Claude: your subscription or a paid API key? (asked 2026-11-26T08:24:59Z; work continues on the recommendation)

**Why this comes up.** The current design has the agent's state choose among several of Claude's drafts per turn. As written, it asks for six drafts in parallel with a set randomness, and that assumes features of Anthropic's paid programming access (an API key) that your subscription does not offer. A paid API key would be a new paid service, so the choice is yours.

**Options:**
- **Stay on your subscription** (my recommendation for now). The next revision drops the randomness setting and asks for fewer, differently phrased drafts within what the subscription allows. The state's influence on Claude is narrower, but nothing new is paid for.
- **Use a paid API key.** This gives full control over the number of drafts and their randomness, and lower latency, but it is a new paid service, and conversation text would go through it.
- **Something else:** tell me.

**What it blocks:** nothing now. It only matters at build time.

**Answer (operator), 2026-11-26T08:41:00Z: stay on the subscription.** Ailurini is built on Claude Code, so the engine must work through the subscription.

## Q24. Should the agent's face show sympathy before anyone speaks? (asked 2026-11-26T09:14:27Z; work continues meanwhile)

**Why this comes up.** You chose built-in per-expression limits (Q22), including a sympathetic brow raise up to 0.20 at a sad face. In the current design that limit is a fraction of a copy of your own brow. A silently sad or crying face moves its own brow only a little, so the agent's sympathetic brow comes out about 0.05, which is invisible. For about the first 26 seconds, until words arrive, its face stays near neutral at a silently sad or crying person.

**Options:**
- **Add a separate concern posture** (my recommendation). This is the agent's own built-in look of concern (inner brows up, softened eyes). It is triggered by its own judgement that you look distressed and capped on its own; it is not a copy of your face. It would show within a few seconds of seeing you sad, and copying stays ruled out, because the posture is the agent's own pattern whatever your face does.
- **Raise the brow limit toward 0.7 of a copy.** This also makes the brow visible, but it lets the agent mirror your brow much more strongly in general.
- **Keep it as is:** sympathy shows only once words arrive.

**What it blocks:** nothing. The next revision is written on the recommendation and will change if you choose otherwise.

**Answer (operator; dated 2026-11-27 by the operator, recorded 2026-11-26T20:40:42Z): no built-in concern posture; a concern face is learned.**

## Q25. May Seamless Interaction also be used to fit one part of the agent, not only to test it? (asked 2026-11-26T10:10:29Z; work continues meanwhile)

**Why this comes up.** You approved the Seamless Interaction recordings as a test bed (D70): downloaded to your Mac only, using only face-movement streams and transcripts, with the dataset's emotion scores dropped. The current design has one part, a general starting model of how faces relate to what people say about themselves, that would be fitted on those recordings before it adapts to you from your own words. That use goes beyond testing.

**Options:**
- **Allow fitting that one starting model on Seamless** (my recommendation). The same restrictions apply: your Mac only, face streams and transcripts only, emotion scores never read. Speakers are split so the parts used for fitting are never used for testing. The model learns no emotion labels; it relates face movement to people's own later words.
- **Test only.** The starting model is then built by hand or from the agent's own body model alone, and reads you less well at first.

**What it blocks:** nothing until building starts.

**Answer (operator; dated 2026-11-28 by the operator, recorded 2026-11-27T15:30:29Z): allow fitting that starting model on Seamless, under the same restrictions** (your Mac only, face streams and transcripts only, emotion scores never read, fitting speakers never used for testing). D94.

## Q26. Operator note: where situational appropriateness comes from (2026-11-26T10:12:04Z; an instruction, not a question)
Learning only from the operator would be too slow for rare situations. Situational appropriateness comes from three sources, none of them hand-written rules:
1. **Claude's regulation path.** Claude already knows social norms. It can reappraise and hold back the emotional route (brief Principle 4; the learned display rules in the face-pathway reading).
2. **Watching recorded people.** The agent learns how people respond to each other by observing recorded human dyads such as Seamless Interaction, from movement features only and without emotion labels, as an infant learns by watching.
3. **Innate learning biases.** General built-in biases make rare events learnable fast, for example stronger consolidation of moments when the partner seems distressed.

Fixes for situational failures are designed through these three sources.

**Effect on Q25:** source 2 answers it. Recorded dyads such as Seamless may be used for learning, not only for testing, from movement features only. D70's restrictions still apply: the operator's Mac only, face streams and transcripts only, the dataset's emotion scores never read.

## Q27. Build the main design? (asked 2026-11-26T17:24:15Z; work continues meanwhile)

**What it is.** A conversational agent whose face and voice come from an inner state that knows you closely but can move toward you only through built-in, per-expression, capped paths. Claude writes its words through your subscription and is never told the state. Full summary: the Build-candidate summary at the end of research/foundations/design-cayley-ledger.md.

**What you would get.** Your smiles and laughs returned within about a second (not at grief or a bad-news laugh), a look of concern within seconds of distress, strong expressions from its own reading of your words and face, replies in about 2 s, and every path from your face to its face named, bounded and switchable off for testing.

**Novelty, plainly:** a recombination. Every part exists already; what is new is how they are composed. No new core mechanism has been found; that search continues alongside (D82).

**Known failure: closed (2026-11-26T17:57:02Z).** Revision 8.2's check found that if you answer the agent's concerned look with your own face and also speak a few slightly soft words every few minutes, or breathe strongly in answer, the look could stay on indefinitely. Revision 8.3 closes this, and its independent check passed with no concrete failure: without distress words or sobs, the look is on at most 10 minutes at a stretch and at most about 82 % of the time, whatever your face, voice and breathing do. Silent faces alone still get at most 3 minutes on, 2 off.
- **Costs of the fix:** sadness shown only in your voice or breathing gets the look 10 minutes on, 2 minutes off.
- **What remains, judged acceptable:** if you sob, or name your distress, whenever the look returns, it stays on (93–100 % of the time). That is treated as real distress, not copying, since your words alone never start it. It is listed as a risk to watch in live tests.

**A gap found since, stated plainly (2026-11-26T19:10:15Z).** A later critic checked whether a delayed copy of your face could slip past the design's safety net. None of the design's own routes does. But the net's promise that any route nobody listed also stays under the limits holds only for delays up to about 5 seconds. A route nobody listed that copied you 20–90 seconds later would be left at about half to almost full strength. Making the net check delays up to 2 minutes would close this; that change would be made when building starts if you choose to build.

**Options:**
- **Build revision 8.3** (my recommendation; its check passed): building starts on the version with no known concrete failure.
- **Hold for more revisions:** no building yet; the critics keep working on the concern look and anything else they find.
- **Don't build this one; keep searching for a genuinely new mechanism:** the research cycle continues and only a new core comes back to you.

Q24 (the concern look before words) is still open and can be answered alongside; the build follows its recommendation unless you choose otherwise.

**What it blocks:** the start of building. Research continues either way.

**Answer (operator; dated 2026-11-27 by the operator, recorded 2026-11-26T20:40:42Z): build the core of revision 8.3 without the situation-specific rules** (see Q29): knowing the partner closely, every path to the agent's own face and voice capped per expression, the Claude coupling through the subscription, and learning. Close the 2-minute delay gap in the safety net at build time.

## Q28. Keep searching for a genuinely new core, or concentrate on building? (asked 2026-11-26T19:52:45Z; work continues on the recommendation meanwhile)

**Why this comes up.** You asked for a genuinely new core mechanism, on the level of attention. Two reading passes and a mathematical derivation since report 7 found none; every candidate reduced to a known method, and one whole direction was shown to be empty. The main design (Q27) is a recombination with no known concrete failure.

**Options:**
- **Keep searching in the background, alongside building** (my recommendation): if you answer Q27 with "build", building starts on the main design, and the search continues at a slower pace in new directions; anything it finds comes back to you as a candidate to replace the core later.
- **Keep searching full time:** every cycle goes to the search; nothing is built until a new core is found or you say otherwise.
- **Pause the search:** cycles go to finishing the main design for building and to the open questions; the search resumes only when you ask.
- **Widen the reading first:** allow the blocked paper sites (such as arxiv.org) in this environment's network settings, then keep searching; this is a change to what the cloud session can reach.

**Update (2026-11-27T04:49:16Z):** five search passes and a derivation found no candidate (report 13); the reasons look structural. The search now runs once every three hours. Tell me to stop it, keep it, or widen the reading.

**Update (2026-11-27T07:59:14Z):** it is now argued that per-expression limits cannot be avoided by any core, so the search, if it continues, looks for novelty elsewhere (how the inner state is built and learns) and takes the limits as given.

**Update (2026-11-27T11:22:20Z):** a sixth pass read seven sources on how a learned inner state is organised (layered time scales in learned models, how emotion is laid out in brains and image models, learning one's own body state from heart and wearable signals without labels). Every direction reduced to known methods again; what emerges in all seven is set by the training objective, the data and the time-scale layout, so a new core here would have to be a new objective, not a new operator. Three small refinements to the build core's slow state were noted, not adopted (research/new-core-search-6-synthesis.md).

**Update (2026-11-27T14:28:53Z):** a seventh pass read eight sources on training goals (predicting one's own senses, curiosity, keeping options open, learning progress). A short rule came out of it: a training goal keeps your reactions out of how the agent learns its expressions only if it scores nothing you can move. Goals that only shape the inner state pass; every curiosity, options or learning-progress goal fails once a partner is present, and the fix for that is the shadow run the build core already has. Nothing new enough to count; the most useful product is a typed own-body prediction goal for the build core's inner state (research/new-core-search-7-synthesis.md).

**Update (2026-11-27T18:21:30Z):** an eighth pass read seven studies of how infants learn to respond to a caregiver without copying. The finding: babies are not protected from copying by how they learn; they learn what to show from how the caregiver changes their own state, which is exactly the route the agent must not have, and with a withdrawn or low caregiver they converge on the caregiver's state. Ordinary babies are protected by the caregiver, who mirrors selectively, marks the mirroring as not her own, and answers only partly contingently. In the engine the per-expression limits play that role. Nothing new enough to count; the products are refinements to tests (research/new-core-search-8-synthesis.md).

**Update (2026-11-27T21:33:41Z):** a ninth pass read seven studies of how infants (and young marmoset monkeys) learn their own sounds from a parent's responses. In every one, what shapes the young one's output is how the parent's response follows its own output, which is the route the agent must not have; marmoset parents steer their young by timing alone. The version that keeps the parent out (responses not tied to the young one's output) teaches nothing partner-shaped in any study. Nothing new enough to count; the product is one more test for the battery (responsive versus unrelated replies, and what the agent does when responsive replies stop). Nine passes have now found no candidate; Q28 still asks whether to keep searching (research/new-core-search-9-synthesis.md).

**Update (2026-11-28T00:50:12Z):** a tenth pass (seven sources on networks with proved limits on how strongly they respond to input) found no new core, but a useful build component: learned parts with a proved per-expression limit on following you (see the Q35 note). Ten passes, no new core.

**Update (2026-11-28T06:44:51Z):** passes 11–13 found components, not a core.
- **Pass 11, the voice:** see the Q1 options.
- **Pass 12, faster detection for the safety net:** see the Q35 note.
- **Pass 13, how fast people's reactions to a partner become specific to that partner:** about 30 pairings, roughly 15 minutes, are enough to stop returning a disliked partner's smiles. The agent's current learned part gets there in the right direction, but over about 60 sessions instead of minutes. A within-session trace, read from your words and presence and never from your face, could close that gap. It would only ever turn the agent's smile return down, never up. It is a proposal only, not built or checked.

Thirteen passes, no new core (research/new-core-search-13-synthesis.md).

**Update (2026-11-28T08:06:36Z):** an independent check of the pass-13 sketch found one serious flaw. If the within-session record also set the agent's fast smile return, a slow change in your mood could turn that return into a held copy of you, and only the safety net would catch it. So the record may only shape which of the agent's own displays it chooses, never the speed or size of its smile return. Your face could also still reach the record indirectly, through the agent's own words. Both are written down with general fixes; nothing is built (research/new-core-search-13-synthesis.md §9).

**Update (2026-11-28T09:17:22Z):** a fifteenth pass read how people's voices come to resemble a partner's over a conversation. Loudness, speaking rate and pauses move toward the partner's a little. Mean pitch mostly stays a person's own. The effect varies widely between people. The agent already moves its voice with your changes from your own usual level, within each setting's limit. It deliberately does not drift toward your habitual level, because that would be a copy of you; this is kept as a testable difference from people. A study with a robot that matched children's voices found more smiles but no closer feelings and worse recall, which is why the agent must never learn its voice coupling from your reactions. No change proposed; fifteen passes, no new core (research/new-core-search-15-synthesis.md).

**Update (2026-11-28T10:42:15Z):** a sixteenth pass read on what the agent's nightly learning should replay most. Sleep does not favour bad memories overall, and it does not take the charge out of hard memories. What decides what gets replayed is how useful it still is. The agent's current rule gives its own hard moments four times the weight, every night for 30 nights, so it risks dwelling on hard days. Better rules are recorded but not built. The pass also found a real fault: as written, that weight could read your face, which would let your face shape what the agent learns. I fixed it so the weight reads only your words, and all checks pass (D100). Sixteen passes, no new core.

**For the nightly schedule you still need to set:** the evidence does not make the hour matter. What matters is one learning block a day, run between sessions. The options:
- **Overnight in idle hours.** This needs the Mac left on.
- **Soon after the day's last session.** The agent learns the same thing earlier, and this suits a Mac you shut at night.
- **After every session.** Not recommended: nothing supports it, and it changes what the learning rates mean.

**What it blocks:** nothing now.

**Answer (operator; dated 2026-11-27 by the operator, recorded 2026-11-26T20:40:42Z): keep searching for a new core in the background, alongside building.** The operator will allow arxiv.org in this environment's network settings.

**Answer (operator, 2026-11-28; recorded 2026-11-28T14:53:34Z):** keep searching, but at most one search pass a day. Recorded as D104.

## Q29. Operator note: no situation-specific rules (dated 2026-11-27 by the operator, recorded 2026-11-26T20:40:42Z; an instruction, not a question)
Stop fixing critique findings with rules for particular situations, for example the concern-look clocks of 180 s, 120 s and 600 s, the laugh gate that waits for words, the mourning arrival cap, and special heads for particular user types. That is hand-coding behaviour, which the brief forbids.
- **Innate is allowed only for:** the body, reflexes, the muscle patterns newborns have, and the per-expression copy ceilings.
- **Situational appropriateness comes only from** the three sources of Q26: (1) Claude's regulation path, which knows social norms and can hold back the emotional route; (2) learning how people respond to each other by observing recorded human dyads such as Seamless Interaction, from movement features only, without emotion labels; (3) general innate learning biases that make rare events learnable fast.
- **Required:** list every situation-specific rule in revision 8.3, and remove it or justify it as one of the allowed innate items.

**Operator note (2026-11-28; recorded 2026-11-28T14:53:34Z), binding:** the no-hand-coded-rules principle applies to the agent's outward behaviour and to Claude's instructions too, not only to the engine below Claude. Do not propose behaviour rules as recommendations. Recorded as D104.

Earlier recommendations this withdraws:
- Q36 B and C (bans in Claude's text);
- Q4 I1 and I2 (limits on speaking first);
- Q37 U1 and U2 (limits on use);
- pass 18's Rule M wording, as a rule about behaviour.

Guards on what data reaches what (types and tests), and limits the operator sets himself, are not behaviour rules.

## Q30. May the agent learn from the head, gaze and voice sound in recorded conversations, not only face movements and words? (asked 2026-11-26T21:23:14Z; work continues meanwhile)

**Why this comes up.** You approved recorded conversations (D70) for face-movement streams and transcripts only. With your rule that situational behaviour must be learned, not written (Q29), everything about the head, gaze and voice now has no source: nods at the end of your turn, the tilt of a concerned face, looking away and back to take turns, a quieter voice when concerned, how a laugh sounds. These stay at their built-in reflex level or are absent.

**Options:**
- **Add head pose and gaze** (my recommendation): movement streams only, from the same recordings, on your Mac, no labels read. Nods, head tilts and gaze for turn-taking become learnable. Voice stays as now.
- **Add head pose, gaze and voice features:** pitch, loudness and timing as numbers (no recognised words beyond the transcript, no emotion scores). The voice also becomes learnable; more data stays on your Mac.
- **Keep face and words only:** the agent's head, gaze and voice keep only their built-in reflexes until it learns them from living with you.

**What it blocks:** the learned parts for head, gaze and voice; the rest of the build goes ahead.

**Answer (operator; dated 2026-11-28 by the operator, recorded 2026-11-27T15:30:29Z): add head pose, gaze and voice features** (pitch, loudness and timing as numbers), on your Mac only, no labels. No recognised words beyond the transcript and no emotion scores. D95.

## Q31. Should the agent be unable to learn to show anger, disgust or contempt? (asked 2026-11-26T21:23:14Z; work continues on the current design meanwhile)

**Why this comes up.** The design keeps a built-in ban on the agent ever learning to show anger, disgust or contempt on its own face. Copying those from you is already blocked by their zero copy limits. The ban on its own displays is not one of the allowed innate items, so it is your choice.

**Options:**
- **Keep the ban** (my recommendation, and the independent checker agrees): the agent can feel and say it is upset, through Claude, but its face never shows anger, disgust or contempt toward you.
- **Remove the ban:** these displays can be learned like any other, still never copied from you.

**What it blocks:** nothing now.

**Answer (operator; dated 2026-11-28 by the operator, recorded 2026-11-27T15:30:29Z): keep the ban.** D96.

**Answer reversed (operator, 2026-11-29; recorded 2026-11-29T12:31:47Z): remove the ban.** Do not ban any expression. The agent may learn to show anger, disgust and contempt of its own, like any other display. Only copying them from you stays impossible, through the zero copy ceilings and the safety net. D108.

## Q32. Are any of the lost behaviours needed from day 1? (asked 2026-11-26T21:23:14Z; work continues meanwhile)

**Why this comes up.** Without situation-specific rules, these are absent until the agent learns them: a clear concern look before anyone speaks; holding back a glad smile in the first seconds a mourner arrives; the greeting brow flash; holding back a chuckle at a laugh that ends bad news. Each could come back only through one of the three allowed sources: Claude's judgement, recorded conversations, or a general learning bias.

**Options:**
- **Accept the losses; they are learned over time** (my recommendation): nothing hand-written comes back.
- **Name the ones you need early:** each will be designed through one of the three allowed sources only, and stated plainly if none can carry it.

**What it blocks:** nothing now.

**Answer (operator; dated 2026-11-28 by the operator, recorded 2026-11-27T15:30:29Z): accept the losses; they are learned over time.** Nothing hand-written comes back. D96.

## Q33. Should the agent's own brow rise at your words of need? (asked 2026-11-26T21:36:34Z; work continues on the current design meanwhile)

**Why this comes up.** You removed the built-in concern look (Q24). The design still has a built-in newborn-style reaction of the agent's own distress: when your words tell it you need something, its care rises and its face briefly shows its own distress, an inner-brow raise of up to +0.45 with drooping lids and a lower voice, for a few seconds. The checker judged this an allowed innate reaction (newborns cry at another's cry), not a rule for a situation, but noted it is close to what you removed.

**Options:**
- **Keep it** (my recommendation): the agent shows a brief distress of its own at your words of need from day 1; a lasting concern face is still learned.
- **Remove it:** the agent's face does not move at your words of need until it learns to; Claude's words carry its concern until then.

**What it blocks:** nothing now.

**Answer (operator; dated 2026-11-28 by the operator, recorded 2026-11-27T15:30:29Z): keep it.** D96.

## Q34. Decisions the build needs before it runs on your Mac (asked 2026-11-26T21:47:29Z; coding proceeds meanwhile, nothing below is used until you answer)

The build specification (research/build/spec.md, §6) lists what needs you. Q30–Q33 above, and the earlier Q1 (voice engine) and Q2 (the face stays a neutral placeholder), still apply; speech stays off until Q1 is answered. In addition:

1. **Conversation text to Anthropic through your login.** The agent sends your transcribed words, and up to 3 short snippets of past conversations as memory, to Claude through your Claude Code subscription. **Recommended: allow**; without it the agent has no Claude. Option: allow without past snippets (it forgets earlier conversations in what it says).
2. **About 450 Claude calls a day** on your subscription in regular use. **Recommended: accept**, with a daily cap you can set. Option: a lower cap (slower replies when it is reached).
3. **Turn off non-essential Claude Code traffic** (telemetry and similar) for the engine's Claude sessions. **Recommended: turn it off.** Option: leave the defaults.
4. **Downloads to your Mac:** speech and face-tracking models (about 2–4 GB) and the Seamless recordings (about 16.6 GB passes through, about 1.5 GB of face streams and transcripts is kept, under D70). **Recommended: allow.** Option: models only (nothing is learned from recorded conversations until allowed).
5. **Your conversation language.** The streaming speech recogniser covers English and French only. **Tell me the language**; for any other, a slower recogniser is used; the quick laugh back never waits, but at a laugh that ends bad news it runs a little longer before the words can soften it.
6. **How long live features are kept on your Mac** (face streams and transcripts of your conversations, used for replay at night). **Recommended: 30 days**, then only what replay consolidated. Options: 7 days, or until you delete them.
7. **Your Claude account's setting for training on conversations** (added 2026-11-26T21:56:05Z). The engine's text goes through your login, so your account's privacy setting decides whether Anthropic may use it to train models. **Recommended: check it and turn training use off** if you do not want that; it is your account setting, not something the engine changes.
8. **Paid overage** (added 2026-11-26T21:56:05Z). If your plan allows paying past its usage limits, the engine could cause extra charges. **Recommended: no overage**; when the limit is reached, the agent's face and body keep responding but it does not speak until the limit resets (hand-written fallback words would be a situation-specific rule).
9. **How much text each call sends** (added 2026-11-26T21:56:05Z): at most the last few turns plus up to 3 memory snippets, about 2,000–4,000 tokens per call. **Recommended: accept.** Option: a shorter window (Claude sees less context).
10. **Model hub calls at runtime** (added 2026-11-26T21:56:05Z): the speech and tracking models are downloaded once and then run offline, with no calls to the model hub while the agent is running. **Recommended: offline after the first download.**

**Answer (operator; dated 2026-11-28 by the operator, recorded 2026-11-27T15:30:29Z):** D97.
1. Allow, with snippets.
2. Accept, with a daily cap.
3. Turn non-essential traffic off.
4. Allow (models and the Seamless recordings).
5. English, so the streaming recogniser is used.
6. 30 days.
7. The operator checks the account setting himself.
8. No overage.
9. Accept.
10. Offline after the first download.
In addition, a few test calls to Claude through his login are allowed for week 0.

## Q35. The safety net does not hold the smallest limits against copies nobody listed (asked 2026-11-26T22:36:46Z; building continues meanwhile)

**What was found.** The first build milestone is done: the engine's safety net matches the design's simulations exactly, and all its other tests pass. One test fails. For expressions with very small limits (for example drooping eyelids), a hypothetical extra route that nobody listed and that copied you with a delay would be left at about 1.1 to 2 times its limit. Every route the design does list is held under its limit by construction; this concerns only the net's promise to catch unlisted ones. Three rounds of tuning the net's margin have not closed it, so I stopped tuning it.

**Options:**
- **Rely on listing every route, and keep the net as a monitor** (my recommendation): the code checks that every route to the face is a listed, bounded one (a type check already enforces this), the net keeps attenuating, and the failing test stays as a visible warning. Building continues.
- **Let me design a different safety net:** for example limits on the net that scale with each expression's own limit (a general setting, not a situation rule). It would be designed and checked before day 1; building continues alongside.
- **Hold building** until the net holds every limit.

**Checked since:** letting your face only rotate the agent's state (from the latest search) was critiqued independently and does not close the gap: on the smallest limits it still allows following far beyond the limit (research/foundations/critique-isospectral-q35.md). The options above stand.

**What it blocks:** nothing now; it matters before day 1.

**Answer (operator; dated 2026-11-28 by the operator, recorded 2026-11-27T15:30:29Z): design a different safety net whose limits scale with each expression's own limit; building continues alongside.** D98.

**Update (2026-11-27T16:45:46Z):** the new safety net is designed (research/foundations/design-scaled-safety-net.md) and independently checked. It holds a plain delayed copy of you at about two thirds of each expression's limit, where the current net let small-limit expressions reach up to three times their limit, and the failing test would pass. The checker found it still lets slow copies (2–5 minutes late) and copies switched on and off reach just over the limit (1.03–1.24 times), lets a copy that grows through the hour through, and switches on too often when your neutral face is not your average. General fixes exist for most of these, so I am revising it once before building it. Separately, the existing net already trims the agent's own permitted responses more often than the 1 % target on most synthetic partners (up to 17 % in short sessions); that will be reported with the revision.

**Update (2026-11-27T18:09:46Z): a choice for you.** The revised net holds a copy of your face below each expression's limit in 206 of 208 tested cases (0.28–0.95 of the limit, against 0.80–3.58 for the current net) and no longer switches on by mistake on any of 20 test partners. Two cases still go just over: a copy that is on for 6 minutes and off for 24 (1.26 times the limit), and one very fast copy on the smallest limit (1.06 times). Both come from the net now waiting 1–4 minutes for enough evidence; making it faster brings the false alarms back. The bound it can prove is looser than what it achieves (about 1–2 times the limit), so the good figures are measured, not guaranteed. This is the second revision that misses the goal, so I have stopped tuning it (D99). Separately, the current net trims the agent's own permitted responses too often in the first 5 minutes of a session; a one-minute minimum of evidence before it acts fixes that on all 8 test partners.
- **Build the revised net as the safety net, with the one-minute fix** (my recommendation): copies are held below the limit in almost all tested cases; the two edge cases stay as visible warnings in the tests.
- **Build the revised net without the one-minute fix:** same, but the agent's own responses are trimmed more often early in a session.
- **Keep the current net as a monitor only** (your earlier first option): nothing changes; small-limit expressions can be copied up to about 3 times their limit by a route nobody listed.

**Note (2026-11-28T00:50:12Z):** a tenth reading pass found a way to make the agent's learned parts unable, by their construction, to follow your face beyond each expression's limit, measured over longer stretches of time: each learned part is built so its response to your movement has a fixed, proved maximum. That closes the slow, switched and growing copies for those parts. It does not cover a partner who times movements exactly to the net's checks, the agent's word route through Claude, or routes nobody listed, so the safety net is still needed alongside. The cost is that learned parts see your face only as changes, not as held levels, and cannot keep a memory your face writes into. This could be added to whichever option you choose; I have not built it (research/new-core-search-10-synthesis.md).

**Note (2026-11-28T05:30:39Z):** a twelfth reading pass, on the mathematics of catching a change as fast as possible without false alarms, found that the net's slow detection (70–220 s) is not forced. For strong copies the best possible delay is about 30 s. A standard detector of this kind (a running-sum test) caught copies in 10–20 s in the checks, with no false switch-ons on the ordinary partners tested, though by a thin margin and on synthetic partners only. A simple extra check helps more: it cuts any part of an expression larger than the listed parts could ever cause, and so never switches on by mistake. With that check added, no tested case went over a limit (two did before). No detector can stop a copy kept weak and switched on and off, but such a copy stays below about 0.7 of each limit. Slow copies and growth judged over 20-minute stretches stay out of reach of any detector. The three options above still stand. A possible fourth: **add the extra check (and optionally the running-sum test) to revision 2 before day 1.** This would be a third revision, so it would get its own independent critique first. Checks on synthetic signals only (research/new-core-search-12-synthesis.md).

**Answer (operator, 2026-11-28; recorded 2026-11-28T14:53:34Z):** build the revised net as the safety net, with the one-minute fix. Recorded as D104. The current ledger stays until the build passes its tests; then the expected F22 failure should pass.


**Built (2026-11-28T15:40:11Z, D105):** the revised safety net and the one-minute fix are in, and all checks pass.
- The test copy of your face that the old net let through at twice the limit now stays at 0.73 of the limit at worst.
- Two known gaps remain, as the design said they would: a copy switched on and off, and copies built from your own usual level in the first ten minutes.
- One finding, not changed: on the expressions whose limit is zero, the net cuts to zero for the whole session any part your face causes. That includes the small opposite-direction displays the design otherwise allows. A design question to take up later; nothing needed from you now.
## Q36. The fixed text the agent sends Claude: three options (asked 2026-11-28T13:37:33Z; needed before the Claude route turns on)
Claude writes the agent's words, so the fixed instruction is the main guard against two known companion-AI harms. One is manipulative goodbyes, such as asking you to stay or saying your leaving hurts. The other is agreeing with you to please you. Today's text does not forbid either and calls the agent "a companion" (research/new-core-search-18-synthesis.md).
- **A. Approve the text as it is.**
- **B (recommended). Ban the agent's needs:** change "a companion" to "a conversation partner" and add: "You have no needs he must meet: never ask him to stay, to come back or to give you time, and never say that his absence or leaving hurts you."
- **C. B plus a ban on flattery:** add: "Do not agree with him only to please him; when you see it differently, say so kindly."

With any option, I would pin an exact Claude model, not the alias "haiku". The engine now stays silent if the model changes until you pin the new one (D102). I would also spend about 60 of the allowed week-0 test calls checking the text against published manipulation and flattery prompts.

**Answer (operator, 2026-11-28; recorded 2026-11-28T14:53:34Z): A.** Keep the text as it is, with no situation-specific bans. The operator wants no hand-coded behaviour rules in Claude's instructions either.
- Pin an exact Claude model. The exact id is set from the first week-0 test call; until then any change of model silences the agent (D102, D103).
- Use the week-0 test calls to check the text against published manipulation and flattery prompts, and report what is found.

Recorded as D104; the text is approved by its digest (`claude_text_approved`).

## Q37. How much daily use (asked 2026-11-28T13:37:33Z)
In a four-week trial with about a thousand people, heavier daily use of a chatbot went with more loneliness and more emotional dependence. Trusting it and seeing it as a friend made this stronger. Nothing in the engine limits use except the call cap, which was set for cost. Options:
- **U0. Weekly report only:** a weekly usage report for you; the engine never reads it.
- **U1 (recommended). Stop speaking first after a daily limit:** after a set amount of session time in a day (30, 60 or 120 minutes; default 60), the agent stops speaking first but still answers you.
- **U2. Hard stop:** after that limit, it goes silent until the next day, as at the call cap.
- **U3. Add a monthly self-check:** U1 or U2, plus a short monthly questionnaire for you on craving, loneliness and social contact.

Whichever you choose, the limit shows only as silence, never as the agent being tired or needing anything.

**Answer (operator, 2026-11-28; recorded 2026-11-28T14:53:34Z): U0.** A weekly usage report for the operator only; the engine never reads it. Recorded as D104.

## Q38. Should the agent be able to learn brow lowering and lid tightening of its own? (asked 2026-11-29T00:29:44Z; nothing changes until you answer)

You chose (Q31, D96) that the agent never learns to show anger, disgust or contempt. That ban works by muscle. People use the same muscles to:
- ask a question (a frown in about 13 % of questions, often starting just before the words);
- say "no" or disagree;
- show they did not follow;
- look sad;
- squeeze their eyes when laughing.

Copying these from you stays impossible whatever you choose; the safety net holds that.
- **Keep the ban on all five muscles (as now):** no anger face at you, but also no puzzled, questioning or "no" face, and no eye squeeze in its laughter.
- **Lift it on brow lowering and lid tightening only:** the agent can learn these from recorded listeners' reactions to words, at most 0.45 strength. Puzzled or concerned frowns at your words become possible, and so does a frown you may read as anger.
- **Lift it on all five (Q31's other option):** also lip press, nose wrinkle and the dimpler, including the mouth of the "no" face and looks you may read as disgust.

Before you choose, the fit on the recorded conversations can report how often recorded listeners actually frown after words. If they rarely do, the choice changes little in practice. Details: research/new-core-search-20-synthesis.md.

**Answer (operator, 2026-11-29; recorded 2026-11-29T12:31:47Z): lift it on all five.** Questioning and puzzled frowns, the "no" face, the sad brow and the eye squeeze in laughter can all be learned. Built with Q31's reversal as D108: the own-display mask is off (operator switch `own_display_mask` = False); copying stays blocked by the zero copy ceilings and the safety net.
