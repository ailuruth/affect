# Spot-check of partner-specificity-source.md version 4 against critique 2 §8 (2026-11-30)

An independent reviewer (a subagent that did not write the spec) checked version 4 against critique 2's 17 fixes. Verdict: **ready after fixes**. All are applied in version 4.1 (its §11b).

## Checklist

**Applied:** 1, 2, 3, 4, 6, 10, 11, 12, 14, 15, 16 and 17. Small gaps:
- 1: Q1w's SRM cross-check had no lag term;
- 6: head power on a non-contiguous baseline, and the order of the transforms, were unstated;
- 11: the WT label for the vocalisation rate was missing;
- 15: L had a null row without calibration.

**Partly applied:**
- 5: G3, as merged, was nearly vacuous.
- 7: the 2-core definitions contradicted each other, and there was no fallback for the actor × familiarity term.
- 8: the power numbers belonged to the other 2-core.
- 9: the binned statistics could not serve CRel, and the G2 compute was unbudgeted.
- 13: G2 could not be computed as written.

## New defects, and their fixes in 4.1

- **A. G2 planted on real residuals (decisive).** Real residuals already contain the unknown real σ²_dyad, so coverage at 0 had no reference, and estimating it would have been the Q readout itself.
  - **Fix:** plant on a parametric null, the SRM with σ²_dyad constrained to 0, simulated on the real design. Sign-flipped real residuals are a sensitivity. No unconstrained fit runs before the gates.
- **B. The cross-fit was undefined on a dyadic graph.** Units straddle folds, and pair-pairs mixed projection spaces.
  - **Fix:** a dyadic out-of-fold rule for P0\* (neither person's folds). Key projections and the similarity threshold are fitted on val, giving one space. The SRM runs once on the pooled residuals.
- **C. Two 2-core definitions.**
  - **Fix:** the 2-core over the naturalistic graph (either stratum), which matches the power numbers. O is within-stratum where available. A sealed fallback applies if fewer than 30 people have both strata.
- **D. Binned statistics cannot give CRel.**
  - **Fix:** binned statistics serve Rel(1) only, matched by the same decile. CRel uses enumeration plus a sealed fixed sample. G2 gets a budget with a sealed shrink order.
- **E. The baseline anchored at the segment start made a unit's span longer than 24 s.**
  - **Fix:** full-span non-overlap for the band and for thinning.
- **F. WT conflicts.**
  - "Null under WT" label, L included.
  - The Q3 laugh rule (the same sign bound holds when laughs are excluded).
  - The 62.5 % JawDrop coverage statement.
  - Her own laugh onsets in P0\* only before the window: inside it they are derived from the target.
- **G. Seal order.**
  - The e64 version is fixed at stage B.
  - The undecidable rule is sealed at B and declared at C.

## Lessons for later hand-offs

- **A calibration gate must plant into data whose true value is known.** That means a constrained null or a structure-destroying transform, never the real data, whose own value is the readout.
- **Fold discipline on dyadic data** needs a rule for units that straddle folds. Any projection that defines "similar" must live in one space, so fit it on val.
