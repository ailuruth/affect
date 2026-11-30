// The agent's face (D164): LAM's released WebGL Gaussian renderer (npm gaussian-splat-renderer-for-lam, MIT;
// research/build/face-avatar.md), driven only by the engine's RenderFrame. Every motion comes from the engine: the
// renderer's own chat-state animation manager is never given a state, so none of its canned clips plays (Q29).
// - Expressions: the 52 ARKit weights go to the renderer's per-frame callback as {name: weight}.
// - Head pose (pitch, yaw, roll in radians): split over the neck and head bones by HEAD_SPLIT, applied about the
//   world axes (x right, y up, z towards the camera) on top of each bone's rest pose. HEAD_SPLIT is innate boundary
//   code (INNATE.lock): the cervical spine shares a head turn, the head itself taking the largest part.
// - Gaze: the eyeLook* weights, as ARKit defines them, drive the avatar's own eye targets; the eye bones are not moved.
// Native UIKA path (operator decision "the face is built with UIKA", item 5): when the avatar has a drive sidecar
// (/vendor/avatar_drive.json, tools/face/uika_to_flame_zip.py), the renderer runs in its FLAME mode (patched copy,
// tools/face/patch_lam_renderer.py): each ARKit weight scales one per-Gaussian blendshape built from UIKA's own
// expression model, and UIKA's 5 joints (global, neck, jaw, eyes) are computed here each frame by web/uika_joints.js
// (verified against UIKA's test vectors) and written into the renderer's joint texture. The head turn is shared by
// FLAME's global and neck joints as FLAME_HEAD_SPLIT, which is HEAD_SPLIT regrouped (no new number).
// The canvas the own-face tracker reads at 10 Hz (P3) is a 2D copy of each rendered frame, made right after the
// renderer draws: WebGL clears its drawing buffer once a frame is shown, so the WebGL canvas itself reads blank.
import { driveFrame } from "/uika_joints.js";

export const HEAD_SPLIT = { neckLower: 0.2, neckUpper: 0.3, head: 0.5 };
export const FLAME_HEAD_SPLIT = { root: HEAD_SPLIT.neckLower + HEAD_SPLIT.neckUpper, neck: HEAD_SPLIT.head };
// The head-rotation limit: the most the rig can command (engine/output/rig.py: each head channel clipped to [-1, 1]
// times the innate face_map_spans, kept equal by a test). The engine's measured range is far smaller (D170).
export const HEAD_LIMIT_DEG = { pitch: 30.0, yaw: 45.0, roll: 30.0 };

// Framing (presentation, not behaviour): the camera looks at the head bone from FRAME_DIST in front, so the head and
// some hair fill the view; the avatar's own camera puts the whole bust in a corner of the frame.
export const FRAME_DIST = 0.45;    // the framing, as distance at the renderer's own field of view (FLAME units: metres)
export const FRAME_FOV_DEG = 18;   // a portrait lens: the same framing from further back, so the face is not widened

function frame(renderer) {
  const v = renderer.viewer;
  const skin = v && v.skinModel;
  const head = skin && skin.skeleton && skin.skeleton.getBoneByName("head");
  if (!head || !v.camera) return;
  head.updateMatrixWorld(true);
  const p = new head.position.constructor();
  head.getWorldPosition(p);
  // same framing with a narrower field of view: distance scales by tan(fov0 / 2) / tan(fov / 2)
  const fov0 = v.camera.fov || 50;
  const dist = FRAME_DIST * Math.tan((fov0 * Math.PI / 180) / 2) / Math.tan((FRAME_FOV_DEG * Math.PI / 180) / 2);
  v.camera.fov = FRAME_FOV_DEG;
  v.camera.updateProjectionMatrix();
  v.camera.position.set(p.x, p.y + 0.02, p.z + dist);
  v.camera.lookAt(p.x, p.y + 0.02, p.z);
  if (v.controls) { v.controls.target.set(p.x, p.y + 0.02, p.z); v.controls.enabled = false; }
}

const DEBUG = new URLSearchParams(location.search);   // ?nohead, ?noframe, ?nojawrot, ?glerr: diagnosis only (D164)

