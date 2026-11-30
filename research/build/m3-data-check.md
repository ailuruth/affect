# M3 data check (spec §3.1), 2026-11-30T13:09:49Z

Counts only (no data): test-split people of splits_v3 on this Mac and their valid FAUValue hours.

- test_people_planned: 50
- test_people_with_files: 50
- people_ge_2h: 6
- people_ge_1h: 10
- valid_hours_total: 51.1
- valid_hours_median: 0.77
- meets_50_people_2h: False
- test_files: 970

**Shortfall:** 6 test people have ≥ 2 h, not 50. As the spec fixes, F22 uses all 10 test people with ≥ 1 h, and its power is lower than planned.
