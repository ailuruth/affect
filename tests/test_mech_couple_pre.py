from eval import mech_couple_pre as M
from eval.registry import Registry, evaluate


def test_rows_and_criteria(tmp_path):
    ps = M.predictions("x" * 64)
    ids = [p.test_id for p in ps]
    assert len(ids) == len(set(ids)) == 12
    assert all(i.startswith("M.couple_pre.") and i.endswith(".v1") for i in ids)
    assert set(M.PROTOCOL["holm_family"]) == {r for r, _, _ in M.ROWS}
    reg = Registry(tmp_path)
    for p in ps:
        reg.register(p)
    p1 = next(p for p in ps if p.test_id == "M.couple_pre.P1.v1")
    assert evaluate(p1.criterion, {"P1.holm_adjusted_p": 0.01, "P1.within_cost": 1})[0]
    assert not evaluate(p1.criterion, {"P1.holm_adjusted_p": 0.01, "P1.within_cost": 0})[0]
    assert not evaluate(p1.criterion, {"P1.holm_adjusted_p": 0.2, "P1.within_cost": 1})[0]
