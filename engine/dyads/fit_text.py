"""Two text fits of spec §3.2, on the train side of splits_v2 only, through the same ASR normaliser as live text:

- **64-d projection:** PCA of the MiniLM embeddings (384-d, unit norm) of every train utterance, accumulated as a
  384 × 384 covariance (memory stays under 50 MB however many utterances). Written to the path
  engine/boundary/embed.py reads (`PROJECTION`, mean and W), so `embed.project` stops refusing.
- **Population words model:** an interpolated Kneser–Ney trigram (discount 0.75) over the normalised train
  transcripts, with every word seen fewer than twice mapped to <unk>; no download. Saved as plain arrays (no pickle).
  Its surprisal of a word in context is an input of q̂ (§1.5.5).
Neither reads a label, a face or a test person. Run once the transfer's train side is complete:
    uv run python -m engine.dyads.fit_text [--max-utterances N]
"""
from __future__ import annotations

import argparse
import collections
import json
import math
import time
from pathlib import Path

import numpy as np

from engine.boundary import embed as EMB
from engine.boundary.asr.normaliser import normalise
from engine.dyads import loader as Ld

SPLITS = Path(__file__).resolve().parents[2] / "research" / "harness" / "splits_v2.json"
WORDS_MODEL = EMB.MODELS_DIR / "fitted" / "words_trigram.npz"
DISCOUNT = 0.75
MIN_COUNT = 2
BOS, EOS, UNK = "<s>", "</s>", "<unk>"


def train_utterances(limit: int | None = None):
    """Normalised utterances (transcript segments) of train-side files, in a fixed order."""
    train = set(json.loads(SPLITS.read_text())["files"]["train"])
    n = 0
    for p in sorted((Ld.ROOT / "reduced").glob("*/*/*.jsonl")):
        if p.stem not in train:
            continue
        for line in p.read_text().splitlines():
            if not line.strip():
                continue
            t = normalise(json.loads(line).get("transcript", ""))
            if t:
                yield t
                n += 1
                if limit is not None and n >= limit:
                    return


def fit_projection(texts, model, batch: int = 512, k: int = 64) -> dict:
    """PCA by an accumulated covariance: {"mean" (384,), "W" (384, k), "explained", "n"}."""
    s = np.zeros(384)
    ss = np.zeros((384, 384))
    n = 0
    buf = []

    def flush():
        nonlocal n, s, ss
        e = EMB.embed(model, buf).astype(np.float64)
        s += e.sum(0)
        ss += e.T @ e
        n += len(buf)
        buf.clear()
    for t in texts:
        buf.append(t)
        if len(buf) == batch:
            flush()
    if buf:
        flush()
    mean = s / n
    cov = ss / n - np.outer(mean, mean)
    val, vec = np.linalg.eigh(cov)
    order = np.argsort(val)[::-1][:k]
    return {"mean": mean.astype(np.float32), "W": vec[:, order].astype(np.float32),
            "explained": float(val[order].sum() / val.sum()), "n": n}


