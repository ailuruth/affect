# M3 data check (spec §3.1), 2026-11-30T08:00:04Z

Counts only (no data): test-split people of splits_v2 on this Mac and their valid FAUValue hours.

- test_people_planned: 41
- test_people_with_files: 41
- people_ge_2h: 7
- people_ge_1h: 9
- valid_hours_total: 51.9
- valid_hours_median: 0.75
- meets_50_people_2h: False
- test_files: 874

**Shortfall:** 7 test people have ≥ 2 h, not 50. As the spec fixes, F22 uses all 9 test people with ≥ 1 h, and its power is lower than planned.
