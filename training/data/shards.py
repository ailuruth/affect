"""Feature shards: Parquet tables with zstd, one directory per shard (research/pipelines/training-data.md, part 3:
"Parquet + zstd, one file per shard, fixed-size float16 list columns"; WebDataset kept for raw media only).

A shard holds about 100-200 whole interactions (both participants). Directory `shard-<tag>-<n>/`:

  meta.parquet      one row per interaction: key, label, official_split, v3_split, vendor, session, prompt_hash,
                    relationship, seconds, meta_json (index row, versions, per-sample QC)
  face.parquet      key, slot (0 = A, 1 = B), t (s), present, bs fixed_size_list<float16,52>, mat <float32,16>,
                    eyes <float16,42> (14 points x xyz)                                       native video rate
  voice.parquet     key, slot, hop, f0_semitones, energy_db, BU, r, q, BRE, a_on (float16), vad, voiced    100 Hz
  swift.parquet     key, slot, t, pitch_hz (float32), conf, loudness_db (float16)                         62.5 Hz
  mimi.parquet      key, slot, frame, codes fixed_size_list<int16,32>                                     12.5 Hz
  segments.parquet  key, slot, seg, start, end, transcript (released transcript segments)
  words.parquet     key, slot, source ("released" | "stt"), seg, word, start, end, score, emit_frame
  vad.parquet       key, slot, start, end (released VAD segments)
  text.parquet      key, slot, start, end, emb fixed_size_list<float16,384>
  ref.parquet       key, slot, version, frame, fau <float32,24>, valid, head_rot <float32,3>, gaze <float32,2>
  done.json         counts, bytes, seconds, versions (written last: a shard without it is incomplete)

`catalog-<tag>.jsonl` beside the shards (one per pod) lists every finished shard. pyarrow, polars, DuckDB and HF `datasets` read the
tables directly; `iter_samples` regroups them per interaction for the loader.
"""
from __future__ import annotations

import json
import os
import shutil
import socket
import tempfile
from pathlib import Path

import numpy as np

TABLES = ("meta", "face", "voice", "swift", "mimi", "segments", "words", "vad", "text", "ref")
VOICE16 = ("f0_semitones", "energy_db", "BU", "r", "q", "BRE", "a_on")
SLOTS = ("A", "B")


def _tag() -> str:
    return os.environ.get("SHARD_TAG") or socket.gethostname().split(".")[0]


def _fsl(x: np.ndarray, width: int, pa_type):
    import pyarrow as pa
    x = np.ascontiguousarray(x).reshape(-1)
    return pa.FixedSizeListArray.from_arrays(pa.array(x, type=pa_type), width)


def _col(n: int, v):
    return np.full(n, v)


