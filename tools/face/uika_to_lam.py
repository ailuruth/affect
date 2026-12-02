"""Convert a UIKA avatar into the zip LAM's live WebGL renderer loads (D167; research/build/face-avatar.md).

LAM's renderer skins and morphs Gaussian i with vertex i of an ARKit-rigged skin.glb (one vertex per Gaussian; 51 ARKit
morph targets; offset.ply holding each Gaussian's offset from its vertex). UIKA's Gaussians come from UV maps on the mean
FLAME surface (betas = 0), each at a base point xyz - offset. This gives every UIKA Gaussian the authors' ARKit rig at
its base point:
  1. the template: a skin.glb from the authors' ARKit export on the same (mean) FLAME mesh;
  2. per Gaussian, the closest point on the template's triangles to its base point; the alignment check stops the
     conversion if the median distance exceeds 1 mm (the canonical frames would differ);
  3. joints and weights (top 4 of the barycentric mix) and the 51 morph deltas interpolated at that point;
  4. a skin.glb with one vertex per Gaussian (degenerate triangles, so three.js still builds a SkinnedMesh), the same
     skeleton, sparse morph targets; offset.ply with each Gaussian's offset from its new vertex; identity
     vertex_order.json; the template's animation.glb.
Inputs: the template zip (skin.glb, animation.glb) and two PLYs in one Gaussian order: canonical absolute positions
(save_ply offset2xyz=False) and offsets (save_ply offset2xyz=True), colours as RGB (rgb2sh=False).
    python tools/face/uika_to_lam.py --template template.zip --xyz cano_xyz.ply --offset cano_offset.ply --out her.zip
"""
from __future__ import annotations

import argparse
import io
import json
import struct
import sys
import zipfile
from pathlib import Path

import numpy as np

CT = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}
NC = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}
MAX_MEDIAN_MM = 1.0


# ------------------------------------------------------------------------------------------------ GLB in and out
def read_glb(data: bytes) -> tuple:
    n = struct.unpack("<I", data[12:16])[0]
    j = json.loads(data[20:20 + n])
    off = 20 + n
    blen = struct.unpack("<I", data[off:off + 4])[0]
    return j, bytearray(data[off + 8: off + 8 + blen])


def write_glb(j: dict, binary: bytes) -> bytes:
    js = json.dumps(j, separators=(",", ":")).encode()
    js += b" " * (-len(js) % 4)
    binary = bytes(binary) + b"\0" * (-len(binary) % 4)
    total = 12 + 8 + len(js) + 8 + len(binary)
    return (struct.pack("<III", 0x46546C67, 2, total) + struct.pack("<II", len(js), 0x4E4F534A) + js
            + struct.pack("<II", len(binary), 0x004E4942) + binary)


def accessor(j: dict, binary, i: int) -> np.ndarray:
    a = j["accessors"][i]
    n, k, dt = a["count"], NC[a["type"]], CT[a["componentType"]]
    if "bufferView" in a:
        bv = j["bufferViews"][a["bufferView"]]
        start = bv.get("byteOffset", 0) + a.get("byteOffset", 0)
        stride = bv.get("byteStride", 0)
        item = np.dtype(dt).itemsize * k
        if stride and stride != item:
            raw = np.frombuffer(bytes(binary[start: start + stride * n]), dtype=np.uint8).reshape(n, stride)[:, :item]
            out = np.frombuffer(raw.tobytes(), dtype=dt).reshape(n, k).copy()
        else:
            out = np.frombuffer(bytes(binary[start: start + item * n]), dtype=dt).reshape(n, k).copy()
    else:
        out = np.zeros((n, k), dtype=dt)
    if "sparse" in a:
        s = a["sparse"]
        ib, vb = j["bufferViews"][s["indices"]["bufferView"]], j["bufferViews"][s["values"]["bufferView"]]
        idt = CT[s["indices"]["componentType"]]
        ist = ib.get("byteOffset", 0) + s["indices"].get("byteOffset", 0)
        vst = vb.get("byteOffset", 0) + s["values"].get("byteOffset", 0)
        idx = np.frombuffer(bytes(binary[ist: ist + np.dtype(idt).itemsize * s["count"]]), dtype=idt)
        val = np.frombuffer(bytes(binary[vst: vst + np.dtype(dt).itemsize * k * s["count"]]), dtype=dt).reshape(-1, k)
        out[idx.astype(np.int64)] = val
    return out


