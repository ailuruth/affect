# What the search will design for each measurement outcome (written before any result, 2026-11-30)

The three measurements on the Mac (to-test/) each have a sealed outcome table, stating what an outcome *means*. This file goes one step further and fixes, before any result exists, what the search will **do** with each outcome. Without it, any design written after the results would be fitted to them: a forking path in the search itself, as a sealed prediction is for a test.

Rules for this file:
- It is written once, before results.
- Later changes are appended with a timestamp and a reason, never edited in place.

**Reading B's three conditions** (novelty-analysis.md):
1. a measured bottleneck in this problem;
2. a mechanism aimed at it;
3. a measured gain on held-out data against the methods used for this problem, judged on the inner state.

A row below can lead to a **core candidate** only if it supplies condition 1 with a gain large enough for a core to matter. Otherwise its consequence is a **component** of the build core, or **closing a direction**.

## M1, face-foretells-words (does a person's face before speaking foretell what they then say)

| Outcome | Search action | Kind |
|---|---|---|
| S2 passes and S2r holds | Design a **plan-conditioned pre-speech display**. Claude's drafts exist before the agent speaks. The selected draft's e64 and polarity drive the agent's face in the 3 s before onset, through a map fitted on recorded speakers' pre-onset faces against their following words. That map is a population imitation prior (K4b ii), and his face never enters it. The bottleneck is the build core's lack of any preview of its own coming content (known-failures row 7). Condition 3 is a held-out test: does the agent's own pre-onset face predict its next words beyond polarity, at the human level, without a measurable change in the copy slope? | **core-candidate direction**, if the gain is ≥ 0.10 bits per onset |
| S1 passes, S2 rejected | A **polarity preview** only: the draft's yes/no tendency shapes the pre-speech face. | component |
| S1 null (P0 and P1 pass) | The readiness-preview direction is **closed**. Known-failures row 7 is answered: no human basis beyond what text gives. | close |
| S3 fails (10 Hz needed) | Any face–words channel reads the face at 10 Hz. Recorded as a design constraint. | constraint |
| S4a: mimicry carries content | Reported to the operator. Excluding the echo from a face–words channel costs information. Not acted on (K1). | report |

## M2, history-bottleneck (does his earlier conversation predict a silent listener's face beyond what the core reads)

| Outcome | Search action | Kind |
|---|---|---|
| H3 passes and is robust | Design **content-addressed reading of his recent words** within an interaction, feeding Λ's three numbers. The query is the current utterance; the keys and values are his earlier utterances in this interaction; T-typed only; K5-compliant. Condition 3 is a held-out gain over the latch forms at matched parameters. Prior work to beat on this problem: LM-Listener's text history and the build core's 𝓜. | **core-candidate direction** only if the gain is ≥ R0's own R² (it would double what words explain); otherwise a component |
| H2 passes, H3 null | **Extend the hurt latch** to A and T: per Λ output and sign, a max of decaying latches over his earlier utterances. | component |
| H0 only (recent context) | **Widen Λ's input** to his last 2–3 segments and the turn so far. | component |
| H1 null at MDE80 ≤ m | **No history machinery** for the face within an interaction. Candidate 3's direction is closed within about 4 minutes. | close |
| OWN ≫ S | Concerns rule 12's own-words route, which is the agent's own state. Recorded for the build session. | report |

## M3, partner-specificity (is a listener's silent-listening response specific to the partner)

