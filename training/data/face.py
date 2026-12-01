"""The face, as the live tracker sees it (web/worker_track.js): MediaPipe FaceLandmarker with the live model file
(sha256 pinned in common.py, identical to engine/config/models.lock), CPU delegate, VIDEO mode, one face, default
confidences, 52 ARKit blendshapes and the 4x4 facial transformation matrix per frame.

Framing. The live webcam (web/app.js: 640x480) shows a face about a quarter of the frame wide; Seamless framing differs
by site (upper body in portrait at V00/V02, the whole body in 4K portrait at V03, where the detector finds nothing in
the whole frame). So each video is first searched for the face (`locate`), then every frame is cropped to a 4:3
window around it and scaled to 640x480 with FFmpeg's filters, so MediaPipe sees a live-like frame. If no face is
found, the whole frame is scaled to 480 px on its short side and the file's face_present shows the result. Per frame we keep the presentation time from the container, so frames are placed on the
interaction clock by their own timestamps, not by an assumed 30 fps (the dataset says 30/29.97).

Output (one participant): t [T] float64 seconds; bs [T,52] float16 (ARKit order, engine/boundary/face_map.ARKIT_52);
mat [T,16] float32 (column-major, as the page sends it); present [T] bool; eyes [T,14,3] float16, the 10 iris
landmarks (468-477) and the 4 eye corners (33, 133, 362, 263) in normalised image coordinates, for gaze beyond the
eyeLook blendshapes (research/pipelines/training-data.md, part 3; the live page does not send these yet).
Frames with no face: bs 0, mat and eyes nan.
"""
from __future__ import annotations

import hashlib
import os
import time
from pathlib import Path

import numpy as np

from training.data.common import FACE_MODEL_SHA256, FACE_MODEL_URL

ARKIT_52 = (
    "browDownLeft", "browDownRight", "browInnerUp", "browOuterUpLeft", "browOuterUpRight", "cheekPuff",
    "cheekSquintLeft", "cheekSquintRight", "eyeBlinkLeft", "eyeBlinkRight", "eyeLookDownLeft", "eyeLookDownRight",
    "eyeLookInLeft", "eyeLookInRight", "eyeLookOutLeft", "eyeLookOutRight", "eyeLookUpLeft", "eyeLookUpRight",
    "eyeSquintLeft", "eyeSquintRight", "eyeWideLeft", "eyeWideRight", "jawForward", "jawLeft", "jawOpen", "jawRight",
    "mouthClose", "mouthDimpleLeft", "mouthDimpleRight", "mouthFrownLeft", "mouthFrownRight", "mouthFunnel",
    "mouthLeft", "mouthLowerDownLeft", "mouthLowerDownRight", "mouthPressLeft", "mouthPressRight", "mouthPucker",
    "mouthRight", "mouthRollLower", "mouthRollUpper", "mouthShrugLower", "mouthShrugUpper", "mouthSmileLeft",
    "mouthSmileRight", "mouthStretchLeft", "mouthStretchRight", "mouthUpperUpLeft", "mouthUpperUpRight",
    "noseSneerLeft", "noseSneerRight", "tongueOut",
)
_IDX = {n: i for i, n in enumerate(ARKIT_52)}
SHORT_SIDE = 480                 # fallback scaling when no face is located
LIVE_W, LIVE_H = 640, 480        # the live capture (web/app.js)
LIVE_FACE_SPAN = 4.5             # crop width in face widths (see locate)
DECODE_THREADS = int(os.environ.get("DECODE_THREADS", "2"))
EYE_POINTS = tuple(range(468, 478)) + (33, 133, 362, 263)


def model_path(cache: Path) -> Path:
    from training.data.fetch import fetch
    p = fetch(FACE_MODEL_URL, Path(cache) / "face_landmarker.task")
    h = hashlib.sha256(p.read_bytes()).hexdigest()
    if h != FACE_MODEL_SHA256:
        raise RuntimeError(f"face model hash {h} is not the live model's {FACE_MODEL_SHA256}")
    return p


