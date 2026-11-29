# Zhao, Brekelmans, Makhzani & Grosse 2024: probabilistic inference in language models via twisted SMC

Zhao, S., Brekelmans, R., Makhzani, A. & Grosse, R. "Probabilistic Inference in Language Models via Twisted Sequential Monte Carlo." arXiv:2404.17546, v1 (26 Apr 2024); ICML 2024. https://arxiv.org/abs/2404.17546

**What I read (2026-11-29):** main text in full (§1–8, Algorithm 1, Tables 1–4, Figure 3), as extracted PDF text. Appendix: read B (opening and B.1, intermediate potentials), D.1–D.2 (Mudgal et al. decoding, blockwise argmax), G.1–G.4 (experiment details). Not read: A (proofs), B.2–B.4, C (individual twist losses), E, F (bidirectional SMC derivation), H (qualitative results). Statements below about those parts come only from the main text.

## The exact object

- **Target** (Eq. 1): σ(s_{1:T} | s_0) = p_0(s_{1:T} | s_0) ϕ(s_{1:T}) / Z_σ(s_0), with Z_σ = Σ p_0 ϕ. ϕ can be a reward exp(β r) (soft RL / RLHF), an indicator, or a classifier probability p(a = 1 | s).
- **Twisted intermediate targets** (Def. 3.1): π_t(s_{1:t}) ∝ p_0(s_{1:t}) ψ_t(s_{1:t}) for t < T, and ∝ p_0 ϕ at T.
- **Incremental weight** (Eq. 10): w_t = [p_0(s_t | s_{1:t−1}) / q(s_t | s_{1:t−1})] · ψ_t(s_{1:t}) / ψ_{t−1}(s_{1:t−1}).
- **Optimal twists** (Prop. 3.2, Eq. 12–13): ψ*_t(s_{1:t}) ∝ Σ_{s_{t+1:T}} p_0(s_{t+1:T} | s_{1:t}) ϕ(s_{1:T}), the expected terminal potential under the base model's own future; recursion ψ*_t ∝ Σ_{s_{t+1}} p_0(s_{t+1} | s_{1:t}) ψ*_{t+1}. With ϕ = e^{βr} this is the soft Bellman equation: ψ_t = e^{βQ}, a critic.
- **Conditional twists** (§3.3, Eq. 17–18): target σ(s | o_T) ∝ p_0(s) σ(o_T | s); optimal twist ψ*_t(s_{1:t}, o_T) = σ(o_T | s_{1:t}). One amortized twist network takes the conditioning value as input.
- **Contrastive twist learning (CTL)** (Eq. 21–22): minimize Σ_t KL(σ(s_{1:t}) ‖ π_t^θ); gradient E_σ[∇ log ψ_t] − E_{π_t^θ}[∇ log ψ_t] (energy-based-model form). Positive samples from exact target samples (rejection sampling, or the "BDMC trick": sample (s, o) jointly from the base model and read s as a posterior sample for that o), or from SIS/SMC weights.
- **Bidirectional bounds** (Prop. 5.1): E_{q_SMC}[log Π_t (1/K) Σ_i w_t^i] ≤ log Z_σ ≤ E_{σ_SMC}[log Π_t (1/K) Σ_i w_t^i]. The upper bound needs one exact target sample. The gap upper-bounds the symmetrized KL between the SMC sample's distribution and σ.

## Key results with numbers

- **Rare toxic stories (TinyStories-33M, 10 tokens, threshold η = −5, > 99% toxic):** with the base model as proposal, SIS finds no qualifying samples (lower bound stuck near the ε floor, log Z LB ≈ −36); SMC with CTL-learned twists and the base proposal reaches tight upper and lower bounds as K grows (8 to 2048); with the twist-induced proposal both SIS and SMC are tight with orders of magnitude smaller K (Fig. 3).
- **KL to target (Tables 2–4, mean ± 95% CI over 5 seeds):**
  - Toxicity (20 tokens): CTL KL(q‖σ) 1.11, KL(σ‖q) 1.07; RL 1.52/1.42; SIXO 1.71/1.98; FUDGE 3.24/2.00; DPG 1.09/1.12; PPO 0.98/1.32.
  - Sentiment (GPT2-Medium, "I bought this", 1-star target): CTL 0.55/0.47 (best both directions); FUDGE 1.01/0.77; PPO 1.04/0.87.
  - Infilling (T = 15, c = 10, 2000 conditioning continuations): CTL 23.93/8.87; DPG 13.27/4.90 (best); FUDGE 60.93/19.85; PPO 19.37/14.07.
