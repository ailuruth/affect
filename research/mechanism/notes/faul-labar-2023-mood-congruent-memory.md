# Faul & LaBar 2023: mood-congruent memory revisited

Faul, L. & LaBar, K. S. "Mood-Congruent Memory Revisited." *Psychological Review* 130(6), 1421–1456 (2023; online Oct 2022). doi:10.1037/rev0000394. Author manuscript PMC10076454: https://pmc.ncbi.nlm.nih.gov/articles/PMC10076454/

**What I read (2026-11-29):** the PMC author manuscript in full: Abstract through Conclusions, Figures 1–3 captions, the in-text Tables 1–2 (study methods). Not read: the Supplementary Tables S1–S2 (a .docx listing every experiment) and the reference list.

**Bower 1981 ("Mood and memory", *American Psychologist* 36:129–148, doi:10.1037/0003-066X.36.2.129) was not reachable:** paywalled at APA, no open copy found; Springer PDFs of Bower & Mayer 1985 also returned an access page. Everything below about Bower's theory is Faul & LaBar's description of it, not Bower's text.

## The object

- **Two phenomena, kept apart.**
  - *Mood-dependent memory*: events are better recalled when the mood at retrieval matches the mood at encoding, regardless of the events' own valence (encoding specificity, with mood as context). Strongest with free recall, sparse external cues, self-generated events and longer delays (Eich 1995, as cited).
  - *Mood-congruent memory (MCM)*: mood selectively favours encoding, consolidation or retrieval of material whose affective tone matches the mood, at a single time point.
- **Bower's associative network** (as described, Fig. 1B): affect states are nodes linked to expressive behaviours, autonomic responses, verbal labels and memories of congruent events; activating a mood node spreads activation along links and lowers retrieval thresholds of linked items; opposing affects inhibit each other. Four hypotheses: mood-dependent retrieval; retrieval congruency ("mood enhances emotionally congruent thoughts, judgments, and associations"); encoding congruency; effect scales with intensity.
- **Alternatives reviewed:** affect-as-information (mood is used directly as evidence for judgements, especially when its source is unattributed; Schwarz & Clore 1983 weather study: the effect on life satisfaction disappears when attention is drawn to the weather); Fiedler's dual-force model (positive mood → assimilative, generative processing; negative → accommodative, item-specific); Forgas's Affect Infusion Model (mood infuses judgement and memory in heuristic and substantive, i.e. constructive, processing; not in direct-access or motivated processing such as mood repair); constructionist views (affect is not a node but emerges, Feldman Barrett).
- **The authors' own proposal:** "mood as a filter of the emotional past" — mood acts at consolidation and reconsolidation, prioritizing congruent and deprioritizing incongruent traces (amygdala–hippocampal and LC–NE priority mechanisms), as well as at encoding and retrieval.

## Key results with numbers

- **Older reviews:** Blaney 1986: 25 of 29 mood-induction articles reported MCM. Matt et al. 1992 meta-analysis: recall shifts from a positivity bias (nondepressed) to symmetry (subclinical) to a negativity bias (clinically depressed or induced sad mood); induced negative mood bias quantitatively similar to clinical depression.
- **This systematic review:** 702 unique articles screened → 65 + 13 included; 48 encoding–retrieval articles, 34 autobiographical (4 both).
  - Encoding–retrieval: MCM for at least one mood in 41 of 66 experiments; recognition d′ advantage for congruent items 0.85–1.17; free recall +5% to +30% for congruent items; 24 experiments (15 articles) null, mostly passive encoding or weak inductions.
  - Autobiographical: MCM in 20 of 54 experiments, MCM plus incongruent effects with moderators in 17, only mood-incongruent recall in 8, null in 9. Sad mood made recalling a negative autobiographical memory > 3.5× more likely (Knight et al. 2002); congruent-vs-incongruent proportion differences .07–.156.
- **Moderators:** self-referential processing strengthens MCM (Nasby 1994, 1996: only adjectives rated as describing the self); trait negative affect and low self-esteem strengthen it; high self-esteem, emotion-regulation ability and reappraisal shift recall to *mood-incongruent* (mood repair). Instructions to ruminate produce MCM; instructions to reflect and regulate produce incongruent recall. Cue words related to the mood's cause produce MCM; unrelated cues produce incongruent recall (Sakaki 2007).
- **Specificity beyond valence:** fear vs anger (matched on valence and arousal) each raise false recall of their own lures (Bland et al. 2016). An arousal induction by exercise produced no bias (Varner & Ellis 1998). MCM is "more specific to matches in valence than arousal" and can be category-specific.
- **False memory:** mood raises confident ("remember") false recognition of congruent lures in DRM; persists after one week (Knott & Thorley 2014). Mood can increase sensitivity to congruent content without a true memory advantage.
- **Asymmetry:** no systematic positive/negative asymmetry in recent encoding–retrieval studies (11 of 19 papers found both).
- **Timing:** inductions fade within minutes (film, music, autobiographical recall); few studies test ≥ 24 h; post-encoding positive mood 10 minutes after recalling a negative memory reduced negative details a week and a month later (Piñeyro et al. 2018), suggesting reconsolidation.
- **Neural:** sgACC (positive) and right lateral OFC (negative) reactivated at encoding and congruent retrieval (Lewis et al. 2005); left OFC for MCM in sad mood (Fitzgerald et al. 2011); medial PFC TMS reduced next-day false recognition of negative lures (Bovy et al. 2020); N400 smaller for congruent content (more efficient semantic processing).

