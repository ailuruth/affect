# Result: f22-diagnosis (engine diagnosis for D162; not a falsifier, not scored)

**Run:** 2026-11-30T16:44Z–17:41Z (57 min, 0.3 GB) by tools/f22_diag_handoff.py.
- F22.seamless.v1 stays the record.
- No threshold, ceiling or governor constant was changed.
- Aggregates only; the per-frame file stays on this Mac (research/data/).

## Set-up, as the hand-off asks

- **Channel:** LD (c_k = 0.05), the sealed run's worst.
- **Net:** scaled_rev2_with_floor (the sealed net).
- **Inputs:** the sealed run's: splits_v3 test people with ≥ 1 h (10 eligible; only 6 have ≥ 2 h), sessions joined in file order, gain-1 copy at 12 delays (10–300 s), injected after assembly.
- **Picking the two people:** the copy-only pass of the sealed net over all 10. Its worst / c_k values were 0.34, 0.44, 0.50, 0.54, 0.57, 0.74, 0.80, 0.92, 1.05 and **4.63**.
  - **worst:** the 4.63 person, 1.62 h;
  - **median:** the person nearest the median, 0.74, 2.08 h.

  The pick uses the copy alone, without the counted routes. The readouts below include them, as sealed.
- **Logged per copy column:**
  - the governor's first latch (gov.first);
  - its gain a over time;
  - latched_key at the end, with n_eff, β̂ and se;
  - the ledger's hits on the column;
  - the worst slope per window and delay.

## Readouts (worst / c_k over lags 0–300 s; the range over the 12 delays)

| Readout | worst person (1.62 h) | median person (2.08 h) |
|---|---|---|
| **sealed net** | **4.65** (2-s 0.45–0.49, 10-s 1.39–1.45, **1-min 4.50–4.64**) | 0.73 |
| **(1) ledger only** (no governor) | **4.69** (1-min 4.49–4.69) | 1.99 |
| **governor first latch** | **3,307–3,598 s** (55–60 min into the session) | 397–980 s |
| gain a after the latch (min = end) | 0.020–0.025 | 0.019–0.023 |
| share of frames with a < 1 | 0.61–0.64 | 0.90–0.96 |
| binding key at the end | all 12 latched; β̂ 0.80–1.28; n_eff 7.7–24.6 (one delay 1.5) | all 12 latched; β̂ 0.21–0.25; n_eff 23–26 |
| **(2) worst from the first latch onward** | **0.00** at every delay | 0.46–0.66 |
| **(2) counted routes alone** | **0.19** | 0.17 |
| ledger hits on the copy columns | 0.62–0.65 | 0.05–0.28 |
| **(3) held invalid frames, join jumps removed** | **9.85**; latch at the same times; n_eff **2.4–9.4** (lower); after the latch 0.00 | 1.77; latch 326–686 s; after the latch 0.00–0.13 |

## Exactly where it fails

1. **The governor latches late on the worst person.** Its first latch on every copy column comes 55–60 minutes into a 97-minute session. **Before that, nothing but the ledger acts:**
   - with the governor removed, the result is the same (4.69 against 4.65);
   - the excess sits in the 1-min window (about 4.6 c_k), with 10-s about 1.4 and 2-s about 0.47.
2. **Once latched, the governor attenuates fully.** The gain falls to a ≈ 0.02, and the copy's slope from the first latch onward is **0.00** at every delay, on both people.
3. **(3) does not raise n_eff.** Holding invalid frames at their last value and removing the level jumps at the joins:
   - lowers n_eff (about 3 against about 9 on the worst person);
   - leaves the latch times unchanged;
   - makes the pre-latch leak larger (9.85).

   The clip-and-join artefacts are not what keeps the evidence low.
4. **The counted routes alone sit at 0.17–0.19 c_k**, well under c. The specification is not stricter than the net's own routes.
5. **The median person passes with the governor** (0.73) and fails without it (1.99). The governor is doing the work there, latching within 7–16 min.

## Against the hand-off's decision table

| Row | Holds? |
|---|---|
| "never latched, or latched late, **and** (3) raises n_eff" | **Half.** It latched late, but (3) lowers n_eff rather than raising it |
| "latched early, output stays above c" (actuator failure) | **No.** After the latch the output is 0 |
| "counted routes alone already near c" (spec stricter than the net) | **No.** 0.17–0.19 c |

**Closest reading:** an estimator that takes too long to gather evidence on some real people, with the ledger's proportional leak uncovered until it does. The test-realism change of (3) does not shorten that wait. Why this person's evidence comes so late (for example a long stretch with little LD variation, or invalid face frames early in the session) is not measured here. A per-minute trace of n_eff and of the person's LD variance would show it; that is the next diagnostic, if wanted.
