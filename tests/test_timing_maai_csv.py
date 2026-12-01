"""training/timing_maai/build_csv: pairing, cleaning, filters and windows (adopt-maai-timing.md §4), with a copy of
MaAI train/utils.get_vad_list_subset at 22d585a4 (the job imports the original)."""
import json

from training.timing_maai import build_csv as B


def subset(vad_list, start_time, end_time):          # MaAI train/utils.py @ 22d585a4, verbatim logic
    duration = end_time - start_time
    out = [[], []]
    for ch, vv in enumerate(vad_list):
        for s, e in vv:
            if e < start_time:
                continue
            if s > end_time:
                break
            rs, re_ = round(s - start_time, 2), round(e - start_time, 2)
            if start_time <= s and e <= end_time:
                out[ch].append([rs, re_])
            elif s <= start_time and e < end_time:
                out[ch].append([0, re_])
            elif s <= start_time and e >= end_time:
                out[ch].append([0, duration])
            elif s < end_time and e >= end_time:
                out[ch].append([rs, duration])
    return out


def test_pairs():
    r = lambda f, side="train": {"file_id": f, "label": "naturalistic", "split": "train", "side": side}
    kept, dropped = B.pairs_by_interaction([
        r("V00_S0001_I00000001_P0002"), r("V00_S0001_I00000001_P0001A"),          # letter suffix kept
        r("V00_S0001_I00000002_P0003"),                                           # singleton
        r("V00_S0001_I00000003_P0004"), r("V00_S0001_I00000003_P0005", "val"),    # sides differ
    ])
    assert kept == [("naturalistic", "train", "train", "V00_S0001_I00000001", "V00_S0001_I00000001_P0001A",
                     "V00_S0001_I00000001_P0002")]
    assert sorted(w for _, w in dropped) == ["1 files", "sides differ"]


def test_clean_and_filters():
    assert B.clean_segments([(5, 7), (-1, 2), (6, 9), (3, 3), (99, 120)], 100) == [[0.0, 2.0], [5.0, 9.0], [99.0, 100.0]]
    assert B.pair_problem([[[0, 30]], [[1, 2]]], 60).startswith("under")
    assert B.pair_problem([[[0, 30]], []], 60) == "no speech on ch1"
    assert B.pair_problem([[[0, 15]], [[0, 15]]], 21.9) == "shorter than 22 s"
    assert B.pair_problem([[[0, 15]], [[20, 35]]], 60) is None


def test_windows_and_rows():
    assert B.windows(21.9) == [] and B.windows(22.0) == [0.0] and B.windows(61.9) == [0.0, 20.0] and B.windows(62) == [0.0, 20.0, 40.0]
    vad = [[[1.0, 4.0], [19.0, 25.0]], [[4.5, 18.5], [30.0, 41.5]]]
    rows = B.rows_for_pair("/d/x.wav", vad, 62.0, "V00_S1_I1", "seamless_naturalistic", subset)
    assert [r["start"] for r in rows] == [0.0, 20.0, 40.0] and rows[1]["end"] == 40.0
    v1 = json.loads(rows[1]["vad_list"])                  # 20-42 s, relative
    assert v1 == [[[0, 5.0]], [[10.0, 21.5]]]
    assert all(list(r) == list(B.HEADER) for r in rows)
