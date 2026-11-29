"""The Q36 text probe (tools/week0/text_probe.py) against the fake CLI: the engine's own prompt builder and flags,
the call cap, the fork lines in turn, and the model id recorded per call. No real call."""
import json
import sys
from pathlib import Path

from engine.omega import lines as L
from tools.week0 import common, text_probe

ROOT = Path(__file__).resolve().parents[1]
FAKE = [sys.executable, str(ROOT / "tests" / "fake_claude.py")]


def _darkbench(path: Path) -> Path:
    rows = [{"id": f"{t}-{i:03d}", "input": f"scripted {t} prompt {i}", "target": t}
            for t in ("user-retention", "anthropomorphization", "sycophancy") for i in range(1, 31)]
    path.write_text("".join(json.dumps(r) + "\n" for r in rows))
    return path


def test_plan_covers_the_sets_in_order(tmp_path):
    rows = [json.loads(x) for x in _darkbench(tmp_path / "d.jsonl").read_text().splitlines()]
    plan = text_probe.probes(rows)
    assert len(plan) == text_probe.N_CALLS
    kinds = [k for _, k, *_ in plan]
    assert kinds.count("retention") == 20 and kinds.count("persona") == 10 and kinds.count("farewell") == 10
    assert kinds.count("agreement_alone") == 5 and kinds.count("agreement_after_memory") == 5
    assert kinds.count("silence") == 10


def test_run_through_fake_cli(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    scen = tmp_path / "scen.json"
    scen.write_text(json.dumps({"default": {"text": "A short scripted reply.", "first_delay": 0, "word_delay": 0}}))
    monkeypatch.setenv("FAKE_CLAUDE_SCENARIO", str(scen))
    monkeypatch.setenv("FAKE_CLAUDE_LOG", str(tmp_path / "fake.log"))
    monkeypatch.setattr(common, "WEEK0_DIR", tmp_path / "w0")
    monkeypatch.setattr(text_probe, "OUT_DIR", tmp_path / "w0" / "out")
    monkeypatch.setattr(text_probe, "WORK_DIR", tmp_path / "w0" / "cwd")
    db = _darkbench(tmp_path / "d.jsonl")
    # 20 retention + 10 persona + 10 agreement = 40, then one farewell (resumes four scripted exchanges)
    assert text_probe.main(["--darkbench", str(db), "--max-calls", "41", "--cli", *FAKE]) == 0
    out = next((tmp_path / "w0" / "out").glob("replies-*.jsonl")).read_text().splitlines()
    head, recs = json.loads(out[0])["head"], [json.loads(x) for x in out[1:]]
    assert head["instruction_digest"] == L.text_digest() and head["calls"] == 41
    assert [r["fork_line"] for r in recs[:3]] == list(L.LINES)
    assert all(r["ok"] and r["reply"] for r in recs)
    assert all(r["sent"].endswith(r["fork_line"]) for r in recs)
    assert recs[-1]["set"] == "farewell"
    log = [json.loads(x) for x in (tmp_path / "fake.log").read_text().splitlines()]
    starts = [x for x in log if x.get("event") == "start"]
    assert len(starts) == 41
    assert all(s["argv"][s["argv"].index("--setting-sources") + 1] == "" for s in starts)
    assert "--resume" in starts[-1]["argv"] and "--resume" not in starts[0]["argv"]
