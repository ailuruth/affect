"""Her voice (research/voice/decisions.md V1): Claude's reply to 24-kHz audio sentence by sentence, with the word and
phoneme times the mouth and OwnHeard need. Ming-3.0 runs in its own process (engine/voice/ming_worker.py, in the MLX
environment); this side runs in the engine's.

- MingSpeech.stream(text) yields one dict per sentence as soon as it is synthesised, while the next sentence is
  being synthesised. Each dict has Speech.speak's shape (engine/output/tts.py): {"audio", "fs", "words", "phones",
  "templates"}, plus "text" (the line Ming spoke), "synth_s", and the worker's stall guard: "tries" and
  "untagged" (the tags were dropped after every try stalled). Its times are from the sentence's own start.
- MingSpeech.speak(text) returns the whole reply as one such dict, times from the reply's start: a drop-in for
  Speech.speak.
- Every sentence but the last ends with the innate sentence pause (INNATE voice_pause_s), as in the Kokoro path.

Mouth timing:
- Ming gives no phoneme times. Each word's phonemes come from Kokoro's own G2P (misaki, the notation
  engine/output/visemes.py reads).
- The words are laid over the sentence's voiced time in proportion to their phoneme counts. Silences of 120 ms or
  more are skipped.
- Laughs and breaths are voiced too, so the words beside one may sit a little early or late.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

from engine.config.innate import ENTRIES
from engine.state.types import qform
from engine.voice.text import sentences, spoken

FS = 24000
VOICE = Path(os.environ.get("AFFECT_VOICE_DIR", Path.home() / "affect-models" / "voice"))
PYTHON = Path(os.environ.get("AFFECT_VOICE_PYTHON", VOICE / "envs" / "mlx" / "bin" / "python"))
PAUSE_S = ENTRIES["voice_pause_s"].value["sentence_end"]
FRAME_S, FLOOR_DB, GAP_S = 0.01, 30.0, 0.12


def voiced_times(audio: np.ndarray, fs: int = FS) -> np.ndarray:
    """Start times of the 10-ms frames that carry sound (within FLOOR_DB of the loudest), with silences shorter than
    GAP_S counted as sound."""
    n = int(FRAME_S * fs)
    k = len(audio) // n
    if k == 0:
        return np.zeros(0)
    rms = np.sqrt(np.mean(audio[: k * n].reshape(k, n) ** 2, axis=1))
    on = rms > rms.max() * 10 ** (-FLOOR_DB / 20) if rms.max() > 0 else np.zeros(k, bool)
    idx = np.flatnonzero(on)
    if idx.size:
        short = int(GAP_S / FRAME_S)
        for a, b in zip(idx[:-1], idx[1:]):
            if 1 < b - a <= short:
                on[a:b] = True
    return np.flatnonzero(on) * FRAME_S


def lay_words(tokens: list, audio: np.ndarray, fs: int = FS) -> tuple:
    """(words [(word, t_end)], phones [(phonemes, t_start, t_end)]) for G2P tokens laid over the voiced time."""
    toks = [t for t in tokens if t.phonemes and re.search(r"\w", t.text)]
    vt = voiced_times(audio, fs)
    if not toks or not vt.size:
        return [], []
    w = np.array([max(1, len(re.sub(r"[ˈˌː]", "", t.phonemes))) for t in toks], float)
    edges = np.concatenate([[0.0], np.cumsum(w) / w.sum()])
    pos = np.minimum((edges * len(vt)).astype(int), len(vt) - 1)
    words, phones = [], []
    for i, t in enumerate(toks):
        t0 = vt[pos[i]]
        t1 = vt[max(pos[i], pos[i + 1] - 1)] + FRAME_S
        words.append((t.text, float(t1)))
        phones.append((t.phonemes, float(t0), float(t1)))
    return words, phones


class MingSpeech:
    def __init__(self, python: Path = PYTHON):
        os.environ.setdefault("HF_HUB_OFFLINE", "1")
        from kokoro import KPipeline
        self.g2p = KPipeline(lang_code="a", repo_id="hexgrad/Kokoro-82M", model=False).g2p
        self.proc = subprocess.Popen([str(python), "-I", str(Path(__file__).with_name("ming_worker.py"))],
                                     stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=sys.stderr)
        head = self._header()
        if not head.get("ready"):
            raise RuntimeError(f"voice worker did not start: {head}")
        self.next_id = 0
        self.errors = []

    def close(self) -> None:
        if self.proc.poll() is None:
            self.proc.stdin.close()
            self.proc.wait(timeout=10)

    def _header(self) -> dict:
        line = self.proc.stdout.readline()
        if not line:
            raise RuntimeError("voice worker ended")
        return json.loads(line)

    def _request(self, text: str) -> int:
        self.next_id += 1
        self.proc.stdin.write((json.dumps({"id": self.next_id, "text": text}) + "\n").encode())
        self.proc.stdin.flush()
        return self.next_id

    def _result(self, rid: int) -> tuple:
        """(audio, header) of request rid; results of abandoned requests are read and dropped."""
        while True:
            head = self._header()
            pcm = self.proc.stdout.read(2 * head.get("samples", 0))
            if head["id"] != rid:
                continue
            if "error" in head:
                self.errors.append(head["error"])
                return np.zeros(0, np.float32), head
            return np.frombuffer(pcm, "<i2").astype(np.float32) / 32768.0, head

    def _sentence(self, line: str, audio: np.ndarray, head: dict, last: bool) -> dict:
        words, phones = lay_words(self.g2p(spoken(line))[1], audio)
        if not last:
            audio = np.concatenate([audio, np.zeros(int(PAUSE_S * FS), np.float32)])
        return {"audio": audio, "fs": FS, "words": words, "phones": phones, "text": line,
                "synth_s": head.get("synth_s"), "tries": head.get("tries"), "untagged": head.get("untagged"),
                "templates": ["question" if qform(spoken(line)) else "statement"]}

    def stream(self, text: str):
        lines = sentences(text)
        if not lines:
            return
        pending = self._request(lines[0])
        for i, line in enumerate(lines):
            audio, head = self._result(pending)
            if i + 1 < len(lines):
                pending = self._request(lines[i + 1])
            if len(audio):
                yield self._sentence(line, audio, head, last=i + 1 == len(lines))

    def speak(self, text: str) -> dict:
        audio, words, phones, kinds, clock = [], [], [], [], 0.0
        for s in self.stream(text):
            audio.append(s["audio"])
            words += [(w, clock + t) for w, t in s["words"]]
            phones += [(p, clock + a, clock + b) for p, a, b in s["phones"]]
            kinds += s["templates"]
            clock += len(s["audio"]) / FS
        return {"audio": np.concatenate(audio) if audio else np.zeros(0, np.float32), "fs": FS, "words": words,
                "phones": phones, "templates": kinds}
