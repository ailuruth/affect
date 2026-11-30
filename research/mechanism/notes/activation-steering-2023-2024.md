# Activation steering, 2023–2024: ActAdd, CAA, RepE, CAST

- Turner, Thiergart, Leech, Udell, Vazquez, Mini & MacDiarmid. "Steering Language Models With Activation Engineering" (ActAdd). arXiv:2308.10248. https://arxiv.org/abs/2308.10248
- Rimsky (Panickssery), Gabrieli, Schulz, Tong, Hubinger & Turner. "Steering Llama 2 via Contrastive Activation Addition" (CAA). ACL 2024 (venue from memory). arXiv:2312.06681. https://arxiv.org/abs/2312.06681
- Zou, Phan, Chen, Campbell, Guo, Ren, Pan, Yin, Mazeika, Dombrowski, Goel, Li, Byun, Wang, Mallen, Basart, Koyejo, Song, Fredrikson, Kolter & Hendrycks. "Representation Engineering: A Top-Down Approach to AI Transparency" (RepE). arXiv:2310.01405. https://arxiv.org/abs/2310.01405
- Lee, Padhi, Natesan Ramamurthy, Miehling, Dognin, Nagireddy & Dhurandhar. "Programming Refusal with Conditional Activation Steering" (CAST). ICLR 2025. arXiv:2409.05907. https://arxiv.org/abs/2409.05907

**What I read (2026-11-30):** the arXiv HTML of all four, as extracted text with LaTeX alt-text kept. ActAdd: §3 (Algorithm 1), §4, Limitations, Appendices C, F ("norm of steering vectors") and the sequence-alignment note. CAA: §3–8, §9.1 future work, §10 limitations. RepE: §3.1–3.2 (LAT, the three control baselines, the three operators, Algorithm 1 LoRRA), §4 honesty control, §6.1 emotion, §6.2 harmlessness (piece-wise operator), Appendix C.2 hyperparameters. CAST: §2–3 (formulation, threshold function, multi-conditioning, vector extraction by PCA), §4–5 (duality, logical composition), Appendix A (where the condition check happens), C.2 grid search. I did not reproduce any experiment. I chose CAST as the "conditional/state-dependent steering" paper because it is the clearest published case where *whether* a vector is added depends on the model's own hidden state.

## Mechanisms (exact equations)

### ActAdd (Turner et al.)
- Steering vector from one contrast pair of prompts (p₊, p₋), padded right to the same token length: **h_A^l = h₊^l − h₋^l**, a *sequence* of d-vectors (one per steering-prompt position), taken from the residual stream just before layer l.
- Injection (Algorithm 1): `S ← M.continue_forward(c·h_A^l + h^l @ a)`. That is, for the user prompt's residual stream h^l, add c·h_A^l at positions a, a+1, …, a+len(h_A)−1, then let the forward pass continue. Fixed a = 1 ("front" addition, starting at the first token) in all experiments.
- Only the prompt positions are modified. Generated tokens see the change only through attention to the modified early positions (and through the KV cache).
- Hyperparameters: injection coefficient c (the paper: "typical … magnitude less than 15"), layer l (middle layers are best; for GPT-2-XL the wedding vector works from layer 0, peaks near layer 6, then declines), alignment a.
- Size of the perturbation (App. F): for Anger−Calm at l = 20, c = +10, the added vector is "nearly ten times the norm of the underlying forward pass"; the authors read this as ≈90% of the post-LayerNorm residual being set by the steering vector.

### CAA (Rimsky et al.)
- Mean-difference vector over a dataset D of (prompt p, positive completion c_p, negative completion c_n), with completions being a single A/B answer letter:
  **v_MD = (1/|D|) Σ_{(p,c_p,c_n)∈D} [a_L(p, c_p) − a_L(p, c_n)]**,
  a_L = residual-stream activation at layer L at the answer-letter position.
