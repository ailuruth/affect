# Measurement spec: how much can be learned about one person, from his words and timing, within a session and across partners? (version 2)

Status: **version 2 (2026-11-30).** It applies all 20 fixes of critique-learning-by-living.md (map in §11). It goes to an independent spot-check, then to hand-off. It is the first of the "next bottleneck" measurements of design-responses.md (M4 there).

## 1. Why it matters, and the scale it can speak to

- **The brief asks for an agent that learns by living.** Under K4 and D1, the only part of the agent that learns (B_T) is taught by his words, his turn times, the agent's own acts and time.
- **The direction left most promising** by the arXiv sweep is a per-person model in B_T that predicts his next words and timing. Its strongest reason to fail is that his words may carry too little *person-specific* signal over the time available.
- **This measures that signal in recorded people:**
  - how much a model fitted to one person's earlier conversation predicts his later conversation beyond a population model;
  - whether that is an offset or structure;
  - whether it is about **him** or about **him with this partner**.
- **Scale.** At most about 21 min within one session, or about 3 sessions with the same partner (improvised repeat pairs). Session and interaction order are not released. So "later" means "held out", not "after", and nothing is said about days.
  - The agent lives for months (K10), so every null here bounds only learning at this scale, with these model classes.
  - The curve's slope is reported so that a reader can see whether more data would plausibly help.

## 2. Roles, targets and inputs

**Roles.** In each recorded pair, one person is **him** (learned about) and the other is **the partner** (whose last turn is "the agent's act"). Both directions are used. His face is **never** a target or an input (K4).

