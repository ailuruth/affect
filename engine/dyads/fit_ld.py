"""L_d, the listener display (spec §1.5.5, §3.2; engine/routes/learned_t.py `ListenerDisplay`): ridge from the
features the engine computes live, phi = concat over the turn events ("his utterance ended", "session started") of
onehot(2-s bin of the time since, 0-20 s) (x) (1, reader V, A, T of his last utterance, Λ(his words)[3]), to the
listener's channels on his own scale minus his 20-s pre-utterance mean, in 2-s bins over 0-20 s after each speaker
utterance end and after the conversation's start. λ chosen on the val side. Train side of the split.

Mirrors the live features exactly: one sample per (event, bin); "since his utterance" resets at his next utterance
end, as live; the reader and Λ are those of his last utterance (the population reader's and Λ's frozen fits).

Rows fitted from what this Mac holds: BI, BO, LD, LP, CR (FAUValue) and HP, TILT (head pose). Held at 0, with the
reason (D142): VG (the gaze encodings' axes are not documented, so which column is vertical is unknown), FR and EN
(voice features need the audio, which was not downloaded), RT (its target, "the listener's next-turn word timing",
needs a definition first). Normal equations are accumulated per conversation (a few kB), so memory stays small.
    uv run python -m engine.dyads.fit_ld
"""
from __future__ import annotations

import collections
import json
import time

import numpy as np

from engine.boundary import embed as EMB
from engine.boundary.asr.normaliser import normalise
from engine.config.channels import TABLE
from engine.dyads import fit_lambda as FL
from engine.dyads import fit_popreader as FP
from engine.dyads import loader as Ld
from engine.dyads.calibrate import calibrate, person_of, scales
from engine.routes.learned_t import BIN_S, N_BINS, ListenerDisplay

OUT = EMB.MODELS_DIR / "fitted" / "listener_display.npz"
FITTED_ROWS = ("BI", "BO", "LD", "LP", "CR", "HP", "TILT")
HELD_ZERO = {"VG": "gaze axes undocumented", "FR": "no audio downloaded", "EN": "no audio downloaded",
             "RT": "target needs a definition"}
LAMBDAS = (0.1, 1.0, 10.0, 100.0, 1000.0)
PRE_S = 20.0
FPS10 = 10.0


def bin_mean(x, valid, t0: float, t1: float):
    i0, i1 = int(round(t0 * FPS10)), int(round(t1 * FPS10))
    if i0 < 0 or i1 > len(x) or i1 <= i0:
        return None
    v = valid[i0:i1]
    return x[i0:i1][v].mean(0) if v.mean() >= 0.5 else None


def samples(his_utts, listener, valid, T_s: float, ld: ListenerDisplay):
    """[(phi, target[len(FITTED_ROWS)])] for one direction of one conversation.
    his_utts: [(t_start, t_end, vat[3], lam[3])] in time order; listener: [T10, len(FITTED_ROWS)] on his scale."""
    out = []
    zero3 = np.zeros(3)
    first_end = his_utts[0][1] if his_utts else np.inf
    for b in range(N_BINS):                                     # session start: no pre-mean (his own scale is 0)
        t0, t1 = b * BIN_S, (b + 1) * BIN_S
        if t1 > first_end:
            break
        y = bin_mean(listener, valid, t0, t1)
        if y is not None:
            out.append((ld.features(zero3, zero3, None, t0 + BIN_S / 2), y))
    for i, (ts, te, vat, lam) in enumerate(his_utts):
        pre = bin_mean(listener, valid, ts - PRE_S, ts)
        if pre is None:
            continue
        nxt = his_utts[i + 1][1] if i + 1 < len(his_utts) else np.inf
        for b in range(N_BINS):
            t0, t1 = te + b * BIN_S, te + (b + 1) * BIN_S
            if t1 > nxt or t1 > T_s:
                break
            y = bin_mean(listener, valid, t0, t1)
            if y is None:
                continue
            mid = t0 + BIN_S / 2
            out.append((ld.features(vat, lam, mid - te, mid if mid < N_BINS * BIN_S else None), y - pre))
    return out


class Normal:
    def __init__(self, p: int, k: int):
        self.XtX, self.XtY, self.YtY, self.n = np.zeros((p, p)), np.zeros((p, k)), np.zeros(k), 0

    def add(self, rows):
        if not rows:
            return
        X = np.stack([r[0] for r in rows])
        Y = np.stack([r[1] for r in rows])
        self.XtX += X.T @ X
        self.XtY += X.T @ Y
        self.YtY += (Y ** 2).sum(0)
        self.n += len(rows)

    def solve(self, lam: float):
        return np.linalg.solve(self.XtX + lam * np.eye(len(self.XtX)), self.XtY)

    def mse(self, W) -> np.ndarray:
        return (self.YtY - 2 * np.einsum("pk,pk->k", W, self.XtY) + np.einsum("pk,pq,qk->k", W, self.XtX, W)) / max(self.n, 1)


