"""Readers and word encoders (spec §1.3 "Readers", §1.2.6, §3.2). Knowing only: their outputs enter the partner-load terms, initiative,
the gates' masked inputs and draft scoring, never a gain on a path to the face.

UNTRAINED STUBS. Every learned part here has its declared shape and a `trained = False` flag; weights are zero (or,
for the encoder, a fixed hashing placeholder) until the offline fit (M3) or replay (M8) writes them:
  - `Encoder`: placeholder for MiniLM (384-d) -> frozen 64-d projection (M2/M3). A deterministic hashed
    bag-of-words, so that different words give different codes in mechanism tests; it is not a model of meaning.
  - `Lambda` (64 -> 3, ridge; 192 weights), `PopReader` (64 + 16 -> 64 -> 3), `WordToV` (64 + 16 -> 1),
    `Surprisal` (the population words model), `Progress` (pi_topic of the words-only partner model),
    `PiTilde0` (the own-body inverse on his masked calibrated face -> (V, A, T)), `PNameMap` (P4's word -> display map).
All stubs propagate provenance tags (engine/invariants/tagged.py) so that the type trace sees their sources.
"""
from __future__ import annotations

import hashlib

import numpy as np

from engine.config.innate import ENTRIES
from engine.invariants.tagged import Tagged, tags_of

DIMS = ENTRIES["embedding_dims"].value
E_DIM = DIMS["e"]
TOPIC_DIM = DIMS["topic"]


class TText(str):
    """A string carrying provenance tags (trace mode only): his words ("T:utterance") or the agent's ("O:own_heard")."""
    tags: frozenset = frozenset()

    @classmethod
    def wrap(cls, s: str, tags) -> "TText":
        o = cls(s)
        o.tags = frozenset(tags)
        return o


def text_tags(words) -> frozenset:
    out = frozenset()
    for w in ([words] if isinstance(words, str) else words):
        out |= getattr(w, "tags", frozenset())
    return out


def _carry(value: np.ndarray, tags: frozenset):
    return Tagged.wrap(value, tags) if tags else value


def _word_code(w: str) -> np.ndarray:
    seed = int.from_bytes(hashlib.sha256(w.lower().encode("utf-8")).digest()[:8], "little")
    return np.random.default_rng(seed).standard_normal(E_DIM)


class MiniLMEncoder:
    """The utterance encoder of spec §1.2.6: MiniLM (384-d, unit norm) through the frozen 64-d projection fitted at
    M3 (engine/boundary/embed.py). Zeros for no words. Topic slot: as the placeholder's rule, the largest
    coordinate among the first 16 (here the leading principal components) until the population reader's topics."""
    trained = True

    def __init__(self, model=None):
        from engine.boundary import embed as EMB
        self._emb = EMB
        self.model = model if model is not None else EMB.load()
        self._cache = {}

    def __deepcopy__(self, memo):
        """Frozen and read-only (its cache only memoises): a copy of the learned parts shares it (eval/drive.py
        copies the learned parts for every run; the encoder holds the model and the embed module)."""
        return self

    def prime(self, texts) -> None:
        """Embed many texts in one batch into the cache (the same vectors encode() would give, a batch at a time)."""
        new = sorted({t.strip() for t in texts if t.strip()} - set(self._cache))
        if new:
            E = np.asarray(self._emb.project(self._emb.embed(self.model, new)), dtype=np.float64)
            self._cache.update(zip(new, E))

    def clear(self) -> None:
        self._cache.clear()

    def encode(self, words):
        words = [words] if isinstance(words, str) else list(words)
        tg = text_tags(words)
        text = " ".join(str(w) for w in words).strip()
        if not text:
            return _carry(np.zeros(E_DIM), tg)
        if text not in self._cache:
            self._cache[text] = np.asarray(self._emb.project(self._emb.embed(self.model, [text]))[0], dtype=np.float64)
        return _carry(self._cache[text].copy(), tg)

    def topic(self, words) -> int:
        v = np.asarray(self.encode(words))
        return int(np.argmax(np.abs(v[:TOPIC_DIM]))) if np.any(v) else 0


class Encoder:
    """Placeholder utterance encoder -> e[64] (hashed bag of words, unit norm; zeros for no words)."""
    trained = False

    def encode(self, words):
        words = [words] if isinstance(words, str) else list(words)
        tg = text_tags(words)
        toks = [t for w in words for t in str(w).lower().split() if t]
        v = np.zeros(E_DIM)
        for t in toks:
            v = v + _word_code(t)
        n = np.linalg.norm(v)
        if n > 0:
            v = v / n
        return _carry(v, tg)

    def topic(self, words) -> int:
        """Topic slot of an utterance (placeholder: the hashed code's largest coordinate among the first 16)."""
        v = np.asarray(self.encode(words))
        return int(np.argmax(np.abs(v[:TOPIC_DIM]))) if np.any(v) else 0


class _Linear:
    trained = False

    def __init__(self, n_in: int, n_out: int):
        self.W = np.zeros((n_in, n_out))
        self.b = np.zeros(n_out)

    def __call__(self, x):
        return x @ self.W + self.b


