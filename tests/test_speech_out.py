"""Speech to the page: chunk framing round-trips; OwnHeard is made from the page's playback report, with word times
shifted to the reported start and truncated when the reply was cut short."""
import json

import numpy as np

from engine.output import speech_out as S


def _reply():
    audio = np.sin(np.linspace(0, 300, 24000)).astype(np.float32) * 0.5           # 1 s
    return {"audio": audio, "fs": 24000, "words": [("hello", 0.3), ("there", 0.6), ("friend", 0.95)],
            "templates": ["statement"]}


def test_chunks_round_trip():
    msgs = S.chunks(7, _reply()["audio"])
    parsed = [S.parse_chunk(m) for m in msgs]
    assert len(msgs) == 10 and all(p[0] == 7 for p in parsed)
    assert [p[2] for p in parsed] == [False] * 9 + [True]
    pcm = np.concatenate([p[3] for p in parsed]) / 32767.0
    assert np.abs(pcm - _reply()["audio"]).max() < 1e-4


def test_own_heard_from_the_playback_report_and_cut_short():
    sent, clock = [], iter([10.0, 20.0]).__next__
    so = S.SpeechOut(sent.append, clock=clock)
    a = so.say(_reply())
    assert so.report({"id": a, "event": "end", "played_s": 1.0}) is None          # no start yet: nothing heard
    so.report({"id": a, "event": "start", "lag_ms": 120.0})
    oh = so.report({"id": a, "event": "end", "played_s": 1.0})
    assert oh.words == ("hello", "there", "friend") and not oh.interrupted
    assert abs(oh.t_start - 10.12) < 1e-9 and abs(oh.t_word_end[-1] - 11.07) < 1e-9
    b = so.say(_reply())
    so.stop(b)
    assert json.loads(sent[-1]) == {"stop": b}
    so.report({"id": b, "event": "start", "lag_ms": 0.0})
    oh2 = so.report({"id": b, "event": "end", "played_s": 0.7})
    assert oh2.words == ("hello", "there") and oh2.interrupted