- PPO minimizes the mode-seeking KL(q‖σ) and is worst on KL(σ‖q): it drops modes, which the bidirectional bounds detect.
- App. D.2: blockwise argmax over K partial completions (Mudgal et al. 2023) "does not yield samples from σ"; the paper advocates probabilistic resampling instead.

## What survives under `claude -p` / Agent SDK

1. **Base-model proposal: weights need no log-probabilities.** With q = p_0 (Claude samples its own continuation), Eq. 10 reduces to w_t = ψ_t / ψ_{t−1}. All the engine needs is a twist it computes on text. Resampling, the Ẑ estimate and the lower bound on log Z_σ are then computable from text and engine scores alone.
2. **Exact target samples by rejection need no log-probabilities.** For ϕ ∈ [0, 1] (a probability or indicator the engine computes), rejection sampling from Claude with M = 1 gives exact samples of σ; these give the upper bound and hence a computable check on how close the black-box sampler is to the state's target. Cost: 1/Z_σ calls per exact sample.
3. **Twists can be learned outside Claude from Claude's own samples.** CTL or SIXO need samples from p_0 (Claude's drafts and continuations) and from σ (rejection-sampled), and a twist network evaluated on text. The twist network is the engine's, not Claude's. A *conditional* twist ψ_t(s_{1:t}, o) with o = the engine's continuous state is exactly the paper's amortized conditional twist, with the state in the place of o_T. This is a concrete learning rule for "a prefix scorer that reads the state" (open problem 4 in llm-coupling-synthesis.md), trainable without log-probabilities, without labels, if ϕ is an engine outcome (e.g. predicted body change after the reply).
4. **Does not survive:** the twist-induced proposal (needs next-token logits to normalize p_0 ψ over the vocabulary), all token-level twisting, DPG/PPO proposal learning (needs to fine-tune q), and KL(q‖σ) for any q other than the sampler (needs q's density).
5. **Granularity.** The framework allows any step size; under the CLI a "step" must be a sentence or a turn, with the seam problem at sentence level (no documented prefill).

## What it offers for coupling a continuous state

- **The precise meaning of "the state steers Claude by resampling":** the state defines a potential ϕ_s over replies (or over whole dialogue paths), and the engine samples σ_s ∝ p_Claude · ϕ_s. The optimal intermediate score is the state-conditional expected terminal potential under Claude's own continuations, ψ*_t(prefix, s) = E_{Claude}[ϕ_s | prefix]. A learned ψ is the engine's model of "where Claude will go from here, as my body will feel it". That is a forward model of the partner (Claude) in the engine.
- **How much influence:** log Z_σ is the cost: the engine can only reach a target whose mass under Claude is Z_σ, at about 1/Z_σ samples per exact sample (by rejection) or fewer with twisted SMC. The KL from the sampler to Claude's own distribution equals E_σ[log ϕ_s] − log Z_σ (from Eq. 1); influence is bounded by how much probability Claude puts on state-congruent text in the first place.
- **A diagnostic for mode-dropping**: the bidirectional bounds tell whether the selection procedure covers the target or collapses onto one style (the PPO failure), which is the in-context analogue of the collapse risk.

## What it cannot do

- No experiment uses a black-box model; all use small open models (TinyStories-33M, GPT2-Medium) and token-level steps with T = 10–20 tokens.
- Without token-level proposals, efficiency gains reported in Fig. 3 (orders of magnitude) are mostly unavailable; SMC with base proposal needed large K.
- It does not change the model's processing; it reweights its samples. Within a call Claude processes as it would.

## Relation to existing repo notes

- Generalizes beirami-2024-best-of-n-kl.md (single-step selection is SIS with K = N) and yang-klein-2021-fudge.md (FUDGE is one way to learn twists, and the worst on infilling, 60.93 vs 13.27 nats).
- Supersedes the argmax chunk selection C2 in llm-coupling-synthesis.md: blockwise argmax (Mudgal) does not target σ; probabilistic resampling does.
- Its log Z bounds give the measurement that llm-coupling-synthesis.md §3.2 asked for (whether selection carries state) in a principled form.
- Companion: lew-2023-smc-steering.md.

## Verdict

Adopt three parts: base-model-proposal SMC with engine twists (log-prob-free), a conditional twist network ψ(prefix, state) learned by CTL from Claude's own samples, and rejection-sampled exact targets plus bidirectional bounds as the measure of how strongly and how faithfully the state is steering. Reject token-level twisting, which needs logits.
