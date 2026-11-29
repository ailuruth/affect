"""The page's self-test in a headless Chrome with a throwaway profile: no camera, no extension, no sign-in, nothing
of the operator's Chrome profile. Needs the page server running (`uv run python -m engine.boundary.server`). Run:
    uv run python -m tools.page_selftest
Prints the page's console lines and its self-test status (the tracker on a blank canvas; not a check-1 number)."""
import asyncio
import json
import shutil
import subprocess
import tempfile
import time
import urllib.request

from websockets.asyncio.client import connect

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PAGE = "http://127.0.0.1:8764/"


async def main():
    prof = tempfile.mkdtemp(prefix="affect-headless-")
    pr = subprocess.Popen([CHROME, "--headless=new", f"--user-data-dir={prof}", "--remote-debugging-port=9333",
                           "--no-first-run", "--no-default-browser-check", "--disable-sync", "--disable-extensions",
                           "about:blank"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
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
            await call("Runtime.evaluate", expression="document.getElementById('selftest').click(); 1")
            t0 = time.time()
            while time.time() - t0 < 90:
                r = await call("Runtime.evaluate", expression="document.getElementById('status').textContent")
                s = r["result"]["result"].get("value", "")
                if s.startswith("self-test ok") or "error" in s.lower():
                    print("status:", s)
                    break
                await asyncio.sleep(1)
            else:
                print("status after 90 s:", s)
    finally:
        pr.terminate()
        pr.wait(timeout=10)
        shutil.rmtree(prof, ignore_errors=True)


asyncio.run(main())
