"""Aligned windows of both participants for training (research/data-prep/seamless-spec.md §6).

    from training.data.loader import Windows
    for w in Windows(["shards/shard-x-000000.tar", "https://.../shard-x-000001.tar"], window_s=20, hop_s=10):
        w["A"]["face_bs"]   # [200, 52]  ...

Every interaction is put on one clock of 100-ms frames, k = 0..N-1 covering [0.1 k, 0.1 (k+1)) seconds from the
start of the interaction's files (the released files share one interaction clock: see qc.py and the README for the
measured offsets). Per participant (A = the lower file id, B the other) and frame:
  face_bs [N,52]   mean ARKit blendshapes over the video frames in the frame (0 where no face)
  face_present [N] share of video frames in the frame with a face
  face_ch [N,23]   the live system's 18 face and 5 head-gaze channels (engine/boundary/face_map.p0, vectorised here
                   and tested equal), mean over present frames
  head_deg [N,3]   pitch, yaw, roll (degrees, face_map.euler_deg), head_xyz [N,3] translation (MediaPipe units, cm)
  voice [N,9]      f0 (median semitones re 100 Hz over voiced hops, nan if none), voiced share, energy_db, live VAD
                   share, BU, r, q, BRE, a_on (means) - names in VOICE_COLS
  mimi [N,32]      Mimi codes of the last 80-ms code frame complete by the frame's end (causal); -1 before the first
  speech [N]       VAD ∪ timed words (D154); vad [N] released VAD only; word_onsets [N] count of word starts
  stt_word_emits [N] words the live recogniser emits in the frame (stt.py; known at emission, ~0.5 s after speech)
  text_last [N,384] MiniLM embedding of the last transcript segment ended by the frame's end (0 before the first)
Pair-level: who, floor, silence_kind, bc_a, bc_b (words.turns). With native=True each window also carries the raw
streams inside it: video frames (t, bs, mat, present, eyes), the 100-Hz voice arrays (and SwiftF0's 16-ms frames) and the 12.5-Hz codes, and words.

Windows over one interaction are consecutive (stride hop_s); shards are visited in a seeded shuffled order and,
inside a torch DataLoader, split across workers. Sample selection is by split field and value.
"""
from __future__ import annotations

import math
import random

import numpy as np

from training.data import shards as SH
from training.data import words as W
from training.data.common import FRAME_S, MIMI_HZ

VOICE_COLS = ("f0_st", "voiced_share", "energy_db", "vad_live", "BU", "r", "q", "BRE", "a_on")
_FACE_MAP = None


def _face_map():
    """(rows [23 lists of blendshape indices or None], spans) from the engine's own map, read once."""
    global _FACE_MAP
    if _FACE_MAP is None:
        from engine.boundary import face_map as FM
        from training.data.face import ARKIT_52
        idx = {n: i for i, n in enumerate(ARKIT_52)}
        rows = [[idx[n] for n in FM.FACE_ROWS[c]] for c in FM.FACE_ROWS]
        _FACE_MAP = (rows, dict(FM._SPAN), tuple(FM.FACE_CHANNELS), idx)
    return _FACE_MAP


def euler_deg(mat: np.ndarray) -> np.ndarray:
    """[T,3] (pitch, yaw, roll) degrees from [T,16] column-major matrices, as face_map.euler_deg per frame."""
    R = mat.reshape(-1, 4, 4).transpose(0, 2, 1)[:, :3, :3]
    yaw = np.arctan2(R[:, 0, 2], R[:, 2, 2])
    pitch = np.arcsin(np.clip(-R[:, 1, 2], -1, 1))
    roll = np.arctan2(R[:, 1, 0], R[:, 1, 1])
    return np.degrees(np.stack([pitch, yaw, roll], 1))


def face_channels(bs: np.ndarray, mat: np.ndarray) -> np.ndarray:
    """[T,23] = engine/boundary/face_map.p0 applied to every frame (tests/test_loader.py checks equality)."""
    rows, span, _, idx = _face_map()
    b = np.asarray(bs, float)
    face = np.stack([np.clip(b[:, r].mean(1), 0, 1) for r in rows], 1)
    e = euler_deg(np.asarray(mat, float))
    up = 0.5 * (b[:, idx["eyeLookUpLeft"]] + b[:, idx["eyeLookUpRight"]])
    down = 0.5 * (b[:, idx["eyeLookDownLeft"]] + b[:, idx["eyeLookDownRight"]])
    left = 0.5 * (b[:, idx["eyeLookOutLeft"]] + b[:, idx["eyeLookInRight"]])
    right = 0.5 * (b[:, idx["eyeLookInLeft"]] + b[:, idx["eyeLookOutRight"]])
    hg = np.stack([e[:, 0] / span["pitch_deg"], e[:, 1] / span["yaw_deg"], e[:, 2] / span["roll_deg"],
                   (up - down) / span["gaze"], (left - right) / span["gaze"]], 1)
    return np.concatenate([face, np.clip(hg, -1, 1)], 1)


