# Nagano et al. 2026: "DyaPlex: Full-Duplex Speech-Motion Model for Dyadic Interaction"
Citation: Koki Nagano, Hongyu Liu, Seonwook Park, Tianye Li, Amrita Mazumdar, Christian Jacobsen, Shengze Wang, Michael Stengel, Rajarshi Roy, Ka Chun Cheung, Simon See, Shalini De Mello. "DyaPlex: Full-Duplex Speech-Motion Model for Dyadic Interaction." arXiv:2606.03874v1, 2 Jun 2026 (NVIDIA). Link: https://arxiv.org/abs/2606.03874
Read: arXiv v1 HTML, §3 (PersonaPlex tower, part-based RVQ-VAE), §4 (hidden-state extraction, motion tower, objective, streaming inference) in full, §5 setup, results, ablations and runtime.
Topic: 5, generative models of dyadic face-to-face interaction

## Idea in plain words
DyaPlex adds a body (and optionally face) "motion tower" next to a **frozen** full-duplex speech model, PersonaPlex (Moshi-based, 32 layers, 4096 wide). Both towers run at 12.5 Hz. The motion tower is a 32-layer causal Transformer paired one-to-one with PersonaPlex's layers. In each block it cross-attends to the corresponding PersonaPlex layer's residual stream, with a rotary position that aligns each motion frame to its concurrent speech frame. Both people's motion tokens are interleaved in one sequence ([A], A's 22 codes, [B], B's 22 codes, next frame ...). One autoregressive prior therefore models both bodies, and at deployment the observed partner's tokens are written into the [A] slots while only the agent's [B] slots are sampled. It is trained on about 3,400 h of Seamless Interaction.

## Core equations
Dyadic interleaving and frame-aligned positions:
$$\mathbf M=\big[\mathtt{[A]},\mathbf m^{A}_1,\mathtt{[B]},\mathbf m^{B}_1,\ \mathtt{[A]},\mathbf m^{A}_2,\mathtt{[B]},\mathbf m^{B}_2,\dots\big],\qquad q_{\text{pos}}(t)=\lfloor t/L_{\text{step}}\rfloor,\ L_{\text{step}}=2(K+1)=46$$
$\mathbf m_t\in\{1..4096\}^{K}$, $K=22$ codes per frame (18 body, 4 face) from a causal part-based RVQ-VAE with four disjoint 1024-code bands.

Time-aligned speech-motion cross-attention at block $\ell$:
$$\tilde{\mathbf q}_t=\mathrm{RoPE}(\mathbf W^\ell_q\mathbf h_t,\,q_{\text{pos}}(t)),\quad \tilde{\mathbf k}_s=\mathrm{RoPE}(\mathbf W^\ell_k\mathcal H_\ell[s],\,s),\quad \mathrm{XAttn}^\ell(\mathbf h_t)=\mathrm{Attention}(\tilde{\mathbf q}_t,\tilde{\mathbf K}_\ell,\mathbf W^\ell_v\mathcal H_\ell),\quad M_{t,s}=\mathbb 1[s\le q_{\text{pos}}(t)]$$
$\mathcal H_\ell\in\mathbb R^{T\times4096}$: frozen PersonaPlex residual stream after block $\ell$; $s$: speech frame index; the mask keeps it causal. Since RoPE depends only on $q_{\text{pos}}(t)-s$, attending to the concurrent frame is an easy solution.

Objective:
$$\mathcal L=-\sum_{t\in\mathcal S}\log p_\theta(x_{t+1}\mid x_{\le t};\{\mathcal H_\ell\})+\beta\,\mathcal L_{\text{VA}},\qquad \beta=0.01$$
Out-of-band logits are masked to $-\infty$; $\mathcal L_{\text{VA}}$: binary cross-entropy of a linear speaking/listening head.

Partner-dependence metric:
$$\Delta_{\text{User}}=\frac{\mathrm{P\text{-}FD}_{\text{shuffled}}-\mathrm{P\text{-}FD}_{\text{matched}}}{\mathrm{P\text{-}FD}_{\text{matched}}}$$
the relative gain in paired Fréchet distance when the true partner motion is supplied instead of a shuffled one.

## What it can do that earlier methods could not
- Audio2Photoreal and DualTalk are offline and do not perceive partner body motion as a streaming input; SARAH perceives only the partner's floor position. DyaPlex is causal end to end (partner audio → PersonaPlex → motion tower → SMPL-X), sees the partner's full body tokens, and generates both people from one prior.
- Seamless test (teacher-forced speech states): removing partner perception worsens FGD 5.6→39 and P-FD 7.3→41; $\Delta_{\text{User}}=+31\%$. Removing cross-attention or its RoPE degrades beat alignment. User study (32 people): preferred over DualTalk 97.5% and over Audio2Photoreal 66.3%; preferred even over ground truth 29.4% of the time.

## Compute at inference
- On one RTX A6000 Ada at 12.5 Hz: PersonaPlex 30 ms/frame, RVQ decoder 0.8 ms, motion tower 173 ms/frame with a 4096-token context, which is too slow. Cutting motion context to 1024 tokens (1.8 s) while keeping 7.1 s of speech context gives 80 ms/frame, which is real time. Autoregressive over 46 tokens per frame, so motion cost scales with codes × people. Trained on 64 H100s. No test-time backprop.

## Relevance here
- **Reading the partner through its own body:** a single autoregressive prior over both people's interleaved motion codes, used by writing the observed partner into its slots and sampling one's own slots, is the token-level version of "simulate the partner with my own dynamics". The same network would also predict the partner's next motion if sampled at [A].
- $\Delta_{\text{User}}$ (shuffled-partner control) is a cheap, general test of whether any model actually uses the partner. The project should apply it to its own partner-reading channels.
- Caveats: needs white-box per-layer access to a 7B speech model; 46 sequential token predictions per 80 ms is heavy; the body-only base model is evaluated, the face variant only qualitatively.