def sample_tables(d: Path) -> dict:
    """{table: dict of column -> array or Arrow array} for one sample folder."""
    import pyarrow as pa
    d = Path(d)
    key = d.name
    meta = json.loads((d / "meta.json").read_text())
    row = meta["index"]
    out = {t: [] for t in TABLES}
    secs = min(meta["qc"]["A"].get("audio_s", 0), meta["qc"]["B"].get("audio_s", 0))
    out["meta"].append({"key": [key], "label": [row["label"]], "official_split": [row["official_split"]],
                        "v3_split": [row.get("v3_split")], "vendor": [row["vendor"]], "session": [row.get("session")],
                        "prompt_hash": [row.get("prompt_hash")], "relationship": [row.get("relationship")],
                        "seconds": [float(secs)], "meta_json": [json.dumps(meta)]})
    for si, s in enumerate(SLOTS):
        p = d / f"{s}.face.npz"
        if p.exists():
            z = np.load(p)
            n = len(z["t"])
            eyes = z["eyes"] if "eyes" in z.files else np.full((n, 14, 3), np.nan, np.float16)
            out["face"].append({"key": _col(n, key), "slot": _col(n, si).astype(np.int8), "t": z["t"],
                                "present": z["present"], "bs": _fsl(z["bs"].astype(np.float16), 52, pa.float16()),
                                "mat": _fsl(z["mat"].astype(np.float32), 16, pa.float32()),
                                "eyes": _fsl(eyes.astype(np.float16), 42, pa.float16())})
        p = d / f"{s}.voice.npz"
        if p.exists():
            z = np.load(p)
            n = len(z["energy_db"])
            cols = {"key": _col(n, key), "slot": _col(n, si).astype(np.int8), "hop": np.arange(n, dtype=np.int32)}
            cols.update({c: z[c].astype(np.float16) for c in VOICE16})
            cols.update({"vad": z["vad"].astype(bool), "voiced": z["voiced"].astype(bool)})
            out["voice"].append(cols)
            if "swift_t" in z.files:
                m = len(z["swift_t"])
                out["swift"].append({"key": _col(m, key), "slot": _col(m, si).astype(np.int8), "t": z["swift_t"],
                                     "pitch_hz": z["swift_pitch_hz"].astype(np.float32),
                                     "conf": z["swift_conf"].astype(np.float16),
                                     "loudness_db": z["swift_loudness_db"].astype(np.float16)})
        p = d / f"{s}.mimi.npz"
        if p.exists():
            c = np.load(p)["codes"].astype(np.int16)
            n = len(c)
            out["mimi"].append({"key": _col(n, key), "slot": _col(n, si).astype(np.int8),
                                "frame": np.arange(n, dtype=np.int32), "codes": _fsl(c, 32, pa.int16())})
        p = d / f"{s}.words.json"
        if p.exists():
            w = json.loads(p.read_text())
            segs = w.get("transcript") or []
            if segs:
                out["segments"].append({"key": [key] * len(segs), "slot": [si] * len(segs),
                                        "seg": list(range(len(segs))), "start": [x["start"] for x in segs],
                                        "end": [x["end"] for x in segs], "transcript": [x["transcript"] for x in segs]})
                ws = [(i, x) for i, sg in enumerate(segs) for x in sg["words"]]
                if ws:
                    out["words"].append({"key": [key] * len(ws), "slot": [si] * len(ws), "source": ["released"] * len(ws),
                                         "seg": [i for i, _ in ws], "word": [x["word"] for _, x in ws],
                                         "start": [x["start"] for _, x in ws], "end": [x["end"] for _, x in ws],
                                         "score": [x.get("score") for _, x in ws], "emit_frame": [None] * len(ws)})
            vad = w.get("vad") or []
            if vad:
                out["vad"].append({"key": [key] * len(vad), "slot": [si] * len(vad),
                                   "start": [float(a) for a, _ in vad], "end": [float(b) for _, b in vad]})
        p = d / f"{s}.stt.json"
        if p.exists():
            st = json.loads(p.read_text())
            ws = st["words"]
            if ws:
                out["words"].append({"key": [key] * len(ws), "slot": [si] * len(ws), "source": ["stt"] * len(ws),
                                     "seg": [None] * len(ws), "word": [x for x, _ in ws],
                                     "start": [None] * len(ws), "end": [None] * len(ws), "score": [None] * len(ws),
                                     "emit_frame": [int(i) for _, i in ws]})
        p = d / f"{s}.text.npz"
        if p.exists():
            z = np.load(p)
            n = len(z["start"])
            if n:
                out["text"].append({"key": _col(n, key), "slot": _col(n, si).astype(np.int8), "start": z["start"],
                                    "end": z["end"], "emb": _fsl(z["emb"].astype(np.float16), 384, pa.float16())})
        p = d / f"{s}.ref.npz"
        if p.exists():
            z = np.load(p, allow_pickle=False)
            for ver in ("movement_v4", "movement"):
                if f"{ver}.FAUValue" not in z.files:
                    continue
                fau = z[f"{ver}.FAUValue"].astype(np.float32).reshape(len(z[f"{ver}.FAUValue"]), -1)
                n = len(fau)

                def fit(name, w):
                    k = f"{ver}.{name}"
                    a = np.full((n, w), np.nan, np.float32)
                    if k in z.files:
                        x = z[k].astype(np.float32).reshape(len(z[k]), -1)[:n, :w]
                        a[: len(x), : x.shape[1]] = x
                    return a
                out["ref"].append({"key": _col(n, key), "slot": _col(n, si).astype(np.int8),
                                   "version": _col(n, ver), "frame": np.arange(n, dtype=np.int32),
                                   "fau": _fsl(fau[:, :24], 24, pa.float32()),
                                   "valid": fit("is_valid", 1)[:, 0] > 0,
                                   "head_rot": _fsl(fit("alignment_head_rotation", 3), 3, pa.float32()),
                                   "gaze": _fsl(fit("gaze_encodings", 2), 2, pa.float32())})
    return out, meta