class Builder:
    """Appends arrays to the binary buffer as new bufferViews and accessors."""

    def __init__(self, j: dict, binary: bytearray):
        self.j, self.bin = j, binary

    def view(self, arr: np.ndarray, target: int | None = None) -> int:
        self.bin += b"\0" * (-len(self.bin) % 4)
        bv = {"buffer": 0, "byteOffset": len(self.bin), "byteLength": arr.nbytes}
        if target:
            bv["target"] = target
        self.bin += arr.tobytes()
        self.j["bufferViews"].append(bv)
        return len(self.j["bufferViews"]) - 1

    def accessor(self, arr: np.ndarray, ctype: int, typ: str, target: int | None = None, minmax: bool = False) -> int:
        a = {"bufferView": self.view(np.ascontiguousarray(arr), target), "componentType": ctype,
             "count": int(arr.shape[0]), "type": typ}
        if minmax:
            a["min"], a["max"] = arr.min(0).tolist(), arr.max(0).tolist()
        self.j["accessors"].append(a)
        return len(self.j["accessors"]) - 1

    def sparse_vec3(self, delta: np.ndarray) -> int:
        nz = np.flatnonzero(np.abs(delta).max(1) > 0).astype(np.uint32)
        a = {"componentType": 5126, "count": int(delta.shape[0]), "type": "VEC3",
             "min": delta.min(0).tolist(), "max": delta.max(0).tolist()}
        if len(nz):
            a["sparse"] = {"count": int(len(nz)),
                           "indices": {"bufferView": self.view(nz), "componentType": 5125},
                           "values": {"bufferView": self.view(delta[nz].astype(np.float32))}}
        self.j["accessors"].append(a)
        return len(self.j["accessors"]) - 1


# ------------------------------------------------------------------------------------------------ geometry
def closest_on_triangles(P: np.ndarray, V: np.ndarray, F: np.ndarray, k: int = 16) -> tuple:
    """(triangle index, barycentric [N,3], distance) of the closest point on the mesh to each point; the exact closest
    point on each of the k triangles nearest by centroid (Ericson, Real-Time Collision Detection, 5.1.5)."""
    from scipy.spatial import cKDTree
    cent = V[F].mean(1)
    _, cand = cKDTree(cent).query(P, k=min(k, len(F)))
    cand = np.asarray(cand).reshape(len(P), -1)          # k = 1 returns a 1-D array
    best_d = np.full(len(P), np.inf)
    best_f = np.zeros(len(P), np.int64)
    best_b = np.zeros((len(P), 3))
    for c in range(cand.shape[1]):
        f = cand[:, c]
        a, b, cc = V[F[f, 0]], V[F[f, 1]], V[F[f, 2]]
        bary = _closest_bary(P, a, b, cc)
        q = bary[:, :1] * a + bary[:, 1:2] * b + bary[:, 2:] * cc
        d = np.linalg.norm(P - q, axis=1)
        better = d < best_d
        best_d[better], best_f[better], best_b[better] = d[better], f[better], bary[better]
    return best_f, best_b, best_d


def _closest_bary(p, a, b, c):
    ab, ac, ap = b - a, c - a, p - a
    d1, d2 = (ab * ap).sum(1), (ac * ap).sum(1)
    bp = p - b
    d3, d4 = (ab * bp).sum(1), (ac * bp).sum(1)
    cp = p - c
    d5, d6 = (ab * cp).sum(1), (ac * cp).sum(1)
    va, vb, vc = d3 * d6 - d5 * d4, d5 * d2 - d1 * d6, d1 * d4 - d3 * d2
    out = np.zeros((len(p), 3))
    den = np.where(va + vb + vc == 0, 1e-30, va + vb + vc)
    v, w = vb / den, vc / den
    out[:] = np.stack([1 - v - w, v, w], 1)                                   # inside the face
    with np.errstate(divide="ignore", invalid="ignore"):
        # edge regions (Ericson 5.1.5): AB needs vc <= 0, AC needs vb <= 0, BC needs va <= 0
        m = (vc <= 0) & (d1 >= 0) & (d3 <= 0)
        t = np.clip(d1 / (d1 - d3), 0, 1)
        out[m] = np.stack([1 - t[m], t[m], np.zeros(m.sum())], 1)              # edge ab
        m = (vb <= 0) & (d2 >= 0) & (d6 <= 0)
        t = np.clip(d2 / (d2 - d6), 0, 1)
        out[m] = np.stack([1 - t[m], np.zeros(m.sum()), t[m]], 1)              # edge ac
        m = (va <= 0) & ((d4 - d3) >= 0) & ((d5 - d6) >= 0)
        t = np.clip((d4 - d3) / ((d4 - d3) + (d5 - d6)), 0, 1)
        out[m] = np.stack([np.zeros(m.sum()), 1 - t[m], t[m]], 1)              # edge bc
    # vertex regions last: they take precedence where they apply
    out[(d1 <= 0) & (d2 <= 0)] = [1, 0, 0]
    out[(d3 >= 0) & (d4 <= d3)] = [0, 1, 0]
    out[(d6 >= 0) & (d5 <= d6)] = [0, 0, 1]
    return out


