"""tools/kyutai_seamless_lag.py's word matching: monotonic, matched tokens only."""
from tools.kyutai_seamless_lag import lags


def test_lags_match_monotonically_and_skip_unmatched_words():
    ref = [("hello", 1.0), ("there", 1.4), ("my", 2.0), ("friend", 2.5)]
    hyp = [("hello", 1.3), ("their", 1.9), ("my", 2.4), ("friend", 2.9), ("extra", 3.0)]
    assert [round(float(v), 2) for v in lags(ref, hyp)] == [0.3, 0.4, 0.4]
