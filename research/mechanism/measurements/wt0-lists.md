# Fixed lists and the JawDrop rule for WT0 and the three measurement specs (2026-11-30)

The Mac's partial WT0 (results/face-foretells-words.md, results/history-bottleneck.md, 09:24Z) asked for two things the specs described but did not give:
- the JawDrop threshold;
- the lexicons as lists.

This file gives both. They are written before any readout, from no data. They are sealed with each spec's predictions.

**What may change before sealing, and how:**
- only to fix a tokenisation clash found in the outcome-blind counts;
- each change is recorded in the result file with its count.

**Rules:**
- these are fixed lists and one fixed rule, never a classifier;
- no emotion or sentiment words are used as labels;
- the tool holds the lists as constants.

## 1. Token normalisation (applied before every lookup)

- Lower-case.
- Strip leading and trailing punctuation. Keep internal apostrophes and hyphens.
- Map the backchannel variants:
  - {mhm, mm-hmm, mmhmm, mm-hm, mmhm, mhmm, uh-huh, uhhuh, uh-hu} → `mhm`;
  - {mm, mmm, mmmm} → `mm`;
  - {hm, hmm, hmmm} → `hmm`;
  - {ok, okay, k} → `okay`;
  - {yeah, yea, yah, ya} → `yeah`.
- **Laugh tokens:** a token matching `^(ha){2,}h?$`, `^(he){2,}$`, `^(hi){2,}$`, `^lol$`, or the two-token sequence "ha ha" is mapped to `<laugh>`. The Mac found no bracketed non-speech tokens, so these written laughs are the only laugh words.

## 2. Lists

**INTERJ (interjections and fillers):** mm, hmm, mhm, oh, ah, aw, wow, ooh, uh, um, er, huh, whoa, eh.

**YES:** yes, yeah, yep, yup, sure, right, exactly, totally, absolutely, definitely, true, correct, indeed, agreed, okay, mhm.

**NO:** no, nope, nah, naw.

**POLARITY** (spec face-foretells-words, the S2 subset: an onset is *removed* if words 1–3 contain any of these):
- **Single words:** YES ∪ NO, plus: really, maybe, probably, never, not.
- **Phrases**, matched on consecutive tokens starting at word 1, 2 or 3:
  - of course;
  - not really;
  - not at all;
  - not sure;
  - i don't think so;
  - i think so;
  - i agree;
  - i disagree;
  - i don't know;
  - i guess;
  - that's right;
  - that's true;
  - me too;
  - me neither;
  - kind of;
  - sort of;
  - why not;
  - for sure.

**Opening class** (spec face-foretells-words). Read from the first word, with the first match winning:
1. `<laugh>`;
2. YES;
3. NO;
4. INTERJ: **backchannel**;
5. otherwise **other**.

