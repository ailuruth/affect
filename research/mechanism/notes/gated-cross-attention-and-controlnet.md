# Flamingo gated cross-attention (Alayrac et al. 2022) and ControlNet zero convolution (Zhang, Rao & Agrawala 2023)

- Alayrac, J.-B., Donahue, J., Luc, P., Miech, A., Barr, I., Hasson, Y., Lenc, K., Mensch, A., Millican, K., Reynolds, M., et al. "Flamingo: a Visual Language Model for Few-Shot Learning." NeurIPS 2022. arXiv:2204.14198. https://arxiv.org/abs/2204.14198
- Zhang, L., Rao, A. & Agrawala, M. "Adding Conditional Control to Text-to-Image Diffusion Models" (ControlNet). ICCV 2023 (venue from memory). arXiv:2302.05543. https://arxiv.org/abs/2302.05543

**What I read (2026-11-30):** arXiv HTML as extracted text. Flamingo: §2 (architecture, Perceiver Resampler, conditioning the frozen LM, per-image masking), §3.3 ablations (Table 3 rows on tanh gating, conditioning architecture, insertion frequency, resampler), §5 limitations, App. A.1.1–A.1.4 (resampler details, gated xattn-dense details including Fig. 6 gate evolution, the φ masking function), App. B.1.1 (parameter counts, Table 5), App. D.1 limitations. The Figure 4 pseudo-code is an image and did not come through the text extraction; the two-gate form below is from the main-text description plus my memory of that figure, marked as such. ControlNet: §3.1–3.3 (block equation, zero convolutions, the SD architecture, training, cost), §3.4–4 (sudden convergence, CFG resolution weighting, ablations of zero convolution and ControlNet-lite).

## Mechanisms (exact equations)

### Flamingo GATED XATTN-DENSE
- **Visual tokens:** frozen NFNet-F6 features (with a learned temporal position encoding per frame) → **Perceiver Resampler**: a fixed set of learned latent queries cross-attends to the flattened features; keys and values = concat(visual features, latents). Output: **64 visual tokens** per image or video, whatever the input size. About 200M parameters, trainable.
- **Insertion:** new blocks, trained from scratch, are interleaved *before* frozen LM blocks. Queries come from the language stream; keys and values come from the resampler's visual tokens.
- **Gating (text, §2.2):** "multiplies the output of a newly added layer by tanh(α) before adding it to the input representation from the residual connection, where α is a layer-specific learnable scalar initialized to 0." At initialisation the model equals the frozen LM.
- **Block form** (Figure 4 pseudo-code; general knowledge of the figure, not read in the extraction):
  y ← y + tanh(α_xattn) · CrossAttn(q = y, kv = x_visual)
  y ← y + tanh(α_dense) · FFW(y)
  y ← FrozenSelfAttn(y) + …; y ← FrozenFFW(y) + … (the original LM block)
- **Masking (§2.3, App. A.1.3):** φ: [1, L] → [0, N] gives, for each text position ℓ, the index of the last image or video before it. Token ℓ cross-attends **only to the visual tokens of image φ(ℓ)** (earlier images reach it only through the self-attention of earlier text). Trained with ≤5 images per sequence, it generalises to 32 at evaluation.
- **Gate dynamics (App. A.1.2, Fig. 6):** |tanh(α)| "quickly grow[s] in absolute value from their 0 initializations" at all layers, and grows with depth (the authors caution that activation scale also varies with depth).

### ControlNet
- For a pretrained block y = F(x; Θ): lock Θ, clone it to a **trainable copy** Θ_c, and join the two with **zero convolutions** Z(·;·): 1×1 convolutions with weight and bias initialised to 0. Two per block:
  **y_c = F(x; Θ) + Z( F( x + Z(c; Θ_z1); Θ_c ); Θ_z2 )**.
  At step 0 both Z terms are 0, so y_c = y. The trainable copy initially sees x unchanged (because Z(c) = 0), so it starts as a fully working pretrained backbone.
- **Placement in SD 1.5/2.1:** trainable copies of the 12 encoder blocks (resolutions 64², 32², 16², 8², three each) and the middle block. Their zero-conv outputs are **added to the 12 skip connections and the middle block** of the locked U-Net decoder.
- **Condition encoder:** c_f = E(c_i), four conv layers (4×4 kernel, stride 2, ReLU, 16/32/64/128 channels, Gaussian init) map a 512×512 condition image to the 64×64 latent grid.
- **Training:** the standard diffusion loss L = E‖ε − ε_θ(z_t, t, c_t, c_f)‖². 50% of text prompts are replaced by the empty string, to force reading the condition image.
- **Inference knob:** CFG Resolution Weighting adds the control only to the conditional CFG branch ε_c and multiplies each block's control output by w_i = 64/h_i (h_i = block resolution: 8, 16, …, 64). (Composition of several ControlNets by adding outputs is general knowledge, not checked in this read.)

