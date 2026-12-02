"""Her voice in a window (research/voice/decisions.md V1): a drop-in for integration/ailurini/serve.py's Voice, with
Ming-3.0 streamed sentence by sentence and the mouth moving to each sentence.

Interface, the same as serve.py's Voice:
- StreamingVoice(hub, speech): hub is engine.boundary.server.RenderHub, speech is its SpeechHub.
- await voice.say(text): speaks Claude's reply, tags as written. It returns once the last sentence has finished
  playing or was hushed.
- voice.hush(): cuts the current reply short, the sentence playing and every one still to come.

How sentences reach the page:
- Each sentence goes as its own reply id (engine/output/speech_out.py SpeechOut.say).
- web/speech.js starts a new reply at max(its clock, now), so a sentence that is late becomes a short pause, never
  overlap. Sending a reply's chunks over time under one id would schedule a late sentence in the past.
- Each sentence's playback report makes its own OwnHeard.
- The mouth follows each sentence from the page's own start report for it.

Voice used:
- Ming loads on the first reply, as Kokoro did, so the window costs no voice memory until she speaks.
- If the Ming worker cannot start, Kokoro speaks instead (engine/output/tts.py Speech, one reply as before), and
  the reason goes to stderr.
"""
from __future__ import annotations

import asyncio
import sys
import time

import numpy as np

from engine.config.channels import TABLE


class StreamingVoice:
    def __init__(self, hub, speech):
        from engine.output.speech_out import SpeechOut
        self.hub = hub
        self.out = SpeechOut(speech.send)
        speech.on_report = self.out.report
        self.tts = None
        self.engine = None
        self.rids = []
        self.gen = 0
        self.rest = np.zeros(len(TABLE.codes))

    async def _load(self) -> None:
        if self.tts is not None:
            return
        try:
            from engine.voice.ming import MingSpeech
            self.tts, self.engine = await asyncio.to_thread(MingSpeech), "ming"
        except Exception as e:                      # her voice falls back; the window keeps working
            print(f"her voice: Ming unavailable ({type(e).__name__}: {e}); Kokoro speaks instead", file=sys.stderr)
            from engine.output.tts import Speech
            self.tts, self.engine = await asyncio.to_thread(Speech), "kokoro"

    def _sentences(self, text: str):
        if self.engine == "ming":
            yield from self.tts.stream(text)
        else:
            yield self.tts.speak(text)

    async def say(self, text: str) -> None:
        from engine.output.lipsync import mouth as mouth_track
        await self._load()
        self.hush()
        gen = self.gen
        it = self._sentences(text)
        queue = asyncio.Queue()
        mouth = asyncio.create_task(self._mouth(queue))
        try:
            while gen == self.gen:
                s = await asyncio.to_thread(next, it, None)
                if s is None or gen != self.gen:
                    break
                if len(s["audio"]):
                    # the learned mouth on the sentence's own audio, blended with the viseme track when phonemes
                    # exist (D181 step 3, engine/output/lipsync.py; AFFECT_MOUTH = viseme | blend | learned)
                    m = await asyncio.to_thread(mouth_track, s.get("phones") or [], s["audio"], s["fs"])
                    if gen != self.gen:
                        break
                    rid = self.out.say(s)
                    self.rids.append(rid)
                    await queue.put((rid, m))
        finally:
            await queue.put(None)
            await mouth
            await asyncio.to_thread(it.close)

    async def _mouth(self, queue: asyncio.Queue) -> None:
        from engine.output.rig import render_frame
        from engine.output.visemes import FPS
        while (item := await queue.get()) is not None:
            rid, mouth = item
            deadline = time.monotonic() + len(mouth) / FPS + 10.0
            while rid in self.out.pending and time.monotonic() < deadline:
                pos = self.out.position(rid)            # seconds into her audio, pauses taken out (D181)
                v = None
                if pos is not None:
                    k = int(pos * FPS)
                    v = mouth[k] if 0 <= k < len(mouth) else None
                self.hub.push(render_frame(self.rest, time.time(), viseme=v))
                await asyncio.sleep(1 / FPS)

    def hush(self) -> None:
        self.gen += 1
        for rid in self.rids:
            if rid in self.out.pending:
                self.out.stop(rid)
        self.rids = []
