"""The page's self-test in a headless Chrome with a throwaway profile: no camera, no extension, no sign-in, nothing
of the operator's Chrome profile. Needs the page server running (`uv run python -m engine.boundary.server`). Run:
    uv run python -m tools.page_selftest
Prints the page's console lines and its self-test status (the tracker on a blank canvas; not a check-1 number).
With --fake-media it presses Start camera and Start microphone on Chrome's own fake devices (a test pattern and a
tone) for 20 s instead, to exercise the whole path into the engine without any real camera or microphone."""
import asyncio
import json
import shutil
import subprocess
import tempfile
import time
import urllib.request
from pathlib import Path

from websockets.asyncio.client import connect

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PAGE = "http://127.0.0.1:8764/"


async def main(fake_media: bool = False, seconds: float = 20.0):
    prof = tempfile.mkdtemp(prefix="affect-headless-")
    media = ["--use-fake-device-for-media-stream", "--use-fake-ui-for-media-stream"] if fake_media else []
    pr = subprocess.Popen([CHROME, "--headless=new", f"--user-data-dir={prof}", "--remote-debugging-port=9333",
                           "--no-first-run", "--no-default-browser-check", "--disable-sync", "--disable-extensions",
                           *media, "about:blank"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(50):
            try:
                tabs = json.loads(urllib.request.urlopen("http://127.0.0.1:9333/json", timeout=1).read())
                break
            except OSError:
                time.sleep(0.2)
        ws_url = next(t["webSocketDebuggerUrl"] for t in tabs if t.get("type") == "page")
        async with connect(ws_url, max_size=None) as ws:
            n = 0

            async def call(method, **params):
                nonlocal n
                n += 1
                await ws.send(json.dumps({"id": n, "method": method, "params": params}))
                while True:
                    m = json.loads(await ws.recv())
                    if m.get("method") == "Runtime.consoleAPICalled":
                        print("console:", " ".join(str(a.get("value", a.get("description"))) for a in m["params"]["args"]))
                    if m.get("method") == "Runtime.exceptionThrown":
                        print("exception:", m["params"]["exceptionDetails"].get("exception", {}).get("description"))
                    if m.get("id") == n:
                        return m
            await call("Runtime.enable")
            await call("Page.enable")
            await call("Page.navigate", url=PAGE)
            await asyncio.sleep(3)
            if fake_media:
                # Chrome's own fake camera and microphone (a test pattern and a tone), never a real device
                await call("Runtime.evaluate", expression="document.getElementById('start').click(); "
                                                          "document.getElementById('mic').click(); 1")
                await asyncio.sleep(seconds)
                r = await call("Runtime.evaluate", expression="document.getElementById('status').textContent + ' | ' "
                                                              "+ (document.getElementById('status').dataset.audio||'')")
                print("status:", r["result"]["result"].get("value"))
                return
            await call("Runtime.evaluate", expression="document.getElementById('selftest').click(); 1")
            t0 = time.time()
            while time.time() - t0 < 90:
                r = await call("Runtime.evaluate", expression="document.getElementById('status').textContent")
                s = r["result"]["result"].get("value", "")
                if s.startswith("self-test ok") or "error" in s.lower():
                    print("status:", s)
                    for _ in range(60):                # the read-back runs after the status line
                        r = await call("Runtime.evaluate", expression="window.__neutralPng || ''")
                        png = r["result"]["result"].get("value", "")
                        if png:
                            import base64
                            out = Path(__file__).resolve().parents[1] / "research" / "build" / "face_placeholder.png"
                            out.write_bytes(base64.b64decode(png.split(",", 1)[1]))
                            print("neutral placeholder saved to", out)
                            break
                        await asyncio.sleep(1)
                    break
                await asyncio.sleep(1)
            else:
                print("status after 90 s:", s)
    finally:
        pr.terminate()
        pr.wait(timeout=10)
        shutil.rmtree(prof, ignore_errors=True)


if __name__ == "__main__":
    import sys
    asyncio.run(main(fake_media="--fake-media" in sys.argv))
