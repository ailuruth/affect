# Critique of the A′ build-time addendum (2026-12-01)

An independent critic (a subagent that did not write the addendum) reviewed cascade-a-prime-addendum.md. This file records the critique faithfully, condensed.

## Verdict: not sound as written; each problem is locally fixable

1. **The timing shadow reads the factual agent's own audio.** That is an H-caused input into P.
2. **Two routes from his face and voice into onsets have no divergence bound:**
   - the R term (κ_R(η^raw − η^T)), which is in both p and p⁰;
   - the agent's own prosody re-entering the turn model. The build core's voice targets read y_C and y_A, which his face moves.

   So "Claude's input is bounded by the same per-turn KL" is false.
3. **Kyutai STT lag** (words about 0.6–0.75 s after they end) makes the T-only hazard late. It also drops his fillers and laughs. Then η^raw − η^T carries timing as well as prosody.
4. **Claude's K short replies are stale** (2–3 s after his turn end). They need new fixed text, which requires approval (Q36), and their scorer has no training target.

## By fix

| Fix | Status | Gap |
|---|---|---|
| 1 | partly | the voice codebook's feature scaling is hand-set |
| 2 | partly | see 4 above |
| 3 | partly | the decoder's "context" is undefined; copy ceilings are used as amplitude bounds; the laugh's voice still comes from a centroid |
| 4 | partly | the STT lag and the factual own channel |
| 5 | partly | covers only one route |
| 6 | applied | what segments his speech is unstated |
| 7 | applied | – |
| 8 | partly | each of its four parts has a flaw |

## Other points

**Bisection.** It is valid: KL is monotone in λ. The chain rule holds for adaptive composition.

**Budget.** Name the accountant's allocation policy, say whether V and F share ε_T, and say that exhausting the budget makes the agent unresponsive to his face and voice late in long turns.

**The time-stretch probe.** It changes rate and pauses only, never F0 or energy. It does not isolate prosody from timing, risks phase-vocoder artefacts, and c_R has no source.

**The closed-loop check.**
- Sweep the speaker's accommodation gain up to the per-person p90.
- "No faster than the population pair" accepts human entrainment as the standard, which should be stated as a choice.

**The face decoder.**
- It is legitimate under K4b(ii).
- Untested for form until something like M6's Q3b covers form.
- Q18 per channel is not met: w_m is per move, and λ and ε_T are single quantities over the whole face. State the K1 sum against L_d, y_C and y_o.
- The shadow needs common random numbers, or the ledger's Δy is noise.

**Data-type guard.** It is allowed per event. Per cluster it needs a majority rule, which must be declared.

**Hand rules and undeclared constants.**
- Hand rules: the voice-codebook scaling; nearest-segment attachment; the accountant's allocation; c_R.
- Undeclared constants: K, ε_T, the stretch range, ±25 %, M, J, the window.

## Fixes (6)

1. p⁰ = the T-only hazard with κ_R = 0 and the shadow's own channel, so that the KL bounds H and R together. c_R becomes an extra guard.
2. Synthesise the T-only hazard's own channel from the shadow's acts. Count the y_C → own-prosody route and the K8 loop.
3. Train the T-only hazard on word times delayed by the measured STT lag, and state the latency cost.
4. Short replies only in the main-draft call. Drop worded backchannels during his turn, or cost partial-transcript calls. Get the operator's approval of the new text, and define the scorer's target.
5. Define the decoder's context; use common random numbers in the shadow; give the K1 sum.
6. Declare and sweep the constants.