## Answer to the brief's question: is body-state-keyed retrieval of one's own past episodes how human mood shapes thought and speech?

Partly, and not alone.
- **Yes, as one route.** Mood biases which autobiographical episodes come to mind (up to 3.5× for negative memories in sad mood), biases self-referential encoding, and shifts the felt valence of whatever is recalled. In Bower's account the same spreading activation reaches "verbal labels", expressive behaviour and judgements, so retrieval and speech share one mechanism. Self-relevance is the strongest moderator, which fits an agent retrieving *its own* episodes.
- **No, not as the only route.** (1) Affect-as-information: mood can enter judgement directly, without retrieval, and is removed when its source is attributed. (2) Processing style: mood changes *how* information is processed (assimilative vs accommodative, generative vs item-specific), not only *what* is retrieved. (3) Regulation: a regulated mind often retrieves mood-*incongruent* episodes; congruent-only retrieval is the pattern of rumination and low self-esteem, and in depression it maintains the mood. (4) Effects need constructive tasks; direct-access answers show little infusion. (5) The review's own emphasis is that mood acts across encoding, consolidation and reconsolidation, so what is in the store has already been filtered by past moods.
- **Retrieval must be keyed by the state, and the key must be more than valence.** Discrete-mood specificity (fear vs anger) and the weak role of arousal alone argue for a multidimensional key, which fits a rich engine state better than a valence scalar.

## What it offers for coupling a continuous state to Claude, text in / text out

1. **The human precedent for the existing C4 channel is real but conditional.** State-keyed retrieval of own verbatim episodes is a faithful analogue of MCM's retrieval-congruency route. It should be keyed on the full state (not on a valence index), be self-referential (the agent's own episodes with this person), and act on constructive, open-ended replies (where AIM predicts infusion), not on factual answers.
2. **A second, independent route the engine lacks: processing style.** The dual-force and AIM findings say mood changes the mode of processing. Under the subscription, the only text-free handles on mode are effort level and model (C5) and the shape of the context (many short items vs few long ones; generative vs constrained prompts). This is a principled reason to couple state to effort, independent of retrieval.
3. **Regulation reverses retrieval.** A human-like engine needs a regulatory term that can switch retrieval to *incongruent* episodes when the state is aversive and the agent has regulatory capacity, and that flips back to congruent under rumination-like conditions. Congruent-only retrieval is a model of depression's maintenance loop, not of healthy mood.
4. **The store should be filtered at consolidation, not only at retrieval.** "Mood as a filter of the emotional past": what gets consolidated, and how a reactivated memory is re-stored, depends on the mood at that time. For the engine: a replay step that re-weights stored episodes by the state at replay (with the attendant lock-in risk).
5. **False memory is a warning.** Mood produces confident recall of congruent things that never happened. An engine must retrieve verbatim records only; any generated summary of the past would inherit this bias.

## What it cannot do

- It is a qualitative systematic review, no meta-analytic effect size; most studies test memory minutes after encoding with word lists; inductions are weak and short-lived.
- It says nothing about speech production or conversational style directly; the link from MCM to how people talk runs through judgement and recall tasks.
- Neural evidence is thin (a handful of studies, same-day tests).

## Relation to existing repo notes

- Bears on park-2023-generative-agents-retrieval.md (§"mood-congruent recall") and llm-coupling-synthesis.md §4.1: confirms congruent recall as a human mechanism but adds the incongruent, regulatory route and the processing-style route.
- Links to mcgaugh-2004-amygdala-modulates-consolidation.md, nader-2000-hardt-2009-reconsolidation.md, redondo-morris-2011-synaptic-tagging-capture.md and memory-replay-synthesis.md (consolidation-time filtering); to barrett-constructed-emotion.md (the constructionist objection to nodes); to fredrickson-2001-broaden-and-build.md (processing scope).

## Verdict

Adopt as the human evidence that state-keyed retrieval of one's own episodes is one real route by which mood shapes thought, strongest for self-referential, constructive tasks and keyed by discrete state, not just valence. Do not adopt it as the whole mechanism: mood also changes processing style directly, and healthy regulation produces mood-incongruent retrieval. An engine whose only state-to-Claude channel is congruent retrieval would model rumination.
