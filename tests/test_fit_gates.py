"""Gate runner: onsets found from his face; her return read 0.3-1.5 s after; g and g_o vectors of the engine's shape."""
import numpy as np

from engine.config.channels import TABLE
from engine.dyads import fit_gates as F
from engine.routes.learned_t import Learned


def _person(T, smile_at=None, amp=0.6):
    U = np.zeros((T, len(TABLE.codes)))
    hi = np.zeros((T, 3))
    if smile_at is not None:
        i = int(smile_at * 30)
        hi[i:i + 60, 0] = amp
        hi[i:i + 60, 1] = amp
        U[i:i + 60, TABLE.index("LP")] = amp
    raw = (hi[:, 0] + hi[:, 1]) / 2 + 0.1
    return {"U": U, "hi": hi, "raw_smile": raw, "segs": [(1.0, 2.0, "the bus was late", [("the", 1.2), ("bus", 1.5),
                                                                                       ("was", 1.7), ("late", 2.0)],
                                                          "The bus was late.")], "who": "x"}


def test_run_direction_finds_the_onset_and_her_return():
    T = 30 * 20
    his, her = _person(T, smile_at=8.0), _person(T, smile_at=8.6, amp=0.4)
    g, go = F.run_direction(Learned(), his, her, np.random.default_rng(0))
    assert len(g) == 1
    x, size, ret, laugh, t_on = g[0]
    assert abs(t_on - 8.0) < 0.1
    assert x.shape == (18,) and abs(size - F.e_plus(his["hi"])[240:270].max()) < 1e-12
    assert ret > 0.2 and not laugh                              # she smiles 0.6 s later; no jaw: a smile, not a laugh
    assert len(go) > 5 and go[0][0].shape == (5,) and all(0.0 <= y <= 1.0 for _, y in go)


def test_own_heard_turns():
    oh = F.own_heard([(1.0, 2.0, "is it late", [("Is", 1.3), ("it", 1.6), ("late?", 2.0)], "Is it late?")])
    assert oh[0][0] == 2.0 and oh[0][1].template == "question" and oh[0][1].words == ("is", "it", "late")


def test_fit_gate_recovers_a_monotone_exp_relation():
    rng = np.random.default_rng(0)
    n = 4000
    X = rng.random((n, 2))
    y = np.exp(-1.0 + 1.5 * X[:, 0]) + 0.05 * rng.standard_normal(n)
    who = np.repeat(np.arange(80), n // 80)
    r = F.fit_gate(X, y, who)
    assert r["directions"][0] == 1.0 and r["held_mse"] < 0.5 * r["held_mse_constant"]
    d = r["directions"][:, None]
    assert np.all((d == 0) | (r["beta"] * d >= -1e-12))


def test_fit_all_on_one_stratum():
    rng = np.random.default_rng(1)
    n = 3000
    Xg = rng.random((n, 18))
    s = {"Xg": Xg, "size": np.full(n, 0.5), "ret": 0.5 * np.exp(-1 + Xg[:, 0]), "laugh": rng.random(n) < 0.3,
         "who_g": np.repeat(np.arange(60), n // 60), "stratum_g": np.where(np.arange(n) < 2000, "improvised", "naturalistic"),
         "Xgo": rng.random((n, 5)), "ygo": rng.random(n), "who_go": np.repeat(np.arange(60), n // 60),
         "stratum_go": np.where(np.arange(n) < 1000, "improvised", "naturalistic")}
    r = F.fit_all(s, "improvised")
    assert r["n_g"] == 2000 and r["n_go"] == 1000 and r["g"]["directions"][0] == 1.0