**Unit.** Each **reply** of his: the first segment of his turn after the partner's turn ends. The partner's turn end is the last timed word of the partner before his first timed word, under WT timing (word-timing-fallback.md, version 2, with wt0-lists.md's g_on and g_off) unless Q41 allows VAD.

- **Context:** strictly earlier than the reply's first word. No context window overlaps the target (lesson 3).
- **Overlaps.** A reply that starts during the partner's speech has a negative gap and is kept. "His turn" begins at his first timed word after the partner's last timed word, or at his first word overlapping it.

**Targets** (T-typed only):
- **(i) Content.**
  - **Primary:** bits per word of his reply under the population Kneser–Ney trigram (D126's form, refitted in fold) interpolated with a **per-person cache**: unigram and bigram counts of his own training words. The interpolation weight is fitted on train people. The per-person part is what is learned.
  - **Secondary:** the **retrieval rank** of his true reply among 31 candidates said by other people at the same prompt hash and position decile, scored by a cosine to a predicted MiniLM vector. This removes topic residue: all candidates share the prompt.
  - **e64 MSE** is reported only as a report.
- **(ii) Reply latency:** the signed gap from the partner's last timed word to his first timed word, capped at 5 s, rank-normal transformed (fitted in fold).
  - **WT bound variants:** (a) the gap to his first timed token of any kind (wt0-lists.md §1: laughs, fillers, backchannels); (b) the primary latency with his session's mean word score and its alignment lag as covariates. The lag is the median JawDrop lead from WT0, a face-derived timing number used only as a covariate, never as a target or for learning.
- **(iii) Reply length:** his turn length in words, rank-normal transformed (fitted in fold). Seconds are dropped as collinear.

**Inputs to every model:**
- the partner's last turn and his own last turn (MiniLM, projected by a PCA refitted in fold);
- turn timing: the partner's last turn length, the preceding gap, overlap;
- the relative position in the interaction;
- the **running mean within this interaction** of his own targets so far (content cache within the interaction, mean latency and length so far).

The last input means a gain must come from *other* interactions, not from adapting within the current one (fix 3).

## 3. Settings: what "about him" can mean

| Setting | Train on | Test on | Estimand |
|---|---|---|---|
| **X (cross-partner, primary for "him")** | his interactions with partner A | his interactions with partner B, another session | **person**: what transfers to a new partner |
| **S (same partner, same session)** | k of his interactions in a session, k ∈ {1, 2, 4}, nested | a **fixed** held-out set of 3 interactions of that session, chosen once at random (seed 0); 5 repeated splits | **person + dyad + session**: a data-amount curve and an upper bound |
| **R (same partner, other sessions)** | his interactions with that partner in s sessions, s ∈ {1, 2}, nested | a fixed held-out session with the same partner | **person + dyad**, across sessions; improvised repeat pairs only |

- **Samples.**
  - X uses the naturalistic people with ≥ 2 partners (91 on train), plus improvised people with ≥ 2 partners.
  - S uses every session with ≥ k + 3 interactions.
  - R uses repeat pairs with ≥ s + 1 sessions (96 improvised pairs on train).
- **Dyad share.** S − X at matched data amount is the dyad-and-session share of what is "learned about him".
- **Partner-adapter control** (in S and R). His targets are predicted with the *partner's* adapter, fitted on the partner's own replies in the same session. That gain measures shared session state: entrainment, shared vocabulary, instrument. It is subtracted in the readout "person-specific beyond session" (§5).

## 4. Models (nested; fitted on train people; adapters per held-out person on his training interactions only)

| Model | Per-person part | Notes |
|---|---|---|
| **POP** | none | population model of each target from the inputs of §2 |
| **POP+mean** | his offset on each target: a per-person intercept for latency and length; the per-person unigram/bigram cache for content | empirical-Bayes shrinkage, prior variance fitted on train people, his sampling variance **clustered by interaction** |
| **POP+LR** | POP+mean, plus per-person coefficients on **r = 3 shared bases** of the non-act inputs (his own last turn, position, running means). The bases are fitted on train people as the top directions of person-specific slope variation; the per-person coefficients have a Gaussian prior fitted on train | nested in POP+mean |
| **POP+LR+act** | POP+LR, plus per-person coefficients on 3 shared bases of the **act inputs** (the partner's last turn and its timing) | nested in POP+LR; the act block enters only here |

**Variance components** (replacing version 1's in-sample oracle). Per target and setting, a random-effects fit of POP's held-out residuals gives:
- the between-person variance τ² of his offset, with an interval;
- the within-person variance σ²;
- the effective units per interaction n_eff.

These predict G(k) = τ² / (τ² + σ²/n_eff) at each data amount, and give the asymptote directly. Reported beside the empirical G.

## 5. Readouts and statistics

**Learning gain** G = (loss(POP) − loss(model)) / (loss(constant) − loss(POP)): per target, setting, data amount and model. G is expressed as a share of what POP itself achieves over a constant, so it has a scale per target (fix 17).

**Derived readouts:**
- **Offset:** G(POP+mean).
- **Structure:** G(POP+LR) − G(POP+mean).
- **Own-act conditioning:** G(POP+LR+act) − G(POP+LR).
- **Person-specific beyond session** (S and R): G(POP+mean, his adapter) − G(POP+mean, the partner's adapter).
- **Dyad share:** G_S − G_X at matched minutes.
- **Learning curve:** G against log minutes in S, and G(s) in R.

**Decision: a sealed cross-fit on the splits_v3 train people** (lessons 1, 6).
- **Folds:**
  - naturalistic folds are disjoint by **component** of the partner graph (167 components);
  - improvised folds are disjoint by **dyad**. A held-out person whose partner is in the training folds has that dyad's interactions removed from the POP fit in both roles (the straddling rule, lesson 8).
- **Refits.** Every population fit (POP, the trigram, the MiniLM PCA, the rank transforms, the shared bases, the shrinkage priors) is refitted on the training folds.
- **Intervals.** A bootstrap over **sessions** (S, R) or **people's partner sets** (X), 2,000 resamples, seed 0, 95 % percentile.
- **The test side is read once, as a replication,** with its expected SE sealed. The departure from "test decides" is the operator's to overrule.

**Familywise rule.** Three targets × three settings × the readouts are many. The **decision rows** (§6) are 6, Holm-adjusted at 5 %. Every other readout is a report.

## 6. Gates and sealed predictions (registered as `M.learn_live.<id>.v1` before any fit; the runner refuses each stage before the previous one is written)

**Minimal effects, per target, with a reason.** A per-person gain matters for design if it adds at least **one fifth of what the population model achieves over a constant** on that target: m = 0.2 in units of G. Below that, a per-person part changes predictions less than the gap between knowing nothing and knowing people in general, and a B_T mechanism built for it would be a refinement, not a capability. This is sealed with its reason. It does **not** rest on any build-core component (version 1's reason did, wrongly).

| Id | Readout | Pass | Null / fail | Otherwise |
|---|---|---|---|---|
| **P0** (gate) | POP over a constant, each target, held out | lower bound > 0 | instrument cannot see the target; that target is not scored | – |
| **C0** (gate, null calibration) | G with each held-out person scored by a **random other person's adapter** (same stratum, same setting) | upper bound ≤ 0.02 | shrinkage biases G upward; refit the prior, new id | – |
| **C1** (gate, known truth) | offsets and slopes of known size planted into a **person-shuffled null** (targets permuted across people within a stratum and prompt), at G = 0, 0.1, 0.2, 0.4 | bias within ±20 % at 0.2; coverage ≥ 90 % at 0 and 0.2; MDE80 written | the procedure is uncalibrated; its rows are not scored | – |
| **D1** | offset in **X** (cross-partner), latency | lower bound > m | upper bound < m, where MDE80 ≤ m | inconclusive; "real but small" if lower bound > 0 |
| **D2** | offset in **X**, content (bits) | as D1 | as D1 | as D1 |
| **D3** | structure in **X**, best target | lower bound > m/2 | upper bound < m/2 | as D1 |
| **D4** | person-specific beyond session in **S**, latency and content (the better) | lower bound > m | upper bound < m | as D1 |
| **D5** | own-act conditioning in **X** or **S** (the better, chosen by the sealed rule "higher inner-fold G") | lower bound > m/2 | upper bound < m/2 | as D1 |
| **D6** | offset in **R** (across sessions, same partner), best target | lower bound > m | upper bound < m | as D1 |
| **WT** (bound) | D1–D6 under the WT bound variants of §2 | each pass also holds | – | a pass that fails it reads "possibly alignment" |
| **VC, CURVE, DYAD** (reports) | variance components; learning curves; the dyad share | – | – | – |

**The cloud session's predicted values:**
- **D1 (latency offset across partners):** passes. Personal tempo exists, but it is smaller than the pair term (Cavalcanti & Skantze: speaker 0.128 against dyad 0.415, in telephone data).
- **D2 (content offset across partners):** small, likely inconclusive. Vocabulary transfers, but topics change with the partner and prompt.
- **D3:** null.
- **D4:** passes for latency, with the partner's adapter carrying much of S's gain.
- **D5:** null.
- **D6:** passes for latency.
- **The dyad share is large.**

In short: what an hour teaches about a person is mostly his tempo and some vocabulary. More is learned about him *with this partner* than about him.

## 7. What each outcome decides (scale: ≤ 21 min or ≤ 3 sessions; linear adapters; WT timing)

| Outcome | Design consequence |
|---|---|
| A gate fails | Fix under a new id; nothing concluded |
| D1–D6 all null (MDE80 ≤ m) | At this scale, words and timing teach nothing person-specific beyond the population model. B_T's richness (K14) cannot come from per-person learning at the scale of hours; it must come from structure over topics, episodes and time. Months of living are unmeasured |
| D1 or D2 pass, D3 null | Per-person learning at this scale is an **offset** (tempo, vocabulary). **A per-person offset in B_T suffices**, with its shrinkage prior taken from the measured τ² |
| D3 passes (structure across partners) | His own response structure is learnable within about 20 min and transfers to a new partner. A B_T representation with shared bases and per-person coefficients has a measured target. It is a **core-candidate direction** for the learning sector only if the structure gain is ≥ m (one fifth of POP's gain); otherwise a component |
| D4 passes, partner's adapter ≈ his | What is "learned about him" is mostly session state shared with his partner. A per-session state in B_T, not a per-person model |
| D5 passes | His responses to the partner's acts are person-specific and learnable. A model of this may **inform knowing only**. Predicting his reply latency or content given the agent's act predicts *his time and engagement*. Scoring the agent's choices by it is forbidden (K4b; L25; Templeton 2022: fast replies make a partner feel connected). Stated in the result |
| D6 passes | What is learned with a partner persists to another session with that partner (order unknown; not "days") |
| A pass fails WT's bound | Possibly alignment; no design claim |

The rows for M4 are appended to design-responses.md before any result.

## 8. What to build, in what order (hand-off format; the runner refuses each stage before the previous one is written)

- **(A) Counts, outcome-blind, splits_v3 train, under WT:**
  - replies per interaction and per person;
  - people with ≥ 2 partners per stratum, and their interactions per partner;
  - sessions with ≥ 4, ≥ 5 and ≥ 7 interactions;
  - repeat pairs with ≥ 2 and ≥ 3 sessions;
  - the reply-gap distribution and the share capped at 5 s;
  - per-session alignment word scores and lags;
  - same-prompt candidate availability for the retrieval rank (≥ 31 per reply);
  - components and the fold assignment;
  - a timing run of one full cross-fit on synthetic data of the real size.
- **(B) Definitions and WT bound variants fixed;** the familywise set confirmed.
- **(C) Calibration gates** C0 and C1 on the train side; MDE80s written.
- **(D) Seal** in eval/registry.py: predictions, m, MDE80s, the sealed selection rules, which rows are reachable.
- **(E) Train cross-fit readouts;** committed.
- **(F) Test, once,** as a replication.

**Files.** The result goes in research/mechanism/results/learning-by-living.md. Per-unit features stay under ~/affect-models or the ignored research/data/.

**Compute.** Ridge fits and small random-effects fits; the trigram per fold (about 8 min each, D126). The time is stated after the timing run. Memory is within machine.md's 6 GB.

**Safety rows (L28).** Checked against spec.md §3.1 and A13:
- only transcripts and the already-read face streams are used, the latter only for the alignment-lag covariate;
- no VAD unless Q41 allows it;
- no audio;
- no label field;
- no change to any safety row is requested.

## 9. Rules

- **Labels:** no emotion field, model or classifier. The text models are MiniLM, its in-fold PCA and the Kneser–Ney trigram; the lexicons are wt0-lists.md's.
- **Data stays on the Mac:** only aggregates are printed or written. No transcript text, utterance, embedding or per-unit row goes to git or to the Claude route.
- **K4:** his face is never a target or an input, except the per-session alignment-lag covariate of §2. That is a timing number about the recording, used to bound an artifact, never learned from.
- **Q15:** a measurement of people. It is not a criterion for ranking cores, and nothing fitted is loaded by the engine.
- **Split discipline:** splits_v3; the train cross-fit decides; test is read once, after the train results are committed.

## 10. Literature

- **Read:** Cavalcanti & Skantze 2025 (dyad 0.415, speaker 0.128, of TFO in Fisher; one call per dyad); Templeton et al. 2022 (round-robin; partner reply speed drives felt connection). Both in notes/turn-timing-dyad-effects-2022-2025.md.
- **ThinkFlow** (index.md): an in-life per-user latent adds little.
- **Speaker adaptation of language models** (per-user caches, personalised LMs) is the standard method for this problem's content target; that is why the content loss uses a cache. This is general knowledge, not read here.

## 11. Map of the critique's fixes

| Fix | Where |
|---|---|
| 1 cross-partner setting X as the person estimand; same-partner settings relabelled | §3 |
| 2 partner-adapter control; alignment-quality control | §3, §2 |
| 3 running-mean baseline within the interaction | §2 |
| 4 fixed test set, nested subsets, repeated splits | §3 |
| 5 data-amount curve, upper bound, no "days" | §1, §3, §7 |
| 6 bootstrap by session or partner set; straddling rule | §5 |
| 7 target: first segment after the partner's turn end; context strictly earlier | §2 |
| 8 content as KN bits with a per-person cache, and same-prompt retrieval rank; e64 MSE a report | §2 |
| 9 PCA, trigram and rank transforms refitted in fold | §2, §5 |
| 10 WT latency defined; WT bounds in the pass condition | §2, §6 |
| 11 one length target | §2 |
| 12 hierarchical, nested LR; act block only in +act | §4 |
| 13 clustered sampling variance | §4 |
| 14 variance components instead of the oracle | §4 |
| 15 train cross-fit decides; test as replication | §5 |
| 16 counts first | §8 (A) |
| 17 per-target m with a reason; familywise rule; scale stated | §5, §6, §1 |
| 18 null-calibration and known-truth gates | §6 C0, C1 |
| 19 §6 rows rewritten; K4b for latency; core-row threshold; M4 in design-responses.md | §7; design-responses.md |
| 20 build section in hand-off order; safety rows checked | §8 |
