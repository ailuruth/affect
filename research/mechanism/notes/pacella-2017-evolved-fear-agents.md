# Pacella et al. 2017: "fear" in evolved neural agents is a behavioural strategy over designed fear and clock inputs, not an emergent internal state

Pacella, D., Ponticorvo, M., Gigliotta, O. & Miglino, O. (2017). "Basic emotions and adaptation. A computational and evolutionary model." *PLoS ONE* 12(11):e0187463. doi:10.1371/journal.pone.0187463. PMC5673219. Code: doi:10.5281/zenodo.1037595 (not opened).

**What I read (2026-11-29):** the PMC full text via a fetch tool returning structured notes with short quotes, covering 100,000 of 110,694 characters (all of the main text, Methods, Results, Discussion; the remainder is the reference list). Read as the best available example of the "evolve agents under danger and see if fear emerges" family that a web search surfaced; it is included as a negative case.

## Exact setup
- Simulated iCub-like agent (modified Evorobot), pan-tilt camera on a 400 × 400 px board; each trial shows circular stimuli that are "safe" or "dangerous" (visually identical except in one control condition). Actions: "store" or "discard". Wrong actions give an "electric shock" that costs lifetime steps; trials last T = 1000 steps.
- Network: 49 visual inputs (7 × 7 retina) **plus three hand-specified inputs: a "safe sensation" unit, a "fear sensation" unit (logistic in time, β = 10, α = 3, N = 16) and a "time perception" clock (β = 10, α = 4, T = 1000)**; 20 sigmoid hidden units; 2 motor + 2 action outputs. Variants: feed-forward (ANN), recurrent (RNN), each with or without the clock, and a colour-variant control.
- Genetic algorithm: 100 genotypes, top 20 reproduce, mutation 0.01 % per bit, 5,000 generations, 10 replicate populations per condition; 30 trials × 16 stimuli per evaluation; trial sets switched at generation 2,500.

## What emerged and how it was measured
- Best fitness at generation 5,000: RNN 7.51, ANN 6.94, colour-invariant 5.89, RNN-no-clock 3.39, ANN-no-clock −0.50 (ANOVA F = 24,849, R² = .80).
- Test (1,000 trials, 50/50): RNN about 3 errors per 16 stimuli; feed-forward without the clock fails.
- The "emotional strategy" is read from **behaviour counts in 50-step bins**: a default "store" early, then a switch to a genetically selected pattern. The abstract mentions unit activations, but hidden-unit analysis is deferred to future work.

## What it implies for an engine where emotion must emerge
- Evolution produced a time-dependent decision policy. Nothing persistent, global or valenced was found inside the network, and the "fear" variable was an input the designers wrote. The decisive ingredient was a **clock**: performance collapsed without it. What evolved is timing, and the timing signal was supplied.
- Lesson for this search: calling a behavioural switch "fear" does not show an emergent state. A test of emergence must look inside the network, with a causal manipulation.

## Limits
- Designed emotion inputs; behaviour-only measures; one task; best individual per condition only; no lesion or unit analysis.

## Relation to repo notes
- research/moerland-2018-emotion-rl-survey.md: the same criticism the authors themselves make of earlier models (emotion nodes defined in advance) applies to their own fear and safe units.
- research/anderson-adolphs-2014-emotion-primitives.md: by that note's criteria (persistence, scalability, generalisation, valence, pleiotropy) nothing here is tested.
