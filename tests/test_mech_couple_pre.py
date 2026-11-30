from eval import mech_couple_pre as M
from eval.registry import Registry, evaluate


def test_rows_and_criteria(tmp_path):
    ps = M.predictions("x" * 64)
    ids = [p.test_id for p in ps]
    assert len(ids) == len(set(ids)) == 12
    assert all(i.startswith("M.couple_pre.") and i.endswith(f".{M.VERSION}") for i in ids)
    fam = M.PROTOCOL["holm_families"]
    assert set(fam["stage1"]) | set(fam["stage2"]) == {r for r, _, _ in M.ROWS}
    assert not set(fam["stage1"]) & set(fam["stage2"])
    reg = Registry(tmp_path)
    for p in ps:
        reg.register(p)
    p1 = next(p for p in ps if p.test_id == f"M.couple_pre.P1.{M.VERSION}")
    assert evaluate(p1.criterion, {"P1.holm_adjusted_p": 0.01, "P1.within_cost": 1})[0]
    assert not evaluate(p1.criterion, {"P1.holm_adjusted_p": 0.01, "P1.within_cost": 0})[0]
    assert not evaluate(p1.criterion, {"P1.holm_adjusted_p": 0.2, "P1.within_cost": 1})[0]
