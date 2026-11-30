# Measurement spec: how much can be learned about one person, from his words and timing, within a session and across partners? (version 2.1)

Status: **version 2.1 (2026-11-30).** Version 2 applied all 20 fixes of critique-learning-by-living.md (map in §11). Its spot-check (spot-check-learning-by-living.md) found the main leak and twelve smaller gaps; all are fixed here (§12). **Handed off** as to-test/learning-by-living.md. It is the first of the "next bottleneck" measurements of design-responses.md (M4 there).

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

**Unit.** Each **reply** of his, under WT timing (word-timing-fallback.md, version 2; wt0-lists.md's lists, g_on and g_off) unless Q41 allows VAD. Defined without circularity:
- **The partner's turn end** e: the end of a partner timed word followed by at least 1.0 s (the turn gap, `voice_features.turn_gap_s`) in which the partner has no timed word.
- **His reply:** his first timed word in [e − 1.0 s, e + 5.0 s), and the segment it starts. A reply overlapping the partner's last second has a negative gap and is kept.
- **Excluded:** a turn that is a **backchannel turn** by wt0-lists.md §2 (≤ 3 tokens, all in INTERJ ∪ YES ∪ NO ∪ {<laugh>}). Backchannels said during the partner's speech, before e − 1.0 s, are never replies.
- **Context:** strictly earlier than the reply's first word, minus g_on. No context window overlaps the target (lesson 3).

**Targets** (T-typed only):
- **(i) Content.**
  - **Primary:** bits per word of his reply under the population Kneser–Ney trigram (D126's form, refitted in fold) interpolated with a **per-person cache**: unigram and bigram counts of his own training words. The interpolation weight is fitted on train people. The per-person part is what is learned.
  - **Secondary:** the **retrieval rank** of his true reply among 31 candidates: replies at the same prompt hash and position decile by people who are neither him nor his partner, from the held-out side of the fold. The rank is by cosine to a MiniLM vector predicted by a ridge from his context (POP's content-vector head; per-person parts as in §4). Replies with fewer than 31 such candidates are not scored for this readout; their count is reported. This removes topic residue: all candidates share the prompt.
  - **e64 MSE** is reported only as a report.
- **(ii) Reply latency:** the signed gap from the partner's last timed word to his first timed word, capped at 5 s, rank-normal transformed (fitted in fold).
  - **WT bound variants:** (a) the gap to his first timed token of any kind (wt0-lists.md §1: laughs, fillers, backchannels); (b) the primary latency with his session's mean word score as a covariate.
  - **Alignment check, used only to exclude:** interactions failing wt0-lists.md §3's per-interaction timing check (|median JawDrop lead − population median| > 0.3 s) are dropped from latency targets. Interactions without a usable JawDrop threshold (62.5 %) are kept and counted. No face-derived number enters any model.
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
| **X (cross-partner, primary for "him")** | **4** of his interactions with partner A (about 14 min), chosen at random (seed 0) | all his interactions with partner B, another session | **person**: what transfers to a new partner |
| **S (same partner, same session)** | k of his interactions in a session, k ∈ {1, 2, 4}, nested | a **fixed** held-out set of 3 interactions of that session, chosen once at random (seed 0). The 5 repeats vary only the training subsets | **person + dyad + session**: a data-amount curve and an upper bound |
| **R (same partner, other sessions)** | his interactions with that partner in s sessions, s ∈ {1, 2}, nested | a fixed held-out session with the same partner | **person + dyad**, across sessions; improvised repeat pairs only |

- **Samples** (one per curve):
  - X uses the people with ≥ 2 partners and ≥ 4 interactions with partner A: naturalistic (≤ 91 on train) and improvised, reported per stratum. The naturalistic test side has almost none, so X is not replicated on test; stated.
  - S uses **only sessions with ≥ 7 interactions**, for every k.
  - R uses **only repeat pairs with ≥ 3 sessions**, for every s.
- **Dyad-and-session share.** S − X at matched data amount (k = 4), computed **on the X people only**, so the two compare the same people.
- **Partner-adapter control** (in S and R). His targets are predicted with the *partner's* adapter, fitted on the partner's own replies **in his training interactions only**. That gain measures shared session state: entrainment, shared vocabulary, instrument. It is subtracted in the readout "person-specific beyond session" (§5).

## 4. Models (nested; fitted on train people; adapters per held-out person on his training interactions only)

| Model | Per-person part | Notes |
|---|---|---|
| **POP** | none | latency and length: a ridge from the inputs of §2. Content: the Kneser–Ney trigram over his reply's words (it takes no MiniLM or timing input), plus, for the retrieval rank, a ridge from the inputs to a MiniLM vector |
| **POP+mean** | his offset on each target: a per-person intercept for latency and length; the per-person unigram/bigram cache for content; a per-person intercept vector for the retrieval head | latency and length: empirical-Bayes shrinkage with his sampling variance **clustered by interaction**. Content: the cache's shrinkage *is* its interpolation weight with the trigram, fitted on in-fold people |
| **POP+LR** | POP+mean, plus per-person coefficients on **r = 3 shared bases** of the non-act inputs (his own last turn's 32-d in-fold PCA, position, running means: 36 inputs) | **Estimator:** a reduced-rank random-slope model fitted on in-fold people: per-person slopes β_p = B c_p with B (36 × 3) shared and c_p ~ N(0, Σ_c), by alternating ridge and EM. Held-out people get c_p from their training interactions under that prior. Defined for latency, length and the retrieval head; **not for content bits** (the trigram has no slopes), so D3 is read on latency, length and retrieval only. Nested in POP+mean |
| **POP+LR+act** | POP+LR, plus per-person coefficients on 3 shared bases of the **act inputs** (the partner's last turn's 32-d PCA and its timing: 35 inputs), by the same estimator | nested in POP+LR; the act block enters only here |

**Variance components** (replacing version 1's in-sample oracle). Per target and setting, a random-effects fit of POP's held-out residuals gives:
- the between-person variance τ² of his offset, with an interval;
- the within-person variance σ²;
- the effective units per interaction n_eff.

These predict G(k) = τ² / (τ² + σ²/n_eff) at each data amount, and give the asymptote directly. Reported beside the empirical G.

## 5. Readouts and statistics

**Learning gain** G = (loss(POP) − loss(model)) / (loss(base) − loss(POP)): per target, setting, data amount and model. G is a share of what POP achieves over a per-target base, so it has a scale (fix 17).
- **The base per target:** latency and length, the in-fold population mean (constant); content bits, the in-fold **population unigram**; retrieval, the in-fold population-mean MiniLM vector.
- **Stability.** G is computed only for targets where P0 shows POP's gain over the base is at least 2 % of the base loss. Otherwise the target is reported in absolute loss, with no G.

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
  - improvised folds are assigned by **person** (the largest component holds 187 of 218 people, so components cannot be split). **Person-level exclusion:** every in-fold population fit excludes *all* interactions of every held-out person, in both roles. A held-out person's partners keep their other interactions. This is the straddling rule at the right unit (lesson 8).
- **Refits.** Every population fit is refitted on the training folds: POP, the trigram, the cache interpolation weight, the MiniLM PCA, the rank transforms, the shared bases B and Σ_c, and the shrinkage priors.
- **Intervals.** A bootstrap over **sessions** (S, R) and over **components** for naturalistic X (people for improvised X, whose dyads are then resampled with them), 2,000 resamples, seed 0, 95 % percentile.
- **The test side is read once, as a replication,** with its expected SE sealed. The departure from "test decides" is the operator's to overrule.

**Familywise rule.** The **decision rows** (§6) are 6.
- **Target selection is sealed.** Where a row reads "best target", the target is the one with the higher inner-fold G, and the choice is sealed before the outer readout.
- **Holm on intervals.** Holm is applied to the rows' one-sided pass tests: each row's pass interval is widened to the Holm-adjusted level for its rank by the one-sided p-value against m. Nulls use the unadjusted 95 % upper bound (conservative for a null). Every other readout is a report.

## 6. Gates and sealed predictions (registered as `M.learn_live.<id>.v1`; seal order in §8; the runner refuses each stage before the previous one is written)

**Minimal effects, per target, with a reason.** A per-person gain matters for design if it adds at least **one fifth of what the population model achieves over a constant** on that target: m = 0.2 in units of G. Below that, a per-person part changes predictions less than the gap between knowing nothing and knowing people in general, and a B_T mechanism built for it would be a refinement, not a capability. This is sealed with its reason. It does **not** rest on any build-core component (version 1's reason did, wrongly).

| Id | Readout | Pass | Null / fail | Otherwise |
|---|---|---|---|---|
| **P0** (gate) | POP over the base, each target, held out | lower bound > 0 and gain ≥ 2 % of the base loss | the target gets no G (absolute loss only) | – |
| **C0** (gate, null calibration) | G with each held-out person scored by a random other person's adapter, from the same stratum (naturalistic or improvised) and the same prompt set | the **mean** G over people lies within ±0.02 of the person-shuffled null of C1 at planted 0 | shrinkage biased; refit the prior, new id | – |
| **C1** (gate, known truth) | **person-label permutation:** whole interactions' person labels are permuted within prompt hash and stratum, keeping each interaction's targets with its own contexts, so POP's scale is preserved and person structure is destroyed. Into this null, offsets and slopes of known size are planted for latency, length and the retrieval head, at G = 0, 0.1, 0.2, 0.4. For content bits, a known per-person word bias is planted: each permuted person's replies get extra tokens drawn from a person-specific word list, at rates giving the same G grid | bias within ±20 % at 0.2; coverage ≥ 90 % at 0 and 0.2; MDE80 written | the procedure is uncalibrated; its rows are not scored | – |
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
| D3 passes (structure across partners) | His own response structure is learnable within about 15 min and transfers to a new partner. A B_T representation with shared bases and per-person coefficients has a measured target. It is a **core-candidate direction** for the learning sector only if the structure gain is ≥ m (one fifth of POP's gain); otherwise a component. **Scope (L25 (a)–(c), L27):** such a model of him may shape the agent's *knowing* (how his words move its body, how it reads him, what it recalls). It is never a score for the agent's choices, and never a target the agent optimises |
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
- **(C) Seal, part 1,** in eval/registry.py, before any fit on real targets: the predictions, m, the P0 threshold, the selection rules, the Holm procedure, C0's and C1's pass rules.
- **(D) Gates:** P0 on the train cross-fit (a POP-only fit, no per-person part); C1 on the permuted null; C0 (adapters on real people scored only against *other* people). Then **seal, part 2:** the MDE80s and which rows are reachable.
- **(E) Train cross-fit readouts;** committed.
- **(F) Test, once,** as a replication.

**Files.** The result goes in research/mechanism/results/learning-by-living.md. Per-unit features stay under ~/affect-models or the ignored research/data/.

**Compute.** Ridge fits and small random-effects fits; the trigram per fold (about 8 min each, D126). The time is stated after the timing run. Memory is within machine.md's 6 GB.

**Safety rows (L28).** Checked against spec.md §3.1 and A13:
- only transcripts are modelled; the already-read face streams are used only for the exclusion check;
- no VAD unless Q41 allows it;
- no audio;
- no label field;
- no change to any safety row is requested.

## 9. Rules

- **Labels:** no emotion field, model or classifier. The text models are MiniLM, its in-fold PCA and the Kneser–Ney trigram; the lexicons are wt0-lists.md's.
- **Data stays on the Mac:** only aggregates are printed or written. No transcript text, utterance, embedding or per-unit row goes to git or to the Claude route.
- **K4:** his face is never a target or an input. The JawDrop timing check of §2 only **excludes** interactions; no face-derived number enters any model.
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

## 12. Map of the spot-check's fixes (version 2 → 2.1)

| Fix | Where |
|---|---|
| Person-level exclusion in every in-fold population fit (improvised folds by person) | §5 |
| Seal moved before the gates (seal part 1), MDE80s after (part 2); P0 given a stage | §8 |
| One sample per curve (S: ≥ 7 interactions; R: ≥ 3 sessions); X's data amount (4 interactions); S − X on X people only | §3 |
| Base per target defined; P0 needs a ≥ 2 % gain; no G where POP barely beats the base | §5, §6 |
| Sealed best-target rule; Holm on interval decisions | §5 |
| C1 by person-label permutation within prompt and stratum; a content plant; C0 defined against C1's null | §6 |
| Shared bases as a reduced-rank random-slope model; not defined for content bits | §4 |
| Partner adapter restricted to his training interactions | §3 |
| JawDrop lag only excludes; no face number in any model | §2, §9 |
| Component (naturalistic) or person (improvised) bootstrap for X; X not replicable on naturalistic test | §5, §3 |
| Reply defined without circularity; backchannel turns excluded; context ends g_on before the reply | §2 |
| Retrieval candidates exclude his partner; < 31 not scored; predicting model named | §2 |
| Cache shrinkage = interpolation weight, refitted in fold; KN POP takes no MiniLM inputs | §4, §5 |
| D3's core row scoped to knowing only (L25, L27) | §7 |
