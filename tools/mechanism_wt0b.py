"""WT0, completed with the fixed lists and the JawDrop rule of research/mechanism/measurements/wt0-lists.md
(amendment WT §5). Outcome-blind, splits_v3 train only, aggregates only, printed as JSON (nothing per unit is
written anywhere).

Counted: g_on and g_off from the JawDrop rule (30 Hz, the reduced hi30 stream); the timing-check drop share; turn
types (backchannel turns, turn-taking replies); face-foretells-words units after silence, type, window-validity and
timing-check filters, per stratum, with opening-class and polarity shares and the face-laugh share; the projected
test count; history-bottleneck units under WT's listener-silence rule, with >= 60 s and >= 180 s elapsed.
Not yet: history-bottleneck's H4 return-unit counts (e64 similarity at candidate θ), stated in the result.
One reading stated in the result: θ_J's "WT-silent frames" are frames outside the WT speech intervals with no guard,
because the guards are what this derives.
    uv run python -m tools.mechanism_wt0b
"""
from __future__ import annotations

import collections
import json
import re

import numpy as np

from engine.dyads import fit_lambda as FL
from engine.dyads import loader as Ld
from engine.dyads.calibrate import calibrate, person_of, scales
from engine.dyads.laughs import laugh_onsets
from tools.mechanism_wt0 import P_W, intervals, segments

FPS = 30.0
TURN_GAP = 1.0
SIL_ONSET = 3.3
WIN = (-3.0,)                     # window start; its end is -g_on
VARIANTS = {"mhm": "mhm", "mm-hmm": "mhm", "mmhmm": "mhm", "mm-hm": "mhm", "mmhm": "mhm", "mhmm": "mhm",
            "uh-huh": "mhm", "uhhuh": "mhm", "uh-hu": "mhm", "mm": "mm", "mmm": "mm", "mmmm": "mm", "hm": "hmm",
            "hmm": "hmm", "hmmm": "hmm", "ok": "okay", "okay": "okay", "k": "okay", "yeah": "yeah", "yea": "yeah",
            "yah": "yeah", "ya": "yeah"}
LAUGH = re.compile(r"^((ha){2,}h?|(he){2,}|(hi){2,}|lol)$")
INTERJ = {"mm", "hmm", "mhm", "oh", "ah", "aw", "wow", "ooh", "uh", "um", "er", "huh", "whoa", "eh"}
YES = {"yes", "yeah", "yep", "yup", "sure", "right", "exactly", "totally", "absolutely", "definitely", "true",
       "correct", "indeed", "agreed", "okay", "mhm"}
NO = {"no", "nope", "nah", "naw"}
POL_WORDS = YES | NO | {"really", "maybe", "probably", "never", "not"}
POL_PHRASES = ["of course", "not really", "not at all", "not sure", "i don't think so", "i think so", "i agree",
               "i disagree", "i don't know", "i guess", "that's right", "that's true", "me too", "me neither",
               "kind of", "sort of", "why not", "for sure"]
BC = INTERJ | YES | NO | {"<laugh>"}


def norm_tokens(words) -> list:
    out = []
    for w in words:
        t = re.sub(r"^[^\w']+|[^\w']+$", "", str(w).lower())
        if not t:
            continue
        t = VARIANTS.get(t, t)
        if LAUGH.match(t):
            t = "<laugh>"
        if t == "ha" and out and out[-1] == "ha":
            out[-1] = "<laugh>"
            continue
        out.append(t)
    return out


def opening(tok) -> str:
    if not tok:
        return "other"
    f = tok[0]
    return "laugh" if f == "<laugh>" else "yes" if f in YES else "no" if f in NO else "backchannel" if f in INTERJ else "other"


def polar(tok) -> bool:
    if any(t in POL_WORDS for t in tok[:3]):
        return True
    for i in range(3):
        rest = " ".join(tok[i:i + 5])
        if any(rest.startswith(p + " ") or rest == p for p in POL_PHRASES):
            return True
    return False


def crossings(x, th, up: bool):
    s = x >= th
    return np.flatnonzero(~s[:-1] & s[1:]) + 1 if up else np.flatnonzero(s[:-1] & ~s[1:]) + 1