def _bin_mean(t: np.ndarray, x: np.ndarray, w: np.ndarray, N: int) -> tuple:
    """Weighted means of rows x at times t into N 100-ms bins; (means [N, D], weight sums [N])."""
    k = np.floor(t / FRAME_S).astype(int)
    ok = (k >= 0) & (k < N)
    k, x, w = k[ok], x[ok], w[ok]
    x = np.where(np.isfinite(x), x, 0.0) * w[:, None]
    s = np.zeros((N, x.shape[1]))
    np.add.at(s, k, x)
    c = np.zeros(N)
    np.add.at(c, k, w)
    return s / np.maximum(c, 1e-9)[:, None], c


def participant(s: dict, slot: str, N: int) -> dict:
    out = {}
    f = s.get(f"{slot}.face")
    if f is not None and len(f["t"]):
        t, pres = f["t"], f["present"].astype(float)
        bs = f["bs"].astype(float)
        mat = f["mat"].astype(float)
        cnt = np.bincount(np.clip(np.floor(t / FRAME_S).astype(int), 0, N), minlength=N + 1)[:N]
        out["face_bs"], c = _bin_mean(t, bs, pres, N)
        out["face_present"] = c / np.maximum(cnt, 1)
        m = np.where(pres[:, None] > 0, mat, np.eye(4).reshape(16))
        out["face_ch"], _ = _bin_mean(t, face_channels(bs, m), pres, N)
        out["head_deg"], _ = _bin_mean(t, euler_deg(m), pres, N)
        out["head_xyz"], _ = _bin_mean(t, m[:, 12:15], pres, N)
    else:
        out.update(face_bs=np.zeros((N, 52)), face_present=np.zeros(N), face_ch=np.zeros((N, 23)),
                   head_deg=np.zeros((N, 3)), head_xyz=np.zeros((N, 3)))
    v = s.get(f"{slot}.voice")
    voice = np.full((N, len(VOICE_COLS)), np.nan)
    if v is not None:
        n = len(v["energy_db"])
        k = (np.arange(n) * 0.01 / FRAME_S + 1e-9).astype(int)
        ok = k < N
        f0 = v["f0_semitones"].astype(float)
        # f0: median over voiced hops of each frame
        order = np.argsort(k[ok], kind="stable")
        kk, ff = k[ok][order], f0[ok][order]
        bounds = np.searchsorted(kk, np.arange(N + 1))
        med = np.full(N, np.nan)
        for j in range(N):
            seg = ff[bounds[j]:bounds[j + 1]]
            seg = seg[np.isfinite(seg)]
            if seg.size:
                med[j] = np.median(seg)
        voice[:, 0] = med
        cols = [v["voiced"], v["energy_db"], v["vad"], v["BU"], v["r"], v["q"], v["BRE"], v["a_on"]]
        X = np.stack([np.asarray(c, float) for c in cols], 1)
        means, cnt = _bin_mean(np.arange(n) * 0.01 + 0.005, X, np.ones(n), N)
        voice[:, 1:] = np.where(cnt[:, None] > 0, means, np.nan)
    out["voice"] = voice
    mm = s.get(f"{slot}.mimi")
    codes = np.full((N, 32), -1, np.int16)
    if mm is not None and len(mm["codes"]):
        j = np.floor((np.arange(N) + 1) * FRAME_S * MIMI_HZ + 1e-9).astype(int) - 1     # last complete code frame
        ok = (j >= 0) & (j < len(mm["codes"]))
        codes[ok] = mm["codes"][j[ok]]
    out["mimi"] = codes
    wj = s.get(f"{slot}.words") or {}
    tw = W.timed_words(wj.get("transcript") or [])
    vad = wj.get("vad") or []
    out["vad"] = W.speech_frames([], vad, N)
    out["speech"] = W.speech_frames(tw, vad, N)
    out["word_onsets"] = np.bincount(np.clip([int(a / FRAME_S) for a, _, _ in tw], 0, N), minlength=N + 1)[:N] \
        if tw else np.zeros(N, int)
    out["words"] = tw
    st = s.get(f"{slot}.stt")
    out["stt_words"] = [((i + 1) * st["frame_s"], w) for w, i in st["words"]] if st else []
    out["stt_word_emits"] = np.bincount(np.clip([int((t - 1e-9) / FRAME_S) for t, _ in out["stt_words"]], 0, N),
                                        minlength=N + 1)[:N] if out["stt_words"] else np.zeros(N, int)
    te = s.get(f"{slot}.text")
    last = np.zeros((N, 384), np.float16)
    if te is not None and len(te["end"]):
        order = np.argsort(te["end"])
        ends, emb = te["end"][order], te["emb"][order]
        j = np.searchsorted(ends, (np.arange(N) + 1) * FRAME_S, side="right") - 1
        ok = j >= 0
        last[ok] = emb[j[ok]]
    out["text_last"] = last
    return out