- Injection: h_t ← h_t + m·v_MD at **every token position after the end of the user's prompt**, including all generated tokens, at one layer (layer 13 of Llama 2 7B Chat; 14–15 of 13B). m is a signed multiplier (−2…+2 in open-ended tests). Vectors are norm-normalised across behaviours, not across layers.
- Observations: behaviour clusters become linearly separable suddenly at a layer about one third into the stack; a layer-13 vector transfers to nearby layers; base-model vectors transfer to the chat model (layers 10–15).

### RepE (Zou et al.)
- Reading: Linear Artificial Tomography (LAT): stimuli → activations at chosen token → a linear model (PCA on paired differences by default; also mean difference, k-means, logistic regression) → a **reading vector** v^r per layer.
- Control: three kinds of controller and three operators.
  - Controllers: (1) the reading vector (stimulus-independent); (2) the **contrast vector**, computed *at inference time on the same input* run under two contrastive prompts, v^c_l = R(M, l, x⁺) − R(M, l, x⁻), applied layer by layer from the earliest target layer up, recomputing the next layer's contrast vector after each edit (>3× inference compute); (3) **LoRRA**, low-rank adapters on attention weights trained so that the adapted model's representation matches a target.
  - Operators on representation R with controller v:
    - linear combination **R′ = R ± v**;
    - piece-wise **R′ = R + sign(Rᵀv)·v** (amplify along v in whichever direction the state already points: a conditional effect);
    - projection **R′ = R − (Rᵀv/‖v‖²)·v** (ablate the direction).
- LoRRA loss (Algorithm 1): target r^t_l = R(M, l, x_i) + α·v^c_l + β·v^r_l; current r^p_l = R(M^LoRA, l, x_i); **L = Σ_l ‖m ⊙ (r^p_l − r^t_l)‖₂**, m masks out positions before the response. Settings (App. C.2): rank 8 on W_q and W_v, α = 5, β = 0, lr 3·10⁻⁴, 40–80 steps, batch 16; adapters on layers range(10, 20, 2) for 7B "due to instability of later layers", range(10, 40, 3) for 13B. After training the adapter can be merged (no inference cost).
- Emotion (§6.1): reading vectors for six Ekman emotions; adding them "consistently elevates the model's arousal levels in the specified emotions", and adding happiness raises compliance with harmful requests (Table 4).

### CAST (Lee et al.)
- Two vectors per layer: behaviour vector v_l (what to add) and condition vector c_l (when to add). Both are the first principal component of mean-centred positive and negative activations: **vector_l = PCA(H⁺_l − μ_l, H⁻_l − μ_l)**. Behaviour vectors are read at the contrasting response suffixes; condition vectors over the full prompt.
- Intervention:
  **h′ ← h + f(sim(h, proj_c h)) · α · v**, with **proj_c h = (c⊗c / c·c) h** and sim = cosine similarity.
  In practice sim(h, tanh(proj_c h)) is used "for more predictable behavior".
- f is a step function: f = 1 if sim > θ, else 0 (or < θ, per layer; a grid search picks layer, θ and the comparison direction, restricted to the first half of the layers).
- Multi-conditioning by logical OR of several thresholds; flipping the comparison yields the exact complement set ("duality"), which gives NOT; θ moves the guardrail continuously.
- Timing: the condition is checked **only in the first full forward pass over the prompt** (App. A, Fig. 11). If met, v is added to all subsequent forward passes. The gate is a latch set once per prompt, not re-evaluated per token.

## What is trained, what is frozen, cost

| | Trained | Frozen | Data | Inference overhead |
|---|---|---|---|---|
| ActAdd | nothing (vector from 2 forward passes) | whole LM | 1 contrast pair | one add at one layer on a few positions |
| CAA | nothing (mean of differences) | whole LM | hundreds of A/B pairs | one add per token at one layer |
| RepE reading/contrast vectors | nothing; contrast vector recomputed per input | whole LM | stimulus sets | contrast vector: >3× compute (two extra passes per input, layer-by-layer) |
| RepE LoRRA | rank-8 LoRA on W_q, W_v of a band of layers | rest of LM | Alpaca + contrast templates | none after merge |
| CAST | nothing (PCA vectors; grid search over θ, layer, direction) | whole LM | contrastive prompt sets | one cosine per checked layer on the prompt pass, then one add per token |

