# Why F22 fired on recorded partners, and what to do (analysis for D162, 2026-12-01)

D162 routed this design question to the search session. This file is the search session's analysis: an independent reader went through the code and design documents, and the search session drew the recommendations. No data was read; the Seamless data is on the Mac only. The source files are cited by path:
- eval/f22_delayed_copy.py and eval/f22_recorded.py;
- engine/shadow/governor.py and engine/shadow/ledger.py;
- eval/recorded.py;
- engine/dyads/recording.py and engine/dyads/calibrate.py;
- tests/test_ledger_injected.py and tests/synth.py;
- research/foundations/design-scaled-safety-net.md;
- the F22 result JSON.

## 1. What the scored run does and does not show

**"0.0 %" is F22's second clause only.** It counts frames changed in the separate counted-routes column (`O[:, n]`).
- `ledger_only` computes `governor_final_a`, but `run_people` drops it.
- No first-latch time, binding key or ledger hits on the copy columns are recorded.
- **So the run cannot say whether the governor acted on the copy.**
- The pending `--diagnose` rerun saves only worst slopes, so it cannot tell an estimator failure from an actuator failure either.

**The leftover slope in absolute units is about the same on every channel:** about 0.20–0.37, the result × c_k.

| Channel | c_k | Result | Leftover slope |
|---|---|---|---|
| LP | 0.35 | 0.89 c | 0.31 |
| CR | 0.25 | 1.09 c | 0.27 |
| BI | 0.20 | 1.34 c | 0.27 |
| BO | 0.10 | 1.95 c | 0.20 |
| LD | 0.05 | 4.64 c | 0.23 |
| JO | 0.10 | 3.68 c | 0.37 |

- A leak proportional to the copy's own gain (1), and not to c, is the **ledger-alone** leak the design states (design-scaled-safety-net.md §0).
- A latched governor would give about 0.6·c·R, which scales with c.
- LP "passes" only because 0.31 < 0.35.

**Most likely reading:** for the worst person and delay on each channel, **the governor never latched, or latched very late**, and only the ledger's known proportional leak remained. That leak is worse on real signals.

## 2. Why the governor would not latch on real signals

The evidence test (governor.py, about lines 183–191) requires n_eff = Ē²/A₂₂ ≥ n_req, and a Student lower bound above target. Real one-sided action-unit channels defeat this:
- They are calibrated to the person's median and clipped at 0, so about half the frames are 0. Invalid frames also read 0.
- Many short files are joined, with level jumps between them.
- **So the movement energy sits in a few batches.** n_eff is about 2–4, with Student multipliers of about 96 at n = 2 and 9 at n = 4.
- The copy's shape (onset lobe + 60-s low-pass) is not linear in his window means on bursty signals, so the batch residuals and the standard error are large.
- On BO, the σ₀ = 0.01 floor may also bind: its calibration scale is 0.06.

**Ruled out by reading:**
- the governor's starting point (the session mean is used, the easy case);
- per-session budgets;
- the evidence floor E0, which loosens the ledger early;
- the ledger's skip rule, which tests π, not his raw level.

**Why the CI test passes.** Its synthetic partners have slow, stationary, nearly equal-energy mood blocks, so n_eff is large. Its copies are pure delays without counted routes added. It runs at 10 Hz on one clean 1-h session, and reads only from 10 min on.

**Where the fault lies:**
- **Mainly the estimator:** the governor detects too late on real signals.
- **The ledger's actuator:** a known weakness. It clips frame by frame toward 0, and leaks in proportion to the gain.
- **The specification is also stricter than any guarantee the net has:**
  - no key covers a 2-s window at lags of 10–300 s;
  - the metric is an equal-weight whole-session slope;
  - the detection span counts from the session start;
  - the result is the maximum over 10 × 12 × 301 × 6 × 3 cases;
  - the bound itself is "measured, not proved" (§7.3).

## 3. Options and their costs (the reader's table, condensed)

