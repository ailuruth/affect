"""The boundary's page server (engine/boundary/server.py): loopback only, CSP on every response, vendored files only
when they match models.lock (A17), no path traversal, /face only from the page's own origin."""
import asyncio
import hashlib
import json
import urllib.request

import pytest

from engine.boundary import server as S
from engine.boundary.face_map import ARKIT_52


def _vendor(tmp_path):
    d = tmp_path / "models"
    f = d / "mediapipe_tasks_vision_0.10.35" / "package" / "vision_bundle.mjs"
    f.parent.mkdir(parents=True)
    f.write_text("export const x = 1;")
    lock = {"mediapipe_tasks_vision_0.10.35/package/vision_bundle.mjs": hashlib.sha256(f.read_bytes()).hexdigest()}
    return d, lock, f


def test_vendor_files_only_with_their_locked_hash(tmp_path):
    d, lock, f = _vendor(tmp_path)
    p, ctype = S.resolve("/vendor/tasks-vision/vision_bundle.mjs", lock, d)
    assert p == f and ctype == "text/javascript"
    assert S.resolve("/vendor/tasks-vision/other.js", lock, d) == (None, "not in models.lock")
    assert S.resolve("/vendor/tasks-vision/../../secret", lock, d)[0] is None
    f.write_text("tampered")
    assert S.resolve("/vendor/tasks-vision/vision_bundle.mjs", lock, d) == (None, "hash differs from models.lock")


def test_only_page_files_are_served_from_web():
    assert S.resolve("/")[0] == S.WEB / "index.html"
    assert S.resolve("/app.js")[0] == S.WEB / "app.js"
    assert S.resolve("/../pyproject.toml")[0] is None and S.resolve("/engine/config/operator.py")[0] is None


def test_csp_allows_only_this_server_and_the_week0_port():
    c = S.csp(8764)
    assert "connect-src 'self' blob: ws://127.0.0.1:8764 http://127.0.0.1:8765;" in c and "default-src 'self'" in c
    assert "https:" not in c and "*" not in c


def test_live_server_headers_arkit_and_origin_check():
    pytest.importorskip("websockets")
    from websockets.asyncio.client import connect
    from websockets.exceptions import InvalidStatus
    got = []

    async def run():
        async with S.make_server(got.append, port=0) as srv:
            port = srv.sockets[0].getsockname()[1]
            base = f"http://127.0.0.1:{port}"

            def fetch(path):
                with urllib.request.urlopen(base + path, timeout=5) as r:
                    return r.headers, r.read()
            h, body = await asyncio.to_thread(fetch, "/arkit.json")
            assert json.loads(body) == list(ARKIT_52) and "connect-src" in h["Content-Security-Policy"]
            with pytest.raises(InvalidStatus):
                async with connect(f"ws://127.0.0.1:{port}/face", origin="http://evil.example"):
                    pass
            async with connect(f"ws://127.0.0.1:{port}/face", origin=f"http://127.0.0.1:{port}") as ws:
                await ws.send(json.dumps({"tag": "his", "present": False}))
                await asyncio.sleep(0.2)
    asyncio.run(run())
    assert got == [{"tag": "his", "present": False}]


def test_render_hub_pushes_frames_to_connected_pages():
    pytest.importorskip("websockets")
    from websockets.asyncio.client import connect
    hub = S.RenderHub()

    async def run():
        async with S.make_server(None, port=0, hub=hub) as srv:
            port = srv.sockets[0].getsockname()[1]
            async with connect(f"ws://127.0.0.1:{port}/render", origin=f"http://127.0.0.1:{port}") as ws:
                for _ in range(20):
                    if hub.clients:
                        break
                    await asyncio.sleep(0.05)
                hub.push({"t_display": 1.0, "bs": [0.0] * 52, "head": [0, 0, 0]})
                return json.loads(await asyncio.wait_for(ws.recv(), 2))
    assert asyncio.run(run())["t_display"] == 1.0


def test_face_head_split_matches_innate():
    """web/face_lam.js's HEAD_SPLIT is the innate constant face_head_split (D164): the page cannot drift from the lock."""
    import re
    from pathlib import Path
    from engine.config.innate import ENTRIES
    js = (Path(__file__).resolve().parents[1] / "web" / "face_lam.js").read_text()
    m = re.search(r"HEAD_SPLIT = \{([^}]*)\}", js)
    got = {k: float(v) for k, v in re.findall(r"(\w+):\s*([0-9.]+)", m.group(1))}
    assert got == ENTRIES["face_head_split"].value and abs(sum(got.values()) - 1.0) < 1e-9


def test_face_head_limit_matches_rig_spans():
    """web/face_lam.js clamps head rotation to what the rig can command: face_map_spans (D170)."""
    import re
    from pathlib import Path
    from engine.config.innate import ENTRIES
    js = (Path(__file__).resolve().parents[1] / "web" / "face_lam.js").read_text()
    got = {k: float(v) for k, v in re.findall(r"(\w+):\s*([0-9.]+)", re.search(r"HEAD_LIMIT_DEG = \{([^}]*)\}", js).group(1))}
    sp = ENTRIES["face_map_spans"].value
    assert got == {"pitch": sp["pitch_deg"], "yaw": sp["yaw_deg"], "roll": sp["roll_deg"]}
