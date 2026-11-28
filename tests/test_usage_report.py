"""Q37 U0 (D106): a weekly usage report for the operator only. The store appends one line per closed session to
reports/usage.jsonl; nothing in engine/ reads it, so his time can never become an input, a weight or a target."""
import ast
from pathlib import Path

from engine.memory import store as S

ROOT = Path(__file__).resolve().parents[1]


def test_no_engine_module_reads_the_usage_report():
    for py in (ROOT / "engine").rglob("*.py"):
        src = py.read_text(encoding="utf-8")
        tree = ast.parse(src)
        names = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)} | \
                {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)}
        strings = {n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)}
        if py.name == "store.py":
            continue                                   # the only writer
        assert "usage.jsonl" not in strings and "USAGE_FILE" not in names, py
        assert "usage_report" not in src.replace("usage_report\"", ""), py
    store_src = (ROOT / "engine" / "memory" / "store.py").read_text(encoding="utf-8")
    assert store_src.count("USAGE_FILE") >= 2 and "def _write_usage" in store_src
    tree = ast.parse(store_src)
    readers = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name != "_write_usage"
               and "USAGE_FILE" in ast.unparse(n) and n.name != "check_a12"]
    assert readers == [], [n.name for n in readers]


def test_close_appends_one_line_and_a12_accepts_it(tmp_path):
    from synth_store import answered, write_session
    st = S.Store(tmp_path / "st", answered())
    write_session(st, "s0", t0=0.0, seconds=60.0, seed=0)
    path = tmp_path / "st" / "reports" / "usage.jsonl"
    lines = path.read_text().splitlines()
    assert len(lines) == 1 and '"minutes": 1.0' in lines[0]
    assert S.check_a12(tmp_path / "st") == []
    import sys
    sys.path.insert(0, str(ROOT / "tools"))
    import usage_report
    assert usage_report.weekly(path) == [("1970-W01", 1, 1.0)]
