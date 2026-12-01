"""D181 step 4 (research/pipelines/adopt-maai-timing.md §4): public dyadic audio -> MaAI train/'s CSV and stereo WAVs.
Runs on the GPU machine, never on the operator's Mac (the audio is public data the machine downloads itself).

Sources:
- `seamless`: the splits_v3 train side (training) and val side (validation), V00 only, paired by interaction key on the
  full participant string. The test side is never read: it belongs to the held-out programme, paused. Speech
  activity: the dataset's own metadata/vad (start, end) rows. Licence CC BY-NC 4.0.
- `openyap`: Open Yap 1K, two FLAC tracks per conversation (a, b), 48 kHz. Speech activity from Silero VAD 6.3 per
  track (the dataset has word times, not VAD). The CC BY 4.0 sample is the evaluation set (operator, D181);
  the full corpus, when the operator has obtained it (Q60), joins training with the sample's conversations and
  speakers excluded.

Per pair: 16-kHz stereo PCM16 WAV (ch0, ch1), the 48-kHz originals deleted. Windows of 20 s every 20 s, kept when the
2-s horizon after them is still audio-backed; each row's vad_list is MaAI's own get_vad_list_subset over 22 s. Pairs
are dropped, with the reason in stats.json, if a channel has no speech or < 10 s of it, or the pair is < 22 s long.
    python build_csv.py seamless --splits splits_v3.json --filelist filelist.csv --out /data/seamless --max-hours 200
    python build_csv.py openyap --tar open-yap-1k-sample.tar ... --out /data/openyap_sample
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import tarfile
import tempfile
import time
import urllib.request
from pathlib import Path

import numpy as np

BASE = "https://dl.fbaipublicfiles.com/seamless_interaction"
WIN, HORIZON = 20.0, 2.0
MIN_SPEECH_S = 10.0
SR = 16000
HEADER = ("audio_path", "start", "end", "vad_list", "session", "dataset")
_IKEY = re.compile(r"(V\d+_S\d+_I\d+)_P\w+")


# ------------------------------------------------------------------------------------------------ pure pieces (tested)
def pairs_by_interaction(rows: list) -> tuple:
    """rows [{file_id, label, split, side}] -> ([(label, split, side, ikey, fid_ch0, fid_ch1)], dropped [(ikey, why)]).
    A group is kept only with exactly two files on one side; channel order is the sorted file id."""
    groups = {}
    for r in rows:
        m = _IKEY.fullmatch(r["file_id"])
        if m is None:
            continue
        groups.setdefault((r["label"], r["split"], m.group(1)), []).append(r)
    kept, dropped = [], []
    for (label, split, ikey), g in sorted(groups.items()):
        if len(g) != 2:
            dropped.append((ikey, f"{len(g)} files"))
        elif g[0]["side"] != g[1]["side"]:
            dropped.append((ikey, "sides differ"))
        else:
            a, b = sorted(r["file_id"] for r in g)
            kept.append((label, split, g[0]["side"], ikey, a, b))
    return kept, dropped


def clean_segments(segs, duration: float) -> list:
    """Sorted, clipped to [0, duration], zero-length dropped, overlaps merged (get_vad_list_subset needs them sorted)."""
    out = []
    for s, e in sorted((max(0.0, float(s)), min(duration, float(e))) for s, e in segs):
        if e <= s:
            continue
        if out and s <= out[-1][1]:
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    return out


def pair_problem(vad: list, duration: float):
    """Why a pair is dropped, or None."""
    if duration < WIN + HORIZON:
        return "shorter than 22 s"
    for ch, segs in enumerate(vad):
        if not segs:
            return f"no speech on ch{ch}"
        if sum(e - s for s, e in segs) < MIN_SPEECH_S:
            return f"under {MIN_SPEECH_S:.0f} s of speech on ch{ch}"
    return None


def windows(duration: float) -> list:
    """Window starts: 0, 20, 40, ... while start + 20 + 2 <= duration."""
    out, s = [], 0.0
    while s + WIN + HORIZON <= duration + 1e-9:
        out.append(s)
        s += WIN
    return out


def rows_for_pair(wav: str, vad: list, duration: float, session: str, dataset: str, subset) -> list:
    """The CSV rows of one pair; subset is MaAI's get_vad_list_subset."""
    return [{"audio_path": wav, "start": float(s), "end": float(s + WIN),
             "vad_list": json.dumps(subset(vad, s, s + WIN + HORIZON)), "session": session, "dataset": dataset}
            for s in windows(duration)]


