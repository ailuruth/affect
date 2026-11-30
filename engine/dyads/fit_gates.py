"""The gate fit's recording runner (spec §1.5.4, §3.2; D149): the engine's own GateInputs and body tick on recorded
conversations, the listener in the agent's place, her *recorded* face as the agent's own; samples g's and g_o's input
vectors exactly as `Run.fast_step` builds them (g_vector, go_vector), with their targets. The fit itself follows.

Per direction (him speaking, her listening), at the frame clock:
- GateInputs.fast on his calibrated read channels and her own-read channels (engine/dyads/recording.py);
- at each 2-Hz tick, Run.slow_tick with his utterances ended since the last tick, his words delivered so far in the
  current one, her finished turns as OwnHeard, and V_F from his derived streams;
- at each of his smile onsets (engine/dyads/laughs.py `onsets`; laugh = also the jaw test): the g vector, his onset
  size (max E⁺ of his (LP + CR)/2 over the next 1 s) and her return (max E⁺ of hers over 0.3-1.5 s after);
- every 4th tick (2 s): the g_o vector and its target, her raw (LP + CR)/2 over the next 3 s over her median raw
  (LP + CR)/2 in the interaction, clipped to [0, 1] (spec §3.2).
The cone, ledger, appraisal outputs and free display are not run: the gates' inputs do not read them. Samples are
written under ~/affect-models (per-onset rows are data: never committed). Run on the split's train side:
    uv run python -m engine.dyads.fit_gates collect [--directions N]
"""
from __future__ import annotations

import argparse
import collections
import json
import time

import numpy as np
from scipy.signal import lfilter

from engine.boundary import embed as EMB
from engine.boundary.derived import derived, threat_reflex
from engine.dyads import fit_lambda as FL
from engine.dyads import loader as Ld
from engine.dyads import recording as REC
from engine.dyads.calibrate import calibrate, person_of, scales
from engine.dyads.laughs import onsets
from engine.routes.gates import g_vector, go_vector
from engine.routes.learned_t import OWN_READ_IDX, READ_IDX, Learned
from engine.shadow.shadow import Run
from engine.state.body import Session, SlowInputs
from engine.state.types import Utterance, heard_at_playback

SAMPLES = EMB.MODELS_DIR / "fitted" / "gate_samples.npz"
FS, SLOW_DT = REC.FS, 0.5
RETURN_WIN, SIZE_S, GO_S, GO_EVERY = (0.3, 1.5), 1.0, 3.0, 4


def e_plus(hi30_cal) -> np.ndarray:
    x = (np.asarray(hi30_cal, float)[:, 0] + np.asarray(hi30_cal, float)[:, 1]) / 2
    a = 1 - np.exp(-1 / (4.0 * FS))
    return np.maximum(x - lfilter([a], [1, -(1 - a)], x), 0.0)


def own_heard(segs) -> list:
    """[(t_end, OwnHeard)] of her finished turns, word times from the transcript where they line up."""
    out = []
    for st, en, text, words, raw in segs:
        toks = text.split()
        ends = [e for _, e in words] if len(words) == len(toks) else list(np.linspace(st, en, len(toks) + 1)[1:])
        tmpl = "question" if raw.rstrip().endswith("?") else "statement"
        out.append((en, heard_at_playback(toks, ends, tmpl, st)))
    return out