| Outcome | Search action | Kind |
|---|---|---|
| Improvised Q1a passes, SC lower bound ≥ 0.5 | **Set the build core's per-person adapter prior from data.** Its prior variance is the measured σ²_dyad, a measured number rather than a rule. The adapter learns from his words only (H_id). | component (parameter from data) |
| Improvised L passes, or UB_L,time is positive | A **per-partner tempo prior** in B_T, conditioned only on his words and times. It is never scored by his engagement or connection (Templeton 2022: reply speed causes felt connection; L25). | component |
| Improvised Q1b passes, Q3: F more | Reported to the operator as a **measured cost of K4**: partner-specific contingency lives in his face. This is evidence for the operator's D1/D2 question, not something the search can act on. | report |
| Improvised Q1b passes, Q3: T more | A **per-partner response function from his words** (the build core's word → V map per person) has a human basis. Its prior is set from the measured CRel. | component |
| UB null (familiar) | Partner specificity is ruled out at this grain in naturalistic pairs. Open problem 2 has no human target for the face. **Specificity design is limited to words and timing.** | close (face) |
| UB positive, improvised null | Consistency exists, but no partner-specific response even with many partners. Same consequence as above, weaker. | close (face, weak) |

## What this implies before any result

- **Only two rows can start a core candidate:** M1's S2 pass and M2's robust H3 pass. **The sealed predictions expect both to fail.** If they do, the measurements will have closed directions and set component parameters, but **found no bottleneck for a new core**.
- **That is a likely outcome, and it is useful.** It would show that, on the human data available, the build core's design choices (last-utterance word reading, latches, no content preview, per-person adapters taught by words) are not where the human signal is being lost.
- **The next search step would then be a different bottleneck.** Candidates already visible, each needing its own measurement spec before any design:
  - **(a) Learning by living:** how much person-specific signal one person's words carry over hours, enough to change the agent's later responses. The strongest reason the sweep's B_T direction may fail (index.md, the sweep's synthesis). Seamless gives about 1 h per person; the improvised repeat pairs give about 4 sessions.
  - **(b) The shadow's scope (K3):** how soon the agent's own words diverge between the real and the shadow run in practice. That decides how much any single-step bound costs. An engine measurement, not a people measurement.
  - **(c) Claude's composition:** how much the selected snippets and drafts carry the state into Claude's words (K9's ≤ log K nats). Measurable only with the live route, after the operator's approvals.
- **D1/D2.** The operator asked that D1 be revisited after the first measurements. The rows marked "report" above are the evidence for that revisit. A measured cost of K4 (M3 Q3: F more) would be the strongest. Without one, the search will recommend keeping D1.

## M4, learning-by-living (appended 2026-11-30, before any result; the spec is not yet handed off)

| Outcome | Search action | Kind |
|---|---|---|
| D3 passes with a structure gain ≥ m (one fifth of POP's gain), across partners | Design a **B_T representation with shared bases and per-person coefficients**, learned from his words and timing. It is aimed at the measured structure and tested against per-person caches and offsets (the standard methods for this problem). It informs knowing only, never scores choices (L25) | **core-candidate direction** (learning sector) |
| D1 or D2 pass, D3 null | **A per-person offset in B_T** (tempo, vocabulary cache), with its shrinkage prior from the measured τ² | component (parameter from data) |
| D4 passes with the partner's adapter ≈ his | **A per-session state in B_T**, not a per-person model | component |
| D5 passes | Recorded. A model of his responses to the agent's acts may shape knowing only. Its use in scoring is forbidden (K4b, L25, Templeton) | report + constraint |
| All null | Per-person learning at the scale of hours is closed as a source of richness. K14 must be met by structure over topics, episodes and time | close |

## M5, coupling pre-test (appended 2026-11-30, before any result; the spec is not yet handed off)

| Outcome | Search action | Kind |
|---|---|---|
| The logit bias and steering move timing and prosody across the human range at no measurable content or voice cost | No new timing mechanism. The coupling is bias + steering under the round-2 frame. Novelty search moves to expression form and to state-congruent retrieval | close (timing) |
| Steering moves timing or prosody only with content or voice degradation | Build **OMC** (round 2 α) against this bottleneck; test against bias/steering at matched norms | **core-candidate direction** |
| Nothing moves timing within the 1-s grain without degradation | Timing control stays in the engine's scheduling (frame F4) | component |
| Warped phases change behaviour without degradation, and M2 shows content history matters | Build the state-tagged relational cache (round 2 β) | core-candidate direction |
