# Gladstone et al. 2025: "Energy-Based Transformers are Scalable Learners and Thinkers"
Citation: Alexi Gladstone, Ganesh Nanduru, Md Mofijul Islam, Peixuan Han, Hyeonjeong Ha, Aman Chadha, Yilun Du, Heng Ji, Jundong Li, Tariq Iqbal. "Energy-Based Transformers are Scalable Learners and Thinkers." arXiv:2507.02092v1 (2 Jul 2025). Link: https://arxiv.org/abs/2507.02092
Read: arXiv v1 HTML: abstract, §3 (Algorithms 1–2, Eqs. 1–2, landscape regularisation), §4.1.2–4.1.3 (thinking scalability, OOD, Table 3, uncertainty Fig. 8), §4.2 (video), limitations. Appendices C/H not read.
Topic: 1 — new sequence and memory primitives beyond softmax attention

## Idea in plain words
Instead of a network that outputs a prediction in one forward pass, an Energy-Based Transformer (EBT) outputs a single scalar "energy" scoring how compatible a candidate prediction is with the context. To predict, it starts from a random guess and does gradient descent on the candidate to lower the energy; training backpropagates the final prediction error through those descent steps (second-order gradients via Hessian-vector products), which shapes the energy landscape so that descent reaches the right answer. "Thinking longer" is simply more descent steps, and "self-verification" is generating several candidates and keeping the lowest-energy one — both available on every token, in any modality, without extra supervision. The energy at convergence also acts as a learned uncertainty signal: easy tokens or clear video frames settle at low energy, hard ones stay high.

## Core equations
Prediction by energy descent (Eq. 1, Algorithm 1) and with Langevin noise (Eq. 2):
$$\hat y_{i+1}=\hat y_i-\alpha\,\nabla_{\hat y_i}E_\theta(x,\hat y_i)\,(+\eta_i),\qquad \eta_i\sim\mathcal N(0,\sigma),\qquad \hat y_0\sim\mathcal N(0,I)$$
$x$ context; $\hat y_i$ candidate prediction (for text: a distribution/embedding over the next token; for video: a VAE latent of the next frame); $E_\theta$ scalar energy computed by a transformer; $\alpha$ step size (randomised during training); $N$ steps.

Training loss: $\mathcal L=J(\hat y_N,y)$ (cross-entropy for text, smooth-L1/MSE for images), backpropagated through all $N$ steps (gradients of gradients).

Inference with verification (Algorithm 2): run $M$ chains, return $\hat y^*=\arg\min_jE_\theta(x,\hat y_{N,j})$.

Probabilistic reading: $p_\theta(x,\hat y)\propto e^{-E_\theta(x,\hat y)}$ (unnormalised).

## What it can do that earlier methods could not
- Per-prediction "System 2" compute from unsupervised pretraining alone: on out-of-distribution text, more forward passes improve EBT perplexity by up to 29% where a Transformer++ cannot improve per token (Fig. 6a); BoN-5 self-verification gains grow from 4–8% to 10–14% with more training data.
- Gains from thinking grow roughly linearly with how out-of-distribution the data is (Fig. 7).
- Scaling: up to 35% faster scaling rate than Transformer++ in data, batch, parameters, FLOPs, depth (text); >33% faster in video next-frame prediction (SSv2, VAE latents).
- Better downstream despite worse pretraining perplexity (Table 3: pretrain 33.43 vs 31.36; GSM8K 43.3 vs 49.6, BB Dyck 125.3 vs 131.5, lower is better), and beats DiT on image denoising with 99% fewer forward passes.
- Ablation: randomising step size is critical; without it thinking gains nearly vanish.
- Limits stated by authors: extra hyperparameters, unstable if poorly set, more compute in training and inference, ≤800M parameters tested, trouble with many-mode distributions (convex-landscape assumption).

## Compute at inference
Each "thinking" step = one forward + one backward pass of the energy network with respect to the candidate (≈2–3× a forward pass); $N$ steps × $M$ candidates. Needs autodiff at test time (gradients w.r.t. the candidate, not the weights; no weight update). Not recurrent across time by itself (it is a transformer over the context), though the paper lists recurrent EBMs as future work. For a small energy head over a low-dimensional internal state (tens of dimensions), a few descent steps per 100 ms tick are cheap on a Mac.

## Relevance here
- Rich internal state: an energy function over (context, candidate internal/partner state) turns state inference into settling — a natural fit for "the state the agent settles into given what it perceives", with settling time and residual energy as readable variables (uncertainty, effort, conflict).
- Reading the partner through its own body: the candidate $\hat y$ could be the agent's own simulated bodily state when "being" the partner; energy = how well that simulation explains the observed face/voice; descent = simulating until it fits.
- Time-varying compute: at 10 Hz the agent can take 1 step on easy frames and more when energy stays high (surprise), giving a principled "think harder when confused" mechanism.
- Caveats: training needs second-order gradients through the inner loop (expensive, unstable); convex basins around the target make multimodal predictions (e.g. "partner may laugh or frown") hard — multiple chains with verification only partly fix this.