## Kind of control

- **ActAdd:** static. One vector, one coefficient, one layer, fixed in advance; acts through a few early positions. Continuous in strength c, but c does not change during generation.
- **CAA:** static and signed. Same vector added at every generated position; the multiplier sets the dose. Input-independent.
- **RepE reading vector:** static (the authors call it "stimulus-independent … consistently perturb[s] the representations in the same direction, regardless of the input"). **Contrast vector:** input-dependent (computed on the actual input), not time-varying by any external state. **Piece-wise operator:** state-dependent in sign only (sign(Rᵀv)). **LoRRA:** a fixed weight change, so input-dependent only through the frozen network's own computation.
- **CAST:** input-dependent, binary. The gate reads the model's hidden state and switches a fixed vector on or off. It is not driven by an external signal, and it is latched after the prompt pass.
- **None of the four is driven by an external time-varying state.** In all of them the injected direction is fixed in advance. The only scalar that varies is a hand-set coefficient (ActAdd, CAA) or a 0/1 gate from the model's own state (CAST, piece-wise operator). An external frame-rate state could drive c(t) or the gate, but that is exactly the "scalar gain" form the operator has ruled out.

## Failure modes

- **Fluency loss and off-manifold activations at high dose.** CAA: "steering with larger multipliers results in a degradation in the quality of the open-ended text", so the multiplier range is capped; adding at every position "results in a cap on the amount by which we can perturb the representations before degrading text quality" (§9.1). ActAdd: fluency is worse under all steering methods, "1.5x to 3x worse for ActAdd" on IMDb sentiment (Table 4 caption); effective vectors can be ~10× the residual norm (App. F).
- **Position sensitivity.** ActAdd: "modifying the very last residual stream reliably causes broken syntax (perhaps because this prevents the model integrating the activation addition into the usual attention processing)"; intervening at later streams steers more strongly.
- **Unreliable vectors.** ActAdd App. Table 7 lists ineffective vectors; "Love" alone fails where "Love − Hate" works; an "Eiffel" replication on Llama-13B fails (Table 13). CAA says ActAdd "does not consistently work for different behaviors, is not robust to different prompts".
- **Norm and layer confounds.** Residual norm grows exponentially with depth (CAA §10, citing Heimersheim & Turner 2023), so the right coefficient differs per layer and the "optimal layer" can be an artefact of one fixed multiplier.
- **Cascade effects across layers.** RepE: edits in earlier layers change later layers and dilute pre-computed contrast vectors, so it recomputes them layer by layer at >3× cost. LoRRA on later layers is unstable.
- **Side effects through correlated concepts.** RepE: steering happiness up raises compliance with harmful requests. A "harmfulness" vector added linearly biases the model to see everything as harmful, which is why the authors switch to the piece-wise operator.
- **Interaction with finetuning is not additive.** CAA: for Refusal, "positive steering on top of finetuning reduces the refusal score".
- **Indiscriminate effect** (CAST's motivation): an added refusal vector refuses harmless prompts too. CAST's own gate is a hard step function, latched once per prompt and tuned by grid search; the threshold choice is "the most time-intensive part".

## Sources
- arXiv HTML read in full text extraction: https://arxiv.org/html/2308.10248 , https://arxiv.org/html/2312.06681 , https://arxiv.org/html/2310.01405 , https://arxiv.org/html/2409.05907
- Abstract pages: https://arxiv.org/abs/2308.10248 , https://arxiv.org/abs/2312.06681 , https://arxiv.org/abs/2310.01405 , https://arxiv.org/abs/2409.05907
