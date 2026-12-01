"""One command for every yardstick in research/eval/benchmarks/.

    python3 research/eval/bench/bench.py list
    python3 research/eval/bench/bench.py <benchmark> setup        # pinned clone + its own environment
    python3 research/eval/bench/bench.py <benchmark> selfcheck    # published code reproduces a published number
    python3 research/eval/bench/bench.py <benchmark> score --system DIR   # score a system's outputs, as published

Each benchmark is a module in this folder with NAME, AREA, DOC (the catalogue entry), RUNS_ON, and functions
setup(), selfcheck() and score(system_dir). A step that needs something only the operator can provide raises
common.Blocked, which is printed with the question in research/eval/questions.md and exits with status 3.
"""
from __future__ import annotations

import argparse
import importlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common  # noqa: E402

MODULES = ("vap_eval", "fdb", "l2l", "react", "seamless_eval", "emotion_eval", "cl_metrics", "live")


def load(name: str):
    return importlib.import_module(name)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("benchmark", help="'list' or a benchmark name")
    p.add_argument("action", nargs="?", choices=("setup", "selfcheck", "score", "info"), default="info")
    p.add_argument("--system", type=Path, help="directory of the system's outputs, in the format the entry names")
    a, rest = p.parse_known_args(argv)
    if a.benchmark == "list":
        for m in MODULES:
            mod = load(m)
            print(f"{mod.NAME:16s} {mod.AREA:12s} runs on: {mod.RUNS_ON:28s} {mod.DOC}")
        return 0
    if a.benchmark not in MODULES:
        p.error(f"unknown benchmark {a.benchmark!r}; one of: {', '.join(MODULES)}")
    mod = load(a.benchmark)
    try:
        if a.action == "info":
            print(mod.__doc__)
            return 0
        if a.action == "setup":
            mod.setup()
        elif a.action == "selfcheck":
            mod.selfcheck()
        else:
            if a.system is None:
                p.error("score needs --system DIR")
            mod.score(a.system.resolve(), *rest)
    except common.Blocked as b:
        print(f"BLOCKED: {b}", file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
