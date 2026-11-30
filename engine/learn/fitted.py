"""Install the M3 fits into a `Learned` (engine/routes/learned_t.py): the utterance encoder (MiniLM + the 64-d
projection), Λ, q̂, the population word reader, the listener display L_d, the turn model and the population words model
(surprisal), from ~/affect-models/fitted/ (engine/dyads/fit_*.py).

A part whose held-out F24 test fired is installed **disabled** (spec §3.2 "Any part failing F24 is disabled (set to
its context-free constant or 0)"): `F24_TESTS` maps each sealed F24 test id to the part it governs, and the
scored result is read from the committed registry's log (research/eval/registry/log.jsonl). The engine reads only the
pass/fail of those files; eval/ is not imported.

A fit is installed only when it saw the whole train side: its recorded train_files is at least train_planned minus
the released files that are empty (86 on this Mac, D118; they never reduce). A partial fit is refused, so the engine
never runs on a fit made while the transfer was still going. Parts without a fit stay untrained stubs.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np

from engine.boundary import embed as EMB

FITTED = EMB.MODELS_DIR / "fitted"
EMPTY_RELEASED = 86
REGISTRY_LOG = Path(__file__).resolve().parents[2] / "research" / "eval" / "registry" / "log.jsonl"
F24_TESTS = {"F24.qhat.calibration.v1": "qhat", "F24.qhat.calibration.v2": "qhat"}


def f24_failed(log: Path = REGISTRY_LOG) -> set:
    """The parts whose most recently scored F24 test failed (the registry log's "score" events, in order): a later
    round on refitted parts replaces an earlier one."""
    import json
    last = {}
    if Path(log).is_file():
        for line in Path(log).read_text().splitlines():
            rec = json.loads(line) if line.strip() else {}
            if rec.get("event") == "score" and rec.get("test_id") in F24_TESTS:
                last[F24_TESTS[rec["test_id"]]] = rec.get("passed")
    return {part for part, passed in last.items() if passed is False}


class PartialFit(RuntimeError):
    pass


def _complete(z, name: str) -> None:
    from engine.dyads import loader as Ld
    if "split" not in z.files or str(z["split"]) != Ld.SPLITS.name:
        got = str(z["split"]) if "split" in z.files else "an unrecorded split"
        raise PartialFit(f"{name}: fitted on {got}, the engine's split is {Ld.SPLITS.name}; refit it")
    if "train_files" not in z.files or int(z["train_files"]) < int(z["train_planned"]) - EMPTY_RELEASED:
        got = int(z["train_files"]) if "train_files" in z.files else "unknown"
        raise PartialFit(f"{name}: fitted on {got} train files, the train side has more; refit it")


def install(L, fitted: Path = FITTED, encoder_model=None, log: Path = REGISTRY_LOG) -> list:
    """Fill L's encoder, Λ, q̂ and surprisal from the fits present; returns the names installed ("qhat:disabled"
    when its F24 test fired)."""
    from engine.dyads.fit_text import KneserNey
    from engine.routes.free_display import pi_tilde0
    from engine.routes.learned_t import OWN_READ_IDX, READ_IDX
    from engine.state import readers as R
    done = []
    # the face readers the gates see through (fix G, D101): Π̃₀ on each reader's channels, innate from day 1 (spec
    # §1.3, §1.5.4), then frozen as the gates' copies; nightly replay (M8) retrains reader_his / reader_own only
    L.reader_his.W, L.reader_his.b = pi_tilde0(READ_IDX), np.zeros(3)
    L.reader_own.W, L.reader_own.b = pi_tilde0(OWN_READ_IDX), np.zeros(3)
    L.reader_his.trained = L.reader_own.trained = True
    L.freeze_gate_readers()
    done.append("readers")
    lam_p, q_p, w_p = Path(fitted) / "lambda.npz", Path(fitted) / "qhat.npz", Path(fitted) / "words_trigram.npz"
    if EMB.PROJECTION.is_file() and lam_p.is_file():
        _complete(np.load(EMB.PROJECTION), "64-d projection")
        z = np.load(lam_p)
        _complete(z, "Λ")
        L.enc = R.MiniLMEncoder(encoder_model)
        L.lam.W, L.lam.b = np.asarray(z["W"], float), np.asarray(z["b"], float)
        L.lam.trained = True
        done += ["enc", "lam"]
    if q_p.is_file() and "lam" in done:
        z = np.load(q_p)
        _complete(z, "q̂")
        assert tuple(str(x) for x in z["inputs"]) == L.qhat.names, "q̂ fit inputs differ from qhat_form"
        L.qhat.knots, L.qhat.beta = np.asarray(z["knots"], float), np.asarray(z["beta"], float)
        L.qhat.b0, L.qhat.directions = float(z["b0"]), np.asarray(z["directions"], float)
        L.qhat.trained = True
        if "qhat" in f24_failed(log):
            L.qhat.disabled = True              # F24 fired: the context-free constant (0), it reads nothing
            done.append("qhat:disabled")
        else:
            done.append("qhat")
    pop_p, ld_p = Path(fitted) / "popreader.npz", Path(fitted) / "listener_display.npz"
    if pop_p.is_file() and "enc" in done:
        z = np.load(pop_p)
        _complete(z, "population reader")
        for k in ("W1", "b1", "W2", "b2", "Wv", "bv"):
            setattr(L.pop, k, np.asarray(z[k], float))
        L.pop.trained = True
        done.append("pop")
    if ld_p.is_file() and "pop" in done:
        z = np.load(ld_p)
        _complete(z, "L_d")
        from engine.config.channels import TABLE
        assert [str(c) for c in z["rows"]] == [TABLE.codes[i] for i in L.ld.out], "L_d fit rows differ from the engine's"
        L.ld.W = np.asarray(z["W"], float)
        L.ld.trained = True
        done.append("ld")
    gp = Path(fitted) / "gates.npz"
    if gp.is_file() and "readers" in done:
        z = np.load(gp)
        _complete(z, "gates")
        for name, gm in (("g", L.gates.g), ("go", L.gates.g_o)):
            assert z[f"{name}_beta"].shape == gm.beta.shape, f"{name} fit shape differs from the engine's"
            gm.knots, gm.beta = np.asarray(z[f"{name}_knots"], float), np.asarray(z[f"{name}_beta"], float)
            gm.b0, gm.directions = float(z[f"{name}_b0"]), np.asarray(z[f"{name}_directions"], float)
            gm.m_ref = float(z["m_ref"]) if name == "g" else 1.0
            gm.trained = True
        done.append("gates")
    tm_p = Path(fitted) / "turns.npz"
    if tm_p.is_file():
        z = np.load(tm_p)
        _complete(z, "turn model")
        assert tuple(str(x) for x in z["inputs"]) == L.turns.inputs, "turn model fit inputs differ from the engine's"
        L.turns.w_end, L.turns.w_haz = np.asarray(z["w_end"], float), np.asarray(z["w_haz"], float)
        L.turns.trained = True
        done.append("turns")
        th_p = Path(fitted) / "theta_end.npz"
        if th_p.is_file():
            z = np.load(th_p)
            from engine.dyads import loader as Ld
            if str(z["split"]) == Ld.SPLITS.name:
                L.turns.theta_end = float(z["theta_end"])   # provisional while its latency is the spec's budget (D147)
                done.append("theta_end")
    if w_p.is_file():
        _complete(np.load(w_p), "words model")
        kn = KneserNey.load(w_p)
        if kn.s_lex_q is not None:
            L.surprisal = R.Surprisal(kn)
            done.append("surprisal")
    return done
