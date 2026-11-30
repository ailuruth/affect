"""The text fits (engine/dyads/fit_text.py): the Kneser–Ney trigram is a distribution and prefers what it saw;
the PCA projection keeps the leading directions. Synthetic text and vectors only."""
import numpy as np
import pytest

from engine.dyads import fit_text as F


CORPUS = ["the train runs along the valley", "the train runs fast", "a heron stands in the river",
          "the heron stands still", "the river runs along the valley"] * 5


def test_kn_probabilities_sum_to_one_over_the_vocabulary():
    kn = F.KneserNey(CORPUS)
    for ctx in (("the", "train"), (F.BOS, F.BOS), ("never", "seen")):
        total = sum(kn.prob(ctx[0], ctx[1], w) for w in kn.vocab)
        assert total == pytest.approx(1.0, abs=1e-9), ctx


def test_kn_prefers_seen_continuations_and_unknown_words_have_high_surprisal():
    kn = F.KneserNey(CORPUS)
    s_seen = kn.surprisal("the train runs".split())[-1]
    s_odd = kn.surprisal("the train stands".split())[-1]
    s_unknown = kn.surprisal("the train zzz".split())[-1]
    assert s_seen < s_odd and s_seen < s_unknown


def test_pca_projection_on_constructed_embeddings(monkeypatch):
    rng = np.random.default_rng(0)
    basis = np.linalg.qr(rng.standard_normal((384, 384)))[0]
    def fake_embed(model, texts):
        z = rng.standard_normal((len(texts), 384)) * np.r_[np.full(64, 3.0), np.full(320, 0.1)]
        return (z @ basis.T).astype(np.float32)
    monkeypatch.setattr(F.EMB, "embed", fake_embed)
    out = F.fit_projection([f"t{i}" for i in range(3000)], model=None, batch=256)
    assert out["W"].shape == (384, 64) and out["explained"] > 0.98 and out["n"] == 3000


def test_words_model_reloads_exactly_and_s_lex_is_a_quantile(tmp_path):
    import numpy as np
    from engine.dyads.fit_text import KneserNey
    texts = ["the cat sat on the mat", "the dog sat on the log", "a cat and a dog", "the cat ran"] * 3
    kn = KneserNey(texts)
    ms = np.array([kn.mean_surprisal(t) for t in texts])
    p = tmp_path / "w.npz"
    np.savez(p, **kn.arrays(), s_lex_quantiles=np.percentile(ms, np.linspace(0, 100, 1001)))
    k2 = KneserNey.load(p)
    for t in ("the cat sat", "a dog ran on the mat", "zebra"):
        assert k2.surprisal(t.split()) == kn.surprisal(t.split())
    assert k2.s_lex("the cat sat on the mat") < k2.s_lex("mat the on zebra") <= 1.0
