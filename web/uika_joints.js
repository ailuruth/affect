// UIKA's joint transforms for the native face path (operator decision "the face is built with UIKA", item 5): a port
// of tools/face/uika_anim.py (rodrigues, rigid_transforms), which reproduces UIKA's own animation to 2.7 um. Pure
// functions, no DOM: tested against the Python reference (tests/test_uika_joints.py, through node).
// The output is the renderer's FLAME-mode bone texture layout: 5 column-major 4x4 matrices A_k, each applied to a
// Gaussian's blended position and mixed by its joint weights (FLAME linear blend skinning).

export function rodrigues(r) {
  // axis-angle [3] -> row-major 3x3 (FLAME's batch_rodrigues, with its epsilon)
  const angle = Math.hypot(r[0] + 1e-8, r[1] + 1e-8, r[2] + 1e-8);
  const x = r[0] / angle, y = r[1] / angle, z = r[2] / angle;
  const c = Math.cos(angle), s = Math.sin(angle), t = 1 - c;
  const K = [0, -z, y, z, 0, -x, -y, x, 0];
  const KK = mul3(K, K);
  const R = new Array(9);
  for (let i = 0; i < 9; i++) R[i] = (i % 4 === 0 ? 1 : 0) + s * K[i] + t * KK[i];
  return R;
}

function mul3(a, b) {
  const o = new Array(9).fill(0);
  for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) for (let k = 0; k < 3; k++) o[i * 3 + j] += a[i * 3 + k] * b[k * 3 + j];
  return o;
}

function mul4(a, b) {          // row-major 4x4
  const o = new Array(16).fill(0);
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) for (let k = 0; k < 4; k++) o[i * 4 + j] += a[i * 4 + k] * b[k * 4 + j];
  return o;
}

// poses: [5][3] axis-angle (global, neck, jaw, left eye, right eye); J: [5][3] joint positions; parents: [5]
// returns Float32Array(80): the five A_k, column-major (three.js / GLSL mat4 layout)
export function rigidTransforms(poses, J, parents) {
  const G = [];
  for (let k = 0; k < parents.length; k++) {
    const R = rodrigues(poses[k]);
    const p = parents[k];
    const rel = p < 0 ? J[k] : [J[k][0] - J[p][0], J[k][1] - J[p][1], J[k][2] - J[p][2]];
    const T = [R[0], R[1], R[2], rel[0], R[3], R[4], R[5], rel[1], R[6], R[7], R[8], rel[2], 0, 0, 0, 1];
    G.push(p < 0 ? T : mul4(G[p], T));
  }
  const out = new Float32Array(16 * parents.length);
  for (let k = 0; k < parents.length; k++) {
    const g = G[k].slice();
    for (let i = 0; i < 3; i++) g[i * 4 + 3] -= g[i * 4] * J[k][0] + g[i * 4 + 1] * J[k][1] + g[i * 4 + 2] * J[k][2];
    for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) out[k * 16 + j * 4 + i] = g[i * 4 + j];   // to column-major
  }
  return out;
}

// From the engine's frame to UIKA's drive: a [52] ARKit weights in drive.names order; head [pitch, yaw, roll] radians
// (already clamped by the caller); split {root, neck}: the share of the head turn each FLAME joint takes.
export function driveFrame(drive, a, head, split) {
  const J = drive.J_rest.map((row) => row.slice());
  const jaw = [0, 0, 0], le = [0, 0, 0], re = [0, 0, 0];
  for (let k = 0; k < a.length; k++) {
    const w = a[k];
    if (!w) continue;
    const sh = drive.J_shift[k], je = drive.jaw_eyes[k];
    for (let j = 0; j < 5; j++) for (let c = 0; c < 3; c++) J[j][c] += w * sh[j][c];
    for (let c = 0; c < 3; c++) { jaw[c] += w * je[c]; le[c] += w * je[3 + c]; re[c] += w * je[6 + c]; }
  }
  const turn = (f) => headAxisAngle(head[0] * f, head[1] * f, head[2] * f);
  const poses = [turn(split.root), turn(split.neck), jaw, le, re];
  return rigidTransforms(poses, J, drive.parents);
}

// pitch about x, yaw about y, roll about z (world axes; the same order as the ARKit path: R = Ry * Rx * Rz), as one
// axis-angle vector
export function headAxisAngle(pitch, yaw, roll) {
  const R = mul3(mul3(rodrigues([0, yaw, 0]), rodrigues([pitch, 0, 0])), rodrigues([0, 0, roll]));
  const c = Math.max(-1, Math.min(1, (R[0] + R[4] + R[8] - 1) / 2));
  const ang = Math.acos(c);
  if (ang < 1e-9) return [0, 0, 0];
  const s = 2 * Math.sin(ang);
  return [(R[7] - R[5]) / s * ang, (R[2] - R[6]) / s * ang, (R[3] - R[1]) / s * ang];
}