def _write(parts: list, path: Path) -> int:
    import pyarrow as pa
    import pyarrow.parquet as pq
    if not parts:
        return 0
    t = pa.concat_tables([pa.table(p) for p in parts], promote_options="default")
    tmp = path.with_name(path.name + ".tmp")
    pq.write_table(t, tmp, compression="zstd", compression_level=6, row_group_size=1 << 18)
    os.replace(tmp, path)
    return t.num_rows


def pack(samples: Path, out: Path, max_bytes: int = 1_000_000_000, final: bool = False,
         packed_log: Path | None = None) -> list:
    """Pack finished samples (`.gpu_done`) into shards of about max_bytes of sample folders; delete what was packed."""
    samples, out = Path(samples), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    ready = sorted(d.parent for d in samples.glob("*/.gpu_done"))
    groups, cur, size = [], [], 0
    for d in ready:
        cur.append(d)
        size += sum(f.stat().st_size for f in d.iterdir() if f.is_file() and not f.name.endswith(".wav"))
        if size >= max_bytes:
            groups.append(cur)
            cur, size = [], 0
    if cur and final:
        groups.append(cur)
    made = []
    for g in groups:
        n = len(list(out.glob(f"shard-{_tag()}-*")))
        name = f"shard-{_tag()}-{n:06d}"
        tmpdir = out / (name + ".part")
        shutil.rmtree(tmpdir, ignore_errors=True)
        tmpdir.mkdir()
        parts = {t: [] for t in TABLES}
        seconds, versions = 0.0, None
        for d in g:
            tabs, meta = sample_tables(d)
            for t in TABLES:
                parts[t] += tabs[t]
            seconds += tabs["meta"][0]["seconds"][0]
            versions = meta.get("versions", versions)
        rows = {t: _write(parts[t], tmpdir / f"{t}.parquet") for t in TABLES}
        done = {"shard": name, "interactions": len(g), "seconds": round(seconds, 1), "rows": rows,
                "bytes": sum(f.stat().st_size for f in tmpdir.iterdir()), "versions": versions}
        (tmpdir / "done.json").write_text(json.dumps(done))
        os.replace(tmpdir, out / name)
        with open(out / f"catalog-{_tag()}.jsonl", "a") as f:        # one per pod: safe on a shared volume
            f.write(json.dumps({k: done[k] for k in ("shard", "interactions", "seconds", "bytes")}) + "\n")
        for d in g:
            if packed_log is not None:
                Path(packed_log).mkdir(parents=True, exist_ok=True)
                (Path(packed_log) / d.name).touch()
            shutil.rmtree(d)
        made.append(name)
    return made


# ------------------------------------------------------------------------------------------------------- reading

def _local(src: str, tmp: Path) -> Path:
    """A shard directory, local or fetched from an http(s) prefix (with fetch.py's timeouts and retries)."""
    if not str(src).startswith(("http://", "https://")):
        return Path(src)
    from training.data.fetch import Missing, fetch
    base = str(src).rstrip("/")
    d = tmp / base.rsplit("/", 1)[-1]
    fetch(f"{base}/done.json", d / "done.json")
    for t in TABLES:
        try:
            fetch(f"{base}/{t}.parquet", d / f"{t}.parquet")
        except Missing:
            pass
    return d


def _groups(path: Path, columns=None):
    """{(key, slot or None): {column: numpy array}} for one table, grouped without per-row Python work."""
    import pyarrow.parquet as pq
    if not path.exists():
        return {}
    t = pq.read_table(path, columns=columns)
    keys = np.asarray(t["key"].to_numpy(zero_copy_only=False)).astype(str)
    slots = t["slot"].to_numpy() if "slot" in t.column_names else np.zeros(len(keys), int)
    code = np.char.add(np.char.add(keys, "|"), slots.astype(str))
    order = np.argsort(code, kind="stable")
    code = code[order]
    cols = {}
    for c in t.column_names:
        if c in ("key", "slot"):
            continue
        col = t[c].combine_chunks()
        if hasattr(col, "list_size") or str(col.type).startswith("fixed_size_list"):
            w = col.type.list_size
            arr = np.asarray(col.flatten().to_numpy(zero_copy_only=False)).reshape(-1, w)
        else:
            arr = np.asarray(col.to_numpy(zero_copy_only=False))
        cols[c] = arr[order]
    out = {}
    uniq, start = np.unique(code, return_index=True)
    bounds = list(start) + [len(code)]
    for i, u in enumerate(uniq):
        k, s = u.rsplit("|", 1)
        out[(k, int(s))] = {c: v[bounds[i]:bounds[i + 1]] for c, v in cols.items()}
    return out