# ------------------------------------------------------------------------------------------------ I/O (GPU machine)
def _maai_subset():
    from utils import get_vad_list_subset          # MaAI train/ on PYTHONPATH (run.sh)
    return get_vad_list_subset


def _get(url: str, dst: Path, tries: int = 4) -> None:
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r, open(dst, "wb") as f:
                while chunk := r.read(1 << 20):
                    f.write(chunk)
            return
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(5 * (k + 1))


def _to16k(x: np.ndarray, sr: int) -> np.ndarray:
    import torch
    import torchaudio.functional as AF
    y = AF.resample(torch.from_numpy(np.ascontiguousarray(x, np.float32)), sr, SR)
    return y.numpy()


def _write_stereo(path: Path, a: np.ndarray, b: np.ndarray) -> float:
    import soundfile as sf
    n = min(len(a), len(b))
    path.parent.mkdir(parents=True, exist_ok=True)
    sf.write(str(path), np.clip(np.stack([a[:n], b[:n]], 1), -1, 1), SR, subtype="PCM_16")
    return n / SR


def _write(out: Path, name: str, rows: list) -> None:
    with open(out / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=HEADER)
        w.writeheader()
        w.writerows(rows)


def seamless(a) -> dict:
    import soundfile as sf
    splits = json.loads(Path(a.splits).read_text())["files"]
    side = {fid: s for s in ("train", "val") for fid in splits[s]}         # the test side is never read
    with open(a.filelist) as f:
        fl = [dict(r, side=side[r["file_id"]]) for r in csv.DictReader(f)
              if r["file_id"] in side and r["file_id"].startswith("V00_")]
    pairs, dropped = pairs_by_interaction(fl)
    rng = np.random.default_rng(0)
    pairs = [pairs[i] for i in rng.permutation(len(pairs))]
    subset, out = _maai_subset(), Path(a.out)
    rows = {"train": [], "val": []}
    hours = {"train": 0.0, "val": 0.0}
    cap = {"train": a.max_hours, "val": a.max_hours_val}
    stats = {"dropped": [{"ikey": k, "why": w} for k, w in dropped]}
    tmp = Path(tempfile.mkdtemp(dir=out))
    for label, split, s, ikey, f0, f1 in pairs:
        if hours[s] >= cap[s]:
            if all(hours[k] >= cap[k] for k in cap):
                break
            continue
        try:
            vad, sig, dur = [], [], None
            for fid in (f0, f1):
                vp, ap = tmp / f"{fid}.jsonl", tmp / f"{fid}.wav"
                _get(f"{BASE}/{label}/{split}/metadata/vad/{fid}.jsonl", vp)
                segs = []
                for line in vp.read_text().splitlines():
                    if line.strip():
                        r = json.loads(line)
                        if set(r) != {"start", "end"}:
                            raise ValueError(f"vad row keys {sorted(r)}")
                        segs.append((r["start"], r["end"]))
                vad.append(segs)
                _get(f"{BASE}/{label}/{split}/audio/{fid}.wav", ap)
                x, sr = sf.read(str(ap), dtype="float32", always_2d=True)
                if x.shape[1] != 1:
                    raise ValueError(f"{fid}: {x.shape[1]} channels")
                sig.append(_to16k(x[:, 0], sr))
                ap.unlink()
                vp.unlink()
            wav = out / "wav" / s / f"{ikey}.wav"
            dur = _write_stereo(wav, sig[0], sig[1])
            vad = [clean_segments(v, dur) for v in vad]
            why = pair_problem(vad, dur)
            if why:
                wav.unlink()
                stats["dropped"].append({"ikey": ikey, "why": why})
                continue
            rows[s] += rows_for_pair(str(wav.resolve()), vad, dur, ikey, f"seamless_{label}", subset)
            hours[s] += dur / 3600
        except Exception as e:                                # logged, never silently skipped
            stats["dropped"].append({"ikey": ikey, "why": f"error: {str(e)[:200]}"})
        print(json.dumps({"pair": ikey, "side": s, "hours": {k: round(v, 2) for k, v in hours.items()}}), flush=True)
    _write(out, "train.csv", rows["train"])
    _write(out, "val.csv", rows["val"])
    return stats | {"hours": hours, "windows": {k: len(v) for k, v in rows.items()}}