// ?glerr (diagnosis only): after every WebGL2 call, check getError and log the first errors with the call that raised
// them, so the renderer's "too many errors" can be traced to its source
if (DEBUG.has("glerr")) {
  const P = WebGL2RenderingContext.prototype;
  const getError = P.getError;
  let n = 0;
  for (const name of Object.getOwnPropertyNames(P)) {
    const d = Object.getOwnPropertyDescriptor(P, name);
    if (!d || typeof d.value !== "function" || name === "getError") continue;
    const f = d.value;
    P[name] = function (...args) {
      const out = f.apply(this, args);
      const e = getError.call(this);
      if (e !== 0 && n < 12) {
        n++;
        const brief = args.map((a) => (typeof a === "number" ? a : (a && a.constructor ? a.constructor.name : String(a)))).slice(0, 6);
        (window.__glerr = window.__glerr || []).push(["0x" + e.toString(16), name, brief,
          (new Error().stack || "").split("\n").slice(2, 5).map((l) => l.trim().slice(0, 160))]);
      }
      return out;
    };
  }
}

// The backdrop behind her (presentation): a soft, warm, dark studio gradient, drawn by CSS behind the transparent
// WebGL canvas and painted the same way under each frame copied for the own-face tracker.
export const BACKDROP = [["0", "#3a2f27"], ["0.55", "#221b16"], ["1", "#120e0b"]];

function paintBackdrop(g, w, h) {
  const r = g.createRadialGradient(w * 0.5, h * 0.42, h * 0.05, w * 0.5, h * 0.5, h * 0.75);
  for (const [o, c] of BACKDROP) r.addColorStop(Number(o), c);
  g.fillStyle = r;
  g.fillRect(0, 0, w, h);
}

async function loadDrive() {
  try {
    const r = await fetch("/vendor/avatar_drive.json");
    return r.ok ? await r.json() : null;
  } catch (e) { return null; }
}

