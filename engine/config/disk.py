"""The operator's disk limits (INNATE `disk_budget`, an operator entry; answer of 2026-11-30, replacing Q11's 10 %
floor): at least 26 GiB always free on this Mac, and at most about 40 GB used by the engine's own files (models,
store, week-0 files, Seamless features). Every download, fit and nightly replay asks `room_bytes` first."""
from __future__ import annotations

import os
import shutil
from pathlib import Path

from engine.config.innate import ENTRIES

_P = ENTRIES["disk_budget"].value
FLOOR_BYTES = int(_P["floor_free_gib"] * 1024 ** 3)
ENGINE_MAX_BYTES = int(_P["engine_max_gb"] * 1e9)
ROOT = Path(__file__).resolve().parents[2]


def engine_dirs() -> list:
    out = []
    for d in _P["engine_dirs"]:
        p = Path(os.path.expanduser(d))
        out.append(p if p.is_absolute() else ROOT / p)
    return out


def engine_use_bytes(dirs=None) -> int:
    total = 0
    for d in engine_dirs() if dirs is None else dirs:
        if Path(d).is_dir():
            for p in Path(d).rglob("*"):
                try:
                    if p.is_file() and not p.is_symlink():
                        total += p.stat().st_size
                except OSError:
                    pass
    return total


def above_floor_bytes(path=ROOT, usage=shutil.disk_usage) -> int:
    """Free bytes above the fixed floor on the volume holding `path` (negative when below it)."""
    p = Path(path)
    while not p.exists():
        p = p.parent
    return int(usage(p).free) - FLOOR_BYTES


def room_bytes(path=ROOT, usage=shutil.disk_usage, engine_use=None) -> int:
    """What the engine may still write: the smaller of the room above the floor and the room under its own cap."""
    used = engine_use_bytes() if engine_use is None else int(engine_use)
    return min(above_floor_bytes(path, usage), ENGINE_MAX_BYTES - used)
