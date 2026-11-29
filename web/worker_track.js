// One FaceLandmarker instance (spec §1.2.1): CPU delegate, VIDEO mode, in a module worker. It receives ImageBitmaps,
// returns 52 blendshapes in ARKit order, the 4x4 transform (column-major) and its own time per frame. Pixels stay here.
import { FilesetResolver, FaceLandmarker } from "/vendor/tasks-vision/vision_bundle.mjs";

let landmarker = null, arkit = null, lastTs = -1;

async function init() {
  arkit = await (await fetch("/arkit.json")).json();
  const fileset = await FilesetResolver.forVisionTasks("/vendor/tasks-vision/wasm", true);
  landmarker = await FaceLandmarker.createFromOptions(fileset, {
    baseOptions: { modelAssetPath: "/vendor/face_landmarker.task", delegate: "CPU" },
    runningMode: "VIDEO", numFaces: 1,
    outputFaceBlendshapes: true, outputFacialTransformationMatrixes: true,
  });
}

const ready = init().then(() => postMessage({ kind: "ready" }),
                          (e) => postMessage({ kind: "error", error: String(e) }));

onmessage = async (ev) => {
  await ready;
  const { bmp, ts, tCapture, tSource, tag } = ev.data;
  const t = Math.max(ts, lastTs + 1);   // VIDEO mode needs increasing timestamps
  lastTs = t;
  const t0 = performance.now();
  const r = landmarker.detectForVideo(bmp, t);
  const trackMs = performance.now() - t0;
  bmp.close();
  const bs = new Array(arkit.length).fill(0);
  const cats = r.faceBlendshapes && r.faceBlendshapes[0] ? r.faceBlendshapes[0].categories : [];
  for (const c of cats) { const i = arkit.indexOf(c.categoryName); if (i >= 0) bs[i] = c.score; }
  const M = r.facialTransformationMatrixes && r.facialTransformationMatrixes[0]
    ? Array.from(r.facialTransformationMatrixes[0].data) : null;
  postMessage({ kind: "frame", tag, t_capture: tCapture, t_source: tSource, present: cats.length > 0, bs, M,
                track_ms: trackMs });
};
