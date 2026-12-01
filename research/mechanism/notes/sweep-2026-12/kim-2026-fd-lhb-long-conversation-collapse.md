# Kim et al. 2026: "Why Full-Duplex Speech Models Collapse in Long Conversations" (FD-LHB)
Citation: Yeonju Kim, Bella Godiva, Se Jin Park, Yong Man Ro. "Why Full-Duplex Speech Models Collapse in Long Conversations." arXiv:2610.32349v1, 23 Oct 2026. Link: https://arxiv.org/abs/2610.32349
Read: arXiv v1 HTML, §1, §3 (benchmark protocol, failure-mode onset metrics), §4 (diagnosis: anchor eviction, self-reinforcing repetition), §5 (two inference-time fixes), §6 results prose and figure captions.
Topic: 5, generative models of dyadic face-to-face interaction

## Idea in plain words
Full-duplex models emit a token every 80 ms even while listening, so their context fills within minutes. The paper runs five models on hour-long replays of real conversations (CANDOR) and on 20-minute live sessions with an LLM-voiced partner. Every model eventually breaks down into repetition, prolonged silence or gibberish, or runs out of context. For the sliding-window models (Moshi, PersonaPlex), silence and gibberish begin at times proportional to the window length. The cause is that training chunks always start from an empty cache, so the very first KV entry (an "initialisation anchor", computed with no prior state) is always present in training. A sliding window eventually evicts it. Keeping just that one entry prevents gibberish in every tested run. Repetition has a separate cause: recently said words make themselves more likely, which a repetition penalty (rebalanced so it does not just push the model into silence) removes.

## Core equations
Onset regularities (sliding window of length $W$ frames; mean ± sd over runs):
$$t_{\text{silence}}\approx(1.63\pm0.49)\,W,\qquad t_{\text{gibberish}}\approx(2.70\pm0.20)\,W\ \ (\text{conversation}),\ \ (2.54\pm0.19)\,W\ \ (\text{silence-only input})$$
Repetition onset shows no relation to $W$.

Initialisation-Anchor Pinning (IAP): when the cache of size $L$ is full, evict the oldest entry *after* the first one; keep entry 1 in every layer and increment its position index by one per slide, so positions stay contiguous (StreamingLLM instead keeps 4 entries and re-indexes the whole cache).

Duplex Repetition Penalty (DRP), CTRL-style on assistant text logits for any word in the last $N=512$ lexical tokens:
$$\ell_w\leftarrow\begin{cases}\ell_w/\rho,&\ell_w>0\\ \ell_w\cdot\rho,&\ell_w\le0\end{cases}$$
followed by adding one common constant to all word logits so the total word probability equals its pre-penalty value (no relative boost to `<PAD>`/`<EPAD>`). After long mutual silence, the `<PAD>` logit is lowered gradually. Audio streams are untouched.

Repetition is measured as Seq-Rep-4 ≥ 0.30 over 32-word windows; silence as fewer than 3 words per bin for two consecutive bins; gibberish by an LLM judge per one-minute bin.

## What it can do that earlier methods could not
- Existing duplex benchmarks test single turns or a few rounds, too short to expose long-horizon collapse. FD-LHB tests up to 60 min (replay) and 20 min (adaptive).
- Diagnostic sweep: replacing which single cache entry is retained shows that only the 1st entry prevents gibberish; keeping $P\ge1$ initial entries gives identical curves, $P=0$ always reaches gibberish.
- Training-free fixes: gibberish 100% → 0%; repetition 65% → 0% (Moshi) and 90% → 2.5% (PersonaPlex); prolonged silence 100% → 7.5% and 85% → 47.5%.
- Sliding-window models (Moshi, PersonaPlex) use a 3,000-frame window (4 min at 12.5 Hz). Growing-context models Raon-SpeechChat, BayLing-Duplex and Lychee-FD hit context capacity after about 5, 17.5 and 10.9 min, and BayLing-Duplex degrades even before that.

## Compute at inference
- IAP: one retained KV entry per layer and one index update per slide, O(1) extra. DRP: a logit edit over the vocabulary per step. Both are inference-time only, with no retraining and no test-time backprop.

## Relevance here
- **Learning by living / months-long operation:** any always-on recurrent or windowed sequence model that was trained on chunks starting from a fresh state will meet states at deployment that it never saw in training (no anchor, positions beyond the trained range). For the project's 10 Hz state model this predicts drift after a multiple of the training horizon. Either train on long rollouts that include the deployment state distribution, or pin a fixed "origin" anchor.
- Self-reinforcing repetition from recent outputs is the token analogue of an internal state that is fed back its own outputs: positive feedback without decay. It argues for an explicit decay or habituation term on self-generated input.
- Caveats: measured on speech-token models with KV caches; the anchor phenomenon is specific to attention sinks, but the train/deploy-state mismatch it reveals is general. CounselPlex (same authors) attacks the positional side with RPSA.
