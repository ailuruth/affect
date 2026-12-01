// The boundary page (spec §1.2.1): camera capture, the partner tracker at the camera rate and the own-face tracker at
// 10 Hz on the avatar canvas, FaceFrames to the engine over /face, and the week-0 samples (checks 1 and 3) posted to
// the check on 127.0.0.1:8765. The avatar: LAM's Gaussian face (web/face_lam.js, D164) when its renderer and avatar
// load, else the grey placeholder (web/face.js); either is what the own-face tracker reads.
import { drawFace } from "/face.js";
import { startLamFace } from "/face_lam.js";
import { startSpeech } from "/speech.js";
const statusEl = document.getElementById("status");
const video = document.getElementById("video");
let avatar = document.getElementById("avatar");
let lam = null;
const week0 = document.getElementById("week0");
const WEEK0_URL = "http://127.0.0.1:8765/week0";
const OWN_HZ = 10;

const log = (s) => { statusEl.textContent = s; };
const ws = new WebSocket(`ws://127.0.0.1:${location.port}/face`);
const pending = { track_ms: [], clock: [] };
const stats = { his: 0, own: 0, dropped: 0, sent: 0 };
window.__speech = startSpeech(location.port, stats);   // the agent's voice (spec §1.7)
let busy = { his: false, own: false };

function worker(tag) {
  const w = new Worker("/worker_track.js", { type: "module" });
  w.ready = new Promise((ok, bad) => {
    w.onmessage = (ev) => {
      const m = ev.data;
      if (m.kind === "ready") { ok(); return; }
      if (m.kind === "error") { bad(m.error); return; }
      busy[m.tag] = false;
      stats[m.tag] += 1;
      if (m.tag === "his") pending.track_ms.push(m.track_ms);
      if (ws.readyState === WebSocket.OPEN) {
        ws.send(JSON.stringify({ tag: m.tag, t_capture: m.t_capture, t_source: m.t_source, present: m.present,
                                 bs: m.bs, M: m.M }));
        stats.sent += 1;
      }
    };
  });
  return w;
}
const his = worker("his");
const own = worker("own");
// the agent's own face is read from its rendered canvas at 10 Hz from page load (P3); no camera is needed for it
own.ready.then(() => setInterval(ownLoop, 1000 / OWN_HZ));

function track(w, tag, source, tCapture, tSource, ts) {
  if (busy[tag]) { stats.dropped += 1; return; }
  busy[tag] = true;
  createImageBitmap(source).then((bmp) => w.postMessage({ bmp, ts, tCapture, tSource, tag }, [bmp]));
}

function onVideoFrame(now, meta) {
  const hasCapture = typeof meta.captureTime === "number";
  const tCapture = hasCapture ? meta.captureTime : meta.expectedDisplayTime;
  pending.clock.push({ capture_time: hasCapture,
                       offset_ms: hasCapture ? meta.expectedDisplayTime - meta.captureTime : null });
  track(his, "his", video, tCapture, hasCapture ? "captureTime" : "expectedDisplayTime_minus_offset",
        meta.mediaTime * 1000);
  video.requestVideoFrameCallback(onVideoFrame);
}

let ARKIT = null;
fetch("/arkit.json").then((r) => r.json()).then((a) => {
  ARKIT = a;
  drawNeutral();
  startLamFace(document.getElementById("avatarBox"), ARKIT).then((f) => {
    lam = f; window.__lam = f;
    avatar.style.display = "none";
    avatar = f.canvas;
    console.log("[affect] avatar: LAM Gaussian face");
  }).catch((e) => console.log("[affect] avatar: placeholder (" + e + ")"));
});
function show(bs, head = [0, 0, 0], recv = null) {
  if (lam) lam.update(bs, head, recv); else drawFace(avatar, bs, ARKIT, head);
}
function drawNeutral() {
  if (ARKIT) show(new Array(52).fill(0));
}

