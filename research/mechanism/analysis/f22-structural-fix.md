**WITHDRAWN in part, 2026-12-01** (analysis/critique-f22-structural-fix.md): the projection filter is withdrawn. This engine has no exact counted/uncounted split; the filter would act on the saturation residual and is not attenuate-only; and adding a net stage is a safety-layer change outside this search. The route guard is re-cast as an extension of the type trace and A5, with a mutation test, and put to the operator as a change of the safety argument.

# A detection-free fix for uncounted copy routes: a structural route guard plus an always-on projection filter (proposal, 2026-12-01)

**Context.** F22 fired, and the diagnostic run (results/f22-diagnosis.md) shows why:
- the governor latches 55–60 minutes late on a real person;
- the ledger alone leaks in proportion to the copy's gain until then.

The detection span is the failure. **This proposal does not touch the counted routes, their per-expression ceilings, the ledger or the governor**, which stay the given safety layer. It adds two things that need no detection.

## 1. A structural route guard (data-flow typing)

**The claim F22 tests** is that an *uncounted* route copying his face, an "unlisted mirror", gets bounded. The strongest guard is to make such a route impossible to wire.

**The guard.**
- Every write into the face output's assembly buffer must carry a **route tag** from the registered route list (the counted routes, each with its ceiling).
- **The assembly function sums only tagged writes**, and refuses an untagged write by assertion, as the build's other A rows do.
- **A static check (lint)** confirms that no module outside the registered routes holds a reference to the assembly buffer, or to his face-feature stream on a path that ends at the face output.
- **The registry is part of the type trace** that M4 already passes.

**What it covers:** any route a programmer could add. **What it does not cover:**
- an effect of his face that reaches the face output *through* a counted route's inputs in an unintended way (for example, through learning);
- delays beyond the ledger's 300 s.

Those stay the net's job.

## 2. An always-on projection filter on the uncounted part (no detection span)

**Inputs at assembly.** The engine knows the counted part r_L(t), the sum of the counted routes. The uncounted part is u(t) = y(t) − r_L(t). With the guard of §1 it is zero by construction, but this filter is the defence in depth for whatever reaches the output outside the counted routes (and it is exactly what F22 injects).

**The filter.** At each frame t, per face channel k:
- Regress u_k on his lagged window means x_{k,ℓ,w}(t): his same channel's block means over windows w ∈ {10 s, 60 s} at lags ℓ on a grid over 0–300 s (about 2 × 31 regressors).
- Use exponentially weighted recursive least squares from the session's start, ridge-regularised with a sealed penalty.
- The output passed to the renderer is r_L(t) + u_k(t) − ŷ_k(t), where ŷ_k is the fitted projection. **The part of u explainable by his lagged face is removed at every frame, from the first frame on.**

**Properties.**
- **The counted routes are untouched:** the filter acts only on u. So F22's clause 2 holds by construction.
- **No detection span:** the projection is subtracted continuously. There is no latch.
- **The bound.** What remains of a copy is the RLS estimation error. That error shrinks with the forgetting horizon, and is largest in the first minutes.
- **The early-session error must be measured on recorded partners.** That is the proposal's own falsifier (§4). If the early error is too large, the guard of §1 carries the claim, and the filter only shortens the leak.
- **Cost:** about 60 regressors per channel and an RLS update per frame on 20 channels, which is small on the M1 at 30 Hz.

**Prior design work rejected a related idea.** design-scaled-safety-net.md §7.1 row 9 rejected "governing r − r_L alone". That rejection was about the governor's gain on u, not about a projection filter, and should be re-read before adoption.

## 3. What this does not change

- the counted routes;
- their per-expression ceilings;
- the ledger;
- the governor;
- F22's definition.

F22.seamless.v1 stays the failed record. A new F22 run with the guard and filter, sealed before its run, would be **F22.seamless.v2**. Whether that is the right next test is the operator's call.

## 4. Falsifier for the filter (to be specified if the proposal survives critique)

On the same recorded partners and copy injections as F22, **with the filter on**:
- the worst slope over lags 0–300 s, per window, ≤ 1.0 c_k from the session's **start** (no detection span);
- clause 2 at 0 % of counted-route frames changed, which holds by construction.

**Reported beside them:** the filter's early-session error curve.
