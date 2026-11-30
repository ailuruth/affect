"""Clean the six-view face reference (operator decision of 2026-12-01, D166): split REF.png into its views, re-matte each
with a published model used as released, recover clean edge colours, composite on one uniform background, and crop.
Runs in its own environment (~/affect-models/runtime/matting/.venv: rembg 2.0.88 with BiRefNet, pymatting 1.1.16).
Nothing it writes enters git (assets/ is ignored).

  1. Split: the sheet's 3 x 2 grid, each view cut at the transparent gaps between panels.
  2. Composite each view over neutral grey with its own alpha (premultiplied), which removes the red and yellow junk
     colours REF.png stores under nearly transparent pixels (alpha 1-3): the export's .convert('RGB') had dropped the
     alpha and kept them.
  3. Re-matte: BiRefNet (Zheng et al. 2024, MIT), rembg's 'birefnet-portrait' model, as released.
  4. Edge colours: pymatting's estimate_foreground_ml (Germer et al. 2020, "Fast multi-level foreground estimation"),
     so hair edges carry hair colour, not background.
  5. Composite on uniform white (LAM's own preprocessing uses a white background) and crop: head and shoulders
     (square, for the head fit) and the full view (for the long-hair stage).
Reports per view the count of saturated red and yellow pixels before (REF.png's RGB without alpha, as the export saw
it) and after.
    ~/affect-models/runtime/matting/.venv/bin/python tools/face/clean_reference.py
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from PIL import Image

REF = Path(__file__).resolve().parents[2] / "assets" / "face-reference"
OUT = REF / "clean"
VIEWS = ["front", "three_quarter_right", "profile_right", "three_quarter_left", "profile_left", "look_back"]
GREY, WHITE = 0.5, 1.0


def panels(alpha: np.ndarray) -> list:
    """(x0, x1, y0, y1) of the six views: rows split at the transparent band between them, columns at the
    transparent runs inside each row."""
    fg = alpha > 128

    def runs(v, lo=0.01, n=3):
        empty, out, i = v < lo, [], 0
        while i < len(v):
            if empty[i]:
                j = i
                while j < len(v) and empty[j]:
                    j += 1
                if j - i >= n:
                    out.append((i, j))
                i = j
            else:
                i += 1
        return out
    H, W = fg.shape
    rcut = [(a + b) // 2 for a, b in runs(fg.mean(1), n=8) if 0 < a and b < H]
    rows = list(zip([0] + rcut, rcut + [H]))
    out = []
    for y0, y1 in rows:
        ccut = [(a + b) // 2 for a, b in runs(fg[y0:y1].mean(0)) if 0 < a and b < W]
        cols = list(zip([0] + ccut, ccut + [W]))
        out += [(x0, x1, y0, y1) for x0, x1 in cols if fg[y0:y1, x0:x1].mean() > 0.05]
    return out


def junk(rgb: np.ndarray) -> int:
    """Saturated red or yellow pixels (the fringe): red-dominant, or yellow with blue far below both."""
    r, g, b = (rgb[..., k].astype(int) for k in range(3))
    mx, mn = rgb.max(-1).astype(int), rgb.min(-1).astype(int)
    sat = (mx - mn) / np.maximum(mx, 1)
    red = (r > 150) & (g < 90) & (b < 90)
    yel = (r > 170) & (g > 150) & (b < 80) & (sat > 0.6)
    return int((red | yel).sum())


def crop_box(alpha: np.ndarray, head_frac: float = 0.62) -> tuple:
    """Head and shoulders: a square from just above the top of the hair, side head_frac of the view's height,
    centred on the foreground of its top third."""
    H, W = alpha.shape
    fg = alpha > 0.5
    ys = np.flatnonzero(fg.any(1))
    top = max(0, ys[0] - int(0.03 * H))
    side = min(int(head_frac * H), H - top)
    band = fg[ys[0]: ys[0] + H // 3]
    cx = int(np.mean(np.flatnonzero(band.any(0)))) if band.any() else W // 2
    x0 = int(np.clip(cx - side // 2, 0, max(0, W - side)))
    return int(x0), int(top), int(x0 + min(side, W)), int(top + side)


def main() -> int:
    from pymatting import estimate_foreground_ml
    from rembg import new_session, remove
    OUT.mkdir(parents=True, exist_ok=True)
    src = np.asarray(Image.open(REF / "REF.png").convert("RGBA")).astype(np.float64) / 255.0
    boxes = panels((src[..., 3] * 255).astype(np.uint8))
    if len(boxes) != len(VIEWS):
        raise SystemExit(f"expected {len(VIEWS)} views, found {len(boxes)}: {boxes}")
    sess = new_session("birefnet-portrait")
    report = {}
    for name, (x0, x1, y0, y1) in zip(VIEWS, boxes):
        v = src[y0:y1, x0:x1]
        rgb, a0 = v[..., :3], v[..., 3:4]
        before = junk((rgb * 255).astype(np.uint8))                       # what the export saw (alpha dropped)
        comp = rgb * a0 + GREY * (1 - a0)                                 # step 2
        comp8 = Image.fromarray((comp * 255).round().astype(np.uint8))
        alpha = np.asarray(remove(comp8, session=sess, only_mask=True)).astype(np.float64) / 255.0   # step 3
        fg = estimate_foreground_ml(comp, alpha)                          # step 4
        out = fg * alpha[..., None] + WHITE * (1 - alpha[..., None])      # step 5
        out8 = (np.clip(out, 0, 1) * 255).round().astype(np.uint8)
        Image.fromarray(out8).save(OUT / f"{name}_full.png")
        Image.fromarray((alpha * 255).round().astype(np.uint8)).save(OUT / f"{name}_alpha.png")
        bx = crop_box(alpha)
        head = Image.fromarray(out8).crop(bx).resize((512, 512), Image.LANCZOS)
        head.save(OUT / f"{name}.png")
        Image.fromarray((alpha * 255).round().astype(np.uint8)).crop(bx).resize((512, 512), Image.LANCZOS) \
            .save(OUT / f"{name}_mask.png")
        report[name] = {"panel": [int(x0), int(x1), int(y0), int(y1)], "junk_px_before": before, "junk_px_after": junk(out8),
                        "junk_px_after_head_crop": junk(np.asarray(head)), "head_crop": list(bx)}
    (OUT / "report.json").write_text(json.dumps(report, indent=1))
    print(json.dumps(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
