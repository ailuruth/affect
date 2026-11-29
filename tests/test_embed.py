"""The utterance embedding: local files only, every file hash-checked (A17); the projection refuses until fitted."""
import numpy as np
import pytest

from engine.boundary import embed


def test_projection_refuses_until_fitted(tmp_path):
    with pytest.raises(embed.NotFitted):
        embed.project(np.zeros(384), tmp_path / "missing.npz")


def test_projection_applies_the_frozen_fit(tmp_path):
    W = np.eye(384, 64, dtype=np.float32)
    np.savez(tmp_path / "p.npz", mean=np.ones(384, dtype=np.float32), W=W)
    out = embed.project(np.arange(384, dtype=np.float32), tmp_path / "p.npz")
    assert out.shape == (64,) and out[0] == -1.0 and out[5] == 4.0


def test_a17_refuses_an_unlisted_file(tmp_path):
    from engine.invariants.asserts import InvariantError
    (tmp_path / "config.json").write_text("{}")
    with pytest.raises(InvariantError):
        embed.load(tmp_path)


@pytest.mark.skipif(not embed.MODEL_DIR.is_dir(), reason="the model is downloaded at M1")
def test_real_model_embeds_offline():
    pytest.importorskip("sentence_transformers")
    m = embed.load()
    e = embed.embed(m, ["the old railway line", "a train track in the valley", "my cat sleeps"])
    assert e.shape == (3, 384) and float(e[0] @ e[1]) > float(e[0] @ e[2])
