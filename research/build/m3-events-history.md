## How the instruments came to these rates

**Attempt 1** (spread = 1.4826 MAD; reference spread a flat prior of 0.1): E-trouble on 56 % of utterances, 7.7 laughs per conversation.
- MAD is near 0 on action-unit channels that rest at 0 most of the time, so every brief movement got the maximum gain.

**Attempt 2** (spread = (q95 − median) / 1.645, D124; same flat prior): E-trouble 18 %, E-need 0.3 %, about one laugh per six conversations.
- The counts moved by orders of magnitude with the spread estimator. The step was stood down: the instruments are in the agent's units, and the prior that set those units was a free number.

**Attempt 3** (D127, 2026-11-29T18:54:28Z): the agent's scale from its own innate display, σ_ref,k = (largest amplitude of Π₀'s rows on channel k) / 2.5.
- Laughs became about 2.3 per conversation and E-need about 2 % of utterances. E-trouble was still 28.5 % with the window's maximum.
- E-trouble is now read as the window's mean, as E-need is: about 4.5 %. The spec's "within 0.5–5 s" allows either reading. **The mean was chosen after seeing the maximum's rate**, because momentary brow raises of attentive listeners cross V 0.4; this is stated, not hidden.
- These are the rates in the table above. They are plausible, not validated. Each instrument is still only movement and words, and the test people are never used to set anything.
