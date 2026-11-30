// The agent's face (D164): LAM's released WebGL Gaussian renderer (npm gaussian-splat-renderer-for-lam, MIT;
// research/build/face-avatar.md), driven only by the engine's RenderFrame. Every motion comes from the engine: the
// renderer's own chat-state animation manager is never given a state, so none of its canned clips plays (Q29).
// - Expressions: the 52 ARKit weights go to the renderer's per-frame callback as {name: weight}.
// - Head pose (pitch, yaw, roll in radians): split over the neck and head bones by HEAD_SPLIT, applied about the
//   world axes (x right, y up, z towards the camera) on top of each bone's rest pose. HEAD_SPLIT is innate boundary
//   code (INNATE.lock): the cervical spine shares a head turn, the head itself taking the largest part.
// - Gaze: the eyeLook* weights, as ARKit defines them, drive the avatar's own eye targets; the eye bones are not moved.
// The canvas the own-face tracker reads at 10 Hz (P3) is a 2D copy of each rendered frame, made right after the
// renderer draws: WebGL clears its drawing buffer once a frame is shown, so the WebGL canvas itself reads blank.
import { GaussianSplatRenderer } from "/vendor/lam/renderer.mjs";

export const HEAD_SPLIT = { neckLower: 0.2, neckUpper: 0.3, head: 0.5 };

// Framing (presentation, not behaviour): the camera looks at the head bone from FRAME_DIST in front, so the head and
// some hair fill the view; the avatar's own camera puts the whole bust in a corner of the frame.
export const FRAME_DIST = 0.55;    // in the avatar's units (FLAME scale: metres)

function frame(renderer) {
  const v = renderer.viewer;
  const skin = v && v.skinModel;
  const head = skin && skin.skeleton && skin.skeleton.getBoneByName("head");
  if (!head || !v.camera) return;
  head.updateMatrixWorld(true);
  const p = new head.position.constructor();
  head.getWorldPosition(p);
  v.camera.position.set(p.x, p.y + 0.02, p.z + FRAME_DIST);
  v.camera.lookAt(p.x, p.y + 0.02, p.z);
  if (v.controls) { v.controls.target.set(p.x, p.y + 0.02, p.z); v.controls.enabled = false; }
}

const DEBUG = new URLSearchParams(location.search);   // ?nohead, ?noframe: diagnosis only (D164)

export async function startLamFace(container, arkit) {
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

  function applyHead() {
    if (!bones || !bones.length) return;
    const [pitch, yaw, roll] = head;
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
        if (!DEBUG.has("nohead")) {
          if (R && (!bones || !bones.length)) setBones(R);
          applyHead();
        }
      } catch (e) { lastError = String(e); }
      curRecv = latestRecv;
      const t = performance.now();
      frameTimes.push(t);
      if (frameTimes.length > 240) frameTimes.shift();
      // a fresh object every frame: the renderer applies its per-avatar motion config (value * scale + offset) in
      // place on what this returns, so returning the same object would compound the scaling frame after frame
      return Object.assign({}, weights);
    },
    ...(DEBUG.has("idle") ? { getChatState: () => "Idle" } : {}),     // diagnosis only: the release's canned clip
    backgroundColor: "0x1a1714",
    alpha: 1,
  });
  R = renderer;
  if (!DEBUG.has("noframe")) frame(renderer);
  const gl = GaussianSplatRenderer._canvas;
  const copy = document.createElement("canvas");
  copy.width = gl.width; copy.height = gl.height;
  const g2 = copy.getContext("2d");
  const copyMs = [];
  const v = renderer.viewer;
  const draw = v.render.bind(v);
  if (!DEBUG.has("nocopy")) v.render = (...args) => {
    const out = draw(...args);
    const t0 = performance.now();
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
      return { bones: bones ? bones.map((b) => b.bone.name) : null, error: lastError,
               headQuat: bones && bones.length ? bones[bones.length - 1].bone.quaternion.toArray() : null };
    },
    fps() {
      if (frameTimes.length < 2) return 0;
      return (frameTimes.length - 1) * 1000 / (frameTimes[frameTimes.length - 1] - frameTimes[0]);
    },
  };
}
