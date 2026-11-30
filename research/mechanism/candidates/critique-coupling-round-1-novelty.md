# Critique of coupling round 1, candidate A (felt-phase positional encoding): novelty, depth, soundness (2026-11-30)

**Source.** An independent critic (a subagent that did not write the design) searched arXiv and Semantic Scholar itself; every id below was checked against the arXiv API. This file records the critique faithfully, condensed.

## Verdict on A

- **Under reading A:** a recombination.
- **Under reading B:** not yet a candidate. It could become "new pending measurement" after the nine changes at the end.
- **Soundness:** the central algebra is sound. Three stated properties are wrong or overstated, and the prior-work section missed most of the closest work.

## 1. Prior work the design missed

**Input-driven, path-integrated rotary phase (the core of FPE) already exists:**
- Selective RoPE (2511.17388);
- MapFormer (2511.19279; Lie-algebra exponentials);
- PaTH (2505.16381);
- the Forgetting Transformer (2503.02130);
- CoPE (2405.18719), TAPE (2501.00712), DAPE (2405.14722);
- in RNNs: Tallec & Ollivier, "Can RNNs warp time?" (1804.11188).

**An external, per-token variable used as a rotary or group coordinate:**
- GTA (2310.10375) and PRoPE (2507.10496): camera pose as a group element, so logits depend on g_t⁻¹ g_s;
- TellWhisper's TS-RoPE (2601.03712): speaker identity as a rotary coordinate;
- T-RoPE (2609.30576), Qwen2.5-Omni TMRoPE (2503.20215), V2PE (2412.09616);
- LieRE (2406.10322) and STRING (2502.02562).

**Position modulation as control of a frozen model:**
- DyPAM (2610.07848): input-conditioned, per-dimension modulation of RoPE-structured q and k on a frozen backbone. This is the closest precedent.
- Ms-PoE (2403.04797), Position Engineering (2404.11216), PASTA (2311.02262), Untwisting RoPE (2602.05013).

**Per-band and dynamic scaling:**
- YaRN (2309.00071), PI (2306.15595), LongRoPE (2402.13753), Resonance RoPE (2403.00071);
- CLEX (2310.16450): an ODE over per-band scaling.

**Not found:** positions driven by an external state with its own dynamics, used to control a frozen LLM's behaviour. Semantic Scholar was rate-limited, so this search is not exhaustive.

## 2. Novelty and depth

**What FPE is, algebraically.** Each RoPE plane of q and k is multiplied by a unit-modulus gain e^{iΔφ_j}, with the key's gain frozen at caching. That is "FiLM with a rotation", plus Selective RoPE's or MapFormer's accumulated phase, plus GTA's external coordinate. Only the **driver** is untaken: a separately evolving engine state, on a frozen duplex model. That is a new use of an existing operator, not depth on the level of attention.

**The stated test fails reading B's three conditions:**
- **The premise is wrong.** Duplex timing does have external controls: temperature, and the obvious baseline, a state-conditioned logit bias on `<|listen|>`/`<|speak|>`.
- **The metric does not test the coupling.** Full-Duplex-Bench measures timing against fixed expectations, not whether timing depends on the state.

**The capability A could claim instead** is the structural property only FPE has: **a state-tagged cache read relationally at zero token cost**. That gives:
- **state-congruent retrieval**: offsets in the low-frequency planes rotate the semantic channels (2410.06205);
- **effects driven by change of state, not its level**.

The baselines cannot produce these, so the claim is testable.

## 3. Soundness

1. **Composition with RoPE is correct.** It must use the model's own plane pairing (NEOX rotate-half), act after Qwen3's QK-norm, and store per-token φ so the sliding "context" mode can re-rotate keys.
2. **"Identity at neutral" is wrong as written.**
   - τ was in clock seconds, while RoPE runs on token index (about 80–100 tokens/s, variable per unit). The fix is τ(n) = Σ_{m≤n} r(x_{t(m)}). "Felt time" then becomes felt token count.
   - A learned state has no privileged neutral: it needs a designated x₀ with ρ(x₀) = β(x₀) = 0. "No gate needed" is only zero-initialisation by reparametrisation, which additive methods can also have (v(x) − v(x₀)).
3. **Out-of-distribution phases.**
   - A uniform b_max is unsound for the low-frequency planes. With θ = 10⁶ and head dimension 128, ω₆₃ ≈ 1.2×10⁻⁶ rad/token, so β = 0.1 rad ≈ 80,000 tokens, beyond the trained 40,960. Use per-band bounds |β_j| ≤ ω_j·D_max.
   - Per-band rates create joint configurations across planes that no real distance produces. YaRN deliberately leaves the high-frequency planes unscaled.
   - The band-to-time mapping is wrong. Plane 0 has a period of about 6 tokens; the planes whose periods span about 1–35 s are j ≈ 12–29.
   - Sink, BOS and prompt tokens stamped "at neutral" get rotated by β(x_t) permanently, and out-of-distribution rotation breaks sink geometry (2603.18017). They must be excluded or protected.
4. **The constant-state claim is overstated.** With x constant, Δβ = 0 among recent tokens, and the rate route reduces to PI/NTK with a state-chosen factor per band.
5. **The effect on behaviour is unsupported.** `is_listen` reads the content of the silent audio tokens, which FPE leaves unchanged. No evidence shows that duplex timing is sensitive to RoPE distances. The likely first effect is degradation, before any controlled shift in timing. FPE's effect on expression form is indirect, so the brief's expression rests on C, which is a taken form: the new part of the design is its narrowest part.
6. **"A small C++ change" understates the work.** ggml rope takes int32 positions and static frequency factors, so per-token float angles need new CPU and Metal kernels. Qwen3-8B has 36 layers.

## 4. Components B, C, D

- **C** is honestly labelled as taken. Its "never a copy attractor" is asserted, not derived.
- **D:** the posterior's look-ahead window can let x encode the upcoming behaviour. That needs an information bound and a causality test.
- **B:**
  - The whether/when factorisation is standard (hurdle models, VAP's projection windows).
  - The decision arrives at the end of the unit, so placing an onset within that second needs foresight, or it adds up to 1 s of latency.
  - The fixed-lexicon P_k is a hand-picked mapping (K12, K13).

## What would have to change for A to pass

1. Cite and differentiate the prior work above, and narrow the claim to the external driver plus its structural property: a state-tagged cache, read relationally.
2. Redefine τ over token index, and map the bands to seconds (j ≈ 12–29).
3. Use per-band bounds |β_j| ≤ ω_j·D_max and r_j ∈ [r_min, r_max], with r_max·window ≤ the trained context. Leave the high-frequency planes unwarped, or justify warping them.
4. Exclude or protect the sink, BOS, prompt and voice tokens.
5. Define the neutral parametrisation explicitly, and drop "no gate needed".
6. **Pre-test on frozen MiniCPM-o:** sweep r and β, and measure the dose–response of TOR and latency against content and voice degradation. If timing moves only through degradation, drop A.
7. Measure the bottleneck first. Show that steering, FiLM, a LoRA mixture and a state-conditioned logit bias fail on state-dependent timing or retrieval.
8. Change the success criterion to held-out Seamless onset likelihood and state-congruent retrieval against those baselines, at matched parameters. Full-Duplex-Bench is a regression check only.
9. Cost the kernels and the sliding-window re-rotation.
