"""fetch.py on synthetic servers: stalls are retried, partial files resumed, 403 is Missing, the deadline holds."""
import io
import urllib.error

import pytest

from training.data import common as C, fetch as F


class Resp(io.BytesIO):
    def __init__(self, data, status=200, total=None, stall_after=None):
        super().__init__(data)
        self.status = status
        self.headers = {"Content-Length": str(len(data) if total is None else total)}
        self.stall_after = stall_after

    def read(self, n=-1):
        if self.stall_after is not None and self.tell() >= self.stall_after:
            raise TimeoutError("stalled read")
        return super().read(min(n, 7) if n > 0 else n)

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def test_stall_then_resume(tmp_path):
    data = bytes(range(200)) * 3
    calls = []

    def opener(url, start, timeout):
        calls.append(start)
        if len(calls) == 1:
            return Resp(data, stall_after=100)               # first try stalls part-way
        return Resp(data[start:], status=206)                # the retry resumes with Range
    p = F.fetch("https://x/a.bin", tmp_path / "a.bin", opener=opener, sleep=lambda s: None)
    assert p.read_bytes() == data
    assert calls[0] == 0 and calls[1] > 0


def test_range_ignored_restarts(tmp_path):
    data = b"abcdefghij" * 50
    calls = []

    def opener(url, start, timeout):
        calls.append(start)
        if len(calls) == 1:
            return Resp(data, stall_after=30)
        return Resp(data, status=200)                        # the server ignores Range
    assert F.fetch("https://x/b", tmp_path / "b", opener=opener, sleep=lambda s: None).read_bytes() == data


def test_403_is_missing(tmp_path):
    def opener(url, start, timeout):
        raise urllib.error.HTTPError(url, 403, "denied", {}, None)
    with pytest.raises(F.Missing):
        F.fetch("https://x/c", tmp_path / "c", opener=opener, sleep=lambda s: None)
    assert not (tmp_path / "c").exists()


def test_deadline(tmp_path):
    def opener(url, start, timeout):
        return Resp(b"x" * 10_000)
    with pytest.raises(F.DeadlineExceeded):
        F.fetch("https://x/d", tmp_path / "d", opener=opener, deadline_s=-1, sleep=lambda s: None)


def test_short_read_retried(tmp_path):
    data = b"z" * 100
    n = []

    def opener(url, start, timeout):
        n.append(1)
        return Resp(data[:50] if len(n) == 1 else data[start:], status=206 if start else 200,
                    total=100 if len(n) == 1 else None)
    assert F.fetch("https://x/e", tmp_path / "e", opener=opener, sleep=lambda s: None).read_bytes() == data


def test_denylist():
    """Every denylisted name (common.DENY) is refused in a URL, as a path part or a bare token."""
    for name in C.DENY:
        for bad in (f"movement/{name}/x.npy", f"movement_v4/{name}/x.npy", name):
            with pytest.raises(C.Refused):
                F.fetch(f"https://x/{bad}", "/nonexistent/x")
        with pytest.raises(C.Refused):
            C.url("naturalistic", "train", "{ver}/" + name + "/{fid}.npy", "V00_S0001_I00000001_P0001")


def test_v3_rule_matches_harness():
    # research/harness/splits_v3.py: sha256('affect-split-v3:'+person) % 100 -> <70 train, <85 val, else test
    import hashlib
    for p in ("V00_P0045", "V00_P0844", "V02_P5043"):
        h = int(hashlib.sha256(("affect-split-v3:" + p).encode()).hexdigest(), 16) % 100
        assert C.v3_bucket(p) == ("train" if h < 70 else "val" if h < 85 else "test")
    assert C.person_of("V00_S0001_I00000001_P0844A") == "V00_P0844"
