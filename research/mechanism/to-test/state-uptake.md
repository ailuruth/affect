# Hand-off M6: does the engine's own state predict how a listener's uptake varies within a session, and does need-conditioned attention add? (measurement)

Handed off 2026-12-01.

**Binding full specification:** research/mechanism/measurements/state-uptake.md, version 2.1. It went through a critique (candidates/critique-cascade-round-2.md), a spot-check and a re-check (§10 and §11 of the spec). Where they differ, the spec holds.

## Why it comes first

D164 pauses the held-out programme until the core mechanism is chosen. The strongest cascade candidate, A′ (candidates/cascade-round-2.md), may be built only if this measurement shows two things:
- **Q3a:** the engine's day-1 state predicts the within-person residual of a listener's voice and face onsets, beyond:
  - her partner's content and features;
  - her own history;
  - time in the session.
- **Q3b:** a query formed from the engine's needs selects among his contributions better than a learned constant query.

If Q3a fails, the coupling is the population turn model plus per-person intercepts, which is not new and will be reported as such.

## Needs the operator first (report 11)

1. **Permission to run M6 on the Mac** in gaps of the 3D-face work (D164).
2. **Storing the turn model's frame features (CPC embeddings) of Seamless audio** on the Mac. About 20 GB at fp16, never committed or uploaded, checked against D155's disk cap and floor at stage A.
   - Without them, z is replaced by population hazards on VAD ∪ words timing only. That version is weaker, and is stated as such.

**Voice numbers** (F0, energy) are covered by D95.

## Order of work (spec §7; each stage refuses until the previous is written)

| Stage | Work |
|---|---|
| A | outcome-blind set-up on train: event counts; the HMM fit; within-person ranges for m and m_b; en_kyoto provenance, cited; the disk check; a timing run |
| B | pilot power by planting (outcome-blind; m and m_b converted to nats); then the seal in eval/registry.py as `M.state_uptake.<id>.v1`, covering arms, contrasts, gates, Holm, pass and null rows, constants and sweeps, the pinned q̂ form, and the predictions |
| C | gates G1 (planted into real n_t, including an attention plant) and G2 |
| D | the train cross-fit readouts (person-disjoint; held-out people's interactions excluded in both roles; every fitted part refitted in fold), committed |
| E | test, once |

## Sealed predictions (spec §5)

| Row | Prediction |
|---|---|
| Q3a | real but small |
| Q3b | null, or undecidable |
| R1 | the engine's state is not better than the capacity-matched GRU |

## What each outcome decides

Spec §6 holds in full.

## Where to write the result

research/mechanism/results/state-uptake.md

## Go-ahead (operator, D168, 2026-12-01)

- **(b)** M6 may run on the Mac in gaps of the face work, at ≤ 6 GB.
- **(c)** The turn model's frame embeddings of Seamless audio may be stored (about 20 GB, within the floor and cap), never committed or uploaded.

M6 runs as specified with the full turn model.
