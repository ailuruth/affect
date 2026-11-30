# Critique of the measurement spec "how much can be learned about one person from his words and timing in an hour?" (version 1, draft)

Independent critic: a subagent that did not write the spec. 2026-11-30. Recorded here by the search session, faithfully condensed.

**Verdict: not ready.** It is fixable, but it needs a version 2 and a spot-check. Three blocking problems:
- **Not person-specific.** Every setting uses the same partner, so G mixes his own signal with the dyad, the session and the channel.
- **The minimal effect's reason is wrong.** It misreads H_id.
- **There is no build section and no counts.**

## Findings

**1. Estimand.** G(POP+mean) > 0 means an offset that persists within one dyad. That offset contains:
- his trait;
- the dyad and the session: entrainment, shared vocabulary, mood. Cavalcanti & Skantze find a dyad term about 3× the speaker term, so citing them for "stable tempos" misreads them;
- recording and WT artifacts: per-channel alignment lag, his dropped fillers;
- partner effects;
- improvised roles.

**Further problems with the estimand:**
- **Prompts recur across people,** so a content offset can be topic residue that POP misses.
- **The person bootstrap treats the two roles in a dyad as independent.** Resample dyads or sessions.
- **Straddling dyads leak** his words into POP as context (lesson 8).
- **Interaction and session order are not released,** so within-session G interpolates rather than forecasts. "Days" cannot be claimed.
- **There is no in-interaction running-mean baseline,** so G overstates what living adds.
- **The test set shrinks as k grows.**

**2. Targets and loss.**
- **e64 MSE is weak.** Its top components encode turn type, and a pooled MSE has no scale.
- **Better content losses:**
  - a per-person cache or unigram interpolated with the local Kneser–Ney trigram (D126), in bits per word and refitted in fold;
  - a retrieval rank among same-prompt, same-position candidates.
- **WT latency** is partly a measure of the ASR. Define it fully, and add an alignment-quality control and a first-token variant as WT bounds.
- **Length:** keep one target.
- **Target definition:** his first segment after the partner's turn end, with the context strictly earlier.
- **e64 is a frozen M3 fit.** Refit the PCA, trigram and rank transforms in fold.

**3. Models.**
- POP does not stand for any build-core reader; the build core has no predictor of his words or timing.
- **POP+mean** is sound, with its sampling variance clustered by interaction.
- **POP+LR** is unspecified, with about 670 parameters per person against about 30 utterances. Make it hierarchical, with shared bases and per-person coefficients, nested in POP+mean.
- **+act** is undefined, because the context already holds the act. Restrict LR's inputs to non-act inputs.
- **ORACLE in-sample measures overfitting.** Replace it with variance components: the ICC τ² and the predicted G(k) = τ²/(τ² + σ²/n_eff).

**4. Power.**
- Val and test cannot decide. The improvised test side is about 5 repeat pairs.
- **Decide on a sealed train cross-fit:**
  - naturalistic folds disjoint by component;
  - improvised folds disjoint by dyad, with a straddling rule.
- **Counts first:**
  - people with ≥ k + 3 interactions in a session;
  - reply turns per interaction;
  - repeat pairs with ≥ s + 1 sessions;
  - naturalistic people with ≥ 2 partners (91 on train): the only data that separate person from dyad;
  - the distribution of alignment scores.

**5. Predictions.**
- **The 5 % reason is wrong.** H_id is a face head taught by population-decoded words, knowing only, never a gain on the display. The ±0.15 adapter predicts neither words nor timing.
- **One threshold across targets is incoherent.**
- **"1 h" matches no setting:** the largest k is about 21 min.
- **Multiplicity is unhandled.**
- **Fix:** per-target minimal effects with a reason (for example ≥ ⅕ of POP's gain over a constant), and a familywise rule.
- **Missing gates:**
  - null calibration: score with another person's adapter, expecting ≤ 0;
  - known-truth planting into a person-shuffled null;
  - session-versus-person controls: the partner's adapter, and learn on partner A, test on partner B;
  - the WT bound.

**6. Outcomes.**
- **"L1 null → no richness from per-person learning"** overclaims. It covers linear adapters at ≤ 21 min or 3 sessions; the agent lives for months.
- **"L2 null → adapters suffice"** is a non-sequitur.
- **The L2 core row** needs a gain threshold.
- **L3 predicts "his time".** K4b and Templeton make it a scoring hazard; say so explicitly.
- **"Across sessions ≥ within"** cannot be read as persistence across days.
- **design-responses.md** needs M4's rows before any result.

**7. Rules and build.**
- **A build section is needed,** in this order:
  - A: counts;
  - B: definitions and WT bounds;
  - C: calibration gates;
  - D: seal;
  - E: train cross-fit;
  - F: test.
- **Decide the deciding side now:** the train cross-fit.
- **Check against the spec.md §A rows** (L28).

## Fix checklist (20)

1. A cross-partner setting (naturalistic, ≥ 2 partners) as the person estimand. Relabel the same-partner settings as person + dyad.
2. A partner-adapter control, and an alignment-quality control for timing.
3. A POP + running mean within the interaction baseline.
4. A fixed test set per session, with nested training subsets and repeated splits.
5. Within-session G relabelled as a data-amount curve and an upper bound. No "days".
6. A bootstrap by dyad or session. Straddling dyads excluded from POP fits in both roles.
7. The target is his first segment after the partner's turn end, with the context strictly earlier.
8. Content as a per-person cache with Kneser–Ney bits per word, or a same-prompt retrieval rank. e64 MSE is secondary.
9. The PCA, trigram and rank transforms refitted in fold.
10. WT latency fully defined, with WT bound variants in the pass condition.
11. One length target.
12. POP+LR hierarchical and nested in POP+mean, with its inputs restricted so that +act is a clean increment.
13. The empirical-Bayes sampling variance clustered by interaction.
14. ORACLE replaced by variance components (ICC, predicted G(k)).
15. A sealed train cross-fit decides. Test is one replication, with its expected SE sealed.
16. Counts first (§4).
17. Per-target minimal effects with a reason; a familywise rule; "1 h" aligned with the actual k and s.
18. The null-calibration and known-truth gates.
19. The §6 rows rewritten: scope, adapters, K4b for latency, a gain threshold for core rows. M4 appended to design-responses.md.
20. A build section in hand-off order, checked against spec.md §A (L28).