class KneserNey:
    """Interpolated Kneser–Ney trigram."""

    def __init__(self, sentences=None, tri=None, vocab=None):
        """From sentences (the fit), or from saved trigram counts and vocabulary (`load`)."""
        if tri is None:
            sentences = [s.split() for s in sentences]
            freq = collections.Counter(w for s in sentences for w in s)
            self.vocab = sorted({w for w, c in freq.items() if c >= MIN_COUNT} | {UNK, EOS})
            keep = set(self.vocab)
            tri = collections.Counter()
            for s in sentences:
                ws = [BOS, BOS] + [w if w in keep else UNK for w in s] + [EOS]
                for i in range(2, len(ws)):
                    tri[(ws[i - 2], ws[i - 1], ws[i])] += 1
        else:
            self.vocab = list(vocab)
        # continuation counts for the lower orders
        self.c3 = tri
        self.c3_ctx = collections.Counter()
        self.n3_ctx = collections.Counter()
        cont2 = collections.Counter()
        for (a, b, c), k in tri.items():
            self.c3_ctx[(a, b)] += k
            self.n3_ctx[(a, b)] += 1
            cont2[(b, c)] += 1
        self.c2 = cont2
        self.c2_ctx = collections.Counter()
        self.n2_ctx = collections.Counter()
        cont1 = collections.Counter()
        for (b, c), k in cont2.items():
            self.c2_ctx[b] += k
            self.n2_ctx[b] += 1
            cont1[c] += 1
        self.c1 = cont1
        self.c1_total = sum(cont1.values())
        self.V = len(self.vocab)

    def _p1(self, w):
        return (max(self.c1.get(w, 0) - DISCOUNT, 0) / self.c1_total
                + DISCOUNT * len(self.c1) / self.c1_total / self.V)

    def _p2(self, b, w):
        d = self.c2_ctx.get(b, 0)
        if d == 0:
            return self._p1(w)
        return max(self.c2.get((b, w), 0) - DISCOUNT, 0) / d + DISCOUNT * self.n2_ctx[b] / d * self._p1(w)

    def prob(self, a, b, w):
        w = w if w in self.c1 or w == EOS else UNK
        d = self.c3_ctx.get((a, b), 0)
        if d == 0:
            return self._p2(b, w)
        return (max(self.c3.get((a, b, w), 0) - DISCOUNT, 0) / d
                + DISCOUNT * self.n3_ctx[(a, b)] / d * self._p2(b, w))

    def surprisal(self, words) -> list:
        """−log2 p of each word given the two before it (sentence start padded)."""
        ws = [BOS, BOS] + list(words)
        return [-math.log2(self.prob(ws[i - 2], ws[i - 1], ws[i])) for i in range(2, len(ws))]

    def arrays(self) -> dict:
        """Plain arrays for np.savez (no pickle): the vocabulary and each count table as index triples."""
        idx = {w: i for i, w in enumerate([BOS] + self.vocab)}
        t = np.array([(idx[a], idx[b], idx[c], k) for (a, b, c), k in self.c3.items()], dtype=np.int64)
        return {"vocab": np.array([BOS] + self.vocab), "trigrams": t}

    @classmethod
    def load(cls, path=None):
        z = np.load(path or WORDS_MODEL, allow_pickle=False)
        names = [str(w) for w in z["vocab"]]
        tri = collections.Counter({(names[a], names[b], names[c]): int(k) for a, b, c, k in z["trigrams"]})
        kn = cls(tri=tri, vocab=names[1:])
        kn.s_lex_q = z["s_lex_quantiles"] if "s_lex_quantiles" in z.files else None
        return kn

    def mean_surprisal(self, text: str) -> float:
        """Mean bits per word of a normalised utterance (its end of sentence included)."""
        ws = text.split()
        return float(np.mean(self.surprisal(ws + [EOS])))

    def s_lex(self, text: str) -> float:
        """s_lex in [0, 1]: the utterance's mean surprisal as its quantile among the train utterances (D136)."""
        return float(np.interp(self.mean_surprisal(text), self.s_lex_q, np.linspace(0.0, 1.0, len(self.s_lex_q))))


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--max-utterances", type=int, default=None)
    args = p.parse_args(argv)
    t0 = time.time()
    texts = list(train_utterances(args.max_utterances))
    model = EMB.load()
    proj = fit_projection(texts, model)
    EMB.PROJECTION.parent.mkdir(parents=True, exist_ok=True)
    kn = KneserNey(texts)
    # s_lex's scale: quantiles of the train utterances' mean surprisal (1,001 points)
    ms = np.array([kn.mean_surprisal(t) for t in texts])
    from engine.dyads.fit_lambda import train_paths
    paths, planned = train_paths()
    np.savez(WORDS_MODEL, **kn.arrays(), s_lex_quantiles=np.percentile(ms, np.linspace(0, 100, 1001)),
             train_files=len(paths), train_planned=planned)
    np.savez(EMB.PROJECTION, mean=proj["mean"], W=proj["W"], train_files=len(paths), train_planned=planned)
    held = texts[-2000:]
    ppl = 2 ** np.mean([x for s in held for x in kn.surprisal(s.split())])
    print(json.dumps({"utterances": len(texts), "pca_explained_64": round(proj["explained"], 3), "vocab": kn.V,
                      "trigrams": len(kn.c3), "perplexity_on_last_2000_seen": round(float(ppl), 1),
                      "seconds": round(time.time() - t0)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
