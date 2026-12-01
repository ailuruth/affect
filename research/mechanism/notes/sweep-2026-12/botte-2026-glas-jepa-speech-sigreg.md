# Botté et al. 2026: "GLaS-JEPA: Gaussian-Regularized Speech SSL without Engineered Prediction Targets"
Citation: Gaspard Botté, Séverin Baroudi, Samir Sadok, Francesco Paissan, Thomas Hueber, Xavier Alameda-Pineda, Ricard Marxer, Mirco Ravanelli. "GLaS-JEPA: Gaussian-Regularized Speech SSL without Engineered Prediction Targets." arXiv:2609.37798v1 (29 Sep 2026). Link: https://arxiv.org/abs/2609.37798
Read: arXiv v1 HTML, abstract, §3.1–3.3 (Eqs. 1–2, time-conditional vs marginal SIGReg with the controlled ablation), §4 setup. Results §5 read via abstract only.
Topic: 4 — world models and latent prediction (voice)

## Idea in plain words
Speech self-supervised models (HuBERT, wav2vec 2.0, data2vec) rely on carefully engineered targets: discrete cluster labels, quantisers, or an EMA teacher. GLaS-JEPA drops all of them. One encoder sees the full log-Mel sequence and produces targets; the same encoder sees a version with 200 ms spans masked and must predict the targets at the masked positions (stop-gradient on the targets, no EMA teacher, no separate predictor). Collapse is prevented only by SIGReg on the full-view representations. A key design question is which population SIGReg should test for Gaussianity in temporally correlated speech: per time index across utterances (as LeWorldModel does) or all tokens pooled across times and utterances. Pooling wins.

## Core equations
Views (§3.1): $z=p_\alpha(f_\theta(h))$, $\hat z=p_\alpha(f_\theta(m(h)))$
$h$ acoustic frontend features (80-bin log-Mel, 20 ms latent spacing); $m(\cdot)$ replaces contiguous spans (10 latents = 200 ms, 50% masked) by a learned mask token; $f_\theta$ 8-layer Conformer (57M); $p_\alpha$ token-wise linear projector to a 128-d loss space, discarded after pretraining.

Loss (Eqs. 1–2):
$$\mathcal{L}_{\rm pred}=\frac1{|\mathcal{M}|}\sum_{(b,t)\in\mathcal{M}}\big\|\hat z_{b,t}-\mathrm{sg}(z_{b,t})\big\|_2^2,\qquad \mathcal{L}=(1-\lambda)\mathcal{L}_{\rm pred}+\lambda\,\mathcal{L}_{\rm reg},\ \ \lambda=0.01$$
$\mathcal{M}$ masked (utterance, time) positions; $\mathcal{L}_{\rm reg}$ = SIGReg on the unmasked full-view targets $z$ (its gradient flows only through the full view).

Population choice (§3.3), batch $Z\in\mathbb{R}^{B\times T\times d_p}$:
- time-conditional: regularise $p(z\mid t)$, $T$ penalties each over $B$ utterances (LeWM style);
- marginal: regularise $p(z)$ over all $BT$ tokens (shuffled into groups, or one "full marginal" penalty).

## What it can do that earlier methods could not
- Competitive speech representations from a radically simple recipe: 57M model on LibriSpeech 960 h gives 6.89% WER on frozen-encoder SUPERB ASR and 25.87% CER on slot filling, reported as 43.1% and 22.0% better than the best non-distilled sub-90M baselines (published numbers, not matched re-implementations).
- Controlled ablation (30M model): marginal SIGReg beats time-conditional SIGReg on all tasks: ASR WER 13.99 → 12.24, emotion recognition 57.92 → 58.60%, diarization DER 7.65 → 6.65.

## Compute at inference
Conformer encoder over log-Mel at 50 frames/s after stride; 57M params is real-time on Apple silicon for streaming only if made causal (the model as described is bidirectional over crops of 2–15.6 s). SIGReg is training-only. No test-time backprop.

## Relevance here
- Voice channel of the agent's perception: shows SIGReg alone (no EMA, no codebooks) suffices for speech, including emotion and speaker information; the same objective could be used to keep training a voice encoder on one partner's voice.
- Design rule for any streaming latent with temporal correlation (voice, face, internal state): apply the Gaussianity test to the pooled marginal over time, not per time index; per-index pooling across a small batch underestimates the population.
- Caveat: masked in-sequence prediction (interpolation), not forecasting the future; non-causal encoder; emotion-recognition accuracy (~58% in the small ablation) is modest.
