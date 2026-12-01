"""Downloads that cannot hang (an earlier extraction hung for hours on urllib.request.urlretrieve with no timeout).

Every request has a connect/read timeout (a stalled read raises) and an overall deadline per file; a partial file is
resumed with an HTTP Range request; the final size is checked against Content-Length; network errors are retried
with backoff; an HTTP 403/404 (the stream does not exist for this file) is returned as "missing", not retried.
The A13 denylist is checked on every URL (common.check_deny).
"""
from __future__ import annotations

import os
import time
import urllib.error
import urllib.request
from pathlib import Path

from training.data.common import check_deny

READ_TIMEOUT_S = 60           # a socket read that stalls this long raises
DEADLINE_S = 1800             # one file may take at most 30 min in all (a 350-MB video at 0.2 MB/s)
RETRY_WAITS_S = (2, 5, 15, 30, 60, 120)
CHUNK = 1 << 20


class Missing(Exception):
    """The server says this stream does not exist for this file (403/404)."""


class DeadlineExceeded(Exception):
    """The per-file deadline passed. (Not a TimeoutError: a stalled socket read raises TimeoutError and is retried.)"""


def _open(url: str, start: int, timeout: float):
    req = urllib.request.Request(url, headers={"User-Agent": "affect-data/1"})
    if start:
        req.add_header("Range", f"bytes={start}-")
    return urllib.request.urlopen(req, timeout=timeout)


def fetch(url: str, dst: Path, *, deadline_s: float = DEADLINE_S, read_timeout_s: float = READ_TIMEOUT_S,
          waits=RETRY_WAITS_S, sleep=time.sleep, opener=_open) -> Path:
    """Download url to dst (skipped if dst exists). Raises Missing on 403/404, DeadlineExceeded past the deadline."""
    check_deny(url)
    dst = Path(dst)
    if dst.exists():
        return dst
    dst.parent.mkdir(parents=True, exist_ok=True)
    part = dst.with_name(dst.name + ".part")
    t0 = time.monotonic()
    for attempt, wait in enumerate((*waits, None)):
        have = part.stat().st_size if part.exists() else 0
        try:
            with opener(url, have, read_timeout_s) as r:
                status = getattr(r, "status", 200)
                if have and status != 206:          # the server ignored Range: start over
                    have = 0
                total = r.headers.get("Content-Length")
                total = int(total) + have if total is not None else None
                with open(part, "ab" if have else "wb") as f:
                    while True:
                        if time.monotonic() - t0 > deadline_s:
                            raise DeadlineExceeded(f"deadline {deadline_s}s passed for {url}")
                        b = r.read(CHUNK)
                        if not b:
                            break
                        f.write(b)
            size = part.stat().st_size
            if total is not None and size != total:
                raise OSError(f"short read: {size} of {total} bytes")
            os.replace(part, dst)
            return dst
        except urllib.error.HTTPError as e:
            if e.code in (403, 404):
                part.unlink(missing_ok=True)
                raise Missing(f"{e.code} {url}") from None
            if e.code == 416:                        # Range past the end: the part is complete or corrupt
                part.unlink(missing_ok=True)
            if wait is None:
                raise
        except (urllib.error.URLError, OSError) as e:
            if wait is None:
                raise
            if time.monotonic() - t0 > deadline_s:
                raise DeadlineExceeded(f"deadline {deadline_s}s passed for {url}") from e
        sleep(wait)
    raise RuntimeError("unreachable")


def fetch_text(url: str, **kw) -> str:
    """A small text file straight into memory, with the same timeout and retries."""
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        p = fetch(url, Path(d) / "x", **kw)
        return p.read_text()
