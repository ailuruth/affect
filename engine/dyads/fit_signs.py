"""The dyad sign prior (spec §3.2 "sign mask, cross-entry sign prior"; INNATE sign_prior, face_channels): the sign of
the 1-min block co-variation of a listener's channel k with the speaker's channel j, over the train side of splits_v2,
kept where |ρ| ≥ 0.2, on face pairs only (both channels facial action units). It is what the held cone's learned
cross entries on face pairs may take (engine/routes/cone.py `pair_sign`); everything else stays the agent's own
synergy sign.

Co-variation is within conversations: each 1-min block mean is centred on its conversation's mean before the pooled
Pearson ρ, so who is more expressive overall sets nothing. Both directions of every conversation are used. MCL is not
in Seamless, so its pairs stay 0. No label, no test person. Run:
    uv run python -m engine.dyads.fit_signs
"""
from __future__ import annotations

import collections
import json
from pathlib import Path

import numpy as np

from engine.boundary import embed as EMB
from engine.config.channels import TABLE
from engine.config.innate import ENTRIES
from engine.dyads import loader as Ld

SPLITS = Path(__file__).resolve().parents[2] / "research" / "harness" / "splits_v2.json"
OUT = EMB.MODELS_DIR / "fitted" / "dyad_sign_prior.npz"
_P = ENTRIES["sign_prior"].value
FACE = list(ENTRIES["face_channels"].value)
FPS10 = 10.0


def block_means(u10, valid, block_frames: int):
    """[n_blocks, cols] means over valid frames; blocks with under half their frames valid are dropped."""
    n = len(u10) // block_frames
    out, keep = [], []
    for b in range(n):
        s = slice(b * block_frames, (b + 1) * block_frames)
        v = valid[s]
        if v.mean() >= 0.5:
            out.append(u10[s][v].mean(0))
            keep.append(b)
    return np.array(out), keep


def fit(pairs, cols) -> tuple:
    """pairs: [(u10_a, valid_a, u10_b, valid_b)] -> (rho[len(cols), len(cols)] listener k x speaker j, n blocks)."""
    bf = int(_P["block_s"] * FPS10)
    L, S = [], []
    for ua, va, ub, vb in pairs:
        T = min(len(ua), len(ub))
        ma, ka = block_means(np.asarray(ua[:T], float), np.asarray(va[:T], bool), bf)
        mb, kb = block_means(np.asarray(ub[:T], float), np.asarray(vb[:T], bool), bf)
        common = sorted(set(ka) & set(kb))
        if len(common) < 2:
            continue
        xa = ma[[ka.index(b) for b in common]]
        xb = mb[[kb.index(b) for b in common]]
        xa, xb = xa - xa.mean(0), xb - xb.mean(0)
        L += [xa, xb]
        S += [xb, xa]                     # both directions: each person is once the listener
    L, S = np.concatenate(L), np.concatenate(S)
    Lz = (L - L.mean(0)) / np.where(L.std(0) > 0, L.std(0), 1)
    Sz = (S - S.mean(0)) / np.where(S.std(0) > 0, S.std(0), 1)
    return Lz.T @ Sz / len(L), len(L)


def sign_table(rho, cols) -> np.ndarray:
    """(33, 33) on channel indices: sign(ρ) on face pairs with |ρ| ≥ abs_rho_min, else 0; diagonal 0 (the diagonal
    is the cone's own)."""
    D = np.zeros((len(TABLE.codes), len(TABLE.codes)))
    for a, ck in enumerate(cols):
        for b, cj in enumerate(cols):
            if ck == cj or ck not in FACE or cj not in FACE:
                continue
            if abs(rho[a, b]) >= _P["abs_rho_min"]:
                D[TABLE.index(ck), TABLE.index(cj)] = np.sign(rho[a, b])
    return D


def main() -> int:
    train = set(json.loads(SPLITS.read_text())["files"]["train"])
    by_pair = collections.defaultdict(list)
    for p in sorted((Ld.ROOT / "reduced").glob("*/*/*.npz")):
        if p.stem in train:
            by_pair[p.stem.rsplit("_P", 1)[0]].append(p)
    pairs, cols = [], None
    for key, ps in sorted(by_pair.items()):
        if len(ps) != 2:
            continue
        a, b = (np.load(p, allow_pickle=False) for p in ps)
        cols = [str(c) for c in a["cols"]]
        pairs.append((a["u10"], a["valid10"], b["u10"], b["valid10"]))
    face_cols = [c for c in cols if c in FACE]
    idx = [cols.index(c) for c in face_cols]
    rho, n = fit([(ua[:, idx], va, ub[:, idx], vb) for ua, va, ub, vb in pairs], face_cols)
    D = sign_table(rho, face_cols)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    np.savez(OUT, dyad_prior=D, rho=rho, cols=np.array(face_cols))
    pos, neg = int((D > 0).sum()), int((D < 0).sum())
    print(json.dumps({"conversations": len(pairs), "blocks": n, "positive": pos, "negative": neg,
                      "strongest": sorted(((round(float(rho[a, b]), 3), face_cols[a], face_cols[b])
                                           for a in range(len(face_cols)) for b in range(len(face_cols)) if a != b),
                                          key=lambda x: -abs(x[0]))[:8]}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
