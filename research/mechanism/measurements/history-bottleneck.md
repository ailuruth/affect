# Measurement spec: does conversation history beyond the last utterance predict a listener's response? (version 1, draft)

Status: **draft, prepared, not handed off** (2026-11-30). To be critiqued; held until the operator answers report 4 (C1/C2).

## 1. Why it matters

- **The build core reads only the last utterance.** It reads his words through ridge readers on the last utterance only: the population reader, Λ, and L_d (design-cayley-ledger.md §2.1).
- **D134 measured how little that carries.** Λ's words → listener response fit gives R² 0.0017 on held-aside train listeners: real (about 10 SE), but tiny.
- **Candidate 3 rested on an unmeasured claim.** Concern attention (dropped) claimed that the last-utterance limit is a bottleneck. Its novelty critic found the claim asserted, not measured, and said the decisive measurement would put controls standing for existing methods against a history-based reader (candidates/critique-concern-attention-novelty.md, "What would let it pass under B").
- **What depends on it.** The answer decides whether any core needs content-history machinery at all (constraints.md open item 3), under either reading of the novelty test.

## 2. Units and target

**Units.** The end of each speaker utterance (turn-taking or continuation), with the listener's response window [0.5, 5.0) s after it. This is Λ's own window (D134), so the comparison with Λ is like for like.

**Target.** Λ's own target, the listener's masked (V, A, T) read on the agent's scale (D134), plus, as a second target, the 6 fixed channel groups of the partner-specificity spec. Each is minus the listener's listening-only baseline over the 5 s before the utterance began. Only listener-silent frames are used: VAD and words, with a 0.5-s margin.

**Strata.** Naturalistic and improvised, reported separately.

## 3. Readers compared (all fitted on train people, person-disjoint; scored on held-out people)

Every reader gets the same target and the same unit set. The readers differ only in what history they see.

| Reader | Input | Stands for |
|---|---|---|
| R0 | the speaker's last utterance e64 (= Λ) | the build core |
| R0+ | R0 plus the speaker's face during the utterance and turn timing | listener models with a short window (known-failures row 5) |
| R1 | R0 plus an exponential trace of e64 over the speaker's and the listener's earlier utterances, at 3 time constants (30 s, 2 min, 10 min) | multi-time-scale traces (the build core's slow-trace style) |
| R2 | R0 plus attention over all earlier utterances of the interaction (keys and values e64, a small learned query, one layer) | a plain history encoder (LM-Listener / ECHO-style history) |
| R3 | R2 restricted to utterances at least 3 min earlier | return to distant content |
| C1 | R2 with the history taken from another interaction of the same listener, matched on position | in-context smoothing without this conversation's content |
| C2 | R2 with the history order shuffled within the interaction | order and recency |
| C3 | R1 with the trace inputs replaced by elapsed time and turn counts only | phase and tempo without content |

The parameter count is matched across R1–R3 and C1–C3. Hyperparameters are tuned on validation people with the same number of trials per reader.

## 4. Readouts

- **History gain.** Held-out R² (and Gaussian log-likelihood) of R1, R2 and R3 minus R0, per target, per stratum, bootstrapped over people (2,000 resamples).
- **Content-specific history gain.** R2 minus C1 and R2 minus C3: what this conversation's *content* adds, beyond phase, tempo and in-context smoothing.
- **Order.** R2 minus C2.
- **Distant return.** R3 minus R0, on units whose utterance has an embedding cosine ≥ 0.6 to an utterance at least 3 min earlier (expected to be rare; counted on train first).

## 5. Sealed predictions (to be fixed and timestamped before the run)

| Id | Readout | Pass | Null / fail | Otherwise |
|---|---|---|---|---|
| **P0** (gate) | R0's held-out R² on the new unit set reproduces D134's 0.0017 within its CI | yes | the pipeline differs from D134; fix and re-seal | – |
| **H1** | R2 − R0 (V target) | lower bound > 0 | upper bound < 0.0005 (a third of D134's R²) | inconclusive |
| **H2** | R2 − C1 and R2 − C3, both | lower bounds > 0 | either upper bound < 0.0005 | inconclusive |
| **H3** | R2 − R1 | lower bound > 0: attention adds beyond traces | upper bound < 0.0005: traces suffice | inconclusive |
| **H4** | R3 − R0 on return units | lower bound > 0 | – | inconclusive (expected: too few units) |

**Author's predicted values:**
- H1 positive but small (≤ 0.002);
- H2 mostly carried by phase and tempo (C3 close to R2);
- H3 null (traces suffice);
- H4 inconclusive.

That is, the author expects no case for content-history machinery beyond slow traces.

## 6. What each outcome decides

| Outcome | Meaning | Design consequence |
|---|---|---|
| H1 null | History beyond the last utterance adds nothing measurable to a listener's response | The last-utterance readers are not a bottleneck at this grain; no core needs history machinery for the face |
| H1 passes, H2 fails | History helps only through phase, tempo or smoothing | Slow traces of time and turn structure suffice (with T1's tempo limits in mind) |
| H2 passes, H3 null | This conversation's content helps, but slow traces capture it | The build core's slow-trace style, extended to content, is enough |
| H3 passes | Attention over content adds beyond traces | A content-history mechanism has a measured bottleneck here (reading B's condition 1) |
| H4 passes | Distant return carries information | Aboutness over minutes has a measured basis |

## 7. Rules and budget

- **Labels.** Never read (A13). No sentiment or emotion model: e64 (D126) and MiniLM (A17) only.
- **Outputs.** Aggregate numbers only, printed and committed; no transcript or per-unit rows.
- **VAD.** Needs the same 23-MB transfer and A13 amendment as the other two specs; one amendment covers all three.
- **Sealing.** Sealed before any readout; the test side is read once; 41 test people, with the shortfall stated.
- **Q15.** A measurement of people, not a ranking of cores; no reader is loaded by the engine.
- **Budget.** Small: ridge and one-layer attention fits on e64; under 2 GB of memory and under 2 h.