def conversation_streams(paths, sc, model, lam_fit, pop_fit, ld):
    """Yield (rows) for both directions of each conversation of `paths`."""
    by = collections.defaultdict(list)
    for p in paths:
        by[p.stem.rsplit("_P", 1)[0]].append(p)
    for _, ps in sorted(by.items()):
        if len(ps) != 2 or any(person_of(p.stem) not in sc for p in ps):
            continue
        side = []
        for p in ps:
            z = np.load(p, allow_pickle=False)
            cols = [str(c) for c in z["cols"]]
            b, sg = sc[person_of(p.stem)]
            cal = calibrate(z["u10"].astype(float), b, sg, cols)
            idx = [cols.index(c) for c in FITTED_ROWS]
            segs = []
            for line in p.with_suffix(".jsonl").read_text().splitlines():
                if line.strip():
                    s = json.loads(line)
                    t = normalise(s.get("transcript", ""))
                    if t and s.get("start") is not None and s.get("end") is not None:
                        segs.append((float(s["start"]), float(s["end"]), t))
            side.append((cal[:, idx], np.asarray(z["valid10"], bool), sorted(segs, key=lambda x: x[1])))
        for (_, _, segs), (lis, lval, _) in ((side[0], side[1]), (side[1], side[0])):
            if segs:
                E = EMB.project(EMB.embed(model, [t for _, _, t in segs]))
                X = FP.inputs(E)
                h = np.tanh(X @ pop_fit["W1"] + pop_fit["b1"])
                vat = np.clip(h @ pop_fit["W2"] + pop_fit["b2"], 0.0, 1.0)
                lam = E @ lam_fit["W"] + lam_fit["b"]
                utts = [(s, e, vat[i], lam[i]) for i, (s, e, _) in enumerate(segs)]
            else:
                utts = []
            yield samples(utts, lis, lval, len(lis) / FPS10, ld)


def main() -> int:
    t0 = time.time()
    sides = json.loads(Ld.SPLITS.read_text())["files"]
    reduced = sorted((Ld.ROOT / "reduced").glob("*/*/*.npz"))
    train = [p for p in reduced if p.stem in set(sides["train"])]
    val = [p for p in reduced if p.stem in set(sides["val"])]
    _, planned = FL.train_paths()
    lam_fit, pop_fit = np.load(FL.OUT), np.load(FP.OUT)
    for name, z in (("Λ", lam_fit), ("population reader", pop_fit)):
        if str(z["split"]) != Ld.SPLITS.name or int(z["train_files"]) != len(train):
            raise SystemExit(f"{name} was not fitted on the current train side; refit it first")
    model = EMB.load()
    ld = ListenerDisplay()
    p = ld.W.shape[1]
    tr, va = Normal(p, len(FITTED_ROWS)), Normal(p, len(FITTED_ROWS))
    for rows in conversation_streams(train, scales(train), model, lam_fit, pop_fit, ld):
        tr.add(rows)
    for rows in conversation_streams(val, scales(val), model, lam_fit, pop_fit, ld):
        va.add(rows)
    scores = {lam: float(va.mse(tr.solve(lam)).mean()) for lam in LAMBDAS}
    best = min(scores, key=scores.get)
    Wk = tr.solve(best)                                         # [p, len(FITTED_ROWS)]
    W = np.zeros_like(ld.W)
    out_codes = [TABLE.codes[i] for i in ld.out]
    for j, c in enumerate(FITTED_ROWS):
        W[out_codes.index(c)] = Wk[:, j]
    var_val = va.YtY / max(va.n, 1)
    r2 = 1 - va.mse(Wk) / np.maximum(var_val, 1e-12)
    np.savez(OUT, W=W, rows=np.array(out_codes), fitted_rows=np.array(FITTED_ROWS), lam=best,
             train_files=len(train), train_planned=planned, split=Ld.SPLITS.name)
    print(json.dumps({"train_samples": tr.n, "val_samples": va.n, "lambda": best,
                      "val_mse_by_lambda": {str(k): round(v, 6) for k, v in scores.items()},
                      "val_r2_vs_zero": dict(zip(FITTED_ROWS, [round(float(x), 4) for x in r2])),
                      "held_zero": HELD_ZERO, "seconds": round(time.time() - t0)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
