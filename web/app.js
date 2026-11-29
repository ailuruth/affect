// The boundary page (spec §1.2.1): camera capture, the partner tracker at the camera rate and the own-face tracker at
// 10 Hz on the avatar canvas, FaceFrames to the engine over /face, and the week-0 samples (checks 1 and 3) posted to
// the check on 127.0.0.1:8765. The avatar (M5) is not drawn yet: the canvas stays a flat neutral grey.
const statusEl = document.getElementById("status");
const video = document.getElementById("video");
const avatar = document.getElementById("avatar");
const week0 = document.getElementById("week0");
const WEEK0_URL = "http://127.0.0.1:8765/week0";
const OWN_HZ = 10;

const log = (s) => { statusEl.textContent = s; };
const ws = new WebSocket(`ws://127.0.0.1:${location.port}/face`);
const pending = { track_ms: [], clock: [] };
const stats = { his: 0, own: 0, dropped: 0, sent: 0 };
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

function drawNeutral() {
  const g = avatar.getContext("2d");
  g.fillStyle = "#888";
  g.fillRect(0, 0, avatar.width, avatar.height);
}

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
  setInterval(ownLoop, 1000 / OWN_HZ);
  setInterval(flushWeek0, 2000);
  setInterval(() => log(`camera on; frames his ${stats.his}, own ${stats.own}, dropped ${stats.dropped}, ` +
                        `sent ${stats.sent}; socket ${ws.readyState === 1 ? "open" : "closed"}`), 1000);
};

document.getElementById("selftest").onclick = async () => {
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
  const msg = `self-test ok: tracker loaded in ${loadMs.toFixed(0)} ms; 30 frames of a blank canvas, ` +
              `median ${times[15].toFixed(1)} ms, max ${times[29].toFixed(1)} ms (no face: not the check-1 number)`;
  console.log("[affect] " + msg);
  log(msg);
};

document.getElementById("mic").onclick = async () => {
  const audioWs = new WebSocket(`ws://127.0.0.1:${location.port}/audio`);
  audioWs.binaryType = "arraybuffer";
  const stream = await navigator.mediaDevices.getUserMedia({ audio: {
    echoCancellation: true, noiseSuppression: false, autoGainControl: false, channelCount: 1 } });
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
