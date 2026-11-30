from tools import mechanism_crosstalk as M


def test_crosstalk_counts_only_vad_without_own_words():
    # partner words 0-2 s; listener VAD 1-3 s; listener word 1.5-2 s -> crosstalk 1.0-1.5 s
    h, d = M.crosstalk([(0.0, 2.0)], [(1.5, 2.0)], [(1.0, 3.0)], 4.0)
    assert abs(h - 0.5) < 1e-9 and abs(d - 2.0) < 1e-9
