# Ailurini adapter

Shows her face, and plays her voice, inside Ailurini's window. Ailurini's `design/avatar.md` has the plan and the open choices. This folder is the only part of the engine that knows about Ailurini. Nothing outside it changes.

- `serve.py` is the page server for Ailurini's view. It is built from `engine/boundary/server.py`'s own parts. Ailurini starts it as a child process and talks to it only through the pipe. On stdin it takes `{"say": text}` and `{"hush": true}`. On stdout it writes `{"event": "ready", "url"}` or `{"event": "error", "error"}`. It exits when stdin closes.
- `view.html` and `view.js` hold her face (`web/face_lam.js`) and her voice (`web/speech.js`). They have no camera, no microphone and no tracker.
- `footprint.py` measures peak memory by part for Ailurini's `scripts/perf-avatar.ts`.

The view's policy is the boundary page's policy with one change: `frame-ancestors` names Ailurini's origin. Every vendored file is still checked against `engine/config/models.lock`. The `/render` and `/speech` sockets accept only the view's own origin. The process refuses to start until the operator switches that the boundary's page server requires are answered.

**Not here yet.** The engine's live entry point (`engine/run.py` in the spec) is not built. Today her face moves only with her mouth, while she speaks. When the live entry point exists, it pushes RenderFrames into this server's `RenderHub`, the same way the loop checks do.

Run by hand:

```
.venv/bin/python -m integration.ailurini.serve --port 4319 --frame-ancestor http://127.0.0.1:4317
```
