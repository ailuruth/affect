"""The M3 Seamless transfer (spec §3.1, §6 M3; Q34 item 4 approved the transfer): every V00 file of the people in
splits_v2 (train, val and test sides), streamed file by file, reduced on arrival (engine/dyads/reduce.py) and the
raw files deleted at once. Resumable: a file whose reduced form exists is skipped. Eight downloads in parallel.

Before every file the operator's disk limits are checked (engine/config/disk.py); the run stops cleanly at the
limit. Streams: the allow-list of engine/dyads/loader.py, from movement/ (v1; V00 only, never mixed with v4).
Run (hours; prints progress, writes research/data/seamless/reduced/progress.json):
    uv run python -m engine.dyads.transfer [--limit N] [--workers 8]
"""
from __future__ import annotations

import argparse
import csv
import json
import shutil
import tempfile
import threading
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import numpy as np

from engine.config import disk
from engine.dyads import loader as Ld
from engine.dyads.reduce import reduce

SPLITS = Path(__file__).resolve().parents[2] / "research" / "harness" / "splits_v2.json"
OUT = Ld.ROOT / "reduced"
FIELDS = ("movement/FAUValue", "movement/is_valid", "movement/alignment_head_rotation", "movement/gaze_encodings",
          "metadata/transcript")
MIN_ROOM = 2_000_000_000          # stop with 2 GB still in hand under the operator's limits


def plan() -> list:
    """[(person side, label, seamless split, file_id)] for every V00 file of splits_v2, in a fixed order."""
    with open(Ld.ROOT / "filelist.csv") as f:
        loc = {r["file_id"]: (r["label"], r["split"]) for r in csv.DictReader(f)}
    sides = json.loads(SPLITS.read_text())["files"]
    out = []
    for side in ("train", "val", "test"):
        for fid in sorted(sides[side]):
            if fid.startswith("V00_") and fid in loc:
                out.append((side, *loc[fid], fid))
    return out


RETRY_WAITS_S = (5, 15, 30, 60, 120, 300, 300, 300)   # rides out a dropped connection (about 19 min in all)
SOCKET_TIMEOUT_S = 60      # a read that stalls this long raises and is retried; with no timeout, a connection that
                           # died mid-download left all eight workers blocked for hours (2026-11-30, D137)


def fetch_with_retry(src: str, dst: Path, waits=RETRY_WAITS_S, sleep=time.sleep) -> None:
    """A network error (no route, no name resolution, a reset) is waited out and retried; an HTTP error (a 403
    for a stream this file does not have) is not. The first version counted every outage as failed files: a
    dropped connection on the operator's Mac failed 4,460 files in a few minutes (D118)."""
    import urllib.error
    for i, w in enumerate((*waits, None)):
        try:
            urllib.request.urlretrieve(src, dst)
            return
        except urllib.error.HTTPError:
            raise
        except (urllib.error.URLError, OSError, TimeoutError):
            if w is None:
                raise
            sleep(w)


def reduced_path(label: str, split: str, fid: str) -> Path:
    return OUT / label / split / f"{fid}.npz"


def one(label: str, split: str, fid: str, tmp_root: Path) -> int:
    dst = reduced_path(label, split, fid)
    if dst.exists():
        return 0
    if disk.room_bytes(Ld.ROOT) < MIN_ROOM:
        raise RuntimeError("disk limit reached")
    tmp = Path(tempfile.mkdtemp(dir=tmp_root))
    try:
        got = {}
        nbytes = 0
        for f in FIELDS:
            p = tmp / (f.replace("/", "_") + "." + Ld.ALLOW_FIELDS[f])
            fetch_with_retry(Ld.url(label, split, f, fid), p)
            nbytes += p.stat().st_size
            got[f] = p
        arrs = reduce(Ld.load_npy(got["movement/FAUValue"]), Ld.load_npy(got["movement/is_valid"]),
                      Ld.load_npy(got["movement/alignment_head_rotation"]),
                      Ld.load_npy(got["movement/gaze_encodings"]))
        dst.parent.mkdir(parents=True, exist_ok=True)
        part = dst.with_suffix(".part.npz")
        np.savez(part, **arrs)
        shutil.copyfile(got["metadata/transcript"], dst.with_suffix(".jsonl"))
        part.replace(dst)
        return nbytes
    finally:
        shutil.rmtree(tmp, ignore_errors=True)       # the raw files never outlive their reduction


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--limit", type=int, default=None)
    p.add_argument("--workers", type=int, default=8)
    args = p.parse_args(argv)
    from engine.config import operator as op
    sw = op.require("downloads_approved", "dyad_fit_enabled")
    if not sw["downloads_approved"].get("seamless") or not sw["dyad_fit_enabled"]:
        raise SystemExit("the Seamless transfer is not approved (Q34 item 4)")
    import socket
    socket.setdefaulttimeout(SOCKET_TIMEOUT_S)
    todo = plan()[: args.limit]
    OUT.mkdir(parents=True, exist_ok=True)
    tmp_root = OUT / ".tmp"
    shutil.rmtree(tmp_root, ignore_errors=True)
    tmp_root.mkdir()
    lock = threading.Lock()
    stats = {"planned": len(todo), "done": 0, "skipped": 0, "failed": 0, "bytes_through": 0, "t0": time.time(),
             "errors": {}}
    stop = threading.Event()

    def job(item):
        side, label, split, fid = item
        if stop.is_set():
            return
        try:
            n = one(label, split, fid, tmp_root)
            with lock:
                stats["done" if n else "skipped"] += 1
                stats["bytes_through"] += n
        except RuntimeError as err:
            stop.set()
            with lock:
                stats["errors"]["stop"] = str(err)
        except Exception as err:                      # one file missing a stream: counted, the run goes on
            with lock:
                stats["failed"] += 1
                key = type(err).__name__ + ": " + str(err)[:80]
                stats["errors"][key] = stats["errors"].get(key, 0) + 1

    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = [ex.submit(job, it) for it in todo]
        for i, _ in enumerate(as_completed(futs), 1):
            if i % 200 == 0 or i == len(futs):
                with lock:
                    s = dict(stats, elapsed_s=round(time.time() - stats["t0"]), room_gb=round(disk.room_bytes(Ld.ROOT) / 1e9, 2))
                (OUT / "progress.json").write_text(json.dumps(s, indent=1))
                print(json.dumps({k: s[k] for k in ("done", "skipped", "failed", "elapsed_s", "room_gb")}), flush=True)
    shutil.rmtree(tmp_root, ignore_errors=True)
    return 0 if not stop.is_set() else 3


if __name__ == "__main__":
    raise SystemExit(main())
