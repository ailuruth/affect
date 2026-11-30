from eval import m3_data_check as M


def test_summary_counts_and_shortfall():
    s = M.summary({"a": 2.5, "b": 1.2, "c": 0.4}, planned_people=4)
    assert s["people_ge_2h"] == 1 and s["people_ge_1h"] == 2 and s["test_people_with_files"] == 3
    assert not s["meets_50_people_2h"] and s["valid_hours_total"] == 4.1
