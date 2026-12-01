// Her face and voice in Ailurini's window (serve.py). The face and the voice are the boundary page's own modules
// (web/face_lam.js, web/speech.js), driven by RenderFrames and PCM on this server's /render and /speech. This page
// opens no camera and no microphone, and runs no tracker.
import { drawFace } from "/face.js";
import { startLamFace } from "/face_lam.js";
import { startSpeech } from "/speech.js";

const stats = {};
let lam = null;
let placeholder = document.getElementById("avatar");
let ARKIT = null;

window.__speech = startSpeech(location.port, stats);

function show(bs, head, recv) {
  if (lam) lam.update(bs, head, recv); else drawFace(placeholder, bs, ARKIT, head);
}

// The boundary page's watchdog (web/app.js): with no frame for 200 ms the face eases to rest over 300 ms.
let lastFrame = null, lastAt = -1e9;
const transitMs = [];
const renderWs = new WebSocket(`ws://127.0.0.1:${location.port}/render`);
renderWs.onmessage = (ev) => {
  lastFrame = JSON.parse(ev.data);
  lastAt = performance.now();
  lastFrame.__recv = lastAt;
  if (typeof lastFrame.t_sent === "number") {
    transitMs.push((performance.timeOrigin + lastAt) - lastFrame.t_sent * 1000);
    if (transitMs.length > 600) transitMs.shift();
  }
};
window.__latency = () => ({ transit_ms: transitMs.slice(), draw_ms: lam ? lam.drawLatency() : [] });
window.__face = () => ({ face: lam ? "lam" : "placeholder", fps: lam ? lam.fps() : null });

function paint() {
  const quiet = performance.now() - lastAt;
  let bs = lastFrame ? lastFrame.bs : new Array(52).fill(0);
  let head = lastFrame ? lastFrame.head : [0, 0, 0];
  if (quiet > 200) {
    const k = Math.max(0, 1 - (quiet - 200) / 300);
    bs = bs.map((x) => x * k); head = head.map((x) => x * k);
  }
  show(bs, head, lastFrame && quiet <= 200 ? lastFrame.__recv : null);
  requestAnimationFrame(paint);
}

ARKIT = await (await fetch("/arkit.json")).json();
try {
  lam = await startLamFace(document.getElementById("avatarBox"), ARKIT);
  placeholder.style.display = "none";
} catch (e) {
  console.log("[ailurini view] placeholder face: " + e);
}
requestAnimationFrame(paint);
