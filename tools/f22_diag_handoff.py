"""The F22 diagnostic hand-off (research/mechanism/to-test/f22-diagnosis.md; D162): an engine diagnosis, not a
falsifier, never registered or scored; F22.seamless.v1 stays the record. One channel (LD, the worst) and two test
people: the worst under the copy alone and the one nearest the median (picked by a copy-only pass of the net over all
eligible people, stated). For each, with the sealed run's own inputs and settings (eval/f22_recorded.py, f22_delayed_copy
ledger_only), per copy column (delay):
  * the governor: the time of its first latch (gov.first), its gain a over time (summary), latched_key() at the end,
    and at the end the evidence of the binding key (or, if none latched, of the key with the largest beta/se):
    n_eff, beta, se;
  * the ledger: hits on the copy column (fraction of frames changed);
  * the worst slope / c_k as sealed, and the comparisons: (1) net = ledger_only; (2) the metric on the counted routes
    alone, and on the output from the first latch onward; (3) invalid frames held at their last valid value and each
    file's level jump at the joins removed (the engine re-run on that input).
Aggregates only. No threshold, ceiling or governor constant is changed.
    uv run python -m tools.f22_diag_handoff
"""
from __future__ import annotations

import collections
import json
import sys
import time

import numpy as np

from engine.config.channels import TABLE
from engine.dyads import loader as Ld
from engine.dyads import recording as REC
from engine.dyads.calibrate import calibrate, person_of
from engine.shadow.governor import Governor, net_mode
from eval import config as C
from eval import drive as D
from eval import f22_delayed_copy as F22
from eval import recorded as R
from eval.metrics import worst_block_slope
from eval.recorded import PartnerSession
from eval.switches import ledger_for

CH = "LD"
K = TABLE.index(CH)
C_K = float(TABLE.c[K])
FS = R.FS
JOIN_S = 10.0


def held_channels(npz, scale) -> np.ndarray:
    """REC.channels with invalid frames held at their last valid value instead of 0."""
    z = np.load(npz, allow_pickle=False)
    cols = [str(c) for c in z["cols"]]
    b, s = scale
    cal10 = calibrate(z["u10"].astype(float), b, s, cols)
    v10 = np.asarray(z["valid10"], bool)
    T30 = len(z["hi30"])
    t30, t10 = np.arange(T30) / FS, (np.arange(len(cal10)) + 0.5) / 10.0

    def ffill(x, v):
        x = np.where(v, x, np.nan)
        idx = np.where(~np.isnan(x), np.arange(len(x)), 0)
        np.maximum.accumulate(idx, out=idx)
        out = x[idx]
        return np.nan_to_num(out, nan=0.0)                     # before the first valid frame: 0, as sealed
    U = np.zeros((T30, len(TABLE.codes)))
    for j, c in enumerate(cols):
        if c in TABLE.codes and c not in REC.HELD:
            U[:, TABLE.index(c)] = np.interp(t30, t10, ffill(cal10[:, j], v10))
    hi_idx = [cols.index(x) for x in ("LP", "CR", "JO")]
    hi = calibrate(z["hi30"].astype(float), b[hi_idx], s[hi_idx], ["LP", "CR", "JO"])
    v30 = np.asarray(z["valid30"], bool)[:T30]
    for k, c in enumerate(("LP", "CR", "JO")):
        U[:, TABLE.index(c)] = ffill(hi[:, k], v30)
    return np.where(REC.ONE_SIDED, np.clip(U, 0.0, 1.0), np.clip(U, -1.0, 1.0))


def held_session(paths, scale) -> PartnerSession:
    """As R.person_session on held channels, with each file shifted so its first JOIN_S mean meets the previous
    file's last JOIN_S mean (the level jump at the join removed), per channel, then clipped as the reader clips."""
    base = R.person_session(paths, scale)
    parts, prev = [], None
    n = int(JOIN_S * FS)
    for p in sorted(paths):
        U = held_channels(p, scale)
        if prev is not None:
            U = U + (prev[-n:].mean(0) - U[:n].mean(0))
        U = np.where(REC.ONE_SIDED, np.clip(U, 0.0, 1.0), np.clip(U, -1.0, 1.0))
        parts.append(U)
        prev = U
    return PartnerSession(np.concatenate(parts), FS, base.utterances, pid=base.pid)


