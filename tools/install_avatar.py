"""Install an avatar zip from LAM's export (training/face_lam/, D164) for the page: check it holds what the renderer
loads, copy it (and its .drive.json sidecar, if any) to ~/affect-models/avatars/, add its sha256 to engine/config/models.lock (A17), and make it the page's
default avatar (engine/config/avatar.txt; AFFECT_AVATAR still overrides). The zip never enters git.
    uv run python -m tools.install_avatar path/to/front.zip
"""
from __future__ import annotations

import hashlib
import json
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODELS = Path.home() / "affect-models"
LOCK = ROOT / "engine" / "config" / "models.lock"
DEFAULT = ROOT / "engine" / "config" / "avatar.txt"
NEEDED = ("skin.glb", "offset.ply", "animation.glb")


def check(zpath: Path) -> list:
    """The problems with a zip, [] if it is usable: one top folder holding the files the renderer unpacks."""
    with zipfile.ZipFile(zpath) as z:
        names = [n for n in z.namelist() if not n.startswith("__MACOSX/")]
    tops = {n.split("/", 1)[0] for n in names if "/" in n}
    probs = [] if len(tops) == 1 else [f"expected one top folder, found {sorted(tops)}"]
    for f in NEEDED:
        if not any(n.endswith("/" + f) for n in names):
            probs.append(f"missing {f}")
    return probs


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        print(__doc__)
        return 2
    src = Path(argv[0]).expanduser()
    probs = check(src)
    if probs:
        print("not installed:", "; ".join(probs))
        return 1
    dest = MODELS / "avatars" / src.name
    dest.parent.mkdir(parents=True, exist_ok=True)
    if src.resolve() != dest.resolve():
        shutil.copy2(src, dest)
    digest = hashlib.sha256(dest.read_bytes()).hexdigest()
    lock = json.loads(LOCK.read_text())
    lock["files"][f"avatars/{dest.name}"] = digest
    side = src.with_suffix(".drive.json")             # the native UIKA path's drive data (tools/face/uika_to_flame_zip)
    if side.exists():
        sdest = dest.with_suffix(".drive.json")
        if side.resolve() != sdest.resolve():
            shutil.copy2(side, sdest)
        lock["files"][f"avatars/{sdest.name}"] = hashlib.sha256(sdest.read_bytes()).hexdigest()
    lock["files"] = dict(sorted(lock["files"].items()))
    LOCK.write_text(json.dumps(lock, indent=1) + "\n")
    DEFAULT.write_text(dest.name + "\n")
    print(json.dumps({"installed": str(dest), "sha256": digest, "default": dest.name}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