def mix_skin(J: np.ndarray, W: np.ndarray, F: np.ndarray, f: np.ndarray, bary: np.ndarray) -> tuple:
    """Top-4 joints and renormalised weights of the barycentric mix of the triangle's three vertices."""
    n = len(f)
    cj = J[F[f]].reshape(n, 12).astype(np.int64)
    cw = (W[F[f]] * bary[:, :, None]).reshape(n, 12)
    keys = np.unique(cj)
    acc = np.zeros((n, keys.max() + 1))
    np.add.at(acc, (np.repeat(np.arange(n), 12), cj.ravel()), cw.ravel())
    top = np.argsort(-acc, 1)[:, :4]
    w = np.take_along_axis(acc, top, 1)
    w = w / np.maximum(w.sum(1, keepdims=True), 1e-12)
    return top.astype(J.dtype), w.astype(np.float32)


# ------------------------------------------------------------------------------------------------ PLY
def read_ply(path) -> tuple:
    b = Path(path).read_bytes()
    h = b[: b.index(b"end_header\n") + 11].decode()
    n = int([ln for ln in h.splitlines() if ln.startswith("element vertex")][0].split()[-1])
    props = [ln.split()[-1] for ln in h.splitlines() if ln.startswith("property")]
    a = np.frombuffer(b[len(h):], dtype="<f4")[: n * len(props)].reshape(n, len(props)).copy()
    return props, a


def write_ply(props: list, a: np.ndarray) -> bytes:
    h = "ply\nformat binary_little_endian 1.0\nelement vertex %d\n" % len(a)
    h += "".join(f"property float {p}\n" for p in props) + "end_header\n"
    return h.encode() + a.astype("<f4").tobytes()