def iter_samples(src, cache: Path | None = None):
    """Yield (key, sample) for every interaction of one shard (a local directory or an http(s) prefix), with
    sample in the per-file form the loader reads: {"meta": ..., "A.face": {t, bs, mat, present, eyes},
    "A.voice": {...}, "A.mimi": {"codes"}, "A.words": {"transcript", "vad"}, "A.stt": {...}, "A.text": {...},
    "A.ref": {...}} (and B)."""
    import pyarrow.parquet as pq
    with tempfile.TemporaryDirectory(dir=cache) as tmp:
        d = _local(str(src), Path(tmp))
        if not (d / "done.json").exists():
            raise FileNotFoundError(f"{d} has no done.json: incomplete shard")
        meta = pq.read_table(d / "meta.parquet", columns=["key", "meta_json"]).to_pydict()
        G = {t: _groups(d / f"{t}.parquet") for t in TABLES if t != "meta"}
        for key, mj in zip(meta["key"], meta["meta_json"]):
            s = {"meta": json.loads(mj)}
            for si, slot in enumerate(SLOTS):
                k = (key, si)
                if k in G["face"]:
                    f = G["face"][k]
                    o = np.argsort(f["t"], kind="stable")
                    s[f"{slot}.face"] = {"t": f["t"][o], "bs": f["bs"][o], "mat": f["mat"][o],
                                         "present": f["present"][o].astype(bool), "eyes": f["eyes"][o].reshape(-1, 14, 3)}
                if k in G["voice"]:
                    v = G["voice"][k]
                    o = np.argsort(v["hop"], kind="stable")
                    s[f"{slot}.voice"] = {c: v[c][o] for c in v if c != "hop"}
                    if k in G["swift"]:
                        w = G["swift"][k]
                        o2 = np.argsort(w["t"], kind="stable")
                        s[f"{slot}.voice"].update({"swift_t": w["t"][o2], "swift_pitch_hz": w["pitch_hz"][o2],
                                                   "swift_conf": w["conf"][o2], "swift_loudness_db": w["loudness_db"][o2]})
                if k in G["mimi"]:
                    m = G["mimi"][k]
                    s[f"{slot}.mimi"] = {"codes": m["codes"][np.argsort(m["frame"], kind="stable")]}
                segs = []
                if k in G["segments"]:
                    sg = G["segments"][k]
                    o = np.argsort(sg["seg"], kind="stable")
                    segs = [{"start": _f(sg["start"][i]), "end": _f(sg["end"][i]), "transcript": sg["transcript"][i],
                             "words": []} for i in o]
                stt = None
                if k in G["words"]:
                    w = G["words"][k]
                    for i in range(len(w["word"])):
                        if w["source"][i] == "released" and segs:
                            segs[int(w["seg"][i])]["words"].append(
                                {"word": w["word"][i], "start": _f(w["start"][i]), "end": _f(w["end"][i]),
                                 "score": _f(w["score"][i])})
                    st = [(w["word"][i], int(w["emit_frame"][i])) for i in range(len(w["word"])) if w["source"][i] == "stt"]
                    if st:
                        stt = {"words": st, "frame_s": 0.08}
                vad = []
                if k in G["vad"]:
                    vv = G["vad"][k]
                    vad = sorted(zip(vv["start"].tolist(), vv["end"].tolist()))
                s[f"{slot}.words"] = {"transcript": segs, "vad": vad}
                if stt:
                    s[f"{slot}.stt"] = stt
                if k in G["text"]:
                    s[f"{slot}.text"] = G["text"][k]
                if k in G["ref"]:
                    s[f"{slot}.ref"] = G["ref"][k]
            yield key, s


def _f(x):
    return None if x is None or (isinstance(x, float) and np.isnan(x)) else float(x)


def decode(sample):
    """Kept for callers of the earlier tar format: Parquet samples arrive decoded."""
    return sample
