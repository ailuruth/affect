"""Reference definitions read verbatim from research/foundations/sims (for regression tests only).

Each loader takes the exact source text of the reference function(s) out of the sims file and executes only that
text, with the sample rate given, so the tests compare the engine with the reference's own formula. Constructed
signals; never evidence about behaviour.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
from scipy.signal import lfilter

ROOT = Path(__file__).resolve().parents[1]
SIMS = ROOT / "research" / "foundations" / "sims"


def lfilter_unfused(b, a, x, axis=-1):
    """scipy.signal.lfilter's direct form II transposed recursion, with every product rounded before it is added.

    The sims references were computed on x86-64, where scipy's compiled lfilter rounds each product. scipy's
    arm64 macOS build fuses them (clang contracts `z + b*x` into one fused multiply-add by default), so on the
    operator's Mac lfilter differs from the reference's arithmetic in the last bits (about 4e-17, measured
    2026-11-29). The regression tests compare the engine with the reference arithmetic, not with whichever build of
    scipy is installed, so they use this. Same operation order as scipy's `_imp_lfilter`; b and a are normalised
    by a[0] as scipy does."""
    b = np.atleast_1d(np.asarray(b, dtype=float))
    a = np.atleast_1d(np.asarray(a, dtype=float))
    b, a = b / a[0], a / a[0]
    k = max(len(a), len(b))
    b = np.concatenate([b, np.zeros(k - len(b))])
    a = np.concatenate([a, np.zeros(k - len(a))])
    x = np.moveaxis(np.asarray(x, dtype=float), axis, -1)
    y = np.empty_like(x)
    z = [np.zeros(x.shape[:-1]) for _ in range(k - 1)]
    for n in range(x.shape[-1]):
        xn = x[..., n]
        if k == 1:
            y[..., n] = xn * b[0]
            continue
        yn = z[0] + b[0] * xn
        for i in range(k - 2):
            z[i] = z[i + 1] + xn * b[i + 1] - yn * a[i + 1]
        z[k - 2] = xn * b[k - 1] - yn * a[k - 1]
        y[..., n] = yn
    return np.moveaxis(y, -1, axis)


def _lines(path: Path, start: str, count: int = 1) -> str:
    src = path.read_text().splitlines()
    i = next(n for n, ln in enumerate(src) if ln.startswith(start))
    return "\n".join(src[i:i + count]) + "\n"


def g9(fs: float = 10.0) -> dict:
    """lp, delay and fast of design-g9/ledger_lag120.py, executed at sample rate fs."""
    p = SIMS / "design-g9" / "ledger_lag120.py"
    src = (_lines(p, "def lp(x, tau)") + _lines(p, "def delay(x, n)", 2) + _lines(p, "def fast(u, G, dl=0.45)"))
    ns = {"np": np, "lfilter": lfilter_unfused, "fs": fs}
    exec(src, ns)
    return ns


def g9_partners() -> dict:
    """The seed-910 partners u, u2 of design-g9 (2 h at 10 Hz), built by the reference's own code."""
    p = SIMS / "design-g9" / "ledger_lag120.py"
    src = p.read_text()
    body = src[src.index("def lp(x, tau)"):src.index('print(f"partners')]
    ns = {"np": np, "lfilter": lfilter, "fs": 10.0, "os": __import__("os")}
    exec(body, ns)
    return ns


def g5(fs: float) -> dict:
    """lp, the cone trace constants TAU_M, F_M, F_BI and bp of design-g5/checks.py, at sample rate fs."""
    p = SIMS / "design-g5" / "checks.py"
    src = (_lines(p, "def lp(x, tau, fs):", 2) + _lines(p, "TAU_M = ") + _lines(p, "F_M = ") + _lines(p, "F_BI = ")
           + _lines(p, "def bp(x): return lp(x, 20.0, fs) - lp(x, 90.0, fs)"))
    ns = {"np": np, "lfilter": lfilter, "fs": fs}
    exec(src, ns)
    return ns


def g7_gate() -> dict:
    """KN and phi of design-g7/checks.py, and the evaluation formula of its fitted gate (fit_gate's return line)."""
    p = SIMS / "design-g7" / "checks.py"
    src = _lines(p, "KN = ") + _lines(p, "def phi(X):", 5)
    ns = {"np": np}
    exec(src, ns)
    ret = _lines(p, "    return lambda x, b=b, m_ref=m_ref, drop=drop:").strip()
    ns["gate_expr"] = ret[len("return "):]
    return ns


def rev2_lib():
    """research/foundations/sims/scaled-safety-net/rev2_lib.py as a module (numpy only; it reads check.py's
    definitions itself): `Governor2`, `LedgerE0`, the partner recipe, `engine_baseline`, `causal_copy`,
    `counted_routes`. Loaded once."""
    import importlib.util
    import sys
    name = "_rev2_lib_ref"
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, SIMS / "scaled-safety-net" / "rev2_lib.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        sys.modules[name] = mod
    return sys.modules[name]
