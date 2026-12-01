// The agent's speech (engine/output/speech_out.py): int16 PCM at 24 kHz over /speech, played gaplessly; the page
// reports when each reply's first sample reaches the speaker ("start", lag_ms from the first chunk's arrival, output
// latency included) and how much of it was played ("end", played_s). The page keeps no audio once it has played.
export function startSpeech(port, stats) {
  const ws = new WebSocket(`ws://127.0.0.1:${port}/speech`);
  ws.binaryType = "arraybuffer";
  const ctx = new AudioContext({ sampleRate: 24000 });
  const replies = new Map();          // id -> {t0, end, sources, arrival, started, total}
  let nextT = 0;
  const send = (m) => { if (ws.readyState === WebSocket.OPEN) ws.send(JSON.stringify(m)); };
  const resume = () => { if (ctx.state !== "running") ctx.resume(); };
  addEventListener("pointerdown", resume);
  addEventListener("keydown", resume);
  resume();

  function reportStart(id, r) {
    // The audio clock says how long ago the first sample was due, so a late check does not make the start late:
    // a hidden page's timers run as rarely as once a second (D181: requestAnimationFrame stops there altogether,
    // which lost the start of every reply played while the page was hidden).
    r.started = true;
    const lat = (ctx.outputLatency || 0) + (ctx.baseLatency || 0);
    const late_ms = 1000 * Math.max(0, ctx.currentTime - r.t0);
    send({ id, event: "start", lag_ms: performance.now() - r.arrival - late_ms + 1000 * lat });
  }

  function finish(id, played) {
    const r = replies.get(id);
    if (!r || r.done) return;
    if (!r.started && played > 0) reportStart(id, r);    // never an end without its start
    r.done = true;
    send({ id, event: "end", played_s: Math.max(0, played) });
    replies.delete(id);
  }

  function watchStart(id) {
    const r = replies.get(id);
    if (!r || r.started) return;
    if (ctx.state === "running" && ctx.currentTime >= r.t0) {
      reportStart(id, r);
      return;
    }
    setTimeout(() => watchStart(id), 5);
  }

  // Pause and resume (the barge-in gate, D181): the audio clock itself is suspended, so every scheduled sample waits
  // and nothing is lost; the reply playing at the pause reports where and for how long it paused.
  let pause = null;
  function playing() {
    for (const [id, r] of replies) if (r.started && !r.done && ctx.currentTime < r.t0 + r.total) return [id, r];
    return [null, null];
  }
  function resumeNow() {
    if (!pause) return;
    const p = pause;
    pause = null;
    ctx.resume();
    if (p.id !== null) send({ id: p.id, event: "resumed", at_s: p.at_s, paused_ms: performance.now() - p.t });
  }

  ws.onmessage = (ev) => {
    if (typeof ev.data === "string") {
      const m = JSON.parse(ev.data);
      if (m.pause) {
        if (!pause) {
          const [id, r] = playing();
          pause = { id, at_s: r ? ctx.currentTime - r.t0 : 0, t: performance.now() };
          ctx.suspend();
        }
        return;
      }
      if (m.resume) { resumeNow(); return; }
      if (m.stop !== undefined) resumeNow();      // a stop while paused: the clock runs again for what follows
      const r = replies.get(m.stop);
      if (r) {
        r.sources.forEach((s) => { try { s.stop(); } catch (e) { /* already ended */ } });
        nextT = ctx.currentTime;
        finish(m.stop, r.started ? ctx.currentTime - r.t0 : 0);
      }
      return;
    }
    const h = new DataView(ev.data, 0, 12);
    const id = h.getUint32(0, true), last = (h.getUint32(8, true) & 1) === 1;
    const pcm = new Int16Array(ev.data, 12);
    let r = replies.get(id);
    if (!r) {
      nextT = Math.max(nextT, ctx.currentTime + 0.05);
      r = { t0: nextT, sources: [], arrival: performance.now(), started: false, total: 0, done: false };
      replies.set(id, r);
      setTimeout(() => watchStart(id), 0);
    }
    if (pcm.length) {
      const buf = ctx.createBuffer(1, pcm.length, 24000);
      const ch = buf.getChannelData(0);
      for (let i = 0; i < pcm.length; i++) ch[i] = pcm[i] / 32768;
      const src = ctx.createBufferSource();
      src.buffer = buf;
      src.connect(ctx.destination);
      src.start(nextT);
      nextT += buf.duration;
      r.total += buf.duration;
      r.sources.push(src);
      if (last) src.onended = () => finish(id, r.total);
    } else if (last) {
      finish(id, r.total);
    }
    stats.speech = (stats.speech || 0) + 1;
  };
  return { ctx, replies };
}
