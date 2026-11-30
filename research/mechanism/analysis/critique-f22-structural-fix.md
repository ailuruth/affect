# Critique of the F22 structural-fix proposal (2026-12-01)

An independent critic (a subagent that did not write the proposal) read the proposal, the code (engine/shadow/assemble.py, shadow.py, ledger.py, governor.py; engine/invariants/tagged.py, typetrace.py; eval/f22_delayed_copy.py) and the design documents. This file records the critique faithfully, condensed.

## Verdict: do not propose yet

1. **The filter needs an exact counted/uncounted split, which this engine does not have.**
   - The engine computes r = y − ȳ from two whole-engine runs.
   - Per-route deltas add up only before saturation. After it, u is the clip residual: frequent on channels clipped at 0, and a rectified function of his face. So u is not zero under the guard.
   - The filter would act on natural partners, and could **add** content correlated with his face, or flip its sign. Away content passes the ledger at any size (K2).
   - In the F22 harness u equals the injected copy by construction, so the proposed v2 test is tautological.
2. **The formula drops the shadow output.** It must be u = r − r_L, rendered as ȳ + r_L + (u − ŷ).
3. **There is a convergence span.** About 62 collinear regressors need the same evidence that kept n_eff low; ridge shrinkage lets the early copy pass.
4. **It is not "outside the given safety layer".** It adds a stage to the net, which is where K1 is enforced. That is a design-scaled-safety-net.md change by a new decision, not a mechanism-search candidate.
   - It needs an A row, a stated order (assembly → filter → governor → ledger), and its own registration as a route.
   - It also needs a statement of which budget it claims: A0's 0.974 c plus a residual, or the measured 0.19 c.
5. **The guard is mostly existing machinery.** `Tagged` and typetrace's DISPLAY_SOURCES already tag display inputs, and A5 hashes the factual T state against the shadow's at 2 Hz.
   - **What would be new:** a lint that `assemble` is called only from shadow.py with route arguments, and a mutation test (CI must fail when an untagged route is planted).
   - **It misses** the own-face → gate → output loop.
   - **It does not make F22's claim true.** It changes the safety argument to "routes are typed; the net is the second line", and that is the operator's decision.
6. **A simpler option.** If u ≡ 0 naturally, the existing governor on u alone with a fast provisional latch gives the same gain. But u is not computable exactly (point 1).
7. **A fair F22 v2 would:**
   - inject the copy as a route term before saturation;
   - report the effect on natural partners with no copy;
   - add held-out copy shapes;
   - report the 2-s window separately;
   - state the bound against A0's budget.
8. **Constants to declare (A15):**
   - the lag grid and step;
   - the windows, and whether they are block means or EMAs;
   - the forgetting horizon;
   - the ridge penalty;
   - P0, the starting covariance;
   - the intercept or centring;
   - the update rate;
   - which channels;
   - the clips.

## The search session's conclusion

**The filter is withdrawn.**
- This engine has no exact counted/uncounted split.
- Acting on the clip residual is not attenuate-only.
- Adding a stage to the net is a safety-layer redesign, which the operator's standing rule puts outside the mechanism search.

**The guard is re-cast,** as the critique says, as an extension of the existing type trace and A5. It has three parts:
- an assembly-call lint;
- a mutation test;
- the own-face → gate loop named.

It is put to the operator as a **change of the safety argument**, not as a fix that makes F22 pass.

**What remains is the operator's (report 12):**
- **(i)** adopt "routes are typed; the net is the second line", with the guard and its mutation test, and **record F22's failure as a known limit of the net's detection span on some real people**;
- **(ii)** commission a redesign of the net itself in research/foundations, outside this search;
- **(iii)** accept a weaker F22 v2, stated as weaker.

These can be combined. The search's recommendation is **(i)**, plus a fair F22 v2 as in point 7 if (ii) is commissioned.
