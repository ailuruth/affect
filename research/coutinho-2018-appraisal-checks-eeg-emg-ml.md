# Coutinho, Gentsch, van Peer, Scherer & Schuller 2018: can single trials show which appraisal check ran?

E. Coutinho, K. Gentsch, J. van Peer, K. R. Scherer, B. W. Schuller. "Evidence of emotion-antecedent appraisal checks in electroencephalography and facial electromyography." PLoS ONE 13(1):e0189367 (2018). doi 10.1371/journal.pone.0189367. https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0189367

**How fully read (2026-11-29):** the PLOS full text: data sets, preprocessing, features, classifiers, results per check, discussion. The result tables (4–7) read through the text.

## What was measured
- Two existing data sets with EEG (64 channels) and facial EMG (frontalis, corrugator, zygomaticus):
  - Study 1 (van Peer et al.): oddball task with affective pictures, novelty × intrinsic pleasantness, 26 people.
  - Study 2 (Gentsch et al. 2013/2015): gambling task, goal conduciveness, control and power, 24 people.
- Support vector machines, trained on some participants and tested on others, on single trials and on averages of 2–20 trials. Features: band energies and spectral shape over the whole 1.5-s epoch and over sliding windows (EEG 200 ms, EMG 400 ms).

## Key numbers
- **EEG.** Novelty detected well: best unweighted average recall 83.5 % (± 4.2) with all 64 channels and 20-trial averages. Power detected modestly (up to 70.6 % binary). Intrinsic pleasantness, goal conduciveness and control at or barely above chance (about 1 % above).
- **EMG.** **No appraisal check was detected above empirical chance**, for any number of averaged trials, although the same EMG data showed group-level effects with classical averaging.

## Limits
- One feature set and one classifier family; the authors note that features aimed at the known time windows might do better. Person-independent only. Small samples per class after averaging.

## Relevance to this design
1. **Appraisal-driven facial EMG is small per event and person-specific.** The group-average sequence (Gentsch et al. 2015) is real, but a single response does not carry a readable signature across people. A partner does not read the order of appraisal checks off one facial response; he reads the overall display over seconds.
2. **So the timing that matters for the agent's own face is the band, not the order.** Leading or lagging his words by a few hundred ms within the 0.4–1.5-s band is unlikely to be noticed; what the evidence supports is that the display starts after the eliciting word has been heard (by at least about 0.1–0.4 s) and builds over 1–2 s.
3. **For the governor.** A single appraisal-driven response is far too weak and short to move a slope estimate built on 10-s windows and a one-minute floor. Only a consistent relation to his movement over many such events can.

## Verdict: watch (limits what single-event appraisal timing can carry)
