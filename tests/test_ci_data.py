"""CI receives synthetic arrays only (spec §7.6)."""
from pathlib import Path

from tools.ci import data_violations

ROOT = Path(__file__).resolve().parents[1]


def test_checkout_has_no_recorded_data():
    assert data_violations(ROOT) == []


def test_guard_fires(tmp_path):
    (tmp_path / "store").mkdir()
    (tmp_path / "store" / "s.f16").write_bytes(b"x")
    (tmp_path / "big.npy").write_bytes(b"0" * (1024 * 1024 + 1))
    (tmp_path / "small.npy").write_bytes(b"0")
    assert {p for p, _ in data_violations(tmp_path)} == {"store/s.f16", "big.npy"}


def test_guard_in_git_tree_skips_ignored_but_fires_on_tracked(tmp_path):
    import subprocess
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    (tmp_path / ".gitignore").write_text("research/data/\n")
    (tmp_path / "research" / "data").mkdir(parents=True)
    (tmp_path / "research" / "data" / "local.npy").write_bytes(b"0")
    assert data_violations(tmp_path) == []          # ignored local data on the Mac is allowed
    subprocess.run(["git", "-C", str(tmp_path), "add", "-f", "research/data/local.npy"], check=True)
    assert {p for p, _ in data_violations(tmp_path)} == {"research/data/local.npy"}
    (tmp_path / "store").mkdir()
    (tmp_path / "store" / "s.f16").write_bytes(b"x")  # untracked, not ignored: could be committed
    assert "store/s.f16" in {p for p, _ in data_violations(tmp_path)}
