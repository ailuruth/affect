"""Stage A (part 1) of the partner-specificity measurement (research/mechanism/to-test/partner-specificity-source.md;
measurements/partner-specificity-source.md §3, §8): outcome-blind counts under amendment WT (g_on 0.635 s, g_off
0.647 s), splits_v3, aggregates only (nothing per unit is written).

Face unit (§3): the end e of any partner segment with the listener not speaking at e nor within g_off before it, no
listener WT speech on [e, e + 4.0 s + g_on), and >= 5 s of her listening-only frames in [segment start - 20 s,
segment start). Full span [segment start - 20 s, e + 4.0 s + g_on); thinning keeps units earliest first (by window
end) so that no two kept full spans overlap. Latency unit: every end of a partner turn (counted only; her gap is an
outcome and is not computed). Matched-S: a thinned unit whose same listener-partner pair has a thinned unit in another
interaction of the same session within ±10 % relative position. Strata: relationships.csv `relationship` only
(never relationship_detail). Partner graph per naturalistic stratum: people, dyads with >= 1 thinned unit, 2-core and
3-core. Readings stated in the result: the face-laugh share counts the listener's onsets within ±2 s of the window.
Not in this part: prompt recurrence (no prompt field in the metadata read so far), the estimators' timing run.
    uv run python -m tools.mechanism_ps_a
"""
from __future__ import annotations

import collections
import csv
import json

import numpy as np

from engine.dyads import loader as Ld
from engine.dyads.calibrate import calibrate, person_of, scales
from engine.dyads.laughs import laugh_onsets
from tools.mechanism_wt0 import intervals, segments
from tools.mechanism_wt0_hist2 import listening_only

G_ON, G_OFF = 0.635, 0.647
WIN_END, BASE_S, BASE_MIN = 4.0, 20.0, 5.0


def session_of(fid: str) -> str:
    p = fid.split("_")
    return f"{p[0]}_{int(p[1].lstrip('S'))}"                   # V00_S0032 -> V00_32 (relationships.csv keys)


def relationship() -> dict:
    out = {}
    with open(Ld.ROOT / "relationships.csv") as f:
        for r in csv.DictReader(f):
            out[f"{r['vendor_id']}_{int(r['session_id'])}"] = r["relationship"]  # relationship_detail is never read
    return out


def kcore(edges, k: int) -> tuple:
    import networkx as nx
    g = nx.Graph()
    g.add_edges_from(edges)
    c = nx.k_core(g, k) if g.number_of_nodes() else g
    return c.number_of_nodes(), c.number_of_edges()


