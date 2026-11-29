# Radford, Jozefowicz & Sutskever 2017: a single "sentiment unit" emerges in a byte-level LSTM trained only to predict the next byte of 82 million reviews

Radford, A., Jozefowicz, R. & Sutskever, I. (2017). "Learning to Generate Reviews and Discovering Sentiment." arXiv:1704.01444v2 (6 Apr 2017).

**What I read (2026-11-29):** the arXiv v2 PDF, text-extracted, read in full: abstract, §§1–5 (dataset, model and training, experimental setup, review sentiment, sentiment unit, capacity ceiling, other tasks, generative analysis, discussion), Tables 1–5, figure captions. Figures themselves (histogram, per-character traces) were not seen as images.

## Exact setup
- **Objective:** next-byte prediction (language modelling), no labels.
- **Data:** Amazon product reviews (McAuley et al. 2015), de-duplicated: **82 million reviews, over 38 billion training bytes**, May 1996–July 2014; 1,000 shards.
- **Architecture:** a single-layer multiplicative LSTM with **4,096 units**, weight normalisation. Trained for one epoch, mini-batches of 128 subsequences of length 256, **1 million updates**, Adam (5e-4 decayed linearly to 0). The hidden state persisted across updates within a shard. Four Pascal Titan X GPUs, "approximately one month". 1.12 bits per byte. Parameter count is "approximately as many parameters as there are reviews".
- **Feature:** the final cell state after reading a text (tanh-squashed), with an L1-regularised logistic regression on top.

## What emerged and how it was measured
- Inspecting the L1 weights showed one unit that "directly corresponds to sentiment". On IMDB its final activation is **bimodal**, with clear separation of positive and negative reviews. A threshold on this one unit gives **92.30 %** test accuracy (NB-SVM trigram, supervised: 91.87 %). All 4,096 units give 92.88 %, only 0.58 % more, so "almost all information the model retains that is relevant to sentiment analysis is represented in the very compact form of a single scalar".
- **Online and persistent within a document:** per-character traces show the unit acting "as an online estimate of the local sentiment of the review". It moves with phrases and carries forward.
- **Causal on generation:** fixing the unit at +1 or −1 for all steps generates positive or negative reviews. Negative samples sometimes still contain positive sentences, which the authors attribute to the corpus's over five-to-one ratio of five-star to one-star reviews.
- **Data efficiency for a readout:** on SST binary, 91.8 % (state of the art then 90.2 %); it matches earlier baselines with "as few as a dozen labeled examples". On Yelp there is a "capacity ceiling": only about 1 % gain over four orders of magnitude more labelled data (95.22 % with all 598k).
- **Domain-bound:** strong on in-domain sentiment (MR, CR), no advantage on subjectivity or MPQA, poor on SICK relatedness. The byte-level model attends to the last few sentences, so it is weaker on documents.

## Why it emerged (the authors' account, which they call open)
- "It is possible that sentiment as a conditioning feature has strong predictive capability for language modelling. This is likely since sentiment is such an important component of a review." The LSTM's element-wise gates "may encourage axis-aligned representations". They also stress sensitivity to the training distribution: a books-trained model would not be expected to preserve review sentiment.

## What it implies for an engine where emotion must emerge
- **The condition for emergence is a data-generating process with one dominant latent cause that persists over a sequence.** A review has one writer and one verdict, and every byte is more predictable once the verdict is known. Prediction alone then makes a single slow valence-like coordinate, with no labels and no reward. This is the cleanest evidence that a **predictive objective plus a persistent latent cause** yields a persistent, valenced, causally effective state variable.
- **What it is about:** the *writer's* valence, i.e. a property of the source being predicted. In an engine trained to predict one person's face and words, the analogous unit would track *his* evaluative state. That is the partner-content trap (see liu-2024 note), not the agent's own affect.
- **Scale:** 38 billion bytes and a month of four GPUs, from scratch. My arithmetic, not the paper's: one person talking 3 h a day at about 150 words a minute is about 27k words, or about 150 kB of text a day, about 55 MB a year. That is about 700 times less than this corpus, per year of living. Counted in conversational events (about 10 a minute, L14 of character-reading.md), it is about 0.65 M events a year, five orders of magnitude below 38 G bytes. Emergence from scratch at that scale is not supported by this evidence. Only a readout on a pre-trained predictor is (a dozen labels sufficed here).
- **Architecture matters for *findability*:** gated element-wise recurrences put the variable on one axis. A recurrent engine with multiplicative or gated state could expose an emergent slow variable on a unit, where a rotation-invariant state would bury it.

## Limits
- Post hoc discovery used the labelled datasets (L1 weights on labelled sentiment tasks), so "emergent" means the variable was present and then found with labels. Only one domain (reviews), one model, one run. The persistence time course is not quantified.

## Relation to repo notes
- research/anthropic-emotion-concepts.md: there the emotion vectors are locally scoped, re-computed per token, with continuity carried by attention. Here a recurrent state carries one valence variable forward through a document. The difference is architecture (recurrent state vs attention over context) more than objective.
- tigges-2023-linear-sentiment-direction.md (this folder): the transformer analogue: one direction, plus "summarisation" at punctuation instead of a carried state.
- research/liu-2024-emotion-selectivity-object-cnn.md: the same lesson in vision. Units selective for valence arise from a non-affective objective because valence co-varies with the content predicted.
- research/mechanism/candidates/character-reading.md L9: there the predictability-ranked reduction was the fix for selecting noise. Here prediction training put the most predictive slow variable on one coordinate.