def make_landmarker(model: Path):
    from mediapipe.tasks.python import BaseOptions, vision
    opts = vision.FaceLandmarkerOptions(
        base_options=BaseOptions(model_asset_path=str(model), delegate=BaseOptions.Delegate.CPU),
        running_mode=vision.RunningMode.VIDEO, num_faces=1,
        output_face_blendshapes=True, output_facial_transformation_matrixes=True)
    return vision.FaceLandmarker.create_from_options(opts)


def frames(video: Path, short_side: int | None = None, crop: tuple | None = None):
    """(t_seconds, rgb uint8 [H,W,3]) for every decoded frame. With crop = (x, y, w, h) in source pixels the frame is
    cropped and scaled to LIVE_W x LIVE_H by FFmpeg's crop and scale filters; otherwise it is scaled so that
    min(H, W) = short_side."""
    import av
    with av.open(str(video)) as c:
        s = c.streams.video[0]
        s.thread_type = "AUTO"
        s.codec_context.thread_count = DECODE_THREADS     # many workers per pod: keep each decoder small
        w, h = s.codec_context.width, s.codec_context.height
        if crop is None:
            k = (short_side or SHORT_SIDE) / min(w, h)
            W, H = int(round(w * k / 2) * 2), int(round(h * k / 2) * 2)
            for f in c.decode(s):
                if f.pts is not None:
                    yield float(f.pts * s.time_base), f.to_ndarray(format="rgb24", width=W, height=H)
            return
        x, y, cw, ch = (int(v) for v in crop)
        g = av.filter.Graph()
        src = g.add_buffer(template=s)
        chain = [g.add("crop", f"{cw}:{ch}:{x}:{y}"), g.add("scale", f"{LIVE_W}:{LIVE_H}"),
                 g.add("format", "rgb24"), g.add("buffersink")]
        src.link_to(chain[0])
        for a_, b_ in zip(chain, chain[1:]):
            a_.link_to(b_)
        g.configure()
        for f in c.decode(s):
            if f.pts is None:
                continue
            g.push(f)
            while True:
                try:
                    o = g.pull()
                except (av.error.BlockingIOError, av.error.EOFError, BlockingIOError):
                    break
                yield float(o.pts * s.time_base), o.to_ndarray()