export async function startLamFace(container, arkit) {
  const drive = await loadDrive();
  const { GaussianSplatRenderer } = await import(drive ? "/vendor/lam/renderer_flame.mjs" : "/vendor/lam/renderer.mjs");
  container.style.background = "radial-gradient(circle at 50% 42%, " + BACKDROP.map(([o, c]) => `${c} ${Number(o) * 100}%`).join(", ") + ")";
  let weights = {};
  let head = [0, 0, 0];
  let bones = null;           // [{bone, rest, w}]
  let Q = null;               // three's Quaternion, taken from a bone (the renderer bundles three.js)
  let V = null;
  const frameTimes = [];
  let lastError = null;
  let R = null;               // the renderer, once getInstance has returned
  let latestRecv = null, curRecv = null, loggedRecv = null;
  const drawMs = [];          // a RenderFrame's arrival on the page -> the end of the first draw that uses it

  function setBones(renderer) {
    const skin = renderer.viewer && renderer.viewer.skinModel;        // the SkinnedMesh; its bones are not its children
    if (!skin || !skin.skeleton) return;
    bones = [];
    for (const [name, w] of Object.entries(HEAD_SPLIT)) {
      const b = skin.skeleton.getBoneByName(name);
      if (b) bones.push({ bone: b, rest: b.quaternion.clone(), w });
    }
    if (bones.length) { Q = bones[0].bone.quaternion.constructor; V = bones[0].bone.position.constructor; }
  }

  const lim = (x, d) => Math.max(-d * Math.PI / 180, Math.min(d * Math.PI / 180, x || 0));
  const clampedHead = () => [lim(head[0], HEAD_LIMIT_DEG.pitch), lim(head[1], HEAD_LIMIT_DEG.yaw),
                             lim(head[2], HEAD_LIMIT_DEG.roll)];

  function tick() {             // a frame's inputs are taken (the drawn-frame count is kept by the render wrapper)
    curRecv = latestRecv;
  }

  function applyHead() {
    if (!bones || !bones.length) return;
    const [pitch, yaw, roll] = clampedHead();
    const X = new V(1, 0, 0), Y = new V(0, 1, 0), Z = new V(0, 0, 1);
    for (const { bone, rest, w } of bones) {      // parents first (neckLower, neckUpper, head)
      bone.quaternion.copy(rest);
      bone.updateMatrixWorld(true);
      const pw = new Q();
      if (bone.parent) bone.parent.getWorldQuaternion(pw);
      const dWorld = new Q().setFromAxisAngle(Y, yaw * w)
        .multiply(new Q().setFromAxisAngle(X, pitch * w))
        .multiply(new Q().setFromAxisAngle(Z, roll * w));
      // local delta = parentWorld^-1 * dWorld * parentWorld, applied before the rest pose
      const dLocal = pw.clone().invert().multiply(dWorld).multiply(pw);
      bone.quaternion.copy(dLocal.multiply(rest));
      bone.updateMatrixWorld(true);
    }
  }

  const renderer = await GaussianSplatRenderer.getInstance(container, "/vendor/avatar.zip", {
    getExpressionData: () => {
      try {
        if (!DEBUG.has("nohead") && !drive) {          // FLAME mode: the head turn goes through UIKA's joints only
          if (R && (!bones || !bones.length)) setBones(R);
          applyHead();
        }
      } catch (e) { lastError = String(e); }
      tick();
      // a fresh object every frame: the renderer applies its per-avatar motion config (value * scale + offset) in
      // place on what this returns, so returning the same object would compound the scaling frame after frame
      return Object.assign({}, weights);
    },
    ...(DEBUG.has("idle") ? { getChatState: () => "Idle" } : {}),     // diagnosis only: the release's canned clip
    backgroundColor: "0x1a1714",
    alpha: 0,                  // transparent: the page's backdrop (BACKDROP) shows behind her
    useFlame: !!drive,         // the patched copy's option; the released renderer ignores it
  });
  R = renderer;
  const v = renderer.viewer;
  if (drive) {
    // replaces the renderer's per-frame FLAME update (which replays flame_params.json) with the engine's frame
    const names = drive.names;
    if (DEBUG.has("nojawrot")) drive.jaw_eyes = drive.jaw_eyes.map(() => new Array(9).fill(0));   // diagnosis only
    v.updateFlameBones = function () {
      try {
        const a = names.map((n) => weights[n] || 0);
        const dict = this.avatarMesh.morphTargetDictionary || {};
        const bs = {};
        for (const n of names) if (dict[n] !== undefined) bs[n] = weights[n] || 0;   // tongueOut has no target
        this.splatMesh.bsWeight = bs;
        this.splatMesh.bonesMatrix = driveFrame(drive, a, DEBUG.has("nohead") ? [0, 0, 0] : clampedHead(),
                                                FLAME_HEAD_SPLIT);
        this.splatMesh.bonesNum = 5;
        this.splatMesh.bonesWeight = this.lbs_weight_80k;
      } catch (e) { lastError = String(e); }
      tick();
    };
  }
  if (!DEBUG.has("noframe")) frame(renderer);
  const gl = GaussianSplatRenderer._canvas;
  const copy = document.createElement("canvas");
  copy.width = gl.width; copy.height = gl.height;
  const g2 = copy.getContext("2d");
  const copyMs = [];
  const draw = v.render.bind(v);
  if (!DEBUG.has("nocopy")) v.render = (...args) => {
    const out = draw(...args);
    const t0 = performance.now();
    frameTimes.push(t0);         // drawn frames: the FLAME mode's update runs more than once per drawn frame
    if (frameTimes.length > 240) frameTimes.shift();
    paintBackdrop(g2, copy.width, copy.height);
    g2.drawImage(gl, 0, 0, copy.width, copy.height);
    if (curRecv !== null && curRecv !== loggedRecv) {
      drawMs.push(performance.now() - curRecv);
      if (drawMs.length > 600) drawMs.shift();
      loggedRecv = curRecv;
    }
    copyMs.push(performance.now() - t0);
    if (copyMs.length > 240) copyMs.shift();
    return out;
  };
  return {
    canvas: copy,
    glCanvas: gl,
    copyMs: () => copyMs.slice(),
    renderer,
    // bs: the RenderFrame's 52 weights in `arkit` order; h: [pitch, yaw, roll]
    drawLatency: () => drawMs.slice(),
    update(bs, h, recv = null) {
      if (recv !== null) latestRecv = recv;
      const o = {};
      for (let i = 0; i < arkit.length; i++) o[arkit[i]] = bs[i] || 0;
      weights = o;
      head = h || [0, 0, 0];
    },
    debug() {
      return { mode: drive ? "flame (" + drive.path + ")" : "arkit", bones: bones ? bones.map((b) => b.bone.name) : null,
               error: lastError,
               headQuat: bones && bones.length ? bones[bones.length - 1].bone.quaternion.toArray() : null };
    },
    fps() {
      if (frameTimes.length < 2) return 0;
      return (frameTimes.length - 1) * 1000 / (frameTimes[frameTimes.length - 1] - frameTimes[0]);
    },
  };
}
