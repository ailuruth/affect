"""The VAD transfer (operator, Q41, D154): every planned file's `metadata/vad` (voice-activity segments, timing
numbers only), validated by loader.load_vad (only start and end, numbers) and stored as compact JSON next to its
reduced features, research/data/seamless/reduced/<label>/<split>/<file_id>.vad.json (git-ignored, never committed).
Resumable (a stored file is skipped); network errors retried as the main transfer does; the disk limits checked once
at the start (about 23 MB in all); a 60-s socket timeout.
    uv run python -m engine.dyads.fetch_vad [--workers 8]
"""
from __future__ import annotations

import argparse
import json
import socket
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

from engine.config import disk
from engine.dyads import loader as Ld
from engine.dyads.transfer import RETRY_WAITS_S, SOCKET_TIMEOUT_S, plan, reduced_path


def vad_path(label: str, split: str, fid: str):
    return reduced_path(label, split, fid).with_suffix(".vad.json")


def one(label: str, split: str, fid: str) -> str:
    dst = vad_path(label, split, fid)
    if dst.exists():
        return "skipped"
    url = Ld.url(label, split, "metadata/vad", fid)
    for w in (*RETRY_WAITS_S, None):
        try:
            text = urllib.request.urlopen(url, timeout=SOCKET_TIMEOUT_S).read().decode()
            break
        except urllib.error.HTTPError as err:
            return f"http {err.code}"
        except (urllib.error.URLError, OSError, TimeoutError):
            if w is None:
                raise
            time.sleep(w)
    segs = Ld.load_vad(text)
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst.with_suffix(".part")
    tmp.write_text(json.dumps([[round(a, 3), round(b, 3)] for a, b in segs]))
    tmp.replace(dst)
    return "done"


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--workers", type=int, default=8)
    args = a.parse_args(argv)
    socket.setdefaulttimeout(SOCKET_TIMEOUT_S)
    todo = [x for x in plan() if reduced_path(*x[1:]).exists()]
    # one disk check for the whole run (about 23 MB): room_bytes walks every engine directory, which per file cost
    # more than the download itself
    if disk.room_bytes(Ld.ROOT) < 200_000_000:
        raise SystemExit("disk limit: less than 200 MB of room")
    stats, lock = {}, threading.Lock()

    def job(x):
        try:
            r = one(*x[1:])
        except Exception as err:                          # counted; the run goes on
            r = type(err).__name__
        with lock:
            stats[r] = stats.get(r, 0) + 1
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        list(ex.map(job, todo))
    print(json.dumps({"files": len(todo), **stats, "seconds": round(time.time() - t0)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
