from tools import mechanism_vad_units as M


def test_onset_moves_to_a_covering_or_near_vad_start():
    assert M.onset(10.0, [(9.8, 11.0)]) == 9.8          # covers the word start
    assert M.onset(10.0, [(9.0, 9.7)]) == 9.0           # ends 0.3 s before: within the margin
    assert M.onset(10.0, [(5.0, 6.0)]) == 10.0          # far before: no move
    assert M.onset(10.0, [(10.2, 11.0)]) == 10.0        # starts after the word: no move


def test_busy_and_turns():
    assert M.busy([(1.0, 2.0)], 1.5, 3.0) and not M.busy([(1.0, 2.0)], 2.0, 3.0)
    tt = M.turns([[(0.0, 0.5, "a"), (3.0, 3.5, "c")], [(1.0, 1.5, "b")]])
    assert [t[:2] for t in tt[0]] == [(0.0, 0.5), (3.0, 3.5)] and tt[1][0][4] == 1


def test_listening_only_widens_by_margin():
    assert abs(M.listening_only(0.0, 5.0, [(2.0, 3.0)]) - 3.0) < 0.15
