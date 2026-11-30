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
    meta = dict(train_files=train_files, train_planned=20356, split="splits_v3.json")
    rng = np.random.default_rng(0)
    np.savez(d / "embed_projection_64.npz", mean=np.zeros(384, np.float32),
             W=rng.standard_normal((384, 64)).astype(np.float32), **meta)
    np.savez(d / "lambda.npz", W=rng.standard_normal((64, 3)) * 0.01, b=np.array([0.01, 0.0, 0.0]), **meta)
    np.savez(d / "qhat.npz", b0=-4.0, beta=np.zeros((5, 7)), knots=np.tile(np.linspace(0.05, 0.8, 6), (5, 1)),
             directions=np.array([-1, -1, 1, 1, 1.0]),
             inputs=np.array(["lam_his_last", "lam_his_prev", "lam_agent_last", "turn_order", "surprisal"]), **meta)
    np.savez(d / "popreader.npz", W1=rng.standard_normal((80, 64)) * 0.01, b1=np.zeros(64),
             W2=rng.standard_normal((64, 3)) * 0.01, b2=np.full(3, 0.1), Wv=np.zeros((64, 3)), bv=np.zeros(3), **meta)
    from engine.config.channels import TABLE
    from engine.routes.learned_t import ListenerDisplay
    ld = ListenerDisplay()
    np.savez(d / "listener_display.npz", W=np.full(ld.W.shape, 0.001), rows=np.array([TABLE.codes[i] for i in ld.out]),
             **meta)
    from engine.routes.learned_t import TurnModel
    tm = TurnModel()
    np.savez(d / "turns.npz", w_end=np.zeros(tm.N_IN + 1), w_haz=np.full(tm.N_IN + 1, 0.01), inputs=np.array(tm.inputs),
             **meta)
    texts = ["the cat sat on the mat", "a dog ran", "the dog sat"] * 4
    kn = KneserNey(texts)
    ms = np.array([kn.mean_surprisal(t) for t in texts])
    np.savez(d / "words_trigram.npz", **kn.arrays(), s_lex_quantiles=np.percentile(ms, np.linspace(0, 100, 1001)),
             **meta)


def test_install_complete_fits(tmp_path, monkeypatch):
    _write(tmp_path)
    monkeypatch.setattr(EMB, "PROJECTION", tmp_path / "embed_projection_64.npz")
    L = Learned()
    got = F.install(L, tmp_path, encoder_model=FakeST(), log=tmp_path / "none.jsonl")
    assert got == ["readers", "enc", "lam", "qhat", "pop", "ld", "turns", "surprisal"]
    assert np.allclose(L.pop(np.zeros(64), np.zeros(16)), 0.1) and L.ld.trained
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


def test_a_failed_f24_installs_qhat_disabled(tmp_path, monkeypatch):
    import json
    _write(tmp_path)
    monkeypatch.setattr(EMB, "PROJECTION", tmp_path / "embed_projection_64.npz")
    log = tmp_path / "log.jsonl"
    log.write_text(json.dumps({"event": "score", "test_id": "F24.qhat.calibration.v1", "passed": False}) + "\n")
    L = Learned()
    assert "qhat:disabled" in F.install(L, tmp_path, encoder_model=FakeST(), log=log)
    assert L.qhat.disabled and float(L.qhat(np.ones(5))) == 0.0


def test_the_committed_registry_decides_qhat_by_its_latest_f24_round():
    # round 1 (splits_v2) fired; round 2 (splits_v3, the refitted q̂) passed on 2026-11-30: q̂ is enabled again
    assert F.f24_failed() == set()


def test_a_fit_on_another_split_is_refused(tmp_path, monkeypatch):
    _write(tmp_path)
    z = dict(np.load(tmp_path / "lambda.npz"))
    z["split"] = np.array("splits_v2.json")
    np.savez(tmp_path / "lambda.npz", **z)
    monkeypatch.setattr(EMB, "PROJECTION", tmp_path / "embed_projection_64.npz")
    with pytest.raises(F.PartialFit, match="splits_v2"):
        F.install(Learned(), tmp_path, encoder_model=FakeST(), log=tmp_path / "none.jsonl")


def test_the_latest_f24_round_decides(tmp_path):
    import json
    log = tmp_path / "log.jsonl"
    ev = lambda tid, ok: json.dumps({"event": "score", "test_id": tid, "passed": ok})  # noqa: E731
    log.write_text(ev("F24.qhat.calibration.v1", False) + "\n" + ev("F24.qhat.calibration.v2", True) + "\n")
    assert F.f24_failed(log) == set()


def test_gate_readers_are_pi_tilde0_on_their_channels(tmp_path):
    from engine.routes.free_display import pi_tilde0
    from engine.routes.learned_t import OWN_READ_IDX, READ_IDX
    L = Learned()
    F.install(L, tmp_path, encoder_model=FakeST(), log=tmp_path / "none.jsonl")       # no fits: readers only
    x = np.random.default_rng(0).random(len(READ_IDX))
    assert np.allclose(L.gate_reader_his(x), np.clip(x @ pi_tilde0(READ_IDX), 0.0, 1.0))     # the reader clips, as read_vat
    assert L.gate_reader_own.W.shape == (len(OWN_READ_IDX), 3) and L.gate_reader_his is not L.reader_his


def test_installed_parts_survive_the_battery_copy(tmp_path, monkeypatch):
    import copy
    _write(tmp_path)
    monkeypatch.setattr(EMB, "PROJECTION", tmp_path / "embed_projection_64.npz")
    L = Learned()
    F.install(L, tmp_path, encoder_model=FakeST(), log=tmp_path / "none.jsonl")
    L2 = copy.deepcopy(L)                                    # eval/drive.py copies the learned parts per run
    assert L2.enc is L.enc and L2.surprisal is L.surprisal and L2.lam is not L.lam