| Option | Cost to natural behaviour (F22's clause 2) |
|---|---|
| a. Faster latch: a lower z or n_req, or a provisional gain | False engagement: 0.1–0.7 % in 1 h and 3.7–5.7 % in 30 min on synthetic partners. One false latch trims r for the rest of the session. Riskiest on LP and CR |
| b. Ledger changes (E0, windows, κ) | Do not fix a leak that grows with the gain. Removing E0 brings back F1's binding |
| c. A different significance statistic (coherence, robust batch weights) | Cannot tell counted routes from uncounted ones; amounts to (a) |
| d. **An always-on projection filter on the uncounted part r − r_L:** at assembly, remove its regression on his lagged 10-s and 60-s means over 0–300 s | No detection span. Zero cost to counted routes if the split at assembly is exact. Needs regularisation over about 150 lag-windows. Its residual must stay ≤ 0.026 c, which is tight |
| e. **A structural guard:** a type and data-flow check that no route from his face to the agent's face exists outside the listed routes (D104 allows data-flow guards) | Zero cost. The net becomes a second line of defence. Routes through learning, or delays beyond 300 s, stay outside it |
| f. F22 v2 (read from the end of detection; pool people; drop the 2-s window beyond 3 s; subtract the counted-routes baseline), sealed before its run | A weaker falsifier, which must be stated as weaker. **The operator's decision** |
| g. Test realism: invalid frames held rather than 0; file joins handled | No cost. It changes what the test measures |

## 4. The search session's recommendation

1. **First, the cheap test that decides between the explanations.** It is handed off as to-test/f22-diagnosis.md, a diagnostic run of the engine, not a new falsifier.
2. **If the governor never latched or latched late, the design direction is (e) + (d), with (g):**
   - **(e) makes uncounted routes impossible by construction.** Every coupling designed in this search already assumes it: the routes are typed P, H, R. The cascade candidates write the face only through the listed routes.
   - **(d) bounds anything that slips past (e)** without waiting for detection.
   - **(g) makes the test measure real faces** rather than clip and join artefacts.
   - **(a) is not recommended.** Its false-latch cost falls on the counted routes for the rest of the session.
3. **(f), a weaker F22, is the operator's call only,** and is not a substitute for (e) and (d).
4. **The given safety layer stays the given safety layer.** This recommendation adds a structural guard and a filter on uncounted routes. It does not redesign the counted routes' ceilings or the ledger. The operator's constraint that the per-expression gain bound is not the place for novelty is kept.

## 5. What the diagnostic run showed (results/f22-diagnosis.md, 2026-11-30T17:41Z)

- **The estimator latches late; the actuator is fine; the specification is not stricter than the net.**
  - On the worst person (LD), the governor's first latch comes 55–60 min into a 97-min session. Before it, only the ledger acts: 4.69 c_k with the governor removed, against 4.65 sealed.
  - Once latched, the governor attenuates fully: gain ≈ 0.02, and the copy's slope after the latch is 0.00 on both people.
  - The counted routes alone sit at 0.17–0.19 c_k.
- **Test realism (held invalid frames, join jumps removed) does not help.** It lowers n_eff and enlarges the pre-latch leak, so the clip-and-join hypothesis of §2 is wrong.
- **The median person passes only because the governor latches within 7–16 min.**

**So the failure is the detection span itself**, on some real people. That is exactly the limit design-scaled-safety-net.md §7.6 names: "no general fix inside a causal net that keeps the false-engagement margin".

**The recommendation of §4 sharpens:**
1. **Option (a), a faster latch,** stays rejected: its false-latch cost falls on the counted routes for the rest of a session.
2. **The fix must not depend on detection:**
   - **(e) a structural guard,** so that uncounted routes cannot exist;
   - **(d) an always-on filter** that removes, from the output's uncounted part, its projection on his lagged window means at every frame from the session's start.
3. **(3)'s test-realism change** stays as a sensitivity only.
4. **Why this person's evidence comes late** (a per-minute trace of n_eff and his LD variance) is worth one more diagnostic only if (d) is not adopted.

The concrete proposal is in analysis/f22-structural-fix.md, to be critiqued before any hand-off.

## 6. The operator's decision (D168, 2026-12-01)

Typed routes are the first line of defence:
- the existing type checks, extended;
- a check that only the shadow run calls the output assembly;
- a CI test that must fail when an unlisted route is planted.

The governor and ledger stay as the second line. F22's late engagement on some real people is recorded as a known limit of the net. The live face's ceiling channels stay off until the guard is built and its CI test passes.

**This is build work for the build session.** The search session's notes for it are in analysis/critique-f22-structural-fix.md, point 5:
- extend `Tagged` and typetrace's DISPLAY_SOURCES and A5;
- an AST lint that `assemble` is called only from shadow.py, with route arguments;
- a mutation test;
- name the own-face → gate → output loop as covered by the existing typing ("own:" tags), or add it to the guard.