# ------------------------------------------------------------------------------------------------ topology mode
def convert_topology(template_zip: Path, avatar_npz: Path, out_zip: Path, name: str, targets=None,
                     extra_files=None, max_residual_mm: float = 5.0) -> dict:
    """A UIKA avatar exported with its surface binding (avatar.npz: xyz, offset, rotation, scaling, opacity, shs,
    pix_to_v_idx [N, 3] base-FLAME vertex indices, pix_bary [N, 3]). The template skin.glb's first 5,023 vertices are
    FLAME's own vertices in FLAME's order (the identity map; checked by geometry, residual reported), so each
    Gaussian takes the rig exactly at its own triangle and barycentric point: no closest-point search, and no
    eyelid or lip ambiguity. The canonical frames differ by a translation, fitted by least squares and reported.
    targets: optional callable (stats -> [(name, [N, 3] delta)]) replacing the template's morph targets (the native
    UIKA path, tools/face/uika_to_flame_zip.py); extra_files: optional {file name: bytes} added to the zip."""
    d = np.load(avatar_npz, allow_pickle=False)
    with zipfile.ZipFile(template_zip) as z:
        names = [n for n in z.namelist() if not n.startswith("__MACOSX/")]
        skin_name = next(n for n in names if n.endswith("/skin.glb"))
        anim = z.read(next(n for n in names if n.endswith("/animation.glb")))
        j, binary = read_glb(z.read(skin_name))
    prim = j["meshes"][0]["primitives"][0]
    V = accessor(j, binary, prim["attributes"]["POSITION"]).astype(np.float64)
    J = accessor(j, binary, prim["attributes"]["JOINTS_0"])
    W = accessor(j, binary, prim["attributes"]["WEIGHTS_0"]).astype(np.float64)
    T = [accessor(j, binary, t["POSITION"]).astype(np.float64) for t in prim["targets"]]
    tri = d["pix_to_v_idx"].astype(np.int64)
    bary = d["pix_bary"].astype(np.float64)
    bary = bary / bary.sum(1, keepdims=True)
    base = (d["xyz"] - d["offset"]).astype(np.float64)
    P = (bary[:, :, None] * V[tri]).sum(1)
    t = (P - base).mean(0)
    resid = np.linalg.norm(base + t - P, axis=1)
    stats = {"gaussians": int(len(base)), "frame_translation_m": np.round(t, 4).tolist(),
             "template_residual_mm_p50_p90": [round(float(np.median(resid)) * 1000, 2),
                                              round(float(np.percentile(resid, 90)) * 1000, 2)]}
    # A vertex-order mismatch puts the median at head scale (centimetres). An avatar of another identity than the
    # template's (her FATE avatar against the old face's front.zip) sits a few millimetres off by shape alone, so the
    # caller may raise the line; the Gaussians are written at the avatar's own surface points either way.
    if np.median(resid) * 1000 > max_residual_mm:
        raise SystemExit(f"the template does not share FLAME's vertex order: {stats}")
    q = base + t                                       # UIKA's own surface point, in the template's frame
    n = len(q)
    F1 = np.arange(n * 3).reshape(n, 3)                # one pseudo-triangle per Gaussian over its three vertices
    Jt, Wt = J[tri].reshape(n * 3, 4), W[tri].reshape(n * 3, 4)
    j2, w2 = mix_skin(Jt, Wt, F1, np.arange(n), bary)
    deltas = [(bary[:, :, None] * tt[tri]).sum(1) for tt in T]
    jj = json.loads(json.dumps(j))
    if targets is not None:
        named = targets(stats)
        deltas = [dd for _, dd in named]
        jj["meshes"][0].setdefault("extras", {})["targetNames"] = [nm for nm, _ in named]
        jj["meshes"][0].pop("weights", None)
    b = Builder(jj, bytearray(binary))
    idx = np.repeat(np.arange(n, dtype=np.uint32), 3)
    new = {"attributes": {"POSITION": b.accessor(q.astype(np.float32), 5126, "VEC3", 34962, minmax=True),
                          "JOINTS_0": b.accessor(j2, {np.uint8: 5121, np.uint16: 5123}[j2.dtype.type], "VEC4", 34962),
                          "WEIGHTS_0": b.accessor(w2, 5126, "VEC4", 34962)},
           "indices": b.accessor(idx if n > 65535 else idx.astype(np.uint16), 5125 if n > 65535 else 5123,
                                 "SCALAR", 34963),
           "targets": [{"POSITION": b.sparse_vec3(dd.astype(np.float32))} for dd in deltas]}
    if "material" in prim:
        new["material"] = prim["material"]
    jj["meshes"][0]["primitives"] = [new]
    jj["buffers"][0]["byteLength"] = len(b.bin)
    skin = write_glb(jj, b.bin)
    shs = d["shs"].reshape(n, -1)[:, :3].astype(np.float32)
    opacity = d["opacity"].reshape(n, 1).astype(np.float64)
    a = np.concatenate([d["offset"].astype(np.float32), np.zeros((n, 3), np.float32), shs,
                        np.log(np.clip(opacity, 1e-3, 1 - 1e-3) / (1 - np.clip(opacity, 1e-3, 1 - 1e-3))).astype(np.float32),
                        np.log(d["scaling"]).astype(np.float32), d["rotation"].astype(np.float32)], 1)
    props = ["x", "y", "z", "nx", "ny", "nz", "f_dc_0", "f_dc_1", "f_dc_2", "opacity",
             "scale_0", "scale_1", "scale_2", "rot_0", "rot_1", "rot_2", "rot_3"]
    with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(f"{name}/", b"")
        z.writestr(f"{name}/skin.glb", skin)
        z.writestr(f"{name}/offset.ply", write_ply(props, a))
        z.writestr(f"{name}/animation.glb", anim)
        z.writestr(f"{name}/vertex_order.json", json.dumps(list(range(n))))
        for fn, data in (extra_files(stats) if callable(extra_files) else (extra_files or {})).items():
            z.writestr(f"{name}/{fn}", data)
    stats["zip_mb"] = round(out_zip.stat().st_size / 1e6, 2)
    return stats


