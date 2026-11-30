"""Stage A, part 2 of the partner-specificity measurement (measurements/partner-specificity-after-stage-a.md §1):
outcome-blind counts on splits_v3 under WT, aggregates only (nothing per unit is written).

Adds to part 1 (tools/mechanism_ps_a.py, whose unit rules are reused): the naturalistic 2-core over both strata
together (people with >= 2 naturalistic partners of either stratum); the improvised partner graph; connected
components per stratum; people in both naturalistic and improvised sessions; prompts (the I<interaction> part of the
file id is the prompt hash; interactions.csv is not opened): recurrence within sessions and across sessions with
different partners, and the share of S pair-pairs with a different prompt; UB's sample per naturalistic stratum
(decile-matched different-prompt S pair-pairs, listener-sessions with >= 2 such interactions, person-disjoint
same-stratum different-session N pair-pairs, decile-matched and different-prompt, and the session count as bootstrap
clusters); units per listener-interaction before and after thinning and the share with 1; laugh onsets of either
person within ±2 s of the window; latency per stratum (the censored share, no reply within 5 s; latency units per
listener-session); improvised repeat pairs' units and sessions. Actors are not identifiable from the metadata read.
    uv run python -m tools.mechanism_ps_a2
"""
from __future__ import annotations

import collections
import json

import numpy as np

from engine.dyads import loader as Ld
from engine.dyads.calibrate import calibrate, person_of, scales
from engine.dyads.laughs import laugh_onsets
from tools.mechanism_ps_a import BASE_MIN, BASE_S, G_OFF, G_ON, WIN_END, kcore, relationship, session_of
from tools.mechanism_wt0 import intervals, segments
from tools.mechanism_wt0_hist2 import listening_only

CENSOR_S = 5.0


def prompt_of(fid: str) -> str:
    return fid.split("_")[2]


def table(paths, rel):
    sc = scales(paths)
    by = collections.defaultdict(list)
    for p in paths:
        by[p.stem.rsplit("_P", 1)[0]].append(p)
    units, li_counts, lat = [], [], collections.defaultdict(lambda: [0, 0])
    for key, ps in sorted(by.items()):
        if len(ps) != 2 or any(person_of(p.stem) not in sc for p in ps):
            continue
        ps = sorted(ps)
        stratum, sess, prompt = ps[0].parent.parent.name, session_of(ps[0].stem), prompt_of(ps[0].stem)
        lab = rel.get(sess, "unknown") if stratum == "naturalistic" else "improvised"
        people = [segments(p) for p in ps]
        ivs = [intervals(s)[0] for s in people]
        laughs = []
        for p in ps:
            z = np.load(p, allow_pickle=False)
            b, sg = sc[person_of(p.stem)]
            cols = [str(x) for x in z["cols"]]
            idx = [cols.index(x) for x in ("LP", "CR", "JO")]
            laughs.append(laugh_onsets(calibrate(z["hi30"].astype(float), b[idx], sg[idx], ["LP", "CR", "JO"])))
        dur = max([float(s["end"]) for segs in people for s in segs if s.get("end") is not None] or [1.0])
        allw = sorted([(float(w["start"]), k) for k, segs in enumerate(people) for s in segs
                       for w in s.get("words", []) if w.get("start") is not None])
        for lis in (0, 1):
            par, liv = 1 - lis, ivs[lis]
            L, P = person_of(ps[lis].stem), person_of(ps[par].stem)
            cand = []
            for s in people[par]:
                if s.get("start") is None or s.get("end") is None:
                    continue
                st, e = float(s["start"]), float(s["end"])
                if any(a <= e < b + G_OFF for a, b in liv) or any(a < e + WIN_END + G_ON and b > e for a, b in liv):
                    continue
                if listening_only(st - BASE_S, st, liv) < BASE_MIN:
                    continue
                cand.append((e, st - BASE_S, e + WIN_END + G_ON))
            kept, last_end = [], -np.inf
            for e, a, b in sorted(cand):
                if a >= last_end:
                    kept.append(e)
                    last_end = b
            li_counts.append((lab, len(cand), len(kept)))
            for e in kept:
                lw = any(e + 0.3 - 2 <= t < e + WIN_END + 2 for t in laughs[0] + laughs[1])
                units.append((lab, sess, prompt, L, P, e / dur, lw))
            # latency units: ends of his turns; censored if she does not speak within 5 s
            ends = [i for i in range(len(allw) - 1) if allw[i][1] == par and allw[i + 1][1] != par]
            for i in ends:
                nxt = next((t for t, k in allw[i + 1:] if k == lis), None)
                lat[(lab, sess, L)][0] += 1
                lat[(lab, sess, L)][1] += nxt is None or nxt - allw[i][0] > CENSOR_S
    return units, li_counts, lat


def graph_counts(dyads, prefix, out):
    import networkx as nx
    g = nx.Graph()
    g.add_edges_from(dyads)
    deg = dict(g.degree())
    out[f"{prefix}_people"], out[f"{prefix}_dyads"] = g.number_of_nodes(), g.number_of_edges()
    out[f"{prefix}_people_ge2_partners"] = sum(1 for d in deg.values() if d >= 2)
    out[f"{prefix}_people_ge3_partners"] = sum(1 for d in deg.values() if d >= 3)
    out[f"{prefix}_2core"] = kcore(dyads, 2)
    out[f"{prefix}_3core"] = kcore(dyads, 3)
    comps = [len(c) for c in nx.connected_components(g)] if g.number_of_nodes() else []
    out[f"{prefix}_components"] = len(comps)
    out[f"{prefix}_largest_component_people"] = max(comps) if comps else 0


