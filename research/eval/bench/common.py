"""Shared plumbing for the yardstick runners (research/eval/bench/).

Every benchmark is run with its own published code, cloned at a pinned commit into a workspace outside git, in its
own virtual environment. Nothing here re-implements a published metric: the runner only places files where the
published code expects them, calls it, and records what was run.

Workspace: $AFFECT_EVAL_HOME (default ~/affect-eval):
    src/<name>/        pinned clones (read-only use)
    venv/<name>/       one uv environment per benchmark
    data/<name>/       benchmark data the operator has obtained (never committed)
    results/<name>/    one JSON record per run: pins, command, platform, outputs
"""
from __future__ import annotations

import json
import os
import platform
import shutil
import subprocess
import sys
import time
from pathlib import Path

HOME = Path(os.environ.get("AFFECT_EVAL_HOME", Path.home() / "affect-eval")).expanduser()
REPO = Path(__file__).resolve().parents[3]


class Blocked(Exception):
    """The run cannot proceed without something only the operator can provide (data, a key, a fee, a host)."""


def sh(cmd, cwd=None, env=None, check=True, capture=False) -> subprocess.CompletedProcess:
    print("+", " ".join(str(c) for c in cmd), flush=True)
    e = dict(os.environ)
    if env:
        e.update(env)
    return subprocess.run([str(c) for c in cmd], cwd=cwd, env=e, check=check, text=True,
                          capture_output=capture)


def clone(name: str, url: str, commit: str) -> Path:
    """Clone `url` into src/<name> and check out exactly `commit` (detached). Refuses a dirty or diverged clone."""
    dst = HOME / "src" / name
    if not (dst / ".git").exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        sh(["git", "clone", "--quiet", url, dst])
    sh(["git", "-C", dst, "fetch", "--quiet", "origin", commit], check=False)
    sh(["git", "-C", dst, "checkout", "--quiet", "--detach", commit])
    head = sh(["git", "-C", dst, "rev-parse", "HEAD"], capture=True).stdout.strip()
    if not head.startswith(commit):
        raise SystemExit(f"{name}: HEAD {head} is not the pinned {commit}")
    dirty = sh(["git", "-C", dst, "status", "--porcelain"], capture=True).stdout.strip()
    if dirty:
        raise SystemExit(f"{name}: the pinned clone has local changes; the published code must run unmodified:\n{dirty}")
    return dst


def venv(name: str, python: str = "3.11", requirements: list | None = None, req_file: Path | None = None) -> Path:
    """A uv environment for one benchmark; returns its python executable."""
    if not shutil.which("uv"):
        raise SystemExit("uv is needed (https://docs.astral.sh/uv/)")
    d = HOME / "venv" / name
    py = d / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if not py.exists():
        sh(["uv", "venv", "--quiet", "--python", python, d])
    if req_file:
        sh(["uv", "pip", "install", "--quiet", "--python", py, "-r", req_file])
    if requirements:
        sh(["uv", "pip", "install", "--quiet", "--python", py, *requirements])
    return py


def data_dir(name: str, must_contain: tuple = (), how_to_get: str = "") -> Path:
    d = HOME / "data" / name
    missing = [m for m in must_contain if not (d / m).exists()]
    if missing:
        raise Blocked(f"{name}: data not present under {d} (missing: {', '.join(missing)}). {how_to_get}")
    return d


def record(name: str, action: str, payload: dict) -> Path:
    out = HOME / "results" / name
    out.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    p = out / f"{action}-{stamp}.json"
    payload = {"schema": "affect-eval-bench-v1", "benchmark": name, "action": action, "utc": stamp,
               "platform": {"system": platform.system(), "machine": platform.machine(),
                            "python": sys.version.split()[0]},
               **payload}
    p.write_text(json.dumps(payload, indent=2, default=str))
    print(f"record: {p}")
    return p


def require_mac(what: str) -> None:
    if platform.system() != "Darwin" or platform.machine() != "arm64":
        raise Blocked(f"{what} is measured on the operator's M1 Pro (macOS, arm64) only; this is "
                      f"{platform.system()} {platform.machine()}")