// RenderFrames from the engine (spec §1.7). Page-side watchdog: with no frame for 200 ms the face eases to the
// neutral rest pose over 300 ms, until frames resume.
let lastFrame = null, lastAt = -1e9, shown = null;
const renderWs = new WebSocket(`ws://127.0.0.1:${location.port}/render`);
const transitMs = [];
renderWs.onmessage = (ev) => {
  lastFrame = JSON.parse(ev.data); lastAt = performance.now(); stats.render = (stats.render || 0) + 1;
  lastFrame.__recv = lastAt;
  if (typeof lastFrame.t_sent === "number") {    // engine -> page on this Mac's one clock (D164 latency)
    transitMs.push((performance.timeOrigin + lastAt) - lastFrame.t_sent * 1000);
    if (transitMs.length > 600) transitMs.shift();
  }
};
window.__latency = () => ({ transit_ms: transitMs.slice(), draw_ms: lam ? lam.drawLatency() : [] });
function paint() {
  if (ARKIT && !window.__paintPaused) {
    const now = performance.now();
    let bs = lastFrame ? lastFrame.bs : new Array(52).fill(0);
    let head = lastFrame ? lastFrame.head : [0, 0, 0];
    const quiet = now - lastAt;
    if (quiet > 200) {
      const k = Math.max(0, 1 - (quiet - 200) / 300);       // 1 -> 0 over 300 ms
      bs = bs.map((x) => x * k); head = head.map((x) => x * k);
    }
    show(bs, head, lastFrame && quiet <= 200 ? lastFrame.__recv : null);
    shown = bs;
  }
  requestAnimationFrame(paint);
}
requestAnimationFrame(paint);

function ownLoop() {
  const t = performance.now();
  track(own, "own", avatar, t, "render", t);
}

async function flushWeek0() {
  if (!week0.checked) { pending.track_ms.length = 0; pending.clock.length = 0; return; }
  for (const kind of ["track_ms", "clock"]) {
    if (!pending[kind].length) continue;
    const values = pending[kind].splice(0);
    try {
      await fetch(WEEK0_URL, { method: "POST", mode: "no-cors", headers: { "Content-Type": "text/plain" },
                               body: JSON.stringify({ kind, values }) });
    } catch (e) { /* the check is not listening yet: these samples are dropped */ }
  }
}

document.getElementById("start").onclick = async () => {
  await Promise.all([his.ready, own.ready]);
  const stream = await navigator.mediaDevices.getUserMedia(
    { video: { width: 640, height: 480, frameRate: 30 }, audio: false });
  video.srcObject = stream;
  await video.play();
  drawNeutral();
  video.requestVideoFrameCallback(onVideoFrame);
  setInterval(flushWeek0, 2000);
  setInterval(() => log(`camera on; frames his ${stats.his}, own ${stats.own}, dropped ${stats.dropped}, ` +
                        `sent ${stats.sent}; socket ${ws.readyState === 1 ? "open" : "closed"}`), 1000);
};

document.getElementById("selftest").onclick = async () => {
  window.__paintPaused = true;
  log("self-test: loading the tracker ...");
  const t0 = performance.now();
  await Promise.all([his.ready, own.ready]);
  const loadMs = performance.now() - t0;
  drawNeutral();
  const times = [];
  const one = () => new Promise((ok) => {
    const prev = his.onmessage;
    his.onmessage = (ev) => { his.onmessage = prev; prev(ev); ok(ev.data); };
    track(his, "his", avatar, performance.now(), "selftest", performance.now());
  });
  for (let i = 0; i < 30; i++) times.push((await one()).track_ms);
  times.sort((a, b) => a - b);
  let seen = 0;
  for (let i = 0; i < 10; i++) { const m = await one(); seen += m.present ? 1 : 0; }
  const msg = `self-test ok: tracker loaded in ${loadMs.toFixed(0)} ms; 30 frames of the placeholder canvas, ` +
              `median ${times[15].toFixed(1)} ms, max ${times[29].toFixed(1)} ms (not the check-1 number); ` +
              `placeholder face found by the tracker in ${seen} of 10 frames`;
  console.log("[affect] " + msg);
  log(msg);
  // read-back: each expression drawn on the placeholder, as the own-face tracker sees it (P3)
  const probes = [["neutral", null], ["mouthSmileLeft", "mouthSmileRight"], ["jawOpen", null],
                  ["browInnerUp", null], ["eyeBlinkLeft", "eyeBlinkRight"], ["mouthFrownLeft", "mouthFrownRight"]];
  const rows = [];
  for (const [a1, a2] of probes) {
    const bs = new Array(52).fill(0);
    if (a1 !== "neutral") { bs[ARKIT.indexOf(a1)] = 1; if (a2) bs[ARKIT.indexOf(a2)] = 1; }
    show(bs);
    if (lam) await new Promise((ok) => setTimeout(ok, 150));   // a few rendered frames before reading back
    const reads = [];
    for (let i = 0; i < 5; i++) reads.push((await one()).bs);
    const mean = (n) => reads.reduce((s, r) => s + r[ARKIT.indexOf(n)], 0) / reads.length;
    const watch = ["mouthSmileLeft", "jawOpen", "browInnerUp", "eyeBlinkLeft", "mouthFrownLeft"];
    rows.push(a1 + ": " + watch.map((n) => `${n} ${mean(n).toFixed(2)}`).join(", "));
  }
  drawNeutral();
  window.__paintPaused = false;
  console.log("[affect] read-back | " + rows.join(" | "));
  window.__neutralPng = avatar.toDataURL("image/png");
};

