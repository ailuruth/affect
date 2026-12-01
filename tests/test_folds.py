"""AFFECT_FOLD (engine/dyads/folds.py): unset, nothing changes; set, the fitted directory moves and every training
interaction touching the held-out fold leaves, in both roles. Run in subprocesses, since the setting is read at import."""
import json
import os
import subprocess
import sys

import pytest

from engine.dyads import loader as Ld

PROBE = """
import json
from engine.boundary import embed as EMB
from engine.learn import fitted as FT
from engine.dyads import fit_lambda as FL
from engine.dyads.calibrate import person_of
from engine.dyads.folds import fold_of
p, planned = FL.train_paths()
by = {}
for q in p:
    by.setdefault(q.stem.rsplit("_P", 1)[0], set()).add(person_of(q.stem))
print(json.dumps({"dir": str(EMB.FITTED_DIR), "fitted": str(FT.FITTED), "proj": str(EMB.PROJECTION),
                  "n": len(p), "planned": planned,
                  "folds_seen": sorted({fold_of(x) for s in by.values() for x in s})}))
"""


def probe(fold=None) -> dict:
    env = {k: v for k, v in os.environ.items() if k != "AFFECT_FOLD"}
    if fold is not None:
        env["AFFECT_FOLD"] = str(fold)
    out = subprocess.run([sys.executable, "-c", PROBE], capture_output=True, text=True, env=env, check=True)
    return json.loads(out.stdout.strip().splitlines()[-1])


@pytest.mark.skipif(not (Ld.ROOT / "reduced").exists(), reason="no reduced Seamless data on this machine")
def test_unset_is_unchanged_and_a_fold_excludes_its_people():
    base, f2 = probe(), probe(2)
    assert base["dir"].endswith("/fitted") and base["fitted"] == base["dir"] and "/fitted/" in base["proj"]
    assert f2["dir"].endswith("/fitted_fold2") and f2["fitted"] == f2["dir"] and "/fitted_fold2/" in f2["proj"]
    assert 2 not in f2["folds_seen"] and set(base["folds_seen"]) == {0, 1, 2, 3, 4}
    assert 0.5 * base["n"] < f2["n"] < base["n"] and f2["planned"] < base["planned"]
