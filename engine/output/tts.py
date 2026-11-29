"""The agent's speech (spec §1.7; Q1 answered: Kokoro, voice af_bella, D116): text to PCM through Kokoro, then the
WORLD re-rendering (engine/output/prosody.py), with the innate pauses and reply limit (S50).

- R11: interjections and laughter words are stripped from Claude's text before synthesis (the ASR normaliser's
  filler list and laughter tokens, so the agent never says what it would not hear from him).
- S50: a reply is spoken up to its second sentence end or 60 words.
- Kokoro's own pauses are cut out at commas and sentence ends; the innate pauses are put back (0.20 s at a comma,
  0.40 s at a sentence end, times the pause factor from the PAU target).
- One WORLD rendering per sentence, with its template (question form by its own punctuation only).
- The words actually played are returned with their end times, for `heard_at_playback` (OwnHeard, §1.3.1).
Kokoro-82M and the voice load from ~/affect-models/kokoro_82m only, each file checked against models.lock (A17),
with the model hub offline.
"""
from __future__ import annotations

import os
import re
from pathlib import Path

import numpy as np

from engine.boundary.asr.normaliser import _FILLERS, _LAUGH
from engine.config import operator as op
from engine.config.innate import ENTRIES
from engine.invariants.asserts import check_a17_model
from engine.output import prosody
from engine.state.types import qform

FS = 24000
MODEL_DIR = Path(os.environ.get("AFFECT_MODELS_DIR", Path.home() / "affect-models")) / "kokoro_82m"
_PAUSE = ENTRIES["voice_pause_s"].value
_LIMIT = ENTRIES["voice_reply_limit"].value
_TRIM_DB = ENTRIES["voice_render"].value["trim_db"]
_SENT = re.compile(r"(?<=[.!?])\s+")
CALIBRATION_TEXT = ("Hello. It's good to see you again. How was your walk by the river this morning? "
                    "The old railway line was built in the eighteen sixties, mostly by hand.")


def strip_r11(text: str) -> str:
    """Claude's text without fillers and laughter words (R11), punctuation kept."""
    out = []
    for w in text.split():
        core = re.sub(r"[^\w'-]", "", w).lower()
        if core and (core in _FILLERS or _LAUGH.match(core)):
            tail = re.sub(r"[\w'-]", "", w)
            if out and tail and tail[-1] in ".!?" and out[-1][-1] not in ".!?":
                out[-1] = out[-1].rstrip(",;:") + tail[-1]
            continue
        out.append(w)
    return " ".join(out)


def limit_reply(text: str) -> str:
    """S50: up to the second sentence end or 60 words."""
    sents = [s for s in _SENT.split(text.strip()) if s]
    words = " ".join(sents[: _LIMIT["sentences"]]).split()
    return " ".join(words[: _LIMIT["words"]])


def _trim(x, db=_TRIM_DB) -> tuple:
    """(start, end) sample range above the chunk's peak minus `db`."""
    a = np.abs(np.asarray(x))
    if not a.size or a.max() <= 0:
        return 0, 0
    idx = np.flatnonzero(a > a.max() * 10 ** (-db / 20))
    return int(idx[0]), int(idx[-1]) + 1