// Own-face read-back (D164): each target set at several strengths (paint paused), read by the tracker on the canvas the
// own-face loop reads; returns the mean read of the same targets, and yaw / pitch from the tracker's transform.
window.__readback = async (targets, levels = [0.25, 0.5, 0.75, 1.0], heads = []) => {
  window.__paintPaused = true;
  await Promise.all([his.ready, own.ready]);
  const one = () => new Promise((ok) => {
    const prev = his.onmessage;
    his.onmessage = (ev) => { his.onmessage = prev; prev(ev); ok(ev.data); };
    track(his, "his", avatar, performance.now(), "readback", performance.now());
  });
  const rows = [];
  for (const names of targets) {
    for (const lv of levels) {
      const bs = new Array(52).fill(0);
      for (const n of names) bs[ARKIT.indexOf(n)] = lv;
      show(bs);
      await new Promise((ok) => setTimeout(ok, 200));
      const reads = [];
      for (let i = 0; i < 5; i++) reads.push(await one());
      const m = names.reduce((s, n) => s + reads.reduce((a, r) => a + r.bs[ARKIT.indexOf(n)], 0) / reads.length, 0)
        / names.length;
      rows.push({ target: names.join("+"), level: lv, read: +m.toFixed(3), found: reads.filter((r) => r.present).length });
    }
  }
  const poses = [];
  for (const h of heads) {
    show(new Array(52).fill(0), h);
    await new Promise((ok) => setTimeout(ok, 200));
    const r = await one();
    let yaw = null, pitch = null;
    if (r.M) {          // column-major 4x4: rotation part; yaw about y, pitch about x (radians)
      const M = r.M;
      yaw = Math.atan2(M[8], M[10]); pitch = Math.asin(-Math.max(-1, Math.min(1, M[9])));
    }
    poses.push({ cmd: h, yaw: yaw === null ? null : +yaw.toFixed(3), pitch: pitch === null ? null : +pitch.toFixed(3) });
  }
  show(new Array(52).fill(0));
  window.__paintPaused = false;
  return { rows, poses };
};

document.getElementById("mic").onclick = async () => {
  const audioWs = new WebSocket(`ws://127.0.0.1:${location.port}/audio`);
  audioWs.binaryType = "arraybuffer";
  // ?aec=0 turns the browser's echo cancellation off, only for the echo comparison (tools/echo_check.py, D181)
  const aec = new URLSearchParams(location.search).get("aec") !== "0";
  const stream = await navigator.mediaDevices.getUserMedia({ audio: {
    echoCancellation: aec, noiseSuppression: false, autoGainControl: false, channelCount: 1 } });
  const ctx = new AudioContext({ sampleRate: 16000 });
  await ctx.audioWorklet.addModule("/worklet_audio.js");
  const node = new AudioWorkletNode(ctx, "capture");
  let sent = 0;
  node.port.onmessage = (ev) => { if (audioWs.readyState === WebSocket.OPEN) { audioWs.send(ev.data); sent += 1; } };
  ctx.createMediaStreamSource(stream).connect(node);
  setInterval(() => { statusEl.dataset.audio = `audio frames sent ${sent}`; }, 1000);
};

ws.onopen = () => log("socket open; press Start camera, or Self-test");
ws.onclose = () => log("socket closed: is the engine's page server running?");
