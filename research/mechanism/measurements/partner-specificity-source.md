# Measurement spec: does a listener become partner-specific within one conversation, and do the partner's words or his face carry it? (version 1, draft)

Status: **draft, prepared, not handed off** (2026-11-29). To be critiqued; held until the operator answers report 4 (C1/C2).

## 1. Why it matters

constraints.md K4 and its consequence force the agent's learning sector to be taught only by his words, his turn times, the agent's own acts and time, never by his face. Open problem 2 there asks how the agent can then become specific to *him*. Before designing for that, the search needs to know how people do it in conversation:
- (a) Does a listener's response to a partner become more partner-specific over a few minutes?
- (b) Is that adaptation better carried by what the partner *said* earlier, or by how his face moved earlier?

**Readings of the outcome.**
- **If words carry most of it**, the constraint costs little: the agent can be as partner-specific as people by learning from words alone.
- **If the face carries most of it**, the constraint removes something people use. Then the gap belongs in plain terms in a report to the operator, since the constraint comes from his Principle 6 and Q22 choices.

The source of the evidence: pass 13 (research/new-core-search-13-synthesis.md) found partner-specific smile return forming in about 30 pairings, about 15 minutes, in lab tasks where the teacher was the observer's own outcome or one sentence about the partner. Nothing measured this in free conversation.

## 2. Units and definitions

- **Pairs.** In each conversation, every turn-taking utterance u_j by the partner (the "speaker"), followed by the listener's response window: the listener's face, head and gaze over [0.3, 4.0) s after u_j ends. Units are kept only if the listener does not speak in that window, or the window is cut at the listener's onset, whichever is fixed before sealing.
- **Response target** r_j:
  - the listener's face and head, as 2-s block means, on the listener's own session scale, minus the listener's own 20-s pre-utterance mean;
  - **residualised on the speaker's concurrent face** (linear, lags 0–3 s, fitted on train), so that mimicry is not counted as response;
  - the listener's next-turn latency (if any) as a second target.
- **Time in conversation.** Pairs indexed by order j and minute.
- **Strata.** Naturalistic and improvised are reported separately; naturalistic decides.

## 3. Predictors (all fitted on train people; scored on held-out people)

1. **Population model** P0. r_j from the speaker's utterance (frozen sentence embedding of u_j) and the conversation phase, using no information about this listener or this speaker.
2. **Listener trait** P1. P0 plus the listener's own mean response profile estimated from the listener's *other* conversations (if any). Otherwise from the first 60 s of this one, which is then excluded from scoring.
3. **In-conversation adaptation, word-keyed** P2w. P1 plus a kernel regression over this conversation's earlier pairs (u_i, r_i), i < j, keyed by the similarity of the speaker's utterance embeddings. That is: "how did this listener respond earlier to this speaker saying things like this?"
4. **In-conversation adaptation, face-keyed** P2f. The same, keyed by the similarity of the speaker's face during u_i and u_j (his 17 AUs, head and gaze, 2-s means over the utterance).
5. **Both** P2wf. Keys are the concatenation, with the weighting fitted on validation people.
6. **Shuffled-pair control** P2s. P2w with the earlier pairs taken from *another* conversation of the same listener, or else of a matched listener. It removes partner specificity while keeping in-context smoothing.

The kernel bandwidths and the weight of the in-context term are fitted on validation people. Every arm has the same number of fitted parameters, since the in-context term has none beyond its bandwidth.

## 4. Readouts

- **Adaptation gain** A = held-out predictive log-likelihood (Gaussian on r, in nats per pair) of P2w (or P2f, P2wf) minus P1, on pairs in minute 3 onward.
- **Partner specificity** = A(P2·) − A(P2s): the gain from *this* partner's earlier pairs beyond any earlier pairs.
- **Growth** = partner specificity in minutes 3–4 minus that in minute 1–2 (within conversations long enough).
- **Source share** = (A(P2w) − A(P2s)) / (A(P2wf) − A(P2s)): the share of partner specificity that words carry.

## 5. Sealed predictions (to be fixed and timestamped before the run)

| Id | Readout | Pass | Null / fail | Otherwise |
|---|---|---|---|---|
| **P0** (gate) | P1 over P0 (the listener trait helps) | lower bound > 0 | pipeline or target broken | – |
| **Q1** | partner specificity of P2wf, minute 3 onward | lower bound > 0 | upper bound < a minimal effect set on train (stated before sealing) | inconclusive |
| **Q2** | growth of partner specificity | lower bound > 0 | upper bound < 0 | inconclusive |
| **Q3** | source share of words | lower bound ≥ 0.5: words carry most | upper bound < 0.5: the face carries most | inconclusive |

All bounds are 95 % percentile bootstraps over held-out people (2,000 resamples), each person weighted equally.

**Author's predicted values**, separate from the thresholds:
- Q1, small but positive;
- Q2, weakly positive;
- Q3, words ≥ 0.5, from D129's finding that minute-scale face coupling is weak outside the smile group.

## 6. What each outcome decides

| Outcome | Meaning | Design consequence |
|---|---|---|
| Q1 null | In 4-min stranger conversations, listeners show no detectable partner-specific adaptation of their responses | Open problem 2 cannot be informed by these data; partner specificity must be designed from the lab literature and tested in living (S6) |
| Q1 passes, Q3 ≥ 0.5 | People's within-conversation adaptation is mostly carried by what the partner says | The words-only learning sector is human-like; a candidate for open problem 2 can be fitted on this structure |
| Q1 passes, Q3 < 0.5 | People adapt mainly through the partner's face | The words-only constraint removes something people use; reported to the operator as a cost of Principle 6 and K4 |
| Q2 null with Q1 passing | Specificity exists from the start (first impressions) rather than growing | The agent's partner specificity should come from fast first-impression priors, not slow accumulation |

## 7. Feasibility, rules and budget

- **Feasibility count first, on train people:**
  - pairs per conversation (expect about 25–30 speaker turn-taking utterances per conversation, so about 25 pairs per listener);
  - conversations at least 4 min long;
  - listeners with other conversations available.
  - K, the windows and the minimal effect for Q1 are sealed from those counts.
- **Rules.**
  - Labels are never read (A13). No sentiment or emotion model runs on the text; the frozen sentence encoder is the engine's existing MiniLM (A17).
  - Only summary numbers go to git.
  - Test people are read once, after sealing.
  - This is a measurement of people, not a criterion for ranking cores (Q15).
- **Budget:** small; kernel regressions over at most about 60 pairs per conversation; under 1 h on the Mac.

## 8. Known weaknesses (author's, before critique)

1. **No interoception and no audio**, so "response" is the listener's face, head and latency only.
2. **Residualisation is linear and short-lag;** nonlinear echo remains in r.
3. **Common cause:** the speaker's words and face both reflect the topic; the word key and the face key are correlated, so the source share has an identifiability limit. Its confidence interval will be wide where they correlate.
4. **Most pairs meet once,** so this measures adaptation within about 4 minutes, not relationship formation over sessions.
5. **The improvised sessions** have scripted roles that may set partner specificity by instruction.