def silero_segments(x16: np.ndarray, model) -> list:
    from silero_vad import get_speech_timestamps
    import torch
    ts = get_speech_timestamps(torch.from_numpy(x16), model, sampling_rate=SR, min_silence_duration_ms=100,
                               return_seconds=True)
    return [(t["start"], t["end"]) for t in ts]


def openyap(a) -> dict:
    import io
    import soundfile as sf
    from silero_vad import load_silero_vad
    model = load_silero_vad()
    subset, out = _maai_subset(), Path(a.out)
    exclude_conv = set(a.exclude_conversations.split(",")) if a.exclude_conversations else set()
    exclude_spk = set(a.exclude_speakers.split(",")) if a.exclude_speakers else set()
    rows, stats, hours, seen = [], {"dropped": [], "speakers": set(), "conversations": []}, 0.0, {}
    for tpath in a.tar:
        with tarfile.open(tpath) as tf:
            for m in tf:
                k, _, rest = m.name.partition(".")
                if rest not in ("a.flac", "b.flac", "json"):
                    continue
                seen.setdefault(k, {})[rest] = tf.extractfile(m).read()
                g = seen[k]
                if len(g) < 3:
                    continue
                del seen[k]
                meta = json.loads(g["json"])
                spk = {meta["speakers"][s]["speaker_id"] for s in ("a", "b")}
                if k in exclude_conv or spk & exclude_spk:
                    stats["dropped"].append({"conv": k, "why": "in the evaluation sample"})
                    continue
                if hours >= a.max_hours:
                    continue
                sig, vad = [], []
                for s in ("a", "b"):
                    x, sr = sf.read(io.BytesIO(g[f"{s}.flac"]), dtype="float32", always_2d=True)
                    y = _to16k(x.mean(1), sr)
                    sig.append(y)
                    vad.append(silero_segments(y, model))
                wav = out / "wav" / f"{k}.wav"
                dur = _write_stereo(wav, sig[0], sig[1])
                vad = [clean_segments(v, dur) for v in vad]
                why = pair_problem(vad, dur)
                if why:
                    wav.unlink()
                    stats["dropped"].append({"conv": k, "why": why})
                    continue
                rows += rows_for_pair(str(wav.resolve()), vad, dur, k, a.dataset, subset)
                hours += dur / 3600
                stats["speakers"] |= spk
                stats["conversations"].append(k)
                print(json.dumps({"conv": k, "hours": round(hours, 2)}), flush=True)
    _write(out, a.csv_name, rows)
    stats["speakers"] = sorted(stats["speakers"])
    return stats | {"hours": hours, "windows": len(rows)}


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="source", required=True)
    s = sub.add_parser("seamless")
    s.add_argument("--splits", required=True)
    s.add_argument("--filelist", required=True)
    s.add_argument("--out", required=True)
    s.add_argument("--max-hours", type=float, default=200.0)
    s.add_argument("--max-hours-val", type=float, default=10.0)
    o = sub.add_parser("openyap")
    o.add_argument("--tar", nargs="+", required=True)
    o.add_argument("--out", required=True)
    o.add_argument("--csv-name", default="test.csv")
    o.add_argument("--dataset", default="openyap_sample")
    o.add_argument("--max-hours", type=float, default=1e9)
    o.add_argument("--exclude-conversations", default="")
    o.add_argument("--exclude-speakers", default="")
    a = p.parse_args(argv)
    Path(a.out).mkdir(parents=True, exist_ok=True)
    st = seamless(a) if a.source == "seamless" else openyap(a)
    Path(a.out, "stats.json").write_text(json.dumps(st, indent=1, default=str))
    print(json.dumps({k: v for k, v in st.items() if k not in ("dropped", "speakers", "conversations")}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