## What is trained, what is frozen, cost

| | Trained | Frozen | Size | Overhead |
|---|---|---|---|---|
| Flamingo-3B | xattn-dense before every block (1.2B; text says 1.4B), resampler (194M) | 1.4B LM, 435M NFNet | 3.2B total | +1 cross-attention + FFW per LM block |
| Flamingo-9B | xattn-dense every 4th block (1.6B in the table; 1.8B in text) | 7.1B LM | 9.3B | every 4th block; "every fourth block accelerates training by 66% while only decreasing the overall score by 1.9%" |
| Flamingo-80B | xattn-dense every 7th block (10B) | 70B Chinchilla | 80B | every 7th block |
| ControlNet (SD) | trainable copy of encoder + middle block, zero convs, E | SD U-Net | ≈ size of the SD encoder | +23% GPU memory, +34% time per training iteration (A100 40GB); at inference one more encoder pass per denoising step |

(The Table 5 figures and the in-text figures differ slightly for Flamingo-3B and 9B; both are given as found.)

## Kind of control

- **Flamingo:** input-dependent **and time-indexed by the interleaving**. Each text token reads, by content-addressable attention, from a bank of 64 tokens summarising the most recent image (φ(ℓ)). When a new image arrives mid-sequence, later tokens attend to it. So conditioning changes at the times visual inputs arrive, and *what* is read from them depends on the query (the LM's state). Gate strength tanh(α) is a learned constant per layer, not state-dependent.
- **ControlNet:** input-dependent and spatially dense. A whole trainable deep copy turns the condition into per-location, per-channel residuals added to skip connections at four resolutions. In diffusion it also varies with the denoising step t, because the copy sees z_t, but it does not vary with an external time series.
- **Forms taken:**
  1. Query-from-LM, key/value-from-external-encoder cross-attention, added through a zero-initialised scalar tanh gate per layer (Flamingo).
  2. A learned fixed-size latent bottleneck (Perceiver Resampler) turning a variable-length external stream into a few tokens (Flamingo).
  3. A causal "attend to the latest external chunk" mask (Flamingo φ).
  4. A trainable clone of the frozen network's own blocks, fed the external condition through a zero-init projection and returning per-layer residuals through another zero-init projection (ControlNet).

  A frame-rate external state attended by the LM through gated cross-attention, with a φ-style "latest frame" mask, is Flamingo applied to a new stream: not new in form. MiniCPM-o already consumes video and audio streams by interleaving (see the coupling problem file).

## Failure modes

- **Training instability without zero-init gating** (Flamingo): removing the 0-initialised tanh gate costs 4.2% overall score, and "disabling the 0-initialized tanh gating leads to training instabilities". ControlNet: replacing zero convolutions with Gaussian-initialised convolutions drops performance to the level of ControlNet-lite, "indicating that the pretrained backbone of the trainable copy is destroyed during finetuning".
- **Too little capacity in the side path:** ControlNet-lite (one conv per block instead of a cloned block) "is not strong enough to interpret the conditioning images and fails" with no or insufficient prompts. Flamingo: the vanilla cross-attention and "grafting" (a new stack on top of the frozen LM's output) variants both underperform the interleaved gated design; MLP and plain Transformer resamplers underperform the Perceiver Resampler.
- **LM prior overrides the condition** (Flamingo D.1): hallucinations "that seem likely given the text only, but are wrong given the image"; ungrounded guesses when the answer cannot be determined; adversarial irrelevant questions provoke the same. Classification lags contrastive models; inherits LM biases and prompt-order sensitivity.
- **Abrupt rather than gradual learning** (ControlNet): the "sudden convergence phenomenon": the model does not gradually learn to follow the condition but "abruptly succeeds", usually in < 10K steps.
- **Cost scales with insertion density:** Flamingo trades insertion frequency against memory (every block → every 7th as the LM grows). ControlNet roughly doubles the encoder compute at every denoising step.
- **Interaction with guidance** (ControlNet §3.4): with no prompt, adding the control to both the conditional and unconditional CFG branches "will completely remove CFG guidance", and adding it only to the conditional branch makes guidance "very strong". The fix is CFG Resolution Weighting (control on the conditional branch only, scaled by w_i = 64/h_i). Training also drops 50% of prompts so that the condition is read without text.

## Sources
- https://arxiv.org/html/2204.14198 ; https://arxiv.org/abs/2204.14198
- https://arxiv.org/html/2302.05543 ; https://arxiv.org/abs/2302.05543
