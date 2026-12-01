"""Sanity report over finished shards: hours, bytes per hour per table, the per-sample QC (qc.py) aggregated, and
per-feature ranges. Run at the end of a job (run.sh) and on any shard set.

    python -m training.data.report --shards /workspace/seamless-shards [--tag p00] [--max-shards 20]
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

from training.data import shards as SH


def _pct(x, q=(1, 50, 99)):
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    return np.percentile(x, q).round(3).tolist() if x.size else None


def report(shard_dirs: list) -> dict:
    import pyarrow.parquet as pq
    from training.data.face import ARKIT_52
    from training.data.loader import euler_deg
    secs, nbytes, qcs, inter = 0.0, {}, [], 0
    ranges = {}
    for d in shard_dirs:
        d = Path(d)
        done = json.loads((d / "done.json").read_text())
        secs += done["seconds"]
        inter += done["interactions"]
        for t in SH.TABLES:
            p = d / f"{t}.parquet"
            if p.exists():
                nbytes[t] = nbytes.get(t, 0) + p.stat().st_size
        for mj in pq.read_table(d / "meta.parquet", columns=["meta_json"])["meta_json"].to_pylist():
            qcs.append(json.loads(mj)["qc"])
        f = pq.read_table(d / "face.parquet", columns=["present", "bs", "mat"]) if (d / "face.parquet").exists() else None
        if f is not None:
            pres = f["present"].to_numpy()
            bs = np.asarray(f["bs"].combine_chunks().flatten().to_numpy(zero_copy_only=False)).reshape(-1, 52)[pres]
            mat = np.asarray(f["mat"].combine_chunks().flatten().to_numpy()).reshape(-1, 16)[pres]
            for n in ("jawOpen", "mouthSmileLeft", "eyeBlinkLeft", "browInnerUp", "eyeLookDownLeft"):
                ranges.setdefault(f"bs.{n}", []).append(bs[:, ARKIT_52.index(n)].astype(float))
            e = euler_deg(mat.astype(float))
            for i, n in enumerate(("pitch", "yaw", "roll")):
                ranges.setdefault(f"head_deg.{n}", []).append(e[:, i])
            ranges.setdefault("head_z", []).append(mat[:, 14].astype(float))
        v = pq.read_table(d / "voice.parquet", columns=["f0_semitones", "energy_db", "vad"]) \
            if (d / "voice.parquet").exists() else None
        if v is not None:
            ranges.setdefault("f0_semitones", []).append(v["f0_semitones"].to_numpy().astype(float))
            ranges.setdefault("energy_db", []).append(v["energy_db"].to_numpy().astype(float))
        sw = d / "swift.parquet"
        if sw.exists():
            s = pq.read_table(sw, columns=["pitch_hz", "conf"])
            c = s["conf"].to_numpy().astype(float)
            ranges.setdefault("swift_pitch_hz_voiced", []).append(s["pitch_hz"].to_numpy()[c >= 0.5])
        m = d / "mimi.parquet"
        if m.exists():
            codes = np.asarray(pq.read_table(m, columns=["codes"])["codes"].combine_chunks().flatten().to_numpy())
            ranges.setdefault("mimi_codes", []).append(codes.astype(float))
    hours = secs / 3600
    qc = {}
    for side in ("A", "B"):
        for k in ("face_present", "own_speech_jaw_contrast", "released_vs_live_vad_agree", "live_vad_share",
                  "released_vad_share", "ref_movement_v4_jaw_lag_s", "ref_movement_v4_jaw_r", "frame_gaps_over_50ms",
                  "words_after_audio_end", "fps_median"):
            vals = [q[side].get(k) for q in qcs if q[side].get(k) is not None]
            if vals:
                qc.setdefault(k, []).extend(vals)
    qc["audio_silent_share"] = [float(np.mean([q[s].get("audio_silent", False) for q in qcs for s in ("A", "B")]))]
    for k in ("audio_s_diff_AB", "video_s_diff_AB"):
        vals = [q.get(k) for q in qcs if q.get(k) is not None]
        if vals:
            qc[k] = vals
    return {"shards": len(shard_dirs), "interactions": inter, "dyad_hours": round(hours, 3),
            "bytes_per_dyad_hour": {t: int(b / hours) for t, b in nbytes.items()} if hours else {},
            "total_bytes_per_dyad_hour": int(sum(nbytes.values()) / hours) if hours else None,
            "qc_p1_p50_p99": {k: _pct(v) for k, v in qc.items()},
            "qc_values": {k: v for k, v in qc.items()} if inter <= 10 else None,
            "feature_p1_p50_p99": {k: _pct(np.concatenate(v)) for k, v in ranges.items()}}


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--work", type=Path, default=None, help="reads WORK/shards")
    a.add_argument("--shards", type=Path, default=None, help="a shard folder (instead of --work)")
    a.add_argument("--tag", default="*", help="only shards of this pod tag")
    a.add_argument("--max-shards", type=int, default=20)
    x = a.parse_args(argv)
    root = x.shards or (x.work / "shards")
    dirs = sorted(p.parent for p in root.glob(f"shard-{x.tag}-*/done.json"))[: x.max_shards]
    print(json.dumps(report(dirs), indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
