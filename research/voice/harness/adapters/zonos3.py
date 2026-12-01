"""ZONOS3-Mini (Zyphra, Apache-2.0) through Zyphra's own MLX server (servers/mlx of github.com/Zyphra/ZONOS3-Mini),
started here as a child process on 127.0.0.1:1919. Voice: the af_bella reference as a 192-d speaker embedding
(speaker_mode embedding). Expression: the steering bundle's continuous, signed doses ("<set>.<direction>": dose),
here mood.valence and mood.arousal. No laughter, sigh or breath events.
Standard library and numpy only; runs in the server's own environment (ZONOS3_DIR/.venv)."""
import base64
import json
import os
import subprocess
import time
import urllib.request
from pathlib import Path

import numpy as np

SRC = Path(os.environ.get("ZONOS3_DIR", Path.home() / "affect-models" / "voice" / "src" / "ZONOS3-Mini"))
URL = "http://127.0.0.1:1919"
STYLES = {"neutral": {}, "warm": {"mood.valence": 2.0},
          "laughing": {"mood.valence": 4.0, "mood.arousal": 3.0},
          "tired": {"mood.valence": -1.5, "mood.arousal": -3.0}}


def _post(path, body):
    req = urllib.request.Request(URL + path, data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json"})
    return urllib.request.urlopen(req, timeout=600)


class Voice:
    fs = 44100

    def __init__(self, device=None, ref=None):
        env = os.environ | {"MODELS_DIR": str(SRC / "servers" / "ggml" / "gguf")}
        self.log = open(Path(os.environ.get("ZONOS3_LOG", "/dev/null")), "w")
        self.server = subprocess.Popen(["bash", "servers/mlx/scripts/serve.sh"], cwd=SRC, env=env,
                                       stdout=self.log, stderr=subprocess.STDOUT)
        t0 = time.time()
        while True:
            try:
                urllib.request.urlopen(URL + "/v2/capabilities", timeout=2)
                break
            except OSError:
                if self.server.poll() is not None or time.time() - t0 > 600:
                    raise RuntimeError("ZONOS3 server did not start")
                time.sleep(1)
        self.voice = {"speaker_audio_base64": base64.b64encode(Path(ref).read_bytes()).decode(),
                      "speaker_mode": "embedding"}
        self.say("Hello.", "neutral")

    def __del__(self):
        if getattr(self, "server", None) and self.server.poll() is None:
            self.server.terminate()

    def _body(self, text, controls, stream):
        return {"text": text, "language": "en_us", "stream": stream, "seed": 0, "format": "pcm",
                **self.voice, **({"controls": controls} if controls else {})}

    def _stream(self, text, controls):
        with _post("/v2/generate", self._body(text, controls, True)) as r:
            rest = b""
            while chunk := r.read1(16384):
                chunk = rest + chunk
                n = len(chunk) // 4 * 4
                rest = chunk[n:]
                if n:
                    yield np.frombuffer(chunk[:n], "<f4").copy()

    def stream(self, text, style="neutral"):
        yield from self._stream(text, STYLES[style])

    def say(self, text, style="neutral"):
        return np.concatenate(list(self._stream(text, STYLES[style])))

