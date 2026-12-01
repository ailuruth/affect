# Riera et al. 2026: "Synchronization and Turn-Taking in Full-Duplex Speech Dialogue Models"
Citation: Pablo Riera, Pablo Brusco, Cristina Kuo, Marcelo Sancinetti, S. R. K. Branavan. "Synchronization and Turn-Taking in Full-Duplex Speech Dialogue Models." arXiv:2605.20356v1, 19 May 2026. Link: https://arxiv.org/abs/2605.20356
Read: arXiv v1 HTML, full paper (4 pages: §3 simulation, CKA synchrony, probing; §4 results; §5 discussion).
Topic: 5, generative models of dyadic face-to-face interaction

## Idea in plain words
Two copies of Moshi are wired to each other at the token level: each one's output audio tokens are the other's input. They hold 100-second role-play conversations (a medical appointment request). The authors then treat the two models like two brains in a hyperscanning study. They measure how similar the two models' final-layer hidden states are at different time lags (linear CKA), under channel noise, decoding biases and fine-tuning. They also train small causal LSTM probes on *delayed* hidden states to predict upcoming turn events, both for the model's own speech ("production") and for the *partner's* speech ("perception").

## Core equations
Linear centred kernel alignment between the two models' activation sequences:
$$\mathrm{CKA}(X,Y)=\frac{\|Y^{\top}X\|_F^2}{\|X^{\top}X\|_F\,\|Y^{\top}Y\|_F}$$
$X,Y\in\mathbb R^{d\times n}$: final temporal-Transformer activations of agent A and agent B over $n$ frames (in the formula as printed); computed with one sequence shifted by a lag.

Causal probe on delayed states:
$$\mathbf y_t=\mathbf W\cdot\mathrm{LSTM}(\mathbf h_{t-\delta})+\mathbf b$$
$\mathbf h_{t-\delta}$: the model's own hidden state $\delta$ ms in the past ($\delta\in\{0,\dots,1920\}$); LSTM hidden size 64; targets: end of inter-pausal unit (IPU, voiced stretch followed by ≥ 80 ms silence), frame-wise; and Hold vs Non-Hold at IPU ends.

Manipulations: token corruption probability on the channel (0.7 makes speech unintelligible); a negative bias on the `<PAD>` logit (speak more readily); default vs fine-tuned checkpoints; 2,880 conversations (about 80 h).

## What it can do that earlier methods could not
- Behavioural duplex benchmarks score timing from audio; this is the first analysis of whether two duplex models' *internal states* couple during interaction, a computational analogue of speaker–listener neural coupling.
- CKA peaks sharply within ±2 s lag (mean peak about 0.5, up to 0.8 in some conversations). With a clean channel the far-lag baseline stays around 0.25; under high noise it falls below 0.1. Synchrony also falls when PAD bias makes the conversation less predictable, and rises when a fine-tuned model is in the pair.
- Probes on the *listener's own* delayed state predict the *partner's* end-of-IPU and hold/shift decisions above chance, and the hold/shift signal decays slowly with delay. The authors caution that the long-delay performance is likely inflated by the homogeneous simulated dialogues. Results are reported as AUC-ROC curves in figures, without tabulated values.

## Compute at inference
- Analysis method: linear CKA is $O(nd^2)$ per lag over a recording; the probes are tiny LSTMs. The simulation is two Moshi 7B instances in lockstep at 12.5 Hz.

## Relevance here
- **Reading the partner through its own body:** this is direct evidence that a model's *own* recurrent state, while listening, carries anticipatory information about the partner's next turn move. The project's premise is to read the partner by simulating them with one's own dynamics; this gives a cheap diagnostic ("probe my own state for your next move") and a coupling metric (lagged CKA between my state and a model of yours) that could be tracked over months.
- Lagged CKA could serve as an online "attunement" variable: how aligned the agent's state trajectory is with its estimate of the partner's, with lag sign showing who leads.
- Caveats: Moshi–Moshi simulations, one scenario, short dialogues, no humans, no faces; probing shows the information is present, not that the model uses it.
