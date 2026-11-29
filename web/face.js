// The neutral placeholder face (spec §1.7; Principle 8, Q2): a procedural face in greys only, driven by the 52
// ARKit blendshapes and head pose of each RenderFrame. It makes no visual identity choice: no skin colour, hair,
// age or gender cues; the operator approves any look (Q2). It is also what the own-face tracker reads (P3).
const W = (bs, arkit, name) => { const i = arkit.indexOf(name); return i >= 0 ? (bs[i] || 0) : 0; };

export function drawFace(canvas, bs, arkit, head = [0, 0, 0]) {
  const g = canvas.getContext("2d");
  const w = canvas.width, h = canvas.height;
  const b = (n) => W(bs, arkit, n);
  g.save();
  g.fillStyle = "#6e6e6e";
  g.fillRect(0, 0, w, h);
  const [pitch, yaw, roll] = head;            // radians
  g.translate(w / 2 + yaw * w * 0.25, h / 2 + pitch * h * 0.2);
  g.rotate(roll);
  const R = Math.min(w, h) * 0.34;
  // head: an oval with soft shading (lit from above-left)
  const grad = g.createRadialGradient(-R * 0.25, -R * 0.35, R * 0.1, 0, 0, R * 1.2);
  grad.addColorStop(0, "#d8d8d8"); grad.addColorStop(1, "#8a8a8a");
  const jaw = b("jawOpen");
  g.fillStyle = grad;
  g.beginPath(); g.ellipse(0, 0, R * 0.78, R, 0, Math.PI, 2 * Math.PI); // upper half
  g.ellipse(0, 0, R * 0.78 * (1 - 0.06 * jaw), R * (1 + 0.28 * jaw), 0, 0, Math.PI); // lower half drops with the jaw
  g.fill();
  const eyeY = -R * 0.18, eyeX = R * 0.32, eyeW = R * 0.17;
  for (const side of [-1, 1]) {
    const L = side < 0 ? "Left" : "Right";
    const open = Math.max(0.05, 1 - b("eyeBlink" + L) * 0.95 - b("eyeSquint" + L) * 0.4 + b("eyeWide" + L) * 0.4);
    const ex = side * eyeX, ey = eyeY;
    // eye socket shadow, sclera, iris (gaze from eyeLook*)
    g.fillStyle = "rgba(60,60,60,0.25)";
    g.beginPath(); g.ellipse(ex, ey, eyeW * 1.35, eyeW * 0.9, 0, 0, 2 * Math.PI); g.fill();
    g.fillStyle = "#f2f2f2";
    g.beginPath(); g.ellipse(ex, ey, eyeW, eyeW * 0.55 * open, 0, 0, 2 * Math.PI); g.fill();
    const gx = (b("eyeLookOut" + L) - b("eyeLookIn" + L)) * side * eyeW * 0.5;
    const gy = (b("eyeLookDown" + L) - b("eyeLookUp" + L)) * eyeW * 0.3;
    g.save(); g.beginPath(); g.ellipse(ex, ey, eyeW, eyeW * 0.55 * open, 0, 0, 2 * Math.PI); g.clip();
    g.fillStyle = "#303030";
    g.beginPath(); g.arc(ex + gx, ey + gy, eyeW * 0.42, 0, 2 * Math.PI); g.fill();
    g.fillStyle = "#101010";
    g.beginPath(); g.arc(ex + gx, ey + gy, eyeW * 0.18, 0, 2 * Math.PI); g.fill();
    g.restore();
    // the upper lid, in the face's own grey, comes down as the eye closes; a lash line marks its edge
    const lid = 1 - Math.min(1, open);
    if (lid > 0.02) {
      const edge = ey - eyeW * 0.55 + lid * eyeW * 1.1;
      g.fillStyle = "#b8b8b8";
      g.beginPath(); g.ellipse(ex, ey, eyeW * 1.05, eyeW * 0.62, 0, Math.PI, 2 * Math.PI);
      g.lineTo(ex + eyeW * 1.05, edge); g.lineTo(ex - eyeW * 1.05, edge); g.closePath(); g.fill();
      g.strokeStyle = "#3a3a3a"; g.lineWidth = R * 0.02;
      g.beginPath(); g.moveTo(ex - eyeW, edge); g.quadraticCurveTo(ex, edge + eyeW * 0.15, ex + eyeW, edge); g.stroke();
    }
    // brow: inner and outer ends raised or lowered
    const inner = (b("browInnerUp") - b("browDown" + L)) * R * 0.12;
    const outer = (b("browOuterUp" + L) - b("browDown" + L) * 0.5) * R * 0.12;
    g.strokeStyle = "#404040"; g.lineWidth = R * 0.05; g.lineCap = "round";
    g.beginPath();
    g.moveTo(ex - side * eyeW * 0.9, ey - eyeW * 1.15 - inner);
    g.quadraticCurveTo(ex, ey - eyeW * 1.45 - (inner + outer) / 2, ex + side * eyeW * 1.1, ey - eyeW * 1.05 - outer);
    g.stroke();
  }
  // nose
  g.strokeStyle = "rgba(70,70,70,0.6)"; g.lineWidth = R * 0.025;
  g.beginPath(); g.moveTo(0, -R * 0.05); g.lineTo(-R * 0.06, R * 0.22); g.lineTo(R * 0.06, R * 0.25); g.stroke();
  g.fillStyle = "rgba(60,60,60,0.35)";
  g.beginPath(); g.ellipse(0, R * 0.25, R * 0.12, R * 0.04, 0, 0, 2 * Math.PI); g.fill();
  // mouth: corners pulled up (smile) or down (frown), stretched, pressed, opened by the jaw, puckered
  const my = R * (0.52 + 0.10 * jaw);
  const smile = (b("mouthSmileLeft") + b("mouthSmileRight")) / 2;
  const frown = (b("mouthFrownLeft") + b("mouthFrownRight")) / 2;
  const stretch = (b("mouthStretchLeft") + b("mouthStretchRight")) / 2;
  const half = R * (0.24 + 0.08 * smile + 0.06 * stretch - 0.10 * b("mouthPucker") - 0.05 * b("mouthFunnel"));
  const corner = R * (0.22 * frown - 0.12 * smile);
  const open = R * (0.45 * jaw + 0.06 * b("mouthFunnel")) * (1 - 0.8 * b("mouthClose"));
  const press = 1 - 0.6 * (b("mouthPressLeft") + b("mouthPressRight")) / 2;
  g.fillStyle = "#2a2a2a";
  g.beginPath();
  g.moveTo(-half, my + corner);
  g.quadraticCurveTo(0, my - R * 0.03 - R * 0.04 * smile, half, my + corner);
  g.quadraticCurveTo(0, my + open + R * 0.04 * press + R * 0.06 * smile, -half, my + corner);
  g.closePath(); g.fill();
  g.strokeStyle = "#555"; g.lineWidth = R * 0.03 * press;
  g.stroke();
  g.restore();
}