**Backchannel turn** (all specs' type filter). The person's turn, from the onset to the partner's next timed word, is a backchannel turn if both hold:
- it has at most 3 tokens;
- every token is in INTERJ ∪ YES ∪ NO ∪ {`<laugh>`}.

Backchannel turns are not turn-taking replies. The face spec drops them as units; history-bottleneck reports them as their own type.

**GREET_CLOSE** (spec history-bottleneck, H4: utterances excluded from return matching). An utterance is excluded if both hold:
- it has fewer than 8 tokens;
- it contains any of these phrases: hi, hello, hey, nice to meet you, how are you, how's it going, good morning, good afternoon, good evening, bye, goodbye, see you, take care, thank you, thanks, nice talking, nice to talk, it was nice, have a good.

**Content word** (spec history-bottleneck, H4: "at least 4 content words"). A token is a content word if all hold:
- it is alphabetic after normalisation, apostrophes and hyphens allowed;
- it is at least 3 characters long;
- it is not `<laugh>`;
- it is not in INTERJ ∪ YES ∪ NO ∪ STOP.

**STOP** is the NLTK English stopword list (179 words; nltk 3.8, `stopwords.words('english')`), copied verbatim into the tool as a constant. NLTK is not imported at run time.

## 3. The JawDrop rule (g_on, g_off and the face spec's timing check)

**Signal:** the person's JawDrop, the AU_MAP code JO. It is taken at 30 Hz where the reduced store keeps it, otherwise at 10 Hz. The resolution used is stated in the result.

**Threshold, per person and interaction.** θ_J = the midpoint between two medians over the whole interaction:
- the person's JawDrop median over WT-silent frames;
- their JawDrop median over WT-speech frames.

Interactions where the two medians differ by less than 0.05 on the person's own scale have no usable threshold. They are counted and skipped for g_on, g_off and the timing check.
- **Why outcome-blind:** it uses the person's own articulation over the whole interaction. It uses no readout and no word content.
- In the history and partner specs, speaking frames are never targets, so the frames it reads are not the frames those specs score.

**Rise and lead.**
- For each turn-taking reply onset, the rise is the **last upward crossing** of θ_J in [−1.5 s, +0.5 s] around the start of the first timed word.
- Lead = word start − rise. It is positive when the jaw opens first.
- No crossing: the onset is "no rise" and counted.

**Fall and trail.**
- For each turn end (last timed word before the partner's next timed word, or before ≥ 1 s of WT silence), the fall is the **first downward crossing** of θ_J in [−0.5 s, +1.5 s] around the end of that word.
- Trail = fall − word end.

**g_on and g_off** (amendment WT §2):
- g_on = the 90th percentile of the lead over train onsets, clipped to [0.3, 1.0] s;
- g_off = the 90th percentile of the trail over train turn ends, clipped to [0.3, 1.0] s;
- also report the medians, and the "no rise" and "no fall" shares.

**Timing check, per interaction** (face-foretells-words §2, clarified). The jaw normally opens some 0.1–0.3 s before the first sound. So a fixed zero reference would drop well-aligned interactions.
- The interaction is dropped if |its median lead − the train population's median lead| > 0.3 s, taken over its onsets with a rise.
- Interactions with fewer than 3 onsets with a rise are kept, and counted.
- As before, the check is never applied per onset.

## 4. What the Mac can now finish in WT0

With §1–§3 in hand:
- g_on and g_off;
- the timing-check drop share;
- unit types (backchannel turns, turn-taking replies, continuations, pre-silence) per spec;
- the opening-class and polarity shares;
- return-unit counts at candidate θ for history-bottleneck's H4;
- the face-laugh share;
- the projected test-onset count for face-foretells-words after the type filter, against its ~2,500 floor.

The silence counts are then redone with the derived g_on and g_off in place of the defaults.

## 5. Note on the partial counts already in

- **Transcript bleed is small:** 0.36 % of words. WT's own speech intervals are not meaningfully contaminated by the partner's words.
- **Untimed segments are few:** 1.6 %, adding 0.5 % to speech time.
- **No non-speech tokens exist.** So laughter is never transcribed as a marked token. It reaches WT only as written laughs (§1), if at all, so undetected laughter is the main residual risk. That confirms WT §3's choice of the laugh-excluded and articulator-dropped bounds.
- **Onset count:** about 6,800 projected test onsets before the type filter. That leaves room above the ~2,500 floor for the filter to remove about 60 %.

## 6. After the Mac's WT0 with these lists (written after reading results/*.md at 09:45Z; outcome-blind counts only)

**θ_J reading confirmed.** "WT-silent frames" for θ_J means frames outside the WT speech intervals, with no guard. That is the Mac's reading, and it is the one meant: the guards are what θ_J derives.

**g_on = 0.635 s and g_off = 0.647 s are adopted** as derived. They replace the defaults in every spec.
- They come from the 37.5 % of person-interactions with a usable threshold. Those are people whose jaw clearly separates speech from silence.
- A 90th-percentile guard taken from the clearer articulators is the conservative choice. Unclear articulators carry less articulation into a window, not more.
- The 62.5 % without a usable threshold are kept. The timing check cannot judge them, and that share is stated in each result.
- **No rule change.** The 0.05 floor stays as written: it was set before the counts, and changing it now would only move which interactions the timing check can judge.

**The median rise follows the first word's start by 0.07 s.**
- Forced alignment probably starts words at the first acoustic energy (an onset consonant or an in-breath), and the midpoint crossing comes as the jaw is already opening.
- This makes the per-interaction check *relative to the population median* (§3) the right form. It dropped 310 interactions.

**face-foretells-words is feasible under WT.**
- About 4,578 projected test units, and 3,476 in the polarity-removed subset. Both are above the ~2,500 floor.
- On train: 30,586 naturalistic and 53,641 improvised units.
- A face-laugh onset falls in 0.66 % of windows, so laughs before speaking are rare at this grain.

**history-bottleneck: the unit count used the wrong unit (to redo).**
- The Mac counted **his turn ends** followed by listener silence. That is only the pre-silence type: he stops and she stays silent, a mutual silence. Hence 11,591 on train.
- The spec's unit (history-bottleneck §2) is the end of **each of his transcript segments**: each JSONL segment line, *including those after which he goes on talking*. The critique expected continuations to be the majority.
- **To count:** every segment end of his with:
  - the listener not speaking at end(u_n);
  - no listener WT speech on [end(u_n), end(u_n) + 5.0 s + g_on);
  - listener silence for g_off before end(u_n);
  - at least 2 s of listening-only baseline.
- Report by type: continuation (his next timed word within the turn), turn-taking, and pre-silence.
- **If continuation-inclusive units are still under about 40,000 naturalistic train units,** P1's MDE80 will likely exceed m, and the spec's inconclusive-by-design branch applies. Say so before sealing.

**STOP**, verbatim. These are the 179 words of nltk 3.8's English list, held in the tool as a constant:

i me my myself we our ours ourselves you you're you've you'll you'd your yours yourself yourselves he him his himself she she's her hers herself it it's its itself they them their theirs themselves what which who whom this that that'll these those am is are was were be been being have has had having do does did doing a an the and but if or because as until while of at by for with about against between into through during before after above below to from up down in out on off over under again further then once here there when where why how all any both each few more most other some such no nor not only own same so than too very s t can will just don don't should should've now d ll m o re ve y ain aren aren't couldn couldn't didn didn't doesn doesn't hadn hadn't hasn hasn't haven haven't isn isn't ma mightn mightn't mustn mustn't needn needn't shan shan't shouldn shouldn't wasn wasn't weren weren't won won't wouldn wouldn't

**H4 candidate θ.** For each θ ∈ {0.5, 0.6, 0.7, 0.8}, count the return units on train: e64 cosine ≥ θ to an earlier utterance of his at least 3 min back, with both utterances having ≥ 4 content words and neither in GREET_CLOSE. θ is then fixed as the smallest value whose matched pairs are not dominated by repeated stock phrases. The count reports the share of pairs whose content-word sets overlap by at least 2 words; at least half must. The seal records the choice.
