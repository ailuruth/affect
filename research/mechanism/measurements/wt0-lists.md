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