def side_counts(paths, rel) -> dict:
    sc = scales(paths)
    by = collections.defaultdict(list)
    for p in paths:
        by[p.stem.rsplit("_P", 1)[0]].append(p)
    c = collections.Counter()
    per_li = []                                    # thinned units per listener-interaction
    units = []                                     # (session, interaction, listener, partner, rel_pos) thinned
    sessions = collections.defaultdict(set)
    for key, ps in sorted(by.items()):
        if len(ps) != 2 or any(person_of(p.stem) not in sc for p in ps):
            continue
        ps = sorted(ps)
        stratum = ps[0].parent.parent.name
        sess = session_of(ps[0].stem)
        sessions[(stratum, sess)].add(key)
        people = [segments(p) for p in ps]
        ivs = [intervals(s)[0] for s in people]
        his_hi = []
        for p in ps:
            z = np.load(p, allow_pickle=False)
            b, sg = sc[person_of(p.stem)]
            cols = [str(x) for x in z["cols"]]
            idx = [cols.index(x) for x in ("LP", "CR", "JO")]
            his_hi.append(calibrate(z["hi30"].astype(float), b[idx], sg[idx], ["LP", "CR", "JO"]))
        dur = max([float(s["end"]) for segs in people for s in segs if s.get("end") is not None] or [1.0])
        for lis in (0, 1):
            par = 1 - lis
            liv = ivs[lis]
            cand = []
            for s in people[par]:
                if s.get("start") is None or s.get("end") is None:
                    continue
                st, e = float(s["start"]), float(s["end"])
                if any(a <= e < b + G_OFF for a, b in liv):
                    continue
                if any(a < e + WIN_END + G_ON and b > e for a, b in liv):
                    continue
                c["face_units_before_baseline"] += 1
                if listening_only(st - BASE_S, st, liv) < BASE_MIN:
                    continue
                c["face_units"] += 1
                cand.append((e, st - BASE_S, e + WIN_END + G_ON))
            # latency units: ends of partner turns (runs of his words between hers)
            allw = sorted([(float(w["start"]), k) for k, segs in enumerate(people) for s in segs
                           for w in s.get("words", []) if w.get("start") is not None])
            c["latency_units"] += sum(1 for (t, k), (t2, k2) in zip(allw, allw[1:]) if k == par and k2 == lis)
            kept, last_end = [], -np.inf
            for e, a, b in sorted(cand):
                if a >= last_end:
                    kept.append((e, a, b))
                    last_end = b
            c["face_units_thinned"] += len(kept)
            per_li.append(len(kept))
            laughs = laugh_onsets(his_hi[lis])
            c["thinned_with_listener_laugh_pm2s"] += sum(any(e + 0.3 - 2 <= t < e + WIN_END + 2 for t in laughs)
                                                       for e, _, _ in kept)
            for e, _, _ in kept:
                units.append((stratum, sess, key, person_of(ps[lis].stem), person_of(ps[par].stem), e / dur))
            c[f"thinned_{stratum}"] += len(kept)
    # matched-S
    by_pair = collections.defaultdict(list)
    for st, sess, inter, l, p, rp in units:
        by_pair[(sess, l, p)].append((inter, rp))
    ms = sum(1 for st, sess, inter, l, p, rp in units
             if any(i2 != inter and abs(r2 - rp) <= 0.10 for i2, r2 in by_pair[(sess, l, p)]))
    per = np.array(per_li) if per_li else np.zeros(1)
    out = dict(c)
    out.update(listener_interactions=len(per_li), share_li_ge2_thinned=round(float((per >= 2).mean()), 3),
               thinned_per_li_median=float(np.median(per)), matched_S_units=ms,
               matched_S_share=round(ms / max(len(units), 1), 3),
               interactions_per_session_median=float(np.median([len(v) for v in sessions.values()] or [0])))
    # strata and partner graph (naturalistic)
    for lab in sorted({rel.get(sess, "unknown") for (st, sess) in sessions if st == "naturalistic"}):
        dy = {(min(l, p), max(l, p)) for st, sess, _, l, p, _ in units
              if st == "naturalistic" and rel.get(sess, "unknown") == lab}
        ppl = {x for d in dy for x in d}
        out[f"nat_{lab}_people"], out[f"nat_{lab}_dyads"] = len(ppl), len(dy)
        out[f"nat_{lab}_2core_people_dyads"] = kcore(dy, 2)
        out[f"nat_{lab}_3core_people_dyads"] = kcore(dy, 3)
        partners = collections.Counter(x for d in dy for x in d)
        out[f"nat_{lab}_people_ge2_partners"] = sum(1 for v in partners.values() if v >= 2)
        out[f"nat_{lab}_units"] = sum(1 for st, sess, *_ in units if st == "naturalistic" and rel.get(sess) == lab)
    labs = collections.defaultdict(set)
    for st, sess, _, l, p, _ in units:
        if st == "naturalistic":
            labs[l].add(rel.get(sess, "unknown"))
            labs[p].add(rel.get(sess, "unknown"))
    out["nat_people_both_strata"] = sum(1 for v in labs.values() if len(v - {"unknown"}) >= 2)
    pair_sessions = collections.defaultdict(set)
    for st, sess, _, l, p, _ in units:
        if st == "improvised":
            pair_sessions[(min(l, p), max(l, p))].add(sess)
    out["improvised_repeat_pairs"] = sum(1 for v in pair_sessions.values() if len(v) >= 2)
    return out


def main() -> int:
    sides = json.loads(Ld.SPLITS.read_text())["files"]
    reduced = sorted((Ld.ROOT / "reduced").glob("*/*/*.npz"))
    rel = relationship()
    res = {"relationship_values": dict(collections.Counter(rel.values()))}
    for side in ("train", "test"):
        res[side] = side_counts([p for p in reduced if p.stem in set(sides[side])], rel)
        res[side]["files"] = sum(1 for p in reduced if p.stem in set(sides[side]))
    print(json.dumps(res, default=lambda o: o.item() if hasattr(o, "item") else str(o)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
