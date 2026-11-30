"""The population word reader (spec §3.2; engine/state/readers.py `PopReader`): (e[64], topic[16]) -> 64 -> (V, A, T),
target the speaker's own masked face loads over the 20 s after the utterance (Π̃₀ with LP, CR, BU masked, at the
speaker's scale: the E-need instrument's read), MLP with MSE. Its confidence head (INNATE reader_confidence_form):
log of the predictive variance over the population variance per coordinate, fitted after the mean by the Gaussian
likelihood with the mean held fixed. Train side of the split only.

- Topic slot: the encoder's rule (`MiniLMEncoder.topic`: the largest |coordinate| among the first 16 of e[64]).
- A window needs half its frames valid. Adam, minibatches of 4,096, early stopping on 10 % of train speakers held
  aside (their R² per coordinate is reported); then the final weights are those at the best held-aside epoch.
Run:
    uv run python -m engine.dyads.fit_popreader [--max-pairs N]
"""
from __future__ import annotations

import argparse
import collections
import json
import time

import numpy as np

from engine.boundary import embed as EMB
from engine.boundary.asr.normaliser import normalise
from engine.dyads import fit_lambda as FL
from engine.dyads import loader as Ld
from engine.dyads.calibrate import calibrate, person_of, scales

OUT = EMB.MODELS_DIR / "fitted" / "popreader.npz"
WINDOW_S = 20.0
TOPIC = 16


def speaker_targets(tr, own_read, own_valid) -> list:
    """[(normalised text, target[3])]: the speaker's own masked read over the 20 s after each of his utterances."""
    out = []
    for s in tr:
        if s.get("end") is None:
            continue
        text = normalise(s.get("transcript", ""))
        if not text:
            continue
        t1 = float(s["end"])
        y = FL.window_mean(own_read, own_valid, t1, t1 + WINDOW_S)
        if y is not None:
            out.append((text, y))
    return out


def collect(paths, max_pairs=None) -> list:
    sc = scales(paths)
    by = collections.defaultdict(list)
    for p in paths:
        by[p.stem.rsplit("_P", 1)[0]].append(p)
    rows = []
    for k, (_, ps) in enumerate(sorted(by.items())):
        if max_pairs is not None and k >= max_pairs:
            break
        for p in ps:
            who = person_of(p.stem)
            if who not in sc:
                continue
            z = np.load(p, allow_pickle=False)
            cols = [str(c) for c in z["cols"]]
            b, sg = sc[who]
            tr = [json.loads(x) for x in p.with_suffix(".jsonl").read_text().splitlines() if x.strip()]
            read = FL.masked_read(calibrate(z["u10"].astype(float), b, sg, cols), cols)
            rows += [(who, t, y) for t, y in speaker_targets(tr, read, np.asarray(z["valid10"], bool))]
    return rows


def inputs(E) -> np.ndarray:
    slot = np.argmax(np.abs(E[:, :TOPIC]), axis=1)
    onehot = np.zeros((len(E), TOPIC), np.float32)
    onehot[np.arange(len(E)), slot] = 1.0
    onehot[~np.any(E, axis=1)] = 0.0
    onehot[~np.any(E, axis=1), 0] = 1.0                 # the encoder's rule: slot 0 for no words
    return np.concatenate([E, onehot], axis=1).astype(np.float32)


def train(X, Y, held, epochs: int = 30, seed: int = 0) -> dict:
    import torch
    torch.manual_seed(seed)
    Xt, Yt = torch.tensor(X), torch.tensor(Y, dtype=torch.float32)
    tr_idx, he_idx = np.flatnonzero(~held), np.flatnonzero(held)
    l1, l2 = torch.nn.Linear(X.shape[1], 64), torch.nn.Linear(64, 3)
    lv = torch.nn.Linear(64, 3)
    opt = torch.optim.Adam(list(l1.parameters()) + list(l2.parameters()), lr=1e-3)
    mean = lambda x: l2(torch.tanh(l1(x)))  # noqa: E731
    var_pop = Yt[tr_idx].var(0)
    best, best_state, rng = np.inf, None, np.random.default_rng(seed)
    for ep in range(epochs):
        for b in np.array_split(rng.permutation(tr_idx), max(1, len(tr_idx) // 4096)):
            opt.zero_grad()
            loss = ((mean(Xt[b]) - Yt[b]) ** 2).mean()
            loss.backward()
            opt.step()
        with torch.no_grad():
            h_loss = float(((mean(Xt[he_idx]) - Yt[he_idx]) ** 2).mean())
        if h_loss < best - 1e-7:
            best, best_ep = h_loss, ep
            best_state = [p.detach().clone() for p in (l1.weight, l1.bias, l2.weight, l2.bias)]
        elif ep - best_ep >= 4:
            break
    with torch.no_grad():
        for p, v in zip((l1.weight, l1.bias, l2.weight, l2.bias), best_state):
            p.copy_(v)
        pred_held = mean(Xt[he_idx]).numpy()
    # the confidence head: log(var_pred / var_pop), Gaussian likelihood with the mean held fixed
    opt2 = torch.optim.Adam(lv.parameters(), lr=1e-3)
    with torch.no_grad():
        H = torch.tanh(l1(Xt))
        R2 = (l2(H) - Yt) ** 2
    for ep in range(10):
        for b in np.array_split(rng.permutation(tr_idx), max(1, len(tr_idx) // 4096)):
            opt2.zero_grad()
            logv = lv(H[b]) + torch.log(var_pop)
            (0.5 * (R2[b] / torch.exp(logv) + logv)).mean().backward()
            opt2.step()
    Yh = Y[he_idx]
    r2 = [float(1 - ((Yh[:, k] - pred_held[:, k]) ** 2).sum() / ((Yh[:, k] - Yh[:, k].mean()) ** 2).sum())
          for k in range(3)]
    with torch.no_grad():
        conf = np.clip(1 - np.exp(lv(H[he_idx]).numpy()), 0, 1).mean(0)
    f = lambda t: t.detach().numpy().astype(np.float64)  # noqa: E731
    return {"W1": f(l1.weight).T, "b1": f(l1.bias), "W2": f(l2.weight).T, "b2": f(l2.bias), "Wv": f(lv.weight).T,
            "bv": f(lv.bias), "held_r2": r2, "held_confidence_mean": conf.tolist(), "epochs": best_ep + 1}


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--max-pairs", type=int, default=None)
    args = a.parse_args(argv)
    t0 = time.time()
    paths, planned = FL.train_paths()
    rows = collect(paths, args.max_pairs)
    model = EMB.load()
    texts = [t for _, t, _ in rows]
    E = np.concatenate([EMB.project(EMB.embed(model, texts[i:i + 512])) for i in range(0, len(texts), 512)])
    X, Y = inputs(E), np.stack([y for _, _, y in rows]).astype(np.float32)
    who = np.array([w for w, _, _ in rows])
    people = np.unique(who)
    held = np.isin(who, np.random.default_rng(0).choice(people, size=max(1, len(people) // 10), replace=False))
    fit = train(X, Y, held)
    report = {k: fit.pop(k) for k in ("held_r2", "held_confidence_mean", "epochs")}
    if args.max_pairs is None:
        np.savez(OUT, **fit, train_files=len(paths), train_planned=planned, split=Ld.SPLITS.name)
    print(json.dumps({"train_files": len(paths), "utterances": len(rows), "speakers": int(len(people)),
                      "target_mean": [round(float(x), 4) for x in Y.mean(0)],
                      "target_sd": [round(float(x), 4) for x in Y.std(0)], **report,
                      "written": args.max_pairs is None, "seconds": round(time.time() - t0)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
