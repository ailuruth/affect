"""engine/boundary/bargein.BargeInGate: the copied rules, on hand-made streams of detector frames and words."""
from engine.boundary.bargein import BargeInGate


def frames(g, t0, t1, p_floor=0.1, p_bc=0.1):
    out, t = [], t0
    while t < t1:
        out += g.on_detector(round(t, 3), p_floor, p_bc)
        t += 0.02
    return out


def test_warmup_and_no_reply():
    g = BargeInGate(0.0)
    g.started(1, 1.0, 5.0)
    assert frames(g, 1.0, 2.9, p_floor=0.9) == []               # within the 3-s warm-up
    assert g.on_word("wait", 2.5) == []
    assert g.on_word("hello", 7.0) == []                        # she is not speaking


def test_pause_then_word_stops():
    g = BargeInGate(0.0)
    g.started(1, 10.0, 5.0)
    a = frames(g, 11.0, 11.1, p_floor=0.8)
    assert [x[0] for x in a] == ["pause"]
    assert g.on_word("wait", 11.4) == [("stop", 1, 11.4)]
    assert g.on_word("again", 11.6) == []                       # already stopped


def test_pause_resumes_without_a_word():
    g = BargeInGate(0.0)
    g.started(1, 10.0, 8.0)
    frames(g, 11.0, 11.04, p_floor=0.8)
    acts = frames(g, 11.04, 13.2)
    assert ("resume", 1) in [(k, r) for k, r, _ in acts]
    assert [k for k, _, _ in g.log] == ["pause", "resume"]


def test_word_alone_stops_and_backchannel_does_not():
    g = BargeInGate(0.0)
    g.started(1, 10.0, 8.0)
    frames(g, 11.0, 11.5, p_bc=0.85)                             # the detector reads a backchannel
    assert g.on_word("mm-hmm", 11.45) == []
    frames(g, 11.5, 12.5)
    assert g.on_word("actually", 12.4) == [("stop", 1, 12.4)]   # a word without the first signal still stops her


def test_speech_out_shifts_words_by_pauses():
    """A pause inside a reply moves the words after it by the paused time; earlier words stay."""
    import numpy as np
    from engine.output.speech_out import SpeechOut
    sent = []
    out = SpeechOut(sent.append, clock=lambda: 100.0)
    rid = out.say({"audio": np.zeros(24000 * 3), "fs": 24000, "words": [("one", 0.5), ("two", 1.5), ("three", 2.5)]})
    out.pause()
    assert sent[-1] == '{"pause": true}'
    out.report({"id": rid, "event": "start", "lag_ms": 0})
    out.report({"id": rid, "event": "resumed", "at_s": 1.0, "paused_ms": 800})
    oh = out.report({"id": rid, "event": "end", "played_s": 3.0})
    assert [round(t, 3) for t in oh.t_word_end] == [100.5, 102.3, 103.3]
    assert not oh.interrupted


def test_position_takes_pauses_out():
    import numpy as np
    from engine.output.speech_out import SpeechOut
    now = [100.0]
    out = SpeechOut(lambda m: None, clock=lambda: now[0])
    rid = out.say({"audio": np.zeros(24000 * 4), "fs": 24000, "words": [("a", 1.0)]})
    assert out.position(rid) is None
    out.report({"id": rid, "event": "start", "lag_ms": 0})
    now[0] = 101.0
    assert abs(out.position(rid) - 1.0) < 1e-9
    out.pause()
    now[0] = 102.5
    assert abs(out.position(rid) - 1.0) < 1e-9                    # frozen while paused
    out.resume()
    now[0] = 103.0
    assert abs(out.position(rid) - 1.5) < 1e-9
