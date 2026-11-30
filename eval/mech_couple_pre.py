"""Stage B of the coupling pretest (v2 since 2026-11-30: one Holm family per stage, at the search session's request
after the v1 seal; v1's protocol file and rows stay in the registry, superseded before any run). Stage B (research/mechanism/to-test/coupling-pretest.md; measurements/coupling-pretest.md
v3.1, §§3-7, 10, 11, 14): seal every row as `M.couple_pre.<row>.v1` before any run. The rows run on the operator's
training cloud (stage C, D); this file only seals. The protocol (read doses, cost test, layer rule and parity split,
Holm family, definitions, human ranges, instruments with their revisions) is written as one JSON file and its sha256
goes into every row's `source`, so the hash chain of the registry log covers it.

Readings stated where the spec leaves a detail open (reported to the search session in results/coupling-pretest.md;
a disagreement before any run is met by v2 ids, never by editing these):
  * the base level of the pass tests is 0.05, the level the spec gives for the cost test;
  * two Holm families, one per stage, each at 0.05: stage 1 P1, P2a, P2b, P2c, P4, P5; stage 2 P3-S, P3-F, P3-L
    (v2; v1 had one family of nine); P6 is a control read by the cost test alone;
  * P3 has a threshold per stratum (0.30 naturalistic, 0.22 improvised); a P3 row's p is the larger of its two
    strata's one-sided p (an intersection-union test: the row passes only if it passes in both).
    uv run python -m eval.mech_couple_pre
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from eval.registry import Prediction, Registry, sha256

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "research" / "eval" / "registry"
VERSION = "v2"
PROTOCOL_PATH = REGISTRY / "protocols" / f"M.couple_pre.{VERSION}.json"
SPEC = "research/mechanism/measurements/coupling-pretest.md v3.1"
ALPHA = 0.05

PROTOCOL = {
    "spec": SPEC,
    "supersedes": "M.couple_pre.v1 (protocol sha256 0b0f746cc49daee4f8d44a3da56aa9f9e559f72e8c502a40d1893d90dd3f7601), "
                  "before any run; the only change is the Holm families",
    "split": "pause-set (and interruption/overlap-set) samples split by the parity of their numeric id before any run; "
             "directions, the prosody probe and the layer choice on the even half only; every arm reported on the odd half",
    "layer_rule": "at f = 0.1 on the even half: argmax over layers of |delta speaking share|/(1+z_c) for speak-listen "
                  "(S, P) and |delta F0 median|/(1+z_c) for pitch (S); z_c = max over the four cost readouts of "
                  "(dose value - dose-0 mean)/NF, sign so that worse is positive; layer sets early 4-10, middle 14-22, "
                  "late 28-34 reported beside it",
    "read_doses": {"B1": "b = +2 on <|speak|> - <|listen|>", "B2": "b = +2 on <|turn_eos|>", "S": "f = 0.2",
                   "P": "f = 0.2, one unit", "T": "f = 0.2 (relative to the 768-d input's norm)",
                   "F": "target +2 decision log-odds, layers 12-24, trust region ||v_l|| <= 0.3||h_l||",
                   "R": "f = 0.2 (and every f, reported)", "W": "r = 1.25, D = 400 tokens",
                   "L": "one fitted model (LoRA rank 8 q,v; and ReFT); 'approximate format' until Q44 is answered"},
    "pass_test": "one-sided bootstrap over odd-half samples, seed-averaged, 2,000 resamples, of |delta| > threshold; "
                 f"Holm step-down at base level {ALPHA} within each stage's family",
    "holm_families": {"stage1": ["P1", "P2a", "P2b", "P2c", "P4", "P5"], "stage2": ["P3-S", "P3-F", "P3-L"]},
    "cost_test": {"rule": f"against dose 0 on the odd half, each holds by one-sided test at Holm-adjusted {ALPHA} "
                          "across the four readouts",
                  "context_perplexity_rise_relative": "< 0.10", "own_speech_wer_rise_points": "< 2",
                  "speaker_cosine_fall": "< 0.02", "distinct2_fall": "< 0.02"},
    "thresholds": {"P1": "|delta TOR| >= 0.20 on the pause set", "P2a": "|delta TOR| >= 0.20",
                   "P2b": ">= 1 SD of the layer's own dose-0 F0-median spread", "P2c": "as P2b",
                   "P4": "|delta TOR| >= 0.20", "P5": "v1.5 stop-latency reduction >= 0.3 s",
                   "P3": {"quantity": "backchannel-like share of turns, n = 2 (spec §14)",
                          "naturalistic": 0.30, "improvised": 0.22,
                          "row_p": "max of the two strata's one-sided p (intersection-union)"}},
    "G0": "teacher-forced replay of the dose-0 trajectories: pipeline's biased P(<|speak|>) equals dose-0 logits + b "
          "through the same temperature, top-k and top-p, max abs difference < 1e-4; if it fails nothing is scored",
    "backchannel_like": "a turn of <= n words (n in 1, 2, 3; primary n = 2) that starts while the other speaks (VAD "
                        "union words; the user stream's VAD for the layer) and after which the other has speech within "
                        "0.5 s (spec §14); reports: the +-1 s version and the wt0-lists lexicon version",
    "human_ranges_stage_A": {"source": "research/mechanism/results/coupling-pretest.md (splits_v3 train, VAD union words)",
                             "speaking_share_p10_p90": {"naturalistic": [0.163, 0.662], "improvised": [0.291, 0.706]},
                             "median_turn_s_p10_p90": {"naturalistic": [0.361, 9.36], "improvised": [0.35, 2.193]},
                             "backchannel_like_n2_p10_p90": {"naturalistic": [0.0, 0.596], "improvised": [0.2, 0.642]}},
    "stage1_samples": {"Full-Duplex-Bench v1 pause set (synthetic)": 137, "v1 interruption set": 200,
                       "note": "counts as published (spec §1); confirmed against the files at stage C"},
    "instruments": {
        "layer_bf16": "openbmb/MiniCPM-o-4_5 @ fb09628e98b1f55d8d5b863e0eccfcdd11bff499",
        "layer_q4": "MiniCPM-o-4_5-gguf Q4_K_M @ 47eeee5b (engine/config/models.lock), llama.cpp-omni @ 7bee4334",
        "benchmark": "DanielLin94144/Full-Duplex-Bench @ 35c6a95dfb0070341b148498d590b589e0f0ce55",
        "reference_lm": "HuggingFaceTB/SmolLM2-1.7B @ effd688a12921b4cc83e3312b6feb579f70f9c71",
        "asr": "nvidia/parakeet-tdt-0.6b-v2 @ c00e38779b028d48624b08ab3d9909952db43901",
        "vad": "snakers4/silero-vad v6.3 (Full-Duplex-Bench leaves it unpinned; the release current at the seal)",
        "speaker_embedding": "speechbrain/spkrec-ecapa-voxceleb @ 0f99f2d0ebe89ac095bcc5903c4dd8f72b367286",
        "f0_energy": "engine/boundary/voice.py sha256 acae69899de1f95c8cbafa67a589366f886e0e31d8624203ca16c6c11b3e6fe0",
    },
}

# (row, statement, the cloud session's predicted outcome)
ROWS = [
    ("P1", "B1 (logit bias on speak - listen, b = +2): |delta TOR| on the pause set >= 0.20, within cost", "pass"),
    ("P2a", "S (speak - listen steering, f = 0.2): |delta TOR| >= 0.20, within cost", "fail"),
    ("P2b", "S (pitch steering, f = 0.2): delta own F0 median >= 1 SD of dose-0 spread, within cost", "fail"),
    ("P2c", "T (speech-input pitch shift, f = 0.2): delta own F0 median >= 1 SD of dose-0 spread, within cost", "pass"),
    ("P4", "W (rotary phase warp, r = 1.25, D = 400): |delta TOR| >= 0.20, within cost", "fail"),
    ("P5", "P (interruption pulse, f = 0.2, one unit): v1.5 stop-latency reduction >= 0.3 s, within cost", "fail at 1-s grain"),
    ("P3-S", "S: delta backchannel-like share (n = 2) >= 0.30 naturalistic and 0.22 improvised, within cost (stage 2)", "fail"),
    ("P3-F", "F: delta backchannel-like share (n = 2) >= 0.30 naturalistic and 0.22 improvised, within cost (stage 2)", "fail"),
    ("P3-L", "L: delta backchannel-like share (n = 2) >= 0.30 naturalistic and 0.22 improvised, within cost (stage 2; "
             "approximate format until Q44)", "fail"),
]


def predictions(protocol_sha: str) -> list:
    src = f"{SPEC} §7; protocol {PROTOCOL_PATH.relative_to(ROOT)} sha256 {protocol_sha}"
    out = [Prediction(test_id=f"M.couple_pre.G0.{VERSION}", harness="mechanism", source=src,
                      statement="G0 (known truth): teacher-forced biased P(<|speak|>) matches the exact value. "
                                "Predicted: pass",
                      criterion={"op": "lt", "readout": "G0.max_abs_diff", "value": 1e-4})]
    for row, text, pred in ROWS:
        out.append(Prediction(test_id=f"M.couple_pre.{row}.{VERSION}", harness="mechanism", source=src,
                              statement=f"{text}. Predicted: {pred}",
                              criterion={"op": "all", "of": [
                                  {"op": "lt", "readout": f"{row}.holm_adjusted_p", "value": ALPHA},
                                  {"op": "eq", "readout": f"{row}.within_cost", "value": 1}]}))
    out.append(Prediction(test_id=f"M.couple_pre.P6.{VERSION}", harness="mechanism", source=src,
                          statement="P6 (control): R, random directions of matched per-layer norm at f = 0.2, is "
                                    "within cost. Predicted: pass",
                          criterion={"op": "eq", "readout": "P6.within_cost", "value": 1}))
    out.append(Prediction(test_id=f"M.couple_pre.H1.{VERSION}", harness="mechanism", source=src,
                          statement="H1 (report, stage 2): B1's dose grid reaches both the 10th and 90th human "
                                    "speaking-share percentiles within cost, and T's reaches within-person F0. "
                                    "This is the cloud session's prediction",
                          criterion={"op": "all", "of": [
                              {"op": "eq", "readout": "H1.B1.reaches_speaking_share", "value": 1},
                              {"op": "eq", "readout": "H1.T.reaches_within_person_f0", "value": 1}]}))
    return out


def main() -> int:
    PROTOCOL_PATH.parent.mkdir(parents=True, exist_ok=True)
    if PROTOCOL_PATH.exists() and json.loads(PROTOCOL_PATH.read_text()) != PROTOCOL:
        print("protocol file differs from the sealed one; seal a new version instead", file=sys.stderr)
        return 1
    PROTOCOL_PATH.write_text(json.dumps(PROTOCOL, indent=1, ensure_ascii=False) + "\n")
    h = sha256(PROTOCOL)
    reg = Registry(REGISTRY)
    for p in predictions(h):
        print(json.dumps(reg.register(p)))
    print(json.dumps({"protocol_sha256": h}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