# ------------------------------------------------------------------------------------------------ main
def convert(template_zip: Path, xyz_ply: Path, offset_ply: Path, out_zip: Path, name: str) -> dict:
    with zipfile.ZipFile(template_zip) as z:
        names = [n for n in z.namelist() if not n.startswith("__MACOSX/")]
        skin_name = next(n for n in names if n.endswith("/skin.glb"))
        anim = z.read(next(n for n in names if n.endswith("/animation.glb")))
        j, binary = read_glb(z.read(skin_name))
    prim = j["meshes"][0]["primitives"][0]
    V = accessor(j, binary, prim["attributes"]["POSITION"]).astype(np.float64)
    F = accessor(j, binary, prim["indices"]).reshape(-1, 3).astype(np.int64)
    J = accessor(j, binary, prim["attributes"]["JOINTS_0"])
    W = accessor(j, binary, prim["attributes"]["WEIGHTS_0"]).astype(np.float64)
    T = [accessor(j, binary, t["POSITION"]).astype(np.float64) for t in prim["targets"]]
    props, xyz = read_ply(xyz_ply)
    props_o, off = read_ply(offset_ply)
    if props != props_o or len(xyz) != len(off):
        raise SystemExit("the two PLYs must have the same properties and Gaussian order")
    base = xyz[:, :3].astype(np.float64) - off[:, :3].astype(np.float64)
    f, bary, dist = closest_on_triangles(base, V, F)
    med_mm = float(np.median(dist)) * 1000
    stats = {"gaussians": int(len(xyz)), "template_vertices": int(len(V)), "align_median_mm": round(med_mm, 4),
             "align_p99_mm": round(float(np.percentile(dist, 99)) * 1000, 4)}
    if med_mm > MAX_MEDIAN_MM:
        raise SystemExit(f"alignment check failed: {stats}")
    q = (bary[:, :, None] * V[F[f]]).sum(1)
    j2, w2 = mix_skin(J, W, F, f, bary)
    deltas = [(bary[:, :, None] * t[F[f]]).sum(1) for t in T]
    n = len(q)
    # the new mesh: one vertex per Gaussian, degenerate triangles (i, i, i)
    jj = json.loads(json.dumps(j))
    b = Builder(jj, bytearray(binary))
    idx = np.repeat(np.arange(n, dtype=np.uint32), 3)
    new = {"attributes": {"POSITION": b.accessor(q.astype(np.float32), 5126, "VEC3", 34962, minmax=True),
                          "JOINTS_0": b.accessor(j2, {np.uint8: 5121, np.uint16: 5123}[j2.dtype.type], "VEC4", 34962),
                          "WEIGHTS_0": b.accessor(w2, 5126, "VEC4", 34962)},
           "indices": b.accessor(idx if n > 65535 else idx.astype(np.uint16), 5125 if n > 65535 else 5123,
                                 "SCALAR", 34963),
           "targets": [{"POSITION": b.sparse_vec3(d.astype(np.float32))} for d in deltas]}
    if "material" in prim:
        new["material"] = prim["material"]
    jj["meshes"][0]["primitives"] = [new]
    jj["buffers"][0]["byteLength"] = len(b.bin)
    skin = write_glb(jj, b.bin)
    # offset.ply: each Gaussian's offset from its new vertex, everything else as given
    out = xyz.copy()
    out[:, :3] = (xyz[:, :3].astype(np.float64) - q).astype(np.float32)
    with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(f"{name}/", b"")
        z.writestr(f"{name}/skin.glb", skin)
        z.writestr(f"{name}/offset.ply", write_ply(props, out))
        z.writestr(f"{name}/animation.glb", anim)
        z.writestr(f"{name}/vertex_order.json", json.dumps(list(range(n))))
    stats["zip_mb"] = round(out_zip.stat().st_size / 1e6, 2)
    return stats


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--template", type=Path, required=True)
    a.add_argument("--xyz", type=Path, default=None)
    a.add_argument("--offset", type=Path, default=None)
    a.add_argument("--avatar-npz", type=Path, default=None, help="topology mode: UIKA's export with its surface binding")
    a.add_argument("--out", type=Path, required=True)
    a.add_argument("--name", default=None)
    a.add_argument("--max-template-residual-mm", type=float, default=5.0,
                   help="topology mode's geometry guard; raise only for an avatar of another identity than the template's")
    x = a.parse_args(argv)
    if x.avatar_npz:
        print(json.dumps(convert_topology(x.template, x.avatar_npz, x.out, x.name or x.out.stem,
                                          max_residual_mm=x.max_template_residual_mm)))
    else:
        print(json.dumps(convert(x.template, x.xyz, x.offset, x.out, x.name or x.out.stem)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
