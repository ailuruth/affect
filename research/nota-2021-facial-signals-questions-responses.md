# Nota, Trujillo & Holler 2021: facial signals in questions and responses in face-to-face conversation

N. Nota, J. P. Trujillo, J. Holler. "Facial Signals and Social Actions in Multimodal Face-to-Face Interaction." Brain Sciences 11(8):1017 (2021). doi 10.3390/brainsci11081017. Open access, PMC8392358: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8392358/

**How fully read (2026-11-29):** the PMC full text, all sections (introduction, corpus, annotation, reliability, distribution, clustering, timing, limitations). Figures by caption only. The OSF analysis script was not opened.

## What was measured
- **Corpus.** 34 dyads of Dutch acquaintances (51 women, 17 men, mean age 23), one hour each, seated 90 cm apart: 20 min free talk, 20 min discussing an opinion theme (agreements and disagreements), 20 min planning a joint holiday. Frontal cameras at 25 fps (40-ms frames).
- **Utterances.** 6,778 questions and 4,553 responses, coded holistically by two coders.
- **Facial signals.** 12 signals coded frame by frame by five trained coders, **for the speaker only**, and only when they started or ended within 200 ms of a question or a response. Movements judged non-communicative (swallowing, inhaling, laughter, articulation) were left out. Addressees were not coded.
- Reliability for frowns: agreement 98 %, κ 0.90, but onset timing is "poor" (mean absolute difference 168 ms between coders). Squints κ 0.91, nose wrinkles κ 0.81, pressed lips κ 0.86.

## Key numbers
- **Counts and durations (Table 2).** Eyebrow frowns 1,337 (median 960 ms, IQR 1,320 ms); squints 1,294 (920 ms); nose wrinkles 164 (520 ms); pressed lips 380 (620 ms); mouth corners down 210 (620 ms). For comparison: eyebrow raises 3,138, smiles 3,188, blinks 16,734.
- **Share of utterances carrying a signal.** Frowns in 13 % of questions (856 of 6,778) and 8 % of responses (358 of 4,553). Squints 11 % and 8 %. Nose wrinkles, pressed lips and mouth corners down about 1 % each.
- **Frowns are question markers.** Of frowns in questions or responses, 71 % were in questions. In the decision tree, frowns were the strongest single predictor that an utterance is a question, with or without gaze shifts.
- **Clusters.** Frowns, squints and nose wrinkles form one stable cluster in both questions and responses (multiple correspondence analysis, eight-cluster solution).
- **Timing.** Frowns tended to start **before** the utterance: 53 % of question frowns (median −267 ms for those) and 37 % of response frowns (median −329 ms). Those starting after onset had medians of a few hundred ms (about 440 ms in questions, 680 ms in responses). Most signals started early in the utterance.
- **Rough rate (my arithmetic, not the paper's).** 1,337 frowns over 68 speaker-hours is about 20 per speaker-hour, one every 3 min. At the median duration that is roughly 0.5 % of a speaker's time. This is a lower bound, since only frowns near questions and responses were coded.

## The background it reviews (cited, not measured here)
- Frowns also announce a problem in the topic (Kaukomaa et al. 2014) and, in addressees, signal a need for clarification (Ekman 1979; Chovil; Bavelas).
- The "not-face" (frown, chin raise, pressed lips) marks negation or disagreement (Benitez-Quiroz et al. 2016, read separately).

## Limits
- Descriptive, no inferential tests on distributions. One language, acquaintances, a lab room.
- Speaker signals only, and only near questions and responses. No listener frowns, so nothing on frowns caused by the partner.
- Holistic, meaning-based coding: coders left out movements they judged non-communicative. An automatic AU detector would see more brow lowering.

## Relevance to this design
1. **Brow lowering (BL, AU4) is mostly a conversational signal in real talk.** It marks questions and problems and clusters with lid tightening (squint, LT) and nose wrinkling. The design treats BL and LT as anger, disgust and contempt channels with ceiling 0 toward him (D83) and masks the agent's own learned display on them (D96). The ceiling only blocks partner-caused display, which fits this paper: these frowns belong to the speaker's own utterance. The mask also removes the agent's own question and problem frowns.
2. **The face leads the words.** A speaker's frown often starts about 0.3 s before the utterance. If the agent's own display tied to its own words is ever allowed on these channels, the display may lead the speech by about this much. S50 starts speech at the scoring deadline + 0.35 s, so the text is available that early.
3. **Rate.** About one coded frown every 3 min per speaker, under 1 s each. This is far below the governor's 10-s windows and its one-minute evidence floor, so single conversational frowns are not what the governor measures.

## Verdict: adopt (base rates and timing for brow and lid signals in conversation)
The largest frame-coded study of conversational facial signals found. It gives base rates and lead times. It cannot speak to listeners or to partner-caused frowns.
