# Measurement M7: what each timing budget ε_T costs (version 1, 2026-12-01)

**Status:** version 1. It goes to a spot-check, then to hand-off.

**Purpose.** The operator's answer to Q48 (d), D168: "show the cost of each value first". ε_T is the per-turn divergence budget on how far his raw voice and face may shift the agent's onset timing (candidates/cascade-a-prime-addendum.md §9–§10). This measurement shows, for each ε_T on a grid, how human-like the agent's timing would be and how far his influence then reaches. It is a report for his decision, not a test with a pass rule.

## 1. What is computed

**Two population hazards per frame,** both fitted on splits_v3 train (shared with M6's stage A–C fits where possible):
- **η^raw:** the onset hazard of the listener (V process) from the turn model on **both people's raw audio** (MaAI `en_kyoto` CPC features, stored under D168 (c)), with the listener's own channel as voice activity plus prosody targets (addendum §10.1).
- **η^T:** the same hazard from a **T-only input:**
  - his voice activity synthesised from his word times, **delayed by the measured Kyutai STT lag distribution** (sampled per word; measured on the Mac);
  - his face and voice features at neutral.

**The ε_T-clipped hazard.** For each ε_T in a grid {0, 0.01, 0.03, 0.1, 0.3, 1, 3, ∞} nats per turn:
- p_ε is p^T moved toward p^raw by the bisection factor λ_t ∈ [0, 1] of the addendum;
- the per-frame budget follows the declared accountant (γ = 2; R̂ from p^T's turn-end distribution);
- the per-turn sum of KL(p_ε ‖ p^T) stays ≤ ε_T.

ε = 0 is the T-only agent, and ε = ∞ is the raw agent.

## 2. Readouts, on held-out people (splits_v3 test side, read once; and the train cross-fit for the curves)

**Open loop: his recorded audio is replayed; he does not react.** For each ε_T:
1. **Timing likeness:**
   - the distribution of the agent's simulated reply onset after his turn ends (latency), against the human listener's actual latency in the same moments;
   - the Wasserstein-1 distance;
   - the median and p90 latency;
   - the share of replies within 0.5 s.
2. **Overlap and backchannel timing:**
   - the simulated rate of onsets during his speech;
   - the §14 backchannel-like share (M5 stage A's definition);
   - both against the human values and the M5 stage-A human ranges.
3. **Held-out log-likelihood** of the human listener's real onsets under p_ε, which shows how much of the human timing each budget recovers.
4. **How far his influence reaches:**
   - the realised per-turn KL, which is ≤ ε_T by construction;
   - the **toward-copy slope** of the agent's latency and onset rate against his speaking rate and pause lengths, by regression across turns.
5. **Where the budget goes:** the share of the budget spent in the 1 s around his turn ends, against inside his speech.

**Closed-loop check, one reported row:** the addendum §6's two-party simulation (agent and population speaker), with the speaker's accommodation gain swept up to the train p90. For each ε_T: the decay rate of the rate difference, against the population pair.

## 3. What it can and cannot say

- **It can say:** for each ε_T, how close the agent's timing comes to human timing, what share of human timing likelihood it recovers, and how strongly the agent's timing would follow his tempo.
- **It cannot say:**
  - how a live operator reacts. It is open loop, and the closed-loop row is a simulation;
  - anything about A′'s state-driven part, which is M6's question. This is the population turn model with the budget only.

## 4. Order of work

| Stage | Work |
|---|---|
| A | **Measure the Kyutai STT word-time lag on the Mac** (per word, with synthetic speech or the operator's own recordings; no Seamless audio leaves the Mac). Fit η^raw and η^T on train; this can share M6's stored features and fold structure |
| B | The ε_T grid on the train cross-fit (the curves) |
| C | The test side, read once (the curves replicated) |
| D | The closed-loop row |

No seal is needed for a cost curve with no pass rule. The grid, the readouts and the accountant are fixed here before any run, and the result reports every grid point.

## 5. Rules

- **Labels:** none.
- **Data:**
  - Seamless audio features under D168 (c);
  - voice numbers under D95;
  - the STT lag is measured on the Mac.
- **Q15:** a measurement for an operator decision. Nothing fitted here is loaded by the engine.
- **Budget:** ≤ 6 GB (D168 (b)), in gaps of the face work.

**Where to write the result:** research/mechanism/results/epsilon-cost.md, as a table and a plot of each readout against ε_T.