def locate(video: Path, model: Path, n_frames: int = 7) -> dict | None:
    """The face's place in a video, for a live-like crop. Seamless framing varies by site: V00 and V02 show the upper
    body in 1080x1920 portrait, V03 the whole body in 2160x3840, where the face is ~1/30 of the frame and MediaPipe's
    short-range detector finds nothing (measured). So: on n_frames spread over the video, run the landmarker (IMAGE
    mode) on a grid of square windows, largest first, and keep the face centre and width found; the crop is 4:3,
    LIVE_FACE_SPAN face widths wide (the live 640x480 webcam shows a face about 1/4.5 of the frame wide), centred on
    the median face, inside the frame. None if no face is found."""
    import av
    import mediapipe as mp
    from mediapipe.tasks.python import BaseOptions, vision
    opts = vision.FaceLandmarkerOptions(
        base_options=BaseOptions(model_asset_path=str(model), delegate=BaseOptions.Delegate.CPU),
        running_mode=vision.RunningMode.IMAGE, num_faces=1)
    found = []

    def sampled():
        """n_frames frames spread over the video, by seeking (decoding a 4K file through takes about a minute)."""
        with av.open(str(video)) as c:
            s = c.streams.video[0]
            s.thread_type = "AUTO"
            dur = float(s.duration * s.time_base) if s.duration else float(c.duration or 0) / 1e6
            for i in range(n_frames):
                target = dur * (i + 0.5) / n_frames
                c.seek(int(target / s.time_base), stream=s, backward=True)
                for f in c.decode(s):
                    if f.pts is not None and f.pts * s.time_base >= target - 0.05:
                        yield f
                        break
    with av.open(str(video)) as c:
        W, H = c.streams.video[0].codec_context.width, c.streams.video[0].codec_context.height
    with vision.FaceLandmarker.create_from_options(opts) as lm:
        for f in sampled():
            for frac in (1.0, 0.5, 1 / 3, 0.25):
                side = int(min(W, H) * frac)                 # window side in source pixels
                k = min(1.0, 480 / side)                     # windows are looked at with at most 480 px
                img = f.to_ndarray(format="rgb24", width=int(round(W * k / 2)) * 2, height=int(round(H * k / 2)) * 2)
                ws = int(side * k)
                hit = None
                for y0 in range(0, img.shape[0] - ws + 1, max(ws // 2, 1)):
                    for x0 in range(0, img.shape[1] - ws + 1, max(ws // 2, 1)):
                        win = np.ascontiguousarray(img[y0:y0 + ws, x0:x0 + ws])
                        r = lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=win))
                        if r.face_landmarks:
                            L = np.array([[p.x, p.y] for p in r.face_landmarks[0]])
                            cx, cy = (x0 + L[:, 0].mean() * ws) / k, (y0 + L[:, 1].mean() * ws) / k
                            fw = (L[:, 0].max() - L[:, 0].min()) * ws / k
                            hit = (cx, cy, fw)
                            break
                    if hit:
                        break
                if hit:
                    found.append(hit)
                    break
    if not found:
        return None
    cx, cy, fw = np.median(np.array(found), axis=0)
    cw = min(W, LIVE_FACE_SPAN * fw)
    ch = min(H, cw * LIVE_H / LIVE_W)
    cw = ch * LIVE_W / LIVE_H
    x = int(np.clip(cx - cw / 2, 0, W - cw))
    y = int(np.clip(cy - ch / 2, 0, H - ch))
    return {"crop": (x, y, int(cw) // 2 * 2, int(ch) // 2 * 2), "face_px": float(fw), "frames_found": len(found),
            "frames_tried": n_frames, "source_wh": (W, H)}


def extract(video: Path, model: Path, deadline_s: float = 3600) -> dict:
    import mediapipe as mp
    t0 = time.monotonic()
    loc = locate(video, model)
    crop = loc["crop"] if loc else None
    ts, bss, mats, pres, eyes = [], [], [], [], []
    last_ms = -1
    with make_landmarker(model) as lm:
        for t, rgb in frames(video, crop=crop):
            if time.monotonic() - t0 > deadline_s:
                raise TimeoutError(f"face extraction passed {deadline_s}s on {video}")
            ms = max(int(round(t * 1000)), last_ms + 1)        # VIDEO mode needs increasing timestamps
            last_ms = ms
            r = lm.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb), ms)
            bs = np.zeros(52, np.float32)
            ok = bool(r.face_blendshapes)
            if ok:
                for c in r.face_blendshapes[0]:
                    i = _IDX.get(c.category_name)
                    if i is not None:
                        bs[i] = c.score
            M = (np.asarray(r.facial_transformation_matrixes[0], np.float32).T.reshape(16)   # column-major
                 if ok and r.facial_transformation_matrixes else np.full(16, np.nan, np.float32))
            E = (np.array([[r.face_landmarks[0][i].x, r.face_landmarks[0][i].y, r.face_landmarks[0][i].z]
                           for i in EYE_POINTS], np.float32)
                 if ok and r.face_landmarks and len(r.face_landmarks[0]) >= 478 else np.full((14, 3), np.nan, np.float32))
            ts.append(t); bss.append(bs); mats.append(M); pres.append(ok); eyes.append(E)
    return {"t": np.asarray(ts, np.float64), "bs": np.asarray(bss, np.float16).reshape(-1, 52),
            "mat": np.asarray(mats, np.float32).reshape(-1, 16), "present": np.asarray(pres, bool),
            "eyes": np.asarray(eyes, np.float16).reshape(-1, 14, 3),
            "seconds": np.float32(time.monotonic() - t0),
            "crop": np.asarray(crop if crop else (-1, -1, -1, -1), np.int32),
            "face_px": np.float32(loc["face_px"] if loc else np.nan)}