def run_direction(L: Learned, his, her, rng) -> tuple:
    """his, her: dicts with U [T, 33], hi (calibrated LP, CR, JO at 30 Hz), raw_smile (raw (LP + CR)/2), segs.
    -> (g rows [(x_g, size, ret, laugh)], g_o rows [(x_go, target)])."""
    T = min(len(his["U"]), len(her["U"]))
    U, Uo = his["U"][:T], her["U"][:T]
    b_id = np.concatenate([U.mean(0), np.zeros(3)])
    run = Run(L, Session(K=0.6), b_id, FS)
    enc = L.enc
    if hasattr(enc, "prime"):                                  # every prefix his words will be delivered as
        enc.clear()
        enc.prime([" ".join(w for w, _ in seg[3][:k]) for seg in his["segs"] for k in range(1, len(seg[3]) + 1)]
                  + [seg[2] for seg in his["segs"]] + [seg[2] for seg in her["segs"]])
    ons = {int(round(t * FS)): (t, jaw) for t, jaw, _ in onsets(his["hi"][:T])}
    e_his, e_her = e_plus(his["hi"][:T]), e_plus(her["hi"][:T])
    med = float(np.median(her["raw_smile"][:T])) or 1e-6
    oh = own_heard(her["segs"])
    utt_i = oh_i = 0
    segs = his["segs"]
    g_rows, go_rows, tick = [], [], 0
    pend_u, pend_o = [], []
    next_tick = 0.0
    for n in range(T):
        t = n / FS
        while utt_i < len(segs) and segs[utt_i][1] <= t:
            st, en, text, words, raw = segs[utt_i]
            pend_u.append(Utterance("him", tuple(text.split()), text, en, raw))
            utt_i += 1
        while oh_i < len(oh) and oh[oh_i][0] <= t:
            pend_o.append(oh[oh_i][1])
            oh_i += 1
        u = U[n]
        run.gi.fast(u[list(READ_IDX)], Uo[n][list(OWN_READ_IDX)])
        if t >= next_tick - 1e-9:
            cur = segs[utt_i] if utt_i < len(segs) and segs[utt_i][0] <= t else None
            delivered = tuple(w for w, e in cur[3] if e <= t) if cur else ()
            run.V_F = threat_reflex(derived(u, 0.4))
            run.slow_tick(SlowInputs(t, tuple(pend_u), tuple(pend_o), True, delivered, 0.0,
                                     float(rng.uniform())), u[list(READ_IDX)])
            pend_u, pend_o = [], []
            next_tick += SLOW_DT
            tick += 1
            b = run.body
            if tick % GO_EVERY == 0 and n + int(GO_S * FS) <= T:
                y = float(np.clip(her["raw_smile"][n:n + int(GO_S * FS)].mean() / med, 0.0, 1.0))
                go_rows.append((np.asarray(go_vector(run.gi, b.Dp_word, b.lam_delivered, b.lam_own, b.q_trace),
                                           float), y))
        if n in ons:
            i0, i1 = n + int(RETURN_WIN[0] * FS), n + int(RETURN_WIN[1] * FS)
            if i1 <= T:
                size = float(e_his[n:n + int(SIZE_S * FS)].max())
                b = run.body
                x = np.asarray(g_vector(run.gi, b.Dp_word, b.lam_delivered, b.lam_own, b.q_trace), float)
                g_rows.append((x, size, float(e_her[i0:i1].max()), bool(ons[n][1])))
    return g_rows, go_rows


def person(p, sc) -> dict:
    z = np.load(p, allow_pickle=False)
    cols = [str(c) for c in z["cols"]]
    b, sg = sc[person_of(p.stem)]
    idx = [cols.index(x) for x in ("LP", "CR", "JO")]
    hi = calibrate(z["hi30"].astype(float), b[idx], sg[idx], ["LP", "CR", "JO"])
    raw = z["hi30"].astype(float)
    return {"U": REC.channels(p, (b, sg)), "hi": hi, "raw_smile": (raw[:, 0] + raw[:, 1]) / 2,
            "segs": REC.segments(p), "who": person_of(p.stem)}


def collect(L: Learned, paths, n_directions: int, seed: int = 0) -> dict:
    sc = scales(paths)
    by = collections.defaultdict(list)
    for p in paths:
        by[p.stem.rsplit("_P", 1)[0]].append(p)
    dirs = [(k, h) for k, v in sorted(by.items()) if len(v) == 2 and all(person_of(p.stem) in sc for p in v)
            for h in (0, 1)]
    rng = np.random.default_rng(seed)
    pick = [dirs[i] for i in rng.permutation(len(dirs))[:n_directions]]
    G, GO = [], []
    for k, h in pick:
        ps = sorted(by[k])
        his, her = person(ps[h], sc), person(ps[1 - h], sc)
        g_rows, go_rows = run_direction(L, his, her, rng)
        G += [(*r, her["who"]) for r in g_rows]
        GO += [(*r, her["who"]) for r in go_rows]
    return {"Xg": np.array([r[0] for r in G]), "size": np.array([r[1] for r in G]),
            "ret": np.array([r[2] for r in G]), "laugh": np.array([r[3] for r in G]),
            "who_g": np.array([r[4] for r in G]), "Xgo": np.array([r[0] for r in GO]),
            "ygo": np.array([r[1] for r in GO]), "who_go": np.array([r[2] for r in GO]), "directions": len(pick),
            "directions_available": len(dirs)}


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("action", choices=("collect",))
    a.add_argument("--directions", type=int, default=3000)
    a.add_argument("--trial", action="store_true", help="untrained parts, nothing written: timing and plumbing")
    args = a.parse_args(argv)
    from engine.learn.fitted import install
    t0 = time.time()
    L = Learned()
    installed = [] if args.trial else install(L)
    paths, planned = FL.train_paths()
    s = collect(L, paths, args.directions)
    if not args.trial:
        np.savez(SAMPLES, **s, installed=np.array(installed), train_files=len(paths), split=Ld.SPLITS.name)
    print(json.dumps({"installed": installed, "directions": s["directions"], "available": s["directions_available"],
                      "g_onsets": int(len(s["size"])), "laugh_onsets": int(s["laugh"].sum()),
                      "g_o_samples": int(len(s["ygo"])), "seconds": round(time.time() - t0)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