def instrumented(u, r0, u0: float, mode: str, delays=C.F22_DELAYS_S) -> dict:
    """f22_delayed_copy.ledger_only's loop for one channel, logging the governor and the ledger per copy column."""
    T, n = len(u), len(delays)
    X = r0[:, None] + np.stack([F22.copy_of(u, d, FS) for d in delays], 1)
    led = ledger_for(None, FS, np.full(n + 1, C_K), mode)
    gov = None if mode == "ledger_only" else Governor(np.full(n + 1, C_K), FS, np.full(n + 1, u0))
    O = np.zeros((T, n + 1))
    a_trace = []
    for t in range(T):
        ut = np.full(n + 1, u[t])
        x = np.concatenate([X[t], r0[t:t + 1]])
        if gov is not None:
            x = gov.step(ut, x)
            if t % int(FS) == 0:
                a_trace.append(gov.a[:n].copy())
        O[t] = led.step(ut, x)
    lags = np.arange(0.0, C.F22_MAX_LAG_S + 1e-9, 1.0)
    U = np.repeat(u[:, None], n, 1)
    ws = worst_block_slope(U, O[:, :n], FS, lags, C.WINDOWS_S) / C_K                    # windows x delays
    out = {"worst_c_by_window_delay": np.round(ws, 3).tolist(), "worst_c": float(np.nanmax(ws)),
           "ledger_hits_copy": np.round(led.hits[:n] / T, 4).tolist(),
           "counted_frames_changed": float(np.mean(np.abs(O[:, n] - r0) > 1e-12))}
    if gov is None:
        return out
    A = np.array(a_trace)                                           # seconds x delays
    first = gov.first[:n]
    keys = gov.latched_key()[:n]
    ev = []
    for j in range(n):
        if keys[j] is not None:
            w, kind, lag, tau, b, se, ne = keys[j]
            ev.append({"latched": True, "window_s": w, "kind": kind, "lag_s": lag, "tau_s": tau,
                       "beta": round(b, 4), "se": round(se, 4), "n_eff": round(ne, 1)})
            continue
        best = None
        for S in gov.sets:
            z = np.abs(S["beta"][:, j, :]) / np.maximum(S["se"][:, j, :], 1e-12)
            m, q = np.unravel_index(int(np.nanargmax(z)), z.shape)
            if best is None or z[m, q] > best[0]:
                best = (float(z[m, q]), S["w"], S["kind"], float(S["beta"][m, j, q]), float(S["se"][m, j, q]),
                        float(S["neff"][m, j, q]))
        ev.append({"latched": False, "window_s": best[1], "kind": best[2], "beta": round(best[3], 4),
                   "se": round(best[4], 4), "n_eff": round(best[5], 1), "t": round(best[0], 2)})
    after = []
    for j in range(n):
        if first[j] < 0:
            after.append(None)
            continue
        i0 = int(first[j] * FS)
        if T - i0 < int(600 * FS):
            after.append("under 10 min after the latch")
            continue
        w = worst_block_slope(u[i0:], O[i0:, j], FS, lags, C.WINDOWS_S) / C_K
        after.append(round(float(np.nanmax(w)), 3))
    out.update({"gov_first_latch_s": np.round(first, 1).tolist(),
                "gov_a_min": np.round(A.min(0), 3).tolist(), "gov_a_median": np.round(np.median(A, 0), 3).tolist(),
                "gov_a_end": np.round(A[-1], 3).tolist(), "gov_share_a_below_1": np.round((A < 1).mean(0), 3).tolist(),
                "evidence_end": ev, "worst_c_from_first_latch": after})
    return out


def main() -> int:
    from engine.learn.fitted import install
    from engine.routes.learned_t import Learned
    from eval.f22_recorded import eligible
    from eval.m3_data_check import hours_by_person
    t_start = time.time()
    test = set(json.loads(Ld.SPLITS.read_text())["files"]["test"])
    paths = [p for p in sorted((Ld.ROOT / "reduced").glob("*/*/*.npz")) if p.stem in test]
    by = collections.defaultdict(list)
    for p in paths:
        by[person_of(p.stem)].append(p)
    hours = hours_by_person(paths)
    people, rule = eligible(hours)
    mode = net_mode()
    # pick: the copy alone through the sealed net (no counted routes), LD, every eligible person
    pick = {}
    for w in people:
        ps = R.person_session(by[w], R.scale_of(by[w]))
        u = ps.U[:, K]
        pick[w] = F22.ledger_only(u, C_K, FS, u_neutral=float(np.mean(u)))["worst_c"]
        pick[w] = float(np.nanmax(pick[w]))
    order = sorted(people, key=lambda w: pick[w])
    worst = order[-1]
    med = min(people, key=lambda w: abs(pick[w] - float(np.median(list(pick.values())))))
    chosen = [("worst", worst), ("median", med)] if med != worst else [("worst", worst)]
    L = Learned()
    installed = install(L)
    out = {"handoff": "research/mechanism/to-test/f22-diagnosis.md", "channel": CH, "c_k": C_K, "net": mode,
           "delays_s": list(C.F22_DELAYS_S), "windows_s": list(C.WINDOWS_S), "eligible": len(people), "rule": rule,
           "pick_copy_only_worst_c": sorted(round(v, 3) for v in pick.values()), "installed": installed, "people": {}}
    for tag, w in chosen:
        sc = R.scale_of(by[w])
        res = {"hours": round(hours[w], 2), "pick_worst_c": round(pick[w], 3)}
        for variant, ps in (("sealed", R.person_session(by[w], sc)), ("held_joined", held_session(by[w], sc))):
            tr = D.run(ps, L)
            r0 = (tr.y - tr.ybar)[:, K]
            u = ps.U[:, K]
            u0 = float(np.mean(u))
            v = {"net": instrumented(u, r0, u0, mode)}
            if variant == "sealed":
                v["ledger_only"] = instrumented(u, r0, u0, "ledger_only")
                lags = np.arange(0.0, C.F22_MAX_LAG_S + 1e-9, 1.0)
                v["counted_routes_alone_worst_c"] = round(float(np.nanmax(
                    worst_block_slope(u, r0, FS, lags, C.WINDOWS_S) / C_K)), 3)
            res[variant] = v
            print(json.dumps({"progress": tag, "variant": variant, "s": round(time.time() - t_start)}), flush=True)
        out["people"][tag] = res
    out["seconds"] = round(time.time() - t_start)
    dest = Ld.ROOT.parent / "f22_diag_handoff.json"
    dest.write_text(json.dumps(out, indent=1))
    print(json.dumps({"written": str(dest), "seconds": out["seconds"]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
