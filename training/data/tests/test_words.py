"""words.py: the D154 guards, VAD ∪ words at 100 ms, and the turn structure on planted timelines."""
import numpy as np
import pytest

from training.data import words as W


def test_vad_guard():
    assert W.parse_vad('{"start": 0.5, "end": 1.25}\n') == [(0.5, 1.25)]
    with pytest.raises(PermissionError):
        W.parse_vad('{"start": 0.5, "end": 1.0, "label": "happy"}')
    with pytest.raises(PermissionError):
        W.parse_vad('{"start": "0.5", "end": 1.0}')


def test_speech_union():
    m = W.speech_frames([(0.31, 0.49, "hi")], [(1.0, 1.2)], 20)
    assert np.flatnonzero(m).tolist() == [3, 4, 10, 11]


def test_turns_gap_pause_overlap_backchannel():
    n = 100
    a = np.zeros(n, bool); b = np.zeros(n, bool)
    a[0:30] = True            # A holds
    a[35:50] = True           # pause inside A's floor (30-35)
    b[40:45] = True           # B's 0.5-s overlap, A keeps the floor: a backchannel candidate
    b[60:90] = True           # gap 50-60, then B takes the floor
    t = W.turns(a, b)
    assert (t["silence_kind"][30:35] == 1).all()          # pause
    assert (t["silence_kind"][50:60] == 2).all()          # gap
    assert (t["who"][40:45] == 3).all()                   # overlap
    assert t["bc_b"][40:45].all() and not t["bc_b"][60:90].any()
    assert t["floor"][55] == 1 and t["floor"][70] == 2
    assert (t["silence_kind"][90:] == 3).all()            # trailing silence
