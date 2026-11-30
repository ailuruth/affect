"""Installing the M3 fits: complete fits fill the encoder, Λ, q̂ and surprisal; a partial fit is refused."""
import numpy as np
import pytest

from engine.boundary import embed as EMB
from engine.dyads.fit_text import KneserNey
from engine.learn import fitted as F
from engine.routes.learned_t import Learned


class FakeST:
    def encode(self, texts, normalize_embeddings=True, convert_to_numpy=True):
        out = np.zeros((len(texts), 384), np.float32)
        for i, t in enumerate(texts):
            out[i, len(t) % 384] = 1.0
        return out


def _write(d, train_files=20270):
    meta = dict(train_files=train_files, train_planned=20356)
    rng = np.random.default_rng(0)
    np.savez(d / "embed_projection_64.npz", mean=np.zeros(384, np.float32),
             W=rng.standard_normal((384, 64)).astype(np.float32), **meta)
    np.savez(d / "lambda.npz", W=rng.standard_normal((64, 3)) * 0.01, b=np.array([0.01, 0.0, 0.0]), **meta)
    np.savez(d / "qhat.npz", b0=-4.0, beta=np.zeros((5, 7)), knots=np.tile(np.linspace(0.05, 0.8, 6), (5, 1)),
             directions=np.array([-1, -1, 1, 1, 1.0]),
             inputs=np.array(["lam_his_last", "lam_his_prev", "lam_agent_last", "turn_order", "surprisal"]), **meta)
    texts = ["the cat sat on the mat", "a dog ran", "the dog sat"] * 4
    kn = KneserNey(texts)
    ms = np.array([kn.mean_surprisal(t) for t in texts])
    np.savez(d / "words_trigram.npz", **kn.arrays(), s_lex_quantiles=np.percentile(ms, np.linspace(0, 100, 1001)),
             **meta)


def test_install_complete_fits(tmp_path, monkeypatch):
    _write(tmp_path)
    monkeypatch.setattr(EMB, "PROJECTION", tmp_path / "embed_projection_64.npz")
    L = Learned()
    got = F.install(L, tmp_path, encoder_model=FakeST())
    assert got == ["enc", "lam", "qhat", "surprisal"]
    e = L.enc.encode("the cat sat")
    assert e.shape == (64,) and np.any(e) and not np.any(L.enc.encode(""))
    assert abs(float(L.qhat(np.zeros(5))) - 1 / (1 + np.exp(4.0))) < 1e-12
    assert 0.0 <= float(L.surprisal(e, "the cat sat")) <= 1.0 and float(L.surprisal(e, "")) == 0.0
    assert "enc" not in L.untrained() and "lam" not in L.untrained()


def test_partial_fit_is_refused(tmp_path, monkeypatch):
    _write(tmp_path, train_files=16000)
    monkeypatch.setattr(EMB, "PROJECTION", tmp_path / "embed_projection_64.npz")
    with pytest.raises(F.PartialFit):
        F.install(Learned(), tmp_path, encoder_model=FakeST())
