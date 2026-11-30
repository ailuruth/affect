# Spot-check of history-bottleneck.md version 2 against critique §7 (2026-11-30)

An independent reviewer (a subagent that did not write the spec) checked version 2 against the critique's 18 fixes. Verdict: **ready after small fixes**. All were applied in version 2.1 the same day.

## Checklist

- **Applied:** fixes 1, 3, 4, 8, 9, 11, 13, 14, 15.
- **Applied with small gaps:**
  - 2: no R0_core − R0_D134 row. Added to H0, with the frozen D134 Λ's score as a reference.
  - 6: R2 nests R_bag only if the slope and the speaker bit also start at 0. Now stated.
  - 7: the C1s donor may come later in the session. Now stated.
  - 18: the literature statement was after the run. Moved into the seal.
- **Partly applied:**
  - 5: H1 by unit type was missing. H1u added.
  - 10: the estimand was not named in the §6 rows, and the D134 reference was not scored. A §6 preamble and H0 now cover both.
  - 16: the predicted values were mostly words. H0's prediction is restated; the intervals are re-sealed after step A (§7 B).
  - 17: the "not robust" row and the horizon were missing from §6. Both added.

## New defects found, and their fixes

1. **Held-out targets leaked through Λ, the population reader and L_d (most serious).** These were fitted on the whole train side with nearly this target, and the cross-fit decides on those same people. The in-sample bias is about 10⁻⁴ (est.) against m of about 5·10⁻⁴. **Fix:** refit them inside each outer fold; every Λ-projected input, latch and planted term uses the in-fold fit.
2. **C_prompt is undefined on prompt-disjoint units.** **Fix:** C_prompt and H2p are scored on prompt-shared units, with H1 recomputed there.
3. **"The rest of the current turn" could include future segments.** **Fix:** now "the earlier segments of the current turn".
4. **Seal-order contradiction.** The C3 form choice required a history fit before the seal. **Fix:** the rule is sealed and the choice is made in step C. The same applies to H1's best-of and H3's better-form selections, now made by inner-fold gain under sealed rules.
5. **R0_latch was not the hurt latch.** The max of signed Λ_V tracks the most positive utterance. **Fix:** (−Λ_V)₊ for R0_latch; R1_latch latches both signs separately. This was inherited from the critique's wording.
6. **m's unit set was unstated.** **Fix:** the primary set.

## Lesson for the remaining spec

**Frozen M3 fits used as features in a train cross-fit leak the held-out folds.** Partner-specificity version 3 should be checked for the same leak before its hand-off.