class Speech:
    def __init__(self, model_dir: Path = MODEL_DIR, switches=None):
        sw = op.require("tts_engine", "voice", switches=switches)
        if sw["tts_engine"] != "kokoro":
            raise ValueError(f"tts_engine {sw['tts_engine']!r}: only kokoro is built")
        os.environ["HF_HUB_OFFLINE"] = "1"
        os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
        self.voice = Path(model_dir) / "voices" / f"{sw['voice']}.pt"
        for p in (Path(model_dir) / "config.json", Path(model_dir) / "kokoro-v1_0.pth", self.voice):
            check_a17_model(p)
        from kokoro import KModel, KPipeline
        m = KModel(repo_id="hexgrad/Kokoro-82M", config=str(Path(model_dir) / "config.json"),
                   model=str(Path(model_dir) / "kokoro-v1_0.pth")).eval()
        self.pipe = KPipeline(lang_code=sw["voice"][0], repo_id="hexgrad/Kokoro-82M", model=m)
        self.scale = prosody.voice_scale(self._raw(CALIBRATION_TEXT)[0], FS)
        self.a9 = []                        # (sentence, violations) of phrases rendered in neutral prosody (A9)

    def _raw(self, text: str) -> tuple:
        """Kokoro's audio for one sentence and its tokens [(text, start_s, end_s, phonemes)]."""
        audio, toks, off = [], [], 0.0
        for r in self.pipe(text, voice=str(self.voice)):
            a = np.asarray(r.audio, dtype=np.float32)
            toks += [(t.text, off + (t.start_ts or 0.0), off + (t.end_ts or 0.0), t.phonemes or "") for t in r.tokens]
            audio.append(a)
            off += len(a) / FS
        return (np.concatenate(audio) if audio else np.zeros(0, np.float32)), toks

    def speak(self, text: str, targets: dict | None = None) -> dict:
        """{"audio", "fs", "words": [(word, t_end_s)], "phones": [(phonemes, t_start_s, t_end_s)], "templates"} for
        a reply (phones drive the viseme track, engine/output/visemes.py); targets in channel units
        (F0, FR, EN, RT, PAU; 0 = the voice's own habit)."""
        t = dict(targets or {})
        pause_factor = float(np.clip(1.0 + 2.0 * t.get("PAU", 0.0), 0.5, 1.5))
        text = limit_reply(strip_r11(text))
        out, words, phones, kinds, clock = [], [], [], [], 0.0
        for sent in [s for s in _SENT.split(text) if s.strip()]:
            raw, toks = self._raw(sent)
            # cut at commas: Kokoro's own pauses go, the innate ones come back after rendering
            cuts = [0] + [int(e * FS) for w, s, e, _ in toks if w in (",", ";", ":")] + [len(raw)]
            pieces, piece_words = [], []
            for a, b in zip(cuts[:-1], cuts[1:]):
                i0, i1 = _trim(raw[a:b])
                pieces.append(raw[a + i0: a + i1])
                piece_words.append([(w, s - (a + i0) / FS, e - (a + i0) / FS, ph) for w, s, e, ph in toks
                                    if a / FS <= e <= b / FS and re.search(r"\w", w)])
            kind = "question" if qform(sent) else "statement"
            kinds.append(kind)
            joined = np.concatenate([p for p in pieces if len(p)]) if any(len(p) for p in pieces) else raw
            y, factor = prosody.render(joined, FS, self.scale, t, kind)
            bad = prosody.check_a9_phrase(y, FS, prosody.render.last)
            if bad:                         # A9 fail-safe: this phrase in neutral prosody, and say why
                self.a9.append((sent, bad))
                y, factor = prosody.render(joined, FS, self.scale, {}, kind)
            # put the pauses back where the commas were, in the re-timed audio
            pos, start = 0, 0
            for k, p in enumerate(pieces):
                n = int(round(len(p) * factor))
                seg = y[pos: pos + n]
                out.append(seg)
                words += [(w, clock + min(te * factor, n / FS)) for w, _, te, _ in piece_words[k]]
                phones += [(ph, clock + max(0.0, ts * factor), clock + min(te * factor, n / FS))
                           for _, ts, te, ph in piece_words[k]]
                clock += len(seg) / FS
                pos += n
                if k < len(pieces) - 1:
                    gap = np.zeros(int(_PAUSE["comma"] * pause_factor * FS), np.float32)
                    out.append(gap)
                    clock += len(gap) / FS
            gap = np.zeros(int(_PAUSE["sentence_end"] * pause_factor * FS), np.float32)
            out.append(gap)
            clock += len(gap) / FS
        audio = np.concatenate(out) if out else np.zeros(0, np.float32)
        return {"audio": audio, "fs": FS, "words": words, "phones": phones, "templates": kinds}
