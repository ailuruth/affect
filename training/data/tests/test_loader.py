"""The loader on synthetic samples of the released shapes: face channels equal the engine's p0; events planted at
known times in face, voice, Mimi, words and text land in the right 100-ms frames for both participants; shards
round-trip through pack and the streaming reader."""
import json
import math

import numpy as np

from training.data import loader as LD, shards as SH
from training.data.face import ARKIT_52


def rot(pitch, yaw, roll):
    cx, sx, cy, sy, cz, sz = np.cos(pitch), np.sin(pitch), np.cos(yaw), np.sin(yaw), np.cos(roll), np.sin(roll)
    Rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    M = np.eye(4)
    M[:3, :3] = Ry @ Rx @ Rz
    M[:3, 3] = [1.0, 2.0, -60.0]
    return M.T.reshape(16)            # column-major, as the page sends it


def test_face_channels_equal_engine_p0():
    from engine.boundary import face_map as FM
    rng = np.random.default_rng(0)
    bs = rng.uniform(0, 1, (50, 52))
    mats = np.stack([rot(*rng.uniform(-0.6, 0.6, 3)) for _ in range(50)])
    ours = LD.face_channels(bs, mats)
    for i in range(50):
        u = FM.p0(bs[i], mats[i])
        ref = np.array([u[FM.INDEX[c]] for c in FM.FACE_CHANNELS])
        assert np.allclose(ours[i], ref, atol=1e-9)


def synthetic_sample(d, dur=30.0, fps=29.97, offset_b=0.0):
    """A sample folder with the shapes extract.py writes; planted: A smiles at 12.0-12.5 s, B's voice is loud at
    20.0-21.0 s, A says a word at 5.0-5.4 s, B's first segment ends at 8.0 s."""
    d.mkdir(parents=True)
    rng = np.random.default_rng(1)
    for slot in ("A", "B"):
        t = np.arange(int(dur * fps)) / fps
        bs = np.zeros((len(t), 52), np.float16)
        if slot == "A":
            bs[(t >= 12.0) & (t < 12.5), ARKIT_52.index("mouthSmileLeft")] = 1
            bs[(t >= 12.0) & (t < 12.5), ARKIT_52.index("mouthSmileRight")] = 1
        mat = np.tile(rot(0, 0, 0), (len(t), 1)).astype(np.float32)
        np.savez(d / f"{slot}.face.npz", t=t, bs=bs, mat=mat, present=np.ones(len(t), bool), seconds=np.float32(1))
        n = int(dur * 100)
        e = np.full(n, -60.0)
        if slot == "B":
            e[2000:2100] = -20
        z = {k: np.zeros(n, np.float16) for k in ("f0_semitones", "BU", "r", "q", "BRE", "a_on")}
        z["f0_semitones"][:] = np.nan
        np.savez(d / f"{slot}.voice.npz", energy_db=e.astype(np.float16), vad=e > -30, voiced=e > -30, **z,
                 hop_s=np.float32(0.01), swift_t=np.arange(int(dur / 0.016)) * 0.016,
                 swift_pitch_hz=np.full(int(dur / 0.016), 120.0, np.float32),
                 swift_conf=np.ones(int(dur / 0.016), np.float16), swift_loudness_db=np.zeros(int(dur / 0.016), np.float16))
        (d / f"{slot}.stt.json").write_text(json.dumps({"words": [["hi", 74]] if slot == "A" else [], "frame_s": 0.08}))
        codes = rng.integers(0, 2048, (int(dur * 12.5), 32)).astype(np.int16)
        np.savez(d / f"{slot}.mimi.npz", codes=codes, hz=np.float32(12.5))
        segs = [{"start": 5.0, "end": 5.4, "transcript": "hello", "words": [{"word": "hello", "start": 5.0, "end": 5.4, "score": 0.9}]}] \
            if slot == "A" else [{"start": 7.0, "end": 8.0, "transcript": "yes", "words": [{"word": "yes", "start": 7.2, "end": 8.0, "score": 0.9}]}]
        (d / f"{slot}.words.json").write_text(json.dumps({"transcript": segs, "vad": [[s["start"], s["end"]] for s in segs]}))
        np.savez(d / f"{slot}.text.npz", start=np.array([segs[0]["start"]], np.float32),
                 end=np.array([segs[0]["end"]], np.float32), emb=np.full((1, 384), 0.5 if slot == "B" else 0.25, np.float16))
    row = {"key": d.name, "label": "naturalistic", "official_split": "train", "v3_split": "train", "vendor": "V00",
           "file_ids": [d.name + "_P0001", d.name + "_P0002"], "persons": ["V00_P0001", "V00_P0002"]}
    meta = {"index": row, "qc": {"A": {"audio_s": dur}, "B": {"audio_s": dur}}}
    (d / "meta.json").write_text(json.dumps(meta))
    (d / ".cpu_done").touch()
    (d / ".gpu_done").touch()
    return codes


def test_pack_stream_and_alignment(tmp_path):
    samples = tmp_path / "samples"
    codes = synthetic_sample(samples / "V00_S0001_I00000001")
    made = SH.pack(samples, tmp_path / "shards", max_bytes=1, final=True)
    assert len(made) == 1 and not (samples / "V00_S0001_I00000001").exists()
    shard = str(tmp_path / "shards" / made[0])
    assert (tmp_path / "shards" / made[0] / "done.json").exists()
    ws = list(LD.Windows([shard], window_s=10, hop_s=5, native=True))
    assert len(ws) == 5                                   # 30 s, 10-s windows every 5 s
    w = ws[2]                                             # 10-20 s
    assert w["t0"] == 10.0
    A, B = w["A"], w["B"]
    assert A["face_bs"].shape == (100, 52) and B["mimi"].shape == (100, 32) and A["text_last"].shape == (100, 384)
    smile = A["face_ch"][:, 0]                            # LP
    assert np.flatnonzero(smile > 0.5).tolist() == list(range(20, 25))     # 12.0-12.5 s
    assert (B["face_ch"][:, 0] == 0).all()
    w3 = ws[3]                                            # 15-25 s
    loud = np.flatnonzero(w3["B"]["voice"][:, LD.VOICE_COLS.index("energy_db")] > -30)
    assert loud.tolist() == list(range(50, 60))           # 20.0-21.0 s
    w0 = ws[0]
    assert np.flatnonzero(w0["A"]["word_onsets"]).tolist() == [50]
    assert w0["A"]["speech"][50:54].all() and not w0["A"]["speech"][54]
    assert (w0["B"]["text_last"][:79] == 0).all() and (w0["B"]["text_last"][79:] == 0.5).all()   # ends 8.0 s = end of frame 79
    k = 70                                                # frame 7.0-7.1 s: last complete code frame ends 7.04 s
    j = math.floor((k + 1) * 0.1 * 12.5) - 1
    assert (w0["B"]["mimi"][k] == codes[j]).all()
    assert w0["turns"]["who"][50] == 1 and w0["turns"]["who"][75] == 2
    assert np.flatnonzero(w0["A"]["stt_word_emits"]).tolist() == [59]     # emitted at frame 74 -> t = 6.0 s
    assert w0["native"]["stt_words"]["A"] == [(6.0, "hi")]
    nat = w["native"]["A"]
    assert nat["face"]["t"].min() >= 10.0 and nat["face"]["t"].max() < 20.0 and nat["voice"]["energy_db"].shape == (1000,)