class Lambda(_Linear):
    """Lambda: e[64] -> listener response (V, A, T) of a listener's masked face; Lambda_V is coordinate 0."""

    def __init__(self):
        super().__init__(E_DIM, 3)


class PopReader:
    """Population word reader: (e[64], topic[16]) -> 64 -> (V, A, T) in [0, 1], with its own confidence per coordinate
    (`confidence`). Untrained: 0 and confidence 0 (N_L = 0, spec §1.3)."""
    trained = False

    def __init__(self):
        self.W1 = np.zeros((E_DIM + TOPIC_DIM, 64))
        self.b1 = np.zeros(64)
        self.W2 = np.zeros((64, 3))
        self.b2 = np.zeros(3)

        # confidence head (S39; INNATE `reader_confidence_form`): log of the reader's predictive variance over the
        # population variance of its target, per coordinate, fitted with the reader (Gaussian likelihood) at M3.
        self.Wv = np.zeros((64, 3))
        self.bv = np.zeros(3)

    def _hidden(self, e, topic_code):
        return np.tanh(np.concatenate([e, topic_code]) @ self.W1 + self.b1)

    def __call__(self, e, topic_code):
        return np.clip(self._hidden(e, topic_code) @ self.W2 + self.b2, 0.0, 1.0)

    def confidence(self, e, topic_code):
        """c in [0, 1] per (V, A, T): 1 - var_pred / var_pop. 0 when the reader's predictive variance is the
        population's (it has learned nothing about this utterance, and an untrained reader: Wv = bv = 0); 1 only for
        a certain decoding. Lowering of N_L is weighted by c (low-information evidence counts only upward)."""
        ratio = np.exp(self._hidden(e, topic_code) @ self.Wv + self.bv)
        return np.clip(1.0 - ratio, 0.0, 1.0)


class WordToV(_Linear):
    """Word -> V map (taught by the threat reflex in replay, M8): v_w in [0, 1]."""

    def __init__(self):
        super().__init__(E_DIM + TOPIC_DIM, 1)

    def __call__(self, e, topic_code):
        return np.clip((np.concatenate([e, topic_code]) @ self.W + self.b)[0], 0.0, 1.0)


class Surprisal:
    """Lexical surprisal s_lex in [0, 1] of his words under the frozen population words model (M3; the quantile of
    the utterance's mean surprisal among train utterances, D136). Untrained: 0. `e` carries the provenance."""
    trained = False

    def __init__(self, model=None):
        self.model = model
        self.trained = model is not None

    def __deepcopy__(self, memo):
        """The frozen population words model is shared by copies (2.6 M trigrams; never written)."""
        return self

    def __call__(self, e, text: str = ""):
        if self.model is None or not str(text).strip():
            return e[0] * 0.0
        return e[0] * 0.0 + self.model.s_lex(str(text))


class Progress:
    """pi_topic: words-only partner model's error over the previous 8 minus the latest 4 utterances (M8). Untrained: 0."""
    trained = False

    def __call__(self, e):
        return e[0] * 0.0


class PiTilde0(_Linear):
    """The own-body reader on his masked calibrated face (channels of `read_idx`) -> (V, A, T). Untrained stub."""

    def __init__(self, n_in: int):
        super().__init__(n_in, 3)

    def __call__(self, x):
        return np.clip(x @ self.W + self.b, 0.0, 1.0)


class PNameMap(_Linear):
    """P4: the agent's own heard words -> attenuation of each named display channel, in [0, p_name_max]."""

    def __init__(self):
        super().__init__(E_DIM, 33)
        self.bound = ENTRIES["p_name_max"].value

    def __call__(self, e):
        return np.clip(e @ self.W + self.b, 0.0, self.bound)


def topic_code(slot: int, like=None):
    v = np.zeros(TOPIC_DIM)
    v[slot % TOPIC_DIM] = 1.0
    return _carry(v, tags_of(like)) if like is not None else v


class HeadId:
    """Face head H_id of one person (spec §1.3): his calibrated face on the read channels -> (V, A, T), ridge lambda 2,
    trained nightly on the frozen population reader's decoding of his words (M8); used only after >= 400 of his
    utterances (`head_id_min_utterances`). Knowing only. Untrained: 0."""

    def __init__(self, n_in: int):
        self.W = np.zeros((n_in, 3))
        self.b = np.zeros(3)
        self.trained = False

    def __call__(self, x):
        return np.clip(x @ self.W + self.b, 0.0, 1.0) if self.trained else x[..., :3] * 0.0


class Adapter:
    """The per-person adapter (spec §1.3): topic code[16] -> offset on the population reader's (V, A, T), in
    [-0.15, 0.15] (`adapter_bound`), trained nightly only on separated, partner-initiated reports (S40). Untrained: 0."""

    def __init__(self):
        self.W = np.zeros((TOPIC_DIM, 3))
        self.b = np.zeros(3)
        self.bound = ENTRIES["adapter_bound"].value
        self.trained = False

    def __call__(self, topic):
        return np.clip(topic @ self.W + self.b, -self.bound, self.bound)