def main() -> int:
    paths, _ = FL.train_paths()
    sc = scales(paths)
    by = collections.defaultdict(list)
    for p in paths:
        by[p.stem.rsplit("_P", 1)[0]].append(p)
    convs = []
    leads, trails = [], []
    c = collections.Counter()
    for key, ps in sorted(by.items()):
        if len(ps) != 2 or any(person_of(p.stem) not in sc for p in ps):
            continue
        stratum = ps[0].parent.parent.name
        people = []
        for p in sorted(ps):
            z = np.load(p, allow_pickle=False)
            b, sg = sc[person_of(p.stem)]
            cols = [str(x) for x in z["cols"]]
            idx = [cols.index(x) for x in ("LP", "CR", "JO")]
            hi = calibrate(z["hi30"].astype(float), b[idx], sg[idx], ["LP", "CR", "JO"])
            v30 = np.asarray(z["valid30"], bool)[:len(hi)]
            segs = segments(p)
            iv, _, _ = intervals(segs)
            words = sorted((float(w["start"]), float(w["end"]), str(w["word"])) for s in segs for w in s.get("words", [])
                           if w.get("start") is not None and w.get("end") is not None)
            T = len(hi)
            speech = np.zeros(T, bool)
            for a, bb in iv:
                speech[max(0, int(a * FPS)):max(0, int(bb * FPS))] = True
            jaw = hi[:, 2]
            ok = v30
            m_sil, m_sp = (np.median(jaw[ok & ~speech]) if (ok & ~speech).any() else np.nan,
                           np.median(jaw[ok & speech]) if (ok & speech).any() else np.nan)
            th = (m_sil + m_sp) / 2 if np.isfinite(m_sil) and np.isfinite(m_sp) and m_sp - m_sil >= 0.05 else None
            people.append(dict(hi=hi, v30=v30, iv=iv, words=words, th=th, valid10=np.asarray(z["valid10"], bool)))
            c["person_interactions"] += 1
            c["no_threshold"] += th is None
        convs.append((stratum, people))
        allw = sorted([(s, e, w, k) for k, pp in enumerate(people) for s, e, w in pp["words"]])
        for k, pp in enumerate(people):
            # turns of person k: maximal runs of k's words between the partner's
            turns, cur = [], None
            for s, e, w, who in allw:
                if who == k:
                    if cur is None:
                        cur = [s, e, [w], allw.index((s, e, w, who))]
                    else:
                        cur[1], cur[2] = e, cur[2] + [w]
                elif cur is not None:
                    turns.append(cur)
                    cur = None
            if cur is not None:
                turns.append(cur)
            pp["turns"] = turns
            pp["leads"] = []
            jaw = pp["hi"][:, 2]
            for i, (s, e, ws, gi) in enumerate(turns):
                if gi == 0:
                    continue                                   # the conversation's first words: not a reply onset
                tok = norm_tokens(ws)
                bc = len(tok) <= 3 and all(t in BC for t in tok)
                c["reply_onsets"] += 1
                c["backchannel_turns"] += bc
                if pp["th"] is not None:
                    i0, i1 = int((s - 1.5) * FPS), int((s + 0.5) * FPS)
                    if i0 > 0 and i1 < len(jaw):
                        up = crossings(jaw[i0:i1 + 1], pp["th"], True)
                        if up.size:
                            lead = s - (i0 + up[-1]) / FPS
                            leads.append(lead)
                            if not bc:
                                pp["leads"].append(lead)
                        else:
                            c["no_rise"] += 1
                    # the turn end: its last word; fall in [-0.5, +1.5] s
                    j0, j1 = int((e - 0.5) * FPS), int((e + 1.5) * FPS)
                    if j0 > 0 and j1 < len(jaw):
                        dn = crossings(jaw[j0:j1 + 1], pp["th"], False)
                        if dn.size:
                            trails.append((j0 + dn[0]) / FPS - e)
                        else:
                            c["no_fall"] += 1
    g_on = float(np.clip(np.percentile(leads, 90), 0.3, 1.0)) if leads else 0.5
    g_off = float(np.clip(np.percentile(trails, 90), 0.3, 1.0)) if trails else 0.8
    pop_med = float(np.median(leads)) if leads else 0.0
    # second pass: units with the derived guards
    u = collections.Counter()
    opening_c, polar_n, laugh_n = collections.Counter(), 0, 0
    hist = collections.Counter()
    for stratum, people in convs:
        for k, pp in enumerate(people):
            other = people[1 - k]
            drop = len(pp["leads"]) >= 3 and abs(np.median(pp["leads"]) - pop_med) > 0.3
            u["interactions_dropped_timing"] += drop
            laughs = laugh_onsets(pp["hi"])
            for s, e, ws, gi in pp["turns"]:
                tok = norm_tokens(ws)
                if len(tok) <= 3 and all(t in BC for t in tok):
                    continue
                start = s - P_W
                if start < SIL_ONSET or any(a < start and b + g_off > start - SIL_ONSET for a, b in pp["iv"]):
                    continue
                u[f"silent_replies_{stratum}"] += 1
                if drop:
                    continue
                w0, w1 = int((s + WIN[0]) * 10), int((s - g_on) * 10)
                if w0 < 0 or w1 > len(pp["valid10"]) or pp["valid10"][w0:w1].mean() < 0.8:
                    continue
                u[f"units_{stratum}"] += 1
                opening_c[opening(tok)] += 1
                polar_n += polar(tok)
                laugh_n += any(s + WIN[0] <= t < s - g_on for t in laughs)
            # history-bottleneck under WT: his utterance ends with no listener speech on [end, end + 5 + g_on)
            # and the listener silent within g_off before the end; elapsed from the conversation's start
            for s, e, ws, gi in other["turns"]:
                if any(a < e + 5.0 + g_on and b > e - g_off for a, b in pp["iv"]):
                    continue
                hist["units"] += 1
                hist["units_ge_60s"] += e >= 60
                hist["units_ge_180s"] += e >= 180
    n_units = u["units_naturalistic"] + u["units_improvised"]
    train_files = len(paths)
    test_files = len(json.loads(Ld.SPLITS.read_text())["files"]["test"])
    print(json.dumps({
        "train_files": train_files, "conversations": len(convs), **dict(c),
        "g_on": round(g_on, 3), "g_off": round(g_off, 3), "lead_median": round(pop_med, 3),
        "trail_median": round(float(np.median(trails)), 3) if trails else None,
        "onsets_with_rise": len(leads), "turn_ends_with_fall": len(trails), **dict(u),
        "face_units_total": n_units,
        "opening_class_share": {k: round(v / max(n_units, 1), 4) for k, v in opening_c.items()},
        "polarity_removed_share": round(polar_n / max(n_units, 1), 4),
        "face_laugh_in_window_share": round(laugh_n / max(n_units, 1), 4),
        "projected_test_units": round(n_units * test_files / train_files),
        "projected_test_units_polarity_removed_subset": round((n_units - polar_n) * test_files / train_files),
        "history_units": dict(hist)}, default=lambda o: o.item() if hasattr(o, "item") else str(o)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
