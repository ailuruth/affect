"""Install the M3 fits into a `Learned` (engine/routes/learned_t.py): the utterance encoder (MiniLM + the 64-d
projection), Λ, q̂ and the population words model (surprisal), from ~/affect-models/fitted/ (engine/dyads/fit_*.py).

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


class PartialFit(RuntimeError):
    pass


def _complete(z, name: str) -> None:
    if "train_files" not in z.files or int(z["train_files"]) < int(z["train_planned"]) - EMPTY_RELEASED:
        got = int(z["train_files"]) if "train_files" in z.files else "unknown"
        raise PartialFit(f"{name}: fitted on {got} train files, the train side has more; refit it")


def install(L, fitted: Path = FITTED, encoder_model=None) -> list:
    """Fill L's encoder, Λ, q̂ and surprisal from the fits present; returns the names installed."""
    from engine.dyads.fit_text import KneserNey
    from engine.state import readers as R
    done = []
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
        done.append("qhat")
    if w_p.is_file():
        _complete(np.load(w_p), "words model")
        kn = KneserNey.load(w_p)
        if kn.s_lex_q is not None:
            L.surprisal = R.Surprisal(kn)
            done.append("surprisal")
    return done
