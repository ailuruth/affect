import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT, ROOT / "tests"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))


_STATUS = {"code": 0}


def pytest_sessionfinish(session, exitstatus):
    _STATUS["code"] = int(exitstatus)


def pytest_unconfigure(config):
    """sentencepiece (Kyutai's tokenizer) and Kokoro's text pipeline in one process fault in sentencepiece's
    absl::Flag destructor during exit(), after every test has run (SIGBUS, crash reports of 2026-11-30): the suite
    passed but make ci read -10. With sentencepiece loaded, leave without running native static destructors, keeping
    pytest's own exit status. A live process that loads both needs the same exit."""
    if "sentencepiece" in sys.modules:
        import os
        sys.stdout.flush()
        sys.stderr.flush()
        os._exit(_STATUS["code"])
