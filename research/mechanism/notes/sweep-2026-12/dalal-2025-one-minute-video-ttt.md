# Dalal, Koceja et al. 2025: "One-Minute Video Generation with Test-Time Training"
Citation: Karan Dalal, Daniel Koceja, Gashon Hussein, Jiarui Xu, Yue Zhao, Youjin Song, Shihao Han, Ka Chun Cheung, Jan Kautz, Carlos Guestrin, Tatsunori Hashimoto, Sanmi Koyejo, Yejin Choi, Yu Sun, Xiaolong Wang. "One-Minute Video Generation with Test-Time Training." CVPR 2025 (stated in the paper). arXiv:2504.05298, submitted 2025-04-07. Link: https://arxiv.org/abs/2504.05298
Read: arXiv HTML: abstract, §1, §2 (TTT layers, learned self-supervised task, TTT-MLP), §3.1–3.3 (gating, bi-direction, local-attention/global-TTT pipeline, fine-tuning recipe), §4.3–4.4 (Elo results, limitations), §6. Kernel details (§3.4–3.5) skimmed.
Topic: 2 — Fast weights and test-time training (learning while running)

## Idea in plain words
A pre-trained video diffusion transformer (CogVideo-X 5B) can only make 3-second clips because full attention over a minute of video (>300k tokens) is too costly. The authors keep attention local to each 3-second segment and add, after each attention layer, a TTT layer that runs over the whole minute. A TTT layer's hidden state is the weight set of a small two-layer MLP. For each incoming token the MLP takes one gradient step on a learned reconstruction task (predict a "value" projection of the token from a "key" projection), so the MLP is trained on the video as it is read. The layers are inserted with a near-zero tanh gate so they don't disturb the pre-trained model at first, and the whole model is then fine-tuned with a context extended in stages from 3 to 63 s.

## Core equations
TTT layer (from Sun et al. 2024, restated here):
$$W_t=W_{t-1}-\eta\,\nabla\ell(W_{t-1};x_t),\qquad \ell(W;x_t)=\big\|f(\theta_K x_t;W)-\theta_V x_t\big\|^2,\qquad z_t=f(\theta_Q x_t;W_t)$$
- $x_t$: input token; $z_t$: output token; $W_t$: fast weights (the hidden state); $\eta$: inner learning rate; $\theta_K,\theta_V,\theta_Q$: key/value/query projections learned in the outer loop (they define *what* self-supervised task is solved at test time). In practice updates are in mini-batches of tokens.

Inner model (TTT-MLP):
$$f(x)=x+\mathrm{LN}\big(f_{\mathrm{MLP}}(x)\big)$$
- $f_{\mathrm{MLP}}$: two-layer MLP, hidden width 4× input, GELU; LN: layer norm (added for stability during TTT).

Insertion into a pre-trained block:
$$\mathrm{gate}(\mathrm{TTT},X;\alpha)=\tanh(\alpha)\otimes\mathrm{TTT}(X)+X,\qquad Z=\mathrm{gate}(\mathrm{TTT},X';\alpha),\quad Z'=\mathrm{gate}(\mathrm{TTT}',Z;\beta),\quad Y=Z'+X$$
- $X'$: output of the (segment-local) self-attention; $\alpha,\beta\in\mathbb{R}^d$ initialised at 0.1; $\mathrm{TTT}'(X)=\mathrm{rev}(\mathrm{TTT}(\mathrm{rev}(X)))$ is the same layer run backward in time (needed because diffusion is non-causal).

## What it can do that earlier methods could not
- One-minute, multi-scene, story-following videos from one model in a single shot. Human evaluation of 100 videos per method: TTT-MLP averaged Elo 1033 vs sliding-window attention 999, Gated DeltaNet 991 and Mamba 2 978. The biggest gains were scene consistency (+38) and motion smoothness (+39).
- The authors' argument: matrix-valued states (Mamba, DeltaNet) cannot compress 300k tokens of dynamic motion; an MLP-valued state can.
- Limits they report: at 18 s (~100k tokens) Gated DeltaNet beat TTT-MLP by 28 Elo, so the neural state only pays off at longer context. TTT-MLP inference is 1.4× and training 2.1× slower than Gated DeltaNet. Artifacts remain. Domain was only ~7 h of Tom and Jerry cartoons.

## Compute at inference
- Constant memory per TTT layer (the MLP weights per head); linear in sequence length. A full-attention minute would be 11× slower at inference and 12× slower to train than local attention.
- Each token (mini-batch) needs a forward and a backward pass through the small inner MLP. That backward is part of the forward pass of the big model and is hand-fused on-chip (Hopper-specific kernel), so it is not ordinary backprop through the whole network.
- Fine-tuning cost: about 50 hours on 256 H100s.

## Relevance here
- Rich internal state / reading the partner: shows that a *neural-network-valued* memory can hold a minute of dynamic visual scene structure (character identity, scene layout) where matrix memories fail. A dyadic face/voice stream at 10 Hz is long in the same sense.
- The insertion trick (tanh gate at 0.1, staged context extension, freezing most of the pre-trained model) is directly reusable for grafting a plastic memory layer onto a frozen pre-trained perception or generation model.
- Caveat: the memory is per sequence (reset for each new video). It is a within-episode memory, not learning across months.
- Caveat: the reported benefit appears only beyond ~100k tokens; for shorter windows, linear-state RNNs were better and cheaper.
