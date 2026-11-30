import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("tm", Path(__file__).resolve().parents[1] / "tools" / "timing_measure.py")
tm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tm)


def test_synthetic_turns_and_summary():
    x1, x2 = tm.synthetic(30.0)
    assert len(x1) == len(x2) == 30 * tm.SR
    both = (abs(x1) > 0.03) & (abs(x2) > 0.03)
    assert both.mean() < 0.01 and (abs(x1) > 0.03).mean() > 0.2 and (abs(x2) > 0.03).mean() > 0.2
    s = tm.summary([0.01] * 10, 0.1)
    assert s["rtf"] == 0.1 and s["frames"] == 10
