# Spot-check of learning-by-living.md version 2 against its critique (2026-11-30)

An independent reviewer, a subagent that did not write the spec, checked version 2 against the critique's 20-item checklist. Verdict: **ready after fixes**. All of them are applied in version 2.1 (its §12).

## The checklist

**Applied** (10): items 3, 5, 9, 11, 13, 14, 15, 16, 19 and 20. Small gaps remained in three of them:
- 9: the cache weight was not refitted in fold;
- 13: there was no cache shrinkage;
- 20: P0 had no stage.

**Partly applied** (10): items 1, 2, 4, 6, 7, 8, 10, 12, 17 and 18. What was missing:
- **1:** X's data amount, and the fact that X cannot be replicated on the naturalistic test side.
- **2:** the partner's adapter could see the test interactions; the alignment-lag covariate covered only 37.5 % of interactions.
- **4:** each curve's sample changed with k and s.
- **6:** X was bootstrapped over people rather than components.
- **7:** the reply definition was circular, and backchannels counted as replies.
- **8:** the retrieval-rank candidate rules were incomplete.
- **10:** it inherited item 2's coverage gap.
- **12:** the bases were not an estimator, and were undefined for content.
- **17:**
  - the base loss was undefined;
  - G was unstable when POP barely beats it;
  - "best target" choices were hidden from Holm;
  - Holm was undefined for interval decisions.
- **18:** C1's target permutation changed POP's scale; content had no plant; C0 passed trivially.

## New defects, and their fixes

1. **Leak (main).** Improvised folds were disjoint by dyad, but a person sits in several dyads. So the held-out person's other dyads trained POP, the priors, the bases and the trigram.
   - **Fix:** person-level exclusion from every in-fold population fit, with improvised folds assigned by person.
2. **Seal order.** The gates (including C0's adapters on real people) ran before the seal.
   - **Fix:** seal part 1 (predictions, m, rules) before any fit on real targets; gates next; seal part 2 (MDE80s) after them.
3. **Contradictions.**
   - "Never an input" sat beside a face-derived covariate. Fix: the JawDrop lag now only excludes interactions.
   - S − X was compared across different samples. Fix: it is now computed on the X people only.
   - The KN trigram was described as taking MiniLM inputs. Fix: corrected.
4. **Scope.** D3's core row, a model of his words and timing, needed scoping to knowing only (L25 (a)–(c), L27).
   - **Fix:** added.

## Lessons for later specs

- **Folds on a dyadic graph exclude by person, not by dyad,** whenever people sit in several dyads (sharpens lesson 8).
- **Seal the rules before any gate that fits real people's per-person parts.** Seal the MDE80s after the gates.
- **A normalised gain needs a defined base per target and a floor on its denominator.**