def counts(paths, rel) -> dict:
    units, li, lat = table(paths, rel)
    out = {"units_thinned": len(units)}
    dy = lambda f: {(min(u[3], u[4]), max(u[3], u[4])) for u in units if f(u)}  # noqa: E731
    graph_counts(dy(lambda u: u[0] in ("familiar", "stranger")), "nat_both", out)
    for lab in ("familiar", "stranger", "improvised"):
        graph_counts(dy(lambda u, lab=lab: u[0] == lab), lab, out)
    nat_people = {x for d in dy(lambda u: u[0] in ("familiar", "stranger")) for x in d}
    imp_people = {x for d in dy(lambda u: u[0] == "improvised") for x in d}
    out["people_in_both_naturalistic_and_improvised"] = len(nat_people & imp_people)
    # prompts: the I<interaction> part of the file id is the prompt hash, so two interactions of one session never
    # share a prompt, and every S pair-pair has a different prompt, both by construction
    prompt_partners = collections.defaultdict(set)
    for lab, sess, prompt, L, P, rp, lw in units:
        prompt_partners[prompt].add((sess, frozenset((L, P))))
    out["prompts"] = len(prompt_partners)
    out["prompt_recurrence_within_session"] = "0 by construction (I is both interaction and prompt id)"
    out["prompts_recurring_across_sessions_with_different_partners"] = sum(
        1 for v in prompt_partners.values() if len({pp for _, pp in v}) >= 2)
    # S pair-pairs: same listener, same partner, another interaction of the session, matched position ±10 %
    by_lp = collections.defaultdict(list)
    for u in units:
        by_lp[(u[1], u[3], u[4])].append(u)
    s_pairs = 0
    ub = collections.Counter()
    ub_li = collections.defaultdict(set)
    for (sess, L, P), us in by_lp.items():
        for i in range(len(us)):
            for j in range(i + 1, len(us)):
                a, b = us[i], us[j]
                if a[2] == b[2]:
                    continue                                   # the same interaction: not an S pair-pair
                if abs(a[5] - b[5]) <= 0.10:
                    s_pairs += 1
                if int(a[5] * 10) == int(b[5] * 10) and a[0] in ("familiar", "stranger"):
                    ub[f"UB_S_pairs_{a[0]}"] += 1
                    ub_li[(a[0], sess, L)] |= {a[2], b[2]}
    out["S_pair_pairs"] = s_pairs
    out["S_pair_pairs_different_prompt_share"] = "1.0 by construction"
    out.update(ub)
    for lab in ("familiar", "stranger"):
        out[f"UB_listener_sessions_ge2_interactions_{lab}"] = sum(1 for (l2, _, _), v in ub_li.items()
                                                                  if l2 == lab and len(v) >= 2)
        out[f"UB_sessions_{lab}"] = len({s for (l2, s, _) in ub_li if l2 == lab})
        # N pair-pairs: person-disjoint, same stratum, different session, same position decile, different prompt
        dec = collections.defaultdict(list)
        for u in units:
            if u[0] == lab:
                dec[int(u[5] * 10)].append(u)
        n = 0
        for us in dec.values():
            for i in range(len(us)):
                a = us[i]
                for b in us[i + 1:]:
                    n += (a[1] != b[1] and a[2] != b[2] and not {a[3], a[4]} & {b[3], b[4]})
        out[f"UB_N_pair_pairs_{lab}"] = n
    # transform set and laughs
    for lab in ("familiar", "stranger", "improvised"):
        rows = [r for r in li if r[0] == lab]
        if rows:
            out[f"units_per_li_before_thinning_median_{lab}"] = float(np.median([r[1] for r in rows]))
            out[f"units_per_li_after_thinning_median_{lab}"] = float(np.median([r[2] for r in rows]))
            out[f"share_li_with_1_unit_{lab}"] = round(sum(r[2] == 1 for r in rows) / len(rows), 3)
        lat_rows = [v for k, v in lat.items() if k[0] == lab]
        if lat_rows:
            tot = sum(v[0] for v in lat_rows)
            out[f"latency_units_{lab}"] = tot
            out[f"latency_censored_share_{lab}"] = round(sum(v[1] for v in lat_rows) / max(tot, 1), 3)
            out[f"latency_units_per_listener_session_median_{lab}"] = float(np.median([v[0] for v in lat_rows]))
    out["units_with_either_laugh_pm2s_share"] = round(sum(u[6] for u in units) / max(len(units), 1), 4)
    # improvised repeat pairs
    rp = collections.defaultdict(lambda: [0, set()])
    for u in units:
        if u[0] == "improvised":
            k = (min(u[3], u[4]), max(u[3], u[4]))
            rp[k][0] += 1
            rp[k][1].add(u[1])
    rep = [v for v in rp.values() if len(v[1]) >= 2]
    out["improvised_repeat_pairs"] = len(rep)
    out["improvised_repeat_pair_units_median"] = float(np.median([v[0] for v in rep])) if rep else 0
    out["improvised_repeat_pair_sessions_median"] = float(np.median([len(v[1]) for v in rep])) if rep else 0
    return out


def main() -> int:
    sides = json.loads(Ld.SPLITS.read_text())["files"]
    reduced = sorted((Ld.ROOT / "reduced").glob("*/*/*.npz"))
    rel = relationship()
    res = {}
    for side in ("train", "test"):
        ps = [p for p in reduced if p.stem in set(sides[side])]
        res[side] = counts(ps, rel)
        res[side]["files"] = len(ps)
    print(json.dumps(res, default=lambda o: o.item() if hasattr(o, "item") else str(o)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