def interaction(s: dict) -> dict:
    """One decoded sample -> both participants at 100 ms on a common clock, and the pair's turn structure."""
    qc = s["meta"]["qc"]
    dur = min(qc["A"].get("audio_s", math.inf), qc["B"].get("audio_s", math.inf))
    if not math.isfinite(dur):
        dur = min(qc["A"].get("video_s", 0), qc["B"].get("video_s", 0))
    N = int(math.floor(dur / FRAME_S))
    a, b = participant(s, "A", N), participant(s, "B", N)
    return {"N": N, "A": a, "B": b, "turns": W.turns(a["speech"], b["speech"]), "meta": s["meta"]["index"],
            "qc": qc, "raw": s}


def _slice_native(raw: dict, slot: str, t0: float, t1: float) -> dict:
    out = {}
    f = raw.get(f"{slot}.face")
    if f is not None:
        m = (f["t"] >= t0) & (f["t"] < t1)
        out["face"] = {k: f[k][m] for k in ("t", "bs", "mat", "present", "eyes") if k in f}
    v = raw.get(f"{slot}.voice")
    if v is not None:
        a, b = int(round(t0 / 0.01)), int(round(t1 / 0.01))
        out["voice"] = {k: v[k][a:b] for k in v if np.ndim(v[k]) == 1 and len(v[k]) == len(v["energy_db"])}
        if "swift_t" in v:
            m = (v["swift_t"] >= t0) & (v["swift_t"] < t1)
            out["swift"] = {k: v[k][m] for k in ("swift_t", "swift_pitch_hz", "swift_conf", "swift_loudness_db")}
    mm = raw.get(f"{slot}.mimi")
    if mm is not None:
        a, b = int(math.ceil(t0 * MIMI_HZ)), int(math.floor(t1 * MIMI_HZ))
        out["mimi"] = mm["codes"][a:b]
    return out


class Windows:
    """Iterable of windows. sources: shard paths or URLs. split: (field, values), e.g. ("official_split", ["train"])."""

    def __init__(self, sources, window_s: float = 20.0, hop_s: float = 10.0, split=("official_split", ("train",)),
                 labels=None, seed: int = 0, shuffle: bool = True, native: bool = False, min_face: float = 0.0):
        self.sources = list(sources)
        self.L = int(round(window_s / FRAME_S))
        self.H = int(round(hop_s / FRAME_S))
        self.split, self.labels, self.seed, self.shuffle = split, labels, seed, shuffle
        self.native, self.min_face = native, min_face
        self.epoch = 0

    def _my_sources(self):
        src = list(self.sources)
        if self.shuffle:
            random.Random(self.seed + self.epoch).shuffle(src)
        try:
            import torch.utils.data as tud
            wi = tud.get_worker_info()
        except ImportError:
            wi = None
        if wi is not None:
            src = src[wi.id::wi.num_workers]
        return src

    def __iter__(self):
        field, values = self.split if self.split else (None, None)
        for src in self._my_sources():
            for key, smp in SH.iter_samples(src):
                s = SH.decode(smp)
                row = s["meta"]["index"]
                if field and row.get(field) not in values:
                    continue
                if self.labels and row["label"] not in self.labels:
                    continue
                it = interaction(s)
                for k0 in range(0, max(it["N"] - self.L + 1, 0), self.H):
                    sl = slice(k0, k0 + self.L)
                    A = {k: v[sl] for k, v in it["A"].items() if isinstance(v, np.ndarray)}
                    B = {k: v[sl] for k, v in it["B"].items() if isinstance(v, np.ndarray)}
                    if min(A["face_present"].mean(), B["face_present"].mean()) < self.min_face:
                        continue
                    t0, t1 = k0 * FRAME_S, (k0 + self.L) * FRAME_S
                    w = {"key": key, "t0": t0, "A": A, "B": B,
                         "turns": {k: v[sl] for k, v in it["turns"].items()},
                         "meta": {k: row.get(k) for k in ("label", "official_split", "v3_split", "vendor",
                                                         "relationship", "relationship_detail", "persons",
                                                         "file_ids", "prompt_hash")}}
                    if self.native:
                        w["native"] = {sl_: _slice_native(it["raw"], sl_, t0, t1) for sl_ in ("A", "B")}
                        w["native"]["words"] = {sl_: [x for x in it[sl_]["words"] if t0 <= x[0] < t1]
                                                for sl_ in ("A", "B")}
                        w["native"]["stt_words"] = {sl_: [x for x in it[sl_]["stt_words"] if t0 <= x[0] < t1]
                                                    for sl_ in ("A", "B")}
                    yield w
        self.epoch += 1


def flame_from_arkit(face_bs: np.ndarray, mapping: str) -> np.ndarray:
    """[N,109] UIKA FLAME drive (100 expression, jaw xyz, left and right eye xyz) from ARKit weights, by the same
    fitted linear map the live avatar uses (tools/face/arkit_to_flame.py writes arkit_to_flame.npz beside the avatar,
    outside git, because it derives from FLAME 2023). FLAME parameters of the training data therefore cost nothing and
    are exactly what her face would receive for those ARKit weights."""
    z = np.load(mapping, allow_pickle=False)
    from training.data.face import ARKIT_52
    if tuple(z["arkit"].tolist()) != ARKIT_52:
        raise ValueError("mapping rows are not in ARKit order")
    return np.asarray(face_bs, np.float32) @ z["M"]
